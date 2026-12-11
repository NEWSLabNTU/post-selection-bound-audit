# 裁定草稿 r2（待签）：CL417 训练正对照 FAIL——审计无缺陷支，进入放行走查；冻结设计修订 01 先签

级别 1 - 写错的代价是在正对照未满足时以不对的读法放行 dev，或把推断写成测量；恢复途径是 dev 解锁仍由放行走查与修订 01 的签字把关，dev 尚未打开。
Action: none
写于 2026-12-01 14:42，CL765 M_Y terminal originals handoff 会话（负责 CL417 审查），skills 发布 `T5\cl635_skills_release_active`，提交检查 v5。本页替代未签的 r1 [C01]（r1 的披露把 δ 写成整体差，带有向内舍入，作废）。依据：负责人 2026-12-01 14:37 的意见 [N01]；把关记录 [C02]；问询审查 [C03]；Fable 对负责人问题的回答 [C04]；冻结设计修订 01 草稿 [C05]。负责人按确切字节签字后生效。

## 1 决定（负责人 14:37 的意见，逐条）

1. 照记 FAIL；按 r5 第 5 节"审计无缺陷"支处理，进入放行走查 [C06][N01]。
2. 第二对现在不训，不在第二对上重做正对照；方案 B 与共同训练日测 m 都不做 [N01]。
3. 起草冻结设计修订 01，读任何 dev 标签前由负责人签字，并连同改动理由送 GPT 一侧做一次终审 [C05][N01]：
   - (a) dev 只对 e 写方向；块别 e_X、e_Y 只报点值与带；e 旁报车号刀切标准误；
   - (b) 第二对的触发改为"T3 触发，或首对 e 的带严格排除 0"，触发后照原合并规则。
4. 若执行方只读核实 241 有空闲卡、且没有主线任务排队，可以提前训练第二对；否则按触发条件训练 [N01]。这一条要求修改冻结设计第 54 行 [C07]，因此写进修订 01 的 M4。
5. 这是对正对照判据的让步；写出下面第 2 节的论文文字，是对 r5 失败行"论文不写"的第二处偏离 [C06][N01]。

## 2 披露文字

论文（英文，方法或附录）：

> The pre-registered training-window positive control was not met. On the common training windows of the deleted vehicle-days (19 X and 20 Y vehicle-days, 12,940 windows), the criterion required the block-balanced contrast e(J) to have a nominal D5 band above 0 and both per-block contrasts to be positive. We obtained e(J) = 3.45 mm (band 0.23 to 6.46), e_X(J) = 14.37 mm (8.42 to 19.60) and e_Y(J) = −7.48 mm (−10.81 to −4.62). On block Y, the arm that had trained on these windows had the higher error, the reverse of the direction the control was built to show. M_X had the higher error on 16 of 19 X days and 18 of 20 Y days. Under the additive decomposition, the half-difference of the block contrasts, δ = 10.93 mm (7.70 to 13.96), is a model-wide arm difference plus half the difference of the block effects; the two were not measured separately. A model-wide difference larger than the exposure effect, a case named in the registration, would produce this sign pattern; we did not establish it. Omitting any one vehicle or date gave e(J) between 1.56 and 4.47 mm. A vehicle-level jackknife standard error of e(J) was 2.09 mm, against about 1.52 mm implied by the day bootstrap. The descriptive quantities H and Hdel gave e bands that include 0 (−1.21 to 3.24 and −0.62 to 2.39 mm). Block membership, window pairing and ledgers were audited after the result and found consistent. The registration provides no positive-control claim in this case; we proceeded to the development evaluation as a disclosed deviation, with direction statements restricted to e and a second trigger for the replicate pair. The bands describe variation among these vehicles' days for one pair of fits; they cover neither retraining nor vehicle clustering, and a training-path difference that happens to align with the blocks cannot be excluded. The replicate pair would use the same development days, so adding it need not narrow the band.

把关记录（中文）：正对照判据未满足（e_Y(J) ≤ 0）。按 r5 第 5 节审计无缺陷支，经负责人裁定进入放行走查，标为让步。整体差的归因是推断，δ 不是 m，分块效应未测量 [N01]。

## 3 不做的事

- 不测 m，不做方案 B，不补共同训练日的台账或评分 [N01]。
- 不在第二对上重做正对照 [N01]。
- 不写分块效应，不把 τ_X、τ_Y 的推断值写进论文 [N01]。
- 修订 01 签字之前，不读任何 dev 标签；本裁定不批准任何 dev 解锁 [C05][N01]。
- 不用 H、Hdel 替代 J 作判定；不重算、不重跑 CL826 [N01]。

签字：＿＿＿＿（负责人，按本文件确切字节）

SUPERSEDED-OK RULING_DRAFT_CL826_PC_FAIL.md 本文件就是替代它的 r2，引用只为标明被替代的版本

```claims
C01 | sha | T5\cl826_cl417_pc_train_scoring\RULING_DRAFT_CL826_PC_FAIL.md | 8911114aa21fd39fb10581fe597bc0efd9af8bf14bae1dd04b945a8df9903888
C02 | sha | T5\cl826_cl417_pc_train_scoring\GATE_CL826_TRAIN_POSITIVE_CONTROL.md | 723206dc7cca5a872e4435417f6e55e5d7b6e1ad04ef7d1223021b2613d0da27
C03 | sha | T5\cl834_cl417_pc_fail_consult\REVIEW_CL834_ANSWERS.md | e933104d1ec6f52832b9e170994e74d4ce2e4509addaa9007a3cc136ed0fba0c
C04 | sha | T5\cl839_cl417_owner_question_fable\fable\RESPONSE_CL839.md | 57e697e8da6395531d305fdb3a0da09100b28000ed01bc819caf03e47cccba06
C05 | sha | T5\cl844_cl417_design_amendment_01\AMENDMENT_01_EXPOSURE_DESIGN_DRAFT.md | 9ceef3951b3fc81227574287f233b422ca8d587bce21ccb811882d25fd1f8770
C06 | line | T5\cl799_cl417_positive_control\DESIGN_CL417_POSITIVE_CONTROL_20261130_r5.md | 47 | contains "审计无缺陷：结果照记，dev 解锁暂停，等负责人裁定"
C07 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 54 | contains "只有 T3 可触发 20261008 一对"
N01 | nocode | owner's stated opinions and the decision, disclosure and exclusions of this draft ruling; not statements about code behaviour
```
