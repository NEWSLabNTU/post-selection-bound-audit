**Summary.** Compare the stored real result with 19 zero-level draws that differ only in the permutation, and report it as a position among 20 arrangements on three named statistics, with no p-value. Check the real side with one identity-arrangement run; do not replace it.

## 1. What the reading compares

**What the zero level is.** The permutation keeps each window's set of gains, so window-level features (the 18 context columns [C011]) can still predict a window's gain level and spread. It removes only which agent and candidate a gain belongs to, plus persistence over time (§1). It is therefore not a no-signal level and need not be centred on 0. (Basis: derived from §1 and C011.)

**Statistics**, for G_direct and P_del, per system and as the three-system mean [C006]:
- **U**, the registered quantity [C020]. It is noisy: the top 1% of windows carry 81% of its positive part [C072].
- **Within-window rank correlation of scores with gains** [C076]. This is the sharper statistic for action identity. (General knowledge.)
- **Action count and mean realised gain on acted windows** [C067, C074]. The real acted mean is −45.7 mm, against about −1.6 mm for a random swap per swappable window [C061, C001]. The zero level shows whether that comes from which windows are acted on, which the permutation keeps. (Derived.)

**Two free checks.** R_swap must reproduce −1.327 mm on every permuted table, because window means are unchanged. Forced-action U needs no extra fit [C019] and should scatter around that value; the real value was −2.07 [C080]. (Derived.)

**Form.** List every draw with minimum, median and maximum, and give the real value's position as "k of 20". Do not give a p-value or write "significant"; this extends C103–C105 by my judgement, since they were written for the held-out measurement.

| Outcome | May write | May not write |
|---|---|---|
| Real inside the draws | Scrambling action identity left the output where it was; planted signals were recovered from level L | Gains are unlearnable [C097]; "equivalent" or "noise" [C060] |
| Real below every draw | The observation as "1 of 20"; structure removed by the permutation worked against the fit | Which structure (identity or persistence); "systematically harmful" |
| Real above every draw, still below Delta | Some arrangement-dependent structure was used; the positive control still failed [C061] | "Learned"; any reopening of the result [C106] |
| Draw range of about Delta or more, or a zero draw above Delta | Ladder statements only for levels clear of that spread | Recovery at low levels from a single draw |

## 2. Stored result or new run

Use the stored result as the real side. It is the registered number the paper reports [C106], and a second real number would create a choice between two.

- **What the stored result assumes.** The fit, selection and evaluation code, the platform and the settings are unchanged. The record supports this for G_direct only, on the same machine and code [Z06]; P_del is covered only by design [Z08, Z09].
- **What a new run assumes.** A rerun is tolerable under C107–C108 and its output would be read. That risks looking like a retry.
- **Recommended check.** Run the identity arrangement once through the control's code path for both policies. The addendum states its reason as a reproducibility check [C108, C109]. Fix the rule in advance: if its action and selection files are byte-identical to the stored ones, the stored result stands; if not, disclose the mismatch and use the new run for this reading only, with the registered result unchanged.
- **Cost.** About 1.6 to 4.4 h, from 4,097 + 1,608 s with and without the 2.777 factor (§2).

## 3. Number of draws

Run 19 for both policies, with the two planned draws as the first two. The number depends on the answer to question 1.

**Derivation.** With n draws the real arrangement is one of n+1. Under the hypothesis that the within-window arrangement does not matter to the pipeline, each position has chance 1/(n+1). (General knowledge: permutation argument.)

| n | Chance of the lowest (or highest) position | Spread (SD) known to about | Supports |
|---|---|---|---|
| 2 | 1 in 3 | not estimable | two values only |
| 5 | 1 in 6 | ±35% | a rough range |
| 9 | 1 in 10 | ±25% | a range; weak position |
| 19 | 1 in 20 | ±17% | a position and a spread |

Matching the registered 98.75% band level would need 159 draws, which is out of reach.

**Extra cost over the plan** (§2 figures; lower end at the synthetic rate, upper end with the 2.777 factor):
- G_direct, 17 more sets: 19 to 54 h.
- P_del, 18 more sets: 8 to 22 h.
- For comparison, the present plan is 14 to 40 h.

The upper rate is consistent with C085–C086: 168 fits in about 5 h, if diagnostic fits cost the same as main fits. If the budget forces a cut, use 9 and say "1 in 10".

## 4. Sources of variation

- **Vary only the permutation draw.**
- **Folds:** hold them fixed; they are a deterministic hash [C009].
- **Fit randomness:** use the same listed seeds as the real run in every zero-level run [Z07, Z08]. Given Z06, differences among runs then come from the label table alone, and the position reading is valid conditional on those seeds. (General knowledge.)
- **Scope gap:** Z06 does not cover P_del or a changed machine. The identity run in question 2 covers P_del; run everything on the first run's machine and device [Z10] and record it.
- **Limit to state:** the reading says nothing about how the real result would move under another fit seed. Do not rerun the real labels with other seeds [C106].

## 5. Draws at planted levels and staging

Add no draws at every level. Assuming the U spread is similar at planted levels, the 19 zero-level draws give a yardstick; the planned second draw at 4 Delta checks that assumption. (Conjecture.)

Add one rule fixed in advance: the lowest level recovered in draw 1 and the level below it are also run on draws 2 and 3. Write "recovered" only if all three agree, otherwise "mixed". Three is a cost choice, not a derivation.

Staging is acceptable if these are fixed first:
- the seed list and its order;
- the permitted totals (19 or 9);
- a trigger that uses only measured wall-clock per set, never U;
- that every completed draw is reported and a failed fit makes the reading incomplete [C020];
- that the reading is made once, at the end.

## 6. Missing facts and lean

**Missing:**
- Whether the first run's machine, device and driver are still available and unchanged.
- Whether the control changes any code beyond the label entry.
- The compute budget or deadline.
- The count of one-candidate windows.
- How permutation seeds are generated.
- Whether the rank-correlation table is produced in every run.
- The full wording of Z02.

**Lean:**
- "A permutation cuts the link between features and gains" overstates; the window-level link survives.
- "Seeds (permutation draws)" presupposes the answer to question 4.
- The two planned draws and the cost figures, given without a budget, anchor a small number.
- The long repeatability record leans mildly toward the stored result; its scope is stated fairly.