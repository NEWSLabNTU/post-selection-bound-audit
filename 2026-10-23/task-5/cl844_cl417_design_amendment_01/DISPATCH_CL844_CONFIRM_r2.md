# CL844 确认派发（Codex）：修订 01 r2 与裁定草稿 r3 是否落实终审 CL844

级别 3 - 写错的代价是带着未落实的终审意见签字，读一次性的 dev 标签；恢复途径是签字前再改，这一轮只读文件。
Action: read-only
写于 2026-12-01 15:10，CL765 M_Y terminal originals handoff 会话（负责 CL417 审查），skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]，提交检查 v5。发给交付 `D:\Codex\2026-10-23\task-5\cl844_cl417_design_amendment_01\codex\REVIEW_CL844_CODEX.md` 的 Codex 会话。

**输入：** 修订 r2 [C02]、修订 r1 [C03]、你的终审 [C04]、裁定草稿 r3 [C05]、冻结设计 v1.0 [C06]、T3 实现 [C07]。**写入：** `T5\cl844_cl417_design_amendment_01\codex\CONFIRM_CL844_r2_CODEX.md`。**花费：** 只读。

## 要做的

只做确认，不重做全面审阅。

1. 修订 r2 第 0 节逐条写了对你终审意见的处置。逐条判断：处置是否落实到第 1 节的条文；不采纳或改写的几条（交付次序表、S3），理由是否成立。
2. 审查方补充 S3（把第二个触发条件扩到 e(H)、e(Hdel)）与你建议的"三个 Q 都不写单对方向"相比，有没有你认为不可接受的后果。
3. 第 1 节改写后的第 187、195–198、200 行，是否互相一致，每种终局是否只对应一个句子 [C02][C06]。
4. 裁定草稿 r3 第 2 节英文披露，是否还有超出证据的句子。

每条给结论：CONFIRMED，或 REVISE 加具体条文与行号。凡推断标"推断"，凡核过标"已核"。

## 不做的

- 不运行评分，不连服务器，不读标签。
- 不打开以 `_s` 结尾或含 judgement、truth、sealed、封存的目录。
- 不修改已有文件。看不懂就问，不要猜。

SUPERSEDED-OK AMENDMENT_01_EXPOSURE_DESIGN_DRAFT.md 绑定 r1 只为比对差异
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
C02 | sha | T5\cl844_cl417_design_amendment_01\AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r2.md | 86a3658639cff84cf1f25b60c68898ae9009d5cf5c680316203ddd18541d9f4a
C03 | sha | T5\cl844_cl417_design_amendment_01\AMENDMENT_01_EXPOSURE_DESIGN_DRAFT.md | 9ceef3951b3fc81227574287f233b422ca8d587bce21ccb811882d25fd1f8770
C04 | sha | T5\cl844_cl417_design_amendment_01\codex\REVIEW_CL844_CODEX.md | b064d32defb6df0e14e294d19e5ae5fbc8187d971cab591348c24c1704ca0bb0
C05 | sha | T5\cl826_cl417_pc_train_scoring\RULING_DRAFT_CL826_PC_FAIL_r3.md | 1e040b4f8afc2536d7346eb5f6a9fd6803154b1409532ad4e3901eeaa1324fb1
C06 | sha | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
C07 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5.py | acaa60645b0fdd740daf49e351d5a66aacf7c1a4cc370f110eecc2d569e78268
```
