# Claude 复审：A4 正式 raw 重跑包（trainer v4）V1

- 审查对象：`RAW_RERUN_DELIVERY_REQUEST_V1.md`（`f1da0468…`）、manifest（`5607577b…`）
- 审查者：Claude Opus 5.5（Anthropic），相对 Codex 属已知跨家族；会话非 fresh
- 日期：2026-11-07

结论：PASS

## 已复核

1. **预注册写入的独立复核。** 我从写入前快照（`d9d617a7…`）出发，重新按字节插入一遍，结果与真实预注册逐字节相同，SHA 为 `b321a1e4…`。tracker 和 AMENDMENT 都已登记为"已批准并写入"。
2. **文件完整性。** manifest 中 75 个文件的 SHA 全部一致。真实 policy 为 `b9a11b97…`，真实预注册为 `b321a1e4…`，与交付一致。
3. **bundle 逐文件归类（39 项）。**

   | 类别 | 数量 | 说明 |
   |---|---:|---|
   | 与已部署的重放 bundle 逐字节相同 | 29 | — |
   | 与上一轮已复审版本相同 | 5 | trainer v4、boundary v9、run v9、calibration_run v8、supervisor_scan v1 |
   | 内容有变化 | 2 | `preregistration.json` 变为 `b321a1e4…`；`phase_plan.json` |
   | 新文件 | 4 | 见第 4 项 |

4. **新文件审读。**
   - **supervisor v7（相对 v6）：** 只把成功路径的验收从重放文件改为训练产物，即 checkpoint、provenance、completion，外加可选的清零日志。同时核对字节记账、GPU 证据，以及 V0 曲线与 best 选择。unknown 延长扫描沿用 v6。
   - **stage v10（相对 v9）：** stage 只接受 `raw`。删除了诊断模块；codec-1 前驱必须使用原训练代码的 SHA，并引用旧预注册 `d9d617a7…`；当前任务必须使用新预注册 `b321a1e4…`；强制 `diagnostic_observation=false`。
   - **plan gate v5：** 把预注册 pin 还原为旧值后，要求整份 phase plan 与历史 native phase（`0e60cccb…`）的 SHA 完全一致，然后交给 v4 做原有校验。这样就保证了预注册 pin 之外没有任何改动。
   - **`raw_rerun_artifacts_v1.py`：** 清零日志逐行做规范化校验，与 provenance 的计数和 SHA 一致；没有清零事件时，不得存在这个文件。V0 曲线要求正好 20 个点、全部有限，best 与登记的选择规则一致。
5. **草案参数。**
   - 各 JSON 中出现的预注册 pin 只有 `b321a1e4…`。
   - 训练请求：`calibration_stage=raw`、`diagnostic_observation=false`、`not_confirmatory=true`、H=19,200、lr 3e-4、seed 1001。
   - 限额：launch 为 36,000 s、output 44 MiB、return 60 MiB、cap 7,168 MiB；upload 为 120 s / 2 MiB；readback 为 120 s / 64 MiB。
   - 批准范围中纳入了 N12 的 unknown 四字段原文和清零日志的读取原文，gate 在 open 时会检查，缺失则拒绝。
6. **本地复跑。** 用本机 Python 3.9.13 加 `-I -B` 运行 `test_raw_rerun_bundle_v1.py`，结果 `PASS_LOCAL_ONLY`：
   - 真实 stage v10 preflight 通过，旧预注册被拒；
   - 注入 SSH Popen 共 5 次；
   - 篡改日志被拒，缺少 unknown 或日志的范围声明被拒；
   - 失败时保留已写出的部分日志；
   - supervisor 完成验收通过。

   真实 policy 和预注册前后都不变。我得到的 RESULTS 的 SHA 与 Codex 不同，原因是测试目录名带时间戳，属于预期。

## Non-blocking

- **N18　readback 时长偏紧。** 上次 ATTEMPT2 实测约 1.1 MB/s（5.26 MB 用了约 4.6 s）。如果这次回传接近 64 MiB 的封套上限，传输就要约 60 s；VPN 一旦变慢，120 s 会很紧。readback 只读，把动作时长放宽到 300 s 不增加任何风险。建议在 readback 最终计划中改为 300 s，作为允许的限额变更列出。
- **N19　投影有效期要覆盖整个训练时长。** launch 最终计划的任务投影有效期，必须覆盖从 launch 起的 36,000 s，再加上 gate 的余量。上次重放的 15:00 截止让批准时间很紧。这次请按预计的 launch 时间加约 11 小时来设定，并在批准文本中写明最晚的 open 时间。
- **N20　output_only 需另行交付。** stage v10 只接受 raw。output_only 要另交 stage 版本与 bundle，届时 codec-1 的复用条件 4 也一并核对。
