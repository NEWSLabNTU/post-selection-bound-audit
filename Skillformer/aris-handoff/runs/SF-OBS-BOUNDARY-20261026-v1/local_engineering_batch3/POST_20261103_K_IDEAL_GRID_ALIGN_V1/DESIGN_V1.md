# K inventory 理想网格键对齐：本地交付设计

本轮仅改变行键表示，沿用已存 checker v2 的 MATCH 映射。anchor_timestamp_us、eligible、reason 不变；不重新选 anchor，不重算完整时间规则，不修改合同、预注册、统计方法或 K 规则。

## 接口与来源

1. `formal_anchor_grid_rekey_v1.py --spec ... --spec-sha256 ...`：action 固定原 D2 报告或已鉴别 D1 adapter 输出、checker v2 acceptance、certificate 和未改 assembler v1 的 SHA。acceptance 使用真实的一尾 LF；其余使用原生产 canonical 无 LF。D2 原报告的352父包含A；仅取与certificate完全相同的307个D0/V0父作为独立视图，原报告仍整份固定，原字节不改。D1 输入必须是原adapter模式、完整D0/V0范围；本工具不读取其数组、排除文件或receipt。
2. rekey输出单独schema，保存完整action、工具SHA和上游provenance。每行理想键可通过输出绑定的acceptance SHA反查原提取器网格，原D2/D1的SHA也保留。检查映射全局及逐父一一对应、与certificate精确覆盖、唯一父偏移/anchor偏差、MATCH状态和输入行无缺多；D1/D2的anchor还必须与映射一致。只替换grid_timestamp_us。
3. builder v2接收rekey D2；按固定SHA重新执行本地rekey转换并逐字节核对，拒绝改行输出。继续原builder的certificate/timeline/filter重放、逐网格覆盖和lidar_decision_sha256核对。输出声明D2历史元数据来源并绑定rekey结果。
4. bridge v4只为rekey D1→FULL_TIME_RULE、builder v2→LIDAR_PROXY新增来源处理。重新验证rekey及来源/anchor；调用固定SHA assembler v1的原覆盖与判定校验，最终inventory schema不变。旧bridge、builder、D1 adapter和assembler v1原件都不改。测试额外用真实assembler v1 CLI读取已验证的兼容metadata视图，和bridge输出逐字节比较；该视图作为本地适配产物，历史来源仍由原rekey/bridge动作绑定，不冒充真实FULL_TIME_RULE证据。

## 资源与失败

新工具只读SHA固定的JSON/源码，输出stdout；每动作上限600秒、512父、2,000,000行、每输入/输出512MiB，spec 1MiB。限额可收紧，不能超过编译上限；错误exit2且stdout为空，不重试/清理。以后服务器使用仍需独立动作批准及执行链，当前无服务器部署或初始化。

## 本地验证范围

真实侧仅使用已回传report SHA `c567cc90bff134d6341b33a0eff53719c9286a5e8c02cc44cc028d41279d01a5`、acceptance SHA `a13a942fca7c7108e9208e8a373dba5fbf4c97d567b02f96924669067466d3a6`、full_v2 certificate和原certificate动作的4份固定本地timeline；307父全部经rekey→builder v2→bridge→固定assembler v1验证。

FULL_TIME_RULE尚无读取二真实输入。合成D1 fixture使用真实store写法、formal_data_boundary_v3.canonical和真实D1 CLI，包含约50ms亚帧偏移；无真实数组/排除文件读取。合成checker v2 CLI产出MATCH映射；真实CLI故障覆盖非一一映射、非MATCH、行篡改，以及缺多行和SHA/限额错误。保留全部test-evidence。

主线V0批次从init到收尾期间，K线不得init/open任何真实条目。本轮只做本地工具、测试和报告，不能解除该互斥。
