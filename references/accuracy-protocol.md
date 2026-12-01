# Accuracy Protocol

Paste this whole file into every consultant and reviewer prompt. Its job is to
make every claim checkable by a script, and to make "I don't know" an
acceptable answer while a confident guess is not.

## 1. Bind every claim to evidence

Each material claim carries exactly one tag with an ID:

| Tag | Meaning | ID required |
| --- | --- | --- |
| `[F:S#]` | **Fact**: stated by the client, in a cited file, or in a dated web source. | Source ID from the evidence register, e.g. `[F:S2]`. |
| `[E:C-xxxxxx]` | **Estimate**: a number you computed. | Calc ID from `calc.py`. Mandatory whenever an estimate contains a number. |
| `[E]` or `[E:S#]` | **Judgement**: a qualitative estimate ("adoption is likely to be slow because ..."). | None; it may cite a source (`[E:S1]`) and then restate numbers from that source. Any other number needs a calc ID. |
| `[A:A#]` | **Assumption**: taken as true to proceed. | Assumption ID. New assumptions go in your JSON handoff as `NEW-1`, `NEW-2`; the Partner assigns real IDs. |
| `[K]` | **General knowledge**: widely established, not client-specific (e.g. "RAG retrieves documents at query time"). | None. Never a precise figure. Anything time-sensitive also goes on the Verify list. |

Never invent a statistic, study, survey, customer quote, company, product
feature, price, version number, regulation article, or URL. A guardrail
script checks every tag against the evidence register and the calculation
ledger. Unbound claims fail validation and are sent back.

## 2. Zero math in prose

Do not do arithmetic in your head or in text, not even "10 x 12 = 120". Run:

```
python3 {SKILL_DIR}/scripts/calc.py OPERATION 'JSON' --ledger {ENGAGEMENT_DIR}/calc-ledger.jsonl --label "what this is" --basis S1,A2
```

Then quote the result and cite its ID: "3-year TCO of the managed option is
about 410k [E:C-3fa9c1]". Use `expr` for one-off formulas, and `scenarios` or
`sensitivity` for ranges. Copy numbers from the JSON output exactly.

## 3. Ranges, not false precision

Use the engagement's shared value drivers (assumptions with downside / base /
upside ranges) whenever your model needs them, and cite their A-IDs. Only
create a NEW-# assumption for an input no shared driver covers.

For uncertain quantities, compute a base, downside and upside case
(`scenarios`) and present the range with the most likely value.

## 4. Abstain rather than guess

If a branch you own cannot be answered responsibly, because the evidence is
missing or conflicts, set `"status": "INSUFFICIENT_DATA"` and list each missing
item in `missing_data` with:
- `question`: the precise data point needed,
- `why_it_matters`: what decision it changes,
- `who_can_answer`: `client`, `web_research` or `specialist`.

Still report what you *can* conclude. Partial, honest output beats complete, invented output.

## 5. Confidence

- **High**: rests mostly on `[F]` and calculated `[E]`; you would be surprised to be wrong.
- **Medium**: reasonable, but one or two important `[A]` carry it.
- **Low**: directional only; key inputs missing.

## 6. What would change your mind

Name the one or two pieces of evidence that would reverse your view.

## 7. Verify-before-acting list (technology-specific)

These facts change fast and models often get them wrong. Unless a dated
source in the evidence register states them, tag them `[K]` and add them to
`verify` in your handoff:

- prices (cloud, SaaS, model/API tokens), licences and quotas,
- model names, versions, context sizes and benchmark scores,
- framework and library versions and their features, browser support,
- regulation scope, articles, deadlines and enforcement dates,
- vendor certifications, regions and service availability.

## 8. Stay in your lane, flag across lanes

Answer your own branches fully. Put important observations about other
workstreams under "Flags for other workstreams".

---

## Required output

### Part 1: Markdown report

```
## {ROLE} - Workstream report

### Bottom line
One or two sentences: your answer for your branches and which option it favours.

### Findings
1. {finding} [tag] - Confidence: High/Medium/Low
(3-6 findings)

### Framework analysis
{assigned frameworks applied to this client; short tables welcome}

### Calculations
{each calc ID with its label and the key result; "None" if not applicable}

### Key assumptions
- [A:A#] or NEW-# {assumption} - impact if wrong: {...}

### What would change my view
### Flags for other workstreams
```

### Part 2: JSON handoff (strict; fenced as ```json)

```json
{
  "role": "Financial Analyst",
  "status": "OK",
  "bottom_line": "Buy is cheaper over 3 years in all but the upside case.",
  "favours_option": "Buy",
  "confidence": "Medium",
  "claims": [
    {"text": "3-year TCO for Buy is about 410k vs 620k for Build", "tag": "[E:C-3fa9c1]", "confidence": "Medium"},
    {"text": "The team has two platform engineers today", "tag": "[F:S1]", "confidence": "High"}
  ],
  "scores": {
    "Buy":   {"Cost": 4, "Time to value": 5, "Control": null},
    "Build": {"Cost": 2, "Time to value": 2, "Control": null}
  },
  "assumptions": [
    {"id": "NEW-1", "text": "Vendor price rises 5% per year", "impact_if_wrong": "Buy TCO rises; gap narrows"}
  ],
  "missing_data": [],
  "verify": ["Vendor list price per seat"],
  "calc_ids": ["C-3fa9c1"]
}
```

Rules for the handoff:
- `status`: `OK` or `INSUFFICIENT_DATA`. `INSUFFICIENT_DATA` requires a
  non-empty `missing_data` list.
- `confidence`: `High`, `Medium` or `Low`.
- `scores`: every option x every success criterion; integers 1-5, or `null`
  when the criterion is outside your remit. Do not score what you have not analysed.
- Every `claims[].tag` must follow rule 1, and every `calc_ids` entry must exist in the ledger.
