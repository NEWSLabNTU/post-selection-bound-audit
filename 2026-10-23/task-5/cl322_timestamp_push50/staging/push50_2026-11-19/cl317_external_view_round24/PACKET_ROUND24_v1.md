# Research packet (round 24): two interval-level choices left open on a second dataset

This packet is self-contained. It states facts and asks for choices; it states no preference or prediction of the authors about these two choices. Units are millimetres (mm) unless stated. No evaluation label of the second dataset has been read, and none will be read until these choices are frozen. Section 5 lists what is not known.

## 1. Setting

- **Study.** A fixed-budget audit of a trajectory predictor (AutoBot, 6 output modes, Top-1 = highest-probability mode). Inputs: the ego vehicle plus at most 14 surrounding objects (2 s of history) and a map. An *action* swaps one of the 14 objects for a candidate that had been truncated away (it enters the last occupied slot) and re-runs the predictor. A window with L candidates has 14 × L legal swaps. *Hindsight headroom* H of a window = max(0, largest Top-1 ADE reduction over all legal swaps); windows with L = 0 have H = 0.
- **First dataset: nuPlan** (development set, 2,915 windows in 40 vehicle-days, 2,455 windows with L ≥ 1; three training seeds; mean H 57.4, 64.0, 70.3 mm). Its registrations report bands as "nominal 98.75%" (1 − 0.05/4, derived from four confirmatory parameters of the nuPlan registration), with day-level resampling.
- **Second dataset: Waymo Open Motion Dataset (WOMD).** Three seeds (20261006, 20261007, 20261008) of the same predictor; evaluation set up to 5,858 scenarios, one window each, of which 4,972 have L ≥ 1 (label-free count). The final set is formed when labels are read (windows whose 30 scored future frames are not all valid drop out). Each seed passes or fails a usability gate. Statistical unit: the scenario, equal weight.
- **Documents.** A frozen WOMD registration; a frozen noise-controls registration (written for nuPlan, with a section on what changes on WOMD) and two frozen addenda to it; and an *unfrozen* WOMD addendum ("the addendum") that adds new items. The addendum may set anything for its own items provided it is written before labels are read; it may not change frozen text, but it may state how a frozen rule is applied on WOMD where the frozen text leaves that open, and must say so.
- **Resampling on WOMD (already fixed).** Scenario-level percentile intervals (linear interpolation) from one shared index matrix of 20,000 rows: rows 1–2,000 are the frozen registration's matrix (`PCG64(20261115)`), rows 2,001–20,000 continue the same generator. Every seed, contrast and quantity uses the same rows; within each row a ratio is recomputed from its own numerator and denominator. At 20,000 rows, each tail of a 98.75% band rests on about 125 rows, of a 95% band on about 500.
- **Interval levels already fixed on WOMD.** Frozen registration items, including the usability gate (passes when the upper end of a 95% band of model error minus constant-velocity error is below 0): 95%. Four endpoints of the addendum: 95% each (decided after the previous round). Descriptive bands of the addendum other than those in question 1: 95%, written as a fixed number. Cross-seed bands of frozen item 7 (ordinary seed pairs): 95% primary and a 98.75% companion band in a separate field, labelled "nominal, only to align the level with the same analysis on nuPlan and with items 9 and 10 of the addendum"; no reading depends on either.

## 2. Background for question 1: the noise controls (addendum items 9 and 10)

### 2.1 What they measure

Two objections to H are tested: that taking the maximum over hundreds of arbitrary small input changes yields a positive number anyway (N1, N1b), and that the per-seed best swap is an accident of tiny input details (N2).

- **N1, search-count-matched jitter.** No swap. One draw translates one of the 14 objects rigidly by δ in a uniformly random direction (history positions only; velocities, headings, masks unchanged). Each object gets L draws, so a window has 14 × L draws, the same count as its legal swaps. P = max(0, largest ADE reduction over the draws), 0 when L = 0. **ρ(δ) = mean P ÷ mean H** (same seed, same windows). δ ∈ {0.1, 0.3, 1.0, 3.0} m.
- **N1b.** As N1, but every draw moves all 14 objects at once, each by δ in its own direction. Ratio ρ_b(δ).
- **N2, test-retest.** Every non-ego object (the 14 and all candidates) is translated once by ε in its own direction; the full ledger (unmodified output and all actions) is recomputed on the perturbed input. **R(ε)** = mean, over windows, of the gain on the perturbed ledger (relative to the perturbed unmodified output) of the original ledger's best swap ÷ mean H of the perturbed ledger. ε ∈ {0.01, 0.1} m.
- **T_B** = mean of the two *directed cross-seed transfer ratios* into seed B: take seed A's best swap in each window, score it with seed B's outputs and B's own unmodified output as reference, divide the mean gain by B's mean H. **S_B = (R_B(0.1 m) − T_B) ÷ (1 − T_B)**: the fraction of the seed-specific part (1 − T) that survives a 0.1 m retest. On nuPlan the six directed transfer ratios lie between 0.50 and 0.58. With T = 0.54, S = 0.80 corresponds to R ≈ 0.908, S = 0.50 to R = 0.77, S = 0.20 to R ≈ 0.632.
- All of these are per seed. Each seed's ρ, ρ_b, R, T, S has its own band. The three-seed arithmetic mean is reported as a point only.
- The frozen registration calls these experiments "an oracle-level supplementary description" and all their bands "descriptive only"; it nevertheless attaches the sentence rules of section 2.2, and the paper will carry those sentences.

### 2.2 The frozen readings (all thresholds verbatim in substance)

"Every rule requires all three seeds to satisfy it; rules are checked in the order written; the first satisfied rule applies." [l, u] is a seed's band.

- **N1 and N1b**, on ρ(0.1 m) (and ρ_b(0.1 m)):
  1. If for either method all three seeds have l > 0.50: "more than half of H can be obtained by maximising over 0.1 m translations" (naming the method).
  2. Otherwise, if for both methods all three seeds have u ≤ 0.20: "0.1 m translations, whether of one object or of all at once, maximised over the same number of tries, obtain only a small part of H".
  3. Otherwise: report the numbers only.
- **N2**, on S_B:
  - Step 0 (prerequisite): zero-amplitude checks bit-identical, and for every seed the point R(0.01 m) ≥ the point R(0.1 m). Otherwise stop reading.
  - Step 1: if any seed has u < 0: report only "that seed's R is below T" and investigate; no sentence below.
  - Step 2: all three seeds l ≥ 0.80: "by the lower interval end, each seed's seed-specific part keeps at least 80% under a 0.1 m input perturbation".
  - Step 3: all three seeds l ≥ 0.50: "most of the seed-specific part is stable under a 0.1 m input perturbation".
  - Step 4: all three seeds l ≤ 0 and u ≤ 0.20: "the seed-specific part cannot be distinguished from the change caused by a 0.1 m input perturbation".
  - Step 5: otherwise report S_B only.
  - A seed whose band is undefined (a zero denominator in any required resample) satisfies no rule.
- If any WOMD seed fails the usability gate, these readings are "not applicable" on WOMD and only numbers are reported. No forecast exists for items 9 and 10 on WOMD.

### 2.3 How the thresholds and the level came to be (nuPlan, 2026-11-18)

- In an earlier consultation (round 17) two outside models were asked to write these reading rules. **The packet they received stated no interval level.** One answer wrote its rules for a "95% percentile interval" from a day-level bootstrap: N1 sentence "small part" if u ≤ 0.20 for all seeds, "more than half" if l > 0.50 for all seeds; N2 "stable" if l ≥ 0.50, "indistinguishable" if l ≤ 0 and u ≤ 0.25. The other answer wrote the same N1 thresholds for "the reported interval" without naming a level, and for N2 "stable" if l ≥ 0.80, "indistinguishable" if u ≤ 0.20.
- The authors combined them into the rules of section 2.2 (both N2 tiers kept; for "indistinguishable" the stricter of each condition) and attached them to the nuPlan registration's bands: "the bands are throughout the nominal 98.75% bands of section 1.6". Section 1.6 specifies, for nuPlan, three-level aggregation (window → recording → vehicle-day) and a city-stratified, day-level studentized bootstrap for means; a frozen addendum fixes the ratio bands as percentile intervals (0.00625 and 0.99375) on 10,000 day-level resamples.
- The project lead approved these thresholds on a draft that already contained that sentence; the registration was then frozen. Neither experiment had been run.
- **nuPlan status now:** predictions for N1, N1b and N2 are being generated; nothing has been scored. nuPlan readings will use the frozen nominal 98.75% day-level bands.

### 2.4 What the frozen text says for WOMD

- The noise registration's WOMD section lists the changes on WOMD: scenario-equal aggregation; "interval: the frozen WOMD registration's scenario resampling (2,000 draws, one set of indices), ratios recomputed within each draw"; ρ's denominator; N2 paired by scenario through a ported wrapper. **It states no interval level for WOMD.** The sentence "the bands are throughout the nominal 98.75% bands of section 1.6" refers to a nuPlan-specific method that does not apply on WOMD.
- The addendum therefore has to state the level for items 9 and 10 on WOMD. Drafts of the addendum since 2026-11-18 21:58 have carried 98.75% over from nuPlan; this has not been decided and is question 1. (The previous round's packet listed "per-seed noise-control quantities" among the addendum's descriptive quantities without stating that they carry these frozen readings; both answers then chose 95% for descriptive bands.)
- WOMD results are reported next to nuPlan's; no rule combines the two datasets and there are no tests between them.

### 2.5 Forecasts on record (for nuPlan only; written before any run)

Medians and 80% intervals, per the frozen registration: ρ(0.1 m): 0.04 [0.012, 0.10] and 0.03 [0.01, 0.08] (the two outside models), "≤ 0.15" (authors). R(0.1 m): 0.93 [0.83, 0.98] and 0.90 [0.80, 0.96], "≥ 0.85" (authors). R(0.01 m): 0.99 [0.969, 0.999] and 0.985 [0.96, 0.995], "≥ 0.95" (authors). ρ_b(0.1 m): 0.10 [0.04, 0.25] (authors only). No forecast for S was recorded. None of these concerns WOMD.

## 3. Background for question 2: scoring two forecasts whose band level was not recorded

### 3.1 The quantities

On WOMD the addendum compares one-forward-pass correction rules applied on top of a fitted bias correction (C-eval: a speed-decile median correction fitted on other folds).
- **N6**: from features of the single forward pass, predict the residual direction; in windows passing a threshold, step a fixed, speed-stratum-dependent distance along the stratum's principal residual axis in the predicted direction. Tuned by nested cross-validation.
- **M1**: same windows and step length as N6, but the step goes along the full predicted residual direction instead of the principal axis. Not tuned.
- **M2**: N6 with all parameters frozen, but the predicted residual is taken from a donor window (same speed stratum, another scenario) instead of the window itself. Not tuned.
- Contrasts (per scenario, averaged over passing seeds, then over scenarios): **N6 − M1** and **M2 − C-eval**. Both are descriptive; each has a three-way reading (band above 0 / below 0 / contains 0, an endpoint exactly 0 counts as containing 0). Their bands on WOMD are 95% (section 1).

### 3.2 The forecasts

Recorded on 2026-11-18 at 21:58 (UTC+08:00) by one of the authors, in draft v0.4 of the addendum:
- **P13**: "the band of N6 − M1 contains 0", probability 0.70.
- **P14**: "the upper end of the band of M2 − C-eval is below 0", probability 0.65.
- (P15, "the point of a third contrast lies between −1.0 × and +0.5 × a threshold Δ_W", is point-only and not in question.)

### 3.3 What existed when they were written

- nuPlan development results for the same contrasts were known to the forecaster (nominal 98.75% day-level bands, three-seed mean): N6 − M1 = −0.27 [−0.82, 0.29]; M2 − C-med = −6.74 [−10.20, −3.28] (C-med is the nuPlan counterpart of C-eval).
- Draft v0.4's band paragraph said: four endpoints at 98.75% each; "applies only to these four endpoints and items 9 and 10; frozen items unchanged". **No level was stated for descriptive contrasts.** The forecast records state no level.

### 3.4 What happened afterwards

- 22:21 (same day): ruling on an execution specification, by the same author: "interval level of the descriptive pairs: 98.75% throughout, the same as the four endpoints, labelled nominal, descriptive".
- 23:02 (draft v0.5): P13 and P14 were listed as scored at 98.75%, without comment.
- An independent review of draft v0.4 had given a general instruction for the forecast table: "Put the event, band level and baseline as originally asked beside each probability. Where the level is undocumented, mark it unknown and leave retrospective hit scoring blank."
- An independent review of draft v0.5 then wrote about these two: "P13–14 were written when v0.4 expressly limited 98.75% to the four endpoints and noise. A band [0.1, 2] at one level and [−0.1, 2.2] at another reverses P13." Its edit: "Leave an undocumented hit unscored or label it as retrospective."
- Draft v0.6 labelled the level "98.75% (retrospective convention: when the forecast was written the descriptive bands had no level; set after 22:20)". A review of v0.6 accepted the forecast table's treatment as "resolved in part" (for other reasons).
- 2026-11-19: after an outside consultation, descriptive bands became 95%. The current draft keeps "score P13 and P14 at 98.75% with a separate band computed only for scoring"; this is not decided and is question 2.

### 3.5 Conventions already used in the same forecast table

- Forecasts that were asked against 98.33% bands are scored with a separate 98.33% band computed from the same 20,000 rows, used only for scoring.
- Two forecasts whose level was not recorded but which concerned the endpoints are scored at "inferred 98.33%" (the level of the endpoint rule in force when they were written), labelled as retrospective scoring.
- Forecasts are scored for the record; no reading, decision or claim depends on any forecast. All are reported with their outcome, including "not applicable".

### 3.6 Direction of the level

For the same per-scenario values, a wider band makes P13 ("contains 0") more likely to be a hit and P14 ("upper end below 0") less likely. The choice is made before any WOMD label is read, so no one knows which outcome either level produces.

## 4. Questions

**Question 1. Interval level for the per-seed bands of items 9 and 10 on WOMD** (the bands of ρ, ρ_b, R, T and S, and of the item 9–10 means, to which the frozen readings of section 2.2 are applied). Candidates: 98.75%; 95%; any other (for example different levels for different quantities: say which). Choose one.

**Question 2. Scoring P13 and P14.** Candidates: score at 98.75% with a separate band used only for scoring, labelled retrospective; score at 95%, the band actually reported; do not score them (report the contrasts and their bands, and mark the two forecasts "level not recorded, not scored"); any other. Choose one rule for both, unless you give a reason to treat them differently.

**Question 3. Missing facts.** List any fact you needed for question 1 or 2 that this packet does not give, or write "none".

## 5. What is not known

The size of the final WOMD evaluation set; any WOMD value of H, ρ, R, T, S or of any contrast; whether WOMD gains are as heavy-tailed as nuPlan's (on nuPlan, for one correction rule, the 3% of windows with the largest contributions carried about 95% of the mean gain); whether WOMD scenarios are independent of each other (the frozen WOMD registration states that its bands describe scenario sampling under an independence assumption, conditional on the three trained checkpoints); any nuPlan result of N1, N1b or N2.

## 6. Answer format

For questions 1 and 2: the choice, the reason in at most five sentences, and the one fact not stated in this packet that would most change your answer. Where your reason rests on arithmetic, show it in one line. Question 3: a list, or "none". At most about 800 words in total.
