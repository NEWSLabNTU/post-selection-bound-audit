# Wayformer nuPlan 同次投影分析的独立合成复核

Tier 3 - 同一窗口内的误差一致，仍可能掩盖跨窗口方向或供体分母错误。
Action: none

**2026 年 12 月 22 日台北 10:56。** 补记[签前复核](WF_AUDIT_1049_r3.md)中第 10 项的 S3 部分。原修订要求同次完成；S3 计算故障保留主分析，不据此补读。本件仅补充本地程序证据，未开留出、未批准试跑。〔[C01] [C02] 159–169、190 [C03] 17–27 [C23] 13–29 [C24] 331–349〕

| 核查 | 本机实际结果 | 能用于什么 |
|---|---|---|
| 随机数 | 从 CL474 的原配置对到 CL240 配置原件。06、07、08 对应 1、2、3。首个小样例中 17、18、19 是测试值。 | 应把映射写入正式组合。当前 Hook 只验证非负和互异。供体的种子编号、每窗零基顺序与 S3 重抽的站点编号 3 分别绑定。〔[C02] 164–165 [C03] 25 [C05] 114–132 [C06]–[C11] [C25]〕 |
| 同流合成 | 直接调用 CL240、CL474、CL488 的原统计模块，接入本地三颗各 101 个合成窗，每颗 10,952 个动作。主分析内容与原演练一致。 | 临时接线按现有元数据和账本配出 key、window_id、vehicle_day 与 L，三颗的 v0 逐项一致。没有把接线计作现场验收。〔[C04] [C08] [C10]–[C15] [C19] [C20]〕 |
| 供体和伴随表 | 按窗口 ID 排序后，以每颗各自的原生 Top-1 误差、同速度层、异车日、正误差、秩距离及低秩优先另算邻居。使用原随机数规则每窗有放回抽 20 次。303 个种子窗的 Top-1 和 min6 方向均与另算一致。 | 每颗 3 种口径乘 3 类动作，9 张表的 684 个标量都与原 Group 累加一致，浮点量按字节比。两路共用基础数值函数，不能排除其共同错误。〔[C02] 163–169 [C03] 19–21 [C04] [C05] [C08] [C10] 28–51、101–118 [C19] [C20]〕 |
| 空供体 | 另造 4 个窗，每窗 31 个删除。只让其中一个窗找不到供体，三颗均保留本窗主统计，四个窗都计入删除表。供体表的本窗与供体增益数从 4 和 80 变为 3 和 60。 | 原 CL474 遇空停的旧实现不适用于这里，按修订保留空池计数及本窗动作。〔[C02] 167–169 [C03] 19–21 [C05] 129–130 [C21] [C22]〕 |
| 坐标 | 逐件核 241 候选包。写入器对过去和未来都减中心位置并转负航向，标签字段来自中心系 xy；模型入口只传历史和道路，输出取原六模式轨迹，原概率只做一次 softmax。 | 合成反例中把一个窗口的方向转半圈，本窗位移与方向同转，投影不变，但跨窗供体投影变号。受托入口应固定各窗原生中心系，不能用同窗 ADE 相等证明供体正确。〔[C08] [C11] 45–89 [C16]–[C18] [C21] [C22]〕 |

**剩余范围。** 上述比较使用合成数组，未验证真实数据的窗口映射、目标字段、掩码与原生坐标实际接入，也未核实最终执行版是否采用相同映射。需与 P7、A13 所在的最终组合对照。此记录不变更修订，不扩大权限，不把 101 个合成窗当作真实效应。〔[C01] [C03] [C11]–[C15] [C19]–[C24]〕

```claims
C01 | sha | T5\cl_mainline_operations_20261222\WF_AUDIT_1049_r3.md | a064bbdefa35a339b32b70576132553a87bac42f69ab7631c4344ab9857f8ac8
C02 | sha | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b
C03 | sha | T5\cl488_projection_sign_core\IMPLEMENTATION_SPEC_v1.md | fa00ddd23e986c6e461349913ec178fdb1cf6310e7ef30309997e6386647aa3c
C04 | sha | T5\cl488_projection_sign_core\cl485_core.py | 67a947f1ea1b63dbfa9531065381027d3f587f0ff3749eae3334b277743cc685
C05 | sha | T5\cl474_projection_sign_deletion_minade6\code\cl474_run.py | ecffbba36cf000580bf5c6461407c726c95e28ca765dffe5fbbe441d6bd98d99
C06 | sha | T5\cl474_projection_sign_deletion_minade6\code\config.json | f585e67c7761aa97db8d217e343125d50e7076d3bf4781ad07eac43052cbab93
C07 | sha | T5\cl474_projection_sign_deletion_minade6\code\preflight.py | eff37244ab7f18df72572924169c19aa4277af0c4ff7855d9c0ff3f86f1537d7
C08 | sha | T5\cl474_projection_sign_deletion_minade6\code\cl474_core.py | 5998c8fea6c6321c06d7ebbfe775d28458dcb8f6d9c884dc8778f84e4e73a945
C09 | sha | T5\cl240_placebo_truth_and_round2\code\config_real.json | bdbf3f86ae9f74e472d03f67c4c3295a1a7cf517d2b1639f977fd58e192c73a5
C10 | sha | T5\cl240_placebo_truth_and_round2\code\cl240_core.py | 00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40
C11 | sha | T5\cl1328_wf_origin\nuplan_s3_pc22\same_pass.py | 15b3be6965d37044cacea57678629b0e29e21780dede164a5c1739034f91261e
C12 | sha | T5\cl1330_keyan10\wf\approval22\addenda\s3_isolation22.py | 6ab6288562b078ed1c7fecfa9259d3c095db7c0c1333878dbd7a6389ee8ace7f
C13 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\audit22\integration.py | 9cbc8c0b3317ff2ac05420e600ed7383618afd2a6b498b582482c7d176c05311
C14 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\audit22\join22.py | 3e40f3ea5bba16c36e2b84372a09f62f7bd69947ccd4d07fe67fed5028379c78
C15 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\audit22\fullpass.py | 35461ddadad1ff9584cd2fac3a78b431abc15e6341e8965402d8a0577ea80b9b
C16 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\first22_r2\COLD.tsv | f0b3c3104d35562a306a6e0efb1c874ee8cdafef2bfe2cf677f1c86d1f80b13d
C17 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\first22_r2\COLD.zip | 7bb54e976aeafb17fc8869d349c752fefcd537884431463710f959287e3b02bb
C18 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl131\cl131\scoring.py | 3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231
C19 | sha | T5\cl_mainline_operations_20261222\wf_s3_replay.py | 3ea191c9f57a6116e67497ffc07d5be94cee80b3c15eac85e44b027025eebd57
C20 | sha | T5\cl_mainline_operations_20261222\WF_S3_REPLAY.txt | 0baceeed14045d029f3d2a7f51af1fb8ac4f9fe00327db5888252d2d0db66322
C21 | sha | T5\cl_mainline_operations_20261222\wf_s3_geometry.py | b59eba096f9dc3c85c077c688c85179415ddb2c434d75ecbd17642f94bd88ca2
C22 | sha | T5\cl_mainline_operations_20261222\WF_S3_GEOMETRY.txt | 1f5810c8449445609b16a78bd7b42d1f0cf3864e51591e5e1144713166a7708e
C23 | sha | T5\wayformer_plan_amendment_01\AMENDMENT_01_WAYFORMER_NUPLAN_v1_0.md | 756e5335b1564ba310a140b7e929b4215e99ac495313c93bc7ecd18902d0a1df
C24 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\plan.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C25 | sha | T5\cl1328_wf_origin\nuplan_s3_pc22\synthetic.py | b6ddf86edcf792f1c2722de3abd424464743926a2ff3286a1c3e7dbe5bcf22ea
```
