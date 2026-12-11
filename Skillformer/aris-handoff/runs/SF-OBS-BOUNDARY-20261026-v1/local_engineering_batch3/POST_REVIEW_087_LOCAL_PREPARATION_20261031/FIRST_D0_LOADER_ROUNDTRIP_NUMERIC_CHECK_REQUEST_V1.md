# 首个 D0：loader v6 往返与数值工程检查请求 v1

**合同：** `SF-OBS-BOUNDARY-20261026-v1`  
**状态：** `LOCAL_PREPARATION_ONLY / PENDING_CLAUDE_REVIEW / NOT_AUTHORIZED`  
**边界：** 两个服务器动作均未获批准；本文件不得据此连接服务器。

目的仅是验证已通过 086 工程验收的首个 D0 产物能由 087 已通过的 loader v6 完整加载，并报告数值完整性工程量。数组此前未检查，loader 此前未运行。本请求不计算误差、不跑模型、不评分、不形成科学结论。

## 1. 固定文件与 SHA-256

| 文件 | SHA-256 | 用途 |
|---|---|---|
| `aris-handoff/tools/formal_data_load_v6.py` | `fad526dd182859e6d8b64a95b4ff10d08fc3977329372cb929aa4da54893e5c2` | 087 已 PASS 的 loader |
| `aris-handoff/tools/first_d0_loader_check_runner_v1.py` | `3b42347199b592ce92f5c780ee13c5e03b87e42790b2a0fb2de7c521d90cb7dc` | 两动作独立门禁、`shell=False`、原始字节 stdin |
| `FIRST_D0_LOADER_CHECK_REQUEST_V1_20261031.json` | `d1ea06487e1fe718d2e08b1976e2e324745f8653dfe60c10dbbaebfad245f7ef` | loader 的精确 artifact/request 字节 |
| `FIRST_D0_LOADER_CHECK_CONTROL_POLICY_V1_20261031.json` | `76d220eb4605de21354701a95dc2b1faa00bf14c56d4f3a7ffc0982aa5e8fd53` | loader 的候选内部授权字节 |
| `first_d0_loader_v6_upload_prepare_v1.sh` | `92446013b0796893f00958ac7b77a991099d6b64095962fef0c144146c36fd66` | 动作一写入前预检 |
| `first_d0_loader_v6_upload_finalize_v1.sh` | `1d573449881deb6b7b8caf5378d6c9bd631d92ba1676a632341a7497ec83277c` | 动作一回读 SHA、mode 400、单硬链接、原子发布 |
| `first_d0_loader_numeric_check_v1.sh` | `81300972cee2dcd617f50a17e70ce25ea6d98e485087c84056bc47ab81212f1e` | 动作二只读 loader 与数值检查命令记录 |

候选 control policy 中 `formal_data_extraction.authorized=true` 只是 loader v6 API 所需、并被本请求 SHA 绑定的**输入字节**，不是当前执行授权。真正动作还必须在 `execution_policy.json` 中记录本文件及全部上述 SHA、Claude PASS、用户对单一动作的明确批准，并只打开该动作所需开关。候选 policy 于 `2026-11-03 23:00:00+08:00` 到期；过期即拒绝，重新准备和复审，不能现场延长。

## 2. 共同预检、传输和禁止项

两个动作都通过 Python runner 以 `shell=False` 调用固定 Windows OpenSSH/SCP argv。所有远端 `.sh` 均以本地文件的原始字节直接写入 SSH stdin，不由 PowerShell 传递命令文本。私钥路径不写入项目、命令记录或回执。

每个远端步骤在任何目标读取/写入前都执行并解析四项预检：

- load1 ≤ 24.0；
- MemAvailable ≥ 8,388,608 KiB；
- I/O PSI some avg60 ≤ 10.0；
- I/O PSI full avg60 ≤ 5.0。

四项必须非空、格式合法且同时达标；否则停止，不重试、不清理。两动作均使用 `nice -n 19`、`choom -n 1000`、干净环境和 `CUDA_VISIBLE_DEVICES=`，不使用 GPU，不安装依赖。

不得读取或列出另一主线的 `data/h5`、`runtime`，不得打开 DB、地图、mini 或其他父日志，不得运行提取器、训练、K、模型或评分。所有服务器路径均固定在 `/mnt/disk1/thsxw/skillformer_obs_boundary_v1` 内。

## 3. 动作一：单独上传 loader v6（需单独批准）

动作一不走 `deploy_server_v2.py`，不重跑部署自测，也不改现有 v5 文件。唯一目标为：

```text
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/code/aris-handoff/tools/formal_data_load_v6.py
```

SCP 只先写同路径 `.partial`。prepare 要求目标和 partial 均不存在；finalize 再执行四闸，核对完整 SHA、普通文件和单硬链接，设置 mode 400 后原子改名。任何 SCP/finalize 失败保留 partial，停止并由用户决定，不自动清理或重试。

loader v6 不复制依赖。动作二使用 `sys.path.insert(0, "$WORK/code/aris-handoff/tools")` 从既有、已部署的同目录解析：`formal_data_boundary_v5`、`formal_data_load_v3`、`formal_data_store_v5`、`formal_time_grid_v3` 及其 v5 依赖。loader 的 `validate_tools()` 会在打开 artifact 前按 request 中 12 个既有文件的 SHA 逐一回读核验；loader 自身再由 `loader_sha256` 独立核验。

未来获批后的确切本机命令：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\first_d0_loader_check_runner_v1.py' 'loader-v6-upload'
```

等价 argv：

```json
[
  "C:\\Users\\12254\\AppData\\Local\\Programs\\Python\\Python39\\python.exe",
  "-I",
  "-B",
  "D:\\Codex\\Skillformer\\aris-handoff\\tools\\first_d0_loader_check_runner_v1.py",
  "loader-v6-upload"
]
```

本地唯一记录目录为 `FIRST_D0_LOADER_UPLOAD_V1_ATTEMPT1`，启动前必须不存在。prepare、SCP、finalize 的本机等待上限分别为 240、180、240 秒。runner exit 0 仍须逐项核对三步 returncode/stream、finalize stdout 的完整 SHA、mode 400 和单硬链接，才可登记 `loader_v6_upload_status=PASS`。

本动作允许服务器写入 loader v6/partial；`real_data_read`、`numeric_array_read`、`loader_execution`、动作二均必须保持 false。

## 4. 动作二：loader 往返和数值检查（需再次单独批准）

前置条件：动作一已独立验收 PASS；086 工程验收和 087 loader PASS 均以完整回复 SHA 记录；当前 policy 只打开动作二。动作二脚本在服务器上不创建、修改、chmod、移动或删除任何文件；SSH stdout/stderr 只落本机唯一证据目录 `FIRST_D0_LOADER_CHECK_V1_ATTEMPT1`。

固定读取范围：

- loader v6 和 request 中固定的 12 个 v5 依赖；
- 冻结记录、`parents.csv`、研究合同；
- 首个 D0 已验收目录的 `summary.json`、inputs/targets manifests、exclusions；
- manifests 精确列出的 inputs 和 targets `.npy`。

请求和候选 policy 的精确字节以 base64 固定在命令记录中，运行时先重算 SHA；服务器不保存这两个控制文件。所有 artifact 路径和 manifest SHA 都来自已回读的首个 D0 工程证据。

检查顺序：

1. `InputSequence(... role="D0", authorization_key="formal_data_extraction")`；
2. `load_targets(... inputs=InputSequence)`；
3. `InputSequence.recheck()`；
4. 在相同已认证 target manifest 下，用 `formal_data_store_v5.load_group` 再读取 target 字段作工程统计，并断言其 `xy` 与 loader 返回完全相同；
5. 关闭 memory maps。

loader v6 在打开数组前要求 canonical `summary.json` 存在并绑定对应 manifest；验证 frozen role、request/policy、12 个 v5 code SHA、loader v6 SHA、manifest SHA、父日志角色和 summary provenance。`InputSequence` 验证输入记录和历史时间；`load_targets` 验证 inputs/targets 身份集合、30×2 finite target，以及 anchor/history/future 的完整时间规则与非重叠。因此只有完整调用返回时，报告才写 `time_validation_pass=true`。

只输出以下工程量：

- inputs/targets 记录数及对齐布尔值；
- 每个存储字段的 shape、dtype、元素数、NaN/+Inf/-Inf 计数；
- 数值/布尔字段的最小值和最大值；字符串标识只报告 unique 数和排序值摘要，不输出原始最小/最大字符串；
- `agent_valid_mask`、`map_valid_mask` 的有效比例（分母是 store v5 完整 padded mask）；
- loader completion gate、recheck 和时间校验是否通过。

目标 `xy` 的范围只作数值完整性工程检查；不与预测比较，不计算 ADE/FDE/误差、cell、聚类、统计显著性或任何科学指标。

远端 Python 被 `prlimit --as=8 GiB`、600 秒 timeout 包裹；外层远端 bash 660 秒，本机 runner 720 秒。SSH 断线、timeout、解析失败或 loader 拒绝均不重试、不清理、不推断成功。

未来获批后的确切本机命令：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\first_d0_loader_check_runner_v1.py' 'loader-numeric-check'
```

等价 argv：

```json
[
  "C:\\Users\\12254\\AppData\\Local\\Programs\\Python\\Python39\\python.exe",
  "-I",
  "-B",
  "D:\\Codex\\Skillformer\\aris-handoff\\tools\\first_d0_loader_check_runner_v1.py",
  "loader-numeric-check"
]
```

本动作需要 `server_connection`、`real_data_read`、`numeric_array_read`、`loader_execution`；`server_write`、upload、DB、地图、mini、formal extraction、model、scientific analysis、installation、GPU 必须全部为 false。

## 5. 动作二验收

runner exit 0 不是最终登记。返回后立即重新上锁，再检查：

- SSH returncode 0、无 transport error、stream complete；
- stdout 是唯一一个完整 canonical-compatible JSON，schema 正确，无尾随非空内容；
- inputs、targets 均为 239 条且身份对齐；
- completion gate、recheck、时间校验均为 true；
- 全部 numeric NaN/+Inf/-Inf 总数分别为 0；
- 每个字段 shape/dtype 与 store v5 spec 一致；
- `no_model_execution=true`、`no_error_metric=true`、`no_scientific_analysis=true`、`server_write=false`、`gpu_used=false`；
- stderr 逐字保留并作工程判断。

任何一项失败都不登记 loader 往返 PASS，不授权 K、训练或其他父日志；报告后停下，由用户决定。

## 6. Claude 复审范围

复审只读下列文件和 087 的代码 PASS，不执行任何动作：runner、三个 shell 记录、request JSON、候选 control policy、本请求和参数核对报告。重点确认：

1. 两动作独立门禁，所有当前开关为 false；
2. upload 不走部署脚本且只写本线 loader 路径；
3. `shell=False`、原始字节 stdin、四闸失败关闭；
4. 数值动作无服务器写入、无 DB/地图/h5/runtime、无模型/指标；
5. loader v6 的参数、authorization key、request/policy、manifest/summary/code SHA 绑定均能被代码接受；
6. 统计覆盖用户要求且不会泄漏数组内容。

Claude PASS 仍不是执行授权。动作一和动作二必须分别由用户绑定本文件、runner 和对应脚本的完整 SHA 批准。
