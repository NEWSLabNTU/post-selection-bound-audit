# CL1305 · Wayformer WOMD 首批独审包与两份分立操作申请 [C001][C002]
Tier 3 - Unverified premises could invalidate a one-time decision. Preserve the record and withhold new execution.
Action: none

科研（10） · 2026-12-16 02:28 台北 · T5 / cl635_skills_release_active · v6 · research-core 与 research-analysis · 准备与既有证据 [C003][C004][C005]


**可以送技术独审，当前可启动数为零。** 原训练范围和 #6 去留已定。P7 的 39/39、08 主账 12 月 15 日 11:39:03 和末段 16 日 01:37:42 沿用原验收。08 的 S0 对参考峰值未查到，零幅 R 的 0.015259 mm 不填此格。原生产不重做，也不从进度推读数。[C002][C005][C006][C007]

**旧件优先**　核对 SIGN_WF_TRAIN 第 10、20 行、CL1038 114–115、注册路径和本次补查清单。搜索范围是训练包、CL829 执行目录、两模型读者、模块和相关登记的行政文档及代码，关键词、命中文件和行号在 SEARCH。未定位可核的同范围 WF-T 私封、WOMD 科学 v0.5 批字节或 O 生产、豁免。三者都保留原端未移交的可能，收到旧件先比主体、输入、模型、输出、SHA、用途和授权，等价则撤对应申请。[C008][C009][C010][C011][C012][C013]

## T 单 · 只为获得训练侧私封 [C008][C014]

**拟授权原执行方一次会话**　对象只限 142 原训练域 100 根原训练自车、20261006 至 08 各 epoch 150。以 binding.py 第 2 行绑定 WW54 第 2–4 行各自 checkpoint、配置、源码，SEEDS 不可换序。按 WT01 第 19–35 行和 WT07 清单解析，候选根 /tmp3/thsxw_wf/womd_v1/cache_lzf/training-*/0.h5，禁止靠通配符选集。逐根同原摘要和原目标重数。converted/raw_identity.jsonl 仅限对应训练分片的场景与 SDC 身份。只要缺同源身份就停，不跨主机自取。[C015][C016][C017][C018][C007][C008]

**前置核签栏**　原执行方填实际有序根清单 SHA、SDC 身份源及可用权、三权重路径、模型包、容器或解释器及加载库、运行时显卡与进程证、独审和原域私封目录只写权限。候选 142 GPU0 7g.40gb 的设备号见 YS08 第 16 行。建议将 142 原训练私封域下新的 WF_T_CL1305 目录作为唯一目录描述符，未建。按原 P7 的 float32、highest、确定性、Torch 2.11.0+cu128 核对现场；跨训练环境差异须先记录并审清。不得占用 07 或跨域传件。此栏尚未全绑定，勿签启动。[C019][C020][C007][C017][C018][C008]

**实施单元**　train_private.py 第 13–120 行。H5 原顺序、每场 0 或 1 自车，历史 19/20 帧、前 30 帧有效及 CV 分开计。历史输入经原前向适配器，未来仅入同域误差计算。拟三权重同驻、依次调用，逐批只扫一次，实测峰值未知；不足即停，不拆访问。CL268 第 55–56 行首 200 条每颗先 128+72，再四批 50，后者是额外 600 个模型行，作为本申请明列的复核，不默认为已批。六模态全 60 帧 xy 最大分量差 ≤1 mm 且首选相同，失败停。CV 比较否只记私封。[C018][C014][C020][C021][C022]

**出件与退出**　专域独占新建 RECORDS.npz、GATE_VALUES.json、SEALED_SHA256SUMS.txt，逐件同步封存，独立回读核结构与字节。仅计数、v₀ 分布和摘要可返，禁止返 ADE、门值、单条、校正表。异常封留原号，未知不得重试。1,665 秒训练轮乘三约 1.39 卡时，仅代理，重组、实速、封存与审批未知。T 只能使 W3 和训练偏差具备来源，不授表生成或正式主读。[C018][C008][C014][C023]

## O 单 · #6 独立生产合同候选 [C024][C025][C002]

**拟授权三颗分别以无标签原缓存与原 F 作源**　原 Wayformer 端逐颗按 WW54 不变权重、源码、配置、F 根和 WW52 构建。优先原 241 同环境、GPU1 实际空闲后再核，不占预留 GPU0。拟新目录 /home/thsxw/WF_O_CL1305/种子，一颗一个无覆盖根。先填原缓存、F、驱动、映射和目录绑定、进程身份、实际卡及峰值余量、保管和核验主体。未准开 F 或缓存。禁止真值、噪声、训练表、复跑 P7。[C017][C007][C020][C026][C027][C024]

**范围与顺序**　原窗及原槽序，每次将一个原对象移到最后一个实位，不触碰中心、候选、地图、尾空位；每窗一批保留实尾，空窗留有序空记录。原全账每颗 148,468 个删除对应同数 O，三颗 445,404，含末槽本身。完整 float32 轨迹及概率与 int16 首选每行 7,226 B，共 3,218,489,304 B，另计物理键、环境与索引。按原三颗 F 秒数各乘 148468/3150786 合 0.182 卡时，短批与回读未测。[C024][C007][C027][C002]

**内部参照**　末实槽动作与同窗 F 的 S0 核输入、槽和摘要，原 F 取首批第 0 行，O 取实批 n 第 n−1 行，保留各自环境和批次。原 5,858 窗均非空时共 17,574 对；应以源清单核非空数。分列前 30 与 60 帧最大分量差、概率差、首选切换和两首选间 ADE。仅报告同输入下两次计算差异，不能将全部 O−F 归于顺序，亦不扣除参照或增设数值门。[C024][C027][C002]

**验收**　order.py 第 21–84 行由独立读端逐个重构物理顺序、原对象、输入、批次、数值域、参照、全量与 EOF，独立封根。错绑或中断停报，保留首件及进程退出，不覆盖。缺实际写入器、私域父端和现场签发，未形成生产许可。[C024][C017][C005]

## 科学全文和原实现处置 [C025][C028][C029][C030]

从原 v0.4 逐行修订的全文与 diff 同交，核原引用表的文件摘要。第 17–19 行按原普查在原生筛除前界定分母，#6 保留；第 100–138 行保留原预测的适用对象，已知 AutoBot 结果只能用作参照。第 139–179 行列已发生的训练与生产、未见的效应、预测归属、读序、逐字措辞与读前锁定事项。无条件实施条款照原签署包。历史训练冻结不等于本分析已冻结。[C025][C028][C031][C032][C033][C023]

先验 T 私封，科学复审及负责人批准全文确切字节、时间戳，再另签生成本模型训练表，绑定最终实现。O 及各自无标签条件齐后按用途独立领号。主读、噪声、曲线依次，各有自己的准入与产物；后两次读法和句子拟在第一次前冻结，正幅与验证按各自读取前置。不得用未冻结分析答数。12/20–23 只是过去的签前估计；实际出数还需父端、三颗输入、表、资格、独算与正控验收、读令和正式汇总，未测 CPU 时间，不能给日历承诺。[C029][C030][C025][C008][C002]

## 现在需要负责人决定的事项 [C005][C008]

本包先按原范围送程序与科学独审；T 的新操作和 O 的新操作分开签。若旧件成立撤对应生产；若缺件，在上述签发栏齐后只签该单。当前没有附具体现场证的启动单，不重问送验范围或 #6。[C002][C017][C018][C024]

## 原件定位

代号对应下列本机原件，行号从 1 起。表内脚本名为同目录候选，待签事项均未执行。

ZA00 [C001]　ZA01 [C002]　H91 [C003]　H92 [C004]　ZA02 [C005]　WW66 [C006]　WW54 [C007]　WT10 [C008]　WW11 [C009]　WW37 [C010]　WW38 [C011]　DX20 [C012]　DX21 [C013]　WW48 [C014]　WT01 [C015]　WT07 [C016]　WT04 [C017]　WT05 [C018]　YS08 [C019]　WW52 [C020]　WW56 [C021]　WW57 [C022]　WW27 [C023]　WT06 [C024]　WT08 [C025]　YS01 [C026]　WW05 [C027]　WT09 [C028]　WW02 [C029]　WW04 [C030]　XR14 [C031]　WW06 [C032]　WW28 [C033]

```claims
C001 | sha | T5\cl1305_keyan10_mainlines\OWNER_CL1305.txt | a910bd8322d5cf8f76add6068de10eceae58ffec0a8049cc1bccdcbc3cf46e6a
C002 | sha | T5\cl1305_keyan10_mainlines\RELAY_CL1305.txt | 8f9be2984f0893599684d29cefb7cc6b88720ab12a543a07832b6c1885d8e29a
C003 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C004 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C005 | sha | T5\cl1305_keyan10_mainlines\REGISTER_CL1305.tsv | 3b270bb24f9a0a4386e3b0bbab5e4c359ccddc34f895fbbdb174ab0339080f15
C006 | sha | T5\cl1304_keyan10_execution\wayformer\RECEIPT_WOMD_CL1304.md | 3e29ab2039fed9aacca9c1d9db233be1e13d66c6cb34d9f6d381852a3fe7ab2d
C007 | sha | T5\cl1304_keyan10_execution\wayformer\PAIRS.tsv | f215498d8da33034b4658d10564ba3f257506b4bb18d8135e258242d9da1ba82
C008 | sha | T5\cl1304_keyan10_execution\wayformer\SIGN_WF_TRAIN_CL1304_r2.md | 10d8ffe1548f24f7c3cbe124261565ce49fab0a919edf5bffcf1bb33f152fc32
C009 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1038_MAINLINE_FIRST_REHEARSED_R2_20261212.md | 73fb0ab30c216f1d025804b34d926dad26f71957841383b7a23187623ff441cd
C010 | sha | T5\cl1304_keyan10_execution\work\TRACE.tsv | b28a44714a3b37c82a7b5ef28daeea7f049922c7c9ae270df5cfc340107631da
C011 | sha | T5\cl1304_keyan10_execution\work\registered.txt | a32de2d872be97bde6903f893395e75a65fbdadeb20c866ee035f9ecf2f1e7a7
C012 | sha | T5\cl1305_keyan10_mainlines\work\evidence5.py | 1f5d7cc10f61b9c9eed5af3bebd3de667c45bf6794dc20230e8d3d031bb563b3
C013 | sha | T5\cl1305_keyan10_mainlines\evidence\SEARCH.tsv | 665b4ece9e5f30556b5f916c478327db5c70a9b1e4308af4faeefb89f52076aa
C014 | sha | T5\cl268_womd_training_ego_bias\SPEC_CL268_v1_1.md | c887c1f8ce6ae3a358327af82cf5fadf2a7a887e1ac3a6bc3948ad8d28c7f3cc
C015 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_read_all_wf_r2.py | 9792e178f6ea684dea8c06fac5ef5b851866b6bf043fc32a80f1851a0fb68c1d
C016 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_paths_wf.py | 7afe3883dc88fd2bfa40b91df7557300b79a9b96abcd6cdb5b6c10f729affa3b
C017 | sha | T5\cl1305_keyan10_mainlines\wayformer\binding.py | 3da305fc6688ae44743d6dc8e7df0d463946ca5a256c5ccca02dda025e0f0869
C018 | sha | T5\cl1305_keyan10_mainlines\wayformer\train_private.py | 3f96bbb0a8e15dbda96eab0092c3caebecae9579009c4889752b611e540c3db7
C019 | sha | T5\cl1305_keyan10_mainlines\work\obs142.txt | 1df1488b52ade74505231c1da3bc4a4895bc05d4f4bbf08d84555f1cd4cea99d
C020 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\wfledger\adapter.py | 21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a
C021 | sha | T5\cl268_womd_training_ego_bias\code\cl268_train_womd.py | 4056a9fd642b21e859f50723cd73364068d36a92720f36e451c4dd2116ada6b7
C022 | sha | T5\cl254_training_split_bias\code\cl254_core.py | e1457b229ba90e058362e79421c04207270e4c36fcec9d8fe7c874f270171ec0
C023 | sha | T5\cl141_timestamp_repo\repo\push_cl992_2026-12-08_wayformer_womd_v1_0\registration\WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 205bfbf986db38dfd77ea5f9fbe9acb9466c451878379b4732dd44af9ca3b53a
C024 | sha | T5\cl1305_keyan10_mainlines\wayformer\order.py | d9831c526f61ca57d68455987a17695f805a6076e39ab2ff062fd99d86fdfe02
C025 | sha | T5\cl1305_keyan10_mainlines\wayformer\MODULE_WOMD_v0_5_CL1305_DRAFT.txt | 95781ccdc0b50fd1f1a1688fcb5d43f409d960b67b3bbbc57e48444585da0d9f
C026 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9484_10.4.42.241\stdout.txt | f8087aead4f811bed423625f940a13f868536592490d0063ca9551d881b32cde
C027 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\wf\WF.md | 76fc5a15cc131aabf8af7e2005a42cfc53fe1e6507d31132955cbb2d32bd3988
C028 | sha | T5\cl1305_keyan10_mainlines\wayformer\MODULE_04_05.diff | 2ca257c03cf78e0d32d1fb2751d82de257e8c357e5e5a9a678854a9a644209f3
C029 | sha | T5\cl1034_wfwomd_module_v0_4_freeze_start\FREEZE_START_CL1034_WFWOMD_MODULE_V0_4_r2.md | 3cd7d7d712387b7e7ff312cbbb50936670dba086d4ed40106610afae7168ca79
C030 | sha | T5\cl1036_gate_cl1027_k31_reader_pc\GATE_CL1036_CL1027_READER_AND_SUPPLEMENT_01_r3.md | 69614c1a5fb013d940930a4ec4fccf0eade32a41277cda345dd4767dfbfe113f
C031 | sha | T5\cl1305_keyan10_mainlines\work\module5.py | 17a7e8d00756d88fc14e1dcc7a7aa16aecc6ece4945c303c3096c5e9c63ba810
C032 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 4852c32d18662afedad2ed239222c8554d4812848608aef69893b6063cfdde1e
C033 | sha | T5\cl141_timestamp_repo\repo\push_cl992_2026-12-08_wayformer_womd_v1_0\signed\WAYFORMER_WOMD_TRAINING_PACKAGE_20261206_r3.md | 1ade79da6afde119f66dad306c8e112977e8009f6744ff08813df966c4714d69
```
