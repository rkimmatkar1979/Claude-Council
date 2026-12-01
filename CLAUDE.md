# CLAUDE.md - Consulting Council

This repository is a Claude Code **skill**, not an application. The skill
entry point is `SKILL.md`; prompts live in `references/`; deterministic
guardrails live in `scripts/` (Python standard library only, no install step).

## Commands

- Tests: `python3 -m unittest discover -s tests -v`
- Lint and types: `ruff check . && mypy scripts`
- Try the calculator: `python3 scripts/calc.py list`
- Validate an engagement folder: `python3 scripts/guardrails.py check engagements/<folder>`

## Invariants (do not weaken)

1. **Zero LLM math.** Every computed number in a deliverable comes from
   `scripts/calc.py` with `--ledger` and is cited as `[E:C-xxxxxx]`.
   `guardrails.py check` rejects numeric `[E]` claims without a calc ID.
2. **Structured handoffs.** Consultants return the JSON handoff defined in
   `references/accuracy-protocol.md`; `guardrails.py check` validates it.
3. **Claim-to-source binding.** `[F:S#]`, `[A:A#]` and `[E:C-...]` IDs must
   resolve to `evidence.json` or `calc-ledger.jsonl`.
4. **Tool whitelisting.** Consultant, reviewer and researcher agents in
   `agents/` keep minimal tool lists. Never add Write or Edit to them.
5. **Guardrails in code.** Redaction, budgets/circuit breakers and validation
   are in `scripts/guardrails.py`, not only in prompts.
6. **Abstention over guessing.** `INSUFFICIENT_DATA` must stay a valid
   status, and undisclosed abstentions must fail validation.
7. **Cost discipline.** Model routing: sonnet for workstreams, haiku for
   research, opus only for the Challenge Partner. Budget caps live in
   `AGENT_CAPS` in `guardrails.py`.

## When changing things

- Any change to the handoff format, tags or required brief sections must be
  made in `accuracy-protocol.md`, `synthesis.md`, the templates and
  `guardrails.py` together, with a test in `tests/`.
- Keep scripts compatible with Python 3.10 and the standard library.
