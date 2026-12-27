# 签字单 CL1142（第 2 版）：AutoBot 多对象 WOMD，打开 WOMD 评估标签一次（三颗共用一次扫描）

Tier 3 - 判错的代价：为这项补充分析追加的那一次 WOMD 标签访问用掉而读不出结果，不能重读；恢复途径：签字只在下面三个条件都满足后才生效，条件满足之前不会起跑 [N01]。
Action: none

写于 2026-12-14 00:15，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
给负责人。本件自己不批准任何运行；你的签字我另写成一份签字记录，本件的字节不再改 [N01]。

**本件取代签字单 CL1135 [C01]。旧版不要签**：它第 26、47 行写显存被挤“不丢访问”，说重了 [C02]。Codex 的独立复审指出了这一点，我对代码核过属实，把关记录见 [C03][C04]。

## 1 请你签的内容

> 同意 AutoBot 多对象 WOMD 补充分析打开 WOMD 评估标签一次，三颗种子共用这一次扫描，标签只留在一个进程的内存里。代码为冻结包 v4，配置为正式配置，摘要见本单第 5 节。
> 起跑条件三条，缺一条不起跑：
> （一）派发 CL1135 及其补充 01 的无标签预检 b 通过；
> （二）统筹读过起跑脚本并按摘要批准；
> （三）起跑当时 241 GPU0 的空闲显存不少于起跑门，不要求卡上没有别人的进程。
> 访问记录文件一旦创建，这一次访问就算已用。之后的任何失败都不重启、不重读，只报告；记录残缺或几处互相矛盾时也按已用处理。
> 标签进程卡住不动时，不自动结束它，报我定。
> 同意程序把两项已登记的对比（S − N6 与 S − C_eval）用已存的逐窗数重新汇总一遍，写在新结果文件里作算术对照。登记结果文件不动，论文照用登记值；两者若不同，只当管线故障报告。
> 授权执行方在 WOMD 总访问日志里为这一次访问写开始行和结束行。

[C05][C06][C07]

与旧版相比，多了第四、五、六句，第一条起跑条件加了“及其补充 01” [N01]。

## 2 我的决定和做法

- **决定：** 建议你签这一版。签了也不会立刻起跑，条件（一）（二）由执行方和我去补 [N01]。
- **现在为什么还不能跑：** 正式运行会先加载打分模块，等访问记录写完才加载取标签的原生代码 [C08]。这个完整次序没有任何一次运行走过。我上一版说 12-06 的登记读取是反过来的次序，说宽了：那次有一部分打分模块已经先加载，没有出错 [C09]。所以预检 b 仍要做，但我对它失败的估计从 0.07 降到 0.04 [N01]。
- **同卡：** 照你 23:34 的决定，不等别人退出 [C07]。两次读数 GPU0 空闲约 28 GiB，本运行的子进程实测 4.4 GiB，起跑门 8,192 MiB [C10][C11]。
- **新写进签字内容的那一句（重新汇总）：** 程序在新结果文件里把两项登记对比重算了一遍 [C12]。上位派发写的是“已登记的结果不重算、不替换” [C13]。我的判断是这不算违反：它不产生新的登记结果，不改登记文件，论文不用它。它的用处是对照：同一个函数、同一个抽样矩阵算出的旧对比若与登记值一致，新对比的算法就可信。但这是对你那条约束的解释，所以写明请你签。程序自己不比这两个数，由我在读结果时比 [C12]。

## 3 开标签之后，哪些情况会丢结果

这一节是旧版写错的地方，照代码重写 [N01]。

- **显存被别人挤掉：** 前向子进程重试；卡上那条命令失败超过上限就换 CPU 那条 [C14]。全在 CPU 上执行方估计约 6 小时，正常在卡上 30 到 45 分钟 [C15]。
- **两条命令都耗尽：** 程序停下，访问已用，主结果没有 [C16]。演练的故障例就是这样 [C17][C18]。CPU 那条不靠显存；它也失败要另有原因，比如主存、盘或临时目录出问题。这种情况我估计概率低，但不是零，旧版写成了不会发生 [N01]。
- **读完标签之后的核对不过：** S(F0) 与 k = 1 臂要和登记值逐位相同，不同就停，没有结果 [C19]。合成标签的演练里它通过；真实标签下只有正式运行才知道 [C20]。
- **主结果写出之后才出的问题：** 描述臂开头有一项供体核对，不过就停 [C21]。那时主结果已在盘上，丢的是描述臂 [C22]。
- **卡住不动：** 父子进程之间的读帧等待只在读之前有超时 [C23]。没有证据说它卡过；万一卡住，照签字内容第五句报你定 [N01]。

## 4 风险，以及什么会让我改主意

- **原生预处理在这个进程里处理真实场景，没有演练过。** 补充 01 要求执行方用训练集的真实场景补，并证明原生分支真的走到 [C06]。做不成的话，我带着这一条的残余再来问你，不会默认放过 [N01]。
- **CPU 与 GPU 的前向数值略有差别：** 执行方的独立复算在 100 个窗口上测到最大 0.0102 mm [C20]。那次复算还包含重新挑选，不是纯粹的设备差 [C04]。如果中途换到 CPU，结果照出，并注明用了哪条命令 [C24]。
- **会让我改主意的：** 预检 b 不过；起跑脚本读下来有我不能接受的地方 [N01]。

## 5 绑定的文件

- 交付 [C20]；设计页 [C25]；冻结包 v4 [C26]；正式配置 [C27]；走查表 [C08]；证据清单 [C28]；派发 CL1135 [C05]；补充 01 [C06]；复审 [C04]；把关记录 [C03]。
- 走查表在执行方交回预检 b 之后出新版，批准起跑脚本之前完成 [N01]。
- 设计页给每种结果定了能写的句子，WOMD 上的事先概率是阴性 0.55、阳性 0.08、未定 0.37 [C29]。这三个数是科研（6）写设计页时定的 [C25]。

## 6 备选（我不选）

- 等 241 GPU0 完全空出来再跑。你已经定了不等 [C07]。显存被挤会落到 CPU 上慢慢算，单凭这一条不丢结果 [C14]。

```claims
C01 | sha | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\SIGN_SHEET_CL1135_MULTIOBJ_WOMD_LABEL_ACCESS.md | 4f0cbb2dbf1c3ad6da30481116f5619113c4bd1090e3b062d412bff81437bafd
C02 | line | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\SIGN_SHEET_CL1135_MULTIOBJ_WOMD_LABEL_ACCESS.md | 26 | contains "不丢访问"
C03 | sha | T5\cl1142_gate_codex_review_multiobj_womd_walk_and_supp_cl1135\GATE_CL1142_CODEX_REVIEW_MULTIOBJ_WOMD_WALK_r2.md | 5233110bdc8263c94a352f95f75ad1d624e7f14e01351faccabc873b1df5792e
C04 | sha | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\codex_review\REVIEW_CL1135_MULTIOBJ_WOMD_WALK.md | f7f7473512ac08e74a65d40aa2593bdec4110a7d8a01ff8fccc4c98302e9abd2
C05 | sha | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\DISPATCH_CL1135_MULTIOBJ_WOMD_PREFLIGHT_B_AND_LAUNCHER.md | a75232e077f145882df992e18ed9723b20666cf1511016b85d9197dd3ad23ff8
C06 | sha | T5\cl1142_gate_codex_review_multiobj_womd_walk_and_supp_cl1135\SUPP01_CL1135_PROPERTIES_REPLACED_AFTER_REVIEW.md | 4fb641473f769046138b72b8c292f45c6a4f11ff1ebeecaa2e81a2b23c781ac4
C07 | line | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\USER_INSTRUCTION_20261213_2334_FOUR_RULINGS.md | 5 | contains "不必等241 GPU0完全空闲，剩余显存够就行"
C08 | sha | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\WALK_CL1135_MULTIOBJ_WOMD_20261213.md | 18738d82c373521404a12f5fb8d68c69097437c178103b77658e735455433e33
C09 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\seed_main.py | 149 | contains "PF.check_features(cfg, seed, cache, metas"
C10 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1121_gpu_read\REPORT_CL1121_GPU_OCCUPANCY_241.md | 11 | contains "GPU0 空闲 28,410 与 28,138 MiB"
C11 | line | T5\cl1005_multi_object_autobot_dev\womd_port\DELIVERY_CL1020_29_WOMD_MULTI_OBJECT_20261212.md | 237 | contains "子进程实测 4.4 GiB，建议起跑门用 8,192 MiB"
C12 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 265 | contains "reproduced={'S_minus_N6': contrast("
C13 | line | T5\cl1020_mtr_resume_release\DISPATCH_CL1020_29_AUTOBOT_WOMD_MULTI_OBJECT.md | 25 | contains "已登记的结果不重算、不替换"
C14 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_pool.py | 100 | contains "self.at, self.restarts = self.at + 1, 0"
C15 | line | T5\cl1005_multi_object_autobot_dev\womd_port\DELIVERY_CL1020_29_WOMD_MULTI_OBJECT_20261212.md | 236 | contains "全部约 6 小时"
C16 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_pool.py | 99 | contains "raise PoolStop('every forward command failed"
C17 | line | T5\cl1005_multi_object_autobot_dev\womd_port\results\v4\rehearsal_v4\REHEARSAL_child_dead_fallback_k1_label_fails_log_release.json | 7 | contains "every forward command failed; 8 failures"
C18 | line | T5\cl1005_multi_object_autobot_dev\womd_port\results\v4\rehearsal_v4\REHEARSAL_child_dead_fallback_k1_label_fails_log_release.json | 399 | contains "main_forwards"
C19 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 204 | contains "S(F0) does not reproduce the registered values"
C20 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\DELIVERY_CL1020_29_WOMD_MULTI_OBJECT_20261212.md | c7c0f16068935f793c3b483120fd2e7bf03a7038e442dbb1b265e8d4d1909fbc
C21 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 286 | contains "raise W.CheckStop('donor placebo does not reproduce item 12a')"
C22 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 276 | contains "R.event('main_written'"
C23 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_pool.py | 49 | contains "select.select([self.p.stdout.fileno()]"
C24 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 326 | contains "child_failures=pool.failures, child_command_used=pool.at"
C25 | sha | T5\cl1005_multi_object_design\DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md | 20dcab0f4d7b7e359e93870bb424375fb32b636d9854b8eea0e134bba16f904e
C26 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\deploy_womd_v4.tar | c870ea671892d7ed1a2df2c4b809cb251d54ce3715c436e1d327d080ef3cec73
C27 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\results\v4\cfg_v4\config_real.json | 071916e9845e64e12cfd5260c0aa7dbb59327be76984c60e44f762fc74873d77
C28 | sha | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\EVIDENCE_CL1135_MULTIOBJ_WOMD_20261213.md | d26b78b38fa66d5f0df1e1490a4051d429020026c952d039fdb08a519f00e281
C29 | line | T5\cl1005_multi_object_design\DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md | 56 | contains "0.50 / 0.55 / 0.50"
N01 | nocode | 统筹的建议、判断、范围说明与未核事项
```