**Summary.** The packet's own evidence points to batch row count, not in-batch position, as what drives the deviation. I would define "direction" on that axis and decide whether it matters by a label-free magnitude bound set against stored gaps, not by a significance test. The missing measurement is variant rows against a one-action-per-batch reference.

Basis labels: [C…] = excerpt; (general) = numerical or statistical knowledge; (conjecture) = my inference.

## 1. What "has a direction" should mean

- **Axis.** Rows of one batch of identical inputs are bit-identical [C043]. Row 0 is unchanged when the other rows' content changes but the shape is kept [C045]. Over all windows, differences sort by last-batch row count [C047–C050]. So the identity-linked structure is that rows in a short last batch (about ≤80 rows) take a different path from the window's original input and its full batches. These are always the last replacements of the highest slots, in all three systems [C003][C005]. This is shown for original-input content only; for variant content it is conjecture.
- **Quantity.** Per action, take the formal Top-1 30-frame trajectory minus the reference. Derive two things:
  - m(a), the mean per-frame distance. It bounds |ΔJ| by the triangle inequality when Top-1 is unchanged and the scorer uses those 30 frames (general).
  - A signed 2-vector: the 30-frame mean displacement in longitudinal and lateral axes of the original-input Top-1 heading.
  - Count Top-1 changes and small top-two probability margins separately, because a flip breaks the bound.
- **Grouping.** Group by path class of the action's formal batch (same class as the original input's batch, or short tail), then position tercile and action type, per system. Slot is confounded with tail membership.
- **Definition.** A direction exists if a group's mean signed vector differs from zero with the same sign across systems.
- **Reference.** Use one action per batch. Every row then sees the same shape, so reference error cannot depend on row index (general). It is not ground truth: single-row batches gave some of the largest differences from formal [C044].

## 2. Forwards

- **Original input at batch size 1**, all 2,915 windows, three systems (8,745 forwards). This fixes each window's common-mode term [C008].
- **Full ledger at batch size 1** on a hash-selected subset of about 10 windows per vehicle-day. Stratify by formal last-batch row count (≤80, 81–128, single batch). That is roughly 400 windows × 579 mean actions ≈ 0.23M forwards per system [C035], and it also measures the missing throughput.
- **A second batch size** on the same subset, for example 112, inside the band where the first check found no difference [C049]. That the band holds for variants is conjecture. It moves which actions fall in the tail, so the same action is seen in tail and body. One reference alone cannot separate shape from content (general).
- **Three systems.** Reading (c) is a cross-system statement, and the same 680 windows are exact in all three [C047].
- **Noise.** There is none run to run [C027][C043]. Repeat about 1% of the size-1 forwards to confirm bitwise identity. "Noise" here means sign-inconsistent rounding.

## 3. Statistic and null

- **Do not make "zero not rejected" the pass line.** With 10⁵ or more actions any micro-bias rejects, and non-rejection is not evidence of absence (general). Decide on the bounds in question 4.
- **Directional statistic.** Within each window, take the tail-class mean minus the body-class mean of the signed vector. Aggregate window, then recording, then vehicle-day, as registered [C053].
- **Null and resampling.** The null is a zero contrast, tested by a vehicle-day sign-flip test with a bootstrap interval over the 40 vehicle-days. Actions and windows within a day are not independent (general). Pre-declare two or three contrasts and apply Holm.
- **Cross-seed.** Compute the within-window Spearman between systems of the signed longitudinal component, aggregated as in [C015]. The null is built by permuting actions within a window in one system.

## 4. When it is large enough to matter

No new label read is needed for any of these. The quantities m, the signed vector, Top-1 changes and margins are label-free; the gaps, D values and intervals come from stored scored tables.

- **(a) Best action.**
  - The winner can change only if the gap is below m(a₁)+m(a₂). Abstention can change only if D(a\*) is below m(original)+m(a\*) (general).
  - The line is the day-weighted share of windows whose gap is below 2·max m.
  - Existing numbers are encouraging: for original-input content, m averages 0.0005 mm and peaks at 0.027 mm [C054–C056], against a 0.499 mm median gap [C022].
  - The lower tail of gaps and the variant rows are unknown.
  - The registered 1 mm tolerance is twice the median gap, so passing it says nothing about (a) [C012][C022].
  - The value of the best action moves by at most 2·max m either way.
- **(b) Near-zero readings.** The bias of a mean gain is at most b, the day-weighted mean of m(original)+m(a). Widen each stored interval by ±b. The reading is packing-robust if its verdict is unchanged. This has no free parameter.
- **(c) Cross-seed agreement.**
  - Call a pair at risk if |D(a)−D(b)| is below m(a)+m(b). Kendall's τ can move by at most twice the at-risk fraction (general).
  - Report that fraction beside the registered Spearman [C015].
  - Also report Δρ ≈ σ_c²/σ_D², with σ_c the SD of the shared directional component and σ_D the within-window SD of D (approximation).
  - For oracle transfer [C016], the bound is 2·max m over the mean oracle gain.

## 5. Outcomes

- **A. No Top-1 change and all bounds clear, with or without direction.**
  - Bind the held-out ledger at 128, which keeps development and held-out numerics identical.
  - Add at 7b a size-1 subset on held-out before sealing; label-free forwards precede the seal [C031].
  - The paper may write: "outputs differ from one-action-per-batch forwards by at most X on N windows, bounding the readings by Y."
  - The paper may not write "no directional effect", may not extend "insensitive" to unmeasured rows, and may not cite 0.187 mm as an upper bound, since the first zero-amplitude check reached 0.349 mm [C014][C038].
- **B. A bound fails.**
  - Held-out and later models go to one action per batch, consistent with the ruling.
  - Development readings stand with the at-risk share or widened interval, flagged as packing-dependent.
  - Best-action identity claims are restricted to windows with gap above 2·max m.
  - Disclose the 128-versus-1 difference between development and held-out.
- **C. Any Top-1 change in a variant row.** This is a registered failure: investigate before any scientific reading [C013][C024]. Report affected windows and the readings with them excluded.
- **D. Size-1 throughput is prohibitive.** Shrink the subset. The paper then states bounds for original-input content only.

## 6. If held-out and later ledgers use one action per batch

Nothing about position remains inside those ledgers. The check still has to establish:

- **Development readings.** The need is unchanged [C033].
- **Policy transfer.** Frozen parameters and cut points fitted on 128-packed outputs would be applied to size-1 outputs [C029]. Apply the policy to the size-1 development subset and count changed actions.
- **Repeatability.** Bitwise repeat at size 1, on the same-input line [C011].
- **Cross-model comparisons** against the first model's 128-packed development ledger.
- **Hardware and library binding** [C030]. Size 1 is one rounding path, not ground truth.

## 7. Missing facts and lean

**Missing:**

- Whether position matters at fixed row count for variant content.
- Whether the earlier batch-flip test also changed batch shape [C019].
- The lower tail of winner gaps for all three systems, within-window SD of D, mean oracle gain, and interval widths of near-zero readings.
- Whether the scorer's validity gate makes the 30-frame mean a valid bound [C053].
- Whether mode probabilities are stored, and what the tie rule is.
- Whether the policy consumes ledger outputs.
- Size-1 throughput.
- Whether row order can change without a code change.
- Whether the held-out forward machine is the development one.
- Whether "label-free" forbids re-scoring a new development ledger with already-read labels. That would be the most direct sensitivity check.
- The rest of the truncated line in [C004].

**Lean:**

- "Position" is used throughout, although [C040–C050] indicate row count.
- Section 4 sets the deviation beside a median gap and tens-of-mm gains, which reads as "negligible" without the lower tail.
- The hypothesis is stated only as raising agreement. Sign-inconsistent rounding would lower it.
- The six-window experiments used the largest-difference windows [C044], so they are not representative.
- Question 6 and the later-model ruling prime one action per batch as the remedy.