# Research packet (round 22): two conventions to fix before labels are read on a second dataset

This packet is self-contained. It states facts and asks for a choice; it contains no preference or prediction of the authors. Units are millimetres (mm) unless stated. No evaluation label of the second dataset has been read, and none will be read until the choices below are frozen.

## 1. Setting

- **Predictor and datasets.** A trajectory predictor (AutoBot) is trained with three seeds (20261006, 20261007, 20261008) on each of two datasets. On the first dataset (nuPlan) all analyses below have been run on a development set of 2,915 windows from 40 vehicle-days. On the second dataset (the Waymo Open Motion Dataset, WOMD) two seeds are trained, the third is training; the evaluation set has 5,858 scenarios, one window per scenario. A final evaluation set is formed when labels are read (an eligibility filter needs future frames). WOMD models saw about a quarter as many training samples as the nuPlan models; the WOMD error scale is unknown.
- **Usability gate.** Each WOMD seed passes or fails a pre-registered gate (model versus constant-velocity extrapolation). A failed seed's error quantities are archived, not interpreted. Any of 3, 2, 1 or 0 seeds may pass.
- **Native error.** J_w(S0) = Top-1 ADE of the seed's unmodified prediction on window w (30 frames). On nuPlan its mean is about 318 mm.
- **Oracle swap and transfer.** In a window the input holds up to 14 surrounding agents; L_w further candidates are excluded. A swap replaces one included agent by one excluded candidate. For seed s, a*_s is the swap with the largest gain J_w(S0) − J_w(swap) computed with the true future; if that gain is ≤ 0 the seed abstains (gain 0). The transfer gain of a*_s to seed s′ is D^(s′)_w(a*_s): the gain the same swap gives in seed s′.
- **Material threshold of the main analyses.** nuPlan: Δ = 3.185 mm = 1% of the mean of the three seeds' native error, fixed before results. WOMD: Δ_W = 1% of the mean native error of the seeds that pass the gate, on the final set; it is undefined if fewer than two seeds pass.

## 2. The cross-seed analysis (frozen registration item 7)

The WOMD registration (frozen before any WOMD model existed) says: for every pair of seeds that both pass the gate, run the cross-seed analysis with the two wrapper scripts frozen on nuPlan, "replacing only data values, not changing the computation"; report how many registered seeds passed whenever a replication is claimed; comparisons with nuPlan are shown side by side with no reading thresholds and no between-dataset tests.

The first wrapper writes four tables per seed pair (both directions s → s′ and s′ → s):
1. Spearman correlation of the per-window oracle gain H_w between the seeds.
2. Mean within-window Spearman correlation of the swap gains.
3. Transfer mean: mean of D^(s′)_w(a*_s) over all windows (with a resampling band), and its ratio to the destination seed's mean oracle gain (point only).
4. A supplement that on nuPlan was specified after the registration and labelled "not in the registration". Its item 2: among windows where the source seed does not abstain, the numbers of windows whose transfer gain is > m, within [−m, m], and < −m, the number exactly at ±m, and the distribution of the transfer gain. **m is used nowhere else in either wrapper.**

The second wrapper decomposes the transferred gain additively within each window (means with resampling bands, point values per stratum). It does not use m.

The same first wrapper is also run, per seed, on a noise control: the seed's ledger against the same seed's ledger recomputed on inputs whose surrounding agents were each moved by ε ∈ {0.01, 0.1} m (six runs for three seeds). The quantities registered for this control (the ratio from table 3 in the direction original → perturbed, the H correlation, the within-window correlation, the share of windows with the same oracle swap, the mean change in native error) do not use m. The wrapper nevertheless requires a numeric m and records it.

## 3. Question 1: the value of m on WOMD

Facts:
- On nuPlan, m = 3.2495481599264366 mm = 1% of seed 20261007's mean native error on all development windows (the seed numbered 2 there). It was chosen when the supplement was specified for the pair (20261007, 20261008).
- When the pairs (20261006, 20261007) and (20261006, 20261008) were later analysed, the same number was kept, with the stated reason "comparable with the pair (20261007, 20261008)".
- In the wrapper, m is a command-line parameter that must equal the value recorded in the run.

Candidates:
- **A.** The nuPlan number 3.2495481599264366 mm for every WOMD pair and noise run.
- **B.** 1% of one designated WOMD seed's mean native error on the final set (scenario-equal), the same number for every pair and noise run; with a rule for when the designated seed fails the gate.
- **C.** Per pair: 1% of one member's mean native error; per noise run: of that seed.
- **D.** Δ_W, with a rule for when it is undefined.
- Any other rule you consider better.

Choose one. If your choice depends on the WOMD final set, give the complete rule for 3, 2, 1 and 0 passing seeds and for the noise runs, so that no choice is left after labels are read. Say what the choice changes and what it leaves unchanged.

## 4. Question 2: the interval level of the item-7 bands on WOMD

Facts:
- The WOMD registration, section 4 heading: "evaluation and analysis, all following the definitions of CL197 and its supplements 02–04". CL197 is an earlier WOMD probe run with nuPlan-trained models; its intervals were 95% percentile intervals from 2,000 scenario resamples.
- The WOMD registration, statistics paragraph: scenario-equal; percentile intervals from 2,000 scenario resamples with `PCG64(20261115)`, one set of resampling indices shared by the three seeds; no level is stated. The only level written anywhere in the WOMD registration is 95%, in the decision rule of a separate annotation analysis.
- On nuPlan the wrappers' bands were labelled "nominal 98.75%" and came from a day-level, city-stratified resampling routine. 98.75% was the default for all bands on nuPlan; it corresponds to simultaneous coverage over the four confirmatory parameters of the nuPlan registration (1 − 0.05/4). That routine cannot run on WOMD (no days or cities); on WOMD the band method is the scenario resampling above whatever the level.
- A later, not yet frozen addendum for WOMD uses 98.75% for its own four endpoints (Bonferroni over four) and for all its descriptive quantities, and states that frozen items keep their own rules.
- No reading, threshold or hit criterion depends on the item-7 bands. A separate draft list of forecasts for the item-7 quantities is scored on point values only.

Candidates: 95%; 98.75%; both, computed from the same resampling indices, with one of them named primary (say which). Choose one and give the reason.

## 5. Answer format

For each question: the choice, the reason in at most five sentences, and the one fact not stated in this packet that would most change your answer. At most about 700 words in total.
