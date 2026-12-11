**Bottom line.** Plan MTR as a replication that is informative whichever way it falls. The blind effort is best spent on three decisions rather than more tooling: what counts as an informative null, how three fits are summarised, and what an action physically does to 31 slots.

Tags: **[F]** fact from the record, **[I]** my interpretation, **[P]** my proposal.

## 1. The question and MTR's role

**[I]** The paper asks three things about a predictor with frozen weights:
- whether editing which surrounding agents it sees changes its error by more than arbitrary editing does;
- whether rules using only prediction-time information capture any of that;
- whether this beats cheaper comparators (calibration, a one-forward correction).

**[F]** There is no registered cross-model significance test. AutoBot's four development intervals include zero, and planted-signal recovery varied by family and strength.

**[I]** MTR's role is therefore descriptive: it can neither rescue nor overturn AutoBot. AutoBot's null is not uniformly informative, so MTR's most useful contribution may be separating "no effect" from "could not have seen one".

Readings per contrast, with nuPlan and WOMD kept separate **[P]**:

- **Support:** the interval excludes zero and exceeds Delta_MTR, all three fits share the sign, Top-1 and 64-query weighted ADE agree, and the excess over matched random deletion is also positive.
- **Qualify:**
  - Gain in Top-1 only suggests probability reranking or mode flips rather than changed trajectories.
  - Learned deletion gain without excess over random suggests generic context thinning.
  - Replacement that beats native but not removal suggests the benefit is the outgoing agent leaving.
  - Fits disagree in sign.
- **Reverse:** the interval lies wholly below −Delta_MTR (the deployable rule harms), or held-out N6 − C-med shows calibration does as well or better.
- **Unresolved:** the interval spans zero and ±Delta_MTR, the positive control fails at that strength, or retest noise is comparable to Delta_MTR.

**[I]** Rival explanations the design can separate:
- selection on noise versus learned choice (matched random deletion);
- which replacement versus any replacement (same-outgoing-agent average);
- arrival versus departure (replacement versus removal);
- geometry versus ranking (the three scores).

**[I]** Hindsight best-action gain is non-negative by construction when no-action is in the set. It grows with candidate count, so it is a ceiling and never evidence by itself.

**[I]** What the design cannot separate:
- architecture versus training recipe versus seed, since there are three self-trained fits and the intervals condition on checkpoints;
- real information in context versus the model's unfamiliarity with edited contexts, since exposure retraining is out of scope;
- initialisation variance versus run-to-run nondeterminism. The record does not say whether the three fits share an initialisation.

## 2. What merits most attention

**[P] For this paper:**

1. **Define an informative null before any scores.** A null is informative only if the interval lies within ±Delta_MTR and MTR's own positive control recovers a planted signal of that size in the relevant family. Otherwise the language is "unresolved". The cost is modest forward compute. Skipping it risks an MTR null nobody can interpret, a likely outcome given AutoBot.
2. **Measure the noise floor first.** Compare retest and batched-versus-single discrepancies, on native and no-action records only, against Delta_MTR. If the floor approaches Delta_MTR, the 1% resolution is nominal and the owner must revise the result language.
3. **Add a cross-fit transfer reading (exploratory).** Apply the action chosen for fit A to fit B and compare with matched random. Transfer indicates a scene property; failure indicates checkpoint idiosyncrasy. It needs no new forwards if all registered actions are scored on every fit. It compares errors, so it sidesteps query identity.

**[I]** Sign agreement across three fits arises one time in four under no effect. It should be described, not tested.

**[I]** Existing forward, scoring and policy work suffices; I would not build anything new.

**[P] Later work:** exposure retraining, repeated same-initialisation fits to partition training variance, and formal cross-model or cross-dataset inference.

## 3. Materials and timing

**[P] Adapt** the WOMD registration and addendum 04 as a structural template:
- the endpoint hierarchy (W4 primary, W2 key secondary, W1 and W3 secondary);
- per-endpoint intervals conditional on checkpoints;
- the separation of original and addendum resampling rules.

**[P] Set aside** its numbers, population, baseline and resolution scale **[F: these are separate]**.

**[I]** Do not assume the comparators map across. nuPlan uses C-med; WOMD uses C-eval and C-train. The item map must say which exist for MTR and how each is computed. I am not inferring what N6's "6" denotes, and the map should prevent confusion with the six NMS outputs.

**[P]** For nuPlan, confirm that resampling is by vehicle-day. The effective sample is 40 clusters, not 2915 windows. Replacement contrasts should be labelled as holding on the 1915-window subpopulation.

**Decide blind [P]:**
- the item map and primary score (presumably Top-1, since it defines Delta_MTR; confirm);
- write semantics;
- the authoritative ledger and discrepancy tolerance;
- aggregation across fits and the meaning of "replicates";
- a checkpoint designation rule using lineage and native training criteria only;
- section 8.6 language, including the informative-null rule;
- whether selection policies are fit per predictor fit;
- the statement of what is already known (AutoBot development results, the planted-signal exercise, native errors).

**Meaningful with one checkpoint [P]** (pipeline validity only, with no gains read):
- plausibility of native error;
- no-action giving exactly zero gain;
- ledger agreement and retest spread;
- tie frequency;
- how often scenes exceed 31 agents;
- candidate-count distribution.

**Requires all three fits:**
- Delta_MTR **[F: defined on three native ADEs]**. **[I]** This is baseline information and must be declared as known at freeze.
- Cross-seed readings and the four development contrasts.

**Requires held-out data:** N6 − C-med, S − N6, the two-band readings, additivity, projection/sign, matched-search noise and retest.

**Ambiguities that change execution [I]:**
- **Write semantics.** Deletion could mask a slot, repack the array, or admit a previously truncated agent. If it promotes a 32nd agent, deletion is partly replacement, and the replacement-versus-removal contrast is confounded in crowded scenes.
- **Checkpoint identity.** Because training is not reproducible from initialisation **[F]**, the stored artifact, not the seed, is the scientific unit.

## 4. Executor handoff

**Registered (execute as written):**
- nuPlan development: four contrasts on three designated fits, 31 slots, lowest-index tie rule, both packing ledgers.
- Reporting of nested fits, uncertainty, positive-control disposition and cross-seed readings.
- Held-out template: N6 − C-med primary, S − N6 key secondary.
- WOMD: a separate registration with its own population and precedence.

**Owner decisions before any action-level score is opened:**
1. Write semantics for deletion and replacement, including truncation.
2. Checkpoint designation rule and lineage record.
3. Item map, including comparator availability.
4. Aggregation over fits and section 8.6 wording, including the informative-null and noise-floor clauses.
5. Per-fit versus shared policy fitting.
6. WOMD scope and its resampling rules.
7. Disclosure of prior knowledge.

**Exploratory (labelled, no claim language):**
- cross-fit transfer;
- decomposition across Top-1, minADE-6 and weighted-64;
- stratification by slot occupancy and candidate count.

**Leave out:**
- Cross-model significance testing, which is unregistered.
- Query-level comparisons across fits or datasets, since query identity is defined only within a model.
- Exposure retraining, which is out of scope.
- Hindsight best-action gain as evidence of benefit.
- New harness or storage work, since it does not change any conclusion.