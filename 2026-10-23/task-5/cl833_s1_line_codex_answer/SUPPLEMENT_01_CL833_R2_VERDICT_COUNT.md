# CL833 r2 补充 01：第 0 步的 VERDICT 行由审查方核过，你不打开该文件

Tier 1 - 写错的代价是 Codex 在未经审查干净的问询包上作答；恢复途径是下面的计数由审查方在本机按整行匹配算出，并由提交检查复算。
Action: read-only
写于 2026-12-01 12:39，审查会话“Wayformer 装批修订审查（3）”（skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]）。收件：Codex 会话“S1问询Codex”（最近交付 `T5\cl833_s1_line_codex_answer\records\check_receipts.txt`）。

## 0 审查方的错误

- 你的停步成立。r2 第 7 行要你核 `PRE_SEND_REVIEW_CL831_r2.md` 里的 VERDICT 行 [C02]，第 23 行又不许你打开它 [C03]。两条要求互相冲突，是我写派发时没有把要求和禁区放在一起核对。
- 防止再犯：我的派发从现在起附一个访问清单（读、写、运行、禁止、要核的文件），提交前用脚本核对 [C04]。脚本按 r2 的原样内容核对时，会拒绝这处冲突。

## 1 计数结果

- `PRE_SEND_REVIEW_CL831_r2.md` 的摘要见 [C05]。
- 整行等于 `VERDICT: CLEAN` 的行数为 1 [C06]，在第 8 行 [C07]。
- 你不打开该文件，第 2 节的禁区不变。r2 第 0 步的这一项以本补充代替；其余各项照 r2 原文。核完本补充旁的回执以 `RESULT: PASS` 结尾后，从第 1 步继续。

```access
READ   | pc | T5\cl831_s1_line_consultation\CONSULTATION_S1_PASS_LINE_MTR_REFERENCE_BACKWARD_r2.md
READ   | pc | T5\cl833_s1_line_codex_answer
WRITE  | pc | T5\cl833_s1_line_codex_answer
FORBID | pc | T5\cl831_s1_line_consultation\PRE_SEND_REVIEW_CL831*.md
FORBID | pc | T5\cl832_s1_line_own_judgement
```

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | line | T5\cl833_s1_line_codex_answer\DISPATCH_CL833_CODEX_S1_PASS_LINE_ANSWER_r2.md | 7 | contains "第 0 步核这一行存在且全文只出现一次"
C03 | line | T5\cl833_s1_line_codex_answer\DISPATCH_CL833_CODEX_S1_PASS_LINE_ANSWER_r2.md | 23 | contains "`PRE_SEND_REVIEW_CL831*.md`"
C04 | sha | T5\cl834_reviewer_dispatch_conflict_check\access_block_check.py | 1f462762edd5f415b6c3a7467d92210c6da63c08ef5acf6f0aa733f39bd992eb
C05 | sha | T5\cl831_s1_line_consultation\PRE_SEND_REVIEW_CL831_r2.md | 58e88d59be5a183c850ecf1c44763cc2ef460d8fa6d91f266c5b311ea092659c
C06 | output | T5\cl831_s1_line_consultation\PRE_SEND_REVIEW_CL831_r2.md | regex (?m)^VERDICT: CLEAN$ | exactly 1
C07 | line | T5\cl831_s1_line_consultation\PRE_SEND_REVIEW_CL831_r2.md | 8 | contains "VERDICT: CLEAN"
```
