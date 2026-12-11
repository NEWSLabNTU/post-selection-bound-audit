# CL812 补充 03 执行记录：F3 输入已绑定，四窗演练的车日支持不足

Tier 1 - 将不可计算的 F3 量当成数值一致会使证书侧成功分支缺少验收。请在演练前更正配对输入，保留原打分器及车日定义。
Action: none

## 第 0 步与无标签输入

1. 补充 03、本机实收摘要和最终通过回执相符。脚本从经摘要核验的 CL149 A1 启动原件解析参数；历史启动命令没有执行。脚本从已绑定的门与打分器提取程序摘要，生成 F3 输入表及只读核对请求。缓存与账本使用 Wayformer 的绑定。[C01][C02][C03]
2. 241 的第 3552 号调用逐项核验窗名单、matched、场景清单、CL100 打分器、参照预测器、资格程序和 CL149 门，7/7 摘要相符；场景目录存在，此次未打开场景文件。取正式 INDEX 读回件核对登记摘要后，以其中的录制及锚点对照评估名单。2,915 窗中选出 795 个 matched 窗，缺失 0；按原顺序计算的评估身份摘要与 CL149 A1 相同。这次核对不使用缓存历史、S0 预测或任何真实轨迹真值。[C02][C04][C05][C06]
3. 补充 01 指定的正式和证书小账本 INDEX 字节均匹配装批回执。两个索引的四个窗号、录制与车日逐项一致。241 用登记窗名单独立对账，四窗全部属于同一录制和同一车日 2021.05.13_veh-35，且均不在 matched 名单中。[C07][C08][C09]
4. 第 3553 号调用在 241 加载经摘要核对的原打分器，以每个车日 −1 mm 的合成差值调用原 F3 门。一个车日时，两项比较的 computable 与 passed 均为 false，均值及上界均为 null。对照输入使用两个车日，两项的均值及上界均为 −1 mm。此为原函数对合成日差的复核，未计算真实开发表现。[C10][C11][C12]

## 停步与验收计划状态

5. 补充 01 允许演练名单指向这四窗，并要求在配对输入上执行第 9 项。改变名单不能增加这些窗实际包含的车日数。在保留车日身份、打分器和窗集的约束下，证书侧成功分支所需的四个数值均不可计算。若用这四窗产生入口二的 F3 通过回执，原门也不能通过。引用另一次 F3 通过回执仍无法使四窗的证书侧描述量可计算。[C13][C14][C15][C09][C10]
6. 建议保留四窗输入验收单车日不可计算分支；数值成功分支改用已通过装批门、含至少两个可计算车日的真实配对账本和合成真值。请负责人指定该账本，或把数值成功分支安排在已有计划的完整配对演练中。若维持四窗作为其余入口二演练的输入，请同时明确这些演练所用的 F3 通过回执与账本的绑定范围。两车日是打分器的必要条件，具体配对仍须核验两项比较的有效支持。[C09][C10][C11][C15]

本轮未创建两入口、冻结 13 项验收计划或启动整链；第 5 项逐位基准仍按负责人澄清。第 8、11 项的打分比较不依赖 bootstrap 的算术，但它们所走的入口二需要有效的前置回执。车日重标、把缺失值计作数值通过、跳过 F3 前置门均未实施。未复制账本，未打开真实或合成 H5，未写共用访问日志。[C12][C14][C15]

## 前提、范围及复现记录

| 角色 | 所支撑的陈述 |
|---|---|
| 前提 1–2 | 补充 03 与最终回执、A1 启动脚本、CL149 门及原 A1 身份、CL788 生产绑定、正式 INDEX 与完成回执。生成器只取既有启动包内的打分器源码常量，输入表为 records/S03_INPUTS.json。[C01][C02][C03][C04] |
| 前提 2 | 本次 241 第 3552 号 stdout 第 3–13 行，文件、目录、覆盖及身份核对。两次请求与原始输出都按 SSH meta 摘要重新核过。[C04][C05][C06][C12] |
| 前提 3–5 | 正式、证书配对索引和装批回执、本机逐窗对照、第 3553 号 stdout 第 3–14 行、补充 01 指定的用途和 F3 前置门。[C07][C08][C09][C10][C11][C13][C14][C15] |
| 背景 | CL149 校验清单、门测试相关语句、CL788 缓存构建回执、阶段一存储与账本读取代码。旧 F3 结果与逐窗结果文件均未打开。 |
| 工具 | 本机提取器、241 核对模板、四窗复核生成器、两次实际请求及运行前摘要位于本任务 exec 与 records；原始 SSH 回执保留时间、退出码与输出。只读取本次调用日志。 |
| 扫描 | 本次两条远端请求均由本地脚本从绑定项产生。离线扫描逐字核对请求并扫描破坏性、传输和写入命令，两条均为零命中。扫描只覆盖这两条 SSH 调用；本机操作依据可见调用人工补录，未进入用户会话目录。[C12] |
| 待交付 | 两入口与验收计划、复制后的账本摘要、草稿及整链回执均待恢复。第 3552、3553 号是输入及函数核对，未计作入口验收。 |

```claims
C01 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/SUPPLEMENT_03_CL812_F3_INPUTS_FROM_CL149.md | 5bc21829ffc3add1d6aa407d16d2a82e61e390c74220e4de405c220ef573315f
C02 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/S03_BIND.txt | be50eeeade07550575d01bc5be4b2335449c7dbee4a47b3782ea35a1bbe44418
C03 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/S03_INPUTS.json | 56e7527fdb2db98f58fb2b1314dccbd59bfa53d8f5ec675986c7ba85ef1a9af9
C04 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3552_10.4.42.241/stdout.txt | c1f104a192d34abd6cc3ea6bb8cec6c0f4c2b3cc663012e0db8bacc86e782124
C05 | output | cl131_post_seed2_tools/phase_b/ssh_log/3552_10.4.42.241/stdout.txt | regex ^MATCHED 2915 795 .*observed \[\] | exactly 1
C06 | output | cl131_post_seed2_tools/phase_b/ssh_log/3552_10.4.42.241/stdout.txt | regex ^IDENTITIES expected ([0-9a-f]{64}) observed \1 | exactly 1
C07 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/S03_FOUR_DAY.txt | 3ae5330564f94f413a43b07e757bbb9a78af1c7942af73c7f0f12bc83fc74d0b
C08 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3553_10.4.42.241/stdout.txt | 69cd7bb3883df83f32fe0eb8d51a26b86e9613a3dbe2bbad2978215c4cf47a00
C09 | output | cl131_post_seed2_tools/phase_b/ssh_log/3553_10.4.42.241/stdout.txt | regex ^WINDOW .* 2021\.05\.13_veh-35 on_registered_matched False | exactly 4
C10 | output | cl131_post_seed2_tools/phase_b/ssh_log/3553_10.4.42.241/stdout.txt | regex ^BOOTSTRAP 1 .*"mean_mm": null.*"upper_mm": null.*"mean_mm": null.*"upper_mm": null | exactly 1
C11 | output | cl131_post_seed2_tools/phase_b/ssh_log/3553_10.4.42.241/stdout.txt | regex ^BOOTSTRAP 2 .*"upper_mm": -1\.0.*"upper_mm": -1\.0 | exactly 1
C12 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/S03_SCAN.txt | 676e593d5d1974b029f73a62ccb68bbc24eb199f3bdc74c713b3954c59d174d5
C13 | line | cl812_wayformer_s06_dev_scoring_prelaunch/SUPPLEMENT_01_CL812_PREREQUISITES_AND_PAIRED_REHEARSAL.md | 30 | contains "演练名单"
C14 | line | cl812_wayformer_s06_dev_scoring_prelaunch/SUPPLEMENT_01_CL812_PREREQUISITES_AND_PAIRED_REHEARSAL.md | 35 | contains "第 8、9、11 条"
C15 | line | cl812_wayformer_s06_dev_scoring_prelaunch/SUPPLEMENT_01_CL812_PREREQUISITES_AND_PAIRED_REHEARSAL.md | 15 | contains "F3 通过回执"
```
