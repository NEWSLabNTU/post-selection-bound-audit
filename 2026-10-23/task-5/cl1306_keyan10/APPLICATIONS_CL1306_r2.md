# CL1306 · 实际操作申请底稿与技术复核 · 分项生效 [C001]
Tier 3 - Unverified premises could invalidate a one-time decision. Preserve the record and withhold new execution.
Action: none

科研（10） · 2026-12-16 11:36 台北 · T5 / cl635_skills_release_active · v6 · research-core 与 research-analysis · 准备与既有证据 [C002][C003][C001]


以下是可核对的申请正文。只有 H0 小单现可单签。其余项目缺项见各段末尾。签署应指明最终入口和清单摘要、用途、执行主体、进程与设备、一次范围、允许的源与落点、回执及生效时点。旧许可延续，不把本件作为派发、越权试跑或附条件自动放行。[C001][C004][C005][C006]

## WF-T · 原训练自车私封 [C007][C008]

**申请**　如原 Wayformer WOMD 端不能交同源同范围合格旧封件，拟由该端在 142 原训练域按 MODELS.tsv 及 ROOTS.tsv 一次顺序遍历，使用 20261006、07、08 各自 epoch 150。仅限应用所列训练身份、H5、权重和代码，合格自车历史及地图供模型，训练未来只供同域误差计算，禁止任何评估输入。用 site.private→train_private.guarded→run_private，三模型同驻逐批依次调用。拟新根 /tmp3/thsxw_wf/womd_v1/wft_cl1306_a01，由获准私封端独占，目录 0700、三文件 0600，禁止覆盖。[C009][C010][C011][C012][C013][C014][C015][C007]

**已核来源。** CL1038 第 114–115 行旧范围不重搜。本轮补查 P1、P6、P7 的实际终检和交付清单，未定位合格旧封件或 O 生产回执，未穷尽原端私域。三份档案第 53、1、1 行的路径及权重摘要，三份 P6 清单、配置及 F 头同组互认。06 配置本机文件名虽为 DRAFT，字节符合实际 P6 清单。三份配置各有同序 100 根，17 项程序源摘要一致，三颗权重各自不同。[C008][C016][C017][C018][C019][C020][C021][C022][C023][C024][C025][C014][C026][C027]

**独立核对训练身份。** CL211 的 48,379 是转换场景数，绝不能预填为可用自车数。P2agg 逐根比 raw_identity 原摘要，P2m 与 142 的 P4 清单摘要相同，48,879 项文件、100 分片，X2 当时检查无可写件。P3 重转的身份文件会带不同绝对前缀，不拿它代替原副本。只解析原转换目录中列名的 scenario_id、sdc_id，不跟随 converted_file。P8 独立键按根与重数一致，P9 无损及 P10 实读已接收，合计 486,484 记录。历史闭合，当前可读性与只读身份还须现场证实。[C028][C029][C030][C031][C032][C033][C034][C035][C036][C037][C038][C039][C040][C013]

**运行及收货。** 候选为 SV18 第 8、16 行 GPU0 的 7g.40gb MIG，映入 cuda:0。复用原 P6 工厂及严格权重加载、float32/highest、确定性、CUBLAS_WORKSPACE_CONFIG=:4096:8，核启动及实载代码与解释器、Torch/CUDA/cuDNN、库路径、设备 UUID、实际批与进程退出。只传历史，未来占位全零。每场自车零或一，重复停。逐根记录缺自车、19/20 历史、未来前 30 帧、交叠和 CV 失效。准入后首 200 条按 128+72 留主值，四批各 50 条的额外 600 行明列在本票内，仅作原技术核对。六模态全 60 帧 xy 最大分量差须 ≤1 mm 且首选相同，之后 128 和实尾，不得再算。[C041][C042][C043][C009][C010][C044][C045]

RECORDS.npz、GATE_VALUES.json、SEALED_SHA256SUMS.txt 在同一私域，记录 e、混合误差、未来减 CV 及 ADE。按写入字节取摘要，同步与关闭，核封存回执。撤销上稿第 20 行自动开件复查建议。外返仅计数、v0 分布和 SHA，均值、比较位、逐条量及校正表均不返，原 AutoBot 的第 56 行不扩大本模型回报。异常只返固定失败状态，锁首件。[C010][C046][C007][C047][C044]

**签前缺项。** 原执行环境对应的当前原根、SDC、已接收重数和只读凭据，实际私封责任与目录，启动器对 site 私封和计次接口的现场绑定、独立技术复核及运行令。拟用三权重文件本身合计 547,978,580 B，显存须另核激活及工作区。私数组数值约不超过 48,379×3,424 B，另计组名字宽、容器和构造副本。原单轮训练 1,665 秒乘三为 1.39 卡时代理，非实测速，原卡不足即停，不借另一训练卡。[C010][C014][C015][C007][C048][C041]

## WF-O · 顺序对照和收货独立于训练 [C046][C049]

**申请**　拟由原端在 241 原同构环境、可用物理卡核准后逐颗运行 site.produce，核准独立回读时使用 site.verify。制度上独立于 WF-T，禁止真值、噪声、训练和 P7 重产。源仅限 ORDER_SOURCE.tsv 对应 P6 必需模型文件、原 action_cache 和 MODELS.tsv 对应 F 的 SEAL、账头、索引和逐窗原预测。拟按颗新建 /home/thsxw/WF_O_CL1306/种子，禁止覆盖及跨根混写。[C014][C050][C051][C052][C053][C011][C015]

**技术核对**　原入口第 209–216 行的排序序列化，配合三枚实际参照封存摘要、P6 清单和权重，复算三枚 params_sha256 全等 WW18 第 5、9、13 行。M6 的示例占位符不当证据。确认三颗共用 /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/action_cache，索引摘要见 ORDER_SOURCE。按 SEAL 所列 ledger/INDEX.json 摘要核原序，不能拿 SEAL 摘要当 INDEX 摘要。[C054][C055][C056][C057][C058][C059][C060][C025][C061][C062][C011]

**修正**　旧 order.py 第 37–55、68–83 行存在潜在拒收分支，未见实窗发生证明。新 order.py 第 21–46、85–119 行分别从占用及 F 删除身份构造预期。每颗总窗 5,858＝空＋非空，F 共 3,150,786 行，O 共 148,468 行，参照数恰等非空数。空窗保留索引，零动作、零参照。若无空窗三颗才有 17,574 对。独立回读核动作、输入、数值、逐窗偏移、目录集合和文件尾。[C046][C049][C063][C052][C053][C064][C062]

实位按 1 至 n 抽出、压紧再放末实位，末位保留。相同实际输入时 F 首批第 0 行对 O 实批第 n−1 行。列两臂真实环境、批与行、概率差、30/60 帧峰值、首选切换和两赢家间 ADE。不能把全部差值归为顺序，无新增阈值。原精度 445,404×7,226＝3,218,489,304 B 净载荷，另有键、索引和归档。原 F 同行速外推 0.182 卡时，短批和复验未测。[C052][C053][C061][C046]

**签前缺项。** 核原运行时和批次证据、当前可用物理设备、独立回读授权、落点、启动器和必要独审。历史 F 为 RTX 5090，Torch 2.11.0+cu128 身份逐颗以原头为准。08 S0 对参照的准确峰值仍未查到，不用零幅 R 补。GPU1 报错，暂不据此排实卡。任何不全锁首件。[C025][C065][C066][C067][C068][C015]

## AutoBot · H 后续与配对，两个范围分别签 [C005][C004][C069]

当前只送 H0。若获证，下一份拟请准由原两端在 241 同域一次受控使用 CL999D 原缓存、属性、三份单动作账、CL999A 三份批准复制件、CL999F a1 共同件及三颗 S 与 N6、CL253 原组合 prelabel 首选包。只做已核的 56 项布局、17 个数值绑定、23 项决策投影。禁开原盲封、留出 H5、v0L、未来或真值。先以 PC 的用途、原主体、运行号、签署和独立受理连到同一父进程，服务器记三颗进程生存期、实际载入、访问、拒绝及退出，第三名单独立核验。计次按原件许可分别记，未经授权不把不同打开合成一次。[C070][C071][C072][C073][C004][C069]

配对票另列同一存活期、另准使用三权重、GPU0 与受限接收端。两票若均批准可在同一父进程内先 H 后前向，三颗 CPU 全核通过再切卡。H 单票不得自行续开。逐窗同动作核输入字节、伙伴、批位，O 和 U 各 9,446,433 行，U 增补至多 36,729。逐层分报数值、离散首选、出手、固定选择与组合重选，原组合只存首选轨迹，不能复原原概率或模式序号。只返批准的联合汇总及非敏感回执，索引受限，不转移原件。授权、签收、峰值或进程身份不实即停。实现与待接的外层见 interface、runner 和 STATIC，未获新的实件或用卡许可。[C074][C075][C076][C072][C073][C077][C070]

## DenseTNT · 先分开两项真实用途 [C001][C078]

**B1 申请**　拟由原 118 端在子集结束、逐颗总回读和放卡后，双原 UUID 同构、同权重、严格精度、单样本。仅原无标签历史及动作表。入口 b12.b1，核原序号、原锚、窗口、姿态、对象次序和进出对象。每颗按 5,858 窗、S0 5,858、D 148,468、R 2,996,460、O 148,468。原序六路 raw21–80 世界坐标、六个对数分数及原首最大，逐项不归一化。每行 4+1+5,760+48+32＝5,845 B，每窗独占最终件并同步，独立 stream.b1_close 重建动作身份、全读核摘要与末尾。拟新私根 /home/thsxw/dense_B1_cl1306 和 /mnt/renegade/thsxw/dense_B1_cl1306。[C079][C080][C081][C082][C083][C084][C085][C086][C087]

**容量申请**　按实际可用与配额较小者逐盘，整窗分配不跟随负载分卡。原作业在 / 开片前检查 30 GB，训练在 /mnt/renegade 启动及根间 20/15 GB。建议规划时 / 保留 30、第二盘保留 15，先在 B2 启动时满足 20。每盘另暂计 0.512 GB 清单与临时件，按 4 KiB 块的最大圆整损失，第二盘预留 B2 净载荷及另 0.25 GB。以上为规划，非科学线。已有文件只在实余量中扣一次。[C088][C089][C090][C078]

若放卡后一次容得下，优先三颗一批。否则先核准 06、07 一批，保持 GPU 分配及环境，08 以当时的实余量另核一批。两时点两颗分别余约 4.066、5.911 GB，未核实际块、配额、索引峰值和可达整窗分割。08 无空间则等待，不删旧件。不以首两颗代替三颗科学范围。B1 约 28.009 卡时，前两颗等量外推 18.67 卡时。[C091][C092][C078][C084][C086][C087][C093]

**B2 申请**　独立于 B1 访问，拟在同构 118 原训练域新私根 /mnt/renegade/thsxw/cl1148_ctrain/dense_B2_cl1306，原 100 根、逐颗 36,854 条训练 SDC，按 b12.b2_forward 与 stream.B2 独占写预测。沿用原训练包读者，原包本身含训练字段，须明确授权，前向输入剥离未来。按相同记录宽度保留全六路，三颗 646,234,890 B。另限训练校正进程按键顺序读取一次，b2_table 按 raw20 朝向转首选前 30 帧，核配对，selected 且 v0≥0.5，九切点同值入高层，十层各不少于五条，逐帧分量中位数。train_check 独算须在获批同域用同流分支核对，绝无占位表。约 0.389 卡时。[C094][C095][C096][C090][C084][C086][C097][C093]

同次装载前、加载后、实际调用、结束与外层退出逐进程绑定。缺当前盘量、原启动器与新模块适配、训练域授权、许可根、环境实证、核验人和独算容差。B3 另签单独流出，每路截前 30 帧，三颗 29,030,135,946 B，原分数字节照录，118 不做转运副本。B4 读取改绑、B5 切源与正式读分开，旧源和 CL1205 保留。[C098][C099][C084][C085][C100][C097][C101][C083][C102][C004]

SUPERSEDED-OK order.py WF-O 的实际算法候选，order_origin.py 仅提供缓存及模型身份常量，二者同属本版。[C052][C050]
SUPERSEDED-OK obs118.txt 保留较早时点用于量化容量波动，用 obs118z.txt 判断较新现场。[C091][C092]

## 现在需要负责人决定的事项 [C001]

只按已交的 H0 小单决定最小元数据核验。这里的各项实件、生产与读取尚不能凭稿启动。科学口径及已批分工均不重签。[C005][C006][C004]

## 原件定位

代号对应下列本机原件，行号从 1 起。表内脚本名为同目录候选，待签事项均未执行。

OB00 [C001]　H91 [C002]　H92 [C003]　AA00 [C004]　OB48 [C005]　OB49 [C006]　WT10 [C007]　CC22 [C008]　OB38 [C009]　OB39 [C010]　OB42 [C011]　OB43 [C012]　OB44 [C013]　OB45 [C014]　OB70 [C015]　OB20 [C016]　OB31 [C017]　OB22 [C018]　OB17 [C019]　OB18 [C020]　OB19 [C021]　OB29 [C022]　OB30 [C023]　OB28 [C024]　WW18 [C025]　OB47 [C026]　OB99 [C027]　OB26 [C028]　OB27 [C029]　OB12 [C030]　OB13 [C031]　CC07 [C032]　CC06 [C033]　CC01 [C034]　OB14 [C035]　WT07 [C036]　OB15 [C037]　OB16 [C038]　OB05 [C039]　OB06 [C040]　SV18 [C041]　WW52 [C042]　OB23 [C043]　WW48 [C044]　WW57 [C045]　WT11 [C046]　CC20 [C047]　WW11 [C048]　CC32 [C049]　CC15 [C050]　CC16 [C051]　OB40 [C052]　OB41 [C053]　OB24 [C054]　CC12 [C055]　CC13 [C056]　CC14 [C057]　CC23 [C058]　CC24 [C059]　CC17 [C060]　WW49 [C061]　WW25 [C062]　OB02 [C063]　OB46 [C064]　OB09 [C065]　OB04 [C066]　OB69 [C067]　SV11 [C068]　HH40 [C069]　AX13 [C070]　HH36 [C071]　OB61 [C072]　OB62 [C073]　OB58 [C074]　OB59 [C075]　OB60 [C076]　OB98 [C077]　CC27 [C078]　DD01 [C079]　DD09 [C080]　DD04 [C081]　N02 [C082]　OB81 [C083]　OB87 [C084]　OB88 [C085]　OB90 [C086]　OB92 [C087]　DD02 [C088]　DD17 [C089]　DD11 [C090]　SV07 [C091]　SV17 [C092]　CC30 [C093]　DD05 [C094]　DD06 [C095]　DD10 [C096]　OB91 [C097]　J90 [C098]　DD19 [C099]　OB89 [C100]　DD12 [C101]　OB86 [C102]

```claims
C001 | sha | T5\cl1306_keyan10\OWNER_CL1306.txt | d2bc7fd4f260e4e8642fd81dfec5efe10a003cdb58183c6545b4b19576cfa9b3
C002 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C003 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C004 | sha | T5\cl1304_keyan10_execution\OWNER_CL1304.txt | c1f7ee07c66cd4b597ce2235e91a1acd01cb8334a6d58d97e2baf4511af026c3
C005 | sha | T5\cl1306_keyan10\SIGN_H0_CL1306.md | eb8b49d2f49cb055926d58878dc924c95f326705920fa0ddcab4261ea7f8ae62
C006 | sha | T5\cl1306_keyan10\CLAIMS_SIGN_H0_CL1306.txt | f8f4ff11a001ba6ad7bc6ed8f12901f5a9eb385554cc32467304019fb0ecfcd5
C007 | sha | T5\cl1304_keyan10_execution\wayformer\SIGN_WF_TRAIN_CL1304_r2.md | 10d8ffe1548f24f7c3cbe124261565ce49fab0a919edf5bffcf1bb33f152fc32
C008 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1038_MAINLINE_FIRST_REHEARSED_R2_20261212.md | 73fb0ab30c216f1d025804b34d926dad26f71957841383b7a23187623ff441cd
C009 | sha | T5\cl1306_keyan10\wayformer\binding.py | 3da305fc6688ae44743d6dc8e7df0d463946ca5a256c5ccca02dda025e0f0869
C010 | sha | T5\cl1306_keyan10\wayformer\train_private.py | 81c75e5cd50ad2a2191488445f699fa62ebf70d65a34836c88adf54eb0ccbcae
C011 | sha | T5\cl1306_keyan10\wayformer\sources.py | dea69976e81e7b6943e8fbab3077660e52d2d6cf87cc91e2586f8260b0b5facf
C012 | sha | T5\cl1306_keyan10\wayformer\facts.py | a0b30130aa5468dd23d26ff4bfa72b44c7a5ade2945a06753f3de006b7436f23
C013 | sha | T5\cl1306_keyan10\wayformer\ROOTS.tsv | f954732f842c03020f597de55f0e030416f050ce681bb1d969aec5d1c5b06be9
C014 | sha | T5\cl1306_keyan10\wayformer\MODELS.tsv | 9456d69a76c44c7755af2f802ea2a7e5bd754625966face539bd0c2292c4fadd
C015 | sha | T5\cl1306_keyan10\wayformer\site.py | f476b1d8d33f15a2a0c48527260bfe8aa689fe40bb1058c4ad3805eff204da57
C016 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\STATUS_142_console.txt | 8ea7620392c86ca9b0e9eec3be1dd58773b7f199b87155609db7170d1f1277e1
C017 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\P1_S07_console_1.txt | 51a6a6a69768d24492b6a8825af7a9083d81046b9f56ad1caf530a5cedc1e011
C018 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\wait_p6_s08\terminal.txt | 96e6b4a31cac377e1e5082c4d248c5e174185ae0ac301c0d934ec765b0d668d7
C019 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\p6_s06\MANIFEST.json | 56d8bcb47ffbc3497d7bf01e5519d8cd15993c5774a3e7675772b4611b42a122
C020 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\p6_s07\MANIFEST.json | d087f542228786ec213c7b3927be003af102f077f1428df251c1e2a99152325d
C021 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\p6_s08\MANIFEST.json | 8d2a5e3b8810ec4928b9b4b875f90de07b4b5bf529e72f0709abc1c0072dadfc
C022 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\dot_cl992_t1_20261208\DRAFT_womd-s20261006-v1_with_womd_application.json | 23f46c40749d08c70c0a89b54c987c207cb3569924548a421114a18a56a5a86f
C023 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\seed08_prep_20261211\extracted\launch_s07_formal_142_20261210.CONFIG.json | 6a2fa28e5c4e3ab29c1e7faebe5d468682142cada239cc46a0484813b7ce0460
C024 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\seed08_prep_20261211\set\womd-s20261008-v1-application-corrected.json | c6b369b613ac4ad82cb5373315a0139184f34aa1e8e21e5adf226a3933cacfcd
C025 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9416_10.4.42.241\stdout.txt | 7e50556b196548509231d077732982633f3ccd9e0cacf311ac1e8ca17e2d9d8c
C026 | sha | T5\cl1306_keyan10\work\bind6.py | 52156e28c92ba94169f3ef82cf658f44eebb29da99f7e91710fce600a5966653
C027 | sha | T5\cl1306_keyan10\work\static6.py | 735b61aa97eeb941055d9369359741f5fcab99d0f7c251f9707944eaa7a9923d
C028 | sha | T5\cl211_womd_train_repilot\final_aggregate.json | 02fd9f3cbcaf56f8e2f524eda5786e164ea0585b1ac4db5924a48b0d677aa6e2
C029 | sha | T5\cl202_womd_train_shards\TRAIN_SHARDS_v1.txt | 1965287ebc2bd2bc05165b6cf4f150ea69f9372d00c82681a53a9c1363e169b4
C030 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\scripts\s3_convert_00008.py | baeb535b7203417db6a9a599c64b490b99cf1f0c929541e307a8e94c497209b6
C031 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3checks_r4a.py | 81821e4bc718e70d830e64a724c4388be383f2cdd0ece425b158a6f9967dad74
C032 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\STEP2_241_RESULT_6154.txt | d73064cfeed642abc679fdadafdaa4f3424ee0821c02464930621c78beaa9d56
C033 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2299_10.2.15.142\stdout.txt | ec2f39b90830044233bbfa1b384e071edcf6c06b069a0872ccfc1d4ac78371a1
C034 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\REPORT_CL992_S3_PHASE_B_STEPS_3_5.md | 81e3cbbf60f301bb67a39cb0c3d259ed8a21a40ced15441ba4b0d66ddbeb9eba
C035 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\REPORT_CL992_S3_PHASE_A.md | a2f0ee9d7093bcdbfa047fdb6e3c3117d6009e395e4795a9c21b10ecc4d7fd36
C036 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_paths_wf.py | 7afe3883dc88fd2bfa40b91df7557300b79a9b96abcd6cdb5b6c10f729affa3b
C037 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\REPORT_CL992_S3_PHASE_B_STEPS_6_8.md | e526f724f52861926b268af9ca8e15640bfa3eec2f881ef18bc578ca0d7926f7
C038 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\REPORT_CL992_S3_PHASE_B_P10.md | 6b00b536712726fcf7743c8e1543edf52652cd7f3e3388e5937afba07f5be69a
C039 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\root_record\ROOT_RECORD_WOMD_LZF_v2.json | 7ae5385b62eda772748e4eb21315edbbf546c1d257528d4b4f779187fbe2c350
C040 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\root_record\ACCEPTANCE_BASIS_v2.txt | a240c5bc3144407f9cf1191be371ec1e6b180c1252549a70a2ee2315f58f6bb1
C041 | sha | T5\cl1306_keyan10\work\obs142z.txt | 46be9328d551352763c67bd22077db76875da0feb41df71362f227f434eef486
C042 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\wfledger\adapter.py | 21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a
C043 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\ref_xy30.py | e5e30cf44a05cec987a11a800134f5578d23ff79d4e648e344c68ca64d3b7393
C044 | sha | T5\cl268_womd_training_ego_bias\SPEC_CL268_v1_1.md | c887c1f8ce6ae3a358327af82cf5fadf2a7a887e1ac3a6bc3948ad8d28c7f3cc
C045 | sha | T5\cl254_training_split_bias\code\cl254_core.py | e1457b229ba90e058362e79421c04207270e4c36fcec9d8fe7c874f270171ec0
C046 | sha | T5\cl1305_keyan10_mainlines\wayformer\FIRST_CL1305.md | 42820f28bcaa61d96569319788de1712b17685f0fed7538d3dd075b12bdfef95
C047 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C048 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1038_MAINLINE_FIRST_REHEARSED_R2_20261212.md | 73fb0ab30c216f1d025804b34d926dad26f71957841383b7a23187623ff441cd
C049 | sha | T5\cl1305_keyan10_mainlines\wayformer\order.py | d9831c526f61ca57d68455987a17695f805a6076e39ab2ff062fd99d86fdfe02
C050 | sha | T5\cl1306_keyan10\wayformer\order_origin.py | 896c634d259e2fc41e96587e5601e5ba8090c023a57a8af27c123a1290acc133
C051 | sha | T5\cl1306_keyan10\wayformer\ORDER_SOURCE.tsv | d70549d03c662e7483caaf730957dec5cb5897713aea9941d77d3269e19d5bce
C052 | sha | T5\cl1306_keyan10\wayformer\order.py | 6bb831479004d28767e19d98f6d7a6b0fbfa13a2e01792557db7a71b0b048b4c
C053 | sha | T5\cl1306_keyan10\wayformer\archive.py | a2b975de1e48b106cfb5c71ef8edec6de3abf50c53dad2094a53e4aa40f31c35
C054 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\RELEASE_P7_S06_LATER_from_241.json | 31429a339c74a81c50b648ff48cc02fd06c95e8e80c3a91ed6aa7701424f7a5f
C055 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\M6_2\new\RELEASE_P7_S07_MAIN.json | 5d52e5c9846628399455852c83f63ac4c674414667fd6dcf022714a353ed9f21
C056 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1204_final\check_m6\new\RELEASE_P7_S08_MAIN.json | a9261c76043ca26490cdecbd313c99389171372b6357fa1dc4e5d28db85f84be
C057 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\waiter.py | 62bdb63a13bf573dbb77aed633a79ac496a4d9a007f25f692406ee4da1c9d06c
C058 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1038\make_main_release.py | 3d76d496af28dc76c54338d9e4e97d196029b9c88b2692c0a2584e62ad44170f
C059 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1162_home\make_main_release.py | 1ed667a7a86634c6f3dac2241d2f256cddf39bec9b65f0d1c110aa7ceb180b80
C060 | sha | T5\cl1306_keyan10\work\actions6.py | f44aaac4636b3d38b0e5ef3ff0a89ef6e9191eabfc8a3fd205ba21eb38db7373
C061 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\action_ledger.py | d46f53970b7158bdbadc3b3b8026f8ce6948fe63c1cd33aef6d10cf50905a001
C062 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\wfledger\ledger.py | 8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a
C063 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\wfledger\history.py | 14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f
C064 | sha | T5\cl1306_keyan10\wayformer\CHANGES.diff | 6f12d79ed2cc975f4d6a218c0a901b68fa9e3bb580509228065fe6e4b17b7223
C065 | sha | T5\cl1305_keyan10_mainlines\SUMMARY_CL1305.md | 4c3b869fae5dd8d089dc6ba00ec0f69322c74e41dbbfdf7dfc5a9c8acc90c5eb
C066 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9490_10.4.42.241\stderr.txt | 6c2c26cf6cf669b78a718a3d8cb00a0407efc3eb1999954cf4804aebe845d039
C067 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9492_10.4.42.241\stderr.txt | 6c2c26cf6cf669b78a718a3d8cb00a0407efc3eb1999954cf4804aebe845d039
C068 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9492_10.4.42.241\stdout.txt | b4d84bfbcd957534f21cfe3e4524dae1c0e99b366076999b524dc95e91729077
C069 | sha | T5\cl1304_keyan10_execution\auto\SIGN_H_CL1304.md | be67de1f7cf4c5ff0a0a70cb316963d6577745562eccfab7737b6ab21354c35e
C070 | sha | T5\cl1305_keyan10_mainlines\auto\PAIR_CL1305.md | facb5a63efec9e6271f2bac3f7a5961d444c1f23669f7433bdb870cb609ab285
C071 | sha | T5\cl1304_keyan10_execution\auto\H_TRACE.tsv | 463c5e8d1cd7bef150cdc6a94fde9f9c212ee3ab4a020555e44fd1891902b3e3
C072 | sha | T5\cl1306_keyan10\auto\core\interface.py | 1a7ef5af1a037d25d132617032b2e636589695794ea42d41474ca1dcd33e7914
C073 | sha | T5\cl1306_keyan10\auto\core\runner.py | ce60e73feee289b3b897364112d44d19632638781c128da44299f93e57776483
C074 | sha | T5\cl1306_keyan10\auto\core\pair.py | d8d843b70522f490390bbed6533b92a73e51194730be493dabfd0f447413a947
C075 | sha | T5\cl1306_keyan10\auto\core\policy.py | 23a5ba8b5836c7152aa1700a0ed5150cfb944efdc8da90c59795b6995219def3
C076 | sha | T5\cl1306_keyan10\auto\core\resident.py | c363960e852e81cf78fa2db81b6ebf80bc8260614e17cdec1f208a0ea6e16bee
C077 | sha | T5\cl1306_keyan10\STATIC.tsv | e688bbad727208c6b0e4a1bf0966af30efd50cfc1346856f187c6290e5b0c0b4
C078 | sha | T5\cl1306_keyan10\dense\SPACE.tsv | b37b118dddfa4cacb13b5e2a60710fd7f436a1fdb2f4afc0b0a8675c3524b7f7
C079 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r4.py | b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461
C080 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\ref_s7\entry\shared_actions.py | 36419fc0410243d129e1d4e4256e21ac088d70d78f62f9b28cf83f298ec7ab1a
C081 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\entry_s08\predict_ledger_133.py | cbe4d07fa950cd9380ffe7bf433b13ca09460630f70c2c9b771e256a80e4bf9e
C082 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C083 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1152_pc\ERRATUM_CL1152_R9_DENSE_SCORES.md | 7abf6f9cf7c07a1e4d7131c5962858ffa4da28ac191f391ef80aa593ee987fb7
C084 | sha | T5\cl1306_keyan10\dense\b12.py | 59eb53abe962325a50030da6e7c115206bbe2c078513480cec9127c3716b08e9
C085 | sha | T5\cl1306_keyan10\dense\b3.py | bbbc584f310ec84c2f025b97e9f5d1b8d4a40c9bb3b30f402e211c5a734d0878
C086 | sha | T5\cl1306_keyan10\dense\stream.py | d62f44af4ae979e129f93975d45523364a1d1f66a58995907a180e4d7a50d666
C087 | sha | T5\cl1306_keyan10\dense\storage.py | 6e2fa831e03899bc2ac5ee53cb49c222f12d961cf3cc83685a300a9f6cd536c8
C088 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\code\main_job.sh | 0854e94803d1f47e2fb4ce50a56b2c6bc7337b6cd2f32242b970068274e9344a
C089 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\subset_job.sh | 73736ba86c7a82c43581a0dbf1995add45b0ee1b88161884cfcc0a5ba2443c9a
C090 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\ctrain_lib.py | 652321ca8b28c704efa1c0727c11e5cffae1ef08a19c9f9864ca0ef3d1472129
C091 | sha | T5\cl1306_keyan10\work\obs118.txt | a88a06e0f176a6e653cbd7c92e925b6bacbe1a9f0eecee37b397ca4a08900b47
C092 | sha | T5\cl1306_keyan10\work\obs118z.txt | 8e7521f92fbcf0197b98de6550c382a14fa539371ed5e6d5bff55ba0f3f944e2
C093 | sha | T5\cl1305_keyan10_mainlines\site\OPERATIONS_CL1305_r2.md | 4859eab674aca7db0b0e74ed8e491c5389d8ebbad77c0b81d5394f696d134055
C094 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\forward_train.py | 87a9f35515f90d329f48018acefa498823dbee174941bfb44decfb4079989810
C095 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\build_table.py | 82d910bb632a093a83440454d69e32e4cc6059a0f74e76ca2f21f46d45b7cbd2
C096 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code_06\dense_input.py | 96b3cd0c250e474e04c26c405763ebdd333c1f0a6a3f02bf809913df484deb11
C097 | sha | T5\cl1306_keyan10\dense\train_check.py | 85ec9e535cdc4fe318f720c168015c99970d9e51f20e3c1474d474968299a2b2
C098 | sha | T5\cl1303_keyan10_mainlines\womd\preflight.py | 4ff4ef06af998fcfa4197a35068f155041cf463b098738b35669069500c1d626
C099 | sha | T5\cl1205_dense_noise_118_conditional_ruling\RULING_CL1205_DENSE118_OWNER_CONDITIONS.md | 6b143d7d9eb0cbc82a2cfb2dca6ebde1e98fa0da1937a070ce7b7e603d72fe4d
C100 | sha | T5\cl1306_keyan10\dense\receive.py | 853657b23a442e9c8e44accf237057177c944f708aad89343103764a6a77c649
C101 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\R9_RECEIVING_FORMAT_r2.md | f8077739a13f0494b68f1b96357bae2964afe1ae8af4afa145df0633ec584213
C102 | sha | T5\cl1155_supp01_cl1153_densetnt_scores_are_log_scores\SUPP01_CL1153_DENSETNT_SCORES_ARE_LOG_SCORES.md | 28efcfa13a83dceda021bb6851ecdde9be5fcaab697d29734e60cb4a1d1cae3f
```
