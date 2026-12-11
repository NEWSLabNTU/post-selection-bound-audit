## 1. Search-count-matched jitter

Each forecast is for a single seed. Brackets give my 10th and 90th percentiles.

| Jitter distance | Median ρ | 80% interval |
|---|---:|---:|
| 0.1 m | 0.04 | [0.012, 0.10] |
| 0.3 m | 0.10 | [0.035, 0.22] |
| 1.0 m | 0.25 | [0.10, 0.46] |
| 3.0 m | 0.42 | [0.19, 0.72] |

The median candidate-bearing window gives 434 tries, but each object's 31 draws explore a single circle. For a locally linear response, the expected angular distance to the most favorable direction is only 180°/32, or 5.6°. More draws then buy little. I use the earlier models' 1–14% result as a rough scale for small displacements. My median gain curve over the requested range is 40δ/(1.5 + δ) mm, with δ in metres. It gives 2.5, 6.7, 16 and 26.7 mm against a representative 64 mm of headroom. The taper is a forecast assumption. The 78% placebo result changes the scoring target while retaining the full swap search, so it supplies no direct estimate of the jitter gain.

## 2. Test-retest

| Quantity | Median | 80% interval |
|---|---:|---:|
| R at 0.01 m | 0.99 | [0.969, 0.999] |
| R at 0.1 m | 0.93 | [0.83, 0.98] |
| Within-window Spearman at 0.1 m | 0.88 | [0.72, 0.96] |
| Same best swap at 0.1 m | 0.51 | [0.31, 0.70] |

At representative transfer T = 0.54, changing seeds costs 0.46 of headroom. With weights fixed and each object's history translated rigidly, I estimate that 1 cm and 10 cm perturbations incur about 2% and 15% of that cost. This gives 1 − 0.02 × 0.46 ≈ 0.99 and 1 − 0.15 × 0.46 ≈ 0.93. The latter allows about 4.5 mm of regret. A different swap can win by much less than that. For rank stability, my working estimate is an RMS rank displacement of 0.14 of the list length, giving Spearman ≈ 1 − 6 × 0.14² = 0.88. For winner identity, three close rivals each with roughly a one-in-five independent chance of passing the incumbent give 0.8³ ≈ 0.51. These are assumptions about unreported gaps and ranks.

I find no numerical inconsistency in the packet. In particular, the 0.82–0.85 correlations compare headroom *across windows*. The 0.18–0.28 correlations compare actions *within windows*. Seeds can agree on which windows offer large gains and recover half the available gain with different winning actions.

## 3. N1 reading rule

Let [l, u] be the reported interval for ρ at 0.1 m.

- Use **(a)** if u ≤ 0.20.
- Use **(b)** if l > 0.50.
- Use **neither** if u > 0.20 and l ≤ 0.50.

I define “small” as at most one fifth of headroom, about 13 mm at the middle seed. Exactly one half falls short of “more than half.” In each case the whole interval must support the wording.

## 4. N2 reading rule

For each target seed, take T as the mean of its two incoming transfer ratios. Use S = (R − T)/(1 − T) at 0.1 m, and let [l, u] be the interval for S. S measures the fraction of the cross-seed shortfall recovered on retest.

- Use **(c)** if l ≥ 0.80.
- Use **(d)** if u ≤ 0.20.
- Use **neither** if l < 0.80 and u > 0.20.

These cutoffs require evidence that at least four fifths of the seed-specific margin survives, or that at most one fifth does. At T = 0.54 the corresponding R boundaries are 0.908 and 0.632. Scaling by 1 − T keeps the interpretation consistent across seeds. Retain negative S when R < T. Such a result gets (d) if u ≤ 0.20 and otherwise gets neither.

## 5. One bias

N1 can **understate** what a search over equally many distinct noise responses could obtain. Directions close together on one object's jitter circle can produce nearly identical outputs. If distinct replacement candidates produce less correlated responses, jitter has fewer effective tries at the same nominal count, which depresses its expected maximum.
