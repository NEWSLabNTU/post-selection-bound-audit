# V0 rchar ×1.1 本地版本化工具报告

状态：`LOCAL_TESTS_PASS_PENDING_CLAUDE_CROSS_MODEL_REVIEW`。本轮未连接服务器、未初始化或修改真实 policy、未读 DB/地图/数组、未使用 GPU。

## 1. 规则

- 原公式完整结果：`4*(S+M)+512 MiB+12 MiB*max_records`。
- 仅 V0：`ceil(原公式完整结果*11/10)`，全程使用整数运算。
- D0、A：与 v4 原公式完全相同。
- 物理读、输出、地址空间、fsize、I/O PSI、负载、内存、等待、角色、提取和协议规则均未改变。

## 2. 为什么 worker、supervisor 和 receipt 也必须出新版本

driver/preparer 生成上限；worker 会独立重算并拒绝不匹配的上限；supervisor 会再次重算实际执行上限；parent receipt 会核对 supervisor 的公式版本和推导。若只改 preparer，远端会在数据读取前 fail-closed，或验收时拒绝。因此 driver v14、worker v14、supervisor v11、receipt v5 与 runner v5 均另存新版本，旧版本不改。

## 3. 失败父日志的真实工程记录

固定本地证据 `supervisor_receipt.json` 中：旧上限 `27,438,284,800 B`，最终 rchar `27,468,113,416 B`。新公式得 `30,182,113,280 B`，可容纳该真实计量；这只是资源阈值，不代表重跑必定成功，也不改变数据或科学规则。

## 4. 本地测试

命令：`python -I -B .../test_v0_rchar_1p1_tools_v1.py`。结果：7/7 PASS。

- 真实失败回执计量被新上限容纳；
- D0/A 原值不变，V0 精确向上取整；非法角色和旧 V0 上限负例拒绝；
- worker 确实把 role 传给 supervisor；
- supervisor 包装层重算并在 receipt 记录 V0、新版本和新推导；
- preparer v6 使用 V0 最新账本的真实 NOT_STARTED 父日志生成本地 bundle，verifier v3、static v2 均通过；把 worker request 改回旧 V0 上限后静态检查非零拒绝；
- runner v5 在真实 policy 的副本和真实 v0b04 control-upload 入口上只走到 `ssh.exe` 的 `subprocess.Popen(shell=False)`，该 Popen 被替换，未连接服务器。

另尝试本机 WSL POSIX 包装链时，宿主返回 `Wsl/E_ACCESSDENIED`；没有提权、没有连接服务器，也未把该环境失败伪称为工具失败。Windows 合成 supervisor 路径已覆盖公式重算与回执升级。

## 5. 部署依赖与后续

新 `batch_sources_v4.json` 只替换 remote worker/supervisor/receipt 的路径与 SHA，其他数据、报告和控制 pin 保持。实际上传时新目录还必须包含新工具的固定旧依赖（worker v13/v12/v11、supervisor v10/v9、receipt v4/v3、formula v4/v5）；本轮未生成上传请求、未上传。

明日批次固定以 7 个必跑父日志为前缀（失败父日志新 attempt + 6 个未启动父日志），再加入后续 V0；按 1 MiB control-upload 上限分批。时间窗口等待用户明早确认，当前不生成 bundle、不 init。

