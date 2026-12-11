# Shared WOMD training sample — recover the Scenario decoder on 241

Tier 1 - An incorrect decoder or member key would misstate future-label availability; the original training shard and production member list can be read again.
Action: run T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\read_training_support_241.py

Written 2026-12-02 20:40 (Taipei). Recipient is the executor of the DenseTNT preparation readback [C01]. The original receipt established the raw and physical-member digests; its optional sample stage reported a missing top-level decoder package [C02]. The historical ScenarioNet converter imports the packaged WOMD Scenario definition at its actual path [C03]. This is a bounded preparation repair, on the same interpreter, raw shard 00008 and training-member list. Sending this supplement authorizes the single read below.

Use the bound 241 logged transport with a fresh PC log directory, nvidia-smi first, then run the reader [C04] from stdin under the existing ScenarioNet Python named in the original dispatch. Retain that dispatch's pass receipt, study scope, acceptance plan, remote read-only scope and v4 discipline [C01][C05]. Record the actual remote exit. Also return the active Scenario descriptor and its required protobuf dependencies as one descriptor set for local decoding. Produce the same training coverage counts as before and the first matching training Scenario as serialized bytes, its original offset, digest, physical SDC and the member IDs within that Scenario. On the PC decode the base64 line, verify byte length and SHA against its receipt, and give the same file and member-ID record to both model lines within this workspace. The job uses CPU and returns its output on stdout. The accepted inventory and training member hashes remain the references for the source identity. No experiment settings are resolved by this read. [C01][C02][C04][N01]

```access
READ | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records
WRITE | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records
READ | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\DISPATCH_DENSETNT_WOMD_PREPARATION.md
READ | pc | T5\cl193_womd_feasibility\sources\scenarionet\scenarionet\converter\waymo\utils.py
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
READ | pc | /home/thsxw/cl131/
NOWRITE | pc | /home/thsxw/cl131/ # command-text predicate in ssh_log.py lines 12 and 38
READ | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/
NOWRITE | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/ # same predicate
RUN | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
READ | 241 | /mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2
READ | 241 | /mnt/evo/thsxw/womd_train/raw/training/training.tfrecord-00008-of-01000
READ | 241 | /home/thsxw/mtr_formal_241/membership_v1/membership.jsonl
RUN | 241 | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\read_training_support_241.py
```

SUPERSEDED-OK ssh_log.py The sibling cl447_s15 wrapper is a separate experiment's derivative; retain the transport from the governing preparation dispatch.

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\DISPATCH_DENSETNT_WOMD_PREPARATION.md | 6a0badc4ee8fdfb53f3084d16ee7808f1eb5be24ddf233eb19374fd7d2601f41
C02 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\241_20261202_a2\0001_10.4.42.241\stdout.txt | c9fa302e32995cb563b3fe757623de4b3f4a9ff04a55c01ff6c4cd488a458c82
C03 | line | T5\cl193_womd_feasibility\sources\scenarionet\scenarionet\converter\waymo\utils.py | 454 | contains "from scenarionet.converter.waymo.waymo_protos import scenario_pb2"
C04 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\read_training_support_241.py | 6832c25b6e45b2896007bcb49dfc43db03cb41378aad99fc71a363955d6dec2a
C05 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C06 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
N01 | nocode | Authorized recovery, scope and handoff requirements.
```
