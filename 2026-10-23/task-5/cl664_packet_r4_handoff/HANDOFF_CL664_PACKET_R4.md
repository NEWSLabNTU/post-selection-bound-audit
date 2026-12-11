# CL664 交接：重写 MTR 确定性问询包（第 4 稿），交给一个新开的审查会话

级别 1 - 写错的代价是问询包再被发送前审查退回一轮，或带着有倾向、缺事实的包发出去，换回一份不可用的答复并花掉一次接口费用；恢复途径是发送前审查（不过不发）与答复回来后同封存判断的对照。
Action: none
写于 2026-11-27 20:59，主审查会话（问询包第 3 稿 [C04] 的撰写方，也是把关记录 [C01] 的作者）。收件：一个新开的审查会话（Claude 主会话的另一个实例）。为什么交出去：本会话上下文已用尽，第 3 稿的错正是没读全源文件就写转述，重写必须由读得动全文的会话来做。写入目标（由你写）：T5 下编号最大的 `clNNN` 加一起的新目录。下游：一个 Claude Code 会话做发送前审查，结论为通过后才由它调用接口发给 Fable；负责人把同一份包转给 Codex。可能的花费：你的会话额度；你不连服务器，你自己不发任何请求。

## 0 开始之前

1. 用 Skill 工具真的调用 `anthropic-skills:research-core`，再调用 `executor-dispatch-writing` 与 `research-gatekeeping-discipline`。
2. 读假设与推理台账 2026-11-27 的各条（云端文档编号 10Gp9ISPRjDkLHQgAeH4K-lFnHNSqGpf4rc4UEgaKFKU）。你是撰写方，可以全读；做发送前审查的会话不能读其中 20:06 与 20:24 两条，这一点写进你的审查派发。
3. 不要打开 `T5\cl655_mtr_determinism_sealed\` 与 `T5\cl661_mtr_determinism_sealed_packet_writer\`（两份封存判断，答复回来后才读）。不读受保护的标签与分数；不向在跑的训练发信号；在 T5 根目录不做递归检索，点名子目录。
4. 写作备忘录不动。第三模型线的另外两件（142 只读核对与对象数计数、NDPNet 朝向损失）已另行交接，不归你。

## 1 发生了什么

问询包第 3 稿 [C04] 交 Claude Code 做发送前审查，结论是要改，没有发送，没有接口调用。审查文件是 [C02]，交付报告是 [C03]。我逐项回源文件核对后写了把关记录 [C01]：审查方的 4 条重要倾向与 4 条重要缺漏事实都成立。第 3 稿、它之前的各稿、旧的发送脚本 [C11]、旧的审查派发 [C12] 一律作废，不要在它们上面改，也不要沿用它们的文件名。

错的根子（我的）：只摘了源文件的一行，没读那一行所在的段落与同一条裁定的其余各行，就写成了转述。你动笔前先把这一点当作要防的失败方式。

## 2 动笔前必须读全的文件

以下每一份读全文，不是读把关记录里点到的那几行；读完在你的阅读记录里逐份写明读了全文还是哪几段。

1. 把关记录 [C01] 全文。它的第 3 节是修改清单，共 8 条；第 2 节的表是每条的出处。
2. 审查文件 [C02] 与交付报告 [C03] 全文，以及同目录 `records\` 下的各份输出。把关记录是我对它们的转述，你以原件为准；两者不一致时照原件并在交付里指出。
3. 第 3 稿 [C04] 全文与生成它的摘录脚本 [C10]。
4. 负责人 10-30 的入口规则裁定记录 [C05] 全文。确定性验收的原话在它的第 1、2 两项，引用时从原件逐字取。
5. CL417 的裁定记录 [C06] 与它的补充 01 [C07] 全文。
6. Wayformer 复现计划 [C14]：含“数值门与名义带”一行的那张表全表，与“盲终拟合中断与重启”一段全段。
7. 第三模型线交接 [C08] 与它的补充 [C09] 全文。五个问题的原题、负责人关于 142 与共卡的原话都在这里，逐字取，不要转述。
8. MTR 的源码，在 `T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\` 下：`models\mtr\MTR.py` [C15] 全文，`configs\method\MTR.yaml`，`models\mtr\ops\` 下的注意力与近邻两个算子的 Python 封装与各自的 CUDA 源文件（含头文件）。
9. 核对纪律 v4 [C13]。

把关记录里有两处我自己没有落到出处，你要自己查，查不到就按“未知”写进包里，不要补一个说法：
- “CL417 的 100 次比对全部通过”这句的出处。我只知道它来自 CL417 线的把关记录，没有找到具体文件；在 `T5\cl612_cl417_measured_init_refit\` 及该线点名的目录里找，找不到就只写规则、不写结果。
- UniTraj 里另两个模型（AutoBot、Wayformer）的评估前向是否也调用损失计算。这条不进问询包，但你读到了就在交付里报一句。

## 3 你要交出的东西

都放在你的新目录里，文件名不与 `T5\cl660_mtr_determinism_consultation\` 下任何文件重名。

1. **你自己的封存判断。** 动笔写包之前，把你对五个问题各自的判断、理由与概率写成一个文件，放进单独的目录，把它的摘要交给负责人；路径不写进包、不写进审查派发。
2. **新的摘录脚本与它的输出。** 摘录一律由脚本从源文件按行号取出并打印，不手抄。把关记录第 3 节第 1、3、5、7 条要求的摘录都在这里补齐。
3. **问询包第 4 稿**，英文。照把关记录第 3 节的 8 条逐条改，交付里给一张对照表：每条清单项对应第 4 稿的哪一段、出处在哪。
4. **新的发送脚本**：钉住第 4 稿的摘要；输出上限 32000；预留费用按新的上限重算并写明算式；其余做法可参照旧脚本 [C11]，但你要自己读完它再决定沿用哪些。是否改成流式，留给执行方在发出请求前自行处理，脚本里不要替它定死。
5. **新的发送前审查派发**，给 Claude Code。做法参照旧派发 [C12]：审查方只看两件事（有无倾向或引导；所问的问题缺不缺事实），结论是通过才发，否则不发并报告；审查方不得读台账 20:06 与 20:24 两条与两份封存判断。派发里写清要防的失败方式，附核对纪律 v4 [C13] 的路径与摘要；纪律文本里扫描脚本的路径写的是一个不存在的相对名，派发里点名实际位置 `T5\cl637_reviewer_tools_v4\scan_session.py`。
6. 包、发送脚本、派发各自过 `T5\cl637_reviewer_tools_v4\commit_gate.py`（带摘要核对参数），回执放在文件旁边。

## 4 写包时守住的几条

- **每一句转述都回到源文件核一遍，连同它所在的段落。** 写完后逐句复读时查两样：有没有说过头；这句话在源文件里管的是不是同一件事。第 3 稿只查了前一样。
- **负责人的话逐字引用**，放在引号里并给出文件与行号的标记；你自己的概括与他的原话分开写，标明哪句是谁的。
- **五个问题不改题。** 审查方指出问题 2、3 带预设（事实成立）；这是负责人让旧主会话定下的原题，改不改由他定。你可以在交给负责人的回复里提出改题建议并写明理由，但第 4 稿按原题出。
- **问题之前不放任何结论。** 先前技术摸底的结论、我在另一份把关记录（cl654）里对 MTR 的决定、任何一方的倾向，都不进包。那份决定的前提我写窄了（见把关记录第 4 节），更不能进。
- **不知道的写“未知”。** 没有实测过的（例如两次启动实际差多少、142 上的环境）明写未测，不写推测。
- 包里要求答复不超过约 1500 词，逐题作答，并说明每个判断依据的是包里哪条摘录。
- 包要完整到答题方不需要猜：所问的每一题，它所依赖的裁定原文、阈值、代码事实都在包里。

## 5 交付与之后

1. 给负责人的回复：结论先行；包、发送脚本、审查派发的路径与摘要各放在一个 bash 代码块里，路径与摘要不分开；说明哪份发给哪个会话（审查派发发给一个没读过台账那两条的 Claude Code 会话；包在审查通过后由负责人转给 Codex）；列出读了全文的、读了一部分的、没读的文件。
2. 台账追加一条；时间读钟。
3. 审查若再退回：照同样的做法逐项回源核对，写把关记录，再出新文件名的一稿。
4. 答复回来后：与两份封存判断及你自己的那份逐题对照（我的原判断、答复、现在的判断、变或不变的理由），并把我在 cl654 把关记录第 7 节第 1 处的决定按裁定原文 [C05] 重新表述。这一步可以由你做，也可以由负责人另行指定。
5. 留给负责人、不归这次交接的未办事项：MTR 评估前向会读真值这一条要进第三模型设计页与 MTR 入口的约束；核对纪律 v4 里扫描脚本路径的更正。

```claims
C01 | sha | T5\cl663_cl660_presend_review_gate\GATE_CL660_PRESEND_REVIEW_r2.md | 6ca3f1d154eaabb86878fae1394bc666f3caa26d7e98de729aff8bb0561d1a2e
C02 | sha | T5\cl660_mtr_determinism_consultation\PRE_SEND_REVIEW_CL660.md | 4bcfa3df84d6ebf9e2935c5e3f60af023165065299100d31fc5ce4a3a3f117da
C03 | sha | T5\cl660_mtr_determinism_consultation\REPORT_CL660_PRESEND.md | 533a0bae7e9f24c877cb6d14ab772d98a4ab00b8b8a1c12bf0c6277c7a85ed86
C04 | sha | T5\cl660_mtr_determinism_consultation\PACKET_MTR_DETERMINISM_r3.md | d3ed241032056680f663ff7e145a2ca54f85c47295e41bbb9eb539c3b5c65e53
C05 | sha | T5\cl86_training_gate_prep\RULINGS_2026-10-30_1403_entrypoint_rules.md | d516e78159d0d75a4ed412b8e44a1f90f27c49e838e44c30ed5bf49a784e16ca
C06 | sha | T5\cl612_cl417_measured_init_refit\RULING_CL417_INIT_MEASURED_REFIT.md | c94b227dda02c61209aba12fe7b33a6bfa0a1e6ac95a8cd33c3d7b5cc45bfdc0
C07 | sha | T5\cl612_cl417_measured_init_refit\RULING_CL417_INIT_MEASURED_REFIT_ADDENDUM_01.md | 7caabbe24641469d95040415129c82c63165fef758a444625d9a67a4d794308f
C08 | sha | T5\cl656_third_model_line_handoff\HANDOFF_THIRD_MODEL_LINE_20261127.md | 351fe393a0b004dda031ea0599fcf617dfd1068c790a0b3bde5f7a6183b8f797
C09 | sha | T5\cl659_supplement_to_cl656\SUPPLEMENT_01_TO_CL656_HANDOFF.md | b4869794a7d147ee801e9ee84a2e3d1cfba900a9629fc082ce878376e500c223
C10 | sha | T5\cl660_mtr_determinism_consultation\build_excerpts_cl660.py | 30649475b22a79a2d357caefa91d24a406cae9adff82dbb88990fb6340d5b5da
C11 | sha | T5\cl660_mtr_determinism_consultation\send_packet_cl660.py | 24701523681cf53b44eb64deabe54252a7d57117afb9ea365b4d89ed7606909d
C12 | sha | T5\cl660_mtr_determinism_consultation\DISPATCH_CL660_PRESEND_REVIEW_AND_FABLE_CALL_r2.md | 1d63373cf3b101fae9685702af406d39d7d45d7b312dff398eba4db0baa5dee9
C13 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C14 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C15 | sha | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\MTR.py | 260a16e5fd8a9cb6c759d6b1232f7993ff77f966837cf58179bdb68c9ed98b2c
```
