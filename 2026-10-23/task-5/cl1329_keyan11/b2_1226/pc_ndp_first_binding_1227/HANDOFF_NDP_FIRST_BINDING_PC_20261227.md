# 科研（11）｜NDPNet 首颗受托接口及尚缺的原签收 [C501][C480]

Tier 1 - 自造材料已核到读前拒绝及逐键独核。独立的正式签收、配置、部署与原序权源未证，首颗仍不得取行 [C463][C480][C501][C525]。
Action: none

## 第 0 步 [C501][C502][C504]

先核原派发和相邻回执的存在、原摘要、填时后摘要与末行 PASS。再核明列的 14 件，原交接和原列说明各核回相邻文证，三件原软件与既有装配记录同摘要。只取原候选写法及已交缺口。未见与本次理由矛盾的证据。旧 A6、A7 仍停。本轮未追查旧目标、同名件或引用指向的原始输入 [C463][C480][C481][C501][C503][C504][C505][C506][C13119][C13120]。

## 一、实际接点与最小差异 [C507][C509]

1. bind_first.py 只提供内存接口。原入口第 75、97–109 行的拟议差异见 records/entry_delta01.diff，未应用。受托外层须先独立核本次批准、加载的 first_api 字节和原程序版本，再向 application 交 first_api、expected 与 resolve_origin。原命令行入口不提供这三项，不能直接用此差异运行。未改变原三件、补位、同窗行、折合计、旧抽号或代理条件 [C13044][C13152][C216][C225][C337][C201][C501][C507][C509]。
2. 仅在 NDPNet、T1、整数种号 20261006、原两名称与顺序一致时接入。expected 来自批准方。独立保管方的 resolve_origin 无参数，不接收待验文件，交已验原签收对应的身份、配置标识、正式写出版本、种子件原摘要、序源和折源。两路字段逐项一致才继续。程序拒绝直接回送同一绑定对象，但不同对象或相同字符串本身不证明来源独立。验签、同号性、来源独立和函数真实装载均由外层负责，候选不提供这些权限 [C463][C480][C501][C507][C13098][C13117]。
3. 用受限 read_sealed 对应原 sealed。先核种子原字节，再从同一 bytes 解析身份、binding、ordered_ids_sha256、fold_sha 与 rows。只在通过后按 rows 核同颗行原字节。若原批准已有行摘要，两处必须相符，传参遗漏也拒绝。只有两路外证均明确允许从种子件派生时才支持单种子摘要输入。原 accepted 还会打开 components，不能调用。返回的两个不可变缓冲按原次序直交 co.extract，后续原检查仍须保留 [C13098][C13044][C13152][C507][C509][C525]。
4. 在读取之前从另一已证来源取原顺序，核 5858 个互异非空字符串键。按原顺序调用已认证的 S4.fold_of，检查五折覆盖。逐行仅比同位置键与独立所得整数折，并核齐行数，不重排。任何一项失败就不交缓冲。此处采用原域交已核键序的方案，未增加重新读取键文件的途径 [C13004][C13044][C507][C509][C501]。

| 原字段 [C13098][C13044] | 参照与使用位置 [C507] |
|---|---|
| ordered_ids_sha256 [C13098] | 仅原有序键，用原 common.ids_digest 与独立序证核对，再比种子字段。函数的正式实现和独立序证均未到件 [C507][C506] |
| fold_sha [C13098] | 按原写出端 identity 对原序逐键配独立折的二元列表求摘要，核种子字段。旧函数由受托端提供，未在此猜编码 [C507][C506] |
| order_folds_sha [C13044] | 按入口 enc 对同序二元组用紧凑 ASCII JSON、末尾一个换行再取 SHA-256。已有承诺必须相等。仅当独立两路明确准许派生且原文档显式给空值时才可不预存摘要，差异仍要求原键存在。不能把另外两项填入此处 [C507][C509][C525] |

## 二、最小缺证与交还范围 [C463][C480][C501]

1. 先由原 NDPNet T1 首读受托保管岗核原 runtime.accept 对应的首颗独立签收及同次部署、配置记录。候选第 397–415 行只说明接收与记账的方式。已交表仅有 C49 内 C341、C347 引文的摘要线索。正式独立签收原路径、编号、实际持件人和版本映射均未由现件定位。不能把候选源码的 SHA 当作正式部署证明，也不取联合表补证 [C463][C480][C13098][C13117][C13119][C506]。
2. 同一原岗还须指认在原行之外已获认证的原序出处、原键摘要和原折函数版本。按原加载器核回原折源摘要、实际函数与正式写出端所用两种编码。原序不能从受查行倒填，折源摘要不能充当已装载的函数。原序权源、对应编码版本或原签收任一不明，都维持不取行 [C13004][C13098][C463][C480][C501][C507]。
3. 最小请求仅请原保管岗就已有签收回具名身份、配置、正式版、种子至行、原序及折源是否各有独立依据和可否原域同次核对。各项只回已证或未证及可公开的既有行政索引，未定位留缺。原域才核全长摘要、受托对象和原键。不得以回报状态替代实际认证，不需列名、原行、组件、研究值或其他格材料。本轮未发请求 [C463][C480][C501][N01]。

## 三、两行验收与首次输出 [C522][C523][C524][C525]

原两行计划先于首次运行固定，v6 文证通过。候选和合成检查的路径、原摘要见 C507、C508。首次检查实退 0，候选与检查脚本前后摘要一致，2 个正例通过、39 个预设反例均按预期拒绝。逐项观察和预期见 records/synthetic_ndp01.txt [C507][C508][C522][C523][C524][C525]。

| 性质 [C522] | 首次观察与界限 [C525] |
|---|---|
| 一、独立绑定和同缓冲 [C501][C508] | 仅种子摘要和保留旧承诺两例均只调两个指定名称各一次，返回同一对 bytes。改独立版本、配置或身份均在行读取之前拒绝。只改行原字节则在取得该缓冲后拒绝。路径均为内存标签 [C525] |
| 二、独立原序和逐键折 [C501][C508] | 两个正例都与独立手拼二元组摘要相符。改首键、改首折和交换前两行，伪造行自算摘要均与同步伪造值相符，仍分别因 row-order、row-fold、row-order 拒绝。原序与折参照始终未随之改动。原序列、原函数和签收端均为替身，未执行旧程序 [C507][C508][C525] |

## 四、编辑器工程记录及前提底单 [C511][C513][C516][C526]

仅生成入口差异的自用编辑器出现一次 TypeError。会话第 99931 行初次命令和错误按文本留 C510、C511。原值诊断 C512、C513 显示同一前缀先出现 assembly 摘要行，首版取数字匹配下标时为空。先留原因 C514，再另存 C515，以同一份 C506 缓存保留摘要行及所有行号，仅再生成一次。新旧差异 C516，输出 C517 和 C509。该错误发生在合成运行前，没有判定交付物或触发科学检查，没有更换验收脚本、输入或预期 [C506][C509][C510][C511][C512][C513][C514][C515][C516][C517][C526]。

- 前提。第零步和第一、二节依 C501、C502、C504、C506、C463、C480、C481。原序、入口、写出及列接口分别依 C13004、C13044、C13098、C13152。原列位置与已知证据用 C13117、C13119、C13120。第一节新增候选及拟议差异为 C507、C509。第三节用 C508、C522、C523、C524、C525 [C504][C506][C507][C509][C522][C525]。
- 背景。C201、C216、C225、C337 只约束第一节旧范围。本次不运行原补位，不实取，不改读权。第二节未证均限现有依据，无目录搜索或文件不存在的判断 [C501][C506][N01]。
- 工具。C503、C505 分别生成 C504、C506。C510 至 C517 为本节编辑链，C508 生成 C525。C518 生成 C526，C519 用 C520、C521 依绑定核文证。原始输出均在本目录 records，绝对来源由任务根加末表相对路径确定 [C503][C505][C508][C518][C519][C520][C521][C526]。
- 破坏性命令扫描原样附 C526。覆盖本岗 Codex 原会话第 99826 至 100034 行共 22 次工具调用。第 99916 行命中词全部来自扫描表达式定义。第 99836 行只定位派发、回执与本单目录名。src_、sha_ 等为会话缓存名。种子和行名出现在源码、标签与自造记录，未打开对应路径。动态文件按本节和 C505 展开。扫描之后仅用缓存及已存输出整理本页、按原绑定做文证并交回，无服务器命令、日志或现场读数 [C504][C505][C506][C508][C518][C519][C526][N01]。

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
C522 | sha | T5\cl1329_keyan11\b2_1226\pc_ndp_first_binding_1227\PLAN_NDP_FIRST_BINDING_PC_20261227.md | cb8f4b097a4734d498dcf54b5f8354c5f2ed697c8e0ce6eefc3fb90880db1ef8
C523 | sha | T5\cl1329_keyan11\b2_1226\pc_ndp_first_binding_1227\CLAIMS_PLAN_NDP_FIRST_BINDING_PC_20261227.txt | 2a1aa9fa8b9922ddac2bf3d9800404ae91075407a5566e9a5f3fa070193998e1
C524 | sha | T5\cl1329_keyan11\b2_1226\pc_ndp_first_binding_1227\records\plan_gate01.txt | 4c7536555a753d4ec5e569ea9f11ad0f80d2e1b25f85a0882dc2484ac80f76b3
C525 | sha | T5\cl1329_keyan11\b2_1226\pc_ndp_first_binding_1227\records\synthetic_ndp01.txt | ab98860bb716dae3f7a09c19fce032ab74e9755f931e6a271261c5a0a85eb0a1
C526 | sha | T5\cl1329_keyan11\b2_1226\pc_ndp_first_binding_1227\records\scan_ndp01.txt | 1dec278657ffe6d4813d4707e6186208b9a04c65bc83bc4f1f67021ff108b62a
N01 | nocode | 仅本岗本机人工判断、范围及待核项，不声称现场已核。
```
