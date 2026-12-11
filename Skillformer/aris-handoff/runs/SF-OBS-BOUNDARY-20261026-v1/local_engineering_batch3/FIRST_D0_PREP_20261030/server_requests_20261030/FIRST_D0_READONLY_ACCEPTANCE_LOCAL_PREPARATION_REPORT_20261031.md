# 首个 D0 白名单只读验收：本地准备报告

- 时间：2026-10-31T10:10:11.3027976+08:00
- 合同：`SF-OBS-BOUNDARY-20261026-v1`
- 状态：`LOCAL_PREPARATION_COMPLETE_AWAITING_CLAUDE_REVIEW_ALL_EXECUTION_LOCKED`
- 自审：未执行
- 服务器连接：未执行

## 产物

1. 远端只读脚本 `first_d0_readonly_acceptance_v1.sh`
   - 7093 B
   - SHA-256 `61b7b086ee8841df8e3b05007e6b6c31e85d8d015409abe7fb95e92348e6c1f8`
2. 本地执行器 `aris-handoff/tools/first_d0_readonly_acceptance_runner_v1.py`
   - 28948 B
   - SHA-256 `48f18a7cdbd72078665362cafb633d7a903a19f930c23ad1bb6925d7b695f30e`
3. 执行请求 `FIRST_D0_READONLY_ACCEPTANCE_REQUEST_V1.md`
   - 9280 B
   - SHA-256 `5a62485aa405d663f277267c70770b3563018d651c9a3bbb20a44260902c42cf`

固定来源 `FIRST_D0_EXTRACTION_V6_ATTEMPT1/001_first_d0_extract.stdout.bin` SHA-256 为 `e544d6999f21252540469d169034c0adf24e30398fa0b9aa2eca54064da22875`；执行器以它作为提取时完整 SHA 的唯一来源。

## 设计边界

- 固定 14 文件白名单；无路径参数、无目录枚举。
- 逐文件上限合计小于 32 MiB 总上限；服务器先完整验证和读入，再输出二进制 bundle。超限或不完整时不截断冒充完整。
- 每个路径组件检查非符号链接；文件使用 `O_NOFOLLOW` 并复核 inode、类型和读取前后大小。
- 服务器脚本不写文件，仅写 SSH stdout/stderr；执行器使用 `shell=False` 和原始 stdin。
- 四项预检在回读前执行；远端 300 秒、本机 360 秒上限。
- 不读取 `.npy`、DB、地图、`data/h5` 或 `runtime` 路径，不运行 loader；只解析工程 JSON、文本、日志和 SHA 清单。
- 本地拆包后重算 10 个提取时工程文件 SHA；用户指定的 receipt/stdout/stderr/GNU time/output SHA/control SHA 六项缺一不可。四个 formal metadata 文件再与完整回读的 `output_sha256.txt` 对照。
- 确定性工程输出覆盖排除数及原因、三项计量及比例、每进程最终记录、RSS、GNU 墙钟、前后压力、stderr 完整文本和 HARD_LIMIT_PLAN_V4 第 7 节清单。

## 只做的检查

- CPython 3.9.13 `ast.parse`：PASS；未 import 或运行执行器。
- 第一次受限 WSL `bash -n`：在进入解析前因 `WSL/E_ACCESSDENIED` 返回 1；没有执行脚本。
- 对同一文件只提升本机 WSL 权限重做 `bash -n`：PASS，exit 0；没有运行脚本正文或连接服务器。
- 重新计算脚本、执行器、请求和固定 extraction stdout SHA：均与上述记录一致。
- 执行器内固定脚本 SHA、固定 extraction stdout SHA 与实际文件一致；请求文档中的执行器/脚本/stdout SHA 与实际一致。

## 后续门槛

下一步仅为 Claude 只读复审。复审 PASS 后仍须用户绑定请求、执行器、脚本和复审回复的完整 SHA 单独批准；当前所有服务器、回读、真实数据、loader、数值数组、DB、地图、安装和 GPU 开关保持 false。
