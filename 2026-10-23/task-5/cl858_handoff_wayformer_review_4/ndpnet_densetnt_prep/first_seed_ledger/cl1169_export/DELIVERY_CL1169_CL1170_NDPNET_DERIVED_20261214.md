# CL1169 / CL1170 交付｜NDPNet 三颗前三十帧派生件已到 241

Tier 1 - 若配对或传输错误，可能误用派生件。保留三颗源账、导出件及服务器分块，可以重核重传。[C02][C14][C23]

Action: none

交付时间 2026-12-14 17:15（台北）。交给科研（8）。依据 CL1169、补充 01、R9 r2、CL1118 实测表、核对纪律 v4 和审查工具 v6。[C51][C52][C53][C54][C55]

## 1. 结论和收件位置

**241 已于 2026-12-14 17:11:00 在 /home/thsxw/womd_recv_v1/ndpnet/ 写出 LANDED_CL1169.json。** 三份派生件及三份清单都在这个目录。标记生成前六份回执齐全，标记当时不存在。最终检查重新从 241 本地落点逐件计算摘要，均与 243 相符。PC 已取回[标记原件](LANDED_CL1169.json)并核对全长摘要。[C01][C03][C07][C08][C09][C10][C22]

|种子|243 导出和独立核对（秒）|241 整件首轮签收|派生件 SHA-256 前 16 位|清单 SHA-256 前 16 位|
|---|---:|---|---|---|
|06|3,507|15:55:40|89c3c2cfd1d72549|dba78e15b51446e5 [C02][C03][C30]|
|07|372|16:02:43|a48ee2c02e166a7d|fd53aab65d27508f [C02][C03][C31]|
|08|5,804|17:02:23|0e76de3ec6859080|a78ea3a474628536 [C02][C03][C32]|

每颗 3,299,254 行，每行 2,933 字节，无头无填充。每份 9,676,711,982 字节，三份合计 29,030,135,946 字节。另计清单后共 29,034,607,205 字节。[C02][C03][C05][C11]

- 243 留存目录 /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/cl1169_recv_export/。两端正式文件同名，例为 ndpnet_20261006.bin 和 ndpnet_20261006.manifest.json。完整 SHA-256 分列在 [EXPORT.tsv](EXPORT.tsv)、[ARRIVAL.tsv](ARRIVAL.tsv) 和 [VERIFIED.json](VERIFIED.json)。[C02][C03][C05][C14]
- PC 三份随附清单为 [06](ndpnet_20261006.manifest.json)、[07](ndpnet_20261007.manifest.json)、[08](ndpnet_20261008.manifest.json)。内含未经改写的原回执与读回行文本、源库身份、脚本和配置摘要、窗口表及动作生成器身份、逐窗起始序号、行数、物理键摘要、切片摘要、编码约定与全流摘要。[C30][C31][C32][C50]
- 每个分块的源端、电脑与收件关联见 [TRANSPORT.tsv](TRANSPORT.tsv)，含 SSH 编号、原块、压缩、传输正文三种摘要及盘余量。接收端正式文件未压缩。读取线可以据此做独立到站验收。本件没有进行读取线的分析、打分或标签访问。[C04][C10][C15][C53]

## 2. 导出方法与核对

第 0 步核对了派发、补充及其精确摘要对应的 PASS 回执。补充的无后缀回执是旧稿 REFUSE，现稿匹配第二份回执。R9 的 NDPNet 数值描述派生件，源 SQLite 体积在该页未测。三颗源库各 28,961,202,176 字节，与 CL1118 相符。未发现与执行依据相冲突的源库证据。[C02][C06][C15][C33][C51][C52][C53][C54]

243 使用独立 tmux、nice 19 和 CPU。源库以只读、immutable、query_only 模式打开，临时表使用内存。三颗分别在导出前后重算整库 SHA-256、字节数及回执摘要，核对无旁文件。06 首窗试导出 962 行、2,821,546 字节。试算及五个反例通过后才执行全量。服务器时钟从 11:47:18 到 14:28:41 共 9,683 秒，进程退出码 0。[C02][C06][C11][C18][C34]

按 windows.jsonl 原序和 shared_actions.py 原序写全局零起连续 u4 小端序号、原 u1 首选索引、每个模态的前 480 字节及六个原分数。独立核对另开源库连接，另行枚举 S0、D、R、O，重建有序物理键，按六路六十帧二维小端双精度解析后逐模态取前三十帧。逐行核模型、种子、权重、窗口、SDC、锚点、名单及进出对象、全六十帧有限性、分数范围、正总量及首个最大值。逐窗比对读回流摘要与顺序，并检查全流长度和摘要。PC 再核每颗 5,858 个窗口的起始序号和计数。[C06][C18][C30][C31][C32][C50]

T-1 至 T-5 的原始证据在 [final_log.txt](records/final_log.txt)。少一行、错取整个轨迹块前半、交换行、单精度往返、伪造源摘要均被拒绝。伪造摘要使用内存反例，未改动原库。[C06][C18]

## 3. 路线、用时和空间

采用补充 01 的**乙路，经电脑 D 盘中转**。首次免密 SFTP 失败且 241 挂载可读。三颗导出都过后，按补充对指定 NAS 钥匙试了一次，返回 255。未接触 NAS 密码，未改变挂载。另按用户追加授权做直连验证。243 能到达 241 的 SSH 服务。初次因没有已信任的主机密钥而停。通过原有可信连接取得 241 公钥，在 243 本次导出目录新建 known_hosts_241_cl1169 并比对指纹后，账号免密认证仍失败。未切换路线，未改全局配置。[C12][C15][C27][C28][C29][C35][C36][C52]

243 在 tmux 中压缩分块并核对各整件源摘要。电脑经原版 ssh_log.py 逐块收、核、转，241 在 tmux 中从已签收分块拼接，整件读回通过后才发布。电脑断线期间服务器可继续处理已有块，新块仍需电脑在线转发。首次传最小清单和一个 64 MiB 数据块，串行估计约 3 小时 6 分钟。正式传输最多两颗并行。按电脑记录，首次下载开始 14:37:23，最后一块上传确认 16:52:16，跨时 8,093 秒，不含随后的整件复核。两段实测分别为 **7,619,380 字节/秒** 和 **3,942,174 字节/秒**，按原始逻辑字节除以各段成功调用耗时之和取整，计入连接开销。并发时两段时间有重叠。每方向含编码的已签收正文共 28,928,953,502 字节。[C03][C04][C10][C11][C13][C19][C20][C21][C23][C26][C56]

|盘|开始可用字节|结束快照可用字节|依据|
|---|---:|---:|---|
|243 /mnt/disk1|2,964,924,186,624|2,905,040,531,456|预查至分块传完 [C33][C14]|
|241 /home|1,791,037,399,040|1,665,248,038,912|收件目录写前至标记读回 [C13][C09]|
|电脑 D 盘|152,469,262,336|152,047,906,816|首块前至清理后 [C26][C11]|

各次检查均满足相应门限。243 每颗读数见导出表，241 的文件收件读数见到站表，电脑分块取件前最低 108,474,564,608 字节。盘余量是现场快照，也受其他活动影响。[C02][C03][C04][C10][C11][C49]

## 4. 清理与工程记录

按用户后续要求，电脑大文件在对应 241 整件验收后及时清理。X-7 的核验前保留要求全程适用。清理对象包括本任务的二进制中转正文、SSH 包装器的相同输出硬链接及重复请求正文。未重复计入硬链接，已清除 57,787,046,999 字节的逻辑文件。保留三份清单、分块校验记录、命令及元数据。仅余 07 的 SSH #8254 输出正文 65,746,167 字节，位于 cl131_post_seed2_tools/phase_b/ssh_log/8254_10.4.42.243/stdout.txt。Windows 报共享占用，查询显示两个 PowerShell 进程持有文件。已重试，未强制解锁或停止进程。服务器源库、派生件、分块及工作文件均保留。[C10][C11][C15][C24][C25][C37][C38][C39][C40][C41][C42][C43][C44][C45]

- 传输反例初次在 PC 沙箱创建硬链接遇到 Windows 拒绝。使用同一脚本在新的本机模拟目录重做并通过。X-1 至 X-7 的结果含改一字节、门限差一字节、同名冲突、8 MiB 后自行退出并续传、缺最后一份不得签收及中转保留。读回摘要相同，未对正式文件做破坏性测试。[C16][C17][C19][C20][C21]
- 07 在首个分块未备妥时收到四次等待返回码 75。并发申请 SSH 编号遇到十次目录占用，均经原包装器重试。另有本机资源查询的沙箱和类型可用性问题，改用获准的只读查询。没有改动判据。[C11][C15][C46][C47][C48]
- [脚本摘要及速度](records/metrics.txt)、[验收与负例计划](PLAN_T.md)、[传输计划](PLAN_X.md)、[中转补充](PLAN_RELAY.md)、[最终核验计划](PLAN_FINISH.md) 与 records 中原始输出一并交付。导出由 launch.sh 装载 run.py、emit.py、independent.py 和绑定的 FACTS.tsv。传输由 pack.sh、parts.py、relay.py、stage241.sh、receive.py、assemble.py、copier.py、mark_ready.sh 完成。[C11][C18][C19][C20][C21][C22][C34]
- 前提按第 1 至 4 节分别绑定。Codex 会话扫描见 [session_raw.txt](records/session_raw.txt)，覆盖 CL1169 起至第 2317 行，记录 948 次有编号的 SSH 调用，标明原始输出行范围与已清理正文。风险词命中为本地清理脚本、修订记录及扫描器词表。扫描后只有本地汇总和交付检查。未使用子代理，无应交未到的正式文件。没有重启噪声作业或接手 CL1180。[C15][C11]

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\LANDED_CL1169.json | 72656ee18b4c838f659a2503f18e63404c3bb43438dbd284002e74d8d19f83a7
C02 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\EXPORT.tsv | 77eb6e538fb24f039b845b654de70d13232cc26d1c82db44db7ad808e7b0c41a
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\ARRIVAL.tsv | 04c7e7feff5c7ec684df786a1337a390a304ecfe867dc45c77433695a2ffc41b
C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\TRANSPORT.tsv | fb4420ac16203ad9ee1c2db2ceab0584d0f34b2f15a0e06db1ed95d24998a15a
C05 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\VERIFIED.json | baf775430d56601a7f7775eae45d6794b700f1a5acb6dc87d657312d2db733e5
C06 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\records\final_log.txt | 85f4854299a6a3afb60977288e0a70b83fb7dc37a17e3a19bd09bccfa7ff054c
C07 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\records\rx10.txt | 06487bd8e8d6e2e4375fe23ad4763bb3e804c2adbbec7015d692fcd61d1120f1
C08 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\records\mark_ready.txt | c665a9a2cc28b807b6ec9990d80b9c3d58507f79c7d3745a32e322ad5fa3c787
C09 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\records\landed.txt | 9de753721ccf8ed2df06bf339acd04ceca45a912f8942ab4942263d4ad5517ee
C10 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\records\summary.txt | 895d2966c92f560e2d32b4ab556b18c512802711dfbc84a3d5db7873a08052e8
C11 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\records\metrics.txt | d502f4d2a2091eb853994a30c52f269ece8474f873f7d34aa4fd7ccb234a7f9b
C12 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\records\route_once.txt | cfa3a1b5bfbb3ce01435b65ae7b71ad4158349eba24fa11432eea438f0fbb65e
C13 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\records\stage241.txt | 71b2595842bda41a4ac74b29435f68984c34c14cd584bf6f0ce562e6ea6ef756
C14 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\records\after243.txt | fa3100ae9b6b9261b15ee18a5b49accf496568a379fef79b26318e9d6aad5ffa
C15 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\records\session_raw.txt | 8bb130db251950f7bd255255abc7d268927f5de1c7502e7c541c61e2642d45f9
C16 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\records\test_x_b.txt | b0c74a5532177e4432539a13a32f0f3429b7103673b4bcc0bcef09ba4a72ca28
C17 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\records\test_x_a.txt | 0efedcafb749769e701a82da09f91441a645facc5eaaf698232a8cb4e67a397d
C18 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\PLAN_T.md | 92cccc4df7b9b6423c0e6909f48ac3ccc5875c82a8f66e5c7a565446b8cc0509
C19 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\PLAN_X.md | 6867380e2fa8a61e7bb562b76418bb1d7d5f5fa3f0e40f3e27c2a158711b039f
C20 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\PLAN_RELAY.md | 664a8dd9677e1805abbcb4999c90f40f0d8367b8989b4760f96d47f80b410100
C21 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\PC_RELAY_PLAN.md | 2928dbbd1855a5d9a2329ee9af85cf8bc6aca44257c424ae5de44b5777d7aa87
C22 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\PLAN_FINISH.md | 5596e2e540ec1d6e62953c75cfc6f9017cbd15983768c8a50d438f557b763669
C23 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\records\pack03.txt | 7b91a6652b509a006bdc2cf22b9c68eeff15751935ff301242035fc3fdc6bdfb
C24 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\records\holder.txt | f8d15a06d856efe04fab9989dd42a7280ab83f2e5ebe88f8e19a1f92526253dd
C25 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\records\clean_r3_last_07_a.txt | f41705a4dcd2140cd30f6d5936e8a66a14edaf37738fc4f42cb1edd66d3564d9
C26 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\records\pc_sample1.txt | 60ad90cfb594bbb5c1c64393bb09715f15df28c45592e22a706212184abfcc33
C27 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\records\trust241_once.txt | d42d7b2c42ab6b16abce41ce0dc0406b106c24219d21d30cb4aabf42cf9fb480
C28 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\records\direct_once.txt | 0be48c3d28d15349ea12ed98e1e9c03454587b5f5afa04a887364a74970cb0ba
C29 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\records\host_pub241.txt | 427417e53c230fcfba882ff709a7972d6aaa20ccd3cfe3bf518c98b791a93405
C30 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\ndpnet_20261006.manifest.json | dba78e15b51446e5da3f1a89c3dc1a013fd140533bc0717fe0ab466a1d1aff57
C31 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\ndpnet_20261007.manifest.json | fd53aab65d27508f152a7b52e1e860c2f3d257dee367757afb59d735e5bb95fa
C32 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\ndpnet_20261008.manifest.json | a78ea3a474628536d406ff2d975338e3c2dc073db5d4da7ac1dd3318f2d26fe0
C33 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\records\preflight.txt | 80db36637e954cc5748fbf4414c403abf1de26112f9c31bf1fc584a2dba607cf
C34 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\records\launch.txt | cdfe1ee1678503c7976138f59bb7f9050f994ea81df3035000786ea13fc4f06d
C35 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\records\step1_243.txt | 24ac6b9f789014ca99c95e2e16e95534b1108d69cc915e5db2d8298b04fcd555
C36 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\records\step1_241.txt | 02d0fc4104b4c081da372f59fb9f51fa5066a049e3603a7d106f9bf7d471ea29
C37 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\cleanup_plan.md | b64b776a571baaf03b0e1871d0fc65c6c63be8515e49926a08462ba1534e4ed4
C38 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\CLEAN_RETRY.md | 52c4d6743d708ebbd55a60122660ffbfba9bbef31ce04a690c2dd333e41d550e
C39 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\CLEAN_DEFER.md | 32c144dfbda3ab26cadd693c8dc8ea9fe4bc83017b24c2252d65f1f868be3250
C40 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\records\cleanup_06_a.json | b51e6ab428e09bbe1e238e7fff880549edcc5e90b6a3612d7a10e58a82ca809e
C41 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\records\cleanup_07_a.json | ebf40491d7b870b4a5ae23152bc5ccf117edde548c8db5785d9788c1a3b05920
C42 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\records\cleanup_08_a.json | bd022f5d0003dad4d1d0dfd69791e601f876fd5fdcfbdc9b1331e415d10ced31
C43 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\records\clean_06_a.txt | 03c2a3537bf6269d28618bdeaefa490de2377a10a4290086531a9fc2de8cd991
C44 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\records\clean_r3_08_a.txt | 70e7c6eb3e25e549366b1bb0f170baa4af2ba5ffe708d3c660405823627f39c5
C45 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\records\clean_r3_07_a.txt | 3c2b4f745bbe24dd5a0ea16052e527e3b55f9a1d12899f8c875a5eaf64be6656
C46 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\records\pc_06a.txt | 17b270ec8d0361d4a62b9ed92b20dc805c41d5dbb283af7b760a3fd07bddc5f5
C47 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\records\pc_07a.txt | 7c317ca7cba626a6fde0c448a46b5c9cb06e9f516783ec82becb227af9bfa739
C48 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\records\pc_08a.txt | 837ff1f2745bc8bc9d63e93f5be1a5d8e504447d2f7b4e5a345969ceb84035d2
C49 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\records\target_read.txt | 258463da071657cb6e7ee5a925a5c22827f06ce1dc0f790cedba2ed6366fb2ed
C50 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\records\metadata.txt | 42b781429dc71add22ca123cdbb685d000b896fec41a11a430459c43c57fef73
C51 | sha | T5\cl1169_dispatch_ndpnet_derived_export_243_and_transfer_241\DISPATCH_CL1169_NDPNET_DERIVED_EXPORT_243_AND_TRANSFER_241.md | e76ee0ef34319a2151859083b39ed13c2a7d52ba3522d8c399a4290d711949d2
C52 | sha | T5\cl1170_supp01_cl1169_export_now_transfer_route_pending_key\SUPP01_CL1169_EXPORT_NOW_TRANSFER_ROUTE_BY_KEY_OR_PC_RELAY.md | 39e986cd93de2ef6228771906f8f641980ae0c38a522dbe69a602b86d8919bfa
C53 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\R9_RECEIVING_FORMAT_r2.md | f8077739a13f0494b68f1b96357bae2964afe1ae8af4afa145df0633ec584213
C54 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\FACTS.tsv | 88cd925ccdd2c589bc7f17886fb1e9f2d3c141fcd29f6f3d66820cc6f5d7b579
C55 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C56 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
```
