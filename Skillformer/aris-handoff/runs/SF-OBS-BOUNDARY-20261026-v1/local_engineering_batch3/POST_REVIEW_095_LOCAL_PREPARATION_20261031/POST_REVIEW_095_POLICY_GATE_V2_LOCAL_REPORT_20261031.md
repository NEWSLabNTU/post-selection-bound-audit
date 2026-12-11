# 复审 095 后 policy 开关更新器 v2 本地报告

日期：2026-10-31。合同：`SF-OBS-BOUNDARY-20261026-v1`。

状态：`LOCAL_IMPLEMENTATION_AND_SYNTHETIC_TEST_PASS / NOT_SELF_REVIEWED / PENDING_CLAUDE_CROSS_FAMILY_REVIEW / REAL_POLICY_UNCHANGED`。

本轮只做本地代码、合成 policy 测试和记录。没有连接服务器，没有运行 full-stat，没有读取真实数据或 mini，没有安装、GPU、loader、模型或科学分析。

## 1. 复审 095

Claude Opus 5.5 cross-family 复审 095 回复 SHA-256：`141ab79329c0343a07c8c86ef6c5fd32ae59639451745cd378de95f30f6917a4`。复审为同一 Claude 会话、非 fresh。执行器 v2、动作三请求 v2、policy 按键更新 PASS，设计 v8 算术 PASS；本轮只修复其 P2-1。P2-2 的 300 秒余量代码化明确延期到 full-stat PASS 后的校准准备，不修改 driver v3 或 worker v2。

## 2. 更新器 v2

- 文件：`update_execution_policy_target_v2.py`
- SHA-256：`92fdc3c6fd8f2ad86b52477ffe4f7eb20b2e236e972d475eeb4fa529765452a5`
- 相对 v1 完整 diff：`UPDATE_EXECUTION_POLICY_TARGET_V1_TO_V2_FULL.diff`
- diff SHA-256：`e5e419d63c67e294242f23bb5c42996e39a39b5c132365aa2cdf597d296033f5`

解释器：`C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe`，CPython 3.9.13。

### open

- 只接受从完全关闭状态打开；19 个顶层授权开关的集合必须与复审版本完全一致。
- 打开后恰好四项为 true：`runner_action_execution_authorized`、`server_connection_authorized`、`full_stat_execution_authorized`、`metadata_identity_read_authorized`；第五项或任何其他授权开关为 true 均拒绝。
- `execution_forbidden=false`。
- runner 绑定 `588531bff9d976e222a2a6fd418eea43d6948771782c7aa02eb32b85f244ac47`；approved/reviewed request 均绑定 `a30363733918c50478b79153bfbf5205eaa0421c7e1053537bfb705b43e1686a`。
- 写入复审 095 SHA、用户批准原文和第二次 `other_mainline_*` 确认值。
- `full_stat_attempt_limit=2`、`full_stat_attempts_started=2`，并拒绝 `full_stat_attempt_number` 不是整数 2 的 policy。

### close

- 只接受经过上述 open 形状的 policy；四项授权恢复 false，其他授权本来就必须为 false，`execution_forbidden=true`。
- 命令行不接受手工 `expected-before`；必须从指定 open audit 的 `policy_sha256_after` 取得并再次与 policy 完整 SHA 比较。

两种模式都：拒绝已存在或为链接的审计输出；验证 expected-before SHA；只替换目标顶层 value span；比较所有非目标条目、top-level 顺序、canonical aggregate，并逐字节验证目标值前后的原始前缀和后缀；用 pending 文件写回后再次读取验证。

## 3. 合成测试

- 测试文件：`test_update_execution_policy_target_v2.py`
- SHA-256：`444efde0d2596362e5018784ae1205a329310e4e778759d86fc2d5e770f94894`
- 证据目录：`SYNTHETIC_POLICY_GATE_V2_TEST_ATTEMPT1`
- 唯一运行：exit code 0，5/5 PASS，1.841 秒。

覆盖：

1. open→close 完整流程及 close-before SHA 来自 open audit；
2. 第五个授权开关 `gpu_authorized=true` 被拒绝，policy 字节未变，未生成审计；
3. expected-before SHA 不符被拒绝；
4. 审计文件已存在时拒绝且不覆盖；
5. close 后四个开关与其余授权全部 false，`execution_forbidden=true`。

证据 SHA-256：

- `stderr.bin`（unittest 5/5）：`8f3f1161b511f596aee346daf8a761864ac5ea75319c86c1827853a605b1061b`
- `stdout.bin`（0 B）：`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- `exit_code.txt`：`5feceb66ffc86f38d952786c6d696c79c2dbc239dd4e91b46729d73a27fb57e9`
- 完整流程 open audit：`7527eac4a4ff6d39ce5d33020b6e026a90bbab7003bf76213549d8dd001f44e5`
- 完整流程 close audit：`2637adafb61f891e0a96bf8539583897e88f12df21a79f69ad8d2bd43fae350d`
- 真实 policy 未变证明：`e46466dcb82dae83e2bbf601aaa0b17a2937e360df748f69ac952260a4c95549`

真实 `aris-handoff/config/execution_policy.json` 在测试前后 SHA-256 均为 `887a9edd4c24f24c60920423daeb32f8663d21663cbb080d120cdfe6c3e895a4`。更新器的每次测试输入都位于合成证据目录，没有把真实 policy 作为更新目标。

## 4. 边界与下一步

本轮没有生成真实 open/close 审计，没有用户执行批准原文，也没有打开任何真实授权。driver v3、worker v2 均未修改。

下一步仅把更新器 v2、完整 diff、测试与本报告交 Claude 复审。PASS 后仍需用户对 full-stat 第 2 次尝试单独明确批准；批准时再生成真实 approval JSON，并先用 open 模式更新、运行返回后立即用 close 模式重新上锁。
