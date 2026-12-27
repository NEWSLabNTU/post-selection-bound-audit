# CL1014-05 phase B: Wayformer WOMD evaluation inputs built on 241, 5,858 of 5,858 windows, readback P3 PASS; one window ties across the 384th map position at line 788 [C01][C02][C03]

Tier 1 - if this is wrong Wayformer's evaluation inputs differ from the training transform, or the build stored a future field; recovered by: the build takes about ten minutes to redo, and the cache stays on 241 until the coordinator rules [C04][C05].
Action: run [C06][C07]

Written 2026-12-11 22:00, session 「Wayformer WOMD 缓存构建执行」 (side B executor), for 科研（7）, skills release `T5\cl635_skills_release_active`, reviewer tools v6 [C08].
Received: release CL1014-05 9974f691..., receipt `_2` ending `RESULT: PASS` on those bytes [C09].

## 1 Result

| Item | Observed |
|---|---|
| P1 window list | cde6c99c..., 5,858 keys [C10] |
| Scan pass (rule CL1014-03 Q2) | 5,858 scenes, none listed, 275.8 s [C11] |
| Build | 5,858 records, 269.4 s; 8,590,713,499 logical field bytes [C12] |
| P3 readback | 5,858 records, 0 fields outside the allow-list, 0 problems, P3_PASS [C01] |
| `0.h5` | 1,075,676,165 bytes, sha256 `5d305e6133f54e58dc0b63332fb3fa8e5263933b48b39ce8b6ecc81159992935` [C13][C14] |
| `file_list.pkl` | sha256 `8851631d5c1f9208ce8a34774bc96d6b60d6855cbd8b401a6197ceccfe7a1acd` [C15] |
| `record_digests.jsonl` | sha256 `f9e97d41ed3c89bb982348e2784eaef024da37789139a9b4d60ae806f44caa85` [C16] |
| `build_receipt.json` | sha256 `a79e403195d28ac04b5f221ff223402a0b935829b129392abbf7ca43bd7988f3`; `future_fields_stored` 0 [C17][C18] |
| Bound UniTraj files as imported | `base_dataset.py` c190bd89..., `common_utils.py` f26f3866..., `types.py` ba698386..., `wayformer_dataset.py` d2bb739f..., `visualization.py` 55b79348... [C19][C20][C21][C22][C23] |
| Other code | the code manifest (`build_eval_wf_b.py`, `end_line.py`, `plan_B.json`, and `fingerprint.py`, `scalar_argsort.py`, `readback_check.py`, `builder_config.json` copied from the rehearsal's `code_r4b`) checked on 241 before any scene was opened: MANIFEST_RC 0 [C24][C25] |
| argsort calls (scan and build passes) | line 624: 11,716; line 788: 11,716; line 916: none [C26] |

The receipt lists 429 imported sources. They include the interpreter's own standard library, because the environment sits below `/mnt/evo/thsxw/unitraj_av2_v1`; this is the rehearsal's filter, unchanged [C27].

## 2 Access lines (in `INPUT_PROCESS_ACCESS.jsonl`, sha256 `0f7f5ac6aed2b1220f3f19e187494e65324f290ea31111cb6dd52532936215bc`) [C28]

- Start 2026-12-11T21:49:11+08:00, written by the builder (pid 632596) [C50] before the converted manifests and scenes were opened: 5,858 registered windows, future-field count 0 [C29].
- End 2026-12-11T21:58:40+08:00, written by `end_line.py` after the readback: build-pass deserialized 5,858, stored 5,858, future-field count 0, readback P3_PASS [C30][C48][C49].
- **Each scene was deserialized twice.** The scan pass ruled in CL1014-03 Q2 runs every window through clearing and the transform before anything is stored. The build pass then deserializes again. The end line therefore carries `deserialized_scenarios` 5,858 (build pass) and `scan_deserialized_scenarios` 5,858 (scan pass): 11,716 deserializations of 5,858 distinct scenes [C30][C26]. The MTR entry had one pass [C31]. Futures were cleared right after each deserialization in both passes [C32][C51].

The full lines, as written on 241 [C29][C30]:

```jsonl
{"access_accounting": "build, not a read", "file_set": "/mnt/evo/thsxw/womd_eval/formal_v1/converted/*/raw_identity.jsonl referenced converted_file (registered windows only)", "kind": "start", "output_future_field_count": 0, "output_scope": "/mnt/evo/thsxw/womd_eval/wf_eval_inputs_cl1014", "pid": 632596, "purpose": "Wayformer WOMD evaluation inputs (history and map); futures cleared right after deserialization; no evaluation future field stored", "registered_windows": 5858, "time": "2026-12-11T21:49:11.852979+08:00", "window_manifest_sha256": "cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f"}
{"access_accounting": "build, not a read", "builder_pid": 632596, "builder_rc": 0, "deserialized_scenarios": 5858, "file_set": "/mnt/evo/thsxw/womd_eval/formal_v1/converted/*/raw_identity.jsonl referenced converted_file (registered windows only)", "kind": "end", "outcome": "built and read back", "output_future_field_count": 0, "pid": 937687, "purpose": "Wayformer WOMD evaluation inputs (history and map); futures cleared right after deserialization; no evaluation future field stored", "readback": "P3_PASS", "readback_line": "P3 records=5858 fields_outside_allow_list=0 problems=0 (expected: problems 0, outside 0)", "registered_windows": 5858, "scan_deserialized_scenarios": 5858, "stored_scenarios": 5858, "time": "2026-12-11T21:58:40.248013+08:00", "window_manifest_sha256": "cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f"}
```

## 3 Tie reading at line 788 (release section 2, additional reading)

- Read in the scan pass, from the argsort result for the ego row; the result itself is passed on unchanged [C33][C34].
- 518 of 5,858 windows have more than 384 map columns, so a cut exists [C02].
- **1 window has equal 384th and 385th distances: `7033b3f4ec7f98a5`.** It has 386 columns; the tie value is 969.3364804259905; 3 segments share it, and 1 of them is kept [C03]. At this window the kept set of segments, not only their order, can depend on the branch.
- 0 windows tie at the cut between empty padding segments (distance 1e10) [C02].

## 4 Layout of the output folder, and other deviations

- `/mnt/evo/thsxw/womd_eval/wf_eval_inputs_cl1014` was absent at the preflight (21:46:25) and again at the launch check [C35][C36]. The launch created it. Inside it:
  - `code/` and `runtime/` (temporary and cache directories of the run);
  - the access log, `scan_native_output.txt`, `builder_console.txt` and `readback_console.txt`;
  - `out/`, the cache, which the builder creates only after a clean scan [C37][C38].

  Reason: the start line must precede the first opened scene, while the cache folder must not exist when the scan stops a run. The release names a single folder, and the access block allows writes there alone.
- The builder copy differs from r4b (550d5a6f...) only by the release's changes:
  - the write prefix;
  - the access lines, with an end line written by the builder itself if the scan stops the run;
  - the line-788 reading;
  - pid and scan count in the receipt [C39].

  The end line after a completed build comes from the separate `end_line.py`, so that a refusal at any point also gets an end line [C40].
- My PC stand-in test of the new code failed once (r1) on its own test case: the constructed tie sat near rank 200, not at the cut. r2 fixed the case and passed 10 of 10 [C41][C42]. Both versions are kept.
- Disk: the folder holds 1,083,683,614 bytes. `/mnt/evo` has 54,968,905,728 bytes free after the run, 56,053,170,176 before [C43][C44][C45].
- Nothing deleted. No GPU: `CUDA_VISIBLE_DEVICES` was empty and the builder refuses otherwise [C46]. `raw` was not touched. The cache stays on 241.

## 5 Files

- PC: `T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\`
  - `code/` (builder copy 794f404b..., `end_line.py`, `plan_B.json`, `MANIFEST.sha256`);
  - `scripts/` (`make_builder_b.py`, `make_launch_b.py`, launch template and `launch_b_241.sh`, `preflight_b_241.sh`, both PC tests);
  - `records/` (consoles and `PRE_RUN_SHA_*.txt`, each written before its run) [C47].
- 241: `/mnt/evo/thsxw/womd_eval/wf_eval_inputs_cl1014/` as in section 4.
- Still open, not part of this release: the 12-12 morning read of `read_s08_waiter_142.sh`.

SUPERSEDED-OK ssh_log.py this line's 241 wrapper; ssh_log_cl447_s15.py is a CL447-specific variant, not its replacement
SUPERSEDED-OK test_builder_b_pc_r2.py cited as the passing test; test_builder_b_pc.py is its failed first version, kept
SUPERSEDED-OK build_eval_wf_r4.py cited as the r4b source of the phase B copy, as the release binds it

```access
READ   | pc  | T5\cl992_wayformer_womd_training_package
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
READ   | pc  | T5\cl1014_wfwomd_p5_and_n0_gates
READ   | pc  | T5\cl722_mtr_trial_dispatch\records\supp06_20261129
READ   | pc  | T5\cl635_skills_release_active
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1
READ   | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/cache/WINDOWS.jsonl
READ   | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/converted
WRITE  | 241 | /mnt/evo/thsxw/womd_eval/wf_eval_inputs_cl1014
READ   | 241 | /mnt/evo/thsxw/womd_train/cl992_p5_rehearsal
FORBID | 241 | /mnt/evo/thsxw/womd_eval/raw
FORBID | pc  | T5\cl250_womd_eval_ledger_forward
FORBID | pc  | T5\cl992s_wayformer_womd_sealed_prior
```

```claims
C01 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\records\LAUNCH_B_241_console.txt | 16 | contains "P3 records=5858 fields_outside_allow_list=0 problems=0"
C02 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\records\LAUNCH_B_241_console.txt | 12 | contains "CUT_TIE_788 windows_read=5858 windows_over_384_columns=518 tie_at_cut_nonempty=1 tie_at_cut_empty_padding=0"
C03 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\records\LAUNCH_B_241_plain.txt | 1 | contains "CUT_TIE key=7033b3f4ec7f98a5 columns=386 d384=969.3364804259905 d385=969.3364804259905 empty=False tie_at_cut=True tie_group=3 tie_kept=1"
C04 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\records\LAUNCH_B_241_console.txt | 8 | contains "BUILDER rc=0 seconds=550"
C05 | line | T5\cl1014_wfwomd_p5_and_n0_gates\RELEASE_CL1014_05_P5_PHASE_B.md | 58 | contains "After delivery the cache stays on 241"
C06 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C07 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\scripts\launch_b_241.sh | e2eed54a469b364284fb62c4ebabd5609f094fc33f36b1fef1e793b1181597fe
C08 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 25 | contains "Reviewer tools v6"
C09 | line | T5\cl1014_wfwomd_p5_and_n0_gates\CLAIMS_RELEASE_CL1014_05_P5_PHASE_B_2.txt | 2 | contains "9974f691d75c1681094850098f91231040de1cc983eaa50c60df520636e00ca4"
C10 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\records\LAUNCH_B_241_console.txt | 9 | contains "P1_PASS keys=5858 sha256=cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f"
C11 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\records\LAUNCH_B_241_console.txt | 11 | contains "SCAN scenes=5858 listed=0 seconds=275.8"
C12 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\records\LAUNCH_B_241_plain.txt | 2 | contains "BUILD_DONE build_seconds=269.4270896781236 logical_field_bytes=8590713499 records=5858"
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\records\LAUNCH_B_241_console.txt | 24 | contains "5d305e6133f54e58dc0b63332fb3fa8e5263933b48b39ce8b6ecc81159992935  /mnt/evo/thsxw/womd_eval/wf_eval_inputs_cl1014/out/0.h5"
C14 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\records\LAUNCH_B_241_console.txt | 63 | contains "1075676165"
C15 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\records\LAUNCH_B_241_console.txt | 25 | contains "8851631d5c1f9208ce8a34774bc96d6b60d6855cbd8b401a6197ceccfe7a1acd  /mnt/evo/thsxw/womd_eval/wf_eval_inputs_cl1014/out/file_list.pkl"
C16 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\records\LAUNCH_B_241_console.txt | 26 | contains "f9e97d41ed3c89bb982348e2784eaef024da37789139a9b4d60ae806f44caa85"
C17 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\records\LAUNCH_B_241_console.txt | 27 | contains "a79e403195d28ac04b5f221ff223402a0b935829b129392abbf7ca43bd7988f3"
C18 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\records\LAUNCH_B_241_plain.txt | 5 | contains "RECEIPT future_fields_stored=0"
C19 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\records\LAUNCH_B_241_console.txt | 1680 | contains "c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3"
C20 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\records\LAUNCH_B_241_console.txt | 1684 | contains "f26f3866d4058beea7f5f139db572ca0cfdda748b6950f6ae546852876ff1e7a"
C21 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\records\LAUNCH_B_241_console.txt | 1688 | contains "ba69838632f0068e486619a5f692c7cf04c2ae57b5d4d17261163fed2a36d850"
C22 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\records\LAUNCH_B_241_console.txt | 1692 | contains "d2bb739f1d9f9a3cb99b9590639816bc785ce0f294eb5e41ab52c192a7a34490"
C23 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\records\LAUNCH_B_241_console.txt | 1696 | contains "55b79348239c39584f79ebde3be220ab4757c659ffe7ec919da517e94c97fe80"
C24 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\records\LAUNCH_B_241_console.txt | 7 | contains "MANIFEST_RC 0"
C25 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\scripts\launch_b_241.template.sh | 26 | contains "STOP code manifest differs; no scene opened"
C26 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\records\LAUNCH_B_241_plain.txt | 6 | contains "624=11716 788=11716"
C27 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\records\LAUNCH_B_241_plain.txt | 7 | contains "RECEIPT imported_sources=429"
C28 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\records\LAUNCH_B_241_console.txt | 20 | contains "0f7f5ac6aed2b1220f3f19e187494e65324f290ea31111cb6dd52532936215bc"
C29 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\records\LAUNCH_B_241_plain.txt | 3 | contains "kind=start output_future_field_count=0 output_scope=/mnt/evo/thsxw/womd_eval/wf_eval_inputs_cl1014 pid=632596 registered_windows=5858 time=2026-12-11T21:49:11"
C30 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\records\LAUNCH_B_241_plain.txt | 4 | contains "deserialized_scenarios=5858 kind=end outcome=built and read back output_future_field_count=0"
C31 | line | T5\cl722_mtr_trial_dispatch\records\supp06_20261129\womd_eval_published_access_append_20261130.md | 3 | contains "5,858"
C32 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\code\build_eval_wf_b.py | 207 | contains "        clear_future(scene)"
C51 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\code\build_eval_wf_b.py | 243 | contains "        clear_future(scene)"
C33 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\code\build_eval_wf_b.py | 288 | contains "cut_ties = {}   # window key -> reading at line 788"
C34 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\records\TEST_BUILDER_B_PC_r2_console.txt | 1 | contains "CHECK a_result_unchanged PASS"
C35 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\records\PREFLIGHT_B_241_console.txt | 16 | contains "TARGET_ABSENT /mnt/evo/thsxw/womd_eval/wf_eval_inputs_cl1014"
C36 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\scripts\launch_b_241.template.sh | 17 | contains "STOP target exists before the run"
C37 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\code\plan_B.json | 7 | contains "/mnt/evo/thsxw/womd_eval/wf_eval_inputs_cl1014/out"
C38 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\code\build_eval_wf_b.py | 379 | contains "target.mkdir(mode=0o700)"
C39 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\scripts\make_builder_b.py | 1 | contains "with the release's changes only"
C40 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\code\end_line.py | 1 | contains "or after a builder refusal"
C41 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\records\TEST_BUILDER_B_PC_console.txt | 2 | contains "CHECK b_tie_flagged FAIL"
C42 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\records\TEST_BUILDER_B_PC_r2_console.txt | 11 | contains "RESULT PASS 10/10"
C43 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\records\LAUNCH_B_241_console.txt | 1804 | contains "1083683614"
C44 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\records\LAUNCH_B_241_console.txt | 1806 | contains "54968905728"
C45 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\records\LAUNCH_B_241_console.txt | 6 | contains "56053170176"
C46 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\code\build_eval_wf_b.py | 334 | contains "refuse('GPU visible or not nice 19')"
C48 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\records\LAUNCH_B_241_plain.txt | 4 | contains "scan_deserialized_scenarios=5858 stored_scenarios=5858"
C49 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\records\LAUNCH_B_241_plain.txt | 4 | contains "readback=P3_PASS"
C50 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\records\LAUNCH_B_241_plain.txt | 5 | contains "pid=632596"
C47 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\records\PRE_RUN_SHA_launch_b.txt | 1 | contains "Clock read in this call: 2026-12-11 21:49:05"
```
