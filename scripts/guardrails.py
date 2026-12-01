#!/usr/bin/env python3
"""Deterministic guardrails for the Consulting Council skill.

These checks run in code, not in prompts, so they hold even when a model
forgets an instruction.

Commands:
  redact [FILE]                 Redact PII and secrets from FILE (or stdin) to stdout.
                                A JSON summary of what was redacted goes to stderr.
  budget DIR --mode full|quick --agents N
                                Reserve N agent runs. Fails once the engagement cap is hit.
  budget DIR --fix-loop         Reserve one validator fix loop (max 2).
  budget DIR --status           Show agents and fix loops used so far (for the workpapers).
  ledger DIR                    Print the calculation ledger as Markdown (for the workpapers).
  submit DIR SLUG < report.md   Validate a consultant's report + JSON handoff and save it to
                                DIR/workstreams/SLUG.md/.json. Errors are returned to the agent.
  promote DIR                   Turn every NEW-# assumption into a global A# ID in evidence.json.
  check DIR                     Validate an engagement folder before it is delivered.
                                Exit 0 = pass, 1 = errors that must be fixed.

Standard library only.
"""

from __future__ import annotations

import glob
import html
import json
import os
import re
import sys
from html.parser import HTMLParser
from typing import Any, Iterable

# --------------------------------------------------------------------------
# PII and secret detection
# --------------------------------------------------------------------------


def _luhn_ok(digits: str) -> bool:
    total, parity = 0, len(digits) % 2
    for idx, ch in enumerate(digits):
        d = int(ch)
        if idx % 2 == parity:
            d *= 2
            if d > 9:
                d -= 9
        total += d
    return total % 10 == 0


def _iban_ok(candidate: str) -> bool:
    s = candidate.replace(" ", "").upper()
    if not 15 <= len(s) <= 34:
        return False
    rearranged = s[4:] + s[:4]
    try:
        number = int("".join(str(int(c, 36)) for c in rearranged))
    except ValueError:
        return False
    return number % 97 == 1


# (label, pattern, optional validator). Order matters: secrets first.
DETECTORS: list[tuple[str, re.Pattern[str], object]] = [
    ("PRIVATE_KEY", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----[\s\S]+?-----END [A-Z ]*PRIVATE KEY-----"), None),
    ("API_KEY", re.compile(r"\b(?:sk-(?:ant-|proj-)?[A-Za-z0-9_\-]{20,}|AKIA[0-9A-Z]{16}|gh[pousr]_[A-Za-z0-9]{30,}|xox[abpr]-[A-Za-z0-9\-]{10,}|AIza[0-9A-Za-z_\-]{35})\b"), None),  # noqa: E501
    ("JWT", re.compile(r"\beyJ[A-Za-z0-9_\-]{8,}\.[A-Za-z0-9_\-]{8,}\.[A-Za-z0-9_\-]{8,}\b"), None),
    ("CONNECTION_STRING", re.compile(r"\b[a-z][a-z0-9+]*://[^\s:/@]+:[^\s@/]+@[^\s/]+"), None),
    ("EMAIL", re.compile(r"\b[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}\b"), None),
    ("IBAN", re.compile(r"\b[A-Z]{2}\d{2}(?: ?[A-Z0-9]{4}){2,7}(?: ?[A-Z0-9]{1,3})?\b"), _iban_ok),
    ("CARD", re.compile(r"\b(?:\d[ -]?){12,18}\d\b"),
     lambda m: _luhn_ok(re.sub(r"\D", "", m)) and len(re.sub(r"\D", "", m)) >= 13),
    ("US_SSN", re.compile(r"\b(?!000|666|9\d\d)\d{3}-(?!00)\d{2}-(?!0000)\d{4}\b"), None),
    ("PHONE", re.compile(r"(?<![\w/])(?:\+\d{1,3}[\s.\-]?\(?\d{1,4}\)?(?:[\s.\-]?\d{2,4}){2,4}|\(\d{3}\)\s?\d{3}[\s.\-]\d{4}|\b\d{3}[.\-]\d{3}[.\-]\d{4}\b)"), None),  # noqa: E501
    ("IP_ADDRESS", re.compile(r"\b(?:(?:25[0-5]|2[0-4]\d|1?\d?\d)\.){3}(?:25[0-5]|2[0-4]\d|1?\d?\d)\b"), None),
]


def find_pii(text: str) -> list[tuple[str, str]]:
    """Return (label, matched_text) pairs."""
    hits: list[tuple[str, str]] = []
    for label, pattern, validator in DETECTORS:
        for m in pattern.finditer(text):
            value = m.group(0)
            if validator is None or validator(value):  # type: ignore[operator]
                hits.append((label, value))
    return hits


def redact(text: str) -> tuple[str, dict[str, int]]:
    counts: dict[str, int] = {}
    for label, pattern, validator in DETECTORS:
        def repl(m: re.Match[str], label: str = label, validator: object = validator) -> str:
            if validator is not None and not validator(m.group(0)):  # type: ignore[operator]
                return m.group(0)
            counts[label] = counts.get(label, 0) + 1
            return f"[REDACTED:{label}]"
        text = pattern.sub(repl, text)
    return text, counts


# --------------------------------------------------------------------------
# Budget / circuit breaker
# --------------------------------------------------------------------------

AGENT_CAPS = {"full": 10, "quick": 4}   # Full: 6 workstreams + 2 red team + 2 retries
FIX_LOOP_CAP = 2


def budget(directory: str, mode: str | None, agents: int, fix_loop: bool, status: bool = False) -> int:
    path = os.path.join(directory, "budget.json")
    state: dict[str, Any] = {"mode": mode, "agents_used": 0, "fix_loops_used": 0}
    if os.path.exists(path):
        with open(path, encoding="utf-8") as fh:
            state.update(json.load(fh))
    if mode:
        if state.get("mode") not in (None, mode):
            return _emit({"ok": False, "reason": f"mode already set to {state['mode']}"}, 1)
        state["mode"] = mode
    if state.get("mode") not in AGENT_CAPS:
        return _emit({"ok": False, "reason": "set --mode full or --mode quick first"}, 1)
    if status:
        return _emit({"ok": True, **state, "agent_cap": AGENT_CAPS[state["mode"]],
                      "fix_loop_cap": FIX_LOOP_CAP}, 0)

    cap = AGENT_CAPS[state["mode"]]
    if agents:
        if state["agents_used"] + agents > cap:
            return _emit({"ok": False, "reason": "agent budget exceeded", "cap": cap,
                          "used": state["agents_used"], "requested": agents,
                          "action": "do not dispatch; continue with what you have and "
                                    "disclose the gap in the deliverable"}, 1)
        state["agents_used"] += agents
    if fix_loop:
        if state["fix_loops_used"] >= FIX_LOOP_CAP:
            return _emit({"ok": False, "reason": "fix-loop budget exceeded",
                          "action": "deliver now and list the remaining validator "
                                    "findings under Data gaps and limitations"}, 1)
        state["fix_loops_used"] += 1

    os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(state, fh, indent=2)
    return _emit({"ok": True, **state, "agent_cap": cap, "fix_loop_cap": FIX_LOOP_CAP}, 0)


# --------------------------------------------------------------------------
# Deliverable validation
# --------------------------------------------------------------------------

TAG_RE = re.compile(r"\[(F|E|A|K)(?::\s*([A-Za-z0-9\-]+(?:\s*,\s*[A-Za-z0-9\-]+)*))?\]")
SOURCE_ID_RE = re.compile(r"^S\d+$")
ASSUMPTION_ID_RE = re.compile(r"^A\d+$")
CALC_ID_RE = re.compile(r"^C-[0-9a-f]{6}$")
LIST_MARKER_RE = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+")
NUMBER_RE = re.compile(r"(?<![A-Za-z])[-+]?\d[\d,]*(?:\.\d+)?")
SIGNIFICANT_NUMBER_RE = re.compile(
    r"(?:[$€£¥₹]\s?\d|\d\s?(?:%|percent|k\b|K\b|m\b|M\b|bn\b|million|billion|x\b|months?|weeks?|"
    r"users|customers|hours|FTEs?|engineers|ms\b|seconds))"
)
OVERCLAIM_RE = re.compile(
    r"\b(guarantee[sd]?|risk[- ]free|no risk|certainly will|will definitely|100% (?:certain|sure)|"
    r"cannot fail|proven to|always works)\b", re.I)
DISCLAIMER_RE = re.compile(r"not\s+(?:a\s+substitute\s+for\s+)?(?:professional\s+)?legal,\s*tax", re.I)
REQUIRED_BRIEF_SECTIONS = [
    "Governing thought", "Recommendation", "Do this first", "Options scoring",
    "Risks and mitigations", "Assumptions to validate", "Verify before acting",
    "Data gaps and limitations", "Evidence register",
]
MD_ONLY_SECTIONS = ["Cash vs capacity"]  # added with the Markdown brief
WORKSTREAM_REQUIRED: dict[str, Any] = {
    "role": str, "status": str, "bottom_line": str, "confidence": str,
    "favours_option": (str, type(None)), "claims": list, "scores": dict,
    "assumptions": list, "missing_data": list, "calc_ids": list,
}


class _BlockText(HTMLParser):
    """Collect text per block element so each claim can be checked on its own."""

    BLOCKS = {"p", "li", "td", "th", "h1", "h2", "h3", "summary", "dd", "dt", "blockquote"}

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.blocks: list[tuple[str, str, bool]] = []  # (tag, text, is_leaf)
        self._stack: list[tuple[str, list[str], list[bool]]] = []
        self._skip = 0

    def handle_starttag(self, tag: str, attrs: list) -> None:
        if tag in ("style", "script"):
            self._skip += 1
        elif tag in self.BLOCKS:
            self._stack.append((tag, [], [False]))

    def handle_endtag(self, tag: str) -> None:
        if tag in ("style", "script"):
            self._skip -= 1
        elif tag in self.BLOCKS and self._stack and self._stack[-1][0] == tag:
            t, parts, has_child = self._stack.pop()
            text = " ".join("".join(parts).split())
            if text:
                self.blocks.append((t, text, not has_child[0]))
            if self._stack:
                self._stack[-1][1].append(" " + text + " ")
                self._stack[-1][2][0] = True

    def handle_data(self, data: str) -> None:
        if not self._skip and self._stack:
            self._stack[-1][1].append(data)


LIST_ITEM_RE = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+")
TABLE_SEP_RE = re.compile(r"^\s*\|?\s*:?-{3,}")


def markdown_blocks(text: str) -> list[tuple[str, str, bool]]:
    """Split Markdown into checkable blocks: (kind, text, is_leaf).

    kinds: h (heading), p (paragraph), li (list item), th (table header row),
    td (table body row). Fenced code and HTML comments are skipped.
    """
    text = re.sub(r"<!--[\s\S]*?-->", "", text)
    text = re.sub(r"```[\s\S]*?```", "", text)
    blocks: list[tuple[str, str, bool]] = []
    para: list[str] = []
    kind = "p"
    in_table = False

    def flush() -> None:
        nonlocal para
        if para:
            blocks.append((kind, " ".join(" ".join(para).split()), True))
        para = []

    for raw in text.splitlines():
        line = raw.rstrip()
        stripped = line.strip()
        if not stripped:
            flush()
            in_table = False
            continue
        if stripped.startswith("#"):
            flush()
            blocks.append(("h", stripped.lstrip("#").strip(), True))
            continue
        if stripped.startswith("|"):
            flush()
            if TABLE_SEP_RE.match(stripped):
                continue
            cells = " ".join(c.strip() for c in stripped.strip("|").split("|"))
            blocks.append(("td" if in_table else "th", cells, True))
            in_table = True
            continue
        if LIST_ITEM_RE.match(line):
            flush()
            kind = "li"
            para = [LIST_ITEM_RE.sub("", line)]
            continue
        if para and kind == "li" and raw.startswith((" ", "\t")):
            para.append(stripped)
            continue
        if para and kind == "li":
            flush()
        kind = "p"
        para.append(stripped.lstrip("> "))
    flush()
    return blocks


def _load_json(path: str, errors: list[str]) -> object | None:
    try:
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    except FileNotFoundError:
        errors.append(f"missing file: {os.path.basename(path)}")
    except json.JSONDecodeError as exc:
        errors.append(f"{os.path.basename(path)} is not valid JSON: {exc}")
    return None


def _numbers(text: str) -> list[float]:
    out = []
    for raw in NUMBER_RE.findall(text):
        try:
            out.append(float(raw.replace(",", "")))
        except ValueError:
            pass
    return out


def _leaf_numbers(obj: object) -> Iterable[float]:
    if isinstance(obj, bool):
        return
    if isinstance(obj, (int, float)):
        yield float(obj)
    elif isinstance(obj, dict):
        for v in obj.values():
            yield from _leaf_numbers(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from _leaf_numbers(v)


def _matches_any(value: float, candidates: list[float]) -> bool:
    for c in candidates:
        for scale in (1, 100, 0.01, 1000, 0.001, 1e6, 1e-6):  # percent, k, M renderings
            target = c * scale
            if abs(value - target) <= max(0.015 * abs(target), 0.01):
                return True
    return False


def check(directory: str) -> int:
    errors: list[str] = []
    warnings: list[str] = []

    # 1. Evidence register
    evidence = _load_json(os.path.join(directory, "evidence.json"), errors) or {}
    sources = {s.get("id"): s for s in evidence.get("sources", []) if isinstance(s, dict)} \
        if isinstance(evidence, dict) else {}
    assumptions = {a.get("id"): a for a in evidence.get("assumptions", []) if isinstance(a, dict)} \
        if isinstance(evidence, dict) else {}
    for sid, s in sources.items():
        if not isinstance(sid, str) or not SOURCE_ID_RE.match(sid):
            errors.append(f"evidence.json: bad source id {sid!r} (use S1, S2, ...)")
        for key in ("type", "ref"):
            if not s.get(key):
                errors.append(f"evidence.json: source {sid} missing '{key}'")
        if s.get("type") == "web" and not s.get("accessed"):
            warnings.append(f"evidence.json: web source {sid} has no 'accessed' date")
    for aid in assumptions:
        if not isinstance(aid, str) or not ASSUMPTION_ID_RE.match(aid):
            errors.append(f"evidence.json: bad assumption id {aid!r} (use A1, A2, ...)")

    # 2. Calculation ledger
    ledger: dict[str, dict] = {}
    ledger_path = os.path.join(directory, "calc-ledger.jsonl")
    if os.path.exists(ledger_path):
        with open(ledger_path, encoding="utf-8") as fh:
            for n, line in enumerate(fh, 1):
                if not line.strip():
                    continue
                try:
                    rec = json.loads(line)
                    ledger[rec["id"]] = rec
                except (json.JSONDecodeError, KeyError):
                    errors.append(f"calc-ledger.jsonl line {n} is malformed")
    for rec in ledger.values():
        for b in rec.get("basis", []):
            if b not in sources and b not in assumptions:
                warnings.append(f"calculation {rec['id']} has basis {b} not in evidence.json")

    # 3. Workstream handoffs
    statuses: dict[str, str] = {}
    for path in sorted(glob.glob(os.path.join(directory, "workstreams", "*.json"))):
        name = os.path.basename(path)
        ws = _load_json(path, errors)
        if not isinstance(ws, dict):
            continue
        errors.extend(validate_handoff(ws, name, sources, assumptions, ledger))
        statuses[name] = str(ws.get("status"))
    if not statuses:
        errors.append("no workstream handoffs found in workstreams/*.json")

    # 4. Executive brief (Markdown document; legacy HTML briefs still validate)
    md_path = os.path.join(directory, "executive-brief.md")
    html_path = os.path.join(directory, "executive-brief.html")
    brief_path = md_path if os.path.exists(md_path) or not os.path.exists(html_path) else html_path
    brief_name = os.path.basename(brief_path)
    if not os.path.exists(brief_path):
        errors.append("missing file: executive-brief.md")
    else:
        with open(brief_path, encoding="utf-8") as fh:
            raw = fh.read()
        if "{{" in raw:
            errors.append(f"{brief_name} still contains {{{{placeholders}}}}")
        if brief_path.endswith(".html"):
            parser = _BlockText()
            parser.feed(raw)
            blocks = parser.blocks
            full_text = html.unescape(re.sub(r"<[^>]+>", " ", re.sub(
                r"<(style|script)[\s\S]*?</\1>", " ", raw)))
        else:
            blocks = markdown_blocks(raw)
            full_text = re.sub(r"<!--[\s\S]*?-->", "", raw)
        required = REQUIRED_BRIEF_SECTIONS + ([] if brief_path.endswith(".html") else MD_ONLY_SECTIONS)
        for section in required:
            if section.lower() not in full_text.lower():
                errors.append(f"{brief_name}: missing section '{section}'")
        if not DISCLAIMER_RE.search(full_text):
            errors.append(f"{brief_name}: decision-support disclaimer missing")
        if not re.search(r"\b(High|Medium|Low)\b", full_text):
            errors.append(f"{brief_name}: overall confidence level missing")
        for label, value in find_pii(full_text):
            errors.append(f"{brief_name}: possible {label} found ({value[:4]}...); redact it")
        for m in OVERCLAIM_RE.finditer(full_text):
            warnings.append(f"{brief_name}: overclaiming language '{m.group(0)}'")
        if any(s == "INSUFFICIENT_DATA" for s in statuses.values()) and \
                "insufficient" not in full_text.lower():
            errors.append("a workstream returned INSUFFICIENT_DATA but the brief does not "
                          "disclose it under Data gaps and limitations")

        for tag, text, is_leaf in blocks:
            # A block containing nested blocks repeats their text; only check leaves.
            if tag in ("h", "h1", "h2", "h3", "summary", "th") or not is_leaf:
                continue
            errors.extend(f"brief: {e}" for e in
                          _check_tags(text, sources, assumptions, ledger, require_tag=False))
            if tag != "td" and SIGNIFICANT_NUMBER_RE.search(text) and not TAG_RE.search(text):
                warnings.append(f"brief: numeric claim without a source tag: \"{text[:90]}\"")

    # 5. Workpapers
    wp_path = os.path.join(directory, "workpapers.md")
    if not os.path.exists(wp_path):
        errors.append("missing file: workpapers.md")
    else:
        with open(wp_path, encoding="utf-8") as fh:
            wp = fh.read()
        if "{{" in wp:
            errors.append("workpapers.md still contains {{placeholders}}")
        for label, value in find_pii(wp):
            errors.append(f"workpapers.md: possible {label} found ({value[:4]}...); redact it")
        for line in wp.splitlines():
            for e in _check_tags(line, sources, assumptions, ledger, require_tag=False):
                warnings.append(f"workpapers: {e}")

    report = {
        "ok": not errors,
        "errors": errors,
        "warnings": warnings,
        "stats": {
            "sources": len(sources), "assumptions": len(assumptions),
            "calculations": len(ledger), "workstreams": statuses,
        },
    }
    return _emit(report, 0 if not errors else 1)


def validate_handoff(ws: dict, name: str, sources: dict, assumptions: dict, ledger: dict) -> list[str]:
    """Validate one consultant JSON handoff. Returns a list of error strings."""
    errors: list[str] = []
    for key, typ in WORKSTREAM_REQUIRED.items():
        if key not in ws:
            errors.append(f"{name}: missing '{key}'")
        elif not isinstance(ws[key], typ):
            errors.append(f"{name}: '{key}' has wrong type")
    status = ws.get("status")
    if status not in ("OK", "INSUFFICIENT_DATA"):
        errors.append(f"{name}: status must be OK or INSUFFICIENT_DATA")
    if status == "INSUFFICIENT_DATA" and not ws.get("missing_data"):
        errors.append(f"{name}: INSUFFICIENT_DATA requires a non-empty missing_data list")
    if ws.get("confidence") not in ("High", "Medium", "Low"):
        errors.append(f"{name}: confidence must be High, Medium or Low")
    for opt, crit in (ws.get("scores") or {}).items():
        for c, v in (crit or {}).items():
            if v is not None and (isinstance(v, bool) or not isinstance(v, int) or not 1 <= v <= 5):
                errors.append(f"{name}: score {opt}/{c} must be an integer 1-5 or null")
    for cid in ws.get("calc_ids") or []:
        if cid not in ledger:
            errors.append(f"{name}: calc id {cid} not found in calc-ledger.jsonl")
    for idx, claim in enumerate(ws.get("claims") or []):
        if not isinstance(claim, dict) or "text" not in claim or "tag" not in claim:
            errors.append(f"{name}: claim {idx} needs 'text' and 'tag'")
            continue
        errors.extend(f"{name}: {e}" for e in
                      _check_tags(f"{claim['tag']} {claim['text']}", sources, assumptions, ledger,
                                  require_tag=True))
    return errors


def load_registers(directory: str, errors: list[str]) -> tuple[dict, dict, dict]:
    """Load (sources, assumptions, ledger) from an engagement folder."""
    evidence = _load_json(os.path.join(directory, "evidence.json"), errors) or {}
    if not isinstance(evidence, dict):
        evidence = {}
    sources = {s.get("id"): s for s in evidence.get("sources", []) if isinstance(s, dict)}
    assumptions = {a.get("id"): a for a in evidence.get("assumptions", []) if isinstance(a, dict)}
    ledger: dict[str, dict] = {}
    path = os.path.join(directory, "calc-ledger.jsonl")
    if os.path.exists(path):
        with open(path, encoding="utf-8") as fh:
            for n, line in enumerate(fh, 1):
                if not line.strip():
                    continue
                try:
                    rec = json.loads(line)
                    ledger[rec["id"]] = rec
                except (json.JSONDecodeError, KeyError):
                    errors.append(f"calc-ledger.jsonl line {n} is malformed")
    return sources, assumptions, ledger


JSON_FENCE_RE = re.compile(r"```json\s*\n(.*?)\n```", re.S)
SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9\-]{1,60}$")
NEW_ID_RE = re.compile(r"\bNEW-(\d+)\b")


def submit(directory: str, slug: str, text: str) -> int:
    """Store a consultant's report + JSON handoff after validating it.

    Lets tool-restricted agents hand in work without a Write tool: the only
    files they can create are ENG/workstreams/<slug>.md and .json.
    """
    if not SLUG_RE.match(slug):
        return _emit({"ok": False, "errors": ["slug must be lowercase letters, digits and hyphens"]}, 1)
    errors: list[str] = []
    sources, assumptions, ledger = load_registers(directory, errors)
    blocks = JSON_FENCE_RE.findall(text)
    if not blocks:
        return _emit({"ok": False, "errors": ["no ```json handoff block found at the end of the report"]}, 1)
    try:
        ws = json.loads(blocks[-1])
    except json.JSONDecodeError as exc:
        return _emit({"ok": False, "errors": [f"handoff is not valid JSON: {exc}"]}, 1)
    if not isinstance(ws, dict):
        return _emit({"ok": False, "errors": ["handoff must be a JSON object"]}, 1)
    # NEW-# assumptions declared in this handoff count as resolvable until promoted.
    local = dict(assumptions)
    for a in ws.get("assumptions") or []:
        if isinstance(a, dict) and isinstance(a.get("id"), str):
            local[a["id"]] = a
    errors += validate_handoff(ws, slug, sources, local, ledger)
    for label, value in find_pii(text):
        errors.append(f"possible {label} in report ({value[:4]}...); remove it")
    if errors:
        return _emit({"ok": False, "errors": errors,
                      "action": "fix these issues and submit again; nothing was saved"}, 1)
    out_dir = os.path.join(directory, "workstreams")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, slug + ".md"), "w", encoding="utf-8") as fh:
        fh.write(text)
    with open(os.path.join(out_dir, slug + ".json"), "w", encoding="utf-8") as fh:
        json.dump(ws, fh, indent=2)
    return _emit({"ok": True, "saved": [f"workstreams/{slug}.md", f"workstreams/{slug}.json"],
                  "claims": len(ws.get("claims") or []), "status": ws.get("status")}, 0)


def promote(directory: str) -> int:
    """Give every NEW-# assumption in the handoffs a global A# ID.

    Updates evidence.json and rewrites NEW-# references in each workstream's
    .json and .md, so IDs from different consultants never collide.
    """
    errors: list[str] = []
    ev_path = os.path.join(directory, "evidence.json")
    evidence = _load_json(ev_path, errors)
    if not isinstance(evidence, dict):
        return _emit({"ok": False, "errors": errors or ["evidence.json invalid"]}, 1)
    evidence.setdefault("assumptions", [])
    used = [int(a["id"][1:]) for a in evidence["assumptions"]
            if isinstance(a.get("id"), str) and ASSUMPTION_ID_RE.match(a["id"])]
    next_id = max(used, default=0) + 1
    mapping: dict[str, dict[str, str]] = {}
    for path in sorted(glob.glob(os.path.join(directory, "workstreams", "*.json"))):
        slug = os.path.splitext(os.path.basename(path))[0]
        ws = _load_json(path, errors)
        if not isinstance(ws, dict):
            continue
        local: dict[str, str] = {}
        for a in ws.get("assumptions") or []:
            if isinstance(a, dict) and isinstance(a.get("id"), str) and NEW_ID_RE.fullmatch(a["id"]):
                aid = f"A{next_id}"
                next_id += 1
                local[a["id"]] = aid
                evidence["assumptions"].append({
                    "id": aid, "text": a.get("text", ""),
                    "impact_if_wrong": a.get("impact_if_wrong", ""), "raised_by": ws.get("role", slug)})
        if not local:
            continue
        mapping[slug] = local

        def swap(m: re.Match[str], local: dict[str, str] = local) -> str:
            return local.get(m.group(0), m.group(0))
        for ext in (".json", ".md"):
            fpath = os.path.join(directory, "workstreams", slug + ext)
            if os.path.exists(fpath):
                with open(fpath, encoding="utf-8") as fh:
                    content = fh.read()
                with open(fpath, "w", encoding="utf-8") as fh:
                    fh.write(NEW_ID_RE.sub(swap, content))
    if errors:
        return _emit({"ok": False, "errors": errors}, 1)
    # Rewrite NEW-# IDs in ledger "basis" fields of calculations run by that consultant (--by).
    ledger_path = os.path.join(directory, "calc-ledger.jsonl")
    if os.path.exists(ledger_path) and mapping:
        with open(ledger_path, encoding="utf-8") as fh:
            lines = fh.readlines()
        out = []
        for line in lines:
            try:
                rec = json.loads(line)
            except json.JSONDecodeError:
                out.append(line)
                continue
            local_map = mapping.get(rec.get("by") or "", {})
            if local_map and rec.get("basis"):
                rec["basis"] = [local_map.get(b, b) for b in rec["basis"]]
                line = json.dumps(rec, sort_keys=True) + "\n"
            out.append(line)
        with open(ledger_path, "w", encoding="utf-8") as fh:
            fh.writelines(out)
    with open(ev_path, "w", encoding="utf-8") as fh:
        json.dump(evidence, fh, indent=2)
    return _emit({"ok": True, "mapping": mapping, "assumptions_total": len(evidence["assumptions"])}, 0)


def _brief_value(value: object) -> str:
    """Render a calculation result compactly for the ledger summary."""
    if isinstance(value, float):
        return f"{value:,.4g}" if abs(value) < 1000 else f"{value:,.0f}"
    if isinstance(value, bool) or value is None:
        return str(value)
    if isinstance(value, int):
        return f"{value:,}"
    if isinstance(value, dict):
        items = list(value.items())[:6]
        more = ", ..." if len(value) > 6 else ""
        return "{" + ", ".join(f"{k}: {_brief_value(v)}" for k, v in items) + more + "}"
    if isinstance(value, list):
        return "[" + ", ".join(_brief_value(v) for v in value[:6]) + (", ..." if len(value) > 6 else "") + "]"
    return str(value)


def ledger_summary(directory: str) -> int:
    """Print the calculation ledger as Markdown for the workpapers (never hand-written)."""
    errors: list[str] = []
    _sources, _assumptions, ledger = load_registers(directory, errors)
    if errors:
        return _emit({"ok": False, "errors": errors}, 1)
    lines = []
    for cid, rec in ledger.items():
        result = rec.get("result") or {}
        key = {k: v for k, v in result.items() if k not in ("warnings", "series", "combined_scores",
                                                             "normalized_weights", "tornado")} \
            if isinstance(result, dict) else result
        if isinstance(key, dict) and len(key) == 1:
            key = next(iter(key.values()))
        by = f" ({rec['by']})" if rec.get("by") else ""
        label = rec.get("label") or rec.get("op")
        lines.append(f"- {cid}{by}: {label}: {_brief_value(key)}")
    print("\n".join(lines) if lines else "- No calculations recorded.")
    return 0


def _check_tags(text: str, sources: dict, assumptions: dict, ledger: dict,
                require_tag: bool) -> list[str]:
    """Check every claim tag in one block of text (a paragraph, list item or claim).

    Evidence is pooled across all tags in the block: a number is explained if it
    appears in any cited source/assumption or any cited calculation.
    """
    problems: list[str] = []
    tags = list(TAG_RE.finditer(text))
    if require_tag and not tags:
        return [f"untagged claim: \"{text[:80]}\""]
    snippet = text[:80]
    restated: list[float] = []
    computed: list[float] = []
    calc_ids: list[str] = []
    has_e = False
    for m in tags:
        kind, refs = m.group(1), m.group(2)
        ids = [r.strip() for r in refs.split(",")] if refs else []
        if kind == "F" and not ids:
            problems.append(f"[F] without a source id: \"{snippet}\"")
        if kind == "A" and not ids:
            problems.append(f"[A] without an assumption id: \"{snippet}\"")
        has_e = has_e or kind == "E"
        for i in ids:
            if CALC_ID_RE.match(i):
                if kind != "E":
                    problems.append(f"[{kind}:{i}] calc IDs belong in [E:...] tags: \"{snippet}\"")
                elif i not in ledger:
                    problems.append(f"[E:{i}] cites a calculation not in the ledger: \"{snippet}\"")
                else:
                    calc_ids.append(i)
                    rec = ledger[i]
                    computed += list(_leaf_numbers(rec.get("result"))) + list(_leaf_numbers(rec.get("inputs")))
                continue
            if kind == "F" and i not in sources:
                problems.append(f"[F:{i}] cites a source not in evidence.json: \"{snippet}\"")
                continue
            if kind == "A" and i not in assumptions:
                problems.append(f"[A:{i}] cites an assumption not in evidence.json: \"{snippet}\"")
                continue
            if kind == "E" and i not in sources and i not in assumptions:
                problems.append(f"[E:{i}] unknown reference: \"{snippet}\"")
                continue
            ref = sources.get(i) or assumptions.get(i)
            if isinstance(ref, dict):
                restated += _numbers(json.dumps(ref)) + list(_leaf_numbers(ref))
    if has_e:
        body = LIST_MARKER_RE.sub("", TAG_RE.sub("", text))
        nums = [n for n in _numbers(body) if abs(n) >= 2]
        unexplained = [n for n in nums if not _matches_any(n, restated)]
        if unexplained and not calc_ids:
            problems.append(f"[E] with numbers but no calc id (Zero LLM Math): \"{snippet}\"")
        elif unexplained and computed and not any(_matches_any(n, computed) for n in unexplained):
            problems.append(f"numbers do not match calculation {','.join(calc_ids)}: \"{snippet}\"")
    return problems


# --------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------


def _emit(obj: dict, code: int) -> int:
    print(json.dumps(obj, indent=2))
    return code


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__)
        return 2
    cmd, rest = argv[0], argv[1:]
    if cmd == "redact":
        if rest:
            with open(rest[0], encoding="utf-8") as fh:
                text = fh.read()
        else:
            text = sys.stdin.read()
        cleaned, counts = redact(text)
        sys.stdout.write(cleaned)
        sys.stderr.write(json.dumps({"redactions": counts}) + "\n")
        return 0
    if cmd == "budget" and rest:
        directory, mode, agents, fix, status = rest[0], None, 0, False, False
        it = iter(rest[1:])
        for arg in it:
            if arg == "--mode":
                mode = next(it, None)
            elif arg == "--agents":
                agents = int(next(it, "0"))
            elif arg == "--fix-loop":
                fix = True
            elif arg == "--status":
                status = True
        return budget(directory, mode, agents, fix, status)
    if cmd == "check" and rest:
        return check(rest[0])
    if cmd == "submit" and len(rest) == 2:
        return submit(rest[0], rest[1], sys.stdin.read())
    if cmd == "promote" and rest:
        return promote(rest[0])
    if cmd == "ledger" and rest:
        return ledger_summary(rest[0])
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
