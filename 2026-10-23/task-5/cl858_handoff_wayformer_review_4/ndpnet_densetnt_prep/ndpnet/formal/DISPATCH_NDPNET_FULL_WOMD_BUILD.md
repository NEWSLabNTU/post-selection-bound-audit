# NDPNet full WOMD training input build

Tier 1 - A bad input graph or membership join would waste preprocessing and misidentify training examples. Regenerate the affected independent shard from the retained source before any training launch.
Action: run T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\build_training_set.py

Written 2026-12-02 21:42. The coordinator's binding decision selects the raw-frame-80-valid training intersection, raw-frame-20 anchor, 21 history and 60 training steps, fixed center and common CL250 roster with 31 neighbours. Evaluation remains an independent stage. This dispatch authorizes a monitored foreground CPU build of the 100 selected WOMD training shards on 118 upon completion of the original training-data transfer, the shared cohort and the paired filesystem timing. It does not launch training. [C01][C02][N01]

Use four single-thread shard workers on the 48-core candidate host when available. The local scratch volume has a task-owned store; the first shard is already there through the timed copy. The real trial converted 470 member-bearing scenes with 3,805 selected centers in 62.688 seconds. Its compressed SQLite file held 100,196,352 bytes. A simple 100-shard extrapolation gives about 10.0 GB, with variation in scene maps and target density. Verify free space and the final training manifests when entering the remote shell. [C03][C04][C05][N01]

Stage code with the bound PC transport and its explicit destination /home/thsxw/ndpnet_womd_prep_20261202. Run the supplied full shell script through the existing pinned 118 connection in the foreground. It reads the train-source manifest, named shard bytes, raw80 selections, the frozen order files and the trained-line code in its own directory, and writes per-shard SQLite outputs and one complete-build receipt. CPU preparation uses the existing private dependency setup. Keep the published source checkout and the protected evaluation data outside this operation. The staged helper checks the raw SHA during the read, stores native maps once per scene, attaches physical target rosters, and compares stored center IDs against the selected pairs. The requester may retry a rolled-back shard after an ordinary recoverable failure; a receipt-bearing shard is verified and reused. A mismatch in physical identity, input digest or scientific semantics is returned for disposition. [C05][C06][C07][C08][C09][C10][N01]

The build is complete when the reference member manifest and all three seed-order files consume the same actual physical set and the production loader opens the first ordered sample of each seed. A count with different center IDs is insufficient. Deliver the observed bytes, unique model-input scene count, target count, wall time, build source, per-shard digests, surviving order digests and any failed shards. Training selection and the last-epoch checkpoint enter a subsequent launch review. Apply research-core and the current v4 check discipline, including its step-zero receipt check. [C01][C02][C06][C07][N01]

```access
READ | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet
READ | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\shared
READ | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\consultation\REVIEW_AND_DESIGN_OPTIONS_r2.md
READ | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records
READ | pc | T5\cl820_labdrive_loader\exec\transport.py
READ | pc | T5\cl776_server118_survey\exec\records\known_hosts_118_ed25519
WRITE | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\records
READ | 118 | /home/thsxw/labdrive_home/ndpnet_densetnt_womd_train_20261202/training
READ | 118 | /home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202
READ | 118 | /home/thsxw/cl820
WRITE | 118 | /home/thsxw/ndpnet_womd_prep_20261202
WRITE | 118 | /mnt/renegade/thsxw/ndpnet_womd_prep_20261202/store
RUN | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\remote_118.py
RUN | 118 | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\build_full_118.sh
RUN | 118 | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\build_training_set.py
```

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\consultation\REVIEW_AND_DESIGN_OPTIONS_r2.md | c6f57d0f408e72d35c3c702e0544052f7693c27b403a4858465c21f80c898f3e
C02 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\records\build_00008_118_r2.txt | db0b02e7195d54850265a31016893116bebff451ee2482ce5870c969c32beca5
C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\records\storage_118.txt | 8c7a864c05dc18d849ac70b2f58af00a25c07c6601bd4e47c3aef0aa43d15c41
C05 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\build_full_118.sh | bf9c18a2fb6ac0c69b3fc40b0de72a6674b5fba4347d736635a36a3d74b78e3f
C06 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\build_training_set.py | ae462235b83f4487482f4906305d2d9ecc958184019ceac957605aac433e86e0
C07 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\womd_data.py | 1ac2bf8fe2b2daf4ebdf6c8dd1d31c1f9453fc1bd82e4b007e6f6bd9bd854418
C08 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\remote_118.py | 8a4807cd7e4956a457211f233b44542a7ccccebbcce022713b728bf424644b4f
C09 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\shared\womd_roster.py | b46d21d9cb7b74051b8b768170430544a74023842fb31643733f164baa663761
C10 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\executor\native\datasets\waymo_dataset.py | 09255ab448d0ed5aa29c3928b31c98292430277850dfac224122a101957fcc6d
C11 | server | 118 capacity, completion of transfer and availability of selected manifests | executor verifies in step 1
N01 | nocode | Costs, condition for dispatch, scoped authorization and role of this preparation.
```
