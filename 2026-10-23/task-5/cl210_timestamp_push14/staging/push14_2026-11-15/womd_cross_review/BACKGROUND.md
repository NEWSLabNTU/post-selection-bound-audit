# Background for reviewing the WOMD training-and-evaluation registration (v0.2)

This file gives the context a reviewer needs. The registration itself is `REGISTRATION_v0_2_for_review.md` (Chinese). It defines most analyses by reference to the probe's definitions; those are in this folder: `WOMD_PROBE_RULES_v1_0.md` (probe rules; §3 defines the quantities and the label comparison), `PROMPT_CL197_womd_probe_stage1.md` (§3 A–F: execution details), `PROMPT_CL197_SUPPLEMENT_02.md` (H is swap-only) and `PROMPT_CL197_SUPPLEMENT_03.md` (exclusion of windows whose native preprocessing fails). These four were all written before any WOMD prediction error was computed. Files named in the registration but not in this folder are internal and need not be read.

## The study in one paragraph

We audit **fixed-budget agent selection** for trajectory prediction. A frozen predictor (AutoBot via UniTraj) sees only the ego plus the K = 14 nearest other agents (the "context"). Agents beyond the nearest 14 are "outside candidates" (L of them per window). For each evaluation window we run every legal single edit on the input and record the ego's Top-1 ADE over +0.1–3.0 s (mm):
- deletion D(o): remove context agent o, keep the others' relative order, compact, pad the tail;
- swap R(o, i): delete o, then put outside candidate i in the last occupied slot (no re-sorting).
Gains are relative to the native input S0. Key per-window quantities: **H** = best swap gain, floored at 0 (no-action allowed); **Hdel** = best deletion gain; **W** = worst swap loss; random-swap and boundary-swap gains; full-table additivity of D(o, i) ≈ row(o) + col(i) (R², held-out-cell R²); option-count alignment (best deletion vs best swap with 1, 32 or all candidates).

## Primary study (nuPlan) — the only confirmatory part

- AutoBot trained from scratch on nuPlan, three seeds (20261006/7/8), 100 epochs, same config each. Training samples: 705,832 (69,149 anchored windows, ~10.2 target agents per window; anchors on a 2 s grid from long logs; targets = agents passing UniTraj's frozen `trajectory_filter`). Evaluation: ego only, 2,915 dev windows, vehicle-day equal weighting; confirmation set sealed.
- Dev results, seeds 2/3 (seed 1 still training): S0 Top-1 ADE 325.0 / 316.1 mm; H 64.0 / 70.3 mm; additivity R² median 0.990 / 0.988.
- A policy stage (learned selectors) is registered and frozen for nuPlan only.

## Why WOMD, and what has already happened

- Goal of WOMD: a **cross-dataset replication** of the oracle-level quantities and of a comparison with the CausalAgents labels (human-annotated "causal" agents relative to the SDC; any time in 20 s; union of several annotators; no explicit negatives). No policy stage, no sealed confirmation set, no leaderboard comparison. Separately, a Wayformer replication on nuPlan addresses cross-model generality; it is not part of this registration.
- A **zero-shot probe** was registered and run first, with the nuPlan-trained seeds 2/3 on 20 WOMD v1.1 validation shards (5,949 windows), to decide whether to invest in WOMD training. Its rules (decision 1: stop if both seeds pass a constant-velocity sanity gate and the 95% upper bound of H/E < 1%; decision 2: status of the label comparison) were timestamped in a private Git repository before any WOMD prediction error was computed. Outcome: decision 1 "do not stop" (H/E 13.8% / 15.4%), decision 2 "exploratory" (all four label signal grades "cannot judge"). Probe numbers appear in the registration only where they motivate a choice (§2.1, §4.8) and are **not** to enter the paper's main conclusions.
- The training fraction (10% of the 1,000 training shards, chosen by a fixed hash rule) was written down by the user **before** the probe's model results were seen. Seed count (three) was decided after the probe for design reasons (match the nuPlan design; enable cross-seed analyses). The choice to make the absolute-effect statistic a co-primary label measure (registration §4.8) was made **after** seeing the probe; the 20 evaluation shards are disjoint from the 20 probe shards.
- A single-shard pilot (no training) measured 472 scenes, 4 skipped by native preprocessing exceptions, 1,801 training samples (3.8 per scene); extrapolated ~180,100 samples for 100 shards, about 25.5% of nuPlan's training samples.

## Constraints that are not up for review

Waymo non-commercial licence (data stay on the user's PC and one lab server; only aggregates leave); shared lab GPUs (RTX 5090, 32 GB; other users' jobs co-run); one model family (AutoBot) for this line; the exchange period ends late December but work may continue remotely.
