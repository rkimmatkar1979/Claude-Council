# Consulting Council

**A Claude Code skill that turns one AI answer into a full consulting engagement.**

Ask Claude a hard business question and you usually get one confident opinion.
Consulting Council handles it the way a strategy firm would. It scopes the
problem, picks the frameworks that fit your industry, staffs a team of
specialist consultants who work independently, has a Red Team tear their work
apart, and hands you a partner-grade recommendation. The recommendation comes
with an options scoring matrix, risks, the assumptions you need to test, and a
30/60/90-day plan.

It runs entirely inside Claude Code. No API keys, no external services, nothing to install beyond the skill folder.

---

## How an engagement runs

```
 Your question
      │
      ▼
 ┌──────────────────────┐   SCQ problem statement, options, success criteria,
 │ 1. Intake & scoping  │   up to 3 clarifying questions if something critical is missing
 └──────────┬───────────┘
            ▼
 ┌──────────────────────┐   sector playbook (critical factors, failure modes, metrics)
 │ 2. Field & frameworks│   + 4-6 frameworks matched to the decision type
 └──────────┬───────────┘
            ▼
 ┌──────────────────────┐   MECE sub-questions + a starting hypothesis
 │ 3. Issue tree        │   to prove or disprove
 └──────────┬───────────┘
            ▼
 ┌──────────────────────────────────────────────────────────────┐
 │ 4. Workstreams (in parallel, independent)                    │
 │  Strategy · Market & Customer · Finance · Operations ·       │
 │  Risk & Regulatory · Sector Expert (custom per engagement)   │
 └──────────┬───────────────────────────────────────────────────┘
            ▼
 ┌──────────────────────┐   Challenge Partner: attacks the logic, steelmans the alternative
 │ 5. Red Team          │   Quality Reviewer: recomputes numbers, flags unsupported claims
 └──────────┬───────────┘
            ▼
 ┌──────────────────────┐   Pyramid Principle: answer first, 3 arguments, evidence
 │ 6. Partner synthesis │
 └──────────┬───────────┘
            ▼
   executive-brief.html  +  workpapers.md
```

## What makes it more accurate than asking once

- **Every claim is tagged.** Each claim is marked as a fact from you or your
  files `[F]`, general knowledge `[K]`, an estimate with its reasoning shown
  `[E]`, or an assumption `[A]`. Consultants are forbidden from inventing
  statistics or sources.
- **Numbers come with formulas and ranges.** Every calculation shows its inputs,
  and estimates are given as ranges rather than precise-looking guesses.
- **An auditor checks the math.** The Quality Reviewer recomputes the figures and
  catches contradictions between consultants, for example Finance assuming 5%
  churn while Market assumes 2%.
- **Hypothesis testing, not confirmation.** The team states a starting answer and
  tries to break it. The Challenge Partner builds the best case for the option
  the team is leaning against.
- **Confidence is honest.** Overall confidence is set by the weakest argument
  carrying the recommendation, not by an average.
- **It tells you what would change the answer.** Every brief lists the assumptions
  to test, the cheapest way to test each one, and the result that should make you stop.

## Adapts to your field

The skill classifies your **sector** and your **decision type**, then loads
the matching playbook and frameworks.

| Sectors with built-in playbooks | Decision types |
| --- | --- |
| Technology / SaaS | Market entry & expansion |
| Retail, e-commerce & consumer | Pricing |
| Healthcare & life sciences | New product / launch |
| Financial services & fintech | Build vs buy vs partner |
| Manufacturing & supply chain | Investment & capital allocation |
| Professional services & agencies | M&A & partnerships |
| Food, beverage & hospitality | Organization, hiring & talent |
| Energy & climate | Operations & cost reduction |
| Education & EdTech | Go-to-market & growth |
| Public sector & nonprofit | Strategy & positioning |
| Real estate & construction | Turnaround & crisis |
| Personal career & finance | Personal career & finance |

If your sector isn't listed, the skill writes a playbook for it on the fly.

The framework library covers 30+ tools. Among them: Porter's Five Forces,
PESTLE, TAM/SAM/SOM, unit economics, NPV/IRR and sensitivity analysis,
Jobs-to-be-Done, Ansoff, McKinsey 7S, value chain, build/buy/partner,
pre-mortem, Blue Ocean, Three Horizons and weighted decision matrices. Each one
is used only when it answers part of your question.

## Install

You need [Claude Code](https://docs.claude.com/en/docs/claude-code). Clone the
skill into your skills folder:

```bash
git clone https://github.com/rkimmatkar1979/Claude-Council.git ~/.claude/skills/consulting-council
```

Start a new Claude Code session and the skill is available.

## Usage

Describe the decision in plain language, with as much context as you have:

```
Consult on this: we're a 12-person B2B SaaS company in Germany doing €1.8M ARR
selling to mid-size logistics firms. Should we expand into the UK next year or
go deeper in DACH with a second product? We have ~€600k to invest.
```

Other ways to trigger it:

- `Run the consulting council on our pricing: €49/month flat vs usage-based.`
- `Bring in the consultants: should I open a second restaurant location or add catering?`
- `Give me a consulting view: build our own logistics or partner with a 3PL?`
- `Quick read: should I take the product manager offer or stay in engineering?`

Say **"quick"** or **"rough cut"** for a lighter engagement. That means 3
consultants and no separate Red Team, in about 1-3 minutes instead of 3-6.

**Tips for sharper output**

- Give numbers: revenue, costs, budget, team size, timeline.
- Name your constraints and how much risk you can take.
- Keep a `CLAUDE.md` or `docs/` folder in the project. The skill reads relevant
  files and cites them.
- If the brief comes back thin, the framing was probably thin. Add context and run it again.

## What you get

Each engagement writes a folder at `./engagements/<timestamp>-<slug>/`:

- **`executive-brief.html`** is a clean, printable brief. It contains the
  governing thought, the recommendation, a "do this first" action, three key
  arguments, the options scoring matrix, risks, assumptions to validate, the
  30/60/90-day plan, team disagreements, Red Team challenges, and collapsible
  workstream detail.
- **`workpapers.md`** is the full audit trail. It holds the scoping, the
  frameworks used, the issue tree, every consultant's report, the Red Team
  reviews, and which corrections were adopted or rejected.

The brief opens automatically on macOS, Linux, WSL and Windows.

## Repository layout

```
consulting-council/
├── SKILL.md                          Engagement workflow (the skill entry point)
├── references/
│   ├── team.md                       Consultant roles and prompt wrapper
│   ├── accuracy-protocol.md          Claim tagging, ranges, confidence, output format
│   ├── framework-library.md          Frameworks by decision type + how to apply them
│   ├── sector-playbooks.md           Critical factors, failure modes, metrics per sector
│   ├── red-team.md                   Challenge Partner and Quality Reviewer prompts
│   └── synthesis.md                  Partner synthesis output contract
└── assets/templates/
    ├── executive-brief.html          HTML brief template
    └── workpapers.md                 Markdown audit-trail template
```

Everything is plain Markdown and HTML, so you can add your own sector playbooks
or frameworks by editing the reference files.

## When not to use it

- Factual questions with one right answer.
- Writing, coding or creative tasks.
- Low-stakes choices. A full engagement is overkill for picking a font.
- When you have already decided and want applause. The Red Team exists to spoil that.

## Disclaimer

Consulting Council is a decision-support tool. It is not a substitute for
professional legal, tax, medical, financial or investment advice. Where a
decision touches those areas, the brief names the specialist to consult.

## License

[MIT](LICENSE)
