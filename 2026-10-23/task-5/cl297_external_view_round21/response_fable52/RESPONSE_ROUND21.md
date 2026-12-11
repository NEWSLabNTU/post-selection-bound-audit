## 1. What is and is not established

**Established on this development set:**
- A one-forward rule gets most of the gain: N6 = +5.12 [2.44, 7.80], and 5.12 ÷ 7.62 = 67% of S.
- A library of other windows' swaps adds nothing to N6: E2 = +0.15 [−1.18, 1.49], with K = 1, 4, 16 giving 5.33, 5.41, 5.49. So S_donor's +4.38 came from r̂, not from swap content.
- Every contrast of own swaps against one forward is positive but below Δ at the point: +1.36, +1.52, +2.35, +2.50.

**Not established:**
- That own swaps add a material amount: no contrast reaches state A.
- That they add nothing: S − N6 has l = 0.63, and E1 is positive in all three seeds (which share the same data, so this is not triple evidence).
- The size of the increment, anywhere within roughly 1–3 mm.

**Reconciliation.** The two numbers differ by an exact identity: S − N6 = (S − T2) + (T2 − T1) + (T1 − N6) = 0.98 + 1.36 + 0.15 = 2.49. The whole gap is T2's shortfall against S, whose band contains 0, and the two bands overlap on [0.63, 2.76].

- **S − N6** is the better estimate of what the best swap method buys over the best one-forward method. N6 was picked best-of-six after the fact, which biases this contrast down if anything.
- **E1** is the better estimate of the marginal value of one specific stacked stage (rule R on frozen N6 plus library, greedily tuned). It is a lower-bound-type estimate of what swaps add, because T2 does not even reach S.

My number for the own-swap increment is about +2 mm (range 1–3). That is about 0.6% of native error, below Δ, for about 434 extra passes.

**Overclaims.**
- Upward: "State B, so the swap passes add 2.5 mm", or "E1 misses zero by 0.03, so it is confirmed". The registered primary endpoint is state D and should be reported as such.
- Downward: "State D, so a material swap gain is excluded." E1's u = 2.76 < Δ holds only for the T2 construct. S − N6 has u = 4.37, S − T1 has u = 4.87, and even T2 − N6 is state E (u = 3.57).

## 2. Why T2 is below S

**Most likely explanation.** N6 and S spend the same signal (r̂) on largely the same windows, so they are substitutes. Tuned for marginal gain over a frozen N6, the own-swap stage retreats to a high threshold. T2 is therefore mostly N6 with occasional swaps, not S plus N6. The −0.98 [−3.25, 1.28] is that structure plus greedy-tuning noise, not a real deficit.

**The fact pointing to it.** T2 chose τ of 48–243 mm in 12 of 15 cells and fires on 17.0% of windows; S chose τ of about 2–34 and acts on 53.2%. The stage earns 1.36 ÷ 0.170 ≈ 8 mm per fired window and leaves the rest of S's windows to N6. Supporting signs of tuning noise: λ flips between seeds, and the band widens from 5.4 (N6) to 8.75 (T2).

**A differently built combination.** I would not expect one to exceed S meaningfully. Total action rises only from 55.1% to 59.5% when the stages are added, so the gates overlap. The windows N6 would add where S abstains come from the bulk, which nets only +0.26 in total. My number is S + 0.3, about +7.9 over C-med, with about a 10% chance of beating S by 1 mm or more on new data.

## 3. Mechanism of the one-forward gain

On about half the windows, the rule moves the prediction by a fixed fraction (0.3–0.5) of the speed decile's typical residual, on the side r̂ indicates.

- **The information is window-specific and is essentially a side plus a gate.** With a donor's r̂ the same steps lose 6.74. That is a swing of 11.86 ÷ 0.56 ≈ 21 mm per acted window.
- **The 50.1% win rate is consistent with good sign accuracy.** A right-sign step overshoots small residuals (frequent small losses) and earns close to the full step on large aligned residuals (rare large wins). Hence 67 windows carry 4.85 ÷ 5.12 = 95% of the gain.
- **Supported account: "usable direction, not usable step".** Step length taken from r̂ (CG, +1.70) or a single global step (N1, +2.09, stuck at the grid end) fails. A step scaled to the speed decile works with either direction (N6 5.12, M1 5.38).
- **Demoted account: "one sign along a population axis".** The axis is unnecessary. But r̂'s full direction adds at most 0.82 over the sign, so there is no evidence that r̂ carries more than a side.
- **Fragility.** The gain is robust across days: 33 of 40 are positive, and 0.88 × 5.12 = 4.5 remains without the two largest days. It is fragile to tail and speed composition: deciles 7–10 give 1.63 + 0.79 + 1.05 + 0.53 = 4.00, or 78%, and deciles 1–3 give about 0. It is also fragile to signal loss: −6.74 + f × 11.86 = 0 at f = 0.57, so with the gate fixed the rule must keep about 57% of its sign information just to break even.

I expect about +4.3 on new days of this dataset, not +5.1.

## 4. The rule to carry forward

- **Direction:** unit r̂, that is r̂ ÷ g(r̂).
- **Step:** κ·m_k, with κ in {0.3, 0.5}.
- **Gate:** |⟨r̂, v_k⟩| > τ.
- **Tuned:** α, κ and τ by the existing nested procedure, nothing else.

In practice I would keep N6 exactly as fitted as the registered primary. M1 inherits N6's gate and κ, differs by −0.27 [−0.82, 0.29], and switching to it now would be a seventh post-hoc pick. M1 becomes the pre-specified secondary and changes the description, not the rule: "a speed-scaled fixed-fraction step on the side r̂ indicates".

On tail dependence, the concentration is mostly a property of the loss: gains can only be large where residuals are large. What can be reduced is exposure on the break-even bulk, which is 97% of windows netting +0.26 and turns into a loss if the signal fades. The one change I would make is to choose τ by a one-standard-error rule toward abstention. I would register it as a secondary arm, not validate it on these 40 days.

## 5. Stop or continue

Stop. The open quantities (S − N6 at 1.4 versus 2.5, N6 versus M1 at 0.27, a combination versus S at about 0.3) are all smaller than the 0.6–2.3 mm band half-widths that 40 days give. After 21 analyses, each further one adds selection, not information.

**One-shot held-out test**, everything refit once on all 40 days by the existing procedure and frozen:
- **Arms:** C-med, N6, S, M1 (secondary), M2 (negative control). No T1, T2 or libraries.
- **Primary endpoint:** N6 − C-med, three-seed average, state A required.
- **Single key secondary:** S − N6, read as A = swaps materially better, C or D = one forward suffices, B or E = undetermined.
- **Predictions:** N6 − C-med about +4.3; S − N6 about +2.4, most likely state B.

## 6. The paper

- **Constructive claim.** On the development set, a one-forward correction (a speed-scaled step on the side given by a ridge residual prediction) adds +5.12 [2.44, 7.80] mm beyond the speed-median baseline. That is 67% of what selecting among about 435 swap passes achieves, and it depends on window-specific information (donor control −6.74).
- **Negative claim.** Neither a library of other windows' swaps (+0.15 [−1.18, 1.49]) nor the window's own swaps stacked on the one-forward rule (+1.36 [−0.03, 2.76], pre-registered state D) gave a material addition. S's direct advantage of +2.50 [0.63, 4.37] is below the materiality threshold at the point.
- **Overreach.** "Swap passes carry no information beyond one forward pass", and equally "swaps give a confirmed +2.5 mm". Any generalisation claim is also overreach: this is one development set, and N6 is best-of-six.

## 7. Probabilities

**(a) Held-out days**, assuming about 40 of them. Standard errors are band width ÷ (2 × 2.5).

| Event | Probability | Arithmetic |
|---|---|---|
| N6 − C-med in state A | 0.65 | SE 1.07, centre 4.4, predictive SD 1.51, Φ(0.80) = 0.79, discounted for heavy tails |
| M1 − C-med in state A | 0.66 | near-perfectly correlated with N6 |
| S − N6 in state A | 0.22 | SE 0.75, centre 2.4, predictive SD 1.06, 1 − Φ(0.74) = 0.23 |
| S − N6 with u < Δ | 0.15 | needs p < 3.185 − 1.87 = 1.31, Φ(−1.03) = 0.15 |
| S − C-med in state A | 0.90 | SE 1.15, centre 7.0, predictive SD 1.63, Φ(2.34) = 0.99, discounted |

**(b) Waymo.** In units of native error, the development effects are N6 1.61%, S 2.40% and S − N6 0.79%, against Δ = 1%. Scenario-level bands on about 5,900 windows will be tight, so the point value decides the state. A model evaluated in-distribution probably leaves less predictable residual, so I shrink the effects.

- S − N6: state A 0.12; C or D 0.55; anything else 0.33.
- N6 − baseline in state A: 0.40.
- S − baseline in state A: 0.50.