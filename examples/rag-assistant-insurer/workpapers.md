# Workpapers: Build an in-house RAG assistant, buy a vendor support copilot, wait a year, or pilot first?

- **Date:** 2026-12-01
- **Mode:** Full engagement (test run)
- **Sector:** Insurance (motor and home, NL/BE)
- **Decision type:** AI build vs buy vs RAG
- **Practices involved:** AI Advisory, Platform Engineering (+ Sector Expert)
- **Overall confidence:** Low

## 1. Client request (redacted)

> Consult on this: we're a 200-person insurer (motor and home insurance, Netherlands and Belgium).
> Our support team of 45 agents handles about 40,000 tickets a month; average handling time is 9 minutes
> and fully loaded agent cost is about EUR 38 per hour. Should we build our own RAG assistant on our
> policy documents (about 3,000 PDFs), buy a vendor support copilot, or wait a year?
> Budget is roughly EUR 400k for year one. We have two ML engineers and run on Azure.
> Customers are EU-based so GDPR applies. Contact our CIO at [REDACTED:EMAIL] if you need details.
> Leadership wants something live within 6 months.

Redactions applied: 1 email address

## 2. Evidence register

### Sources
- **S1** (client_message): 200-person NL/BE motor and home insurer; 45 support agents; ~40,000 tickets/month; AHT 9 min; EUR 38/h loaded agent cost; ~3,000 policy PDFs; options build RAG / buy vendor copilot / wait a year; EUR 400k year-one budget; 2 ML engineers; Azure; GDPR; live within 6 months.
- **S2** (clarification): Official per-agent prices for support-copilot add-ons: NOT_FOUND (official pricing pages unreachable; third-party figures conflicted).

### Assumptions
- **A1**: Policy PDFs are text-based (not scanned images) and the current versions can be identified.
- **A2**: The EUR 400k year-one budget must cover both one-off and running costs.
- **A3**: The assistant is agent-facing (helps support agents), not customer-facing, in phase one.
- **A4** (Financial Analyst): Net handling time saved after adoption is 4% / 8% / 15% (downside/base/upside)
- **A5** (Financial Analyst): Build one-off cost is EUR 180k / 250k / 400k
- **A6** (Financial Analyst): Build run cost is EUR 90k / 120k / 180k per year (Azure, LLM calls, engineer time)
- **A7** (Financial Analyst): Buy one-off cost is EUR 40k / 60k / 100k and licence is EUR 120k / 180k / 260k per year
- **A8** (Financial Analyst): Hybrid pilot costs EUR 25k-60k one-off plus 70k-140k in year one, then Buy-level run cost in years 2-3; no in-house Build included
- **A9** (Financial Analyst): Year-one value ramp is 20% for Build, 40% for Buy and 15% for Hybrid, then 100% in years 2-3
- **A10** (Financial Analyst): Time saved is valued at the EUR 38/h loaded cost; no assumption on cash realisation
- **A11** (Platform Engineering Lead): Build task durations: landing zone and security 4 weeks, ingestion 4, retrieval and evals 8, ticketing integration 8, DPIA and pen test 4, pilot 6, hardening 3 (base); downside and upside as in the scenario run
- **A12** (Platform Engineering Lead): Vendor procurement plus security review takes 8 weeks base (4 to 14)
- **A13** (Platform Engineering Lead): The ticketing tool offers a documented API or extension point for an assistant sidebar
- **A14** (Platform Engineering Lead): An approved Azure landing zone exists and both ML engineers are full-time on this work
- **A15** (Risk, Security & Governance Advisor): Support tickets contain personal data and some special-category data such as health details in injury claims
- **A16** (Sector Expert): Policy versions per product span several years and some customers remain on old conditions
- **A17** (Sector Expert): Peak-month ticket volume is 1.5x to 2x the monthly average
- **A18** (Sector Expert): A material share of Belgian tickets is in French
- **A19** (Sector Expert): A works council exists and must be consulted on the tool
- **A20** (Strategy & Value Lead): 30-65% of tickets (base 50%) are answerable or assistable from policy documents
- **A21** (Strategy & Value Lead): Handling time on assisted tickets falls 10-30% (base 20%)
- **A22** (Strategy & Value Lead): Freed agent capacity is valued at the EUR 38/h loaded rate
- **A23** (AI Advisory Lead): Handling-time saving on assisted tickets is 5% to 20%, base 12%
- **A24** (AI Advisory Lead): 40% to 80% of tickets, base 60%, are answerable from policy documents
- **A25** (AI Advisory Lead): Policy PDFs contain multiple product, year and endorsement versions that need version control
- **A26** (AI Advisory Lead): A labelled eval set can be built within weeks by existing staff
- **A27** (AI Advisory Lead): The client will set acceptance thresholds before the pilot
- **A28** (Engagement Partner): Single net handling-time saving driver adopted by the Partner on Quality Reviewer advice: 3% downside / 8% base / 15% upside, net of adoption; replaces the separate value models (A4, A20-A21, A23-A24). Unsourced; the pilot must measure it.

## 3. Scoping

### Situation
Situation: A 200-person motor and home insurer in the Netherlands and Belgium runs a 45-agent support team handling about 40,000 tickets a month at a 9-minute average handling time and EUR 38/h loaded cost [F:S1]. It has ~3,000 policy PDFs, two ML engineers, and runs on Azure [F:S1].

### Complication
Complication: Leadership wants an AI assistant live within 6 months with a year-one budget of about EUR 400k, under GDPR [F:S1].

### Key question
Build an in-house RAG assistant, buy a vendor support copilot, wait a year, or pilot first?

### Options
1. Build: in-house RAG assistant on Azure over the policy PDFs, integrated into the ticketing tool.
2. Buy: vendor support copilot (agent-assist) configured on the policy documents.
3. Wait: no investment for 12 months; revisit when the market matures.
4. Hybrid: buy a vendor copilot for a gated pilot now; keep an in-house build as a year-2 option based on pilot evidence. (Added by the Partner.)

### Objective, constraints and success criteria
- Objective: reduce handling time and improve answer consistency for support agents.
- Constraints: ~EUR 400k year one [F:S1] (covers one-off and run costs [A:A2]); live within 6 months [F:S1]; GDPR and EU data residency [F:S1]; 2 ML engineers [F:S1]; Azure [F:S1]; agent-facing in phase one [A:A3].

- Value: productivity gain (handling time saved) - 25
- Speed: live within 6 months - 20
- Cost: 3-year TCO and year-one fit within budget - 20
- Risk & compliance: GDPR, answer accuracy, regulatory and vendor risk - 20
- Control: strategic capability, flexibility, lock-in avoidance - 15

### Clarifying questions asked and answers
None asked (test run treated as 'just run it'); gaps recorded as assumptions and data gaps.

## 4. Sector and frameworks

### Sector playbook applied
Financial services / insurance (sector); AI Advisory, AI & Data Insights and Platform Engineering (practices).

### Frameworks selected (and who applied them)
- Value tree / Jobs-to-be-Done for agent tasks - Strategy & Value Lead
- TCO, ROI and payback with scenarios and sensitivity via calc.py - Financial Analyst
- AI approach ladder (prompt -> RAG -> fine-tune) and eval plan - AI Advisory Lead
- Build/buy/partner + Well-Architected (security, reliability, cost) - Platform Engineering Lead
- Risk matrix + pre-mortem + EU AI Act risk-tier screening + reversibility test - Risk, Security & Governance Advisor
- Insurance sector playbook (financial services) - Sector Expert

### Staffing (role, model, reason)
- Strategy & Value Lead, Financial Analyst, Risk, Security & Governance Advisor (core, sonnet)
- AI Advisory Lead, Platform Engineering Lead (practices, sonnet): AI approach and Azure feasibility are on the issue tree
- Sector Expert (sonnet): insurance conduct, versioning and seasonality could change the answer
- Research Analyst (haiku): vendor pricing gap
- Challenge Partner (opus), Quality Reviewer (sonnet)

### Sector Expert persona
Former head of customer operations at a mid-size Dutch non-life insurer, 15 years in claims and policy servicing, has led two contact-centre tooling roll-outs and dealt with the Dutch conduct regulator.

## 5. Issue tree

**Starting hypothesis:** Hybrid wins: buy a vendor copilot for an eval-gated agent-assist pilot now, and decide on an in-house build in year 2 based on measured results.

- Q1 Value: How much handling time can an assistant realistically save, on which ticket types, and what is it worth? - Strategy & Value Lead (value case), Financial Analyst (valuation)
- Q2 Economics: What are year-one cost and 3-year TCO / payback for each option, and do they fit EUR 400k? - Financial Analyst
- Q3 Feasibility: Can each option reach acceptable answer quality and go live within 6 months with 2 ML engineers on Azure? - Platform Engineering Lead (build/integration/hosting), AI Advisory Lead (approach, evals, vendor fit)
- Q4 Risk & compliance: What are the GDPR, accuracy, insurance-conduct, AI-regulation and vendor-lock-in risks of each option? - Risk, Security & Governance Advisor; Sector Expert (insurance-specific)
- Q5 Strategy: Is an in-house assistant a differentiating capability worth owning, or a commodity to buy? - Strategy & Value Lead, AI Advisory Lead

## 6. Workstream reports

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

### Gap handling (INSUFFICIENT_DATA items and how each was resolved)
- Vendor per-agent pricing (web_research): Research Analyst returned NOT_FOUND [F:S2]; kept as assumption A7 and routed to the client via an RFI.
- Ticket mix, document audit, ticketing tool, landing zone, works council (client): not asked in this test run; listed under data gaps and made the first actions.
- Legal basis for using ticket data, AI Act classification (specialist): specialist referrals.

### Calculation ledger summary (ID, label, key result)
- C-36e5f6: Monthly handling hours baseline
- C-eb8b7d: Handling hours per agent per month
- C-bab79d: Handling hours/month under illustrative storm volume multipliers (A NEW-2)
- C-a41f75: Baseline handling hours per month
- C-a777c3: Baseline annual handling cost EUR
- C-1d3753: Annual gross value EUR: handling-time saving x share of tickets policy-answerable (illustrative, NEW-1/NEW-2)
- C-938d3a: Monthly policy-answerable tickets at 60% share (NEW-2)
- C-95797a: Gross annual labour value of time saved EUR (share of tickets addressable x AHT reduction)
- C-a69118: Annual agent hours saved
- C-1b4c08: Blended AHT in minutes after assistant
- C-54f010: 6-month window in weeks
- C-6eabaa: Build critical path weeks to production go-live (two parallel tracks)
- C-f82ca8: Baseline annual handling cost EUR (tickets x12 x AHT/60 x rate)
- C-c9ddfd: Annual value of net handling-time saved at steady state (NEW-1 pct net of adoption)
- C-00298d: 3-yr TCO base (NEW-2..5 cost assumptions)
- C-b93120: 3-yr TCO downside (high cost)
- C-e1beff: 3-yr TCO upside (low cost)
- C-85a9ed: Buy/Hybrid pilot critical path weeks (procurement+security review, parallel integration and config, eval, pilot)
- C-acb5b4: Build: ML-engineer person-weeks spare in 26 weeks after build tasks (negative = shortfall; zero BAU, no ops time)
- C-e6218b: Build year-one cost (EUR) by scenario
- C-ab9d56: Buy year-one cost (EUR) by scenario
- C-52b0c9: Hybrid pilot year-one cost (EUR) by scenario
- C-499052: Build 3-yr net benefit EUR (value ramp NEW-6 yr1 20%)
- C-237cbf: Buy 3-yr net benefit EUR (value ramp NEW-6 yr1 40%)
- C-37594c: Hybrid 3-yr net benefit EUR (value ramp NEW-6 yr1 15%)
- C-c5bcc9: Buy 3-yr net benefit sensitivity: % time saved, TCO, yr1 ramp
- C-f314eb: Buy break-even net time saved fraction over 3 yrs (base TCO)
- C-c4259b: Build break-even net time saved fraction over 3 yrs (base TCO)
- C-521f0c: Build base headroom vs EUR 400k year one
- C-086a79: QR: 3-yr net benefit at AI Advisory (7.2%, 2%) and Strategy (10%, 3%) net-saving drivers, base TCO
- C-004707: QR: Hybrid break-even net time saved fraction (base TCO, same method as Buy/Build)
- C-88ed71: QR: Hybrid incl. year-2 Build decision (pilot yr1, Build one-off+run from yr2), 3-yr nominal
- C-618056: QR: Implied Buy licence per agent per year EUR (A7 / 45 agents)
- C-ef082d: QR: Build weeks to end of pilot (excludes hardening) for like-for-like with Buy/Hybrid path C-85a9ed
- C-ac2cd6: QR: Financial A4 net saving as ratio of Strategy (A20xA21) and AI Advisory (A23xA24) blended saving
- C-5c6910: Partner: 3-yr net benefit at base TCO under adopted saving driver
- C-8e1e67: Partner: break-even net saving, pilot-then-build
- C-1c267f: Options scoring matrix (consultant scores as submitted)
- C-e344cf: Options scoring matrix with QR correction: Hybrid Cost 4->3 (TCO not comparable)

## 7. Red Team

### Challenge Partner
### Strongest case for the alternative
The alternative is **"Wait-plus"**: spend about 3 months on no-regret preparation, then decide. A board could reasonably choose it, for four reasons:
- In the base case no active option pays back in 3 years. Build is -128k [E:C-499052], Buy -75k [E:C-237cbf] and Hybrid -29k [E:C-37594c].
- Break-even needs about a 9.1% net saving for Buy [E:C-f314eb] and about 10.1% for Build [E:C-c4259b]. The base assumption is 8% (A4).
- Every consultant says the durable assets are the eval set, a clean versioned corpus and the ticket taxonomy (Strategy F5; AI Advisory, Q5). Wait-plus builds exactly these at low cost. Vendor pricing is still unknown (Research Analyst: NOT_FOUND).
- The value is released capacity, not cash (A10, A22).

The Sector Expert's point that "Wait is not neutral" because storm peaks keep coming (F6c) is the best rebuttal. It is still [E], and no one has costed it.

### Hypothesis bias found
- **Hybrid looks cheaper only because of how it is modelled.** A8 leaves out the year-2 build option and assumes Buy-level costs in years 2-3. The Financial Analyst says this (F4) but still scores Hybrid 4 on Cost. If the build option is ever exercised, Hybrid's 500k TCO [E:C-00298d] is understated.
- **Hybrid is mostly Buy on a short contract.** It uses the same critical path as Buy [E:C-85a9ed], and from year 2 it is Buy (A8). Risk scores Hybrid 4 and Buy 3 because of exit rights and a short term, but those are contract terms that Buy could also have.
- **The Speed comparison is uneven.** The Build path includes 4 weeks of DPIA and pen test [E:C-6eabaa]. The Buy/Hybrid path has no DPIA and no works-council step (A19), and the Sector Expert says works-council consultation "can add months".
- **"Live in 6 months" has been redefined.** For Hybrid it now means a pilot for some agents, with 3 weeks of slack in base and 38 weeks in the downside [E:C-85a9ed].
- **The consultants disagree on base value and on staffing.** Base value is 274k from Strategy [E:C-95797a], 197k from AI Advisory [E:C-1d3753] and 219k from Finance [E:C-c9ddfd]. Whether the base case clears break-even depends on whose drivers you use. AI Advisory says two ML engineers cannot build in 6 months [E:S1], while Platform shows 15 spare person-weeks in base [E:C-acb5b4]. Build's year-one cost of 370k fits the budget [E:C-e6218b].

### Load-bearing assumption (and a 2-week test)
Hybrid depends on one assumption: that a vendor exists that meets EU residency, Dutch and French, a connector to the client's ticketing tool, and version-aware citation, at a price near A7, and that it can be procured in about 8 weeks (A12, A13). Pricing has already returned NOT_FOUND, and Hybrid's year-one budget fit [E:C-52b0c9] depends on A7. The likelihood that this assumption is wrong is moderate.

2-week test, run in parallel:
- Send an RFI to the shortlisted vendors asking for a written quote for 45 agents, the DPA, sub-processors, a French/Dutch demo on 20 real policy questions, and a connector for the named ticketing tool.
- Have the client label a stratified ticket sample to measure the share of tickets answerable from policy documents (A20/A24).
- Run a corpus audit for scanned versus text PDFs and for version control (A1, A25).

### Framing problems
- The question is anchored on "6 months". It should be: is there a net saving of 9-10% or more, and can it be turned into cash?
- Options are missing:
  - Wait-plus (above).
  - A non-AI or light fix: version-keyed policy lookup from the policy-admin system. The Sector Expert says most errors come from the wrong version (F2).
  - The ticketing tool's own AI add-on [K, verify].
  - A thin Build on managed Azure services (Platform F6).
- The Speed weight (20) builds the 6-month deadline into the scoring.

### Second-order effects
- **Vendor leverage:** a vendor with production pilot data has more pricing power at renewal [E]. Eval data held by the vendor raises lock-in (Risk F5).
- **ML engineers:** they become vendor configurators, so the year-2 Build option loses value and retention risk rises [E].
- **Works council and agent trust:** measuring AHT per agent triggers consultation, and early errors damage adoption (Sector Expert F4).
- **Double spend:** running a pilot and then building in year 2 is not costed anywhere (A8).

### Technology reality check
Four capabilities are assumed but have not been shown for this client:
1. **Version-aware retrieval keyed to the customer's policy.** This needs integration with the policy-admin system. It is not in either critical path [E:C-6eabaa, E:C-85a9ed] or in any TCO.
2. **Dutch and French legal-term quality.** Unknown (A18).
3. **A ticketing API.** Unknown (A13).
4. **An eval set built "within weeks" by existing staff.** Assumed (A26).

Vendor quality claims stay unverified until the client's own tickets are tested (AI Advisory F5).

### Verdict: Sign off with changes
Hybrid is defensible as the most reversible option. But the team confirmed the hypothesis more than it tested it. Required before the client sees it:
- Reconcile the value drivers (Strategy, Finance and AI Advisory) in one calc.
- Cost the year-2 build branch, policy-admin integration, DPIA and works council for every option.
- Add Wait-plus as a scored option.
- Make the pilot conditional on the 2-week RFI and ticket-sample results, with written kill criteria: a net saving below about 9% [E:C-f314eb] or a quote above the A7 downside means stop.

### Quality Reviewer
### Calculation issues (with corrected calc IDs)
Arithmetic in all cited calcs recomputes correctly. Problems are in inputs, definitions and comparability.

1. **Hybrid TCO is not comparable to Build/Buy (your point b).** C-00298d prices Hybrid as "pilot, then Buy scale-up" (A8: "no in-house Build included"). Hybrid is Buy with a slower year 1. The brief defines Hybrid as buy a pilot and keep a year-2 Build option. Adding that path gives 630k (no licence overlap) or 720k (half-year overlap) [E:C-88ed71]. That is above Buy (600k) and Build (610k) at base. The "Hybrid ~EUR 100k cheaper" claim holds only if the year-2 decision is "stay with Buy". Hybrid scoring Cost 4 versus Buy 3 should be withdrawn, or Hybrid split into Hybrid-to-Buy and Hybrid-to-Build. Hybrid's break-even net saving is 8.5% [E:C-004707] versus 9.1% for Buy and 10.1% for Build. That edge comes purely from the cost assumption.
2. **Timeline definitions differ (Platform).** Build C-6eabaa (29 weeks) includes hardening. Buy/Hybrid C-85a9ed (23 weeks) does not. Like-for-like to end of pilot, Build is 26 / 42 / 19 weeks (base / downside / upside) [E:C-ef082d]. Base Build therefore sits exactly on the 26-week window, not clearly past it. The Speed gap (2 vs 4) is narrower than presented. Buy's 23-week base has only 3 weeks of margin, and its downside is 38.
3. **Value inputs (your point a).** The Financial Analyst's A4 base of 8% net is asserted, not derived. Against the other two models it is 0.8x Strategy base (10%) and 1.11x AI Advisory (7.2%). Its downside of 4% is more optimistic than both (1.33x Strategy's 3%, 2.0x AI's 2%) [E:C-ac2cd6]. Base-case net benefit (3-yr) at the other drivers [E:C-086a79]:
   - at AI 7.2%: Build -177k, Buy -127k, Hybrid -76k
   - at Strategy 10%: Build -8k, Buy +57k, Hybrid +88k
   - at AI downside 2%: Build -490k, Buy -469k, Hybrid -382k

   Ranking is stable, with Hybrid-to-Buy ahead, but the sign of the base result is not.
4. **Buy price is unevidenced.** A7's licence of 120-260k a year implies EUR 2,667 / 4,000 / 5,778 per agent per year [E:C-618056]. No official vendor price was found (NOT_FOUND), so Buy and Hybrid TCO are modelled only.
5. **Ledger hygiene.** Basis fields cite consultant-local `NEW-n` IDs that mean different things per consultant (NEW-1 is Strategy's share in one ledger line and Finance's % saved in another). They no longer resolve to the register. Duplicate IDs C-a41f75 and C-a777c3 are written twice. Finance's yr-one ramp (20/40/15%) is not tied to the Platform timelines. Buy/Hybrid path inputs (config 4, eval 3, pilot 6) are not in the register.

### Suspected hallucinations
- AI Advisory claim 1 mixes a fact with general knowledge, but is tagged [F:S1]. Split it: [F:S1] for the corpus size and [K] for the ladder.
- AI A23 says "order of magnitude" impact. The range 5-20% is about 4x. Downgrade.
- Sector Expert [K] claims on works-council triggers in NL/BE and conduct duty are regulation scope. Verify, or tag as [E]. The Risk Advisor's EU AI Act tier is correctly Low confidence. Strategy's [K] that "vendor copilots exist" is fine.
- Strategy finding 6 says waiting forgoes "about EUR 274k". That is gross value, and base net benefit is negative. Restate as net or remove.
- Strategy and AI Advisory compare annual gross value to the one-year budget ("only upside exceeds EUR 400k"). That is not like-for-like. Drop it.

### Cross-workstream contradictions
- **Value drivers (a).** Strategy A20 x A21 gives 50% x 20% = 10% gross. AI Advisory A23 x A24 gives 60% x 12% = 7.2%. Finance A4 gives 8% net. Best supported is A4, for three reasons. It is the only one carried through TCO, break-even and sensitivity. It is explicitly net of adoption. Its base sits between the other two. Its weakness is the downside. **Recommendation:** the synthesis should use one set. Headline net saving is 4% / 8% / 15% base, with the downside lowered to about 3% (Strategy's downside; AI Advisory's is 2%). Present A20 x A21 as the decomposition the pilot measures. Retire A23/A24. Merge A10/A22, which are the same assumption. State plainly that all of it is [A], with no source.
- Control scores for Wait: Platform 1 vs others 2. Build Control: Strategy 4 vs AI Advisory and Platform 5.
- Hybrid Value equals Buy Value in every model, despite Finance's own 15% vs 40% year-one ramp.

### Coverage gaps
- No ticket-type mix, French share or peak data. The Sector Expert's peak-season point never enters the value model.
- The Hybrid year-2 gate (thresholds, owner) is not priced.
- Build run cost excludes on-call and ops (Platform flag). DPIA, pen-test and eval-set costs are not in any option (Risk flag).
- The works-council lead time is not in any timeline.
- Q1 and Q2 rest on [A] only.

### Scoring inconsistencies
- Finance says Build and Buy TCO are within about 2% and "cost does not separate them", yet scores Cost 2 vs 3.
- Risk gives Hybrid 4 and Buy 3, though its own matrix shows the same vendor GDPR rating for the pilot. The difference rests on reversibility only.
- Risk says Wait has the lowest new risk, but scores it equal to Hybrid.

### Abstention review
- Finance's missing vendor quote is blocking for Buy and Hybrid TCO. It cannot be answered from web research (NOT_FOUND), so route it to the client via an RFP or quote.
- The ticket-share and time-saved gap is answered only by the pilot, not by another workstream.
- The ticketing tool, landing zone and works-council status are client questions. They are blocking for Speed.

### Overall evidence quality: Weak
Arithmetic is sound, but every cost, price and value driver is an unsourced [A]. Hybrid's cost advantage depends on a definition that excludes the year-2 decision. The Hybrid-to-Buy ranking holds across all three value models, but the sign of net benefit does not.

### Corrections adopted and rejected
- Adopted: single value-driver set (A28) replacing three separate models.
- Adopted: Hybrid recast as pilot-then-buy; pilot-then-build costed separately [E:C-88ed71] and its break-even computed [E:C-8e1e67].
- Adopted: Hybrid Cost score corrected from 4 to 3 [E:C-e344cf].
- Adopted: Challenge Partner's evidence sprint ('wait-plus') as the first phase, with kill criteria.
- Adopted: compare annual gross value with TCO, not with the one-year budget.
- Rejected: none.

## 8. Partner synthesis

See executive-brief.html. Governing thought: do not build now; run an evidence sprint, then an eval-gated vendor pilot, and scale only above the break-even saving [E:C-004707].

## 9. Guardrail validation

passed with 0 errors after 1 fix loop; 47 warnings (8 in quoted consultant text, 39 ledger basis IDs from before the --by flag existed).

First run: 3 errors, all in the Partner's own brief (multi-calc paragraphs were checked tag by tag). Fixed in guardrails.py and re-run.

Agent budget used: 9 of 10 agent runs (6 workstreams, 1 researcher, 2 Red Team)

---

*Claim tags: F = fact with a source ID (S#), E = estimate (C- IDs come from
the calculation ledger), A = assumption (A#), K = general knowledge. This is
decision support, not legal, tax, medical, security-assessment or investment advice.*
