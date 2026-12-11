# 复审 100 修复后的参数审计 v2

状态：`LOCAL_ONLY / PENDING_CROSS_FAMILY_REVIEW / NO_SERVER_ACTION / ALL_OPERATIONAL_SWITCHES_FALSE`

本审计把“实际运行验证”和“只读代码核对”分开。除明确写为“实际运行”的项目外，均不表示已在实验室服务器或真实 nuPlan 数据上验证。

## 1. 实际运行验证

| 项目 | 验证方式 | 结果与证据 |
|---|---|---|
| `map_recheck_execute_v2.sh` 的主链 | 在本机 WSL 使用脚本测试副本；只替换 `WORK` 和 `TOOL_SHA`，反向还原后与生产脚本逐字节相同 | PASS；`POST_REVIEW_100_ATTEMPT7/MAP_E2E/TEST_COPY_TRANSFORM_AUDIT.json` |
| 监督器和包装顺序 | 真实 `proc_io_supervisor_v4.py`；实际经过 `nice -> timeout -> env -i -> choom -> prlimit -> time` | PASS；同一 E2E 证据 |
| 新 output-root 语义 | `$RUN/visible_output` 在启动前不存在；报告仍写 `$RUN/report.json` | PASS；监督器完成，`visible_output` 未创建，`final_output_bytes=0` |
| 单文件输出计量 | 脚本实际写出并核对 report/stdout/stderr 大小 | 570 B / 83 B / 0 B；均小于 `--fsize=50,331,648` B |
| 地图工具报告 schema | byte-faithful 主链用 schema-compatible 替身；另在 `sf_server_cu128` 环境中用真实 `verify_server_parent_map_v4.py` 配合合成 SQLite/GPKG 运行 | 主链 PASS；真实工具合成测试 5/5 PASS，见 `POST_REVIEW_100_ATTEMPT8_REAL_MAP_V4` |
| runner summary 解析 | 把主链 stdout 交给真实 `scaleout_evidence_runner_v2.parse_map_summary` | PASS；E2E 结果中 `real_parse_map_summary_used=true` |
| `record-result` | 用 gate v5 对 policy 副本登记地图 PASS | PASS；E2E 的 `record_result_audit.json` |
| gate 状态机 | 用真实 policy 的逐字节副本执行 stat PASS、城市 PASS/FAILED、retry、34/35 分钟、未登记结果阻断 | 10 项检查全部 PASS；真实 policy 未修改，见 `POST_REVIEW_100_ATTEMPT9_REAL_POLICY_COPY/WORKFLOW/RESULT.json` |
| gate / runner 单元测试 | Windows Python 3.9，本地合成夹具 | gate 9/9、runner 6/6 PASS；见 `POST_REVIEW_100_ATTEMPT10_FINAL_UNIT` |
| Python 语法 | AST 解析 8 个 Python 文件 | PASS；见 `POST_REVIEW_100_ATTEMPT11_STATIC` |
| shell 语法 | 本机 WSL `/bin/bash -n` 检查三个新 `.sh` | 3/3 PASS；见 `POST_REVIEW_100_ATTEMPT13_BASH_N`。ATTEMPT12 是沙箱启动层 `Wsl/E_ACCESSDENIED`，未执行脚本并原样保留。 |

E2E 主链没有使用真实地图工具的原因已明确记录：生产请求 JSON 的 SHA 和服务器绝对路径固定，若在同一条 byte-faithful 链中换成合成请求，会额外改动不止 `WORK` 和 `TOOL_SHA`。因此真实 v4 工具另用合成 SQLite/GPKG 验证，不能把两项测试合称为一次真实服务器链路验证。

## 2. 只读代码与参数核对

### 2.1 地图执行脚本

以下参数已逐项对照 `map_recheck_execute_v2.sh`、`proc_io_supervisor_v4.py` 和 `verify_server_parent_map_v4.py` 的参数解析；其中包装链在合成 E2E 中实际运行，服务器绝对路径、真实文件身份和真实资源读数只做代码核对。

| 参数/约束 | 固定值 | 核对级别 |
|---|---:|---|
| Python 调用 | `-E -s -B` | 合成 E2E 实际运行 |
| supervisor `--record` | `$RUN/supervisor_receipt.json` | 合成 E2E 实际运行 |
| supervisor `--output-root` | `$RUN/visible_output`，启动前不得存在 | 合成 E2E 实际运行 |
| supervisor `--work-root` | `$RUN` | 合成 E2E 实际运行 |
| supervisor 轮询/清理 | `0.1 / 5 / 2 / 2` 秒 | 合成 E2E 实际运行 |
| 子进程墙钟 | `timeout -k 5 900` | 合成 E2E 实际运行 |
| 清洁环境 | `env -i`，`PATH=/usr/bin:/bin`，固定 cache/config/tmp，线程数均为 1，CUDA 不可见 | 合成 E2E 实际运行 |
| OOM 偏好 | `choom -n 1000 --` | 合成 E2E 实际运行 |
| 地址空间 | `prlimit --as=8589934592` | 合成 E2E 实际运行 |
| 单文件大小 | `prlimit --fsize=50331648` | 合成 E2E 实际运行；小输出未触发上限 |
| GNU time | `time -v -o $RUN/gnu_time.txt` | 合成 E2E 实际运行 |
| map tool 参数 | `REQUEST REQUEST_SHA REPORT` | 合成主链由 schema 替身接受；真实 v4 参数解析和合成 SQLite/GPKG 另测 |
| 压力闸 | `load1<=24.0`、`MemAvailable>=8,388,608 KiB`、PSI some `<=10.0`、full `<=5.0` | 合成 E2E 实际执行函数；真实服务器读数未测 |
| 读盘公式 | physical `S+M+2,147,483,648`；rchar `4*(S+M)+536,870,912` | 只读代码和四城请求算术核对；未对真实数据运行 |
| 输出约束 | `final_output_bytes=0`；report/stdout/stderr 各自 `<=48 MiB`，并落盘实际大小 | 合成 E2E 实际验证 |

四城的固定父日志、请求 SHA、`S`、`M`、请求字节数、顺序和报告路径由脚本/runner/policy 共同绑定。它们与已保存 full-stat 证据的对应关系是只读核对，不是本轮重新 stat，也没有打开真实 DB/GPKG。

### 2.2 gate v5

- 动作到允许开关集合写死在工具内，批准 JSON 不能传开关名：实际负向测试 PASS。
- `map-recheck` 硬门槛 35 分钟；另两项 20 分钟：34 拒绝、35 通过已实际测试。
- `open` 后未运行就 `close` 可同号重开；已运行但未 `record-result` 时下一次被拒绝：实际测试 PASS。
- stat 已 PASS 后拒绝重开；地图按固定城市顺序推进：实际测试 PASS。
- `record-result` 校验全锁、记录目录、SUMMARY 状态/SHA、验收报告、复审回复 SHA；PASS/FAILED 的写入及地图字段 pin 已实际测试。
- FAILED 城市只有 `approve-retry` 携用户原文才能转为 `RETRY_APPROVED`：实际测试 PASS。
- 按键更新、非目标条目相等、目标值外原始字节不变和审计文件唯一性：policy 副本实际测试 PASS。
- 复审 100 的 P3-4 仍按原决定保留：`open` 阶段只校验批准记录里的 review SHA 格式，具体回复文件在 `record-result` 阶段校验。请求文档要求用户批准文本绑定复审回复；本轮没有把这项记录误写为已修复。

### 2.3 runner v2 与上传脚本

- Windows 进程均 `shell=False`；远端脚本按原始字节 stdin 传输：只读代码核对，本轮未连接 SSH。
- map 的本机时间上限为 prepare 240 + SCP 300 + execute 1,200 = 1,740 秒；35 分钟窗口由 runner 和 gate 同时检查：代码核对，窗口拒绝路径实际测试。
- stat/readback 仍为 20 分钟：代码核对和拒绝路径测试。
- runner 在 finalize/map/readback 解析前先更新为 `*_RETURNED_PENDING_LOCAL_*` 状态：代码核对；异常状态单元路径已覆盖。
- stat 上传服务器目录按 attempt 编号：脚本和 runner 代码核对；没有服务器实际运行。
- stat prepare/finalize 的四项预检、SHA/大小/nlink/mode、原子改名：代码核对；没有服务器实际运行。
- map readback 的普通文件、4 MiB、非符号链接、单硬链接、三方 SHA：沿用未改 v1 脚本并做代码核对；没有服务器实际运行。

## 3. 本轮没有验证的内容

1. 没有建立 SSH/SCP 连接；不能声称网络、服务器目录、权限或真实远端工具 SHA 已验证。
2. 没有打开真实 DB、GPKG、nuPlan mini、数组、标签或 `data/h5`、`runtime`；不能声称四城真实地图复查已通过。
3. 没有测量真实服务器 load、内存、PSI、读盘量、时钟偏差或运行时间。
4. 没有运行模型、loader、GPU 或科学分析；这些准备不构成科学结论或后续动作授权。

