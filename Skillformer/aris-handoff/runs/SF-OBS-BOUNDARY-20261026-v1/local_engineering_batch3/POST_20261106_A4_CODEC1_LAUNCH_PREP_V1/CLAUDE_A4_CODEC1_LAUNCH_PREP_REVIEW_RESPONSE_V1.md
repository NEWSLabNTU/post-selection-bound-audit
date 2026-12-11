VERDICT: PASS（codec-1 启动包的本地交付，0 blocking）

本 PASS 只说明 upload 和 codec-1 task 两份草案可以提交用户审批，不授权任何服务器动作。两个动作要分别由用户批准，而且 task 只能在同一包的 upload PASS 之后进行。

## 核对内容

1. **manifest 与环境。** manifest 列出的 15 个文件 SHA 全部相符。真实 policy 为 `a3108694…`，预注册为 `d9d617a7…`，合同为 `7889bf9a…`。
2. **最终 4 个 SHA 及其他固定值，我逐字段核对过：**
   - G1 第一阶段 plan（`d21c073d…`）：data_scope 等于最终 4 个 SHA。K 为 FROZEN（冻结记录 `575a79d4…`，selection `e30b79cf…`，决定 `5b48b986…`）。U=19,200。stage 只有 codec-1（epochs 400，seed 1，28,800 s，16 MiB）。predecessor 为 null。
   - training request（`95b0f8e2…`）：`cuda:0`，400 epochs，seed 1，不 resume。限额与 plan 一致。data_artifacts 的 4 个 SHA 和两个根路径都对，绑定的是 plan `d21c073d…`、预注册 `d9d617a7…`，`not_confirmatory=true`。
   - spec 草案：DRAFT 状态，`per_task_user_execution_authorized=false`，`output_dir=…/a4_codec1_task_20261106_v1/training`。五个条件的证据路径共 10 处，全部存在（条件 5 的路径相对于工作区根）。
   - task plan：28,800 s / 16 MiB / 24 MiB / gate 开销 60 s。upload plan 共 32 个文件，每个文件都按其 path 重算 SHA，全部相符；v4 的 REVIEWED 模块闭包完整，SHA 一致。
3. **复跑。** `test_a4_codec1_launch_v1.py`（Python 3.9.13，`-I -B`）exit 0，结果如下：
   - v4 preflight 返回 `A4_PREFLIGHT_ONLY_NO_EXECUTION`，未读取数组，未使用 GPU；
   - upload 和 task 各只到达注入的 SSH Popen 1 次；
   - 真实 policy 前后不变。
4. **R 的校核。** Codex 如实说明：两次小样本不足以证明 24 MiB 回传仍保守，所以沿用 R=96 s，等 upload 实测后再核。我同意这个处理。

## 批准时的条件

1. **upload 限额：** 采用 `action_seconds=120`、`return_bytes=2097152`、`output_bytes=null`，本地硬上限 231 s。
2. **task 的最终 spec 只能改两处：** `per_task_user_execution_authorized=true`，以及任务专用的 policy 投影 pin。除此之外不得有任何改动。Codex 要附上与本次复审草案的字段级 diff。
3. **task 的时间窗口：** 批准有效期和静默窗口都至少 491 分钟。upload 完成后，先把实测吞吐交给我，再申请 task。

## Non-blocking

如果 GPU 忙，会返回 exit 3，记为 BUSY，ATTEMPT1 就此消耗。之后要再启动，需要新的条目和新的批准，这是预期行为。

## 审查者

Claude Opus 5.5（`claude-opus-5-5`），Anthropic，cross-family，会话不是 fresh。本次只读了本地文件并复跑测试，没有连接服务器。
