# CL844 派发（Codex）：冻结暴露设计修订 01 草稿的 GPT 一侧终审

级别 3 - 写错的代价是带着与冻结条款冲突、或执行不了的修订去读一次性的 dev 标签；恢复途径是签字前改修订，这一轮只读文件。
Action: read-only
写于 2026-12-01 14:44，CL765 M_Y terminal originals handoff 会话（负责 CL417 审查），skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]，提交检查 v5。

**输入：** 修订 01 草稿 [C02]；被修订的冻结设计 v1.0 [C03]；正对照设计 r5 [C04]；训练正对照把关 [C05]；两份问询的审查 [C06]；Fable 对负责人问题的回答 [C07]；T3 判定的现有实现 [C08] 与逐个去掉的报告函数 [C09]；裁定草稿 r2 [C10]。**写入：** `T5\cl844_cl417_design_amendment_01\codex\REVIEW_CL844_CODEX.md`。**花费：** 只读，不连服务器。

## 要做的

先通读修订 01 与冻结设计 v1.0 全文，再逐条回答下面的问题。每条先给结论（无问题 / 必须改 / 建议改），再给理由，引用写文件与行号；凡推断标"推断"，凡核过标"已核"。

1. M1–M4 与冻结设计其他条款有没有冲突，包括没有列入修订的条款（例如第 54、130、159、173、177、179–200 行，F3 与 §7 的 dev 前提）。修订里漏改的地方请列出原文行号。
2. M3 的第二个触发条件：
   - 由封存触发脚本判定是否可执行；
   - "w ≤ Δ 且已追加"会透露带排除了 0，这一点是否可以接受；
   - 它对最终能写出的结论造成什么选择偏差。
3. 第 2 节审查方补充 S0、S1、S2：各自应采纳、改写，还是删去？
4. M2 的车号刀切标准误：定义（n、空块、去掉车号后某块不足 5 日时怎么办）是否足以在读标签前固定。
5. M4 的提前训练条件是否足够，是否会影响 dev 读法。
6. 裁定草稿 r2 第 2 节的英文披露：有没有超出证据，或漏了审稿人会要求的内容。

## 不做的

- 不运行任何评分，不连服务器，不读任何标签。
- 不打开以 `_s` 结尾或含 judgement、truth、sealed、封存的目录。
- 不修改任何已有文件。看不懂就问，不要猜。

SUPERSEDED-OK d5.py d5_oracle.py 与 d5_reports.py 是另外的模块，不是 d5.py 的新版本

```access
READ   | pc | T5\cl844_cl417_design_amendment_01
READ   | pc | T5\cl410_rulings_1539_freeze_exposure
READ   | pc | T5\cl799_cl417_positive_control
READ   | pc | T5\cl826_cl417_pc_train_scoring
READ   | pc | T5\cl834_cl417_pc_fail_consult
READ   | pc | T5\cl839_cl417_owner_question_fable
READ   | pc | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval
WRITE  | pc | T5\cl844_cl417_design_amendment_01\codex
FORBID | pc | T5\*_s
```

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl844_cl417_design_amendment_01\AMENDMENT_01_EXPOSURE_DESIGN_DRAFT.md | 9ceef3951b3fc81227574287f233b422ca8d587bce21ccb811882d25fd1f8770
C03 | sha | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
C04 | sha | T5\cl799_cl417_positive_control\DESIGN_CL417_POSITIVE_CONTROL_20261130_r5.md | a542788e6e994b122f444d73733a0eb6dec548920655c75b3e3fb086ef3413d7
C05 | sha | T5\cl826_cl417_pc_train_scoring\GATE_CL826_TRAIN_POSITIVE_CONTROL.md | 723206dc7cca5a872e4435417f6e55e5d7b6e1ad04ef7d1223021b2613d0da27
C06 | sha | T5\cl834_cl417_pc_fail_consult\REVIEW_CL834_ANSWERS.md | e933104d1ec6f52832b9e170994e74d4ce2e4509addaa9007a3cc136ed0fba0c
C07 | sha | T5\cl839_cl417_owner_question_fable\fable\RESPONSE_CL839.md | 57e697e8da6395531d305fdb3a0da09100b28000ed01bc819caf03e47cccba06
C08 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5.py | acaa60645b0fdd740daf49e351d5a66aacf7c1a4cc370f110eecc2d569e78268
C09 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5_reports.py | d37092dd8ee84b79ccd0d09c055fe702952acf068d08dbeee32dd1f7862f1907
C10 | sha | T5\cl826_cl417_pc_train_scoring\RULING_DRAFT_CL826_PC_FAIL_r2.md | 2f28191b44aa35db9901f3fc0b4fb08727f611aefafdf509751816ed473808f9
```
