# 理想网格对齐交付：本地验证通过，等待 Claude 复审

2026-11-03，合同 SF-OBS-BOUNDARY-20261026-v1。范围是已登记的行键表示对齐，不改变 anchor 选择、eligibility、reason、历史/未来时间基准、K 规则、合同、预注册或统计方法。

## 已登记的读取一证据复审

原件位于 `POST_20261102_K_READ1_EXEC_PREP_V1/FULL_V2_AUTHORIZED_20261103_ATTEMPT1/CLAUDE_FULL_READ1_EVIDENCE_CHECK_RESPONSE_V1.md`，完整SHA `25987b4963f06b30afdeaf22c4328e743dc63dd931c80ceac08707b1e452f60e`，与用户缩写一致。审查者 Claude Opus5.5（claude-opus-5-5），Anthropic、cross-family、会话非fresh；工程证据核对PASS，已登记tracker。D2的307父全部MATCH、D4的352父缺pose均0，真实缺行计数义务完成。non-blocking“本次低负载约17分钟不代表未来”只登记。

## 新增版本与数据流

| 文件 | SHA-256 |
|---|---|
| formal_anchor_grid_rekey_v1.py | `7bf40973dc8e22ed3c1f4905170668b6f64f006963251a561336d4f88f8cf6ba` |
| formal_lidar_proxy_build_v2.py | `d0e200cc61041fe3af10414822fdac009ff0ceb827cb5990ef8fdad02588b783` |
| formal_anchor_inventory_assemble_v4.py | `4e84f00e74d2960e95ba79c8e1f62ee8ec48ae07eab50f42c66c35ad1fc83689` |

rekey仅接受checker v2 schema的MATCH映射，并与certificate逐父、逐网格核对；拒绝映射缺多/重复、非一一对应、摘要矛盾、非唯一偏移、anchor不符及输入行缺多。只替换grid_timestamp_us，D1的anchor_timestamp_us、eligible、reason原值逐条保留。输出action.mapping_acceptance固定映射的path/SHA，同时固定原D2/D1源、certificate、assembler v1和rekey工具SHA。由理想键查该映射可以唯一还原提取器键，不复制、截断或改写原映射。

原D2报告352父中的A仍在原报告，rekey只输出与certificate完全一致的307个D0/V0父视图，不伪造“原D2报告只有307父”。D1 adapter v1原字节及其receipt/身份/排除鉴别不变，重键发生在其已鉴别输出之后，未编写或执行新的真实数组读取流程。

builder v2会按SHA原输入重算rekey并逐字节核对；再完整保留旧builder的certificate重放、固定timeline/filter、逐理想网格覆盖和lidar_decision_sha256核对。新bridge同样重新验证rekey，D1仅接FULL_TIME_RULE，D2 proxy仅接LIDAR_PROXY；anchor被改或proxy判定SHA不符均拒绝。旧来源模式仍委托固定SHA的bridge v3处理。

assembler v1 SHA保持 `7b56455ced63e270ef516117db3b2638b389263bace9c027c0304a412beb548b`。新bridge调用它原有的行、覆盖和判定验证，不修改inventory/comparator schema。最终inventory原schema不带新的provenance字段；追溯链保存在rekey输出、builder输出、bridge action和manifest。另用真实assembler v1 CLI处理bridge内部同形的本地兼容metadata视图，结果与bridge逐字节相同。兼容视图的三个read=false表示该兼容输入由本地metadata转换得到；历史D2/D1来源仍在外层SHA链中，不能单独拿兼容视图当作新真实读取证据。

## 真实输入及 CLI 验证

本轮仅打开已在本地、用户明确批准的真实metadata证据：

- D2报告 `KR1/k_read1_fv2rd/ATTEMPT1/report.json`，SHA `c567cc90bff134d6341b33a0eff53719c9286a5e8c02cc44cc028d41279d01a5`。
- 同目录 `D2_CERTIFICATE_ACCEPTANCE.json`，SHA `a13a942fca7c7108e9208e8a373dba5fbf4c97d567b02f96924669067466d3a6`。
- full_v2 certificate，SHA `ab4916bd9c8c79dd5bccf4dd4715e6978b9aeea550ce0c12b8087854466176cd`；其原action及4个SHA固定本地timeline用于重放原proxy判定。

真实路径已走 rekey CLI→builder v2 CLI→bridge v4 CLI→未改assembler v1 CLI：**307父、167476行全部通过**，25238条null anchor保留，原anchor逐条一致。真实proxy inventory SHA `7ba27b1e97977d5235daefa84484dcf7899b190cc9671af02c3dbf3866591b0a`。原D2报告、acceptance、certificate与assembler v1的前后SHA一致。

FULL_TIME_RULE仍没有真实读取二输入。本轮合成两父D0/V0 fixture，提取器网格带49926/50019µs偏移；用真实store.write_group、store.manifest_bytes、formal_data_boundary_v3.canonical生成数组/manifest/排除/receipt，以真实reader v2、D1 adapter v1和checker v2 CLI生成上游输入。没有替换生产函数、validator或CLI。仅复用并调整合成DB/存储生成器，不作任何真实数组/排除读取。rekey后anchor/eligible/reason逐条不变，两侧均可接真实bridge、assembler v1与comparator v2。

## 结果与故障注入

最终PowerShell入口 `run_tests_v1.ps1` 已实际运行：exit0，**27条CLI调用，16条正例（包括合成reader正常exit3发现分支）、11条负例，全部符合预期**；子CLI合计约17.486秒。测试真实入口无替身，所有负例exit2且stdout为空。

| 负例 | 实际拒绝原因 |
|---|---|
| 映射非一一对应 | mapping is not one-to-one |
| acceptance非MATCH | acceptance must be checker v2 MATCH |
| 原D2一行anchor改动（同步输入SHA） | input anchor changed relative to mapping |
| 原D2缺行/多行 | input row count differs |
| rekey D2行改动后送builder（同步SHA） | rekey output changed relative to pinned inputs |
| rekey D1 eligible/reason改动后送bridge（同步SHA） | rekey output changed relative to pinned inputs |
| proxy eligible/reason改动 | lidar-proxy decisions differ from fixed timeline certificate |
| proxy anchor改动 | proxy anchor changed relative to rekeyed D2 |
| 行资源上限收紧到3 | certificate row count exceeds limit |
| 原输入SHA故障 | input SHA/size differs |

最终证据：`local_engineering_batch3/test-evidence/KG1_20261103_SHELL_A1/`，SUMMARY SHA `aa1366bcac17f29f398bf97d86897180424d1f8a5c8711491563976de23e1fd3`。每次CLI argv、工具SHA、退出码、耗时、stdout/stderr及其SHA在commands.json；action JSON和全部fixture保留。直接Python入口A2也27/27符合预期。A1曾因测试harness把合成reader的exit3完整报告当作应为空而停止；只修正夹具判定，A1原样保留、未清理，不是生产故障或服务器重试。

## 限额与后续授权

每个新工具只读本地SHA固定JSON/源码，成功输出stdout；失败非零、不输出部分结果。编译上限600秒、512父、2000000行、每输入/输出512MiB，spec 1MiB；新下游会拒绝上游rekey声明超过调用者限额。future server动作可以按同一spec和SHA闭包打包，但仍须另行执行链、复审和逐动作批准，本轮不部署。

两轮完整测试观察真实policy SHA前后同为 `2117168c5d0b9ba5f52fcccbe5b0a5c122d96a0354a42c74cc51d275dd0d33f9`，没有任何policy写入、init或open。没有连接服务器、读取真实DB/地图/mini/数组/排除文件、使用GPU，未触碰另一主线文件。主线V0批次从init到收尾期间，K线不得init/open任何真实条目；该禁令仍有效。本地测试不构成K冻结、读取二或K/A4/训练的批准。

当前状态：LOCAL_DELIVERY_READY / CLAUDE_REVIEW_PENDING。尚无本次新工具的Claude复审结论。
