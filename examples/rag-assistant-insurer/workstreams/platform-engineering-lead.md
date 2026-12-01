## Platform Engineering Lead - Workstream report

### Bottom line
Build is unlikely to reach production within 6 months with 2 ML engineers; the base case lands past the window and the downside is far past it. A vendor copilot pilot (Buy or Hybrid) fits the window on the platform side, if procurement and security review do not slip. This favours Hybrid.

### Findings
1. The window is 26 weeks [E:C-54f010]. The Build critical path (landing zone and security approval, then ingestion plus retrieval and evals in parallel with ticketing integration, then security/DPIA test, pilot and hardening) is 21 weeks upside, 29 base and 46 downside [E:C-6eabaa]. Only the upside fits. Task durations are my assumptions (A11) - Confidence: Medium
2. The two engineers have about 15 person-weeks of slack in the base case but a 6 person-week shortfall in the downside, assuming zero business-as-usual work and no post-launch ops [E:C-acb5b4]. Total effort is therefore marginal even before on-call is staffed - Confidence: Medium
3. Buy/Hybrid pilot go-live takes 14 weeks upside, 23 base and 38 downside [E:C-85a9ed]. It fits in the base case but is not safe; the largest swing is procurement and security review (A12). Its main dependency is the ticketing integration, not ML work - Confidence: Medium
4. Ticketing integration is needed in every active option (sidebar or API embed, ticket context in, answer or citation out), and its effort depends on the ticketing tool, which is unknown. This is the largest unknown on the critical path [E] - Confidence: Low
5. Operations: a Build needs a named owner for monitoring, index refresh when policy versions change, eval regression and incident response. With two engineers, on-call coverage has no redundancy [E]. A vendor copilot shifts run and on-call to the vendor but leaves a small client-side owner for configuration, content sync and SLA management [E] - Confidence: Medium
6. Build-vs-buy of the platform components (document ingestion, vector search, model access, orchestration, evals, observability, auth) points to managed Azure services for everything except evaluation and ingestion logic. Self-hosting these would be the wrong call for a two-person team [K]. Service choice and features go on the verify list - Confidence: Medium
7. Policy PDFs that turn out to be scanned images (A1 wrong) add OCR work, mainly to Build, and would push Build further out [A:A1] - Confidence: Medium

### Framework analysis
Build/buy/partner by component:

| Component | Stance | Reason |
| --- | --- | --- |
| Retrieval and index, model hosting | Buy managed [K] | 2-person team |
| Ingestion, chunking, eval harness | Build | Needs insurer-specific knowledge |
| Ticketing connector | Partner or vendor-native if available | Unknown tool |
| Monitoring and on-call | Split with vendor if Buy | Staffing |

Well-Architected pillars, Build vs Buy:
- Security: Build must stand up private networking, identity, secrets, audit logging and EU residency itself. Buy depends on vendor evidence and DPA, which is Risk's lane [F:S1].
- Reliability: Build has no SLO or failure fallback, so agents revert to manual search. Buy inherits a vendor SLA.
- Cost: unit cost per query must be tracked in either case (Financial Analyst).
- Operations: the on-call gap in finding 5 applies.

Critical path for Build: security and landing-zone approval, then the longer of (ingest plus retrieval/evals) and ticketing integration, then DPIA and pen test, pilot and hardening. Compressing it needs a second pair of hands or a scope cut.

### Calculations
- C-54f010: 6 months = 26 weeks.
- C-6eabaa: Build critical path, 21 / 29 / 46 weeks (upside / base / downside).
- C-85a9ed: Buy/Hybrid pilot critical path, 14 / 23 / 38 weeks.
- C-acb5b4: Build engineer slack, +15 / -6 person-weeks (base / downside).

### Key assumptions
- A11 Build task durations are as in the scenarios (base: 4/4/8/8/4/6/3 weeks) - impact if wrong: the timeline shifts one for one.
- A12 Vendor procurement plus security review takes 8 weeks base (4 to 14) - impact if wrong: Buy/Hybrid may also miss 6 months.
- A13 The ticketing tool offers a documented API or marketplace extension point - impact if wrong: integration is slower and Build/Buy both slip.
- A14 The Azure landing zone and the engineers' availability are unknown. I assumed they are full-time and an approved landing zone exists - impact if wrong: Build slips further.
- [A:A1] Policy PDFs are text-based and current versions are identifiable - impact if wrong: Build slips further.

### What would change my view
- A ticketing tool with a native vendor copilot connector (Buy gets faster) or a ready-built Azure landing zone and committed full-time engineers (Build moves toward the upside case).
- Scanned or messy PDFs (Build worsens).

### Flags for other workstreams
- Financial Analyst: Build needs an ops and on-call line in run costs, and possibly contractors. Vendor integration fees are also unknown.
- Risk: Build puts DPIA and pen test on the critical path. Buy needs vendor data-residency and DPA evidence early.
- AI Advisory: an eval set must exist before any pilot, and building it is on both critical paths.

```json
{
  "role": "Platform Engineering Lead",
  "status": "OK",
  "bottom_line": "Build misses the 26-week window in base and downside cases with 2 ML engineers; a vendor copilot pilot fits in the base case, favouring Hybrid.",
  "favours_option": "Hybrid",
  "confidence": "Medium",
  "claims": [
    {"text": "The 6-month window is 26 weeks", "tag": "[E:C-54f010]", "confidence": "High"},
    {"text": "Build critical path to go-live is 21 / 29 / 46 weeks (upside/base/downside), so only the upside fits 6 months", "tag": "[E:C-6eabaa]", "confidence": "Medium"},
    {"text": "Build leaves the two engineers about 15 person-weeks spare in the base case and a 6 person-week shortfall in the downside, before any ops load", "tag": "[E:C-acb5b4]", "confidence": "Medium"},
    {"text": "Buy/Hybrid pilot critical path is 14 / 23 / 38 weeks, fitting 6 months in the base case only", "tag": "[E:C-85a9ed]", "confidence": "Medium"},
    {"text": "A Build has no on-call redundancy with two engineers, while a vendor copilot shifts run and on-call to the vendor", "tag": "[E]", "confidence": "Medium"},
    {"text": "Ticketing integration is required by every active option, and its effort is unknown without knowing the ticketing tool", "tag": "[E]", "confidence": "Low"},
    {"text": "A small team should buy managed retrieval and model hosting and build only ingestion and evals", "tag": "[K]", "confidence": "Medium"},
    {"text": "The client has two ML engineers, runs on Azure and wants to be live within 6 months", "tag": "[F:S1]", "confidence": "High"},
    {"text": "Scanned PDFs would add OCR work, mainly to Build", "tag": "[A:A1]", "confidence": "Medium"}
  ],
  "scores": {
    "Build":  {"Value": null, "Speed": 2, "Cost": null, "Risk & compliance": 2, "Control": 5},
    "Buy":    {"Value": null, "Speed": 4, "Cost": null, "Risk & compliance": 3, "Control": 2},
    "Wait":   {"Value": null, "Speed": 1, "Cost": null, "Risk & compliance": null, "Control": 1},
    "Hybrid": {"Value": null, "Speed": 4, "Cost": null, "Risk & compliance": 4, "Control": 3}
  },
  "assumptions": [
    {"id": "A11", "text": "Build task durations: landing zone and security 4 weeks, ingestion 4, retrieval and evals 8, ticketing integration 8, DPIA and pen test 4, pilot 6, hardening 3 (base); downside and upside as in the scenario run", "impact_if_wrong": "Build timeline shifts one for one"},
    {"id": "A12", "text": "Vendor procurement plus security review takes 8 weeks base (4 to 14)", "impact_if_wrong": "Buy/Hybrid may also miss 6 months"},
    {"id": "A13", "text": "The ticketing tool offers a documented API or extension point for an assistant sidebar", "impact_if_wrong": "Integration is slower; all active options slip"},
    {"id": "A14", "text": "An approved Azure landing zone exists and both ML engineers are full-time on this work", "impact_if_wrong": "Build slips further, possibly past 46 weeks"}
  ],
  "missing_data": [
    {"question": "Which ticketing tool does the client use, and does it have an API or native copilot connector?", "why_it_matters": "Sets integration effort for every option and may make Buy faster", "who_can_answer": "client"},
    {"question": "Is there an existing Azure landing zone and security approval path for new AI workloads?", "why_it_matters": "Determines the first critical-path block for Build", "who_can_answer": "client"},
    {"question": "What share of the two ML engineers' time is available, and who would hold on-call?", "why_it_matters": "Decides whether Build is staffable and sustainable", "who_can_answer": "client"}
  ],
  "verify": [
    "Which Azure services offer managed retrieval, model hosting and private networking, and their feature availability",
    "Azure region and EU data residency availability for chosen services",
    "Vendor copilot ticketing-tool connectors, SLAs, certifications and regions",
    "Azure service quotas and prices for the Build design"
  ],
  "calc_ids": ["C-54f010", "C-6eabaa", "C-acb5b4", "C-85a9ed"]
}
```
