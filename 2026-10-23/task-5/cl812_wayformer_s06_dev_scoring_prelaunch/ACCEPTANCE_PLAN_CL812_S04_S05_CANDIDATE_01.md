# CL812 合成演练验收计划（补充 01 至 05，候选 01）

Tier 3 - 演练若漏掉打开前拒绝与打开后隔离的差别，真实访问可能无法恢复。本计划用于合成演练验收，真实访问另行放行。
Action: run [cl812_wayformer_s06_dev_scoring_prelaunch/exec/rehearse.py]

## 检查脚本与证据

各行使用同一组已绑定的检查器。V 为 exec/verify_pair.py [C01]；R 为 exec/rehearse.py [C02]；D 为 exec/check_delivery.py [C03]；P 为 exec/final_relay_check.py [C04]。路径均相对本计划目录。对应完整 SHA-256 见同页 claims。返回值、原始启动请求、子进程状态和输出均由演练保留。241 的候选包按成员摘要部署，部署回读匹配本机清单。[C05]

合成 H5 的坐标取无标签模型 S0 的第一名预测。故障输入只在一次性目录构造。正式账本指相应演练所用的 formal 角色，并按各次运行指定的 INDEX 绑定。故障运行的参考使用同一故障输入及原容差。第 5 项的控制仅移除原函数两处残差抛出，数值逻辑逐位比对。两入口共用真实命令行，启动器与判断器分开。[C06][C07][C08][C09]

## 验收逐项

| 项 | 检查器 | 正例与期望及来源 | 单字段反例与应判结果 |
|---|---|---|---|
| 1 | V | 合成访问成功，实际 H5 为独立目录内专用文件。派发 r2。[C06] | 将 H5 路径换成真实开发 H5，打开前拒绝，日志不追加。[C06] |
| 2 | R、D | 完整 matched 的 A1 摘要等于同一合成数据上入口一 F3 回执的摘要。派发及补充 03。[C06][C10] | 一个窗的锚点加一微秒，重算摘要须不同；入口收到错误摘要须拒绝。[C06] |
| 3 | V、P | 四窗齐件通过。B10、RANK 的 gate、status、scope、种子、检查点及窗集按补充 05；全与半成品分别核对。[C11][C12] | 单改一份回执路径或 SHA、一个语义字段；完整复制后以实际 818 窗目录替换证书路径。任何该类请求在打开前拒绝且不记访问。[C11][C12] |
| 4 | V、D | 有效访问记录整文件摘要且可用。派发 r2。[C06] | 仅改请求中的 H5 登记摘要，打开后记录不可采用，正式打分尚未开始。[C06] |
| 5 | V | 未超限窗与阶段一输出逐字节相符；两种超限窗的逐行动作、损失、收益与去掉两处抛出的同输入参照逐位相等，整窗各行均带标记。派发及补充 01。[C06][C12] | T6 故障放大同槽删除预测；分解故障构造发生模式切换的替换预测。任删一条分数行或超限标记时行数、逐位或标记断言不成立。[C01][C12] |
| 6 | V | 正常四窗打分。派发 r2。[C06] | 改一窗一个坐标为 NaN 或把该窗字段缩成 29 帧，该窗写原因，其余逐字节相同；异常窗混入弃权行时窗口比对失败。[C01][C06] |
| 7 | V、D | 一次打开中正式侧读过的窗数与唯一身份数等于实际范围，证书侧复用。派发 r2。[C06] | 将请求窗号改成已取窗号，受检读取层拒绝，底层读取计数不增加。[C03][C06] |
| 8 | V | 四窗无故障先写正式结果及摘要，再写半径和证书。补充 01。另测主路径写入失败，备份仍与基线相同。[C06][C12] | 仅改变故障选择，触发证书读取或证书侧 F3 失败；正式文件有任何一字节变化即拒收。[C01][C12] |
| 9a | V | 四窗单车日，证书侧描述步骤在正式落盘后写出两项不可计算、均值和上界均为空，评估身份摘要与四窗入口一相等。补充 04。[C09] | 替换一项上界为数值或改变评估身份摘要，描述回执断言失败。[C01][C09] |
| 9b | R、D | 在完整正式账本的 795 个 matched 窗上，以同一合成 H5 作输入，入口一输出与入口二的原描述函数逐位相同，两项可计算。补充 04。[C09] | 变动一个参评窗一个计分帧的 x 坐标，数值比对须不同。[C02][C09] |
| 10 | V、D | 实际产出的嵌套字段无真值坐标键；评分、半径文件与原包有逐字节参照。派发 r2。[C06] | 向候选输出加一个真值坐标字段，字段检查失败。[C03][C06] |
| 11 | V | 原 run_dual_scoring 在同一合成真值及四窗配对上独立运行，两侧动作、窗、回执和半径文件逐字节相同。补充 01。[C01][C12] | 改一项输出损失或回执摘要，对应文件比较失败。[C01][C12] |
| 12 | D | 复制前测最近 60 批中位数，连续核源盘读取期间各完整滚动窗。所有观察峰值严格小于基线的 110%。派发 r2。[C06][C13] | 将留存读数的峰值单改为停止线，应判未满足。实际触线另按护栏停传。[C03][C13] |
| 13 | V | 构造 investigate、调查、负责人 include 与 settled 处置，入口照常打开，正式结果与基线相同。补充 01。[C12] | 去掉负责人的处置引用，预期打开前拒绝，日志追加条数为零。[C01][C12] |

第 3 项还验证四窗 F3 原不可计算回执拒绝；其余四窗演练从该真实格式构造同账本的通过回执。把回执改绑完整正式账本时也应拒绝。本轮不产生任何真实放行结论。[C09]

复制的在线限速器与护栏脚本在传输前已记摘要，正在采集读数。本计划冻结于入口验收首次运行前；复制已开始，第 12 项使用留存的全期读数进行独立验收。完整配对的最后一次整链演练仍待另行通知。[C12][C13][C14]

```claims
C01 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/exec/verify_pair.py | e0290bdc9430aed5874bcadcb0af5795a4107ef86eb37ad3a89df6fa796032a9
C02 | exec | cl812_wayformer_s06_dev_scoring_prelaunch/exec/rehearse.py | e5aa2b4e20a682ca89de9aaacb575baef13bb35c217aff9cb5e1cf09025e7359
C03 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/exec/check_delivery.py | 7b4aa8cc5d523fe569a076eb908b80eb10be750cab10f246c8f5b271543c5a5d
C04 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/exec/final_relay_check.py | ef88d57fcf425fbf6fcb7cbd11f7c25c9826e98ae73fae926ea2a9cdf6752286
C05 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/candidate_01_manifest.json | 44acb60655cc104ffe73fc8712ea430c506b0a808099cf93a0d22ce67a59920c
C06 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/DISPATCH_CL812_WAYFORMER_S06_SCORING_ENTRIES_BUILD_AND_REHEARSAL_r2.md | e8fc72e4b099ce9385c5bb786658693c26940f0e3a15af70e3d3f4a412cedc79
C07 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/exec/scoring_entries.py | 595839d1b46373b0f402af439befdbb0f1d8bb227ab4276b57304784fd8fbe5d
C08 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/exec/rehearsal_faults.py | 7d225c7de53cd84e98ffdea6f12fa7f9e81d81e7497baa82cb2ac596383faa28
C09 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/SUPPLEMENT_04_CL812_PROPERTY9_SPLIT_AND_F3_RECEIPT.md | 7a155aa56b8f64f6bbc9df51ce31c0048586505ed44ffe19b1edbd5065e05aa8
C10 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/SUPPLEMENT_03_CL812_F3_INPUTS_FROM_CL149.md | 5bc21829ffc3add1d6aa407d16d2a82e61e390c74220e4de405c220ef573315f
C11 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/SUPPLEMENT_05_CL812_RANK_AND_B10_RECEIPTS.md | 5a8fba5370be67fb73a1c861466d63c5f8f240bac394ce19a33398e62e454bf2
C12 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/SUPPLEMENT_01_CL812_PREREQUISITES_AND_PAIRED_REHEARSAL.md | c6791407b701b495c748de0ef6e3050e696982e99f05b62ebfeeeef56480540b
C13 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/exec/guarded_source.py | 5e4b3442b4d4d3e4e143dbbec119b17dd093d5181ce294d80fbbe540d3670d39
C14 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/exec/relay_ledgers.py | 9192c58d497bb82e51f95815d4ec3941ac3e0597703472850d2e76cd8c30c419
```
