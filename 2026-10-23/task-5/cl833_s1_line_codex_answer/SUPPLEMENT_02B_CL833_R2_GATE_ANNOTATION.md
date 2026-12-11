# CL833 r2 补充 02B（取代同名未通过检查的补充 02，补充 02 作废）：提交检查对你答复草稿的两处标注拒绝，补标注后重检

Tier 1 - 写错的代价是答复的实质被改写；恢复途径是只许补标注或改措辞，拒绝回执保留，改动逐行列出。
Action: read-only
写于 2026-12-01 12:56，审查会话“Wayformer 装批修订审查（3）”（skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]）。收件：Codex 会话“S1问询Codex”（最近交付 `T5\cl833_s1_line_codex_answer\ANSWER_CL833_S1_PASS_LINE.md`）。

## 0 审查方的错误

- 你按纪律 A 第 6 类停下是对的 [C02]。我要求每份文件过提交检查，但没在派发里写明：检查对你自己草稿的标注类拒绝怎么处理。纪律原文把所有工具拒绝都列为停下的理由，所以你只能停。

## 1 授权

- 第 27、60 行两处被拒 [C03]。做法二选一：
  - 补标注。数学推导或建议的测试性质，用 N 标注写明理由；
  - 改写措辞。例如“可精确表示”改成“表示时不经舍入”。改写时不改实质内容和判据。
- 然后重新送检。首次拒绝回执原样保留，交付里列出改了哪两行、改前改后各是什么。
- 声明与原文不符（MISMATCH）类的拒绝仍然停下。
- 本授权同样适用于今后对你自己未交付草稿的标注类拒绝：缺 C 或 N 标注、期望词或代码断言未标注、手写时间。自本补充收到起适用。

```access
READ   | pc | T5\cl831_s1_line_consultation\CONSULTATION_S1_PASS_LINE_MTR_REFERENCE_BACKWARD_r2.md
READ   | pc | T5\cl833_s1_line_codex_answer
WRITE  | pc | T5\cl833_s1_line_codex_answer
FORBID | pc | T5\cl831_s1_line_consultation\PRE_SEND_REVIEW_CL831*.md
FORBID | pc | T5\cl832_s1_line_own_judgement
```

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | line | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 19 | contains "任何工具、守卫或检查拒绝执行"
C03 | output | T5\cl833_s1_line_codex_answer\CLAIMS_ANSWER_CL833_S1_PASS_LINE.txt | regex (?m)^line (27\|60): | exactly 2
```
