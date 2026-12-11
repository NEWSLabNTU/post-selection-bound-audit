# CL159 — independent review of policy-stage registration v0.2

Review date: 2026-11-13 (Asia/Taipei). This is a document and source-code inspection only. No research code was executed, no results were re-analysed, no network or server was accessed, and no files outside the permitted reading list were opened. The only created file is this review. Findings concern the draft as written, including proposals; settled user decisions are checked for fidelity, not reopened.

## Read-file inventory and verified SHA-256

Every source hash below was computed and matched before its contents were read. The prompt exists as `PROMPT_CL159_policy_registration_cross_review.md`; the supplied spelling with a directory separator before `.md` did not resolve. The actual prompt's hash matched exactly. Evidence references below use the short names in this inventory; sections or function names identify the inspected passages. Some long documents were read in relevant excerpts rather than every unrelated section.

| Short name | File read | Computed SHA-256 |
|---|---|---|
| Prompt | `D:\Codex\2026-10-23\task-5\cl159_policy_registration_cross_review\PROMPT_CL159_policy_registration_cross_review.md` | `adae007a8fb1728e09c0a88ba526b635692eac68a71da560fc079daefc45102f` |
| Draft | `D:\Codex\2026-10-23\task-5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v0_2_DRAFT.md` | `92eee6d1e97a12ec2516d6061c70d3c607bb5e7f630c89a146a08b8b6c15df3a` |
| Amendment | `D:\Codex\2026-10-23\task-5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md` | `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd` |
| Addendum 1 | `D:\Codex\2026-10-23\task-5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_ADDENDUM_01.md` | `7f8aeb9bd1519902ea5d4b4f8ef50aab18bbf718db987b44a7fd5a20507448c5` |
| Addendum 2 | `D:\Codex\2026-10-23\task-5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_ADDENDUM_02.md` | `ad6966a2ae49eb361e8337bb2922a3b31b9960b60e595b8013e57caff2993d78` |
| Addendum 3 | `D:\Codex\2026-10-23\task-5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_ADDENDUM_03.md` | `ebd3ebacc8c15b4f418ac2288bebbc4a3a5708e79f819253c4d37818409ee39b` |
| V1.2 | `D:\Codex\NewsLab RTX5090\冻结实验协议与数据边界\EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_2.md` | `9e69eb484969e2f9bf224880da41befdcbb4d35f8c71eeacc8a0110b504c9583` |
| STAT | `D:\Codex\NewsLab RTX5090\冻结实验协议与数据边界\STAT_INFERENCE_REGISTRATION_V1.md` | `a7cbd8224031560805994ebc0d566ac164a5eb42b26d05e2a95c79493cfac2ca` |
| F1 specification | `D:\Codex\2026-10-23\task-5\plan_2026-10-31_first_training\F1_SPEC_v1.md` | `ece4f5c3ad3d80915e44f498bada5e1872fc3b500ce5ebddb3e7ffaef61fd9e0` |
| v0.70 | `D:\Codex\2026-10-23\task-5\cl70_stage2_protocol\STAGE2_PROTOCOL_OF_RECORD_v0_70_DRAFT.md` | `63919e86d353643e068c37bd4b0a5892890331a50936ed382feedd30cdedd283` |
| Rulings | `D:\Codex\2026-10-23\task-5\cl156_policy_stage_registration\RULINGS_2026-11-13_1615_1722_policy_draft_items.md` | `bf0ca875055a1a98c6759b4bebcf4e56911f4ce00ab74ab28ec697b784133318` |
| Matrix V0.3 | `D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\policy_design\POLICY_INPUT_DATA_COST_MATRIX_CANDIDATE_V0_3_2026-10-24.md` | `036bb611d6ed80a2a2c98e2026d74e4038de1eacfa51e76dbc81776c326eded1` |
| Q2 lock | `C:\Users\12254\Documents\Codex\q2_supplement_v3\Q2_core_lock.md` | `6fba36332c3dcc08807c0745d686f108320c820901650e5d1f2c3d489d6e200b` |
| Q2 actions | `C:\Users\12254\Documents\Codex\q2_supplement_v3\implementation_v1\make_actions.py` | `ba70c2547a9f998117d025572fadd04eecf1b394137b7c4b4ce0ed27f938ce3c` |
| Q2 training | `C:\Users\12254\Documents\Codex\q2_supplement_v3\implementation_v1\train_select.py` | `9a20d4d2679c6135ad7b9512a81d260ba8d1a63d24c30fdb2bb33a4b379b1b7e` |
| Q2 features | `C:\Users\12254\Documents\Codex\q2_supplement_v3\implementation_v1\upstream\features.py` | `f34ca78667d2ab7ad9a08e4f7bec64a39e5b9cf5d09df855f44e753b951f7988` |
| CL156 | `D:\Codex\2026-10-23\task-5\cl156_policy_stage_registration\REPORT_CL156.md` | `771d7d1c535dd9fa5541b7853a4358a3619a1e57f1aa157173c1b8268af5573e` |
| Candidate features | `D:\Codex\2026-10-23\task-5\cl156_policy_stage_registration\policy_features.py` | `978469e10b18181d1904381971a5a6e9acd83a5556d79c03597cbe5898f6e7a3` |
| Fold table | `D:\Codex\2026-10-23\task-5\cl156_policy_stage_registration\results\out\folds.csv` | `7eba2e8a4e2194c5466bf705a67aa6136ca9b0cd99287e9b9577280cdff39ddf` |
| CL152 | `D:\Codex\2026-10-23\task-5\cl152_seed2_oracle_descriptives\REPORT_CL152.md` | `dafd75a5535648be0eb5f9871ffb3fbb3d3c6e927de3e6db7add677fd2ceeebd` |
| CL155 | `D:\Codex\2026-10-23\task-5\cl155_seed2_posthoc_analyses\REPORT_CL155.md` | `1b710607672e920479a2f2bdd5637547f17d20bb4b91327fdd10fd7521c39a93` |
| CL158 | `D:\Codex\2026-10-23\task-5\cl158_seed2_posthoc_round2\REPORT_CL158.md` | `1140f7df58da8850edbadf1522ad12e1694fdfb918f4d6b44c87966928ec16bb` |
| CL157 response | `D:\Codex\2026-10-23\task-5\cl157_external_view_seed2_posthoc\response_codex\response.md` | `431fae833cce56e9d6d73d559f8d48057e37557c3648fe98c06959c84990b708` |

## Findings, in R1–R8 order

### R1. Fidelity to upstream

The following is the citation audit, including statements that do not generate findings.

| Attribution in the draft | Check against the permitted source |
|---|---|
| P1 policy set and SR-error status | Faithful to Amendment A0/A10. The older V1.2 signed-response requirement is expressly superseded there. |
| P1 theta definitions, units, aggregation | Faithful to F1 specification §1; the equations are checked separately under R5. |
| P1 three paired systems, separate evaluation and averaging | Faithful to Amendment, Part B general provisions. P5's derived fit seeds are a new implementation proposal, not a verbatim upstream seed specification; they must remain identified as such. |
| P1 waiting for all seeds and fixing Delta first | Faithful to Amendment Part B and Part C Q5 as a prospective rule. P0 discloses an already-viewed R_swap expectation; it must not imply that this historical exception never happened. |
| P1 G_direct OOF threshold selection | v0.70 §6 contains the stated criterion. Amendment A0 confirms vehicle-day grouping; A9 adopts separately cited minimal wording, whose full source is outside the reading list. Nested tuning is the present proposal, not a rule already in those sources. |
| P1 fold assignment | Faithful to V1.2 §6.1. CL156 §5 and the bound fold table agree with the stated fold sizes and the adopted day spelling. The unverified-city stratum remains explicitly proposed. |
| P1 information boundary and one predictor call | Faithful to V1.2 §6.2. |
| P1 N_w <= K, including P_del | Faithful to Amendment A0/B9. Distinguish action eligibility from evaluation eligibility as in F4. |
| P1/P4 forced-action diagnostic | The definition has lineage, but its claimed registered status is not established by the cited sources: F3. |
| P1 B-line final training | Faithful to STAT §4.1, with the policy names updated by Amendment A0/A10. |
| P1 positive control | Accurately quotes v0.70 §8; P7 subsequently narrows the set: F21. |
| P4 R_swap | Faithful to V1.2 §4.4 and Amendment B2.3 absent the additional P3 gate: F2. |
| P7 B* | Candidate set, matched subset, strict tie order, and three-system average agree with V1.2 §4.4 and STAT §4.1.8. Descriptive status agrees with F1 specification §1. Using nested actions is expressly a new proposal. |
| P3/P5/P11 settled rulings | Removal of size columns, MSE fixed rather than tuned, ranking only exploratory, and the chosen `vehicle_day` spelling faithfully reflect Rulings. No objection to those settled decisions. |
| P9 B-line sealing | Consistent with STAT §4.2. Deferring A-line confirmation details to 7b does not itself authorize any confirmation fitting or access. |

#### F1 — SHOULD-FIX — R1 — The upstream list omits the binding third addendum

**Draft location and exact quote:** Opening, `及其补充说明 1（7f8aeb9b）、2（ad6966a2）`.

**Evidence:** Addendum 3 expressly governs the second round of post hoc work, labels it exploratory and outside the confirmatory family, and identifies CL157 as its source. P0/P5/P7 refer to that work, but the opening's upstream inventory stops at Addendum 2.

**Replacement:** “Binding upstream documents include Amendment v1.0 and Addenda 1, 2 and 3, with their full hashes. CL158 retains Addendum 3's post hoc, nonconfirmatory status.”

#### F2 — BLOCKER — R1 — The new universal ego-validity gate changes registered policies

**Draft location and exact quotes:** P3, `ego 的第 19 或 20 帧无效的窗口：所有策略弃权，单独计数。`; P4, `每个合格窗口在全部合法替换上均匀随机` and `在每个合格窗口执行它排第一的动作`.

**Evidence:** V1.2 §4.2, Amendment A0/B9 and Matrix V0.3's R_swap row condition random action on legal swaps, not two-frame ego validity. P2 still defines eligibility solely as N_w > K. Thus P3 adds a gate to the registered R_swap and the purported gate-disabled diagnostic, although their P4 definitions say otherwise. The absence of this case in dev (CL156 §7.5) does not settle the future rule. Candidate features `ctx_vec` and `hcv_window` actually raise errors for invalid ego frames rather than returning the proposed universal abstention.

**Replacement rule:** Keep R_swap's legal-action rule unchanged. State H_cv's own inability to score an invalid-ego window explicitly. For learning policies and their forced diagnostic, require the feature preflight to stop on this unsupported input and record it, rather than silently change the registered action domain; any alternative fallback or common gate must be explicitly approved as a change to the relevant upstream policy rules. Do not describe that change as merely implementing existing registration. Make the final feature code and policy definitions use the same approved rule.

#### F3 — SHOULD-FIX — R1 — “Registered” overstates the demonstrated provenance of the forced scorer

**Draft location and exact quote:** P1, `强制出手诊断：G_direct 关闭弃权门的版本，独立封存，只作次要诊断。[已登记：v0.70 §6；policy_design V0.3 选择准则第 2 条为候选稿]`.

**Evidence:** v0.70 calls §6 a pending policy family; Matrix V0.3 is explicitly not frozen and its selection rule 2 labels the choice of G_direct-MSE as the diagnostic scorer pending. Amendment A0 confirms the main policy set, but the permitted evidence does not establish a separate approval of this diagnostic scorer. This is a provenance uncertainty, not an objection to reporting it.

**Replacement:** “Proposed operationalization of the forced-action diagnostic described in v0.70 §6: use G_direct as specified below.” Alternatively bind the actual approval that made this choice registered; do not use the candidate matrix as proof of that approval.

#### F4 — BLOCKER — R1 — “Eligible” has two incompatible meanings at the day denominator

**Draft location and exact quotes:** P2.1, `合格窗口：N_w > K 的窗口`; P7.10, `B11 的日级 Spearman（H_d 对 U_{p,d}），规则照冻结稿。`.

**Evidence:** V1.2 §§2.3/5.1 and STAT §5.5 retain supervision-qualified N_w <= K windows as zeros, including a day containing such windows only; NA applies to a day with no evaluation data. Amendment B11 itself juxtaposes “no eligible windows” with retaining all-structural-zero days. Importing the draft's new N_w > K meaning into that phrase can remove zero days from U, selection and correlations. P2's zero extension must not be defeated by an ambiguous day-level exclusion.

**Replacement:** “Evaluation windows are the registered, scoreable ego windows; swap-eligible windows are their N_w > K subset. A day with evaluation windows but no swap-eligible windows remains in the all-window mean with zero policy gain. Only a day with no evaluation windows is NA. Eligible-only, executed-only and other conditional reports state their own retained recording/day sets.” Clarify the inherited B11 terminology in the same way and retain its H_cv/G_direct policy scope.

### R2. Determinism

Several basic cases already are fixed: S0 never acts; action ties use outgoing slot then incoming UTF-8 ID order; H_cv abstains if either side has no scoreable object; equality at a finite threshold abstains because the comparison is strict `>`; rho = 1.00 uses negative infinity rather than the minimum score. The fold table fixes the actual development assignment. These do not resolve the following remaining choices.

#### F5 — BLOCKER — R2 — Standardization is not yet a unique fitted transformation

**Draft location and exact quote:** P3, `均值与标准差只在当次拟合的训练日上算，用 P5 的样本权重；标准差小于 1e-6 的列记 0。`.

**Evidence:** P5 supplies relative sampling weights, not a weighted variance convention. Weighted population variance, frequency-weight correction and an estimate from sampled batches differ. It is also not explicit whether a column classified constant during training stays zero for held-out inputs that vary. CL156 §7.11 expressly says standardization was not implemented; its descriptive window-equal SD is not P5's fitting SD.

**Replacement rule:** For each fit and each policy's own training action table, normalize the exact P5 row weights by their sum; compute weighted population mean and variance in float64 over the complete training table, not sampled batches. Store the training-derived mask sigma < 1e-6. For those columns output zero on every subsequent input; otherwise subtract the stored mean, divide by stored sigma and clip to [-10,10], then cast to the specified model dtype. Define zero training mass as a stopped fit, never a silently fitted all-zero model.

#### F6 — BLOCKER — R2 — A seed and 10,000 snapshots do not specify the training trajectory

**Draft location and exact quotes:** P5, `按权重有放回地抽批，批内不再加权。`, `一次训练到 10,000 步，在三个步数各存一个快照。`, and `随机种子 = s × 100 + 10 × a′ + b′。`.

**Evidence:** P5 fixes steps, batch size and two AdamW parameters, but not row enumeration, RNG algorithm/streams, initialization, optimizer defaults, gradient clipping, scheduling, LayerNorm settings, reduction, snapshot timing or deterministic backend settings. Q2 training `trajectory` clips gradient norm at 5 and `main` sets deterministic/TF32 options; “same structure” does not incorporate these training choices. A shared seed does not make NumPy sampling and torch sampling identical. Recording versions after a fit cannot resolve these choices from the text.

**Replacement rule:** Bind an exact fit specification before label access: rows sorted by window ID UTF-8 bytes, then slot and candidate ID; exact normalized weights; one named RNG and sampling algorithm with independent initialization/sampling streams; explicit LayerNorm/linear initialization and AdamW options; constant learning rate or a named schedule; explicit clipping or none; one optimizer update per step with a snapshot immediately after updates 1,000/3,000/10,000. Specify dtype conversions and deterministic settings on the chosen platform. State the final OOF fits use (a'=5,b'=held-out fold), and the final all-day fit (5,5); label these as derived substreams of system s. Store all fit seeds and data hashes. Cross-platform bitwise equality need not be promised, but the within-platform recipe must be fixed.

#### F7 — SHOULD-FIX — R2 — The stated day-weight consequence is mathematically false

**Draft location and exact quote:** P5, `这样每个训练日的总权重相同、日内各 recording 相同、recording 内各窗口相同，与日等权的估计目标一致；不合格窗口没有动作，但计入分母。`.

**Evidence:** The preceding formula gives a retained action weight 1/(R_d W_dr A_w). Summing only trainable actions on a day yields (1/R_d) times the sum over recordings of their trainable-window fractions, not a constant across days. This is a symbolic consequence of P2/P5, not a re-analysis of any results. Renormalizing within each day to make the quoted claim true would change the proposed objective.

**Replacement:** “Each evaluation window has its hierarchical mass; a trainable window spreads that mass over its actions. Nontrainable windows have no regression rows, so total sampled mass can differ by day. Retained masses are normalized globally for sampling, without per-day or per-recording renormalization.” This preserves the written formula while explaining its relation to zero extension. It is a surrogate regression objective, not an identity with maximizing policy U.

#### F8 — BLOCKER — R2 — G_rank does not have a fully specified loss/update or score unit

**Draft location and exact quote:** P5, `输入、网络、样本的日等权、预算网格、种子、阈值程序都与 G_direct 相同，只把损失换成每个窗口内的 2 × BCE（目标是 D > 0，|D| ≤ 0.01 mm 的动作不计）加 RankNet（每个窗口每步随机抽 512 对，|ΔD| ≤ 0.01 mm 的对不计），形式取自 Q2 的 train_select.py`.

**Evidence:** Q2 training `Batch.loss` evaluates complete per-window action sets, averages BCE over retained actions, samples ordered pairs independently with replacement (including duplicates/self-pairs before filtering), averages retained RankNet terms per window and then averages windows. P5's 8,192 weighted action draws do not determine how to construct that per-window objective or 512 pairs per window per step. BCE/RankNet outputs are logits/ranking scores, not expected gain in dm; inheriting the MSE score conversion or P7.11's mm calibration comparison would be invalid.

**Replacement rule:** Specify exactly which windows enter each update, how hierarchical window weights apply, whether BCE covers all actions, the pair RNG and sampling population, filtering and zero-retained-term rules, and the normalization of each term. An implementable choice is the Q2 per-window loss, weighted by P5's summed window masses, with explicitly specified window sampling. Declare G_rank scores dimensionless, use their raw values for its quantiles and zero threshold, and do not report raw-score-minus-mm as a calibration error. Preserve its exploratory-only status; no new experiment or loss search is required.

#### F9 — BLOCKER — R2 — The threshold score population is undefined for unscoreable windows

**Draft location and exact quotes:** P6, `训练日的每个合格窗口都有一个留出分数（每个 T 一套）。` and `取 S = 这些留出分数`.

**Evidence:** P4 and CL156 §6 identify 107 eligible windows with no scoreable H_cv candidate. They have no finite s_w. Candidate features `hcv_window` returns `None`, so including them as zero, negative infinity or NaN gives different quantiles or failures. No empty-S rule is supplied. A single or tied score set also need not realize the nominal target action rate.

**Replacement rule:** S contains one finite window maximum for each scoreable, swap-eligible training-side OOF window, separately for each policy, system and T. Non-scoreable windows never enter S and always abstain, but remain zero in full-population U and action-rate denominators. Use Hyndman–Fan type 7; for a singleton every finite quantile is that value. With S empty, return the canonical all-abstain choice without computing quantiles. With finite S, rho = 1.00 acts on all scoreable windows only; strict equality abstains for all finite thresholds. Preserve tied scores without random splitting and report achieved rates. For H_cv compute these scores directly on the outer-training days, with no fictitious T dimension.

#### F10 — BLOCKER — R2 — The tolerance tie relation and action-rate tie-break are ambiguous

**Draft location and exact quote:** P6, `U 相差不超过 1e-6 mm 视为并列，依次取实际动作率低的、T 小的、网格顺序靠前的。`.

**Evidence:** Pairwise tolerance is nontransitive: utilities separated successively by 0.75e-6 mm can form a comparison-order-dependent chain. P7 supplies both raw-window and day-equal action rates, but P6 does not choose one. It also does not prescribe treatment of duplicate thresholds or a T value for H_cv.

**Replacement rule:** First compute the numerical maximum U_max over all candidates. Keep exactly the candidates with U_max - U <= 1e-6 mm; among those minimize the day-equal all-window action rate, then T, then the explicit grid index (+infinity, increasing listed rho, zero). For H_cv omit T. Keep duplicate grid points in the trial record and use their original indices for ties; do not deduplicate in an unspecified order. Compare full-precision utilities, not rounded table values.

#### F11 — BLOCKER — R2 — The forced diagnostic's model snapshot is not explicitly bound

**Draft location and exact quote:** P4, `G_direct 取 τ = −∞` and `无论主版本选到哪个阈值都报告`.

**Evidence:** P6 jointly chooses T and tau for gated U. A diagnostic could use that chosen T, optimize T for forced U, or use the final all-day model; these yield different dev actions. P1's “independently sealed” does not choose between them. Matrix V0.3 selection rule 2 requires the diagnostic scorer to be specified before seeing OOF results.

**Replacement:** “For each held-out fold, the forced diagnostic reuses exactly the G_direct standardizer, weights and T selected by that fold's nested main-policy procedure; it changes only the threshold to negative infinity. It has no separate tuning and never uses the all-dev final fit for dev evaluation. Its final B-line version similarly reuses the frozen final G_direct fit.” Apply F2's resolved unsupported-input rule explicitly.

#### F12 — BLOCKER — R2 — R_swap's expected gain is not its realized harm distribution

**Draft location and exact quotes:** P7 scope, `对 H_cv、G_direct、P_del、R_swap、强制出手诊断`; item 5, `出手窗口上实现收益的 1%、5%、10%、50%、90% 分位数与最小值。`.

**Evidence:** P4 defines R_swap by an exact conditional expectation, not a sampled action. Matrix V0.3 explicitly distinguishes that expectation from realized single-draw gain. Applying gain < 0 or gain > Delta to the expected window gain is not the random policy's probability of harm or benefit. The same problem affects P7.12/13 and the meaning of random-policy concentration and components.

**Replacement rule:** For R_swap, compute expected U and linear components by uniform averaging over all legal actions, followed by the registered hierarchy. For event rates, average each action-level event indicator within the window before aggregation. Define its executed-gain quantiles from the exact mixture giving each eligible window equal mass and each legal action conditional mass 1/A_w, with a specified weighted-CDF quantile rule; label this as an exact random-action distribution, not a realized run. State that concentration/leave-one-day summaries use its window expected gains. Never substitute an indicator or quantile of expected gains for an action-outcome quantity. This uses the existing ledger only.

#### F13 — SHOULD-FIX — R2 — The P7 component and recovery table needs policy-specific applicability

**Draft location and exact quotes:** P7.3, `B1 的 regret 与比值 U ÷ H̄`; P7.4, `分量：Del、F、F_excess；dev 上的 θ1–θ4。`.

**Evidence:** Amendment B1 gives deletion its own H^del and regret and says the deletion-side relation is analogous. F1 specification §1 assigns theta1/2 to P_del and theta3/4 to G_direct. The draft does not say whether P_del's quoted H means swap H or deletion H, or whether nonexistent fill components are zero or NA. H_cv and R_swap have meaningful swap components but do not define additional confirmatory thetas.

**Replacement rule:** Add an applicability map: swap policies use H_swap and swap regret; P_del uses H_del and deletion regret for its recovery ratio. If U_Pdel/H_swap is retained, label it as a cross-action-space scale comparison, not deletion recovery. For deletion, Del = U and F = 0 by the no-fill accounting convention, while F_excess is not applicable. Compute theta1/2 only from P_del and theta3/4 only from G_direct. For R_swap, use the expectation extension in F12 (in particular its matched F_excess expectation is zero). Any zero oracle denominator is NA, not zero.

#### F14 — BLOCKER — R2 — Conditional reports lack one common support/empty-set contract

**Draft location and exact quotes:** P7.5, `另报以出手窗口为分母的窗口数之比`; P7.8, `只在 2,455 个合格窗口上（并列）`; P7.11, `两者的日等权均值、差的均值`.

**Evidence:** Conditional reporting can either retain original hierarchical weights and renormalize globally, or average the retained windows within each recording and then average retained recordings/days. These differ when action counts vary. P7 does not specify the latter for item 11 or the eligible-only report. Full abstention defines U and components as zero but leaves executed-only quantiles, minima, calibration means, strata and item 13's denominator empty. Amendment general provisions handle zero-denominator ratios, but do not define every new conditional summary here.

**Replacement rule:** For each requested domain, define its window set first; for a conditional hierarchical mean, average its retained windows within each recording, then retained recordings within each day, then retained days, and report all three counts. Do not silently use the original all-window denominators for such means. Full-population event means instead use zero-extended indicators and the full hierarchy. Raw conditional fractions use counts on that domain. An empty domain gives NA for conditional means, fractions, quantiles and minima; U, action rate and zero-extended components remain zero where the evaluation population is nonempty. A restricted report must use the same domain for its numerator and oracle denominator. State which P7 items are repeated for both domains and keep all-window U as the selection/control quantity.

#### F15 — SHOULD-FIX — R2 — Concentration has no reproducible ranking or cutoff population

**Draft location and exact quote:** P7.6, `U 的正贡献里前 1%、5%、10% 窗口所占份额`.

**Evidence:** This can rank raw positive gains or their contributions to the day-equal mean; it can select a percentage of all windows or of positive windows. P7's global aggregation does not fix that choice, the integer rounding or ties. No positive contributions makes the share undefined.

**Replacement rule:** For the current reporting domain, use its hierarchical window weight alpha_w and c_w = alpha_w max(U_w,0). Rank c_w descending, tie by window-ID UTF-8 bytes; take ceil(q times the number of all windows in that domain), and divide their sum by the sum of all c_w. If the denominator is zero report NA. Leave-one-day values use the already-frozen OOF actions and reaggregate after removing the day; do not refit or reselect. Report NA if no days remain.

#### F16 — SHOULD-FIX — R2 — Tertiles, calibration groups and their display rules remain underspecified

**Draft location and exact quotes:** P7.9, `另按 S0 损失三分位（切点各系统自己算）`; P7.11, `预测分按五等分分组后各组的实现收益均值`.

**Evidence:** The draft does not fix whether cutpoints use all or eligible windows, count or hierarchical weights, how boundary ties are assigned, whether score bins are pooled across outer folds, or what happens with fewer than five distinct scores. B5 supplies minimum counts for its own strata, but P7 does not say whether those restrictions apply to these new ones. P3's difference-based ego speed must also not silently replace B5's frozen cached v0.

**Replacement rule:** State that S0 cutpoints are per-system type-7 window-equal quantiles on the full evaluation-window population, fixed for both domain displays; use half-open bins with the uppermost bin closed. Compute score quintile cutpoints per system and policy from pooled executed outer-OOF scores, with the same convention; repeated cutpoints create reported empty bins, never an arbitrary split of tied scores. State the within-bin weighting and the minimum-count policy explicitly, retaining B5's 30-window/5-day display restriction for B5 strata. Identify the original cached v0 source for the registered motion strata rather than substituting the P3 feature.

#### F17 — SHOULD-FIX — R2 — The secondary-metric tolerance is not anchored to a population

**Draft location and exact quote:** P7.13, `容差取各指标 S0 日等权均值的 1%。`.

**Evidence:** It could be recomputed per system, averaged across systems, or recomputed on executed windows/each P7.8 domain. These change the same-action event being counted. P7's general “per system and average” heading suggests but does not fully specify the intended constant. The item also does not explicitly state threshold equality for secondary non-deterioration.

**Replacement:** “For each system and each secondary metric, epsilon is 0.01 times its full-dev all-window hierarchical S0 mean, fixed once and reused for every policy and domain. Count the joint event D_top1 > Delta, D_pw >= -epsilon_pw and D_min >= -epsilon_min. Report the executed-window count ratio, with NA at zero executions; any additional day-equal conditional fraction must use F14's declared hierarchy.” These are descriptive tolerances, not extra confirmatory thresholds.

#### F18 — BLOCKER — R2 — Three-system averaging cannot be applied to band endpoints

**Draft location and exact quotes:** P7 heading, `都按系统分别报，另报三系统的算术平均`; P7.1, `U（mm）与名义的重抽带`.

**Evidence:** Arithmetic averaging is correct for the systems' linear point effects. Averaging separately studentized band endpoints is not the registered band for their average. STAT §5.3 resamples the entire paired baseline/policy/seed vector together; Amendment A13 fixes the B=1 implementation. The general heading also leaves a three-system average undefined when one correlation, ratio or conditional quantity is NA.

**Replacement rule:** For the mean-system effect, average the three systems' paired day contributions and apply the registered B=1 procedure with shared day-resampling indices. Do not average band endpoints. For nonlinear descriptive summaries, follow the stated mean-of-system-values convention, display its meaning, and mark the aggregate NA if a required system value is NA rather than dropping a system. Report each system separately. Bind the five expected strata and the inherited unusable-band rules; absent/singleton strata or zero-SE resamples never trigger layer merging, zero-width bands or resampling until success. Do not require a usable city-stratified band merely to fit a pooled model or calculate a point U in a small inner fold.

#### F19 — SHOULD-FIX — R2 — The new report does not identify all quantities requiring nominal bands

**Draft location and exact quotes:** P7.1, `U（mm）与名义的重抽带`; P7.4, `分量：Del、F、F_excess；dev 上的 θ1–θ4。`; P7.7, `同一批动作在概率加权 ADE 与 minADE@6 下的收益（mm）。`.

**Evidence:** Amendment Part B general provisions and Addendum 1 item 3 require bands for window-scalar day-equal means, while exempting specified fractions, quantiles, correlations, standard deviations and stratified quantities. P7 only expressly attaches a band to U, leaving implementers to disagree about the unstratified component, theta, regret and secondary-gain means. A12's second, two-way-cluster band is explicitly confirmation-only and should not be imported into dev.

**Replacement rule:** Give a report-type map: unstratified hierarchical scalar means, including relevant components/thetas, regret and secondary-metric gains, receive the registered nominal band; ratios, shares, quantiles, concentration, correlations, stratified summaries and leave-one influence ranges do not. Identify whether newly conditional means inherit that scalar-mean rule and its effective-day checks. Use the inherited 98.75% label, fixed-OOF limitations and unusable rules. No dev two-way-cluster band is added.

#### F20 — BLOCKER — R2 — P8 gives a best-side order but not every B8 quantity it enables

**Draft location and exact quotes:** P8, `替换 (o, i) 的分数 = m(o) − m(i)，降序` and `G_direct 的嵌套 OOF 预测分，降序`.

**Evidence:** Amendment B8 also requires within-window Spearman, the worst-side versions, and repetition under the secondary metrics. An unscoreable E-prox action has an order position but no numerical score for Spearman. Reversing the entire best-side order puts unscoreable actions first and reverses identity ties; sorting finite scores ascending with unscoreable actions last does neither. P8 also does not explicitly say which selected T snapshot supplies E-sel's complete per-action score table.

**Replacement rule:** E-sel uses every legal action's score from the outer-fold refit at that fold's selected T, before gating; no final all-dev scores or new tuning. Best-side ranking is descending finite score, worst-side ascending finite score, with the original ascending identity tie-break in both. For E-prox put unscoreable actions last on both sides. For Spearman, use only actions with finite scores and report that coverage, returning NA for fewer than two or a constant variable; retain all legal actions for the search-budget metrics. State that the same history/Top-1-trained ranks are evaluated against each secondary metric's ledger; no secondary-label refit is implied. Bind B8's budget capping/deduplication and the precise worst-side gain/no-op convention to the inherited definitions.

### R3. Leakage and validity of the nested procedure

For a held-out day d in outer fold a, let D_a be all days outside a. Each inner model uses D_a excluding b; its standardizer must use that identical training subset. Its scores on b enter the inner candidate evaluation. The chosen (T_a, tau_a) uses labels in D_a only. The outer refit and its new standardizer use all D_a; its score on d is compared with the already numeric tau_a. Thus no label from d reaches that day's model, standardizer, T or tau under the stated algorithm. H_cv's geometry has no fitted weights; its threshold uses D_a labels only. Using inner validation labels to select T and tau is permitted selection, not an additional leak into the outer assessment.

The final procedure is the same selection-and-refit construction at a different training size, not the same fitted policy evaluated by outer OOF. Outer fits train on 30/31/31/33/35 days, with four remaining inner folds; final selection uses five folds and refits on 40 days. Pooling inner-model scores to obtain a numeric threshold and transferring it to a refit is a defined rule, not a leakage defect. It does not guarantee comparable score calibration or the nominal rho after refitting. Preserve numeric threshold transfer rather than recomputing the quantile on the held-out fold or confirmation inputs. F5/F6/F9/F10 are necessary to make this trace implementable.

#### F21 — BLOCKER — R3 — The positive control silently excludes a registered policy

**Draft location and exact quote:** P7, `H_cv、G_direct、P_del 中至少一个超过 Δ 即通过。`.

**Evidence:** P1 quotes v0.70 §8's “at least one registered policy”; Amendment A0's registered set includes R_swap and S0. Nothing in the permitted binding evidence restricts the test to tunable policies. S0 cannot exceed a nonnegative Delta, but R_swap can in principle do so after averaging all systems. One seed's already-seen result cannot justify excluding it. Nested U is the selected-procedure quantity, whereas the final five-fold maximized U is selection-biased and must not substitute for it.

**Replacement:** “The positive control passes iff the maximum of the three-system mean all-window U over {S0, R_swap, H_cv, G_direct, P_del} is strictly greater than the frozen common Delta. Use nested OOF actions for the three tunable policies, exact random expectation for R_swap and zero for S0. Equality fails. G_rank, forced-action and boundary diagnostics do not count. A required fitting failure is a stopped/incomplete evaluation, not an omitted policy or seed.” If excluding R_swap is intended, record it as a substantive upstream amendment for explicit approval, not this draft's faithful implementation.

#### F22 — SHOULD-FIX — R3 — Nesting removes direct selection reuse, not every source of optimism

**Draft location and exact quotes:** P6, `给出 dev 上不含阈值选择偏差的 U`; P10, `嵌套去掉了阈值与预算选择带来的乐观偏差`.

**Evidence:** STAT §§1.1–1.3 explicitly distinguishes observed OOF U, fixed-final-policy performance and algorithm performance at a specified training size. P0 admits adaptive design on the same dev outcomes, and P10 acknowledges shared vehicle identifiers. The nesting correctly prevents direct use of d's label in its selected fit, but does not establish an unbiased estimator of the final 40-day policy or erase dependence/design adaptation. Its training sizes differ from the final procedure as traced above.

**Replacement:** “Nested OOF keeps each held-out day's labels out of the fit-specific budget and threshold selection. It reports the realized performance of those outer-trained procedures, with their training sizes recorded. It is not an unbiasedness guarantee for the final 40-day policy, does not remove earlier adaptive design, and its fixed-table nominal bands omit refitting uncertainty.”

### R4. Information boundary and code–text agreement

No decision-time leakage or extra predictor forward is evident in the inspected P3/P4 formulas: they use historical position/masks, relative heading, type, native slots, candidate identities and counts. Computing a past object's distance to the current ego anchor is decision-time available. The use of outcome-derived S0 strata is explicitly reporting-only. CL156's report provides upstream field provenance; this review did not inspect the writer/cache beyond that permitted evidence and does not certify their full transitive lineage.

Excluding the three removed semantic columns and their derived pair copies, the candidate code agrees with h, c, feature concatenation, P_del's i-invariant subset, H_cv's non-ego outgoing set, closest-approach formula and strict tie choices. It uses float64 calculations. The non-column differences are: the invalid-ego exception instead of abstention (F2); both path readings remain executable (F23); and standardization is absent by the candidate task's declared scope, so its raw arrays are not a completed P3 pipeline (F5). Candidate ranking handles invalid anchors by ID alone, whereas P3 should state that explicitly (F24). There are no other identified non-column formula mismatches in the inspected routines.

#### F23 — SHOULD-FIX — R4 — The candidate still emits the path interpretation v0.2 rejects

**Draft location and exact quote:** P3 h column 12, `中间有无效帧时跨过去连`.

**Evidence:** Candidate features `READINGS`, `path_length` and `run` implement and emit both A (bridge gaps) and B (skip nonconsecutive pairs). `ctx_vec` also uses the selected reading for ego history. CL156 §7.3 says they coincide on observed dev inputs, not that B is the v0.2 definition. This is a known candidate-version gap rather than evidence of a wrong dev result.

**Replacement rule:** The frozen v0.2 feature pipeline must designate reading A as the sole production input for both object and ego paths, and bind its new code/schema hashes. Reading B artifacts may remain historical evidence but must not be selected during later fits. Explicitly apply the same gap rule to ego path length.

#### F24 — SHOULD-FIX — R4 — Input metadata and the invalid-candidate tie key need explicit authorization

**Draft location and exact quotes:** P2.6, `只读 cache_v2` and `以及逐窗的 N_w、L_w`; P3 rank, `排序键依次为锚点帧是否有效（有效在前）、锚点帧距离升序、对象 ID 字节序。`.

**Evidence:** Candidate features `window_features`, `candidate_ranks` and its driver also need slot/candidate IDs and window-to-day/recording mappings. These are input identity metadata, not predictor outputs, but P2's purported exhaustive list omits them. An anchor-invalid candidate has no physical distance; the code uses a common placeholder and sorts such candidates by ID. CL156 §7.7 documents that choice, while the draft still lists an undefined distance key for them.

**Replacement:** “Permitted inputs include the stated trajectory arrays plus slot_ids, cand_ids, window_id and its recording/day identity metadata, and N_w/L_w; identities are used for joins and deterministic ordering, not learned ID features. Rank anchor-valid candidates by computed anchor distance then ID; rank all anchor-invalid candidates after them solely by ID.” Specify ranks as one-based positions plus 14 and preserve the original S0 order.

### R5. Formulas

**No findings.** Subject to the action-domain and reporting clarifications already identified, the P4 equations are algebraically equivalent to F1 specification §1 and v0.70 §§5/7. This check is symbolic and uses no re-analysis of results.

Let J0 = J(S0), Jdel = J(D(o)), Jswap = J(R(o,i)), D = J0 - Jswap, and Gdel = J0 - Jdel. All gate-zero values are defined piecewise as zero; implementations must not evaluate an undefined chosen action and multiply NaN by zero.

| Draft quantity | Equivalence check |
|---|---|
| U_w for a swap | g D = g(J0 - Jswap), exactly registered U. The separate P_del bullet supplies the deletion case. |
| Del_w | g Gdel = g(J0 - Jdel), exactly the zero-extended deletion component. |
| F_w | g(D - Gdel) = g(Jdel - Jswap), exactly fill relative to the same deletion state; U = Del + F. |
| F_excess,w | g(D_selected - mean_i D(o,i)) equals g[(D_selected - Gdel) - mean_i(D(o,i) - Gdel)]. The common deletion term cancels, so the draft correctly subtracts the row's D mean rather than subtracting deletion twice. |
| theta1 | Hierarchical mean of gated P_del Gdel: equivalent. |
| Del_rand,w | g_Pdel times the uniform mean of the 14 legal deletion gains: equivalent to gate-matched random deletion on N_w > K; zero elsewhere. It must not borrow G_direct's gate. |
| theta2 | Mean of g_Pdel times selected deletion minus that same uniform mean: equivalent. |
| theta3 | Mean of G_direct F_excess: equivalent. |
| theta4 | Mean of G_direct F: equivalent. |

The rank/MSE labels must use the same compact-delete/append-swap semantics in Amendment A1. None of these identities licenses an all-window deletion action outside the registered N_w > K support, nor a causal interpretation of the fill component.

### R6. Pending proposals

No additional findings beyond F2 and F5–F24 are needed for the proposal verdicts; the required row-by-row verdict table follows after R8. Settled MSE, size removal and day spelling are not reopened.

### R7. Disclosure (P0)

Files CL152, CL155, CL158 and CL157 were used only to audit exposure and design provenance. P0 names all four exposure families; there is no evidence in this permitted set of an additional unlisted report. Naming a report need not reproduce every number in it. The defects are the characterization of what those reports contained and incomplete attribution of the resulting choices.

#### F25 — BLOCKER — R7 — The assertion that CL155 used no features is contradicted by its tables

**Draft location and exact quote:** P0.5, `CL155 与 CL158 的分析全在标签一侧，没有用到任何特征。`.

**Evidence:** CL155 §2 Table 6 displays L_w, n_occ, ego v0, outgoing slot and object identities, valid-history-frame counts, anchor validity and anchor distances beside selected extreme outcomes. Some correspond directly to P3's count, slot, validity and distance information. This does not prove the author tuned a feature on these results, but it invalidates the claimed absence of any feature-associated exposure.

**Replacement:** “CL155's extreme-case audit included input/history attributes alongside outcome-selected examples. The author had seen those tables before specifying the new-chain feature columns. No feature-predictability analysis was performed, and the claimed absence of influence on each chosen feature is a design-history statement, not established by saying the reports were label-only.” Retain the narrower accurate statement that CL156's constant-column removal was based on label-free evidence.

#### F26 — SHOULD-FIX — R7 — The result-influenced design list omits choices acknowledged elsewhere

**Draft location and exact quotes:** P0.4, `受上述结果影响的设计选择，逐条列出：`; P7.9, `标明这一分层来自 CL155 的事后分析`; P11.1, `第八轮外部问询独立提出了"阈值、超参数、模型选择都在训练折内做"`.

**Evidence:** P0.4 lists the grid, harm/concentration, weights, multiple metrics, P7.11–14 and ranking exploration, but not the newly specified S0-loss tertiles or the nesting choice attributed in P11 to CL157. P5 also invokes CL155's near-zero action median in its rationale for retaining MSE; MSE itself predates those results, as v0.70 §6 shows. The disclosure should distinguish an older choice from a later result-based justification. CL157 §4 discusses nesting, extreme-score overprediction, boundary swaps and reporting risk; CL158 §2 Table 3 supplies multiple tolerance conventions, of which P7.13 adopts the per-metric 1% convention.

**Replacement:** Add S0-loss stratification and the role of CL157 in the nested procedure to P0.4; state whether that advice changed or merely supported the proposal. State that MSE was already the chosen loss and that the CL155 median argument is retrospective justification. Identify the chosen secondary tolerance convention as selected after the CL158 comparison. If any numerical training/feature choices were already fixed before exposure, bind their dated source rather than making a broader independence claim.

#### F27 — SHOULD-FIX — R7 — The “only exception” wording overlooks the now-added boundary comparator

**Draft location and exact quote:** P0.2, `没有看过任何策略的动作或收益。唯一的例外是 R_swap`.

**Evidence:** CL152 §2 Table 2 already reports the boundary-swap gain on its distance-defined support, and CL155 Table 6 gives its extreme selected actions and gains. P7.14 now adds that same rule as a descriptive always-act-when-defined comparator. Its proposed full-population zero-extended U is not identical to the prior conditional mean, so it would also be wrong to claim its full new table had already been evaluated. Nonetheless “only R_swap” is too categorical once the boundary rule is included as a policy-like comparison.

**Replacement:** “No fitted H_cv/G_direct/P_del policy was evaluated. R_swap's seed-2 exact expected U was already reported. The boundary-swap actions and conditional gains were also seen in CL152/CL155; the new descriptive row adopts that previously examined rule, with its separately specified zero-extended support.” Keep the distinction between oracle actions, heuristic geometry and actual fitted-policy results.

### R8. Anything else that should block freezing

**No findings.** The outstanding issues are covered under R1–R7. This review does not propose a new experiment, policy or scientific analysis. The fixes specify or accurately label procedures and reports already requested. Freeze readiness still requires the pending user rulings and the draft's stated label-free code/specification freeze before any policy fit.

## R6 verdict table

Every P11 row containing a pending component is included. Row 9 is settled and therefore not a pending-proposal verdict.

| P11 row | Verdict | Required change and reason |
|---|---|---|
| 1 — Reported dev U and positive control | **AGREE WITH CHANGE** | Use nested OOF U and retain the explicitly optimistic nonnested selection table. Resolve F9–F11/F18/F21 and describe the result as outer-trained-procedure performance, not guaranteed unbiased performance of the final policy; the control must retain the registered candidate set. |
| 2 — Tune H_cv | **AGREE WITH CHANGE** | Tune its threshold through the same outer-training selection boundary and retain tau=0 as a separately labelled fixed rule. Define its scoreable support and empty-set behavior (F9); equal grid size does not equalize its lack of fitted weights or its narrower scoreable action set. |
| 3 — Select thresholds separately by system | **AGREE** | This matches separately paired predictor-selector systems and avoids choosing one system's favorable results. H_cv's geometry is common but its selected threshold can differ by system, so its three outcomes are paired system results, not three independent heuristic replications. |
| 4 — Twelve-point threshold grid | **AGREE WITH CHANGE** | The proposed grid is a defensible fixed search without adding new candidates. Fix score support, empty/singleton/tied sets, explicit ordering and the action-rate tie-break (F9/F10); rho describes a training-score quantile, not a guaranteed deployed or all-window action fraction. |
| 5 — Remaining training details | **AGREE WITH CHANGE** | Keep the settled MSE decision and the proposed three budgets, optimizer and sampling-weight formula, but freeze the actual fit trajectory and correct the equal-day-mass claim (F5–F8). G_direct and P_del get equal update counts and batch sizes, not equal exposure per distinct action: P_del has 14 actions per window while G_direct has 14 L_w, so the latter can be harder to optimize under this budget. |
| 6 — Remaining feature decisions | **AGREE WITH CHANGE** | The 111/43-dimensional history-only design, no-map choice, removal of constant ego-validity fraction and gap-bridging convention are acceptable within the stated restricted policy family. Resolve the universal ego gate against upstream rules and bind the remaining code/schema details (F2/F5/F23/F24); P_del's exclusion of incoming-object columns follows the Q2 rule, but neither that restriction nor common architecture proves equally strong approximation or equal information capacity. |
| 7 — Unverified-city days as a separate stratum | **AGREE WITH CHANGE** | Retain all four days in a fixed provenance stratum and preserve the bound fold assignments; do not guess their city or redistribute folds. Explicitly call it an unverified-source stratum rather than a certified city, and distinguish pooled fitting/point estimation from small-layer nominal-band failure (F18). |
| 8 — Component and theta formulas | **AGREE** | The equations are algebraically equivalent to the upstream estimands, including gate-matched random deletion and cancellation of the deletion term in F_excess. They need the support/applicability conventions in F2/F4/F13/F14 but no changed estimand or new analysis. |
| 10 — P7 items 11–14 | **AGREE WITH CHANGE** | Retain these as descriptive, post-exposure additions and give executable supports, bins, tolerances and random-policy expectations (F12/F14/F16/F17). Item 11 is an expected-gain calibration report for the MSE policies, not for raw G_rank logits; the boundary comparator inherits Addendum 1's ID tie rule and must disclose that its actions/conditional outcomes were already seen (F27). |

The proposals give comparable threshold-selection opportunities, not identical overall advantages. H_cv has no weight fitting but cannot score some histories; tuning removes the artificial handicap of comparing only its untuned threshold with tuned learning policies. P_del has fewer actions and a different oracle ceiling; the same number of updates gives denser exposure to its action space, while the no-incoming-feature rule restricts its representation. G_direct faces a larger argmax and potentially more extreme-score error. These are limitations to state, not reasons to add an unrequested policy or retune budgets after observing results.

## Needed but not read

These files were not opened, listed or searched; they are outside the permitted list. The review does not require access to them to establish its concrete textual/code findings.

| File or binding named by the permitted sources | What it would settle |
|---|---|
| `D:\Codex\2026-10-23\task-5\cl107_formal_v3\EVAL_SIDE_REGISTRATION_ADDENDUM_v0_DRAFT.md` (b27ba361…) | Independent word-for-word verification of the minimal OOF wording adopted by Amendment A9; the allowed Amendment only describes that adoption. |
| `cl131/cache_build.py` (b3d4303c…) and `cl131/native_rows.py` (a0141efd…), as identified in CL156 | Direct audit of transitive candidate construction and input-only metadata, beyond CL156's reported provenance. Their actual local full paths are not established here; no search was performed. |
| Writer `base_dataset_provenance_cl133.py` (651d3030…), read configuration `autobot_read_config.json` (c9986209…) and imported `unitraj/datasets/common_utils.py` (f26f3866…), identified in CL156 §1 | Independent validation of channel semantics, transforms and history-only candidate construction. CL156's field audit supports this review but is not a substitute for reading those sources. |
| Registered `stat_inference.py` (f102a34b…), cited by Amendment A13 and Addendum 1 | Exact executable unusable-band behavior, API inputs and paired resampling implementation to bind in analysis code. Its path is not established by the permitted material and was not searched. |
| The actual dated approval of the forced diagnostic, if one exists, and a dated pre-exposure feature-design record, if one is claimed | Resolve F3's registration-status uncertainty and the historical influence claims in F25/F26. No specific existing filename was supplied, so this review does not invent one. |

## Three-line summary

BLOCKER: 14 findings.
SHOULD-FIX: 13 findings; OPTIONAL: 0 findings.
Freezable after all BLOCKERs are fixed and pending rulings are recorded: Yes; the current draft is not freezable.
