## 1. What the selection gain establishes

- **N1–N5 and N6.** S beats N1–N5 by 5.51–5.61 mm, with all five paired contrasts in state A for every seed. N6 alone recovers 5.12 / 7.62 = **67%** of S’s increment with one forward pass. The remaining 7.62 − 5.12 = **2.50 mm** has a positive pooled band [0.63, 4.37] that crosses the materiality threshold Δ = 3.185.
- **Direction and scale.** Pure-direction scoring loses 2.30 − 7.62 = **−5.32 mm** [−8.74, −1.90]. It can reward a well-aligned swap that overshoots. Finite-scale scoring accounts for the size of the resulting displacement. Extending the scale grid changes gain by only 7.64 − 7.62 = **+0.02 mm** [−1.21, 1.25], even though nine of 15 cells choose λ ≥ 3. The old grid boundary mattered to the parameter choice much more than to performance.
- **Whose prediction and whose menu.** Another window’s menu retains +4.38 mm with the target window’s prediction. Using the target’s own menu adds 7.62 − 4.38 = **3.24 mm** [0.86, 5.62], barely above Δ at the point estimate. Permuting the prediction within speed tier costs 7.62 − (−0.45) = **8.07 mm** [4.97, 11.16]. Matching the prediction to the window matters for the complete policy, including its decision to act. E7 measures the advantage over this particular donor rule.
- **How many forwards.** Randomly sampling 58 swaps retains 6.82 / 7.62 = **89.5%** of S’s gain. The additive approximation achieves 8.38 / 7.64 = **109.7%** of S⁺’s gain, though its paired difference [−1.02, 2.49] leaves superiority unresolved. Both controls weaken the case for exhaustive evaluation. Both use the window’s own swap outputs. The cheap arm also needs a final forward on 86.7% of acted windows to realize its chosen swap.

The two tempting overclaims are that the swap forwards supply all 7.62 mm, and that a one-forward correction has already matched S. The first overlooks N6. The second overlooks the positive paired gap.

## 2. Mechanism for N6

My leading explanation is that the ridge can tell **which way to move along a recurrent residual trajectory** in each speed decile. N6 keeps that sign, discards variation orthogonal to the axis, and takes a step sized from training residuals. N5 still follows the ridge’s predicted longitudinal time profile. N6 can therefore act on moderate predictions that the other gates pass over. At 50.1% wins and +8.5 mm per acted window, the benefit comes from the total size of the wins despite nearly even win frequency.

I predict that shuffling N6’s signs among acted windows within seed, fold, and speed decile would reduce gain while preserving coverage, step lengths, and sign frequencies. A speed-specific offset or higher coverage alone would survive that shuffle. I would narrow the earlier direction-versus-step account. The usable directional information may be only one sign, and a coarse, residual-derived step already works across 54% of windows.

## 3. What S adds beyond N6

K6 is a fair paired development comparison of the two fitted policies. As an estimate against the strongest of the six on fresh days, it has **downward selection pressure**. Choosing the highest observed comparator gain tends to inflate the quantity subtracted from S. S was fixed for this comparison. Each arm tuned its own parameters on inner days, but that nesting did not cover the later choice among six reported gains. Conversely, stronger one-forward rules remain possible, so 2.50 mm can overstate the gain that *requires* swap forwards.

I predict **+2.0 mm over N6** from selecting a swap after N6 with a score adjusted for the correction already made. Both stages exploit the ridge signal, but swaps can still correct residual size and trajectory shape left by N6’s signed step.

## 4. Decomposition

There is no identified three-way split. Two valid comparisons give **5.12 + 2.50 = 7.62** through N6 and **4.38 + 3.24 = 7.62** through the donor. With a stored library, the generic menu is itself a one-forward policy. N6 and the donor supply overlapping ways to act on the same prediction. Subtracting 4.38 − 5.12 = −0.74 would measure switching policies, with different gates and corrections. It would not isolate a generic-menu contribution.

## 5. Most plausible artefact

My concern is that a few vehicle-days supply much of N6’s +5.12 mm, making its magnitude sensitive to the mix of days. The +8.5 mm acted-window mean alongside 50.1% wins makes concentration in large wins plausible. Those window statistics cannot locate the wins by day. I would rank the 40 saved, equally weighted day contributions to N6’s increment and calculate the share of net gain supplied by the largest four. A share above half would make me discount the magnitude when forecasting fresh days.

## 6. Next development experiment

Compare **N6 alone** with **the same N6 followed by residual-aware S**. Freeze N6 within each training split, including its gate. Set its correction c₆ to zero where it abstains. For each swap, score the reduction g(q) − g(q + δₐ), where q = λr̂ − c₆. Add the winning shift to N6’s output if its score clears the gate. Tune the selection parameters on inner days, allow abstention, and use the paired outer-day gain over N6 as the sole endpoint.

My prediction is **+2.0 mm**. State A would support material additional benefit. B would support positive benefit with materiality unresolved. C would support a positive gain below Δ. D would put material gain above the band while leaving positive benefit unestablished. E would leave both zero and material benefit compatible with the data.

## 7. Paper claim and forecasts

**(a)** On these nuPlan development days, swap selection beat every tested direct correction. Its lead over the strongest correction was positive in the pooled analysis, below Δ at the point estimate, and individually inconclusive for two seeds. Claiming that selection delivers a material advantage over the best available one-forward method on new days would overreach.

**(b)** My probabilities assume held-out days with comparable day-level precision and all rules fixed in advance.

| Held-out nuPlan event | Probability |
|---|---:|
| S − C-med has point ≥ Δ and lower bound > 0 | 93% |
| N6 − C-med has point ≥ Δ and lower bound > 0 | 79% |
| S − N6 is in state A | 27% |
| S − N6 has upper bound < Δ | 19% |
| S_rand58 retains at least 80% of S’s increment | 75% |

**(c)** On Waymo, my probabilities for S − N6 are **24% state A, 29% state C or D, and 47% anything else**. I give **64%** to S − baseline reaching state A and **50%** to N6 − baseline reaching state A. The residual axis, the distribution of swap shifts, and the dataset-specific Δ all change with retraining and dataset transfer.

*Protocol note. While opening the dispatch, I listed workspace names and searched for instruction filenames. The packet was the sole source of experimental evidence for this response.*
