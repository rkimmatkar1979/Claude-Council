# Practice Playbooks

The firm has four delivery practices. Each practice lead brings the playbook
below into the engagement. The sector playbook (`sector-playbooks.md`) covers
the client's industry; these cover the technical domain of the decision.

Benchmarks and thresholds below are general orientation ([K]). Anything
version-, price- or regulation-specific must go on the **Verify before acting**
list (see `accuracy-protocol.md`, rule 7).

---

## AI & Data Insights

**Owns questions like:** Is our data good enough for this? Which analytics or
ML use case first? Warehouse vs lakehouse? How do we measure impact?

- **Critical factors**
  - Data readiness: availability, quality (completeness, accuracy, timeliness),
    lineage, ownership, access rights and consent for the intended use.
  - A decision the insight will change, and a named owner who will act on it.
  - Baseline and a measurable target metric agreed before any build.
  - Data volume and labelling cost for supervised ML; drift and refresh cadence.
  - Semantic layer and metric definitions (one definition of "active customer").
- **Common failure modes**
  - Dashboards nobody uses because no decision depends on them.
  - Models trained on data that will not exist at prediction time (leakage).
  - Pilot accuracy that collapses in production because of distribution shift.
  - Data platform built before a single valuable use case is proven.
- **Metrics that matter**: time-to-insight, adoption of dashboards/models by the
  decision owner, model performance vs. baseline on a held-out set, data quality
  SLA, cost per query/pipeline, business KPI moved.
- **Frameworks**: data maturity assessment (DAMA-DMBOK dimensions), use-case
  value/feasibility matrix, analytics maturity (descriptive to prescriptive),
  CRISP-DM, metric tree (north-star to input metrics), experiment design (A/B, holdout).
- **Hallucination traps**: dataset sizes, accuracy figures and benchmark scores
  that sound precise. Demand the client's actual numbers or mark as [A].

## Platform Engineering

**Owns questions like:** Build an internal developer platform? Kubernetes or
managed PaaS? Cloud migration path? Multi-cloud? How to cut cloud spend?

- **Critical factors**
  - Who the platform's customers are (which teams), what slows them today,
    and whether they will adopt a paved road voluntarily.
  - Team size and cognitive load: a platform needs a dedicated team to own it.
  - Reliability targets (SLOs) and the on-call model.
  - Security and compliance baseline: identity, secrets, network policy,
    supply-chain security, audit logging.
  - FinOps: unit cost (cost per request/customer/environment), commitments,
    idle resources, egress.
  - Lock-in and exit cost versus speed from managed services.
- **Common failure modes**
  - Building a platform for 5 teams with the complexity needed for 500.
  - Kubernetes adopted without the people to run it.
  - Lift-and-shift migration that raises cost without changing architecture.
  - Platform team builds features nobody asked for; adoption is mandated, not earned.
  - Big-bang migrations without a strangler path or rollback.
- **Metrics that matter**: DORA four keys (deployment frequency, lead time for
  changes, change failure rate, time to restore), developer satisfaction,
  onboarding time to first deploy, SLO attainment, cloud unit cost, platform adoption rate.
- **Frameworks**: DORA metrics, Team Topologies (platform as a product),
  platform maturity model, Well-Architected pillars (reliability, security,
  cost, performance, operations, sustainability), 6Rs of migration
  (rehost, replatform, refactor, repurchase, retire, retain), FinOps lifecycle,
  SLO / error budgets, build-vs-buy (TCO via `calc.py tco`).
- **Hallucination traps**: cloud list prices, instance specs, service limits,
  product feature availability by region. Always on the Verify list.

## AI Advisory

**Owns questions like:** Where should we use generative AI? Build vs buy vs
fine-tune vs RAG? How do we govern AI? Is this use case compliant? What is the ROI?

- **Critical factors**
  - Use case value vs. feasibility vs. risk. Start where errors are cheap and
    detectable, with a human in the loop.
  - Approach ladder, cheapest first: prompt + off-the-shelf model, then
    retrieval (RAG) on the client's content, then tool use / agents, then
    fine-tuning, then training. Climb only when the lower rung demonstrably fails.
  - Evaluation before rollout: a labelled test set, acceptance thresholds,
    regression evals on every model or prompt change.
  - Unit economics of inference: tokens per task x price x volume, latency
    budget, caching; compare with the human cost of the task (`calc.py`).
  - Governance: risk classification of the use case, data protection, IP and
    confidentiality of inputs and outputs, transparency to end users,
    monitoring, incident response, accountable owner.
  - Change management: who loses or gains work, training, trust.
- **Common failure modes**
  - "AI strategy" with no prioritized use cases or owners.
  - Proof-of-concept demos that never reach production because there is no
    evaluation, no integration path, or no budget for running costs.
  - Fine-tuning when retrieval or better prompts would have worked.
  - Sending confidential or personal data to a model without a legal basis or
    the right contract terms.
  - Measuring activity (prompts sent) instead of outcomes (time saved, errors avoided).
- **Metrics that matter**: task success rate on evals, human-review override
  rate, cost per task vs. human baseline, latency, adoption, incidents.
- **Frameworks**: use-case prioritization (value x feasibility x risk),
  AI maturity assessment, build/buy/fine-tune/RAG ladder, NIST AI RMF
  (govern, map, measure, manage), ISO/IEC 42001 (AI management system),
  EU AI Act risk tiers (unacceptable, high, limited transparency, minimal),
  eval plan design, ROI via `calc.py roi` / `scenarios`.
- **Hallucination traps**: model names, context sizes, model prices, benchmark
  results and regulatory deadlines change often. Never state them as facts
  without a dated source; put them on the Verify list.
- **Always refer** to legal counsel for regulatory classification and data-protection basis.

## Frontend & Digital Experience

**Owns questions like:** Rewrite or refactor the frontend? Which framework or
rendering strategy? Do we need a design system? Micro-frontends? How to fix
conversion or performance?

- **Critical factors**
  - User outcome first: which journeys matter and how they perform today
    (task success, conversion, drop-off).
  - Performance: Core Web Vitals (loading, interactivity, visual stability)
    on real-user data, especially on mid-range mobile devices.
  - Accessibility: WCAG 2.2 AA conformance, which is a legal requirement in
    many markets and a quality signal everywhere.
  - Rendering strategy fit: client-side, server-side, static, incremental,
    or islands, based on SEO needs, personalization and data freshness.
  - Team skills, hiring market, and the cost of carrying two stacks during migration.
  - Design system maturity: shared tokens and components, ownership, adoption.
- **Common failure modes**
  - Big-bang rewrite that freezes features for a year and loses to the old app.
  - Framework choice driven by trend rather than team skills and constraints.
  - Micro-frontends adopted by a single team (all the overhead, none of the autonomy).
  - Accessibility treated as a final QA step instead of a design constraint.
  - Optimizing lab scores while real users on slow devices still suffer.
- **Metrics that matter**: Core Web Vitals (field data), conversion and task
  completion, accessibility issues by severity, bundle size, release frequency,
  design-system adoption, front-end error rate.
- **Frameworks**: strangler-fig migration, rendering-strategy decision matrix,
  HEART (happiness, engagement, adoption, retention, task success),
  design system maturity model, WCAG 2.2 audit, performance budget,
  Jobs-to-be-Done for key journeys.
- **Hallucination traps**: framework version features, browser support
  details and exact metric thresholds. Put them on the Verify list.
