# CL v0.98 T8 checkpoint 的 CPU 读回（A）：执行申请（草稿，未批准）

依据：`PROMPT_CL_v0_98_WK_local_v1.md`（54da938b…）第 A 节、用户 2026-11-03 09:01 裁定（f14209a9…）第 4 点（A 独立预算、独立申请，可先于 B）、T8 第五次状态读取报告（d41904c5…）。本申请只申请 A，与 B 互不依赖。

## 1. 申请批准的两件事（各自独立）

| 步骤 | 批准行（argv 第 1 个参数，逐字） | stdin SHA-256 | 次数 |
|---|---|---|---|
| 启动 | `批准 CL v0.98：T8 读回作业启动` | `e9a83ca0425c18752541c7d4e0e919320531cd9adb56ce4abb591eaee5488ca7` | 一次 SSH，900 s |
| 状态读取 | `批准 CL v0.98：T8 读回状态读取` | `fc28a03cf5f28a613250f39928d8042dd0daac5f16ed81d7dd1998a521a3bbf5` | 每次读取另批，每次一次 SSH |

流程与 T7、T8 相同：
1. 先核绑定，跑本机列示（不带 `--confirmed`）。
2. 列示干净后由你确认现场。
3. 带 `--confirmed "<你的原话>"` 发一次。

不重试、不重连、不发信号、不清理、不处置他人进程。失败、255、超时或状态不明时，保存证据、报告后停；**未知状态不得触发第二次启动**。

## 2. 作业做什么

一个脱离 SSH 的 CPU 作业，部署在新目录 `P/code/task_CL98_t8_readback`，结果也写在那里。步骤如下：

1. **重新核对全部输入：**
   - T8 运行根 `P/runtime/task_CL98_t8/t8-full` 的 12 个文件，共 175,679,203 B。逐个核路径、大小和 SHA，要与 T8 自己的作业在 read_05 列出的 `run_tree` 完全相同，不多不少。
   - 20 个 `file_list.pkl`，SHA 取自 `T8_ROOTS_FINAL.json`。
   - 任一处不符：终态 `stopped_input`，不跑读回。
2. **跑一次读回：** `t8_readback.py`，即 T8 当时交付但没有跑的那个文件，字节不变，SHA 2545b22f…。运行条件：`CUDA_VISIBLE_DEVICES` 为空，stdin /dev/null，自己的会话。它做两件事：
   - **恢复字段：** checkpoint `epoch=001-b22718d6974f04161.ckpt`（28b4ec56…）经入口自己的 `recovery_state_problems` 回读。核对 `binding_config_sha256`、清单 SHA、源码摘要、seed、epoch 1 完成、`global_step` 5,515、run/root 身份、五种 RNG 源。
   - **顺序重放：** 从 seed 20261006 起重放 20 个根各自的 shuffle，与 `run_events.jsonl` 记录的每次 numpy 状态比较，再与 `sample_manifest.jsonl` 逐项比较。
3. **读回之后再核一次 T8 运行根**，必须与读回前完全相同。
4. **作业自己判定。** 下列全部成立才是 `completed`：
   - 读回退出 0，`problems` 为空；
   - checkpoint 的 `cl89_meta.epoch_completed` 为 1，`at_epoch_boundary` 为真，步数 5,515；
   - RNG 源是 GPU 路径保存的五种；
   - 顺序已重放，等于清单，705,832 个样本，20 个根；
   - 采样期间读回的进程从未出现在任何卡上；
   - T8 运行根不变。

不重训，不恢复训练，不占 GPU，不写 T8 的任何文件。

## 3. 预算（账本实读）

- **不预占，不计费。** A 不写运行根，只写自己的新目录：部署约 0.13 MB，加作业行、日志，估计几 MB 以内。
- **启动 SSH 读账本，只读：**
  - 阶段上限与固定开销如登记；
  - T8 运行行 `autobot_training:t8-full` 必须是一条 COMMITTED，token 为 `6cb463b347ba4ac7aa2190b28f227027`，根路径对得上；
  - 当前 HELD 与已计费照录；
  - 可用空间减去在途、减去 16 MiB 部署上限，仍不低于 4 TB 下限。

  任一不符就不启动。这一读数就是 A 的预算记录。
- **账本参考读数：** T8 read_05 读到的阶段已计费为 1,218,224,128 B，已预占为 0。以执行时的读数为准。

## 4. 时长与资源（推断）

- **读：**
  - 哈希 T8 运行根两次（约 0.35 GB）和 20 个列表（357,177,441 B）；
  - 读回加载 18 MB 的 checkpoint、20 个列表（pickle），以及 142.8 MB 的清单，并重放 705,832 项的 shuffle。

  估计几分钟到十几分钟。等读回的上限是 3,600 s，这是检查时限，到了进程留着，终态 `wait_limit_passed`。
- **内存：** 读回同时持有全部键和清单，估计 1–2 GB 量级（推断，没有实测）。作业每 5 秒记录读回进程树的 PSS 和 RSS 峰值，只作记录，不作判定。
- **不要与 B 的运行阶段同时进行。** A 占 CPU 和磁盘；B 的计时只受 GPU 规则保护，不会把这种负载识别为干扰。A 可以先申请、先执行，B 不必等 A。

## 5. 启动 SSH 什么时候拒绝

- 账号或主机不对；账本问题（见第 3 节）；`KillUserProcesses` 为 yes 或无法判定。
- T8 作业的 `terminal.json` 或 `job_started.json` 与 read_05 的 SHA 不同。
- T8 作业 749952 仍以原启动 ticks 709024695 在运行。同号不同 ticks 的进程不算。
- T8 运行根中任一绑定文件不在，或大小不符。
- 新部署目录已存在。

## 6. 本机已验证与未验证

- **已验证：**
  - **WSL 夹具测试：** 真实启动脚本、真实作业、真实状态脚本，配替身读回、替身 nvidia-smi、替身 /proc 和替身账本；
  - **Windows 真实入口：** `t8_readback.py` 原字节读回 rev9 入口实际写出的运行，再由 `job_rb.py` 的判定读取；
  - 变异测试，见 `REPORT_WK.md`。
- **真实入口测试发现了一个问题，已改：**
  - **现象：** Lightning 存进 checkpoint 的 `epoch` 字段从 0 计。一次完整 epoch 之后它是 0，不是 1。
  - **改法：** `job_rb.py` 改为检查入口自己的 `cl89_meta.epoch_completed`。
  - **影响：** 如果按旧写法执行，好的 T8 checkpoint 会被判为不合格。
- **未验证：** 服务器上的 numpy 和 torch 版本下，读回的实际行为。T8 之前从没在服务器上跑过读回步骤。

## 7. 绑定（启动 stdin 内）

| 文件 | SHA |
|---|---|
| 提示 | 54da938b… |
| 裁定 | f14209a9… |
| T8 read_05 报告 | d41904c5… |
| `FINAL_SHA_T8.txt` | 6da7f242… |
| `t8_readback.py` | 2545b22f… |
| `RB_INPUTS.json` | 4d9c2a3f… |

`RB_INPUTS.json` 由 `make_rb_inputs.py` 从 read_05 的证据和 `T8_ROOTS_FINAL.json` 生成，每个来源都按 SHA 核过。读回在 rev9 的导入闭包是 entry_budget、entry_checkpoint、entry_determinism、entry_ledger、entry_verification、lineage_check，逐个 SHA 与 T7/T8 部署的相同。完整清单见 `FINAL_SHA_WK.txt`。

**不在申请范围内：** B、正式训练、任何清理、本机结果登记。
