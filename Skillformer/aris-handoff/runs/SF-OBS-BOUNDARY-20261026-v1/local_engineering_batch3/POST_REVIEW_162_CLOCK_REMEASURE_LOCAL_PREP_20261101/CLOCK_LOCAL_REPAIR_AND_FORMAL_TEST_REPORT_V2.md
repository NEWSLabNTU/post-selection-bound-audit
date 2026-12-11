# 时钟重测 runner v2：本地修复与正式测试报告

状态：`LOCAL_ONLY / TEST_PASS / PENDING_CLAUDE_REREVIEW / REAL_POLICY_NOT_INITIALIZED`。

## 1. 复审 163 与修复边界

Claude Opus 5.5（Anthropic，cross-family，会话不是 fresh）有限核对判 `BLOCK`，唯一
blocking 是 runner v1 把派生 `driver_formula` 写进 `clock_measurement.json`，而真实 driver
只接受 clock tool 的七个字段。回复 SHA：
`112211d71b55285d1851d35444db5f53c1b6a99463f0ef6eef5f6132dbb48ecd`，已归档为 trace
163。其余固定条目、一次性 SSH、公式、首批 deferred 决定与旧字段审计结论均获确认。

本轮保留 runner v1、请求 v2、init v1、测试 v1 和全部旧证据，只新增：

| 产物 | SHA-256 |
|---|---|
| `aris-handoff/tools/scaleout_clock_runner_v2.py` | `7f6c1fbeb373bc91de52844f81e6c707495ead5dae55bd6005d6253664bea932` |
| `SERVER_CLOCK_REMEASURE_REQUEST_V3.md` | `e043dd4addd665ebc6032a311d04b8a6a7ad3580ac56ddb17dea6e84283b2ec1` |
| `CLOCK_POLICY_INIT_V2.json` | `b877800b08250142c993ac33dae3c4a17d0c5ab9be4d938241476052e6d88833` |
| `test_scaleout_clock_policy_to_ssh_boundary_v2.py` | `f5e0adbb3e3926836a7dced80629a00a27a38134e6d9bf6ebf5a1215dbabc3b5` |
| `FIRST_8_D0_PRELAUNCH_MISSING_AND_CLOCK_DEPENDENCY_REPORT_V2.md` | `d638f0614e76b5bd18e0d70d25dfaf21859f28cf733f7b85d826dbf5f8a37304` |

固定 gate v1 未改，SHA 仍为
`a4aee7bf8f152988da46a635164678c14ce3438b20e84ae09d2d2a177d7bc902`；旧
`scaleout_light_runner_v4.py` 仍为
`fdc29f937093df71fa4b8ce319b527c39f7213ad1c9877f80701a9c178e5eeaf`。

## 2. runner v2 的精确变化

`clock.measure(run_ssh)` 的返回对象不再被修改。成功时：

- `clock_measurement.json` 只写原始七字段结果；
- `driver_formula` 作为 SUMMARY 顶层字段，包含固定表达式、左值、PASS 布尔值和固定 driver
  来源 SHA；
- 公式仍精确为 `offset - ceil(round_trip) - 30 >= -300`；
- 公式失败时不写时钟记录，SUMMARY 仍保留失败公式证据；
- SSH、`shell=False`、一次性/no-retry/no-cleanup、占用门禁和记录目录均不变。

请求 v3 明确要求正式验收把 runner 原样记录交给真实 driver，并写明：driver 在每个父日志
前重新检查 24 小时年龄；首批极端上界 6 小时 24 分，因此建议在首批启动前 17 小时内
测量。init v2 只更新 runner v2 和请求 v3 的 SHA，未写入真实 policy。

## 3. 正式本地测试

解释器：
`C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe -I -B`
（CPython 3.9.13）。证据目录：`CLOCK_POLICY_TO_SSH_BOUNDARY_TEST_V3/`。

- 9/9 PASS，exit code 0；
- stdout SHA `edef20830beb6a9fd0e55bc91c7ff5efe5f2b580a1eaba91feee02c79d11df9e`；
- stderr SHA `3ebc437f84388c7cf7a3c73928c542dd46278686c95661780d18058b41f5bb34`；
- exit-code SHA `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa`。

测试使用真实 gate v1、真实 runner v2、真实 policy 的字节副本和真实
`formal_scaleout_driver_v11.validate_clock_measurement`；只在唯一 SSH `Popen` 处替换
sentinel/fake process，没有网络连接。覆盖：

1. 精确到达 `ssh.exe ... /usr/bin/date -u +%s.%N`，`shell=False`；
2. 合成服务器慢约 240 秒，runner 产物恰好七字段，原样交给真实 driver 后接受；
3. 约慢 400 秒时公式失败关闭，只启动一次，不生成时钟记录；
4. request SHA 错误；
5. 另一主线窗口只有 19 分钟；
6. 占用已释放；
7. 占用未由用户担保；
8. `occupancy_window_id` 为空；
9. 多出第 4 个 true 授权开关。

每项都复核真实 policy 和旧 light runner SHA 不变；临时 policy/record 根在测试后删除。
runner v1 的历史失败/通过证据没有覆盖或删除。

## 4. 首批新增门槛

新版缺项清单新增：真实 runtime bundle 生成后，必须用真实 full-batch gate、
`scaleout_batch_runner_v2.py`、真实 `formal_scaleout_driver_v12.run_batch` 和 policy 副本，
只替换 worker SSH 的 `Popen`，走到 worker SSH 启动前。该门槛尚未实现；它依赖新时钟记录
和真实 bundle，不能用当前规划 spec 代替。

首个历史 D0 仍 deferred 到首批之后；本轮没有制作 receipt runner/gate。calib04 继续锁定。

## 5. 执行边界

真实 `execution_policy.json` 准备前后 SHA 均为
`c2b581871c3d50834d1c22e02e4c1f9a059eb79ff99573d1c0908b9873218f4a`；没有初始化时钟
条目，没有打开开关。没有连接服务器、读取真实数据/mini/数组、查询 GPU、安装或运行
实验。Claude 重审 PASS 后仍须由用户明确决定，才能仅初始化完全上锁条目。
