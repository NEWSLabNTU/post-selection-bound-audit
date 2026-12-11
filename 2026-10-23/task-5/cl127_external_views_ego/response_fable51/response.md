Below is my own reading of the design. Where I lean on background knowledge about nuPlan or UniTraj rather than on your document, I say so explicitly; please verify those points against your pipeline.

## 1. Is the logged ego an appropriate sole target?

**It is defensible as a primary endpoint, but it is a narrower endpoint than the title "multi-agent trajectory prediction" suggests, and the paper should say so.**

Strongest arguments **for**:

- *Cleanest observation.* The ego's history and future come from localization, not from a tracker, so there is no track dropout, no occlusion, no ID switches, no label noise in the 3 s future. The gain D_w(a) is therefore measured against a near-noise-free reference, which is exactly what you want when the effects you are after are likely centimetre-scale differences in Top-1 ADE.
- *Deterministic, model-independent window definition.* The ego exists at every timestamp, so a 15 s grid with "nearest ego observation" needs no target-selection rule, cannot be gamed, and gives the same windows for AutoBot and Wayformer. That is a real asset for a pre-registered, sealed confirmation split.
- *Sensor geometry is centred on the target.* The native top-K set and the pool of agents "beyond truncation" are drawn from the region where perception is densest and most reliable. For a non-ego target, agents on the far side of that target relative to the ego are systematically missing from the candidate pool, which would confound "beyond truncation" with "beyond sensing range".
- *Simple dependence structure.* One target per window, windows nested in recordings, recordings in vehicle-days; a vehicle-day bootstrap is clearly appropriate.

Strongest arguments **against**:

- *Target distribution shift between training and evaluation.* Training used every filter-passing vehicle; the ego is one track among many per scene, so it is a small minority of training targets. The ego is also behaviourally atypical: a small set of professional data-collection drivers following assigned routes, with (from my knowledge of nuPlan) frequent pickup/drop-off stops in the Las Vegas logs and generally conservative driving. Its input features also differ in kind: noise-free history versus tracked histories for the agents the model mostly learned on. The frozen models may be mildly out-of-distribution on the ego in ways that interact with how they use neighbour slots.
- *The scientific claim is about input-set handling, not about the ego.* If the finding is "truncation drops useful agents and a decision-time policy can recover part of the headroom", a reviewer will reasonably ask whether this holds for the targets a deployed predictor actually predicts: other road users. Ego-only evidence cannot answer that.
- *Many trivial windows.* On a fixed 15 s grid, a substantial fraction of ego anchors will fall on red lights, queues, or stops (my expectation from nuPlan, not something I can quantify for your logs). Top-1 ADE over 3 s for a stationary target is near zero, D_w(a) is near zero for all swaps, and the headroom and policy comparisons will be driven by a minority of moving windows. That is not wrong, but it compresses effect sizes and inflates the share of "abstain is optimal" windows.
- *Effective sample size.* ≤20 windows × 243 recordings ≈ 4,900 windows, but clustering by vehicle-day means roughly 243 independent units. With one target per window you cannot increase that by adding targets, but multiple targets would at least tighten within-cluster estimates.
- *Deployment framing.* A planning stack does not consume a prediction of its own ego. Open-loop ego prediction is a legitimate benchmark task, but the "why this matters" paragraph has to be about the model's agent-set mechanics, not about the ego's forecast per se.

One technical mismatch to check (my knowledge, not your document): training in UniTraj uses whatever velocities the converted dataset provides. If the ego's training-time velocity came from the recorded ego state rather than from backward differences of position, your evaluation-time recomputation introduces a small train/test feature mismatch for the ego only. It is probably harmless, but it should be verified and stated, because it affects only your evaluation target.

## 2. Objections to expect, and how convincing the answers are

| Objection | Likely answer | How convincing |
|---|---|---|
| "The ego is one driver population; nothing shows this transfers to other agents." | The mechanism is target-agnostic; ego is a clean proxy. | Weak on its own. Becomes adequate only with a secondary non-ego analysis. |
| "Training targets ≠ evaluation targets." | Ego is present in training; report baseline ADE for ego vs non-ego targets on a held-out development set to show no gross miscalibration. | Reasonably convincing if the baseline numbers are comparable. |
| "Most ego windows are stationary; your headroom is a tail statistic." | Pre-registered stratification by ego motion state (e.g., speed at anchor), report both pooled and stratified results. | Convincing if the stratification is declared before unsealing. If it appears post hoc it will look like fishing. |
| "Why predict the ego at all? Planners don't." | The study is about how a frozen predictor's input set is formed; ego is the target with the best-observed neighbourhood. | Moderately convincing; needs to be explicit in the framing. |
| "Candidate pool quality differs by target type; the ego result may be an upper bound." | Acknowledge; this is an argument that ego results are optimistic for non-ego targets. | Honest and acceptable, but it reinforces the need to show non-ego numbers. |
| "Nearest-K around the ego is the easy case; for other targets truncation interacts with sensing shadows." | Same as above. | Same. |

## 3. Alternatives and what each changes

**(a) A single non-ego target per window, chosen by a fixed rule.** Keep the ego-anchored timestamps; pick, e.g., the filter-passing vehicle nearest the ego with a complete 3 s future and sufficient history. Changes: a pre-registered selection rule that must not depend on model outputs; the top-K set and swap pool are recentred on that vehicle; the ego becomes a candidate agent (note: a perfectly observed candidate, which may give swaps involving the ego an outsized gain and should be reported separately). New problems: survivor bias (vehicles with complete futures are nearer and slower), tracker noise in the future used for scoring, sensing shadows in the candidate pool, and occasional windows with no eligible target. Dependence structure and compute are unchanged.

**(b) All filter-passing vehicles at the anchor as targets.** Changes: variable number of targets per window; strong within-window correlation (shared scene); a decision whether to weight per target or per window; compute for exhaustive headroom scales with number of targets (often 5–15×). Candidate pools overlap across targets, so the same physical agent is "kept" for one and "beyond truncation" for another, which is informative but complicates attribution of deletion vs fill components. New problems: dense scenes dominate; the ego's atypicality is diluted rather than addressed; needs the same selection caveats as (a). The vehicle-day bootstrap remains valid.

**(c) Secondary non-ego analysis on the same windows.** The cheapest credible addition: at each existing anchor, also evaluate one non-ego target under rule (a). No new windows, same clustering, roughly doubles compute. New problem: it must be declared as secondary now, before any confirmation-split model output is examined, or it will not be credited as pre-registered.

**(d) Uniformly random eligible vehicle per window (fixed seed).** Removes rule-induced selection bias, adds sampling variance; otherwise as (a).

**(e) Paired ego/non-ego target per window.** Lets you test the target-type effect directly (difference in headroom and in policy gain within the same scene). Modest extra compute; the pairing improves power for that specific contrast. Same selection caveats as (a).

**(f) Change the ego windows themselves** (e.g., anchor only on moving ego, or on nuPlan scenario tags). I would not do this for confirmation: it breaks the sealed definition. Stratification achieves most of the benefit without redefining windows.

## 4. Given the sealed confirmation split: keep, add, or switch?

**Keep the ego as the primary pre-registered endpoint, and add before unsealing.** Switching now would discard the main advantage of the current design (a model-independent, sealed window definition) and would itself look like an endpoint change. Specifically:

1. Keep ego Top-1 ADE as the primary claim and word it as a claim about the ego target.
2. Add, as a time-stamped amendment before any confirmation inference is run, a secondary analysis per (c) or (e): one non-ego target per existing anchor under a fixed rule, same metrics, same policies, same bootstrap. Develop and freeze the rule on the development split first.
3. Add a pre-registered stratification of ego windows by motion state (and ideally by number of eligible agents L_w, since windows with L_w = 0 contribute nothing to swap headroom).
4. Report, from the development split, baseline ADE for ego versus non-ego targets to pre-empt the calibration objection.
5. Verify and document the ego velocity convention relative to training.

Your note that no oracle labels from the new models have been examined yet is what makes this feasible; that window closes as soon as confirmation outputs are inspected.

## 5. Other remarks on this point

- Be explicit that "headroom" is defined for a single frozen model, a single target, and a single intervention class; it is not a property of the scene.
- State the eligibility criteria for agents beyond truncation (minimum valid history, type). If poorly tracked agents are eligible, some swap gains will reflect noise injection rather than information, and that will differ between ego and non-ego targets.
- Report gains in metres and as a fraction of the baseline ADE per stratum. Ego 3 s Top-1 ADE on nuPlan is likely small (my expectation), so a result that is statistically clear can still be practically negligible; readers will want both numbers.
- When the non-ego secondary analysis is run, flag swaps that insert the ego separately: its noise-free state makes it a non-representative candidate.
- If the eventual message is that the ego and non-ego results agree, the ego-primary design will look prudent. If they disagree, you will be glad the disagreement is on record as pre-specified rather than discovered. Either way the secondary analysis costs little and protects the paper.