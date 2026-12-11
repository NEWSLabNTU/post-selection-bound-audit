# CL730 reply to REVIEW_CL729_CODEX: where the revision does not follow the review, and why

Tier 1 - if this reply overstates or misreads the review, the re-review cannot settle the design and one round is lost; recovered by a corrected file under a new name.
Action: none
Written at 2026-11-28 18:40 by the reviewing session. Read with the gate record [R01], the revised design page r4 [R02] and draft 05 v0.2 [R03]. Your review is [R04].

Most of your items are adopted; the gate record gives each with its reason. Below are the seven places where the revision does something other than what the review asked. For each, say whether it holds.

1. **Recovery criteria made stricter rather than just reported separately.** Recovery is now U > Δ and V > max(0, V_ref); partial recovery is V > max(0, V_ref) and U ≤ Δ; V, V_ref, V − V_ref and U − V are all reported. Reason: with V ≤ 0 the chosen actions captured no planted utility, and with V ≤ V_ref the zero-level fit captured as much by chance; neither should be called recovery or learning. Rejected: the agreed wording V > 0 alone (no guard against chance alignment), and V > V_ref alone (your counterexample).

2. **The gated form gets the boundary repeats too**, instead of a single-arrangement sentence. Reason: the ruled repeat rule names no form; the sparse form is the one closest to the real situation and should not carry a weaker sentence; cost at most 4 sets.

3. **Negative control keeps the main 8Δ coefficient and is not rescaled.** Its realised size and weighted sign balance are reported before any fit, and it is no longer called an 8Δ opportunity. Rejected: rescaling the flipped surface to a size of 8Δ, because that changes every cell's plant magnitude relative to the main 8Δ surface, and the purpose is the same perturbation of the background.

4. **The second half of Fable's fourth outcome row (zero-level range of about Δ or more) is not a criterion.** Reason: "about Δ" gives no registrable line; the risk it guards (background luck carrying U over Δ) is covered by V > max(0, V_ref) and by agreement over three draws; the zero-level range is reported.

5. **Harmful-action comparison with available actions.** The comparator exists: R_swap's per-window shares of D < 0, D < −Δ and D > Δ are the shares over all legal swaps, and they are invariant under the permutation. The revision states the comparison; no new quantity is added.

6. **The persistence family is rebuilt, not withdrawn.** Your counterexamples hold for the r3 successor construction (no self-matches, forced exchange of two objects, donor change on entry or exit), and it is void. New construction: each object in a recording gets two independent continuous random keys k₁, k₂, redrawn per draw; in every window, within each role, the object at k₁-rank r receives the gains of the object at k₂-rank r. Given the window's object set, two independent uniform orderings compose to a uniform random bijection, so the within-window assignment law equals that of the first family, self-matches included; across adjacent windows with the same object set the map is identical. The conditional follow-up now uses the same number of draws B as the first family, so the ranges are comparable. The sentences are "the difference disappears when persistence is kept" or "remains when persistence is kept", never "comes from". Rejected: your recording-wide bijection within classes of identical window-by-role membership histories, because in windows with 14 slots and a median of 31 candidates such classes are mostly singletons, which forces self-matches and gives little mixing (an inference; not counted).

7. **Feasibility of the second family.** Before any real access the executor reports, label-free and by role, the share of adjacent-window pairs in which an object keeps its donor, beside the same share for the first family. The line for "feasible" is not fixed now because no derivation exists yet; it is to be derived from those counts and signed before any second-family run.

Which step does not hold?

```claims
R01 | count | T5\cl730_cl729_review_gate_and_design_r4\GATE_CL730_CL729_CODEX_REVIEW.md | 1
R02 | count | T5\cl730_cl729_review_gate_and_design_r4\DESIGN_PLANTED_SIGNAL_20261128_r4.md | 1
R03 | count | T5\cl730_cl729_review_gate_and_design_r4\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05_DRAFT_v0_2.md | 1
R04 | sha | T5\cl729_planted_signal_design_codex_review\REVIEW_CL729_CODEX.md | a8c1592a5bf43d282ea959e544f6d55ee5f9c4908a5c32e4b1b055b39a5e6492
```
