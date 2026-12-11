## 1. What the extra passes add

S − N6 estimates the difference between two complete policies. On these 40 development days, S led N6, the post hoc winner of six one-forward arms, by 2.50 mm [0.63, 4.37]. The band supports a positive difference and spans the materiality threshold Δ = 3.185 mm (state B).

E1 better estimates the incremental value of giving the tested second stage access to the window’s own swaps. Its one-forward fallback T1 edged N6 by 0.15 mm [−1.18, 1.49]. Using the rounded contrasts, E1 = (T2 − S) + (S − N6) − (T1 − N6) = −0.98 + 2.50 − 0.15 = 1.37 mm, consistent with the reported 1.36. The E1 band [−0.03, 2.76] includes zero and ends below Δ (state D). The direct T2 − N6 band [−0.54, 3.57] still spans Δ. The upward overclaim is that the extra passes have an established material premium. The downward overclaim is that own swaps are worthless. E1 was prespecified after seeing S and tested on the same days. A held-out E1 in state A would change my assessment of the added stage.

## 2. Why T2 came in below S

My explanation for the −0.98 mm point difference is that T2’s stricter gate passed up profitable S actions. T2 chose a cutoff of 48–243 mm in 12 of 15 cells and fired its own-swap stage on 17.0% of windows. S chose a cutoff of about 34 mm or less in 14 of 15 cells. Mode c can reproduce S on a firing window. When T2 falls back, it returns T1. If windows where S acts and T2 falls back account for at most half of S’s lead (0.98/2 = 0.49 mm under the study weights), I would reject this explanation.

The paired band [−3.25, 1.28] leaves the ordering uncertain. For a fixed combination that takes S whenever S acts and N6 otherwise, my forecast is a tie, **0.0 mm over S**. Its advantage would equal N6’s unreported net contribution on S’s abstentions.

## 3. Mechanism of the one-forward gain

I favor the account that r̂ supplies a usable direction with a separately calibrated step. At identical lengths on identical windows, N6 − M1 was −0.27 mm [−0.82, 0.29]. One sign along the speed-decile axis sufficed to choose a direction on that gate. Whether the remaining components add independent information, or r̂’s magnitude can set a useful step, remains open. N1 used M1’s direction and gained +2.09 versus M1’s +5.38. Its global step and 10.7% coverage leave the effects of changing the length and the gate confounded. M2 fell to −6.74 despite firing about as often as N6 (56.5% versus 55.1%). Donor parity on fresh days would challenge this evidence for window-specific matching, which can affect both sign and gate membership. Although 33 of 40 days were positive, the best 67 of 2,206 nonzero windows carried 4.85/5.12 ≈ 94.7% of the net gain. Zeroing them left +0.264 mm. I expect the +5.1 to shrink markedly if large wins become rarer. A held-out gain still above Δ after the same deletion would weaken that concern.

## 4. The one-forward rule to carry forward

I would keep **N6**. For speed decile k, learn the first right singular direction vₖ of the uncentred training residuals, scaled to g(vₖ) = 1, and their median size mₖ = median g(r). Fit the residual ridge on the 36 one-forward features. Compute z = ⟨r̂, vₖ⟩. When |z| > τ, subtract κ mₖ sign(z) vₖ from the C-med prediction. Otherwise use C-med. Tune the ridge penalty α, step fraction κ and gate threshold τ by vehicle-day cross-validation within the training data, then freeze them.

N6 already needs vₖ for the gate. A held-out M1 − N6 in state A would justify using the full direction. I would keep the fitted rule and repeat the 3% deletion as a sensitivity check. Identifying those 67 wins required their realized outcomes.

## 5. The next test

Stop development-set experimentation after roughly 21 analyses on 40 days. Run exactly **C-med, N6, M1, S, T1 and T2** on untouched vehicle-days. Freeze all fits, tuning choices and the development-only donor library before revealing labels. Use the three-seed average and the same window-to-recording-to-day weighting.

The sole primary endpoint would be **E1 = T2’s mean gain minus the larger of T1’s and N6’s mean gains**. Compute it from the paired arm means in each day-bootstrap draw and retain the nominal 98.75% band. State A would support paying for the extra stage at the stated materiality threshold. In C or D the upper band falls below Δ. In B or E materiality remains unresolved.

## 6. Claims for the paper

- **Constructive claim.** On these 40 days, N6 reduced ego Top-1 ADE by 5.12 mm [2.44, 7.80] beyond C-med with one forward pass. That is 5.12/7.62 ≈ 67% of S’s point gain over the same baseline.
- **Negative claim.** For the prespecified own-swap stage over the stronger of T1 and N6, even the nominal upper band fell short of materiality by 3.185 − 2.76 = 0.425 mm. Neither library-size flag fired, with 16 donors chosen in 5 of 15 cells and a gain of just 5.49 − 5.41 = 0.08 mm from 16 versus four donors.
- **Overreach.** Claiming that 2.76 mm caps what any own-swap policy could add on new days would turn one fitted policy’s development-set band into a universal bound.

## 7. Probabilities

These are subjective forecasts of the observed states. For the held-out test I assume roughly 40 comparably sampled vehicle-days. At the observed S − N6 upper half-width, an upper bound below Δ would require a point below 3.185 − (4.37 − 2.50) = 1.315 mm.

| (a) Held-out event | Probability |
|---|---:|
| N6 − C-med in A | 78% |
| M1 − C-med in A | 80% |
| S − N6 in A | 20% |
| S − N6 with upper bound below Δ | 24% |
| S − C-med in A | 93% |

For Waymo I use its own 1% threshold and 98.33% scenario-level bands. My starting points are the development gains as fractions of native error. For N6, S and S − N6, respectively, (5.12, 7.62, 2.50)/318 ≈ (1.61%, 2.40%, 0.79%). I allow more uncertainty about those gain sizes after retraining on a second dataset.

| (b) Waymo event | Probability |
|---|---:|
| S − N6 in A | 18% |
| S − N6 in C or D | 50% |
| S − N6 in any other state | 32% |
| N6 − baseline in A | 55% |
| S − baseline in A | 72% |
