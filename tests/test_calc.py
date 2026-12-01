"""Unit tests for scripts/calc.py (standard library unittest)."""
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import calc  # noqa: E402


class CalcTests(unittest.TestCase):
    def r(self, op, inputs):
        return calc.run(op, inputs)["result"]

    def test_npv_irr_payback(self):
        flows = {"cashflows": [-100, 50, 50, 50]}
        self.assertAlmostEqual(self.r("npv", {**flows, "rate": 0.1})["npv"], 24.3426, places=3)
        self.assertAlmostEqual(self.r("irr", flows)["irr"], 0.2338, places=3)
        self.assertAlmostEqual(self.r("payback", {"cashflows": [-100, 30, 40, 50]})["payback_periods"], 2.6)
        self.assertIsNone(self.r("payback", {"cashflows": [-100, 10, 10]})["payback_periods"])

    def test_unit_economics(self):
        out = self.r("unit_economics", {"arpu_monthly": 40, "gross_margin": 0.8,
                                         "monthly_churn": 0.03, "cac": 400})
        self.assertAlmostEqual(out["ltv"], 1066.666667, places=4)
        self.assertAlmostEqual(out["cac_payback_months"], 12.5)

    def test_tco_ranking(self):
        out = self.r("tco", {"years": 3, "rate": 0.0, "options": {
            "Build": {"upfront": 300, "annual": 100}, "Buy": {"upfront": 50, "annual": [120, 130, 140]}}})
        self.assertEqual(out["options"]["Build"]["nominal_total"], 600)
        self.assertEqual(out["options"]["Buy"]["nominal_total"], 440)
        self.assertEqual(out["cheapest"], "Buy")

    def test_score_matrix_median_and_robustness(self):
        out = self.r("score_matrix", {
            "weights": {"value": 40, "risk": 30, "speed": 30},
            "scores": {"Build": {"value": [4, 5, None], "risk": 2, "speed": 2},
                       "Buy": {"value": 3, "risk": 4, "speed": 5}}})
        self.assertEqual(out["combined_scores"]["Build"]["value"], 4.5)
        self.assertEqual(out["winner"], "Buy")
        self.assertTrue(out["robust_to_10pt_weight_shifts"])

    def test_score_out_of_range(self):
        with self.assertRaises(calc.CalcError):
            self.r("score_matrix", {"weights": {"a": 1}, "scores": {"X": {"a": 7}}})

    def test_sensitivity_threshold(self):
        out = self.r("sensitivity", {"expression": "users*price-cost",
                                     "base": {"users": 100, "price": 10, "cost": 800},
                                     "vary": {"users": [50, 150], "price": [9, 11]}, "threshold": 0})
        self.assertEqual(out["most_sensitive"], "users")
        rows = {r["variable"]: r for r in out["tornado"]}
        self.assertTrue(rows["users"]["crosses_threshold"])
        self.assertFalse(rows["price"]["crosses_threshold"])

    def test_safe_eval_blocks_code(self):
        for bad in ["__import__('os')", "open('x')", "(1).__class__", "a.b", "2**100000"]:
            with self.assertRaises(calc.CalcError, msg=bad):
                calc.safe_eval(bad, {"a": 1})
        with self.assertRaises(calc.CalcError):
            calc.safe_eval("1/0", {})

    def test_stable_ids_and_ledger(self):
        a = calc.run("roi", {"gain": 150, "cost": 100})
        b = calc.run("roi", {"cost": 100, "gain": 150})
        self.assertEqual(a["id"], b["id"])
        c = calc.run("roi", {"gain": 150, "cost": 100}, label="Build ROI")
        d = calc.run("roi", {"gain": 150, "cost": 100}, label="Buy ROI")
        self.assertNotEqual(c["id"], d["id"])
        self.assertRegex(a["id"], r"^C-[0-9a-f]{6}$")
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "ledger.jsonl")
            calc.append_ledger(path, a)
            calc.append_ledger(path, calc.run("cagr", {"start": 100, "end": 200, "periods": 3}))
            with open(path) as fh:
                lines = [json.loads(x) for x in fh]
            self.assertEqual(len(lines), 2)

    def test_solve_break_even(self):
        out = self.r("solve", {"expression": "users*12*price - 120000", "vars": {"users": 300},
                               "solve_for": "price", "bounds": [0, 1000]})
        self.assertAlmostEqual(out["solution"], 33.3333, places=3)
        none = self.r("solve", {"expression": "x*x + 1", "solve_for": "x", "bounds": [0, 10]})
        self.assertIsNone(none["solution"])

    def test_cli_error_exit_code(self):
        self.assertEqual(calc.main(["npv", "{not json"]), 2)
        self.assertEqual(calc.main(["nope", "{}"]), 2)


if __name__ == "__main__":
    unittest.main()
