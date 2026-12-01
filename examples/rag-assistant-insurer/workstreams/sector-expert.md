## Sector Expert - Workstream report

### Bottom line
The Hybrid hypothesis holds from an insurance-operations view. Agent-assist must stay agent-facing with a measured pilot. The plan's flat "40,000 tickets/month, 9 minutes" framing and its "3,000 PDFs" corpus hide the two things that decide success in insurance support: peak-event volume and document versioning. Favours Hybrid.

### Findings
1. **Volume is not flat.** Motor and home support is event-driven: storms and hail, frost and burst pipes, winter-tyre and renewal cycles, tax-year and indexation mailings. In these windows volume spikes and the ticket mix shifts toward claims-intake and coverage questions [K]. The client gave only an average [F:S1]. At 45 agents the baseline load is about 133 handling hours per agent per month [E:C-eb8b7d] (6,000 total hours [E:C-36e5f6]). Any peak therefore pushes the team into overtime or backlog. Illustrative 1.5x and 2x peaks give 9,000 and 12,000 hours [E:C-bab79d] (assumes A17). The business case should be built on peak-month and off-peak ticket mixes, not the average. Confidence: Medium.
2. **"3,000 PDFs" is not 3,000 answers.** Policy conditions are versioned by product, year and sales channel. Customers stay on the conditions they bought, alongside endorsements, brokers' white-label variants and BE-versus-NL legal differences [K]. Most wrong answers in this domain come from retrieving the right clause from the wrong version. Current versions are assumed identifiable [A:A1]. I doubt that for a mixed legacy book, and it is the largest Build risk. Retrieval must be keyed on the customer's policy from the policy-admin system, not just on the text. Confidence: Medium.
3. **Conduct and duty of care.** What an agent tells a customer about cover is an information and care obligation. A wrong "you are covered" creates complaints and claim disputes [K]. Agent-assist with a human accountable is defensible [A:A3]. Customer-facing use changes the risk class. Citations to the exact clause and version, plus an audit trail of suggested versus sent, are non-negotiable [K]. Confidence: Medium.
4. **Adoption and works council.** In NL and BE, tools that monitor or change how employees work need works-council involvement [K]. Measuring AHT per agent through the copilot makes this likely. Not planning for it can add months to a 6-month goal [E]. Experienced agents also distrust suggestions after two or three visible errors, so the early accuracy bar sets the adoption curve [E]. Confidence: Medium.
5. **Bilingual BE operations.** Belgian customers write in Dutch and French. Legal terms are not interchangeable [K]. The plan does not say what share of tickets is French. This changes vendor fit and eval-set design. It favours Buy or Hybrid unless the in-house team can build a bilingual eval set. Confidence: Low (no data).
6. **Contradictions in the plan.** (a) The 9-minute AHT is an average across very different ticket types. (b) "Live in 6 months" ignores works-council, DPIA and process-owner sign-off. (c) A year of "wait" is not neutral in a sector where storm peaks keep arriving. (d) Two ML engineers cannot also own document curation, which is a business-owner task [E].

### Framework analysis
Insurance playbook applied to Q4. Generic factors (licensing, KYC/AML, capital) are mostly irrelevant here. What matters is conduct and trust.

| Insider issue | Build | Buy | Hybrid |
| --- | --- | --- | --- |
| Policy version handling | Own, fully custom | Vendor may be generic | Test in pilot |
| NL/BE bilingual | Self-built eval | Vendor-dependent | Pilot proves it |
| Works-council timing | Same | Same | Pilot scope eases consent |
| Peak resilience | Untested | Untested | Measure on a real peak |

### Calculations
- C-36e5f6: 6,000 handling hours per month baseline.
- C-eb8b7d: about 133 handling hours per agent per month.
- C-bab79d: 6,000 / 9,000 / 12,000 hours at 1x / 1.5x / 2x illustrative volume.

### Key assumptions
- [A:A1] Policy PDFs are text-based and current versions identifiable. Impact if wrong: adds OCR and clean-up.
- [A:A3] Agent-facing in phase one. Impact if wrong: conduct risk rises sharply.
- A16: Policy versions per product span several years. Impact if wrong: Build is cheaper and faster.
- A17: Peak-month volume is 1.5x to 2x the average. Impact if wrong: value case changes.
- A18: A material share of BE tickets is in French. Impact if wrong: language risk falls.
- A19: A works council exists and must be consulted. Impact if wrong: schedule risk falls.

### What would change my view
- Ticket data by type, month and language showing a flat mix and little complexity.
- Policy-admin data showing a single clean current version per product.

### Flags for other workstreams
- Financial Analyst: use ticket-type and peak-month inputs, not average AHT. Add document-curation and policy-admin integration cost.
- Risk Advisor: DPIA, EU AI Act tier screening, works-council consent, complaint audit trail.
- AI Advisory and Platform leads: eval set must be versioned by policy, bilingual, include storm-type coverage questions.
- Strategy lead: "wait" carries a cost in each peak season missed.

```json
{
  "role": "Sector Expert",
  "status": "OK",
  "bottom_line": "Hybrid fits insurance support reality: agent-facing, eval-gated pilot. Plan underplays peak seasonality, policy versioning, bilingual BE and works-council timing.",
  "favours_option": "Hybrid",
  "confidence": "Medium",
  "claims": [
    {"text": "Baseline load is 6,000 handling hours per month", "tag": "[E:C-36e5f6]", "confidence": "High"},
    {"text": "About 133 handling hours per agent per month at current volume", "tag": "[E:C-eb8b7d]", "confidence": "High"},
    {"text": "Illustrative 1.5x and 2x peak volumes give 9,000 and 12,000 handling hours", "tag": "[E:C-bab79d]", "confidence": "Low"},
    {"text": "Client supplied only average volume, AHT and agent count", "tag": "[F:S1]", "confidence": "High"},
    {"text": "Motor/home support volume and ticket mix are event- and season-driven", "tag": "[K]", "confidence": "Medium"},
    {"text": "Policy conditions are versioned by product, year, channel and endorsement; wrong-version retrieval is the main accuracy risk", "tag": "[K]", "confidence": "Medium"},
    {"text": "Information given to customers on cover carries duty-of-care and complaint exposure; audit trail of suggestions is needed", "tag": "[K]", "confidence": "Medium"},
    {"text": "Agent-facing scope keeps a human accountable and lowers conduct risk", "tag": "[A:A3]", "confidence": "Medium"},
    {"text": "Per-agent AHT monitoring likely triggers works-council involvement in NL and BE", "tag": "[K]", "confidence": "Medium"},
    {"text": "Early visible errors drive agent distrust and slow adoption", "tag": "[E]", "confidence": "Medium"},
    {"text": "Bilingual NL/FR operations in BE affect vendor fit and eval design; share of French unknown", "tag": "[K]", "confidence": "Low"},
    {"text": "Document curation is a business-owner task, not an ML-engineer task", "tag": "[E]", "confidence": "Medium"}
  ],
  "scores": {
    "Build":  {"Value": 3, "Speed": 2, "Cost": null, "Risk & compliance": 3, "Control": null},
    "Buy":    {"Value": 3, "Speed": 4, "Cost": null, "Risk & compliance": 3, "Control": null},
    "Wait":   {"Value": 1, "Speed": 1, "Cost": null, "Risk & compliance": 4, "Control": null},
    "Hybrid": {"Value": 3, "Speed": 4, "Cost": null, "Risk & compliance": 4, "Control": null}
  },
  "assumptions": [
    {"id": "A16", "text": "Policy versions per product span several years and some customers remain on old conditions", "impact_if_wrong": "Retrieval is simpler and Build is cheaper and faster"},
    {"id": "A17", "text": "Peak-month ticket volume is 1.5x to 2x the monthly average", "impact_if_wrong": "Peak-resilience and value case change"},
    {"id": "A18", "text": "A material share of Belgian tickets is in French", "impact_if_wrong": "Language risk and vendor-fit concern fall"},
    {"id": "A19", "text": "A works council exists and must be consulted on the tool", "impact_if_wrong": "Schedule risk for the 6-month goal falls"}
  ],
  "missing_data": [
    {"question": "Ticket volume and mix by type, month and language (NL/FR) for the last 24 months", "why_it_matters": "Sets peak load, which ticket types carry savings, and language requirements", "who_can_answer": "client"},
    {"question": "How many policy product versions are in force and does the policy-admin system hold the customer's version and endorsements", "why_it_matters": "Determines retrieval design and Build feasibility", "who_can_answer": "client"},
    {"question": "Works-council status and consultation lead time", "why_it_matters": "Determines whether 6 months is achievable", "who_can_answer": "client"}
  ],
  "verify": [
    "Works-council consultation requirements for monitoring/AI tools in NL and BE",
    "Dutch and Belgian conduct-regulator and ombudsman expectations on information provided to customers and on AI use",
    "EU AI Act applicability and risk tier for agent-assist in insurance",
    "Language-handling capability of any shortlisted vendor (NL/FR)"
  ],
  "calc_ids": ["C-36e5f6", "C-eb8b7d", "C-bab79d"]
}
```
