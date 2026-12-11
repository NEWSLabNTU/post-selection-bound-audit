# d0b04 登记与下一轮本地工具最小修复报告 v2

日期：2026-11-02（Asia/Shanghai）  
合同：`SF-OBS-BOUNDARY-20261026-v1`  
范围：仅本地记录、实现、合成测试和已存工程证据核对；未连接服务器，未读取 DB、地图、mini、数值数组或另一主线文件，未使用 GPU。

## 1. Claude 回复核对和归档

两份源回复的 SHA-256 均与用户给定值一致：

- d0b04 验收 PASS：`2f30467f905c143da8f0a969e2e88a659659ddf554917d320eeb26e3da31b609`；归档为 trace 173。
- 下一轮工具 BLOCK：`d6fb8b2f805777d63c6dde4695b599bc6d5d7249eab2ca8e49e05351358140f6`；归档为 trace 174。

审查者记录为 Claude Opus 5.5（Anthropic，Claude 家族），相对 Codex 作者为 cross-family；会话不是 fresh。

## 2. d0b04 的一次性 record-result PASS

写入前真实 policy SHA-256 已核对为：
`9d2dcd1fbe26678778799d766cbf1b6ee2e703f72b1f964de697fedb2b355f2a`。

仅对 `scaleout_batch_d0b04` 的 `batch-extract` 执行了一次 gate v9 `record-result PASS`。结果：

- 验收报告 SHA-256：`b1c98a6539d7fda5d180ec68990c364055e3ff38259a1c02b11faefd33e153db`；
- Claude 回复 SHA-256：`2f30467f905c143da8f0a969e2e88a659659ddf554917d320eeb26e3da31b609`；
- 写入后 policy SHA-256：`3344ab2eb10b7a72ffbc3c97688ae04d42848bf84496e0ba49bfbf7c9be07adb`；
- 审计文件 SHA-256：`c9288404d7740ecbafb47188984b38d77641a86ba4e2b3eb80ff38a5c4e3445d`；
- 审计记录 `true_authorization_switches_after=[]`、`execution_forbidden_after=true`，目标条目的 `active_action=null`；
- 其余 67 个 policy 条目逐项相等。

真实 policy 全局仍有两个本轮开始前已存在的历史布尔字段为 true：`first_D0_transport_fix_v2_20261030.upload_attempt2_explicitly_authorized` 和 `stat_only_server_connection_authorized`。它们不属于 d0b04 目标条目，本轮没有修改；d0b04 的动作授权开关已全部关闭。

## 3. B1：preparer 的 1 MiB 上传脚本上限

新增 `prepare_scaleout_batch_v5.py`，SHA-256：
`dff55d049c950f4eec67d07bde41f4c7124afb1c5f7853c74cc35886904f956c`。

它固定加载 v4，只把继承的上传脚本上限设为 `1 << 20`；没有改变负载、内存、I/O、时间或数据读取门槛。

正式回归使用 D0 账本 revision 48 的真实下一批 14 个 `NOT_STARTED` 父日志，生成的 `control_upload.sh` 为 361,734 B（大于旧 256 KiB、小于 1 MiB）。测试实际走过 preparer → gate v9 init/open → runner v4，并只在 SSH `Popen` 边界用替身中止；`shell=False`，没有建立网络连接。另有负例确认超过 1 MiB 时拒绝。

## 4. B2：严格 bundle 核对器

新增 `validate_scaleout_bundle_v2.py`，SHA-256：
`dc9cc4b5aba1f24b1aea073262b3505fe77cb4745d0f70f3871d89fa712555ee`。

相对旧报告第 5 节作如下更正：v1 虽调用 `driver.build_worker_argv`，但丢弃了返回值，没有逐项比较；v1 也没有完整复现 worker 的字段集合、gates、时间与磁盘检查。因此旧报告中“worker_argv 与真实 driver 逻辑逐项一致”和“按真实 worker 逻辑核对”的表述不成立。

v2 的边界是：

- 用真实 `driver.validate_plan` 核对 plan，仅把尚无真实动作授权的 `validate_policy` 换成明确哨兵；
- 用当前真实时间检查时钟有效期，并要求固定账本为角色账本目录的最新 revision；
- 对 worker request 做全部本地可复现的 schema、字段集合、gates、磁盘余量、目录布局、evidence、stat/map SHA、时间截止线和 binding 核对；
- 核对固定远端 worker request 路径；
- 核对 `upload_list.json`、manifest、脚本内嵌字节和 1 MiB 上限；
- 用相同输入调用确定性 builder，在临时目录重建并逐字节比较 extraction request、control policy、worker request、plan、上传清单、manifest 和脚本；
- 不声称在本机执行了服务器端文件身份、DB 或地图检查。

基线 revision 48/14 父日志 bundle 通过，生成脚本 361,734 B；测试证据报告的最长本机证据路径为 133 字符。以下 Claude 表格中的每个漏检项均有独立负例并被拒绝：request 的 hard load、disk reserve、额外字段、stat SHA、map SHA、deadline；plan 的 hard load、disk reserve；错误远端 worker request 路径；control policy 额外授权；extraction request 额外字段；空上传清单；过期账本；另保留路径上限负例。

## 5. B3：A input-only 完整工程验收

新增 `validate_a_batch_acceptance_v2.py`，SHA-256：
`021038d4a788b1a656f7ef2757f93dc8da13a86d64c94c708b6cca48f5f1eeb2`。

相对旧报告第 7 节作如下更正：v1 允许 spec 任意提供回执工具和 timeline，因此“固定加载回执工具”及其硬编码的执行保证不成立；v1 也没有覆盖账本转换、control-upload、plan/clock、runtime/handshake、门禁和资源限额的完整证据链。

v2 现在：

- 只接受回执工具 v3/v4 的固定 SHA 白名单，并要求与 worker request 中实际签发回执的工具 SHA 相等；
- 只接受四个已固定 timeline payload SHA；
- 复用已复审的通用 chain、父日志配对、control-upload、plan/clock、runtime、timeline grid 和资源限额检查；
- 保留 A-only 条件：只有 inputs、无 targets、`records + formal_exclusions = extractor_grid`、`future_validity=UNCHECKED_A_INPUT_ONLY`；
- 保留方法披露：`A_future_read=false` 仅表示未读未来坐标、朝向、物体数据和目标，不表示未来 lidar/ego-pose 时间戳元数据未读；跨分片冲突、非整数时间戳和缺 ego-pose 行的既定影响仍披露。

负例覆盖假回执工具、未批准 timeline、账本转换缺失、worker 结果与回执 SHA 不一致。已存 calib08 在不打开数组的前提下通过完整本地证据链，结果状态为 `A_INPUT_ONLY_FULL_CHAIN_ENGINEERING_ACCEPTED_LOCAL_ONLY`，结果 SHA-256：
`9980eb26ed42c35f87620da6e00d91efd071750424a7d8c20682c309e85cfc44`。

这不等于科学结论，不授权 loader、真实 A 批次或下一步操作。

## 6. 同轮非阻塞修复

### 6.1 历史首个 D0 元数据回执

新增等待式 runner v2，SHA-256：
`e3f7b2ccd3ae701294ea82cb705cb29f6c35750fa560a38a22b5d5ce810a52f0`。

四项门槛和阈值不变；首次不合格时继续采样，最长 1,800 秒。只有连续合格后才进入目标身份检查和首次写入；始终不合格时有界失败且不会进入回执工具主体。远端/本机上限相应固定为 2,520/2,580 秒。未初始化真实条目，未执行服务器请求。

请求 v3 SHA-256：`ab8e90646d7ef6b72bc8e32a23c72a27d2f03df64bbb1c16db164fb9084fcfda`；init v2 SHA-256：`6523ed901a2dc4c5104e251b3d40ad803c6f0110a48334aa00e54f805e565614`。

### 6.2 可重复时钟条目长度

新增 gate v4、runner v5、instance preparer v2，SHA-256 分别为：

- `ae1ab23726b11b15d44d7bba7ca2d2c1a9a817d4f7bdf511bb927d77cc1a623b`；
- `4d56c5ae4fe00160d9184f4ae8df96957c9489f287ca8fdbcc1fced8ebedb1ab`；
- `7bf365a4ba7ae5f49fd66774ac19c4436bb07e6ff07022963bbda8e9b6ecce6d`。

实例后缀限 1–9 个小写字母、数字或下划线，最终 entry 名最长 34 字符；9 字符正例通过，10 字符负例拒绝。通用未批准请求 v2 SHA-256：`7ba9e26f9ca1cf8970d397527d5171ceaeb1ea6a7ec19d918182378a744007db`。未初始化真实条目。

## 7. 测试与证据

解释器：Windows Python `C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe` 3.9.13，使用 `-I -B`；WSL bash 5.1.16 仅用于本机合成脚本测试。测试输出和退出码直接落盘，历史失败尝试均保留。

- B1/B2：`TEST_PREPARER_BUNDLE_V2_ATTEMPT7`，17/17 PASS，exit 0；stdout SHA `2e048a073d3b1a227a756d11eee482290896e28e2532d59d59b5f094ddf96711`，stderr SHA `1976179c0daabc144d1a1c646b9563c45b6037e2dc5f017d0acc23861ba3a833`。
- B3：`TEST_A_ACCEPTANCE_V2_ATTEMPT3`，5/5 PASS，exit 0；stderr SHA `7e6c08e38812639dc5b4e7b2b3fe73538097bf6c649ace46616ac66b6019262b`。
- 等待式门禁/时钟长度：`TEST_WAITING_METADATA_CLOCK_V2_ATTEMPT3`，6/6 PASS，exit 0；stderr SHA `82d4ba86a6162640131dac378c473c7b5cc617255a8822e8bea10d2ea607f866`。
- 10 个本轮 Python 文件均通过只读 `compile(...)` 语法检查。

测试边界：SSH 启动只在本机用 `Popen` 替身截断；没有替换 preparer、gate、runner、driver 的被测路径。首个 D0 元数据脚本的回执工具主体仍是合成替身，真实服务器回执不在本轮授权内。

## 8. 当前状态与授权边界

- d0b04 已登记为工程 PASS；数组未打开，loader 未运行，不是科学结论。
- 新工具仅完成本地实现和测试，仍等待 Claude 一轮 cross-family 复审；在复审 PASS 前不得视为生产可用。
- 未创建或初始化下一批、时钟、A 批次或首个 D0 元数据的真实 policy 条目。
- 本轮没有授权或执行下一批、时钟重测、A 批次、首个 D0 元数据、K、A4 或训练。
