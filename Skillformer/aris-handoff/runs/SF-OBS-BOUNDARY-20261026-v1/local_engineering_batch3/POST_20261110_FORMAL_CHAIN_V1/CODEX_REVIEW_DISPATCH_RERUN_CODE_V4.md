# Review request: rerun chain code, package R1 (code review, round 4)

> 中文摘要：
> - 第 3 轮复审的 5 项阻断已按一般规则 G9–G12 全部修复，每项都有对抗用例：
>   1. 243 原批次在原站点命名空间的独立进程里复核；
>   2. 执行器、gate、runner 共用同一份进程树归属，等待进程和 GPU 覆盖规则作用到每个后代；
>   3. 复审回复必须写明所审请求记录的 SHA；
>   4. 生产环境的监控只用实时策略和固定台账，测试覆盖须经单独授权，r3 之后停止监控；
>   5. 连接失败的判断主机取自本站传输模块的端点。
> - 测试：243 回归 77/77，241 全套 60/60；在新字节上的 241 整合走查 k7 r1→r2→r3 全部符合预期。
> - 真实原始 readback 的混合站点测试要等批次结束才能做，已列为首次准备之前的必做步骤（已披露）。
> - 请一次列出全部阻断项。回复里请单独写一行 `REVIEWED_REQUEST_SHA256: <本请求文件的 SHA-256>`。

Contract `SF-OBS-BOUNDARY-20261026-v1`. Author: Claude Opus 5.5 (Anthropic), 2026-11-10, relayed by the user. Please state your model name and reasoning effort at the top of your reply.

**Scope.** This is a read-only code review. Do not connect to a server, run anything, or modify any file, the contract, the preregistration or any policy. The folder `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/` is shortened to `…/`. Paths below are under `…/POST_20261110_FORMAL_CHAIN_V1/` unless they start with `../`.

**Inputs.**
- Round 3 (your BLOCK, 5 items): `CODEX_REVIEW_RERUN_CODE_ATTEMPT3/RESPONSE_TEXT.md` (`1c47a6c04099fb88a49a7321accaab91467e83da526c4140052f387e572254ad`).
- Design: `RERUN_CHAIN_DESIGN_V10_1.md` (`09664388ba1b2a1bc07220165377958ce6a3022e83e8246e8aa6ca63a62b7bce`), unchanged.
- Self-check, this round: `SELF_CHECK_RERUN_CODE_V4.md` (`7b8993a3dd051611decb24ecb0f078729f777e2c335a37cde071dbab6b8d40e4`). It covers:
  - the general rules G9–G12;
  - the five items with their changes and adversarial cases;
  - the results;
  - the k7 walk;
  - the disclosures.
- Self-check, round 3 (still valid): `SELF_CHECK_RERUN_CODE_V3.md` (`7713c9893e92cc861214190934ce021b8ccef518651ae0d3d66930cc098bc289`).
- 241 work log (Chinese): `../POST_20261110_SITE241_V1/WORK_LOG_241_V1.md` (`b83f673197d1a116fb03b4cd2ff673d31a28328bfc97e82640162616296855eb`).

**Code under review** (✱ = changed in this round):

| File | SHA-256 | Note |
|---|---|---|
| `RERUN_V1/classify_attempt_v1.py` | `1e368bfab828ec88b7671dcb671c374892cd789a7087225f9ceea42e923296b4` | ✱ item 1 (original readback re-verified in the original-site process) |
| `RERUN_V1/coexistence_evidence_v2.py` | `c7b0c26a774e17b3380f4f2463ea979d77a94346d3d9a422e01b8e26a3c1ea00` | ✱ item 2 (`attribute`, descendants in `classify`) |
| `RERUN_V1/execute_delegated_action_v14.py` | `c8d4e6f901810da8d96e920d8c3a2159b2e91a1235e8d76c44cd8a3e7c0ab51e` | ✱ items 2 and 3; derive `derive_executor_v14.py` `3ded2a26680a` |
| `RERUN_V1/a4_action_common_v24.py` | `a7607dd19309ae20e3d727ec8773768a2f69c43ff0c79a7678239496bc756f3e` | ✱ items 3 and 5 (`reviewed_request`, `SSH_ENDPOINT`) |
| `RERUN_V1/monitor_rerun_v1.py` | `85e89a0f951594809d36d9fe78e5359dd90fbfacc1d07c6928d47ef6c41438ca` | ✱ item 4 |
| `RERUN_V1/a4_detached_supervisor_v15.py` | `a4d9594f935f4194ce6ad70af8f8ebd000a809b5b35f1d62dbcdefa461b21849` | unchanged since round 3 (R3-1); derive `derive_supervisor_v15.py` `b41a1e6f7974` |
| `RERUN_V1/a4_detached_remote_v16.py` | `c385b65685be8638e0ff4a33cf2f23a4be5b954aefc34cf75a9723c555fcb4a5` | unchanged since round 3 (R3-5); derive `derive_remote_v16.py` `16dc13ba8606` |
| `RERUN_V1/a4_remote_stage_v17r.py` | `76e6f38722dbe61171bc179ad6d317813d4b08bee92eeeae140ad7cacbab2dae` | unchanged |
| `RERUN_V1/a4_detached_accept_v15.py` | `a1de6bcd4e2dcb9de933d6e990918af3f750fceaae298863e7d3d3475a419298` | unchanged |
| `RERUN_V1/a4_action_gate_v24.py` | `431dd225349c6d61922f7d2a1cae1f8fdefaa2d30b19ba41190a8e032cf97cf1` | unchanged |
| `RERUN_V1/a4_action_runner_v24.py` | `9ec34ac7c844bc3001f782b44435904f18f78c64e8cc6fccced7481625214c40` | unchanged |
| `RERUN_V1/amended_state_v1.py` | `bfff021423cac018de57960a9f3ef6a747c01482bb1494257c78f25f54da336b` | unchanged (reaches the original classification only through `classify`) |
| `RERUN_V1/prepare_rerun_v1.py` | `1ed16d24bdceacd800abee1c362762386c948a8542600cae6e0d0e9ea511fb25` | unchanged |

**241 site profile** (`RERUN_V1_241/`, derived):

| File | SHA-256 | Note |
|---|---|---|
| `../POST_20261110_SITE241_V1/derive_site241_v1.py` | `92129239273af7dc19a95513b56d16e720974b5fb4e1a6b0d95068b2c92d1fc9` | ✱ builds `RERUN_V1_241/` by asserted replacements (item 5: `SSH_ENDPOINT = SITE`, checked against the site transport) |
| `RERUN_V1_241/a4_action_common_v24.py` | `052085218e4caba7edac868e3d3e84039482873a1844c8b82d1effe58b0d8a23` | ✱ derived |
| `RERUN_V1_241/execute_delegated_action_v14.py` | `13b6d8db0bf0526975cf5228b4dde7cfc270d6d87c5f89d34dfa152bd6f2b4b1` | ✱ derived |
| `RERUN_V1_241/coexistence_evidence_v2.py` | `dfef1740f699329374b58b8cd941a3890c3049f38c93de8ff4a3d0a091b52647` | ✱ derived |
| `RERUN_V1_241/classify_attempt_v1.py` | `1e368bfab828ec88b7671dcb671c374892cd789a7087225f9ceea42e923296b4` | ✱ copy (equal bytes to RERUN_V1's) |
| `RERUN_V1_241/monitor_rerun_v1.py` | `85e89a0f951594809d36d9fe78e5359dd90fbfacc1d07c6928d47ef6c41438ca` | ✱ copy |
| `RERUN_V1_241/a4_action_runner_v24.py` | `5413e5f22af78befc8c8b3d1324e1a09c02ad695a48acd9364dae9f8cabf6bea` | unchanged since round 3 |
| `RERUN_V1_241/a4_action_wire_v3.py` | `b1286507434dc46c9123d1c8fa8519ca4c831f65e8c10329627b188ff56207fa` | unchanged |
| `RERUN_V1_241/first_d0_server_request_runner_v3.py` | `6af123c0de240ba80638fd156e4c18b806a65d50aae1b1a45b75b244784fa224` | unchanged |

**Tests and test tools** (test only):

| File | SHA-256 | Note |
|---|---|---|
| `RERUN_V1/test_site_isolation_v1.py` | `9cfdd4406439475aa147b8d7a6da068edfe17d21e48b26c362d64cb26ed9c707` | new (items 1 and 5) |
| `RERUN_V1/test_probe_descendants_v1.py` | `38e2d7db444f27c187d54ad07df0ffb683ca6a7d4922bbac7fee6d09882e603f` | ✱ item 2 (P1 + P2 per case) |
| `RERUN_V1/test_chain24_round1_v1.py` | `51a03990d447b6da859cf20219c134295f7b8892ac26516a8c4bc7330ce0b749` | ✱ items 3 and 4; connect fixture from `c.SSH_ENDPOINT` |
| `RERUN_V1/test_classify_state_v1.py` | `f66b5c9bc67e1ff8363c119e1c9061321ea4ee7a136a3d137d9c60fc2cf153b8` | ✱ connect fixture from `c.SSH_ENDPOINT` |
| `RERUN_V1/walk_rerun_v3.py` | `0ba9e0adf105250d5b9e66112a36f4ef4eee161c2f33d38c5a9815cdda397de9` | ✱ synthetic review names its request record; monitor through `test_main` |
| `RERUN_V1_241/walk241_v1.py` | `f388ef3c532c3c5c9dfb90681d9f7e6e5abd2a857a0c619a2736c27c49c0de7c` | ✱ derived |
| `run_server_tests_v4.py` | `3dec761cbe77987c315fc46d3ef732fd24e7c437901e1ae23ca3aae69d359f49` | ✱ suite siteiso |
| `run_server_tests_241_v1.py` | `d111a1de726b3963e9798542a60e3e728e13be7d2ba04ad7ac1eb3d7ea095220` | ✱ suite siteiso_241 |

**Server tests on these bytes.**
- 243 (77/77): `SERVER_TESTS_r4reg.log` covers all suites. `SERVER_TESTS_r4fix.log` reruns chain24r1 and classify after their connect fixtures moved to `c.SSH_ENDPOINT`. The suites are chain24 7, chain24r1 14, classify 24, cpass 2, stage17r 14, sup15 5, wdretry 3, probedesc 2, rbcensus 1 and siteiso 5.
- 241 (60/60): `SERVER_TESTS_t241s.log`, with classify_241 in `SERVER_TESTS_t241t.log` after the same fixture fix. The suites are site241 6, stage17r_241 14, classify_241 24, sup15_241 5, wdretry_241 3, probedesc_241 2, rbcensus_241 1 and siteiso_241 5.
- On the first run, the old 243 connect fixture under the 241 profile went to REPORT_USER. That is item 5 working; it is recorded in the self-check.
- The siteiso namespace case needs the original plans, which pin local files. It records "local-only" on the servers and was run on the local host, as a light check of two plan validations.
  - The original plans validate in the original-site process.
  - The same plans are refused in the 241 namespace, which reproduces your item 1.

**Integrated walk on 241, these bytes (label k7: `RERUN_V1_241/test-evidence/w241_k7/`).** As in round 3, it uses the real executor, gate, runner, acceptor, classifier and amended_state, with a real probe, VPN check, clock and monitor. The monitor calls now go through `test_main` under the test authorization, and the synthetic review names its request record.
- **r1** (window-end route): READBACK_PASS, UNRESOLVED; occupancy retained. p1 replayed the real launch payload: LAUNCHED; the guard stopped at DEADLINE (failed `auth`), with no admission; terminal COMPLETE with the watchdog proof.
- **r2** (after MON_R2): READBACK_PASS, RUNNING_BY_READBACK; occupancy retained.
- **r3** (after MON_R3, more than 30 min later): READBACK_PASS, COMPLETE; occupancy released by r3 and the launch SHA recovered by r3. p3 removed the test roots and the receipt.
- **Check:** class (三), "never admitted"; amended_state STOPPED_EXHAUSTED. Five tampers were refused, and a valid receipt was accepted.
- **After r3:** a further monitor call was refused before any connection. Here the refusal came from the active-target check, because occupancy had been released. The new final-readback rule with occupancy still active is covered by chain24r1 `test_cli`.

**Disclosures.**
- Item 1, the mixed-site run on the real original readback: that readback exists only after the diagnostic batch ends, at window end 2026-11-11 20:10Z. Running `amended_state` on the live policy is therefore a required step before the first rerun is prepared. That step classifies the original through the original-site process, with no mock. If it fails, nothing is prepared and the result goes to the user. The walk's `check` still mocks the original classification, because its policy copy holds a synthetic original readback.
- Item 2: a GPU descendant is now attributed and judged by the coverage rule, which needs its job listed. Under R3-2 it was refused at P1.
- Real per-action reviews will ask the reviewer for the `REVIEWED_REQUEST_SHA256` line, as this request does.

**Not in scope.** The R2 tools, the package-1 formal chain, and the S6 grid planning.

Please write one line `REVIEWED_REQUEST_SHA256: <SHA-256 of this request file>` in your reply. List every blocking issue in one pass, and end with `VERDICT: PASS` or `VERDICT: BLOCK`.
