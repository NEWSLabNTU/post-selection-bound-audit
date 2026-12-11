# CL833 派发 r2（给 Codex）：独立回答 S1 通过线问询第 2 版

Tier 1 - 写错的代价是 S1 通过线建在不完整或被引导的回答上，正确的参考实现被拒或错误的被放过；恢复途径是对照另一位回答者与审查方事先写下的判断后再定，S1 的单精度比较在通过线写定之前不跑。
Action: read-only
写于 2026-12-01 12:21，审查会话“Wayformer 装批修订审查（3）”（skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]）。收件：一个新的 Codex 会话，负责人命名为“S1问询Codex”。本派发取代第 1 版 [C04]（未发出）。写入目标：`T5\cl833_s1_line_codex_answer\` 下你新建的 `ANSWER_CL833_S1_PASS_LINE.md` 与 `records\`。不连接服务器，不运行模型，没有花费。

发送条件：负责人在“S1问询发送”会话对第 2 版的发送前审查（`PRE_SEND_REVIEW_CL831_r2.md`）结论为 `VERDICT: CLEAN` 之后发本派发 [C02]。第 0 步核这一行存在且全文只出现一次，否则停下。

## 1 你要做的

- 读问询包第 2 版 [C03] 全文，以及它 claims 块点名的源文件。可以读 UniTraj 克隆里 `unitraj\models\mtr\` 下的文件，包括两个注意力算子的 CUDA 源码与 Python 包装。
- 回答第 4 节的五个问题，写成 `ANSWER_CL833_S1_PASS_LINE.md`：
  - 每个事实标出处（文件与行号）；
  - 推导写全；
  - 区分“读代码得到的”与“推断的”。
- 可以在本机写小脚本，用合成张量验证你的推导，例如某种求和次序下的误差界。脚本与输出存入 `records\`。
- 不在任何真实批次上运行；不计算这两个算子的参考实现或原核在单精度下对双精度的误差。理由：通过线要在看到这类数之前写定 [N01]。

## 2 不得打开或列出

- 假设与推理台账、研究日志；
- `T5\cl832_s1_line_own_judgement\`，以及 T5 下名字里带 sealed 或 own_judgement 的任何目录；
- `T5\cl831_s1_line_consultation\` 下的两份审查文件（`PRE_SEND_REVIEW_CL831*.md`）、两份报告（`REPORT_CL831_PRESEND*.md`）、`records\`、`records_r2\` 与 `fable_*` 各文件。只读该目录里问询包第 2 版本身。

这些含有审查方或另一位回答者的判断。目录检索限于 `unitraj\models\mtr\` 与你自己的目录 [N02]。

## 3 交付

答复文件；`records\`；报告里附第 0 步（本派发与问询包旁回执都以 `RESULT: PASS` 结尾）、前提文件节与命令记录（纪律 C 节）。交付后停下。看不懂或拿不准的地方写进答复，不要猜。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | line | T5\cl831_s1_line_consultation\send_packet_cl831_r2.py | 75 | contains "the pre-send review verdict is not a single CLEAN line"
C03 | sha | T5\cl831_s1_line_consultation\CONSULTATION_S1_PASS_LINE_MTR_REFERENCE_BACKWARD_r2.md | ed77390391844ea6c4fbef1e3b6134c018721edf86fb1526198d6a2cd8318c25
C04 | sha | T5\cl833_s1_line_codex_answer\DISPATCH_CL833_CODEX_S1_PASS_LINE_ANSWER.md | 8cbdfbfdaf4bd52a0459e4ccd0a2499bb42fdfc125293812aee573635746c2fd
N01 | nocode | 对回答者可做之事的限制，不是代码行为
N02 | nocode | 检索范围的限制
```
