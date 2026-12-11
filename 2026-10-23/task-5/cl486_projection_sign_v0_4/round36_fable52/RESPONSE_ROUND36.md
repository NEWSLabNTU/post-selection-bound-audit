# Round 36 answers: window-specificity criterion

## Q1. Statistic

**Choice.** (b): a criterion on both the "> 0" and the "< 0" contrasts.

**Wording.** "Per seed, on donor-supported actions with |D| > 1 mm: J⁺ = TPR_d − FPR_d (J_donor as defined) and J⁻ = [share of g_donor < 0 on losses] − [share of g_donor < 0 on gains] = J⁺ + Z_d,gain − Z_d,loss. The criterion applies to both. Z_d,gain, Z_d,loss, TPR_d and FPR_d are reported. J_own is computed on the same actions."

**Reasons.**
- The sentence is about sign information, and L and J_own are sign statistics at threshold 0, so the donor statistic should be too.
- J⁻ closes the reviewer's hole: in the all-zero-gains, all-negative-losses example, J⁺ = 0 but J⁻ = 1.
- With no exact zeros, J⁻ = J⁺, so the history and the section 4.5 ranges carry over unchanged.
- Not (c): the gate already forces J_own ≥ L ≥ 0.80, so a ratio adds only a noisy denominator.
- Not (d): AUC measures ranking across windows of very different displacement scale, which is a different claim from the sentence.

**Strongest objection.** Two statistics give two chances to fail. Reply: they are identical unless zeros occur, and when zeros occur the second is exactly the check that is needed.

## Q2. Line

**Choice.** An absolute band of ±0.10, applied to a 95% interval rather than the point estimate, with three registered outcomes.

**Wording.** "For each seed, compute 95% percentile cluster-bootstrap intervals for J⁺ and J⁻ (2,000 resamples of windows, donor draws held fixed, RNG seed frozen).
- Pass: both intervals lie inside [−0.10, +0.10] at every seed. Sentence E is written with 'little sign information'.
- Fail: at any seed, either interval lies wholly outside the band. The sentence written is 'the donor projection carried sign information (values); specificity to the own direction is not supported'.
- Otherwise: values and intervals only, with no qualitative wording."

**Principle.** This is an equivalence test, so the line is a tolerance on effect size and needs an anchor outside the development data. I would use two:
- **Relative to own.** Sentence E exists only where J_own ≥ 0.80, so 0.10 guarantees that the donor carries at most one-eighth of the own-direction separation.
- **Relative to chance.** At balanced classes, 0.10 means donor sign agreement of at most 55%, against 50% for a coin and about 96% for the own direction.

This is a reading of an inherited number, not an independent derivation, and the paper should say so. Reporting the intervals lets a reader apply 0.05 or 0.15 instead.

**Why the alternatives are worse.**
- **0.05:** the development values reach 0.046, and with SE of 0.01–0.02 the outcome would be decided by noise.
- **Point estimate only:** confirmation sites may be far from 50/50, and a small loss class makes FPR_d much noisier than in development.
- **No line:** a registered replication should be able to fail. The quantitative-only sentence survives as the middle outcome.

**Strongest objection.** One-eighth is a rationalisation of 0.10. Reply: partly true and disclosed. The alternative is to move the number after seeing the development ranges, which is worse.

## Q3. Disclosure

**Choice.** Disclose fully. Knowing the ranges does change what is defensible.

**Wording.** "The tolerance of 0.10 was fixed after development values of J_donor were known to lie in 0.005–0.046 across seeds. It originated as a transfer of an earlier 0.05 agreement tolerance that reviewers had shown to be mis-benchmarked. Development results are therefore not counted as tests of the criterion. Only the confirmation sites, each read once from the frozen registration, are."

**What it changes.**
- The line cannot be called blind.
- A development "pass" is not evidence.
- Any line derived from the ranges is ruled out. That covers both "just above the development maximum" and tightening to 0.05 because the values look small.
- What remains defensible is a line with an external anchor, an interval rule, and a registered fail sentence, or else no line.
- Add the dates showing whether 0.10 was written down before or after the ranges were derived. If after, say so plainly.

**Strongest objection.** The line is known to be passable on development data, so it is not a real test. Reply: correct for development, which is why development is excluded. The confirmation sites differ in dataset and model, and both the fail and indeterminate branches are live there.

## Q4. Unequal seeds

**Choice.** Per-seed decision. The seed mean and range are reported in the sentence.

**Wording.** "The criterion must hold at every available seed at the site. The sentence reports the seed mean and the per-seed range."

**Reasons.**
- Each seed is a distinct trained model, and J is a property of that model. A mean of 0.02, 0.03 and 0.20 would pass at 0.083 while hiding a counterexample.
- "All must pass" is an intersection-union test, so it needs no multiplicity correction.
- Seeds share the same windows, so their sampling errors are strongly correlated. Averaging buys little noise reduction.
- Three seeds cannot estimate between-seed variance.
- The rule still works at a site with a single seed.

**Strongest objection.** One noisy seed sinks the sentence. Reply: with SE near 0.015, a seed leaves the band only if its estimate is around 0.07 or more. That is above anything in development and would be a finding worth reporting, not noise.

## Q5. Anything wrong

**Choice.** I found no algebra error. One ambiguity could make the criterion vacuous, and three smaller gaps need wording.

**Checks that hold.** D ≤ g; TPR_own = 1 on gains above 1 mm; J_own = L + Z_own,loss on a common action set; A − 0.5 = 0.5·J at q = 0.5 with no zeros; both reviewer counterexamples in 4.2; the zero example in 4.4.

**The ambiguity that matters: coordinate frame.** The packet does not say in which frame the donor direction is applied. If it is a world frame, a donor from another scene is effectively a random rotation. J_donor is then near 0 by construction, and the test cannot detect "forward deletions help". Sentence E would not support the section 3 claim. This does not change the statistic or the line, but it decides whether the sentence means anything.

**Smaller gaps.**
- **J_own is half identity.** TPR_own = 1 is guaranteed by convexity, so all the empirical content of J_own is L. Quote L and the donor TPR_d and FPR_d alongside the J values, so the comparison is not read as two equally empirical numbers.
- **Empty pools.** The empty-pool rule is stated only for the first version. It needs restating for this one.
- **SE.** The SE is assumed, not computed. The interval rule needs the bootstrap run on development data before freezing, and that should be disclosed.

**Wording to add.** "Donor directions are expressed in the target agent's heading-aligned frame at prediction time, paired frame by frame. The site is not evaluable if more than 1% of windows have an empty donor pool."

**Strongest objection.** In a heading-aligned frame, matched donors may share systematic error directions, so J_donor could rise. Reply: that is exactly the generic effect the criterion exists to detect.

## Summary

Per seed, in the heading-aligned frame, the 95% window-bootstrap intervals of both J⁺ and J⁻ must lie within ±0.10 at every seed for "little sign information"; an interval wholly outside at any seed triggers the registered negative sentence; anything else gets numbers only; the development-informed origin of 0.10 is disclosed.