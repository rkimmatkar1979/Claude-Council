# Framework Library

Pick 4-6 frameworks per engagement. All quantitative frameworks (TCO, NPV,
ROI, unit economics, scoring, sensitivity) are executed with `scripts/calc.py`,
never by hand. Start from the decision type, then adjust
for the sector. Each framework must answer part of the key question; if you
cannot say which sub-question it answers, drop it.

## Selection by decision type

| Decision type | Core frameworks | Useful additions |
| --- | --- | --- |
| Market entry / expansion | TAM/SAM/SOM, Porter's Five Forces, PESTLE, entry-mode analysis (organic / partner / acquire) | Ansoff Matrix, CAGE distance (international), scenario planning |
| Pricing | Willingness-to-pay, value-based pricing, unit economics, price-volume sensitivity | Good-better-best tiering, competitor price mapping, Kano |
| New product / launch | Jobs-to-be-Done, TAM/SAM/SOM, unit economics, pilot design | Kano, Three Horizons, go-to-market channel fit |
| Build vs buy vs partner | Build/buy/partner matrix, total cost of ownership, capability gap analysis | Value chain, vendor risk, switching-cost analysis |
| Investment / capital allocation | NPV/IRR, payback, scenario and sensitivity tables, opportunity cost | Real options, portfolio (BCG matrix), reversibility test |
| M&A / partnership | Strategic fit, synergy sizing (cost vs revenue), valuation range, integration risk | McKinsey 7S (culture fit), PESTLE, Five Forces post-deal |
| Organization / hiring / talent | McKinsey 7S, capability gap analysis, RACI, cost-per-output | Span of control, build vs hire vs contract, change management (Kotter) |
| Operations / cost reduction | Value chain, process mapping, Pareto (80/20), lean waste analysis | Benchmarking (as labelled ranges), zero-based budgeting, critical path |
| Go-to-market / growth | Customer segmentation, channel economics (CAC by channel), funnel analysis, 4Ps/7Ps | Jobs-to-be-Done, positioning map, AARRR metrics |
| Strategy / positioning | Where-to-play / How-to-win, Five Forces, SWOT (only as a summary), positioning map | Blue Ocean (ERRC grid), Three Horizons, core competence |
| Turnaround / crisis | Cash runway, 13-week cash flow, Pareto of losses, stakeholder map | Scenario planning, triage matrix, reversibility test |
| AI use-case selection / AI strategy | Use-case value x feasibility x risk matrix, AI maturity assessment, ROI scenarios | Three Horizons, NIST AI RMF (map), change management |
| AI build vs buy vs RAG vs fine-tune | Approach ladder (prompt, RAG, agents, fine-tune, train), eval plan, inference unit economics (`calc.py`) | TCO (`calc.py tco`), vendor lock-in analysis, data-protection review |
| AI governance / compliance | NIST AI RMF, EU AI Act risk tiers, ISO/IEC 42001 controls, risk matrix | RACI for accountability, incident response plan |
| Data platform / analytics modernization | Data maturity (DAMA-DMBOK), use-case value/feasibility, TCO, metric tree | 6Rs migration, CRISP-DM, build vs buy |
| Cloud migration / platform architecture | 6Rs of migration, Well-Architected pillars, TCO with scenarios, critical path | FinOps lifecycle, STRIDE, strangler fig |
| Internal developer platform / DevEx | Team Topologies (platform as product), DORA metrics, platform maturity, build vs buy | SLO / error budgets, developer survey, adoption funnel |
| Frontend rewrite / modernization | Strangler-fig vs rewrite, rendering-strategy matrix, Core Web Vitals baseline, team-skills fit | HEART, design system maturity, performance budget |
| Digital experience / conversion | HEART, Jobs-to-be-Done, funnel analysis, WCAG 2.2 audit | Experiment design (A/B), Core Web Vitals |
| Personal career / finance | Weighted decision matrix, opportunity cost, downside protection, reversibility test | Expected value with ranges, skills/market fit, regret minimization |

## Framework notes

Short reminders on how to apply each one well. Avoid the common misuses.

- **SCQ (Situation, Complication, Question)**: always used in scoping.
- **Issue tree / MECE**: always used in Phase 3. Branches must not overlap and
  together must cover the whole question.
- **Hypothesis-driven approach**: state the answer early and try to break it.
- **Porter's Five Forces**: rate each force Low/Medium/High *for this specific
  market*, and say what drives the rating. Conclude on attractiveness.
- **PESTLE**: only include factors that actually affect the decision.
  A full generic list is padding.
- **SWOT**: weak as analysis, fine as a summary. Never let it be the only framework.
- **TAM/SAM/SOM**: compute bottom-up (customers x price x frequency) as well as
  top-down. If the two disagree by more than 3x, explain why.
- **Unit economics**: CAC, LTV, contribution margin, payback months. Show the formula.
- **NPV/IRR**: state the discount rate and horizon. Give a scenario range,
  not one number.
- **Sensitivity analysis**: vary the 2-3 most uncertain inputs and show which
  one flips the decision.
- **Jobs-to-be-Done**: describe the job as progress the customer wants, and
  what they "fire" to hire you.
- **Ansoff Matrix**: classify each option (penetration, product development,
  market development, diversification) and note that risk rises toward diversification.
- **Where-to-play / How-to-win**: choose segments, channels and geographies,
  then the advantage that wins there.
- **McKinsey 7S**: check alignment of strategy, structure, systems, shared
  values, style, staff and skills. Focus on the misalignments.
- **Value chain**: locate where value and cost are created; find the step to fix.
- **Build/buy/partner**: compare time-to-value, cost, control, capability
  building and exit options.
- **Pre-mortem**: imagine the decision failed; list the causes; turn the top ones into mitigations.
- **Reversibility test**: one-way doors (hard to undo) need more evidence than
  two-way doors (cheap to reverse). Say which kind this decision is.
- **Weighted decision matrix**: criteria and weights agreed in scoping, scores
  1-5 with reasons, weighted totals, plus a weight-sensitivity check.
- **Blue Ocean / ERRC grid**: Eliminate, Reduce, Raise, Create versus the industry norm.
- **Three Horizons**: H1 defend the core, H2 build emerging, H3 create options.
- **Approach ladder (AI)**: prompt engineering, then RAG, then tools/agents,
  then fine-tuning, then training. Justify each rung with an eval that the
  rung below failed.
- **Eval plan**: test set from real tasks, acceptance threshold per metric,
  human review sample, regression on every change.
- **Use-case value x feasibility x risk**: score each candidate 1-5 on each
  axis with `calc.py score_matrix`; start top-right with low risk.
- **NIST AI RMF**: Govern, Map, Measure, Manage. Use it to structure the risk
  workstream for any AI decision.
- **EU AI Act risk tiers**: classify the use case (prohibited, high-risk,
  transparency obligations, minimal). Classification and dates go on the Verify list.
- **6Rs of migration**: classify each workload: rehost, replatform, refactor,
  repurchase, retire, retain.
- **Well-Architected pillars**: reliability, security, cost, performance,
  operational excellence, sustainability. Score options against each.
- **DORA four keys**: deployment frequency, lead time, change failure rate,
  time to restore. Baseline before and target after.
- **Team Topologies**: stream-aligned, platform, enabling and complicated-subsystem
  teams; check cognitive load.
- **SLO / error budget**: define the user-facing reliability target before
  choosing infrastructure.
- **Strangler fig**: replace a legacy system piece by piece behind a routing
  layer; prefer it to big-bang rewrites.
- **Rendering-strategy matrix**: CSR / SSR / SSG / ISR / islands against SEO,
  personalization, data freshness, infrastructure cost and team skills.
- **HEART**: happiness, engagement, adoption, retention, task success, each
  with goals, signals and metrics.
- **Kotter's 8 steps**: for decisions whose main risk is people adopting the change.
