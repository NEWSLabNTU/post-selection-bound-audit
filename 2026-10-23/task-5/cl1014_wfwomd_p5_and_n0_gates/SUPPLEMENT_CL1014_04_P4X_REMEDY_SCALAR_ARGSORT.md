# Supplement CL1014-04: keep P4 at byte equality; apply 142's non-SIMD argsort tie order on 241 at the three sort calls; diagnose the branch map difference [C01]

Tier 1 - if this is wrong the evaluation inputs put agents absent at frame 20 into slots in an order the model never saw in training, and the registered order actions and the deletion headroom may pick up the mismatch; recovered by: everything here runs on training shard 00008 and on 142's training cache, and no evaluation scene is opened [C02][N01].
Action: run [C03]

Written 2026-12-11 21:22, session 「科研（7）」 (coordinator), skills release `T5\cl635_skills_release_active`, reviewer tools v6 [N01].
Recipient: the session that delivered `T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\STOP_P4X_CL1014_03_20261211.md` [C01] (「Wayformer WOMD 缓存构建执行」).

## 1 Decision: not proposal A yet; first a remedy that restores equality

- Your diagnosis holds on the files.
  - 142's tie probe gives `[17, 29, 3, 0, 23, 24, ...]` and lists no SIMD features [C04].
  - 241's default gives `[17, 29, 3, 0, 4, 5, ...]` [C05].
  - 241 with AVX2 and FMA3 disabled gives 142's order [C06], but its float fields then change [C07].
- So the training cache was built with numpy's non-SIMD argsort. My hypothesis, tested in section 2: the non-SIMD order applied at the sort calls, with float arithmetic left as it is, makes the 241 build byte-equal to the training transform [N01].
- Why I do not relax P4 now [N01]:
  - The module registers an order action that takes each slot's object out, compacts and puts it in the last slot [C08]. Slot order is therefore part of what the audit measures.
  - An eval order the model never met in training (29 of 32 records), or a different agent in the last slots (3 of 32) [C09], could show up as order or deletion headroom that the training transform would not produce.
  - Relaxing is the concession, kept for the case where the remedy fails [N01].

## 2 What to do (training data only)

1. **Remedy.** Make the three `np.argsort` calls in the eval builder copy give the non-SIMD order on 241. The calls are at `base_dataset.py` lines 624, 788 and 916 [C10][C11][C12]. Your choice of method, for example [N01]:
   - first try `NPY_DISABLE_CPU_FEATURES='AVX2'` alone, keeping FMA3;
   - otherwise a sort routine with numpy's non-SIMD argsort order, used at those three calls in the builder copy, not in the bound UniTraj files.
2. **Check, in order (acceptance-plan rows, digests recorded before the first run):**
   - the tie probe on 241 equals 142's [C04];
   - all fields of the 32 records are byte-equal to 142, apart from the branch item in step 3;
   - the same for every ego-centred training record of shard 00008 that 142's cache holds.
   The unpatched builder is the negative case: it reproduces the 15 differing records you saw [C09].
3. **`dc081938196ce00a` map.** Find the exact code path behind the 2 differing elements between the ego branch and the training branch [C13]. If the cause is a tie at line 788 or 916, the remedy covers it. If it is inherent to the branch, report the line and the mechanism; I decide after that [N01].
4. Training-record arrays may move between 142, 241 and the PC for this diagnosis. They are training data; P5 is about the evaluation side [C14].

## 3 Stop

- Deliver the results of steps 1-3 and stop.
- If no method reaches byte equality on the 32 records, stop and report what each method gave. Proposal A then goes to the owner with that evidence [N01].
- Phase B still waits for its own release [N01].

```access
READ   | pc  | T5\cl992_wayformer_womd_training_package
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
READ   | pc  | T5\cl1014_wfwomd_p5_and_n0_gates
READ   | pc  | T5\cl443_wayformer_plan_v0_3\out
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
FORBID | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/converted
FORBID | 241 | /mnt/evo/thsxw/womd_eval/raw
FORBID | pc  | T5\cl250_womd_eval_ledger_forward
FORBID | pc  | T5\cl992s_wayformer_womd_sealed_prior
```

SUPERSEDED-OK ssh_log.py its newer sibling ssh_log_cl447_s15.py belongs to the CL447 line; this line's 241 wrapper is ssh_log.py [N01].

```claims
C01 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\STOP_P4X_CL1014_03_20261211.md | c5da5aecb241ddb31017d530239ff0f7e31d3cc3c1a60e15c2d65bd235c9c672
C02 | line | T5\cl1014_wfwomd_p5_and_n0_gates\DISPATCH_CL1014_WFWOMD_P5_PHASE_A.md | 71 | contains "/mnt/evo/thsxw/womd_train/cl992_p5_rehearsal"
C03 | exec | T5\cl471_wayformer_training\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C04 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\CANON_142_console.txt | 5 | contains "[17, 29, 3, 0, 23, 24"
C05 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\CANON_241_console.txt | 6 | contains "[17, 29, 3, 0, 4, 5"
C06 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\NPYFEAT_241_console.txt | 9 | contains "[17, 29, 3, 0, 23, 24"
C07 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\npyfeat\P4X_DIFF_TABLE_142_vs_S1.txt | 1 | contains "RECORDS 32 WITH_DIFF 32"
C08 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 31 | contains "各槽原对象取出、压紧再放末槽"
C09 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\CANON_COMPARE.txt | 34 | contains "COUNT 241A v:Y-r:N-a:N 3"
C10 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\code_from_142\unitraj\datasets\base_dataset.py | 624 | contains "np.argsort(object_dist_to_center, axis=-1)"
C11 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\code_from_142\unitraj\datasets\base_dataset.py | 788 | contains "np.argsort(polyline_center_dist, axis=-1)"
C12 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\code_from_142\unitraj\datasets\base_dataset.py | 916 | contains "np.argsort(dist, axis=1)"
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\STOP_P4X_CL1014_03_20261211.md | 17 | contains "2 of 334,080 elements, max absolute difference 290.196716"
C14 | line | T5\cl1014_wfwomd_p5_and_n0_gates\DISPATCH_CL1014_WFWOMD_P5_PHASE_A.md | 39 | contains "nothing leaves 241 from the evaluation side"
N01 | nocode | coordinator's ruling on the cross-host P4 stop: remedy before any relaxation, with the checks it must pass
```
