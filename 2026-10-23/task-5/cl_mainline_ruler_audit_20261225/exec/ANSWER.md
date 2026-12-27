# Independent comparability audit

## Executive finding

**The board is more reliable as a record of within-cell policy comparisons than as a comparison of mechanisms across architectures.** I would retain the main W4/W2 results, with qualifications. I would not retain the proposed explanation of the sign reversal as an established finding.

There are several material comparability problems besides the one documented in F.

| Priority | Finding | Consequence | Confidence |
|---|---|---|---|
| 1 | “Same prior” does not establish the same fitted residual prediction. S also has access to candidate predictions that N6 does not have. | W2 compares two separately optimized policy bundles, not two ways of executing an identical predicted correction. This affects conclusions 1, 2 and 5, and the abstract. | High |
| 2 | The replacement budget, eligible population, numbers of candidate actions and feature representations are not established as common across the WOMD models. Some are expressly different adaptations. | Neither raw gains nor gains divided by native error isolate architecture differences. The ordering of policies within a cell is considerably better founded than the ordering across cells. | High |
| 3 | The nuPlan reference is **1% of development error**, whereas the WOMD reference is 1% of evaluation error. | The nuPlan entry of 20.2% for hindsight headroom as a percentage of native error is not substantiated by the supplied evidence. It is numerically consistent with using the development denominator. This is a separate problem from F. | High on the discrepancy; medium on the suspected calculation |
| 4 | N6 is not a universal fixed-mm correction, whereas the reported 150 mm ceiling of N2 is an absolute limit. Other tuning opportunities differ as well. | The large CG(F0)−N2 difference does not identify the effect of removing a step limit. The proposed mechanism and future prediction rule require substantial qualification. | High |
| 5 | The donor ratio, cross-seed transfer ratio, winner agreement rate and S/headroom ratio have different optimization, support and aggregation rules. | The percentages do not decompose a common quantity and cannot be interpreted as different fractions of the same opportunity that survive progressively stronger tests. | High |
| 6 | The meaning and denominator of \(D_A\) are not defined in C–E. The board appears to use an all-window contribution while calling it a result “within S's firing windows.” | The arithmetic is suggestive, but the firing-window interpretation, and especially the inference about windows where both policies can act, is not yet established. | High on the documentation gap; medium on the inferred definition |
| 7 | The argument that identical N1 and N2 averages establish a window-level inequality is invalid. | One purportedly established fact in §5 must be removed or checked directly. | High |
| 8 | The two old-model percentages used to contextualize the linear correction exceeding hindsight headroom exclude calibration, whereas the headline comparison includes it. | The qualitative reversal survives a straightforward conversion, but the quoted comparison does not use the same origin. | High |

There is also an important **positive** finding: the board's principal W-point arithmetic is internally consistent. The comparisons are not generally invalid just because the action sets differ. In particular, comparing two different feasible policy classes is a legitimate scientific question. The problem arises when the conclusion attributes their difference to a single mechanism, or treats one class's bound as a bound on the other.

---

## 1. Scope, evidence and notation

I audited the materials supplied in the question, not the linked files, servers, protected records or code. I checked arithmetic using the displayed values. This is not an independent verification of the original result extraction.

Three distinctions matter throughout:

1. **C** governs DenseTNT and NDPNet WOMD. Its R/A rows are valuable evidence about inherited WOMD definitions, but its adaptations are not automatically the definitions used for AutoBot and Wayformer.
2. **D** identifies itself as an unsigned MTR signature candidate, notwithstanding the description in the request. Its explicit descriptions of inherited A04 rules are useful corroboration. Its MTR substitutions are not evidence of how an already-read model was scored. F §5 also reports separate progress on MTR's nuPlan signature; that does not establish the WOMD signature or actual implementation.
3. **E** is the frozen second-round nuPlan held-out registration. It is especially important for interpreting AutoBot nuPlan. It does not reproduce all of the earlier policy, oracle and placebo registrations.

The materials have stable numbered sections and table row identifiers. I cite those rather than inventing line numbers for the pasted text. For example, **C:D10** means the D10 row of Material C, not the external evidence file numbered C10.

### Reading the tables below

- **Same (S):** the same definition or rule, not necessarily the same realized numerical value.
- **Different (D):** a known difference in the estimand, procedure or support.
- **?**: cannot be determined from the supplied materials.
- **S\***: the inherited rule is supported by the descriptions of A04 in C and D, or by A's report, but the exact old-model binding cannot be verified without A04 and the relevant model-specific documents.

Verdicts:

- **OK:** the board's stated descriptive reading is unaffected.
- **Restate:** the arithmetic or observation is usable, but its interpretation needs narrowing.
- **Unsupported:** the claimed inference does not follow.

Recovery notation:

- **Now:** arithmetic from supplied summaries; no labels needed.
- **DT rows:** A §8 expressly reports that DenseTNT's per-seed scene rows contain all-arm values and action ADEs. The indicated calculation should therefore be possible without rereading labels, subject to the stated additional approval and custody arrangements.
- **Metadata:** a label-free check of already retained manifests, fitted objects, choices or code, **if** retained.
- **Unknown:** C–F do not establish the necessary retention for that cell.
- **New:** not recoverable from the stated scalar outputs alone. A separately authorized design or scoring-stage output would be needed. This is not a recommendation to reopen closed label access.

Confidence grades refer to confidence in the audit verdict, not in the underlying experimental effect.

I abbreviate the four cells as **WF** (Wayformer WOMD), **AW** (AutoBot WOMD), **DT** (DenseTNT WOMD), and **AN** (AutoBot held-out nuPlan).

---

# 2. The actual rulers

## 2.1 Baselines, support, training and inference

Let \(P\) be the native prediction and \(C\) the applicable calibration. Write \(F\) for the direct arm called **C(F0)** on the board; it is not the calibration \(C\).

For a window, define

\[
b=J(P)-J(C),\quad
x=J(C)-J(S),\quad
y=J(C)-J(N6),\quad
f=J(C)-J(F).
\]

Then, on the same weighted support,

\[
B=E[b],\qquad W1=E[x],\qquad W4=E[y],\qquad
W2=E[x-y].
\]

The direct comparator for W2 is N6, even though W2 can be computed by subtraction of two increments from \(C\).

These identities are established by C:E2–E4, D:W.3, and E §§1.2, 3.1.

### Cross-cell protocol table

| Dimension | DenseTNT/NDPNet WOMD | AutoBot/Wayformer WOMD | AutoBot held-out nuPlan |
|---|---|---|---|
| Main score | Three-second native Top-1 ADE in mm, 30 frames, each action's own first score maximum. | Same score family indicated by A, B and A04 inheritance. Exact decoder, ties and output conventions need the model binding. | Three-second highest-probability trajectory ADE, 30 valid frames, mm. |
| Native action | Model's own S0. | Model's own S0. | Model's own S0. |
| Calibration | C-eval, fitted on eligible scenes within nested evaluation folds, applied to all final scenes. | Same inherited C-eval construction\*. | C-med, fitted on development and frozen before held-out inputs. |
| Policy fitting | Separate per model and seed; nested scenario folds, exclusion from calibration, standardization, ridge and tuning. | Same inherited scheme\*. | Five development-day folds, then final fits using all 40 development days. No held-out retuning. |
| Population | 5,858 retained input IDs, of which 3,247 eligible and 2,611 without outsiders **before final truth filtering**. Final 30-valid-frame population required. | Same scenes and fold rule asserted in A §3; exact final and eligible masks not provided. | Eligible ego windows with all 30 scoring frames. One held-out recording per eligible vehicle-day. Empty days NA. 243 recordings is the prefilter inventory, not the final denominator. |
| Weighting | Scenario equal, no weighting by number of actions. | Scenario equal by inherited rules\*. | Windows equal within recording, recordings equal within day, days equal. This is not generally window equal. |
| Ineligible windows | Calibration still applies. The residual-arm increment over calibration is zero; raw replacement headroom is zero. | Inherited convention\*. | Calibration still applies; policy increment over finite C-med is zero. A missing required loss is not abstention. Exact full-population raw oracle rule is inherited rather than completely restated in E. |
| Scale \(\Delta\) | 1% of the passing seeds' evaluation-native ADE on all final scenes, fixed across resamples. | Same inherited definition\*. | 1% of the three systems' **development** native day-equal ADE, frozen at 3.1852250056378315 mm. |
| Seeds | Registered 06/07/08. Paired native-vs-CV usability gate. All three if passing; precisely specified two-passer and fallback restrictions. | Inherited passing-seed rules\*. Actual usable set for each quantity not supplied here. | Three separately fitted systems. All three required for the registered mean; no two-system substitution. |
| Aggregation | Average passing systems within scenario, then resample common scenes. | Inherited rule\*. | Average systems' contributions on the same day for common-support banded quantities. Conditional support-dependent quantities have separate rules. |
| W uncertainty | Marginal paired 95% scene intervals, conditioning on fits; common draws. | A reports paired 95% bands; inherited rules supported by C and D\*. | Two nominal 98.75% bands, city-stratified studentized day bootstrap and vehicle-ID/date clustering. Explicitly unvalidated, not confidence intervals or significance tests. |
| Endpoint hierarchy | W4 primary, W2 key secondary, W1 and W3 secondary. | Inherited hierarchy\*. | N6−C-med primary, S−N6 key secondary, S−C-med descriptive; native-relative totals context only. |

**Sources:** C:P1–P5, D6–D10, E1–E8; D:W.1–W.4; E §§1.1–1.6, 2.1–2.4, 3.1–3.4, 4.1–4.5, 11.6, 11.11.

**Verdict: Restate, high confidence.** WOMD and nuPlan are complementary experiments. One describes recurrence after local fitting; the other describes application of frozen development-fitted objects to particular held-out recordings. They are not four interchangeable measurements of transportability or generalization. D §8.6.2 and W.1 expressly make this distinction.

---

## 2.2 Action sets, information, tuning and gates

This is where much of the substantive comparability problem lies.

| Arm or quantity | Allowed output/action | Information at decision or scoring time | Tuning and gate | On a window with no legal replacement |
|---|---|---|---|---|
| Native S0 | Native Top-1 only. | S0 output. | Native scoring rule. | Native error still scored. |
| Calibration \(C\) | Subtract a fitted speed-stratum error trajectory. | S0, speed, fitted calibration. | P10 medians, P3 fallback for C-eval/C-med. | Calibration still applied. |
| C-train | Training-derived speed-stratified subtraction. | S0, speed, training-derived table. | Training-speed cuts, \(v\ge0.5\) m/s fitting and application restriction. | Depends on speed, not swap eligibility. |
| Raw \(H\) | Best of no action and the actual raw single replacements. Not deletion, arbitrary output correction, or choosing among native modes. | Real future and all replacement predictions. | Max with zero, no learned gate. | Zero. |
| S | One displacement from a legal replacement, added to the calibrated prediction, or abstention via its gate. | F0-based prior **and the actual candidate Top-1 paths**. Up to \(nL\) extra predictor forwards. | Own ridge and \(\lambda,\tau\) selection. Ranks replacements, not replacements plus no action; strict gate afterward. | Returns \(C\); increment zero. |
| N6 | Signed step along a fitted stratum axis, or abstention. | S0/F0, fitted residual prediction, axis and scale. No real-menu queries. | Own \(\alpha,\kappa,\tau\). Step proportional to the fitted stratum median residual magnitude. Gate on absolute predicted projection. | Returns \(C\); increment zero. |
| C(F0) | Direct residual correction; its parameterization includes a zero-scale option. | F0-based residual model, no replacement forwards. | Own tuning. Exact A04 transformation not reproduced. | Returns \(C\). |
| CG(F0) | Gated direct residual correction. | F0-based residual model. | Own gating/tuning. Exact grid and ties unavailable. | Returns \(C\). |
| N1 | Fixed-norm residual-direction correction. | F0-based model. | Own transformation and tuning. | Returns \(C\). |
| N2 | Clipped residual-direction correction. | F0-based model. | Own transformation and tuning. A §5 reports a largest step-grid value of 150 mm. | Returns \(C\). |
| N3 | Temporal-projection control. | F0-based model. | Own transformation and tuning. | Returns \(C\). |
| N4 | S0 native-offset-span control. | F0 plus applicable native-output geometry. | Own transformation and tuning. | Returns \(C\). |
| N5 | Longitudinal-cap control. | F0-based model and applicable geometry. | Own transformation and tuning. | Returns \(C\). |
| M1 | Full predicted-residual direction instead of the N6 axis direction. | N6 fitted objects. | **Holds N6 firing and step size fixed**; retains N6 correction when the relevant norm is zero. | Returns \(C\). |
| N6-1se | Same correction family as N6. | Same N6 fitted objects. | Fixes N6 \(\alpha,\kappa\), selects least-active acceptable gate using the inner SE rule. | Returns \(C\). |
| S-donor | Apply a donor-window action offset to the recipient residual. | Decision-time donor menu products; no donor future. | Speed-rank donor rule, same P3, different scenario. Exact tuning equivalence to S not stated. | Returns \(C\); missing donor also leads to specified abstention. |
| Truth-residual donor | Reoptimize raw replacements against a constructed error, using the recipient's real menu. | True residual information from other scenarios, including error-rank matching and recipient magnitude. | No learned decision-time gate. | Raw replacement opportunity zero if menu empty; donor availability is a separate condition. |
| Cross-seed transfer | Apply the source seed's hindsight winner to the corresponding target seed. | Source future and physical action identity; target outcome for evaluation. | Fixed source choice; retain signed target result. | Genuine source abstention contributes zero; missing action identity is not abstention. |

**Sources:** C:D1–D13, E1–E4, E9, K3a–K3b; E §§2.1–2.5, 5.1–5.4, 6.3, 11.3, 11.6, 11.16, 11.19. D:W.1 item 14 corroborates the inherited WOMD control families.

### Four consequences

**First, the board understates S's decision-time information and cost.** The prior may be formed using S0/history alone, but the policy is not executed using S0/history alone. C:D10 explicitly charges up to \(nL\) extra forwards. N6 requires zero extra forwards beyond S0. Precomputing a ledger does not make these policy costs equal.

**Second, “one swap” is an intervention budget, not a search budget.** S can search hundreds or thousands of possible swaps before choosing one. Its comparison with a correction computed from S0 is scientifically useful, but not cost matched.

**Third, the newly registered WOMD N6 is not a single fixed-mm step.** Under C:D9 its correction has magnitude proportional to

\[
\kappa\,m_k,
\]

where \(m_k\) is a fitted speed-stratum residual scale. The grid for \(\kappa\) is relative to that scale. By contrast, the 150 mm ceiling reported for N2 is absolute. The gate on the N6 projection and the gate on S's candidate score are also different gates.

**Fourth, a common threshold-generation procedure does not mean a common realized firing rate.** C:D5 describes quantile-based threshold construction and explicitly preserves each A04 arm's own tuning and ties. C:D8 retains numerical thresholds on refitting. E §11.6 is even more explicit: held-out data do not receive newly computed gate quantiles, and the full-development fit need not reproduce the target firing rate.

**Verdict: Restate, high confidence.** The main comparisons are of separately specified policies. They are not generally comparisons under equal information, equal searches, equal fitted priors, equal gates or equal action magnitudes.

---

## 2.3 Three nontrivial differences across architectures

### A. Feature views

C:P5 says the DenseTNT/NDPNet main view is **F0-29**. The original eligible F0 contains 36 columns, not 18. The adaptation removes the six numerical scores and the top-two score gap, retaining the winning slot and geometric summaries.

C:P6 restores seven numerical features only in a separately fitted sensitivity for **N6 and S**, using model-specific weight conventions. It does not restore those features for the whole eleven-arm comparison.

D §3.1 gives another important example: MTR's F0-36 contains six unrenormalized NMS-return probabilities, a top-two gap over 64 queries and geometry using a full-64 Top-1 winner. D itself says this preserves dimension, **not identical feature meaning to AutoBot**.

Consequently:

- The same label F0 is insufficient evidence of the same feature view across models.
- The same number of columns would also be insufficient.
- Even a common F0 view within a model does not prove identical fitted residual predictions.

**Confidence: high.** Exact AutoBot and Wayformer WOMD feature bindings remain dependent on A04 and the implementation manifests.

### B. Action counts and replacement eligibility

The new models in C use K31. The legacy reader and A04 precedents contain K14 rules; see C:D3, K2, the dependency disposition “K31 vs legacy reader,” and C's evidence rows C82 and C211. D §3 and its evidence C33 identify the AutoBot editor's 14-agent constants. E §1.6 likewise refers to 14 deletion slots.

There is strong evidence of a K14/K31 distinction. I **cannot certify the exact WOMD capacity of Wayformer from these materials**. F §2.2's explicit 31\(L\) statement concerns its Wayformer nuPlan plan; it is not sufficient evidence of the Wayformer WOMD implementation.

Even if all models begin with the same physical scenes, the menu size is not comparable merely because both say “all single replacements.”

For illustration, if there are \(N\) admissible non-target objects and cap \(K\),

\[
M_K(N)=K(N-K)_+
\]

is the number of replacements under the usual full-capacity rule.

For \(N>31\),

\[
M_{31}(N)-M_{14}(N)=17(N-45).
\]

Thus K31 can actually have **fewer** replacement actions than K14 in some common scenes, more in others, and no replacements at all in some scenes where K14 has many. Matching the number of scenes does not match either the candidate-count distribution or candidate identity.

C:Next-D expressly warns that subsampling K31 menus cannot recreate a K14 native prediction.

**Verdict: Restate, high confidence.** At minimum, export the final eligible fraction, the distribution of \(L\), and the distribution of \(nL\) for each model. For a causal capacity claim, no scalar conversion suffices.

### C. Predictor training populations

C:P1 identifies the raw80-valid training restriction on 387,903 centers, distinguishing it from the evaluation filter. C:Next-D warns that earlier-model comparisons carry that training-population difference.

D:W.1 prescribes a different 486,484-record training membership for MTR, using the AutoBot order, and expressly distinguishes a membership prescription from evidence of actual consumption.

Identical evaluation scenes and folds therefore do not mean matched training populations, optimization, representation, model quality or capacity.

**Verdict: Restate, high confidence.** The defensible unit is the **fitted predictor plus its analysis protocol**, not the architecture in isolation.

---

# 3. Dimension-by-dimension comparison register

To avoid repeating nine identical columns for each of the eleven arms and every model pair, the next two tables give the shared comparison profiles. The quantitative register in §§4–8 identifies which profile applies to each board row and gives the verdict and repair.

The dimensions are:

- **O:** origin of the gain;
- **A:** admissible action/output class;
- **P:** population and denominator;
- **Wt:** weighting;
- **I:** information/feature view;
- **Fit:** fitted object and tuning constraints;
- **G:** gate or threshold rule;
- **Seed:** aggregation and contributing seeds;
- **U:** uncertainty treatment.

For P, **S₀** means same support with both increments zero on ineligible windows; **S≠** means the same denominator but different possible contributions there. A dash means that neither side uses that particular operation.

## 3.1 Within a cell

| Profile and comparison | O | A | P | Wt | I | Fit | G | Seed | U |
|---|---|---|---|---|---|---|---|---|---|
| P1. Calibration vs native; C-train vs native | S | D | S | S | D | D | D | S | ? |
| P2. B vs W3 | S | D | S | S | D | D | D | S | ? |
| P3. Residual arm vs calibration, including W1 and W4 | S | D | S₀ | S | D | D | D | S | S for registered W comparisons; control bands separately |
| P4. S vs N6, equivalently W1 vs W4 | S | D | S₀ | S | D | D | D | S | S, direct paired W2 available |
| P5. S vs each other direct control | S | D | S₀ | S | D | D | D | S | Same reported marginal level\*; paired difference generally ? |
| P6. Ordinary direct controls vs each other | S | D | S₀ | S | S for core view; ? for extra geometry | D or ? | D or ? | S | Marginals\*; paired difference ? |
| P7. N6 vs M1 | S | D | S₀ | S | S | S | S | S | Registered paired descriptive contrast, subject to model binding |
| P8. N6 vs N6-1se | S | Same correction class | S₀ | S | S | D only in gate selection | D | S | Endpoint-specific; AN point only |
| P9. S vs S-donor | S | D | S₀ | S | D | ? | ? | S | ? |
| P10. B or native-relative total vs a C-relative incremental gain | D | D | S≠ | S | D | D | D | S | D or ? |
| P11. W2 juxtaposed with W1/W4 as absolute gains | D | D | S₀ | S | D | D | D | S | Same within-cell W procedure |
| P12. H vs native error | Same native scale | D | S≠ | S | D | — | D | S if same systems | ? |
| P13. H vs W1 or incremental direct correction | D | D | S₀ | S | D | D | D | S if same systems | D or ? |
| P14. H vs **native-relative total** of a direct policy | S | D | S≠ | S | D | D | D | S if same systems | Paired difference ? |
| P15. Truth-donor opportunity vs true H | Same native error magnitude by design | Same raw menu | D unless every required donor exists | Same rule, restricted numerator | D | — | Same zero floor | Same per-seed scope, ratio averaged | ? |
| P16. Transferred gain vs target H | Same target native origin | Same physical domain, fixed choice vs reoptimization | Same pair support | S | D | — | D | D: source and target roles | D or ? |
| P17. Transfer T vs truth-donor ratio | Related raw origin | D | ? | Same nominal unit; support ? | D | — | D | D | D or ? |
| P18. S-firing-window contribution vs overall W2 | Same underlying contrast if inferred definition is right | Same two policies | D or ? | ? | Same policies | Same policies | Restricted by S gate | ? | ? |
| P19. S firing share vs N6 benefit/loss share | D | D | D | ? | D | D | D | ? | ? |
| P20. W endpoint vs \(\Delta\), WOMD | D | D | S≠ | S | D | D | Relative model scale, then fixed | S | D: reference treated as fixed |
| P21. W endpoint vs \(\Delta\), AN | D | D | **D** | Same hierarchy, different samples | D | D | Frozen development scale | Same three-system rule | D: reference treated as fixed |

**Sources:** C:D6–D13, E1–E9, K3a–K3b, Next-A/B; D §§6, 8.6.2 and W.2–W.4; E §§1.2–1.6, 2.1–2.4, 3–5, 11.1, 11.3, 11.6, 11.11–11.13.

Two clarifications:

- In P4, S and N6 share the starting calibration, but the reported **W2** is relative to N6. P11 records why comparing W2 as an absolute amount with W1 or W4 requires care.
- A shared all-final support is **not** the same thing as the policies firing on the same windows. A signed difference in outcomes can be well paired even when the policies act on almost disjoint subsets.

For old WOMD models, the eligibility, seed and fitting entries in this table are subject to the A04 caveat.

## 3.2 Across cells, for the same named row

| Comparison | O | A | P | Wt | I | Fit | G | Seed | U |
|---|---|---|---|---|---|---|---|---|---|
| WF vs AW, W and direct-control rows | S\* role | ? for swap domain; same named direct family\* | ? final and eligible masks | S\* scene | ? | Same inherited procedure\*, separate fits | Same families\*, numeric settings ? | ? actual passers | S\* reported W level |
| DT vs AW, W and direct-control rows | Same role | D for legacy K14 vs K31 where applicable | ? final; different eligibility rule with different K | S\* scene | D from original F0-36 to F0-29 if old main binding retained | D fitted populations/views, own tuning | Same families\*; different scales | ? actual common passers | S\* W level |
| DT vs WF, W and direct-control rows | Same role | ? exact WF cap | ? final/eligible | S\* scene | ? exact WF binding versus F0-29 | D fitted systems; exact opportunities ? | Same families\*; realized settings ? | ? | S\* W level |
| AW vs AN, W rows | D calibration source; same functional contrast | Same named families; actual menus D | D | D | ? exact feature match | D nested refitting vs development freeze | D application regime | D eligibility rules | D method and level |
| WF or DT vs AN, W rows | D calibration source | D or ? exact cap | D | D | D or ? | D | D | D | D |
| WOMD raw-H rows across models | Same native role, different predictors | D or ? menus/counts | ? final; eligible windows can differ | S\* | Same hindsight type, different native outputs | Different fitted predictors | Same zero-floor role\* | ? passers | ? |
| WOMD vs AN raw-H rows | Same native role | D or ? | D | D | Same hindsight type\* | Different fitted predictors | Same floor\* | D rules | ? |
| WOMD truth-donor ratios across models | Same raw construction\* | D or ? recipient menus | ? donor-defined subsets | S\* restricted scene weighting | Same donor construction\* | Different predictions | Error-magnitude matching, not common absolute errors | Per-seed ratios\*, actual set ? | ? |
| WOMD vs AN truth-donor ratios | Same stated purpose | ? exact implementation | D; donor rules also ? | D | ? | Different systems | ? | ? | ? |
| WOMD T across models | Same stated target-normalized interpretation\* | D or ? target menus | ? pair support | S\* | Same source-winner design\* | Different trained instances | Same tie rules\* | Same three-seed construction only if complete | ? |
| \(D_A\), firing/concentration rows across models | ? | ? | ? | D across datasets; otherwise ? | ? | ? | ? | ? | D or ? |
| WOMD versus AN \(\Delta\) and percent-normalized rows | D evaluation vs development | — | D | D | Native error of different systems | D | Both 1%, different source populations | D | Both fixed references; normalization uncertainty ? |

**Verdict on the cross-column layout: Restate, high confidence.** It is appropriate for a results inventory with conspicuous protocol labels. It is not an automatically standardized four-column experiment.

The smallest common supplement for these rows is a **cell provenance strip** containing:

1. final, replaceable and fired counts;
2. weighted replaceable and firing shares;
3. menu cap and candidate-count distribution;
4. feature-view identifier;
5. passing seed identities;
6. calibration source;
7. tuning and application regime;
8. uncertainty method;
9. reference-error population.

These are mostly metadata and existing summary fields, not new scientific endpoints. Availability for the old cells remains to be established.

---

# 4. Audit of A §§2–3: status, main table and Figure 1

## 4.1 Main-table comparisons

The following checks address each row, its cross-model ordering and the within-cell comparisons it invites.

| A row / comparison | Reading at displayed precision | Verdict and confidence | Smallest repair; label requirement |
|---|---|---|---|
| §2, four read cells versus eight planned cells | Four observed configurations, three model names; not eight completed replications. | **OK, high**, as status. Not evidence about unread cells. | Distinguish completed, eligible, failed and unread. Metadata. |
| §2, MTR certificate progress, 4,029/5,858 | Production coverage, not scoring coverage or an eligible population. NDPNet's lack of a complete positive-control bucket is likewise not a model effect. | **OK, high**, as administration only. | Keep out of scientific denominators. No labels. |
| §3 \(\Delta\): DT > AW > AN > WF | Correct numerical order; AN uses a different source population. P20/P21. | **Restate, high.** | Label each as “1% evaluation” or “1% development.” Now. Obtain AN held-out native error separately for evaluation normalization. |
| B: AN > AW > DT > WF | Native-relative calibration gains. Within WOMD broadly comparable in role; AN uses frozen development calibration. | **Restate, high.** Not evidence that one calibration procedure is intrinsically superior. | Add \(J_0\), \(J_C\), fitting source and coverage. WOMD approximate conversion now; AN native denominator unknown. |
| W4: AW > DT > AN > WF | Correct point ordering for N6−C. P3. | **OK, high**, for reported within-cell gains; **restate** cross-cell magnitude claims. | Report \(W4/\bar J_0\), replacement exposure and firing rate, without replacing the registered endpoint. WOMD approximate now; AN needs actual held-out \(\bar J_0\). |
| W2: AN > WF > AW > DT | Correct point ordering for S−N6. P4. AW's positive point is not a resolved positive effect. | **OK, high**, as a list of outcomes; **unsupported** as an isolated executor or architecture effect. | For the policy comparison, nothing beyond protocol disclosure. For execution geometry, identical fitted predictions plus a matched design are required. |
| W1: AW > DT > AN > WF | Correct point ordering for S−C. P3. | **OK, high**, within cells. AN W1 is descriptive, not a further primary endpoint. | Explicitly say per-cell calibration; avoid a joint inference. No new labels. |
| \(D_A\) row | AW 1.141, DT −3.492, AN 3.465; WF has only an asserted bound. Its estimand is missing. P18. | **Unsupported, high**, as presently labeled. | Obtain formula, masks, original weights, seed aggregation, and derivation of the WF bound. Metadata first; conditional results below. |
| Figure 1, left panel | Repeats W2 across fits, populations and band methods. | **Restate, high.** | Separate WOMD and AN; annotate interval level and dependence unit. Now. |
| Figure 1, right panel | Direct comparisons and S within DT relative to the same calibration. | **OK, high**, as a descriptive gain panel, provided every row really is C-relative. | Do not label the priors identical or infer differences from marginal bands. Now. |

### Conversion to one common starting point for policy totals

The board can already produce this useful companion table without any new outcome data:

| Gain versus native S0, mm | WF | AW | DT | AN |
|---|---:|---:|---:|---:|
| Calibration \(B\) | 2.088 | 6.536 | 3.391 | 14.264 |
| N6 total \(B+W4\) | 2.676 | 21.942 | 15.491 | 16.794 |
| S total \(B+W1\) | 4.121 | 23.151 | 11.752 | 20.588 |

These are arithmetic conversions, not newly estimated endpoints. They assume the common support required by C:E2–E4 and E §§1.2, 3.1.

For AN, E §11.11 explicitly says that native-relative totals are **context only**, without bands or comparison to \(\Delta\). That restriction should travel with the converted table.

**Verdict: OK for the arithmetic, high confidence.** This also illustrates why the B, W4 and W1 rows cannot be treated as three alternative estimates of the same native-relative benefit.

---

## 4.2 The identity, individual seeds and threshold readings

All four displayed cells satisfy

\[
W1=W4+W2
\]

to the displayed precision. All three displayed DT seed rows also satisfy it. Their arithmetic means reproduce the reported pooled values to rounding.

This is a useful consistency check, but the three quantities do not furnish three independent pieces of evidence. In particular, adding or subtracting marginal interval endpoints does not produce the interval for the paired difference. C:E4, D:W.3 and E §3.1 explicitly address the identity.

### Threshold classification

Using the supplied rounded points and endpoints, the WOMD states implied by C:E7 and D:W.3 are:

| Cell | W4 | W2 | W1 |
|---|---|---|---|
| WF | C: positive, upper endpoint below \(\Delta\) | C: positive, upper endpoint below \(\Delta\) | B: positive, point below \(\Delta\), interval reaches it |
| AW | A | D: contains zero and upper endpoint below \(\Delta\) | A |
| DT | A | D: wholly negative | A |

This reproduces the DT states reported in A. The WF/AW classifications are conditional on the A04 inheritance; the displayed positions themselves are unambiguous.

The distinction between the two **D** states is important. One does not resolve a positive or negative direction; the other favors N6.

For AN, the correct E §§3.4 and 4.4 position readings are different:

| Endpoint | Zero | Development reference \(\Delta\) |
|---|---|---|
| W4 | Below both bands | Inside both bands |
| W2 | Below both bands | Inside both bands |
| W1 | Below both bands | Below both bands |

The frozen AN interpretation does not turn either band into a significance test.

**Verdict: OK for the displayed positions, high confidence.**

Three qualifications are needed:

1. A WOMD state A does not mean that the lower limit reaches 1% of native error. C:E7 expressly says otherwise.
2. “The upper endpoint on the advantage is below 1%” is a **one-sided statement about advantage**, not an equivalence statement or a bound on the absolute difference. DT's negative band extends beyond \(-\Delta\) at its lower end.
3. The WOMD intervals do not include uncertainty in the fitted systems or in the operational reference. They are not simultaneous across models or arms.

No additional labels are needed for those corrections.

### An informative common-scale display

For the WOMD cells, the reference permits approximate reconstruction of the evaluated native mean and a point normalization:

| Quantity | WF | AW | DT |
|---|---:|---:|---:|
| Approx. native ADE \(100\Delta\), mm | 270.2 | 378.9 | 502.8 |
| W4/native | 0.218% | 4.066% | 2.407% |
| W2/native | 0.535% | 0.319% | −0.744% |
| W1/native | 0.752% | 4.385% | 1.663% |
| W2 upper endpoint/native | 0.772% | 0.811% | −0.458% |

These are normalized displayed numbers, not new ratio confidence intervals. Dividing both limits by a fixed observed positive reference is legitimate for a fixed-scale display; an inferential ratio would require joint resampling of the denominator.

**Do not use the same reconstruction for AN.** E §1.4 makes it a development-error reconstruction in that cell.

---

## 4.3 \(D_A\), closed gates, and the claim about where W2 comes from

**This is one of the most important unresolved entries in A.**

None of C, D or E defines \(D_A\) under that name. The following is my inference from the arithmetic, not a finding about the code.

Let \(A_s\) indicate S actually firing and \(A_n\) indicate N6 actually firing. If \(D_A\) means

\[
D_A^{\mathrm{contrib}}=E[1_{A_s}(x-y)],
\]

then

\[
W2=D_A^{\mathrm{contrib}}-E[1_{\neg A_s}y].
\]

This reconciles the DT assertions exactly:

\[
-3.739=-3.492-0.247.
\]

It would also imply the following closed-S contributions to N6's increment:

| Cell | Implied \(E[1_{\neg A_s}y]=D_A-W2\), mm |
|---|---:|
| AW | −0.068 |
| DT | +0.247 |
| AN | −0.329 |

Those numbers are conditional on the inferred definition being right.

### Problem 1: a contribution is not a conditional mean

The quantity above retains the full population's weights. It is not

\[
E[x-y\mid A_s].
\]

With ordinary fixed weights, the latter requires division by the appropriately weighted firing probability. Under nuPlan's restricted three-level means, it may instead require recomputing the recording/day weights on the restricted population.

E §§1.2, 1.6 and 11.13 distinguish these operations. F §3.1 provides an explicit example where recombination by window counts fails.

### Problem 2: S firing is not both policies firing

The exact decomposition is

\[
W2 =
E[1_{A_sA_n}(x-y)]
+ E[1_{A_s\neg A_n}x]
- E[1_{\neg A_s A_n}y].
\]

The board's two numbers, even if correctly interpreted, do not identify the first term.

An N6 correction can be unavailable due to an empty stratum or zero/unavailable projection, independently of S's ability to act. See C:D9–D10 and E §§6.3, 11.16.

It is therefore reasonable to say, conditionally, that **most of the net W2 difference is assigned to S-firing windows**. It is not established that most comes from windows where both policies actually fired or where N6 had a legal nongated action.

| Claim | Verdict | Minimal repair | No-label feasibility |
|---|---|---|---|
| DT closed-S net contribution is small relative to W2 | **Restate, medium-high** | Verify additive definition and retain full weights. | Metadata; possibly DT rows. |
| Almost all the reversal occurs when both can act | **Unsupported, high** | Three signed terms above plus counts and N6 action eligibility. | DT rows if firing/eligibility flags retained; otherwise unknown. Zero gain is not a firing indicator. |
| \(D_A\) is a gain “within S-firing windows” | **Unsupported, high** | Display contribution and conditional mean separately. | Depends on firing masks and weights. |
| WF's reported range is comparable to the other \(D_A\) points | **Unsupported, high** | Obtain definition, derivation, support and whether it is deterministic or inferential. | Documentation first. |

---

# 5. Audit of the eleven-arm table

## 5.1 The ten direct-arm rankings

The following table exhausts the S-versus-direct comparisons and the corresponding horizontal model juxtapositions in A §3. All differences are calculated from the printed point values.

| Direct arm | WF: S minus arm | AW: S minus arm | DT: S minus arm | Ordering of the arm's own reported gains |
|---|---:|---:|---:|---|
| CG(F0) | +0.983 | +2.310 | −44.392 | DT > AW > WF |
| C(F0) | +1.117 | +7.769 | −40.583 | DT > AW > WF |
| M1 | +1.247 | +0.689 | −4.575 | AW > DT > WF |
| N6 | +1.445 | +1.209 | −3.739 | AW > DT > WF |
| N6-1se | +1.569 | +1.726 | −3.164 | AW > DT > WF |
| N5 | +1.158 | +7.178 | −2.669 | DT > AW > WF |
| N1 | +1.143 | +6.928 | −1.559 | DT > AW > WF |
| N2 | +1.140 | +6.925 | −1.559 | DT > AW > WF |
| N3 | +1.150 | +6.992 | −1.527 | DT > AW > WF |
| N4 | +1.157 | +6.940 | −1.445 | DT > AW > WF |
| S-donor, not one of the ten | +1.500 | +6.672 | +2.626 | AW > DT > WF |

The S row itself orders AW > DT > WF.

The full within-column rankings of the eleven arms, covering comparisons among the direct controls as well, are:

- **WF:** S > CG > C(F0) > N2 > N1 > N3 > N4 > N5 > M1 > N6 > N6-1se.
- **AW:** S > M1 > N6 > N6-1se > CG > N2 > N1 > N4 > N3 > N5 > C(F0).
- **DT:** CG > C(F0) > M1 > N6 > N6-1se > N5 > N1 = N2 at displayed precision > N3 > N4 > S.

These verify A's counts of 0/10, 0/10 and 10/10 at the pooled point-estimate level. They also verify the reported gaps from the **highest** direct correction.

The most important qualification is that the DT −44.392 figure is the gap to the **best** direct arm, not the closest direct arm. To show how securely the point estimate ranks last, the relevant nearest gap is −1.445, against N4. The large best-arm gap does not establish the separation from every arm.

### Verdicts on the rankings

| Comparison | Profile | Verdict and confidence | Repair and recovery |
|---|---|---|---|
| Each S-minus-direct point in the table | P4 or P5 | **OK, high**, as reported all-window point comparisons. | No conversion needed for that descriptive ranking. Verify old-model support via metadata. |
| Counts above S, 0/10 vs 10/10 | P5 | **OK, high**, as pooled ranks. | Maintain the words “pooled point values.” No labels. |
| Each direct arm's ordering across architectures | Cross-cell register §3.2 | **Restate, high.** | Add feature/cap/coverage/scale manifest; no single numeric conversion isolates architecture. |
| S minus highest direct arm | P5/P6 | **OK, high**, as a post-result maximum of ten pooled points. Not a preselected comparator. | For inferential claims, joint selection-aware contrasts or prespecified pairs. DT rows; other cells unknown. |
| “S is worse than all ten” as a population or simultaneous statistical result | P5 | **Unsupported, high.** | Joint paired contrasts with a multiplicity or simultaneous-coverage treatment. DT rows likely sufficient for the conditional calculation. |
| DT 06/07 have ten above S, 08 has six | Within-seed, same policy families | **OK, medium-high**, as A's report, not independently checkable from the displayed arm table. | Retain the per-seed eleven-arm matrix. DT rows. |
| Ten controls as ten independent demonstrations | P5/P6 | **Unsupported, high.** | No numerical conversion. Several are close relatives and share data/fitted objects. Describe them as a sensitivity family. |

The DT result is thus a useful robustness observation about the choice of N6 as the comparator. It is not ten independent replications of a mechanism.

---

## 5.2 The statement that all arms share the same predicted residual

This statement appears in A §3, A §5, and B §3. It is central to how the reader will interpret the paper.

It is **not established by the contracts**.

C:D10 says S uses the same prior columns/source as N6 **but its own tuning**. C:E3 says explicitly:

> Their fitted priors, scales and gates may differ.

C:D11 gives the other residual arms their own transformations and tuning. C:Next-B proposes, as a **future** design, giving both executors identical fitted held-out residual predictions.

E §§2.3–2.4, 9.3 and 11.6 require separately selected and stored N6 and S ridge parameters and weights. E §11.14 item 3 even requires two separately stored \(\alpha\) sets.

This distinguishes four different claims:

| Claim | Established? |
|---|---|
| The arms use the same family of historical/S0 information when fitting the prior within a model. | Generally yes, subject to feature-binding caveats. |
| The arms fit residuals against the same type of calibrated outcome. | Yes for the documented residual family. |
| The arms use the same selected \(\alpha\), same fitted coefficients, or same numerical \(\hat r\) on every evaluation window. | **No.** Could happen empirically, but is not required. |
| The arms have the same total decision-time information. | **No.** S queries the real menu. |

**Verdict: Unsupported as written, high confidence.**

### Smallest repair

For each model/seed/outer fold, report:

1. selected ridge parameter for each arm;
2. identity of the fitted residual-model object, or a digest of its predictions on the common evaluation rows;
3. if predictions differ, an aggregate norm of their difference.

A single checked statement that the prediction arrays are identical would resolve the factual question about identity. It would not resolve the different gates, scales or menu access.

**Can it be obtained without labels?** Yes in principle from retained fitted objects, inputs or prediction arrays. E specifies separately sealed fitted objects. A §8 does not establish retention of all such predictions for DT. For the old WOMD models, unknown.

For a **pure executor comparison**, the smallest satisfactory scientific repair is not an additional descriptive number. It is the matched-prior experiment in C:Next-B, with an explicit decision about whether to match or separately tune the gates and scales. Existing scalar gains cannot reconstruct that counterfactual.

---

## 5.3 Comparisons within the direct family

Not all pairs in this table have the same degree of comparability.

| Comparison, values WF / AW / DT in mm | Interpretation and verdict | Smallest repair; label feasibility |
|---|---|---|
| N6−M1: −0.198 / −0.520 / −0.836 | **OK as a matched direction-control point comparison, high confidence.** This is the strongest mechanical comparison in the eleven-arm table. C:D12 explicitly matches N6 activity and step size. It remains descriptive. | Retrieve the registered paired N6−M1 bands, not differences between marginal bands. DT rows; other availability unknown. D:W.4 describes the inherited two-level treatment. |
| N6-1se−N6: −0.124 / −0.517 / −0.575 | **OK as gate-selection sensitivity, high.** It is not an independent residual model. C:D13. | Add the two firing rates and selected gate IDs. Metadata if stored. |
| CG(F0)−C(F0): +0.134 / +5.459 / +3.809 | **Restate, high.** A gated policy's gain relative to an ungated construction; not necessarily the causal effect of adding a gate to one fixed fitted vector. | Verify common predictions, scale and difference only in gate; otherwise matched ablation. Metadata or new calculation. |
| N1–N5 comparisons to one another | **OK as descriptive points; restate mechanism, high.** They are separately tuned transformations, not a one-dimensional common step-size experiment. C:D11. | Exact transformation, selected step/scale, gate and activity table. A04/code needed. |
| N6 vs N1–N5 | **Restate, high.** N6's stratum-relative axis step differs from fixed-norm, clipping, temporal, native-span and longitudinal controls along more than one dimension. | Match prior, firing and step distribution before attributing the difference to the axis. New matched comparison unless already scored. |
| S−S-donor: +1.500 / +6.672 / +2.626 | **OK as a whole-policy point comparison; restate, high.** Own-menu and donor-menu offset policies are different procedures. C:D12. | Add donor availability, menu-query count, gate overlap and paired result on unchanged full support. DT rows for existing arm differences; masks and donor metadata unknown. |
| S-donor−N6: −0.055 / −5.463 / −6.365 | **OK arithmetic, high**, but not evidence that replacing the direction alone causes the loss. | Same repair as above. |
| S-donor vs truth-residual donor ratio | **Unsupported as a matched comparison, high.** One is a decision-time policy, the other a truth-informed reoptimization. | No unit conversion is sufficient; report separately. |

The main positive control here for interpreting direction is M1. Yet even for M1, E §11.12 expressly requires a descriptive caveat and says its comparison is not a test of the axis restriction. For the WOMD versions, D:W.4 describes the appropriate endpoint-specific reading.

---

## 5.4 Marginal bands versus paired and selected comparisons

A §3 correctly warns that its DT S−C(F0) bound is not paired:

\[
[6.966-58.703,\;9.794-39.881]
=[-51.737,-30.087].
\]

The subtraction is correct. Its inferential meaning is limited.

- Two valid marginal 95% intervals guarantee only at least 90% simultaneous coverage by the elementary union bound, absent a stronger argument.
- This is not the registered 95% interval for their paired difference.
- Comparing S with the **maximum of the ten** is another problem: the identity of the maximum has been selected from the observed results.
- The individual arm bands do not supply simultaneous rank uncertainty.

**Verdict: OK as a conditional arithmetic enclosure; unsupported as a paired 95% result, high confidence.**

**Smallest repair:** compute scene-level differences from the already scored outcomes and jointly resample common scenes. For the all-ten ordering claim, retain the full contrast vector and apply an appropriate simultaneous method. A §8 supports this recovery for DT without rereading labels, subject to approval.

---

# 6. Audit of A §4: hindsight, placebo, transfer and percentages

## 6.1 All five rows of the four-cell table

| Quantity in A §4 | Numerical juxtaposition | Verdict and confidence | Minimal repair |
|---|---|---|---|
| \(\bar H\), mm | AW > AN > WF > DT | **OK as cell-specific raw opportunities; restate cross-model interpretation, high.** P12. | Add menu sizes, all-final/eligible means, denominator counts and weights. DT rows for raw quantities, others unknown. |
| \(\bar H\)/native error | AN 20.2%, AW 19.8%, WF 16.3%, DT 7.3% | **WOMD arithmetic supported; AN unsupported, high.** | Supply actual AN held-out native day-equal mean, with the same systems and support as \(\bar H\). |
| Truth-donor ratio | AW .791 > DT .788 > AN .771 > WF .732 | **OK as reported point ratios; restate, high.** Pairwise rank inference unsupported. | Per-seed numerator, denominator, donor-defined coverage and aggregation rule. Existing summaries might suffice; unknown. |
| Cross-seed \(T\) | AW .414 > DT .167 > WF .108; AN unavailable | **Restate, high.** It is a target-relative transfer quantity, not an action-agreement rate or deployment recovery. | Six directed ratios, their target denominators, pair coverage, and precise band fields. See §6.4. |
| W1/\(\bar H\) | DT 22.8% > AW 22.1% > AN 9.8% > WF 4.6% | **Arithmetic OK, interpretation as recovery unsupported, high.** P13; F's known issue. | Use the matching calibrated menu denominator if available, otherwise retain separate amounts or F's bounds. |

A simple percent normalization addresses only the unit of presentation. It does not equalize action count, training, or opportunity exposure.

---

## 6.2 Independent denominator problem: the nuPlan 20.2%

This deserves immediate investigation.

For the WOMD means, A's headroom percentages reproduce from the evaluation reference:

\[
\frac{44.172}{270.2}\simeq 16.35\%,\quad
\frac{75.106}{378.9}\simeq 19.82\%,\quad
\frac{36.660}{502.8}\simeq 7.29\%.
\]

For nuPlan, using the AN reference similarly would produce

\[
\frac{64.377}{100(3.1852250056378315)}
\simeq 20.21\%.
\]

That is almost exactly the printed 20.2%.

But E §1.4 explicitly defines that denominator as the **development** native error. The numerator is from held-out recordings. F §4.1 explicitly cautions against reconstructing AN evaluation native error from the development reference.

There are two possibilities:

1. A used the development error as the denominator. Then the entry is mislabeled.
2. A used a genuine held-out native mean which happens to yield the same rounded percentage. Then the entry is defensible, but the required denominator has not been supplied.

The materials do not distinguish them.

**Verdict: Unsupported pending one number, high confidence.**

**Smallest repair:** retrieve

\[
\bar J_{0,\mathrm{AN,heldout}}
\]

under E §1.2's weights and three-system aggregation on the same support as the reported \(\bar H\).

This is not a demand for another label read. E §§8.2, 11.8 and 11.18 require native-error summaries in several tables. A genuine full-population summary may already exist. E §9.9, however, leaves actual ledger retention to the later approval stage, and the supplied materials do not show that particular overall number.

Until recovered:

- report AN headroom in mm;
- if desired, report the percentage as **relative to development native error**, explicitly labeled;
- do not include it in a four-cell range of percentages of the evaluated native error.

This affects A §4, B §2, and the first clause of A's proposed abstract.

---

## 6.3 The truth-donor ratio is not necessarily a common-support ratio

C:E9 is unusually explicit. For seed \(s\), let \(V_s\) be the set on which a donor can be defined and \(F_s\) the full final set. Its described ratio is of the form

\[
R_s=
\frac{\operatorname{mean}_{V_s} H^{\mathrm{don}}_s}
{\operatorname{mean}_{F_s} H_s},
\qquad
R=\frac{1}{m}\sum_{s=1}^{m}R_s.
\]

This is not generally:

- the ratio of donor and true gains on \(V_s\);
- the ratio of two pooled seed means;
- the mean of window-by-window ratios;
- the fraction of “false” headroom.

C:E9 requires preserving donor draws and donor-empty counts, a different-scenario, same-P3 construction, matching among nearby error ranks and rescaling to the recipient's native error magnitude. D:W.1 item 12a and W.4 corroborate the mean-of-per-fit-ratios convention.

### What the ratio intentionally preserves

This placebo is not an unconditional random replacement of the future. It retains or conditions on important information:

- the recipient's actual error magnitude;
- donor selection related to realized error rank;
- the speed stratum;
- the recipient's real action-response menu;
- the opportunity to reoptimize using the constructed target.

Thus a high ratio supports the observation that **a substantial raw opportunity remains under the specified replacement of error direction/trajectory**. It does not show that the true future is irrelevant in general.

### Why the denominator matters even for a stable-looking range

If donor-unavailable windows have systematically different headroom, the ratio can move because of support selection. Further, even if every donor exists,

\[
\frac{1}{m}\sum_s\frac{D_s}{H_s}
\ne
\frac{\sum_s D_s}{\sum_s H_s}
\]

in general. Multiplying the reported pooled \(H\) by the reported donor ratio need not recover mean donor gain in mm.

F §4.1 reports that all three AN systems' 4,817 windows had donors. That is useful affirmative evidence against donor-empty selection in that specific cell, not in the other three. E does not itself reproduce the complete held-out truth-donor definition; its M2 donor of §§5.1 and 11.19 is a different procedure.

| Donor claim | Verdict | Smallest repair and feasibility |
|---|---|---|
| DT three seed ratios .786/.794/.785 average to the reported .788 | **OK, high** at displayed precision. | Now. |
| Four ratios lie approximately in the .73–.79 region | **OK as rounded descriptive values, high.** The exact displayed range is .732–.791. | Use the exact range or “approximately.” Now. |
| Approximately the same fraction is retained in all models | **Restate, high.** | Show per-seed true and placebo means on the donor-defined population, plus the published denominator and donor-empty mass. Unknown whether all retained. |
| DT's donor interval establishes equality with the other models | **Unsupported, high.** | Obtain exact interval definition and joint inter-model contrast on matched scenes. Old data retention unknown. |
| The ratio measures the fraction of headroom due to multiple testing or fake signal | **Unsupported, high.** | No conversion can produce that causal decomposition. Matched search controls answer a different, complementary question. |

The minimum data export I would request is, per seed, \(D_s\), \(H_s^{\mathrm{full}}\), \(H_s^{V_s}\), weighted donor availability and raw counts. This would resolve the numerator-support and aggregation issues without changing the original ratio.

If the donor contributions were not retained, raw action ADEs alone do not provide the constructed-target action losses. F §§1 and 2.3 emphasize the need for directional residual information for such rescoring.

---

## 6.4 Transfer \(T\): numerator, denominator, six directions and action agreement

There are three different quantities here.

1. **Directed action transfer:** choose the positive raw hindsight winner on seed \(s\); evaluate that exact physical action on seed \(t\) on the same window.
2. **Target-normalized transfer ratio:** compare the signed transferred gain with the target seed's own headroom.
3. **Two-incoming-source summary:** average the two directed ratios entering a target seed.

C:K3a establishes the first operation; C:K3b establishes the third. D §6 explicitly states the target-headroom normalization for its B3 construction, and F §3 uses target opportunity in the corresponding calculations. The exact original WOMD item-7 ratio definition should still be checked in the missing base/A04 documents.

In the intended convention,

\[
T_{s\to t}=
\frac{E[G_{s\to t}]}{E[H_t]},
\qquad
T_t=\frac{T_{s_1\to t}+T_{s_2\to t}}{2}.
\]

This is **not** the fraction of the source's gain retained. It asks how much of the target's own raw opportunity is realized by the source's chosen action. There is no fresh target maximization; negative transferred gains remain negative.

C:K3b also forbids substituting one available incoming source for a missing pair.

### Specific transfer comparisons

| A claim | Verdict and confidence | Repair and feasibility |
|---|---|---|
| WF .108, AW .414, DT .167 | **OK as reported aggregate points; restate interpretation, medium-high.** | Verify the directed denominator and exact mean of incoming/target ratios. Existing directional summaries may suffice. |
| DT's six directions span .122–.180 | **OK as A's descriptive range, medium.** It is numerically compatible with the reported mean. | Supply the six points and target H means. No labels if already stored. |
| “Original 95% bands all above zero” in the sentence about the six ratios | **Cannot be verified; potentially mislabeled, high.** D:W.4 says the inherited ordinary transfer ratio is point-only, while primary transfer bands are 95% and auxiliary bands 98.75%. | Identify exactly which fields have bands: signed transferred gains, ratios, or a different incoming-transfer quantity. Metadata/summary check. |
| DT winner agreement 3.8%–4.9% vs transfer .167 | **Restate, high.** Agreement is a count-based quantity on replaceable windows; transfer is a signed amount divided by opportunity. | Report pair-specific denominators, treatment of double abstentions, ties, and action identity. DT keyed action results might suffice. |
| Six directions as six independent confirmations | **Unsupported, high.** | State that they share three fits, scenes and outcomes. No labels. |
| Missing AN \(T\) | **OK, high**, as “not found.” | Do not substitute E §7.1's cross-seed H rank correlation. It is not transfer. |

Two further distinctions matter:

- K3a resolves positive hindsight ties by outgoing slot and incoming physical ID, whereas C:D10 orders S's candidate ties by numerical slot/outside index. They must not be assumed to choose equivalent keys.
- The same physical action can have different effects in different fitted predictors. Conversely, two different actions can be near-equivalent in outcome. Neither an exact winner-match rate nor a transfer ratio identifies the response mechanism. F §3.2 demonstrates this directly.

**Can transfer be recomputed without labels?** In principle yes from identity-matched original action losses and source-winner keys. C:K3a–K3b explicitly anticipates cross-seed use of permitted saved keys/scalars. A §8 supports this prospect for DT, but actual identity-key retention and authorization must be checked.

---

## 6.5 The juxtaposition of donor ratio, \(T\), agreement and W1/H

A's table is useful as a collection of diagnostics. It creates a misleading visual progression if the reader interprets it as a sequence of progressively realizable fractions.

| Diagnostic | What changes | What is held fixed |
|---|---|---|
| Truth donor | Error direction/trajectory, subject to matching and rescaling | Recipient response menu; optimization repeated |
| Cross-seed transfer | Fitted predictor receiving the action | Source winner's physical action; same window |
| Winner agreement | Which physical action was selected | Comparison is by identity, not realized gain |
| W1 | Decision-time fitted policy rather than hindsight choice | Calibrated baseline and policy's applicable support |
| S-donor | Menu displacement source | A decision-time prior and donor policy construction, subject to its own rules |

**Verdict: Restate, high confidence.** Retain the measures, but put them under distinct headings: *sensitivity of hindsight opportunity to the target*, *portability of hindsight-selected actions*, and *realized policy gains*.

I would not create a “gap” such as donor ratio minus \(T\), or \(T\) minus W1/H, without a new estimand.

The original/calibrated-menu issue itself is already handled in F. It also follows directly from C:E1 and E §11.13, so I do not repeat its derivation here.

---

# 7. Audit of A §5: the proposed explanation of the reversal

## 7.1 Can removing N2's limit explain CG(F0)−N2?

The arithmetic is correct:

| Quantity | WF | AW | DT |
|---|---:|---:|---:|
| CG(F0)−N2, mm | +0.157 | +4.615 | +42.833 |
| 150 mm / approximate native ADE | 55.5% | 39.6% | 29.8% |

The second row is my conversion using the WOMD native scales. It is illustrative, not the actual distribution of predicted correction magnitudes.

There are two distinct problems.

### Problem A: the limit has very different relative sizes

A common absolute step grid can constrain the higher-error model more strongly in relative terms. This is an alternative explanation for the larger gap. It does not require stronger prior information or an architecture-specific advantage/disadvantage of moving through the replacement menu.

The more relevant scale may actually be the distribution of the calibrated residual or the predicted residual, not even native ADE. Neither distribution appears in A.

### Problem B: this is not a demonstrated single-change comparison

C:D11 retains each arm's own gates and tuning. It does not establish that N2 and CG share:

- selected ridge coefficients;
- residual predictions;
- the predicted-amplitude scaling convention;
- firing membership;
- thresholds;
- all hyperparameters other than clipping.

The exact 150 mm grid itself comes from A's description and its hashed code reference, not a reproduced provision of C.

**Verdict:**

- “CG's pooled improvement exceeds N2's by these amounts”: **OK, high**.
- “Removing the limit produces these improvements”: **Unsupported, high**.
- “A fixed absolute limit may be important”: **reasonable hypothesis, high**.

### Smallest satisfactory repair

For each fitted CG or N2 construction, evaluate an uncapped and capped version with **the same** fitted residual, scale and firing mask. Report their paired difference.

One such matched contrast would be more informative than the present CG−N2 comparison for testing the clipping hypothesis.

Without new outcome access, that is possible only if the losses of the requisite counterfactual trajectories are already available or the retained protected primitives permit their authorized evaluation. A §8's all-arm losses do not by themselves establish this. **Feasibility unknown; not recoverable from the printed aggregates.**

---

## 7.2 N1 equals N2: an invalid deduction

A §5 says the exact equality of the DT N1 and N2 results shows that on every N2-firing window the predicted magnitude was at least the selected step.

That does not follow.

Even if the N1/N2 **mean difference were exactly zero**, one could have paired window differences of \(+1\) and \(-1\) mm. Equality of signed averages does not imply equality of outputs on every window. Equality after rounding is weaker still.

Additionally, the retained rules in C:D11 do not establish common fitted rows and gate membership.

**Verdict: Unsupported, high confidence.**

**Smallest additional number:**

\[
\#\{w:\text{N2 fires and predicted magnitude}<\text{selected N2 step}\}.
\]

Report it by seed and outer fold, using the actual fitted transform's norm and units. A zero count would directly support the board's assertion. The weighted share would also be useful.

Alternatively, to establish equivalence of the realized applied corrections, report the maximum norm of their per-window difference together with firing disagreement.

**Can it be obtained without labels?** This is fundamentally a fitted-object/prediction calculation, not an outcome-label calculation. It could be done if the relevant fitted objects and inputs remain. A §8 explicitly says certain predicted-amplitude quantities are not saved in the current delivery. A saved gain or action ADE is not sufficient.

---

## 7.3 The residual-strength indicator and the S/C(F0) relationship

A's reported values check arithmetically:

| Quantity | WF | AW | DT |
|---|---:|---:|---:|
| \(E[f]/\bar J_0\) | 0.34% | 2.33% | 9.73% |
| \(W1/E[f]\) | 2.219 | 1.878 | 0.171 |

The first quantity is a valid descriptive **direct-policy gain normalized by native error**. It is not a direct measurement of residual-prediction strength.

The denominator is native error, while the numerator is an incremental gain beyond calibration, influenced by the learner, its scaling and applicability. It also includes zero increments on replacement-ineligible windows.

The following additional problem is not identified in A or F.

### The two plotted quantities are mathematically coupled

Let

\[
k=\frac{E[f]}{\bar J_0},\qquad
r=\frac{W1}{E[f]}.
\]

Then

\[
kr=\frac{W1}{\bar J_0}.
\]

The proposed predictor appears positively in \(k\) and inversely in \(r\). Even if S's normalized gain did not vary much across models, increasing direct-arm gain would mechanically produce an inverse relationship.

The products, using the supplied data, are approximately 0.752%, 4.385% and 1.663%. They do not exhibit the simple monotone progression apparently suggested by the two original columns.

There is also a change of comparator: \(r\) compares S with C(F0); the future hypothesis in A §8 predicts the sign of S−N6. Those are different policy comparisons. Agreement in the existing three cells does not make them the same target.

**Verdict:**

- Ratios as descriptive arithmetic: **OK, high**.
- \(k\) as an independent measure of prior strength: **Unsupported, high**.
- The three points as evidence of the proposed mechanism: **Unsupported, high**.
- The explanation as an explicitly post hoc hypothesis: **OK, high**.

**Smallest repair:** display the two numerator gains independently on a common scale, as well as their ratios. That is possible now.

For a substantive test of prior strength, use a separate, prespecified held-out predictive-quality measure of \(\hat r\), with a common feature view and scale convention if the claim is cross-model. Such a measure is not recoverable from the displayed gains. Availability of suitable stored residual diagnostics is unknown.

---

## 7.4 Native errors, calibration, weak-base and leakage explanations

### Native error ordering

The comparison 270.2, 378.9 and 502.8 mm is consistent with the WOMD reference definitions and displayed values. In the board's score and support, DT has the largest native error.

**Verdict: OK, high**, as an observed ranking; **restate** any translation of that ranking into intrinsic architecture quality.

Passing a usability gate versus constant velocity, C:E5, is not the same as matching the expected quality of a public checkpoint or another architecture.

The smallest useful comparison would be the native model versus a verified reference under the same Top-1, three-second, target-population and preprocessing rules. A public metric with a different target cohort, horizon, or min-over-modes definition would not suffice.

### “The other models use the same folds, so leakage is unlikely to explain this”

A §5 explicitly calls this an inference. It is weak evidence.

A common split rule rules out one different-split explanation, not heterogeneous sensitivity to train/evaluation overlap. Models can differ in:

- training population;
- map and context representation;
- ability to exploit near-repeated scenes;
- residual structure;
- amount and type of memorization.

The different training population is already documented by C:P1 and Next-D.

**Verdict: Restate, high.** Common folds do not exclude a model-specific overlap benefit. A label-free proximity/duplicate audit is possible from retained scene, map and training-provenance metadata. Estimating the effect of removal or refitting may require more than existing scored scalars.

### “The gain may be concentrated in a few high-error windows”

This remains a legitimate alternative. A §8 expressly says DT's scene rows can support distributions by error decile.

**Verdict: OK as unresolved, high.**

The most useful additions are:

- cumulative contribution to \(B\), C(F0), CG(F0), S and N6 by native-error decile;
- weighted positive and negative contribution totals;
- fixed-denominator leave-top-contributors-out sensitivity;
- corresponding eligible-only descriptions;
- per-seed results, not only pooled deciles.

**Feasibility:** DT rows, with separate approval. The observed-error strata must be labeled outcome-based, not a prediction-time difficulty estimator. E §§6.9 and 11.13 establish the same interpretive boundary for AN.

---

## 7.5 Linear correction versus raw hindsight headroom

There is a version of this comparison that is legitimate and more informative than the present text.

The native-relative gain of the combined calibration-plus-residual policy is \(B+E[f]\). That has the same gain origin as the raw replacement oracle. It is meaningful to ask which of these **different output classes** attained the lower average error.

The following re-expression resolves an inconsistency in A §6.

| Quantity, mm except ratios | WF | AW | DT |
|---|---:|---:|---:|
| Raw \(\bar H\) | 44.172 | 75.106 | 36.660 |
| Incremental C(F0) gain beyond \(C\) | 0.916 | 8.846 | 48.944 |
| Native-relative total \(B+\text{C(F0)}\) | 3.004 | 15.382 | 52.335 |
| **Native-relative total minus \(\bar H\)** | **−41.168** | **−59.724** | **+15.675** |
| Incremental C(F0)/raw \(\bar H\) | 2.1% | 11.8% | 133.5% |
| **Native-relative total/raw \(\bar H\)** | **6.8%** | **20.5%** | **142.8%** |

The 2.1% and 11.8% quoted in A §6 are plainly the **increment-only** ratios. The headline DT result is the **native-relative total**.

This is a direct instance of silently changing the numerator definition between examples.

**Verdict: Restate, high confidence.** The qualitative contrast survives conversion, and the correction can be made now without labels.

### What the valid comparison does and does not mean

It establishes, subject to common weights and support, that a particular calibrated continuous-correction pipeline had a lower mean loss than the mean loss of the raw hindsight single-replacement oracle.

It does **not** establish that:

- the correction broke an upper bound applicable to itself;
- it recovered more than 100% of a bounded selection opportunity;
- the extra benefit came from better action choice;
- the same statement holds on the replacement-eligible population.

The last issue is distinct from baseline comparability. The full-population raw oracle is zero-improvement on ineligible windows, whereas the native-relative correction total can benefit from calibration there.

Let \(p\) be the weighted eligible mass. For a fixed weighting measure,

\[
E[b+f-H\mid\text{eligible}]
=
\frac{E[b+f-H]-E[1_{\mathrm{ineligible}}b]}{p}.
\]

Thus **one additional signed contribution and the eligible mass** would recover the corresponding eligible-only comparison. For a newly restricted hierarchical day mean, one must instead recompute the restricted hierarchy.

**Feasibility:** DT rows if eligibility is identifiable; other cells unknown.

### Per-seed reading and uncertainty

A §5's native-total-minus-H values, 34.373 / 4.722 / 7.929, average to 15.675. The reported incremental-only gaps also average to their printed pooled result. The consistent sign across the three displayed fitted seeds is a defensible descriptive observation.

However:

- Subtracting \(B\) from the cumulative benefit is not the outcome of fitting and applying a residual correction to uncalibrated S0.
- The reported lower enclosures of 3.069 and 0.362 cannot be fully reconstructed from the supplied A table, which lacks the necessary headroom interval inputs.
- They are not paired intervals for the scientific contrast.

For the genuine native-total comparison, the appropriate common-window variable is simply

\[
J(\text{raw oracle output})-J(F).
\]

The native loss cancels algebraically in this paired variable. One should not add an independent native-error variance term mechanically. If the original enclosure used headroom reconstructed through a fixed native-error denominator, the correct remedy is a joint calculation from the original scene-level quantities.

**Verdict:** point statement **OK after qualification, high**; evidence of a paired statistical separation **unsupported by the materials**.

**Feasibility:** A §8 expressly supports a paired DT recomputation. I would request the native-total contrast as the primary supplementary calculation, not just the increment-only difference.

---

# 8. A §6: concentration, figures, exceptions and writing permissions

## 8.1 S firing frequency versus N6 benefit and loss concentration

A compares 95.16% S firing on replaceable windows with N6 gain/loss shares of 97.83% and 97.48%.

The board correctly identifies a ceiling issue. But there are two subtler questions.

### The denominators must first be matched

The natural three measures are

\[
p_s = \frac{E[1_{A_s}]}{E[1_{\mathrm{eligible}}]},
\]

\[
p_+ = \frac{E[1_{A_s}y^+]}{E[y^+]},
\qquad
p_- = \frac{E[1_{A_s}(-y)^+]}{E[(-y)^+]}.
\]

These have intentionally different denominators. The comparison is informative as **enrichment relative to window exposure** if the window measure is otherwise held fixed.

It is not valid to compare:

- an unweighted window fraction with a day-weighted gain fraction;
- a system-average fraction with a fraction formed after pooling systems;
- a fired/replaceable fraction with an unrestricted firing rate;
- count shares of positive windows with shares of positive gain amounts.

C–E do not define A's particular 97.83% and 97.48% fields. Their precise positive/negative construction, weighting and system aggregation are therefore unresolved.

### Ceiling saturation does not prove absence of targeting

Under the natural common-weight definition, the reported excesses over the firing rate are 2.67 and 2.32 percentage points. The largest possible excess, given 95.16% exposure, is only 4.84 points.

Thus the raw shares are necessarily near one, but their differences from exposure are not automatically negligible. A useful comparison is the mean positive/negative amount inside versus outside S firing, with the same weight basis.

If these really are gross monetary shares and a common exposure fraction, the relative positive-contribution densities inside versus outside would be about 2.3, and the corresponding loss densities about 2.0. These are **conditional arithmetic illustrations**, not verified new DT findings.

| Board reading | Verdict | Repair |
|---|---|---|
| S acts on nearly all *replaceable* DT windows. | **OK as reported, medium-high.** | Report numerator/denominator and weighted rate. |
| S acts on nearly all evaluation windows. | **Unsupported, high.** | Add full-support firing rate. The input eligibility count in C is prefilter and cannot be used as the final denominator. |
| Most of N6's gross gains and losses occur on S-fired windows. | **Restate, medium.** | Verify the two share definitions and full weighting. |
| Therefore S and N6 target similar types of scenes. | **Unsupported, high.** | Joint firing table, exposure-adjusted enrichment, common eligibility and difficulty strata. |
| DT provides no identifying information at all about concentration. | **Too strong, high.** | Say raw capture fractions are weakly discriminating at near-saturated firing; examine enrichment and uncertainty. |
| The corresponding claim remains a finding for WF and AW. | **Cannot be established from A–F, high.** | Supply their exposure/gain/loss shares with identical definitions. |

**Label feasibility:** DT scene values are promising for monetary shares. Actual action indicators, not just nonzero gains, are needed. Those flags' retention is not established for every cell.

---

## 8.2 The proposed main figure

A §6 suggests one column per model, eleven uses plus H, with the vertical axis expressed as a percentage of native error.

**Verdict: Restate, high confidence.**

That plot would improve scale readability but would not, by itself, fix the origin mismatch. It could give the visual impression that all bars are gains from native S0, and that H is a ceiling for all of them.

I recommend two panels:

1. **Native-relative comparison:** raw headroom \(H\), calibration \(B\), and \(B+G_j\) for the residual arms. All divided by the genuinely evaluated native mean if percentages are desired. Label H as an oracle for its own raw action set.
2. **Calibration-relative comparison:** the eleven C-relative gains and paired W2, with cost, cap and feature view identified. Do not place raw H as an applicable ceiling in this panel.

If the intended story is execution geometry, add the N6−M1 matched-direction contrast rather than relying on visual proximity of unrelated marginal intervals.

The arithmetic needed for these two WOMD point panels is already available, conditional on common support. The percentage representation for AN still needs its true held-out native denominator. Coverage and menu annotations require metadata.

---

## 8.3 K6 exception and comparability of sensitivity

A §6 reports the DT positive control as accepted by exception but not certified, including failure to recover the P1 main view and unresolved empirical-range/flag issues.

C:K6 warns that a positive-control procedure for a different policy pipeline does not certify these N6/S readers. It requires pipeline-specific evidence.

The board is right that a wholly negative observed W2 is not the argument “we found nothing because we lacked sensitivity.” Nevertheless, a positive-control weakness is not exclusively a limitation on interpreting null results. Depending on the fault, it can affect measured magnitudes or directional contrasts too.

**Verdict: Restate, high confidence.** Retain the results as the reported measurements of an exception-approved pipeline, accompanied by the exact limitations. Do not imply that the negative band itself supplies missing implementation validation.

**Smallest repair:** identify which planted faults and numerical regimes could affect W2's sign or magnitude, and which were successfully ruled out. This is a control-evidence and implementation check, potentially using synthetic outcomes without evaluation labels. It is not repaired by another ordinary confidence interval.

---

## 8.4 The “can write / cannot write” table, line by line

| A §6 row | Audit of “can write” | Audit of “cannot write” | Confidence |
|---|---|---|---|
| 1. W4 and W1 lower endpoints above zero in all four cells | **Survives as a statement about displayed endpoints.** Name the different methods and AN's descriptive status. | Correct to reject universal superiority of either correction or swapping. | High |
| 2. W2 on WOMD: one positive, one unresolved, one negative, all upper endpoints below own reference | **Survives**, explicitly conditional on the fitted systems and registered intervals. Add that AW has a positive point but unresolved direction, and the DT negative band is not an absolute-equivalence result. | Correct to reject “DT proves swapping is ineffective”; W1 is a different positive contrast. | High |
| 3. One linear correction exceeds hindsight opportunity | **Restate** as a native-relative calibrated residual pipeline versus the raw single-replacement oracle. | Correct to reject universality. The supporting 2.1% and 11.8% examples use the wrong numerator for that headline; replace by approximately 6.8% and 20.5% on the total-gain ruler. | High |
| 4. Donor ratios .73 to .79 | **Survives as a rounded description of the reported ratios**, not a common-support pooled estimate. Use .732–.791 if exact. | Correct to reject “three quarters is fake.” | High |
| 5. DT S exposure and N6 benefit share both near one | **Restate** with “on replacement-eligible windows” and the weighting/gross-contribution definitions. | Correct to reject the strong similar-targeting claim. Do not infer zero discrimination merely from saturation. | Medium-high |

---

# 9. A §§7–9: predictions, next-cell checks and verification claims

These are quantitative comparisons too, although they are not all scientific effect estimates.

## 9.1 The pre-read prediction settlement

| Forecast event in A §7 | Audit | Verdict and confidence |
|---|---|---|
| W4 point reaches \(\Delta\), prior .32 | The reported point exceeds the reported WOMD scale. This is a point event, not the lower interval reaching the reference. | **OK, high.** |
| W2 point ≤0, prior .30 | The reported point satisfies it. Distinct from the event that its interval is wholly negative. | **OK, high.** |
| \(T<.30\), prior .29 | The reported aggregate .167 satisfies it, assuming the same T aggregation as forecast. | **OK conditional on definition, medium-high.** |
| Donor ratio in [.50,.80), prior .49 | The displayed point .788 satisfies it; the displayed upper interval endpoint exceeds .80. The event is about the point, not the interval. | **OK, high.** |
| \(B-W3\in(-\Delta,0)\), prior .51 | The reported −0.207 satisfies it. Both gains originate at native S0 but use different calibration populations and application rules. | **Arithmetic OK; interpretation needs restating, high.** |
| W2 upper endpoint below reference, prior .57 | The reported upper endpoint is below \(\Delta\). Not the same event as W2 ≤0 or W2 wholly negative. | **OK, high.** |
| \(D_A>0\), prior .75, later noted .70 | The reported point is negative. Exact forecast settlement still requires the original \(D_A\) definition and immutable forecast timestamp. | **Unresolved as a reproducible forecasting exercise, high.** |

The B−W3 result implies approximately \(W3=3.598\) mm from the displayed B and difference. This is a label-free arithmetic reconstruction, not independent evidence that the correct C-train table was used.

C:D6–D7, E4 and D:W.2 show why B−W3 cannot be called the isolated effect of training versus evaluation labels: the fitting population, speed cuts, below-threshold treatment and record restrictions differ. E §11.1 expressly excludes the analogous C-train arm from AN.

### Forecast scoring

For a three-class unscaled squared-error score, a uniform forecast indeed gives

\[
(1-1/3)^2+2(1/3)^2=2/3.
\]

The reported .745, .841 and .817 are worse than this benchmark if calculated using the same three-class convention.

However, the table provides only the probability of the class that occurred, not the complete three-class vectors, scoring implementation or immutable class boundaries. I cannot independently reproduce the scores from those probabilities alone.

The prediction events also share the same fitted systems and endpoints; they are not independent forecast trials.

**Verdict: Restate, high confidence.** The statement about the three named adverse forecast settlements is plausible and partly checkable. Do not infer general miscalibration or a robust estimate of forecasting skill.

**Minimal repair:** attach the original three probability vectors, event definitions, dates and scoring convention. Metadata only; no new labels.

---

## 9.2 The new \(k\) threshold and forecasts for NDPNet/MTR

A §8's 4.8% threshold is arithmetically consistent with the rounded geometric midpoint:

\[
\sqrt{2.33\%\times 9.73\%}\simeq4.76\%.
\]

It was selected after seeing the three existing points. Freezing it now can make the next two predictions prospective; it does not make the relationship discovered on the first three points confirmatory.

| Proposed comparison | Comparability issue | Verdict and repair |
|---|---|---|
| Predict W2 sign from whether \(k\) lies below/above 4.8%, .75 per model | \(k\) measures the C(F0) policy's success, not independently measured information strength; action exposure and feature views differ. W2 uses a different direct comparator. | **Exploratory prediction only, high.** Freeze exact \(k\) formula, denominator, seed handling, equality and missingness. |
| NDPNet \(k>4.8\%\), .40; MTR \(k>4.8\%\), .15 | These are subjective probabilities for two different fitting/representation protocols. C:P5–P7 and D §3.1. | **OK as subjective forecasts, high.** Not comparable estimates of architecture propensity. |
| Both S−CG(F0) signs match W2, .75 | These share S but use different tuned comparators. A genuine robustness check, not independent confirmation. | **OK as a prespecified descriptive check, high.** Use paired points and report each comparator difference. |
| Both donor ratios .70–.82, .80 | Requires the same per-seed ratio convention and reported donor coverage. The new interval is wider than the observed historical range. | **Restate, high.** Freeze point versus interval rule and denominator convention. |
| Both \(T<.30\), .60 | Requires complete source/target identities and the specified incoming-transfer aggregation. | **Restate, high.** Do not settle a three-seed event using an available pair only. |
| Withdraw the explanatory story if \(k\) is high and W2 positive | This is only one of the possible failures of a bidirectional sign rule. | **Incomplete falsification rule, high.** Also predefine low-\(k\)/negative-W2, zero, missing and directionally unresolved outcomes. |

These forecasts should be presented as a test of a **post hoc empirical rule**, not as a test that residual strength causes the architecture reversal.

### Future models do not automatically restore the ruler

- NDPNet's C:P5 F0-29 construction is an informative comparison with DT under a more closely matched feature convention.
- MTR's D §3.1 construction is expressly different, despite having a familiar F0 name.
- D:W.1 specifies different training membership and separately adopted output semantics.
- D §3.1 uses a full-64 probability winner and actual retained-six NMS set for different purposes. These must not be silently equated with C's six-slot native winner.

A repeat in both new models would strengthen a statement about a pattern across fitted protocols. It would not, by itself, identify a common latent-prior mechanism.

---

## 9.3 A §8's proposed new exports

The proposed diagnostics are worthwhile but need more specification.

### Predicted magnitude greater than 150

A asks for how much gain comes from those windows and how many windows they are.

Report both the weighted exposure and its signed contribution:

\[
E[1_{\{g(\hat r)>150\}}],
\qquad
E[1_{\{g(\hat r)>150\}}\,f].
\]

Also report a separate count and contribution for the event that is more directly relevant:

\[
g(\hat r)>\text{actual selected clipping step}.
\]

These events need not be the same. A selected grid step can be below 150. The precise definition of \(g\), use of fitted \(\lambda\), units, mask, eligibility and gate must be frozen.

### On S-firing windows, compare actual displacement with predicted residual amplitude

This is a reasonable geometric diagnostic if:

- the same window mask and weights are used;
- the measured prior is specifically S's fitted prior;
- averaging over time uses the same trajectory norm;
- the unscaled \(\hat r\) and S's target \(\lambda\hat r\) are distinguished.

A close match in mean magnitude does not imply matching direction, temporal structure or low error. Conversely, mismatched magnitudes do not alone establish that the discrete menu caused the loss.

### Do these numbers distinguish the two competing explanations?

Not completely. They can show that large gains are associated with large predicted corrections or a small subset of windows. They do not isolate the effect of the absolute step cap from a weak native predictor, separate tuning, gating or differences in the fitted prior.

**Verdict: Restate, high confidence.** Add the matched cap contrast in §7.1 and a continuous contribution/concentration summary.

**Feasibility:** A §8 explicitly says the current delivery does not save certain needed magnitudes, while fitting-time memory contains them. These should be predeclared and exported in future authorized evaluations. The existing DT arm scalars do not demonstrate recoverability.

---

## 9.4 Verification and provenance claims

A §9 reports agreement across 262 internal DT checks and describes the old-model results as coming from earlier readouts.

**Verdict: OK as a reported reproducibility check, medium confidence; insufficient as an estimand audit, high confidence.**

A reconciliation can establish that two scripts reproduce the same calculation from the same summary. It cannot establish that:

- all columns use the intended denominator;
- the earlier analyses used the same feature view;
- the candidate menus match;
- per-seed ratios were aggregated consistently;
- a label was attached to the correct statistical estimand.

These require the contracts and field-level provenance, not another comparison of copies of the same output.

---

# 10. Verdicts on the five conclusions

## Conclusion 1

> The advantage of swapping over direct correction cannot be generalized across architectures.

**Verdict: Survives as a warning against generalization, but should be restated if intended as an architecture finding. Confidence: high.**

The principal comparison is well motivated: the sign of W2 is not uniformly positive. The negative DT result is direct evidence against claiming that S always outperforms this N6 construction in the measured configurations.

But the cross-model contrast does not isolate architecture. Native error, training population, representation, eligible menus, prior fitting and control validation also vary.

**Suggested wording:**

> In the evaluated configurations, the incremental gain of the tuned single-replacement policy over the tuned direct-correction policy was not uniformly positive. The WOMD interval lay above zero for Wayformer, included zero for AutoBot, and lay below zero for DenseTNT. On the held-out AutoBot nuPlan recordings, zero lay below both registered nominal bands. These are comparisons of the fitted policy bundles, not an identified architecture effect.

---

## Conclusion 2

> DT's S is below all ten same-prior direct corrections in the pooled estimate, while in the other two WOMD models it is above all ten; the reversal is not dependent on N6.

**Verdict: The rank finding survives. “Same prior” and the interpretation of the robustness need restating. Confidence: high.**

The point ranking is verified. The exact fitted-prior identity is not. The ten controls are neither independent nor opportunities to conclude simultaneous statistical separation.

**Suggested wording:**

> In the pooled WOMD point estimates, S ranked above all ten tabulated direct-correction variants for Wayformer and AutoBot, and below all ten for DenseTNT. Thus the observed reversal is not peculiar to choosing N6 as the comparison arm. The variants share a within-model residual-feature family but can differ in fitted predictions, scales, gates and tuning; the ranks are descriptive.

Retain the seed-08 exception to the DT all-ten ordering.

---

## Conclusion 3

> An ordinary linear residual correction exceeds the hindsight best of the whole single-swap menu.

**Verdict: Survives only with an explicit common origin and action-class qualification. Confidence: high.**

The pooled native-relative comparison and the reported three seed signs support an interesting finding. It should not be framed as exceeding a bound that applies to the direct correction itself.

**Suggested wording:**

> For DenseTNT, the native-relative mean gain of the calibrated residual-correction pipeline exceeded the mean raw single-replacement hindsight opportunity in each of the three fitted instances. The corresponding ordering was reversed for the other two reported WOMD predictors. The comparison is between different output classes, includes calibration on nonreplaceable windows, and has not yet been given a paired interval for the difference.

The two old-model percentages should be converted as shown in §7.5, or omitted.

---

## Conclusion 4

> The stable four-cell finding is that replacing the error and reoptimizing retains 73–79%, and transferring a winner across seeds retains 11–41%.

**Verdict: Survives as a descriptive range of the reported ratios; does not survive as evidence of a common retained fraction or a common mechanism. Confidence: medium-high.**

The arithmetic and ranges are plausible at the stated rounding. The donor support and averaging rules matter. For the AN donor construction and old WOMD definitions, supplementary verification is required.

**Suggested wording:**

> Across the four reported configurations, the separately computed raw-menu error-donor ratios ranged from .732 to .791. For the three WOMD predictors, reported cross-seed hindsight-action transfer ratios ranged from .108 to .414. The first diagnostic reoptimizes a recipient menu against constructed residuals; the second evaluates a fixed action from another fit. Neither ratio measures deployable selection performance or a causal fraction of the hindsight gain.

For wording tied to the registration, retain the cell-specific donor coverage and incoming-transfer conditions.

---

## Conclusion 5

> Shift the emphasis to hindsight opportunity not being evidence of selection value; treat swapping's advantage over direct correction as architecture-specific, and position this as an audit rather than an S-method paper.

**Verdict: Substantially survives as an editorial recommendation. The claim about evidence should be slightly more precise. Confidence: high.**

H provides evidence of an opportunity in a specified action set. It does not, by itself, establish decision-time recoverability or incremental value over a feasible direct-output baseline. The donor experiment also does not show that the opportunity is spurious.

**Suggested wording:**

> A hindsight oracle quantifies opportunity within its specified action set; it does not establish how much can be recovered at decision time, or whether a selection policy adds value over an alternative output correction. We therefore report the opportunity, its sensitivity to placebo targets and transfer, and the incremental gains of the tested policies separately. The present evidence favors an audit of these distinctions rather than a universal claim for the S policy.

This is consistent with C:E1–E4, Next-A/B, and D §1.

---

# 11. Audit and replacement of the proposed abstract

The proposed text was:

> Across three architectures on WOMD and one on held-out nuPlan, choosing the best single-agent swap in hindsight lowers the error by 7–20%, yet re-optimising against another scene's error yields 73–79% as much. A decision-time swap policy improves on the calibrated prediction in all four cells, but its advantage over a direct correction that uses the same prior changes sign with the architecture.

I would **not approve it as written**.

| Clause | Verdict | Reason |
|---|---|---|
| “Across three architectures on WOMD and one on held-out nuPlan” | Restate | Three distinct architectures in total, with AutoBot also evaluated on held-out nuPlan. Shared WOMD scenes and different fitting regimes should not be presented as four independent samples. |
| “Choosing the best single-agent swap in hindsight lowers the error by 7–20%” | Unsupported as a four-cell evaluated-error range | AN's evaluated native denominator is missing. Also, the oracle includes no action; it does not force a swap. |
| “Re-optimising against another scene's error yields 73–79% as much” | Restate | Matched/rescaled true residuals, potentially different donor numerator support, and a mean of per-system ratios. It is not unconditional error substitution. |
| “A decision-time swap policy improves on the calibrated prediction in all four cells” | Restate | Positive observed W1 values and displayed lower limits support a descriptive claim. E §§3.4 and 4.1 prescribe more restrictive AN wording and explicitly reject ordinary inferential language. |
| “Direct correction that uses the same prior” | Unsupported in the natural strong sense | Common source/features do not establish identical fitted priors. S also has additional candidate-output information. |
| “Changes sign with the architecture” | Restate | Describes observed policy results; does not separate architecture from the accompanying protocol and fitted predictor. AW's own WOMD sign is unresolved by its interval. |

### Suggested abstract wording using the present evidence

> We audit hindsight single-agent replacement in three fitted trajectory predictors on WOMD and in AutoBot on held-out nuPlan recordings. Across the four evaluations, the reported ratios of re-optimized replacement opportunity under matched donor errors to true hindsight opportunity ranged from 0.732 to 0.791. The decision-time replacement policy had a positive observed gain relative to calibration in each evaluation. Its incremental gain over a separately tuned, S0-based direct correction was not uniform: on WOMD, the paired intervals were above zero for Wayformer, included zero for AutoBot, and were below zero for DenseTNT. On the held-out AutoBot recordings, zero lay below both nominal bands for this contrast. These comparisons concern the tested policy bundles and do not identify an architecture effect.

**Confidence: high** that this is better aligned with the evidence, subject to verification of the old placebo definitions. For formal manuscript use, the AN results still need their exact registered population header, per-system values and nominal-band wording from E §§3.3–3.4.

If the held-out native denominator is recovered and confirms A's percentage, the native-error range can be restored, explicitly labeled as raw-menu hindsight opportunity relative to each evaluation's own native mean.

I would also consider including the cost asymmetry in the abstract or the immediately following paragraph, because the S versus N6 comparison is scientifically more interesting when readers know that S can examine the replacement menu.

---

# 12. Definitions that cannot be determined from the materials

This is the outstanding documentation request I would return to the project owner. Some definitions are partially reconstructed from C or D, but that is not a substitute for the controlling old-model text.

| Missing or incomplete definition | Why it matters | Where to look |
|---|---|---|
| Exact AutoBot and Wayformer WOMD menu cap, outside candidate rules, edits and tie handling | Establishes action counts, physical comparability and eligibility. | A04, base WOMD registration and model-specific adapters. |
| Exact old WOMD F0 column lists and native-score conventions | Establishes whether a supposed shared prior changes across models. | A04 §§5–6 and feature manifests. C:P5–P6 describe the original-versus-adapted distinction. |
| Actual retained, scored-final, replaceable and abstaining counts for every read model/seed | Needed for denominator equality and exposure conversion. | Reader summaries; C:P1 requires these, but does not supply final results. |
| Exact passing seeds for each old WOMD quantity | Required for every pooled endpoint and transfer comparison. | A04 §7, usability receipts. C:E5–E8 and D:W.2 describe the rule. |
| Equality of fitted residual predictions across S, N6, C(F0), CG and N1–N5 | Central to the interpretation of the direct-arm comparisons. | Per-fold fitted objects, chosen rows and prediction fingerprints; A04 §6. |
| Exact C(F0), CG and N1–N5 transforms, scale grids, candidate gates, tie rules and units | Needed to verify “only difference is clipping” and the N1=N2 explanation. | A04 §6 and the code represented by A's C09. |
| Actual selected hyperparameters and firing frequencies | Equal tuning opportunities do not imply equal selected fits. | Frozen tuning tables. E §§9.3 and 11.6 specify some for AN. |
| \(D_A\) definition, normalization, missingness and WF bound derivation | Presently prevents an apples-to-apples firing-window comparison. | Specific analysis addendum or supplementary reader that produced A's C03/C04. Not found in C–E. |
| Definition and seed aggregation of the 97.83%/97.48% shares | Needed to distinguish monetary shares from event-count shares and pooled from averaged ratios. | Supplementary concentration analysis, not reproduced here. |
| AN full held-out native-error mean used in the 20.2% row | Necessary for the abstract's percentage range. | Existing AN authorized output, not the E §1.4 development scale. |
| Exact AN raw-oracle, truth-donor and averaging protocol | E covers the held-out policies but does not fully document the truth-residual placebo used in A. | Earlier Stage 2/Policy/CL240 definitions and held-out supplementary results. |
| Per-seed donor-defined supports and donor-empty counts | Needed to align numerator and denominator. | A04 item 12a, C:E9 and actual item-12 outputs. |
| Ordinary WOMD transfer ratio denominator, overall \(T\) pooling, and exact fields with 95% bands | Prevents confusing signed-gain bands with point-only ratios and complete three-seed transfer. | Base item 7 and A04 item 10/§§7–8, actual field dictionary. |
| Exact winner-agreement rule, including double abstention and ties | Agreement percentages otherwise have ambiguous denominators. | Transfer reader and registered implementation. |
| Band level and aggregation for DT B, donor ratio, other non-W control results | A's general “95% paired bands” header is not sufficient for every auxiliary quantity. | A04 interval-scope tables, actual output metadata. |
| Joint resampling identities across architectures | Required for a paired cross-model difference on common WOMD scenes. | Resampling manifests and final scene-key digests. |
| Numerical preread forecast vectors and original class boundaries | Required to reproduce Brier scores and settlement. | Original timestamped prediction documents. |
| Actual retained DT firing flags, predicted residuals, donor values and fitted objects beyond gains | Determines which supplementary calculations can be carried out without labels. | Custodian's actual approved field inventory, not just the code line containing `action_ade`. |

**Confidence: high** that these items are not settled by the supplied materials. Some may exist in the linked documents; their absence here should not be mistaken for evidence that the underlying study failed to record them.

---

# 13. Other comparability checks I would add

## 13.1 Separate opportunity exposure from policy success

Even with an identical score and correct zero extension, the all-window average combines how often a model has a legal replacement with performance when it has one.

With a common fixed evaluation measure, for any zero-extended incremental gain \(g\),

\[
E[g]=p_{\mathrm{eligible}}E[g\mid\mathrm{eligible}].
\]

For a policy returning C on abstention,

\[
E[g]=p_{\mathrm{eligible}}
p_{\mathrm{fire}\mid\mathrm{eligible}}
E[g\mid\mathrm{fire}].
\]

Report all three factors alongside the registered all-window result.

This can reveal whether cross-model magnitude differences arise from:

1. eligibility;
2. gate behavior;
3. gain conditional on action.

It cannot by itself reverse the sign of a fixed-support mean simply by multiplying by a positive exposure fraction. It can materially change the magnitudes and threshold classifications. Different eligible populations can also change the underlying conditional means.

For AN, use the original evaluation weights for this accounting identity. Do not substitute independently reweighted conditional day means without reconciliation.

**Feasibility:** existing scored rows and gate flags, if retained. **Confidence: high.**

---

## 13.2 Standardize the candidate-count comparison without claiming to standardize architecture

I would add a descriptive panel on common eligible WOMD scenes with:

- the empirical distribution of \(nL\);
- common-support raw headroom;
- headroom for matched numbers of replacement candidates;
- a rule for matching outgoing and incoming candidate exposure;
- count-matched translation controls where already registered.

C:K2 and D §5's “Good-action width; candidate-count alignment” supply precedents.

Raw oracle subsampling can be calculated from keyed raw action losses without new labels where retained. This is useful for diagnosing search-volume effects.

But it is not the same as correcting the training and native-input difference associated with K14 versus K31. C:Next-D is explicit on this point.

**Confidence: high.**

---

## 13.3 Distinguish three questions currently collapsed under “selection value”

There are already suitable approaches in the supplied registrations.

| Question | Better comparison |
|---|---|
| Does this full swapping strategy outperform this direct policy? | W2, as currently registered. |
| Does choosing the particular replacement add value beyond firing on those windows? | S versus A-S, the exact same-fired-window uniform replacement control in E §§6.7–6.8. |
| Does access to replacement-prediction information improve a fixed executor? | C:Next-A, comparing a fixed N6 learner with and without the registered menu summary. |
| Does the discrete menu itself help execute an identical residual direction? | C:Next-B, with identical fitted residual predictions and explicitly matched or separately tuned execution rules. |
| Does principal-axis restriction help, conditional on firing and scale? | N6 versus M1, C:D12 and E §11.12. |

These are not alternate names for W2.

In particular, if the goal of the audit is to establish whether the identity of the selected agent matters, S−A-S is more directly relevant than S−N6. The AN comparison is already registered; its numerical result should be requested before designing additional tests.

**Confidence: high.**

---

## 13.4 Check raw action semantics, order effects and winner changes

A swap can change several things:

- which input object is present;
- the position of other objects in a compacted input;
- the underlying predicted trajectories;
- which trajectory wins the native Top-1 score.

D §3 describes the compact-edit versus in-place distinction. C:K7 provides a raw intervention accounting using the same physical action and order control; C:Next-C addresses the absence of automatic cross-action mode correspondence. D §§3.1 and 7 give the MTR-specific winner and native-anchor issues.

Consequently, a successful swap is not automatically evidence of identifying a causally important agent. Nor is the displacement necessarily a smooth correction of the original winning trajectory.

At minimum:

- report order-control effects beside replacement effects;
- disclose winner-switch rates and tie treatments;
- distinguish an outcome-selected native mode from a physical trajectory correspondence;
- keep the raw order decomposition separate from calibrated realized outcomes.

**Feasibility:** some raw quantities can be recovered from keyed action results. New mixed-coordinate or fixed-query losses may not be recoverable from scalar Top-1 ADEs. D §7 explicitly gives an example of a necessary additional retained scalar.

**Confidence: high.**

---

## 13.5 Use paired cross-model differences only after establishing common evaluation support

A comparison in adjacent columns does not establish that the difference between the columns is resolved.

For common WOMD scenes, an appropriate descriptive cross-model estimand might compare the per-scene, seed-averaged W2 contributions,

\[
d_w = W2_{\mathrm{model\ 1},w}
      -W2_{\mathrm{model\ 2},w}.
\]

One could then resample common scene identities jointly.

This would improve the evidence about differences between the **two fitted protocols**, not establish an architecture effect. It also requires a declared policy for different eligibility and passing-seed populations.

For WOMD versus AN there is no corresponding common-scene pairing; the datasets have distinct units, weighting and sampling dependencies. A numerical difference between their means remains descriptive unless a separate estimand is defined.

**Feasibility:** unknown across the old models. DT rows alone do not suffice. **Confidence: high.**

---

## 13.6 Audit the seed aggregation of every ratio separately

A pooled point contrast is linear. An averaged ratio is not.

For each ratio, the export should specify one of:

\[
\frac{\operatorname{mean}_s U_s}{\operatorname{mean}_s H_s},
\qquad
\operatorname{mean}_s \frac{U_s}{H_s},
\qquad
\operatorname{mean}_{s,w}\frac{U_{sw}}{H_{sw}},
\]

together with the zero-denominator rule. These are different estimands. In the last case, structural zeros and tiny denominators can be particularly problematic.

The board already acknowledges that the W1/H row is a ratio of means. It does not make the analogous averaging distinctions equally visible for donor ratios and \(T\).

Always print the systems contributing to each numerator and denominator. A three-seed board header is not proof that every derived quantity uses all three.

**Feasibility:** often an existing per-seed summary check. **Confidence: high.**

---

## 13.7 Correct two inconsistencies in the one-page research logic, B

Although A is the primary audit target, B contains two claims that would transmit the comparability problems directly to the paper.

### “All arms use the same predicted residual”

Replace with:

> Within each fitted model, the residual-policy arms use a shared feature-information family and fold scheme where specified, but can select different fitted priors and gates. S additionally queries the real replacement predictions.

This follows from C:D10–D11, E3, Next-B, and E §§2.3–2.4, 11.6.

### “Each seed's evaluation truth is read only once”

C's r3 revision and T1–T4 explicitly provide up to three separately approved reads for the new WOMD models: main, specified noise subset and display-only curves. This differs from the earlier A04 arrangement.

A narrower accurate statement is:

> Each registration specifies a restricted truth-access process. The main policy results are computed in the designated main evaluation access; the newer WOMD adaptations separately authorize specified noise and display-only accesses.

B's description of secondary metrics also needs comparator-specific wording. Its Wayformer endpoint-error example compares native versus S, whereas the other endpoint examples report W4 or W2. This does not establish that the W2 sign itself replicated under endpoint error. Six-mode metrics introduce another action/output selection convention and should remain separate.

**Confidence: high.**

---

# 14. Recommended recovery order without reopening evaluation labels

The project has enough existing evidence to make several material corrections immediately. I would prioritize them as follows.

| Order | Deliverable | Scientific value | Label requirement |
|---|---|---|---|
| 1 | Recover AN's actual held-out native mean and exact source of the 20.2%. | Resolves an abstract-level denominator problem. | Existing authorized summary if available; otherwise leave unknown. |
| 2 | Publish the per-cell provenance strip: final support, eligibility, cap, candidate count, feature view, passing seeds, calibration source and band method. | Makes all adjacent-column comparisons interpretable. | Primarily metadata and existing counts. |
| 3 | Replace “identical predicted residual” with the correct common-feature-family description; check fitted-object equality separately. | Prevents overclaiming the mechanism of W2 and all ten rankings. | Wording now; fitted-object metadata if available. |
| 4 | Convert all direct-versus-H examples to native-relative totals and correct the two earlier-model percentages. | Preserves a strong finding while eliminating a numerator inconsistency. | Now. |
| 5 | Recover the exact \(D_A\) definition and output the joint firing/contribution table. | Tests the board's account of where the reversal occurs. | Metadata and DT rows if flags retained. |
| 6 | Compute DT's paired native-total-minus-H interval, S-minus-direct contrasts and contribution concentrations. | Strengthens the most consequential model-specific result. | DT rows, expressly subject to additional approval. |
| 7 | Verify donor support, seed averages, six directional transfer denominators and which intervals actually have 95% coverage labels. | Establishes whether the second main narrative is being measured with a common ruler. | Existing auxiliary summaries and field definitions where retained. |
| 8 | Before new-model scoring, retain selected steps, fitted prediction identity, actual clipping incidence, firing overlap and signed threshold-stratum contributions. | Makes the proposed mechanism testable rather than inferred from separately tuned gain differences. | Prospective output design; do not assume current scalar retention suffices. |

## Bottom line

The paper has a defensible core result even after applying this audit:

> **Hindsight opportunity, portability of hindsight-selected actions, and realized incremental policy gain are different quantities. The tested direct correction is a relevant baseline, and the observed benefit of the tested replacement policy over that baseline is not uniform across the evaluated fitted systems.**

What the present evidence does **not** establish is that a common learned residual was executed in two different ways and that architecture determined which execution geometry won.

That difference in wording is substantive. The first statement is a well-supported audit contribution. The second is a mechanism claim that the existing comparisons were not designed to identify.