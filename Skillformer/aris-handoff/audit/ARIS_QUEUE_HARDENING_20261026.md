# ARIS experiment-queue 项目本地加固记录

日期：2026-10-26。上游基线固定为 `18bceb3c71c638bef58096274e1c9a6d323dbc0a`；本记录描述 `.aris/vendor/aris` 中尚未提交、未推送的项目本地补丁，不代表上游仓库已经修复，也不是整仓安全认证。

## 结论

原静态审计的 F01/F02 已在项目本地关闭并通过单元/集成测试：失败或阻断的上游 job 不再释放依赖阶段；仅有输出文件不再能建立成功。成功现在要求当前 attempt/config 绑定的原子完成记录、命令退出码 0、validator 退出码 0，以及本次启动前不存在且非空的最终产物。

生产队列仍保持关闭。原因不再是 F01/F02 未修，而是正式数据角色、协议参数、实际 job manifest/validator、预算和 `formal_test_unlock` 尚未登记；manifest 中的 shell 命令仍属于受信任执行输入。

## 主要改动

- 从 job 状态重新计算 phase 状态；`stuck`/`blocked` 传播为依赖失败，不能伪装成 completed。
- completion sidecar 绑定 attempt ID、完整 job 配置签名和 manifest 签名；旧 state 或变更后的 manifest 拒绝续跑。
- 强制每个 job 提供唯一 `expected_output` 与 validator；有 OOM 重试时命令、输出和 validator 必须使用 `${ATTEMPT_ID}` 隔离。
- 使用真实 pipeline 命令退出码而不是 `tee` 退出码；validator 在同一 conda 环境运行；完成记录以临时文件原子替换。
- 增加 phase/job/DAG、硬 wall time、连续 scheduler error、OOM retry 参数校验；失败关闭并清理精确 screen。
- grid builder 保留 conda hook、GPU 阈值、validator 和硬限制字段。
- GNU screen 使用每个 queue 的 0700 私有 socket 目录，检查启动返回码，并记录 wrapper log。这修复了本机 `/run/screen` 权限导致的静默启动失败。

## 验证证据

- 聚焦 queue 测试：22 passed。
- queue + Codex skill mirror + skill groups 相关回归：49 passed，15.36 s。
- `run_20261026_queue_selftest01`：保留为失败证据。旧启动路径因 `/run/screen` 权限返回 1，作业未运行且清理后无残留。
- `run_20261026_queue_selftest02`：单 job/单 GPU/单 attempt 完成；command exit 0、validator exit 0、phase/job 均 completed；无残留 screen/process。
- 补丁后的 `queue_manager.py` SHA-256：`5ce2cb49f8c7b9294d61bcc42a2e03d62db89fb7a1677e4a118743aa7c066821`。
- 补丁后的 `build_manifest.py` SHA-256：`812272daec3389b5ce2326317b6b796d54507155458b59d606e5ad950bf4f521`。
- queue 测试 SHA-256：`8a794286593a5c13df875769dd7412d2ca732a807cdfbd8925186ca572101a39`。
- 已加载 Codex skill SHA-256：`82b52d6fe98516f4f031860291ced1a562a21ddfedc9c45d161dd005d024e0f1`，与 vendor 的 Codex mirror 一致。

## 边界

这只验证 scheduler 的成功/失败语义与本机启动链路。它没有验证 SkillFormer 的正式训练正确性、统计协议、全 nuPlan 数据隔离、服务器环境或任何 C1/C2 主张，也没有授权自动改题、自动消融、论文写作、外部通知或上传。
