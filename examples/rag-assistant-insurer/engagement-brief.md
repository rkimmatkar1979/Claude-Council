# Engagement brief

Mode: Full. Sector: Financial services / Insurance (motor and home, NL and BE).
Decision type: AI build vs buy vs RAG. Practices: AI Advisory, Platform Engineering (+ Sector Expert).

## SCQ
- Situation: A 200-person motor and home insurer in the Netherlands and Belgium runs a 45-agent support team handling about 40,000 tickets a month at a 9-minute average handling time and EUR 38/h loaded cost [F:S1]. It has ~3,000 policy PDFs, two ML engineers, and runs on Azure [F:S1].
- Complication: Leadership wants an AI assistant live within 6 months with a year-one budget of about EUR 400k, under GDPR [F:S1].
- Key question: Which option best improves support productivity within 6 months and EUR 400k in year one at acceptable risk: build an in-house RAG assistant, buy a vendor support copilot, wait a year, or pilot-first hybrid?

## Options
1. Build: in-house RAG assistant on Azure over the policy PDFs, integrated into the ticketing tool.
2. Buy: vendor support copilot (agent-assist) configured on the policy documents.
3. Wait: no investment for 12 months; revisit when the market matures.
4. Hybrid: buy a vendor copilot for a gated pilot now; keep an in-house build as a year-2 option based on pilot evidence. (Added by the Partner.)

## Objective and constraints
- Objective: reduce handling time and improve answer consistency for support agents.
- Constraints: ~EUR 400k year one [F:S1] (covers one-off and run costs [A:A2]); live within 6 months [F:S1]; GDPR and EU data residency [F:S1]; 2 ML engineers [F:S1]; Azure [F:S1]; agent-facing in phase one [A:A3].

## Success criteria (weights sum to 100)
- Value: productivity gain (handling time saved) - 25
- Speed: live within 6 months - 20
- Cost: 3-year TCO and year-one fit within budget - 20
- Risk & compliance: GDPR, answer accuracy, regulatory and vendor risk - 20
- Control: strategic capability, flexibility, lock-in avoidance - 15

## Starting hypothesis
Hybrid wins: buy a vendor copilot for an eval-gated agent-assist pilot now, and decide on an in-house build in year 2 based on measured results.

## Issue tree (MECE) and owners
- Q1 Value: How much handling time can an assistant realistically save, on which ticket types, and what is it worth? - Strategy & Value Lead (value case), Financial Analyst (valuation)
- Q2 Economics: What are year-one cost and 3-year TCO / payback for each option, and do they fit EUR 400k? - Financial Analyst
- Q3 Feasibility: Can each option reach acceptable answer quality and go live within 6 months with 2 ML engineers on Azure? - Platform Engineering Lead (build/integration/hosting), AI Advisory Lead (approach, evals, vendor fit)
- Q4 Risk & compliance: What are the GDPR, accuracy, insurance-conduct, AI-regulation and vendor-lock-in risks of each option? - Risk, Security & Governance Advisor; Sector Expert (insurance-specific)
- Q5 Strategy: Is an in-house assistant a differentiating capability worth owning, or a commodity to buy? - Strategy & Value Lead, AI Advisory Lead

## Sector Expert persona
Former head of customer operations at a mid-size Dutch non-life insurer, 15 years in claims and policy servicing, has led two contact-centre tooling roll-outs and dealt with the Dutch conduct regulator.

## Frameworks (owner)
- Value tree / Jobs-to-be-Done for agent tasks - Strategy & Value Lead
- TCO, ROI and payback with scenarios and sensitivity via calc.py - Financial Analyst
- AI approach ladder (prompt -> RAG -> fine-tune) and eval plan - AI Advisory Lead
- Build/buy/partner + Well-Architected (security, reliability, cost) - Platform Engineering Lead
- Risk matrix + pre-mortem + EU AI Act risk-tier screening + reversibility test - Risk, Security & Governance Advisor
- Insurance sector playbook (financial services) - Sector Expert
