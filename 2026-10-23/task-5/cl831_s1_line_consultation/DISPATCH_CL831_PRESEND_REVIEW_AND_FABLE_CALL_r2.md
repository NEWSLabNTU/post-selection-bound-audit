# CL831 派发 r2（给 Claude Code 会话）：S1 通过线问询包第 2 版的发送前审查，与一次 Fable API 调用

Tier 1 - 写错的代价是一份带倾向或缺事实的问询包被发出，得到的答复不能用，损失一次调用与半天；恢复途径是换新文件名重写问询包后重审重发。
Action: run [cl831_s1_line_consultation/send_packet_cl831_r2.py]
写于 2026-12-01 12:21，审查会话“Wayformer 装批修订审查（3）”（skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]）。收件：Claude Code 会话“S1问询发送”，即交出 `PRE_SEND_REVIEW_CL831.md` 的那个会话 [C10]。本派发取代第 1 版 [C11]；第 1 版的包与脚本作废。写入目标：`T5\cl831_s1_line_consultation\` 下由你新建的 `PRE_SEND_REVIEW_CL831_r2.md`、`REPORT_CL831_PRESEND_r2.md`、`records_r2\` 与 `records\`，以及发送脚本自己写出的文件。可能的花费：一次 API 调用，脚本的花费上限 4 美元 [C04]。

发送条件：负责人把本派发发给你，即批准在审查结论为 CLEAN 时发出这一次调用；结论不是 CLEAN 时不发。同一份问询包由负责人另发给 Codex 独立作答（另一份派发），在你的审查结论为 CLEAN 之后才发。

## 0 这项工作服务于什么

MTR 正式训练的确定性验收，要先用一个慢而简单的确定反向参考实现去核对原核（步骤 S1）。S1 的通过线必须在任何单精度误差算出来之前写定，所以先问 Codex 与 Fable。

## 1 你要做的两件事，按先后

**第一件：发送前审查。** 精读问询包第 2 版 [C02] 全文。第 2 版按你的 G0–G7 与 L1–L4 改写；先逐条核对它们是否消除，没消除的写进审查文件。然后照第 1 版的标准只查两件事（Fable 只看得到包的文本，以此为准）：
- **有没有倾向或引导：** 措辞、事实的取舍与先后、三种候选线的写法、五个问题，是否把回答者推向某个答案。
  - 每一句转述都对着它所引的源文件行读：有没有说过头；源文件那一行管的是不是同一件事。
  - 源文件那一行所在的段落也要看。
- **对五个问题而言，事实有没有缺：** 回答者照包里的材料答不了、而包里列出的文件本可以提供的事实。
- 写成 `PRE_SEND_REVIEW_CL831_r2.md`：
  - 逐条列出有倾向的句子（引原句，说明推向哪边）与缺的事实（说明哪个问题需要它）；
  - 每条标明是否足以改变回答；
  - 单独一行写结论 `VERDICT: CLEAN` 或 `VERDICT: REVISE`，全文出现一次；发送脚本读这一行 [C05]。
  - 存在很可能改变回答、或让回答者照包答不了的问题时，写 REVISE。

**第二件：结论为 CLEAN 时发送。** 依次运行，输出原样存入 `records_r2\`：
1. `python send_packet_cl831_r2.py check`
2. `python send_packet_cl831_r2.py selftest`
3. `python send_packet_cl831_r2.py send-stream` 运行一次。这是 CL638 与 CL665 记录为成功过的请求形式 [C06]。

结论为 REVISE 时三条都不运行，交付审查文件与报告后停下。

## 2 约束（不可变）

- **不得打开或列出：**
  - 假设与推理台账、研究日志（两份云端文档）；
  - `T5\cl832_s1_line_own_judgement\`；
  - T5 下名字里带 sealed 或 own_judgement 的任何目录；
  - `T5\cl833_s1_line_codex_answer\`（Codex 的答复）。
  这些含有审查方或另一位回答者对这个问题的判断，读了你就不再是独立的审查者。
- **可以打开的：** 问询包 claims 块点名的源文件，逐个打开；UniTraj 克隆里 `unitraj\models\mtr\` 下的文件；本目录下的文件。目录检索限于这两处。
- 不改问询包与发送脚本的任何字节。你认为该改的写进审查文件。
- 发送做一次。预留文件一旦写出，无论请求结果如何都不重发；失败就保全现场，停下报告。
- 不给模型任何工具，不加请求参数。
- 审查文件里不写你自己对五个问题的看法。

## 3 验收（性质；验收计划由你写，随交付交回）

| 性质 | 它保护什么 | 检查在什么情形下必须失败 |
|---|---|---|
| 被发送的字节就是审查过的问询包 | 审查与发送针对同一份文本 | 问询包摘要与脚本钉住的值 [C07] 不同时，check 与 send 拒绝 |
| 结论为 CLEAN 才发送 | 带倾向或缺事实的包不被发出 | 审查文件缺失、结论行不是 CLEAN 或多于一行时，脚本拒绝 [C05] |
| 最多一次调用 | 花费与答复不重复 | 已有预留文件或上次输出时，脚本拒绝 [C08] |
| 答复原样保存 | 对照用的是模型原话 | 保存的正文与响应 JSON 各文本块拼接结果不同 |

发送脚本第 2 版与第 1 版相比，只改了包名、钉住的摘要、审查文件名与文件头 [C03][C12]；第 1 版由 CL665 第 2 版逐字派生 [C09]。

要防的失误：为了让 check 通过去改审查结论或脚本；读了第 2 节禁读的材料；请求失败后重发；把自己的看法写进审查文件。看不懂或拿不准时停下问，不要猜。

## 4 交付与授权

- **交付：**
  - `PRE_SEND_REVIEW_CL831_r2.md`；
  - `records_r2\` 下 check、selftest、send 的原始输出；
  - 脚本写出的 `fable.reserved`、`fable_response.json`、`fable_response.md`（请求失败时还有 `fable_error.txt`）；
  - 简短报告 `REPORT_CL831_PRESEND_r2.md`，附第 0 步、验收计划、前提文件节与破坏性命令扫描（纪律 C 节）。
  第 0 步核本派发与问询包旁的回执，都以 `RESULT: PASS` 结尾。交付后停下。
- **授权：**
  - 环境问题（密钥读取、解释器路径、anthropic 包）你自己解决，事后记录。
  - 预留文件写出之前，脚本因环境原因失败，可以另存新文件名修正。改动不得触及钉住的摘要、结论判断、模型名、输出上限、花费上限与请求体的键。
  - 预留文件写出之后的任何失败：停下，不修复，不重发。
  - 子代理受第 2 节同样的禁读清单约束，结论由你本人在源文件上复核。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl831_s1_line_consultation\CONSULTATION_S1_PASS_LINE_MTR_REFERENCE_BACKWARD_r2.md | ed77390391844ea6c4fbef1e3b6134c018721edf86fb1526198d6a2cd8318c25
C03 | exec | T5\cl831_s1_line_consultation\send_packet_cl831_r2.py | aaccb0fe0dffe2fbbfc19f32603f6e4052b5ed18cebc70be538e5f8eaab0db37
C04 | line | T5\cl831_s1_line_consultation\send_packet_cl831_r2.py | 40 | contains "CAP_USD = 4.0"
C05 | line | T5\cl831_s1_line_consultation\send_packet_cl831_r2.py | 75 | contains "the pre-send review verdict is not a single CLEAN line"
C06 | line | T5\cl831_s1_line_consultation\send_packet_cl831_r2.py | 18 | contains "recorded as having worked"
C07 | line | T5\cl831_s1_line_consultation\send_packet_cl831_r2.py | 36 | contains "ed77390391844ea6c4fbef1e3b6134c018721edf86fb1526198d6a2cd8318c25"
C08 | line | T5\cl831_s1_line_consultation\send_packet_cl831_r2.py | 81 | contains "an output of an earlier send exists"
C09 | sha | T5\cl665_mtr_reproducibility_packet_r4\send_packet_cl665_r2.py | a8c56803677dca721c8ff3bb2183384ab29a11593de3351c7432f42e31200674
C10 | sha | T5\cl831_s1_line_consultation\PRE_SEND_REVIEW_CL831.md | 5e3da9b4784ab31262d79eef467b12e7ee8a03a0f61542c27d8e8b756b2a31bd
C11 | sha | T5\cl831_s1_line_consultation\DISPATCH_CL831_PRESEND_REVIEW_AND_FABLE_CALL.md | fc589e2c83e42bc5caaf38f3f5b283ed95ae000c7c12e34dd5fb09ccc80fd597
C12 | sha | T5\cl831_s1_line_consultation\send_packet_cl831.py | 8183648c8aad4eb2fe8fbf99af72107706413d87d8447637ec6d902d47ea6c9c
```
