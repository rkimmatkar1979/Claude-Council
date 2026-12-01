## Strategy & Value Lead - Workstream report

### Bottom line
The value case is real but modest: the base case is about 7,200 agent hours a year, worth roughly EUR 274k gross, against a EUR 400k year-one budget. An in-house RAG assistant is a commodity capability to buy first, not a differentiator to own. This favours Hybrid (the starting hypothesis holds), on the condition that the pilot proves the value.

### Findings
1. Baseline: 40,000 tickets at 9 min is 6,000 handling hours a month [E:C-a41f75]. That is about EUR 2.74M a year of handling cost [E:C-a777c3]. Both rest on client figures [F:S1]. - Confidence: High
2. The value tree depends on two unknowns: the share of tickets an assistant can help with (A20) and the handling-time cut on those tickets (A21). The client gave neither [F:S1]. Scenarios: downside 30% of tickets 10% faster; base 50% and 20%; upside 65% and 30%. Hours saved a year: 2,160 / 7,200 / 14,040 [E:C-a69118]. Gross labour value a year: EUR 82k / 274k / 534k [E:C-95797a]. Blended AHT: 8.73 / 8.1 / 7.25 min [E:C-1b4c08]. - Confidence: Low
3. Only the upside case clearly exceeds the EUR 400k year-one envelope in annual value [E:C-95797a]. The Financial Analyst should test payback against 3-year TCO. - Confidence: Medium
4. Savings are capacity released, not cash, unless the client decides on headcount or overtime. Answer consistency is a stated objective [F:S1] but cannot be quantified here. [E] - Confidence: Medium
5. Strategy (Q5): a support RAG assistant over policy PDFs is a commodity, not a source of advantage [E]. It is agent-facing in phase one [A:A3], vendor copilots exist [K], and two ML engineers is a thin base to compete on tooling [F:S1]. Policy content quality and evaluation data are the durable assets. - Confidence: Medium
6. Waiting costs little strategically but forgoes a year of benefit (base about EUR 274k [E:C-95797a]). - Confidence: Medium

### Framework analysis
Jobs-to-be-Done (hypotheses from [K]): policy lookup (high fit), consistent reply drafting (high fit), claims-status questions (low fit, needs system data), complaints and vulnerable customers (excluded). A20 should be the share of tickets in the first two jobs. Where-to-play: agent assist only. How-to-win: content quality and an evaluation set, not owning a model or pipeline.

### Calculations
- C-a41f75: baseline hours a month, 6,000
- C-a777c3: baseline annual cost, EUR 2.736M
- C-95797a: annual value, EUR 82k / 274k / 534k
- C-a69118: hours saved a year, 2,160 / 7,200 / 14,040
- C-1b4c08: blended AHT, 8.73 / 8.1 / 7.25 min

### Key assumptions
- A20: 30-65% of tickets answerable from policy documents (base 50%) - impact if wrong: value scales almost linearly.
- A21: handling time on helped tickets falls 10-30% (base 20%) - impact if wrong: same.
- A22: freed capacity valued at the loaded rate - impact if wrong: cashable value lower.
- [A:A3] agent-facing only.

### What would change my view
- A ticket sample showing under 30% policy-answerable tickets would weaken every active option and favour Wait.
- Evidence of customer-facing or multi-product use would raise the case for owning the build.

### Flags for other workstreams
- Financial Analyst: value is about EUR 82k to 534k a year; check payback against the EUR 400k budget.
- Risk: answer accuracy on coverage questions is the main exposure.
- AI Advisory: the pilot needs a baseline AHT measurement and a holdout group.

```json
{
  "role": "Strategy & Value Lead",
  "status": "OK",
  "bottom_line": "Value case is real but modest (base about 7,200 hours or EUR 274k a year gross); in-house RAG is a commodity, so buy-then-decide (Hybrid) is favoured, subject to pilot evidence.",
  "favours_option": "Hybrid",
  "confidence": "Low",
  "claims": [
    {"text": "Baseline handling is 6,000 hours a month at 40,000 tickets and 9 min AHT", "tag": "[E:C-a41f75]", "confidence": "High"},
    {"text": "Baseline annual handling cost is about EUR 2.74M", "tag": "[E:C-a777c3]", "confidence": "High"},
    {"text": "Annual agent hours saved range 2,160 (downside), 7,200 (base), 14,040 (upside)", "tag": "[E:C-a69118]", "confidence": "Low"},
    {"text": "Gross annual labour value ranges EUR 82k, 274k, 534k across scenarios", "tag": "[E:C-95797a]", "confidence": "Low"},
    {"text": "Blended AHT falls to 8.73, 8.1 or 7.25 minutes across scenarios", "tag": "[E:C-1b4c08]", "confidence": "Low"},
    {"text": "Client has 45 agents, 40,000 tickets a month, 9 min AHT, EUR 38/h, about 3,000 PDFs, two ML engineers", "tag": "[F:S1]", "confidence": "High"},
    {"text": "Phase one is agent-facing, which limits value and risk exposure", "tag": "[A:A3]", "confidence": "Medium"},
    {"text": "An in-house RAG assistant over policy PDFs is a commodity capability, not a differentiator; content quality and eval data are the durable assets", "tag": "[E]", "confidence": "Medium"},
    {"text": "Savings are released capacity, not cash, unless the client decides on headcount or overtime", "tag": "[E]", "confidence": "Medium"},
    {"text": "Vendor support copilots exist in the market", "tag": "[K]", "confidence": "Medium"}
  ],
  "scores": {
    "Build":  {"Value": 3, "Speed": null, "Cost": null, "Risk & compliance": null, "Control": 4},
    "Buy":    {"Value": 4, "Speed": null, "Cost": null, "Risk & compliance": null, "Control": 2},
    "Wait":   {"Value": 1, "Speed": null, "Cost": null, "Risk & compliance": null, "Control": 2},
    "Hybrid": {"Value": 4, "Speed": null, "Cost": null, "Risk & compliance": null, "Control": 3}
  },
  "assumptions": [
    {"id": "A20", "text": "30-65% of tickets (base 50%) are answerable or assistable from policy documents", "impact_if_wrong": "Value scales roughly linearly; below 30% weakens all active options"},
    {"id": "A21", "text": "Handling time on assisted tickets falls 10-30% (base 20%)", "impact_if_wrong": "Value scales linearly; pilot must measure it"},
    {"id": "A22", "text": "Freed agent capacity is valued at the EUR 38/h loaded rate", "impact_if_wrong": "Cashable value could be lower than gross value"}
  ],
  "missing_data": [
    {"question": "Ticket-type split and the share answerable from policy documents (sample of recent tickets)", "why_it_matters": "Sets the value driver A20 and hence whether any option clears the EUR 400k budget", "who_can_answer": "client"},
    {"question": "Whether freed capacity will be cashed (headcount, overtime, attrition) or redeployed", "why_it_matters": "Determines if gross value converts to cash and how payback is measured", "who_can_answer": "client"}
  ],
  "verify": ["Which vendor support copilots exist and their policy-document grounding features"],
  "calc_ids": ["C-a41f75", "C-a777c3", "C-95797a", "C-a69118", "C-1b4c08"]
}
```
