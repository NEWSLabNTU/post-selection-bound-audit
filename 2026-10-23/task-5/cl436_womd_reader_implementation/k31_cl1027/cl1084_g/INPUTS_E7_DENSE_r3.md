# E-7 r3｜DenseTNT 第一颗主读取输入清单
Tier 1 - 错绑来源会使读取准备失效，可在预留前由原件复核。仅更新本机清单，不授予传输、运行或访问权限。[C01][N01]
Action: none
Kind: disclosure

本版接替 INPUTS_E7_DENSE.md 的收件状态，保留原件。依据 CL1125 采纳 CL1118 甲节，以 FACTS_CL1118_r2.tsv 为路径和摘要底表。以下现场信息来自该次交付，本次没有连接服务器。[C01][C02][C03][C05][N01]

**已收齐**三库身份、读回签收、08 实际输入根、历史包和排除表。**仍归读取线**的工作包括从历史包生成 K31 特征、补核九项原始分片身份及核验到站件。下一份交付列生成器进度，按 06、07、08 分报 241 CPU 重算耗时和落盘字节，共用部分单列，区分实测、估计和未知。本轮没有重算，不用流读基准推算特征生成时间。[C01][C02][C10][N01]

A 为 133 的 `/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203`，B 为 133 的 `/var/tmp/thsxw_dense08_root_20261211`。P 为 PC 的 `T5/cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/post_checkpoint_executor/work`，I 为 `T5/cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1118_inputs`。V 为 241 历史路径 `/mnt/evo/thsxw/womd_eval/formal_v1`。[C02][C03][C05]

|项|输入|生产者|位置及来源|绑定方式|现状与下一步|
|---|---|---|---|---|---|
|L06|20261006 主库、回执及签收|DenseTNT 前向|133 A/ledger_densetnt_20261006/，本机 I/receipts/receipt_20261006.json|下表逐颗绑定整库和回执，权重、动作与适配器按该颗回执核|CL1093 已接受读回。读前复核原件。[C01][C02][C03][C06]|
|L07|20261007 主库、回执及签收|DenseTNT 前向|133 A/ledger_densetnt_20261007/，本机 I/receipts/receipt_20261007.json|下表逐颗绑定整库和回执，权重、动作与适配器按该颗回执核|CL1093 已接受读回。读前复核原件。[C01][C02][C03][C07]|
|L08|20261008 主库、回执及签收|DenseTNT 前向|133 B/ledger_densetnt_20261008/，本机 I/receipts/receipt_20261008.json|下表逐颗绑定整库和回执，权重、动作与适配器按该颗回执核|CL1125 已接受 08 读回，与 06、07 同级。08 适配器摘要单列。读前复核原件。[C01][C02][C03][C08]|
|MENU|动作名册、SDC、锚点与 pose|历史构建及动作生成方|三颗均取 A/native_v1/windows.jsonl，PC 为 P/final_evidence_r4/native/windows.jsonl|窗口表 SHA-256 为 `7ebad77db0aa…`，逐颗核 action_table_sha256 与动作代码|08 的 --inputs 指向 A/native_v1。B 是其权重和输出根。按名册原序恢复对象和物理键。[C02][C03][C08][C09][C13]|
|CACHE|初始、排除、缓存及全集序号|Stage 0 与缓存生产方|V 及 P/indexes 下的 stage0/windows.jsonl、EXCLUDED_INPUT_WINDOWS.jsonl、cache/WINDOWS.jsonl|排除表 SHA-256 为 `ae4127bfed3b…`。5858 缓存加 9 排除恰为 5867 初始，序号一致|仅有登记允许的空掩码异常。真实无标签输入阶段仍须按 ID 回原始分片核九个排除场景。区分原全集序号、缓存字节序和最终紧凑序号。[C01][C02][C03][C05][C14]|
|HIST|raw0–20、有效位、名册及描述符|历史构建方|133 A/native_history_complete_v1.tar 或 PC P/native_history_stream_v1.tar，展开目录 A/native_v1|两包均为 2661324800 字节，SHA-256 为 `83db559aaeb1…`。描述符为 A/entry 与 A/entry_s08 下的 scenario_descriptor_set.pb|5858 个历史件解压摘要已核。传输后按名册复核。PC 旧 native_history_v1.tar 不完整，不用。[C02][C03][C15]|
|K31|历史特征、上下文及动作特征|读取线|从 HIST 在 241 CPU 重算，与读取、拟合同机。正式输出根待定|绑定生成器、描述符、历史摘要、掩码、对象原序、速度、18 列上下文、n＋L、L 和 slot/31。每颗几何取该颗 S0 与 pose|PC 可先试生成器。进入读取的表须由 241 生成，或与其逐位相同。直接使用 241 产物无需跨机比对。不可沿用旧十四槽特征。[C01][C05][C10][C11]|
|FOLD|场景折和最终次序|读取线|V/cl279_port/FOLDS_WOMD.csv 仅作旧参照|按 D8 对 ID 加盐 SHA 模五重算，核三颗顺序、折、动作与共用抽次|最终资格在获准 T1 内形成。[C05][C11][C12]|
|SOURCE|转换来源、SDC 定位、注释及解码环境|获授权的来源管理方|241 历史 V 和 CL436 既有定位记录仅作线索|核场景及注释摘要、proto、轨迹计数及 SDC 唯一性|仍须核现场和新签发身份，旧授权不沿用。[C05][C12][N01]|
|GATE|S0、CV、有效掩码、场景配对|读取线|主库、历史及获准 T1 内 raw21–50|CV 取历史末两有效点，缺两点不可用。全三十帧有效后，场景等权共用前 2000 抽，原生减 CV 按 E5 的配对区间上端严格小于零|实际门值未产生，保留支持数与小格处置。[C05][C10][C11]|
|TRAIN|同模型同颗训练 SDC 校正及 12b 统计|训练侧|有效位置待交|核训练身份、切点、十层支持与中位数，训练统计另绑摘要|W3 及依赖项待定，不以 C-eval 或零表补位，不阻断 W4、W2、E9。[C05][C10][C11]|
|AUX|同输入复测、原输入第二轮、顺序与边界对照、供体和投影|预测线与读取线|三库已有 O，每颗 148468 行。其余用原 S0、D、R、历史和 T1 内存|第二轮用原输入，供体复用同一抽，投影按 S6 独立重抽|同输入复测另核，不能拿顺序对照或 S0 抽取代替。噪声和曲线另列。[C01][C04][C10][C11][C12]|
|BIND|根、软件、正式配置、控制器及预算|读取线准备、统筹核、负责人签|241 的接收根与运行根待定|按 E8 复核主账与三颗回执、来源、依赖、资源及 K6 证据|合成验收范围见 CL1114。真实输入接入、全规模正对照、访问安排及放行待办。[C01][C10][C11][C12]|
|MOVE|历史包与三颗无标签抽取件|传输方按后续派发制作，读取线接收核验|抽取件仅落 133 的 /mnt/p5plus，避开系统盘。241 接收根、格式及路线待定|写前复核磁盘。按旧方案净载荷每颗 9676711982 字节，三颗 29030135946 字节，另计历史、清单和临时空间|源端先核完整六十帧、分数及物理键，若采用前三十帧派生布局须先确认用途和批准格式。接收端核散列、范围和可逆动作序号。未传输。[C01][C02][C03][C05][N01]|

### 三颗主账 SHA-256

带省略号的摘要仅作定位。完整值按 C13 至 C18 对应事实表原行绑定。r2 第 17–19、33–35 行改用逐行引用，第 23 行直接引 E5 口径。保留原检查回执。[C03][C11][N01]

|种子|predictions.sqlite|receipt.json|签收依据|
|---|---|---|---|
|20261006|`c28be9c0ce3b…`|`431aca2358d1e7c40bbf2a75e09708495854b0070109ce17b72d9c2bd76ac516`|cl1092_readback06_final_01.txt 与 CL1093 [C01][C02][C03][C06][C16]|
|20261007|`a11df3c004a4…`|`a3034e32c9c2bc92cbe66dff6c60f97870933d4d62dff0228de23d1907ce8aa5`|cl1092_readback07_final_01.txt 与 CL1093 [C01][C02][C03][C07][C17]|
|20261008|`bc85b9a33128…`|`7184f55a888f519130af615fc88fd8de041e31533948fe82ab560eb29c40a1dd`|readback08_final_01.txt 与 CL1125 [C01][C02][C03][C08][C18]|

每库 28961202176 字节、3299254 行。写后读回只覆盖首窗，CL1118 另逐行核全表身份列，三颗均无不符。全表坐标和分数仍待核，戊段无标签 S0 核验只覆盖 S0。正式绑定前按原件复核，不以本清单替代。[C01][C02][C04][C05][N01]

SUPERSEDED-OK INPUTS_E7_DENSE.md 本版更新原清单的收件状态，保留原件供比对。

```claims
C01 | sha | T5\cl1125_gate_densetnt_inputs_and_k31_feature_table\GATE_CL1125_DENSETNT_INPUTS_AND_K31_FEATURE_TABLE.md | aa1f10ed6475c4e16026306742c00e54bbc40b4eddd41a079af0af93bfdae4a1
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\DELIVERY_CL1118_A_DENSETNT_INPUTS_20261213.md | e8e254020d54166381a4282475c4c64efebe5df9fb27514f243525dfe3609509
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\FACTS_CL1118_r2.tsv | 5832f19daa313c02c5951832237bfe1c0ef6cc197900dc6b00f38ee4e7f48ed9
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\outputs\CHECK_CL1118_01.txt | 4f2cfe93fc0d084d06d1349203e8ba00439cce4266e91cf5219f0938afeddadc
C05 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\INPUTS_E7_DENSE.md | 481acc0d0e313f3024b475727eaae21358622aa96e34302de605383079c0aa56
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\receipts\receipt_20261006.json | 431aca2358d1e7c40bbf2a75e09708495854b0070109ce17b72d9c2bd76ac516
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\receipts\receipt_20261007.json | a3034e32c9c2bc92cbe66dff6c60f97870933d4d62dff0228de23d1907ce8aa5
C08 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\receipts\receipt_20261008.json | 7184f55a888f519130af615fc88fd8de041e31533948fe82ab560eb29c40a1dd
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\receipts\run_ledger_08_root.sh | a3ee0ecddba5dd8b0cf37a18779bdc90aa25f86c9ec2243dcf78cddf054505ba
C10 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\REPORT_CL1114_H_r3.md | c61d6a42658ef94e04cfd8fcd8542807189ca9869632d22877347c8506d8b9e1
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\R1_READER_SPEC_R3_FROZEN.md | 90ad43223f3cf6929a3a87b98578a967018438bb89a9c2fcecddb95f0001b166
C13 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\FACTS_CL1118_r2.tsv | 55 | contains "7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90"
C14 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\FACTS_CL1118_r2.tsv | 78 | contains "ae4127bfed3b81f47ea854a3d04efeae5c83fdc7f4dcc147f2329000dd9b7d7d"
C15 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\FACTS_CL1118_r2.tsv | 71 | contains "83db559aaeb17960ea9e345d8c14c1fd52449a1a7119bb7d71e3578bd71aa794"
C16 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\FACTS_CL1118_r2.tsv | 5 | contains "c28be9c0ce3b030803e20df78c6ee60798a295bfacbd474d8e2e9a3db423365c"
C17 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\FACTS_CL1118_r2.tsv | 22 | contains "a11df3c004a45436ba30865ada35413cbe11c6093ec79682e50a6827457c7ade"
C18 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\FACTS_CL1118_r2.tsv | 39 | contains "bc85b9a331288bc4614478c926fbe01c136061689629c15e15624147cc28f82b"
N01 | nocode | 状态边界、后续责任和待报告项目，不授权任何运行。
```
