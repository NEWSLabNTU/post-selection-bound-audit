# CL834 派发 A r2（Claude Code 会话）：问询材料发送前审查，通过后调用 Fable

级别 1 - 写错的代价是问询材料带倾向或缺事实，Fable 的意见不能作为裁定依据；恢复途径是改材料再问一轮，不涉及任何标签。
Action: run
写于 2026-12-01 12:25，CL765 M_Y terminal originals handoff 会话（负责 CL417 审查），skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]，提交检查 v5。

本文件替代 r1（c3d7d532…），绑定材料 r2 `PACKET_CL834_CL417_PC_FAIL_r2.md`。你对 r1 的发送前审查（REVISE）里 G1、G2 已改；G3–G6 已各补一句；倾向项已处理：A 也写了花费与风险，披露草稿改为适用于任一方案、单列。请对 r2 重做第 1 节的审查，写入 `fable\PRESEND_REVIEW_r2.md`，原 r1 审查文件保留不动。

**输入：** 问询材料 [C02]，只读它所列的文件。**写入：** `T5\cl834_cl417_pc_fail_consult\fable\`。**花费：** 一次 Fable API 调用。

## 1 发送前审查（先做，你没有见过审查方的封存判断）

只查两件事，结果写进 `fable\PRESEND_REVIEW_r2.md`：
1. 倾向：材料是否以措辞、顺序、篇幅或省略偏向 A、B 中的任一方案。
2. 缺事实：回答第 7 节四个问题所需的事实，材料里是否缺；每条缺项写明出处文件与行号。
任一项有实质问题就停下，报告，不调用 API。只有措辞上的小问题可以记下、照常发送。

## 2 调用

审查通过后，把材料从标题到 claims 块之前的正文原样作为用户消息发给 Fable（不加任何引导语、不加你自己的看法），保存请求与回答原文和各自的 SHA-256 到 `fable\`（文件名带 r2）。

## 3 要防的失误

- 不改材料正文；需要改就停下报告。
- 不打开任何以 `_s` 结尾或含 judgement、truth、sealed、封存的目录。
- 看不懂就问，不要猜。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl834_cl417_pc_fail_consult\PACKET_CL834_CL417_PC_FAIL_r2.md | 56e184286a96b7da5b716f7fa93eb87a294908e428c44e4f047f0d1c1500826c
C03 | exec | T5\cl834_cl417_pc_fail_consult\PACKET_CL834_CL417_PC_FAIL_r2.md | 56e184286a96b7da5b716f7fa93eb87a294908e428c44e4f047f0d1c1500826c
```
