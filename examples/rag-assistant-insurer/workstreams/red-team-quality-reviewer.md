## Quality Reviewer - Red Team report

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
