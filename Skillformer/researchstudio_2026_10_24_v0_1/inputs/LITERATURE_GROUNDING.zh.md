# SkillFormer literature grounding — independent Idea Spark pass

**As of 2026-10-24 UTC.** This is a manual application of the ResearchStudio Idea Spark prompt framework, not an upstream script run. Only the three authorized project files were read: `README.md`, `Wayformer/wayformer.py`, and `train_VAE.py`. The two framework references were subsequently read under explicit parent instruction. No experiments, model execution, dependency installation, checkpoints, private trajectories, other projects, reviews, or mainlines were accessed.

## 1. Research anchor and source-of-truth caveats

The anchor is scene-conditioned regression into a frozen trajectory VAE: one code for a 30-point 2-D ego trajectory, with default latent dimension eight. It is sufficiently specific to **proceed**, not an OOD/broad-topic case. There are more than five genuinely relevant primary papers with full-text methods inspected.

The implementation changes what is already present:

- `Wayformer.forward` explicitly combines normalized latent MSE with decoded-trajectory Smooth L1 (default weight 2.0). The README's strict latent-only description is inconsistent with that call site. This three-file reading does not independently establish the implementation inside the imported decoder.
- `train_VAE.py::compute_jacobian_loss` already regularizes sampled decoder-Jacobian columns for orthogonality, balanced sensitivity, and non-dead free dimensions. “Add Jacobian regularization” is therefore not a new project mechanism.
- The codec is a whole-trajectory MLP, not an explicitly timewise latent process. Freezing it does not turn its coordinates into causally identifiable skills.
- VAE extraction defaults to both `train` and `val`. This is a split-integrity risk to resolve before interpreting reported validation results, not proof that any particular historical checkpoint leaked.
- README coordinate interpretations, dimension semantics, lack-of-collapse claims, performance numbers, and safety language are **unverified project claims**, not evidence used to identify a scientific bottleneck.

## 2. Four main retrieval slots and expansion provenance

The canonical slots were executed after reading `intent-recognition.md`; exploratory searches preceded them. Exact executed queries, role, concrete-object test, vocabulary ownership, and source associations are in [sources.json](sources.json).

| Slot | Executed query | Concrete object | Vocabulary-ownership assessment |
|---|---|---|---|
| Broad domain (Q07) | autonomous driving trajectory prediction | trajectory | Full phrase belongs to the target community. |
| Method signature (Q08) | frozen trajectory autoencoder continuous latent regression | trajectory autoencoder | Frozen/latent are general-ML terms; concrete motion object narrows but does not erase mixed ownership. |
| Most-similar problem (Q09) | vehicle trajectory latent distance reconstruction error | vehicle trajectory | Anchored to motion; distance/reconstruction remain generic. |
| Escape mechanism (Q10) | driving trajectory kinematic decoder latent alignment | kinematic trajectory decoder | Kinematic trajectory decoder is native robotics/AD vocabulary; latent alignment is broader. Treat as a mixed-ownership probe, not an exclusive field phrase. |

**Why expand:** explicitly search 2025–2026 competitors; resolve named papers into original sources; and test geometry/temporal-skill aliases owned by neighboring communities. These are focused recall/citation follow-ups, not additional main slots competing within an official capped search pipeline. In particular, “pullback metric” is mathematical/generative-model vocabulary: appending driving terms does not make it domain-owned. This limitation was acknowledged rather than hidden. One weak abbreviated venue query (Q19, “Shake”) is marked weak in the log.

## 3. Literature table: method evidence, not abstract-only similarity

**Coverage:** ten papers with methods inspected in original full text: eight directly about driving prediction/planning, plus two explicitly adjacent theoretical/robot-skill ancestors. This is selective coverage, not an exhaustive novelty audit. The frozen-decoder and representation overlaps are especially strong in 2026.

| ID / precise citation | Inspected method evidence (paraphrased) | Relation and remaining distinction |
|---|---|---|
| **P01 — Yao et al., LaPla**, *Continuous Actions from Discrete Minds: Latent-Aligned Planning for End-to-End Autonomous Driving*, arXiv:2609.04070v1, **2026-09-03**. [Full text](https://arxiv.org/html/2609.04070v1) | §III-A, III-B1–4, Eqs. 1–12: residual VQ-VAE pretraining; frozen codec; continuous per-step latent queries; learned multimodal perturbations; decoded best-of-N Smooth L1, with no auxiliary latent supervision. | **Closest architecture-level collision.** Fixed decoding and continuous latent driving are not new. Different codec, input scale, temporal organization, and multimodality. |
| **P02 — Zheng et al., GenAD**, *GenAD: Generative End-to-End Autonomous Driving*, **ECCV 2024**; arXiv first 2024-02-18, v3 2024-04-07. [Proceedings PDF](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/08174.pdf) | §3.2–3.4, Eqs. 7–11: future trajectories define Gaussian latent targets; a GRU evolves latent states; an MLP decodes waypoints; scene/future distributions are KL-matched. | Direct prior for latent temporal evolution. Jointly learned generator, not the fixed whole-trajectory MLP used here. |
| **P03 — Janjoš et al., CUAE**, *Conditional Unscented Autoencoders for Trajectory Prediction*, arXiv:2310.19944v2, **2024-02-27**; first 2023-10-30. [Full text](https://arxiv.org/html/2310.19944v2) | §III-A–C, Eqs. 1–12: sigma points propagate through nonlinear decoders; Gaussian mixtures structure modes; conditional ex-post estimation models posterior/prior relationships. | Strong counterexample to treating one latent mean as a complete future distribution. Not frozen deterministic skill regression. |
| **P04 — Arvanitidis, Hansen & Hauberg**, *Latent Space Oddity: on the Curvature of Deep Generative Models*, **ICLR 2018**; inspected arXiv:1710.11379v3, 2021-12-13. [Full text](https://arxiv.org/pdf/1710.11379) | §2–4.1: decoder Jacobians induce local latent metrics; stochastic generators add mean/variance contributions. | Mathematical ancestor for decoder-aware distance; **not driving validation**. Metric novelty cannot be claimed merely by using a Jacobian Gram matrix. |
| **P05 — Yang et al., Auto-JEPA**, *A Latent World Model of Continuous Intent for End-to-End Autonomous Driving*, arXiv:2607.29031v1, **2026-07-31**. [Full text](https://arxiv.org/html/2607.29031v1) | Method, Eqs. 1–21: trajectory encoder is pretrained and frozen; eight time-indexed tokens are supervised by feature/cosine/contrastive objectives; retrieval, a scorer, and a feasibility gate instantiate/select trajectories. | Close direct future-latent supervision. Retrieval replaces learned decoding; latent compatibility is distinguished from scene-level safety. |
| **P06 — Jia et al., WALT**, *Learning World-Model-Aligned Latent Trajectories for Autonomous Driving*, arXiv:2609.30436v1, **2026-09-24**. [Full text](https://arxiv.org/html/2609.30436v1) | §III-A–E: semantic/reconstruction branches, frozen-world-model alignment, frozen tokenizer and latent flow matching. JEPA-Traj explicitly predicts later overlapping-subtrajectory tokens given a time offset. | **Strong collision for semantic/geometric factorization and temporal predictive auxiliaries.** Its trajectory-only variants yield only marginal gains in its own setting; not proof against this project. |
| **P07 — Li et al., HsO-VP**, *Boosting Offline Reinforcement Learning for Autonomous Driving with Hierarchical Latent Skills*, **ICRA 2024**, DOI 10.1109/ICRA57147.2024.10611197; inspected arXiv v2, 2023-11-17. [Full text](https://arxiv.org/pdf/2309.13614) | §IV-A–D: filtered skill data; categorical options plus continuous variation; relabeled high-level offline RL; state-conditioned recurrent low-level control. The default skill spans ten steps. | Driving-specific temporal skills already exist. Control actions, RL, optional decoder fine-tuning, and explicit option structure differ. |
| **P08 — Song et al., MomAD**, *Don't Shake the Wheel: Momentum-Aware Planning in End-to-End Autonomous Driving*, **CVPR 2025**, pp. 22432–22441; inspected arXiv v3, 2025-05-08. [Full text](https://arxiv.org/html/2503.03125v3) | §3.1–3.3: transform consecutive plans to a common frame; Hausdorff candidate matching; historical-query interaction; perturbation-based denoising. §4.1 defines trajectory-prediction consistency. | Replanning consistency and history-query reuse are prior art. Not a VAE model; useful temporal baseline and evaluation neighbor. |
| **P09 — Nasiriany et al., SAILOR**, *Learning and Retrieval from Prior Data for Skill-based Imitation Learning*, **CoRL 2022 / PMLR 205 (2023), 2181–2204**; inspected arXiv:2210.11435v1, 2022-10-20. [Full text](https://arxiv.org/html/2210.11435v1) | §4.1–4.2: VAE skill encoder/decoder; auxiliary temporal-distance regression between subtrajectory means; policy supervision on skill means; retrieval from prior demonstrations; skill-model fine-tuning. | Cross-domain manipulation ancestor. “Make skills predictable, not just reconstructive” and a temporal auxiliary objective are established ideas. |
| **P10 — Xu, Hayet & Karamouzas, ContextVAE**, *Context-Aware Timewise VAEs for Real-Time Vehicle Trajectory Prediction*, **RA-L 8(9), 2023, 5440–5447**, DOI 10.1109/LRA.2023.3295990; arXiv v3, 2023-07-11. [Full text](https://arxiv.org/pdf/2302.10873) | §III-A–B and context-encoder portion of III-C: timewise latent sampling, backward posterior and forward prior/decoder recurrences, displacement generation, combined map/social attention. | Direct temporal-latent vehicle-prediction precedent. More timewise latents are not automatically better than this project's compact code. |

**Named baseline:** [Wayformer](https://arxiv.org/abs/2207.05844) (Nayakanti et al., first 2022-07-12; ICRA 2023 per an [author publication page](https://www.alrfou.com/publication/wayformer/)) was resolved, but only abstract/metadata were inspected because the PDF exceeded browser limits. It is **not** counted among the ten method reads.

## 4. Bottleneck candidates that survive this reading — hypotheses, not findings

### B1. Attribution of decoded error under a fixed imperfect codec

For this project's deterministic decoder, define `r = D(mu(y)) - y` and `delta = z_pred - mu(y)`. Locally, the prediction residual is `r + J delta + higher-order terms`. Thus representation reconstruction error, decoder sensitivity, and regression error are separable diagnostic objects. A quadratic latent metric alone omits the residual cross term. Also, the existing decoded Smooth L1 already propagates decoder sensitivity.

**Candidate question:** after controlling for codec reconstruction quality and the existing trajectory loss, is residual trajectory error predominantly explained by identifiable decoder-sensitive directions, or by uncertainty/representation insufficiency? Geometry is an explanatory test here, not an automatic new loss. P04 supplies the geometric ancestor; P01 makes a frozen-decoder-only comparison indispensable.

**Minimum falsifier:** full-metric diagnostics fail to explain residual error beyond normalized latent error and reconstruction error, or any improvement disappears against trajectory-only supervision and tuned existing joint loss. Compare diagonal scaling, full local metric, and parameterization controls; do not call a local first-order approximation a global ADE guarantee. ReLU/LayerNorm and finite displacements require local numerical validation.

### B2. A full-horizon code may conflate maneuver shape and timing

A single whole-trajectory code could allocate capacity to phase/onset differences rather than reusable behavior. That is a possibility, not established by the MLP architecture alone. P02/P10 cover within-trajectory time structure; P08 covers across-replan consistency. P06/P09 preclude claiming novelty for generic temporal prediction auxiliaries.

**Candidate question:** can the model represent the same maneuver under changed onset, speed profile, or horizon without confusing behavior identity with phase?

**Minimum falsifier:** train-only codec reconstruction and latent probes show no timing-specific deficit; or temporal improvements vanish against matched-capacity recurrent/timewise decoders, simple output-history baselines, and corrected common-frame overlap evaluation. Measure onset error and overlap consistency separately from ADE/FDE. A smooth but delayed reaction is not a success.

### B3. Reconstructive sufficiency need not imply predictability from scene context

The future encoder sees information unavailable to the scene regressor. A compact code can preserve that future well yet remain ambiguous from present observations. P03 supplies distributional alternatives; P05/P06 connect action representations to downstream inference, and P09 provides the older skill-predictability ancestor.

**Candidate question:** which portions of the code are inferable from the permitted scene context, and does treating an ambiguous target as one conditional mean produce off-support trajectories?

**Minimum falsifier:** matched-budget multimodal/conditional targets do not improve the relevant failure strata, or observed errors are already dominated by the codec floor. Keep one-output reporting distinct from best-of-K oracle metrics. A few-mode baseline is a control for uncertainty, not permission to silently change the task.

## 5. Nearest-neighbor obligations and prohibited overclaims

1. **Frozen continuous latent regression/decoding:** compare and differentiate from P01, not merely from raw-waypoint regression.
2. **Temporal latent model or consistency:** differentiate from P02, P06, P08, P09, P10 at the mechanism level.
3. **Representation geometry:** acknowledge P04 and existing repository Jacobian regularization. Adding `JᵀJ` is not itself a defensible novelty claim.
4. **Predictability-aware/semantic representation:** distinguish P05/P06/P09 and avoid treating empirical coordinate labels as causal skills.
5. **Protocol gate before science:** split VAE pretraining, latent statistics, model selection, and evaluation at scene/log level; restore a reliable baseline; report open-loop fidelity separately from simulation/closed-loop safety.

The strongest present deliverable is a **falsifiable diagnosis and discriminating baseline set**, not a claim that any proposed extension is novel or will improve driving.

## 6. Coverage limits and stopping condition

This pass is complete for the requested grounding: ten original-method reads, recent 2025–2026 checks, exact search provenance, and explicit closest competitors. No broad systematic-review claim is made. Important papers may remain undiscovered, particularly terminology-shifted work; no-hit searches are **not novelty evidence**. Recent arXiv papers are labeled preprints and have not been independently reproduced. Full appendices were not exhaustively reviewed. Primary sources support mechanism claims only; performance is not compared across incompatible datasets, horizons, inputs, or evaluators.

The manifest records access failures and supplementary abstract-only discoveries. A December-2026 journal issue result was not promoted because its online-first date was unverified relative to the October-24 cutoff. The next justified step is **candidate-specific collision checking after a concrete mechanism is selected**, not indiscriminate additional searching.

