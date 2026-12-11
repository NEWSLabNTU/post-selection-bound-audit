## Question 1: value of m

**Choice: D.** m = Δ_W, with this complete rule, where P is the number of seeds passing the gate on the final set:

- **P = 3:** m = Δ_W (1% of the mean of the three seeds' scenario-equal mean native error), unrounded, for all three pairs and all six noise runs.
- **P = 2:** m = Δ_W from the two passing seeds, for the single pair and for every noise run, including the failed seed's runs if they are executed for the archive.
- **P = 1 or 0:** no pair exists, so table 4 item 2 is not produced for any interpreted analysis. Each noise run takes 1% of its own seed's mean native error on the final set, recorded as an inert placeholder.
- **Always:** m is computed by script from the native-error ledger before any wrapper runs and is never adjusted. Table 4 keeps the label "not in the registration", and noise-run table 4 is not read.

**Reason.**
1. The nuPlan millimetre value (A) is a data value, 1% of a nuPlan error, and on an unknown WOMD error scale it could sit at any fraction of the native error.
2. Replacing it with its WOMD analogue is what "replacing only data values" requires, and no comparison rule needs equal millimetres since the side-by-side has no thresholds or tests.
3. Δ_W is already frozen and symmetric in the seeds, and it is defined exactly when a pair exists (two or more passing seeds), so it adds no new choice after labels.
4. B needs an arbitrary designated seed plus a fallback, and it could tie m to a seed whose error is "archived, not interpreted".
5. C gives up the across-pair constancy that nuPlan deliberately kept.

**What it changes.** Only the three counts (> m, within [−m, m], < −m) and the exactly-at-±m count in table 4 item 2.

**What it leaves unchanged.** Tables 1–3, the transfer-gain distribution in table 4 (so any other threshold remains recoverable), the second wrapper, every registered noise-control quantity, the gate, and Δ_W itself.

**Disclosure.** nuPlan's m was about 1.02 × Δ (one seed's error rather than the three-seed mean). The side-by-side counts are therefore both "about 1% of native error" but not under an identical rule.

**Fact that would most change this.** If the frozen wrapper or the nuPlan supplement text defines m as "1% of seed 20261007's native error", the derivation would be part of the frozen computation. I would then choose B, designating 20261007 and falling back to the lowest-numbered passing seed.

## Question 2: interval level

**Choice: both, from the same resampling indices, with 95% primary.** The 98.75% band is secondary and labelled "nominal, not simultaneous, shown only for level-matching with nuPlan and the addendum".

**Reason.**
1. Item 7 is a frozen item, and the addendum says frozen items keep their own rules. Its rule resolves to 95%: section 4 inherits CL197's definitions (95% percentile intervals, 2,000 scenario resamples), the statistics paragraph gives the same method, and 95% is the only level the registration states.
2. The 98.75% level was a Bonferroni level for nuPlan's four confirmatory parameters. Item 7 on WOMD has no such family.
3. The nuPlan routine that produced those bands cannot run on WOMD, so matching the level would not make the bands comparable anyway.
4. With 2,000 resamples, a 98.75% percentile endpoint rests on about 12 draws per tail against 50 at 95%, so it is too noisy to be primary.
5. The secondary band costs nothing and cannot be exploited, because no reading, threshold or forecast score uses these bands. It spares readers from comparing a 95% WOMD band with 98.75% bands elsewhere in the report.

**Fact that would most change this.** If CL197's supplements 02–04, which the registration also inherits, restated the interval level as something other than 95%, or if the frozen wrappers hard-code 98.75% inside the computation rather than in the replaceable resampling routine, I would make 98.75% primary.