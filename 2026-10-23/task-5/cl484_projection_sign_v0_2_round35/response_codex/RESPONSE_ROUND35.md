**Q-A — A2.** At each site, require the absolute difference between donor-direction agreement and the majority-class rate to be at most 0.05 in **each** of the three systems. Compute both rates on the same donor-evaluable deletions passing the primary dead zone, averaging the 20 agreement indicators per action for the donor rate. Five percentage points is a practical tolerance for describing the donor as performing about as well as the majority guess. A large own-minus-donor gap can coexist with a donor that beats guessing. Reserve the two-part statement for sites that also reach the 0.90 own-direction tier, and limit the specificity claim to the registered donor rule.

**Q-B — B1.** Keep the strict 1 mm threshold as primary so that every site answers the same question about gains and losses exceeding a fixed physical magnitude. Report the 0 mm analysis and the count and fraction retained at 1 mm for each system. The retained fraction will show how selective 1 mm is on WOMD, where baseline errors are unknown.

**Q-C — C3.** Assign the site's tier using the unweighted mean of the three system proportions, as in CL474. Show the three proportions and state whether all three met or exceeded the lower bound of the assigned tier, so a mean just above 0.90 cannot hide a system below it.

**Q-D — D1.** Use all actual deletions in eligible windows, subject to the registered dead zone. A window with no swap candidate can still provide evidence about the sign of a deletion's effect. Requiring a swap candidate would change the population to which the claim applies.

**Q-E — E1 and E3.** An empty pool makes the donor comparison missing for that window. Continue the read, retain its eligible actions in the own-direction statistic, and report the affected window and action counts by system. If a system has no evaluable donor actions, the site cannot establish the specificity criterion. On WOMD, reuse the registered draws so the two analyses can cross-check donor identities. State that WOMD excludes only the window itself and uses the reader's stream, since this changes the comparison with nuPlan's different-vehicle-day donors.

**Q-F — F1.** Put the mechanism block in or beside the main table and give every site's result there, including sites below the top tier. The tiers describe observed agreement at each site, so their placement requires no multiplicity adjustment or claim of a controlled error rate. S4 can be called confirmatory only in the narrow sense of a prospectively specified check of transfer to Wayformer on the discovery windows. Label it “same-sample cross-architecture replication.” S3 adds evidence beyond S2 about transfer across architectures, but the shared recordings supply only one held-out sample of driving conditions.

## Risks not asked about

- The geometry favors agreement asymmetrically. For Euclidean ADE, convexity of the norm gives D ≤ g for the selected trajectory pair wherever the unit directions are defined. Thus every positive D must have positive g. Report agreement separately for gains and losses to show how often the projection gets the sign right on the side where it can fail.
- The aggregate can hide failures when the winning mode changes. In development, those actions account for about 6% of the denominator and agreement falls to 0.594. Report their share and agreement alongside the corresponding figures for the other actions at each site.
- Both the error direction and the minimum-error mode selection use truth. The result explains a hindsight sign and supplies no decision-time prediction rule.
- Pooled actions give greater weight to windows with more qualifying deletions. Actions from one window share a baseline and truth, so 23,000 qualifying actions cannot be read as 23,000 independent windows.
- A single read makes implementation ambiguities costly. Freeze zero and tie conventions, frame alignment and donor indexing before the read, and check them on synthetic trajectories with known gains and projections.

## Missing facts

- The packet calls the 0 mm analysis “all” actions but gives no convention for exact D = 0 or g = 0, or for a frame whose baseline error vector has zero norm. It also leaves the tie-breaks for equal-ADE winning modes and equal donor ranks unspecified.
- The treatment of missing scoring frames, if any, and the coordinate convention for applying one window's directions to another window's displacement are unspecified.
- The packet gives no fallback tier rule if a system has zero deletions above 1 mm. Its proportion and the registered three-system mean would then be undefined.
- WOMD's error scale, retention at 1 mm, and donor coverage at the new sites are unknown before the reads. They bear on interpretation and can be reported from the registered reads.
- No scientific tolerance for a meaningful donor advantage is supplied. The five-percentage-point margin above is a proposed reporting convention.
