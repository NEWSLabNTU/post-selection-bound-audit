# CL844 第二次确认派发（Codex）：修订 01 r3 与裁定草稿 r4 是否落实你的差异确认

级别 3 - 写错的代价是带着未落实的终审意见签字，读一次性的 dev 标签；恢复途径是签字前再改，这一轮只读文件。
Action: read-only
写于 2026-12-01 15:42，CL765 M_Y terminal originals handoff 会话（负责 CL417 审查），skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]，提交检查 v5。发给交付 `D:\Codex\2026-10-23\task-5\cl844_cl417_design_amendment_01\codex\CONFIRM_CL844_r2_CODEX.md` 的 Codex 会话。

**输入：** 修订 r3 [C02]、修订 r2 [C03]、你的差异确认 [C04]、裁定草稿 r4 [C05]、冻结设计 v1.0 [C06]、T3 实现 [C07]。**写入：** `T5\cl844_cl417_design_amendment_01\codex\CONFIRM_CL844_r3_CODEX.md`。**花费：** 只读。

## 要做的

只看你差异确认里 REVISE 的各项，不重做审阅。

1. 修订 r3 第 0 节逐条写了处置。逐条判断是否落实到第 1 节的条文：M3 的六步顺序、终局逐 Q 表、M4 的硬条件与未提前训练时的路径、优先关系一段、第 5 节两条限制。
2. 裁定草稿 r4 第 2 节英文披露，是否落实你第 4 问的三项。

每条给结论：CONFIRMED，或 REVISE 加具体条文与行号。只在条文仍会导致两种读法时给 REVISE；措辞偏好写成"建议"，不作 REVISE。凡推断标"推断"，凡核过标"已核"。

## 不做的

- 不运行评分，不连服务器，不读标签。
- 不打开以 `_s` 结尾或含 judgement、truth、sealed、封存的目录。
- 不修改已有文件。看不懂就问，不要猜。

SUPERSEDED-OK AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r2.md 绑定 r2 只为比对差异
SUPERSEDED-OK d5.py d5_oracle.py 与 d5_reports.py 是另外的模块

```access
READ   | pc | T5\cl844_cl417_design_amendment_01
READ   | pc | T5\cl826_cl417_pc_train_scoring
READ   | pc | T5\cl410_rulings_1539_freeze_exposure
READ   | pc | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval
WRITE  | pc | T5\cl844_cl417_design_amendment_01\codex
FORBID | pc | T5\*_s
```

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl844_cl417_design_amendment_01\AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r3.md | a3317dac533b8a6cd7023270f507da5a94f7c035656b5a315a8c537fd4120120
C03 | sha | T5\cl844_cl417_design_amendment_01\AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r2.md | 86a3658639cff84cf1f25b60c68898ae9009d5cf5c680316203ddd18541d9f4a
C04 | sha | T5\cl844_cl417_design_amendment_01\codex\CONFIRM_CL844_r2_CODEX.md | 289590ec50491240bdf635679b36312a1f161fee332e3cf3cd6561de15d67ca7
C05 | sha | T5\cl826_cl417_pc_train_scoring\RULING_DRAFT_CL826_PC_FAIL_r4.md | 44ffd27028de2af6c44e2e47592f2a20ca5d7f614c51416afa8d3516d70d19ee
C06 | sha | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
C07 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5.py | acaa60645b0fdd740daf49e351d5a66aacf7c1a4cc370f110eecc2d569e78268
```
