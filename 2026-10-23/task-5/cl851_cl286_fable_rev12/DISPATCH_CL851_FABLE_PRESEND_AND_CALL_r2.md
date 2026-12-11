# CL851 派发（r2，取代第一份；第一份按你的发送前审查停下，未调用）（Claude Code 会话）：问询材料发送前审查，通过后调用 Fable

Tier 1 - 写错的代价是问询材料带倾向或缺事实，Fable 的意见不能作为修订 12 把关的依据；恢复途径是改材料再问一轮，不涉及任何标签。
Action: run [一次 Fable API 调用，用你自己的发送脚本] [C03]
写于 2026-12-01 15:44，审查会话“CL286读真值审查”，skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]，提交检查 v5。

**接收方：** 交付 `D:\Codex\2026-10-23\task-5\cl851_cl286_fable_rev12\fable\REPORT_CL851_PRESEND.md` 的会话 [C02][C05]。你的发送前审查（REVISE）找的 G1–G7 都对；材料改为 r4，附录改为整份源文件 [C06]。做法同前。

**输入：** 问询材料 r4 [C03] 与它的附录 A r2 [C04]；只读这两个文件，以及你自己上一轮的发送前审查 [C06]。旧的 r3 材料与第一份附录作废，不发。**写入：** `T5\cl851_cl286_fable_rev12\fable\r4\`（新子目录，不动你上一轮的文件）。**花费：** 一次 Fable API 调用。

**背景：** 负责人要在 CL286 修订 12 的代码动工的同时，请 Fable 独立看一遍修订 12 的容量处置是否闭合。审查方已写下自己的判断并封存，摘要 8 位前缀将在回答返回后提供；你不要去找它 [N01]。

## 1 发送前审查（先做）

只查两件事，结果写进 `fable\r4\PRESEND_REVIEW.md`：
1. 倾向：材料是否以措辞、顺序、篇幅或省略偏向某个答案。
2. 缺事实：回答第 4 节五个问题所需的事实，材料与附录里是否缺；每条缺项写明你认为该从哪里补。另请逐条确认你上一轮的 G1–G7 是否已补上。

任一项有实质问题就停下报告，不调用 API。只有措辞上的小问题可以记下、照常发送。

## 2 调用

审查通过后，把材料从标题到 claims 块之前的正文原样作为用户消息发给 Fable，紧接着原样附上附录 A 全文；不加引导语、不加你自己的看法。请求与回答原文各存一份，并记各自的 SHA-256，放在 `fable\r4\`。

## 3 要防的失误

- 不改材料与附录正文；需要改就停下报告。
- 不打开任何以 `_s` 结尾、或名字含 judgement、truth、sealed、封存的目录，也不打开 `cl149_seed2_usability_gate`。
- 看不懂就问，不要猜。

```access
READ   | pc | T5\cl851_cl286_fable_rev12\PACKET_CL851_REV12_CAPACITY_r4.md
READ   | pc | T5\cl851_cl286_fable_rev12\APPENDIX_A_CL851_r2.md
READ   | pc | T5\cl851_cl286_fable_rev12\fable\PRESEND_REVIEW.md
WRITE  | pc | T5\cl851_cl286_fable_rev12\fable\r4
FORBID | pc | T5\cl851s_cl286_fable_rev12_judgement
FORBID | pc | T5\cl149_seed2_usability_gate
```

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl839_cl417_owner_question_fable\fable\REPORT_CL839_FABLE.md | 8d55a1a0706b02215880c07ba76e957f08806c3d4e1b2625aa39f3af9ee873f7
C03 | exec | T5\cl851_cl286_fable_rev12\PACKET_CL851_REV12_CAPACITY_r4.md | d39614e69665ee70bcd81bebb10d2009f3c2fb587847c451b06c13c86d98bddc
C04 | sha | T5\cl851_cl286_fable_rev12\APPENDIX_A_CL851_r2.md | dbb896438ae08a09e8153f3634bcece85623e434ff8fd71e5e90b2fbe7136a8f
C05 | sha | T5\cl851_cl286_fable_rev12\fable\REPORT_CL851_PRESEND.md | 276e607757d1a0d3c1fa6b4ccd6e49f09abe4254dd45c843bcf0ac6075b1809f
C06 | sha | T5\cl851_cl286_fable_rev12\fable\PRESEND_REVIEW.md | 15afa75bdbeab86588fd52cce848cf86920195b5b2498244f61cf320536e9b55
N01 | nocode | 给发送会话的背景与指示，不是对代码的断言
```
