# Acceptance plan, CL1014 phase A (Wayformer WOMD P5 builder), with supplements 01 and 02

Digest recorded in `records/PLAN_DIGEST_RECORD_P5A.txt` before the first run of any check below. Scripts are in
`scripts/` and `scripts/p5code/` (deployed to 241 as `code_r1`, checked there against `MANIFEST.sha256`).
Rehearsal population: all 472 scenes of training shard 00008 (241 `converted_v2/00008`), each with the ego as centre;
the 3-scene subset is the first three rows of that list.

| Row | Property (dispatch) | Check script | Expected value and its origin | Must pass | Single-field violation, must fail |
|---|---|---|---|---|---|
| P1 | Window set = keys of the cde6c99c list, by digest and count, before any scene is opened | `p5code/build_eval_wf.py` `window_keys` (runs before `sources_for`) | digest cde6c99c..., 5,858 keys (CL1014 C03/C04); rehearsal list: its own digest, 472 | R0 (registered list, list only, no scene opened); R1 | V1A: one key removed from a copy, digest of the copy given, count 472: refused on count. V1B: one key added, original digest given: refused on digest |
| P2 | Frames from 21 on cleared right after deserialization and before preprocessing; ego must remain the one centre or the build refuses | `build_eval_wf.py` `clear_future` + `assert_cleared` (P2 check) and the one-centre refusal | no value from frame 21 on survives; one output whose centre is the scene's sdc_id (CL1014 C14, MTR C11 line 48) | R1: 472 scenes cleared and built | V2: copy of the builder with the clearing call removed: refused by `assert_cleared` |
| P3 | Stored fields are the 14-field allow-list; readback refuses any other field; future fields stored 0 | `p5code/readback_check.py` | fields = MTR evaluation allow-list (C11 line 37-39); outside 0; digests equal the catalog | P3_R1, P3_R1s | V3: `center_gt_trajs` injected into one record of a copy: refused |
| P4a | Builder config equals the training writer's on the writer-path keys, apart from the evaluation branch | `scripts/config_check.py` (PC) | against CL211 48e87fe5: differing = the four Wayformer fields + only_train_on_ego (S3 step-4/5 receipt C84/C86); against the Wayformer resolved config 788528b2: cache_path, train_data_path, only_train_on_ego | builder_config.json | V7: copy of the builder config with map_range 99: refused |
| P4b | Same transformation as the training writer, across hosts (CL1014-01 item 2) | `p5code/fingerprint.py` on both hosts, `p5code/compare_digests.py` on the PC | every field digest equal for the 32 records of `RULE_P4_32_RECORDS.md` | real comparison 142 vs R1 (pending: see delivery); same-host controls P4_same (R1s vs R1, determinism) and P4_dump_same | V4: copy of the builder with one constant changed (map_range 99): its 3 records differ from R1s. V5: one field of one record altered in a copy: differs |
| P5 | Builder writes only in its own new folder; nothing of the evaluation side leaves 241 | `build_eval_wf.py` target check (before mkdir) | target under `/mnt/evo/thsxw/womd_train/cl992_p5_rehearsal` and new | R1 | V6: target `/mnt/evo/thsxw/womd_train/cl992_p5_outside/V6`: refused, and that folder does not exist afterwards |

Properties not listed (extra rows):
- X1 Determinism: R1s and R1 build the same three scenes separately; the digests must be equal (P4_same). Prevents a nondeterministic builder from passing P4 on one run and failing on another.
- X2 Imported sources recorded: `build_receipt.json` lists the path and SHA-256 of every module imported from the UniTraj copy, the MetaDrive and ScenarioNet repositories and the rest of the `/mnt/evo/thsxw/unitraj_av2_v1` tree (CL1014-02 item 1). Prevents an unrecorded import source.

Expected exit codes: must-pass cases 0; refusals 3 (the builder's `refuse`, the checks' `REFUSED`).
