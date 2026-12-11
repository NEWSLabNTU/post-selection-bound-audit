# 复审 094 后 full-stat v2 本地准备报告

日期：2026-10-31。合同：`SF-OBS-BOUNDARY-20261026-v1`。

状态：`LOCAL_PREPARATION_COMPLETE / NOT_SELF_REVIEWED / PENDING_CLAUDE_CROSS_FAMILY_REVIEW / ALL_EXECUTION_LOCKED`。

本轮只做本地版本化、文档和机械检查。没有连接服务器，没有运行 stat、runner 主入口、真实数据、mini、安装、GPU、loader、模型或科学分析。

## 1. full-stat 第一次尝试保持原样

`FULL_STAT_EXECUTE_V1_ATTEMPT1` 仍存在且未修改。它在初始压力预检以 `load1=162.72`、I/O PSI some/full `31.81/17.38` 停止；stat 工具未启动。用户决定不重试，等待负载回落。

旧执行器 `scaleout_server_request_runner_v1.py` SHA-256 仍为 `eec570b62df6d6bb7795f113f4b6eb22fd233de57519d34c114d99f3f78f9930`。

## 2. 执行器 v2

- 文件：`aris-handoff/tools/scaleout_server_request_runner_v2.py`
- SHA-256：`588531bff9d976e222a2a6fd418eea43d6948771782c7aa02eb32b85f244ac47`
- 相对 v1 完整 diff：`SCALEOUT_SERVER_REQUEST_RUNNER_V1_TO_V2_FULL.diff`
- diff SHA-256：`cccb5d1d9f034b1b59e761e60a144c9135ba1d52b4022001515c988244777a45`

v2 从 policy 字段 `full_stat_attempt_number` 读取尝试号，拒绝布尔、非整数、零或负数；证据目录固定展开为 `FULL_STAT_EXECUTE_V2_ATTEMPT<n>`，目录已存在或为符号链接时在连接前拒绝。当前候选 `n=2`，目录不存在。tools-upload、stat-request-upload、服务器命令、报告解析和验收逻辑未改；full-stat summary schema 与 usage 名称只更新版本标识。

机械检查：CPython 3.9.13 AST PASS；正整数 2 路径 PASS；`0/-1/True/False/"2"/2.0/null` 共 7 个无效值全部拒绝；由相同相对路径命令实时生成的 diff 与落盘 diff 逐字节一致。第一次 diff 核对错误地用绝对路径调用 `git diff`，仅因 diff 路径标签不同触发本地 AssertionError；没有运行被测入口或修改任何产物，随后按请求对应的相对路径命令重新核对 PASS。

## 3. 动作三请求 v2

- 文件：`SCALEOUT_FULL_STAT_ACTION3_EXECUTION_REQUEST_V2.md`
- SHA-256：`a30363733918c50478b79153bfbf5205eaa0421c7e1053537bfb705b43e1686a`

请求明确：预检失败只结束当次批准，不产生批准之外的新权限；每个新编号仍需用户明确批准一次。命令记录和 canonical 请求未改：

- `full_stat_execute_v1.sh`：`114d7d687a47ca1cf666f69e4f0e066f55caf87766f73245e658c7487cc8bffe`
- `FULL_STAT_REQUEST_V3_20261031.json`：`098d537442ecb117abe9461a546e59bff1049a0f552d6a4aebd6374c22c01647`

请求仍是 `NOT_APPROVED / NOT_EXECUTED`。

## 4. policy 按键更新

没有使用文本补丁修改 policy。专用更新器先解析完整 JSON，只修改顶层键 `post_review_091_scaleout_preparation_20261031`，并用 JSON decoder 定位该键的原始 value span；写回时原样保留目标值之前和之后的全部字节。

- 更新 payload SHA-256：`2960f79a6b731ecdedacff2296252f71afdf7d95c547bff85830b5700380d7d0`
- 更新器 SHA-256：`53b4dfb42587a815c993628d3101555040091ff9855aad217a16a608bdb61625`
- policy 更新前 SHA-256：`309cf2e8bdeb8b55b7e680face02e087bad2b89a3505d45c5f2f55f436e3046d`
- policy 更新后 SHA-256：`887a9edd4c24f24c60920423daeb32f8663d21663cbb080d120cdfe6c3e895a4`
- 审计：`POLICY_KEYED_UPDATE_AUDIT_POST094_V1.json`
- 审计 SHA-256：`7ae3d68c4f49623ead4248488b2e267d5006154900102b36e1248b2ab6a8e2ad`

审计结果：45 个非目标顶层条目的 JSON 值全部相同，canonical aggregate 前后相同，顶层键顺序相同，目标 value 之外的原始前缀/后缀字节相同。目标条目仅有 8 个键发生值变化或新增：`status`、`latest_user_instruction_verbatim`、`full_stat_attempt_number`、`conditional_local_preparation_started`、`conditional_local_preparation_reason`、`full_stat_v2_preparation`、`design_v8`、`claude_cross_family_review_status`。

全部服务器、stat、提取、数据、安装、GPU、loader、模型、科学分析和自审开关保持 `false`，`execution_forbidden=true`。

## 5. 设计 v8

- 文件：`FULL_EXTRACTION_DESIGN_DRAFT_POST094_V8_20261031.md`
- SHA-256：`2fad311e1d83e5411dae1fa0fe20dc3601383d9ed13f6d15e78517c6593a4a1e`
- v7→v8 完整 diff SHA-256：`d11393385ba566dcbd874d9fa5349d5ae39d0d7adef18c5906c0a7ec4a59c31e`

第 7 节把错误的 30 分钟改为与 driver/worker 一致的 2,880 秒（48 分钟）。时钟余量固定为 300 秒：批次 request 中的真实开始截止时间和下一主线动作时间均先减 300 秒；在已测服务器约慢 240 秒时，服务器侧仍保留约 1 分钟额外余量。无法取得可信偏差或慢时钟绝对值超过 300 秒时拒绝启动并交用户决定。

## 6. 后续

本报告、runner v2、请求 v2、两个完整 diff、policy 更新审计和设计 v8 交 Claude 做 cross-family 复审。本轮未自审；复审 PASS 也不自动授权服务器连接或 full-stat。下一次尝试仍需用户对确切编号、文件 SHA 和服务器静默状态单独批准。
