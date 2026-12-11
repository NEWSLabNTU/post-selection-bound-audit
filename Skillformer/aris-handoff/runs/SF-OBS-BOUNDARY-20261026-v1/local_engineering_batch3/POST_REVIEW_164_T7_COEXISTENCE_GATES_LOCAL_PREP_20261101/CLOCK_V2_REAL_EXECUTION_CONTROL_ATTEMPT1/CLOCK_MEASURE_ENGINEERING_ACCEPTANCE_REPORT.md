# 时钟重测 v4 工程验收报告

状态：`ENGINEERING_ACCEPTANCE_PASS / POLICY_RESULT_PENDING_REVIEW / HOLD_NOT_RELEASED`。

## 执行边界

- approval 记录完成：`2026-11-01T19:56:17.5541232+08:00`；SSH 实际开始：
  `2026-11-01T19:56:40.532268+08:00`，相隔约 23 秒，满足 4 分钟限制。
- SSH 实际结束：`2026-11-01T19:56:41.251268+08:00`；没有落入或跨越
  `20:25–20:35`、`22:25–22:35` 或次日 `08:55–09:05` 的禁入时段。
- 唯一 runner 运行一次，exit 0；唯一 SSH 运行
  `/usr/bin/date -u +%s.%N`，没有重试、清理或自动重连。
- runner 返回后先执行 gate close；close audit 时间为
  `2026-11-01T19:56:48.285882+08:00`。随后才读取运行证据。
- 未读取 T7 的 `terminal.json`、`ps` 或目录，未读取数据、GPU、bundle，也未写服务器。

## 请求第 4 节逐项验收

1. **PASS**：SSH returncode 0；`transport_error=null`；未超时；stderr 为 0 B。
2. **PASS**：stdout 为 `1793533960.247984010\n`，21 B，完整符合固定正则与单换行。
3. **PASS**：round trip 为 `0.7190000000118744 s`，位于 `[0,10]`。
4. **PASS**：真实 validator 从原始 `server_output`、`local_before_utc` 和 RTT 重算 offset，
   得 `-241 s`，与记录一致。
5. **PASS**：`-241 - ceil(0.7190000000118744) - 30 = -272 >= -300`，未放宽。
6. **PASS**：`clock_measurement.json` 只含 clock tool 的七个字段；派生公式只在
   `SUMMARY.json`。
7. **PASS**：固定 SHA 的真实
   `formal_scaleout_driver_v11.validate_clock_measurement` 原样读取时钟记录并接受；记录 SHA
   为 `88db68b656b738c9b4bc42a2cff4399bdebbab4fbb694226720a09a910b07a03`。
8. **待后续记录**：runner 状态为 `CLOCK_MEASURE_PASS_PENDING_ACCEPTANCE`。本报告完成工程验收，
   但当前 policy 仍为 `EVIDENCE_PENDING_INTERPRETATION`，尚未执行 `record-result PASS`；需按既定
   流程完成证据复审后再登记。

第一次本地 validator 加载尝试因 isolated Python 未包含工具目录，在调用函数前以
`ModuleNotFoundError` 退出；没有修改记录或连接服务器。第二次仍使用 `-I -B`，显式加入固定工具
目录后导入真实模块，函数调用 PASS。它不是服务器动作重试。

## 固定证据与锁定状态

- approval SHA：`833e11a0b2ef4a542ddc8f1f55c76ec99d797b25b66c47881449eaed5921b0bf`。
- open / close audit SHA：
  `425cee874f1c25860e8057e918b1fc6f2323869d3b3b8a6626af7e4f781a5857` /
  `e0d805af26cac34c7635452b70bfd47e55736c49a11a9b81d64bfad11400971b`。
- `SUMMARY.json` SHA：
  `4c548f572bb56409ae6f04e7a800cd58d192ff93a3726ff1c594a9f4c2741975`。
- 请求 v4 SHA 仍为
  `1c1d9a30986fc5ca8cee02359f36de81788088c46ac493490a580062c7e7121e`，文件未修改。
- close 后 policy SHA：
  `f474ac4cfcd6b2c0d5ab58ee7c77beebf693818cf59248e9cb1f653e5fbbbd4f`。
- 目标条目三个授权开关均为 false，`execution_forbidden=true`、`active_action=null`、
  `attempts_started=1`、`result_status=EVIDENCE_PENDING_INTERPRETATION`。

占用窗口 `clock-t7-coexist-hold` **尚未释放**；本报告不授权首批 bundle、批次、数据、GPU、
训练或任何其他服务器动作。
