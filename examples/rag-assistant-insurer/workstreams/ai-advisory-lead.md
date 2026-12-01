## AI Advisory Lead - Workstream report

### Bottom line
Q3 (approach and quality): a RAG-rung assistant with a human agent in the loop is the right approach, and no higher rung is justified yet. Buy or Hybrid reaches a measurable quality gate fastest. Q5 (strategy): the assistant itself looks like a commodity, so owning it is weakly justified. What is worth owning is the eval set, the cleaned document corpus and the ticketing integration. This favours Hybrid, on the condition that an eval gate decides the year-2 build.

### Findings
1. The task is answering policy questions from about 3,000 PDFs [F:S1], which is a retrieval problem. The ladder stops at RAG, and fine-tuning or agents are not needed until RAG measurably fails on a labelled set [K]. Confidence: Medium.
2. Document readiness is the biggest unknown for every option, and Build is the most exposed to it. Whether the PDFs are text-based, and whether current versions can be identified, is assumed [A:A1]. Version control, product and year variants, and conflicting endorsements are unknown (A25). Confidence: Low.
3. Baseline handling load is 6,000 hours a month [E:C-a41f75], which is about EUR 2.74M a year [E:C-a777c3]. Illustratively, annual gross value is about EUR 55k in the downside, EUR 197k in the base and EUR 438k in the upside [E:C-1d3753]. This rests on unvalidated assumptions about the share of tickets that are policy-answerable and the time saved (A23, A24). Only the upside exceeds the EUR 400k year-one budget. Confidence: Low.
4. Two ML engineers cannot build, evaluate, run and maintain a production RAG system within 6 months alongside their other work [E:S1]. The main risk is that nobody has time to build and run the eval harness. Confidence: Medium.
5. Vendor fit is decided by testable criteria, not features. Without a pilot on the client's own tickets, quality claims from any vendor are unverified. Confidence: Medium.
6. Agent-facing use with a human in the loop keeps error cost low and detectable [A:A3]. Customer-facing use would need a different acceptance bar. Confidence: Medium.

### Framework analysis
**Approach ladder.** Prompt only fails (cannot know policy wording). RAG is sufficient for phase one. Tools come later (policy or claim lookups). Fine-tuning is not justified without eval evidence.

**Eval plan.**
- Build a labelled set of real tickets, stratified by product (motor or home), country and language (NL or BE), and ticket type. Set size is A26, to be sized by a statistician.
- Have a senior agent or policy specialist label gold answers and cite the source clause.
- Measure answer correctness, citation or groundedness, correct abstention on out-of-scope questions, and the agent override rate.
- Set acceptance thresholds before the pilot (A27). Suggested gates: zero tolerance for wrong coverage statements without a warning, plus correctness and abstention levels the client sets.
- Run regression evals on every prompt, model or document change.

**Data readiness.** Text vs scanned: unknown [A:A1]. Current version identifiable: unknown [A:A1]. Document owner, NL/BE language coverage and update cadence: unknown. Legal basis for ticket content used in evals: needs DPO (GDPR).

**Vendor fit criteria.** EU data residency and processor contract; client data never used for training (contractual); source citation and abstention behaviour; Dutch and Flemish quality; ticketing-tool integration; eval export and portability; exit terms; run-cost model.

**Value x feasibility x risk.**

| Option | Value | Feasibility | Risk |
| --- | --- | --- | --- |
| Build | Medium | Low-Medium in 6 months | Medium-High |
| Buy | Medium-High | High | Medium (vendor, lock-in) |
| Wait | None | n/a | Low, but loses learning |
| Hybrid | Medium-High | High | Low-Medium (gated) |

**Strategy (Q5).** A policy-lookup assistant for agents is table stakes [K]. Differentiation comes from policy content quality, data and process, not RAG plumbing. Wait forfeits the learning and the eval set, which are cheap to build now.

### Calculations
- C-a41f75: monthly handling hours baseline, 6,000.
- C-a777c3: annual baseline handling cost, EUR 2,736,000.
- C-1d3753: annual gross value scenarios, EUR 54,720 / 196,992 / 437,760 (downside / base / upside). Illustrative only.
- C-938d3a: policy-answerable tickets per month at a 60% share (A24), 24,000.

### Key assumptions
- A23: handling-time saving on assisted tickets 5% to 20%, base 12%. Impact if wrong: value and payback shift by roughly an order of magnitude.
- A24: 40% to 80% of tickets, base 60%, policy-answerable. Impact if wrong: same.
- A25: PDFs have multiple product, year and endorsement versions. Impact if wrong: retrieval quality and clean-up effort change.
- A26: labelled eval set buildable within weeks by existing staff. Impact if wrong: gate slips, Speed suffers.
- A27: client sets acceptance thresholds before the pilot. Impact if wrong: gate becomes subjective.
- [A:A1] and [A:A3] apply as written.

### What would change my view
- A corpus audit showing scanned or unversioned PDFs (weakens Build, may delay even a pilot).
- A pilot on the client's own tickets in which the vendor fails the thresholds (shifts toward Build or Wait).
- Evidence that the policy-answerable share is low (undermines value for any option).

### Flags for other workstreams
- Financial Analyst: base-case gross value is below the EUR 400k budget; payback depends on realising capacity, not just time saved.
- Risk and Compliance: DPO and legal view on using ticket data for evals; legal counsel to classify under the EU AI Act, since agent-facing scope is only assumed.
- Platform Engineering: ML team capacity, ticketing integration and Azure hosting feasibility.
- Sector Expert: how misquoted coverage is treated under conduct rules.

```json
{
  "role": "AI Advisory Lead",
  "status": "OK",
  "bottom_line": "RAG-rung agent-assist with a human in the loop is sufficient. Buy or Hybrid reaches a measurable quality gate fastest. The capability is mostly a commodity, but the eval set and corpus are worth owning. The case favours Hybrid with an eval gate.",
  "favours_option": "Hybrid",
  "confidence": "Medium",
  "claims": [
    {"text": "The task is answering policy questions from about 3,000 PDFs, which is a retrieval problem; climb the ladder only if RAG fails on a labelled set", "tag": "[F:S1]", "confidence": "Medium"},
    {"text": "Fine-tuning and agents are not justified until RAG demonstrably fails on a labelled eval set", "tag": "[K]", "confidence": "Medium"},
    {"text": "Baseline handling load is 6,000 hours per month", "tag": "[E:C-a41f75]", "confidence": "High"},
    {"text": "Baseline annual handling cost is EUR 2,736,000", "tag": "[E:C-a777c3]", "confidence": "High"},
    {"text": "Illustrative annual gross value ranges from EUR 54,720 (downside) to EUR 196,992 (base) to EUR 437,760 (upside)", "tag": "[E:C-1d3753]", "confidence": "Low"},
    {"text": "Policy-answerable tickets would be about 24,000 per month at a 60% share", "tag": "[E:C-938d3a]", "confidence": "Low"},
    {"text": "PDFs are assumed text-based with current versions identifiable; unverified and the main readiness risk, especially for Build", "tag": "[A:A1]", "confidence": "Low"},
    {"text": "Agent-facing, human-in-the-loop use keeps error cost low and detectable", "tag": "[A:A3]", "confidence": "Medium"},
    {"text": "Two ML engineers are unlikely to build, evaluate, run and maintain a production RAG system within 6 months alongside other duties; the eval harness is most at risk", "tag": "[E:S1]", "confidence": "Medium"},
    {"text": "A policy-lookup assistant for agents is table stakes; differentiation lies in content quality, data and process rather than the RAG plumbing", "tag": "[K]", "confidence": "Medium"}
  ],
  "scores": {
    "Build":  {"Value": 3, "Speed": 2, "Cost": null, "Risk & compliance": null, "Control": 5},
    "Buy":    {"Value": 4, "Speed": 4, "Cost": null, "Risk & compliance": null, "Control": 2},
    "Wait":   {"Value": 1, "Speed": 1, "Cost": null, "Risk & compliance": null, "Control": 2},
    "Hybrid": {"Value": 4, "Speed": 4, "Cost": null, "Risk & compliance": null, "Control": 3}
  },
  "assumptions": [
    {"id": "A23", "text": "Handling-time saving on assisted tickets is 5% to 20%, base 12%", "impact_if_wrong": "Value and payback shift by roughly an order of magnitude"},
    {"id": "A24", "text": "40% to 80% of tickets, base 60%, are answerable from policy documents", "impact_if_wrong": "Value case shrinks or grows proportionally"},
    {"id": "A25", "text": "Policy PDFs contain multiple product, year and endorsement versions that need version control", "impact_if_wrong": "Retrieval quality and corpus clean-up effort change"},
    {"id": "A26", "text": "A labelled eval set can be built within weeks by existing staff", "impact_if_wrong": "Quality gate slips and Speed suffers"},
    {"id": "A27", "text": "The client will set acceptance thresholds before the pilot", "impact_if_wrong": "Gate becomes subjective and the go/no-go decision is weak"}
  ],
  "missing_data": [
    {"question": "Ticket-type mix and the share answerable from policy documents", "why_it_matters": "Drives value for every option and the stratification of the eval set", "who_can_answer": "client"},
    {"question": "Document audit: text vs scanned, versioning, language mix (NL/BE), update cadence", "why_it_matters": "Decides Build feasibility and the clean-up effort for any option", "who_can_answer": "client"},
    {"question": "Legal basis for using ticket content in evals and with a vendor", "why_it_matters": "Gates the pilot and the eval set", "who_can_answer": "specialist"}
  ],
  "verify": [
    "Vendor EU data residency, data-processing and no-training terms",
    "Vendor Dutch and Flemish language quality and ticketing-tool integration availability",
    "Current model, vendor and pricing landscape for agent-assist products",
    "EU AI Act risk-tier classification and applicable dates"
  ],
  "calc_ids": ["C-a41f75", "C-a777c3", "C-1d3753", "C-938d3a"]
}
```
