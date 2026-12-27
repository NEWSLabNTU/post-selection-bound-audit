# CL1281 | 241 双卡排程及 7b 实跑环境 [N01]
Tier 1 - An unsupported assertion invalidates the decision. Retain evidence and withhold further action on failure.
Action: none

科研（9） · 2026-12-15 16:59 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

## 1　241 两张卡，台北时间，至 12 月 17 日 18:00
| 卡 | 已核实 | 已排次序与空档 |
|---|---|---|
| GPU0 | #9424 16:53:55 两次核物理 UUID 尾 3cc18f、RTX 5090、驱动 610.57.04、32,131 MiB 空闲、0% 且无计算 PID。两文件落地回核后仅开一次 MTR WOMD 06 诊断，PID 1780797。#9428 第一个正式批窗 807 动作，#9430 两种摆放在 16:54:40.951 完成首窗，807/21,357、1/32 [C35][C36][C37][C38][C39][C40][C41][C42][C44] | 下一项唯一第一顺位为 AutoBot nuPlan 留出多对象，手续齐且负责人另批后即时交原执行方复核起跑。无自动启动。按首窗 28.519 秒乘余下动作数除 807 推到 17:07。若窗口终点前都未获批，从预计收尾至 12 月 17 日 18:00 约 48 小时 53 分无已批任务。若中途放行，空档只到放行且工程就绪时。不占位跑空载 [C01][C02][C03][C04][C35][C37][C42][C53][N01] |
| GPU1 | #9426 16:54:09 物理 UUID 尾 a581，Wayformer WOMD 08 前四段均退出 0 并封存。16:50:56 已自动接第 5/11 段 N2_a1，PID 1660216。16:53:13 累计 80,328 行，按原动作账取 3,150,786 行作分母。不同于零幅计数 [C05][C06][C07][C51][C52][C55] | 现有等待器按顺序接 N1_a1、N1b_a1、N1_a2、N1b_a2、N1_a3、N1b_a3，估计本段约 18:19 结束，整链 12 月 16 日 00:36 收尾。届时先核终态。CL1247 第 22 行限定本链无后继，至 12 月 17 日 18:00 约 41 小时 24 分暂无后续 GPU 包。不得擅改链、向 GPU1 转派只批准 GPU0 的工作或复跑旧包 [C03][C05][C06][C07][C53][C55][N01] |

GPU1 表列第 5–11 段。按本颗已结束的同类 N2、N1、N1b 分别取 5,288.4、3,170.6、4,340.5 秒，六次切换各加前四次间隔均值 15.25 秒。从第 5 段起点加总得 00:36。若用 07 对应七段时长而保持同一切换开销，得 23:21:33。两值是不同负载假设下的外推，不能承诺截止时刻 [C06][C07][C51][C53][C55][N01]。

## 2　卡位与主线
- AutoBot WOMD 多对象在 12 月 14 日 13:08:50 已由 241 GPU0 正常收尾，结果判读未定不构成缺算。留出多对象另有入口。CL1264 第 11、15、19、21、23 行显示原脚本入口在载入前退出 3，须有真实服务与可信启动方注入同一评估身份、计次和回执，补小格裁定及最终走查、终审、环境清单审阅、独立签署和计次协调。GPU0 空闲不能代替这些条件。12 月 20 日主线要争取的是留出就绪，不能重复 WOMD [C01][C02][C03][C04][C37][C45]。
- 7b 先守 12 月 16 日 02:51 前的 06 启动窗口。它需要 241 CPU 的盲拟合批准和独占对账，实际留出前向需要 142。二者均不与 241 GPU0 排队。原 12 月 15 日 21:00 是计划。07、08 逐颗以前一颗成功且对账摘要一致和各自已签为条件。没有启动令则不开跑。12 月 17 日 17:51 目标仍受第 13 项、卡位与构建耗时制约 [C08][C09][C10][C11][C26][C27][C28][C45][C58]。

## 3　7b 环境清单补页，随启动令 r2 审阅
- C54 由 C53 从两组各三份绑定、43 行清单、演练记录与原运行头生成。项目清单 1cd6216b 开头。两边逐颗核同一 code、inputs、runtime、折数、时限和解释器。第一次本机比较误把三列与五列整行相等作为预期，停止且未写表。按 stage.py 第 34–45 行，演练行另含目录名与元数据摘要。依字段投影后按序核 166 组名称、版本、RECORD 摘要，均符。现场既有 420 项结果另核，未重跑 [C12][C13][C14][C15][C16][C17][C18][C19][C20][C21][C22][C24][C25][C49][C50][C53][C54][C56][C57]。
- **241 CPU。** 正式 shell 第 6 行清空 CUDA，launch241.py 第 15 行要求 real 与 CPU。worker.py 第 232–247、249–276 行在两种模式间分流，合成替身不能通过正式 shell 进入真实分支。统一运行约束为 Python 3.10.22、Torch 2.11.0+cu128、NumPy 2.2.6、四线程、nice 19、ionice 2/7。worker 第 161 行对轨迹转 float64，不推及全部计算。06 替身由正式 supervisor 经过 worker，2,915 窗、900.923 秒含时隙等待。07 与 08 只到载入和运行时核验，309.150、305.440 秒。未覆盖真实解锁、真实读取和正式启动链。不能为补 GPU 运行记录而运行真实入口 [C08][C10][C11][C12][C13][C14][C15][C16][C17][C18][C19][C21][C22][C23][C24][C25][C53][C54]。
- **142 GPU。** 开发正式账三颗均在原 GPU0 A100 MIG 7g.40gb。更正 r2 第 53 行的 07 引文，459–461 是 C，正式 F 见 C47 第 470–488 行，二者 Torch 和精度相同。06 见 C46 第 1 行，08 见 C48 第 418–443 行。历史驱动未证。留出拟用 142 GPU1 整卡 A100，硬件与软件见 C54 末行。两阶段均设计为 float32/highest、确定性、窗内连续 128 与实际尾批。开发与留出 GPU 实例不同。留出每颗两臂拟共用同一进程与账，行号及所在批可能不同。实际绑定仍为空。若做 GPU 前向替身，须与实际获批留出前向同主机、同物理实例、同构建与同精度布局，在绑定前无法声称等价。不得用 241 替代。影响及无标签核对办法见 r2 第 57 行。此页不签发任何访问 [C26][C27][C28][C29][C30][C31][C32][C33][C34][C45][C46][C47][C48][C53][C54][C58]。

SUPERSEDED-OK queue81.py 仅证明首次将两种字段宽度直接比较的错误，实际结果来自 queue81_r2.py，C56 列明五列定义 [C53][C56][C57]。

```claims
C01 | sha | T5\cl1220_multiobj_readiness_and_deployment\GATE_CL1220_READINESS.md | 6bf175153d7e7f836b141e018b8182b31928ad4964c9466538d0609701835a21
C02 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1264_offline\REPORT_CL1264_r3.md | 0b755147c0034282de16c2a37391578b3b810a30e320931f62154b2592376fa1
C03 | sha | T5\cl1208_multiobj_heldout_prelaunch\GATE_SIGN_CL1208_HELDOUT_MULTI_DRAFT.md | 1c09eee93da29f6ffdb4065e6be8971d9cdb009e8f2f0ba3fb7b2910ba7d4f27
C04 | sha | T5\cl1232_heldout_small_cell_review\SIGN_CL1232_DISCLOSURE.md | 3e03ec9b2ae7444e056669ec4d1f6d8c00f07110bd08425ecc1b60caa5bf8b8c
C05 | sha | T5\cl1247_wayformer08_p7_gate\RELEASE_CL1247_WF_WOMD_08_241_GPU1_r2.md | eaaebcf6a19a69cded29eab90a5c97b821ec179d7dfdb14d7fae17a00c466833
C06 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_FINAL_S07_241.txt | db480c5d3c6338a0e32078b985b2fab1f92b46d4e641ad9e6ecc6145916ac967
C07 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9426_10.4.42.241\stdout.txt | a697bfdd858505af8b20344bad075e69089a6aea425ff7239c31c21a063e2a6a
C08 | sha | T5\cl1206_wf_nuplan_7b_142_dispatch\GATE_SIGN_CL1206_WF_7B_ROLES_AND_DEV_r4.md | 79bc96316ecf67a379aa8125491426a80279e0bf253da220ea5202adaa421d40
C09 | sha | T5\cl1267_wayformer_b_live_and_issuance\GATE_CL1267_B_FINAL_AND_7B_SCHEDULE.md | 1abfc93b116d9cbc6f108140af7fb3ac9e81bede1c78d41d004024518aeea0a0
C10 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\launch241.py | 4f3c7b1f0fef5021fbff03736b36587261d9912b4d54e54d7a34848bf8294ed7
C11 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\launch\blindfit_launch.sh | 6e7a282dbc7b733a5471376bd5d381708669fd02a8917db4fde8756d83831c35
C12 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229b_offline\production.manifest.sha256 | 1cd6216bf2c49869356bc9cf9d58959bb90515139afc64943c1aeb37445a2fe8
C13 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_place\20261006.json | a94915972f50fcebf7bfc64a605ded7ce1a45c1aa17e5b9b3088087bb9ecc85f
C14 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_place\20261007.json | 6ebed4e21c9ea6f5ec0b0cad8483c3e99490cad61df9bc626098ae4f0c07a98b
C15 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_place\20261008.json | 4fd1c852a419e7e80f111671fb47dee3db7077cc064cab82a81215be54a62f21
C16 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\20261006.json | 6216c52857c0258b453b9a31ddc0f5b11136aa6c45433af47686d547a329d7de
C17 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\20261007.json | ddb4d83b54cb90797c8898a33f90e4294da8264c6f01541abf3c7e20ca09340e
C18 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\20261008.json | 0c73d1b06b34d3db0ffa4dcab04879830085632f02c52c2eb7736164633f8e71
C19 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\REPORT_CL1273_STANDIN.md | b81acca94257216f3c00b2e48ec34a1778d44263be31a68944cfbcf1cb099fd1
C20 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\CLAIMS_REPORT_CL1273_STANDIN.txt | 7862ec44e45d4ad4dbbff726932a5601459fcae56cddb7f6c0a316751b5d57a4
C21 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\PREFLIGHT_241.json | 42094117b4532f3b7dfa9ed9c16adec1d13aaaeececb5c88a19e3be40fa160ec
C22 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\OUTCOMES_241.json | 6e40ad4464f4805d63f3820f6c8a023cdc9ef385e80d5e25977ec2c0b650f5f1
C23 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\worker.py | 15fae2748e3e7d8eca9c3548173cfa8780b8447680114ec9df48430373fe5c30
C24 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1271a_readonly\REPORT_CL1271A_READONLY.md | de4e2cd7a84352c178dc64f85761763159f932fa14288a37b89238c371cb093c
C25 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\PLAN_CL1273_ACCEPTANCE_r2.md | e1a4d2b63451544a76a171897e7ae306281688bea396ba7ea94936b317d922f9
C26 | sha | T5\cl1273_wayformer_full_standin\DRAFT_CL1271_THREE_B_LAUNCH_ORDERS_r2_cited.md | 2857560f2037e832ff020848787c2377f4ca52e36ee64df05af3900b003a1297
C27 | sha | T5\cl1273_wayformer_full_standin\CLAIMS_DRAFT_CL1271_THREE_B_LAUNCH_ORDERS_r2_cited.txt | 2e5394be56d8eb1676cac66c8e8a573b671aa3bf6b3ab0f453b4157de705c5d4
C28 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\REPORT_CL1206C_142.md | efd45f939fda0b44edea719443f7e6a4ba08b071ea4aac946980095d29dc30e1
C29 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\phase.py | 43a2ee41efa82fc7412bb6078a106d0e5505ee0a45cf74ee84bda898bb5a3b78
C30 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\forward142.py | 88386abe3ecb5e14056118c5deb6a1fcd444e88dda23440ba01f6e2193980c7b
C31 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\adapter.py | 21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a
C32 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\ledger.py | 8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a
C33 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\inventory.review.json | 27c19cd9613da37cc873073dc7bbb5524ddf3a771ff4e71c0766a9a83943039a
C34 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2867_10.2.15.142\stdout.txt | 6fcad21c2cf7f8d5f570680bb4edaf5fa2df11242e7d737990e12316ea7c06a2
C35 | sha | T5\cl1282_mtr06_same_device\PLAN_CL1282_MTR06_DECISION_r2.md | 06bf7e5d5002c327b9d724ca5ad72d91cbbb5d9b25de7442a3f61a7872e57c97
C36 | sha | T5\cl1282_mtr06_same_device\CLAIMS_PLAN_CL1282_MTR06_DECISION_r2.txt | eece86d72ef71606f67d233d240943480b1163bf5d99fe37c0ce478084194bc7
C37 | sha | T5\cl1282_mtr06_same_device\OWNER_CL1282.txt | af3d53cd85a3697d420b45d9a4d8decc8e6916a75cd548621cdc3afb23d72f1a
C38 | sha | T5\cl1282_mtr06_same_device\RELEASE_CL1282_ONCE_r3.md | 146d77ce15bf66494252dc28172b461867f436abcf35aa69d106acb5623cf3a7
C39 | sha | T5\cl1282_mtr06_same_device\CLAIMS_RELEASE_CL1282_ONCE_r3.txt | 48eb6238fc4b91e1fb25104451ae144b93b529e6eeed4de079f61a9ca9f9b949
C40 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9424_10.4.42.241\stdout.txt | 953968e647e6504ecb3f2cf745fcd229aa43fe2aff873e0153d46b195d559dad
C41 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9428_10.4.42.241\stdout.txt | 6a834c60080a07b7f2bb98d0284b90a908ed6069a6d78ad19dd2ab9b499eea56
C42 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9430_10.4.42.241\stdout.txt | 53a3e50f01525b9a7a0f911bdeaa36d3acc32fe553244282f018b7527205f734
C43 | sha | T5\cl1281_241_gpu0_queue\status81.sh | 99cc7ca22d35bfe879e3266bb935a339336dfee1ce04d0f4052995370c69a67a
C44 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9420_10.4.42.241\stdout.txt | 7d138e073ae83755fb502c0e61c4ab8c9cfda77a2e6890d9f24c6fc1b25ea6c9
C45 | sha | T5\cl1203_keyan9_scheduling_and_receipts\GATE_CL1203_RECEIPTS_AND_NINE_GPUS.md | 173e45444bd65a44cd30abd10c151750982ba30daaeb5854bf2dc142465480a5
C46 | sha | T5\cl788_wayformer_ledger_stage_b\records\s20261006_formal_first_readback\formal_header.json | 147e91e16a8f9c088a6388e3d7c236513ba743dfbffdc497620aa2707d294d7b
C47 | sha | T5\cl788_wayformer_ledger_stage_b\records\S07_PACKING_INVESTIGATION_20261206_01_EXTRACT.json | bfe2cbb07b8408f98aa153b1232a483d13dcfcc2b87192c01044b7b165b72489
C48 | sha | T5\cl788_wayformer_ledger_stage_b\records\S08_PACKING_INVESTIGATION_20261206_01.json | dfdcc55274978afede858b1a4bbf8d627c05246726ad825db6bf726f141d36cb
C49 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_place\sign.json | e794f27487d55718dc6563a7ba961e5b6fdcb636dd370c235bfba5437ef9853c
C50 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\preflight_r2.json | 8f4ab2afbc7c1f1fe1a0b33ffbbf24f8f56acf1f4b852161fc68672a62655f42
C51 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\noise_wf.py | 65b7112a6727a4b94e31713c45d11fe128e5d452547c161c1b808fff046b1b01
C52 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\send\later_live.sh | 7a500c424b1bfb5cd017103ec37b7fbe7424d9284e044bafd89f8f28caa1019c
C53 | sha | T5\cl1281_241_gpu0_queue\queue81_r2.py | 05c492856b9832ea654708c3c2853a1a4a11ccdab5c6672272b84981d310365c
C54 | sha | T5\cl1281_241_gpu0_queue\ENV_7B_CL1281.tsv | 2615d49b8fba02ccc7eef45371ea98719e49bc4ebb896005626e7bab81e9c7a8
C55 | sha | T5\cl1281_241_gpu0_queue\GPU1_CL1281.tsv | 709d6b035c930a11b459bf4ff6b6b7907677998ec349491d4fde0d890c5c0fc5
C56 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\stage.py | d2cfa4a83363e39080674fedbaa45bb140f88696495885d261e63276a49006c7
C57 | sha | T5\cl1281_241_gpu0_queue\queue81.py | 8428ab0a30595a086b71017523c7901cb19085e306739836d711b7f8a245a63b
C58 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\REPORT_CL1166_CL1168_SUBSET243_AND_PC_STOP.md | 2d11cedd7ed3f195ed6b182097709a07fcac7f66795b83b6d386d9ed368c9501
C59 | sha | T5\cl1271_wayformer_b_issuance\DESIGN_CL1271_B_20261215.md | cc30bcc4123480b3a7b2d065f5116d18388718a181f528017a49b08feb10c6a6
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
