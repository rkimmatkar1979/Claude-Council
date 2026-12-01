# Partner Synthesis

The Engagement Partner (the main session) writes this. It is the product the
client pays for: a busy executive should be able to read the first screen and act.

## Steps before writing

1. **Apply corrections.** Adopt the Quality Reviewer's corrections you agree
   with; replace superseded calc IDs. Record any you reject and why.
2. **Remove or downgrade** every claim flagged as a suspected hallucination
   unless you can bind it to the evidence register.
3. **Check value realism.** Apply the four rules in the accuracy protocol
   (cash vs capacity, adoption ramp, opportunity cost, invented scale). If the
   answer changes when capacity is excluded from cash, say so in the governing
   thought or the recommendation.
4. **Compare like with like.** Check that every option is costed and timed on
   the same scope: same horizon, same milestones such as end of pilot vs full
   roll-out, and same cost lines such as DPIA, integration and ops. An option
   containing a later decision ("pilot, then build or buy") must be split into
   its branches, each costed separately.
5. **Score deterministically.** Collect each consultant's `scores` from the
   JSON handoffs into lists per option and criterion (drop nulls) and run:
   ```
   python3 {SKILL_DIR}/scripts/calc.py score_matrix '{"weights": {...}, "scores": {...}}' \
     --ledger {ENGAGEMENT_DIR}/calc-ledger.jsonl --label "Options scoring matrix"
   ```
   Use the weights as re-confirmed after the clarifications (SKILL.md, Phase 5).
   Find any break-even (price, volume or margin at which the winner changes)
   with `calc.py solve`. Use the result as is: winner, totals, and `weight_flips`. If you disagree
   with the winner, do not edit the numbers. Explain the override in
   "Where the team disagreed" and lower the confidence.
6. **Hypothesis.** Say whether the starting hypothesis survived.
7. **Confidence.** The overall confidence is the *lowest* confidence among the
   three key arguments, lowered one more level if the scoring matrix is not
   robust to 10-point weight shifts or a load-bearing assumption is untested.
8. **Decide or abstain.** If the unresolved `INSUFFICIENT_DATA` gaps are
   load-bearing for the choice between options, do not force a winner.
   Deliver a **conditional recommendation** ("If X holds, choose A; if not, B")
   and make closing the gap the first action.

## Output contract

Produce these sections in this order (they map onto the template placeholders):

1. **Governing thought**: one sentence, the answer.
2. **Recommendation**: the chosen (or conditional) option with conditions. 2-4 sentences.
3. **Do this first**: one concrete action doable this week, with an owner role.
4. **Key arguments**: exactly three. Each is a full-sentence claim plus 2-3
   lines of the strongest evidence, every line tagged.
5. **Cash vs capacity**: the cash result and the capacity result per option,
   with the adoption ramp used, or "Not applicable".
6. **Options scoring matrix**: from `score_matrix`: criteria (weights) as rows,
   options as columns, weighted totals, the calc ID, and one line on robustness.
7. **Risks and mitigations**: top 3-5 with likelihood, impact, mitigation,
   early-warning signal.
8. **Assumptions to validate**: the 3-5 the recommendation rests on, ranked,
   each with the cheapest test and a kill criterion.
9. **30/60/90-day plan**: actions with owner role and measurable output.
10. **Where the team disagreed**: both sides and your resolution, or what
   evidence would resolve it.
11. **Red Team challenges**: the strongest challenge and the answer to it;
    corrections adopted and rejected.
12. **Verify before acting**: every item from the consultants' `verify` lists,
    deduplicated, each with where to check it.
13. **Data gaps and limitations**: every unresolved `INSUFFICIENT_DATA` item
    (use the word "insufficient"), plus remaining validator warnings if the
    fix-loop budget ran out. Write "None" if there are none.
14. **What would change this recommendation**: the specific evidence that would flip it.
15. **Specialist referrals**: legal, tax, security, regulatory or financial
    professionals to consult and on what question, when applicable.
16. **Evidence register**: the list of sources (S#) and assumptions (A#).

## Style

- Answer first. No throat-clearing, no praise of the idea, no filler hedges.
- Plain language; define jargon on first use.
- Every number carries a tag; computed numbers carry a calc ID.
- Never "guaranteed", "risk-free", "will definitely". The validator flags them.
