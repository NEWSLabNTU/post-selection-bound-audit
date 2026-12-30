# 卡盘、噪声产物与四格文件身份核收 [C2002][C2011][C2012]

Tier 1 - 把空闲快照、固定文件在场或历史摘要误当成可启动依据会改变排期。按每笔原证核收，未证项明确标出 [C13][C1800][C2002][C2011]。
Action: none
台北 2026-12-27 23:16。限内部排期。第 07 版规范、核对纪律 v4。本文按两项独立授权记录核收，不追加接站、用卡、研究读取或执行许可，不恢复任何停项 [C13][C27][C1800][C1816][C2002]。

## 第 0 步与分工 [C2002][C2009][C2010][C2011][C2012]

已在主线总表（二）本人同一条原答分别核对两问。便条只作背景。授权只覆盖第一问的资源和既有噪声产物存在性、既有回执，以及第二问列明的非标签文件字节身份。没有查进程归属、开封、验科学指标或签补充 03 的指令。无历史可信全摘要或不能预先排除混存的对象，时间戳不能证明内容相同，未纳入字节流。各岗原停点不变 [C2000][C2001][C2002][C2009][C2010][C1816]。

统筹先发本机准备，六原岗各核本职，另交 NDPNet 原岗核 243。两模型只查已列或由原命名规则唯一给出的文件是否在。命令入口与回传方式由各岗独立核实。本轮只收同一笔的原件。241 和 243 共用日志入口，原站之间错开。保留 118 的 GPU1 和 241 上原定两卡给 MTR nuPlan，当前占用不据此归属 [C2011][C2012][C2013][C2014][C2015][C2019][C2094][C2095][C2096][C1925]。

## 一　CARD27 设备快照 [C2002][C2011]

时间为 2026 年 12 月 27 日原口本机台北时间。显存单位 MiB，盘余量以可用字节和 inode 记，同卷不叠加。利用率为瞬时样本。负责人已明确，已获准任务显存够用即可共卡，不等整卡空闲或利用率下降。科研（11）、MTR WOMD、MTR nuPlan、Wayformer nuPlan 均已收悉。单卡任务不以双卡可见为启动条件。本次各笔限清点，无新开工单 [C2002][C2011][C2191][C2192][C2193][C2194][C2195]。

| 机器与时段 | 可用显存、设备与利用率 | 工作路径所在卷余量 | 现场依据 |
|---|---|---|---|
| 118 22:45:44–45 | 0 号可用 19005，1 号可用 18976。RTX 4090 分别已用 5159、5188，两卡均 100% | / 为 133605302272 B，224011372 inode。/mnt/renegade 为 49642516480 B，112333812 inode | [C2053] 第 1–14 行 [C2060][C2061][C2062][C2063] |
| 139 22:52:06–08 | 可用未测。0 号 RTX 5090，已用 14588，76% | /home/thsxw 为 27698077696 B，161406273 inode。/mnt/wd/thsxw 为 1496031522816 B，172611205 inode。/var/tmp 为 81440096256 B，109137516 inode | [C2136] 第 1–4 行 [C2138][C2141][C2142][C2143] |
| 142 22:52:00–02 | 可用未测。0 号 A100-PCIE-40GB，已用 1，原报 N/A，MIG 实例忙闲未核 | /tmp3 为 1118918258688 B，182501930 inode | 第 6185 号 [C2104][C2105] 第 1–4 行 [C2141][C2107][C2108] |
| 241 22:56:00–02 | 可用未测。仅返回 0 号 RTX 5090，已用 19，0%。1 号未核，双卡预留条件未证实 | /mnt/evo 为 166993063936 B，117023135 inode。/home 为 194151604224 B，231164652 inode | 第 12751 号 [C2085][C2086] 第 1–3 行 [C2152] |
| 243 22:57:24–25 | 0 号 RTX 5090 可用估计 18116，总量 32607 减已用 14491，94% | disk1 为 2735482793984 B，471807906 inode。home 为 247365255168 B，225335608 inode | 第 12752 号 [C2177][C2178] 第 1–7 行 [C2180][C2181][C2188][C2189][C2192] |

### Wayformer WOMD [C2077][C2086][C2152]

第 12751 号返回 0，错误流空，收尾标记在。设备项只见一行，原岗按原先两卡预期恰应 41 行，实为 40 行，原验收在此停下。双卡项保留未过，不改原脚本、判据或行数，不重探。另一张卡是否仍在机器上、是否可见、是否被其他工作占用均未知 [C2084][C2085][C2086][C2087][C2088][C2152]。

统筹按原派发列明的独立在场项，直接从相同原输出第 4–39 行逐项核对原种子、次序、段名和普通文件状态，核对范围不包括双卡通过条件。06 的段号为 1–11，07、08 为 0–10。三颗各 11 个标记在场，三份零幅 WINDOWS.jsonl 在场。只对原固定名做目录定位与叶节点类型核对，未开叶文件。正幅分片需逐窗身份才能定位，本次没有逐片核。不能由完成标记推出实际正幅分片齐全、字节一致或任何读标签资格 [C2019][C2077][C2078][C2079][C2080][C2081][C2082][C2083][C2086][C2150][C2151][C2152]。

目标幅度内共有 27 个正幅标记。N1 和 N1b 的 0.1、0.3、1、3 米合计 24 个，N2 的 0.1 米另 3 个。目标外的 N2 0.01 米 3 个和零幅 3 个也在既有 33 个标记中，不并到目标正幅。零幅另 3 个实际文件与标记分列。原岗交班文证通过，原设备行数检查仍为 HOLD [C2086][C2151][C2152][C2153][C2154]。

### DenseTNT WOMD　0.1 米 [C2007][C2200][C2201]

原保管人从原行政回执和固定写出规则核对了三颗各 96 片的身份及四臂正式产物的命名。设备单已交还，存在性单由保管人单独受理。原岗本机先因十六进制大小写不同停下，原两项完整摘要解码后逐字节一致。随后受限执行页引用旧计划，文证检查再次停止。两次都在现场调用前，已保留首份原件。统筹只处理原保管人报回的行政状态，未取受限路径或指纹 [C2007][C2019][C2200][C2201][C2202][C2203][C2204][C2205][C2206][C2207][C2208][C2209][C2212][C2213][C2214]。

两处现行计划引用更正后，原岗回报新版文证和原域独核通过。原口仅一次，台北 23:14:22–25 两端均退出 0，无错误，时段已交还。06、07、08 三颗的分片标记均齐、逐颗总检及总完成标记在场。原核查范围内的四臂正式文件均齐。此结论来自受限保管人的行政回报，统筹核同一岗、同一单和状态，未另看受限原件。只证存在，不证明内容完整、可用或标签接触史 [C2200][C2201][C2212][C2213][C2214][C2215][C2216][C2217][C2218]。

## 二　BYTE27 历史绑定与现核分列 [C2002][C2011][C1996]

上轮第 12750 号核过的程序不重复。只列原指定的 06、07、08，三个种子如结论相同合列。配置、特征、账本、折和供窗的证明不互相代替。没有可信历史全摘要即未核，未核不能推断文件缺失、相符或不符。特别是用过某列不能证明整份文件不混存其他字段 [C1996][C1997][C2002][C2097][C2098]。

| 模型 | 历史材料 | 本次现核与具体缺口 |
|---|---|---|
| AutoBot 06、07、08 | 各自账本目录、配置路径和历史特征文件的全摘要。原程序交付照旧 | 未核。缺账本逐文件基准和配置全摘要，旧程序只要求选定字段，不能据以排除整份特征文件混存。折与供窗缺独立可比绑定 [C2097] 第 32–42 行 [C2098][C1996] |
| NDPNet 06、07、08 | 243 三库原始全摘要另有出处，241 派生流与原库身份不同。特征输入有历史摘要 | 派生文件未在原件清单中逐一指定，不能借原库名义核派生流。特征整件未能排除混存，折与供窗没有独立文件基准，配置仅前缀等线索。三库另按原岗结论。见 [C2097] 第 14–30 行 [C2098][C2094][C2096] |
| Wayformer 06、07、08 | 原启动、计划、提交和逐颗引用；另有程序清单 | 账本、特征、折、供窗表、配置缺覆盖原文件的逐件全摘要与整件无标签证明。程序包和噪声标记不补这些缺项，未开件 [C1996][C2097][C2153][C2154] |
| DenseTNT 06、07、08 | 原保管岗核有原账本的校验机制，折和配置有逻辑绑定 | 当前获准凭据不是可直接采信的原文件全摘要，折和配置缺独立文件绑定，特征未证整件无标签，供窗表有标签派生或混存风险排除。仅收原岗状态，未开件 [C1936][C1937][C1996][C2200] |

243 原岗进一步确认，NDPNet 07 与 08 的原写出程序文本在统一换行后可对上启动记录，06 的历史差异反推文本无法匹配，不据此判断原库有过变动。三库均未取得整库可开证明与现行保管链，未为补证而触碰原库。四格均无满足这次授权全部条件的字节请求。没有用时间戳顶替校验，未将“未核”记成“摘要不符”。不重做已完成的程序核对 [C1996][C2097][C2098][C2173][C2174][C2153][C2200]。

## 工程处置与原证 [C1800][C2011]

- 118 的本机准备第一次缺两处直接引证，已保留拒绝和更正。正式结果送交时误将文稿路径当成摘要，未进入文稿检查。核原稿与第一次报出的磁盘摘要一致，仅以实际原摘要提交，填时后回执通过。查询只发生一次，包装器合并两流，不能另报单独空错误流 [C2046][C2047][C2050][C2051][C2052][C2053][C2055][C2056][C2057][C2058][C2059][C2060][C2061][C2062][C2063]。
- 142 首次把字符串里的检索词误报为命令，随后读本机会话遇共享冲突。保留两次记录，原 21 项同一位置和摘要逐项核回。原请求未变。本机请求副本与线上原字节的换行差分别核实，实际退出和两流取同号原件 [C2024][C2025][C2026][C2030][C2032][C2033][C2034][C2035][C2037][C2100][C2101][C2102][C2103][C2104][C2105][C2106][C2107][C2108][C2140][C2141]。
- 139 首稿漏标原工具另一入口才引用的目录常量。原核拒绝后只在 r2 加访问说明，明确不读写。原口只调用原传输函数，未调用进程检查。请求 757 字节与命令逐字相同，输入与错误流均空。保留首次未发文稿、原输出和更正件 [C2120][C2121][C2122][C2123][C2124][C2125][C2129][C2130][C2131][C2132][C2133][C2134][C2135][C2136][C2137][C2138][C2140][C2141]。
- Wayformer 原岗在本机旧行政材料中连带见到历史封存摘要，已停报并保留记录。按原岗所报未打开封存实物，未重算该摘要。本次既不使用该字段也不复述，处置后独立核对固定名称与现场只读范围 [C2078][C2079][C2080][C2081][C2082][C2083]。
SUPERSEDED-OK ORDER_CARD27_139_20261227.md 只作首次未发稿的证据 [C2129][C2130][C2131]。
SUPERSEDED-OK contact08.py 仅据原版本的传输函数核对 [C2121][C2131]。
SUPERSEDED-OK RECEIPT_CARD27_118_PC_20261227.md 只证首次文证问题 [C2046][C2047]。
SUPERSEDED-OK CLAIMS_RECEIPT_CARD27_118_PC_20261227.txt 首拒证据保留 [C2047][C2050]。
SUPERSEDED-OK ssh_log.py 只核共同入口与编号规则 [C1925]。

- 243 本机备审初版标题缺同行绑定，另稿修复。交付初稿因引用类型 value 不受支持而拒，原始输出仍是唯一前台查询的同一结果，修订稿沿原量纲与数值使用第一行原文，核收见 [C2188][C2189]。未改变前次乙项、S5 或字节核对范围 [C2090][C2164][C2165][C2166][C2170][C2171][C2172][C2173][C2174][C2175][C2176][C2177][C2178][C2179][C2180][C2181][C2182][C2183][C2184][C2185][C2186][C2187]。
SUPERSEDED-OK RECEIPT_243_ORIGIN27.md 初稿仅证停报 [C2164][C2165]。
SUPERSEDED-OK CLAIMS_RECEIPT_243_ORIGIN27.txt 只证首次标题缺项 [C2165]。
SUPERSEDED-OK RECEIPT_CARD27_243_12752.md 原口实退后的首次拒件 [C2182][C2183]。
SUPERSEDED-OK CLAIMS_RECEIPT_CARD27_243_12752.txt 只证引用类型问题 [C2183]。

## 验收、前提与命令扫描 [C1800][C2144][C2145][C2210][C2211]

按原岗工作记录、核收件和当次输出分开判断。没有研究试验或新增验收性质。现场调查由原岗各办一笔。核受理、原时段、返回、退出和原请求，文证与结果分列。核对本机原件的脚本、原始观察与预期、结果路径及摘要见文末同号清单。两组共 21 对本机派发或交付核了正文与相邻回执绑定、声明总数、编号和末行。未重开各岗全部底层证据，未用过稿代替运行通过。DenseTNT 严守原域，另按原岗回报单列。物理状态未证及绑定缺项均在上文，未增探测 [C2009][C2010][C2014][C2015][C2060][C2061][C2140][C2141][C2144][C2145][C2150][C2151][C2180][C2181][C2210][C2211][C2201]。

本会话以原线程本轮命令与文件新增记录生成底单，首段 425 条，358 次命令、67 条新增。原命令和变更路径见 [C2300]，自编扫描及原输出见 [C2301][C2302]。按原行号标出的前提、工具及背景索引见 [C2303][C2304]。索引按文件名及行段初分，跨岗前提以本件具体行和文末清单为准。第 5、11、39、40、49、88 条的命中是对指定材料做文字检索，没有执行连接。第 230 条非零为 139 首稿访问声明拒绝。第 145 和 155 条是原库新线索前的未发草稿，正式准备单另有回执。未见破坏性操作。现场请求及精确命令原证在对应原岗记录，本会话不连站 [C2129][C2130][C2131][C2094][C2096][C2300][C2302][C2304]。

尾段第 1–18 行为底单与分页原证工具，第 19–50 行为 DenseTNT 两条处置与原岗回复前提，第 51–54 行为核对工具。尾段 40 条命令及 14 项新增均无命中，无非零。第一次截取设置的页数只覆盖最近 429 项，未用它作新起点。扩大同一会话分页后从首段最后一条的下一项续取，合计 479 条。扫描不含会话接口与文件变更的正文 [C2306][C2307][C2308]。

自有消息分页参数 140 超出接口上限，保留首错，按同一原答在上限 100 内取得原文。原岗交接和回复单列，不采集其他任务。截点以后仅办理行政回复、核对、归档、文证和台账。按本人在本会话对回报的明确授权，向主线总表（二）只回这两项的受理、行政结论、未核项和本机行政回执位置，不交研究数值、受限路径或指纹 [C2190][C2305][C2300][C2302][C2201]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C1816 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLOSE_CUSTODY_PC_20261227.md | b42f4407444af6473106ddd39dee520ed2a590001177a92d1b2a49475c3802fc
C1925 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C1936 | sha | T5\cl_mainline_coord_resume_20261226\takeover\W4ID241_DENSE_ORIGINAL_CUSTODY_PC_20261227.md | f6367bcf92e477f84e88f068ca933e1ce6bf084b1aef1be9a5c5264f52ce5ebe
C1937 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_W4ID241_DENSE_ORIGINAL_CUSTODY_PC_20261227.txt | 3575fbdc843f689f51b9c3452d562061beb61b4819d08e00e5d6ec0662c8089b
C1996 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_WOMD_FIRST_ID_241_20261227.md | b4344e450048d7c8b57ed836ce0a34e6b49f3d53d32abcd71d7380703b752b9d
C1997 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_WOMD_FIRST_ID_241_20261227.txt | e58dce4f8d49ae319df0169972d3ada822c34bd7c8165582992b8a211e64bcac
C2000 | sha | T5\cl_mainline_second_use_20261226\NOTE_TO_COORDINATOR_CARDS_AND_AUXILIARY_20261227.md | a6d50594ede8e7d8341a821b55bf0420d3d4dd116ff2ffa73db2af07d1195bed
C2001 | sha | T5\cl_mainline_second_use_20261226\CLAIMS_NOTE_TO_COORDINATOR_CARDS_AND_AUXILIARY_20261227.txt | 76d43cf2aa400f1393f121a87c34245e4f3479a935af3ef64fcbc400051ed819
C2002 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_cards_bytes27.json | cf03f1734c296e9f5b86554185a0319675f26ae47e2fd8540b90dcf6bef6614f
C2007 | sha | T5\cl1315_keyan10\SUMMARY_CL1315_r2.md | 01fd1fb5ae40ac2e47bac9f49d2f05233b2a7af2149c2133cf58a3dd8ddaf8bc
C2009 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\verify_cards_bytes27.py | 17d6f5268209486070dddc0886dcd9afb623b03058125aa02c4463d6365279f1
C2010 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\verify_cards_bytes27.txt | 1f221c7cc85ef4342c0bc788002312a34ab92d38638471507b9206d297e626b3
C2011 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PREP_CARDS_AND_NONLABEL_ID_20261227.md | 7e05ea3646a9518fa8a9a0c4fb29733841a26c70e7a9f3dc796464945fc0e3f2
C2012 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PREP_CARDS_AND_NONLABEL_ID_20261227.txt | c89042ac9512b7c9407f5df5a87dfe757e8ae288805c039f14f0f69a96810e22
C2013 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\prep_cards_bytes_sent27.json | 04eaacc0e23a385c9e388336cb53930ef4209f9d60eb1779f95a9a405decd2c9
C2014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\prep_roles_cards27.py | 579e0cfb8bc1a4c3f2b53bb8fb154f68ca0f29ed625a8feccd86ba060be72dc2
C2015 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\prep_roles_cards27.txt | b0c680542fe3c676a8bf4479608acda3b051d99e4c4894c39d633a76096e68dd
C2019 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\clarify_products27.json | 27628c024633fae33dcfe81649cc2ab516ba0ce49dcc0473e4fc776a06d360ba
C2024 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_CARD27_142_20261227.md | 5cd0f92e06a49a6699295db2a042f448b7d5730d657f9b008d36b378df6114c9
C2025 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_CARD27_142_20261227.txt | d72d83a54f9b95148511da83fce50cc1c8bb13587c660a5a2cb5be88914393a9
C2026 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\sent_ORDER_CARD27_142_20261227.json | ea9ec35502b5967a2ccb1769e20c17a196d31829dbdcbe281cd49f3480ac4558
C2030 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\stop142_card27.json | 970a92771cb0838443ce184580263859354575e0d089c66575428f589ef4a9c1
C2032 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESOLVE_CARD27_142_PC_20261227.md | b928e0812128e2ddc287270356d22d91330508c9c7eead5e521998e278ff5960
C2033 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESOLVE_CARD27_142_PC_20261227.txt | c704355aeb1e226674937f78858e95c5f0f96057dc52493b05da15f3f1e00eef
C2034 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\sent_RESOLVE_CARD27_142_PC_20261227.json | 1afef2a78e2d8c785156ea010fa1e4d064e56d8369f69e1fd3f823004592c3c1
C2035 | sha | T5\cl1331_wf_nuplan_142\card27_pc01\records\scan_fixed.txt | ff82c0efd92635351a567b2bcea605b92c3438c9b4f60017c6e3ca035b710ee0
C2037 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\stop142_sharing27.json | f5e15d902b225c8a10a6059c9fc9d43a2d37a98c67898383a442163660935a87
C2046 | sha | T5\cl1332_mtr_nuplan_118\card27_118_pc01\RECEIPT_CARD27_118_PC_20261227.md | e792d74f1fd4bb593fbb054f32852d7de1e33c510a69f056e0aa66d10c04fe61
C2047 | sha | T5\cl1332_mtr_nuplan_118\card27_118_pc01\CLAIMS_RECEIPT_CARD27_118_PC_20261227.txt | 6dd954129dd3390767f00f91059bd2638a2d0543d05b9f8c6703a859eb936b28
C2050 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_CARD27_118_20261227.md | 6f068a16c1a2a784c6e0bb759ff2e4cf162bba3b1d5e73de3caac0d65ecf0c0f
C2051 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_CARD27_118_20261227.txt | ad4a19616683f7bd0968d686f1e645d09c07630c81b72cd574f0895a90138c1b
C2052 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\sent_ORDER_CARD27_118_20261227.json | f80764cd0adb60828426dfb31b21bcf67abdba2559d71a7c500e9fdc3c6587b4
C2053 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\card27_118_01.txt | 2df25366476c44dc02cbf63d5ddfad04c0b83431631868a827f5f80769927df6
C2055 | sha | T5\cl1332_mtr_nuplan_118\card27_118_pc01\records\commit_result118_first_stop.txt | 9ce65e81161eb0403643641ca4952d87551ddcc0cb6fe298988f9af16143726a
C2056 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\stop118_path27.json | 307282170fe7afc6ac6b549c8ab935259bd073c981155afe8c7bbad9aece24e0
C2057 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESOLVE_CARD27_PC_118_B_20261227.md | 130fedd765f103bac8a0175ea0266ddfdc37eec5d3e1180cf8533b80d8b5812a
C2058 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESOLVE_CARD27_PC_118_B_20261227.txt | 8ab6dd98afb7dd83c492697e1703bee95acb4706067d2847754c3bf38b3936ec
C2059 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\sent_RESOLVE_CARD27_PC_118_B_20261227.json | eaf6d7debad5eca51e5b17097797711cce95f303e2052b87b0881fa167976b95
C2060 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_card118_result_27.py | 172f151781d39e792cbf77dc7eea0d43af75bd4605e68d8025576b4279110474
C2061 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_card118_result_27.txt | a82f2fdfaa737bcff6124f53787964ec9f34c37710199f39e020ed82a4d95128
C2062 | sha | T5\cl1332_mtr_nuplan_118\card27_118_pc01\RESULT_CARD27_118_20261227.md | 5720879352af18509676019836f101e5d1e817fbed1e83830533d01978cf4eb5
C2063 | sha | T5\cl1332_mtr_nuplan_118\card27_118_pc01\CLAIMS_RESULT_CARD27_118_20261227.txt | 0ae34d0f7142c25ba5a2ad0d85432800b22631cd4f9f590c76532638bda121c6
C2077 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\card27_pc_20261227\card27_241_r2.sh | 189f162e1462cb187d67bd4e15552c9daf4b4a8a03b7f002d2916654a181f4f5
C2078 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\wf241_history27.json | 18741b2cc968cfe47ff09f933d9dd304a878b0d493969aa4e58366f9ec8a06f7
C2079 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_card241_pre_27.py | 26a6aba24761735721ce8cd2f81911d227a73a98a093f31b9c366c9cf4474c74
C2080 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_card241_pre_27.txt | add0ff4d0d6aefec198292eb601f175180c9c169af96c27b94d0aefdacfb1fe6
C2081 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_CARD27_241_WF_20261227.md | a0a062d8adad7598552691bd569a17871ecf9a1fe95525f6032ad13d0cc00da3
C2082 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_CARD27_241_WF_20261227.txt | 6d515c24b2b54657043df9499e10e2b6fed4a8138ae693063c6eca137d64d6ec
C2083 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\sent_ORDER_CARD27_241_WF_20261227.json | 209c518f4981b315189797aaeb23372822e8fae8b3d3c54a2a252dff6339bed8
C2084 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12751_10.4.42.241\request.txt | ec3ca679d502d424b0ee4c8abbb1689927d681809bfded0e1b07f7cb7440fb83
C2085 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12751_10.4.42.241\meta.json | 0f445b37703c3b7bb00f1eddc18588206d9d5012154c13e294e843f82618c14f
C2086 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12751_10.4.42.241\stdout.txt | edb312b79c5a672a93d54f183d8fc876ad4926d5ccd5b17219fa5d731cd075e7
C2087 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12751_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C2088 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\release241wf27.json | 56cedcd38bbed57b04f3d2f0f16fbd6ac8718489e7b2f1e14129b9282a28eb91
C2090 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\role243_scope27.json | 988a498de1c543b06d1b3629b1506eb12e0c25cb40cf3b0254548358378fa02c
C2094 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CARD27_AND_BYTE27_NDP_ORIGIN_20261227.md | 040c0d82fb8ef188f88445a824d10eb99f2c8002a26bc54e8d0c1ff7d0278acb
C2095 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_CARD27_AND_BYTE27_NDP_ORIGIN_20261227.txt | 5554f9540b1dec88c52c3f7478f0f372fe771166d258c904319cd41c1fd1d45a
C2096 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\sent_CARD27_AND_BYTE27_NDP_ORIGIN_20261227.json | 6b18adce5d120ed0e8bf3bcd71502236ada20c5b6984ef4ca9dc0ab7ebc0a6f5
C2097 | sha | T5\cl1329_keyan11\b2_1226\pc_byte27_1227\HANDOFF_BYTE27_CARD243_PC_20261227.md | 3cc3373972aa4c0aa4cf89003dbb8cb9c13baa0390f6399e202ac912bc13def3
C2098 | sha | T5\cl1329_keyan11\b2_1226\pc_byte27_1227\CLAIMS_HANDOFF_BYTE27_CARD243_PC_20261227.txt | e733b6c7f3ab1e805a5cf0003731f762c6a5bf107f33b4ee0055effc59f48e13
C2100 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESOLVE_CARD27_PC_142_B_20261227.md | 055daaa87b6e4320735ba32b88a01c6659049dd3465a01d6d56c170bc64675a1
C2101 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESOLVE_CARD27_PC_142_B_20261227.txt | 4c37f49fac3840524480532ab07879d962861ccca9c9351c82f140c906bc7c37
C2102 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\sent_RESOLVE_CARD27_PC_142_B_20261227.json | f8e236bb200aaa2d9b87ae9d236f2265660b0ff45e5c132128fbc326be6b0f51
C2103 | sha | T5\cl471_wayformer_training\remote\ssh142_log\6185_10.2.15.142\request.txt | f78fa28ad1398106f978f70ff55d79e0341c091ccdbf3d05a1736794b2674ec0
C2104 | sha | T5\cl471_wayformer_training\remote\ssh142_log\6185_10.2.15.142\meta.json | c91825b06259082dd1415c95c0b6e805e29909843ee55266a584a41c21f5a1c9
C2105 | sha | T5\cl471_wayformer_training\remote\ssh142_log\6185_10.2.15.142\stdout.txt | 3ba2d741c837c870918ba4c3435a69bff054d75d6b4a32a868e70d03b4321917
C2106 | sha | T5\cl471_wayformer_training\remote\ssh142_log\6185_10.2.15.142\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C2107 | sha | T5\cl1331_wf_nuplan_142\card27_pc01\REPORT_CARD27_142_20261227.md | 286f98cb3eee4cdd5fc9e541582130f7455bdc89c298f8bff2e74ba55028c86d
C2108 | sha | T5\cl1331_wf_nuplan_142\card27_pc01\CLAIMS_REPORT_CARD27_142_20261227.txt | 3c65ab6278ca2432a0cf45b8a8cd9c320f39637712b0dc83e360997bc338453e
C2120 | sha | T5\cl829_mtr_formal_training_entry\exec\pc139_scope_1227\CARD27_139_RO.txt | c1fbfbab44bc722f83e1ad925e03d7068ad7311620d6e67f682b7294b3ba22aa
C2121 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\contact08.py | 7a9307045cef25467733b7dd8b07f3741735ff408766d916fde02290aa2c5b33
C2122 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_workvol139_pre_27.py | 32a8b284bbcf2f13f61383b8b6da1c912e1f08a08e913933c56557b5ea723454
C2123 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_workvol139_pre_27.txt | 94ee24d614d44086dc3b77998f6436dc0b6698e94f84c4b1d6e399b06922131b
C2124 | sha | T5\cl829_mtr_formal_training_entry\exec\pc139_scope_1227\CARD27_MT139_DESK_1227.md | c4b9b8afcec15bb81a288535be6a525aa0e9e4e4ee7881b17608a248adc061ac
C2125 | sha | T5\cl829_mtr_formal_training_entry\exec\pc139_scope_1227\CLAIMS_CARD27_MT139_DESK_1227.txt | 9b79b818f3a5303c27f1a7b7eccb020e5b77e942de92d1049f29c6be5eef5d94
C2129 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\first139_access27.txt | 98a229aae5c622696dcf521110e7290ac6e5fb41482819aac7330cd616a757eb
C2130 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_CARD27_139_20261227.md | db6dc5a4520f69a62919d3422c8e45db25c936bb94b00885450a607fe5e0afa3
C2131 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_CARD27_139_20261227_r2.md | 169523fdc0c6dd7839ee4a8abf1f161b92838ae15a509f028c945e61e759a155
C2132 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_CARD27_139_20261227_r2.txt | 43129dc092aaed2ff2236bacb426212b6908d0ea0e20c357786895898a985a0d
C2133 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\sent_ORDER_CARD27_139_20261227_r2.json | f6649c9d846337fad345bbdb5306ed1694361d10200fcb5a7a37abc9e206736b
C2134 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\card27_139_ro_1227.cmd | c1fbfbab44bc722f83e1ad925e03d7068ad7311620d6e67f682b7294b3ba22aa
C2135 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\card27_139_ro_1227.input.sha256 | cd372fb85148700fa88095e3492d3f9f5beb43e555e5ff26d95f5a6adc36f8e6
C2136 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\card27_139_ro_1227.out | 6110e5e8c58046485faeeb61611ca7868d331a7b460400b6e447bbbfd3808e10
C2137 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\card27_139_ro_1227.err | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C2138 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\card27_139_ro_1227.status | 3806892dcfedf06a80dee29d86ff929a230394546aea0377dc0276adb956d0a5
C2140 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_cards139_142_readback_27.py | 85267896410955978ef5e5f5be46efce1aece6caacb45a7a9bec252638b4a2b9
C2141 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_cards139_142_readback_27.txt | dc27b02006456c42dd3dbe944c4c44fe158ad6bd2f2569582225ffd025951765
C2142 | sha | T5\cl829_mtr_formal_training_entry\exec\pc139_scope_1227\RESULT_CARD27_MT139_1227.md | c4e8d7c8c130e4e7944381eaca603680dc8a7471207a61042b92ca8870153bd9
C2143 | sha | T5\cl829_mtr_formal_training_entry\exec\pc139_scope_1227\CLAIMS_RESULT_CARD27_MT139_1227.txt | acf60311bebeb371eeb2e34acb5c3391d16cf400c2b7578a457ad4f33c59d165
C2144 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_admin_receipts_2144_27.py | b20197e10bc36fc6cfcef4b92210b60dfdf47a9c43046b8ea1de0d7f38c7cf10
C2145 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_admin_receipts_2144_27.txt | 8369dc8607e6aeba05dcce3a2a866e12ba69423fe4d15a92207e9ce7e38822ff
C2150 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_wf241_card_reply_27.py | 768a74387bf5c7e642002e3ca49f2ccc93e2f75ea8384dc404fb0fe830f10f52
C2151 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_wf241_card_reply_27.txt | 74b41d92fb1a275d1191e919b3c333b01b5fff0167f40af0cb6a1021861c2a85
C2152 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\card27_pc_20261227\records\receipt_check.txt | 8c3d15465a97d7c903d9aec7e1e1ce63a6370ea77a307ae75ca9dbd863c3c7a8
C2153 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\card27_pc_20261227\HANDOFF_CARD27_WF241.md | c6cc73c95ae1095f364e984ffa3bcbffc9d9ee8a089399ae1ad1ad8951d98309
C2154 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\card27_pc_20261227\CLAIMS_HANDOFF_CARD27_WF241.txt | 7c0ccf3eb440f0ac563ccb4f8810c1ebedd2a54621b5564793e06bedff72dd67
C2164 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\card27_byte27_origin_20261227\RECEIPT_243_ORIGIN27.md | e611921f9aade97414c3d9ec3b9bb49cfef46dffed08225bb62e669249472e0d
C2165 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\card27_byte27_origin_20261227\CLAIMS_RECEIPT_243_ORIGIN27.txt | 0c4556ac83ab88d76b8b45638b6c559eeef272e2fb614d6849d6cb31007244d8
C2166 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\ndp243_stop27.json | 10629aa3d4d5cad384a6e488f9a9d1d9bd25af42a500a13a1c07eec6f8a70051
C2170 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_CARD27_243_NDP_20261227.md | 7521fc1e11b070922f6acfb8cecfe58c1eb2e0c2825a102b9ed1f433f9f5ee3d
C2171 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_CARD27_243_NDP_20261227.txt | ca66f36aa6480f463134a2aec38d99bd0fa8628d33797ad836bfbbcf998de144
C2172 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\sent_ORDER_CARD27_243_NDP_20261227.json | e2ab624586a02d28458891c6b3270d73a1e97cff25e66f3d5f39d816ece56f83
C2173 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\card27_byte27_origin_20261227\RECEIPT_243_ORIGIN27_r2.md | 95f490c04424787fc28f23a2592035d191017c04b3f3a1c483650c71701924a2
C2174 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\card27_byte27_origin_20261227\CLAIMS_RECEIPT_243_ORIGIN27_r2.txt | a2640f4a929c463eae54d86d6ab36ff7512c9a4d6f38f06a9fa9971f6a9a61e1
C2175 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\card243slot27.json | f6c6477f3879f14c59a767a70f8088212100eae44b3619c6094e8e2ed99d5ea1
C2176 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12752_10.4.42.243\request.txt | 8f8af1dd7f0315524dece306661ba5d4bec0e6528e659895bfd4c58b7aa3b26b
C2177 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12752_10.4.42.243\meta.json | a98338b41057cf6b646c5a31f2b67fb2cf9b11e18ae7cb5de8003f1d9fe452ba
C2178 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12752_10.4.42.243\stdout.txt | d20f599a894cf39598fb2c629de6848929028bd7cd12fe72e15b502408a5871e
C2179 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12752_10.4.42.243\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C2180 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_ndp243_result_27.py | 008e728bd39e12e8bddb29a5c1c4fc1ac61cebddb82c1fe76c4a9c079db307be
C2181 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_ndp243_result_27.txt | 9d2549e58102add75449265adf3545ccb0b29dcba4f5a3fb19d022ece628b334
C2182 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\card27_byte27_origin_20261227\RECEIPT_CARD27_243_12752.md | ee25aedc6fd59b624df656a313054de570e166429376917398da80ebde57fabc
C2183 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\card27_byte27_origin_20261227\CLAIMS_RECEIPT_CARD27_243_12752.txt | 80449f2fa74ea12e4229f6d5da7e39a78f1a808bcaadb9a37e093479facb72f3
C2184 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\card27_byte27_origin_20261227\records\audit12752.txt | 53a34f49c348ce8e8bd1e968c6eab2cc9322512a09a1d3ddf2bd9d7607495b7b
C2185 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESOLVE_CARD27_243_LOCAL_RESULT_20261227.md | 60979b84b5b4af98861e8e12dde86a49ecd0e40efe56880f17c23a383ae1129a
C2186 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESOLVE_CARD27_243_LOCAL_RESULT_20261227.txt | 9ff802255cc134dab8d251b8d52a2f8a14b11e510bd3f0d9057acc9e6eb458f3
C2187 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\sent_RESOLVE_CARD27_243_LOCAL_RESULT_20261227.json | 43d1a2d234daaa8bbce574304e2a0493bb578c5af18cf0cc59540e240b066391
C2188 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\card27_byte27_origin_20261227\RECEIPT_CARD27_243_12752_r2.md | 78b30196d4b317b1bde91651ca50258e25d3f98ad4b0bbeeb16c1ab690800cc9
C2189 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\card27_byte27_origin_20261227\CLAIMS_RECEIPT_CARD27_243_12752_r2.txt | 20d4dba15f50b53f131cd41dc6e4bdc14c0af90955a842c2b89bcaae652008d3
C2190 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\permission27.json | c6df700721c26714239144c15b4b2bb371d6dca7a3c15feb7a8f881011addeda
C2191 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_vram27.json | 347c01cb5b278549abc4bcb532bde2b871c06510007b59b7269a71d7e97d10bd
C2192 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESOURCE_RULE_VRAM_20261227.md | e87c9f384685e6c5726134c8d26045d51f2b19fb915a09e065db61658762c620
C2193 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESOURCE_RULE_VRAM_20261227.txt | 7b14c36ca3dd3a808afb270eceb017f18a38d692d038d0c731b75096c66f512e
C2194 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\vrule_notice27.json | 7303c2a4f8b3b0bacdfb8d1481fdbf17d95cd7f2ab70aa19ddc1846526798112
C2195 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\vrule_received27.json | 9403ae0d745574eed3b4f33d646ddb6001fb80ad4555cb70ad996b64f2e9973d
C2200 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\dense_owner_reply27.json | ba0a57cc0de01cfe4fbd688c08300b1556751cc178c1e6a0ad2eae8b68e8a28e
C2201 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_CARD27_DENSE118_CUSTODY_20261227.md | 29993e0cd5fabcf4f11d48423f6f16b58e5082018602c9873256bf18dbd21c2a
C2202 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_CARD27_DENSE118_CUSTODY_20261227.txt | 9c52380f3a97c43081bca63d6ba398d25a61500a3491f213e87d91342032f66f
C2203 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\sent_ORDER_CARD27_DENSE118_CUSTODY_20261227.json | e97f9ec289a4ae5a1f687f82b0cebc1acf94fa2ae4caefa8c23f35978aed6098
C2204 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\dense_origin_issue27.json | c2c303dba5cb08cf956747c0b56401ba7c3910fc4f127f2f3ac1ed9815950332
C2205 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\dense_origin_reason27.json | 2e1f76aeab5cc7404227ead08a65990db8b919cf47b49ede8614c8f1dbc6be28
C2206 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESOLVE_CARD27_DENSE118_HEX_20261227.md | 9584f8591a7feb419c93df18e1b34ccbcb9c4464a4157272261c9b757a922f48
C2207 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESOLVE_CARD27_DENSE118_HEX_20261227.txt | a48c479b6f1452e18aa5436c795ec1b822f37e9b37b1dca55309b9b80bd7b139
C2208 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\sent_RESOLVE_CARD27_DENSE118_HEX_20261227.json | 500c0271cd5025a726bd0929ae2deace0bbcf678b857e696ebeed9ee1cd7397d
C2209 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\dense_pre_version.json | abf6e79bed3cf7f6dd0277f466a7c0fc5568a716951e38eadc2e4146d635c18e
C2210 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_admin_receipts_2210_27.py | d5b7154e26019d730bdaf4ba9ee935c562f8f5b39a27aca01fe39ab0a4e80c6c
C2211 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_admin_receipts_2210_27.txt | b2bd0ead8db2d086d0b6a73b6610d078938045f6e60b940e2284d6ee37ede140
C2212 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESOLVE_CARD27_DENSE118_PLAN_20261227.md | 42b150c481667060862c9956b718b36b6f50795383d1af8455239a88f32fad19
C2213 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESOLVE_CARD27_DENSE118_PLAN_20261227.txt | 41864958d40249d4607e24a1d57fb7e09a35e7527fd60a0508b0e9d5b1b99459
C2214 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\sent_RESOLVE_CARD27_DENSE118_PLAN_20261227.json | de5b738935c279c9061fcdbe76ad2ac74e5a22e3df9c287025c1311d0df11e11
C2215 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\dense_exit27.json | e11b658d8cfc0188561d9ebddec267359e9bf710d0a220ae4e51da4b8a0805f7
C2216 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\dense_final27.json | 25b4404952103bae098cf1106023b3bcb0caad08f9df888e66f115c0aca22874
C2217 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_dense_status_vram_27.py | fc2f7c38ccdb6894446744f39dca5584ab73c5b6c23c5d302199ab8c3641ea77
C2218 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_dense_status_vram_27.txt | c54c32472df2285926012d2c9d28a06695e965aeae731cb95c957f0da65bd3ab
C2300 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\own_cards_bytes_27.jsonl | c91363b10752d1d5702324b560cffd9bd50384a9be77c5295e5e00ba33889d6c
C2301 | sha | T5\cl_mainline_coord_resume_20261226\takeover\scan_cards_bytes_27.py | 983c54fea91260f41e252d2ccf5a84a497b26a0ad7afd8a4a11a2bc074724516
C2302 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\scan_cards_bytes_27.txt | 50f196f175dd296798d918e652461073e9aab56a1f7570ff40d45ce8f36b5261
C2303 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_classify_cards_ops_27.py | a0bf872d785781c49c84812cba2e222a1ee9df3d8500a239bda05124c20efa93
C2304 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_classify_cards_ops_27.txt | f969e79987363585461b09344b3054aad3af2423716c44417305e4be9f09fbf3
C2305 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\read_page_input27.txt | cac2636b9a2a000cde8af7f0a1083103d3e10a2dcc09d79b0d324ea580d803f6
C2306 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\own_cards_tail_27.jsonl | ab8c6feecb3b7cb6b7790ff1c41e978cb9889248418f140f6843944704498cfa
C2307 | sha | T5\cl_mainline_coord_resume_20261226\takeover\scan_cards_tail_27.py | de59ee4b620b3facec5e3a99c260d164b566852dad8d185a7a738c68df06db00
C2308 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\scan_cards_tail_27.txt | b2bbb2ace40b215c17d88b67b3d70be73c029cae19abdf6ad2502fffbeae5a3f
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
```
