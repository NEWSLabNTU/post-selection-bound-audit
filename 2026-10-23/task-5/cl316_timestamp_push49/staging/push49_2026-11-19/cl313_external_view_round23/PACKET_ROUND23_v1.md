# Research packet (round 23): interval level and resampling for four pre-registered endpoints

This packet is self-contained. It states facts and asks for choices; it contains no preference or prediction of the authors. Units are millimetres (mm). No evaluation label of the dataset concerned has been read, and none will be read until these choices are frozen.

## 1. Setting

- **Predictor and data.** A trajectory predictor (AutoBot) trained with three seeds on the Waymo Open Motion Dataset (WOMD). Evaluation set: up to 5,858 scenarios, one window each; the final set is formed when labels are read. Each seed passes or fails a usability gate; the main analysis averages the passing seeds (at least two are needed).
- **Per-scenario quantities.** For each scenario and each passing seed, the gain of a method is the reduction of the Top-1 ADE (30 frames) relative to its reference. A contrast between two methods is computed per scenario, averaged over the passing seeds, then averaged over scenarios with equal weight.
- **Δ_W** = 1% of the mean native Top-1 ADE of the passing seeds on the final set; it is fixed once computed and treated as a constant (its own sampling error is not in any band).

## 2. The four endpoints

| Endpoint | Role | Contrast |
|---|---|---|
| W4 | main positive endpoint | a one-forward-pass correction rule (N6) minus a fitted bias correction (C-eval) |
| W2 | key secondary endpoint | a selection rule (S) minus N6 |
| W1 | secondary endpoint | S minus C-eval |
| W3 | secondary endpoint | a training-set bias table minus no correction |

On the same scenarios W1 = W2 + W4. Each endpoint is read on its own by the state of its band [l, u] and point p: A: l > 0 and p ≥ Δ_W. B: l > 0, p < Δ_W, u ≥ Δ_W. C: l > 0, u < Δ_W. D: l ≤ 0, u < Δ_W. E: l ≤ 0, u ≥ Δ_W. Each state has a written reading (for example A: a positive gain whose point reaches Δ_W; D: a gain of Δ_W or more is excluded). There is no rule that combines the four states into one verdict, and no claim of the form "at least one endpoint succeeds". Results are reported side by side with those of a first dataset (nuPlan), with no tests between the datasets.

## 3. Facts about the resampling

- The frozen registration of this dataset prescribes, for its own analyses: scenario-level resampling, 2,000 resamples, percentile intervals, generator `PCG64(20261115)`, one matrix of resampling indices shared by all seeds and all paired contrasts. It states no interval level; where it refers to an earlier probe for definitions, that probe used 95%. Its usability gate, as implemented in that probe's code, passes a seed when the upper end of a 95% band of (model error − constant-velocity error) is below zero.
- The four endpoints belong to a later addendum, not to the frozen registration. The addendum currently reuses the frozen resampling paragraph for them. Being unfrozen, it may specify for its own quantities a different level, a different number of resamples or a different interval type, provided this is written before labels are read.
- With 2,000 resamples, the percentile endpoints of a 95% interval rest on about 50 resamples in each tail; of a 98.75% interval on about 12.5.
- On the first dataset, bands were reported as "nominal 98.75%" (1 − 0.05/4, from four confirmatory parameters of that registration), computed by a different, day-level resampling routine with 40 clusters. On WOMD the unit is the scenario.
- On the first dataset (development set), the per-window gain of the N6 rule was heavy-tailed: the 3% of windows with the largest contributions carried about 95% of the mean gain, the rest roughly cancelling. Whether WOMD gains are similar is unknown.
- Some earlier forecasts about these endpoints were stated against 98.33% bands (three endpoints at the time). They will be scored with bands at the level at which they were asked, whatever is chosen here.
- The addendum also reports descriptive quantities with bands: increments of descriptive arms, a few descriptive contrasts, per-seed noise-control quantities. None has a reading that combines with the endpoints.

## 4. Questions

**Question 1. Interval level for W1–W4.** Candidates: 95% for each; 98.75% for each (Bonferroni over four); different levels by role (say which); any other. Choose one.

**Question 2. Resampling for W1–W4, given your level.** Keep 2,000 percentile resamples; or more resamples (how many, and how to generate them so that one index matrix stays shared by all seeds and contrasts); or another interval type (name it). Choose one.

**Question 3. Level for the addendum's descriptive bands.** The same as the endpoints; 95%; any other. Choose one.

## 5. Answer format

For each question: the choice, the reason in at most five sentences, and the one fact not stated in this packet that would most change your answer. Where your reason rests on arithmetic, show it in one line. At most about 800 words in total.
