"""Tests for scripts/guardrails.py, including an end-to-end sample engagement."""
import contextlib
import io
import json
import os
import shutil
import sys
import tempfile
import unittest

HERE = os.path.dirname(__file__)
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
import calc  # noqa: E402
import guardrails  # noqa: E402


def quiet(fn, *args):
    with contextlib.redirect_stdout(io.StringIO()) as out:
        code = fn(*args)
    return code, json.loads(out.getvalue())


class RedactionTests(unittest.TestCase):
    def test_redacts_pii_and_secrets(self):
        text = ("Mail jane.doe@client.com or +44 20 7946 0958. Key sk-ant-abcdefghijklmnopqrstuv1234. "
                "Card 4111 1111 1111 1111. IBAN GB82 WEST 1234 5698 7654 32. "
                "DB postgres://admin:s3cret@db.internal:5432/app. AWS AKIAIOSFODNN7EXAMPLE.")
        cleaned, counts = guardrails.redact(text)
        for secret in ["jane.doe", "7946", "sk-ant", "4111", "GB82", "s3cret", "AKIA"]:
            self.assertNotIn(secret, cleaned)
        self.assertGreaterEqual(sum(counts.values()), 7)

    def test_leaves_business_numbers_alone(self):
        text = "Revenue grew from 1,200,000 to 1,450,000 in 2024-2025 (20.8%), 12 engineers, v18.2."
        cleaned, counts = guardrails.redact(text)
        self.assertEqual(cleaned, text)
        self.assertEqual(counts, {})

    def test_invalid_card_not_redacted(self):
        cleaned, _ = guardrails.redact("Order 1234 5678 9012 3456")
        self.assertIn("1234 5678", cleaned)


class BudgetTests(unittest.TestCase):
    def test_caps(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(quiet(guardrails.budget, d, "quick", 3, False)[0], 0)
            code, out = quiet(guardrails.budget, d, None, 2, False)
            self.assertEqual(code, 1)
            self.assertIn("exceeded", out["reason"])
            self.assertEqual(quiet(guardrails.budget, d, None, 0, True)[0], 0)
            self.assertEqual(quiet(guardrails.budget, d, None, 0, True)[0], 0)
            self.assertEqual(quiet(guardrails.budget, d, None, 0, True)[0], 1)


BRIEF = """# Should we build our own RAG platform or buy a managed one?

**Overall confidence: Medium**

## Governing thought

Buy the managed platform: about 440 over three years versus 600 to build [E:{tco}].

## Recommendation

Buy, provided the vendor passes the security review [A:A1].

## Do this first

Run a two-week pilot on the support knowledge base.

## Why: three key arguments

1. Three-year cost is about 440 for Buy versus 600 for Build [E:{tco}].
2. The team has 2 platform engineers today [F:S1].

## Cash vs capacity

Not applicable.

## Options scoring

| Criterion | Build | Buy |
| --- | --- | --- |
| Cost (40%) | 2 | 4 |

Scores from [E:{score}].

## Risks and mitigations

- Vendor lock-in; mitigate with an export clause [E].

## Assumptions to validate

- Vendor passes security review [A:A1].

## Verify before acting

- Vendor list price per seat [K].

## Data gaps and limitations

{gaps}

## Evidence register

- S1 client message; A1 security review.

*Decision support, not legal, tax, medical or investment advice.*
"""
LEGACY_HTML_BRIEF = """<html><body><h2>Governing thought</h2><p>Buy [E:{tco}] about 440.</p>
<h2>Recommendation</h2><p>Buy.</p><h2>Do this first</h2><p>Pilot.</p>
<h2>Options scoring</h2><table><tr><th>x</th></tr><tr><td>2</td></tr></table>
<h2>Risks and mitigations</h2><p>Lock-in [E].</p><h2>Assumptions to validate</h2><p>A1 [A:A1].</p>
<h2>Verify before acting</h2><p>Price [K].</p><h2>Data gaps and limitations</h2><p>None.</p>
<h2>Evidence register</h2><p>S1.</p><p>Confidence: Medium</p>
<footer>This is decision support, not legal, tax, medical or investment advice.</footer></body></html>"""


class LedgerAndStatusTests(unittest.TestCase):
    def test_ledger_summary_and_status(self):
        with tempfile.TemporaryDirectory() as d:
            calc.append_ledger(os.path.join(d, "calc-ledger.jsonl"),
                               calc.run("roi", {"gain": 150, "cost": 100}, label="Pilot ROI", by="finance"))
            with open(os.path.join(d, "evidence.json"), "w") as fh:
                json.dump({"sources": [], "assumptions": []}, fh)
            with contextlib.redirect_stdout(io.StringIO()) as out:
                self.assertEqual(guardrails.ledger_summary(d), 0)
            self.assertIn("(finance): Pilot ROI: {net_benefit: 50, roi: 0.5}", out.getvalue())
            quiet(guardrails.budget, d, "quick", 2, True)
            code, st = quiet(guardrails.budget, d, None, 0, False, True)
            self.assertEqual((st["agents_used"], st["fix_loops_used"]), (2, 1))


class CheckTests(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp()
        os.makedirs(os.path.join(self.dir, "workstreams"))
        self.ledger = os.path.join(self.dir, "calc-ledger.jsonl")
        tco = calc.run("tco", {"years": 3, "options": {"Build": {"upfront": 300, "annual": 100},
                                                       "Buy": {"upfront": 50, "annual": [120, 130, 140]}}})
        score = calc.run("score_matrix", {"weights": {"Cost": 100},
                                          "scores": {"Build": {"Cost": 2}, "Buy": {"Cost": 4}}})
        for rec in (tco, score):
            calc.append_ledger(self.ledger, rec)
        self.ids = {"tco": tco["id"], "score": score["id"]}
        self.write("evidence.json", json.dumps({
            "sources": [{"id": "S1", "type": "client_message", "ref": "client-request.redacted.txt"}],
            "assumptions": [{"id": "A1", "text": "Vendor passes security review"}]}))
        self.handoff = {
            "role": "Financial Analyst", "status": "OK", "bottom_line": "Buy is cheaper.",
            "favours_option": "Buy", "confidence": "Medium",
            "claims": [{"text": "3-year TCO is 440 for Buy vs 600 for Build", "tag": f"[E:{tco['id']}]"}],
            "scores": {"Buy": {"Cost": 4}, "Build": {"Cost": 2}},
            "assumptions": [], "missing_data": [], "verify": [], "calc_ids": [tco["id"]]}
        self.write_handoff()
        self.write_brief()
        self.write("workpapers.md", "# Workpapers\n\nTCO [E:%s]. Team size [F:S1].\n" % tco["id"])

    def tearDown(self):
        shutil.rmtree(self.dir)

    def write(self, name, content):
        with open(os.path.join(self.dir, name), "w", encoding="utf-8") as fh:
            fh.write(content)

    def write_handoff(self):
        self.write("workstreams/financial-analyst.json", json.dumps(self.handoff))

    def write_brief(self, gaps="None.", extra=""):
        extra = extra.replace("<p>", "\n\n").replace("</p>", "\n\n")
        self.write("executive-brief.md", BRIEF.format(gaps=gaps, **self.ids) + extra)

    def run_check(self):
        return quiet(guardrails.check, self.dir)

    def test_clean_engagement_passes(self):
        code, out = self.run_check()
        self.assertEqual(code, 0, out["errors"])

    def test_missing_cash_vs_capacity_fails(self):
        self.write("executive-brief.md", BRIEF.format(gaps="None.", **self.ids).replace("## Cash vs capacity", "## Value"))
        self.assertTrue(any("Cash vs capacity" in e for e in self.run_check()[1]["errors"]))

    def test_legacy_html_brief_still_validates(self):
        os.remove(os.path.join(self.dir, "executive-brief.md"))
        self.write("executive-brief.html", LEGACY_HTML_BRIEF.format(**self.ids))
        code, out = self.run_check()
        self.assertEqual(code, 0, out["errors"])

    def test_markdown_table_and_list_blocks(self):
        blocks = guardrails.markdown_blocks("# H\n\n| a | b |\n| --- | --- |\n| 1 | 2 |\n\n- item one\n  continued\n\nPara line.")
        self.assertEqual([k for k, _t, _l in blocks], ["h", "th", "td", "li", "p"])
        self.assertEqual(blocks[3][1], "item one continued")

    def test_invented_source_fails(self):
        self.write_brief(extra="<p>Gartner says 80% of firms use RAG [F:S9].</p>")
        code, out = self.run_check()
        self.assertEqual(code, 1)
        self.assertTrue(any("S9" in e for e in out["errors"]))

    def test_llm_math_without_calc_id_fails(self):
        self.write_brief(extra="<p>Savings will be roughly 250k per year [E].</p>")
        code, out = self.run_check()
        self.assertTrue(any("Zero LLM Math" in e for e in out["errors"]))

    def test_number_not_matching_calc_fails(self):
        self.write_brief(extra="<p>Buy costs 999 over three years [E:%s].</p>" % self.ids["tco"])
        code, out = self.run_check()
        self.assertTrue(any("do not match" in e for e in out["errors"]))

    def test_restated_source_numbers_allowed(self):
        self.write("evidence.json", json.dumps({
            "sources": [{"id": "S1", "type": "client_message", "ref": "x",
                         "summary": "2 ML engineers; live within 6 months"}],
            "assumptions": [{"id": "A1", "text": "Vendor passes security review"}]}))
        self.write_brief(extra="<p>Two engineers cannot ship this in 6 months [E:S1].</p>")
        self.assertEqual(self.run_check()[0], 0, self.run_check()[1]["errors"])
        self.write_brief(extra="<p>It will take 9 months [E:S1].</p>")
        self.assertTrue(any("Zero LLM Math" in e for e in self.run_check()[1]["errors"]))

    def test_multiple_calcs_in_one_paragraph(self):
        roi = calc.run("roi", {"gain": 900, "cost": 600})
        calc.append_ledger(self.ledger, roi)
        self.write_brief(extra="<p>Buy costs 440 [E:%s] and returns 50%% [E:%s].</p>" % (self.ids["tco"], roi["id"]))
        self.assertEqual(self.run_check()[0], 0, self.run_check()[1]["errors"])

    def test_submit_and_promote(self):
        report = "## Report\n\nText.\n\n```json\n" + json.dumps(dict(
            self.handoff, assumptions=[{"id": "NEW-1", "text": "x", "impact_if_wrong": "y"}],
            claims=[{"text": "Something", "tag": "[A:NEW-1]"}])) + "\n```\n"
        rec = calc.run("expr", {"expression": "2*3"}, basis=["NEW-1"], by="finance")
        calc.append_ledger(self.ledger, rec)
        code, out = quiet(guardrails.submit, self.dir, "finance", report)
        self.assertEqual(code, 0, out)
        code, out = quiet(guardrails.promote, self.dir)
        self.assertEqual(out["mapping"]["finance"]["NEW-1"], "A2")
        with open(os.path.join(self.dir, "workstreams", "finance.json")) as fh:
            self.assertIn("[A:A2]", fh.read())
        with open(self.ledger) as fh:
            self.assertIn('"A2"', fh.read())
        self.assertEqual(quiet(guardrails.submit, self.dir, "Bad Slug!", report)[0], 1)
        self.assertEqual(quiet(guardrails.submit, self.dir, "x", "no json here")[0], 1)

    def test_list_numbers_are_not_claims(self):
        self.assertEqual(guardrails._check_tags("4. Adoption will be slow [E].", {}, {}, {}, False), [])

    def test_pii_in_brief_fails(self):
        self.write_brief(extra="<p>Contact cto@client-corp.com for access.</p>")
        code, out = self.run_check()
        self.assertTrue(any("EMAIL" in e for e in out["errors"]))

    def test_leftover_placeholder_fails(self):
        self.write_brief(extra="<p>{{RISKS_TABLE_HTML}}</p>")
        self.assertEqual(self.run_check()[0], 1)

    def test_undisclosed_abstention_fails_then_passes(self):
        self.handoff.update(status="INSUFFICIENT_DATA", missing_data=[
            {"question": "Current monthly query volume", "why_it_matters": "drives cost",
             "who_can_answer": "client"}])
        self.write_handoff()
        code, out = self.run_check()
        self.assertTrue(any("INSUFFICIENT_DATA" in e for e in out["errors"]))
        self.write_brief(gaps="Insufficient data on monthly query volume; Buy cost is a range.")
        self.assertEqual(self.run_check()[0], 0)

    def test_bad_handoff_schema_fails(self):
        self.handoff["scores"] = {"Buy": {"Cost": 9}}
        self.handoff["confidence"] = "very high"
        self.write_handoff()
        code, out = self.run_check()
        self.assertTrue(any("1-5" in e for e in out["errors"]))
        self.assertTrue(any("confidence" in e for e in out["errors"]))

    def test_overclaiming_warns(self):
        self.write_brief(extra="<p>This approach is risk-free [E].</p>")
        code, out = self.run_check()
        self.assertTrue(any("overclaiming" in w for w in out["warnings"]))

    def test_untagged_numeric_claim_warns(self):
        self.write_brief(extra="<p>Competitors spend $2M a year on this.</p>")
        code, out = self.run_check()
        self.assertTrue(any("without a source tag" in w for w in out["warnings"]))


class TemplateTests(unittest.TestCase):
    def test_brief_template_has_required_sections(self):
        path = os.path.join(HERE, "..", "assets", "templates", "executive-brief.md")
        with open(path, encoding="utf-8") as fh:
            text = fh.read().lower()
        for section in guardrails.REQUIRED_BRIEF_SECTIONS + guardrails.MD_ONLY_SECTIONS:
            self.assertIn(section.lower(), text, section)
        self.assertRegex(text, guardrails.DISCLAIMER_RE)


if __name__ == "__main__":
    unittest.main()
