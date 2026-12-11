# CL829 GPU1 installation and queued a0003 startup

Tier 2 - Record of the directly authorized first-seed restart and resource scheduling.
Action: none

The owner explicitly approved installation/start of a0003, selected physical GPU1 after the current M_X/M_Y pair, and instructed execution without another review. This direct instruction supersedes the older pending-owner-authorization status [C01].

Installation completed at 20:59 Taipei on December 4. The original installer placed 22 payloads in /home/thsxw/mtr_formal_241/evo_memory_recovery_20261203; target resolve, check_flow, mtr_check_options and application_loader passed for seeds 20261006, 20261007 and 20261008. The queue readback independently returned the installed configuration digests and target parse receipt [C08][C09][C10][C11].

Each configuration changes two leaves from the reviewed a0003 package: physical GPU bus and CUDA_VISIBLE_DEVICES. Physical GPU1 is GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581, bus 00000000:04:00.0; logical devices remains [0]. The 17 entry modules, application/registration, frozen inputs/order and training recipe retain the reviewed bytes/values. The preparation provenance's historical not-yet-executed field predates the actual installation receipt [C02][C03][C09][C11].

The server-side one-shot queue is /home/thsxw/mtr_formal_241/gpu1_queue_20261204/wait_gpu1_and_start.py, PID 2150785. Its own launch record binds the loaded script, specification and startup script. At 21:00 Taipei both original pair processes remained active, the queue reported waiting_for_pair with empty stderr, and no a0003 runner directory existed [C10]. Installation and queue submission are observed; training startup remains pending [C05][C07][C10].

Every 60 seconds on the server, the queue checks the bound original PIDs/start ticks. After both processes end with matching finished/100-of-100 terminal records, it waits for at least 22,528 MiB free on that physical GPU, invokes the bound startup once, records the outcome and exits. The owner's approximate 06:00 estimate is not a timer. The startup retains its original task-process exclusion, with an exemption for its exact queue parent PID/argv; its training environment is still created with env -i. The queue neither signals existing jobs nor falls back to GPU0 [C04][C05][C06][C07].

The 21:00 readback reported GPU1 used/free 20,551/11,599 MiB and utilization 60%. The concurrent one-second vmstat sample reported CPU user/system/idle/I/O-wait 40/5/18/37%, with block input/output 509,404/9,644 KiB/s. These are current shared-host readings, not MTR throughput measurements [C10].

After actual startup, retain the existing real-training timing, first complete epoch, publication/PC verification/ack and serial-seed workflow. Report success from the actual training/receipt chain; the queue's launch_submitted state does not establish training completion. PC payload cleanup remains due at completion of the full task, with server originals retained [C01][C05][N01].

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\OWNER_AUTHORIZATION_GPU1.json | d35c148e866c3336d008de967e62a969d2343d7ea6c6492ef940d2c383652a21
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\GPU_BINDING_DIFF.json | ca905da233fc2c7b06f7b65f2589b2753d8a98db7726075e4e219ffe447a7836
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\GPU1_PROVENANCE.json | b0cfbb8bc7c24da62dda79addaf4500f29bb3b038827ecd69c28663ff0436c3f
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\START_GPU1.diff | 6edef340ad72914a7e57d4aab9f03d1077141b80c20e7761326473e21fe380fe
C05 | exec | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\wait_gpu1_and_start.py | 4d6aa583644e29b5f0e69b114edfa587d469c622ed4a6bfd5b4376edf212efe3
C06 | exec | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\start_a0003_gpu1.sh | 97c09bf3a5cd2e70078dc5bb5c379459096870a502b4c7afc7696533b559d531
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\QUEUE_SPEC.json | c29a3d639bc7dcbf8bbc0d8112f4d35627a52d46fbc90ff3ad0a2b927cf81df7
C08 | exec | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\install_and_queue_gpu1.sh | 01dec272f20b07ac7470a11d590426e4c11e851f0e906bb9cd01c929ca2f92b9
C09 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5652_10.4.42.241\stdout.txt | d9b7f0361ed8601ac97cd7fb89592255c2f41255a3f39c074f7f07d8aebcea14
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\queue_readback\QUEUE_READBACK.json | 281022b20f0fb9592bb0a17b24eeb5bfa52d17656ab4230ce5b8a0f69414005f
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\queue_readback\TARGET_PARSE_RECEIPT.json | b5050943c4f46efbb79590e67a3a2f1ae961cf9fb144c896b4ff9d46adb3047d
N01 | nocode | Continuation and eventual cleanup inherit the owner's existing task authorization; no completed training or archive receipt is claimed here.
```
