# CL770 Stage 1 generated inputs and live readback

Tier 1 - generated inputs for the next review, with formal operations separately authorized.
Action: none

**Disposition** STAGE 1 GENERATION AND READBACK PASS. The healthy and fault inputs were generated in the two existing private roots. Both runs completed in the approved order and their original numerical and runtime evidence was returned. Production recovery, injection and formal consumption are outside this handoff. [C01][C06][C07][C08][C09][N01]

## Interface correction and offline replay

The earlier controller looked for the wrapper footer in Windows subprocess bytes and failed on CRLF. The new binder uses the footer as a locator and the structured receipt as the source of remote exit status. It binds host, ordinal, request, both raw streams and their text projection. The previous generation and readback acceptors are reused from their unchanged source. The wrapper, four bound requests and payload retain their approved bytes. [C02][C03][C05]

The replay used original wrapper outputs from 5210 and 5211 plus LF copies. The observed statuses agreed. Eleven cases rejected missing or invalid receipt evidence, including duplicated footer, wrong host, number, request or status, truncation and corrupted streams. The remote failure and timeout statuses were preserved. Six actual-controller replays used a recording transport and verified the sequence and stop behavior, including a parser failure. The final readback function was stubbed in those control-flow replays. Numerical acceptance rests on the live readback below. [C02][C04][C10]

## Target observation and evidence

All timestamps below are Asia/Taipei on 2026-12-02. [C06][C07][C08][C09][C11]

| Stage | Receipt and time | Observed |
|---|---|---|
| Existing roots | 5212, 11:16:37 | The raw landing markers matched the accepted originals. The recorded landing writer had exited and the named generated outputs were absent. Remote rc 0. [C06][C11] |
| Identity and scratch | 5213, 11:16:38 | `newslab-server-241`, account `thsxw`, UID `1000090`, 36,730,273,792 bytes free. Remote rc 0. [C06][C11] |
| Healthy generation | 5214, 11:16:39–11:16:43 | Generator PID 1399336, birth ticks 654591196. Launcher and remote rc 0. [C06][C07][C12] |
| Fault-branch input generation | 5215, 11:16:43–11:16:47 | Generator PID 1399992, birth ticks 654591647. Launcher and remote rc 0. [C06][C08][C13] |
| Byte readback | 5216, 11:16:48 | 24 raw original evidence files copied with matching hashes. The two launcher and generator identities were checked closed, the original 72-member landed packages retained their hashes, and the named downstream phase paths were absent. Remote rc 0. [C06][C09][C12][C13][C14] |

Both live generators ran with PID, IPC, mount and network namespaces distinct from the observer. The case root was read-write, the package and exact project environment mounts were read-only, and the device view used tmpfs. The returned closure evidence matched the stdout witnesses. [C06][C12][C13]

Each branch had 40 windows, 40 recordings and 549 generated inputs verified by digest. Its two CL149 F3 checks passed on generated in-memory targets, and the three original synthetic B3 comparisons passed at 40 windows each. The native pair produced the same comparison-recipe digest, `5c03ac08c777ff76ecfcda21e06ca7fdf1c153ed6e52842bc1dc451c5a9ac647` [C15]. The two manifests, common environment binding, original audits, and four synthetic H5 paths, digests and Linux stat records are available in the readback and campaign binding draft. [C06][C14][C16]

## Scope and handoff

The saved inputs were the accepted prior report and landing records, old control inputs, exact requests and wrapper, and the new local replay and site check. The pre-side-effect execution freeze holds the reviewed source and request digests. The five foreground wrapper calls were C10 precheck, site metadata, C07 healthy, C08 fault, and C09 readback. The scan covered the fixed roots, task process metadata, GPU status and the bound project environment. Writes from the two generation requests were confined to their case outputs. There was no second land, fallback retry, GPU compute, model or real-data access, cluster change, formal entry, or initialization. No subagent made calls. [C01][C03][C06][C11][N01]

The exact recovered artifacts are under `readback/healthy` and `readback/fault`, with their `remote_metadata.json` files. The draft `NEXT_CAMPAIGN_BINDINGS_DRAFT.json` is ready for review of the next separately governed stage. [C12][C13][C16][N01]

```claims
C01 | sha | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_landing_stop/GATE_AND_CONTINUE_CL770_LANDED_01.md | 4b95ffe1d8cfb9e141a57ed8cb177ca7ffc87f18c383d97ae7b5c340b954e319
C02 | sha | cl770_cl417_eval_implementation/cl770_recovery_stage1_continue_01/continue_stage1.py | ba35100934bba5be7e4e2f76d1083fbc14a43324ea26039673a13c1a38046ef0
C03 | sha | cl770_cl417_eval_implementation/cl770_recovery_stage1_continue_01/records/execution_freeze.json | 226f908a2656b354eba96952c9e1018b9f68ddbaaa91679ab473be871f7f8846
C04 | sha | cl770_cl417_eval_implementation/cl770_recovery_stage1_continue_01/records/replay_summary.json | 5fd6540f9705d1b24629559043f0fdaf8eb303f2db57f3c7b0e8e2d5e9697d07
C05 | sha | cl770_cl417_eval_implementation/cl770_recovery_stage1_continue_01/controller.diff | 8d58d45ce6eb49711aa7a2050af39db91710b4e707068a33eb84bfc63831b56b
C06 | sha | cl770_cl417_eval_implementation/cl770_recovery_stage1_continue_01/records/outcome.json | 6d56f8dc0ac7cc8725ae8783df73c1ff410cdac1e4bf7e0c42ba08dd6ec9cb38
C07 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5214_10.4.42.241/meta.json | ae2172c6b3015ef10489dbd80506e0aa4feb81290e627856e7084e2493079966
C08 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5215_10.4.42.241/meta.json | 804a788a6bc9a93f2627b827b6307c6a9151388a87bccc8cad1370923d139324
C09 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5216_10.4.42.241/meta.json | 105f5ec8558325109b9e9257e5bdf0ff15eb37a99eac4461ef53c0b45b502de3
C10 | sha | cl770_cl417_eval_implementation/cl770_recovery_stage1_continue_01/records/replay.stdout.txt | 8b4ba0142478e9543762687a4aade0b53161cb9db627050f4b8cba34db8efd9b
C11 | sha | cl770_cl417_eval_implementation/cl770_recovery_stage1_continue_01/records/continuation.stdout.txt | 82ed8d6de2e12b02adbb5d9675fc3638e9d5b26e45714608b1e71994a4563aab
C12 | sha | cl770_cl417_eval_implementation/cl770_recovery_stage1_continue_01/readback/healthy/remote_metadata.json | b49e30d2d95968b43034a2068826c6ef89fe9690ca725e9a407de9f4467a5d9c
C13 | sha | cl770_cl417_eval_implementation/cl770_recovery_stage1_continue_01/readback/fault/remote_metadata.json | f4bc1e69843d0bc3265c5a4140c49bbf75aab11e1850cadb97997095266dd0b3
C14 | sha | cl770_cl417_eval_implementation/cl770_recovery_stage1_continue_01/records/remote_readback.zip | a12e65d6654ccf0332a9f47185e3d37f8218dcc1ece0be4b6cc349596b8c82d3
C15 | sha | cl770_cl417_eval_implementation/cl770_recovery_stage1_continue_01/readback/healthy/staging/comparison_recipe.json | 5c03ac08c777ff76ecfcda21e06ca7fdf1c153ed6e52842bc1dc451c5a9ac647
C16 | sha | cl770_cl417_eval_implementation/cl770_recovery_stage1_continue_01/NEXT_CAMPAIGN_BINDINGS_DRAFT.json | a4d5eb96a440d25c94d6e9bccc3e370ea3a362bdb819642388c83862b70e43f5
N01 | nocode | Approved scope and pending later work.
```
