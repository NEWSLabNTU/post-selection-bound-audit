Nothing here has been run; the predictions are order-of-magnitude derivations from the packet's numbers plus my judgement of how a model like this responds locally. All values are three-seed means, and I expect single seeds within about ×1.3 of them.

## Q1. ρ(δ)

| δ | median | 80% interval |
|---|---|---|
| 0.1 m | 3% | 1–8% |
| 0.3 m | 7% | 3–15% |
| 1.0 m | 15% | 7–28% |
| 3.0 m | 30% | 15–50% |

Derivation:
- **Swap scale.** H̄ ≈ 64 mm is a maximum over a median of 434 swaps, but these have roughly 14 + 31 ≈ 45 effective degrees of freedom (which slot is removed, which candidate enters). The best removal is therefore worth about 40–60 mm.
- **Local slope.** A removal is like displacing an object by 20 m or more, a secant slope of about 2.5 mm/m. Responses saturate with distance, so I take the local slope for the most influential object as 3–6 times that, about 8–15 mm/m.
- **Draw count barely matters.** For small δ the gain is about δ·|g_i|·cos θ, and a few draws per object already reach cos θ ≈ 1. So P ≈ δ·max_i|g_i| ≈ 0.8–1.5 mm at 0.1 m, or 1.3–2.3% of H̄.
- **Mode-flip tail.** Top-1 selection over 6 modes is discontinuous. If about 1% of windows flip to a better mode, worth about 100 mm each, that adds roughly 1.5%. Total is about 3%.
- **Growth with δ.** I assume a log-log slope of about 0.75 up to 1 m and about 0.6 from 1 to 3 m, because the response saturates. At 3 m (lane-width scale) the shift is a real scene change but still less than a removal.
- **Cross-checks.** The placebo (78%) says H mostly measures how far the output can be moved, so ρ is roughly the ratio of output displacement from jitter to that from a swap. Item 6 (1–14%) brackets the lower three amplitudes.

## Q2. Test-retest

| quantity | median | 80% interval |
|---|---|---|
| R(0.01 m) | 0.985 | 0.96–0.995 |
| R(0.1 m) | 0.90 | 0.80–0.96 |
| within-window Spearman, 0.1 m | 0.80 | 0.62–0.93 |
| same best swap, 0.1 m | 55% | 35–75% |

Derivation:
- **R(0.1 m).** Moving all objects by 0.1 m shifts each ADE by about 2–3 mm. Base and swapped outputs move together, so swap gains shift by only about 1–2 mm. The selection loss is then about 2–5 mm of 64 (3–8%), plus a few percent from mode flips near ties.
- **R(0.01 m).** The same effects are about ten times smaller, so only near-tie mode flips remain.
- **Spearman.** It is lower than R suggests because most swaps have gains near zero, and 1 mm of noise reorders them.
- **Same best swap.** Candidates entering the same slot are near-tied, with top gaps around 1 mm, so the exact action often changes while the gain is kept. I would expect about 85% agreement on the removed slot.

## Q3. Reading rule for N1

For each seed s, compute ρ_s(0.1 m) with a 95% percentile interval [lo_s, hi_s]. Use a bootstrap over days, with numerator and denominator resampled together.

- **(a)** if and only if hi_s ≤ 0.20 for all three seeds.
- **(b)** if and only if lo_s > 0.50 for all three seeds.
- **Neither** in every other case; report the numbers only.

The two conditions cannot both hold, and "neither" covers the rest. I chose 0.20 because it is well below both the transfer ratio (0.50) and the placebo share (0.78), and it leaves at least 80% of H unexplained by noise. The 0.50 threshold is the literal wording of (b). Either sentence must quote ρ and say "single-object 0.1 m shifts". My prediction puts (a) at about 95%.

## Q4. Reading rule for N2

Use values relative to T, not fixed R. The seed-specific part has size 1 − T, so the quantity that matters is the stable fraction of it. With T at 0.50–0.58, a fixed threshold such as R ≥ 0.7 would correspond to anything from 29% to 40% of that part being stable.

For each seed B:
- T_B is the mean of the two directed transfer ratios into B (same denominator as R_B).
- S_B = (R_B(0.1 m) − T_B) / (1 − T_B).
- [lo_B, hi_B] is the 95% interval from a paired day bootstrap, with R and T recomputed on the same resampled days.

The rule:
- **(c)** if and only if lo_B ≥ 0.50 for all seeds. This is equivalent to R ≥ (1 + T)/2, about 0.75–0.79.
- **(d)** if and only if lo_B ≤ 0 and hi_B ≤ 0.25 for all seeds. The estimate must be indistinguishable from T and also precise; a wide interval does not license (d).
- **Neither** otherwise; report S as "x% of the seed-specific part is stable".
- **R below T** gives S < 0. This falls under (d) if hi_B ≤ 0.25. If hi_B < 0 on any seed, the three-part split itself has failed, because the "shared" part does not survive 0.1 m either. In that case, withdraw the shared-part claim and check the pipeline for truncation, ordering or action-index misalignment.

Two gates apply before either sentence is used:
- R(0) must equal 1.000 on a rerun.
- R(0.01 m) must be at least R(0.1 m) within its interval.

My prediction is S ≈ 0.78, which gives (c) with about 75% probability.

## Q5. Bias in N1

N1 understates what noise alone obtains. The 14 × L draws sample only 14 one-parameter circles (one object, rigid shift, fixed radius), so the maximum saturates after a few draws per object and the count-matching is nominal. The swap search covers 14 × L genuinely different inputs. Noise on all objects or per frame, maximised over the same count, would obtain more. So (a) is weaker than it reads, and (b) would be conservative.

## Flags

- **Items 3 and 4 against item 1.** A within-window Spearman of 0.18–0.28 would give T of about 0.2–0.3 in a homogeneous model, not 0.50–0.58. The numbers reconcile only if agreement is concentrated in the top actions and high-H windows. Check that the transferred gain is not clipped at zero per window, which would inflate T; the same applies to R.
- **Item 4.** Chance for "same action" is about 1/434 ≈ 0.2%, so 7–9% is roughly 30 times chance. The metric is dominated by near-ties among candidates and will look low in N2 too.
- **Item 5.** It is unclear whether the placebo re-maximises over swaps or scores the fixed best swap. "Matched" futures are also similar futures, so this is not a clean null. As stated, 78% exceeds T, so the cross-seed "shared" part cannot be read as truth-related.
- **Item 1 spread.** H̄ differs by 22% across seeds (57.4 to 70.3) while ADE differs by 3%. The 0.50–0.58 range could be purely a denominator effect; check whether the low ratios are those into the 70.3 seed.
- **Item 6.** The amplitudes are not given and the models differ, so it cannot be mapped onto the δ grid.
- **H̄ averaging set.** It is not stated whether H̄ averages over 2,915 or 2,455 windows; the 460 windows without candidates have H = P = 0. The number of days is also missing, and it sets every interval in the rules.
- **Section 4 wording.** 0.1 m is tracker-noise scale, not "imperceptible"; only 0.01 m supports "numerical accident".
- **"Top-1".** It is not stated whether this is by predicted probability or lowest error; this decides whether mode flips exist.
- **Slot order.** A swap reorders slots after compaction, so any slot-order dependence in the predictor enters H but not N1.