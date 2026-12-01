# Consulting Council

**A Claude Code skill that runs your technology and business decisions through
a simulated AI consultancy, with guardrails enforced in code.**

Ask Claude a hard question and you usually get one confident opinion. Consulting
Council handles it the way a technology consultancy would. An Engagement Partner
scopes the problem, picks the frameworks that fit your field, and staffs
specialists from four practices to work independently:

- AI & Data Insights
- Platform Engineering
- AI Advisory
- Frontend & Digital Experience

A Red Team then audits their work, and you get a recommendation you can defend
in front of a board, an architecture review or an auditor.

Unlike a plain prompt, its accuracy rules are **enforced by scripts**. Numbers
come from a deterministic calculator, every claim has to point to a source, and
a validator blocks the report until it does.

Runs inside Claude Code. No API keys, no external services, no package installs.
It only needs Python 3.9+.

---

## How an engagement runs

```
 Your question
      │
      ▼
 1. Intake ─────────── redact PII & secrets → evidence register (S1, S2, …)
      │                SCQ problem statement, options, weighted success criteria
      ▼                ≤ 3 clarifying questions if something critical is missing
 2. Classify ───────── client sector + decision type + practices involved
      │                → sector & practice playbooks, 4-6 frameworks
      ▼
 3. Issue tree ─────── MECE sub-questions + a starting hypothesis to test
      │
      ▼
 4. Workstreams ────── up to 6 consultants in parallel (sonnet)
      │                Strategy & Value · Finance · Risk, Security & Governance
      │                + practice leads: AI & Data · Platform · AI Advisory · Frontend
      ▼                each returns a report + a strict JSON handoff
 5. Close gaps ─────── INSUFFICIENT_DATA → ask you, or a researcher with sourced,
      │                dated answers (haiku), or disclose the gap; never guess
      ▼
 6. Red Team ───────── Challenge Partner (opus) attacks the logic
      │                Quality Reviewer (sonnet) recomputes numbers, hunts hallucinations
      ▼
 7. Synthesis ──────── Pyramid Principle; options scored by calc.py, not by feel
      │
      ▼
 8. Validate ───────── guardrails.py check: blocks release until every claim is bound
      │
      ▼
 executive-brief.html  +  workpapers.md  +  evidence.json  +  calc-ledger.jsonl
```

## Guardrails

| Guardrail | What it does | Enforced by |
| --- | --- | --- |
| **Zero LLM math** | Agents never do arithmetic in text. TCO, NPV, IRR, ROI, payback, unit economics, sensitivity, scenarios and the scoring matrix all run in `calc.py`. Every result gets a stable ID in a ledger. | `scripts/calc.py`, validator |
| **Claim-to-source binding** | Every claim is tagged: `[F:S2]` fact with a source, `[E:C-3fa9c1]` calculated estimate, `[A:A1]` assumption, `[K]` general knowledge. Unknown IDs fail validation. | `guardrails.py check` |
| **Number matching** | If a sentence cites a calculation, its numbers must match that calculation's output. | `guardrails.py check` |
| **Structured handoffs** | Consultants return a JSON handoff with status, confidence, tagged claims, 1-5 scores, assumptions and missing data. | `guardrails.py check` |
| **Abstention over guessing** | Consultants return `INSUFFICIENT_DATA` instead of making things up. Gaps get answered by you, by a sourced researcher, or disclosed. A hidden gap fails validation. | protocol + validator |
| **PII & secret redaction** | Emails, phone numbers, cards, IBANs, SSNs, API keys, tokens, private keys and connection strings are redacted before agents see them, and deliverables are scanned again. | `guardrails.py redact` |
| **Tool whitelisting** | Consultants can only read files and run the calculator. Only the researcher can browse. No agent can write files. | `agents/*.md` |
| **Budget & circuit breakers** | At most 10 agent runs per full engagement (4 in quick mode) and at most 2 validator fix loops. After that it delivers with the gaps disclosed. | `guardrails.py budget` |
| **Cost-aware model routing** | Sonnet for workstreams, Haiku for research, Opus only for the Challenge Partner. | `agents/*.md`, SKILL.md |
| **Verify-before-acting list** | Fast-changing facts are listed for you to confirm instead of being stated as fact: model prices, cloud prices, versions, benchmarks, regulation dates. | protocol + brief section |

## The practices

| Practice | Typical questions | Frameworks it brings |
| --- | --- | --- |
| **AI & Data Insights** | Is our data ready? Which analytics/ML use case first? Warehouse or lakehouse? | Data maturity (DAMA-DMBOK), value/feasibility matrix, metric trees, CRISP-DM, experiment design |
| **Platform Engineering** | Build an internal developer platform? Kubernetes or PaaS? Cloud migration? Cut cloud spend? | DORA metrics, Team Topologies, Well-Architected, 6Rs, FinOps, SLOs, TCO |
| **AI Advisory** | Where to use GenAI? Build vs buy vs RAG vs fine-tune? AI governance and compliance? | Approach ladder, eval plans, inference unit economics, NIST AI RMF, ISO/IEC 42001, EU AI Act risk tiers |
| **Frontend & Digital Experience** | Rewrite or refactor? Which rendering strategy? Design system? Micro-frontends? | Strangler fig, rendering-strategy matrix, Core Web Vitals, WCAG 2.2, HEART |

A core team is always staffed:

- **Strategy & Value Lead**
- **Financial Analyst**, who works only through `calc.py`
- **Risk, Security & Governance Advisor**

A **Sector Expert** joins when industry factors matter. There are 12
built-in industry playbooks, among them SaaS, fintech, healthcare, retail,
manufacturing and public sector.

## Install

You need [Claude Code](https://docs.claude.com/en/docs/claude-code) and Python 3.9+.

Clone the skill into your skills folder:

```bash
git clone https://github.com/rkimmatkar1979/Claude-Council.git ~/.claude/skills/consulting-council
```

Then install the agent definitions. This enforces each agent's tool list and model:

```bash
mkdir -p ~/.claude/agents && cp ~/.claude/skills/consulting-council/agents/*.md ~/.claude/agents/
```

Start a new Claude Code session. The skill still works without the agent
files, but tool restrictions then rely on the prompts alone.

## Usage

```
Consult on this: we're a 200-person insurer. Support handles 40k tickets a month.
Should we build our own RAG assistant on our policy documents, buy a vendor
copilot, or wait a year? Budget ~€400k, two ML engineers, EU customers.
```

More examples:

- `Run the consulting council: move our 30 services from VMs to Kubernetes or to a managed PaaS?`
- `Bring in the consultants: rewrite our AngularJS customer portal in React, or strangle it page by page?`
- `Give me a consulting view: which 3 of these 12 AI use cases should we fund first?`
- `Quick read: do we need a design system for 3 product teams?`

Say **"quick"** for 3 consultants and no separate Red Team.

**For sharper output** give real numbers: budget, team size, volumes, current
costs and timelines. Say how sensitive your data is and how much risk you can
take. If you have docs in the project (`CLAUDE.md`, `docs/`, architecture
notes), the skill reads the relevant ones and cites them.

## What you get

Each engagement writes `./engagements/<timestamp>-<slug>/`:

| File | Contents |
| --- | --- |
| `executive-brief.html` | Governing thought, recommendation, "do this first", three key arguments, options scoring, risks, assumptions to validate, 30/60/90-day plan, disagreements, Red Team challenges, verify-before-acting list, data gaps, evidence register |
| `workpapers.md` | Full audit trail: scoping, staffing, issue tree, every workstream report, gap handling, Red Team, corrections adopted or rejected, and the validator result |
| `evidence.json` | Every source (S#) and assumption (A#) |
| `calc-ledger.jsonl` | Every calculation with its inputs, outputs and stable ID |
| `workstreams/` | Each consultant's report and JSON handoff |

## The calculator

The scripts can also be used on their own:

```bash
python3 scripts/calc.py list
python3 scripts/calc.py tco '{"years":3,"rate":0.08,"options":{"Build":{"upfront":250000,"annual":120000},"Buy":{"upfront":20000,"annual":[150000,160000,170000]}}}'
python3 scripts/calc.py score_matrix '{"weights":{"Cost":40,"Speed":30,"Control":30},"scores":{"Build":{"Cost":2,"Speed":2,"Control":5},"Buy":{"Cost":4,"Speed":5,"Control":2}}}'
python3 scripts/guardrails.py redact notes.txt
```

## Repository layout

```
├── SKILL.md                        Engagement workflow (skill entry point)
├── agents/                         Tool-restricted agent definitions (consultant, reviewer, researcher)
├── references/
│   ├── team.md                     Roster, staffing rules, model routing, prompt wrapper
│   ├── accuracy-protocol.md        Claim tags, zero-math rule, abstention, JSON handoff
│   ├── practice-playbooks.md       AI & Data, Platform, AI Advisory, Frontend
│   ├── sector-playbooks.md         12 industry playbooks
│   ├── framework-library.md        Frameworks by decision type + how to apply them
│   ├── red-team.md                 Challenge Partner and Quality Reviewer
│   └── synthesis.md                Partner synthesis output contract
├── scripts/
│   ├── calc.py                     Deterministic calculator + ledger
│   └── guardrails.py               Redaction, budget breaker, deliverable validator
├── assets/templates/               Executive brief (HTML) and workpapers (Markdown)
└── tests/                          Unit and guardrail tests (stdlib unittest)
```

Run the tests with `python3 -m unittest discover -s tests -v`.

## Limitations

- The guardrails check structure and binding: that every claim points to a
  source and every number to a calculation. They cannot prove a cited source
  says what the claim says. The Quality Reviewer checks that, and you should
  too for anything important.
- Agent tool lists are enforced only when the `agents/` files are installed.
- Without web tools, research gaps cannot be closed automatically. They are
  disclosed instead.

## When not to use it

- Factual questions with one right answer.
- Writing or coding tasks.
- Low-stakes choices.
- Decisions you've already made and only want validated.

## Disclaimer

Consulting Council is a decision-support tool. It is not a substitute for
professional legal, tax, medical, security-assessment, financial or investment
advice. Where a decision touches those areas, the brief names the specialist to consult.

## License

[MIT](LICENSE)
