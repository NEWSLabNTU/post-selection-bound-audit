# 修订说明 01：REPORT_CL966_SEGMENT_B.md 第一次提交检查被拒

- 被拒稿（已填时刻）：`exec\records\REPORT_CL966_SEGMENT_B.refused1.md`，sha256 f6a56813d9b5c20322a904e4d776db30dcbab988fe41cd78ad5de14551e8af26；回执副本 `exec\records\CLAIMS_REPORT_CL966_SEGMENT_B.refused1.txt`。
- 拒因：1 个标记，C31 `plan` 种类未知。`review_rules.py` 只在 Action 为 run、approve、release 时认 `plan` 声明；本报告的 Action 是 truth-read，P11 规则不适用，不需要 plan 声明。
- 改动（只改标签）：删去声明行 `C31 | plan | CL966.P7`，删去正文第 1 节第 1 步行与第 2 节“P7 应失败”行中的 `[C31]`。正文文字与其余声明没有改动。
