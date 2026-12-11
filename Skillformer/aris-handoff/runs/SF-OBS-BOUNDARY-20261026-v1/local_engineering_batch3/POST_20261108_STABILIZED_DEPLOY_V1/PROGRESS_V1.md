# 稳定化部署链进度 V1（2026-11-07 夜，实现者 Claude Opus 5.5）

## 已完成并测试（本目录）

| 层 | 文件 | 状态 |
|---|---|---|
| 训练端 | `formal_training_boundary_v10.py`、`formal_training_run_v10.py`、`formal_calibration_run_v9.py`（由 `derive_worker_layer_v1.py` 从 v9/v9/v8 精确派生） | WSL 3 项测试 PASS（`test-evidence/WSL_WORKER_LAYER_V1.json`） |
| 产物校验 | `stabilization_artifacts_v1.py` | 已编写，尚未接入测试 |
| stage | `formal_a4_calibration_plan_gate_v6.py`、`a4_remote_stage_v12.py`（由 `derive_stage_layer_v1.py` 从 v5、v10、v11 派生，合并了 raw 与 output_only） | 已派生，尚未跑 preflight |

## 与设计 V1 的偏差

前缀存储上限**不**作为请求中的 limit 字段。原因是 plan gate v4 的 `check_request` 要求请求的 limits 与 phase plan 完全相等，而 plan gate v6 禁止改动 phase plan。为此，run v10 固定按"2 × output_bytes + 1 MiB"计算这个上限：只用于服务器端，不回传，并须在 launch 批准文本中写明。

## 已验证的事实

- 同一 state 的 `torch.save` 输出逐字节相同，所以"前缀 checkpoint SHA 等于最终 checkpoint SHA"的校验在 CPU 上成立。
- 失败时会保留 `prefix/prefix_curve.json`、`prefix/failure_record.json` 和重缩放日志。

## 剩余工作（交接说明）

1. **supervisor v9**（由 v7、v8 派生）：成功验收时读取并回传前缀曲线；导入改为 `stabilization_artifacts_v1`；stage 文件指向 v12；stage 允许 raw 或 output_only。
2. **remote v10**（由 v8 派生）：成功产物集合加入 `CURVE_PATH`；失败回读时额外收集 LOG、CURVE、FAILURE 三类证据，各有上限。
3. **training_accept v4**（由 v2 派生）：改为调用新的 validate_log / validate_curve / validate_prefix_success；按 stage 区分 head。
4. **accept v9**（由 v7、v8 派生）：放行失败时的可选证据；结果中写入 `prefix_evidence`。
5. **common、gate、runner v16**（由 v14、v15 合并）：新的条目名（2026-11-08）、新的范围原文（`LOG_SCOPE`）、模块 pin；保留 output_only 的前置条件（上传须等 raw 已有终态回读并释放占用，启动须等 raw COMPLETE）。
6. **bundle 构建器与 upload、launch、readback 草案**。
7. **测试**：两个 stage 的真实 preflight；在 policy 副本上用真实 gate/runner 测到注入 SSH Popen 为止；成功与失败两种回读；篡改情形。
8. **自查后送跨家族复审。** 复审范围同时覆盖选项 A 所并入的训练代码修复。

预注册（`0fa06289…`）、真实 policy、合同均未改动；hold 有效；服务器动作 0 次。
