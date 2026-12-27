# CL1014-03: cross-host P4 stopped - 15 of 32 records differ, from numpy's argsort tie order on aarch64 (142) vs x86 (241), plus one map difference from the branch; the Q2 scan row passes [C01][C02][C03][C04]

Tier 1 - if this is wrong phase B either starts from inputs whose agent order differs from training without a ruling, or waits on a difference that has no effect; recovered by: nothing on 142 was written, no evaluation scene was opened, the 241 work is on training shard 00008 [C05][C06].
Action: run [C07][C08][C09]

Written 2026-12-11 21:16, session 「Wayformer WOMD 缓存构建执行」 (side B executor), for 科研（7）, skills release `T5\cl635_skills_release_active`, reviewer tools v6 [C10].
Received: supplement CL1014-03 aef3168e..., receipt `_2` ending `RESULT: PASS` on those bytes [C11].

## 1 Cross-host P4 (supplement 03 Q1)

- `select32_142.sh` ran unchanged apart from its interpreter (venv310: Python 3.10.12, numpy 2.2.6, h5py 3.16.0) [C12][C13]. The rule gave 32 records; 350 of 472 scenes have an ego-centred training record, and the rule's step 3 skips the others [C14][C15].
- Against R1x: 448 field digests compared, 386 equal, **62 differ** [C02]. 15 records differ in the four agent fields `obj_trajs`, `obj_trajs_mask`, `obj_trajs_pos` and `obj_trajs_last_pos`. One of them, `dc081938196ce00a`, also differs in `map_polylines` and `map_polylines_center` (records/P4X_DIFF_TABLE.txt) [C16][C17].
- Supplement 01 asks for the maximum absolute difference. Arrays do not cross hosts, so it was not computed between 142 and 241. Section 2 replaces it with order-insensitive digests and a 241-only value.

## 2 Diagnosis (read-only; 241 on training shard 00008)

1. **Clearing and the branch do not explain the agent fields.** On 241 the 32 scenes were built cleared in the ego branch (A), uncleared in the ego branch (B) and uncleared in the training branch (C). A equals B in every field: their digest files are identical [C18][C40]. Against 142, C still differs in the same 15 records × 4 agent fields (60) [C19]. The map difference of `dc081938196ce00a` does come from the branch: A vs C on 241, 2 of 334,080 elements, max absolute difference 290.196716, while 142 and C agree on that map [C20][C21].
2. **The agents valid at frame 20 are identical.** Per record, each host digested the agents with `obj_trajs_mask[:, 20] == 1` in stored order, and the other agent rows as a sorted set. All 32 records agree in the first. 29 of 32 also agree on the full row set: their difference is order alone [C22]. In 3 records (`10e424d5522ff037`, `537f3d08ffc05e1e`, `bb0f06a6c3e1633`; 30-31 agents valid at frame 20) a different agent fills the last slots [C22][C23].
3. **Cause: the tie order of `np.argsort`.** `get_agent_data` sets the distance of agents invalid at frame 20 to 1e10 and takes the top 32 with the default argsort [C24]. 142 is aarch64 Neoverse-N1 and 241 is x86-64; both run numpy 2.2.6 [C25][C26]. On the same input with ties, the default argsort orders the ties differently on the two hosts; the stable sort agrees [C27][C28].
4. **241 cannot reproduce 142 by switching numpy features off.** With `NPY_DISABLE_CPU_FEATURES="AVX2 FMA3"` the tie probe on 241 matches 142 [C29]. But then all 32 records differ from 142 in `obj_trajs`, and 6 in map fields: floating-point results change [C30].

## 3 Q2: scan builder r3 (PLAN_AMENDMENT_03, 241 #6849, 21:11:53-21:14:17)

| Case | Observed |
|---|---|
| S1 r3 on the 472-row list (plan row Q2, must pass) | scanned 472, listed `d4bb633f88acba2e` (IndexError, `common_utils.py:197`), `STOPPED`, exit 4, target folder absent [C31][C32][C33][C41]. `scan_check` PASS [C04] |
| S2 r3 on the 471-row list (plan row Q2, must pass) | clean scan, built 471; P3 readback passes; 6,594 of 6,594 field digests equal R1x [C34][C35] |
| V8 copy without the stop (single-field violation of PLAN_AMENDMENT_03, refused in the output) | built past the listing and wrote a partial cache [C36]. `scan_check` refuses: no STOPPED line, target exists [C36][C37] |

Scan time: 39.5 s for 472 scenes [C31].

## 4 Decision needed (my proposal; I do not choose)

The training cache itself carries an order among tied agents that depends on the CPU (142 aarch64). The evaluation inputs built on 241 cannot carry the same order. Any order 241 produces differs in 15 of 32 sampled records.

- **A (my proposal):** keep the default build on 241 and replace P4's equality for agent fields by two checks that both pass on these 32 records:
  - the agents valid at frame 20 are equal in order on both hosts (32 of 32);
  - the remaining agent rows are equal as a set (29 of 32).
  Disclose the 3 of 32 records in which a different absent-at-frame-20 agent fills the last slots [C22]. Maps and the 10 other fields stay under byte equality, with the training-vs-evaluation branch difference of the map named.
- **B:** build phase B on an aarch64 host with the training interpreter. This moves evaluation scenes off 241, against P5 as written [N01].

What would change my mind: evidence that the model is sensitive to the order or choice of agents absent at frame 20. I have not measured this.

## 5 Files

- New scripts: `scripts/p5code_r3/` (builder r3 5fc32e81..., `scan_check.py` 4426a7e8...). Diagnostics: `diag_p4x_241_r2.sh`, `canon.py`, `canon_142.sh`, `canon_241.sh`, `npyfeat_241.sh`, `compare_canon.py`, `diff_table.py`, `split_variants.py`. Digests are in `records/PRE_RUN_SHA_*.txt`, each written before its run [C38].
- `diag_p4x_241.sh` (#6845) stopped on its own variant D: the training branch reads `object_summary`, which clearing removes. It was rerun as r2 without D, and both versions are kept [C39].
- Nothing deleted.

SUPERSEDED-OK ssh_log.py this line's 241 wrapper; ssh_log_cl447_s15.py is a CL447-specific variant, not its replacement
SUPERSEDED-OK diag_p4x_241.sh cited for its own failed run #6845; diag_p4x_241_r2.sh is the rerun without variant D
SUPERSEDED-OK select32_142.sh cited as the approved script whose interpreter alone was replaced; select32_142_venv310.sh is that copy

```access
READ   | pc  | T5\cl992_wayformer_womd_training_package
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
READ   | pc  | T5\cl1014_wfwomd_p5_and_n0_gates
READ   | pc  | T5\cl635_skills_release_active
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | pc  | T5\cl471_wayformer_training\remote\ssh142.py
WRITE  | pc  | T5\cl471_wayformer_training\remote\ssh142_log\*
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1
READ   | 241 | /mnt/evo/thsxw/womd_train/converted_v2
WRITE  | 241 | /mnt/evo/thsxw/womd_train/cl992_p5_rehearsal
READ   | 142 | /tmp3/thsxw_wf/womd_v1
READ   | 142 | /home/thsxw/cl464/venv310
```

```claims
N01 | nocode | option B is stated for the coordinator to weigh; nothing of it is built or run
C01 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\P4X_DIFF_TABLE.txt | 1 | contains "RECORDS 32 WITH_DIFF 15 FIELDS_DIFF 62"
C02 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\P4X_COMPARE_142_vs_R1x.txt | 1 | contains "fields_compared=448 equal=386 differing=62"
C03 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\ARCH_142_console.txt | 4 | contains "aarch64"
C04 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\REHEARSAL_241_r3_console.txt | 24 | contains "SCAN_PASS"
C05 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\scripts\select32_142_venv310.sh | 2 | contains "Writes nothing."
C06 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\scripts\canon_241.template.sh | 33 | contains "/mnt/evo/thsxw/womd_train/converted_v2/00008/"
C07 | exec | T5\cl471_wayformer_training\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C08 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C09 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\scripts\rehearsal_241_r3.sh | 6793d9cefe06ba1f385b87f2148f063d5cd7d434f4e3a69ed1f6e503a74c2b63
C10 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 25 | contains "Reviewer tools v6"
C11 | line | T5\cl1014_wfwomd_p5_and_n0_gates\CLAIMS_SUPPLEMENT_CL1014_03_P5A_GATE_P4X_AND_RAISE_RULE_2.txt | 2 | contains "aef3168e409d0ce785c155f2b83be08f911904a34bcc226c33c586d460304735"
C12 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\scripts\select32_142_venv310.sh | 10 | contains "/home/thsxw/cl464/venv310/bin/python -I -B -"
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\SELECT32_142_venv310_console.txt | 1270 | contains "PY 3.10.12 numpy 2.2.6 h5py 3.16.0"
C14 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\SELECT32_142_venv310_console.txt | 1272 | contains "EGO_CENTRE_SCENES 350"
C15 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\RULE_P4_32_RECORDS.md | 10 | contains "A scene with no such"
C16 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\P4X_DIFF_TABLE.txt | 2 | contains "obj_trajs,obj_trajs_last_pos,obj_trajs_mask,obj_trajs_pos"
C17 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\P4X_DIFF_TABLE.txt | 30 | contains "dc081938196ce00a differing=6 map_polylines,map_polylines_center"
C18 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\P4X_DIAG_SHA.txt | 3 | contains "4f4d278e8ff7a007f06258e7ba780c745180b816a2ef9c5a2e4be83b2359687e *records/P4X_DIAG_B.jsonl"
C19 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\P4X_DIFF_TABLE_142_vs_C.txt | 1 | contains "RECORDS 32 WITH_DIFF 15 FIELDS_DIFF 60"
C20 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\DIAG_P4X_r2_console.txt | 33 | contains "MAXABS C dc081938196ce00a map_polylines max_abs_diff 290.196716 n_diff_elements 2 of 334080"
C21 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\P4X_DIFF_TABLE_142_vs_C.txt | 30 | contains "dc081938196ce00a differing=4 obj_trajs,obj_trajs_last_pos,obj_trajs_mask,obj_trajs_pos"
C22 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\CANON_COMPARE.txt | 34 | contains "COUNT 241A v:Y-r:N-a:N 3"
C23 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\CANON_COMPARE.txt | 1 | contains "REC 10e424d5522ff037 n_valid_at_20=31 241A v:Y-r:N-a:N"
C24 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\code_from_142\unitraj\datasets\base_dataset.py | 624 | contains "topk_idxs = np.argsort(object_dist_to_center, axis=-1)[:, :max_num_agents]"
C25 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\ARCH_142_console.txt | 11 | contains "Neoverse-N1"
C26 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\CANON_241_console.txt | 5 | contains "Intel(R) Core(TM) Ultra 7 270K Plus"
C27 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\CANON_142_console.txt | 5 | contains "[17, 29, 3, 0, 23, 24"
C28 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\CANON_241_console.txt | 6 | contains "[17, 29, 3, 0, 4, 5"
C29 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\NPYFEAT_241_console.txt | 9 | contains "[17, 29, 3, 0, 23, 24"
C30 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\npyfeat\P4X_DIFF_TABLE_142_vs_S1.txt | 1 | contains "RECORDS 32 WITH_DIFF 32 FIELDS_DIFF 56"
C31 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\REHEARSAL_241_r3_console.txt | 18 | contains "SCAN scenes=472 listed=1 seconds=39.5"
C32 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\REHEARSAL_241_r3_console.txt | 20 | contains "STOPPED 1 listed windows; no cache written"
C33 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\REHEARSAL_241_r3_console.txt | 22 | contains "listed=['d4bb633f88acba2e'] expected=['d4bb633f88acba2e'] stopped_line=True target_exists=False"
C34 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\REHEARSAL_241_r3_console.txt | 27 | contains "SCAN scenes=471 listed=0"
C35 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\REHEARSAL_241_r3_console.txt | 33 | contains "fields_compared=6594 equal=6594 differing=0"
C36 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\REHEARSAL_241_r3_console.txt | 41 | contains "stopped_line=False target_exists=True"
C37 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\REHEARSAL_241_r3_console.txt | 45 | contains "REFUSED SCAN"
C38 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\PLAN_DIGEST_RECORD_P5A_r3.txt | 1 | contains "Clock read in this call: 2026-12-11 21:11:47"
C41 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\REHEARSAL_241_r3_console.txt | 19 | contains "common_utils.py:197"
C40 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\P4X_DIAG_SHA.txt | 2 | contains "4f4d278e8ff7a007f06258e7ba780c745180b816a2ef9c5a2e4be83b2359687e *records/P4X_DIAG_A.jsonl"
C39 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6845_10.4.42.241\stdout.txt | 18 | contains "KeyError: 'object_summary'"
```
