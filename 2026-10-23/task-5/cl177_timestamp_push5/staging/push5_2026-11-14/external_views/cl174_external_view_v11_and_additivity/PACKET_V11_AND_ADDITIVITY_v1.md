# Packet: (A) a loader change awaiting freeze, (B) within-window additivity on two seeds and one open question

Two independent parts. The authors' own reading and preferences are withheld except where a section says otherwise. Section 8 says what kind of answer is wanted.

## 1. Setting (common to both parts)

- A trajectory predictor (AutoBot) forecasts the ego vehicle's next 3 s on nuPlan. Its input holds the ego plus K = 14 slots, filled natively with the 14 objects nearest the ego. Farther objects are truncated; L_w is the number of truncated-out candidates in window w.
- Three predictors are trained from scratch with the same code and data and different seeds: systems 20261006 ("seed 1", still training), 20261007 ("seed 2"), 20261008 ("seed 3"). Each is frozen and evaluated on the same 2,915 development windows (146 recordings, 40 vehicle-days). The window list, the objects in each window and the action list are identical across seeds: slot o and candidate i denote the same physical object in every seed.
- Actions, each one forward pass: **swap (o, i)** removes in-set object o, compacts, and writes candidate i into the last slot (all 14 × L_w enumerated); **deletion (o)** removes o and leaves the tail slot empty.
- Loss J = ego Top-1 ADE over 3 s, mm. Gain D(o, i) = J(native) − J(swap), computed with the realised future (hindsight). G_del(o) is the deletion gain. Identity: D(o, i) = G_del(o) + F(o, i), which defines the fill increment F.
- H_w = max(0, best swap gain). Aggregation is always windows → recording → vehicle-day with days weighted equally ("day-equal"), over the windows where the quantity is defined.
- Numerical context: identical inputs give bitwise identical outputs; permuting non-target slots changes outputs by about 0.02 mm at most. In every window with L_w ≥ 1 all 14 slots are occupied.
- No decision-time policy has been fitted or evaluated on real labels. A frozen registration requires that no policy gain is seen before a margin Δ is fixed; Δ = 0.01 × the three-seed mean of the day-equal native loss, so it cannot be fixed until seed 1 is scored.

# PART A — loader change v1.0 → v1.1

## 2. Facts

- The policy pipeline (features, fitting, threshold selection, nested evaluation, reports) was frozen as v1.0 after tests on synthetic labels only. Its single label entry, `open_label_table()`, refuses every table whose header lacks a synthetic marker; v1.0 has no path for real labels. The freeze record says any change requires a new version.
- v1.1 changes one file, `cl162/labels.py`; the other 25 files are byte-identical. Purpose: accept one specific real label table and nothing else.
- Real table construction (separate code, not part of the frozen pipeline; bound by SHA in its own record): `convert.py` writes one "system slice" per seed from that seed's scoring outputs; `assemble.py` combines exactly three validated slices into the table and writes a header that binds each slice (slice header SHA, per-array SHAs, source-file SHAs).
- Intended procedure for the one real run: a person checks the table header against the three slices and their sources, then signs an unlock file naming the table's HEADER SHA and the three slice-header SHAs; the run script sets `CL162_REAL_LABEL_UNLOCK=<file>` and calls the unchanged `run_pipeline.py` with a numeric `--delta`.
- Evidence so far (reported by the executor): with v1.1, six full synthetic runs reproduce the v1.0 outputs byte for byte (75 files each); a real-marked table with synthetic content is refused without the switch, accepted with it, and returns arrays equal to the same content under the synthetic marker; a wrong slice SHA or an unlock file naming another table is refused.
- Two limitations already known; do not re-report them as findings, but question A3 asks about the second:
  1. The loader cannot see the slice files; it proves "table content = slice arrays declared in the header", not that the declared slice and source SHAs are those of the real files. That check is the signer's.
  2. `run_pipeline.py` (unchanged, line 71 and 112–115) defaults to `--delta synthetic`, which derives Δ from the table's own JS0 array. On the real table only the run script prevents this default.

## 3. Files you may read for Part A (and no others)

All under `D:\Codex\2026-10-23\task-5\cl173_label_converter\`:

| File | SHA-256 |
|---|---|
| `v1_1\DIFF_v1_0_to_v1_1.patch` | 3d89a7714eec524bbbdd8b1a995092ee9543d231128d3ae123242fd73c8da41f |
| `v1_1\code\cl162\labels.py` | 20be73b6192c2d95dfcdb4c490db7c0311b463cbbb41e101902bdeb3142dc2fc |
| `v1_1\code\cl162\run_pipeline.py` | bc484b3428fb06ebc5ad9892389b04c8a4c5cb73243aac11463794a09d2d9159 |
| `code\cl173\assemble.py` | abf4168400a9d90d2f6c3f0b5b654513c6a89911fe413c02e0bb502c3665aec1 |
| `code\cl173\convert.py` | 42e191d5d361abc8daef513d86e70f150009be4e76df1305f6ef87c58e643233 |
| `code\cl173\common.py` | 429a7af0e7da0a8430cf51a9e392b1d2b1341923e165e4fc03bc042372a11c50 |

# PART B — within-window additivity and what is shared across seeds

## 4. Additivity results (registered as exploratory before any outcome; run on seeds 2 and 3 with identical code)

For each window with L_w ≥ 2 (2,432 windows, 146 recordings, 40 days; L_w strata 2–26: 814 windows, 27–52: 818, ≥ 53: 800), the full 14 × L_w table of D is fitted by least squares as D(o, i) = μ + α_o + β_i + residual (Σα = Σβ = 0). SST = SS_o + SS_i + SSE. The same decomposition is applied to the F table. Day-equal means unless marked.

| Quantity (Top-1 ADE) | Seed 2 | Seed 3 |
|---|---|---|
| R²_w: mean / day-weighted median / Q1 / minimum | 0.9625 / 0.9899 / 0.9740 / 0.1884 | 0.9563 / 0.9881 / 0.9644 / 0.0297 |
| Share of windows with R²_w > 0.9 | 0.9104 | 0.8910 |
| SS_o / SST: mean / median | 0.6181 / 0.6937 | 0.5544 / 0.6078 |
| SS_i / SST: mean / median | 0.3444 / 0.2436 | 0.4018 / 0.3236 |
| Interaction SSE / SST: mean; with degrees-of-freedom correction | 0.0375; 0.0426 | 0.0437; 0.0493 |
| F table: SS_i / SS_o / interaction shares (means) | 0.8220 / 0.0594 / 0.1186 | 0.8163 / 0.0546 / 0.1291 |
| Within-window Spearman of α̂_o with G_del(o) over the 14 slots: mean / median | 0.9666 / 0.9912 | 0.9592 / 0.9912 |
| Within-window Spearman of the additive prediction with D over all cells: mean | 0.9746 | 0.9713 |
| Gain of the additive argmax ÷ H_w: mean / median | 0.9110 / 1.0000 | 0.8939 / 0.9979 |
| Additive argmax is the exact best swap (share of windows) | 0.5534 | 0.4850 |
| Windows whose exact best swap changes the Top-1 mode index: count; their mean R²; share with R² > 0.9 | 137; 0.8523; 0.4366 | 180; 0.8594; 0.5516 |
| Other windows: count; mean R²; share with R² > 0.9 | 2,295; 0.9688; 0.9378 | 2,252; 0.9631; 0.9138 |

Sampled-fit check (seed 2 / seed 3): fitting the additive model on one random row plus one random column (K + L_w − 1 cells, mean 59.4 cells) and then evaluating its predicted-best unsampled cell gives (best exact gain among the fitted cells and that one cell) ÷ H_w of 0.9403 / 0.9377 at a mean of 60.4 forward passes; the best of 10 swaps drawn uniformly at random gives an expected 0.5187 (seed 2). Both on windows with L_w ≥ 1 and H_w > 0, day-equal.

## 5. Cross-seed facts already computed (seed 2 vs seed 3)

| Quantity | Value |
|---|---|
| Spearman of H_w across seeds, windows with L_w ≥ 1 (2,455) | 0.823 |
| Spearman of native loss J_w across seeds, same windows | 0.900 |
| Within-window Spearman of D over all 14 × L_w swaps between the two seeds: day-equal mean / window median | 0.177 / 0.253 |
| Mean gain under seed 3 of seed 2's best swap ÷ seed 3's mean H; reverse direction | 0.524; 0.518 |
| Windows where both seeds have the same best swap | 193 of 2,455 |
| Mean gain, under the evaluating seed, of the other seed's best deletion slot ÷ the evaluating seed's own best-deletion mean | 0.523 (2 → 3); 0.468 (3 → 2) |
| Mean gain of a uniformly random swap | −1.45 (seed 2); −1.20 (seed 3) |
| Mean H over all 2,915 windows (zeros where L_w = 0) | 63.99 (seed 2); 70.35 (seed 3) |
| On the 1,445 windows with L_w ≥ 32, each floored at 0: best deletion (14 options) / expected best swap when one uniformly random candidate is available (14 options) / best swap with all candidates | seed 2: 36.63 / 37.26 / 79.00; seed 3: 33.82 / 34.88 / 83.54 |

The native-loss correlation (0.900) and the L_w ≥ 32 row's best-deletion values were computed by a second party from the per-window tables, with a method that reproduces the reconciled values of H; all other rows come from reconciled runs. The one-random-candidate value is a mean over 200 random draws per window.

No cross-seed comparison of α̂ or β̂ has been computed. Per-action gains for both seeds are stored, so any analysis of them needs no new forward pass and no access to ground truth.

## 6. The open question

About half of the hindsight gain of a seed's chosen swap survives on the other seed, while whole within-window rankings agree weakly. The question is **where the shared part sits**: in which object is removed, in which object is added, in both, or in neither separately.

## 7. A candidate analysis (read only after writing your answers to B1 and B2)

Per window with L_w ≥ 2: Spearman correlation between seed 2's and seed 3's α̂_o over the 14 slots, and separately between the two seeds' β̂_i over the L_w candidates; day-equal means and window quantiles of each; the same split by L_w stratum. It would be specified after seeing all results above and reported as post hoc.

## 8. What is asked

**Part A.** Read the six files.
- A1. Find every input state (table header, arrays, unlock file, environment, arguments) under which v1.1 (a) accepts a table that the stated purpose says must be refused, or (b) treats a synthetic-marked table differently from v1.0. For each: the exact triggering input, the line, the consequence.
- A2. Is there any gap between what section 2 says the binding and unlock establish and what the code enforces, beyond the two listed limitations?
- A3. For limitation 2: can it be closed by a change confined to `labels.py`? If yes, give the change (a few lines). If no, say whether relying on the run script is acceptable for a single supervised run, yes or no, with the reason.
- A4. Verdict, one of: freeze as is / freeze after exactly these changes (list) / do not freeze (reason).

**Part B.**
- B1. What do the numbers in section 4 establish, and what do they not establish? State in particular how much of the high R² is forced by the table's shape and what part is informative, using K and the L_w strata given.
- B2. For the question in section 6, specify the single analysis of the stored per-action gains you would run: unit, statistic, support, aggregation, treatment of edge cases. Then state, for each qualitatively different outcome, what you would conclude.
- B3. Now read section 7. Name every defect that would make its result uninterpretable or biased, each with the fix. Then say which is better, yours or the candidate, or how to merge them into one analysis.
- B4. Given sections 4 and 5 only, your probabilities for three outcomes — cross-seed agreement materially higher for the removed-object effects, materially higher for the added-object effects, or about equal — and the rows that drive them.

Rules:
- Part A is a defect search, not a style review. Report only defects with a concrete triggering input and a consequence for acceptance, refusal or results. No comments on naming, structure, documentation or testing practice. If you find no defect in A1 or A2, write "none".
- You may execute `labels.py` from the v1.1 folder on small inputs you construct yourself in a scratch folder under `response_codex\scratch\`, only to confirm a suspected defect. No other code execution, no project data, no network.
- Part B is reasoning from the numbers. Commit to positions; where the evidence favours one side say which and by how much. Every judgement cites its row.
- Do not restate caveats the packet already gives (hindsight, development split, one architecture, exploratory or post hoc status).
- Do not propose analyses, tests, controls or reporting items beyond the single analysis asked for in B2/B3.
