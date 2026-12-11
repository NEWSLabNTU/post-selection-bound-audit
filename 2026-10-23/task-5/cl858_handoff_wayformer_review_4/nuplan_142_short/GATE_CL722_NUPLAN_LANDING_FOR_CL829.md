# Acceptance of the CL722 nuPlan landing for CL829
Tier 1 - An incorrect path binding would select the wrong training artifact. Recover by reconciling the saved source and destination receipts.
Action: none

Under CL635 research-core, accept the CL722 landing of all 20 nuPlan training batches on 142. The accepted input to materialize_landing.py is nuplan_final_142_paths.tsv at the C02 digest. This satisfies the landing condition of the existing attended A100 short-run dispatch. CL829 may proceed with target assembly and its existing GPU 1 admission. The executor records actual short-run outcomes and returns the target-bound configs for formal review. [C01][C02][C03][N01]

I joined the 243 source manifest and the final 142 readback to the delivered TSV on batch and logical filename. All 60 physical paths are distinct. Every row agrees on byte count and file digest, and the table matches the destination path and completion receipt digest. Total size is 306985329597 bytes. For each of the three prepared CL829 configurations, the twenty H5 identities and populations agree with the source rows, totaling 705832 training records per seed. [C02][C03][C04][C05][N01]

The final resumed transfer recorded zero transport retries. For the final batch the accepted range bytes divided by their recorded transfer seconds give 4.0154 MiB/s. Earlier retries remain in the delivery history. Evidence reviewed here comprises the delivered artifact digests, source and destination receipts, path table, final transfer ledger and three prepared configurations. The payload bytes were hashed during transfer and assembly. This review used the retained evidence locally. Live GPU occupancy and training runtime remain executor observations at admission. [C01][C02][C06][N01]

```claims
C01 | sha | cl722_mtr_trial_dispatch/records/supp12_spooled_r5_resume_20261202/DELIVERY_CL722_NUPLAN_142_COMPLETE_20261202.md | a6a6d7aad3529acabe12529f5fed6823f734385f4611c3c25de42916ff5a7830
C02 | sha | cl722_mtr_trial_dispatch/records/supp12_spooled_r5_resume_20261202/nuplan_final_142_paths.tsv | 620791695c5cd70b2564fbc6bc7d91cf61fdd1bf2168cab0a0ff76caf6e17948
C03 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/DISPATCH_CL829_NUPLAN_142_SHORT.md | 77f403993f6485515f1bf281737ebce38ed30f6ee428ca6bdcf9917234a1b163
C04 | sha | cl722_mtr_trial_dispatch/records/supp07_20261201/243_r2_stdout.txt | a161fca59da8fed9c842325a7c41ed65a7a67ec5b05554549fcc650c5f17f42f
C05 | sha | cl722_mtr_trial_dispatch/records/supp12_spooled_r5_resume_20261202/142_final_r4_stdout.txt | a2eb6b8e757a30d679396b6e3bb5487aeb4f4f61e6a5643ca4a9bd47735a5440
C06 | sha | cl722_mtr_trial_dispatch/records/supp12_spooled_r5_resume_20261202/relay_resume_r5_events.jsonl | 8aabfe828fae7a632e5280bf3df43d3ae30668f6c2e53a68bd5c11e0e2af56fa
N01 | nocode | Acceptance decision, local review method and scope.
```
