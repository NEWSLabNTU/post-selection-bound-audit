# CL665 交付记录：MTR 复现性问询包第 4 稿、发送脚本与发送前审查派发

级别 1 - 写错的代价是问询包再被发送前审查退回一轮；恢复途径是发送前审查与答复回来后的对照。
Action: none
写于 2026-11-27 21:24，问询包第 4 稿的撰写会话（按交接 [C05] 接手）。输入：交接第 2 节点名的文件。写入目标：本目录。下游：负责人把派发 [C03] 发给一个 Claude Code 会话；审查通过后把问询包 [C01] 转给 Codex。可能的花费：无（我没有发任何请求，没有连服务器）。

## 1 交出的文件

- 问询包第 4 稿 [C01]，英文，回执为 PASS，46 条核对相符 [C10]。
- 发送脚本 [C02]：钉住第 4 稿的摘要；输出上限 32000；预留算式写在脚本文件头，按本包字节数为 2.5812 美元 [C12]，上限 4 美元不变。它没有单独过 commit_gate：该工具要求文件以核对清单块结尾，Python 文件做不到；它由派发里的执行脚本核对项按摘要绑定。
- 发送前审查派发 [C03]，回执为 PASS，17 条核对相符 [C11]。
- 摘录脚本 [C04]、组装脚本、摘录输出（run2 为现行；run1 是 F09 改范围之前的作废草稿，留着没删）、`records\` 下我的三份核对脚本与输出。
- 我自己的封存判断写于动笔之前，放在单独的目录，摘要已在回复里交给负责人；路径不在包里，也不在派发里。

## 2 把关记录第 3 节 8 条与第 4 稿的对照

| 清单项 | 第 4 稿里的位置 | 出处（包第 8 节的编号） |
|---|---|---|
| 1 裁定第 1、2 两项摘全；先写裁定的验收，再单列给执行方的一句转述并注明差别 | 第 2 节：逐行转述 L8 至 L20；“The one-sentence paraphrase”一段列出三处差别 | F01（L1、L5、L7 至 L20），F02，F03，F04 L19 |
| 2 删去“Wayformer 计划带着同一项测试”两句；数值门一行转述进正文 | 第 4 节。计划里“替身标签上启动两次”一句没有摘、没有提 | F06（L3、L308、L318、L319） |
| 3 CL417：确认原话、用途、带豁免路径的深比较、结果的出处 | 第 3 节 | F07，F08 L5，F09（L25、L42） |
| 4 删去先前摸底的结论，改成中性未测项 | 第 6 节 | 无结论性句子；第 0 节末条请回答者指出任何读起来像建议的句子 |
| 5 补 G1 至 G4；G5、G7、G8 与未知项 | G1 在 5.7；G2 在 5.6；G3 在 5.4 与 5.8；G4 在 5.5；G5 在 5.4（四个梯度输出都经原子加）；G6 在 5.8；G7 在 5.3 与 5.4 末条；G8 在 5.9；未知项在第 6 节 | F12 至 F35，M1 至 M4 |
| 6 标题不预设结论；142 的话照条件句并带共卡；第 1 节每句配出处 | 标题与页眉的 Downstream 一句；第 1 节每条带编号与行 | F04，F10 L16，F11 L9，F37 |
| 7 扫描标题与实际扫描的文件类型对齐 | M1 标题写明四种后缀，与脚本里的后缀元组一致 | 摘录脚本 [C04] |
| 8 新文件名、新摘要、新发送脚本、重审派发 | 本目录各文件，名字不与 cl660 目录下的重名 | [C01] [C02] [C03] |

审查文件里另外几条的处置：S8 所指的三处无出处陈述，论文作者与会议名已删，表 2 摘进 F37，“我们的 AutoBot 训练所用提交”一句删去，改为克隆的 HEAD（M4）并写明服务器上的 MTR 文件尚未比对；计划是冻结候选稿一事照 F06 L3 写明。审查文件第 3 节说 `models/mtr` 下没有构建脚本：构建脚本在仓库根目录，已摘为 F35。

## 3 交接里两处没落到出处的事

- “CL417 的 100 次比对全部通过”：出处是把关记录 [C06]，其中写明比对一项按执行方读数已通过、累计比对覆盖第 1 到 100 轮 [C07]。包里照这份记录写，并写明当时是执行方读数。
- UniTraj 里另两个模型的评估前向：在本机克隆里，AutoBot 的 forward 无条件调用损失计算，按训练与否分支的几行是被注释掉的 [C08]；Wayformer 的 forward 同样无条件计算损失 [C09]。两个 forward 函数我整段读了，两个文件的其余部分没读；我们自己的入口是否绕开这条路径不在这句话的范围内（Wayformer 计划的一行写了标签前入口绕开含真值的损失路径，已摘为 F06 L308）。这两条不进问询包的问题。

## 4 阅读记录

- 读了全文：交接 [C05]；把关记录、审查文件、交付报告、第 3 稿、旧摘录脚本、旧组装脚本 r2、旧发送脚本、旧派发 r2；10-30 两份裁定记录；CL417 裁定记录与补充 01；第三模型线交接与补充；核对纪律 v4；`MTR.py`、`MTR.yaml`、`MTR_utils.py`、`motion_utils.py`、`loss_utils.py`；注意力算子的 `__init__.py`、`attention_utils_v2.py`、`attention_api.cpp`、`attention_func_v2.cpp` 与头文件、两个 v2 核；近邻算子的 `knn_utils.py`、`knn_gpu.cu` 与头文件、`knn.cpp`、`knn_api.cpp`；入口线的 `entry_determinism.py`；上游 `train.py` 与 `setup.py`；CL645 把关记录 r2；`commit_gate.py`、工具说明、环境文件；`SEND_CL638_FABLE_r2.py`。
- 读了一部分：Wayformer 计划（L296 至 L372，含第 3 节整张表与“盲终拟合中断与重启”全段；另 L1、L3 与六个关键词的命中行；其余没读）；cl660 的 `records\` 下三份较长的输出（摘录比对输出看了汇总行与全部非相符行，代理范围记录与会话扫描 r2 每行看了前三四百个字符）；两个 v1 核（L14 至 L70）；`multi_head_attention_local.py`（L44 起）；编码器层与解码器层文件（类定义起至文末）；CL649 派发（L1 至 L40）；Beyond Accuracy 提取文本（L855 至 L895）；v3 运行记录（L503 至 L514）；台账 2026-11-27 各条（11:03 起全文；此前七条看了开头）。
- 没读：两个封存目录；cl654 把关记录；研究日志；CL649 报告正文；v1 的 Python 封装与 C++ 封装；`multi_head_attention.py`；`position_encoding_utils.py`；cl660 下第 3 稿之前的各稿。
- 台账 20:02、20:06、20:24 三条，我是在封存自己的判断之后才读的。

## 5 我选的做法、被否的备选、没有跑过的部分

- 请求体取三个键（模型、输出上限、消息），去掉旧脚本里的 `output_config`。理由：旧脚本从未运行过，那个参数没有成功记录；三个键的形式在 `SEND_CL638_FABLE_r2.py` 里有成功记录。被否的备选：保留该参数，风险是请求被拒而预留文件已写出。
- 流式与否不替执行方定：脚本提供两种方式，执行方在发出请求前二选一。被否的备选：让执行方另存改写脚本，那样绑定的摘要就不是实际运行的文件。
- 计划里“替身标签上启动两次”一句不摘不提。被否的备选：按它的真实范围（盲终拟合）写进包；理由是清单第 2 条要求删去，且它与 MTR 训练的五个问题无关。
- 正文里的数字都加了核对记号，由 commit_gate 对着源文件或摘录输出核对，不靠手抄。
- 没有跑过的部分：两种 send 方式（跑就要发请求）；包里一切关于运行时行为的内容本来就写为未测。
- 单价 8 与 40 美元每百万令牌：我查了网页上的转述（多个第三方页面一致，写明取自官方价目页），没有打开官方价目页本身。

## 6 过程中的差错

- 正文的一次重提交落了旧字节：提交后设备上的摘要仍是上一版，我等待后强制重提交，再比对相符。此后每次提交前先等几秒，提交后都比对了摘要。
- 摘录第一次运行（run1）摘了 CL645 把关记录里带它自己核对记号的一行，与本包的记号冲突；改用不带记号的两行后重跑为 run2，组装脚本加了一条拒绝规则。
- 派发草稿里一处把“第二至第六条性质”写成了“后四条”，逐句复读时改正，改正后才过的正式回执。

## 7 给负责人的改题建议（第 4 稿仍按原题）

- 问题 2 里“检查点逐位相同”是转述句的说法，不是 10-30 裁定的原文。建议改为“用哪些可检查的条件替代裁定第 1 项的验收（固定短段、两次启动、所列各项状态相同）才算充分”。理由：照原题，回答者会去替代一条裁定里没有的要求。包里已在第 2 节末注明这个短语的来历。
- 问题 3 里“不改前向数值”排除了会改变前向末位的做法。若负责人也想听这一类做法，可把这半句改成“前向数值变或不变的做法各有哪些”。我的倾向是保留原题：前向不变是与 Beyond Accuracy 同一实现这句话的前提。

```claims
C01 | sha | T5\cl665_mtr_reproducibility_packet_r4\PACKET_CL665_MTR_REPRODUCIBILITY_r4.md | a4ca64b8c0a386bd772e35d6d8553719a741503a7b5d0ab31c10006f59dc6cdf
C02 | sha | T5\cl665_mtr_reproducibility_packet_r4\send_packet_cl665.py | 7dd95eb47fd2697d888c0dd1a0649f1263bbc3559931992bbbff7fd65980419a
C03 | sha | T5\cl665_mtr_reproducibility_packet_r4\DISPATCH_CL665_PRESEND_REVIEW_AND_FABLE_CALL.md | 29a93e7c4970f360e97016057ecf5cd34d438f6541ad94aaaab08513c51b7d25
C04 | sha | T5\cl665_mtr_reproducibility_packet_r4\build_excerpts_cl665.py | c7f2f47bedab63b7f6fa47d126be4bb66319d95c7c7a7628206dfb885114c048
C05 | sha | T5\cl664_packet_r4_handoff\HANDOFF_CL664_PACKET_R4.md | b300c7c941d58f926793c2de3da83313e7d9b25729cf41470bde806277c6ede5
C06 | sha | T5\cl645_cl417_mx_v3_terminal\GATE_CL417_MX_V3_TERMINAL_AND_S1_FINAL_r2.md | 529c0609dd054aaab39eebbaab63853f0f586d46f97f4ceb32103f282f2e06ff
C07 | line | T5\cl645_cl417_mx_v3_terminal\GATE_CL417_MX_V3_TERMINAL_AND_S1_FINAL_r2.md | 25 | contains "比对一项按读数已通过"
C08 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\autobot\autobot.py | 371 | contains "loss = self.get_loss(batch, output)"
C09 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\wayformer\wayformer.py | 182 | contains "loss = self.criterion(output, ground_truth, inputs['center_gt_final_valid_idx'])"
C10 | output | T5\cl665_mtr_reproducibility_packet_r4\CLAIMS_PACKET_CL665_MTR_REPRODUCIBILITY_r4.txt | regex ^claims: 46 \(deferred to executor: 0\)$ | exactly 1
C11 | output | T5\cl665_mtr_reproducibility_packet_r4\CLAIMS_DISPATCH_CL665_PRESEND_REVIEW_AND_FABLE_CALL.txt | regex ^claims: 17 \(deferred to executor: 0\)$ | exactly 1
C12 | output | T5\cl665_mtr_reproducibility_packet_r4\records\rehearse_send_check_cl665_out.txt | regex reserve_usd=\(154456\+8192\)\*8e-06\+32000\*4e-05=2\.5812 cap_usd=4\.0 | exactly 1
```
