# CL839 派发（Claude Code 会话）：问询材料发送前审查，通过后调用 Fable

级别 1 - 写错的代价是问询材料带倾向或缺事实，Fable 的意见不能作为负责人裁定的依据；恢复途径是改材料再问一轮，不涉及任何标签。
Action: run
写于 2026-12-01 13:16，旧主审查会话（统筹），skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]，提交检查 v5。

**接收方：** 交付 `D:\Codex\2026-10-23\task-5\cl834_cl417_pc_fail_consult\fable\REPORT_CL834_FABLE_r2.md` 的会话 [C02]。做法与你上一轮 CL834 r2 相同，可沿用你自己的发送脚本。

**输入：** 问询材料 [C03]，只读它的 claims 块所列的文件。**写入：** `T5\cl839_cl417_owner_question_fable\fable\`。**花费：** 一次 Fable API 调用。

**背景：** 负责人要一份独立意见，判断 CL417 现在要不要训第二对、dev 要不要等它。这次材料把整个研究的状况写进去了，和 CL834 的问题不同。协调会话写了自己的判断，摘要 8 位前缀将在回答返回后提供；你不要去找它，也不要读 CL834 的两份回答或审查记录 [N01]。

## 1 发送前审查（先做）

只查两件事，结果写进 `fable\PRESEND_REVIEW.md`：
1. 倾向：材料是否以措辞、顺序、篇幅或省略偏向第 6 节任一方案。
2. 缺事实：回答第 7 节四个问题所需的事实，材料里是否缺；每条缺项写明出处文件与行号。
任一项有实质问题就停下报告，不调用 API。只有措辞上的小问题可以记下、照常发送。

## 2 调用

审查通过后，把材料从标题到 claims 块之前的正文原样作为用户消息发给 Fable，不加引导语、不加你自己的看法。请求与回答原文各存一份，并记各自的 SHA-256，放在 `fable\`。

## 3 要防的失误

- 不改材料正文；需要改就停下报告。
- 不打开任何以 `_s` 结尾、或名字含 judgement、truth、sealed、封存的目录；不打开 CL834 目录下的回答与审查文件。
- 看不懂就问，不要猜。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl834_cl417_pc_fail_consult\fable\REPORT_CL834_FABLE_r2.md | 99159d6df716b44b03e19a83a53332bd43a4718357266bbafa03054b845d7f06
C03 | exec | T5\cl839_cl417_owner_question_fable\PACKET_CL839_CL417_SECOND_PAIR_DECISION_r3.md | 7592a4579e4d9a82d3c3bbaf1252e3c60e597c30a1fce9036d920a4da20633a8
N01 | nocode | background and instructions for the sending session; no statement about code
```
