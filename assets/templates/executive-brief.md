<!--
  Consulting Council - executive brief template (Markdown).
  Replace every placeholder in double curly braces, then delete this comment.
  Keep it short: the brief is for a busy reader; detail lives in workpapers.md.
  Every number carries a tag: [F:S#], [E:C-xxxxxx], [A:A#] or [K].
  Validate with: python3 scripts/guardrails.py check ENGAGEMENT_DIR
-->
# {{KEY_QUESTION}}

**Executive brief** · {{SECTOR}} · {{DECISION_TYPE}} · Practices: {{PRACTICES}} · {{MODE}} · {{DATE}}
**Overall confidence: {{CONFIDENCE}}**

## Governing thought

{{GOVERNING_THOUGHT}}

## Recommendation

{{RECOMMENDATION}}

## Do this first

{{FIRST_ACTION}}

## Why: three key arguments

1. {{ARGUMENT_1}}
2. {{ARGUMENT_2}}
3. {{ARGUMENT_3}}

## Cash vs capacity

<!-- Separate money that actually moves (cash) from time freed up (capacity).
     Capacity only becomes cash if it turns into billable hours, avoided hires or
     lower overtime. Include the adoption ramp. Write "Not applicable" if the
     decision has no time-saving value. -->
{{CASH_VS_CAPACITY}}

## Options scoring

{{SCORING_TABLE}}

{{SCORING_NOTE}}

## Risks and mitigations

| Risk | Likelihood / impact | Mitigation | Early warning |
| --- | --- | --- | --- |
{{RISK_ROWS}}

## Assumptions to validate

| Assumption | Cheapest test | Kill criterion |
| --- | --- | --- |
{{ASSUMPTION_ROWS}}

## 30 / 60 / 90-day plan

| Period | Actions (owner) | Output |
| --- | --- | --- |
{{PLAN_ROWS}}

## Where the team disagreed

{{DISAGREEMENTS}}

## Red Team challenges

{{RED_TEAM}}

## Verify before acting

{{VERIFY_LIST}}

## Data gaps and limitations

{{DATA_GAPS}}

## What would change this recommendation

{{CHANGE_TRIGGERS}}

{{REFERRALS}}

## Evidence register

{{EVIDENCE}}

Guardrail check: {{VALIDATOR_RESULT}}

---

*Decision support, not legal, tax, medical, security-assessment or investment
advice. Claim tags: F = fact with a source ID (S#), E = estimate (C- IDs come
from the calculation ledger), A = assumption (A#), K = general knowledge. Full
detail: workpapers.md in this folder.*
