# Three WOMD trajectory predictors: consolidated evidence handoff
Tier 1 - If the action or score joins are wrong, synthetic results are misattributed; recover from the archived fixtures, saved native predictions and independent scorer.
Action: none

This is an evidence record for review. All scenes and futures are synthetic. Revision 5 supersedes the earlier consolidated handoffs and is the single English handoff for relay. It retains the sealed revision 4 record and adds the shared 384-history results, native MTR return readback and a separate CPU parity check. It incorporates the earlier checkpoint, common-fixture and 14-action work, then adds input, native inference and mechanism controls. The first edition and the source evidence archives are retained unchanged. No laboratory server, production dataset, holdout, training, or paid API was used. This document does not authorize a new run. The closing claims and the revision 4 package manifest apply to the sealed source evidence, not to the revision 5 additions. The revision 5 handoff digest is recorded next to this file. [C01][C02][C03][C04][C05]

## Location and artifact map
Local directory: `C:\Users\12254\Documents\WOMD_Three_Model_Consolidated_20261126\current_r4\`. The sealed revision 4 source evidence is under the directory above. The sole current handoff is the same filename under `current_r5\`. The archived r4 ZIP uses the evidence paths listed below and does not contain the additions in this revision.

| Evidence | Relative paths |
|---|---|
| Three-model action join | `evidence/three_model_join.csv`, `evidence/join_models.py`, `evidence/join.log` |
| NDPNet native sweep and partial-history evidence | `evidence/outgoing_sweep.csv`, `evidence/history_results.json`, `evidence/raw_ndpnet.json`, `evidence/arm_scores.json`, `evidence/archive_replay.json` |
| MTR raw predictions, ingress and scores | `evidence/mtr_extension/native_outputs/`, `evidence/mtr_extension/outgoing_sweep.csv`, `evidence/mtr_extension/arm_scores.json` |
| DenseTNT raw predictions, ingress and scores | `evidence/dense_extension/dense_raw.json`, `evidence/dense_extension/dense_outgoing_sweep.csv`, `evidence/dense_extension/dense_arm_scores.json` |
| Prior provenance and original four-arm verification | `evidence/RELEASE_DIGESTS.tsv`, `evidence/prior/Three-model-synthetic-audit-r2.zip`; that ZIP encloses the first CPU and WSL audit ZIPs unchanged. [C01][C02][C03] |
| Prior ingress recount and pre-score rehearsal | `evidence/archived_ingress_recount.csv`, `evidence/archived_ingress.py`, `evidence/preflight/` |
| Fixture, scripts, commands, failures | `evidence/PLAN.md`, `evidence/fixture.py`, `evidence/score.py`, `evidence/sweep.py`, `evidence/summarize.py`, `evidence/COMMANDS.txt`, and corresponding MTR/DenseTNT subdirectories. Pre-run manifests are adjacent. |
| Subsequent evidence sets | evidence/CONTINUATION_INDEX.tsv and evidence/continuation/ |
| Integrity | The archived r4 claims receipt binds the original project artifacts, and its `SHA256SUMS` binds that archived payload. |

## Fixed inputs and scoring
- The fixture contains ego 1000 at the same physical anchor (t=1.0 s, world position (100, -40) m, heading 0.23 rad). The default interaction IDs are 1001 and 1002; ego is outside that pair. The ordered baseline neighbors are 1001 through 1014 and the donor is 1015. The map, raw signal, unaffected tracks, synthetic future and 10 Hz clock are held fixed. Prior audit verified that the models consume different native map/signal representations. [C01]
- For every outgoing ID, R removes it, compacts the surviving 13 neighbors and appends 1015; D removes it without refill; O removes and appends the original. B is a shared baseline. Thus 1 baseline plus 3 x 14 arms gives 43 unique execution labels per model, with O for the already-last ID an identical-roster repeat. There is one physical scene and one donor, not 14 independent scenes. For NDPNet two extra partial-history forwards were run at outgoing 1006.
- Join prediction by stable ego ID and select the first native-score argmax; independently transform NDPNet coordinates to the world pose. MTR and DenseTNT exports already use world XY. Shared scorer computes mean Euclidean error on the valid t+0.1 through t+3.0 s sample grid. Timestamp labels are assigned from the native output convention; the explicit one-tick label mutation tests the join, not an independent timestamp field in the native outputs. No valid future from the scoring target is sent to the predictor.
- Symbols: B/R/D/O are ADE in metres; net = B-R, removal = B-D, conditional addition = D-R, reorder delta = O-B. Aggregations below are descriptive action counts, not inferential statistics.

## Prior execution and model provenance

The first audit located the publisher weights, verified checkpoint bytes and ran strict CPU loading for MTR and DenseTNT. MTR's CPU native forward stopped at its custom attention CUDA dependency; a subsequent bounded WSL2 GPU run built the author's attention and KNN extensions and saved all four native arms. The first extension build failed on a missing cusparse.h header; this was resolved inside the isolated prefix without editing operator source. The common r2 audit reused MTR and DenseTNT outputs after input matching and generated NDPNet CPU outputs on the shared fixture. The fresh sweep below subsequently ran all three again. [C01][C02][C03]

| Predictor | Release identity and bytes | Strict load and native path |
|---|---|---|
| MTR baseline | HF revision addbf21a5cb53b0993006fbb7dbdbf01f0408cee, 100_percent/MTR/checkpoint_epoch_30.pth, 777,075,481 bytes. Publisher LFS pointer matched. Source 67229c4373a5cf1cf6c7464dbfd3ad391181d75e, context disabled. | 842 strict keys. CPU load-only adapter used initialization compatibility shims; native WSL2 / RTX 4050 ran on Python 3.10.22 and torch 2.6.0+cu124. Audited YAML mtr+100_percent_data.yaml; shipped intention points pinned in the evidence. Historical training config/commit and anchor equivalence are not bound by the checkpoint. The KNN budget mixes agent and map tokens; it is not a vehicle-roster cap. [C01][C02] |
| DenseTNT vehicle marginal | Public Drive archive densetnt.raster.vehicle.1.zip, 1,621,056,896 bytes; epoch-21 member waymo.densetnt.raster.vehicle.3/model_save/model.21.bin, 124,868,973 bytes. Public download succeeded despite the first preview returning 429. [Author release](https://github.com/Tsinghua-MARS-Lab/M2I/tree/a0ac39245216c678cfd39dcbca6f121cc3d59da9#marginal-trajectory-prediction). | 270 strict keys. Native Cython vectors and 224 × 224 × 60 raster, then original CPU marginal decoder. Peer actor history occupies planes 20–30; the raster is shared and has no per-ID channel. Hidden size 128, six modes, 80 ticks, NMS 7.2, audited raster flags. Exact historical training config is unbound. [C01][C03] |
| NDPNet | HF revision 3227807d1630bc1b9d7f2757fe8ef854245a0e62; 131,497,434 bytes; epoch 30. Source 814544e98171f2bd1e27e63f99aa4ba6794f05ab. | 1,280 strict keys, 11 history ticks, 80 future ticks, six modes. Test-style current-valid ego mask, native logits and refined local trajectories before the 2 Hz submission thinning. The feature adapter uses 357 map segment starts and native light state at the current tick. [C01] |

Full digests are in `evidence/RELEASE_DIGESTS.tsv`; the immutable primary archives in `evidence/prior/` include the exact configs, command and build records, and recorded provenance gaps. Raw map and signal fields were held fixed across arms. The tested MTR baseline has no signal tensor; DenseTNT's optional signal flags were off; NDPNet received current GO on lane 2 and unknown earlier states. [C01][C02][C03]

### Original common-fixture r2 comparison

| Model and r2 output source | B ADE (m) | R ADE (m) | D ADE (m) | O ADE (m) |
|---|---:|---:|---:|---:|
| MTR, saved GPU outputs | 0.752585746 | 0.714602990 | 0.704605437 | 0.752585747 |
| DenseTNT, saved CPU outputs | 0.426491328 | 0.447725621 | 0.421695875 | 0.426491017 |
| NDPNet, r2 CPU forward | 0.318591561 | 0.340963312 | 0.322638023 | 0.318591680 |

The original comparison scored 1006→1015, not all 14 proposals. MTR reuse evidence is a paired CPU preprocessing replay of the projected fixture and match of IDs, masks, agent and map tensors; historical GPU input tensors were not separately hashed. DenseTNT reuse verified the stored image and road-vector hashes and per-ID raster footprints. Its earlier raw export retained all six scores and the winning 30 world positions; the fresh sweep retains all six paths. For the r2 analytic score control, a higher native score on a 2 m offset path won over a lower-scored exact path. Details and signed contrasts are in `evidence/prior/Three-model-synthetic-audit-r2.zip`, members `four_arm_scores.json`, `shared_actions.json` and `records/`. [C01]


## Fresh sweep results
**131 native inference calls:** MTR 43, DenseTNT 43, NDPNet 45. All 129 shared-condition prediction rows were independently scored, plus two NDPNet partial-history replacements. Each model repeats the previously scored action and extends the sweep to the 13 other outgoing IDs. [C01][C02][C03]

| Model | Positive B-R / 14 | B-R range (mm) | Positive D-R / 14 | D-R range (mm) | Largest absolute O-B (mm; moved ID) |
|---|---:|---:|---:|---:|---:|
| MTR | 6 | -55.222 to +343.491 | 3 | -29.985 to +218.547 | +0.938881; 1002 |
| DenseTNT | 1 | -38.698 to +28.109 | 0 | -214.755 to -14.136 | -0.000765; 1013 |
| NDPNet | 1 | -50.210 to +266.291 | 1 | -36.586 to +4.570 | +0.001162; 1007 |

The last column reports the signed delta of the case with the largest absolute delta. Baseline and reordered top-1 mode were both 0 in those three cases. At the stored precision, all three net gains have the same sign in 8 of 14 actions and all three conditional additions in 10 of 14; both same-sign sets are negative. The three baselines and all refreshed 1006 interventions have the same ADE as their corresponding archived comparisons at the stored precision. DenseTNT also matches all archived log scores in those four arms. The three tables were joined by outgoing and incoming IDs after checking the exact roster, ego ID and score offsets. [C01][C02][C03]

The archive replay tolerances (1e-6 m for MTR/NDPNet, below 1e-5 m for DenseTNT) were computational guards, not scientific tolerances for order effects. Native score mode indices are model-specific. NDPNet scoring negative controls rejected an incorrect ego ID, incorrect donor, refill and an explicitly shifted timestamp label. [C01]

## History and ingress evidence
The 11/21 checks here use an audited synthetic any-valid rule with an unchanged 11-tick native model input. They are not outputs from the project's eventual ranking policy. The older 10 ticks are generated synthetic positions. Original common ingress covers 14 recent and 14 early-only proposals per model. For recent donor history all 14 passed original native ingress; the 11/21 rules both admitted 14. For early-only the 11 rule admitted 0 and 21 admitted 14; the early donor was absent in all three native inputs under forced ingress and no early replacement was scored. The recount of stored footprints found that, for each recent replacement in this fixture, DenseTNT had 11 incoming in-bounds writes, all 11 unique relative to reconstructed deletion occupancy, with 11 gained and 11 lost actor pixels versus baseline. Early-only yielded zero incoming writes and zero gains, with 11 lost actor pixels; its raster built from stored footprints is not an extra model forward. A constructed overlap control shows why write counts and unique occupied pixel counts are different. [C01]

NDPNet partial-history probes (`history_results.json`) hold 1006 out and vary the history of 1015. A single valid observation at the first history tick, the preceding tick, or the current tick, and two separated valid observations at -2 and 0, all leave the ID present and zero effective consecutive vector steps. Adjacent -2/-1 and -1/0 each yield one effective step; full recent history yields 10. The early-only case has no retained ID. All rows with zero effective steps have null scores and null conditional gains by the run protocol; they were not forwarded. This is an input-mask observation, not a criterion for a formal dataset or proof of effect through a particular graph edge.

| NDPNet scored history at outgoing 1006 | Replacement ADE (m) | Conditional addition (mm) |
|---|---:|---:|
| Adjacent -2/-1 | 0.321538328 | +1.100 |
| Final pair -1/0 | 0.308688300 | +13.950 |
| All 11 recent | 0.340963312 | -18.325 |

## Implementation and execution record
- **MTR:** publisher baseline from [HF revision addbf21](https://huggingface.co/Student-Xiaoji/LLM-Augmented-MTR-models/tree/addbf21/100_percent/MTR), distinct from the augmented model, with [source 67229c4](https://github.com/SEU-zxj/LLM-Augmented-MTR/tree/67229c4373a5cf1cf6c7464dbfd3ad391181d75e) and archived context-disabled config and intent points. Same isolated Windows WSL2 / RTX 4050 prefix as the prior audit; runtime and operator checks are preserved. Weight digest is rechecked by the native adapter, and strict load matched 842 keys. Initial sandbox WSL probe was refused; the reviewed invocation found the pinned files. First foreground attempt failed before model load because the operator digest manifest uses source-relative paths. After fixing its working directory, all 43 predictions and ingress files were emitted, but the adapter process exited nonzero in its final summary because it looked up the literal arm name 'reorder' rather than the expanded labels. The 86 output files were subsequently read and independently scored; this is an observed post-output reporting error, not an exit-0 inference invocation. [C02]
- **DenseTNT:** [M2I source a0ac392](https://github.com/Tsinghua-MARS-Lab/M2I/tree/a0ac39245216c678cfd39dcbca6f121cc3d59da9). Published vehicle raster marginal archive and its epoch-21 member were reacquired and byte-matched against the prior recorded digests (see `dense_extension/weight.log`). Fresh CPU environment; first setup stopped on the default uv cache being read-only, then the workspace cache build completed. Separate benchmark interest metadata from explicit marginal request: the full sweep uses a one-entry target prefix selecting ego, with pair target selection disabled, while retaining the default-interest mask for present IDs. This lets native preprocessing preserve actual requested order when 1001 or 1002 is moved to the final slot. Vector order and actor raster footprints are verified against native tensors. The archive replay checks image/map hashes, vector IDs and projected footprints; the new raw output also contains all six coordinate paths rather than the previously saved winning path. [C03]
- **NDPNet:** [source 814544e](https://github.com/HuaHu-yizhou/NDPNet/tree/814544e98171f2bd1e27e63f99aa4ba6794f05ab) and [published checkpoint](https://huggingface.co/Pahok/NDPNet/tree/3227807d1630bc1b9d7f2757fe8ef854245a0e62). Existing Windows Python 3.9.13, torch 2.8.0+cpu, PyG 2.6.1. Public model and published agent/map feature bodies; bypass the dataset constructor and create a synthetic in-memory scene. Strict load matched 1,280 keys. First attempt stopped at the predictor-module digest comparison owing to one extraneous character in the digest literal, before weight load; measured hash matched the previous archive. The corrected digest check and forward passed. The optional torch-spline-conv WinError 127 warning was retained. [C01]

## Pre-score bookkeeping rehearsal

The standalone checker in `evidence/preflight/` ran 24 checks including six single-fault rejections. It distinguishes selector eligibility, retained IDs, effective native observations, unavailable earlier history, and missing versus failed inspection. It reports windows, distinct window-donors and action keys; first choice and first verified-supported choice are separate diagnostic outputs. In the mock seven windows are comparable between 11 and 21, one of those has no actions, and an eighth window lacks the older segment. Mock eligibility is 7 versus 9 actions and verified common support is 5 versus 6. Five supported short-window actions correspond to four window-donors across two windows. Designed mock cases exercise a rank change without support growth, eligibility growth without support, and actual support-set growth in the mock. The archive replay reproduces ingress counts without policy ranks. The checker takes summarized ingress flags, not model tensors; no project ranking, real coverage or new forward was obtained in this rehearsal. Tables, fixture, executable check and stdout are preserved; the former narrative preflight report is not included.

### History-source facts and unmeasured comparisons

At the published WOMD anchor, standard records contain ten past samples and the current sample; the extra ten older ticks are not observed at that origin. [WOMD format](https://waymo.com/intl/en-ca/open/data/motion/). A 20-second v1.2.0 training source is named in [ScenarioNet Appendix F.1](https://proceedings.neurips.cc/paper_files/paper/2023/file/0c26a501df8fb919a0350e2df06b5d39-Paper-Datasets_and_Benchmarks.pdf), with no verified access, split membership or time alignment for this project. Reanchoring a 91-sample record at index 20 leaves 70 recorded future samples and changes the task origin. Waymo's [v1.3.0 notes](https://github.com/waymo-research/waymo-open-dataset/blob/master/LOG.md#october-2024-update) document a signal-alignment change. Dataset choice, source grouping and aggregation are not resolved by the experiments documented here.


## Subsequent local mechanism and selector-input checks

All continuations used synthetic inputs and the same audited model families and checkpoints. The evidence folders below use relative paths within the ZIP; the provenance index records the corresponding Windows source paths and archived digests.

- **Local controls.** Repeated the native MTR baseline and actor-1002-to-tail reorder three times each on the original and perturbed fixture; repeat outputs matched within each arm. The original reorder delta was +0.938881 mm; the perturbed reorder delta was +0.000091 mm. DenseTNT's same-pixel overlap control added 11 donor writes and a donor vector but no newly occupied actor raster pixels; a spatially separated control added 11 such pixels. NDPNet decoder hooks distinguished a retained ID from direct adjacency: zero adjacent valid history steps and one old adjacent step had no direct edge to ego in the tested arms; the final adjacent pair had a direct edge for the near donor and no direct edge for the far donor. This hook does not exclude indirect routes through other objects. See evidence/continuation/local_controls/.
- **History-only selection probes.** In 45 native preprocessing checks, three fixture variants crossed five roster proposals and three models. The diagnostic ranking uses count of past valid ticks then stable ID, with scoring futures absent. In the eligibility-growth case raw candidates go from two to three, but jointly observed donors stay at two; raw first goes from 1015 to early-only 1017; first jointly observed stays 1015. In the re-ranking case both counts stay at two and first jointly observed changes from 1015 to 1016. A third case retains singleton 1016 in all three inputs, with one DenseTNT actor raster write and zero effective NDPNet adjacent history steps. The prior any-valid-plus-labeled-target eligibility helper is not used for ranking in this continuation. Earlier-than-origin observations are not imputed. See evidence/continuation/history_only/.
- **Native re-ranking join.** The first two probes project to identical 11-frame model inputs for each of four ordered rosters. Four native forwards per model scored baseline, delete 1006, replace with 1015 or replace with 1016, using the fixed future sidecar. Replacement 1016 minus replacement 1015 ADE was -62.938 mm (MTR), -20.110 mm (DenseTNT), and -17.093 mm (NDPNet). Relative to deletion, 1016 was -41.855 mm (MTR), +5.018 mm (DenseTNT) and -6.996 mm (NDPNet). Early-only 1017 has undefined conditional gain and was not run. The singleton case was not scored in this experiment. See evidence/continuation/policy_contrast/all_scores.json and policy_rows.csv.
- **MTR compiled KNN trace.** Moving 1002 to the end changed return sequences for 125 of 125 original queries, and changed membership at one map query at a tied cutoff (distance 11.5256226146 m recomputed from observed coordinates). It changed sequences for 170 of 170 perturbed queries and changed no membership there. Compiled tie and untied controls distinguished cutoff membership changes. A stable-ID graph replay reduced the original +0.938881 mm ADE difference to -0.000247 mm. This replay replaced both membership and slot order. See evidence/continuation/policy_contrast/knn/.
- **MTR graph separation.** Holding the reordered roster fixed, a four-cell graph intervention crossed original or reordered membership with each of the two graph slot templates. The differing map token was exchanged in place. Membership raised ADE by +0.938632 or +0.939133 mm, depending on slot template; order at fixed membership changed ADE by -0.000004785 or +0.000495954 mm. Maximum all-modes XY component deltas were 6.423950 mm for membership and 0.015259 mm for order. The native reorder repeat matched all scores and coordinates. Six forwards include four factorial cells, native baseline and a native reorder repeat. The earlier unsuccessful invocation stopped at import before loading the model; the checked helper fixed it. These are findings for this identified fixture and graph construction, not a bound for other scenes. See evidence/continuation/mtr_knn_factor/factor_scores.json and the paired execution logs.

## Additional controlled donor-motion variants

The preceding re-ranking comparison used a single reference scene. A further 36 native forwards extended it with three deterministic variants, varying the two donor histories while holding the shared ego, timestamp, 14 baseline tracks, outgoing ID 1006, ordered roster templates, map, signal and generated scoring future fixed. The model fixtures contain no scoring future and their future bits are invalid. The fixed variants were: exchange both full donor histories across IDs, longitudinal lead/follow, and distinct longitudinal offsets with lateral motion. These are variants of one scene, not independent scene draws. Runtime path: MTR local WSL2/RTX 4050; DenseTNT managed-cloud CPU; NDPNet local Windows CPU. The adapters and checkpoint digests are verified in the corresponding launch logs. All 36 arms recovered ego 1000 and passed the scorer, with argmax mode 0. DenseTNT verified vector order and reconstructed raster actor occupancy for each arm. Scorer controls rejected a wrong roster, wrong ego, and shifted supplied tick labels.

| Variant | Model | Replace 1015 minus delete (mm) | Replace 1016 minus delete (mm) |
|---|---|---:|---:|
| ID exchange | MTR | -41.855 | +21.083 |
| ID exchange | DenseTNT | +5.018 | +25.128 |
| ID exchange | NDPNet | -6.996 | +10.097 |
| Longitudinal | MTR | +609.570 | +35.058 |
| Longitudinal | DenseTNT | +510.056 | +6.256 |
| Longitudinal | NDPNet | +628.874 | -42.057 |
| Lateral | MTR | +23.430 | +2.068 |
| Lateral | DenseTNT | +35.232 | -44.569 |
| Lateral | NDPNet | +3.423 | -18.265 |

Positive values are higher ADE than deletion. In the ID exchange, all six model-by-donor comparisons yielded scores and trajectories identical to the original other-history arm. For baseline and deletion, all models reproduced all outputs across variants (18 checks, with zero ADE difference against the original). The longitudinal and lateral rows intervene on both donor position and velocity; the experiment does not attribute an effect to either independently, nor does it test realism, ranker quality or a formal window. Evidence: evidence/continuation/donor_variants/PLAN.md, build_variants.py, variant_scores.csv, variant_contrasts.csv, variant_results.json, and the model-specific readbacks. A first network-restricted Windows call to fetch the authorized cloud result archive failed; the isolated Library transfer subsequently succeeded and was verified byte-for-byte. No lab endpoint was involved.


## Matched-count history masks: native forward and effective support

A single donor in the longitudinal variant (ID 1015) retained [0,4,5,6,10], [0,2,5,8,10], or [10] in the 11-tick input, with tick 10 current. The two five-frame masks have identical valid counts, first/last timestamps and mean timestamp, but two versus zero adjacent pairs. The underlying history positions, current pose, ego, scoring future, roster and map are fixed. The masks expose different intermediate times and positions, so this does not identify continuity separately from which intermediate frames are visible. Every native forward has the same target definition and no valid scoring future supplied.

The 36 calls cover four arms in each of three masks for each predictor. Baseline, deletion and unchanged donor 1016 are the invariance controls; their six scores and 80-step world trajectories matched across masks. MTR retained the donor and the native mask exposed the declared 5/5/1 samples. DenseTNT retained the donor in its native vector path and reconstructed 5/5/1 additional actor raster entries relative to deletion, counted over time-indexed raster channels. Native donor vector hashes differ between masks. The Cython layout uses each valid state as a vector start or end where applicable; a current-only donor supplies a vector end at tick 10 and a raster entry even though it supplies no vector-start XY row. NDPNet retained the donor ID in all three masks but its native valid transition ends were [5,6], [], and []. A diagnostic forward with zero effective donor transitions is recorded separately and does not make the common action supported.

| Model | Clustered: replace minus delete (mm) | Scattered: diagnostic difference (mm) | Current-only: diagnostic difference (mm) |
|---|---:|---:|---:|
| MTR | +745.412 | +812.864 | +847.065 |
| DenseTNT | +267.865 | +346.780 | +34.094 |
| NDPNet | +52.085 | -0.000278 | +0.000422 |

The clustered mask passed the three-model effective-ingress screen; the scattered and current-only masks did not. Thus common conditional gains for the other two masks are null. The small NDPNet forced-roster readbacks are not encoded as zero or treated as successful additions. The same-count contrast is an input/forecast demonstration, not an eligibility policy or real performance result. See evidence/continuation/history_masks/ for native logs, raster footprints, vector hashes and code excerpts, MTR masks, NDPNet masks, all scores and the fixtures.

## Scoring-target sensitivity on fixed forecasts

Read 48 archived forecast arms from the reference and three donor variants, with native top-1 indices held fixed. On the same 30 ticks, shift the original target by a quadratic-in-time displacement in ego-heading coordinates, with 3 s longitudinal endpoints -2/0/+2 m and lateral endpoints -0.5/0/+0.5 m. Anchor position and instantaneous velocity correction at the anchor are zero. This is a diagnostic scoring grid, not a probabilistic forecast, plausibility or collision test, or sample of independent futures. The central target reproduces the archived scores; a triangle-inequality guard checks every signed difference. No new forwards were run for this section.

Across 18 model-by-action contrasts after excluding the duplicate-geometry ID-exchange controls, 15 take both signs across the nine scoring targets (reference 5/6, longitudinal 4/6, lateral 6/6). The three nonflipping contrasts are MTR reference 1015 and the two MTR longitudinal replacements; all remain higher-error than deletion on this grid. For example, the fixed DenseTNT longitudinal-1015 forecast is +510.056 mm versus deletion at the center and spans -80.005 to +532.869 mm. Duplicate ID-exchange contrasts matched the corresponding original opposite-ID grid at the stored precision; all 216 rows including those duplicates remain in the evidence. No real-world frequency is estimated. See evidence/continuation/future_sensitivity/future_grid.csv, future_summary.csv, archived_top1_readback.json and score_future_grid.py.

## Synthetic development-bookkeeping dry run

The mock-only audit distinguishes source, split, scene, anchor, outgoing ID and donor ID; paired origins from unknown older history; eligible proposals from verified support; and scored from missing and measured zero. Of five mock windows, four are paired and one paired window has zero proposals. Cumulative eligibility increases from five to six actions, but common support stays at four and scored actions at three across two distinct scenes. Short-window unpaired results are recorded separately and include a measured zero. The scored mock action-weighted mean is 0.0100 m and the equal-scene mean 0.0175 m. This difference shows why a row count does not identify a scene-weighted estimand. Seven single-field negative controls rejected mixed source/split, duplicate window/action, known-invalid score, unverified score, falsely recording unknown early history as ineligible, and nonmonotone cumulative eligibility. No data access, production reader, or formal aggregation decision is implied. See evidence/continuation/dev_mock/.

Readback: replays reproduced the two history-mask score products, four scoring-target products and two mock products byte-for-byte; a separate join recomputed published delta signs and counts. See evidence/continuation/replay_all.py and REPLAY_LOG.txt for commands and results.


## Three separately constructed synthetic driving archetypes

Three generated scenes used distinct ego anchors/IDs (3000, 4000, 5000), longitudinal kinematics, focal actor motion and road geometry: following, lane cut-in, and crossing at a junction. Ego was outside the default interaction list in every scene. Within each scene, the same explicit B/D/R/O move rules were bound to the scenario-specific IDs (outgoing ego ID + 6; donor + 15), and all model inputs omitted valid future states. All 36 native arms were recovered and scored by the same world-coordinate scorer. Scoring rejected a wrong roster, wrong ego, and explicitly shifted supplied time labels. These sketches are deterministic constructions and not a random sample or traffic simulator.

| Scene | MTR R-D (mm) | DenseTNT R-D (mm) | NDPNet R-D (mm) |
|---|---:|---:|---:|
| Following | +70.289 | +177.372 | +33.134 |
| Cut-in | -129.874 | -27.520 | -24.661 |
| Junction | -121.756 | -6.828 | -129.218 |

Here R-D is replacement minus deletion, so positive means higher ADE. B-R and O-B remain separate: for example the MTR cut-in replacement was 129.874 mm below deletion but 40.486 mm above baseline. Largest absolute O-B was 7.150 mm (MTR following); the direct mechanism of that new order difference was not traced. The initial following DenseTNT checker failed on two binary actor raster elements near pixel boundaries. Its successful rerun used the pinned Cython normalizer for the occupancy reconstruction (native forecast code unchanged). The initial geometry rejection for a close junction replacement, the initial binary-pixel failure, and an offline scorer variable-name failure are preserved. See evidence/continuation/archetypes/scene_scores.csv, scene_contrasts.csv, case outputs and digest-bound logs.

## Native ingress: actor count, donor range and map density

Eleven deterministic capacity rows vary requested peer counts 8/14/32/64, donor positions 19/60/125/210 m along one ray, and road counts 3/12/36, holding other axis inputs fixed. The three axes share the 14-peer/19-m/3-road case, which reproduced the same results. Model capacities are not inferred from the largest case. All requested actor IDs were retained by all three models, including the 65-actor case with ego and 64 peers. MTR used 11 valid donor history points and NDPNet 10 valid donor transitions throughout. The outputs below measure native pathway membership, not forecast accuracy or a real truncation rate.

- MTR donor appeared in ego's compiled K=16 local-attention neighborhood at 8 and 14 peers but not 32/64, or at the tested 60/125/210 m, or when the map grew from 3 to 12/36 road polylines. In the map axis MTR's valid map-token counts were 18, 72 and 216. This is an observed competition outcome for the fixture, not an actor cap or a distance limit; indirect routes remain possible.
- DenseTNT retained the donor vector slot and all test actor IDs but recorded 11 donor raster channel writes at 19/60/125 m and zero at 210 m along the tested ray. This brackets a change for the tested trajectory/direction, not an isotropic cutoff. The map vector representation retained 3/12/36 source polylines. The capacity probe ran native preprocessing, not the DenseTNT decoder.
- NDPNet's actual donor-to-ego direct edges appeared for all six modes on every one of 10 monitored hooks at 19/60/125 m, and for no mode at 210 m. The configured decoder radius was 200 m. At fixed 19 m this direct edge persisted at all tested counts and map sizes. Other pathways were not excluded.

See evidence/continuation/archetypes/capacity/capacity_summary.csv, matching fixture and input/path hooks and DenseTNT readback. The first DenseTNT occupancy readback mismatch and checked Cython-normalized replay are retained.

## Forecast-shape and ranking diagnostics

The 36 archived native six-mode output sets from the three archetypes were rescored without new forwards. Stored metrics include 1/2/3 s native top-1 ADE, 3 s top-1 FDE, 3 s best-of-six ADE and FDE, and the within-model top-two native score difference. Native score differences are not compared across models. Best-of-six uses generated truth retrospectively and is not an operational choice.

For pairwise diagnostics, match the two six-mode sets by the minimum one-to-one total squared path separation over the first 30 ticks. The cost and runner-up gap are disclosed; matching is descriptive and does not establish latent-mode identity. Relative to the matched previous winner, subtracting and adding its new ADE decomposes the top-1 delta into a matched-path term and a new-selection term. The 18 comparisons include R-D and O-B. Five paired winners differ under this path-matching convention, all in R-D; three of nine R-D comparisons have opposite top-1 and oracle ADE delta signs. For MTR following, +70.289 mm top-1 R-D decomposes into -110.226 mm matched-path change and +180.515 mm selection term; the best-of-six ADE delta was -110.226 mm. A known permutation and duplicated-mode ambiguity serve as analytical scorer controls. See mode_metrics.csv and mode_contrasts.csv in evidence/continuation/archetypes/.

## Cross-scene receipt and missing-output rehearsal

The candidate ingress contract remains synthetic-only and records required authorization, data lineage and timing fields for any future development reader. The 36 mock receipts are bound to the generated scene, source, split, origin, ego, exact ordered actors and per-output digest and path. The complete join scores nine model-scene contrasts from three scenes. Removing one deliberately omitted receipt leaves eight scored contrasts across three scenes and yields null for the missing pair despite the forecast file still existing. The row- and scene-weighted diagnostic means diverge after the omission. Nine mutations reject undeclared fields (including target data), non-synthetic split, wrong anchor/ego/fixture hash, wrong roster/path/output hash and duplicate receipt. This is a readback rehearsal, not a production reader or a choice of estimand. A first offline equal-mean check used exact float equality; the numeric comparison was corrected with a 1e-12 m tolerance. See DEV_RECEIPT_CONTRACT.md, dev_pair_readback.json and DEV_RECEIPT_LOG.txt in evidence/continuation/archetypes/.


## Shared 384-history native comparison and archive readback

This is a new synthetic cohort, distinct from the archived 96 and controlled 48. It contains 384 unique histories, balanced across 24 style/motif/speed cells (16 histories per cell). Each model received six arms for every history: baseline, delete only, reorder only, relevant replacement, parallel replacement, and short-history replacement. The arms and both scoring branches share the same ego, anchor and clock. Native mode scores determine top-1 before scoring. Three-second ADE is the mean Euclidean distance at t+0.1 through t+3.0 s in world coordinates. The nominal and brake targets are scored separately against the same saved forecasts; they do not double the independent scene count or enter predictor inputs.

MTR used the publisher's baseline and native CUDA operators under WSL2 on the RTX 4050 Laptop GPU. Its 16 shards (24 histories and 144 native outputs each) completed at 23:30:21 UTC+08:00; elapsed wall time from launcher start was 960.5 seconds. All 2,304 native MTR outputs were returned to the cloud. The 27,250,878-byte return archive had SHA-256 b6e457f829fa6213e65ec4311ad5fe3e287cdf0017d41701fb0e23d9711751b2. Success exits, the ingress manifest, every archived member digest, ordered actors, ego IDs, native masks and exact shard coverage were checked. DenseTNT and NDPNet each completed 384/384 using their verified cloud CPU backends and original checkpoint weights. The independent scorers reproduced all 13,824 paired contrasts to within 1e-9 mm.

Mean paired 3-second top-1 ADE gain for the fixed relevant-replacement arm versus baseline (positive means lower ADE; 384 paired histories per model/branch):

| Predictor | Nominal gain (mm) | Brake gain (mm) |
|---|---:|---:|
| MTR, native GPU | -172.85 | +280.16 |
| DenseTNT | +32.60 | +425.35 |
| NDPNet | -175.45 | +309.74 |

The table does not estimate a forecast-time selection rule or a real-data effect. Supplementary alternate-outgoing, early-only, and stationary-context tests are not implied by six-arm completion.

### MTR CPU adapter: separate 24-history paired feasibility check

The initial cloud CPU adapter with Torch attention completed the first 24 shared histories and all 144 arms in 55.640 seconds. The saved GPU shard was the reference; there was no further GPU inference. Native top-1 array indices agreed in all arms. Four arms exceeded the pre-existing 10 mm top-1 spatial limit; maximum first-30 point discrepancy was 1.08224 m. Maximum absolute native score difference was 0.00583825 (limit 0.0001). Median absolute ADE difference was 0.087 mm nominal and 0.066 mm brake; maxima were 93.80 and 348.44 mm, in the short-history arm of one low-speed cut-in. The 0.12 m mixture-gap gate agreed on all 24 scenes and opened three on each backend. With the gate removed, one scene's mode-weighted candidate winner changed. The CPU diagnostic is excluded from the three-model results; native GPU/CPU equivalence was not established.

### Earlier archived 96: complete-motif holdout re-score

For each predictor and synthetic style, each test motif's direction was fitted on 36 same-style histories drawn only from the other three motifs. The rotated-fold replay and held-motif history-only fit used the same two replacement candidates, baseline fallback, always-open menu and 0.12 m RMS displacement cap. Mean baseline-minus-selected nominal ADE, in mm, for rotated / motif-held-out / motif-held-out-history-only: MTR +17.49 / +20.68 / +8.95; DenseTNT -0.52 / +1.61 / -3.60; NDPNet -1.31 / -6.88 / -3.92. Each entry contains 96 paired synthetic histories; fitting partition changed, not the cohort.

### Evidence retrieval and scale-up status

- Companion files, revision 5, in the ChatGPT conversation/Library: `Three_Model_Evidence_Record.md`, `Three_Model_Scene_Decisions.csv`, `Three_Model_Paired_Scores.csv`, and `Three_Model_Recompute.py`. These are supporting evidence, not parallel English handoffs. The tables contain 9,072 decision records and 16,704 paired-score rows across the archived and 384 cohorts; rows are not independent scene counts. The `scale384` cohort records backend, ego ID, native top-1 and arm joins. Earlier comparison fields were retained.
- Cloud replay: `OPENBLAS_NUM_THREADS=1 python3 -B Three_Model_Recompute.py OLD96 NEW48 PREVIOUS_ONE_FORWARD SCALE384`. The replay takes archived synthetic input/output and PASS receipts; it does not run model inference. The retained cloud evidence sets are `cloud_scale_384` (fixture manifest, GPU return, outputs, independent score tables), `cloud_scale_384/cpu24_probe` (separate adapter comparison), and `cloud_scale_20000` (independent scale-up). These are cloud-side evidence labels, not Windows paths; large raw data and model weights are not part of this handoff.
- The separate 20,000-history cloud queue was not changed by the handoff update. At the 23:41 UTC+08:00 snapshot on 2026-11-26, NDPNet had 1,080 validated output histories and DenseTNT had 240; both were in progress. MTR was not in the queue. These are historical output-validation counts, not final ADE or terminal results.


## Evidence not obtained
No released model is ranked. These are one-checkpoint synthetic diagnostics, not real-data coverage, effectiveness, a model-retention decision or history-window selection. The actual project selector or ranking was not bound to these runs. Same-scene source linkage, formal data eligibility, population frequency of order effects, real-data effect margins, robustness to real scenes or to future definitions beyond the synthetic branches tested here has not been established. Historical training configs for MTR and DenseTNT were not proven by strict loading. [C01][C02][C03]

```claims
C01 | sha | womd_mtr_densetnt_provenance/Three-model-synthetic-audit-r2.zip | 439288fdcdb9cbf2ead7098ae062b2644c5aa5ebc4b7b91cbca005d098b28860
C02 | sha | womd_mtr_densetnt_provenance/MTR-native-WSL-audit.zip | d002d135555aaf0fb559b6bc29af9f19894128017147897377446dd582d08958
C03 | sha | womd_mtr_densetnt_provenance/WOMD-predictor-audit.zip | 24c68492a50474a6058d416ae76de411591354a1befdc56930c2a167e73e969d
C04 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C05 | sha | cl637_reviewer_tools_v4/commit_gate.py | 0a15c9ddda3055962f1b7ccd6771c8f0f96061fa189d3b576ec188ebd8c2b0b6
```

