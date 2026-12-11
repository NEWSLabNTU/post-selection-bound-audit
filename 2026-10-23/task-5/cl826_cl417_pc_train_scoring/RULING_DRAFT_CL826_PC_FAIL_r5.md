# 裁定草稿 r5（待签）：CL417 训练正对照 FAIL——审计无缺陷支，进入放行走查；冻结设计修订 01 先签

级别 1 - 写错的代价是在正对照未满足时以不对的读法放行 dev，或把推断写成测量；恢复途径是 dev 解锁仍由放行走查与修订 01 的签字把关，dev 尚未打开。
Action: none
写于 2026-12-01 15:49，CL765 M_Y terminal originals handoff 会话（负责 CL417 审查），skills 发布 `T5\cl635_skills_release_active`，提交检查 v5。本页替代未签的 r4 [C12]、r3 [C10]、r2 [C08] 与 r1 [C01]。r4 只因绑定的修订版本更新与一处主语措辞而作废。r3 的英文披露写了"before any development label was read"（其他线已读过 dev 标签，不成立）、把触发写成单数的一条带、把第二对写成"触发时才训练"，机制句缺条件，作废；r2 的英文披露把尚未发生的事写成已发生（"we proceeded"），并把 1.518 mm 误称为"日自助法隐含"，作废；r1 把 δ 写成整体差，带有向内舍入，作废。依据：负责人 2026-12-01 14:37 的意见 [N01]；把关记录 [C02]；问询审查 [C03]；Fable 对负责人问题的回答 [C04]；冻结设计修订 01 草稿 r4 [C05]；GPT 一侧终审 CL844 [C09] 与差异确认 [C11]。负责人按确切字节签字后生效。

## 1 决定（负责人 14:37 的意见，逐条）

1. 照记 FAIL；按 r5 第 5 节"审计无缺陷"支处理，进入放行走查 [C06][N01]。
2. 第二对现在不训，不在第二对上重做正对照；方案 B 与共同训练日测 m 都不做 [N01]。
3. 起草冻结设计修订 01，读任何 dev 标签前由负责人签字，并连同改动理由送 GPT 一侧做一次终审 [C05][N01]：
   - (a) dev 只对 e 写方向；块别 e_X、e_Y 只报点值与带；e 旁报车号刀切标准误；
   - (b) 第二对的触发改为"T3 触发，或首对 e 的带严格排除 0"，触发后照原合并规则。
   修订 r4 按三轮 GPT 意见把 (a)(b) 写成逐行可替换的条款。其中两项是审查方补充，待负责人确认 [C05]：
   - "单对不写方向"；
   - 把 (b) 扩到三个 Q（S3）。
4. 若执行方只读核实 241 有空闲卡、且没有主线任务排队，可以提前训练第二对；否则按触发条件训练 [N01]。这一条要求修改冻结设计第 54 行 [C07]，因此写进修订 01 的 M4。
5. 这是对正对照判据的让步；写出下面第 2 节的论文文字，是对 r5 失败行"论文不写"的第二处偏离 [C06][N01]。

## 2 披露文字

论文（英文，方法或附录）：

> The pre-registered training-window positive control was not met. On the common training windows of the deleted vehicle-days (19 X and 20 Y vehicle-days, 12,940 windows), the criterion required the block-balanced contrast e(J) to have a nominal D5 band above 0 and both per-block contrasts to be positive. We obtained e(J) = 3.45 mm (band 0.23 to 6.46), e_X(J) = 14.37 mm (8.42 to 19.60) and e_Y(J) = −7.48 mm (−10.81 to −4.62). On block Y, the arm that had trained on these windows had the higher error, the reverse of the direction the control was built to show. M_X had the higher error on 16 of 19 X days and 18 of 20 Y days. Under the additive decomposition, the half-difference of the block contrasts, δ = 10.93 mm (7.70 to 13.96), is a model-wide arm difference plus half the difference of the block effects; the two were not measured separately. For example, if the true exposure effects of the two blocks were equal and positive and the model-wide difference (M_X minus M_Y) exceeded them, these signs would follow, a case named in the registration; the registration does not identify the model-wide difference and the block effects separately. Omitting any one vehicle or date gave e(J) between 1.56 and 4.47 mm. A vehicle-deletion jackknife standard error of e(J) was 2.09 mm across seven vehicles, two of them in block Y; the observed day-level standard error used to studentise the D5 band was 1.52 mm. The descriptive quantities H and Hdel gave e bands that include 0 (−1.21 to 3.24 and −0.62 to 2.39 mm). Block membership, window pairing and ledgers were audited after the result and found consistent. The audits found no discrepancy in those checks; they do not establish sensitivity. The registered failure branch called for a pause pending an owner decision and specified no paper result; we report the failed control as a deviation, and proceeding to the release review for the development evaluation without a passed control is a further concession made by the owner. A near-zero development contrast would leave sensitivity unresolved and could not establish the absence of an exposure effect. After observing this control and before reading development labels for the retrained CL417 pairs, an amendment to the development rules was signed on [date of signature]: no single pair of fits supports a direction statement; a second-pair evaluation is triggered when the first pair's e(J) band is wider than the target or, within the target, when any available primary-domain band of e(J), e(H) or e(Hdel) strictly excludes zero; the second pair may be trained earlier under a resource rule but is not evaluated before a trigger. Replication therefore depends on the first result, and the nominal 95% day bands, whose coverage is unverified, do not account for this selection. The training-control bands describe variation among these vehicles' days for one pair of fits; they cover neither retraining nor vehicle clustering, and a training-path difference that happens to align with the blocks cannot be excluded. The replicate pair would use the same development days, so adding it need not narrow the band.

注：上段"was signed on [date of signature]"一句在修订 01 签字后才成立，签字时填日期；签字前不得使用这段文字。若负责人不采纳 S3，把"any available primary-domain band of e(J), e(H) or e(Hdel)"改为"the e(J) band" [N01]。

把关记录（中文）：正对照判据未满足（e_Y(J) ≤ 0）。按 r5 第 5 节审计无缺陷支，经负责人裁定进入放行走查，标为让步。整体差的归因是推断，δ 不是 m，分块效应未测量 [N01]。

## 3 不做的事

- 不测 m，不做方案 B，不补共同训练日的台账或评分 [N01]。
- 不在第二对上重做正对照 [N01]。
- 不写分块效应，不把 τ_X、τ_Y 的推断值写进论文 [N01]。
- 修订 01 签字之前，不读本轮重训模型的任何 dev 标签；本裁定不批准任何 dev 解锁 [C05][N01]。
- 不用 H、Hdel 替代 J 作判定；不重算、不重跑 CL826 [N01]。

签字：＿＿＿＿（负责人，按本文件确切字节）

SUPERSEDED-OK RULING_DRAFT_CL826_PC_FAIL.md 本文件替代它，引用只为标明被替代的版本
SUPERSEDED-OK RULING_DRAFT_CL826_PC_FAIL_r2.md 本文件替代它，引用只为标明被替代的版本
SUPERSEDED-OK RULING_DRAFT_CL826_PC_FAIL_r3.md 本文件替代它，引用只为标明被替代的版本
SUPERSEDED-OK RULING_DRAFT_CL826_PC_FAIL_r4.md 本文件替代它，引用只为标明被替代的版本

```claims
C01 | sha | T5\cl826_cl417_pc_train_scoring\RULING_DRAFT_CL826_PC_FAIL.md | 8911114aa21fd39fb10581fe597bc0efd9af8bf14bae1dd04b945a8df9903888
C02 | sha | T5\cl826_cl417_pc_train_scoring\GATE_CL826_TRAIN_POSITIVE_CONTROL.md | 723206dc7cca5a872e4435417f6e55e5d7b6e1ad04ef7d1223021b2613d0da27
C03 | sha | T5\cl834_cl417_pc_fail_consult\REVIEW_CL834_ANSWERS.md | e933104d1ec6f52832b9e170994e74d4ce2e4509addaa9007a3cc136ed0fba0c
C04 | sha | T5\cl839_cl417_owner_question_fable\fable\RESPONSE_CL839.md | 57e697e8da6395531d305fdb3a0da09100b28000ed01bc819caf03e47cccba06
C05 | sha | T5\cl844_cl417_design_amendment_01\AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r4.md | 53dba5e57f5e90bbbaf5ba1c55f1147857770103060490be65b6f7142d839bb2
C06 | line | T5\cl799_cl417_positive_control\DESIGN_CL417_POSITIVE_CONTROL_20261130_r5.md | 47 | contains "审计无缺陷：结果照记，dev 解锁暂停，等负责人裁定"
C07 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 54 | contains "只有 T3 可触发 20261008 一对"
C08 | sha | T5\cl826_cl417_pc_train_scoring\RULING_DRAFT_CL826_PC_FAIL_r2.md | 2f28191b44aa35db9901f3fc0b4fb08727f611aefafdf509751816ed473808f9
C09 | sha | T5\cl844_cl417_design_amendment_01\codex\REVIEW_CL844_CODEX.md | b064d32defb6df0e14e294d19e5ae5fbc8187d971cab591348c24c1704ca0bb0
C10 | sha | T5\cl826_cl417_pc_train_scoring\RULING_DRAFT_CL826_PC_FAIL_r3.md | 1e040b4f8afc2536d7346eb5f6a9fd6803154b1409532ad4e3901eeaa1324fb1
C11 | sha | T5\cl844_cl417_design_amendment_01\codex\CONFIRM_CL844_r2_CODEX.md | 289590ec50491240bdf635679b36312a1f161fee332e3cf3cd6561de15d67ca7
C12 | sha | T5\cl826_cl417_pc_train_scoring\RULING_DRAFT_CL826_PC_FAIL_r4.md | 44ffd27028de2af6c44e2e47592f2a20ca5d7f614c51416afa8d3516d70d19ee
N01 | nocode | owner's stated opinions and the decision, disclosure and exclusions of this draft ruling; not statements about code behaviour
```
