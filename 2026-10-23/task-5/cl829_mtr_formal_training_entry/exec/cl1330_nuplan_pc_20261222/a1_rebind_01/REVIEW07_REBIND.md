# MTR nuPlan 07 参照更正、接收边界及分机入口复核 [C01][C04][C05][C06]
Tier 3 - 错引会误拒整颗种子或让来件失去身份依据。只交付本机备签件，未签发任务。[C04][C06][N01]
Action: none
Kind: supplement

**07 只用 C05 清单、C06 入参表及 C07、C08 两份新件。** C06 第 6–7 行给出落点。旧派生程序复制 06 权重说明后只换权重、摘要和运行号，漏换 A1 指向。撤回旧包整体使用和旧入参表，留存初稿、旧基线和失败记录。此前未交的第三稿仍列旧复制项，第四稿已删并恢复日志定义。原七个作业名称、文件摘要和四个比较定义均保留。无 08 评估派生件。[C01][C04][C05][C06][C07][C08][C09][C53][C56][C57][N01]

## 本机配置核对 [C01][C02][C03][C04]
- 检索解析错误和首次 Windows 绝对路径拒绝分别见 C52、C02。原路径检查见 C13 第 36 行。本次只在调用原 resolve 时令两个模块使用标准 POSIX 路径和分隔符，未改检查或配置内容。C04 第 1–10 行记录三份正式配置各 17 项、两份评估配置各 16 项源码匹配及五次实际解析。原 118 与 142 的运行模块分别见 C14、C55。正式后续两颗有首颗谱系绑定，评估壳按 server_test 处理正式专属字段，不能移作正式训练许可。[C01][C02][C03][C04][C11][C12][C13][C14][C52][C55]
- C11 第 203 行将种子写入模型。C10 第 89–93 行保留原路径处理以及五项数据字段例外。C04 第 14–16 行的同源字段投影中，原 06 只有五项差异，07 引旧件多出 /seed，07 新件只有原五项。旧指向因而拒用。C08 由原 C09 仅改顶层 seed，C07 仅改参照路径，保持第 40 轮权重与原运行号。两套 YAML、模型源码和意向点摘要按原绑定核对。原训练锚点文件内容未打开。[C01][C03][C04][C07][C08][C09][C10][C11][C14][C29][C55]
- 范围内未找到 07 现场导出的独立模型配置。本机使用 06 建模后原件保留共有字段，按同源程序核对训练及评估显式覆盖项。未执行 OmegaConf 完整合并、构模或权重加载。现场仍须由原程序做完整比较和严格加载，不得跳过。训练与评估配置中的身份用途不同，需按运行号、权重与种子识别，不能用评估壳名称当训练身份。[C01][C03][C04][C10][C11][C32][N01]

## 118 准入及来件 [C05][C06][C15][C16]
单次行政记录 C21 第 5–15、18–64 行证明当时 GPU1 可用 19058 MiB，权重副本及输入行政标识可见，七项指定路径未见使用。未打开内容，未查历史重命名目录。当时未部署 07 入口，目标环境直属元数据未证实 Torch、NumPy、CUDA 和 cuDNN 版本。C22 按本轮指定口径保留历史底数，预算只估调度需求。按快照第 3、5、6、7 项可分别容纳，第 1、2、4 项尚差 249、239、199 MiB。须按发出时实余核实，只有复令允许暂留未发项时才按原相对序先行，严禁自动重发。[C05][C06][C15][C21][C22][C56][N01]

- C15 第 153–168 行的实测 flags.matmul_precision 取自框架，C31 第 190 行设置最高精度。不能仅凭手写模型身份。C15 第 336 行先取窗清单，禁止把监督器当探针。七项各自独立运行，保留固定窗、批量、进程、置换及按原序写回。K6b、K5、K6a 分别等第 2 项及第 3、4、5 项，K7 依第 7 项，K8 合看第 1 和第 6 项。[C06][C15][C24][C31][C56][C57][C58]
- C20 第 15–44 行按名称收摘要，重名可覆盖。C16 另核唯一编号和独立认证的文件与行政字段摘要，逐一绑定七份结果、七份头部及四份比较。检查实测精度、检查点、运行号、种子、参照、程序、装批与比较来源。C17 为运行前记录，C18、C19 为一组完整替身和 22 个拒例。仅核身份，无数值表。暂未实测原端认证、权限、持久占号、真实投影和闭合；须由原端在原锁内提供，不能由来件自行担保。[C05][C10][C15][C16][C17][C18][C19][C20][C58][N01]

## 既有结果与主表边界 [C23][C24][C25][C26]
06 原开发生产两本各 2563170 动作，C27 第 18、27 行只取截断前完整字段。C28 第 65 行是既有核对头部，不能代替两本生产的当期实测。142 原训练加载与 118 指定副本加载路径分立，均有固定身份检查。未见此次错引影响已用的 06 参照或 08 原训练启动器。07 的本单只做无标签检查准备。正式主口径按登记第 87、89 行，逐窗连续 128 动作及实尾，单动作证书分列。第 167、169、257 行限制三颗尺度及后续解释。未发生额外评分、开发结果汇总或留出应用。[C01][C04][C09][C10][C23][C24][C25][C26][C27][C28][C29][C30][C32][N01]

## WF 142 仅静态复核 [C33][C34][C35]
C49 第 5、33–34 行仍指物理 GPU1。C50 第 14、69 行和 C43 第 100 行为 241。C51 第 5、8、156–168 行属于旧单机流程，不得用作 142 分机驱动。候选 C35 第 7–27、55–107、145–171 行要求 GPU0 对应 MIG、实际可见身份和实余。三颗分别核启动、末轮、配置及源码，08 单独核终态。C36 读取 Wayformer 固定第 150 轮，C39 在前向边界检查最高精度与确定性。C38 第 51 行调用 C37 第 14–27 行，C40 第 11–18 行按窗内顺序分 128 和实际尾批。该入口只生成正式装批，不能据此推定单行证书已获处置。[C33][C34][C35][C36][C37][C38][C39][C40][C43][C49][C50][C51][N01]

241 保留构建、比较、投影和后续私有应用。142 仅从历史投影重建原序与控制，按颗交回原件。使用 C59 的 prepare、C41 的收送和 C42 的 complete，按 C44 验本颗三件后，由 C43 先接原件、核链再接正文，最终在 C45、C46、C54 核模型、来源、顺序和回执。C47、C48 是 PC 替身记录。各机签核、实际服务、142 设备观测接入、依赖及真实通道均不能从该合成推断。未新建站点根或进行前向，未触及受保护输入、结果或主表。[C33][C34][C35][C41][C42][C43][C44][C45][C46][C47][C48][C54][C59][N01]

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\a1_rebind_01\BASIS.sha256 | dc5a6233276841f49b97b96128aa30720c578832225bcb1bf00a76c9793e3910
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\a1_rebind_01\RUN_RESOLVE_01.txt | 65395bb9f0bdcdc21f80b844e29dd638a63e80655c8420cbbe6bdb6af416524e
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\a1_rebind_01\resolve07_posix_r2.py | 99c39321cab4d2f5df00192e1d34ebfc95d42edeb638512fc0fb43a1f7a19f88
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\a1_rebind_01\RUN_RESOLVE_02.txt | 94374f97657e9cf761b5676c045a99a100fc063f5eb3a5805ec7fd6f78741a5e
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\a1_rebind_01\ROLES07.sha256 | 89ceb92561d201e332fb3883c6d28591aa912344ad7044c82f0b0a452d9f1c97
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\a1_rebind_01\ENTRY07_r4.txt | 5f3efa0197478d708a138b90fc9807712b5b605431921ff26ac6fdb17cb2c40b
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\a1_rebind_01\replacement\payload\WEIGHTS_07_E40.json | 8814d9ceda863e6bce8ae9757c29e671e9d9df0dd879a4382967982e95c82fe7
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\a1_rebind_01\replacement\payload\A1_DERIVED_FROM_06_SEED07.json | b45874cd1a51206ffdc769c25e7d46f7427597ebc25401da403c6c41581edffb
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\payload\A1_EVAL_CONFIG.json | 2ffa4d2f987c1713d5ad314ff788716c6d494970f3d8b73d9d84dc6e1433591d
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\formal_model_118.py | 643911881d12fe6d7840a05fc8044d4d9af6f3f42edd86802ddf1d3910093192
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\entry_r2\train_entry.py | 1bfdeee05e7ff1ac2f9b9ab89977a7dd54bf848157305bf6c1c6102a5d7c41c0
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\entry_r2\entry_config.py | e2c900f0eceea096fbc2bad2240709a4d9f6c9a0d9df03f665799f1b48306548
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\entry_r2\entry_stop.py | 6dece0b72b716d36dfab7578ee7e75ed32adfe1fff16b031f84888f02fe303c9
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\entry_r2\mtr_runtime.py | 4f45baec64f2a9c6baa86333d3fa4eb8f8b31f712740b4213f8b7d0b65141aba
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\resource07\ledger_4090_s07_pc.py | 9a565d5a47d2df677bbb09a79443405e42882cbbb2b89d489573889ca4decd79
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\a1_rebind_01\receive07.py | c60ba79e7ffe6bb0692e2a5b948d8bb15bf9cc4b62d05cb7f1b6c9f173005a4d
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\a1_rebind_01\PRE_RECEIVE.sha256 | d03374a2174fc54a45c5dffefb8ef3ed60bbc463ca723562e249c1d3023e4807
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\a1_rebind_01\synthetic_receive07.py | a3ed97bc7386dcd408e7c3f4701a06852bbf7cf0c5b6b3a9ab8594e72a1cae38
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\a1_rebind_01\RUN_RECEIVE_01.txt | 71d9b61563feb0d79fcd2732b74bc4c84eeec0d0c57e1305c7be796fe80a8cce
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\s07\prod_r1\tools\judge07.py | c0620b9be9a33968ce01684b90b6f9a99a4bd0995774dc55d034d8b48cdba889
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\admin07_118_once_01.txt | 13461925e062a91dcc63083b571ef154db366cf28d31a984679062bb693ae63b
C22 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\admission07_01\REQUEST07_r2.tsv | 2146b9b6a7820df66fa8bd747b40769d6df41d324bb01439a390c818b19b7b18
C23 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C24 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\ACCEPTANCE_PLAN_4090_CHECKS.md | 686611e57ed7168b177ff736f152e0ba97e05a42be0717f327ffd8dadc924846
C25 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\jobs\prod_s06_gpu1\prod_formal_s06.json | 5b5df7aa1ac101d9fccd70902bf6077ca9667d07002c58bf151417bdb75e8f06
C26 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\jobs\prod_s06_gpu1\prod_certificate_s06.json | 357fd910a195f742b03536760add5edfcdb741e07edb708bf57c0925d76423ed
C27 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_s06_20261213_1059 | bb4ba5153c9d7553b65f312526475057c06b116678c8ae5f57ab2241d622d44a
C28 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_read_checks_24_out.txt | ff91d85cbc31e8923817e166b868f49a85d76617abab9a49d0e139469987eb93
C29 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\launchers\launch_07_a0001.py | 28de05b817d90ef00169612596f6d00f82f5966ad2e0c35b918892033aa0d84a
C30 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr08_gpu1_restart_20261219\package\control\launch_08_a0002.py | 17cea9fecdf5eb3f910b042aa4c0b1edd84abf2001ee643e781f9a33eb178cf3
C31 | sha | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\derived_r4\mtr_adapter_tp.py | 6580fd95caaf7f216aa2072adae5050527f32f97f0fe9aa6505487ef7aab094d
C32 | sha | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\derived_r4\formal_model_tp.py | 25c3b171d70254ceb9b99a5981f697acf7560fcfca2a307e2e54837f03256bc5
C33 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\ITEM13.md | 9ce23debb2905ec6a2c88591487327901cd88521903f9b92c7bf34a401eb8bf7
C34 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\split.py | 7f2121a5217c4adacd0ff6788b01dd2a6c918db0da06f6feaa38a25b0a9552f3
C35 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\mig142_pc_r1\joint_lf\forward142.py | e37f483ba6d8101e3b8584fdcba9449e9e1ed4787fce623b6f3f55cf3311ca88
C36 | sha | T5\cl788_wayformer_ledger_stage_b\code\model.py | 1cb19a6ab1dd9751afba41fe1bb0b462a1ffe84c9dfca4458b0a1e2967dc2ab7
C37 | sha | T5\cl788_wayformer_ledger_stage_b\code\production_ledger_r3.py | cb85c04489580020ed126d394621ccf44ec790d2840f1192822aab9d6e8ed7a6
C38 | sha | T5\cl1302_keyan10_preparation\wf142\r3\code\production_ledger_r6.py | ce199539c6a878fa39735cd7f9a83eb405c010e10d061b72fa3b9d05d30bd11b
C39 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\adapter.py | 21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a
C40 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\ledger.py | 8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a
C41 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\mig142_pc_r1\site142_r2\attach142.py | 7faead7c1ee838394f67381e432df84890876c876c39bc14d44964ab24908549
C42 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\r2\endpoint142.py | 6e319b5c46515043eae3ffe6af8457b58526ef8174ae42dba885e0278645813c
C43 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\r2\phase.py | 0e5b94b219a6e4971a8fdb0c57658ecc47931c892b3ea6160ca9daa7923263fa
C44 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\r2\prior30.py | ba718851af19bcb148a6c0180ef2d00db0e0ae116cbce8b1825ea65ccbaa7d88
C45 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\port241.py | 7411a9f0467dcf92ea7fc7315f9eebea783060161dd67adca83b0b912c911419
C46 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\return_bridge.py | 1f371df1a8d78c3786f05bfd3818572882dc9ef96403023168613aeee932b1ee
C47 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\mig142_pc_r1\device_pc_r3.txt | 60a8f8ef6d405d59aa9335e3cc1c489f64b82c34da2d0fb16503f84f28c56f33
C48 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\r2\synthetic30_01.txt | cf03b7f81b301476d18b39818864780d448cda930113e2f7b7f0421f93008890
C49 | sha | T5\cl1302_keyan10_preparation\wf142\r3\host142\forward142.py | d7cef10ff90a03ba3bd946443bac80d4abbf0e7a471ef73d4287e2718e7ed588
C50 | sha | T5\cl1306_keyan10\nuplan\outer.py | c3876e570d9750710a8f93f45985597f8e93b241f7ec8b95bb0de0f8a492446f
C51 | sha | T5\cl1303_keyan10_mainlines\wf142\phase.py | 328448bc0e5207b8d452eb0741169d2a391376a1fb2d58241e9dfa55aef7fef2
C52 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\a1_rebind_01\SEARCH_FAILURE.txt | f5c49907e02cb3e61652b6215db9681de3ba1c6abbf4f97a87491c999405dd20
C53 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\prepare07.py | 80e0fc8c4e14035bfa03158ad9255e0b52e95a89b86e347e1f8190034ade82af
C54 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\receive.py | e219a97b2543d74b7c6a04a8ae257966948a8179862ab3ee3ec905a36f28bd54
C55 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_bound_142\mtr_runtime.py | 30db530fbed457bad02b46ba4bc6a749f378eb643b6af15baefb9bf9f3308e3b
C56 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\s07\prod_r1\jobs\checks_gpu1_s07\ORDER.txt | 600a182cb6385ab4bbbd7cff81a892a32474edea7d7886eacc98b05ded4ec05a
C57 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\s07\prod_r1\jobs\checks_gpu1_s07\PAIRS.txt | f29fb3058f7e4c4e5a2edb3352efe999b12381bcf174cc81808ea931ce661fa7
C58 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\compare_ledgers.py | 8d20eafa65ae0f46eaa4f262df420dcb50429e61ab47493ac48dcec598538a0d
C59 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\mig142_pc_r1\site142_r2\port30_142.py | 3faec580ab6496691a31374b6bdc52795ce50e1e616887c85a2dc87b2bcb2af5
N01 | nocode | Administrative scope, budget assumptions, dispatch conditions and limits. No execution authority.
```
