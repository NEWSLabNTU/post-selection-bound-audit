# CL1151 交科研（8）｜243 环境身份停报

Tier 1
Action: read-only

**W-2 无法完成，按第 2 节停下。** 本次在 15 包范围内取得 2,992 个加载文件的 SHA-256，306 个有生产侧依据且相同，2,686 个缺生产侧逐文件依据。没有证据判为全同，也没有实证差异触发私有环境分支。X-1 继续阻断。原三个脚本的字节未动，无新版提请批准。[C01][C06][C07][C08][C26][C31][C33]

## 第 0 步

派发 SHA-256 与转发值及相邻回执相同，末行通过，七项文件绑定均吻合。原差异表的粒度确为整份安装记录，原 15 包未含独立 CUDA 运行库包。未见与裁定理由相矛盾的文件或观察。[C01][C02][C03][C04][C09][C33]

## 1．生产证据与 W-1

CL788 的生产探针只输出包名、版本和以文本读取后编码的 RECORD 整表摘要。生产绑定的 15 项均只有版本及整表摘要。另有每颗启动配置显式绑定的 19 个导入文件。PC 在授权三目录按脚本过滤环境、配置、软件存档等，查了 3,164 件，含对 10 份归档的筛查。无可用于 12 包逐行比较的生产原表。检索范围及摘要在底单，排除了 SSH 历史目录、保护区、模型和数据等，超过 64 MiB 跳过的三份历史缓存和一份索引列于原输出。结论仅限本次可核档案。[C10][C11][C12][C17][C27][C28][C39]

243 重新提取的 15 份 RECORD 整表摘要全部与上次的 243 列一致。与生产同摘要的是 einops、hydra-core、pytorch-lightning。另 12 包各保留一张六类待核表，见 records 下 W1_51_ 加包名的 TSV，共 21,190 行，逐表摘要和分类计数见扫描底单。所有行标 unknown，不能据此计为仅 243 有或已知差异。生产独有行亦无法枚举。**W-1 未完成。** [C04][C16][C26][C33][C36]

## 2．W-2 的可核部分

只在 243，禁卡，种子 20261006，首历史窗首动作，一次 CPU 前向。返回形状为 (1,6,60,5)、(1,6)、(1,)，CUDA 未初始化。无数值比对。取前向后当时的模块表 4,800 项，其中 4,666 项有路径，进程文件映射去重 333 条，两者合并共 4,694 个非空路径。保留了映射中非共享库的文件。范围外系统路径只列名，快照不追溯早先卸载的模块。[C14][C26][C29][C30][C31][C35][C36][C40][C41]

15 包内逐路径结果见 loaded51.tsv。19 个显式绑定和另外 287 个整份 RECORD 相同且有行摘要的文件核同。243 本地 2,827 个文件与本机行摘要相同，另有 MetaDrive 163 个和 ScenarioNet 2 个可编辑源码没有本机行摘要。后两类已按仓库路径纳入，均有实际文件摘要。[C10][C16][C26][C31][C33]

缺生产依据的文件数按包列为 torch 994、scipy 512、wandb 372、torchmetrics 283、metadrive-simulator 163、numpy 150、matplotlib 99、h5py 44、pillow 39、omegaconf 20、tqdm 8、scenarionet 2。例子是实际映射的 libtorch_cpu.so，243 实物与本机记录相同，生产对应行缺失。无法将差异归结为入口路径或字节码。[C30][C31][C33]

**恢复所需** 请提供能复核到 CL788 整表摘要的 12 份生产 RECORD 原文，并补充其中未覆盖的已加载文件在生产时的逐文件摘要，尤其是两处可编辑源码。相对路径清单可从 loaded51.tsv 的 unknown 行按安装根和仓库根截取。若只能重新采集，请先裁定来源和访问范围，当前没有连接生产机。[C01][C04][C31][C33][N01]

## 3．W-3、显存和中转边界

243 的 torch CUDA 构建版本为 12.8。19 项相关包及工具的版本和安装记录摘要列于 cuda51.tsv，其中 cuDNN 9.19.0.56、cuBLAS 12.8.4.1、CUDA runtime 12.8.90。CL788 生产绑定未记录这 19 项，生产列记 unknown。其他候选文本的命中为 MPS 进程名，不提供生产运行库版本或摘要。[C10][C24][C26][C27][C32][C36]

243 唯一一张 RTX 5090 总显存 **32,607 MiB**，比门槛 28,668 MiB 高 3,939 MiB。总量可达，无需因卡容量重定。采样时空闲 9,202 MiB，低于门槛。本次没有占卡、排队或起跑。[C03][C14][C33][C34][C35][C36]

第 3 节中转分支及新增 60 GB 上限保留为待实现要求。停在 W-2，未做子集、全量或数值补取，未设置抽样，旧程序未落实新规则，不能挂上。未建私有环境、未改共用环境、未读标签或留出、未删除文件。[C01][C06][C07][C08][C33][C35][N01]

## 验收计划与工程记录

计划、采集和初版核验先记摘要后运行，复核未变。共享库一位差异、加载文件一位差异均检出，缺项为未知。这些替身检查只验证工具。[C13][C14][C15][C20][C21][C26][C33]

PC 解析初版假定路径唯一。原值诊断显示 numpy 第 455、456 行同名 pyc，一行无摘要，一行带摘要。按纪律 E 先记录原因，再以路径和同名行序号保留每行，另存修订版，只在同一份已存回执复跑一次，未改预期值。原输出、诊断、改动差异和复跑输出均保留。另一次查找把远端 identity.tsv 当成本机同名路径，未找到，PC 名称见原交付 C09，远端读取仍核原摘要。SSH 标准错误两条为 Matplotlib 字体信息，退出码为零。[C03][C09][C15][C16][C18][C22][C23][C24][C25][C26][C33][C34][C37][C38]

## 前提文件与破坏性命令扫描

Codex 自扫本会话第 2325 至 2544 行工具请求，逐条角色、命中及文件名原样见 scan51.txt。生产筛查补单 evidence51.tsv 的 P1 为第 1 节候选，archive 为容器，background 为背景。工具读取的生产代码未在 PC 运行。输入适配器、历史读取、前次装载脚本和身份表列作第 2 节依据。缺件与目录遍历筛选见第 1 节和 inventory51.py。扫描未展开变量及工具返回，手工补列如下。[C17][C19][C27][C28][C33][C38][C39][C40][C41][C42]

唯一 SSH 为包装器第 7581 号，支撑第 1 至 3 节。请求 1–130 行、标准输出 1–12 行、标准错误 1–2 行及元数据随附。PC 包装器记录 2026-12-14 01:00:03 至 01:00:47，远端自报 00:56:42 至 00:57:25，均为 UTC+8，保留两套时钟。仅在任务根新建 cpu_check51 用于私有缓存。绑定程序按自身设计加载依赖、字体和运行库。扫描命中含审计表达式、文件生成及请求工具名。截点后仅复看底单、取摘要、写本报告和运行本机提交及交接工具，无其他服务器操作。[C05][C14][C19][C26][C33][C34][C35][C36][C37]

```claims
C01 | sha | T5\cl1151_ruling_wf_nuplan_243_env_identity_and_relay\RULING_CL1151_WF_NUPLAN_243_ENV_IDENTITY_AND_RELAY.md | a1b9b440502c3bbb59274c2b93a099a6e1f6e55d18a95a9c75bd127766264981
C02 | sha | T5\cl1151_ruling_wf_nuplan_243_env_identity_and_relay\CLAIMS_RULING_CL1151_WF_NUPLAN_243_ENV_IDENTITY_AND_RELAY.txt | eb27fb4ac38054c020b340b908aae397f856ffccfb6b00215fe527f10fa8d2c3
C03 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\REPORT_CL1141_CL1143_243_PREP_BLOCKED_r2.md | be80a7c0a505fe9ae6da469ba8178e238f70baacbe01c82bf075a1e17da4dbbb
C04 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\RECORD41.tsv | c1e509c5f2728f8b2628f6576fd6033d97afb714476db52ec55028a715d74a51
C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C06 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\compare41.py | ef591273b1ee5fa2f33973e3d426501221c786bd002169ad90f725340c562e8f
C07 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\start41.py | aef55d5f99e5de20a3f169ed839a5028fd5158867a701d71a85fec8ddeb41b1c
C08 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\wait41.py | 68a27ab896ba947bb6ed32d627e59fa830e3dd9c84eb31d399477b8fa55f405a
C09 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C10 | sha | T5\cl788_wayformer_ledger_stage_b\PRODUCTION_BINDINGS_CL788.json | d23bf8779ba17abb78f5b03f2d280d9eeec6dbdd9c1568ad01e7324566fd09ac
C11 | sha | T5\cl788_wayformer_ledger_stage_b\make_bindings.py | ca16c43131def9d5369efcba802e0f469eaf43c291867ca2c64f4e969973418e
C12 | sha | T5\cl788_wayformer_ledger_stage_b\probe_142_launch_bindings_r2.sh | 99e1f946d9757537273282e2f9d33a96cbc830f94d698419008e467f2befcaa3
C13 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\PLAN_CL1151.md | 27c140b23fe66cf048bcd057a1d0abca0a05a845ee67141da8fd0f826273db9b
C14 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\probe51.sh | f204186227379b57acd3bc4f44a03c89cf26125663a5d6f3b8e5e16afe8da5aa
C15 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\check51.py | 801f37d0e18683d9a8c56daa6500d3b13cbc7ae1aa1e6e409b3bcd4f8371b386
C16 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\check51_r2.py | 5bc62da631f8a43f89da26bf304114e9c3e0104b5b4f825e8ca93b67bf5bf69a
C17 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\inventory51.py | b6ad20a45f50200fca0ea1e56cc021e122a2679caf7e78221ead1a7f6e8d6b8b
C18 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\diagnose51.py | e21e348ef9380961d304385d80728f6a99389e65c24e88a2f83dbd726e378018
C19 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\scan51.py | 3a334959fbaed9b32dc99e01e329cf7a0b950b77e6dee4ce3989001630c987f0
C20 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\before51.txt | 8dbd63fe1dff9de737b023286aa4c7a806592703145406ffe3c6a2259221bc89
C21 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\test51.txt | 41d2634b1d27139b41e28eaf7b8b1998ca00d8f1a1b80029fb424544ac29c233
C22 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\check51.txt | d10e3cd2edf9426a42bdb19503f981fb79d1c3463f290bbf8822c10e286e1c13
C23 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\reason51.txt | 17cd8b4405b3801059993263f590759656d1947e799f0c33d0e56d660caabb03
C24 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\diagnose51.txt | 5b4ba897e6955da8962a84e576e3fb3e260f053bf9650d9b90e13911f762cd27
C25 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\repair51.diff | 2b5819eb9763253e66c9ee7f77927b95f369f0d0c9682e7340eadc220e6a51bb
C26 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\check51_r2.txt | 4c8ad4d1d9d17c6f6dc2dcfd9603e3edabc3cbb5910c646e095922b9ed7494fe
C27 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\inventory51.txt | c79f2a8c6513b996d6c10c1b2a814c3aa02af321f2d12b7e535ef26d6372865f
C28 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\evidence51.tsv | 406d69ba21027e7092a375c0c2e7e3e753c1b8bad9f0d7be0c2c3d70c9c54dcd
C29 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\modules51.tsv | 6672b918e3b9392ae5bac4fb79b3b91fbf953b528d84aa1bd870ebe0a47fb7fe
C30 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\maps51.tsv | 667f571aefea9ac9c49612133160793af8e6449fcc864b566ba1e06993b61301
C31 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\loaded51.tsv | 47379b29071d709b82b7591b7c58b79dac1b62c2ed62d54978811017498e48bd
C32 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\cuda51.tsv | 33e5b317c12f2e22345ff9475ad78d8999359b2e3d1ac0b523bc36be9a8e4ca5
C33 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\scan51.txt | 23b7b2ae820b987ded8fbb5cbb4393f7584fb6df9c72c5783cbd342b80c2cb5d
C34 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7581_10.4.42.243\meta.json | 69826e7fdc1d0f0345afa279f196f018cd29ce68b094471784bfe9ab86090e16
C35 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7581_10.4.42.243\request.txt | ea096ea6d7490fdbd4693ce2eb1910e7bb99e8a8154f22bc2d7d1c4d9fc93548
C36 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7581_10.4.42.243\stdout.txt | a5f8a3f34334f0dca04a8f009181e681191cdd8cc523b84c82be5ef53487b7b6
C37 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7581_10.4.42.243\stderr.txt | 5711bda4e04f62a1a6340460f8a0e9a015a76a6e2bf0442bb080b47ec89fe680
C38 | sha | T5\wayformer_posttraining_ports\policy31\cl1116_xhost\STEP1_FORMAL_LEDGER_IDENTITY_A01.tsv | 84bf45e3fc3afb7d2ead2cf377bcaf07903c6c9f1dce167c89da093fc6492579
C39 | sha | T5\cl788_wayformer_ledger_stage_b\code\model.py | 1cb19a6ab1dd9751afba41fe1bb0b462a1ffe84c9dfca4458b0a1e2967dc2ab7
C40 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\history.py | 14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f
C41 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\adapter.py | 21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a
C42 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\cpu41.sh | 989af98e0d98d20ab6cd0f34e6ac4efcb491cb6f120ef67ad3d77ebea12e9bbc
N01 | nocode | 待裁定的证据来源、恢复建议、工作边界与未执行事项
```
