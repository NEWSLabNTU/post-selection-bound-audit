# CL807 seed 20261007, step 6, release r2: acceptance plan (MTR end handling, r2 staging)

Tier 2 - if wrong, seed 07 production stops at MTR's normal end, or stops watching MTR while MTR still trains, or r2 binds a wrong module, binding or folder; everything is staged in new r2 folders on the PC and on 142, nothing is launched, r1 is not written, and r2 returns through one reviewer gate and the owner's signature.
Action: none (stages r2; no production start)
Written 2026-12-07 12:16 (clock read 12:15:50 before writing), session 「CL462 接续」 (executor). Basis: supplement 03 [C01] with the owner's decisions on it [C02] and owner rulings 11:03 [C03]; release r1 [C04][C05].

Scope: release r2 of the seed-07 production candidate: the MTR control module with end handling, r2 copies of r1's staged files with their folder fields changed, a new NAS binding, the MTR binding carried if MTR is unchanged, the unsigned release r2, PC checks, one upload and one plan check on 142. Not in scope: production start, the continuation file (written after the parent starts; ruling 4), supplement 01's controls (their own plan).

## 0 Run order

1. Q1 MTR re-read: r1's unchanged read-only query [C06] on 142, output `records/CL807_S07_MTR_IDENTITY_R2_RAW.txt`.
2. B1 build: `build_s07_prep_r2.py` [C07] with the r2 module digest [C08] and that reading; writes `records/s07_production_prep_r2/` (new), the upload batch and the plan-check script. A rerun must refuse (outputs exist).
3. A1 AST check: `check_s07_prep_r2_ast.py` [C09], output `records/CHECK_S07_PREP_R2_AST_OUTPUT.txt`.
4. T1 template check: `template_check_s07_r2_local.py` [C10] (r1's cases [C11], r2 folder and release), output `records/TEMPLATE_CHECK_S07_R2_LOCAL_OUTPUT.txt`.
5. S1 stub test: `test_s07_mtr_end_r2.py` [C12], output `records/TEST_S07_MTR_END_R2_OUTPUT.txt`.
6. D1 diff: `diff_s07_prep_r2_local.sh` [C13], output `records/DIFF_S07_PREP_R1_R2.txt`.
7. U1 upload: the generated batch by sftp to `/tmp3/thsxw_wf/cl807/s07_production_prep_r2` (new), output `records/CL807_S07_PREP_R2_UPLOAD_RAW.txt`.
8. P1 plan check: the generated script on 142 through ssh142 [C14], output `records/CL807_S07_PREP_R2_PLAN_CHECK_RAW.txt`; r1's form [C15].
9. Delivery report through the v6 gate.

Each tool's digest is the one in this plan's claims; a tool that needs a fix gets a new file name, and the change is logged before its first run.

## 1 Property rows

| Row | Property | Check | Pass / must fail |
| --- | --- | --- | --- |
| Q1 | MTR is the process r1 binds: pid, start ticks, command, run_id, timing path/device/inode, config, producer, GPU, output, lineage and run_start identity equal r1's binding; no end record [C01 section 2 Staging] | B1 compares the Q1 reading with r1's binding before writing anything | same process: binding carried byte for byte / any differing field or an end record: B1 stops with nothing written; then rebuild with r1's query and report |
| M1 | With `<output>/runs/<run_id>/run_end_record.json` present for the bound run_id, no parent, share or manifest operation ends or refuses because the bound process has exited or its stream has stopped; the share in flight continues and writes `<receipt>.mtr_end.json` with the record's path and SHA-256; later shares skip the MTR process and sample checks and write the record's path and SHA-256 into their MTR receipts | S1 cases T4, T5 | record present: no abort, receipts carry path and SHA-256 / **must fail**: process gone and stream stale with no record ends or refuses as in r1 (T3, T3b); **must fail**: a record naming another run_id refuses (T6, and T7 in flight) |
| M2 | Before the record exists, process identity, the 60-second freshness rule, record-only excess and the parent's baseline capture act as in r1 | S1 case T1; A1 shows capture_live and validate_live are r1's bodies | live baseline and samples, no abort / **must fail**: stale stream, process alive, no record ends the share with exit 75 (T2) |
| M3 | Code changes sit in the MTR control module, plus folder constants (NAS module line 7, MTR load_control); entry, wrapper and admission are r1's bytes, so the share computation and noise drawing stay AST-identical to seed 06's per r1's AST output [C16]; every MTR change is listed | A1 | declared changes only / **must fail** (self-tests): a share_worker constant, a second NAS constant, identity(), GUARD_SHA |
| M4 | The end branch is exercised on the PC with a stub process, GPU listing, timing file and end record: record appearing during a share; share starting after the end; no record | S1 T4, T5, T3/T3b; T8 covers an empty record read while the trainer writes it (the entry writes with open+write, no rename [C17]) | as listed |
| R1 | Release r2 carries r1's fields with the new paths and digests, status DRAFT_NOT_RELEASED; changed keys exactly nas_input, statements, training_control; MTR statement says what happens at MTR's end; continuation statement per ruling 4 [C03]; order statement per the owner's decisions [C02] | B1 assertions; D1 shows the statement diff | as built / any other changed key stops B1 |
| R2 | r1's template cases on r2: candidate passes; seed, wave, entry, MTR ruling, destination, shares, unsigned parent refused | T1 | 1 pass + 7 refused / any refusal missing |
| S2 | Staging: r1's folders not written; r2 folder new on PC and on 142; the 142 plan check writes only in `s07_production_prep_r2/plan_check_env` and reads exactly INDEX plus the window files on the NAS | U1 mkdir refuses an existing folder; P1 audit hook and find | as in r1 [C15] / a write outside plan_check_env raises |

## 2 Coverage boundary

- The real identity() (r1 code, /proc and nvidia-smi) cannot run on the PC; S1 replaces it with a reading of the stub process and listing. A1 shows identity() unchanged from r1.
- The real share monitor runs in S1 (registered GPURehearsal observed/monitor, 2 s polls); its os._exit(75) is replaced by recording 75.
- Residual risk, reported and not fixed [C01 section 2]: if MTR's last checkpoint save leaves its stream silent for over 60 s before the end record appears, the share in flight still ends with exit 75.
- P1 runs the entry's plan op, as r1 did; it does not reach the parent's capture or a share.

## 3 Stops

- B1 stops on any input digest difference, an MTR difference or an end record at the Q1 reading: nothing staged, report.
- A failing row: stop and report the mismatch; the check is not loosened.
- 142 below 1 TB free on /tmp3 or the upload target existing: no upload, report.

## 4 Delivery

The r1-to-r2 diff, the AST output, the stub output, the template-check and plan-check outputs, the Q1 reading, this plan and its digest, the actual times, and the residual risk.

```claims
C01 | sha | cl807_wayformer_noise_production/SUPPLEMENT_03_CL807_S07_STEP6_MTR_END_AND_CONTROLS_FIRST.md | 041beb1fa8d11333c66b234fdf33ecb78657741965eb4e473cf7f3f9ccc70cf4
C02 | sha | cl807_wayformer_noise_production/records/OWNER_DECISIONS_S07_SUPP03_20261207_1205.txt | 8d0909a572d14cb956f2e538aac45c8a6fd84c06cc4218ad979a07385196b6f9
C03 | sha | cl807_wayformer_noise_production/records/OWNER_RULINGS_S07_S08_SUPP01_20261207_1103.txt | ce5e5bf925ec6abf4c4cc26290d87e912983b30f61700cbb441184b8bb607fe8
C04 | sha | cl807_wayformer_noise_production/records/s07_production_prep_r1/PRODUCTION_RELEASE_CANDIDATE_CL807_S07_r1.json | 89467f63bcb682b77790792fca255783ecc21e5fb1bb21bc9a17008b1a70c1fa
C05 | sha | cl807_wayformer_noise_production/records/s07_production_prep_r1/PREP_SHA256.txt | 4a13f2a1ad1f1a337f8b1d326ad25415141186b1e3c148e886d19618f7a397b1
C06 | sha | cl807_wayformer_noise_production/records/s07_prep_tools/read_s07_mtr_identity_142.sh | 26cb76beeed9024efca86163381c01c724ba9a40a4d4472304164d5e290305a8
C07 | sha | cl807_wayformer_noise_production/records/s07_prep_tools_r2/build_s07_prep_r2.py | d04be803303090de43eb4848ab6d71a67b7c0a50ab1a9c2201764a0b0d3365df
C08 | sha | cl807_wayformer_noise_production/records/s07_prep_tools_r2/cl807_mtr_record_r4.py | 1232c6347aff5f9412220c345d3fe93f31f334c730810d5471d9945f92bc07b9
C09 | sha | cl807_wayformer_noise_production/records/s07_prep_tools_r2/check_s07_prep_r2_ast.py | eabcb85dd1ea013f039050f8092f9fd1dbf56d1f18c7202c6de2a10a99b95860
C10 | sha | cl807_wayformer_noise_production/records/s07_prep_tools_r2/template_check_s07_r2_local.py | d33e6e8eb942840fbda495d751af25dd027c50a9cb663c2e50dcf8c10d34df35
C11 | sha | cl807_wayformer_noise_production/records/TEMPLATE_CHECK_S07_LOCAL_OUTPUT.txt | decaa9c9e4b465995e1d752cd9726924f6a7a349899fc78391171074f92f6542
C12 | sha | cl807_wayformer_noise_production/records/s07_prep_tools_r2/test_s07_mtr_end_r2.py | ec6eced7ca90576337007d8a7d336052de31fe3fc9e0316de94609638016fee6
C13 | sha | cl807_wayformer_noise_production/records/s07_prep_tools_r2/diff_s07_prep_r2_local.sh | 3804eb84de0e772a1212c10aebab79f8b1ea3a4349ea6fc1eda0b0b697be8db0
C14 | sha | cl471_wayformer_training/remote/ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C15 | sha | cl807_wayformer_noise_production/records/CL807_S07_PREP_PLAN_CHECK_RAW.txt | b32718d8667385c83feed0e70fd10ff174b95c29149413b921fcafd09aff78fd
C16 | sha | cl807_wayformer_noise_production/records/CHECK_S07_PREP_AST_OUTPUT.txt | 7b02f957aead832aed317676cf76a036b3d24d51dff066d2af93bae41cbde3f7
C17 | sha | cl829_mtr_formal_training_entry/exec/entry_r3/train_entry.py | 1bfdeee05e7ff1ac2f9b9ab89977a7dd54bf848157305bf6c1c6102a5d7c41c0
C18 | sha | cl788_wayformer_ledger_stage_b/code/gpu_rehearsal_r4.py | dcb15f83fa1cf35bbef9a5e664104765625b990e588fde975dbfe38d62b42f9a
C19 | sha | cl807_wayformer_noise_production/records/verify_plan_claims.py | 0805e28f355ee516a5252b1ccb1a06a71b59bd5ac7d76c3a99999390967e9281
```
