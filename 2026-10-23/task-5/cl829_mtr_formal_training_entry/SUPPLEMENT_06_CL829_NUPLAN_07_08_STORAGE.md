# CL829 supplement 06 | nuPlan storage for seeds 20261007 and 20261008
Tier 1 - Binding the wrong storage endpoint changes input supply or checkpoint custody. Apply this decision when preparing each formal dispatch.
Action: none

Under CL635 research-core, the owner selected local training reads on 142 and per-epoch checkpoint replication to lab drive for both subsequent nuPlan seeds. Carry the following bindings into the formal config, target parse and dispatch for each seed. [C01][C02][C03][C04][N01]

| Seed | Input roots on 142 | Mounted checkpoint archive on 142 |
|---|---|---|
| 20261007 | Twenty local roots under /tmp3/thsxw_mtr_formal/nuplan_142_inputs from the seed's LANDED config | /home/thsxw/labdrive_home/mtr_formal/nuplan/20261007 |
| 20261008 | Twenty local roots under /tmp3/thsxw_mtr_formal/nuplan_142_inputs from the seed's LANDED config | /home/thsxw/labdrive_home/mtr_formal/nuplan/20261008 |

Use the landed membership, order and anchors for the corresponding seed. The destination above supersedes the attached_pc_archive and D-drive receiver settings in both LANDED templates. Use the seed 06 mounted publication procedure: save the checkpoint original on 142, write its replica directly through the SSHFS home mount, read back and compare tensor digests, and record the receipts and completed epoch. Carry the actual first-seed lineage into each seed-specific application and launch review. This supplement records the storage decision; launch authority comes from the corresponding seed release. [C02][C03][C04][N01]

The 142 GPU 0 MIG crossover used 1024 nuPlan examples in identical order with matched starting weights. Throughput after four warm-up microbatches in samples/s was 77.22 local then 68.56 NAS, and 76.31 NAS then 76.35 local on the reverse pass. The subset could fit in cache; these numbers describe this short run. [C01]

```claims
C01 | sha | cl471_wayformer_training/remote/ssh142_log/1919_10.2.15.142/stdout.txt | 2b1295420aec944d4328ced1f2766ef82f50d8baedab5167471c4545b1ba3f38
C02 | sha | cl829_mtr_formal_training_entry/exec/records/nuplan_142_short_20261202_a/MTR_NUPLAN_S20261007_LANDED.json | d1388953e2a21e1bbe2a172730822da2c9f975cc2a657fe419b57efddee2d44f
C03 | sha | cl829_mtr_formal_training_entry/exec/records/nuplan_142_short_20261202_a/MTR_NUPLAN_S20261008_LANDED.json | 871164a04c5cda98167e8335f4687a7e354a5e8f9353e26d278b76ab298ea857
C04 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/formal_06/WALK_EVIDENCE_NAS_06.md | 2e1d6dab137d17818a09a284224a86e59f109d2fd07f8f8581886d3a8d5965b5
N01 | nocode | Owner decision and required bindings in future dispatches.
```
