# 签字单 CL1135：AutoBot 多对象 WOMD，打开 WOMD 评估标签一次（三颗共用一次扫描）

Tier 3 - 判错的代价：为这项补充分析追加的那一次 WOMD 标签访问用掉而读不出结果，不能重读；恢复途径：签字只在下面三个条件都满足后才生效，条件满足之前不会起跑 [N01]。
Action: none

写于 2026-12-13 23:44，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
给负责人。本件自己不批准任何运行；你的签字我另写成一份签字记录，本件的字节不再改 [N01]。

## 1 请你签的内容

> 同意 AutoBot 多对象 WOMD 补充分析打开 WOMD 评估标签一次，三颗种子共用这一次扫描，标签只留在一个进程的内存里。代码为冻结包 v4，配置为正式配置，摘要见本单第 5 节。
> 起跑条件三条，缺一条不起跑：
> （一）派发 CL1135 的无标签预检 b 通过；
> （二）统筹读过起跑脚本并按摘要批准；
> （三）起跑当时 241 GPU0 的空闲显存不少于起跑门，不要求卡上没有别人的进程。
> 访问记录写下之后的任何失败都算这一次访问已用，不重启、不重读，只报告。
> 授权执行方在 WOMD 总访问日志里为这一次访问写开始行和结束行。

[C01][C02][C03]

## 2 我的决定和做法

- **决定：** 建议你签。签了也不会立刻起跑：条件（一）（二）今晚由执行方和我去补 [N01]。
- **现在为什么还不能跑：** 我按真实次序把正式运行走了一遍，发现一步没有演练过 [C04]。正式运行会先加载打分模块，等访问记录写完才加载取标签的原生代码；以前的预检和 12-06 的登记读取都是反过来的次序 [C04]。如果两边有模块重名，程序会在访问用掉之后失败 [C04]。补法不用标签，已经派给执行方 [C02]。
- **同卡：** 照你 23:34 的决定，不等别人退出 [C03]。两次读数 GPU0 空闲约 28 GiB，本运行的子进程实测 4.4 GiB，起跑门 8,192 MiB [C05][C06]。起跑脚本会记下当时卡上每个进程，运行中也定时记 [C07]。
- **开标签之后显存被别人挤爆：** 不丢访问。前向子进程重试，同一条命令失败超过上限就换 CPU 算完，不重开标签 [C08]。代价是时间：执行方估计全在 CPU 上约 6 小时，正常在卡上 30 到 45 分钟 [C09]。

## 3 依据

- 这一次访问是你 12-11 同意的：只访问一次，已登记结果不重算不替换 [C10]。
- 设计页给每种结果定了能写的句子，WOMD 上的事先概率是阴性 0.55、阳性 0.08、未定 0.37 [C11]。这三个概率是科研（6）写设计页时定的，不是我定的 [C12]。
- 无标签的部分已经做完：三颗全部窗口的前向与账本逐位相同；合成标签的完整演练、故障用例和独立复算都过 [C13]。这些我读了交付报告，没有逐份打开演练的结果文件重算 [N01]。

## 4 风险，以及什么会让我改主意

- **剩下的一处没有演练：** 原生预处理在这个进程里处理真实场景。预检用假的数据集顶替了它 [C04]。我已要求执行方用训练集的真实场景补演练；做不成的话，我会带着这一条的残余再来问你，不会默认放过 [C02]。
- **CPU 与 GPU 的前向数值略有差别：** 执行方的独立复算在 100 个窗口上测到最大 0.0102 mm [C13]。如果中途换到 CPU，结果照出，并在结果里注明用了哪条命令 [C14]。
- **第二项检查在读完标签之后才做：** S(F0) 与 k = 1 臂要和登记值逐位相同，不同就停，没有结果 [C15]。合成标签的演练里它通过，四种符号接反也都被挡下 [C13]。真实标签下它是否逐位相同，只有正式运行才知道 [N01]。
- **会让我改主意的：** 预检 b 不过；起跑脚本读下来有我不能接受的地方；复审指出我漏掉的一步 [N01]。

## 5 绑定的文件

- 交付 [C13]；设计页 [C12]；冻结包 v4 [C16]；正式配置 [C17]；走查表 [C04]；证据清单 [C07]；派发 CL1135 [C02]。

## 6 备选（我不选）

- 等 241 GPU0 完全空出来再跑。你已经定了不等 [C03]；程序对显存被挤的处理也不丢访问 [C08]。

```claims
C01 | line | T5\cl1005_multi_object_autobot_dev\womd_port\DELIVERY_CL1020_29_WOMD_MULTI_OBJECT_20261212.md | 195 | contains "第 5 步之后的任何停止都不重启、不重读，先报告"
C02 | sha | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\DISPATCH_CL1135_MULTIOBJ_WOMD_PREFLIGHT_B_AND_LAUNCHER.md | a75232e077f145882df992e18ed9723b20666cf1511016b85d9197dd3ad23ff8
C03 | line | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\USER_INSTRUCTION_20261213_2334_FOUR_RULINGS.md | 5 | contains "不必等241 GPU0完全空闲，剩余显存够就行"
C04 | sha | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\WALK_CL1135_MULTIOBJ_WOMD_20261213.md | 18738d82c373521404a12f5fb8d68c69097437c178103b77658e735455433e33
C05 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1121_gpu_read\REPORT_CL1121_GPU_OCCUPANCY_241.md | 11 | contains "GPU0 空闲 28,410 与 28,138 MiB"
C06 | line | T5\cl1005_multi_object_autobot_dev\womd_port\DELIVERY_CL1020_29_WOMD_MULTI_OBJECT_20261212.md | 237 | contains "子进程实测 4.4 GiB，建议起跑门用 8,192 MiB"
C07 | sha | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\EVIDENCE_CL1135_MULTIOBJ_WOMD_20261213.md | d26b78b38fa66d5f0df1e1490a4051d429020026c952d039fdb08a519f00e281
C08 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_pool.py | 100 | contains "self.at, self.restarts = self.at + 1, 0"
C09 | line | T5\cl1005_multi_object_autobot_dev\womd_port\DELIVERY_CL1020_29_WOMD_MULTI_OBJECT_20261212.md | 236 | contains "全部约 6 小时"
C10 | line | T5\cl1005_multi_object_design\DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md | 5 | contains "同意只访问一次，同意已登记结果不重算不替换"
C11 | line | T5\cl1005_multi_object_design\DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md | 56 | contains "0.50 / 0.55 / 0.50"
C12 | sha | T5\cl1005_multi_object_design\DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md | 20dcab0f4d7b7e359e93870bb424375fb32b636d9854b8eea0e134bba16f904e
C13 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\DELIVERY_CL1020_29_WOMD_MULTI_OBJECT_20261212.md | c7c0f16068935f793c3b483120fd2e7bf03a7038e442dbb1b265e8d4d1909fbc
C14 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 326 | contains "child_failures=pool.failures, child_command_used=pool.at"
C15 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 204 | contains "S(F0) does not reproduce the registered values"
C16 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\deploy_womd_v4.tar | c870ea671892d7ed1a2df2c4b809cb251d54ce3715c436e1d327d080ef3cec73
C17 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\results\v4\cfg_v4\config_real.json | 071916e9845e64e12cfd5260c0aa7dbb59327be76984c60e44f762fc74873d77
N01 | nocode | 统筹的建议、判断、范围说明与未核事项
```
