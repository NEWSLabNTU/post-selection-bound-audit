# Incident: batch-E Q1 launch refused by the server before any write (2026-11-16 01:28 Taipei)

中文摘要：
- **经过：** 按委托执行批次 E 的 Q1，计划文件夹、代码包上传都已 PASS。发射时出了问题：
  - 服务器端的 remote v18 在写入任何文件之前就拒绝了，报错 "step-2 batch control names differ"；
  - 执行器把结果记为 LAUNCH_UNKNOWN，SSH 调用了 1 次，账本里 6 条都记为发射待定；
  - 读回 r1 显示任务根目录不存在（UNRESOLVED，task_root_absent），探测也没有任何我们的进程。批次确实没有启动。
- **根因（冻结的第 2b 包缺陷，不在第 2e 包）：**
  - remote v18 的 batch_controls 只放行 task_spec.json 和 continuation.json；
  - 批次 E 每次发射都带 gates.json（Q2 还带 q_lock.json 和联合决定文件），所以任何批次 E 都过不了这一关；
  - 第 2b 包的远端测试用的是不带 gates.json 的合成批次，没有发现这个问题。
- **现状：**
  - 执行链目前没有办法消除"发射待定"：读回只会给出 UNRESOLVED；账本只允许撤回没有发出 SSH 调用的发射；
  - 活策略里 LAUNCH_UNKNOWN 这个占用会挡住之后的所有动作；
  - 需要一个修复包（2f）：修好 remote 的检查，再加一条可复审的恢复路径。
- **没有发生的：** 服务器上没有写入任何东西，没有训练，没有占用 GPU，没有碰别人的进程。

## Facts (records)
| step | record | result |
|---|---|---|
| upload_plan | E_B1/upload_plan_executor_console.txt | PASS, final check PASS |
| upload_bundle | E_B1/upload_bundle_executor_console.txt | PASS, final check PASS |
| launch | E_B1/launch_executor_console.txt; CHAIN_S2EC/A4_ACTIONS/a4_s2e_b99548f5_b1/ATTEMPT1/{SUMMARY.json, stdout.bin} | runner exit 2; summary status LAUNCH_UNKNOWN, ssh_exit 0, transport_started true, ledger_launch_registered true; remote stdout: outcome LAUNCH_UNKNOWN, error "step-2 batch control names differ"; final check FAIL; policy occupancy LAUNCH_UNKNOWN |
| readback1 | E_B1/r1_executor_console.txt | READBACK_PASS, readback_result {outcome UNRESOLVED} (remote readback: task_root_absent) |
| probes | e1la_p (before launch), e1r1_p (before readback) | no process of ours |

- **Code path:** CHAIN_S2EC/a4_detached_remote_v18.py launch(): base.package(config) → batch_controls(files) at line 248, before base.write_files and launch.json. The control set of every batch-E launch includes gates.json (common v26c EXTRA_CONTROLS = gates.json, q_lock.json, joint_identity_decision.json, continuation.json); batch_controls exempts only task_spec.json and continuation.json (line 171).
- **Ledger:** LEDGER_S2/b99548f5/q1_* each has a pending launch s2_k1_<row> (launch entry a4_s2e_b99548f5_b1).
- **Why the tests missed it:** life2b R1/R2 ran the real remote code on synthetic batches whose control set had no gates.json, under a patched task_config. The walks stop at the SSH boundary.

## Next (engineering; per the delegation, review by claude-fable-5-2 via the API)
Package 2f design:
1. remote: batch_controls exempts task_spec.json plus common's EXTRA_CONTROLS;
2. a reviewed recovery for a launch proven never started after an SSH call (task root absent and no marker process): release the occupancy and withdraw the pending ledger launches with the proof pinned;
3. tests that run the real remote launch on a real generated batch-E payload (gates.json included) up to the supervisor start (stubbed), and the recovery path;
4. then a new Q1 batch (new entry, new expiry) with its own per-action review.
