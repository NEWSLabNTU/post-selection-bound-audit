# Compare candidate training endpoints on WOMD shard 00008

Tier 1 - Missing anchor supervision changes which common members contribute to training. Recompute the table from the original named training shard.
Action: run T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\candidate_endpoint_support_241.py

Written 2026-12-02 20:43 (Taipei). Recipient is the executor of the successful Scenario decoder repair [C01]. Sending authorizes one read of the same two training inputs using the same interpreter, PC-side transport and unchanged host scope. The consulting question concerns raw frames 50, 70 and 80, measured from the common anchor at raw 20. Emit mutually exclusive validity patterns for these three frames, the distribution of the last valid future step within the sixty proposed steps, and counts for reference and matched members. No evaluation inputs are involved. [C01][C02][N01]

The script [C03] is a narrow subtask of the domain already identified in [C01]. Check the actual remote rc and that the pattern total and last-valid total agree with the previously measured matched member count. A single differing denominator makes the comparison invalid. First remote command is nvidia-smi. Send the bound script to the previously used interpreter on stdin and retain the PC log and a compact JSON readout. No installation or server output is authorized. [C01][C02][C03][C04][N01]

```access
READ | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records
WRITE | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
READ | pc | /home/thsxw/cl131/
NOWRITE | pc | /home/thsxw/cl131/ # ssh_log.py lines 12 and 38
READ | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/
NOWRITE | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/ # same predicate
RUN | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
READ | 241 | /mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2
READ | 241 | /home/thsxw/mtr_formal_241/membership_v1/membership.jsonl
READ | 241 | /mnt/evo/thsxw/womd_train/raw/training/training.tfrecord-00008-of-01000
RUN | 241 | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\candidate_endpoint_support_241.py
```

SUPERSEDED-OK ssh_log.py The cl447_s15 sibling is bound to a different experiment.

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\SUPPLEMENT_SHARED_TRAINING_SCENARIO_READER.md | 36c1694acc7c2fca0384bd0e490fe80c7acc99063dcf18c5990f7e4025f60e23
C02 | output | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\shard00008_training_support.json | regex "matched": 4722 | exactly 1
C03 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\candidate_endpoint_support_241.py | bcb05fae8c3ccf94e8e08ad0611098069ce052ccdf9658a2d45b73da529aeeb0
C04 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
N01 | nocode | Preparation scope, requested counts and reporting instructions.
```
