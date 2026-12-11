# Publish one shared WOMD training source for both model lines

Tier 1 - Writing to an incorrect mount or accepting a truncated shard would invalidate downstream construction. A private destination and the bound source manifests allow recovery without changing either source.
Action: run T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\shared_raw_landing\land_training_source.py

The coordinator authorizes one physical copy of the WOMD training TFRecords and corresponding CL829 physical membership / three seed orders on the 118-readable owner NAS. The prior source and host receipts bind the inputs [C01][C02]. CL722 already exercised 241's direct owner SSHFS route to that NAS [C03]. Scope is the named sources, account-owned mount, fresh private directory and local command receipts. Source is read-only. There is one serial foreground writer with hidden GPUs, no staging of payloads on the PC, submission to a scheduler, or formal training. [N01]

First run the source writer with mode first [C04]. In the 241 transport shell issue nvidia-smi first, then run the bound stdin program under the system Python with isolated mode, site disabled, and bytecode disabled. Use only the named upstream raw training manifest and the membership certificate's three seed orders and membership file [C01][C04]. Verify the known manifest and certificate hashes. The output is a fresh private ndpnet_densetnt_womd_train_20261202 directory on the bound owner mount [C04]. Accept each file after one serial source pass plus an independent destination read-back after fsync and before atomic publication. The writer uses the historic capped sequential delivery rate to limit interference. Retain the original raw manifest, member certificate and physical order files side by side with their respective products. [C01][C03][C04][N01]

Once the first stage has returned success, continue the remaining shards immediately with the same exclusive writer, while 118 independently verifies the initial training shard and four tables and the data executor starts on published files. Read-only 118 observations use the previous pinned transport and the bound checker [C05][C06]. The final observation records how many named shards and total bytes are visible. An occupied initial destination without provenance is a collision. For interruption of this run, confirm the old writer has exited, resume only within the private run using the verified-existing branch, and retain any unpublished partial file [C04][N01]. Do not delete or overwrite earlier products. [C04][C05][N01]

Acceptance plan: confirm operation identity using the stored command and both SSH return codes, source/destination digest for every published file, one matching first-stage 118 read, and the full manifest's coverage and byte count as seen from 118. A digest mismatch or inaccessible destination leaves that item unaccepted; partial products cannot satisfy the named dataset inventory. Release the first usable batch to data as soon as verified. No conversion, scientific setting change, GPU reservation or data from other splits is involved. Active release is the v4 check discipline bound below. [C01][C02][C04][C05][C07][N01]

```access
READ | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\shared_raw_landing
WRITE | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\shared_raw_landing
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
RUN | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
READ | pc | /home/thsxw/cl131/
NOWRITE | pc | /home/thsxw/cl131/ # command-text predicate in ssh_log.py
READ | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/
NOWRITE | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/ # same predicate
READ | pc | T5\cl820_labdrive_loader\exec\transport.py
RUN | pc | T5\cl820_labdrive_loader\exec\transport.py
READ | pc | /home/thsxw/cl464/venv310/bin/python
NOWRITE | pc | /home/thsxw/cl464/venv310/bin/python # unused CLI branch in transport
READ | 241 | /mnt/evo/thsxw/womd_train/raw/training
NOWRITE | 241 | /mnt/evo/thsxw/womd_train/raw/training # source inputs opened rb in publish and inputs
READ | 241 | /home/thsxw/mtr_formal_241/membership_v1
NOWRITE | 241 | /home/thsxw/mtr_formal_241/membership_v1 # source inputs opened rb
READ | 241 | /home/thsxw/labdrive_home
NOWRITE | 241 | /home/thsxw/labdrive_home # open mount dir fd, writes land in the named private child [C04]
WRITE | 241 | /home/thsxw/labdrive_home/ndpnet_densetnt_womd_train_20261202
RUN | 241 | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\shared_raw_landing\land_training_source.py
READ | 118 | /home/thsxw/labdrive_home/ndpnet_densetnt_womd_train_20261202
RUN | 118 | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\shared_raw_landing\visible_on_118.py
```

SUPERSEDED-OK ssh_log.py The cl447 sibling is a derivative for another experiment. This delivery retains the phase B logged transport used in the governing source read.

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\DELIVERY_DENSETNT_WOMD_SOURCE_AND_CPU_SAMPLE.md | ef883d2f39bc70d2a6c33969d4cc10f222aff3bd10852d8aff6a7f9dfceb4ecd
C02 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\118_feasibility\DELIVERY_118_TWO_MODEL_FEASIBILITY.md | ad4b640403856bbe5e99d8cd677b2fde8323d0b4a80e77695b1b8e075ad102ce
C03 | sha | T5\cl722_mtr_trial_dispatch\records\supp11_20261201\DELIVERY_CL722_SUPP12_WOMD_LANDING_20261202_r2.md | f5f1e7be01aa9397a3d30c834696d104c89dbb595d03041b3bead7590b2e7e71
C04 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\shared_raw_landing\land_training_source.py | 98f1f605b63cad867d2fc49d446fcccebe4219bee1baa975e93e4f645356f212
C05 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\shared_raw_landing\visible_on_118.py | aba7240045f0566dd927b5ed36e5eea11f7e9e1d58f49bde6d7227e905b428c9
C06 | exec | T5\cl820_labdrive_loader\exec\transport.py | 4edd621460af459f5a0dbcfcf5eb1165a157e349ba0de125947b57847c1ebab3
C07 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C08 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
N01 | nocode | Scope, feasible actions, acceptance and interruption disposition.
```
