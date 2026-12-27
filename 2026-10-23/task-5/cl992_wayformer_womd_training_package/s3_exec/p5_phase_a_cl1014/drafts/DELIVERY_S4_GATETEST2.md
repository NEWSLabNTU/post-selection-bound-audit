# CL1014-04: numpy's non-SIMD argsort order at the builder's argsort calls makes 241 equal to 142 byte for byte; 32 of 32 P4 records equal, 348 of 350 ego-centred records of shard 00008 equal; the 3 remaining records are the branch item, a tie at line 788 [C01][C02][C03]

Tier 1 - if this is wrong phase B builds evaluation inputs whose agent or map order differs from training, under a check that says they agree; recovered by: nothing on 142 was written, no evaluation scene was opened, all 241 work is on training shard 00008 in the rehearsal folder [C04][C05].
Action: run [C06][C07][C08][C09]

Written 2026-12-11 21:39, session 「Wayformer WOMD 缓存构建执行」 (side B executor), for 科研（7）, skills release `T5\cl635_skills_release_active`, reviewer tools v6 [C10].
Received: supplement CL1014-04 527c89df..., receipt `_2` ending `RESULT: PASS` on those bytes [C11].
Plan rows: `PLAN_AMENDMENT_04_P5A.md` (rows T0-T3, B3), digests recorded 21:29:37 before the first run; `PLAN_AMENDMENT_04B_P5A.md` (r4b rerun), recorded 21:33:36 [C12][C13].

## 1 Remedy (supplement step 1)

1. **`NPY_DISABLE_CPU_FEATURES='AVX2'` alone, FMA3 kept** (241 #6853): the tie probe then equals 142's [C14]. But all 32 records differ from 142, 56 fields, the same failure as with AVX2 and FMA3 off: floating-point results change [C15]. Not used.
2. **Sort routine with numpy's non-SIMD order, in the builder copy.** `scalar_argsort.py` is a Python port of numpy's `aquicksort_` (median of three, insertion sort for partitions of at most 16 elements, heapsort fallback at depth 2·log2 n) [C16]. Builder r4 points the bound `base_dataset.py`'s `np` at a proxy. The proxy sends `argsort` from lines 624, 788 and 916 to the port, raises on an argsort from any other line, and passes every other name to numpy [C17][C18]. The bound UniTraj files are unchanged: the copy on 241 still has `base_dataset.py` c190bd89... [C19]. The build receipt counts the calls: line 624 942 times, line 788 942 times, line 916 never (manual split is off) [C20].
3. **First version r4 was wrong; fixed in r4b.** r4's port used 16 as the insertion-sort cutoff. Its self-test (row T0) failed on both hosts: 1,329 of 1,500 cases differed from numpy's non-SIMD argsort, although the tie probe matched [C21][C22]. With 15 alone changed (r4b), T0 passes on both hosts [C23][C24]. I take 15 to be numpy's value from that result; numpy's source was not read here. r4's build output is not used as evidence. Both versions are kept.

## 2 Checks (supplement step 2; rows of PLAN_AMENDMENT_04)

| Row | Case | Observed |
|---|---|---|
| T0 (must pass) | the port against numpy's own argsort, 1,500 fixed tie-heavy cases: 241 with AVX2 off, and 142 default | 241: 1,500 equal, 0 differing [C23]. 142: 1,500 equal, 0 differing [C24] |
| T0 (single-field violation of PLAN_AMENDMENT_04, refused in the output) | the same cases under 241's default (SIMD) | 1,497 of 1,500 differ [C25] |
| T1 (must pass) | tie probe through the port on 241 equals 142's default | `[17, 29, 3, 0, 23, 24, ...]` on both [C26][C27] |
| T1 (single-field violation of PLAN_AMENDMENT_04, refused in the output) | numpy's default probe on 241 | `[17, 29, 3, 0, 4, 5, ...]` [C28] |
| T2 (must pass) | the 32 P4 records, r4b on the 471-row list (R4b) against 142 | 448 of 448 field digests equal, P4_PASS, `dc081938196ce00a` included [C01] |
| T2 (single-field violation of PLAN_AMENDMENT_04, refused in the output) | unpatched builder (R1x) against 142 | the 15 records of the stop report differ, 62 fields [C29] |
| T3 (plan output: refused) | every ego-centred training record of shard 00008 in 142's cache (350) against R4b | 4,898 of 4,900 field digests equal; 2 records differ in `map_polylines` alone [C02][C30] |
| T3 (single-field violation of PLAN_AMENDMENT_04, refused in the output) | unpatched R1x against the same 350 | 123 records, 496 fields differ [C31] |

R4b also passed the r3 scan (471 scenes, none listed) and the P3 readback [C32][C33]. 142's list of all ego-centred records came from `select_all_142.sh`, which is `select32_142_venv310.sh` without the 32-record cut, read-only [C34][C04]. It gave 350 records [C35].

**T3 is refused under the plan's criterion. I did not change the check.** I read the two records as the branch item of step 3: on 241, the training branch with the r4b sort gives 142's digests in all 14 fields for both records, and the ego branch differs in `map_polylines` alone [C36][C37]. The mechanism is in section 3.

## 3 Map path (supplement step 3)

- **`dc081938196ce00a`: a tie at line 788, covered by the remedy [C38][C01].** Under 241's default sort, two map segments at exactly the same distance (1010.3345749110051, columns 188 and 189 in the ego build, 233 and 234 in the training build) took slots 291 and 292 in opposite order in the two branches [C38][C39][C40]. With the non-SIMD order the ego build of this record equals 142 (T2) [C01].
- **`365ffc9d326b93f3` and `99e1708f44271f93`: a tie at line 788 that the remedy does not cover; inherent to the branch.**
  - In each record, two map segments share the same mean distance. They are in slots 238 and 239 (365ffc9d) and in slots 187 and 188 (99e1708f) [C41][C42].
  - The two branches build different column layouts. Line 757 pads each polyline to its largest segment count over all centres. The training build has 12 or 3 centres; the ego build has one. So the ego build has 241 columns and the training build 302 (365ffc9d) [C43][C44][C45]. The tied segments are columns 103 and 107 in one layout and 118 and 123 in the other [C41].
  - Quicksort is not stable: the order of tied elements depends on where they sit in the array. So the same sort routine puts the two segments in opposite slots in the two branches.
  - The values in the two slots are swapped, not changed: the direction components of two segments with the same centre point [C46][C47]. The centres and masks are equal [C48].
  - With dc081938196ce00a the order happened to agree. With these two records it does not.
- No sort routine applied to the ego build alone can make these two records equal to 142. That would take the training branch's column layout, i.e. building every centre of the scene.

## 4 Decision needed (my proposal; I do not choose)

- **A (my proposal):** build phase B with r4b. Take P4 as byte equality on all fields, except `map_polylines` and `map_polylines_center` of records where line 788 has a tie inside the kept 384 [N02]. For those two fields, compare under the ego-vs-training branch exception named in supplement 04 step 2. On shard 00008 the exception is needed for 2 of 350 records, 2 of 4,900 fields [C02].
- **B:** build each evaluation scene in the training branch (every centre), then keep the ego row. The evaluation scenes were cleared of their future, and the training branch reads `object_summary`, which clearing removes [C49]. So B needs a change to the builder's clearing step. I have not built or tested it [N01].

What would change my mind: a tie at line 788 that straddles the 384 cut, so that the two branches keep different segments [N03]. In the 3 records above, both tied segments lie inside the cut [C38][C41][C42]. I have not measured how often a tie meets the cut.

## 5 Files

- `scripts/p5code_r4b/`: builder r4 (`build_eval_wf_r4.py` 550d5a6f...), `scalar_argsort.py` e434ec29..., `selftest_argsort.py`, `MANIFEST.sha256` [C50]. Generators: `make_builder_r4.py`, `make_r4b_scripts.py`. Scripts run: `s4_diag_241.sh`, `rehearsal_241_r4b.sh`, `selftest_142_r4b.sh`, `select_all_142.sh`, `s4_diag2_241.sh`, `s4_diag3_241.sh`, `compare_branch_digests.py`. Each script's digest was recorded in `records/PRE_RUN_SHA_*.txt` or `records/PLAN_DIGEST_RECORD_P5A_r4*.txt` before its run.
- r4 (`p5code_r4`, `rehearsal_241_r4.sh`, `selftest_142.sh`; 241 `code_r4`, `cases_r4`) is kept as the failed first version.
- `PLAN_DIGEST_RECORD_P5A_r4b.txt` is superseded by `_r4b_2.txt`. I had appended the r4b text to amendment 04, then restored the amendment to its recorded bytes ff499f64... and moved the text to 04B. Nothing ran in between [C13].
- 241 rehearsal folder: 405,201,405 bytes after r4b [C51]. Nothing deleted.

SUPERSEDED-OK ssh_log.py this line's 241 wrapper; ssh_log_cl447_s15.py is a CL447-specific variant, not its replacement
SUPERSEDED-OK PLAN_AMENDMENT_04_P5A.md rows T0-T3 stay in force; PLAN_AMENDMENT_04B_P5A.md is the note on the r4b rerun
SUPERSEDED-OK PLAN_DIGEST_RECORD_P5A_r4b_2.txt cited as the record in force; the _r4b.txt sibling is the superseded one
SUPERSEDED-OK s4_diag_241.sh cited for its own run #6853; s4_diag2_241.sh and s4_diag3_241.sh look at other records
SUPERSEDED-OK select32_142_venv310.sh cited as the source of select_all_142.sh, which drops the 32-record cut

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
N02 | nocode | option A is my proposal for the coordinator; no check implementing it is written or run
N03 | nocode | a condition named for the coordinator; not measured
C01 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\s4\T2_142_32_vs_R4b_compare.txt | 1 | contains "fields_compared=448 equal=448 differing=0"
C02 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\s4\T3_142_all_vs_R4b_compare.txt | 1 | contains "reference_records=350 candidate_records=471 missing_in_candidate=0 fields_compared=4900 equal=4898 differing=2"
C03 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\S4_DIAG_241_console.txt | 43 | contains "DIFF_ELEMENTS 2 [[291, 0, 8], [292, 0, 8]]"
C04 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\scripts\select_all_142.sh | 2 | contains "Writes nothing."
C05 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\scripts\rehearsal_241_r4b.template.sh | 1 | contains "training shard 00008 only"
C06 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C07 | exec | T5\cl471_wayformer_training\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C08 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\scripts\rehearsal_241_r4b.sh | e55b40c1a1db652946820f8b69616e53bf7d57526261c81687c9a49731adab0d
C09 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\scripts\select_all_142.sh | 7c6a1a35e067bbb223f1000c755daa6fc0f086015ee83b3d6da4e4d1476de78e
C10 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 25 | contains "Reviewer tools v6"
C11 | line | T5\cl1014_wfwomd_p5_and_n0_gates\CLAIMS_SUPPLEMENT_CL1014_04_P4X_REMEDY_SCALAR_ARGSORT_2.txt | 2 | contains "527c89dff11bd5f377d20dc9920967c3e11b51dc53d58a54d004aeab5a3306bb"
C12 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\PLAN_DIGEST_RECORD_P5A_r4.txt | 1 | contains "Clock read in this call: 2026-12-11 21:29:37"
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\PLAN_DIGEST_RECORD_P5A_r4b_2.txt | 1 | contains "Clock read in this call: 2026-12-11 21:33:36"
C14 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\S4_DIAG_241_console.txt | 6 | contains "[17, 29, 3, 0, 23, 24"
C15 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\s4\P4X_DIFF_TABLE_142_vs_AVX2.txt | 1 | contains "RECORDS 32 WITH_DIFF 32 FIELDS_DIFF 56"
C16 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\scripts\p5code_r4b\scalar_argsort.py | 1 | contains "aquicksort_ with aheapsort_ fallback"
C17 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\scripts\p5code_r4b\build_eval_wf_r4.py | 264 | contains "ARGSORT_LINES = (624, 788, 916)"
C18 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\scripts\p5code_r4b\build_eval_wf_r4.py | 282 | contains "not one of the three bound calls"
C19 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\REHEARSAL_241_r4b_console.txt | 8 | contains "c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3  unitraj_copy/unitraj/datasets/base_dataset.py"
C20 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\REHEARSAL_241_r4b_console.txt | 31 | contains "942"
C21 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\REHEARSAL_241_r4_console.txt | 18 | contains "cases=1500 equal=171 differing=1329"
C22 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\SELFTEST_142_console.txt | 5 | contains "cases=1500 equal=171 differing=1329"
C23 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\REHEARSAL_241_r4b_console.txt | 18 | contains "cases=1500 equal=1500 differing=0"
C24 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\SELFTEST_142_r4b_console.txt | 5 | contains "cases=1500 equal=1500 differing=0"
C25 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\REHEARSAL_241_r4b_console.txt | 14 | contains "cases=1500 equal=3 differing=1497"
C26 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\REHEARSAL_241_r4b_console.txt | 16 | contains "PROBE_SCALAR [17, 29, 3, 0, 23, 24"
C27 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\CANON_142_console.txt | 5 | contains "[17, 29, 3, 0, 23, 24"
C28 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\REHEARSAL_241_r4b_console.txt | 15 | contains "PROBE_NUMPY [17, 29, 3, 0, 4, 5"
C29 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\P4X_DIFF_TABLE.txt | 1 | contains "RECORDS 32 WITH_DIFF 15 FIELDS_DIFF 62"
C30 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\s4\T3_142_all_vs_R4b_table.txt | 1 | contains "RECORDS 350 WITH_DIFF 2 FIELDS_DIFF 2"
C31 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\s4\T3NEG_142_all_vs_R1x_table.txt | 1 | contains "RECORDS 350 WITH_DIFF 123 FIELDS_DIFF 496"
C32 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\REHEARSAL_241_r4b_console.txt | 23 | contains "SCAN scenes=471 listed=0"
C33 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\REHEARSAL_241_r4b_console.txt | 27 | contains "P3_PASS"
C34 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\scripts\make_select_all_142.py | 1 | contains "without the 32-record cut"
C35 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\SELECT_ALL_142_console.txt | 1273 | contains "ALL_EGO_RECORDS 350"
C36 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\s4\T3_BRANCH_VS_142.txt | 2 | contains "365ffc9d326b93f3 C fields 14 differing 0"
C37 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\s4\T3_BRANCH_VS_142.txt | 4 | contains "99e1708f44271f93 C fields 14 differing 0"
C38 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\S4_DIAG_241_console.txt | 44 | contains "tied_columns [188, 189]"
C39 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\S4_DIAG_241_console.txt | 45 | contains "tied_columns [233, 234]"
C40 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\scripts\s4_diag_241.sh | 61 | contains "captured.append((line, real.array(a, copy=True), out))"
C41 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\S4_DIAG2_241_console.txt | 17 | contains "SLOT 365ffc9d326b93f3 238 A column 107 dist 971.85052641685877 tied_columns [103, 107] n_columns 241"
C42 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\S4_DIAG2_241_console.txt | 31 | contains "SLOT 99e1708f44271f93 187 A column 84 dist 554.86184858070214 tied_columns [84, 87] n_columns 191"
C43 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\code_from_142\unitraj\datasets\base_dataset.py | 757 | contains "max_segments = max([len(x) for x in segment_index_list])"
C44 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\S4_DIAG2_241_console.txt | 6 | contains "BRANCH 365ffc9d326b93f3 C centres 12 ego_row 11 argsort_lines [624, 788] dist_shape [12, 302]"
C45 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\S4_DIAG2_241_console.txt | 22 | contains "BRANCH 99e1708f44271f93 C centres 3 ego_row 2"
C46 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\S4_DIAG2_241_console.txt | 11 | contains "VAL 365ffc9d326b93f3 [238, 0, 3] A -0.999133527 C -0.999209046"
C47 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\S4_DIAG2_241_console.txt | 14 | contains "VAL 365ffc9d326b93f3 [239, 0, 3] A -0.999209046 C -0.999133527"
C48 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\S4_DIAG2_241_console.txt | 9 | contains "FIELD 365ffc9d326b93f3 map_polylines_center shape [384, 3] [384, 3] equal True"
C49 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6845_10.4.42.241\stdout.txt | 18 | contains "KeyError: 'object_summary'"
C50 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\scripts\p5code_r4b\MANIFEST.sha256 | 7 | contains "e434ec2915f2ec12d50f812f340ac9e3e4bb046afe07a825ea9245571907a206  scalar_argsort.py"
C51 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\REHEARSAL_241_r4b_console.txt | 509 | contains "405201405"
```
