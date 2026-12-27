# CL1137 甲及收尾｜241 CPU 的 K31 共用历史表
Tier 1 - 表和名册错位会破坏后续动作配对。保留原输入、两份生成件和独立读回记录，供读取前复核。本件不授权读标签。[C01][C02][N01]
Action: none
Kind: disclosure

**R-1 至 R-5 通过。** 241 工作根 `/mnt/evo/thsxw/cl1137_reader_real_inputs`。进入读取的共用表选 `k31_a.jsonl`，校验副本 `k31_b.jsonl`。两次独立进程生成，输入和线程设置不变，读回逐字节相同。后续按 ID 接窗，不能把历史包的流式次序当作折表或动作表的行序。绑定完整摘要见 #7559 第 20、26、27 行。[C02][C03][C04][C05][C06][N01]

`/mnt/evo/thsxw/cl1137_reader_real_inputs/k31_a.jsonl` 的完整 SHA-256 按 C05 绑定，前缀 `74e266244df5`。 [C02][C05]

## 1 实测范围

|阶段|墙钟秒，约|峰值 RSS，KiB|每份逻辑字节|每份分配字节|
|---|---:|---:|---:|---:|
|共用 A 生成，实测|51|102452|1313287733|1313292288 [C02][C07]|
|共用 B 生成，实测|55|102560|1313287733|1313292288 [C02][C08]|
|逐位比较和全表复核，实测|65|112428|未另写历史表|未另写历史表 [C02][C09]|
|06、07、08 各颗 S0 几何及 F0 增量|均未知|均未知|均未知|均未知，待账本到站 [C01][C09]|

两次生成含核输入、解码、特征、同步写出和整表散列。峰值按各自子进程报告，未合加父进程。精确墙钟及生成 CPU 秒见原始第 20、26、39 行。读回同时核 3247 个可替换窗的 2996460 行动作展开，不能把整段复核耗时当作单颗增量。[C02][C04][C07][C08][C09]

- R-1、R-2 采用 CL1140 取回的描述符，核历史包和内外表、逐件解压摘要。5858 窗全部真实解码，核 ID、SDC、锚点、姿态、名册原序、有效帧及截止。逐轨 21 帧，未打开原始评估分片。生成阶段数据文件打开记录仅列历史包、窗口表、初始索引、描述符及当轮输出。[C02][C04][C06][C10][C11][C12]
- R-3、R-4 对照解码状态核有效位、补零、速度、类型、航向、坐标、槽数及十八维上下文，再核历史策略列、排名、边界和 Hcv。共 96660 个外部候选。策略双精度与缓存单精度输入所得上下文逐项相同，最大绝对差见原始第 39 行，限本次被比较的列和窗。未用十四槽替代。[C02][C04][C06][C09][C13][C14]
- 反例各自拒绝。错描述符、单字节损坏、越界帧、按距离重排、翻有效位及缺 RSS，见 #7559 第 28–33 行。R-6 至 R-8 另见乙节，R-9 另见接收格式 r2。[C02][C15][C16]

## 2 启动与容量

原读取线解释器 `/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python`，protobuf、Python 和 NumPy 的精确版本依次见文末 C44、C45、C46，均绑定原始第 14 行 [C44][C45][C46]。未装包，CUDA 隐藏，nice 15、空闲 I/O 优先级。起跑可用内存 101223247872 字节，盘余 165203873792 字节，负载见 #7559 第 2 行。完工只读测得余量 161160155136 字节，超过他线保留的 76235669504 字节。该值只代表该次采样，传输前仍须复点。[C02][C03][C17][C18][C19][C20]

## 3 首颗前剩余量

**DenseTNT 估两至四人日。** 共用历史表已就位，直接复用时不必重新生成。预计一至两日做派生件到站接线、三颗实际输入与来源绑定，另需一至两日做全规模正对照、权限与签前复核。未计外部交付和签字等待。机时方面，若需复算，共用表单次实测约一分钟，两次及复核合计约三分钟。首颗需扫约 97 亿字节净载荷，缺到站介质实测吞吐、逐颗几何、正式拟合与重抽基准，不能据此给正式总机时。[C01][C02][C16][C21][N01]

**MTR 估三至五人日。** 乙节已实测 06 主账无标签全程约 517 秒。假定主证书吞吐相同，正式与证书各扫一次约十七分钟。缺顺序两账、标签解码、拟合和重抽耗时。双算按负责人已定分支准备，每颗须绑 CL1133 同机回执。未计等待、噪声和另件工作。[C01][C15][C22][C23][N01]

## 4 第零步、修复与文件底单

CL1137 和 CL1140 均先核相邻 PASS 与摘要。初版连接主机范围和 CL162 依赖权限缺项由补充解决。运行前计划与脚本摘要见 PLAN_CL1137.md，R-9 的独立预案见 PLAN_R9.txt。未改验收判据。[C01][C10][C24][C25][N01]

- 133 共两次，都是只读。收到 CL1140 前依用户批准用本任务目录的 ssh_log.py 副本 #0001，完整 SHA-256 `b65f47c00cbc8ed79ba97c44599bf13769154e289af115e4ace399b166158332`。随后停用，按补充只用 n0_133.py run，记录 cl1137_descriptors_01.txt，解码两件均 11807 字节，按事实表核后取一件。未用部署模式。CL162 仅点名文件先核后取，生成器只改本机依赖定位，实用件摘要见 #7559 第 14 行。[C02][C10][C11][C12][C26][C27][C28][C29]
- 241 首次沙箱连接受限，经批准用同一原工具重做探测。传输第 22 段前，本机记录目录编号竞争，原请求未出机。续传脚本未同步移动源游标，末段无整包确认。诊断发现第二批实际为源段零至三十一。保留错误副本 `inputs/native_history_stream_v1.tar.partial02`，其大小 2667577344 字节，不作输入。核每段后复建连续前缀，明确定位补传余段。#7555 和启动时均核最终整包，长度 2661324800 字节。两次修复均在首次生成前，未改生成输入内容或重跑失败的性质。[C02][C12][C15][C17][C30][C31][C32][C33][C34][C35][C36][C37][C38][C39]
- 工具问题另有子会话 PowerShell 下标写法、会话导出长度参数和等待参数类型，均仅修调用。R-9 和乙段文档的首稿拒绝只改摘要或数值引用，原稿、回执均保留。扫描脚本随两次传输记录格式扩充，单列失败请求和复建步骤。[C15][C16][C40][C41][N01]
- 原始命令与改件底单 records/calls_all.jsonl 来自本任务及两子会话的 Codex 记录。records/scope_all.txt 列 PC 作用、SSH 请求与输出行界、时间和退出码。命令词扫描不解释十六进制载荷，脚本内部读写按输入清单、实际数据打开记录及脚本补足。导出后的扫描、汇总制文及提交检查自身不在快照内。没有进入九窗源身份、标签、访问登记、正式根、DenseTNT 或 NDPNet 真实账本接入。[C01][C02][C15][C40][C41][C42][C43][N01]

本版保留历史证据用途标注，按第二稿回执将版本串和差值改为原行引用。第二稿及拒绝回执保留。[C02][N01] 首稿的替代检查原文转存 records/SUPERSEDED_K31_FIRST.txt。各段是同次传输的不同证据，末段和到站验收以 C32 和 C02 为准。[C02][C32][N01]

SUPERSEDED-OK transfer_history.txt 仅作前二十一段和编号冲突的原始证据，末段见 C32。[C30][C32]
SUPERSEDED-OK transfer_history_r2.txt 仅作重复段的原始证据，后续修复和末段见 C36、C32。[C31][C36][C32]
SUPERSEDED-OK TRANSPORT_FIX.txt 仅作首次修复意图记录，漏设源游标的更正见 C36。[C35][C36]
SUPERSEDED-OK send.py 仅追溯初次发送和小件，历史包补传采用 C39。[C37][C39]
SUPERSEDED-OK send_r2.py 仅追溯重复块原因，不再使用，补传见 C39。[C38][C39]

```claims
C01 | sha | T5\cl1137_dispatch_reader_real_input_stage_now\DISPATCH_CL1137_READER_REAL_INPUT_STAGE.md | b00a70ea3e403f691b00ac30a70f4f1053068a00efc4f8cc6fb7a13cebde366b
C02 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7559_10.4.42.241\stdout.txt | b3009881b6c296c8b6f8364df1e09c358cf492ec3209b243973c701786a09bfe
C03 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\start_k.sh | 052162f483f904ceb4b64dc850e20c9cd5362dbd2ca030e1d570278eb2cedbc8
C04 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\ksrc\run_k31.py | b3951b2bf40021fc03e5d6bc7e6b007ded1be3e0617f31e9c29153f134fa06d9
C05 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7559_10.4.42.241\stdout.txt | 27 | contains "74e266244df5e42b5fa10d1b4eca13f2cda39b37f23d7682f9bb2ae2a9609855"
C06 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\ksrc\history_k31.py | d43f1508311fba53cd8602b3e502a226a9cea3f110a343426336b479676d8531
C07 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7559_10.4.42.241\stdout.txt | 20 | contains "50.577359264716506"
C08 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7559_10.4.42.241\stdout.txt | 26 | contains "55.076299774460495"
C09 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7559_10.4.42.241\stdout.txt | 39 | contains "65.29475536756217"
C10 | sha | T5\cl1140_supp_cl1137_route_133_and_feature_file\SUPP01_CL1137_ROUTE_133_AND_FEATURE_FILE.md | d56670ab5f3d465306d7db4b43c37c9599fe8f8d4f0f1303d327978d116f30a7
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1137_descriptors_01.txt | 0041175e165d2a72f0e8446ddd81b98c59b3f92478d55c8d50e267b46e2f1720
C12 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\records\prepare.txt | 070c6b7731d00dea88d3cb9132dfc6010a78aabb06eae1d949aa8755210a5762
C13 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\policies\policies.py | 23fa02647aa2c3fc865d7d3c90c65d8f9f347d82ad8f598907323a9829b4b455
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_apply_20261212\r3\code\cl162\features_v1.py | 7d21365fd2d8f6d708bb010bbca80b22cd143c514b0805a13eeaf5939a12f7af
C15 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\REPORT_CL1137_MTR06_r2.md | 3022eda2bb808d975a5498d8a8ca4f71a272f66099a20195c5b3b37e001ad030
C16 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\R9_RECEIVING_FORMAT_r2.md | f8077739a13f0494b68f1b96357bae2964afe1ae8af4afa145df0633ec584213
C17 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7568_10.4.42.241\stdout.txt | 9765b6992fea1bdbae94fefc5a2dc4d6a1d7eb4ca97f16e3a04701348626b34c
C18 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\capacity_end.sh | d872ab2822d9651971cfec6ad2269cf709b6a7113a73b51a380e48355f4143d1
C19 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7396_10.4.42.241\stdout.txt | 318e4a07b06badb0543932ebbad3cb9a49c13ff83cefa1eada848f5b7da74130
C20 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7559_10.4.42.241\meta.json | d2d170d0247d46461cf6245ac8a7b9d6816201a60c2b81b99d7c5e676ed952a5
C21 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\REPORT_CL1114_H_r3.md | c61d6a42658ef94e04cfd8fcd8542807189ca9869632d22877347c8506d8b9e1
C22 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7401_10.4.42.241\stdout.txt | 6e3c927f97dd66ee6875043568c6054783415b7390b463b798e9f073dda7e001
C23 | sha | T5\cl1133_supp_cl1124_cl1132_host_check_before_order_ledgers\SUPP01_CL1124_CL1132_HOST_CHECK_BEFORE_ORDER_LEDGERS.md | 90dba0e144d7daa78293d3d0a5f73fd4d5749783475e8b17b5a2b5f70ad2401a
C24 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\PLAN_CL1137.md | cb7cd679904919dbec4c9b10fd964019d1da08aa920c144fbc30b4c74a1dfa4f
C25 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\PLAN_R9.txt | bd98e9cf1c1370c441afa876649502a9a9e863283450ddb5ea71d1922d179ce3
C26 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\ssh_log.py | b65f47c00cbc8ed79ba97c44599bf13769154e289af115e4ace399b166158332
C27 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\ssh_log\0001_10.4.42.133\meta.json | be1f313863d0054e771c4092ce125d0a0f4d295dd87a57761cfd61f947caa95f
C28 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\tools\n0_133.py | 7e58ad31a40ccf432bf16f47840a571e331dd29cd24eef2aa10d868ee5ddfe3c
C29 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\prep_inputs.py | c77bf69552b77f778b060db739318de25ea8bc4cf35ad5fc3a51ae4698a393c1
C30 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\records\transfer_history.txt | f03904c087d5a9b238bf3186ac5855da3c8b8f2a35cc5c3d5862c6c7976160a5
C31 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\records\transfer_history_r2.txt | 8d9af5832538f112b6192b827e972e12d8c9427cc1b075e845b0d6b3d752dc72
C32 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\records\transfer_history_r3.txt | dcc92ae43dbc40e33b2d17bfde6c1eab58062ee7de745b08d4fade097b00d57a
C33 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\records\offset.txt | 2c8acc169ce9ad28c7039696773ab1c755df08626827462c3d6dc6a08157e59f
C34 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7504_10.4.42.241\stdout.txt | 9d8d83732fca3597a08033b09dd78f021cecd4420ac961fc0cf560f277c91371
C35 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\records\TRANSPORT_FIX.txt | 9b23f1b9b8f7826f38fb0600e69bacd9549e391f2f6cca303a1d5dfe59dbf25c
C36 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\records\TRANSPORT_FIX_2.txt | 98068f51451bee9b7f226f95f9e8cde039e6dd5aa088ac9c34bb8f00bdc67b43
C37 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\send.py | 9ef56e0a78501173ab9115276ae579535449acfe86c65ebdc132490dee2b9653
C38 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\send_r2.py | 50566d1b2ce25f74ba0759993ebd6b5c898efd57967df77c7c3abdca480a68af
C39 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\send_r3.py | 4f60bf87a663e4490770fa08234e04cf78aa44afb599f6775d40a293f7c2c651
C40 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\records\calls_all.jsonl | 6b0fa869530cca20164531e499ff0b04c46a673c49de88c7ca5949e233d6f0e0
C41 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\records\scope_all.txt | d6109c5e7275677010fddecfb37140656caf05181cbb521531a30c9cd149702d
C42 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\audit_scope_r3.py | 88f227e57424a7d3587321839c759054c9a0f39837e1d0b5baffac9e2bc25c73
C43 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\records\inputs.json | 9e46f3b7ea9b894ef9fa05da1df9046c5c23489c98deb797f7d6e127315d3eb1
C44 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7559_10.4.42.241\stdout.txt | 14 | contains "7.36.2"
C45 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7559_10.4.42.241\stdout.txt | 14 | contains "3.10.22"
C46 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7559_10.4.42.241\stdout.txt | 14 | contains "2.2.6"
N01 | nocode | 本次范围、依据条文所作的判断、未实施的建议或人力估计。
```
