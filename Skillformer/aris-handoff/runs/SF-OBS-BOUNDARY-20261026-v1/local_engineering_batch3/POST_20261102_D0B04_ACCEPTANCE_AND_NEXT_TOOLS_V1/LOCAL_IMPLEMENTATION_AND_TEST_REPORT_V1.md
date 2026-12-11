# d0b04 验收修订与下一轮本地工具准备报告

日期：2026-11-02（Asia/Shanghai）  
合同：`SF-OBS-BOUNDARY-20261026-v1`  
状态：`LOCAL_IMPLEMENTATION_TESTED / PENDING_CLAUDE_CROSS_MODEL_REVIEW`

## 1. 范围与边界

- `d0b04-hold` 已按用户决定释放；首次可核验本机时刻为
  `2026-11-02T10:34:12.4261728+08:00`。释放记录 SHA-256：
  `03ffc90aa8081c464fc756c20a27909d08d1d6ae9c18c68181bba98c456034f3`。
- 本轮没有连接服务器，没有读取 DB、地图、mini、数值数组或另一主线文件，没有使用 GPU。
- 真实 `execution_policy.json` 没有修改；本轮结束前复核 SHA-256 仍应为
  `9d2dcd1fbe26678778799d766cbf1b6ee2e703f72b1f964de697fedb2b355f2a`。
- d0b04 既有执行、提取、账本、门禁和验收失败证据均未改写；只新增独立验收结果和释放记录。
- Claude 复审 PASS 前，不对 d0b04 调用 `record-result`，不初始化新真实 policy 条目，不运行下一批或任何服务器动作。

## 2. 第一部分：d0b04 验收器 v4

新增 `validate_full_batch_acceptance_v4.py`，SHA-256：
`7e077fd39738b254d1d5f929537e62d5fdd57d1b560c32c2566ce2a2d7e8d067`。

唯一的语义变化是：

1. 固定计划工具声明的父日志列表与真实 runtime 父日志列表之间，改为“无重复的精确集合相等”；
2. 缺一个、多一个、任一侧重复均拒绝；
3. plan、batch summary、events、runtime jobs、accepted parents 之间的真实运行顺序仍由 v3 的原检查严格比较，未放宽；
4. v1/v2/v3 依赖按固定 SHA 加载，其他检查完整继承 v3。

d0b04 本地只读验收结果为
`BATCH_ENGINEERING_ACCEPTANCE_VALIDATED_LOCAL_ONLY`：12 个父日志、12/12 工程接受、post-ledger revision 48；结果 SHA-256：
`b1c98a6539d7fda5d180ec68990c364055e3ff38259a1c02b11faefd33e153db`。
该结果不授权 loader、下一批或科学分析，也不自行判断整个占用窗口的释放。

正负例覆盖：真实 d0b04、同集合不同声明顺序、缺一个、多一个、计划侧重复、runtime 侧重复；6/6 通过。

## 3. 后续 bundle 的字典序规范

新增：

- `formal_scaleout_batch_builder_v5.py`，SHA-256
  `a7b1614f29af314fc58711940e68b61281f2ed221bf1583a1e5e6793dd61d2cd`；
- `prepare_scaleout_batch_v4.py`，SHA-256
  `db231cc9abd8bf5fe837d5c70318cc6d311bb5c308ecf3ecb1b100ac8d2469e9`。

v5 在调用固定 SHA 的 v4 前，拒绝重复父日志并对输入副本按父日志字典序排序；不修改调用方对象。其余 bundle 构建行为仍由 v4 实现。真实 d0b04 输入经该入口可生成字典序计划，同时原输入对象保持不变。

## 4. 上传脚本 1 MiB 传输上限

新增 `scaleout_batch_runner_v4.py`，SHA-256：
`a608442b8590b2a21a5d22d595ae0f62795ed5b3acee1ef117d415eec0fe646d`。

它固定加载 runner v3，只把 `MAX_SCRIPT_BYTES` 从 256 KiB 提高为 1 MiB。该值仅是本机向 SSH stdin 发送控制脚本的传输大小上限；不是 load、内存、PSI、读盘、输出、rchar、墙钟或任何实验资源门槛。测试确认除该常量外，入口和动作实现均来自固定 runner v3。

## 5. Bundle 核对脚本

新增 `validate_scaleout_bundle_v1.py`，SHA-256：
`f1ba384bb0f7b69b90ae7e71b044838b26fe7817cef58c506488f44f8cafedb6`。

失败返回非零，核对：

- plan/source/clock/ledger/冻结角色绑定和截止线；
- 每个父日志在计划角色内且账本状态为 `NOT_STARTED`；
- worker request 的路径与 SHA、工具 SHA、资源上限和 rchar 公式；
- `expected_extraction_argv` 与真实 worker 逻辑重建值逐项一致；
- `worker_argv` 与真实 driver 逻辑逐项一致；
- `CUDA_VISIBLE_DEVICES=` 恰好一次且值为空；
- 每份本地 extraction request、control policy 的字节和 worker request 绑定；
- 本机证据路径长度上限。

真实 d0b04 bundle 只读核对 PASS，结果 SHA-256：
`ba6ec4c9441299ab14f0726fdb4c79918865143ca8b06b025044f3dc441bf399`。负例覆盖非空 CUDA token 和路径超限。

## 6. 可重复使用的时钟测量

新增：

- gate v3：`c90b17ddc2edffbe2ef50d6c602232b332834205e57cc4d34d8113f3d82bf0d9`；
- runner v4：`3562bc24bd22376768712b6e68050a4e6264f85d921faf4ecc384fc10b958e01`；
- instance preparer v1：`b1f6cee4d7914affefa0e75f90716e2a0fce802041786f9bff6852a487fbbad4`；
- 通用未批准请求：`20d95523a7e8df9265209be9242d0cf127317878c42188fd8dcbd6c18e75f34c`。

每次测量由 preparer 生成新的、名称受限的 policy entry 和唯一记录目录；同一目录不能复用。gate/runner 本身无需每天改代码。测试使用真实 gate、真实 runner、真实 driver 的时钟验证逻辑，只替换最终 SSH `Popen`，覆盖两个不同实例、目录复用、错误目录、已释放占用、未担保占用和空窗口编号。现有生产时钟记录今晚约 19:56 过期；新工具没有初始化真实条目，也没有执行时钟测量。

## 7. A 批次验收脚本

新增 `validate_a_batch_acceptance_v1.py`，SHA-256：
`09acb6f2ee59b3e8649667cfd33845b4c5af92b06f27217fa0c38469dd83e4a2`。

脚本固定加载回执工具，要求：

- role 为 A，实际顺序一致；
- `records + formal_exclusions = extractor_grid`；
- manifests 恰为 inputs，拒绝 targets manifest 和非输入数值产物；
- `future_validity=UNCHECKED_A_INPUT_ONLY`；
- `A_future_read=false` 由固定回执工具校验；
- extractor v5 SHA 固定。

方法披露保留：`A_future_read=false` 只指未来坐标、朝向、物体数据和目标，不排除未来时间戳元数据；future lidar timestamp 是结构性输入，future ego-pose timestamp 可被 timeline 读取；非整数时间戳、跨分片冲突可以中止父日志，缺 ego-pose 行会使帧从 timeline 消失。

已存 calib08 工程证据 PASS，结果 SHA-256：
`c908aea12018759d63445d4e843468c4bda2c169956fd02cc8629363604224c9`。未打开数组；“没有 targets”同时以固定 extractor A 分支和新输出根的 manifest/数值产物白名单为依据，回执本身没有远端目录枚举能力，此边界已披露。负例覆盖网格不等式、targets manifest、future validity 错误和 extractor SHA 错误。

## 8. 历史首个 D0 元数据回执入口

目标固定为 `2021.05.14.00.01.18_veh-30`。新增：

- runner v1：`aa83c7db5f2ecfe379b1066bb4cbf64dcda5ff161503a8b0469786330de95ddb`；
- gate v1：`1041b4964545fa4c539dd2f9920a7ef526a1846bad68830fb7fe4f6bc5953f31`；
- 只读请求 v2：`aec3ed3e2e43aef2529e345003902695e380748eee40bb4293f16e7273fa7f0a`；
- 全锁 init 草案：`9d8d17de8bbc8d2dd716eb7226be9bdf5c3e5636c4b33ead1361d25d5e809fc3`。

runner 使用原始字节 stdin、`shell=False` 和固定 SSH argv。远端脚本在首次写本线控制目录前做四项预检；只安装三个固定控制文件，再以 `nice → timeout → env -i → choom → Python -E -s -B` 运行既有只读元数据回执工具。解析器要求完整 preflight、三条控制文件验证、工具 exit 0、固定 schema/status/role/边界和完整回执 SHA。测试使用真实 gate、runner 和脚本生成，只有最终 SSH `Popen` 被替换；另覆盖释放后拒绝和固定 init 与当前字节绑定。没有初始化真实条目或执行服务器动作。

## 9. 最终测试

解释器：`C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe`，Python 3.9，均以 `-I -B` 运行；stdout、stderr 和 exit code 先落盘至 `LOCAL_SYNTHETIC_TEST_ATTEMPT6/`。

- d0b04 验收器：6/6 PASS；
- bundle builder/verifier 与 A 验收：10/10 PASS；
- reusable clock 与首个 D0 metadata：6/6 PASS；
- 合计：22/22 PASS，三个进程 exit code 均为 0。

此前 `ATTEMPT1`–`ATTEMPT3` 的失败、`ATTEMPT4`–`ATTEMPT5` 的中间通过证据均原样保留；没有覆盖或删除历史。

## 10. 复审前状态

- d0b04：本地工程验收 v4 已通过，但 `record-result` 仍未登记；等待 Claude 跨模型复审。
- 新 runner、bundle verifier、时钟工具、A 验收器和首个 D0 metadata 入口：只完成本地实现与合成/已存工程证据测试，尚不可用于真实动作。
- 下一批、时钟重测、A 批次、首个 D0 回执及任何服务器动作均未授权。

