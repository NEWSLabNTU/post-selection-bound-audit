# CL807 supplement 01 — acceptance and execution plan r1: T3 and changed-batch for seeds 20261007 and 20261008, and the seed-07 in-place writeback comparison (CL137 port)

Tier 1 - if wrong, the 07 or 08 F3 documents bind control receipts made on the wrong checkpoint or by a changed method, or a control holds the MIG when a CL807 segment is due; recovered by rerunning the label-free controls into new roots. Nothing is sealed, frozen or label-read.
Action: none (plan only; each run below is listed with its tool)

Written 2026-12-07 11:40 (clock read before writing), session 「CL462 接续」 (executor), under supplement 01 [C01] and the owner rulings of 11:03 [C02]. Language: English, as supplement 01 asks.

## 0 Already done before this plan (disclosed)

- Step 0: the supplement's CLAIMS receipt passed and was recorded in the step-0 record [C03].
- Step 1, read-only, wrapper call #2265 (11:12:24–11:12:31) [C04], summarized by [C05] into [C06]:
  - all eleven bound files match: the 07 and 08 checkpoints, both `model_check.json`, 07 `final_checkpoint.json`, the 07 formal HEADER and INDEX, the 08 DELIVERY, the cache INDEX, the preflight and the speed list;
  - both `model_check.json` exist; the checkpoint digest inside each equals the bindings;
  - seed 06's control root is unchanged: 64 files, all equal to the saved READ_02 inventory, prepared copies, package manifest, requests and parent; newest mtime 2026-12-05 20:53:48;
  - `/tmp3` free 2,631,751,905,280 bytes;
  - seed 07 has 143,158 replacement actions on the 100 speed-list windows, equal to 31 × ΣL_w (L_w from 3 to 195);
  - the three write roots are absent.
- Derivation, run before this plan: `derive_seed_controls.py` [C07] wrote `s07/` and `s08/` with manifests [C08][C09]. Rule counts are in [C10][C11]. Pinned digests are left as tokens in `*.template` files. No derived file has been run.
- Port drafts written, not run: `cl137wf/cl137wf_s07.py` [C12] and its CPU fixtures `cl137wf/test_cl137wf_s07.py` [C13].

## 1 Run order

Every run saves its output under `records/` as a new file with `rc` appended. Each tool written after this plan has its digest recorded in `records/RUN_LOG.md` before its first run. A failing row stops at that row: no output is rewritten and no check is loosened. My own tool defects are fixed and rerun under a new file name, keeping both versions.

CPU on PC (now, during the 08 GPU segment):
1. D1 diff check on the templates, per seed.
2. `build_package.py`, per seed (derived; writes `package/`, `PREPARE_REQUEST.json`, `PACKAGE_MANIFEST.json`).
3. D2 package bytes, per seed.
4. Q1 request check on `PREPARE_REQUEST.json`, per seed, with its must-fail cases.
5. M1–M6 mechanics: the derived `check_port_mechanics.py`, per seed.
6. Fill the request pin into `make_deployment.py`, then run it, per seed.
7. C1–C2: build the CL137 port package and its plan request; run the port's CPU fixtures on that package.

CPU on 142 (nice 15, ionice best-effort 7, one process at a time, one call per step):
8. Deploy and prepare seed 07, then seed 08 (the derived `deploy_prepare_142.sh`, wrapped only by `nice`/`ionice`).
9. Read back each seed's prepared files by sftp.
10. Q2 positive selection and prepared inputs, per seed; then fill the binding pin and run `finalize_requests.py`; Q1 again on `EXECUTION_REQUEST.json`; then fill the two pins of `build_gpu_launch.py` and run it.
11. Deploy the CL137 port package and run its CPU `plan` mode; read back `PLAN.json`; build `RUN_REQUEST.json` and the GPU launch script.
12. D1 again on all final derived files.

GPU on the MIG, only after the 08 GPU segment has exited (ruling 3 [C02]):
13. A1 admission read before each launch: the 08 chain's `exit.txt` present, no compute process on the MIG's parent GPU, MIG free ≥ 28 GiB [C14], `/tmp3` ≥ 1 TB free.
14. Seed 07 controls (foreground parent, as seed 06's), then readback, final readback, `verify_final_records.py`, `check_raw_controls.py`, receipts.
15. Seed 08 controls, the same steps.
16. CL137 port run (foreground parent), then readback and an independent recomputation of the summary from the downloaded `ACTIONS.jsonl`.
17. Hand the MIG back. No control starts while a CL807 segment holds the MIG. If 07 production is signed and due, it starts after the running control exits.

## 2 Property rows

Seed 06's rows [C15], applied to each seed through the derived files:

| Row | Property and source | Check | Passing case / single-field failing case |
|---|---|---|---|
| M1 | Full-channel editing; masks and valid rows untouched [C15] | derived `check_port_mechanics.py`, all-channel fixture | all invalid channels edited / an omitted channel fails the full-array assertion |
| M2 | P3 stream and input index [C15] | registered PCG64 SeedSequence fixture | registered stream / a changed index fails the byte comparison |
| M3 | P2 undefined branch [C15] | no-object fixture | skipped with no non-target history / one valid non-target changes the disposition |
| M4 | Positive selection and fixed-case stop [C15] | first eligible ordinal, lowest native slot | ineligible earlier ordinal skipped / no eligible slot refuses before forwarding |
| M5 | Positive result rule [C15] | fake-adapter pair | changed trajectory with unchanged Top-1 passes / unchanged output stops without substitution |
| M6 | Independent batch layouts [C15] | registered companions and positions | original layouts / one companion-order change fails |
| M7 | Real model and support identity [C15] | the derived control verifies package, cache, list, prepared records and the seed's own model check before forwards | exact identities / one digest or identity change is refused |
| M8 | T3 attribution and changed-batch disposition [C15][C16] | receipts, then derived `verify_final_records.py` and `check_raw_controls.py` | reproducible originals / a differing original repeat stops attribution; an unreachable flip refuses |

Rows added by supplement 01:

| Row | Property and source | Check | Passing case / single-field failing case |
|---|---|---|---|
| D1 | The derived files differ from seed 06's only in seed constants, roots and run-bound pins [C01] | `check_derived_controls.py`: each side is normalized with its own values (06 values on the 06 side, the seed's on the derived side) to the same placeholders; the normalized texts must be byte-identical; the unified diff is saved | derived files / a derived file with one extra changed character fails |
| D2 | The package equals seed 06's except the control file (and, for 08, the 08 bindings file) [C01] | `check_package_bytes.py` against seed 06's manifest; controls equal the derived file; 08 bindings equal e05e764a… | built package / one changed package byte fails |
| Q1 | The request binds the seed's checkpoint and model check, seed 06's cache, preflight and speed list, and the supplement as authorization [C01] | `check_seed_request.py` on both requests | the real request / **must fail**: the same request carrying seed 06's checkpoint digest; also seed 06's model-check path |
| Q2 | The positive selection repeats seed 06's: ordinal 0, window prefix 00a5a6579eb9, slot 1, object d6a9f218d62f55bf, P1 constant 7; the prepared input, batch and layout records equal seed 06's [C01] | `check_positive_selection.py` on the readback, before `finalize_requests.py` | prepared seed records / **must fail**: a selection with slot 2 stops before the first forward |
| A1 | Admission: no CL807 segment on the MIG and ≥ 28 GiB free [C01][C14] | `admission_read_142.sh` before each GPU launch | 08 chain exited and memory free / a present CL807 process or less memory: no launch; report the reading and wait |

Section 2, the CL137 port [C01][C17][C18]:

| Row | Property and source | Check | Passing case / single-field failing case |
|---|---|---|---|
| W1 | In-place R(o,i) equals S0 outside slot o and candidate i at slot o, over the four AGENT_FIELDS the compaction moves [C12] | `check_inplace` on every action at run time; fixtures [C13] | built inputs / **must fail**: one changed value in slot 6, in the target slot, or in slot o's mask |
| W2 | The cache and ledger replacement counts agree per window; the total equals step 1's 143,158 [C06][C12] | `replacement_map` and `plan_pass` | ledger rows / **must fail**: a window with one R removed; a total of 143,157 |
| W3 | The ledger's recorded compacted-input digests equal this cache's compaction, and every last-slot (o = 31) in-place input equals its compaction byte for byte [C12] | `plan_pass` | ledger records / one changed input digest fails |
| W4 | Every in-place input is forwarded once, per window in ledger action order at fixed offsets of 128, with the seed-07 model whose identity equals the ledger header and the model check [C12] | run mode; LOADED record | exact identity / one identity field differing refuses before forwards |
| W5 | Tolerance ≤ 1e-3 m (Euclidean, first 30 frames, all six modes) and Top-1 the same [C19]; recorded whatever it is [C17] | receipt plus independent recomputation from `ACTIONS.jsonl`; report by slot | an order-invariant stand-in is within tolerance / a slot-position stand-in is recorded outside tolerance, not raised |

The CPU fixtures use fake adapters and no server or checkpoint. They do not substitute for real model results.

## 3 Roots, budgets, limits

- 142 writes go only to `/tmp3/thsxw_wf/cl788/controls_s07_20261207_01`, `controls_s08_20261207_01`, `cl137wf_s07_20261207_01` and bash's here-document file in `/tmp`. PC writes go only under `s07_s08_controls_20261207\`, plus the ssh log. Seed 06's control root, `full02_20261130_r6` and `/tmp3/thsxw_wf/cl807` are not written [C01].
- Not derived: `preflight_142.sh` and `resource_snapshot_142.sh` (manifest `not_derived` [C08]). They read outside the supplement's READ block, and their peer-progress content belonged to 12-05. Step 1 and A1 take their place.
- Timeouts:
  - each control parent 900 s (basis: seed 06's parent took 3 min 40 s, 20:50:08–20:53:48 [C20]);
  - the port run 3,600 s (basis: seed 06's T3 child forwarded 20,295 inputs in 2 min 41 s [C21], and the port forwards 143,158 in batches of up to 128);
  - CPU prepare 900 s; the port's CPU plan 900 s.
  If a call times out, the remote process is not signalled; I report and read its status.
- The four run-bound pins are filled by `fill_pins.py` from the digests of the named files. No digest is typed.

```claims
C01 | sha | cl807_wayformer_noise_production/SUPPLEMENT_01_CL807_S07_S08_GATES_LABEL_FREE_CONTROLS.md | 8908f3d6d5f513e3b842aaf2301691359252c1cdb63ef35429f63be809e3ebe7
C02 | sha | cl807_wayformer_noise_production/records/OWNER_RULINGS_S07_S08_SUPP01_20261207_1103.txt | ce5e5bf925ec6abf4c4cc26290d87e912983b30f61700cbb441184b8bb607fe8
C03 | sha | cl807_wayformer_noise_production/records/STEP0_SUPPLEMENTS_01_02_CL807_S07_S08_20261207.md | 160e45e3fed61ed264d8013189ffe71888cefad0ceec5a12f4b4dda3542bd2ac
C04 | sha | cl788_wayformer_ledger_stage_b/s07_s08_controls_20261207/records/STEP1_READ_142_RAW.txt | 9b7111ae7de24d3c151594615f28115b4aa5b0f128a9b8972af552141dfebebf
C05 | sha | cl788_wayformer_ledger_stage_b/s07_s08_controls_20261207/tools/summarize_step1.py | fef6c033d4dd4354c45fa2ece4f44305fb9db4d5c0ebb4be4df013cb824adff1
C06 | sha | cl788_wayformer_ledger_stage_b/s07_s08_controls_20261207/records/STEP1_SUMMARY.json | 5965fb33b27b949ff6cce0add02f9f613b1449ecc530a95cad3885b7a291a534
C07 | sha | cl788_wayformer_ledger_stage_b/s07_s08_controls_20261207/tools/derive_seed_controls.py | 84c61ee64869ac714525441c7eee5c8b06520ef068dfc263ddd88289b1a26220
C08 | sha | cl788_wayformer_ledger_stage_b/s07_s08_controls_20261207/s07/DERIVE_MANIFEST.json | 2826f96cdfa3905655518181442a4ca3f1f9d370f05857d5375d58a50c6c1241
C09 | sha | cl788_wayformer_ledger_stage_b/s07_s08_controls_20261207/s08/DERIVE_MANIFEST.json | b98bd4e4dc62e58f2ac1c92eb4a99800014de704a53e0ad259e09e0ee0b4c37d
C10 | sha | cl788_wayformer_ledger_stage_b/s07_s08_controls_20261207/records/DERIVE_S07_OUTPUT.txt | 8848316b659c26bdfcd6e8bde11197cfb154ad660d061d9b6dc0cbef485edabf
C11 | sha | cl788_wayformer_ledger_stage_b/s07_s08_controls_20261207/records/DERIVE_S08_OUTPUT.txt | 351f494fd8904d544d2429534023bd0272024512be93f10e6fb7082a8c7bc675
C12 | sha | cl788_wayformer_ledger_stage_b/s07_s08_controls_20261207/cl137wf/cl137wf_s07.py | 06fc7a119ccee76d580430b5cf50245ebb719911b0efefbe08c6962ba6c29e46
C13 | sha | cl788_wayformer_ledger_stage_b/s07_s08_controls_20261207/cl137wf/test_cl137wf_s07.py | b75f3e6856258c01c1d0eda435ada1502b560f28f2795d243388c1b7433231c5
C14 | sha | cl788_wayformer_ledger_stage_b/s06_controls_20261205/EXECUTION_REQUEST.json | 30ba2a71dfa001126ee32eb69c0dfe358d039d6ea30e1e89d5dab2f65adf2747
C15 | sha | cl788_wayformer_ledger_stage_b/s06_controls_20261205/ACCEPTANCE_AND_EXECUTION_PLAN_r4.md | 2cb515e3cd7e0a3a48f00bbd0ecfb17d83c993735bd8fd0cc00476d3e23b107e
C16 | sha | cl788_wayformer_ledger_stage_b/s06_controls_20261205/controls_s06.py | 025d306ee671a2381b6ddb9dda11aabad1ab0629d82ccf7cc63896dd23fe73dd
C17 | sha | cl137_inplace_equivalence/cl137_inplace.py | 9ceabbd741ff71b4543f7b7c218c25ca043391206fb1a5d67173880a0027e669
C18 | sha | cl137_inplace_equivalence/REPORT_CL137.md | 322025ec5684451214b784645d9fdeb9139849f0d0ab784df55921507bd1e5d7
C19 | sha | cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C20 | sha | cl788_wayformer_ledger_stage_b/s06_controls_20261205/records/final_01/execution/TERMINAL.json | 3415144ae2a7f3634e1da4cad66a306248d50e7196de2e45b6660aa7380313e9
C21 | sha | cl788_wayformer_ledger_stage_b/s06_controls_20261205/records/final_01/execution/t3_EXIT.json | c54f37d51b52822184366ec13c4e3a383ed5b7541b9c0c79e30c9fe1885b7532
```
