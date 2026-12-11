# Review request: rerun chain code, package R1 (code review, round 3)

> 中文摘要：
> - 第 2 轮复审的 9 项阻断，已按一般规则 G5–G8 全部修复，每项都有对抗用例。
> - 更正上一轮的计数：classify 是 21 项，总数 56，不是上一轮报的 57。
> - 本轮新增 241 站点配置。按用户决定，后续训练迁到 241。
> - 在 241 上用真实入口做了整合走查。走查发现 5 个缺陷，都已修复：
>   1. watchdog 取消扫描遇到不确定只扫一次，然后就一直等到 term（约 20 h）；
>   2. 执行器把另一主线作业派生的子进程判为未知进程；
>   3. 241 配置改 TOOLS 时改得过宽；
>   4. 回放工具没有按 pin 构建 bundle；
>   5. readback 的进程普查遇到不确定只做一次，241 上已完成的任务因此读回为 UNRESOLVED。
> - 测试：243 回归 71/71，241 全套 55/55；241 整合走查 r1→r2→r3 全部符合预期。
> - 请一次列出全部阻断项。

Contract `SF-OBS-BOUNDARY-20261026-v1`. Author: Claude Opus 5.5 (Anthropic), 2026-11-10, relayed by the user. Please state your model name and reasoning effort at the top of your reply.

**Scope.** This is a read-only code review. Do not connect to a server, run anything, or modify any file, the contract, the preregistration or any policy. The folder `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/` is shortened to `…/`. Paths below are under `…/POST_20261110_FORMAL_CHAIN_V1/` unless they start with `../`.

**Inputs.**
- Round 2 (your BLOCK, 9 items): `CODEX_REVIEW_RERUN_CODE_ATTEMPT2/RESPONSE_TEXT.md` (`da95d5ce86e1827c71a2e10ea65bf2feb7935517965ff7310aa36f5c8c87a79e`).
- Design: `RERUN_CHAIN_DESIGN_V10_1.md` (`09664388ba1b2a1bc07220165377958ce6a3022e83e8246e8aa6ca63a62b7bce`), unchanged.
- Self-check: `SELF_CHECK_RERUN_CODE_V3.md` (`7713c9893e92cc861214190934ce021b8ccef518651ae0d3d66930cc098bc289`). It contains:
  - the round-2 items with their general rules, changes and adversarial cases;
  - the count correction;
  - the 241 profile;
  - the five round-3 changes R3-1 to R3-5 with their cases and disclosures, and one open question about the census source.
- 241 work log (Chinese; facts and timeline): `../POST_20261110_SITE241_V1/WORK_LOG_241_V1.md` (`23a2bcfe33ca71fcef3ea7b0458cc6067932be2a125a7fbf5632a4d1a87422a7`).

**User decisions behind the 241 profile** (verbatim):
- "现在241上面快那肯定要尽快用上啊，我的意思是用241来继续推进，来加快进度";
- "不用问CL125了，我直接回答同意" (CL125 is the other mainline's job on GPU1);
- "这23GB可以放evo里面，不过我们跑完之后要把他删掉。"
  - This last one concerns the benchmark only. The chain under review still reads the role stores under the 241 WORK (`/home`). Our copy on the shared NVMe is used only by the test benchmark, and it will be deleted after our runs.

**Code under review** (✱ = changed in round 3):

| File | SHA-256 | Note |
|---|---|---|
| `RERUN_V1/a4_detached_supervisor_v15.py` | `a4d9594f935f4194ce6ad70af8f8ebd000a809b5b35f1d62dbcdefa461b21849` | ✱ R3-1, changed in place (never deployed); derive `RERUN_BUILD_PARTS/derive_supervisor_v15.py` `b41a1e6f7974` |
| `RERUN_V1/execute_delegated_action_v14.py` | `4bd678f29c945ce51f4b3b4fa6ad66bf5f271990e02f898f6dbb4b8e7d1d8770` | ✱ R3-2; derive `RERUN_BUILD_PARTS/derive_executor_v14.py` `891840aba5fd` |
| `RERUN_V1/a4_action_common_v24.py` | `f6533366caa0c11dad1b08787253b8ca1cf094f868646434756c48d3ff5f2ddf` | ✱ only the supervisor v15 SHA in `REVIEWED_REPLACEMENTS` |
| `RERUN_V1/a4_remote_stage_v17r.py` | `76e6f38722dbe61171bc179ad6d317813d4b08bee92eeeae140ad7cacbab2dae` | unchanged |
| `RERUN_V1/a4_detached_remote_v16.py` | `c385b65685be8638e0ff4a33cf2f23a4be5b954aefc34cf75a9723c555fcb4a5` | ✱ R3-5; derive `RERUN_BUILD_PARTS/derive_remote_v16.py` `16dc13ba8606` |
| `RERUN_V1/a4_detached_accept_v15.py` | `a1de6bcd4e2dcb9de933d6e990918af3f750fceaae298863e7d3d3475a419298` | unchanged since round 2 |
| `RERUN_V1/a4_action_gate_v24.py` | `431dd225349c6d61922f7d2a1cae1f8fdefaa2d30b19ba41190a8e032cf97cf1` | unchanged since round 2 |
| `RERUN_V1/a4_action_runner_v24.py` | `9ec34ac7c844bc3001f782b44435904f18f78c64e8cc6fccced7481625214c40` | unchanged since round 2 |
| `RERUN_V1/coexistence_evidence_v2.py` | `f825874bbf196ab752c1739f97cd68d7c23063320f292131c2cd3346837c0038` | unchanged since round 2 |
| `RERUN_V1/classify_attempt_v1.py` | `0ec371ff25309f98ab6996cdd8277826a6054b08b9982c3db3aaf538f2def0f5` | unchanged since round 2 |
| `RERUN_V1/amended_state_v1.py` | `bfff021423cac018de57960a9f3ef6a747c01482bb1494257c78f25f54da336b` | unchanged since round 2 |
| `RERUN_V1/prepare_rerun_v1.py` | `1ed16d24bdceacd800abee1c362762386c948a8542600cae6e0d0e9ea511fb25` | unchanged since round 2 |
| `RERUN_V1/monitor_rerun_v1.py` | `4a965428542b4ccc911e19eb8871e7db8c6200edc49b9d48370326b45662114f` | unchanged since round 2 |

**241 site profile** (`RERUN_V1_241/`, derived; ✱ = changed in round 3):

| File | SHA-256 | Note |
|---|---|---|
| `../POST_20261110_SITE241_V1/derive_site241_v1.py` | `7f34561caec2d450c462d01aaceef7bc1ace21cf5f3495497223ae85f0e6627a` | ✱ builds `RERUN_V1_241/` by asserted replacements (R3-3 included) |
| `RERUN_V1_241/a4_action_common_v24.py` | `0e822b472f326c91063ba74f8368dbdd2bac0ce6ead4206f226e47242f837271` | 241: WORK, host, GPU0 UUID, `site_rebase`, `TRANSPORT_DIR`, 241 wire in `REPLACED` |
| `RERUN_V1_241/a4_action_runner_v24.py` | `5413e5f22af78befc8c8b3d1324e1a09c02ad695a48acd9364dae9f8cabf6bea` | 241: GPU0 by UUID, shim first on PATH, transport from `TRANSPORT_DIR` |
| `RERUN_V1_241/a4_action_wire_v3.py` | `b1286507434dc46c9123d1c8fa8519ca4c831f65e8c10329627b188ff56207fa` | 241 WORK (reviewed constant in `REVIEWED_REPLACEMENTS`) |
| `RERUN_V1_241/first_d0_server_request_runner_v3.py` | `6af123c0de240ba80638fd156e4c18b806a65d50aae1b1a45b75b244784fa224` | 241 host, same fixed options |
| `RERUN_V1_241/readonly_server_probe_v2.py` | `90ec5ad325af438a7788901b57ca83bd1a6f674c6d5850b69afb21141d613660` | 241: shim SHA check, GPU0 only |
| `RERUN_V1_241/execute_delegated_action_v14.py` | `23960d12567d2919c43118016038e8e1e5affb387139cd905eaee7b293665e3a` | 241: other-mainline root `/mnt/evo/thsxw/unitraj_av2_v1`, CL125 window |
| `RERUN_V1_241/coexistence_evidence_v2.py` | `2f442126b781dcf388442074cdbce9cfa1f353ba1b82d0b6db90d940da3aa121` | 241: CL125 job key form |
| `RERUN_V1_241/site_bin_nvidia-smi.txt` | `fb2d4884eb6c9a4b8417775d298486c9d828141d0b423f5eb0f700396844b1b9` | the GPU0 shim installed on 241 |
| `RERUN_V1_241/clock241_v1.py` | `e3b3fd59d487df16e53ed2df3f8f72e593f0b1a0b1d33e9bcbd4b07e5e29beeb` | 241 clock (pinned `measure()` of `tools/server_clock_measure_v2.py`) |

**Test tools** (test only; not part of the chain):
- `RERUN_V1/server_replay_rerun_v1.py`: `bf01bea6f879967da73160c7f6fb3163c457d05a4da39e04c4a4f3011720c732` | ✱ R3-4
- `RERUN_V1/test_watchdog_retry_v1.py`: `2a4c03bf9765850c32696d9ff540d9ca858219850ebb4d3951d0ccbcb8a5ca75` | new (R3-1)
- `RERUN_V1/test_probe_descendants_v1.py`: `f8189d6da76b018b13d67e7f25faa6136c4589eb31dd3d79e2fa475736bf5a9c` | new (R3-2)
- `RERUN_V1/test_readback_census_v1.py`: `4a069216573d1cc018b9670c835c8642e4371f6fa86a0937007ce9918336e63a` | new (R3-5)
- `../POST_20261110_SITE241_V1/scan_noise241_v1.py`: `a9d3a16308456b3175ba5c5cf78792c9ad2451003249abcced0edfb11dfa32cd` | new: read-only census noise measurement on 241 (R3-5)
- `RERUN_V1_241/walk241_v1.py`: `af7073deea4ab34a9082d64415d961e7e295f7cb735c4208c132288d7594f4d7` | new: the 241 walk (derived from `walk_rerun_v3.py`)
- `../POST_20261110_SITE241_V1/test_site241_v1.py`: `2a9c3b7d6f84cc9c4c9802c2e15191fcf0f73fd16ee97a94228f211dc30b0bad` | new: suite site241
- `../POST_20261110_SITE241_V1/cleanup_walk_241_v3.py`: `70438337f07303f28fb2a5f73e428e3a86b3d679c0f9bb721ec8bbd4c6b3093e` | new: guarded cleanup of the walk's own test objects
- `run_server_tests_v4.py`: `92f4d534ec78f10a10dbaec684f05e82bc9063b129f9d4fe3862c73adc8f01c1` | ✱ suites wdretry, probedesc, rbcensus
- `run_server_tests_241_v1.py`: `04df25c46657f9061bd8da62377b6b7f1601ee2a8908a1d3473068ee5b9604a8` | new: the 241 runner
- `fetch_server_test_output_241_v1.py`: `3fcddfa21b74043462fbbe6973fe5dc954f535585bc2fea0b87bab3b229dea9d` | new

**Server tests on the final bytes.**
- 243, `SERVER_TESTS_r3fin.log`: 71/71. The suites are chain24 7, chain24r1 13, classify 24, cpass 2, stage17r 14, sup15 5, wdretry 3 (new), probedesc 2 (new, 5 cases) and rbcensus 1 (new, 5 cases).
- 241, `SERVER_TESTS_t241r.log`: 55/55. The suites are site241 6, stage17r_241 14, classify_241 24, sup15_241 5, wdretry_241 3, probedesc_241 2 and rbcensus_241 1.

**Integrated walk on 241** (final bytes, label k6: `RERUN_V1_241/test-evidence/w241_k6/`). It ran through:
- the real executor v14, gate v24, runner v24, accept v15, classifier and amended_state;
- a real 241 probe with my recorded inspection, a real VPN check, a real 241 clock measurement, and real monitor calls before r2 and r3.

As in round 2, only the SSH hop is replaced. Each runner payload and remote command runs byte for byte on 241 through `server_replay_rerun_v1.py`, and the reply is the fetched stdout, stderr and exit code.

Walk results:
- **r1** (window-end route, no monitor): READBACK_PASS with outcome UNRESOLVED (the task root was absent), and occupancy was retained. p1 then replayed the real launch payload. The real stage v17r stopped at its guard (DEADLINE, failed check `auth`), with no admission, no GPU query and no training directory. The supervisor and watchdog finished with the watchdog proof, terminal COMPLETE, within the replay's 900 s wait.
- **r2** (after the real monitor MON_R2): READBACK_PASS with outcome RUNNING_BY_READBACK (stand-in session), and occupancy was retained.
- **r3** (after the real monitor MON_R3, at least 30 min later): READBACK_PASS, COMPLETE in 12.3 s (R3-5 retaking uncertain censuses). r3 released occupancy and recovered the launch SHA, and p3 removed the test roots and the receipt.
- **Check:** the classifier gave class (三), "never admitted (NOT_STARTED_DEADLINE)", and amended_state gave STOPPED_EXHAUSTED. Five tampers were refused: an extra RETURNED/ file, another terminal registration, a missing absence attestation, a GPU cap substitution and a bundle root substitution. A valid receipt was accepted.

The labels k1 to k5 were stopped by the defects R3-1 to R3-5, or by bytes that changed after their preparation (k3: executor; k5: remote v16). Each is described with its records in the self-check and the work log. No step was retried on the same label after a gate init, and no gate was left open.

**Disclosures.**
- The review, approval and window confirmation in the walk are synthetic (labelled TEST), as in round 2. The launch is registered directly as LAUNCH_UNKNOWN, with a 1 h run authorization, so the guard stops before any admission.
- The 241 GPU0 is shared by the whole lab: two other users ran jobs on it during the walk. A readback uses no GPU. A launch depends on the unchanged free-memory start rule, and other users' GPU apps are never counted as ours.
- Cleanups of our own test objects (R3-4 disclosure) were done after identity checks. Nothing outside our account was touched. Nothing of the other mainline was touched or signalled.
- On 243, the leftover walk-v3 test watchdog (PID 1448653, pre-fix supervisor, waiting for its term deadline) is still there, untouched. It will be handled with the user after the diagnostic batch.

**Not in scope.** The R2 tools (`compute_u_v3`, `estimate_budget_v3`), the package-1 formal chain, and the S6 grid planning.

Please list every blocking issue in one pass, and end with `VERDICT: PASS` or `VERDICT: BLOCK`.
