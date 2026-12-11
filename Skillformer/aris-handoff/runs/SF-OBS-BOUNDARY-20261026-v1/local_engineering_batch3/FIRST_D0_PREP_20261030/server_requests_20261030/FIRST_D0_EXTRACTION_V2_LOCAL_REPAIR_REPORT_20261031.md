# 首个 D0 提取请求 v2 本地修复报告

合同：`SF-OBS-BOUNDARY-20261026-v1`  
日期：2026-10-31（Asia/Shanghai）  
状态：`LOCAL_REPAIR_COMPLETE / AWAITING_CLAUDE_REVIEW / ALL EXECUTION LOCKED / NOT EXECUTED`

## 1. 起因与边界

Claude cross-family 复审 083 对 v1 判定 BLOCK，回复 SHA-256 为 `e9cd177075ce5835cb79ddcc19fc0abc99076b1f8041d465c6ea76c52eaddd5a`。本次只修复其指出的提取脚本预检、已测试环境、summary 记录数输出、runner pin/version 和执行请求说明；没有连接服务器、读取真实数据或 mini、安装依赖、使用 GPU、运行提取动作或进行自审。

083 已判定通过的两个控制文件保持逐字节不变：

- request JSON：`51a9eb19fca32dec6a3b79a1461e9a9e46e60540a08e460cf01a1a48b4f79e79`（4,681 B）；
- control policy：`f28110e5c29bffb055bcdba496df931324922188b2101c7e94dc97fc75ee3223`（2,141 B）。

旧 v1 提取脚本、runner v5 和执行请求 v1 也保持不变，SHA-256 依次为：

- `1f69128abdc2f22c50d24409791a51cd0f76e6dda1bae34ca4a4ce20369ff1a1`；
- `761f63a764bc80955fb7208ca8451160581d6ff22dc4c357e2e8c89563566656`；
- `ba9a6547bccc0a322fcf74f24e169cff55545a48701ac6d343eff39b351c1d92`。

## 2. 新文件与 SHA-256

| 文件 | SHA-256 |
|---|---|
| `first_d0_extract_execute_v2.sh` | `71b89750f92644d500ecba32aadd6f975da3fb7c5192f25ce84810be661bbd93` |
| `first_d0_server_request_runner_v6.py` | `51bc68c19b22000b0e44514814585f216a3e63cec9990ddc14ce2af5d82d76a8` |
| `FIRST_D0_EXTRACTION_EXECUTION_REQUEST_V2.md` | `296e2e5bb8780cddb67e3c0396da79781483ce95809aa10839ce259f8f8eafe2` |
| `FIRST_D0_EXTRACT_SCRIPT_V2_V1_FULL.diff` | `b8079fe5d3d82aef6912697a44d50b853f349bdcb4f0dfe97a68e61159b3b24a` |
| `FIRST_D0_SERVER_REQUEST_RUNNER_V6_V5_FULL.diff` | `34371248fc3d8c66a72c3793a4a7ae9c3d5f9a5bebeeed952c0e2248db7b8ca9` |
| `FIRST_D0_EXTRACTION_EXECUTION_REQUEST_V2_V1_FULL.diff` | `ab12e1f71d42f956e5647569325c36714a42ade650957f9f4542de82c19932c2` |

三个 diff 均与当时对相应旧/新文件执行的 `git diff --no-index --no-ext-diff` 正文逐字一致。

## 3. 修复内容

- v2 脚本在 `read_pressure` 输出解析后，于顶层逐项执行四个 `test -n`；随后要求 load 和两个 I/O PSI 值匹配 `^[0-9]+(\.[0-9]+)?$`、内存匹配 `^[0-9]+$`，全部通过后才进入 awk 门槛比较。
- `env -i` 使用已测试的 `PATH=/usr/bin:/bin`，并按 `deploy_server_v2.py` 的 `CLEAN_ENV` 设置 `XDG_CACHE_HOME=$WORK/tmp/home/.cache`、`XDG_CONFIG_HOME=$WORK/tmp/home/.config`、`MPLCONFIGDIR=$WORK/tmp/mpl`；其余原有环境项保留。
- summary 校验成功后向 stdout 打印 `ACTUAL_RECORDS=<整数>`。
- runner v6 保留 v5 的动作逻辑，只把提取脚本路径/SHA、policy entry、请求文档、记录目录、schema/import/usage 版本标识更新到 v2/v6。
- 请求 v2 明确：距另一主线下一次 preflight 或 launch 不足 30 分钟不得启动；批准时必须由用户确认该窗口满足；无法确认时同样不得启动。

## 4. 仅语法与 SHA 检查

- CPython `3.9.13` 对 runner v6 做 `ast.parse`：PASS；没有导入 runner，也没有调用 action。
- 本机 WSL Ubuntu-22.04 对 v2 脚本执行 `/bin/bash -n`：PASS；首次受限沙箱调用在解析前以 `WSL/E_ACCESSDENIED` 退出，随后仅提升本机 WSL 权限重做同一语法检查并返回 0。脚本正文从未运行。
- request JSON、control policy 和当前 `execution_policy.json` 做 JSON 解析：PASS。
- 全部列出的 SHA 重新计算；request JSON 与 control policy 保持原 SHA；三个完整 diff 与实时 diff 正文一致。

## 5. 当前门禁

地图复查仍未执行、未验收为 PASS。v2 请求只是一份候选执行合同，必须先经 Claude 复审 PASS，随后仍需用户分别批准地图相关动作、控制文件上传和真实提取。当前 upload/stat/map/extraction、服务器连接/写入、真实/mini 数据、安装、GPU 和自审开关全部为 false。
