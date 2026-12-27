# 科研（11）｜NDPNet 首颗独立接入的本机验收计划 [C501][C502]

Tier 1 - 用受查行同时构造顺序与预期会让错行通过。只验本机受托接口，原签收、身份和折程序仍须外部认证 [C480][C501][C507]。
Action: none

## 第 0 步 [C501][C502][C504]

原派发及回执的存在、原摘要、填时后摘要及末行 PASS 已核。核本单所列 14 件，含原交班及原列交接的相邻文证。已存装配表的三件软件摘要与点名版本相同。首颗仍缺具名独立签收，候选写出代码只供理解字段。未见本单理由与既有证据矛盾。原错调继续停止 [C463][C480][C481][C504][C506][C13098][C13119][C13120]。

## 两行验收计划 [C501][C507][C508]

本目录为 T5 下 cl1329_keyan11/b2_1226/pc_ndp_first_binding_1227。核对脚本仅加载本次候选的核符字节，受托服务、原序列、折函数、两个旧摘要函数及读取器均为内存替身。生成 5858 个互异键，五折只用造数映射。原入口二元组另用手写字节拼接复核。预期按下表及 C508 各项固定，运行前先记本页摘要。实际签名、原函数、部署和真实数据均不在试验内 [C13004][C13044][C13098][C507][C508]。

| 性质 [C501] | 本目录脚本及 SHA-256 [C508] | 来源与必须通过 [C501] | 单字段必须拒及观察位置 [C508] |
|---|---|---|---|
| 一、批准和独立签收先于同颗行 [C501] | synthetic_ndp01.py 228e3a5f949ee7a13bea45d1be05545a7e2cafbaccdbc1e6befaed51ec589dbb [C508] | 按派发第 9 行与原写出第 327–350、397–415 行。仅有已验种子摘要且明确准许从 rows 取行摘要时，依次只取种子与行各一次，复用相同 bytes。原已有行摘要时还须相等 [C13098][C13044][C507] | 只改独立端 writer_sha，预期 release，读取列表为空。其余身份、配置、来源、缺项和种子内字段分案记录。只改行字节时已取行一次，须报 row-bytes 且不返回缓冲 [C508] |
| 二、独立原序逐键验折 [C501] | synthetic_ndp01.py 228e3a5f949ee7a13bea45d1be05545a7e2cafbaccdbc1e6befaed51ec589dbb [C508] | 派发第 10 行、原表第 619–636 行和入口第 16–17、101–108 行。两种批准方式均应返回独立键、折与紧凑 ASCII 加末换行的配对摘要，另核三个摘要语义不混用 [C13004][C13044][C13098][C507] | 仅改首行 fold，外包装和行自算配对摘要随合成行同步，原序与独立折不动。自核相符仍须报 row-fold。仅改首行 id 须报 row-order。另核同集合换序、缺尾、折类型及已给摘要错位 [C508] |

## 前提与记录 [C504][C506][C508]

第一行前提为 C463、C480、C501、C506、C13098、C13117、C13152。第二行前提为 C501、C506、C13004、C13044、C13098。两行共用 C507、C508。C509 是未应用的入口差异。旧验收和原抽样不执行。编辑差异时前缀同时命中摘要行和编号行，首次编辑器取空匹配，按纪律 E 留存 C510 至 C517，仅修编辑器一次，不改本计划或候选 [C501][C506][C507][C508][C509][C511][C513][C514][C516][C517]。

原始输出预定为 records/synthetic_ndp01.txt。第零步和出处核对工具为 C503、C505。C518 在首次输出后按本会话生成命令扫描及前提底单，随交接页交全。C519 调原文证工具按文末绑定读取。无服务器命令或新现场权限 [C501][C503][C505][C518][C519][C520][C521][N01]。

```claims
C13004 | sha | T5\cl1329_keyan11\b2_1226\b2_item4_03.py | 890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30
C13044 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\run_fb.py | e127c288f2db1c9c29be3c7f638d1b7121042d04d409def19df600625e412579
C13098 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 267040b9982aa3a2ed48eb5225f96023666e97c41abd241f13a9a7b59d922d6e
C13117 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\records\column_checklist.json | 9a59a6feb219bcf356579d63623835027cc3343d214f37d75a72df52c8a8b160
C13119 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\FALLBACK_COLUMNS_HANDOFF_20261226.md | 7bf6445eae0e9946925370f1f0950eca45cb212d729bfe9849a7dd870025dd22
C13120 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\CLAIMS_FALLBACK_COLUMNS_HANDOFF_20261226.txt | b6b4ab10bfe2c4a1fb35a5757be04e6208ae675406c908f0a1100885a76c2574
C13152 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_same_windows_1226\columns.py | c225a753c9062980b575fd9a45f5b1a1dde5dea8d08fff480291b34b9f94f976
C201 | sha | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_FALLBACK_TABLE_20261226_SUPP02_READING_FIX.md | a19d4276d330ae8247f7c02fdafbda2453ddba6b05bc1627d86b4585e09de910
C216 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_folds_1226\fallback.py | 409c80c2bed8eb4f3b515158e57a6a420f689c0f1e2babeda045c7b583dbc046
C225 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_folds_1226\CHECKLIST_FOLD_TOTALS_PC_20261226.md | 69d6919d02eae9a3e71691c13e056e535c6c1c0ae39f9c70ed34d911f4de753e
C337 | sha | T5\cl_mainline_coord_resume_20261226\takeover\QUEUE_FALLBACK_SUPP02_20261226.md | 97e10e9848e224470c104097d1074736e6dae9c766bf7435ede5942959a9cb72
C463 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_custody_1227\records\assembly_and_admin01.json | 1ded0fdfb46d7a97b904448859d48045d5f26a5fd2d59e2f5e963d28ce2fcfc1
C480 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_custody_1227\HANDOFF_CUSTODY_PC_20261227.md | c64b245ad5f1bc61af86e673df630cb70f268285e68d2ecd02305dd47a119769
C481 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_custody_1227\CLAIMS_HANDOFF_CUSTODY_PC_20261227.txt | f96e137f52463518117e43833dcfba41262bf57c5b570eba4d715921418ff37d
C501 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_NDP_FIRST_BINDING_PC_20261227.md | 20dd18416efa7cd12e81b108c5fd5ad0745f79500e36504f0c84a8dc24fc0560
C502 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_NDP_FIRST_BINDING_PC_20261227.txt | 467c938f56000bf3a449d9554b5e74ff4fb3ddbd5119a832e4adbd038fa14777
C503 | sha | T5\cl1329_keyan11\b2_1226\pc_ndp_first_binding_1227\zero_ndp01.py | d113ab4c32aefd385812f6431b20c0b186d536b20a64046162a386651886db78
C504 | sha | T5\cl1329_keyan11\b2_1226\pc_ndp_first_binding_1227\records\zero_ndp01.txt | 5b0c3ccebf50892ede3aa6ca39a17dc1905b7c1a1d11dbdb860c75c0c70e9333
C505 | sha | T5\cl1329_keyan11\b2_1226\pc_ndp_first_binding_1227\sources_ndp01.py | f8492645b044794053db7421f467b3c95c8b5b20370986aa94b89d8e90eeb883
C506 | sha | T5\cl1329_keyan11\b2_1226\pc_ndp_first_binding_1227\records\sources_ndp01.txt | 0ea676b5675186030540cb0485084292077701e2663cade4a7f2ca1458fe14bc
C507 | sha | T5\cl1329_keyan11\b2_1226\pc_ndp_first_binding_1227\bind_first.py | a4b21e4be3baf5da7cf6de9cc6f429d89649d498b08190eccd8005db58c4627a
C508 | sha | T5\cl1329_keyan11\b2_1226\pc_ndp_first_binding_1227\synthetic_ndp01.py | 228e3a5f949ee7a13bea45d1be05545a7e2cafbaccdbc1e6befaed51ec589dbb
C509 | sha | T5\cl1329_keyan11\b2_1226\pc_ndp_first_binding_1227\records\entry_delta01.diff | 7d8f7932167de189f14af94861166c53d9bf6afcc8c8269b22f303b3817a03c4
C510 | sha | T5\cl1329_keyan11\b2_1226\pc_ndp_first_binding_1227\records\edit01.js | 6add3289a92d56f45345f394a6ab323904e48d5211ead3033fd1ac243a38e0e8
C511 | sha | T5\cl1329_keyan11\b2_1226\pc_ndp_first_binding_1227\records\edit01_error.txt | 362bda9277b9eea089c4570b3be199c39abfa053dbfcf5bc0b423f5c299e25ca
C512 | sha | T5\cl1329_keyan11\b2_1226\pc_ndp_first_binding_1227\raw_editor01.py | 9dde0361bb20d8f6673fae893ed9c3a9825e191b3967f716c77a03e7fa67cf11
C513 | sha | T5\cl1329_keyan11\b2_1226\pc_ndp_first_binding_1227\records\raw_editor01.txt | fdac11e3eb25dd4e3457c0616f6efe177ab9aed7cd6f610b79360aacc29278bc
C514 | sha | T5\cl1329_keyan11\b2_1226\pc_ndp_first_binding_1227\records\edit_reason01.txt | b16efce818ea91925c60732c9829c4c4732c0345296cfdae4bcde4662ff5daa8
C515 | sha | T5\cl1329_keyan11\b2_1226\pc_ndp_first_binding_1227\records\edit02.js | 5fca24f3eb0a4cd1185b83a4bb72a28a7da6361e67e3ef58b98ba05a3ad68f81
C516 | sha | T5\cl1329_keyan11\b2_1226\pc_ndp_first_binding_1227\records\edit01_to_02.diff | 96f796bfe2c7e7f0c3d16ff70260899bbf433ad45c659c24c300ad9ae5d66016
C517 | sha | T5\cl1329_keyan11\b2_1226\pc_ndp_first_binding_1227\records\edit02_result.txt | 705312f40166767aa40624cc2a6dbcf491f99eefb8a0a78795fce3b82c16d0a0
C518 | sha | T5\cl1329_keyan11\b2_1226\pc_ndp_first_binding_1227\scan_ndp01.py | 8ad1c13beaa6879821a82f4b053c7a432b1d82d04603c0f4da1374a50f6bf657
C519 | sha | T5\cl1329_keyan11\b2_1226\pc_ndp_first_binding_1227\v6_ndp01.py | 6471ea7729c5b80451c2499c4b10e3b95006103e27642958be7d21025aae3e7c
C520 | sha | T5\cl958_reviewer_tools_v6\r3\commit_gate.py | 784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb
C521 | sha | T5\cl958_reviewer_tools_v6\r3\review_rules.py | 1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505
N01 | nocode | 仅本岗本机人工判断、范围及待核项，不声称现场已核。
```
