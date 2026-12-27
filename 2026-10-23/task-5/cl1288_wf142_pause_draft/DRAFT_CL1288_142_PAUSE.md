# CL1288 | 142 单次排程暂停及两项无标签工作申请 · 待另签 [N01]
Tier 3 - An unsupported assertion invalidates the decision. Retain evidence and withhold further action on failure.
Action: none

科研（9） · 2026-12-15 18:17 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

## 许可边界 [C01][C02][C03][C14][C15]
本页只供审查，不生效。原签单仅用于正式留出前向，不能授权演练。本次拟单独签一次登记外排程暂停，原因记为“一次事先安排的排程暂停”，在获悉任何 07 验证或测试结果前决定。只限原 07 初次尝试仍在的情形，父子为 a0001 与 a0002，只追加一个编号。若本次实际使用 a0002，后续正式前向不得复用原来尚未执行的 a0001 到 a0002 计划，届时按实际父链另审。此次不含部署、当前暂停、正式留出、真值、打分或 08 续跑 [C01][C02][C03][C04][C05][C14][C15]。

## 暂停与交接 [C02][C03][C14][C15][C16][C17]
1. 两项均已备妥、负责方另签本件且专用入口经审后，核双卡及存储。142 GPU1 为 C17 第 4–9 行的 A100 整卡，GPU0 为 C16 第 14 行的 7g.40gb 实例，核完整 UUID、布局、驱动、运行库及实际占用。17:38 快照仅证明当时 07 在 GPU1。不得清退他人。两卡窗口未落实不先停训练。已有磁盘争用，先把代码、只读开发输入索引、子集、合成构造和回执位置准备好 [C01][C16][C17][C18][C20][C21][C24]。
2. 初启配置为 C05。核实际运行身份与父链，先与看守互斥，原子提交一次轮末请求。当前轮自然结束且完整检查点及副本提交，核进度、路径、发布回执及原副本同 SHA，确认训练正常停止、原看守不会抢跑、设备已释放才交卡。禁止强杀、选旧轮、删除或重新初训。等到轮末所需时间另计。保护现场并报告任何异常 [C02][C03][C04][C05][C08][C09][C11][C14][C15]。

## A　新入口的隔离演练 [C19][C20][C21][C22][C23][C32]
GPU1 新私有草稿根，所有访问、控制、锁和回执均在草稿，拒绝正式路径。只使用 101 个事先确定的合成历史窗，四组正 L 各 25 窗加一个 L 为 0 且仅一个非目标对象的窗。每颗 10,952 动作，三颗逐一新进程。按 C20 第三节重绑定副本身份、隔离前序与合成输入，实际控制使用 C21 的 r1。核许可顺序、身份、名单、T5、见证及同步置换后写账并逐片回读，保留各终态。访问前拒绝、停止回执和硬中断未知分别登记，异常不重试不删。失败不计入正式尝试，不能证明真实留出数据通过。未获准的真实根不读不写 [C01][C19][C20][C21][C23][C32]。

## B　同机双卡差 [C18][C20][C24][C25][C26]
在同一空档，GPU0 MIG 与 GPU1 各用一个进程按 06、07、08 次序各算一遍。冻结已有 subset41.json，摘要见 C24，按 C25 第 6–26 行所定开发缓存前 31 窗，零基 0 到 30，每颗每卡 54,354 动作。原 243 结果不替代本次任何一侧。先核清单、窗口与每片字节、终态权重、处于同一构建的模型与依赖、最高精度 float32 及确定性设置，动作按同一物理键、同一输入张量字节、原序、逐窗 128 真尾批。两边记录每批实际行号、批长和输入摘要。除物理卡标识外绑定相同。整卡绑定的留出入口不拿去 MIG，B 走同一开发前向本体。少窗、错键、输入、顺序、批长、模型或软件不符即停，不能把混杂差写成卡差 [C01][C18][C20][C24][C25][C26]。

按种子给出逐位相同数、六路同号前 30 帧 xy 单坐标及平面欧氏最大差、六概率最大绝对差、各自首选编号变化动作与窗数，并给 60 帧补列。对每个动作 j，d 为两侧各自首选的前 30 帧欧氏距离均值乘 1000。A 为全体动作 d 的算术均值，W 为先每窗取最大 d 再对 31 窗等权平均，单位 mm。不以 A 代 W，不把卡差当作总体效应或为未测窗担保。任一数值不一致原样报告，保留未定，不自行放宽条件。仅取无标签输入与模型输出 [C01][C20][C24][C26]。

## 占卡估计 [C20][C23][C26][C27][C28][C29][C30][C31]
旧 30 分钟预算不含 r1 新增同步检查。每颗 100 个满槽原生及其每窗 31 个删除，共 3200 个输入。按四序都有信息，每输入一次原生基准及四对见证、同步前向，合计 28,800 次。06 实测见 C29 第 1 行，07 和 08 用 C27、C28 第 27–28 行两个文件的时间差作代理，非纯前向。三颗合计约 80 分钟，加原约 20 分钟，按 100 分钟估，申请 A 预留 120 分钟。MIG 历史速率外推整卡，未测 r1，存在偏差 [C19][C20][C23][C27][C28][C29][C30][C31]。

B 按三颗开发原墙钟和乘 54354 再除 2563170，约每卡 9 分 21 秒。每卡预留 15 分钟，同时跑 B；先 A 后 B。GPU1 共预留 135 分钟，GPU0 仅 B 预留 15 分钟，合计 150 卡分钟。建议另给交接、复核和恢复 15 分钟，合计训练暂停排程约 150 分钟，轮末等待不计入；交接时间是预算，实耗未测。超窗不自动扩批、重启或强杀 [C01][C20][C26][C30][C31][N01]。

## 归还及恢复的精确条件 [C02][C03][C04]
- 回收两项结束证据、核设备归还、解除两项互斥。拟授权在两项均正常结束、诊断差已留档且卡干净归还后，从唯一已提交父件恢复，无论差异方向如何均不据此挑训练点。异常、身份不明或缺失交接先停报。专用入口绑定 C05 原配置、暂停单实签摘要与真实事由，记录实际导入路径和 SHA 对上子配置。不得套用常规中断白名单。若尝试编号、父链或时序已变，本申请失效 [C02][C03][C04][C05][C06][C07][C11][C12][C13][C14][C15]。
- C03 第 20 行的 A 在首次前向前逐键、类型、形状和字节核模型、缓冲、AdamW 参数组及按名槽与计数、学习率和调度进度、轮步、32-true 无活动缩放器。独立从父件计算期望值，从恢复进程实际对象取实测值。加载器生成器在建迭代器前、Python、NumPy、Torch CPU 和每张可见 CUDA 随机状态在首次使用前各自精确核对 [C02][C03][C08][C09]。
- C03 第 22–24 行的 B 核不打乱、不丢尾、下一轮批 0、前五批 320 个计划身份与自然到达的首批 64 个实际编号及身份，编号顺序 0 至 63。余 256 项按原暴露记录事后核，不额外预取。任一核对不符或缺证，首步前停。前后各五微批损失按 C03 第 28–30 行只作事后报告。仅证明恢复状态与样本接续相符，后续 CUDA 轨迹未获逐位担保 [C02][C03][C08][C09][C10]。

拟签句　我同意仅为上述两个无标签项目安排这一次 07 排程暂停并按本页恢复，按登记外偏离保留完整记录。本页不授权正式留出前向和标签连接。签署人、时间、绑定摘要及另行工程放行均待定 [C01][C02][C03][C14][C15][N01]。

SUPERSEDED-OK mtr_runtime.py 两份分别为初启与普通续跑，保留区分，不充作本次专用版。exception.diff 只作接口依据 [C02][C04][C06][C07]。

```claims
C01 | sha | T5\cl1287_wf142_amend04_draft\REQUEST_CL1287.txt | c413d335aeda7a32c95e55d7c5dbca6e7ec15313927f34c7de51e489fcd25c7d
C02 | sha | T5\cl1223_mtr07_entry_and_delivery\REVIEW_CL1223_MTR07_ENTRY_r2.md | dc9c23c6a0b68feccdd56986e6e9b0c076e5afa9bad707f26b5b80c15ab4f88d
C03 | sha | T5\cl1212_mtr07_exact_restore\GATE_CL1212_AND_SIGN_CL1207_MTR07_r5.md | f70c9e8473f499f272a2601899f779d262b61efff5a940cad484e736a1f24160
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\exception.diff | eec839ae34421898d501fc469a6d12f67419c06f11c792d917ceb82e17d52654
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\nuplan_mig08_acceptance_20261206\configs\r2\MTR_NUPLAN_S20261007_CANDIDATE.json | 395e93580bd427bb20a132c5bc4be8760cd467e46133edc32c6cfb58e70767f4
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_bound_142\mtr_runtime.py | 30db530fbed457bad02b46ba4bc6a749f378eb643b6af15baefb9bf9f3308e3b
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume\mtr_runtime.py | 79049d728e6cbf13a0a49c5eb5dff508016b128c1a35cf2863b4416f2d09514a
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_bound_142\entry_checkpoint.py | 1ebb830f4264d4da9c97247c475bffdb4957f93559fc0135fe6cfbfdde9ca3b6
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_bound_142\train_entry.py | 1bfdeee05e7ff1ac2f9b9ab89977a7dd54bf848157305bf6c1c6102a5d7c41c0
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_bound_142\entry_samples.py | 3b6f8a8be796f92ccdb57363304297701caf8f6413ec1d8394a13daf80a788cd
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\tools\auto_resume_142.py | 594409ad4d83473246a385f4b4fbb52227a39127bab90a124f99cac2f954736a
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\tools\derive_resume.py | decde9e5984f99ff6728e0d42b31c409dce6f625f8129dce162c4b959b08ab3e
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume\entry_launcher.py | f397678f654e4e553a3c2ada444dc054820b6b7fc4d28078b3c45e51fb57f746
C14 | sha | T5\cl1217_mtr07_owner_screen\RECORD_CL1217_JOINT_SIGNATURE.md | 117599a909cbb7497ac464deeba0c7ebebfa7e328769a9207ec4d127a1ac5aa9
C15 | sha | T5\cl1207_mtr07_resume_equivalence_142\RULING_SIGN_CL1207_MTR07_ONE_SCHEDULED_PAUSE_r2.md | b849cb60996e49936c2c0d8e0219ded3e2e45f21c96c4329ccbe5d0b794801a6
C16 | sha | T5\cl1250_mtr142_mig_io_readiness\GATE_CL1250_MIG_IO_AND_FINISH_r3.md | a93254c699595b9950c90fd1593f45343aa3c6a032b891c878dd196cd1940ac4
C17 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3039_10.2.15.142\stdout.txt | 89ff96f593719e20e687583c6c4547df394ca3e3a45b850977e19f18eb9a5b92
C18 | sha | T5\cl1281_241_gpu0_queue\ENV_7B_CL1281.tsv | 2615d49b8fba02ccc7eef45371ea98719e49bc4ebb896005626e7bab81e9c7a8
C19 | sha | T5\cl805_wayformer_amendment_04\AMENDMENT_04_WAYFORMER_NUPLAN_v1_0_DRAFT_r5.md | b3c1b3b3abc43912f37a3bf4b87448433035652edc1f6d70a8f6e063f4e73ffa
C20 | sha | T5\cl1285_wf142_code_and_slot\REVIEW_CL1285_WF_7B_r3.md | 4f4311e32503c00fb88be4370660fb0b35be8452ca89bbedd234bd7398d87728
C21 | sha | T5\cl1287_wf142_amend04_draft\DRAFT_CL1287_AMEND04_r1_cited.md | ec5a84655b2d78144e3f6dac6005611d98d4a04c5ee55793a8fd159847e61d55
C22 | sha | T5\cl1287_wf142_amend04_draft\CLAIMS_DRAFT_CL1287_AMEND04_r1_cited.txt | e0ac3ada27b7455eac7da56b466a5e0de2074986813040912cc43b65be0b4faa
C23 | sha | T5\cl1287_wf142_amend04_draft\r1\code\control04.py | 942cc266831b0133114737f5cc8238e93b5a9c3ba64efe5c9b7640c115475afd
C24 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\subset41.json | d05d409a2a011e1f6e81ae22d40f0ffb8e6a72645afdc7553167fde5ec751026
C25 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\subset41.py | a1eea835bea8fa5f74fd486d68f64af9471c092fc474e14c61ef49a679ac8851
C26 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\REPORT_CL1166_CL1168_SUBSET243_AND_PC_STOP.md | 2d11cedd7ed3f195ed6b182097709a07fcac7f66795b83b6d386d9ed368c9501
C27 | sha | T5\cl807_wayformer_noise_production\records\CL807_S07_GPU_CHAIN_STATUS_15_RAW.txt | bbc6c6f7c8326a48dfc099116d2731e1bebf68e87370fe6157384288c45d8e43
C28 | sha | T5\cl807_wayformer_noise_production\records\CL807_S08_GPU_CHAIN_STATUS_11_RAW.txt | 0b69c37649975cdfcacf4e0a722a02cb871f10dc49ade05ac6633974b1542800
C29 | sha | T5\cl807_wayformer_noise_production\records\CL807_RANK_TIMING_01_20261203_RAW.txt | 20b5be99ca92c723124789a3d86f8fa37765f37b609c482a7877de9d1fabc28d
C30 | sha | T5\cl1288_wf142_pause_draft\estimate88.py | 77c432a1bc27a84079593aee36522fd0b46b897524790da40c82336e2b8f38ad
C31 | sha | T5\cl1288_wf142_pause_draft\ESTIMATE_CL1288.txt | 85bcd08a09f1c2b854761bde3a900f7edb996bb944b474256076ce87417ca688
C32 | sha | T5\cl1287_wf142_amend04_draft\FILES_CL1287_r1.tsv | fcfd98366b246e6a7e50672baa395e95116c8b85e19afe1fac017fefa86a6345
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
