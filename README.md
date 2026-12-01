<div align="center">

# Consulting Council

### Run decisions through a consultancy, not a single prompt

A Claude Code skill that staffs a team of AI consultants on your question.
They work in parallel, a Red Team challenges their work, and the final brief
is released only when every number and claim traces back to evidence.

[![tests](https://github.com/rkimmatkar1979/Claude-Council/actions/workflows/tests.yml/badge.svg)](https://github.com/rkimmatkar1979/Claude-Council/actions/workflows/tests.yml)
![Claude Code skill](https://img.shields.io/badge/Claude%20Code-skill-0b2545)
![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-13807a)
![Dependencies: none](https://img.shields.io/badge/dependencies-none-13807a)
[![License: MIT](https://img.shields.io/badge/license-MIT-0b2545)](LICENSE)

[How it works](#how-an-engagement-runs) · [The team](#the-team) · [Guardrails](#guardrails) · [Sample output](#sample-output) · [Install](#install) · [Claude chat](#use-it-in-claude-chat-claudeai-desktop-and-mobile-apps) · [Usage](#usage)

<br>

<img src="docs/images/sample-brief-top.png" alt="Executive brief produced by Consulting Council" width="820">

<sub>The first screen of the executive brief from the <a href="examples/rag-assistant-insurer/">sample engagement</a>. It was recorded with v1, which produced an HTML page; briefs are now short Markdown documents.</sub>

</div>

---

## Why this exists

When you ask a model a hard question, three things usually go wrong:

1. **You get one opinion.** It is often shaped by how you phrased the question,
   with no one arguing the other side.
2. **Numbers are made up.** Market sizes, prices and ROI figures sound precise
   but come from nowhere, and the arithmetic is done in the model's head.
3. **There is no audit trail.** You can't tell which parts are facts, which are
   estimates and which are guesses.

Consulting Council fixes these by copying how a good consultancy works:

- Specialists from the right practices analyse the problem independently.
- A Red Team attacks their conclusions.
- A partner synthesises the answer.

Unlike a prompt, its accuracy rules are **enforced by Python scripts**.
Numbers come from a deterministic calculator, every claim must point to a source
or a calculation, and a validator blocks the report until it does.

It runs inside Claude Code with no API keys, no external services and no
package installs. It only needs Python 3.10+.

## How an engagement runs

<img src="docs/images/engagement-flow.svg" alt="The 8 phases of an engagement" width="100%">

**Phases 1–3: scoping.** The Engagement Partner redacts personal data, builds
an evidence register, writes the problem as Situation, Complication, Question,
and breaks it into an issue tree with a starting hypothesis.

**Phase 4: analysis.** Up to six consultants work in parallel without seeing
each other's work, so they can't anchor on one another.

**Phases 5–6: challenge.** Missing data is never guessed: it goes to you, to a
researcher who must cite a dated source, or into a "Data gaps" section. The Red
Team then attacks the work.

**Phases 7–8: synthesis.** Options are scored by code. The validator then
refuses to release the brief until every claim is bound to evidence.

## The team

<img src="docs/images/team.svg" alt="Engagement Partner, core team, practice leads, specialists and Red Team" width="100%">

### The practices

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

## Guardrails

<img src="docs/images/guardrails.svg" alt="How a number earns its place in the brief" width="100%">

| Guardrail | What it does | Enforced by |
| --- | --- | --- |
| **Zero LLM math** | Agents never do arithmetic in text. TCO, NPV, IRR, ROI, payback, unit economics, sensitivity, scenarios and the scoring matrix all run in `calc.py`. Every result gets a stable ID in a ledger. | `scripts/calc.py`, validator |
| **Claim-to-source binding** | Every claim is tagged: `[F:S2]` fact with a source, `[E:C-3fa9c1]` calculated estimate, `[A:A1]` assumption, `[K]` general knowledge. Unknown IDs fail validation. | `guardrails.py check` |
| **Number matching** | If a paragraph cites a calculation, its numbers must match that calculation's inputs or outputs. | `guardrails.py check` |
| **Break-evens by solver** | "At what price or volume does the winner change?" is solved with `calc.py solve`, not by trial and error. | `scripts/calc.py` |
| **Value realism** | Time saved (capacity) is reported separately from money (cash). An adoption ramp is required, and billable staff are costed at the revenue they would have earned. | protocol, Red Team, brief section |
| **No anchoring** | Consultants never see the Partner's starting hypothesis, and the Red Team checks whether they converged anyway. | SKILL.md, red-team.md |
| **Structured handoffs** | Consultants hand in a report plus a JSON handoff through `guardrails.py submit`, which validates it on the spot and sends errors back. `promote` gives every consultant's new assumptions a unique ID. | `submit`, `promote`, `check` |
| **Shared value drivers** | The Partner fixes the key uncertain inputs as ranged assumptions before dispatch, so the consultants can't build competing value models. | SKILL.md, protocol |
| **Abstention over guessing** | Consultants return `INSUFFICIENT_DATA` instead of making things up. A gap that isn't disclosed fails validation. | protocol + validator |
| **PII & secret redaction** | Emails, phone numbers, cards, IBANs, SSNs, API keys, tokens, private keys and connection strings are removed before agents see the input, and deliverables are scanned again. | `guardrails.py redact` |
| **Tool whitelisting** | Consultants can only read files, run the calculator and submit. Only the researcher can browse. No agent has a file-writing tool. | `agents/*.md` |
| **Budget & circuit breakers** | At most 10 agent runs per full engagement (4 in quick mode) and at most 2 validator fix loops. After that it delivers with the gaps disclosed. | `guardrails.py budget` |
| **Cost-aware model routing** | Sonnet for workstreams, Haiku for research, Opus only for the Challenge Partner. | `agents/*.md`, SKILL.md |
| **Verify-before-acting list** | Fast-changing facts are listed for you to confirm instead of being stated as fact: model and cloud prices, versions, benchmarks, regulation dates. | protocol + brief |

## Sample output

<div align="center">
<img src="docs/images/sample-brief-scoring.png" alt="Options scoring and risk register from the sample brief" width="760">
</div>

[`examples/rag-assistant-insurer/`](examples/rag-assistant-insurer/) is a full test engagement on a fictional insurer deciding whether to build or buy a RAG support assistant. It contains the executive brief, workpapers, all 6 workstream reports and handoffs, both Red Team reviews, the evidence register and the 39-entry calculation ledger.

The run surfaced, and led to fixes for, the following:

- Competing value models.
- Colliding assumption IDs.
- A Hybrid option costed on a different scope from the others. The Quality Reviewer caught this.
- Three unbound numbers in the Partner's own draft. The validator blocked these.

The researcher returned NOT_FOUND rather than quote unofficial prices.

Each engagement also produces a **30/60/90-day plan**, a list of **assumptions
to validate**, each with its cheapest test and a point at which to stop, a
**"verify before acting"** list, and a full **evidence register**.

## Install

You need [Claude Code](https://docs.claude.com/en/docs/claude-code) and Python 3.10+.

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

### Use it in Claude chat (claude.ai, desktop and mobile apps)

A chat edition is included as a ready-to-upload ZIP:
[`dist/consulting-council-chat.zip`](dist/consulting-council-chat.zip).

1. In Claude, open **Settings → Capabilities** and turn on **Code execution and
   file creation**. Skills need it, and so do the guardrail scripts.
2. Go to **Customize → Skills**, click **+**, choose **Upload a skill** and
   select the ZIP.
3. Make sure the skill is switched on, then start a new chat:
   `Consult on this: …`

How the chat edition differs from Claude Code:

| | Claude Code | Claude chat |
| --- | --- | --- |
| Consultants | Separate sub-agents running in parallel | Played one after another by the same Claude, told to work only from the brief |
| Default mode | Full (6 consultants and a Red Team) | Quick (3 consultants, with Red Team checklists) |
| Guardrail scripts | Run locally | Run in chat's code-execution sandbox |
| Tool whitelists | Enforced by `agents/*.md` | Not available |

To rebuild the ZIP after changing the skill, run `python3 tools/build_chat_skill.py`.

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
| `executive-brief.md` | A short Markdown document containing the governing thought, recommendation, "do this first", three key arguments, cash vs capacity, options scoring, risks, assumptions to validate, 30/60/90-day plan, disagreements, Red Team challenges, verify-before-acting list, data gaps and evidence register. It reads well on GitHub or in any editor and converts to Word or PDF. |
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
python3 scripts/calc.py solve '{"expression":"users*12*price-120000","vars":{"users":300},"solve_for":"price","bounds":[0,1000]}'
python3 scripts/guardrails.py redact notes.txt
```

## Repository layout

```
├── SKILL.md                        Engagement workflow (Claude Code edition)
├── chat/SKILL.md                   Claude chat edition (sequential consultants)
├── dist/                           Ready-to-upload ZIP for Claude chat
├── tools/build_chat_skill.py       Packages the chat edition ZIP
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
│   └── guardrails.py               Redaction, budget breaker, submit/promote, deliverable validator
├── assets/templates/               Executive brief and workpapers (Markdown)
├── examples/                       A complete sample engagement
├── docs/images/                    Diagrams and screenshots used in this README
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
- In some permission modes Claude Code may block a sub-agent from running
  `guardrails.py submit`. The Engagement Partner then submits that report itself.
- Tags are checked per paragraph. A paragraph with several tags is checked
  against all the evidence it cites.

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
