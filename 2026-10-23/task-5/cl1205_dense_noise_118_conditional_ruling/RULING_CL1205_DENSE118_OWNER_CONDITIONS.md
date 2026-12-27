# CL1205 | DenseTNT WOMD noise baseline, conditional owner ruling [C01]
Tier 1 - An early choice could start production against a disallowed reference. Keep the existing wait and withhold the write until both receipts pass.
Action: read-only

科研（9） · 2026-12-14 20:40 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]
To NDPNet 和 DenseTNT 训练准备（2） and the WOMD reader. Applies to the 0.1 m reading subset. This records the owner's conditional decision. No change to the frozen contract or truth permission [C01][C02][C10].

## Decision and current state

The owner wrote “同意用 118，并授权写 BASELINE，但有两个条件” and “正式补充文本和真值读取另签。” The complete reply, including both conditions, is attached [C01]. CL1202 section 3 now has conditional agreement. Its comparison, storage and escalation instructions stand [C02][N01].

- Verified for 06. Across all 3,299,254 rows the chosen mode index changed on zero rows. There are 5,071 tolerance exceedances in 1,147 windows. These are different questions. The chosen coordinates can move without the index changing. The unscored bound on the mean gain difference is 0.011258 m, not a measured effect [C03][C04][C05][C14][C15].
- At 20:37 Taipei the 118 main run had 18 shards complete. Both standby jobs were live and BASELINE was absent [C11][C16]. At review I found no delivered 07 or 08 table in the line directory. **Hold the write** [C01][N01].
- The coordinator has already armed the CL1195 and CL1199 waits. Do not duplicate them or place a baseline file independently. Keep the existing NDPNet fallback if the gate remains closed [C06][C07][C11][N01].

## Next handoff

Check the adjacent receipt and report conflicting evidence first. Under the existing CL1175 and CL1202 scope, finish the same full comparisons for 07 and 08 as their ledgers land. Use the same 133 reference, keys, first 30 frames, six-mode comparison and existing row/window definitions. No labels, new tests, threshold changes or rescoring [C02][C03][C13][N01].

Return each full table, its path and digest together, adjacent receipt, underlying comparison output and per-shard inventory. Preserve the 118 originals. For every seed the full-table choice count must be zero. Missing evidence, any changed choice or disagreement blocks the write. Investigate using permitted inputs and report to the owner before continuing. Keep the CL1202 escalation for unexpectedly high exceedance shares [C01][C02][C14][N01].

After both deliveries and verification against those conditions, the coordinator owns the single write via the CL1195 main118 script [C06][C08][N01]. No alternate baseline. Check absence immediately beforehand and read back the value and job conditions afterward. If a value exists or a response is uncertain, inspect first and never overwrite. The N2 completion and V checks still apply [C06][C08][C09][N01]. Ordinary repairs within existing authority may proceed with a change log. No deletion or alteration of the approved bytes [C13][N01].

## Interpretation

Use 118 throughout the noise checks, numerator and denominator. Preserve the official 133 main result. Report the paired values and the no-noise cross-host reference for each seed. No input sensitivity inference when the 0.1 m effect is no larger than the matching cross-host change. Formal wording and truth access require separate signatures [C01][C02][C10].

```access
READ | pc | T5\cl1205_dense_noise_118_conditional_ruling
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\*
READ | 118 | /home/thsxw/dense_main118_20261214
READ | 118 | /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1156_recv_relay
```

```claims
C01 | sha | T5\cl1205_dense_noise_118_conditional_ruling\OWNER_CONDITIONS_20261214.txt | 002e92831efc2b21b515812c69899558c899d5d04cb215b63baac0e8d8fec173
C02 | sha | T5\cl1202_proposal_dense_noise_baseline_118\GATE_CL1202_DENSE06_118_VS_133_AND_NOISE_BASELINE.md | b8a264ec63f331eb5fd539caecc6f646fd3e81df6f0d7aec8882fff19dd05788
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\REPORT_CL1175_DENSE06_118_VS_133_20261214.md | ca7edaa6b9f5a225222e9e980ab7ce4bdc14eccf45200ce115bb353492223af5
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\TABLES_06.txt | 659983f6f193d0ee16ad0c84fc944753670ae2960d53ef280a6ed439bb1dc0e1
C05 | sha | T5\cl1202_proposal_dense_noise_baseline_118\RECOUNT_06_01.txt | 06e456bfc68de4e8059e72e66cb2a9edb51fef9b12f075ce91f31b77dcd5afd6
C06 | sha | T5\cl1195_approval_118_dense_subset_01m_by_sha\APPROVAL_CL1195_118_DENSE_SUBSET_01M_BY_SHA.md | 5524d2a1b3c0e1e9d2f22e125576059f476717dc18c7c6e251b175bdad31db22
C07 | sha | T5\cl1199_approval_ndpnet_07_n1_118_and_06_n2_243_by_sha\APPROVAL_CL1199_NDPNET_07_N1_118_AND_06_N2_243_BY_SHA.md | 76376b921e11dd163f0321f88a66b793a8fbac9c0c29cc2c14aba7fc0dba5a2c
C08 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\scripts\baseline_main118_118_subset_02.sh | 0b1a662d0ffa7050d878b974d58b8bebbb22ff5461a4c872f01f5654d0a520bf
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\subset_job.sh | 73736ba86c7a82c43581a0dbf1995add45b0ee1b88161884cfcc0a5ba2443c9a
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\CL1203_round118_02.txt | cd86f46bf3100d414944b59a63e51891cd7b80c599ad5ff89f284c961e98830a
C12 | sha | T5\cl1197_proposal_ndpnet_zero_arm_criterion\PROPOSAL_CL1197_NDPNET_ZERO_ARM_CRITERION_v0_1.md | 260af089792d12328a1ada0a4a0e89034393e60ca7444b592054fd3099b20bab
C13 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C14 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\TABLES_06.txt | regex ^TYPE all rows 3299254 windows 5858 bitwise 0 over3_rows 5071 over3_windows 1147 choice 0  | exactly 1
C15 | output | T5\cl1202_proposal_dense_noise_baseline_118\RECOUNT_06_01.txt | regex mean bound of H, m: observed 0\.011258 | exactly 1
C16 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\CL1203_round118_02.txt | regex ^BASELINE_ABSENT | exactly 1
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordinator instructions, limits of search and proposed wording pending review
```
