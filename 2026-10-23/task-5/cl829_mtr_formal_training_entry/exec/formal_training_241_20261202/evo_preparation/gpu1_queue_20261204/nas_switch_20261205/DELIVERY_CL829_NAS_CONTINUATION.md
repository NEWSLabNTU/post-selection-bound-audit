# CL829 WOMD recovery and server-side NAS continuation

Tier 2 - Preserve the designated scientific seed, complete checkpoint states and archive custody while resuming the released training.
Action: none

Written 2026-12-05 11:26. This is an execution delivery under the original three-seed release and the owner's direct NAS instruction, including the owner's confirmation of sufficient personal quota [C01][C23].

At 11:15 Taipei the first seed was running on physical GPU1 as a0005, at epoch 3, microbatch 132/7602 and global step 3835, with two complete epochs in its inherited chain and two verified NAS replicas [C10][C11]. The loaded configuration identifies the mounted NAS strategy, and the native event records RNG restoration at completed epoch 2 [C10][C11]. The server serial process is PID 1439032; its current native training child is PID 1439035 [C10][C11][C16].

## Preserved work and custody

The GPU1 wait task submitted a0003 successfully; a0003 computed the complete first epoch but exited while awaiting the PC acknowledgement [C02]. Its actual PC copy was subsequently transferred and independently verified tensor by tensor, then the existing publication-recovery procedure appended the valid first checkpoint without recomputing epoch 1 [C03][C04].

The a0004 continuation computed epoch 2 and received its real PC acknowledgement before accepting the owner-directed archive switch at the complete boundary [C05][C06]. The native controlled-stop exit code is 12, with terminal_state controlled_stopped, start_epoch 1, completed_epochs 2 and global step 3802 [C05]. The prepared consumer was corrected to the native exit-code mapping before deployment; the original terminal and PC-loop reconciliation notice remain preserved [C05][N01].

Both existing checkpoint originals now have native mounted-publisher copies and readback receipts at /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/20261006 [C07][C08]. Copy plus per-tensor verification took 19.364 seconds for epoch 1 and 16.972 seconds for epoch 2; the checkpoint files remain on the 241 mechanical output disk, and training inputs remain on EVO [C07][C08][C11][C12][C18].

The NAS mount is /home/thsxw/labdrive_home, fuse.sshfs, source thsxw@140.112.28.100:/home [C01][C09][C11]. Future epoch publication uses the existing mounted publisher, which writes, flushes and reads back the separate NAS copy before completion is recorded [C07][C13][C14]. The active archive route requires the server and its NAS connection; PC receiving and the PC VPN are absent from that publication path [C11][C13]. The old PC loop completed both acknowledgements and ended when the planned 2/40 terminal reached its original 40-epoch completion condition [C05][C06][N01].

## Actual implementation and continuation

The three target configurations passed resolve, check_flow, mtr_check_options and application loading; the first seed's scientific binding equals its qualified parent [C09]. The changed configuration leaves concern replica custody, code/application bindings and the first seed's attempt, output, parent/verification and control records [C12]. Frozen inputs/order/anchors, model, strict mode, FP32/medium, batch 64, accumulation 4, eight workers, optimizer/schedule and forty epochs retain their prior values [C12][C13][C23].

The runtime registration adapter accepts the digest-bound cumulative attempt snapshot while retaining the same scientific registration fields and original attempt prefix [C13][C15]. The checkpoint comparison adapter validates the explicitly bound migration destination and restores the previous replica descriptor for comparison with the historical checkpoint fingerprint; other compared fields retain the existing comparison [C14][C17]. Fifteen other entry modules are unchanged relative to a0004, including the previously accepted ordered-reader repair [C11][C12][C17].

The finite server driver runs seed 20261006 from its epoch-2 checkpoint, then fresh seeds 20261007 and 20261008 in order, in separate interpreter processes and private runtime directories [C09][C16]. It waits for the accepted 22528 MiB free-memory admission on the selected GPU and proceeds to the next seed after the current native finished/40 terminal, complete 1..40 chain and NAS readback receipts [C16]. A failed child ends the batch without an automatic training restart [C16]. The later two seeds remain queued, with zero completed epochs at this readback [C10][C16].

## Timing and planning

| Completed production window | Microbatches | Samples | Training span | Batch callback span | Between-batch span |
|---|---:|---:|---:|---:|---:|
| a0003 epoch 1 | 7602 | 486484 | 3224.198 s | 2694.446 s | 529.752 s |
| a0004 epoch 2 | 7602 | 486484 | 4364.161 s | 3684.529 s | 679.631 s |

These spans include supply and callback work rather than isolated GPU-kernel compute [C10][C22]. The full first window covers all 100 frozen roots; the old reader's zero-overhead projection boolean is not used as end-to-end acceptance [C19][C22].

Using the latest complete epoch's 72.736 minutes as the production reference, the 11:15 readback leaves about 46.25 hours for seed 20261006, including a measured mounted-copy reference, giving approximately December 7 at 09:30 Taipei [C18]. Future shared load and extra checkpoint serialization/checksum/accounting time remain uncertain [C18]. The corresponding conditional three-seed budget is 8.650 days from the original launch, retaining elapsed failed attempts, migration, waits and recovery; it includes the existing future-initialization reference and measured-copy reference, with the remaining uncertainties stated explicitly [C19]. No end-to-end two-week pass or new per-epoch timeout is declared [C19][N02].

At 11:15 GPU1 used/free memory was 20774/11377 MiB, with 20744 MiB attributed to the native MTR child; its instantaneous utilization sample was 0 percent [C21]. The concurrent CPU sample was user/system/idle/I/O-wait 16/2/78/4 percent, with block input/output 71940/760 KiB per second [C21]. These are shared-host snapshots, while native step progress establishes actual training [C10][C21].

The two temporary PC checkpoint payloads are retained until the full three-seed task closes [C20][N01]. The cleanup manifest records both the archive hard-link name and retained transfer payload name, preserving metadata, 241 originals and NAS copies [C20].

Closed roles: direct owner custody decision, failure/late publication, actual two checkpoint states and copies, producer and two changed metadata functions, unchanged scientific bindings, parsed three-seed inputs, launch-bound real CUDA progress, finite continuation, and measured production timing [C01][C02][C04][C05][C07][C09][C10][C11][C12][C13][C14][C16][C17]. Pending observations: the first new a0005 epoch publication, later seeds and full forty-epoch terminal chains; none are presented as completed [C10][N02]. Existing scientific acceptance is credited; S1 and unrelated engineering tests were not repeated [C12][C23][N01].

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\OWNER_NAS_AUTHORITY.json | d2d32c608c745a439228f9c178b11f10acaf76c681d4005b2095d503f2dd6ea4
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\receipt_recovery_20261205\FIRST_FAILURE_READBACK.json | 2393699807504d7c9be3bfdda47d2ca4ea2b87d8a1fda07c327ea7a7e7de2a72
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\records\pc_archive_one_d1cec8d8fd73bb91a3f6579921b3fe6a6351219c18f06999fbe585fa19ec9633\archive_acknowledgement.json | 25badeedaa3051220a67ad60e6c674694abd0f423434606db8065345677d47c1
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\receipt_recovery_20261205\observed\publication_recovered.json | 9e65328ea98841e6a7397e6b92fd782a31928a8f46892878197493e617853219
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\BOUNDARY_STATE.json | 1da97b591ea1f8e3229949445b11347be93eeb2f3c7ccfa3215ff845e58287f6
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\records\pc_archive_one_6143e24e243b9cea51a7f503001bb3c451786212aea32bac9a942ecefe30d723\archive_acknowledgement.json | c0ccfeae07dd72b891fdf4bdc1da06bea03ac95c57cc6fbea11ca85b3b7da928
C07 | exec | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\copy_existing_to_nas.py | 03313c8c719f6288bfe3589c3bc116779a259d52bcf7c77e9bbbb1d2a9e40148
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\NAS_PREVIOUS_EPOCHS.json | 4320a4fc38bebddacbd3a8a8bc7170709af8c4547aa33ac351db12a12f38e7c3
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\observed\TARGET_NAS_PARSE_RECEIPT.json | 9ca19db02fa725f04e2356c96f3a4eb5a2d04e96ecc61215f58bbd3e6c64133b
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\CURRENT_NAS_READBACK.json | 2717cbb82df479bff654bb66290d4657bbd404c7e6378528ad0ae6ae2d323c6b
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\observed\run_record_s20261006.json | dadc8790e49a874eff86c238ba3d16744bf0fc21c35ce464d6f988e2160a7721
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\CONFIG_NAS_DIFF.json | e16351a586e7da8cefa70ce3542e3b3e1447e5eb9e180235e1e3c8b69be7a83e
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\observed\mtr_runtime.py | 79049d728e6cbf13a0a49c5eb5dff508016b128c1a35cf2863b4416f2d09514a
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\observed\entry_checkpoint.py | c5ce221f379f8e5a28cd6f409c57f4f38a3a00c6783f159fbb939cd489180ead
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\observed\registration_s20261006_nas.json | 0c3eec63a7f398bc7c4d02782db2ddd2326c3f9b2aafe70b0b7a19a4940dd97c
C16 | exec | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\observed\run_three_seeds_nas.py | 0e210567702915977871acd13d3314a431d9c259e9aebfc9923628b4980acef1
C17 | exec | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\prepare_nas.py | 471c831105d30780bdb343d29a2dd9d68994830803668817d0d93fa6d4312a41
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\ETA_FIRST_SEED.json | 0f0fb0bb3ab188d856d6d21abada9cda8dcf69ded97b28c24a9720d85d1863c5
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\BUDGET_NAS_CONTINUATION.json | d9ae11286ffa1f0b2567662afb7214b32ca2c76ec82793c6b223ce16f6e7867c
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\PC_PAYLOAD_CLEANUP_WHEN_COMPLETE.json | 359205eb21c592b374bc7cfa95ea60d09144762197d3b4ea63d1a0755d2222c9
C21 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5734_10.4.42.241\stdout.txt | e2d750030a0b930925ecc2fe58c239cfc38f6f565c63c8ea1c3bc4bd9ee53fd1
C22 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\FIRST_COMPLETE_EPOCH.json | dadc3fc5998cac999e273203da6ca8005affae99604601206df866ca5372daee
C23 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_formal_launch\RELEASE_CL829_WOMD_241_THREE_SEEDS.md | 568c2d55bc8c815b6d46ef301beeaef7e414dec451da2a85acbeb31dcdea562b
N01 | nocode | Direct owner operational scope, retained history and cleanup disposition; no additional scientific criterion or permission request.
N02 | nocode | Explicit planning assumptions and unobserved future work; neither a completed seed nor an end-to-end deadline acceptance is claimed.
```
