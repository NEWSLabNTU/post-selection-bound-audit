# Package 2a implementation: self-check v2, code review round 1 fixes (2026-11-14)

中文摘要：
- 代码复审第 1 轮（CODEX_REVIEW_ATTEMPT15）为 BLOCK，5 项阻断都是真实缺陷，原因相同：原有测试只直接测组件，没有经过复审点名的接口。
- 本轮逐项修正，并把修法推广到同类情形（第 1 节），再在复审点名的接口上加回归测试（第 2 节）：
  - B1：远程载荷缺少依赖闭包。现已补齐，并加了失败即拒绝的闭包检查；在真实的隔离远程命令里实际执行。
  - B2：C7 用了空标记。现在由 runner 与 gate 共用的一处取锁定的发射标记。
  - B3：续批校验读了被发射改动过的活账本。现在校验只用冻结快照，新发射准入另行与活账本比对。
  - B4：tier-B 裁定在链上丢失。现在从快照一路带到所有准入与账本操作；生成器不再读取未列入本批的行。
  - B5：U 输入包生成器只能读一个准备目录。现在接受经核验的多个准备目录。
- 修改前的字节存档在 PRE_EDIT_R2/。未改任何登记规则、阈值或证据要求。

## 1. Fixes, generalized
| finding | cause | fix | generalization |
|---|---|---|---|
| B1 payload closure | runner v25 SOURCES injected artifacts v8 without its imports (failure_kind_v1, formal_data_boundary_v3); the remote command runs `python -I` with an empty environment | SOURCES now injects formal_data_boundary_v3 and failure_kind_v1 before artifacts v8 (both pinned in common v25 chain_pins, from stage v19's REVIEWED bytes) | `check_payload_closure()` runs in every payload_for. It parses every injected module and requires every project module it imports, at any depth of its code, to be injected before it. A future missing import fails closed. |
| B2 C7 marker | run() and the gate's result recording passed marker None for C7; remote v17 binds launch.json and state.json to the marker | `runner.target_and_marker(policy, plan)` is the one choice, used by run() and the gate. A stage-1 or evidence readback binds the batch's locked marker (common v25 `task_marker`: selector syntax, `<entry>:1:` prefix); a launch binds its own reserved marker | No other place chooses a marker. |
| B3 frozen continuation | task_config re-ran prepare against the live ledger, which the launch itself changes | `prepare_step2_v1.build(config, frozen)`: generation reads the live ledger; validation re-runs from the frozen snapshot, the pinned continuation.json, and never reads the ledger. Common v25 `continuation_snapshot` / `prepared` supply it. Fresh admission (`check_ledger_admission`) compares the snapshot with the live ledger: byte-equal current history (explicit empty for a first attempt), no pending launch, launchable, attempt id = next | Every validation path (result recording, readbacks, evidence plans, bindings) goes through task_config, so none depends on the live ledger. Only admission does, and it requires equality with the snapshot. Stale and duplicate launches are refused. The cover file no longer carries a ledger version (not reproducible from the snapshot); it keeps the history SHA. |
| B4 rulings | the snapshot's tier-B rulings were not carried into admission, register_launch or the gate's ledger steps; the generator read unlisted rows | `common v25 plan_rulings(launch_plan)` (from the frozen snapshot) feeds check_ledger_admission, check_evidence_admission, `runner.register_launches` and every ledger call in gate `ledger_step` (stage1, stage1_transport, stage2, stage2_transport, launch_withdrawn, state reads). The generator no longer reads rows that are not listed in the batch | Every ledger call in gate and runner now takes a rulings argument from the same source. No ledger call is left without one. |
| B5 several preparations | the builder resolved requests from one preparation output | `build_u_inputs_v1.build(prepare_outs, ...)` takes a verified collection: one plan for all; each request file listed in its own manifest with its bytes' SHA; the accepted attempt's exact request SHA is still required | No copying or hand-filled requests. A missing request refuses. |

Also changed:
- The runner's launch registration is a function, `register_launches`, which run() calls right before the SSH call. `ledger_launch_registered` is set when registration is attempted, so a partial registration followed by no SSH call is withdrawn row by row.
- The test fixtures list their request files in the preparation manifest, as prepare does.
- The derivation notes now use the implemented `a4_s2u_plan` name.

## 2. Regressions at the reviewed interfaces (suite life1, plus updated ubuild1 and chain1)
| finding | regression | interface exercised |
|---|---|---|
| B1 | test_b1_boot_payloads: the runner's generated launch and readback payloads run in the REAL remote command (runner.command: env -i, nice, timeout, the server env's python -I, cwd /tmp) with only the final remote.run replaced by a stub; every injected module must import | payload_for, check_payload_closure, command |
| B1 + B2 | test_b2_b5: the C7 payload runs unstubbed in the real remote command against a terminal test batch; the marker comes from runner.target_and_marker | target_and_marker, config_for, payload_for, command, remote v17, runner validate, accept_evidence_v1, gate ledger_step stage2 |
| B3 | test_b3_continuation_lifecycle: first batch b998 and continuation b999. After registration, stage 1 and stage 2 of each batch, the frozen plans still validate, and a second launch is refused, first as pending, then as a stale snapshot | prepare (generation and frozen validation), bindings, task_config, validate_plan, check_ledger_admission, register_launches, gate ledger_step |
| B4 | test_b4_tier_b_chain: tier-B row X with no ruling (refused), NOT_OOM (refused), REGISTERED_OOM (generated, admitted, registered, advanced with the snapshot's rulings); then tier-A OOM, so another retry is refused (exhaustion); then a later batch of row Y only, omitting the settled tier-B row X, is generated and admitted | the same, with plan_rulings |
| B5 | test_b2_b5: batch A (five completed rows and a tier-A OOM) and batch B (the permitted retry, attempt k2). The bundle is built from both preparations and compute_u_v4 gives U = 19,200; one preparation alone is refused | build_u_inputs_v1 with several preparations, through the real chain from supervisor v16 to the ledger |

Declared patches in life1:
- **Frozen class:** the bundle composition (c.bundle_files and c.check_bundle) and the template-launch location (a byte-identical copy, SHA-checked). The bundle check is exercised by the local walk.
- **Remote class:** task_config, plan_rulings and readback_plan, for the synthetic batches. Their requests are the producer's, not prepare's, because the producer's provenance binds its own training block.

## 3. Results
- **241 run t241p2r1** (probe s241p_p2r1 CLEAR):
  - ledger1, prep1, ubuild1 and chain1 passed on the changed code.
  - life1 had one failure, and the fault was in the test: its C7 cutoff of now + 2 h was shorter than the remote term of 7,999 s that the 1.5 GiB evidence cap implies, so remote v17 correctly refused with "transport authorization window insufficient". In production the cutoff comes from the approval window, which covers the action's local hard deadline (14,183 s).
- **241 run t241p2r2** (probe s241p_p2r2 CLEAR): life1 passed all 4 tests with the test cutoff at 4 h:
  - b1_boot: launch and readback payloads each imported all 9 injected modules in the real remote command;
  - b2_b5: U = 19,200, retried row ucal_raw_1003, a single preparation refused;
  - b3 passed;
  - b4: no ruling, NOT_OOM and exhaustion refused; REGISTERED_OOM retried; the later batch omitting the settled tier-B row generated and admitted.
- **Local walk ws2_w6** on the changed code: same results as ws2_w5. Each step makes exactly one injected SSH call; the ledger stays pending after the launch and records stage1_transport after the readback.
- **Unchanged:** the derived chain files did not change in this round (supervisor v16, remote v17, accept v16, executor v15); the four derive scripts still reproduce them byte for byte.
