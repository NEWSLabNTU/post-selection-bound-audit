# When Frozen Trajectory Priors Lose Their Advantage Under Reduced Observation

**Detailed Idea Spark technical card · SkillFormer · 24 October 2026**

**Status:** untested research proposal after one bounded author revision. Both independent audits requested revision. The revised mechanism and strengthened falsification have not received independent post-revision review. This is a prompt-only application of pinned ResearchStudio Idea Spark text, not an official runner, merger, validator or scientific pass. No model/data experiment or repository execution was performed.

## Abstract

A trajectory representation can reconstruct recorded futures without being a useful restriction on every scene-conditioned point prediction. Recent frozen-codec driving systems already provide output-space supervision and raw-waypoint representation comparisons; these are not missing inventions. This proposal tests a narrower empirical claim in SkillFormer: the held-out average displacement error (ADE) advantage of a frozen trajectory decoder changes sign when permitted observations are reduced, although the same recorded futures and codec retain identical reconstruction outputs. A future-blind nested-cell assay removes the learned scene regressor and compares independently calibrated constant actions: raw means, attained decoder projections, means of decoded futures, and a latent-mean sham. One explicit audit-authorized addition fits unrestricted and decoder-restricted actions to the same calibration ADE objective, because squared-centroid projection alone cannot identify exclusion of ADE-appropriate actions. Native-input retraining and paired projection of raw predictions must corroborate the effect. The claim is rejected if reversal or selective recovery is absent, stronger optimization or output-only tuning removes it, or it exists only after artificial coarsening. If supported, the result would establish a bounded empirical regime for model selection, not a new decoder, a new decision-theory identity, a certified representation floor, or safe driving behavior. [LaPla](https://arxiv.org/html/2609.04070v1), [WALT](https://arxiv.org/html/2609.30436v1)

## Motivation and contribution

The bottleneck is the usefulness of a fixed output representation under changing observation availability. SkillFormer is the anchor instance, not an already demonstrated failure. Its pinned implementation maps scene `agents/matrix` to one eight-dimensional code and decodes one 30-point, two-dimensional ego trajectory. The current training objective already includes latent MSE and decoded SmoothL1, and the codec already has Jacobian regularization. [Prediction and loss](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/wayformer.py#L36-L92), [codec regularization](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/train_VAE.py#L373-L432)

**Core claim, untested:** a finite-trained frozen-output model can move from lower to higher ADE than a matched raw-waypoint model when observations are reduced; controlled action comparisons and native corroboration can test whether conditional compromise-action restriction is a credible explanation.

The prospective contributions are one empirical boundary, its controlled diagnostic evidence, and a limited mechanistic interpretation. Partitioning, sample splitting, inverse fitting and averaging are standard instruments. Implementing the assay alone is not sufficient research novelty. The broader error-attribution problem—separating every representation, target, inference and uncertainty contribution—is explicitly deferred.

This is timely because inspected 2026 driving work makes frozen trajectory interfaces and representation comparisons concrete, not because a newly available theorem guarantees success. A useful result would inform whether to retain a codec in a particular observation regime. It would not subsume those larger systems or show that a restricted Bayes action class outperforms an unrestricted one. [LaPla](https://arxiv.org/html/2609.04070v1), [WALT](https://arxiv.org/html/2609.30436v1), [Auto-JEPA](https://arxiv.org/html/2607.29031v1)

## Fixed objects and estimands

Let `X` contain permitted past/current scene tensors, `Y∈ℝ^(H×2)` the recorded future in metres, `H=30`, `μ` the frozen posterior-mean encoder, and `D:ℝ⁸→ℝ^(H×2)` the frozen decoder. The repository's default horizon is three seconds. A prediction remains one trajectory; no best-of-K task switch is allowed. [Codec](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/utils.py#L443-L574), [future labels](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/wf_dataset.py#L215-L263)

Use three nested observation conditions `q`: full mapping; no non-ego agents, retaining ego plus map; ego history/current anchor only, removing map/traffic-light and non-ego channels. Apply the same condition during training and testing. Freeze one common eligible record population across conditions.

The principal native estimand is record-weighted held-out ADE difference between output-only frozen-D and raw models, conditional on the specified training procedure. The joint-loss contrast is replication. Cell risks are conditional on the design split, calibration split and fitted partition, not estimates of all possible futures given the full physical state.

### Source-linked equations

**S3–S5, metric and calibration actions:**

$$
\operatorname{ADE}(v,Y)=\frac{1}{H}\sum_{t=1}^{H}\lVert v_t-Y_t\rVert_2,\qquad
 a_c=\frac{1}{n_c}\sum_{j\in A_c}Y_j,\qquad
 b_c=\frac{1}{n_c}\sum_{j\in A_c}D(\mu(Y_j)).
$$

**S4, original squared-target fit and load-bearing diagnostic:**

$$
 p_c=D(\hat z_c),\qquad
 \hat z_c\;\text{is an attained fit of}\;\min_z\frac{\lVert D(z)-a_c\rVert_F^2}{H},\qquad
 G_c=\frac{\lVert p_c-a_c\rVert_F^2}{H}.
$$

**S3–S5, dispersion, reconstruction and sham:**

$$
 V_c=\frac{1}{n_c H}\sum_{j\in A_c}\lVert Y_j-a_c\rVert_F^2,\qquad
 R_c=\frac{1}{n_c H}\sum_{j\in A_c}\lVert D(\mu(Y_j))-Y_j\rVert_F^2,\qquad
 s_c=D\!\left(\frac{1}{n_c}\sum_{j\in A_c}\mu(Y_j)\right).
$$

**S3–S5, explicitly added ADE-objective-matched controls:**

$$
 L_c^{\mathrm{ADE}}(v)=\frac{1}{n_c}\sum_{j\in A_c}\operatorname{ADE}(v,Y_j),\qquad
 u_c\in\arg\min_{v\in\mathbb R^{H\times2}}L_c^{\mathrm{ADE}}(v),\qquad
 v_c=D(\hat z_c^{\mathrm{ADE}}),\quad
 \hat z_c^{\mathrm{ADE}}\;\text{is an attained fit of}\;\min_z L_c^{\mathrm{ADE}}(D(z)).
$$

The unrestricted minimizers are timewise geometric medians, not means. Numerical fitting still needs verification; unresolved fits are marked indeterminate. The restricted fit has no global-optimality guarantee.

**S6–S9, principal native contrast:**

$$
 \Delta_q=\mathbb E_{P_{\mathrm{common}}}\!\left[\operatorname{ADE}(f_q^{D}(X),Y)-\operatorname{ADE}(f_q^{\mathrm{raw}}(X),Y)\right].
$$

The directional prediction is negative `Δ_q` with full observation and positive `Δ_q` under reduced observation. It is not a consequence of the equations.

## Method flow and proposed implementation

All modules below are future code, not features already implemented by this work. Step IDs and order preserve the source candidate.

### Background

**S1 — Bind data roles and provenance.** Proposed `analysis/interface_protocol.py::make_log_splits` consumes authorized log metadata and configuration/checkpoint hashes, and emits four log-disjoint manifests plus a common eligibility/nonoverlapping-window policy. Use design `D0` for codec fitting, native training and normalization; solver-calibration `V0` for codec selection, native validation/tuning and solver tuning; `A` for action fitting and calibration start statistics; `B` only for final scoring. Partition fitting reads only `D0` inputs. Reuse within `D0` and within `V0` is explicit, not an independence claim. Reject supplied checkpoints whose fitting, selection or normalization provenance cannot establish exclusion of `A/B`. Cross-fitting swaps `A/B` per fold and refits all fold-dependent statistics, keeping `D0/V0` separate. This replaces blind reliance on the default codec extraction that combines train and validation. [Existing extraction](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/train_VAE.py#L125-L174)

**S2 — Construct observation conditions and nested cells.** Proposed `analysis/interface_observations.py::erase_channels` and `::fit_nested_cells` consume permitted tensors and validity masks around the existing `data_processor(...).build_mapping()` adapter. Remove identifiers, canonicalize neighbors, pad with masks and standardize with design-only statistics. Cluster ego features, refine by map features, then by neighbor features; reveal the corresponding nested cell ID under each `q`. Select `K_E/K_M/K_N` and minimum calibration occupancy from pre-test occupancy and input-centroid stability, never outcome advantage. Outputs are masked inputs and future-blind cell IDs. Acceptance requires value and attention masking, unchanged ego information and coordinate anchor, no label access, and verified empty-token behavior. [Adapter](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/analysis/test_adapter.py#L88-L100), [attention path](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/utils.py#L609-L702)

### Conditional-action diagnostic

**S3 — Fit calibration actions.** Proposed `analysis/conditional_interface.py::fit_cell_actions` consumes `A`, cell IDs and the frozen codec; outputs `a_c`, `b_c`, `s_c`, the added `u_c`, counts, `V_c/R_c`, mean reconstruction bias and coordinate/time-keyed caches. No test future enters fitted outputs. Each action is one `[30,2]` array. Acceptance checks distinguish means from ADE medians and retain the declared common-support rule.

**S4 — Fit attained decoder outputs.** Proposed `analysis/decoder_projection.py::project_trajectory` consumes a cell mean or native raw path and emits an attained decoded path, latent, full restart traces and indeterminate flag. Freeze decoder parameters while allowing gradients through `z`; use first-order and quasi-Newton optimizer families, calibration-fixed step-size/iteration/tolerance settings and a predeclared search-stability ladder. No latent support box is imposed.

For cells, keep all `n_c` calibration posterior means, their mean, `μ(a_c)`, and `R` seeded Gaussian starts. **`R` counts Gaussian starts, so total cell starts are `n_c+R+2` before deduplication.** The added restricted ADE fit uses the same pool and checks. For native target `r_i`, use only `μ(r_i)`, the global calibration posterior-mean average, and the same fixed Gaussian bank: `R+2` starts before deduplication. Neither `Y_i` nor `μ(Y_i)` of the scored record is admissible. Store actual counts and count both solver families, trials and ladder levels. Stronger-search sensitivity blocks representational attribution.

### Validation apparatus

**S5 — Score fixed cell actions on independent outcomes.** Proposed `analysis/interface_protocol.py::evaluate_cell_arms` consumes frozen actions and `B`, and reports ADE, FDE and squared displacement. Report `a_c→p_c`, `a_c→b_c`, `p_c→b_c` separately, plus the added `v_c` versus `u_c` ADE comparison. Stratify `G` by calibration quantiles, compare within `V/R` strata, and retain continuous relationships, occupancy and exclusions. Tied `G`, insufficient common support or pervasive indeterminacy makes the selective test uninformative; test outcomes cannot repair thresholds.

**S6 — Fit matched native head arms.** Proposed head/loss switches in `Wayformer/wayformer.py` and `configs/interface_diagnostic.yaml` use the existing `train_wf.py` entrypoint in a future authorized experiment. Train on `D0` with paired fixed seeds, same scene trunk and data/search budgets. Raw and output-only-D arms use exactly the same coordinatewise mean SmoothL1 settings and reduction; select both by record-weighted `V0` ADE. Keep the original latent-plus-trajectory joint loss as separate replication, including the existing unnormalized default. Record loss weights, normalization choices, head widths, schedules, arm-specific tuning grids, parameters and FLOPs rather than claim identical capacity. The current entrypoint's time-derived seeds and `val_loss` selection need explicit adaptation. [Training entrypoint](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/train_wf.py#L25-L45), [checkpoint selection](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/train_wf.py#L109-L123)

**S7 — Project native raw predictions without retraining.** Feed each frozen raw output into S4 with its admissible target-only/calibration-statistic starts; score the actual raw and projected trajectories on the same record under each `q`. Outputs must be frozen before observing the scored future. This paired intervention holds the scene predictor fixed but measures an attained projection-operation effect, not a globally optimal restriction penalty.

**S8 — Export risk, uncertainty and exclusions.** Proposed `analysis/report_interface_boundary.py` extends existing metric/export paths to emit `q×arm` ADE, conditioned contrasts, log-cluster uncertainty, excluded mass and solver-indeterminate mass. Preserve record-weighted risk while resampling whole logs; do not silently switch to equally weighted log means. Recompute the invariant reconstruction reference on common records as a sanity check. [Metrics](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/wayformer.py#L187-L197), [existing exports](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/visualize_rolling_scene_video.py#L1198-L1245)

**S9 — Apply the committed falsification.** Across held-out logs, paired seeds and codec replications, keep all tuning fixed and require cell/native agreement. Retain negative and indeterminate results. Do not add a replacement model or broaden to safety if the claim fails.

## Interpretation safeguards and explicit revision

`p_c→b_c` changes both the construction of the action and the mean reconstruction bias. The latter is `b_c−a_c`; conditioning on scalar `R_c` does not control its direction. `b_c` belongs to the convex hull of reconstructed calibration trajectories but need not lie outside the decoder range. For calibration squared loss the risk difference is `G_c−‖b_c−a_c‖²_F/H`; independent test loss introduces a sampling cross term, and ADE has no equivalent mean identity.

Accordingly, the original contrast is descriptive, not an isolated causal estimate of decoder membership. The **sole control addition authorized by N2** is unrestricted/restricted calibration ADE fitting on the same cells, samples, solver checks and test outcomes. It strengthens the interpretation without replacing the original mean-projection assay, `G/V/R` comparisons, sham or native arms. Positive evidence still would not establish global optimality or reachability. Standard MSE identities cannot be promoted to ADE guarantees. [Freirich et al.](https://proceedings.neurips.cc/paper/2021/file/d77e68596c15c53c2a33ad143739902d-Paper.pdf)

## Minimal falsification and kill conditions

Keep the three-second, single-output task, one fixed codec per replication and the same held-out outcome population. The required pattern is:

- Full-input `Δ_q<0`, reduced-input `Δ_q>0`, in the output-only-versus-raw comparison; joint-loss results are corroborative only.
- Larger held-out `ADE(p_c,Y)−ADE(b_c,Y)` in high-`G` cells beyond `V/R`, without the latent-mean sham reproducing the selective recovery.
- Matching observation-dependent harm in native raw-output projection and native output-only-versus-raw evaluation.
- An exclusion interpretation that does not rest solely on squared-centroid action selection, after the explicitly added ADE-matched controls.

Kill the central positive contribution if reversal is absent, reasonable output-only tuning removes it, `G` gives no selective recovery beyond `V/R`, stronger inverse fitting removes it, it depends only on unconverged fitting or one tuned configuration, or it appears only in artificial cells. A sham that reproduces the claimed specificity defeats that interpretation. Withhold the ADE-action-exclusion explanation if only the squared-objective action supports it. No numerical success bar or endless tuning rescue is introduced. Missing data/provenance or inadequate precision gives an ineligible or indeterminate result, not evidence for success.

## Public prior-work differentiation

The nearest driving comparator is WALT, which already compares latent representations with raw waypoints. LaPla already occupies frozen decoding with output-only supervision. Auto-JEPA uses retrieval/scoring rather than this continuous decoder, while CUAE models distributions rather than one scored action. The proposed difference is the controlled, same-outcome observation intervention plus conditional and native evidence—not merely a different head or a new use of latent trajectories. [WALT](https://arxiv.org/html/2609.30436v1), [LaPla](https://arxiv.org/html/2609.04070v1), [Auto-JEPA](https://arxiv.org/html/2607.29031v1), [CUAE](https://arxiv.org/html/2310.19944v2)

Older cross-community ancestors are essential. Blau and Michaeli already connect conditional averaging, output validity and observation degradation under a distributional perception constraint; membership in a particular decoder range is a different constraint, not proof of novelty. Freirich et al. supply MSE displacement geometry and output interpolation under Wasserstein constraints. Asim et al. study generator-range representation error and latent inversion for individual signals, whereas this proposal retains the codec and investigates conditional actions. Decoder-induced geometry is also established. [Perception–Distortion](https://arxiv.org/pdf/1711.06077v4), [Wasserstein theory](https://proceedings.neurips.cc/paper/2021/file/d77e68596c15c53c2a33ad143739902d-Paper.pdf), [generator representation error](https://proceedings.mlr.press/v119/asim20a/asim20a.pdf), [Latent Space Oddity](https://arxiv.org/pdf/1710.11379v3)

These are bounded method-level comparisons, not claims that prior authors failed, that their tasks are interchangeable, or that the proposed phenomenon is globally novel.

## Resources and feasibility

**Data, compatible weights, hardware, user budget and deadline remain unknown.** Authorized NuPlan access and verifiable checkpoint/split/normalization provenance are prerequisites. No additional private dataset, human-labeling campaign or external model service is assumed.

The immutable original planning placeholders were 0.25–2 GPU-days for a cell/projection pilot and 12–40 GPU-days for a small full campaign, measured against an 80GB-class device. They were never benchmarked or adopted as the user's ceiling. **The current revised method has no measured estimate; added ADE controls are not certified to fit those ranges.** No feasibility pass is justified.

Before authorized execution, record sample/log counts, cell occupancy, seed count `S`, codec count `C`, tuning count `J`, actual restart counts and measured throughput. Training cost is the sum of run-hours over condition, head, seed, codec and trial. Inverse cost includes both optimizer families, step-size trials, stability levels and all cell/native targets. ADE-restricted fitting evaluates the full calibration-cell loss at each iteration, adding sample-dependent work beyond centroid fitting; unrestricted median solves, caching, preprocessing and storage also count. External model/API usage is zero for this design, not a claim that the campaign has zero monetary cost.

If the eventual budget supports only a pilot, label the missing native/seed/solver evidence explicitly rather than declare the complete claim tested. Engineering and falsification are specified on paper but not runtime-verified; mathematical identities are standard, while the empirical explanation remains unresolved.

## Open questions and review limits

- Will natural retained cells display the proposed reversal and selective effect, rather than only artificially coarse groups?
- Can adequate log-level occupancy and precision be obtained without selecting away rare maneuvers or difficult solver cases?
- Are masks, coordinates, timestamps and gradients correct under actual dependencies, and are existing weights eligible under the role ledger?
- Are inverse and ADE-action fits sufficiently stable to be informative? No global decoder-range certificate is supplied.
- Do finite-sample and reconstruction-bias effects survive the declared controls and cross-fitting?
- Is there enough authorized compute for all required corroboration? This cannot be answered from placeholder GPU-day ranges.

One logged future per original scene does not identify irreducible uncertainty or intent. Means/medians need not be physically valid or safe. The search was selective, not exhaustive; some conceptual ancestors were abstract-only, and restricted-decision aliases remain incompletely covered. No paper reproduction, scientific result or venue prediction is claimed.

The revision record maps T1–T5 and N1/N2 to explicit changes. The original falsification paragraph is retained verbatim in `final_candidate.json` and only strengthened by the authorized control obligation; `compute_budget` is unchanged. A post-revision independent mechanism/falsification re-audit and official pipeline validation have **not** occurred. The proposal is archived at this honest stopping point without another survey or experiment cycle. Framework source: [ResearchStudio at the pinned commit](https://github.com/microsoft/ResearchStudio/tree/063f10088af49909e1a4a7ea8d29efe19633f34e).
