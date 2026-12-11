# CL159B — closing confirmation of policy-stage registration v0.3

Date: 2026-11-13 (Asia/Taipei). This is a closing document review in English. The 18:01/18:06 rulings are treated as settled; their design choices are not reopened. No research or analysis code was written or executed, no network or server was accessed, and no source file was modified. This confirmation is the only output file created.

## Files read and verified SHA-256

Each hash was computed and matched the supplied value before the file was read. The original review prompt's expected hash was obtained from the verified REVIEW_CL159.md inventory. The amendment was read in relevant excerpts; the other documents were read for this closing review.

| File read | Computed SHA-256 |
|---|---|
| `D:\Codex\2026-10-23\task-5\cl159_policy_registration_cross_review\PROMPT_CL159B_closing_confirmation.md` | `60aa351fc26d94133d699c77890ec8e3d3a3cf6751fbd02cedc00deaa32427aa` |
| `D:\Codex\2026-10-23\task-5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v0_3_FREEZE_CANDIDATE.md` | `ee8cd9600ab9779af269a748de6305c9d11c9b7491f0d82fae2c79d60eaeb9b4` |
| `D:\Codex\2026-10-23\task-5\cl156_policy_stage_registration\DISPOSITION_CL159.md` | `7758c608fd1c12173ad12e0b598512eccacb52a53eed0aa74495d8e692224d87` |
| `D:\Codex\2026-10-23\task-5\cl156_policy_stage_registration\RULINGS_2026-11-13_1801_1806_post_review.md` | `b9164603b4f6b8cf60190009320c133fb9bd31c255822fcd095121b4b2b8c87a` |
| `D:\Codex\2026-10-23\task-5\cl159_policy_registration_cross_review\REVIEW_CL159.md` | `49e8c3b019a3d8c3e3efc252047b801d0db7fb3aa9140f7716f8e1d3ba7e4397` |
| `D:\Codex\2026-10-23\task-5\cl159_policy_registration_cross_review\PROMPT_CL159_policy_registration_cross_review.md` | `adae007a8fb1728e09c0a88ba526b635692eac68a71da560fc079daefc45102f` |
| `D:\Codex\2026-10-23\task-5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md` | `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd` |
| `D:\Codex\2026-10-23\task-5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_ADDENDUM_01.md` | `7f8aeb9bd1519902ea5d4b4f8ef50aab18bbf718db987b44a7fd5a20507448c5` |

## C1. Disposition of the 27 findings

RESOLVED DIFFERENTLY denotes an accepted alternative that removes the operative defect under the settled rulings, rather than requiring the original review's proposed wording. Resolution here concerns the registration text; P2's subsequent feature regeneration, synthetic testing and code freeze remain mandatory before real-label joining.

| Finding | Status | Closing assessment |
|---|---|---|
| F1 | RESOLVED | The opening binds Addendum 3 with its full hash and preserves CL158's post hoc, nonconfirmatory status. |
| F2 | RESOLVED DIFFERENTLY | The approved last-two-valid-frames ego-speed fallback, including the inherited one-frame zero rule, removes the universal gate defect: R_swap has no additional gate, H_cv abstains when unscoreable, and only an invalid ego anchor stops feature preflight. |
| F3 | RESOLVED | P4 identifies the forced-action diagnostic as the 18:06 ruling's operationalization of v0.70, rather than claiming its scorer was already registered by the candidate matrix. |
| F4 | RESOLVED | The terminology section distinguishes evaluation and swap-eligible windows, retains all-structural-zero days, and limits NA to days without evaluation windows; P7 retains B11's policy scope. |
| F5 | RESOLVED | P3 specifies full-table float64 weighted population moments, global weight normalization, a stored constant-column mask applied to every input, clipping, dtype conversion and stopping on zero training mass. |
| F6 | RESOLVED DIFFERENTLY | P2.6 and P5 remove the unfixed-trajectory defect by requiring the remaining numerical details, including clipping, to be enumerated and SHA-bound in tested frozen code before any real-label join, while fixing the principal parameters, row order, snapshot timing and fit-seed mapping in the registration. |
| F7 | RESOLVED | P5 corrects the false equal-day-total claim, retains the hierarchical row-weight formula, requires global rather than within-day renormalization, and distinguishes the regression objective from maximizing U. |
| F8 | RESOLVED | P5 specifies 64 weighted window draws, all-action filtered BCE, 512 uniformly sampled ordered pairs, term-wise averaging and empty-term zeros; G_rank scores are dimensionless, excluded from MSE calibration, and remain exploratory. |
| F9 | RESOLVED | P6 defines S using finite scoreable training-side window scores, excludes unscoreable H_cv windows, fixes empty/singleton/tied-score handling and type-7 quantiles, and preserves all-window zero extension. |
| F10 | RESOLVED | P6 first forms the U_max tolerance set, then minimizes day-equal all-window action rate, T where applicable and original grid index, retaining duplicate thresholds and full-precision comparisons. |
| F11 | RESOLVED | P4 binds the diagnostic to each outer fold's selected G_direct standardizer, weights and T*, changing only the threshold; its B-line version reuses the final frozen G_direct. |
| F12 | RESOLVED DIFFERENTLY | P7 removes the expectation-versus-outcome defect by using exact expected gains and components, action-level event shares and expected-gain concentration, while omitting mixture quantiles as explicitly chosen by the user. |
| F13 | RESOLVED | P4 and P7 distinguish deletion and swap oracles, define deletion component applicability and theta ownership, set R_swap's expected F_excess to zero, and return NA for zero oracle denominators. |
| F14 | RESOLVED | P7 fixes conditional aggregation through retained windows, recordings and days, reports support counts, defines empty conditional quantities as NA, preserves full-population zeros, and matches numerator and oracle domains. |
| F15 | RESOLVED | P7.6 ranks hierarchical positive contributions, fixes the all-evaluation-window ceiling cutoff and ID tie-break, returns NA at zero total contribution, and recomputes leave-one-day U without refitting or selection. |
| F16 | RESOLVED DIFFERENTLY | Removing S0-loss tertiles and score quintiles eliminates their binning defects, while P7.10 explicitly retains B5's cutpoints, cached-v0 source and display rules, resolving the remaining part of the finding. |
| F17 | NO LONGER APPLICABLE | The joint secondary-metric share and its tolerance have been removed by the user's ruling. |
| F18 | RESOLVED | P7 constructs the three-system mean's band from paired averaged daily contributions rather than averaged endpoints, propagates any system NA, and inherits unusable-band rules without merging strata. |
| F19 | NOT RESOLVED | P7 says `只附给"不分层的、全部窗口上的标量日等权均值"：U、各分量、θ、regret、次要指标下的收益。`; the added all-window-only restriction excludes the unstratified conditional scalar means in P7.8 and P7.9 from the binding scalar-mean band rule (evidence and fix below). |
| F20 | RESOLVED | P8 binds E-sel to the selected outer-fold snapshot, defines best/worst finite-score order with unchanged identity ties and unscoreable actions last, restricts Spearman to scored actions with coverage, and reuses the ranks for secondary metrics. |
| F21 | RESOLVED | P7 restores the maximum across all five registered policies, uses three-system mean all-window U and strict comparison with Delta, binds the nested/exact quantities, and treats a required fitting failure as incomplete evaluation. |
| F22 | RESOLVED DIFFERENTLY | Under the explicit wording ruling, the retained bounded claim together with P6's added 30–35-versus-40-day sentence and P0/P10's adaptation and fixed-table limitations implements the chosen clarification consistently and closes this finding without requiring the rejected replacement. |
| F23 | RESOLVED | P3 makes gap bridging the sole path convention for both objects and ego, and P2 requires regeneration and freezing of the corresponding features and code before label joining. |
| F24 | RESOLVED | P2 authorizes slot/candidate IDs and window/recording/day metadata solely for joins and ordering; P3 fixes valid-anchor distance/ID ranking and invalid-anchor ID-only ranking. |
| F25 | RESOLVED | P0.5 explicitly corrects the label-only characterization, lists the input/history attributes seen beside outcome-selected CL155 examples, and separates this exposure from label-free constant-column removal. |
| F26 | RESOLVED | P0.4 distinguishes CL157's support for an existing nesting proposal from its origin and identifies the median-based MSE rationale as retrospective; the S0-tertile and secondary-tolerance choices were removed. |
| F27 | RESOLVED | P0.2 discloses both R_swap's exact expected U and previously seen boundary-swap actions/conditional gains, while distinguishing them from unevaluated fitted policies; the additional comparator row was removed. |

### F19: remaining upstream conflict and required fix

The frozen amendment's Part B general provisions attach the registered nominal band to window-scalar day-equal means and expressly include boundary-swap D and absolute-D means. Addendum 1, item 1, restricts those boundary-swap means to windows on which the incoming object can be determined; item 3 nevertheless states: `凡是窗口级标量的日等权均值都附带`. Thus the inherited rule is not confined to all-window means. Its express exemptions include shares, ratios, quantiles, standard deviations, B5 strata and B7/B8 metrics; an unstratified conditional scalar mean is not exempt merely because its window support is restricted.

V0.3 P7.8 still requests conditional U, regret and component means, and P7.9 requests conditional predicted and realized gain means and their difference. The all-window-only restriction therefore leaves F19 substantively unresolved despite correctly specifying bands for the full-population quantities. The post-review rulings remove four named report items and simplify R_swap, but do not authorize this separate restriction of the binding band rule.

Required one-sentence fix: Apply the inherited nominal-band rule also to unstratified conditional window-scalar day-equal means in P7.8 and P7.9 using their declared retained supports and the inherited unusable-band checks, while preserving the existing exemptions for ratios, shares, quantiles, concentration, correlations, stratified values and leave-one-day ranges.

C1 counts: RESOLVED = 20; RESOLVED DIFFERENTLY = 5; NOT RESOLVED = 1; NO LONGER APPLICABLE = 1; total = 27.

## C2. New qualifying defects

None.

The remaining band-rule conflict is tracked under the existing F19 and is not counted again as a new defect.

## C3

C3: v0.3 is freezable after C1 F19 is fixed; there are no C2 items.
