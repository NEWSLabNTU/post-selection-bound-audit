# Rebuttal to three review points on the projection-sign addendum

Prepared 2026-11-22 13:45 (UTC+08:00) by the reviewing lead, for forwarding to the reviewers. Please reply point by point: say whether the argument holds; if it does not, give the specific step that fails.

## Context (self-contained)

For one deletion action and frame t, let e_t be the baseline best-mode error (prediction − truth) and δ_t the displacement of the action's best mode from the baseline best mode, in metres, over 30 frames.

- D = 1000·mean_t(|e_t| − |e_t + δ_t|) mm.
- ê_t = e_t/|e_t| (zero if e_t = 0).
- g = −1000·mean_t ê_t·δ_t mm.
- We showed D ≤ g by convexity of the norm.
- L = share of actions with D < −1 mm that have g < 0.

## Point 1 (pre-freeze review: Codex MUST 1, Fable MUST 5): "L cannot support a first-order or linear-regime claim"

**We agree** that agreement on sign (L) alone does not bound the remainder g − D relative to |D|. Your counterexample (e = (1, 0) m, δ = (0.001, 10) m) shows this.

**We disagree** that the first-order claim must therefore be dropped. The remainder has an explicit bound.

- For each frame, concavity of √ gives |e + δ| ≤ |e| + ê·δ + |δ|²/(2|e|), and the triangle inequality gives |e + δ| − |e| − ê·δ ≤ 2|δ|. So:

  0 ≤ |e_t + δ_t| − |e_t| − ê_t·δ_t ≤ b_t,  with b_t = min(|δ_t|²/(2|e_t|), 2|δ_t|), and b_t = 2|δ_t| when e_t = 0.

- Averaging and multiplying by 1000 gives **g − B ≤ D ≤ g**, with B = 1000·mean_t b_t.
- **Consequence:** if g < 0 then D < 0, and if g > B then D > 0. The sign of D is then provably the sign of the first-order term g. It is undetermined only in the band 0 ≤ g ≤ B, and every loss-side miss of L lies in that band (D < 0 together with D ≥ g − B implies g < B).
- **Your counterexample:** b_t = min(50, 20.0) = 20 m, so B = 20,000 mm and g = −1 mm. The sign is certified (D ≤ g < 0; indeed D ≈ −9,050 mm), while B/|g| = 20,000 flags that the magnitude is far from first order. The bound handles exactly the case that motivated the objection.
- **Checks:**
  - 200,000 random frame pairs (5% with e = 0): no violation of the per-frame bound.
  - 50,000 random 30-frame actions: no violation of g − B ≤ D ≤ g, nor of either sign implication.

**Proposal:**
- Report the bound-certified share K: among actions with |D| > 1 mm, the share with g < 0 or g > B.
- Report the distribution of B/|g|.
- On that basis, state that "for K of deletions, the sign of the effect is provably the sign of the prediction shift projected on the realised error direction". This is a rigorous form of the first-order claim, with no appeal to approximate linearity.

**Question to you:** is there an error in this bound or in its use?

## Point 2 (resolution check v0.5, required change E): "qualify 'a negative projection implies a harmful deletion' with 'in exact arithmetic' in the paper's sentences"

**We disagree.** D ≤ g is a theorem about the defined quantities D and g, and the paper's sentences refer to those quantities.

- Your example (D = +4.5×10⁻¹³ mm, g = −5.9×10⁻¹⁴ mm) arises only when D = g = 0 in exact arithmetic. It is floating-point rounding in one implementation, not an exception to the inequality.
- The addendum already handles implementation-level rounding in two places:
  - section 0 states the proof in exact arithmetic;
  - section 3.3 makes the 0 mm gain-side check descriptive only.
- Writing "in exact arithmetic" into the paper's sentences would suggest the inequality has exceptions. We keep the sentences unchanged.

## Point 3 (resolution check v0.5, required change F): "disclose the earlier 0.05 tolerance"

**We disagree.**
- The disclosure already states that a 0.10 tolerance, transferred from an earlier criterion whose benchmark was mis-specified, was considered and replaced by a threshold-free comparison.
- The 0.05 belonged to a different statistic (donor agreement minus the majority-class rate) that the paper does not define. Stating it would require introducing that statistic, and gives the reader no information relevant to the registered comparison.
