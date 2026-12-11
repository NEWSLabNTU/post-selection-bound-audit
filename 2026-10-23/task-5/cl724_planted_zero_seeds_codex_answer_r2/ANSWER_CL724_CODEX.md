# CL724 — Real utility against the zero-level arrangements

## 1. What should the paper compare?

For G_direct and P_del separately, compare the stored real three-system mean nested out-of-fold utility U with the same quantity from each zero-level arrangement. Retain abstentions, ineligible-window zeros and the registered window, recording and vehicle-day weights. Each arrangement contributes one three-system mean. Show the individual systems alongside it. Give the real value, all draw values, the real-minus-mean-zero difference in mm, and counts of draws strictly below, tied with and above real. Use full precision for ties. Report the Monte Carlo standard error of the mean difference as the across-draw standard deviation divided by the square root of the draw count, conditional on the archived real value and fixed data. The registered day bands answer a separate question. [Supplement §§1–2; r7 C001–C006, C009–C016, C021; general statistics.]

If real exceeds every draw, the paper can say exactly that and give the margin above the largest. Below every draw supports the converse. Inside the range, report its position and difference in mm; equality with an endpoint deserves an explicit tie count. A predominantly abstaining policy can produce ties for an informative reason, so show action rates. Report disagreements across policies or systems individually. An advantage over permuted gains can coexist with negative real utility. The permutation retains window means and changes temporal persistence; these comparisons establish neither feature irrelevance nor a causal explanation of any advantage. The first-round positive-control result stands. [Supplement §§1–2; r7 C020, C061, C067, C077, C094–C100; general statistical interpretation.]

## 2. Which real run?

Use the stored first-round values, approximately −1.577 mm for G_direct and −1.006 mm for P_del. This directly answers where the utilities actually reported fall among the zero-level readings. It assumes comparable action keys, features, folds, fitting, selection, scoring and numerical environment, with the intended label rearrangement as the experimental change. Establish comparability from provenance before interpreting the difference. [Supplement §2; r7 C009–C018, C061.]

A contemporary unpermuted run would supply a matched reference if the platform or pipeline materially changed. It would answer how the *current* pipeline fares on the two label assignments. If needed, document the discrepancy, obtain specific authorization for the identity run, retain the archived result, and report any shift between the two real readings. The agreed route for the permuted tables still requires its addendum, reason, new unlock and disclosure. Agreement in principle does not itself grant an additional real rerun. [Supplement §§1–3; r7 C106–C110; design judgment.]

## 3. How many arrangements?

I recommend **25 independent zero-level draws for each policy**, using the same 25 arrangements for both. My design target is enough precision to describe where real sits in broad quarters of the draw distribution. For the fraction below real, each draw contributes one indicator. Its Monte Carlo standard error is at most 1/(2√B), for any unknown probability. Choosing 0.10 as the tolerable standard error, less than half a quarter, gives B ≥ 25. This is a descriptive precision choice; positions near quarter boundaries remain uncertain. The same bound applies to the fraction strictly above real with ties. Precision of the mean difference in mm depends on the unknown utility spread. [Supplement §§1–2; general Monte Carlo statistics.]

Two draws show whether two arrangements give different answers; their worst-case fraction standard error is 0.354. Ten give 0.158. Neither the real day-band widths nor reduced-budget Gaussian results estimate permutation spread. Relative to the agreed counts, 25 requires 23 additional G_direct sets and 24 P_del sets, approximately 36.9 extra serial hours at synthetic-run timings. Applying the recorded whole-run slowdown gives about 102 extra hours as a planning scenario. A tail-probability claim or a specified mm precision would require a different derivation. [Supplement §2, Z03–Z04; r7 C032, C045–C050; general statistics.]

## 4. What varies?

Vary only the window-wise permutation draw. Share each draw across systems and its row map with deletion. Hold folds, per-fit random streams and training settings fixed. Refit and repeat nested selection on every rearranged table; the selected budget, threshold and actions may change. The 12 byte-identical G_direct comparisons support conditional repeatability of action and selection files on the recorded platform. P_del lacks that replay evidence. Preserve its recorded seeds and disclose the uncertainty. New fit seeds would mix optimisation variation into the permutation contrast. [Supplement §§1–2, Z05–Z09; r7 C009–C018; general experimental design.]

## 5. Planted levels and staging

Retain the agreed second paired G_direct draw at zero and 4Δ. Additional zero draws serve the real-versus-zero reading; they supply no recovery frequency for positive levels. Score planted recovery using the corresponding arrangement’s zero-fit actions. Staging is acceptable with draw identities, policy coverage, total count and handling of interrupted fits fixed before any zero-level utilities are inspected. Report an incomplete series with its achieved count and precision if resources run out. [Supplement §§1–3; general statistical reasoning.]

## 6. Framing and missing facts

“Zero level” means zero added signal; expected utility can differ from zero. “Separated” invites a formal test, although exchangeability of the observed arrangement under these permutations is unestablished. Missing facts are the affordable serial budget, current platform and code comparability, P_del repeatability, across-draw spread, and the owner’s desired precision in mm or rank fraction. These determine whether the proposed descriptive target is affordable and sufficient. [Supplement §§1–3; general statistics and design judgment.]
