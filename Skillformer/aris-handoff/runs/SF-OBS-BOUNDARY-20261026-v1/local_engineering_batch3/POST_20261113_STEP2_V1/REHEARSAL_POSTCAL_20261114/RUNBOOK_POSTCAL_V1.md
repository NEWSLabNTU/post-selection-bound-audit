# Post-calibration runbook and rehearsal record (2026-11-15 early morning, Taipei)

中文摘要：
- 演练的是校准批次结束后的整条链，用真实工具和真实文件，到需要真实数据的那一步为止：读回 r1 → C7 证据读回 → U 输入包 → compute_u_v4 → 用户确认 U → 批次 E 的计划。
- 结果：
  - H 臂在当前的活策略上重跑：交接文件与 11-13 的快照逐字节一致，六条 m(19,200) 与之前的试跑完全相同，耗时 69 秒；
  - 读回 r1 的计划校验通过，目标仍是活着的发射，口令重算仍是"批准 2da4eb9ddf69"；
  - C7 计划命令、U 输入包命令、compute 命令都能正常解析，并在"需要真实数据"的地方给出预期的拒绝。
- 发现一个缺口，已经绕开：冻结工具 build_u_inputs_v1 和 make_e_plan_v1 直接从命令行运行时，找不到 formal_data_boundary_v3 等闭包模块，一启动就失败。之前只有测试替它们设好了路径。没有改冻结代码，而是新写了启动器 run_with_closure.py：它先把已核验的闭包目录放进路径，并核对每个闭包文件的字节，再原样运行工具。
- 另一个空缺：没有工具写"用户确认 U"的记录（检查器说"由我们的工具写"，实际只有测试里构造过）。新写了 write_u_confirmation.py：按规范字节写记录，写之前先用真实的 u_approval_check_v2 检查。已用 TEST 合成的 U 输出，加上真实的 make_e_plan_v1 和登记命令，走通到批次 E 的计划。
- 这两个新脚本不改任何已复审的字节，但会进入真实操作链，建议和 C7 的逐动作复审一起交给 Codex 看一次。

## 1. Rehearsal results (nothing sent to the server; no server state touched)
| step | command (as it will run) | rehearsal result |
|---|---|---|
| H arm | `RERUN_V1_241/amended_state_v1.py <live policy> <snapshot>` then `compute_u_v4.py h-arm <snapshot> <report>` | handoff SHA 4b8cbdd9… equals the 11-13 snapshot; SELECT_Q; six m values equal to U_V4_H_ARM_DRYRUN_R2 (U_V4_H_ARM_REHEARSAL.json); 69 s |
| readback r1 | executor v15 `readback1`, bindings CAL_B1/bindings | READBACK_R1_FINAL validates; target a4_s2u_ce286e9e_b1 still the active launch; token recomputes to 批准 2da4eb9ddf69; review ATTEMPT17 PASS on file |
| C7 plan | `CHAIN_S2/bindings_s2_v1.py evidence CAL_B1/bindings 1 a4_s2u_ce286e9e_b1_r1 <run ids>` | parses; refuses "the stage-1 readback is not registered" (expected before r1) |
| U bundle | `run_with_closure.py build_u_inputs_v1.py CAL_B1/bindings/PREP LEDGER_S2 ENTRIES_S2 - <out>` | direct run: ModuleNotFoundError (gap); through the launcher: refuses "a launch is pending; the batch is not settled" (expected) |
| U compute | `compute_u_v4.py compute <snapshot> <INPUTS.json> <output> <report>` | imports; refuses a dummy input ("keys or schema differ") |
| confirmation | `write_u_confirmation.py <U output> <user words .txt> <UTC Z> <out>` | TEST U output → record accepted by the real u_approval_check_v2 |
| E plan | `run_with_closure.py P2B/make_e_plan_v1.py <config> <out>` then `... register <out> <ledger>` | direct run: ModuleNotFoundError (gap); through the launcher: TEST plan written, 54 rows registered in a TEST ledger |
| later tools | `run_with_closure.py P2B/q1_results_collect_v1.py` / `P2B/prepare_step2_v2.py` | entry points load (usage printed) |

chain1 (2a suite) already covers the logic from producer outputs through C7 to compute_u_v4; this rehearsal covers the command forms, the paths and the live policy.

## 2. Morning sequence (each server action: probe → inspect → VPN → clock → executor; each needs its own token)
1. A read-only probe shows the batch's processes gone. Expected around 05:00–06:00 Taipei: runs 4–6 take about 2 h each.
2. Readback r1. The user replies `批准 2da4eb9ddf69`; the approval record is written from CAL_B1/APPROVAL_REQUEST_READBACK_R1.md, then the executor v15 runs `readback1`. After READBACK_PASS the gate's reconcile writes ENTRIES_S2/a4_s2u_ce286e9e_b1_r1 and ledger stage1. If the result is RUNNING_BY_READBACK, wait and use r2.
3. The C7 plan from the bindings_s2_v1 command above, for the COMPLETE / FAILED run ids of the stage-1 entry. Then the Codex per-action review (include run_with_closure.py and write_u_confirmation.py for a delivery look), the user's token and the executor `evidence1`.
4. The U bundle (launcher command), a fresh handoff snapshot from the live policy, then compute_u_v4 compute. Show U, G and the per-seed g to the user.
5. The user's words in a UTF-8 file, then write_u_confirmation.py. Copy the three U source files into the plan folder layout and write the make_e_plan config, then make_e_plan_v1 and register (launcher) into LEDGER_S2. Then the chain-s2e plan upload and the Q1 batch (bindings_s2_v2), each with review and token.

## 3. Files of this rehearsal
- AMENDED_live_rehearsal.json and U_V4_H_ARM_REHEARSAL.json: the real H arm on the live policy.
- run_with_closure.py and write_u_confirmation.py: the new operational helpers.
- tail_test/: TEST-only U output, words, confirmation, make_e_plan config, plan and ledger. Never used for the real run.
