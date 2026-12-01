## Financial Analyst - Workstream report

### Bottom line
On the client's numbers the prize is real but modest: steady-state value is about EUR 110k / 219k / 410k per year (downside/base/upside) [E:C-c9ddfd]. Whether any option pays back depends on the share of handling time saved and on vendor and build prices, which I do not know. Hybrid carries the least capital at risk and the only year-one cost comfortably inside EUR 400k in every scenario, so I favour Hybrid. Confidence is Low because every cost input is a modelled assumption.

### Findings
1. Baseline handling cost is EUR 2.736M per year (40,000 tickets x 12 x 9 min at EUR 38/h) [E:C-f82ca8], from client facts [F:S1]. Confidence: High.
2. Value of time saved is EUR 109k (4% net saving), 219k (8%) and 410k (15%) per year [E:C-c9ddfd]. The percentages are my assumption (A4). This is freed capacity, not cash, unless agents are redeployed or hiring slows (A10). Confidence: Low.
3. Year-one cost against the EUR 400k budget [F:S1], treating it as covering one-off and run costs [A:A2]:
   - Build: EUR 270k / 370k / 580k (upside/base/downside) [E:C-e6218b]. It exceeds budget in the downside and has only EUR 30k headroom in base [E:C-521f0c].
   - Buy: EUR 160k / 240k / 360k [E:C-ab9d56]. It fits in all three cases.
   - Hybrid pilot: EUR 95k / 140k / 200k [E:C-52b0c9]. It fits in all three cases.
   - Wait: zero.
   Confidence: Low (A5 to A8).
4. 3-year TCO (EUR, upside / base / downside) [E:C-e1beff] [E:C-00298d] [E:C-b93120]:

| Option | Upside | Base | Downside |
|---|---|---|---|
| Build | 450k | 610k | 940k |
| Buy | 400k | 600k | 880k |
| Hybrid | 335k | 500k | 720k |
| Wait | 0 | 0 | 0 |

   Build and Buy are close in base, so cost does not separate them. Hybrid is cheaper only because the model assumes it never scales beyond the pilot until year 2 (A8). Confidence: Low.
5. 3-year net benefit, which equals value less TCO with year-one ramp (A9):
   - Build: EUR -699k / -128k / +453k (downside/base/upside) [E:C-499052].
   - Buy: EUR -617k / -75k / +585k [E:C-237cbf].
   - Hybrid: EUR -485k / -29k / +547k [E:C-37594c].
   In base, none of the three options pays back within 3 years. Hybrid has the smallest loss and the smallest downside. Confidence: Low.
6. The input that most changes the decision is the net percentage of handling time saved. For Buy it swings the 3-year result across zero, from EUR -337k at 4% to +385k at 15% [E:C-c5bcc9]. TCO is second. The year-one ramp is minor. Break-even needs about 9.1% net saving for Buy [E:C-f314eb] and about 10.1% for Build [E:C-c4259b]. Confidence: Medium on the sensitivity ranking, Low on the break-even levels.

### Framework analysis
- TCO: Buy and Build are within about 2% of each other in base. Hybrid is about EUR 100k cheaper over 3 years.
- ROI and payback: no option shows base-case payback inside 3 years under the 8% saving assumption. Payback is the decision, and it depends on measured savings.
- Scenarios and sensitivity: the pilot's main job is to measure the net percentage saved, because that input decides everything.
- Decision rule: scale up only if the measured saving is at or above roughly 9 to 10% and the quoted vendor price supports a TCO near base or lower.

### Calculations
All IDs are listed in `calc_ids` in the JSON handoff below. Key ones are cited in the findings above.

### Key assumptions
- A4: net handling time saved is 4% / 8% / 15% after adoption. If wrong, value scales linearly and payback flips (see sensitivity).
- A5: Build one-off cost is EUR 180k / 250k / 400k. If wrong, it breaches the EUR 400k budget.
- A6: Build run cost is EUR 90k / 120k / 180k per year (Azure, LLM calls, ML engineer time).
- A7: Buy one-off cost is EUR 40k / 60k / 100k and the licence is EUR 120k / 180k / 260k per year.
- A8: Hybrid pilot covers a subset of agents. Year-one cost is as in finding 3, and years 2-3 assume Buy-level cost, with no in-house Build included.
- A9: value ramp in year one is 20% for Build, 40% for Buy and 15% for Hybrid, then 100% in years 2-3.
- A10: time saved is valued at the EUR 38/h loaded cost [F:S1]. Cash realisation is not assumed, so the real cash benefit may be lower.
- [A:A2] the budget covers one-off and run costs. If run costs are budgeted separately, more options fit year one.
- No discounting was applied (nominal totals only).

### What would change my view
- A vendor quote or pilot measurement showing a net saving below about 5%, which would favour Wait or no spend.
- A vendor price at or below the upside case, or measured saving above 15%, which would favour committing to Buy at full scale straight away rather than piloting.

### Flags for other workstreams
- Feasibility: Build needs both the 2 ML engineers and a 6-month go-live. Build's year-one cost is borderline against the budget in base and over it in the downside.
- Risk: Hybrid and Buy create vendor lock-in and a GDPR data-residency question that the cost model does not price.
- Strategy: the size of the value pool needs an owner's view on whether freed capacity becomes headcount savings or service improvement.

```json
{
  "role": "Financial Analyst",
  "status": "OK",
  "bottom_line": "Value is about EUR 110k/219k/410k per year (downside/base/upside) and no option pays back in 3 years in base; Hybrid has the lowest cost and smallest downside, so it is favoured, conditional on a measured net saving of roughly 9-10% or more.",
  "favours_option": "Hybrid",
  "confidence": "Low",
  "claims": [
    {"text": "Baseline annual handling cost is EUR 2,736,000", "tag": "[E:C-f82ca8]", "confidence": "High"},
    {"text": "Client volumes, AHT, loaded cost and EUR 400k budget are as stated by the client", "tag": "[F:S1]", "confidence": "High"},
    {"text": "Annual steady-state value of time saved is EUR 109k / 219k / 410k (downside/base/upside)", "tag": "[E:C-c9ddfd]", "confidence": "Low"},
    {"text": "3-year TCO base: Build 610k, Buy 600k, Hybrid 500k, Wait 0", "tag": "[E:C-00298d]", "confidence": "Low"},
    {"text": "3-year TCO downside: Build 940k, Buy 880k, Hybrid 720k", "tag": "[E:C-b93120]", "confidence": "Low"},
    {"text": "3-year TCO upside: Build 450k, Buy 400k, Hybrid 335k", "tag": "[E:C-e1beff]", "confidence": "Low"},
    {"text": "Build year-one cost is 270k / 370k / 580k (upside/base/downside) against the EUR 400k budget", "tag": "[E:C-e6218b]", "confidence": "Low"},
    {"text": "Buy year-one cost is 160k / 240k / 360k and fits the budget in all cases", "tag": "[E:C-ab9d56]", "confidence": "Low"},
    {"text": "Hybrid pilot year-one cost is 95k / 140k / 200k and fits the budget in all cases", "tag": "[E:C-52b0c9]", "confidence": "Low"},
    {"text": "Build base year-one headroom against the budget is EUR 30k", "tag": "[E:C-521f0c]", "confidence": "Low"},
    {"text": "Build 3-year net benefit is -699k / -128k / +453k (downside/base/upside)", "tag": "[E:C-499052]", "confidence": "Low"},
    {"text": "Buy 3-year net benefit is -617k / -75k / +585k", "tag": "[E:C-237cbf]", "confidence": "Low"},
    {"text": "Hybrid 3-year net benefit is -485k / -29k / +547k", "tag": "[E:C-37594c]", "confidence": "Low"},
    {"text": "Net percent of handling time saved is the most sensitive input; for Buy it swings the 3-year result from -337k to +385k", "tag": "[E:C-c5bcc9]", "confidence": "Medium"},
    {"text": "Buy needs about a 9.1% net saving to break even over 3 years", "tag": "[E:C-f314eb]", "confidence": "Low"},
    {"text": "Build needs about a 10.1% net saving to break even over 3 years", "tag": "[E:C-c4259b]", "confidence": "Low"},
    {"text": "The EUR 400k budget is assumed to cover one-off and run costs", "tag": "[A:A2]", "confidence": "Medium"},
    {"text": "Freed agent time is capacity, not cash, unless redeployed or hiring is reduced", "tag": "[E]", "confidence": "Medium"}
  ],
  "scores": {
    "Build":  {"Value": 2, "Speed": null, "Cost": 2, "Risk & compliance": null, "Control": null},
    "Buy":    {"Value": 3, "Speed": null, "Cost": 3, "Risk & compliance": null, "Control": null},
    "Wait":   {"Value": 1, "Speed": null, "Cost": 5, "Risk & compliance": null, "Control": null},
    "Hybrid": {"Value": 3, "Speed": null, "Cost": 4, "Risk & compliance": null, "Control": null}
  },
  "assumptions": [
    {"id": "A4", "text": "Net handling time saved after adoption is 4% / 8% / 15% (downside/base/upside)", "impact_if_wrong": "Value scales linearly; payback flips sign around 9-10%"},
    {"id": "A5", "text": "Build one-off cost is EUR 180k / 250k / 400k", "impact_if_wrong": "Downside breaches the EUR 400k year-one budget"},
    {"id": "A6", "text": "Build run cost is EUR 90k / 120k / 180k per year (Azure, LLM calls, engineer time)", "impact_if_wrong": "Build TCO and year-one fit change"},
    {"id": "A7", "text": "Buy one-off cost is EUR 40k / 60k / 100k and licence is EUR 120k / 180k / 260k per year", "impact_if_wrong": "Buy TCO and its gap to Build change"},
    {"id": "A8", "text": "Hybrid pilot costs EUR 25k-60k one-off plus 70k-140k in year one, then Buy-level run cost in years 2-3; no in-house Build included", "impact_if_wrong": "Hybrid TCO understated if both Build and Buy are pursued"},
    {"id": "A9", "text": "Year-one value ramp is 20% for Build, 40% for Buy and 15% for Hybrid, then 100% in years 2-3", "impact_if_wrong": "Minor; year-one ramp moves the Buy result by about EUR 88k"},
    {"id": "A10", "text": "Time saved is valued at the EUR 38/h loaded cost; no assumption on cash realisation", "impact_if_wrong": "Cash benefit lower if capacity is not redeployed or hiring reduced"}
  ],
  "missing_data": [
    {"question": "Vendor copilot quote: one-off and annual licence for 45 agents (EUR)", "why_it_matters": "Sets Buy and Hybrid TCO and the Buy vs Build ranking", "who_can_answer": "web_research"},
    {"question": "Azure and LLM run costs plus ML engineer time for an in-house RAG build", "why_it_matters": "Sets Build TCO and its year-one fit within EUR 400k", "who_can_answer": "specialist"},
    {"question": "Realistic net handling-time reduction for insurance policy-question tickets, and the share of tickets that are policy-document questions", "why_it_matters": "Largest swing in the decision; sets the break-even at about 9-10%", "who_can_answer": "specialist"},
    {"question": "Whether freed capacity will be converted to cash (headcount, overtime or hiring avoidance) or reinvested", "why_it_matters": "Determines whether the value is cash ROI or capacity", "who_can_answer": "client"}
  ],
  "verify": [
    "Vendor copilot licence price per agent and implementation fees",
    "Azure and LLM token prices for a RAG build",
    "Engineer cost for the 2 ML engineers",
    "Realistic handling-time savings benchmarks for agent-assist tools"
  ],
  "calc_ids": ["C-f82ca8", "C-c9ddfd", "C-00298d", "C-b93120", "C-e1beff", "C-e6218b", "C-ab9d56", "C-52b0c9", "C-499052", "C-237cbf", "C-37594c", "C-c5bcc9", "C-f314eb", "C-c4259b", "C-521f0c"]
}
```
