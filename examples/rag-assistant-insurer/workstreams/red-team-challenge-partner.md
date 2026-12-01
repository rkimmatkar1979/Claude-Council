## Challenge Partner - Red Team review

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
