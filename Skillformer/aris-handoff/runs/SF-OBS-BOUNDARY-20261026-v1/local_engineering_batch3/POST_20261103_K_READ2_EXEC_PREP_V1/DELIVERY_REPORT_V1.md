# 读取二执行链：本地交付通过，等待Claude复审

日期2026-11-03。合同SF-OBS-BOUNDARY-20261026-v1。本轮只本地实现、合成测试和登记；无服务器连接、真实DB/数组/排除读取、GPU、真实policy写入或init/open。v0b01收尾前K线互斥继续有效。

## 前置复审登记及R203

Claude理想网格工具交付回复SHA完整核对为 `030b47095a12879d65a7a07ae21c6538afaeeb30a85cb6d5a705b0593349c4dd`，与用户缩写一致。Claude Opus5.5（claude-opus-5-5）/ Anthropic / cross-family / 非fresh，PASS、0 blocking，已登记tracker。

两条non-blocking已记：旧harness全局真实policy SHA相等断言会因其他合法条目更新误报；R203是Claude复审产生，应保留并说明来源。`test-evidence/KG1_20261103_CLAUDE_REVIEW_R203`原样保留，27条CLI退出均符合预期，最终exit1是主线v0b01合法写policy触发旧断言，**不是工具失败**。本轮未修改已审旧测试；新测试只读一次真实policy快照，在副本及合成policy上操作，并在两动作间加入副本非目标条目合法更新，核对其保存且K链正常；不对持续更新的真实policy做前后全局SHA相等断言。详见PRIOR_REVIEW_AND_R203_PROVENANCE_V1.md及R203_COMMANDS_SHA_V1.txt。

## 实现及范围差异

新增common/gate/runner/remote/preparer、worker、D1 adapter v2、原因计数v3和本地pipeline；旧读取一v4及理想网格已审工具均不改。D1 v2唯一数据接口修复是从含A/D4的D2报告中取其D0/V0父范围，不再错误要求352父等于307父；其余receipt/manifest/身份数组/排除鉴别与提取器网格覆盖原样保留。diff已提供。

远端只跑D1及D0/V0/A原因计数，本地跑已批准的rekey→builder v2→bridge v4/assembler v1→comparator v2。A不进比较、不读A数组；只输出每父records、exclusions、by_reason、诊断比例，A records明确INPUT_ONLY_CANDIDATES_NOT_FINAL_FULL_VALID_A，A_future_validity=UNCHECKED。D0/V0计数与D1成功/排除和原因分布相互核对，A及D0/V0总数均核对原SHA固定回执。

采用gzip传输回执与3源码/spec，保留原2MiB payload；解压JSON32MiB、单上传源4MiB、解压后逐文件SHA及plain/single-link核对。不是上传timeline或完整D2：远端D2复用读取一自己的既有report.json（固定SHA，仅JSON），其22MB体积不适合原payload。此metadata路径在未来真实请求中单列，当前未连接读取。生产共311+N文件（307个D0/V0、N个已验收A回执、3源码、spec），N≤45；压缩后超限则停止，不拆动作或扩上限。

full生产计划必须覆盖固定307个D0/V0（含首个历史D0），每父有兼容ENGINEERING_ACCEPTED回执；缺少或部分scope拒绝。按V2的D3，A只计截至快照时全部已验收父日志，不额外要求45个A全部完成。计划固定完整45父A状态快照，含时间与来源说明，拒绝未知/缺项和遗漏已验收A；批准时重新确认快照代表全部当前已验收A。当前V0及真实catalog未齐备，**没有生成可执行真实full spec/plans**；preparer已用合成三角色catalog走真实CLI。真实budget/expiry/clock/hold须等用户决定，不把600秒合成预算当生产承诺。历史D0仍需D1既有manifest_v5格式兼容，不自动改格式/重提取。

附FULL_CATALOG_NOT_AUTHORIZED_TEMPLATE_V1.json：来自固定SHA读取一spec的307个D0/V0必需父，所有receipt路径/SHA均null；完整45父A快照均UNRESOLVED，须如实填写状态、时间、来源，并加入全部已验收A的receipt，不能直接执行。LOCAL_INPUTS_FULL_TEMPLATE_V1.json固定已存D2/acceptance/certificate/action的本地SHA。两者不是生产spec、计划或审批。FINAL_SCOPE_AND_PRESERVATION_CHECK_V1.json核对旧理想网格源码/测试及R203未变。

## 沿用门禁及新增终态

各动作独立init/open/runner一次/先close/验收/record-result，read必须同root/spec上传已登记PASS；结束全锁。upload不启用numeric/exclusion读取开关；read仅启用D1身份数组及排除的相应开关，B/GPU等未授权。新增批准事实：所有D0含历史首个D0及全部V0已验收、全部当前已验收A已列齐、K互斥由用户解除；模板均false，当前不可执行。

running=false五项全null交固定evidence v1校验；true仍固定T8。clock/quiet-window/expiry公式、固定transport、stdin二进制、shell=false、无重试/重连/清理保留。pressure、gate_flags、wait_gate、transport_once AST与读取一原函数完全相同，见MECHANICAL_CHECKS_V1.json。负载/PSI原阈值、30秒/两次/1800秒、SSH与报告上限不放宽。

完整回传后，原始report size/SHA、落盘SHA核对；本地pipeline产物和actions均存证。close后gate再次重跑所有本地转换/判定/比较，逐字节核验；read终态始终COMPARISON_REQUIRES_USER，即使比较MATCH也不能自动freeze K、放行A4/训练。失败、超时、超限或未知记FAILED_NO_RETRY。hold释放规则由未来具体批准决定，当前无真实hold动作。

## 正式验证

实际运行PowerShell入口run_tests_v1.ps1，最终证据在 `test-evidence/KR2_FINAL_POLICY_COPY_A1`，exit0、31项事件/断言全部通过；其中15条CLI事件、9次真实runner、4项真实gate拒绝、2项真实remote decoder拒绝、1项遗漏已验收A的plan loader拒绝；另验证生产D0/V0 partial scope被拒。上游fixture真实CLI另在source/commands.json。SUMMARY SHA `444f88b9df70eebae5444ee396bd01cfbd42f115921acb1879e969d2242ca472`。正例使用真实policy只读快照的工作副本，除两个测试目标和刻意更新的副本fixture条目外，原快照所有条目逐项保留；没有改真实policy。

真实worker CLI用生产store/manifest/canonical写法的合成D0/V0身份数组、排除与回执，另有只含排除JSON/回执的A（故意没有A manifest及数组）。D2由真实reader v2在合成三角色DB生成，checker v2产出MATCH；偏移49,926/50,019µs。A排除和回执直接使用formal_data_boundary_v3.canonical生成。计数器CLI及完整本地rekey/builder/bridge/comparator均实际运行，比较2条reason差异如实保留，不作materiality判断。

真实gate/runner在合成policy、真实长度remote路径和生产字节格式上走到SSH；唯一替换是SSH Popen。模拟回执由实际合成worker CLI报告投影到合成remote spec SHA，未替换验证器/业务函数；本地worker物理路径与SSH合成路径不同，不冒充真实服务器证据。压缩payload逐文件解码并验证原字节；合成上传7文件、payload上界约31KB<2MiB，精确值在positive/bundle/PAYLOAD_BOUNDS.json。

| 故障/条件 | 真实入口结果 |
|---|---|
| SSH超时 | runner exit2，FAILED_NO_RETRY，保留证据并close/record-result |
| 回传报告超128MiB | report return size exceeds cap |
| D1 anchor被改且回传SHA同步更新 | input anchor changed relative to mapping |
| A records计数被改 | reason counts differ from accepted receipt/diagnostic ratio |
| read无upload PASS | gate在SSH前拒绝 |
| K互斥未解除 / 全部验收未确认 | gate在SSH前拒绝 |
| running=false却夹带共存字段 | 固定evidence校验拒绝，Popen未调用 |
| 回执SHA故障 | 实际worker CLI exit2、stdout空 |
| 仅部分D0/V0 scope冒充生产计划 | 完整307父D0/V0 scope拒绝 |
| 已验收A在计数scope中遗漏 | 固定A验收快照与scope不等，拒绝 |
| 高熵回执使payload超过2MiB | 实际preparer CLI exit2，在SSH前拒绝 |
| gzip炸弹 / 非法gzip | 实际remote decoder在32MiB上限处拒绝 |
| 非目标policy条目在两个动作间合法更新 | 副本revision2保留，K链正常完成，无全局真实policy断言 |

开发试跑KR2_A1、KR2_SHELL_A1/A2/A3及最终KR2_FINAL_POLICY_COPY_A1均保留，不清理。全部测试记录在test-evidence，未使用真实KR2根。读取一真实报告、理想网格工具及原读取一代码未改；没有科学结论、统计方法/合同/预注册变更或真实动作授权。

## 交付状态

LOCAL_PREP_ONLY / CLAUDE_REVIEW_PENDING。设计、实际代码、diff、测试证据、未授权approval模板和真实请求草案均已齐备。当前缺的是未来真实catalog、预算和具体动作批准，不是用占位值可绕过的门槛。本轮新执行链尚无Claude复审结论。
