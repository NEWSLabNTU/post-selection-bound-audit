# 首个 D0 提取：白名单只读验收请求 v1

**合同：** `SF-OBS-BOUNDARY-20261026-v1`  
**状态：** 仅本地准备完成后送 Claude 复审；**尚未获用户执行批准，不得连接服务器**  
**目的：** 只回读首个 D0 已有运行目录中的工程元数据，完成请求 v2 第 7 节和 `HARD_LIMIT_PLAN_V4_DRAFT.md` 第 7 节验收；不做科学分析。

## 1. 固定前提与绑定

- 首个 D0 动作二当前状态必须为 `REMOTE_COMMAND_EXIT_ZERO_PENDING_SEPARATE_READONLY_ACCEPTANCE`；不得先登记正式 PASS。
- 远端运行目录固定为：

```text
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/runs/first_d0_extract_v1_20261031_attempt1
```

- 本地执行器：`aris-handoff/tools/first_d0_readonly_acceptance_runner_v1.py`
  - SHA-256：`48f18a7cdbd72078665362cafb633d7a903a19f930c23ad1bb6925d7b695f30e`
- 原始字节脚本：`first_d0_readonly_acceptance_v1.sh`
  - SHA-256：`61b7b086ee8841df8e3b05007e6b6c31e85d8d015409abe7fb95e92348e6c1f8`
- 提取时本机 SSH stdout：`FIRST_D0_EXTRACTION_V6_ATTEMPT1/001_first_d0_extract.stdout.bin`
  - SHA-256：`e544d6999f21252540469d169034c0adf24e30398fa0b9aa2eca54064da22875`
- 执行器从该固定 stdout 解析完整的提取时 SHA；不以手抄前缀代替。
- 唯一新本地记录目录：`FIRST_D0_READONLY_ACCEPTANCE_V1_ATTEMPT1`，启动前必须不存在。
- 执行前必须由 Claude 对本请求、脚本、执行器和静态检查记录给出 PASS，再由用户绑定三者完整 SHA 单独批准。Claude PASS 本身不是执行授权。

## 2. 服务器固定白名单和大小上限

服务器脚本不列目录，不接受路径参数，只处理下列 14 个固定普通文件。每个文件及从运行根开始的路径组件均以 `lstat` 检查非符号链接；文件以 `O_NOFOLLOW` 打开并复核 inode、普通文件类型和读取前后大小。任一文件超过上限或读取不完整，整个动作失败；不截断后冒充完整。

| 标签 | 相对运行目录的路径 | 上限 |
|---|---|---:|
| `supervisor_receipt.json` | `supervisor_receipt.json` | 2 MiB |
| `stderr.bin` | `stderr.bin` | 4 MiB |
| `stdout.bin` | `stdout.bin` | 4 MiB |
| `gnu_time.txt` | `gnu_time.txt` | 64 KiB |
| `preflight.txt` | `preflight.txt` | 64 KiB |
| `postflight.txt` | `postflight.txt` | 64 KiB |
| `supervisor_exit_code.txt` | `supervisor_exit_code.txt` | 4 KiB |
| `hard_limits.txt` | `hard_limits.txt` | 64 KiB |
| `output_sha256.txt` | `output_sha256.txt` | 2 MiB |
| `control_sha256.txt` | `control_sha256.txt` | 1 MiB |
| `summary.json` | `formal_output/D0/summary.json` | 1 MiB |
| `inputs_manifest.json` | `formal_output/D0/inputs_manifest.json` | 2 MiB |
| `targets_manifest.json` | `formal_output/D0/targets_manifest.json` | 2 MiB |
| `exclusions.json` | `formal_output/D0/exclusions/2021.05.14.00.01.18_veh-30.json` | 4 MiB |

正文总上限为 32 MiB。14 个文件全部验证并完整读入内存后，才输出一个带 magic、8 字节 header 长度、JSON header 和顺序正文的二进制包；异常发生在输出正文前。脚本只写 SSH stdout/stderr，**不在服务器上写任何文件**。

固定检查 `summary.json.pending`、`inputs_manifest.json.pending`、`targets_manifest.json.pending` 是否存在，但不打开它们，也不列目录。

## 3. 明确禁止

- 不读取任何 `.npy` 或其他数值数组；`output_sha256.txt` 中即使列出数组路径，也只解析文本中的路径和 SHA，不打开对应文件。
- 不打开 DB、地图、`data/h5` 或 `runtime`；不列这些路径。
- 不运行 loader、提取器、训练、GPU、mini、stat、地图工具或任何科学分析。
- 不读其他父日志或角色。
- 不创建、修改、chmod、移动或删除任何服务器文件；`server_write_authorized=false`。
- 私钥路径不写入项目文件、命令记录或回执。

## 4. 传输、预检与确切命令

执行器固定使用 Windows OpenSSH，`shell=False`；脚本以 `rb` 原始字节写入 SSH stdin，stdout/stderr 二进制直接落入唯一新本地记录目录。远端使用 `nice -n 19`、`choom -n 1000`，不使用 SCP。

脚本在回读任何白名单文件前执行四项预检，并在顶层验证非空和数值格式：

- `load1 <= 24.0`
- `MemAvailable >= 8,388,608 KiB`
- I/O PSI `some avg60 <= 10.0`
- I/O PSI `full avg60 <= 5.0`

任一不满足即退出，不回读证据。远端 timeout 300 秒，本机等待上限 360 秒。

未来获批后的确切本机命令：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\first_d0_readonly_acceptance_runner_v1.py' 'first-d0-readonly-acceptance'
```

等价 argv：

```json
[
  "C:\\Users\\12254\\AppData\\Local\\Programs\\Python\\Python39\\python.exe",
  "-I",
  "-B",
  "D:\\Codex\\Skillformer\\aris-handoff\\tools\\first_d0_readonly_acceptance_runner_v1.py",
  "first-d0-readonly-acceptance"
]
```

执行时 policy 只能打开 `runner_action_execution_authorized`、`readonly_acceptance_execution_authorized` 和 `server_connection_authorized`；`server_write`、真实数据/正式提取、loader、数值数组、DB、地图、上传、stat、mini、安装和 GPU 必须全部为 false。

## 5. 本地完整性检查

执行器先验证二进制 framing、固定白名单、逐文件上限、总上限、非写入/非列目录/非数组/非 DB 地图/非 loader 标志，再按 header 长度完整拆包；存在尾随字节或正文短缺都失败。

下列 10 个工程文件必须与提取时 `001_first_d0_extract.stdout.bin` 中的完整 SHA 一致；其中用户指定的 6 个必需项以粗体标明，缺一不可：

- **`supervisor_receipt.json`**：`a1da6895b0edf710cad333aa07fb4d4e0b27cab9646b943cf4e77b9b08b92148`
- **`stdout.bin`**：`40041f202d47ce25e1eb46637c3785962da6c8857324073b099236d64632b7a3`
- **`stderr.bin`**：`d9467a5e5ae86f2f983cb11f176c3d91264da551ac72edd0b49d3897e5436567`
- **`gnu_time.txt`**：`6df8e4b639824935804464eff1069fbff19529a273a23cefb5e4b290cdefd7f0`
- `preflight.txt`：`2686f759fe5e1e83b316f8d287666bace21efec5ef9f923b17cbf0c35266b399`
- `postflight.txt`：`a68688740d9589dde4cd84b75a561294c93714dceb0172185eb2c9b5753ecf4a`
- `supervisor_exit_code.txt`：`9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa`
- `hard_limits.txt`：`188be76ce39812326bb38427767c9518aa5f3624f053fb75ec6ddfce42d22310`
- **`output_sha256.txt`**：`74b0bf077b02450c7da285283ffda87f19dbd4be520331ff7af9ccfe1846ac5f`
- **`control_sha256.txt`**：`afa92b38af87f35a8ce27d3071486090528500adad502f9a8ae34fa54c6d396a`

`summary.json`、双 manifest 和 exclusions JSON 的本地 SHA 必须分别匹配完整回读的 `output_sha256.txt`。`control_sha256.txt` 必须逐项等于已冻结的 request、policy、freeze、parents、contract、supervisor v4 和地图报告 SHA。

## 6. 工程验收输出

确定性检查通过后，执行器才在本地证据目录写出 14 个原始副本和 `ENGINEERING_METRICS.json`。该 JSON 必须包含：

- `records`、正式 `exclusions`、原因分布、`exclusions == 248 - records` 的布尔结果；
- `final_cumulative.read_bytes`、`rchar`、`final_output_bytes`、三项上限及比例；
- v4 receipt 的每个进程最终 waitid/proc-io/wait4 记录和物理 I/O 零/非零交叉核对；
- GNU time 最大 RSS、墙钟时间，以及 wait4 记录中的最大 `ru_maxrss_kib`；
- preflight、postflight 四项压力；
- `stderr.bin` 的完整 UTF-8 内容、是否为空，并保留“须在最终报告中作上下文判断”的标记；
- `HARD_LIMIT_PLAN_V4` 第 7 节逐项布尔结论；
- 完整 output/control SHA 文本解析结果和远端非写入边界标志。

最终人工验收报告必须逐字呈现 `stderr.bin` 完整内容并作工程判断，不能只写“非空”；必须报告上述所有数值与每个进程记录。只允许工程核对，不打开数值产物做科学分析。

## 7. 成功、失败和权限边界

- runner exit 0 只表示白名单回读和确定性检查通过；仍须按本节形成最终报告，逐项核对 `HARD_LIMIT_PLAN_V4` 第 7 节后，才能由记录决定是否登记首个 D0 正式完成。
- 任何预检、路径、类型、大小、传输、SHA、JSON、计量、pending 或解析失败：立即停止；不重试、不清理、不放宽，不授权 loader。
- SSH 断线或本机 timeout：记录 `REMOTE_STATE_INDETERMINATE`，不重试；后续动作另行决定。
- 无论成功或失败，执行返回后立即重新上锁，再读取本地回执。
- 本请求不授权服务器连接或执行；Claude 复审 PASS 后仍需用户以本请求、执行器和脚本的完整 SHA 单独批准。

## 8. Claude 复审范围

只读复审下列三项及静态检查记录，不运行服务器动作：

1. `first_d0_readonly_acceptance_v1.sh`
2. `first_d0_readonly_acceptance_runner_v1.py`
3. 本请求

重点确认：固定白名单无逃逸、无服务器写入、四闸失败关闭、大小上限不截断、二进制 framing 完整、六项强制 SHA 及其来源、output/control SHA 绑定、未读取数组/DB/地图且未运行 loader、HARD_LIMIT_PLAN_V4 第 7 节指标完整。发现问题只报告，不顺手执行或连接服务器。
