# Wayformer 后训练分析移植 | Reproduce the AutoBot reference before first real score use
Tier 1 - This comparison establishes what the port preserves on previously scored data.
Action: none

The owner accepts the first local synthetic delivery. Before the first application of these ports to real Wayformer scores, use the AutoBot slot configuration and already committed AutoBot scores to reproduce the existing CL152 description tables and CL155/158/160 post-hoc figures (numerical results). Reuse the applicable historical seed, support, cuts, baseline scales, units and aggregation; bind the archived inputs, reference outputs, generator and port dependencies to their exact versions. No new predictor forward or label reading. This task is independent of seed-06 F3. [C01][C08][C09][C10][C11]

Compare the results of the port under AutoBot settings to the archived references by table, row and metric, including support and missing-value status. Report what matched, any unmatched rows or numerical differences, and the original precision or registered tolerance used to interpret them. Deliver a concise reproducible comparison identifying which migrated code path was exercised. Running the legacy code alone cannot establish agreement of the migrated path. [C01][C08]

First check whether the delivered generator and consumer can represent the historical AutoBot configuration. If they cannot, identify the specific fixed assumption, describe the smallest alternative that would exercise the actual port on the same stored AutoBot inputs, and state what that alternative would and would not cover. Return that proposal to the owner; do not count it as a completed reproduction or generalize the generator speculatively. [C01][C09]

At the first real CL168/176 read, bind each side independently to its actual seed, checkpoint, ledger and scoring receipt. This is due with that read. The synthetic delivery and the AutoBot comparison retain their respective scopes. [C01][C08]

```claims
C01 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/OWNER_DECISIONS_S06_NEXT_USE.txt | b9a1c28ff11dd5c82c5401fc9aca7d3988731f9a43bc95812519f71591eaded2
C08 | sha | wayformer_posttraining_ports/DELIVERY_20261205.md | c89ec32e02ab0293df2a6a000dafc4ed3d4572c7561bfcaa528e457be0e128d4
C09 | sha | wayformer_posttraining_ports/build_ports.py | 67758a0ceba9edf46f23f0276b3ff19eb08fee61fd05e48d472e60fd92fa9f58
C10 | sha | wayformer_posttraining_ports/SOURCE_MANIFEST.json | 7a7a774a491d90d104a87e63508ccfc07bdec447fdc4eac1d60cd1d85d27f9c0
C11 | sha | wayformer_posttraining_ports/DEPENDENCIES.json | 6d89f23566179086cc189d79ba055435510a0d4def0dd506ddfa23ff7a615d52
```
