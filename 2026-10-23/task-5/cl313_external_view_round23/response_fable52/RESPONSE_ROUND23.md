## Question 1. Interval level for W1–W4

**Choice:** 95% two-sided for each of the four endpoints, with the level printed in every table header.

**Reason:**
1. A Bonferroni level protects a claim that pools endpoints ("at least one succeeds", a combined verdict). The addendum makes no such claim, and each state has its own written reading.
2. A wider band is not simply "safer" under the A–E scheme. It makes l > 0 harder but also makes u < Δ_W harder, so it moves results from A/B/C and from D alike into E, the one uninformative state.
3. Four is not the right count anyway: W1 = W2 + W4 leaves three free contrasts, which is the 98.33% the earlier forecasts used.
4. nuPlan's 98.75% came from that registration's own four parameters and a 40-cluster day-level routine. Matching the nominal number would therefore not match actual coverage.
5. 95% is the level the frozen registration implicitly uses (the probe and the usability gate), so the addendum would not introduce a second convention on the same dataset.

**Arithmetic:** z(0.99375)/z(0.975) = 2.50/1.96 ≈ 1.27, so 98.75% bands are about 27% wider, equivalent to discarding about 38% of the scenarios (1 − 1/1.27²).

**Cost:** the same state letter will rest on different nominal levels in the nuPlan and WOMD columns, which is why the level must be labelled.

**Fact that would most change this:** whether nuPlan's A–E states for these same four contrasts were assigned from its 98.75% bands and will be presented state by state as "replicated / not replicated". If so, I would use 98.75% for all four, so that a letter means the same thing in both columns.

## Question 2. Resampling for W1–W4

**Choice:** keep percentile intervals at scenario level, but use 20,000 resamples.

**How to generate them:**
- Rows 1–2,000 are the frozen matrix from `PCG64(20261115)`, unchanged.
- Rows 2,001–20,000 are drawn by continuing the same generator object, with the same call and dtype.
- The frozen analyses keep using rows 1–2,000; the addendum uses all 20,000.
- All seeds, all four endpoints and all contrasts index the one matrix.
- An assertion checks that the first 2,000 rows are identical to the frozen matrix, and the quantile interpolation rule is written down before labels are read.

**Reason:**
1. The states are threshold readings (l against 0, u against Δ_W), so Monte Carlo jitter in a band end can flip a state by itself.
2. More resamples cost almost nothing, because each one is only an index-mean over precomputed per-scenario contrasts.
3. The 98.33% bands needed to score the earlier forecasts would have only about 17 resamples per tail at 2,000; at 20,000 they have about 167.
4. One shared matrix keeps W1 = W2 + W4 exact within every resample.
5. I keep the percentile type because it matches the frozen paragraph, the gate and nuPlan. The possible heavy tail argues for BCa or a studentized interval, but that is unverified for WOMD and for these paired contrasts.

**Arithmetic:** the Monte Carlo SD of a percentile end is about √(p(1−p)/B)/φ(z_p) in bootstrap-SE units. At p = 0.025 this is 0.060 for B = 2,000 and 0.019 for B = 20,000 (500 resamples per tail instead of 50). Memory is 20,000 × 5,858 int32 indices ≈ 0.47 GB.

**Fact that would most change this:** a label-free coverage simulation, done before freezing, that resamples nuPlan development per-window contrasts at n ≈ 5,858. If the one-sided coverage of the 95% percentile band is clearly off (say, a tail error above 4% against the nominal 2.5%), I would switch to BCa with jackknife acceleration on the same 20,000-row matrix.

## Question 3. Level for the descriptive bands

**Choice:** 95%, written as a fixed number rather than as "same as the endpoints".

**Reason:**
1. These quantities have no reading and combine with nothing, so there is no error rate to allocate; the band only shows precision.
2. 95% is the level of the frozen registration's own analyses, and of the per-seed gate that the per-seed noise-control quantities sit beside.
3. Writing the number, rather than a reference to the endpoints, means a later change to the endpoint level cannot silently move the descriptive bands.
4. They use the same 20,000-row matrix and percentile rule, so descriptive increments stay arithmetically consistent with the endpoints.

**Fact that would most change this:** whether any descriptive band will in practice be used to qualify an endpoint's reading, for example a noise-control band cited to say that an endpoint "exceeds noise". That quantity would then no longer be descriptive. It would need its own written reading and a deliberately chosen level before labels are read.