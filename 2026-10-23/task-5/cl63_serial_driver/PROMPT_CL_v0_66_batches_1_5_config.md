# 执行任务 CL v0.66：为串行驱动补第 1–5 批配置（本地为主，允许一次只读账本查询）

你是 CL v0.63 的执行会话，续用。本任务**不启动任何运行**，不部署，不写服务器文件；只允许**一次**只读 SSH 查询生产账本（`?mode=ro`，生产账本可用 `mode=ro`；任何隔离账本只用 `immutable=1`）和只读列目录。安全约束沿用 v0.51 第 0 节原文。

## 1. 目标
把 `serial_driver.py` 的配置扩展为：第 7–20 批 → dev → 第 2–5 批 → 第 1 批。驱动代码不改；只增加配置与第 1 批的派生文件。

## 2. 第 2–5 批（与第 7–20 批同构）
- 允许名单：各批已提交批索引的 `scene_manifest.json`（CL v0.51 B 步已用它们核过第 2–5 批 17,982 个场景的 SHA；`REBINDING_REGISTRY.json` 里有路径与 SHA）。
- 期望目标：A 名单（`355221cd…`）中各批锚点的登记目标。
- 样本 H5：第 2 批样本提交 537,100,288 B（10/24 17:03），第 3–5 批样本闸门均 PASS；路径与 SHA 到各批的 `ACCEPTED_BATCH.json` / E 回执 / `dispatch.result.json` 中取，本地找不到的项列为待只读预检绑定。
- recording 提交 token 与索引 token：各批 `dispatch.result.json`。
- 各批第 1 条 recording 存在 `.runtime` 8,192 B 差异（CL v0.51 B 步类别 2）——它不影响场景文件 SHA，允许名单以场景 SHA 为准，不做整树核对。

## 3. 第 1 批（特例）
- 允许名单：`task_D_v0_7_first_batch_limited_plan\morning_readback_v0_1\results\batch_index.json`（SHA `062ad7d3…`，1,416 条路径+SHA）。派生成 scene_manifest 格式：`recording_id`、`actual_anchor_timestamp_us`、`actual_anchor_token` 来自阶段 0 的 `FIRST_BATCH_ASSOCIATION.json`（SHA `ccfd7013…`）与 cbound（`9bdb210e…`）；`scenario_id` = start_token；`export_name` = 文件名。判据：1,416 条一一对应、无重复。生成脚本与输入/输出 SHA 进报告。
- 期望目标：A 名单第 1 批锚点的登记目标（阶段 0 报告给出合计 15,772）。
- 样本 H5：**没有**（第 1 批样本闸门的 1 GiB HELD `973eb53b…` actual 0，输出根已不存在）。§1.1 对照记为不适用，不以其他对照替代。
- recording 提交 token 与索引 token：本地若无记录，用那一次只读 SSH 在生产账本中按 output_root 或 task_id 查第 1 批 1,416 个场景所属 recording 的 COMMITTED 记录与批索引记录（`production_manifest.json` 本地副本 SHA `3059b143…` 可作对照）。找不到 COMMITTED 记录就停下报告，不给第 1 批配置。
- 预占按 §3 公式：15,772 × 684,254 × 1.25 + 512 MiB。

## 4. 未来义务
驱动的四闸“未来义务”要把第 1–5 批加进去（序列中靠后的批次都算未来），dev 仍按估计。

## 5. 本地测试
沿用 CL v0.63 的测试方式，增加：序列为 7–20、dev、2–5、1 的 20 个 plan/scope 名互不相同；第 1 批周期的 §1.1 记为不适用且不触发 hold；第 1 批派生 manifest 重复生成逐字节相同。

## 6. 交付
`D:\Codex\2026-10-23\task-5\cl63_serial_driver\batches_1_5\`：派生文件、更新后的配置模板、`REPORT_1_5.md`（中文，含那一次只读 SSH 的内容与结果、每项“已核 / 未找到”）、测试结果。不写“可以启动”。
