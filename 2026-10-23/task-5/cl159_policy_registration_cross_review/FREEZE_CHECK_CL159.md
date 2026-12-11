# CL159C — freeze check of policy-stage registration v1.0

Date: 2026-11-13 (Asia/Taipei). This is the requested limited check of F19 and the changes from v0.3 to v0.4 to v1.0, not a new full review. Only the listed files were read or compared. No research or analysis code was written or run, no network or server was accessed, and no source file was modified. This report is the sole output file created.

## Computed SHA-256 values

All five hashes matched the supplied values before the respective contents were read or compared.

| File | Computed SHA-256 |
|---|---|
| `D:\Codex\2026-10-23\task-5\cl159_policy_registration_cross_review\PROMPT_CL159C_freeze_check.md` | `c5376de4f29d68eb050995869a6e0c3ebecd7b4098c3e759b936f9345d2cf482` |
| `D:\Codex\2026-10-23\task-5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md` | `3e59ed9967e2060c440ea8218d9bba2c4b76680cae951f9dc4c8bf7f5a8945de` |
| `D:\Codex\2026-10-23\task-5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v0_4_FREEZE_CANDIDATE.md` | `0b23391aeeab98427ebc55af87141b9cb6daacbd8dc3d8c1d74b622f4911eac7` |
| `D:\Codex\2026-10-23\task-5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v0_3_FREEZE_CANDIDATE.md` | `ee8cd9600ab9779af269a748de6305c9d11c9b7491f0d82fae2c79d60eaeb9b4` |
| `D:\Codex\2026-10-23\task-5\cl159_policy_registration_cross_review\CONFIRM_CL159.md` | `c806355c9a7a176843b59b917e885c5ef37101e6cc0517bed38f271785c3fa0e` |

## K1. Is F19 resolved?

Yes. P7's general provisions in v1.0 state:

> 名义的重抽带（登记的城市分层日级学生化重抽，B ≡ 1，98.75%）附给"不分层的标量日等权均值"：U、各分量、θ、regret、次要指标下的收益，包括第 8 项在可替换窗口上的条件均值与第 9 项在出手窗口上的条件均值及两者之差（冻结稿乙部通用规定与补充说明 1 对窗口子集上的均值同样附带）。条件均值的带只用有留下窗口的天，按同一套有效日数与不可用规则处理。

This removes the all-window-only restriction and expressly includes the previously excluded conditional means. In context, the difference is the predicted-minus-realized conditional mean already defined in item 9. The original fidelity error is resolved; the new interaction with the three-system band construction is assessed separately in K3.

Reason 1 is verified by CONFIRM_CL159.md: 20 RESOLVED, 5 RESOLVED DIFFERENTLY, 1 NO LONGER APPLICABLE, 1 NOT RESOLVED (F19), and no C2 items. Reason 2 correctly characterizes the F19 finding and its upstream evidence recorded in that confirmation.

## K2. Complete differences found by file comparison

Both pairs were compared with a full-file textual diff; no differences were ignored by a whitespace-ignore option. The following enumerates every changed location, including administrative text and added blank separators.

### v0.3 to v0.4

1. **Title:** `# 策略阶段登记 v0.3（冻结候选；待收口确认后冻结）` becomes `# 策略阶段登记 v0.4（冻结候选）`.
2. **Writing-time/version-history line:** the time changes from `2026-11-13 18:3x` to `2026-11-13 18:4x`, and the preserved-version list adds `v0.3（ee8cd960…b9b4）`; the author and existing v0.1/v0.2 references remain unchanged.
3. **Review-history line:** the existing CL159 review/disposition statement is retained and this sentence is appended: `v0.3 经同一复审方收口确认（`CONFIRM_CL159.md` c806355c9a7a176843b59b917e885c5ef37101e6cc0517bed38f271785c3fa0e）：27 条中只有 F19 未解决，没有新问题；本版改正 F19。`
4. **P7 general band rule:** `只附给"不分层的、全部窗口上的标量日等权均值"` becomes `附给"不分层的标量日等权均值"`; after the existing list ending in secondary-metric gains, the item-8/item-9 inclusion and retained-day sentence quoted in K1 are added. The rest of that paragraph, including paired averaging for the three-system band, point-only exemptions, fixed-OOF limitation, unusable-band rules, prohibition on merging strata and absence of dev two-way-cluster bands, is unchanged. No other P0–P11 rule or terminology changes.
5. **Revision log:** the following entry and a separating blank line are inserted before the unchanged v0.3 entry: `v0.4（2026-11-13 18:4x）：按收口确认改正 F19——v0.3 把重抽带限于全部窗口上的均值，与冻结稿对窗口子集上的标量均值也附带的规定不一致；改为条件均值同样附带。其余同 v0.3。`

**Assessment of reason 3:** Accurate about the substantive body: the P7 rule is its only change. Changes 1, 2, 3 and 5 are additional administrative/history changes not expressly enumerated in reason 3; they do not conceal a second methodological change.

### v0.4 to v1.0

1. **Title:** `# 策略阶段登记 v0.4（冻结候选）` becomes `# 策略阶段登记 v1.0（冻结版，2026-11-13 18:56 UTC+08:00）`.
2. **Status line:** the writing-time line is replaced by a frozen-status statement recording user agreement at 18:56, binding v0.4 by its full SHA-256, stating that the body is unchanged, requiring subsequent changes to use dated addenda, retaining the author and earlier version references, and adding v0.4 to the preserved versions. Its exact new text is:

   > 状态：**冻结**。用户 2026-11-13 18:56 同意把 v0.4（0b23391aeeab98427ebc55af87141b9cb6daacbd8dc3d8c1d74b622f4911eac7）原样定为 v1.0；正文与 v0.4 相同，只改了标题、本条与修订记录。此后不改动本文件，任何变更写入带日期的补充说明。作者：审查方。v0.1（1f9b4e65…460d7c）、v0.2（92eee6d1…df3a）、v0.3（ee8cd960…b9b4）、v0.4 保留。

3. **Effectiveness line:** `生效条件：冻结之前，策略代码不得连接任何 dev 标签。` becomes `生效条件：策略代码在 P2 第 6 条第 3 步冻结之前，不得连接任何 dev 标签。` This explicitly ties the restriction to the code-freeze step already required by unchanged P2.6.
4. **Revision log:** `v1.0（2026-11-13 18:56，冻结版）：用户同意原样冻结。内容同 v0.4。` and a separating blank line are inserted before the unchanged v0.4 entry.

**Assessment of reason 4:** The diff matches its four named locations exactly; there are no additional changes. The status line's own narrower claim, `只改了标题、本条与修订记录`, omits the effectiveness-line edit from its enumeration. This is a documentary inaccuracy, not a further operational change or a K3 defect: the prompt's reason 4 explicitly includes that edit, and it restates the existing code-freeze boundary. The substantive P0–P11 body is identical between v0.4 and v1.0.

**Assessment of reason 5:** The unchanged P2.6 requires feature regeneration without labels, synthetic-label tests and a SHA-recorded code freeze before real-label joining; the revised effectiveness line reinforces that order. Freezing this text does not itself read labels. Whether no policy code has actually joined labels is an execution-history assertion that these documents alone do not independently establish; this check neither assumes nor audits that historical fact. The later code freeze can bind numerical implementation details, but it cannot silently resolve a reporting-support conflict by changing the registered quantity.

## K3. New defect introduced by the F19 fix

**One defect: the newly required three-system conditional band has no defined construction when executed-day supports differ.**

Exact v1.0 P7 text, now applicable to the conditional means:

> 条件均值的带只用有留下窗口的天，按同一套有效日数与不可用规则处理。三系统平均的带：先把三个系统的逐日贡献配对取平均，再对平均后的逐日序列做同一重抽；不平均各系统带的端点。

The adjacent point-estimate rule is:

> 每个量按系统分别报，另报三系统的算术平均。任一系统的值为 NA 时，平均记 NA，不丢掉该系统。

Item 9 conditions on each system's executed windows. Independently selected thresholds and fitted scores can produce different retained day sets even when all three system-level conditional means are finite and each passes the effective-day checks. Let D_s be system s's retained days, n_s their count, and y_s,d its within-day conditional mean. The required reported point estimate is M = (1/3) sum_s [(1/n_s) sum_{d in D_s} y_s,d]. There is no ordinary three-entry daily mean on a day missing from one D_s. Restricting pairing to the intersection, averaging only the available systems, or padding missing daily means with zero generally changes M; using separately normalized contributions on a common union can preserve M, but that support and normalization are not specified. A whole-system NA rule does not determine how to handle a missing daily conditional value when that system's overall conditional mean exists.

This is a new interaction caused by extending bands to executed-window conditional means: v0.3's bands were confined to all-window means with shared day support. Item 8's replaceable-window support is shared and does not itself create this problem. Nor does the problem require the systems to execute on identical windows: equal retained day sets suffice for the existing daily-pairing formula. The defect concerns reproducible output and agreement between the band's point target and the stated mean-of-system point estimate; it is not a finding of leakage or a request for additional reporting.

**Proposed one-sentence fix for a dated addendum:** For a three-system conditional band with all n_s > 0, use the day union D = union_s D_s, define z_d = (|D|/3) sum_s c_s,d with c_s,d = y_s,d/n_s on D_s and 0 otherwise, hold these supports and normalizations fixed when applying the registered B ≡ 1 city-stratified procedure to z_d, and report the aggregate band unavailable if any constituent conditional band or the union-day calculation fails the inherited effective-day/unusable checks, retaining the existing NA rule when any n_s = 0.

This proposed construction has mean_d z_d = M, keeps paired day contributions, and does not assign zero realized gain to an unexecuted window: the zero is only an absent contribution to the common sum. It is a proposed clarification, not a rule already present in v1.0, and has not been implemented or tested in this document-only task. Because v1.0 is frozen, any adopted correction belongs in a dated addendum, not an edit of that file.

## K4

K4: No; F19 is resolved, but v1.0 as written needs a dated addendum resolving K3's three-system conditional-band construction when retained day sets differ.
