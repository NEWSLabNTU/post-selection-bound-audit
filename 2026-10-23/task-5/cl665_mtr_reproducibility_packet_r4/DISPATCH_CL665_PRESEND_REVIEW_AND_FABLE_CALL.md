# CL665 派发：MTR 复现性问询包第 4 稿的发送前审查，与一次 Fable API 调用

级别 1 - 写错的代价是一份带倾向或缺事实的问询包被发出，得到的答复不能用，损失一次调用与半天；恢复途径是换新文件名重写问询包后重审重发。
Action: run [C02]
写于 2026-11-27 21:23，审查方（问询包第 4 稿的撰写会话），skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C07]。收件：一个 Claude Code 会话，条件见下一段。输入：本文件、问询包 [C01]、发送脚本 [C02]。写入目标：`T5\cl665_mtr_reproducibility_packet_r4\` 下由你新建的 `PRE_SEND_REVIEW_CL665.md`、`REPORT_CL665_PRESEND.md`、`records\` 下你新建的文件，以及发送脚本自己写出的文件。下游：负责人把同一份问询包转给另一位回答方；两份答复回来后由审查方对照。可能的花费：一次 API 调用，脚本内的预留上限为 4 美元 [C04]，按本包字节数算出的预留是 2.5812 美元 [C13]。

收件条件：接这份派发的会话没有读过“假设与推理台账”2026-11-27 的 20:06 与 20:24 两条，也没有读过第 2 节禁读清单里的任何一项。读过的话请先告诉负责人，不要开始。

本派发取代 `T5\cl660_mtr_determinism_consultation\` 下的派发 [C12]、问询包各稿与发送脚本；那些文件作废，不要在它们上面做任何事。

发送条件：负责人把本派发发给你，即批准在审查结论为 CLEAN 时发出这一次调用。结论不是 CLEAN 时不发。

## 0 这项工作服务于论文的哪句话

“固定预算下事后挑选对象的收益空间不可靠，以及其背后的机制，在五个模型上成立，其中两个模型的代码不来自 UniTraj。”MTR 是五个模型之一。这次问询要弄清的是 MTR 训练的复现性该怎样对待，由负责人在答复回来后决定。

## 1 你要做的两件事，按先后

**第一件：发送前审查。** 精读问询包 [C01] 全文（正文是第 0 至 7 节，第 8 节是摘录与扫描），查两件事，别的不查：

- 有没有倾向或引导：正文的措辞、事实的取舍与先后、五个问题的译法，是否把回答者推向某个答案。每一句转述都要对着它所引的摘录行读，查两样：有没有说过头；这句话在源文件里管的是不是同一件事。源文件里那一行所在的段落也要看，不要停在被摘的那一行。
- 对这五个问题而言，事实有没有缺：有没有哪个问题，回答者照包里的材料答不了，而缺的那条事实本可以从包里列出的文件读到。

把结果写成 `PRE_SEND_REVIEW_CL665.md`：逐条列出有倾向的句子（引原句，说明推向哪边）与缺的事实（说明哪个问题需要它），每条标明是否足以改变回答。文件里单独一行写结论，写法是 `VERDICT: CLEAN` 或 `VERDICT: REVISE`，全文出现一次；发送脚本读这一行 [C03]。结论怎样定由你判断：存在很可能改变回答、或让回答者照包答不了的问题时写 REVISE。

五个问题是负责人让先前的会话定下的原题，包里照原题翻译。问题本身带不带预设，你照实记录，但它不单独构成 REVISE 的理由；改不改题由负责人定。

**第二件：结论为 CLEAN 时发送。** 依次运行，输出原样存入 `records\`：

1. `python send_packet_cl665.py check`
2. `python send_packet_cl665.py selftest`
3. `python send_packet_cl665.py send` 或 `python send_packet_cl665.py send-stream`，二者选一，运行一次。两种方式的差别在传输方式：前者不用流式，后者经 anthropic SDK 用流式，后者是 `T5\cl638_feasibility_survey_fable\SEND_CL638_FABLE_r2.py` 里记录为成功过的请求形式。选哪一种由你在发出请求之前按本机情况决定，并在报告里写明理由。

结论为 REVISE 时三条都不运行，交付审查文件与报告后停下。

## 2 约束（不可变）

- **你不得打开或列出下列材料**，它们含有审查方对这个问题的判断，读了你就不再是独立的审查者：假设与推理台账与研究日志（两份云端文档，本任务不需要）；`T5\cl654_cl649_report_gate\`、`T5\cl663_cl660_presend_review_gate\`、`T5\cl664_packet_r4_handoff\` 三个目录；`T5\cl655_mtr_determinism_sealed\`、`T5\cl661_mtr_determinism_sealed_packet_writer\`，以及 T5 下名字里带 sealed 的任何其他目录。
- 可以打开的：问询包第 8 节点名的源文件，逐个点名打开；UniTraj 克隆里 `unitraj\models\mtr\` 目录下的文件、`unitraj\configs\method\MTR.yaml`、`unitraj\train.py` 与仓库根目录的 `setup.py`；本目录下的摘录脚本 [C10]、组装脚本 [C11]、摘录输出 [C09] 与 `records\`。目录检索与递归列名限于 `unitraj\models\mtr\` 与本目录。
- 先前那一稿的审查文件（`T5\cl660_mtr_determinism_consultation\PRE_SEND_REVIEW_CL660.md`）你可以读，但要在写完你自己对第 4 稿的逐条清单之后再读，用途是核对那里列为重要的各条在第 4 稿里是否已经消除；没有消除的写进审查文件。
- 不改问询包 [C01] 的任何字节，不改发送脚本 [C02]。你认为该改的地方写进审查文件，不替回答者补事实后改包。
- 发送做一次。预留文件一旦写出，无论请求结果如何都不重发；失败就保全现场，停下报告。
- 不给模型任何工具，不加请求参数；请求体的键见 check 的输出 [C14]。
- 不读任何受保护的标签、分数或封存判断；不连接服务器。
- 审查文件里不写你自己对五个问题的看法。

## 3 验收（性质；验收计划由你写，随交付交回）

| 性质 | 它保护什么 | 检查在什么情形下必须失败 |
|---|---|---|
| 第 8 节每一行摘录与源文件的该行相同（去掉行尾空白；去掉组装脚本加在句首的方括号记号，带记号的行就是包末尾清单里 C35 至 C46 所指的那些行 [C16] [C17]） | 回答者依据的原文是真的 | 任一行改一个字符时，比对报告该行不同 |
| 被发送的字节就是审查过的问询包 | 审查与发送针对同一份文本 | 问询包的摘要与脚本内钉住的值 [C06] 不同时，check 与两种 send 都拒绝 |
| 结论为 CLEAN 才会发送 | 带倾向或缺事实的包不被发出 | 审查文件缺失、结论行不是 CLEAN、或结论行多于一行时，脚本拒绝 |
| 最多发生一次调用 | 花费不重复、答复不重复 | 目录里已有预留文件或上一次的输出时，脚本拒绝 |
| 答复原样保存 | 事后对照用的是模型的原话 | 保存的正文与响应 JSON 里各文本块用换行拼接的结果不相同 |
| 输出上限为 32000 [C05]，请求体不含工具 | 花费有界；答复就是正文 | check 打印的键里出现 tools，或上限不是该值 |

表中第二至第六条性质，撰写方已用替身在本目录之外演练过 check 与 selftest 两种方式，脚本与输出见 `records\rehearse_send_check_cl665.sh` 与它的输出 [C13]。两种 send 方式没有演练过，因为演练就要发请求；这是本派发里没有被跑过的部分。

要防的失误：为了让 check 通过去改审查结论或改脚本；把先前那一稿的审查结论搬过来而没有重读第 4 稿；把被摘的一行当成整段的意思；把你自己对问题的看法写进审查文件；请求失败后重发；读了第 2 节禁读的材料。看不懂或拿不准的地方停下问，不要猜。

## 4 交付

`PRE_SEND_REVIEW_CL665.md`；`records\` 下摘录比对脚本与输出、check 与 selftest 与 send 的原始输出；脚本写出的 `fable.reserved`、`fable_response.json`、`fable_response.md`（发送了才有；请求失败时还有 `fable_error.txt`）；一份简短报告 `REPORT_CL665_PRESEND.md`，按核对纪律 v4 的 C 节附第 0 步、验收计划、前提文件节与破坏性命令扫描。第 0 步除本派发的回执外，也核问询包旁的回执 [C08]：最后一行是 `RESULT: PASS`，记录的摘要等于 [C01]。交付后停下。

## 5 授权

- 环境与工具问题你自己解决并事后记录，例如密钥读取方式、Python 解释器路径、anthropic 包是否可用。
- 发送脚本在写出预留文件之前因环境原因失败时，可以另存新文件名修正后运行，写明原因并保留两次输出；改动不得触及钉住的摘要、审查结论的判断、模型名、输出上限、花费上限与请求体的键。预留文件写出之后的任何失败，按纪律 A 的一次性步骤处理：停下，不修复，不重发。
- 可以使用子代理与工作流。子代理受第 2 节同样的禁读清单与检索范围约束，提示里原样带上；它们的结论不直接进审查文件，每条进入审查文件的重要项由你本人在源文件上复核；交付里附它们的工具调用范围记录。
- 核对纪律 v4 [C07] 全文适用，从该文件的分隔线起至文末。纪律 C 节里写的共用扫描脚本路径是一个不存在的相对名，实际位置是 `T5\cl637_reviewer_tools_v4\scan_session.py` [C15]，用这一个。
- 拿不准是否触及纪律 A 的停下类别时，停下问。

```claims
C01 | sha | T5\cl665_mtr_reproducibility_packet_r4\PACKET_CL665_MTR_REPRODUCIBILITY_r4.md | a4ca64b8c0a386bd772e35d6d8553719a741503a7b5d0ab31c10006f59dc6cdf
C02 | exec | T5\cl665_mtr_reproducibility_packet_r4\send_packet_cl665.py | 7dd95eb47fd2697d888c0dd1a0649f1263bbc3559931992bbbff7fd65980419a
C03 | line | T5\cl665_mtr_reproducibility_packet_r4\send_packet_cl665.py | 68 | contains "assert verdicts == ["VERDICT: CLEAN"]"
C04 | line | T5\cl665_mtr_reproducibility_packet_r4\send_packet_cl665.py | 33 | contains "CAP_USD = 4.0"
C05 | line | T5\cl665_mtr_reproducibility_packet_r4\send_packet_cl665.py | 32 | contains "MAX_TOKENS = 32000"
C06 | line | T5\cl665_mtr_reproducibility_packet_r4\send_packet_cl665.py | 29 | contains "PIN = "a4ca64b8c0a386bd772e35d6d8553719a741503a7b5d0ab31c10006f59dc6cdf""
C07 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C08 | sha | T5\cl665_mtr_reproducibility_packet_r4\CLAIMS_PACKET_CL665_MTR_REPRODUCIBILITY_r4.txt | 538a0c0d94535557b3a2441478e7415683a5a43d3f8bc18254cf55f31bc1d19e
C09 | sha | T5\cl665_mtr_reproducibility_packet_r4\EXCERPTS_CL665_run2.md | b67f5598fa7a0016c5b1618f4cdd7681929eadda1c3c53bf9053e2bdfeffc225
C10 | sha | T5\cl665_mtr_reproducibility_packet_r4\build_excerpts_cl665.py | c7f2f47bedab63b7f6fa47d126be4bb66319d95c7c7a7628206dfb885114c048
C11 | sha | T5\cl665_mtr_reproducibility_packet_r4\assemble_cl665.py | c4be68a1a1dea3deb48964f16e83d8886a4e52b713d13e262b5da2662294d69a
C12 | sha | T5\cl660_mtr_determinism_consultation\DISPATCH_CL660_PRESEND_REVIEW_AND_FABLE_CALL_r2.md | 1d63373cf3b101fae9685702af406d39d7d45d7b312dff398eba4db0baa5dee9
C13 | output | T5\cl665_mtr_reproducibility_packet_r4\records\rehearse_send_check_cl665_out.txt | regex reserve_usd=\(154456\+8192\)\*8e-06\+32000\*4e-05=2\.5812 cap_usd=4\.0 | exactly 1
C14 | output | T5\cl665_mtr_reproducibility_packet_r4\records\rehearse_send_check_cl665_out.txt | regex keys=\['max_tokens', 'messages', 'model'\] | exactly 1
C15 | sha | T5\cl637_reviewer_tools_v4\scan_session.py | 9b46d3408d719d824a60cd29ccaa2697c0f6b32c646394d31f97895c5f8aec03
C16 | output | T5\cl665_mtr_reproducibility_packet_r4\PACKET_CL665_MTR_REPRODUCIBILITY_r4.md | regex ^C(3[5-9]\|4[0-6]) [\|] line [\|]  | exactly 12
C17 | output | T5\cl665_mtr_reproducibility_packet_r4\PACKET_CL665_MTR_REPRODUCIBILITY_r4.md | regex ^- .*\[C(3[5-9]\|4[0-6])\] | exactly 12
```
