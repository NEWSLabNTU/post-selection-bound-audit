# CL1250 | 142 同盘读写实测与 07、08 条件工期 [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-15 11:43 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

## 排程建议

建议让 07 单跑，08 留在第 1 轮检查点。GPU0 已归还，绑定核对通过。负责人只准这一次短时测量，08 没有启动许可。短窗有明显竞争风险，真实并跑到底省几天仍不能确定 [C01][C02][C07][C09][C17][C35][C47][N01]。

## 142 现场与恢复边界

- 已核。GPU0 的实际 CUDA_VISIBLE_DEVICES 和现机 UUID 都是 MIG-1f985427-c4d5-5325-8248-9d6294931ce8，7g.40gb。80b94b27… 属于 binding_config_sha256。执行方已撤回编号改变的说法。受限的实例列表命令返回 4，普通查询有原 infoROM 警告，设备名册和计算进程查询成功，未调整 MIG [C07][C13][C16][C19][C20][C21][C22][C23][C24][C25][C26][C35]。
- 已核。08 第 1 轮结束、步数 2758，原停机核验和甲步保留。恢复前仍需负责人决定排程、原依据和还卡记录、指定摘要的续训放行件与回执，再核实时设备、进程和主机依赖。此次不生成乙步，不改 07 的配置或看守 [C01][C02][C09][C11][C13][C14][C15][C16][C17][C18][N01]。
- 已核。07 和 08 的训练目录相同。事前约 30 秒中，07 进程树读盘 19.963 MiB/s，/tmp3 所在 sdc 共 19.964 MiB/s，忙碌约 99.2%。据读量及等待状态推断，07 是当时的主要读盘方。不能把磁盘忙碌率直接换算为带宽余量 [C03][C04][C05][C06][C07][C08][C09][C10][N01]。

## 唯一一次实测 [C35][C46][C47]

CL829 执行，#3034 预检，#3035 台北 11:35:24 至 11:38:10 退出 0。CPU 直接读合成文件，含创建加压 74.30 秒。128 MiB 文件原位保留。只用同一轮日志中的微批索引差，创建单列 [C02][C27][C28][C35][C36][C37][C38][C39][C40][C41][C42][C43][C46][C47]。

| 阶段 | 秒 | 完成微批 | 微批/秒 | 设备忙碌 | 证据 |
|---|---:|---:|---:|---:|---|
| 加压前 | 45.05 | 45 | 0.999 | 97.24% | [C30][C41][C47] |
| 创建 | 13.89 | 5 | 0.360 | 98.66% | [C30][C41][C47] |
| 额外随机读 | 60.13 | 18 | 0.299 | 99.62% | [C30][C41][C47] |
| 撤载后 | 45.04 | 40 | 0.888 | 99.11% | [C30][C41][C47] |

已核。额外读实际 5.94 MiB/s。前后合并 85 个微批除以 90.08 秒约 0.944 微批/秒，加载时下降 68.28%，同量工作耗时约 3.15 倍。单取后窗作基线仍下降 66.30%。同一盘即使都在忙，也可以有明显不同的训练速度 [C29][C30][C35][C41][C47]。

## 何时可能完训

以下全为条件推算，台北时间取到分钟供复算。假设 12 月 15 日 12:30 是 08 恢复后首批，07 从观测点继续。没有预约。07 末见批号 8285，距首轮末还差 2743 批，按本轮累计均速约 12:33 到轮末。两者其后各有 39 轮，轮间按 06 历史均值约 46 秒。未计未来停机、抢占、检查点重新装载或额外等待 [C10][C29][C30][C31][C32][C47][N01]。

取 06 后续轮每批 0.9995 秒和 07 当轮每批 1.1949 秒为两种单跑基线。假设两颗同速，重叠期间各有 q 比例的正常工作量承受实测强度，其余无额外开销，训练耗时乘 1 + 2.1521q。先完成后另一颗恢复单跑速度。q 按无竞争时耗时加权，未由本次实测识别。下表两组分别给出 07、08 的结束时间，跨年行标明年份 [C10][C29][C30][C31][C32][N01]。

| 情景 | 06 速度下的 07 | 06 速度下的 08 | 07 速度下的 07 | 07 速度下的 08 | 证据 |
|---|---|---|---|---|---|
| 先 07 后 08 | 12/20 12:27 | 12/25 12:20 | 12/21 11:47 | 12/27 11:02 | [C30][C32] |
| 并跑 q=0 | 12/20 12:27 | 12/20 12:23 | 12/21 11:47 | 12/21 11:44 | [C32] |
| 并跑 q=25% | 12/23 04:41 | 12/23 04:38 | 12/24 16:35 | 12/24 16:32 | [C32] |
| 并跑 q=50% | 12/25 20:56 | 12/25 20:52 | 12/27 21:23 | 12/27 21:20 | [C32] |
| 并跑 q=100% | 12/31 05:25 | 12/31 05:22 | 2027/01/03 07:00 | 2027/01/03 06:57 | [C32] |

判断。两边同等降速，忽略轮间间隔，单批耗时约翻倍时并跑的总工期收益消失，对应 q 约 46.5%。若 07 全程受测得的影响，则需 08 的耗时倍率小于约 1.465 才有合计吞吐优势。两颗在盘上的读量、寻道、缓存复用可能不同。历史记录没有两颗 MTR 同训的对照，08 首轮每批约 2.089 秒也不能直接当无竞争速度。表中最慢一行是压力情景，不是上限或最可能工期。此时只宜用 07 后续自然计时更新基线，不另加压 [C10][C29][C30][C31][C32][C35][N01]。

## 复核记录

首次本机复核把 Windows 落盘的请求文件直接同发送字节摘要比较而停止。核对包装器后，r2 分别验证原脚本与发送摘要、换行转换与请求文件、返回的标准输出和错误输出。#3030 至 #3035 全部通过，执行脚本中收到的探针摘要也匹配。复算表与原输出逐行一致。旧件保留，全程未重发。初版引用了已被 r2 取代的两份本机复核稿，现以现行文本和原请求证据为准 [C12][C29][C30][C31][C32][C33][C34][C38][C39][C42][C43][C44][C45][C46][C47][C48][C49]。

```claims
C01 | sha | T5\cl1250_mtr142_mig_io_readiness\OWNER_CL1250_CARD_RETURNED.txt | 20a7c5aef3e832f2d0e13e08f9f7528171f8af33eea2ea10d833413dd368bb7a
C02 | sha | T5\cl1250_mtr142_mig_io_readiness\OWNER_CL1250_IO_SCOPE.md | 9bd5f07aa383401b9ec974a0d4832d26b4c301331e5cc92526ffde964c795d66
C03 | sha | T5\cl1250_mtr142_mig_io_readiness\inventory142.sh | 6b209b00f8a542286fb25be01e05416ddad9da12ffb7639e7991d29a11f7d786
C04 | sha | T5\cl1250_mtr142_mig_io_readiness\meter142.py.sh | b3e73bca42bee3e958a1c2c209ae33f4c60c57c8b3121ec5a922886fd7a2476a
C05 | sha | T5\cl1250_mtr142_mig_io_readiness\state142.sh | 71770dc359f6877031756c0803b3261373b05ef320df77c6d605c59e5bd1cee5
C06 | sha | T5\cl1250_mtr142_mig_io_readiness\timing142.sh | 717ea71fa89bf1bf4c847c72188533114756912721f1148d3c901b4171236a09
C07 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3030_10.2.15.142\stdout.txt | a7ba53259ed771eeb9c0fc525ade97f2dcc4ed13fe5821ec5aab61c08e44eed7
C08 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3031_10.2.15.142\stdout.txt | 0f1685a746e1b90f3080f158cf98273f693d03f70f7f74413f9ad0f8e5a307bf
C09 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3032_10.2.15.142\stdout.txt | 5fc6e033770b826ab020a6b933ea52109b31d4466b930972368d972b57b11faa
C10 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3033_10.2.15.142\stdout.txt | eedea5f0c72e91503260d78a3ef5fbbfddf2f810ead6e8f1d4ea4164591ffdb9
C11 | sha | T5\cl1220_multiobj_readiness_and_deployment\DEPLOYMENT_RULE_CL1220.md | 0f2d1fdb01712ae412806b4e0efedcbd6278d978906e45a44a9f857f8fe0f426
C12 | sha | T5\cl471_wayformer_training\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\facts\FACTS_S08_R3.json | 7656e9e9a8f52df815a9d8ecccf0781eec7a70b0fc8e8e8d20e7a8fe2385e6e1
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\STEP_B_HOWTO_20261213.md | c9ef552089a3af21761836ebcaf1b0a15ff64d933f0782a8929a25b14826f0cc
C15 | sha | T5\cl1129_gate_mtr08_delivery04_and_wf_womd_pace\GATE_CL1129_MTR08_DELIVERY_04_AND_WF_WOMD_PACE.md | d517902963c47ef04169151e16e908fbbd09749eecf3b2466ce4298f358c5b96
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\DELIVERY_CL1207B_OFFLINE_R3.md | 5d50a55d7e5214ca1c934cde10af78927e2744a7f521dcb05b0c20e988c04785
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\DELIVERY_04_CL1111_STOP_AND_STAGE_A_MTR08_20261213.md | 902ce4a159bbc7e09d25519213eaa6f1f2d681a7ff3c46679dc9042431cea5e3
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_two_facts_after_stop.txt | 2031f80fa9ae37794182bfd5ea775c4e73e535be284ea18767acaca9243b3c07
C19 | sha | T5\cl1250_mtr142_mig_io_readiness\layout142_r2.sh | aaa965dbb8712f50d6655ea64176c830bbb9132cadf49dbd1e031b59d802ef7c
C20 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3028_10.2.15.142\stdout.txt | ccc280255e7969ff5f07d50e3463ebac477d449df28bfe52d410d1ae1da9ad3a
C21 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3029_10.2.15.142\stdout.txt | 53e426f9afd86d74ce5314494959d5637323b7c11a02ce31e4000755de744fab
C22 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\DELIVERY_03_CL1110_FIVE_POINTS_MTR08_20261213.md | 36d7cfab132f71da02fcbc92666aec27880d1e2527506772627aa64923946861
C23 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_gpu0_08_20261213_192553.txt | c7ffe5fb566f8743e02da1e4044f09e7987b16fb0f843f66a426b325fa902b9d
C24 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\RUN_mig_binding_142_01.txt | ddb8129e7e17fa18b8f2982628db46f8d2b7032e7724f920311491781c380246
C25 | sha | T5\cl829_mtr_formal_training_entry\exec\nuplan_mig08_acceptance_20261206\configs\r2\MTR_NUPLAN_S20261008_CANDIDATE.json | 775b300480e25fe77e0e990cf0f9ed8a8594534fb48ec2185d3da9af4c33c4dc
C26 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\launchers\launch_08_a0001.py | 89bbd8e6894c2a676ff1dd0bd7219069fadb3b17db564a29526875b36eb3dded
C27 | sha | T5\cl1250_mtr142_mig_io_readiness\DISPATCH_CL1250_142_IO_ONLY_r2.md | 5227b1832948f58e96d8d939af7cca1520dfa82c688adbb9839b686624ca8779
C28 | sha | T5\cl1250_mtr142_mig_io_readiness\CLAIMS_DISPATCH_CL1250_142_IO_ONLY_r2.txt | cdb621281726b41d9d8914df5e1ccdeaad885f3486c888d7316a26f532ca7b20
C29 | sha | T5\cl1250_mtr142_mig_io_readiness\forecast.py | 9a95d6f4b65ed18406d9457418ce42c9c6671479e467a7d97c3628f60240ae8d
C30 | sha | T5\cl1250_mtr142_mig_io_readiness\FORECAST.txt | d58a45b55bd858b6af0ba53ab6bc3f6e931918ac1bf7f77d127b948282ce1bb0
C31 | sha | T5\cl1250_mtr142_mig_io_readiness\overlap_sensitivity_r2.py | 72d037a45cb1bb6044f2e405cd952fb2615a3077129fc3dff515bd168f9387cd
C32 | sha | T5\cl1250_mtr142_mig_io_readiness\SENSITIVITY_r2.txt | c3198b3dafb70e2d9db24f06cbfbaebb89a25d086f7e9f15d0294efcb58b5232
C33 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3030_10.2.15.142\meta.json | 3cf76c22e01fd4fb89492263684f53f6e57ea99774092da60b7feb875712ba87
C34 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3031_10.2.15.142\meta.json | 1c83740bcc870f9acc7de2cda18ddc65cde82930aa17b892607ebce7e70d7e8d
C35 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1250_142_probe\DELIVERY_CL1250_IO_r2.md | c6437ccd6389d3abf4d9252165ce09feac5fa9ec93aa1897cdfb523e607ee9c7
C36 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1250_142_probe\CLAIMS_DELIVERY_CL1250_IO_r2.txt | b5246a711273c4a1a158d79c9ba1bbe981af3809e213d9f22cffbcf9ba8a8768
C37 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1250_142_probe\pre.sh | e184eab3f08b4bb50369c58b05168407507483f120d4565de61a5ec1a660ef50
C38 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1250_142_probe\probe_bound.py | 60675e16fe76395c25006277e46f4660b219dcbe92a0e79e0f130a4348c4bfd3
C39 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1250_142_probe\run.sh | 1913941e60c839553d96ee2ead159ae93416d99b3e014452783c358e13cd85d4
C40 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1250_142_probe\pre_run.txt | 8cc88e8258e3a923e0560dc4baea748f81d8e1ce5e29fd3c73afc78e6f0bae38
C41 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1250_142_probe\intervals_r2.csv | f03ce54fc32bb3c59918c534ad81dea240860058c4f041a504454abe4c2c7fa5
C42 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3034_10.2.15.142\meta.json | 66751f8e7757d517f8a2bd0f03ffa3e2278817fd8e5c8d0fc27509a15fe5f989
C43 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3034_10.2.15.142\stdout.txt | 6e589455f9ea5f15fb8387fdb88f93c2e5d5506b9cfae3437a60019c8c47182d
C44 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3034_10.2.15.142\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C45 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3034_10.2.15.142\request.txt | 1ba78839244d43d18dbf2225a9accc1418742cc61c2e4d4fdf2444d6d19d80d3
C46 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3035_10.2.15.142\meta.json | 93dcfab302e1850a5d3ca30de8c27b7c9febadefb4a9281a3b5bdda9db92d40f
C47 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3035_10.2.15.142\stdout.txt | f27b3e83e966dacc0b1ccc3dde6fcc1425037ee3278bf0006b49eb670fd198d1
C48 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3035_10.2.15.142\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C49 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3035_10.2.15.142\request.txt | 2d3dfea97ca765a8b474299f8c9c3bc0fcce953cf87df0493bb868d91a211827
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
