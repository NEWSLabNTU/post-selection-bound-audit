### 1. Interval level for W1–W4

**Choice.** Use a two-sided 95% interval for each endpoint.

**Reason.** Each interval answers a question about one contrast, and all four readings will be reported regardless of their states. A marginal 95% level fits that use. The endpoints’ different roles determine which result leads the report, while the 98.75% level on nuPlan came from a multiplicity decision specific to that registration.

**Fact that would most change my answer.** A requirement for nominal 95% simultaneous coverage of all four WOMD contrasts would lead me to choose 98.75% for each.

### 2. Resampling for W1–W4

**Choice.** Use 20,000 scenario-level percentile resamples and one shared index matrix.

**Reason.** A small Monte Carlo shift in a bound can change an endpoint’s state when the bound is close to zero or Δ_W. More draws stabilize the estimated percentiles even though the number of observed scenarios stays the same.

Expected draws per 2.5% tail: `2,000 × 0.025 = 50` versus `20,000 × 0.025 = 500`.

Initialize `PCG64(20261115)` once, generate the registered 2,000 index rows with the frozen routine, then append 18,000 rows using the same routine and continuing generator state. Use each row for every seed and paired contrast, with the frozen analyses and usability gate retaining the first 2,000 rows.

**Fact that would most change my answer.** If independent 2,000-resample runs on comparable development data showed negligible variation in the bounds in millimetres relative to Δ_W, I would keep 2,000.

### 3. Level for descriptive bands

**Choice.** Use two-sided 95% bands for each descriptive quantity.

**Reason.** Readers use each band to assess the precision of an individual increment, contrast, or noise-control estimate. A common marginal level makes the bands interpretable as the list of descriptive quantities grows.

**Fact that would most change my answer.** If the report were to highlight a descriptive contrast selected for having the largest observed gain, I would use simultaneous bands over the set eligible for selection.
