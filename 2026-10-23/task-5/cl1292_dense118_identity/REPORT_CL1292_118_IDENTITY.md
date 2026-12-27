# CL1292 | DenseTNT 118 · 三十六片来源及运行证据缺口 [N01]
Tier 1 - An unsupported assertion invalidates the decision. Retain evidence and withhold further action on failure.
Action: none

科研（9） · 2026-12-15 18:34 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

**36/36 片可从原成功尝试勾连到账头、命令模板、卡号、结果和检查退出。0/36 片有完整的工作进程加载库和精度自报。** 这说明身份链仍有缺口，不能推断某片实际换过库或跑错卡。维持 CL1205，主结果仍以 133 为源，噪声分子分母仍取 118。本件不申请切换，不写 BASELINE，不签发 [C01][C02][C03][C17][C30][C32][C33][C34]。

## 一　逐片查询与核对 [C04][C05][C06][C07][C08][C27][C28][C29][C30]
12 月 15 日台北时间 18:32:25–18:32:28，118 原工具一次只读返回码 0，原查询记录第 1–6、43–45 行。第 7–42 行各一片。先核原脚本身份和成功目录，账库按 mode=ro、immutable=1 打开，只读 metadata。读 job.log、done、生成及检查回执和原运行日志，未读预测行、训练内容、留出或真值，未重算整库摘要，无服务器写入、导出、调度或新前向 [C01][C22][C27][C28][C29][C30]。

| 种子 | 缺口表及链接表行 | 最早开始至最后一片成功，台北 | GPU0 / GPU1 | 窗 / 动作 | 依据 |
|---|---|---|---:|---:|---|
| 06 | 2–13 | 12/14 12:38:37 至 18:05:54 | 6 / 6 | 5,858 / 3,299,254 | [C09][C12][C30][C33][C34] |
| 07 | 14–25 | 12/14 16:53:13 至 22:22:41 | 6 / 6 | 5,858 / 3,299,254 | [C10][C13][C30][C33][C34] |
| 08 | 26–37 | 12/14 21:11:55 至 12/15 02:38:25 | 6 / 6 | 5,858 / 3,299,254 | [C11][C14][C16][C30][C33][C34] |

三颗均为会话 20261214T123809 的 a1。每颗 s00、01、04、05、08、09 分配 GPU0，s02、03、06、07、10、11 分配 GPU1。时段重叠。原命令每卡两个 worker。卡号来自原 job.log 的 SHARD_START 和原启动表，GPU0 为 GPU-24d17003-cd42-7adc-fa80-2da689e6f151，GPU1 为 GPU-911e7491-9515-5b40-860a-2a3e24c60be8。CUDA_VISIBLE_DEVICES 给定一张物理卡，应用视图均为 cuda:0。不能把后一列当作全跑在物理 0 号卡 [C04][C07][C15][C30][C33][C34]。

## 二　逐字段证明强度 [C04][C05][C06][C30][C32][C33][C34]
1. 头与结果。写出端第 417–429、523–525 行，检查端第 29–58 行。逐片核模型、种子、权重、主臂、零幅设置、脚本、动作表、动作代码与每次一项的批声明。生成回执和工作日志内的整库摘要与原验收及清单对上。行摘要取自原验收，与 CL1280 表比对。数据库字节数已核，旧摘要不能当成本次全库复哈。对账头另算排序后规范摘要，见 LINKS 的 header_normalized_sha256 [C04][C05][C06][C08][C09][C10][C11][C12][C13][C14][C17][C30][C32][C34]。
2. 命令与日志。main_job.sh 第 7–11、27、30–42、52–58、69–70 行给出路径、环境、原命令和成功选择。LINKS 的 reconstructed_only 按每片成功目录及命令模板展开，未把复原参数列冒充原进程 argv。GAPS 的 joblog_start_rc_check 三个行号分别是原启动、退出和检查，均能与目录和结果勾连。每片结果日志只有一行 N0_RESULT。原任务 PID 1408911 是调度进程，启动前记录的 1405899 也不能归给分片 [C04][C07][C15][C30][C32][C33][C34]。
3. 实际环境。主账模板指定 /home/thsxw/cl820/cl823/venv/bin/python。入口第 384–400 行可见设备参数、单线程和模型送卡。每片头的 xy 与 scores 为小端 float64 存储，单次一项。存储类型不能证明矩阵运算精度。原头、回执键和日志均缺独立工作 PID、对应加载的解释器与 Torch/NumPy/CUDA/cuDNN 版本、有效精度、TF32、确定性及进程内设备自报。没有同次加载库和设备快照足以填满这些列 [C04][C05][C15][C27][C30][C33][C34]。
4. 旁证。CL1077 的 FACTS 第 10–12 行记录同解释器路径、Python 3.10.12、Torch 2.11.0+cu128、NumPy 2.2.6、CUDA 12.8、cuDNN 91900、RTX 4090 和驱动 615.71.09。它覆盖零幅作业，不能追认为 36 个正式主账进程的逐片实测 [C02][C18][C21][C30]。
5. C-train。脚本第 7、20–25 行指定相同解释器路径和单卡，forward_train 第 68–74 行为单线程及送卡。原汇总第 27–37、50–54、99 行见 DenseTNT 在 GPU0 的成功记录。到站验收第 15–16 行是 18 份文件身份，不能补出当时的库版本。这里只查原有本机记录，版本同一性未证，未打开表内容 [C19][C23][C24][C25][C26][C31]。

## 三　留给审查的边界 [C01][C02][C03][C20]
要补齐上述字段，需要当时能按尝试、时间、PID 链接的独立过程记录。今天在同路径重新导入库不能恢复当时的加载事实。仍缺时，统一环境的前瞻性补救须把主账、参与配对的噪声和相关校正来源一并评估，不能单独更换分母。本轮仅交缺口，未触发重建或变更既定双卡任务 [C01][C02][C03][C18][C19][C20][C33][C34]。

```claims
C01 | sha | T5\cl1287_wf142_amend04_draft\REQUEST_CL1287.txt | c413d335aeda7a32c95e55d7c5dbca6e7ec15313927f34c7de51e489fcd25c7d
C02 | sha | T5\cl1280_environment_evidence\DRAFT_CL1280_DENSE_SINGLE_SOURCE.md | e8f25cca140755471e40cfad37deca394a517eb94b5e30b2fb9814d81654dba5
C03 | sha | T5\cl1205_dense_noise_118_conditional_ruling\RULING_CL1205_DENSE118_OWNER_CONDITIONS.md | 6b143d7d9eb0cbc82a2cfb2dca6ebde1e98fa0da1937a070ce7b7e603d72fe4d
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\code\main_job.sh | 0854e94803d1f47e2fb4ce50a56b2c6bc7337b6cd2f32242b970068274e9344a
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r4.py | b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\code\check_main.py | 3ac3820c3f8d94136c2b8984cb02696235d619e4a619b190c863e7784a4e2463
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\scripts\arm118_main_03.sh | 83cd370299138542890c71e04d4efdafe15709463d7eba2101102ec709167c42
C08 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\ref_s7\entry\shared_actions.py | 36419fc0410243d129e1d4e4256e21ac088d70d78f62f9b28cf83f298ec7ab1a
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\INVENTORY_06.csv | c9cad9aedd4f9ad8313085ace9a708230434ae3a9b4e855f43b4a3c202320d43
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\INVENTORY_07.csv | adc38b2e0d5ca4db70aacc0609f9487f2b160c8bd50938e28eb1af93fd92387e
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\INVENTORY_08.csv | cf7a9fec9ba2b1b39c801f7d35a04697043f8291ec7cc4ed5ec31d8fa7ec131b
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\inv06_20261214212612 | 058ec3d2cf69be84e5111c2b6f94f33724d39b4f6537a994c09731ae6f5e628c
C13 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\inv07_20261214222512 | 844f5a4b69c3df7481157889a8ea1b700047bf07b249194a032f8d25ba22015a
C14 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\inv08_20261215024120 | 2cb84590c8f8af44c966eaa1f7c89f79d813bffdc942943b39d09a25d04b7563
C15 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1175_armed_main_03 | 0bc3a09ccc7f8d7fa756e628c3cecfea07b1e3053ae18c8b14e848df8c3d7b02
C16 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\codex118_20261215024109 | 0c39f51bd149314962a2d4192df424db2c04c92a07844aa2f6a0da68da079b28
C17 | sha | T5\cl1280_environment_evidence\DENSE_CL1280_SHARDS.tsv | 4b9ff5eef15784f62e342de5e2afc97d74fe551b0b137e1644fb29c3602ca6cf
C18 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\FACTS_CL1077_01.txt | 49dd181c491c4b709a654acc26ff48d87d4c486ac94d6293b6e05d966e5f4db7
C19 | sha | T5\cl1194_gate_cl1192_ctrain_landed_on_241\GATE_CL1194_CTRAIN_LANDED_ON_241.md | 1450e79ce2fdc189d709e1dbbf244dcafc3b5511703cd6e3d2f440dc6c2a0f99
C20 | sha | T5\cl1220_multiobj_readiness_and_deployment\DEPLOYMENT_RULE_CL1220.md | 0f2d1fdb01712ae412806b4e0efedcbd6278d978906e45a44a9f857f8fe0f426
C21 | sha | T5\cl1278_cross_environment_review\ENV_CL1278_r2.tsv | 867c95cadd2bc6a0aa2bcd18828f80c8f69425bba8e5daa9161cfe2eb87b00d2
C22 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\tools\n0_118.py | f20d38c3846d5eb7c5b3a27b1f4f9f5c422d9228380288d723290e6a34a88d58
C23 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\DELIVERY_CL1148_CTRAIN_FINAL_20261214.md | aa03e25d9a3b8f090ea8ad05862e4cac6bf74053d33194aa7abdabc561f379cf
C24 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_collect_01 | fe3095a87c84708de70ff88c52092cf266e15825c79c22b3f25a3a39384174a2
C25 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code_07\full_job.sh | 6ca64401d9fb117364a20cff4a09dc8696800901f77fa4bc8f743aacf2ca45cc
C26 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\forward_train.py | 87a9f35515f90d329f48018acefa498823dbee174941bfb44decfb4079989810
C27 | sha | T5\cl1292_dense118_identity\identity118_92_r2.sh | e0d5f36f426f00f16f0d2b231e3b63c9312a043689ba1f2c14c5673a49479d89
C28 | sha | T5\cl1292_dense118_identity\PLAN_CL1292_118_HEADERS.md | bd7bd2bb66c58211bdb560bd5eed1e27f2752b9fd03c00fd201f8abf0465406d
C29 | sha | T5\cl1292_dense118_identity\CLAIMS_PLAN_CL1292_118_HEADERS.txt | 6ed564e24e3d4a4531af1d9afa11cbc8819bddff39bb0dbafd9e8df575d8fc2e
C30 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1292_118_identity01 | 69fec20536cd7396b13787b0c87da40c33979eca86241632d7476b72ec8400a5
C31 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\PLAN_DIGESTS_CL1148_04.txt | d493920a4194c6c72c6682698a7258e46cd7bdf212c5ccf96e880e62983aec8d
C32 | sha | T5\cl1292_dense118_identity\link92.py | 25c481dd598e41018256efbb146bae47b848126ef16225963a7af07f528551cc
C33 | sha | T5\cl1292_dense118_identity\GAPS_CL1292.tsv | e3c89018499c5469baf2f00049eac8ebdcb49ce4a9ada7d2e0cceb2e6902bd16
C34 | sha | T5\cl1292_dense118_identity\LINKS_CL1292.tsv | 7e2942cbde46c0112c5e05c2530dd90b32310e94b64d7fbd66273665b9ab0cdb
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
