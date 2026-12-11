## 1. What the passes and the selector establish

The swap outputs supply a menu of attainable trajectory changes. Evidence that their summaries add predictive information is weak. Adding F3 to F1 changes S by −2.12 mm [−4.26, 0.02] and CG by −0.12 mm [−1.95, 1.72]. At the specified 5% coverage, swap voting beats the native probability-gap rule by only 0.12 mm. Adding swap magnitude to the native gate costs 1.48 mm at 5%, yet gains 4.52 mm at 20%. Declaring the passes informationally worthless would overread those results.

Selection does extract value from a one-forward F0 prediction. S beats same-feature CG by 5.92 mm [3.45, 8.38], with the entire band above Δ = 3.185 mm. Inferring that the excluded agents supplied the winning error forecast would confuse where the forecast came from with where the candidate moves came from. Even the native-mode oracle retains 82.6% of its gain with donor truth, versus 77.6% for swaps. A one-forward correction also shows window-specific alignment. At τ = 300, exchanging residuals while keeping the correction fixed changes +4.00 to −1.70 mm.

## 2. Mechanism for S(F0)

Write \(u_t=\hat r_t/\|\hat r_t\|\). Where \(\|\delta_{a,t}\|\ll\lambda\|\hat r_t\|\), the per-frame score is approximately
\[
-u_t\cdot\delta_{a,t}
-\frac{\|\delta_{a,t}\|^2-(u_t\cdot\delta_{a,t})^2}{2\lambda\|\hat r_t\|}.
\]
S averages this over frames, takes the maximum, then applies its gate. Increasing λ suppresses the penalty for perpendicular motion. Fourteen cells chose λ of 1.5 or 2. The approximation needs more care for the winning moves. By the triangle inequality their mean size is at least their mean score, 64 mm, versus 19 mm averaged over all swaps.

My mechanism is that **F0 provides a useful direction over more windows than it provides a useful step length**. The menu constrains the size and shape of the move in each scene. Direct correction commits to the ridge trajectory times one global multiplier. CG buys roughly the same realised gain per action as S (14.4 versus 14.5 mm) by acting in only 15% versus 53% of windows. The coverage difference alone gives \(0.38\times14.5\approx5.5\) mm on a pooled-window calculation, close to the day-weighted 5.92. This mechanism predicts that rescaling each window’s prediction while keeping it in the large-λ regime largely preserves S’s rankings, even when it spoils direct correction.

The stated 84% C(F0) action rate matches eligibility, \(2455/2915=84.2\%\). Three of 15 cells chose λ = 0. Comparable fold sizes would give about 67% genuine trajectory changes. The exact rate needs the eligible counts in those cells.

## 3. Most likely artefact

My leading concern for the **7.62 mm forecast** is optimism from singling out the best observed S arm. F0 beats the runner-up by 2.38 mm, with paired band [−0.18, 4.94]. Picking the maximum puts the headline 2.29 mm above the three-arm mean of 5.33. That gives the scale of the choice. Its actual bias cannot be recovered from these means.

The selected swaps have a mean *predicted* reward of 64.0 mm on acted windows. Their realised reward is 14.5 mm, a 49.5 mm gap. The reported 7.62 already uses realised outcomes. I give fixed S(F0) an **85%** chance of clearing Δ over C-med on held-out days. Its weakest seed still gained 6.12 mm, and the pooled lower band is 4.74 mm.

## 4. Fairest one-forward comparator

I would use a **gated, capped longitudinal F0 correction**. Keep S’s F0 ridge fit. Let \(d_t=(\hat r_{t,x},0)\) in the anchor ego frame and \(s=\mathrm{mean}_t\|d_t\|\). On the same eligible windows, subtract \(\min(\lambda,b/s)d_t\) from the corrected baseline when \(s>\tau\), with \(b,\lambda,\tau\) chosen by inner gain. The cap decouples step length from confidence. The longitudinal restriction is my approximation to the shared axis suggested by the sign-flip and rotation placebos.

I predict **+5 mm over C-med**, roughly 45% coverage at 11 mm per action. Comparing S only with CG(F0) overstates its observed lead over the strongest Section 3 one-forward arm by 0.82 mm because \(7.62-2.52=5.10\). On held-out days a paired lower bound above Δ for S minus the capped correction would establish a material benefit from the passes over this comparator. A paired upper bound below Δ, with the correction itself materially beneficial, would show one pass suffices to within Δ.

## 5. Why additional features lower S

I favour a change in **which residual directions the fit predicts accurately**. The extra native-mode features help predict large corrections in a minority of windows. Squared-error fitting rewards that improvement, while S needs the ordering of the best attainable moves across many windows. Adding columns under a single ridge penalty also gives no guarantee of retaining the F0 ordering. From F0 to F1, C gains 0.86 mm and CG’s gain per action rises from 14.4 to 30.3 mm as coverage falls. From F1 to F3, C actually loses 0.20 mm. S coverage *rises* from 40% to 49% over that step while gain per action falls from 13.5 to 7.9 mm.

I would measure mean **directional selection regret** on identical eligible windows. For each window, subtract from the realised best-swap gain the realised gain of the swap maximising \(-\mathrm{mean}_t\,u_t\cdot\delta_{a,t}\), before gating. Increasing regret from F0 through F3 would confirm deterioration of the ordering that matters at the top of the menu.

## 6. Next steps and the paper

**(a) Ranked by information per cost**

1. Replay the capped comparator against stored S(F0) decisions. A gain within Δ of S would move me toward a one-forward explanation of most of the benefit.
2. Replay S with 58 uniformly sampled swaps plus the native pass. Retaining less than 6.10 mm would overturn my slight preference for a reduced budget.
3. Exchange whole swap menus between speed-matched windows, applying donor displacements to the recipient baseline. Retaining at least 80% of S’s gain would move me toward shared geometry as a sufficient explanation.
4. Run frozen S and the capped correction on new days. A paired lower bound above Δ for their difference would make the extra passes part of the paper’s positive claim.

**(b)** The strongest contribution is a quantitative separation of hindsight opportunity from usable gain. Wrong-window truth preserves roughly four-fifths of both oracle gains, yet tuning F0 for selection raises realised gain from 0.05 to 7.62 mm over C-med. The grid also changed, so the 7.57 mm improvement belongs to the repaired procedure as a whole. The single most consequential result would be a held-out material lead for S over the capped one-forward correction.

**(c)** My held-out probabilities are **85%** for S clearing Δ over C-med and **35%** for clearing it over the best one-forward correction. My comparator forecast leaves a 2.62 mm gap. I give **55%** to retaining 80% of S’s gain at 59 passes. Sampling 58 of 434 swaps hits a unique optimum only 13% of the time, but hits at least one of 12 near-equivalent moves about 82% of the time. Their multiplicity is unknown. I give the pre-specified unfitted correction **30%** to clear Δ. Its 2.68 mm estimate is 0.51 mm short, and only one seed clears the threshold.
