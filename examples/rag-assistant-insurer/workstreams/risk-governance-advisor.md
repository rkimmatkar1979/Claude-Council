## Risk, Security & Governance Advisor - Workstream report

### Bottom line
Hybrid carries the lowest controllable risk for Q4. It is an agent-facing assistant with a human in the loop, a gated pilot, a contractual exit and a reversible commitment. Wait has the lowest new-risk exposure but leaves current inconsistency in place. Build carries the highest delivery and accuracy risk for a 2-ML-engineer team. Buy carries the highest lock-in and data-processor risk. Confidence is Medium, because the vendor, contract terms and data classes are unknown.

### Findings
1. Phase one is agent-facing, so a human reviews every answer before it reaches a customer. This keeps accuracy and conduct risk tolerable for all options. If the assistant became customer-facing, the risk would rise sharply. [A:A3] - Confidence: Medium
2. GDPR and EU data residency are explicit client constraints [F:S1]. Tickets will contain personal data, and likely claims details that may include special-category data such as health data in injury claims. Whether it is sent to the model is not stated. Build on Azure can keep processing in a chosen EU region. Buy depends on vendor sub-processors, hosting regions, model-provider routing and training-on-data terms. [K] - Confidence: Medium
3. Hallucination on policy questions (wrong cover, exclusions or deductibles) is the main business risk. Motor and home policy answers have direct financial and conduct consequences. The ~3,000 PDFs may hold several versions of the same policy, and an assistant could cite a superseded one. [A:A1] [E] - Confidence: Medium
4. EU AI Act screening: an agent-assist RAG tool that answers policy questions probably falls under minimal or limited-risk. High-risk obligations in insurance are, to my general knowledge, tied to use cases such as risk assessment and pricing for life and health insurance. Those are not in scope here, but this is [K] and must be confirmed by counsel or the DPO. Any later drift into claims decisions, fraud scoring or pricing would need re-screening. [K] - Confidence: Low
5. Lock-in and reversibility: Buy has the most one-way elements (proprietary configuration, embeddings and evaluation data held by the vendor, multi-year commitments). Build has engineering lock-in to Azure services and key-person risk with two engineers. A pilot with a short term and data-export rights is a two-way door. [E] - Confidence: Medium
6. Security: the main exposures are prompt injection through ticket text or documents, access control leakage (the assistant exposing documents agents should not see), secrets handling, and vendor supply chain. Build takes these on in-house. Buy transfers some of them to the vendor but needs due diligence. [K] - Confidence: Medium

### Framework analysis
Risk matrix (L = likelihood, I = impact, H/M/L; none quantified)

| Risk | Build | Buy | Hybrid | Early-warning signal | Mitigation | Owner |
| --- | --- | --- | --- | --- | --- | --- |
| Wrong policy answer | L:M I:H | L:M I:H | L:M I:H, gated pilot | Agent override rate, eval failures | Labelled test set, acceptance threshold, citations to the source PDF, human in the loop | Head of Support + ML lead |
| GDPR / residency breach | L:L I:H | L:M I:H | L:M I:H in pilot, scoped data | DPA gaps, sub-processor changes | DPIA, DPA, EU region, no training on data, PII minimisation | DPO |
| Vendor lock-in | L:L I:M | L:H I:M | L:M I:L | Renewal uplift, missing export | Exit and data-export clause, short term | Procurement + CIO |
| Key-person / delivery failure | L:H I:M | L:L I:L | L:L I:L | Slipped milestones | Vendor support, scoped phases | CIO |
| Prompt injection / access leakage | L:M I:M | L:M I:M | L:M I:M | Red-team findings | Document-level permissions, input filtering, pen test | CISO |
| Regulatory drift (AI Act tier) | L:L I:M | L:L I:M | L:L I:M | Scope creep | Counsel screening, use-case register | Compliance |

Pre-mortem (assume failure at month 12):
- Agents stopped trusting the tool after a wrong deductible answer.
- Superseded policy versions were retrieved.
- A DPIA gap delayed go-live.
- Build only: the team ran out of capacity.
- Buy only: the vendor changed terms or models and exit proved costly.

Reversibility test:
- Wait: fully reversible.
- Hybrid pilot: two-way door.
- Build: partly reversible, with sunk engineering cost.
- Buy with a multi-year contract: closest to a one-way door.

### Calculations
None. No numeric estimates were made, and the risk ratings above are qualitative.

### Key assumptions
- [A:A3] Agent-facing in phase one. Impact if wrong: customer-facing use raises accuracy, transparency and conduct requirements sharply.
- [A:A1] Policy PDFs are text-based and current versions are identifiable. Impact if wrong: retrieval of superseded policies, plus OCR and clean-up work.
- A15 Tickets contain personal data and some special-category data. Impact if wrong: a lighter DPIA and residency burden.

### What would change my view
- Counsel classifies the use case as high-risk, which raises obligations for every option.
- A vendor offers EU-only processing, no training on client data and an easy exit, which would make Buy lower risk than Build.
- Pilot evals show an unacceptable error rate on policy questions.

### Flags for other workstreams
- Sector Expert: conduct-regulator expectations on policy information given by agents, and whether the record of what was told to a customer must be retained.
- Platform: document-level access control, EU region choice, and logging that avoids retaining personal data longer than needed.
- Financial: add DPIA, security testing and evaluation-set creation to the cost of every option.
- Legal, DPO and CISO referral needed for: AI Act classification, DPIA and lawful basis, vendor DPA and sub-processors, penetration testing.

```json
{
  "role": "Risk, Security & Governance Advisor",
  "status": "OK",
  "bottom_line": "Hybrid has the lowest controllable risk: an agent-facing, human-in-the-loop, gated pilot with a short term and exit rights. Buy has the highest lock-in and processor risk; Build has the highest delivery and accuracy risk for a 2-person ML team.",
  "favours_option": "Hybrid",
  "confidence": "Medium",
  "claims": [
    {"text": "Phase one is agent-facing, so a human reviews answers before customers see them, which keeps accuracy and conduct risk tolerable", "tag": "[A:A3]", "confidence": "Medium"},
    {"text": "GDPR and EU data residency are explicit client constraints", "tag": "[F:S1]", "confidence": "High"},
    {"text": "Support tickets likely contain personal data and possibly special-category data; Build on Azure can keep processing in a chosen EU region while Buy depends on vendor sub-processors and hosting terms", "tag": "[K]", "confidence": "Medium"},
    {"text": "Policy PDFs may contain superseded versions, creating a risk of wrong cover or exclusion answers", "tag": "[A:A1]", "confidence": "Medium"},
    {"text": "Wrong policy answers are the main business risk because they carry direct financial and conduct consequences", "tag": "[E]", "confidence": "Medium"},
    {"text": "An agent-assist RAG tool for policy questions likely falls in a minimal or limited EU AI Act tier, to be confirmed by counsel or the DPO", "tag": "[K]", "confidence": "Low"},
    {"text": "Buy has the most one-way-door elements; a short pilot with data-export rights is reversible", "tag": "[E]", "confidence": "Medium"},
    {"text": "Prompt injection, access-control leakage and supply-chain exposure are the main security risks", "tag": "[K]", "confidence": "Medium"}
  ],
  "scores": {
    "Build":  {"Value": null, "Speed": null, "Cost": null, "Risk & compliance": 3, "Control": null},
    "Buy":    {"Value": null, "Speed": null, "Cost": null, "Risk & compliance": 3, "Control": null},
    "Wait":   {"Value": null, "Speed": null, "Cost": null, "Risk & compliance": 4, "Control": null},
    "Hybrid": {"Value": null, "Speed": null, "Cost": null, "Risk & compliance": 4, "Control": null}
  },
  "assumptions": [
    {"id": "A15", "text": "Support tickets contain personal data and some special-category data such as health details in injury claims", "impact_if_wrong": "A lighter DPIA and residency burden for all options"}
  ],
  "missing_data": [],
  "verify": [
    "EU AI Act risk-tier classification of an agent-assist RAG tool at a non-life insurer, and any applicable obligations and dates (legal counsel / DPO)",
    "Whether GDPR special-category data or automated decision-making rules apply to ticket content (DPO)",
    "Any vendor's EU hosting regions, sub-processors, certifications and training-on-data terms",
    "Sector conduct and supervisory expectations for AI use at a Dutch or Belgian insurer (counsel / Sector Expert)"
  ],
  "calc_ids": []
}
```
