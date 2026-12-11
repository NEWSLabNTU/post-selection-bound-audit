# nuPlan seed 06 formal launch disposition
Tier 1 - An incorrect capacity decision could interrupt custody of checkpoints from two datasets. Resolve the allocation before admitting the run.
Action: none

Under CL635 research-core, accept the launch-review addendum as evidence of target staging and receipt-service design. Hold the 142 formal launch. The staged runner binds the installed config and repeats card and capacity admission on submission. The PC service polls the bound 142 route, invokes the one-file receiver, and leaves interrupted exclusive requests for reconciliation. Target observations and the eleven historical receipt intervals are sufficient for this preparation review. The concurrent formal transfer latency and continuous PC login/service remain runtime conditions. [C01][C03][C04][C05][N01]

All seventeen SHA claims in the delivery matched. The maximum short checkpoint in each dataset was 783998557 bytes. At the capacity observation, 120 WOMD and 40 nuPlan checkpoints were outstanding. With a single 20 GiB floor the required free bytes are 146914605600, against 111524884480 observed, a deficit of 35389721120 bytes. Applying the supplied one-partial and nuPlan receipt scenario raises the required free bytes to 147754794517 and the deficit to 36229910037. Filesystem overhead, WOMD metadata and subsequent allocations may increase the requirement. [C01][C02][N01]

Moving only the forty nuPlan copies to another volume would still leave D short by 4029778840 bytes for the outstanding WOMD payload and floor alone [C02]. The 142 source volume serves as the original and does not meet the independent replica requirement by itself. Reordering seeds with all copies retained cannot repair the combined balance. [C01][C02][C05][N01]

The smallest operational change is an owner-backed increase in usable D capacity while keeping both receiver bindings. Reconcile free bytes and remaining commitments at the new observation. If storage is reassigned instead, name the destination and which copies it will retain, account for working files on their actual volume, then rebind the affected receiver, readiness and target configuration and repeat its existing target parse. Carry the final storage evidence, launch and receiver scripts into independent cross-family review. This decision records no action on the 241 job and no release or deletion. [C01][C02][C05][N01]

Reading scope: addendum and bound artifacts, capacity producer, short checkpoint sizes, runner, submit command, PC scheduled-task and poll/receive path, target observations and timing evidence. The PC service and long training were not exercised in this review. [C01][N01]

```claims
C01 | sha | cl829_mtr_formal_training_entry/exec/records/nuplan_142_formal06_launch_review/ADDENDUM_CL829_NUPLAN_06_LAUNCH_REVIEW.md | 6a99c367a343f32cf57c4a4bb227354b304215f5a27844875080de6d5b9acd15
C02 | sha | cl829_mtr_formal_training_entry/exec/records/nuplan_142_formal06_launch_review/capacity.json | ebca48f6b7bbaedc587848c7869d9612466ea24f96a4acd0b9a3d43127cdeeb5
C03 | sha | cl829_mtr_formal_training_entry/exec/records/nuplan_142_formal06_launch_review/launch_06.py | e34df1454b63a52161270e445bb37c2878b95de028cd0846276353af975442f0
C04 | sha | cl829_mtr_formal_training_entry/exec/records/nuplan_142_formal06_launch_review/receipt_service.py | 7f3b0c53864deac40188a10d08ccb4aa4cae888d52945d9c4fca67db281bbefe
C05 | sha | cl829_mtr_formal_training_entry/exec/pc_archive_one.py | 295d1f9befccf5aef1abf0d59523e62965407cdda4b0e4040b02c979b61026f2
N01 | nocode | Resource calculation and reviewer disposition.
```
