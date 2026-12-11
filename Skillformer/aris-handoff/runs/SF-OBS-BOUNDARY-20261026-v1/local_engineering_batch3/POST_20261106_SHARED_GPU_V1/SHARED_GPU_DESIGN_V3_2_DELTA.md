# 共卡设计 V3.2 增量：codec-1 显存上限 2048 MiB；task 重试改为轻量

日期：2026-11-06
设计者：Claude Opus 5.5（`claude-opus-5-5`），Anthropic；会话不是 fresh。
基于 V2（`af139cac…`）。本文件只列出与 V2 不同的地方，其余全部沿用 V2。
本版取代 V3（`f2e7a794…`）和 V3.1（`b171e871…`），两份原件都保留。本版回应 `FRESH_CODEX_SHARED_GPU_V3_DELTA_REVIEW_V1.md`（`1b9d14c9…`）和 `FRESH_CODEX_SHARED_GPU_V3_1_DELTA_REVIEW_V1.md`（`56c5c696…`）。与 V3 相比，只改了测试第 3 条，并新增 4a、4b。

## 背景与用户决定

`a4_codec1_task_20261106_v3`（ATTEMPT1）在启动检查时被拒。原始观测见 `A4_ACTIONS/a4_codec1_task_20261106_v3/ATTEMPT1/RETURNED/gpu_checks/startup.json`：总显存 32,607 MiB，已用 26,794 MiB，空闲 5,813 MiB，所需 6,144 MiB，当时有 3 个计算进程，利用率 0%。

我提出两个选项：一是降低上限并让重试变轻量，二是保持 4096 稍后再试。用户选择：

> Lower cap, cheap retry

## 改动一：codec-1 上限改为 2048 MiB，并改由 plan 参数决定

- **依据（工程估算，不是实测）：** codec 是 hidden 128 的 MLP，latent 8，batch 128，输出 30×2，Jacobian 取 10 个采样。参数和激活合计远小于 100 MB，2048 MiB 已经超过 20 倍。CUDA context 不受 fraction 约束，由 2048 MiB 的余量覆盖。本次运行会记录 `peak_allocated_bytes` 和 `peak_reserved_bytes`，以后的上限以这两个实测值为准。
- **工具：** 删除 plan gate v3 和 common v3 里写死的 `cap == 4096`。新版本对 cap 只做两项校验：(1) 整数，且 256 ≤ cap ≤ 32768；(2) plan stage、request、投影授权、启动检查、worker 这五处的值完全相等。codec-1 的 cap 由 G1 phase plan 给定，取 2048。
- **启动门槛：** free ≥ 2048 + 2048 = 4096 MiB。R1–R5 不变。

## 改动二：静态包只上传一次，每次重试只换 task

- **原因：** 现在的 `training_request.json` 放在静态包里，而它的 `output_dir` 写死了 task 根目录。这样一来，每换一个 task 条目，就得重新打包、重新上传。
- **改法：**
  - 把 `training_request.json` 从静态包移到 task 动作自带的文件里，与 `task_policy.json`、`task_spec.json` 放在一起，写入 task 根目录。spec 的 `controls.request` 指向 task 根目录下的这个文件。
  - 静态包只保留代码、native 源码、静态控制文件（freeze、parents、contract、preregistration、old_assets）和 `phase_plan.json`，不包含任何 task 路径。
  - request 的 `model_sources` 仍指向静态包根目录。
- **效果：** 同一个静态包上传 PASS 之后，可以被多个先后申请的 task 条目共用。每次重试只需要一个新的 task 条目，并经用户批准。task 的前驱校验改为：所引用的静态包条目已经 PASS，且其文件 SHA 集合与 task plan 中的绑定完全一致。
- **不变的部分：** 每个 task 条目仍然只能执行一次，不重试、不轮询，每次执行都要用户单独批准。

## 版本

旧文件全部保留，每个新文件都附上 diff：
- `formal_a4_calibration_plan_gate_v4.py`（只去掉写死的 4096）
- `a4_action_common_v4.py`（去掉写死的 4096；改为 task 自带 request；前驱改为“同一静态包 PASS”）
- `a4_action_remote_v4.py` 和 `a4_action_runner_v4.py`（task 文件集合增加 request）
- `a4_action_gate_v4.py`（只改导入）
- `a4_remote_stage_v6.py`（REVIEWED 改为 plan gate v4）

calibration v4、boundary v5、run v5 不变。

新条目：静态包 `a4_codec1_bundle_20261106_v6`，task `a4_codec1_task_20261106_v4`。G1 phase plan 重新生成：四个清单 SHA、K、U 规则、H 和限额都不变，只有 codec-1 的 cap 改为 2048。

## 测试（在 V2 的测试基础上增加）

1. cap = 2048 时，五处一致即通过；任意一处不同、取浮点、缺失或超出范围，都要拒绝。
2. 在 policy 副本上：先上传一次静态包，task A 返回合成的 exit 3（显存不足）并 close；再用新条目 task B 共用同一个静态包，到达注入的 SSH Popen。如果 task B 引用的静态包 SHA 集合不一致，或者静态包没有 PASS，都要拒绝。
3. 路径检查的三条规则：
   - **(i) 静态包不带 task 信息。** 静态包上传的全部文件（含 `phase_plan.json`）和静态包的 upload plan 里，不得出现任何 task 根路径或 task 条目名。
   - **(ii) 标识字段必须指向本次条目。** 只有用来标识“本次 task”或“本次静态包”的字段受此约束，必须分别指向 `a4_codec1_task_20261106_v4` 和 `a4_codec1_bundle_20261106_v6`。这些字段是：task plan 的 entry / remote_root、bundle 引用的 entry / root；spec 的 output_dir 和 controls 中指向 task 文件（policy、request）以及静态包文件的路径；request 的 output_dir 和 model_sources 路径；投影授权中对应的 request 绑定。
   - **(iii) 其余绑定一律原样保留，不受 (ii) 约束。** 包括：D0/V0 角色根（`a4_roles_d0_20261106_v1/D0`、`a4_roles_v0_20261106_v1/V0`）和四份清单 SHA；plan 中本地源文件的路径 / SHA pin；已验收的 producer 绑定（native 阶段适用）；以及其他与 task 或静态包身份无关的既有绑定。
   - 本次 task 的文件和 task plan 中，不得出现已被取代的条目名（`bundle_..._v1` 到 `_v5`，`task_..._v1` 到 `_v3`）。唯一例外是明确作为历史出处的字段；如有，交付时须逐条列出。
4a. （回应非阻断项 3）凡是原来引用静态包里 request 的地方，都要改为引用 producer task 自己的 request，包括 native 阶段对 codec-1 producer request 的引用。投影授权对 request SHA 的绑定保持不变。
4b. （回应非阻断项 5）重试测试必须同时满足：保留 task A 的拒绝证据；task B 有自己独立的批准；task A 不能被重新 open。
4. 原有测试套件（包括 WSL 的 spawn 和 envelope）全部回归通过；真实 policy 前后不变。
