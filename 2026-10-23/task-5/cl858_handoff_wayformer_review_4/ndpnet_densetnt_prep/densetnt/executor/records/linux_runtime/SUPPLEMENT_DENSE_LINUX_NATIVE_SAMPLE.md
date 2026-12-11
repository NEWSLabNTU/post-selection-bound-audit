# Build the 21-frame Linux vector kernel, measure one physical update and construct shard 00008

Tier 1 - A wrong kernel or loss would invalidate the training estimate. This engineering sample uses random parameters, releases the card immediately and can be rerun.
Action: run T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\compile_and_run.py

The coordinator authorizes one foreground supervised update on the previously identified idle 118 GPU 1, one baseline/deletion inference pair and CPU construction of the first accepted training shard. Prior host and sample evidence is bound below [C01][C02]. The formal sources include the 21-frame actor layout and valid-step loss [C03][C04]. Cython 3.1.3 from the previous PC build generated portable C from the formal pyx; the target uses the installed Linux compiler and headers [C01][C03][C05]. No external dependency is downloaded or installed, no formal seed is started, and no environment files are modified. [N01]

Use the pinned 118 transport and nvidia-smi first [C06]. Within the named private home directory create an exclusive run folder and unpack the supplied source/data bundle after checking its digest [C07][C08]. Build the extension and run the bound sample [C09][C10]. Select the dedicated GPU only after verifying it has no compute process [C09]. Perform one actual Adam update, report synchronized duration and GPU allocation, execute the paired inference and check a real partially observed train target when available in the first twenty records of the supplied shard. The outputs are limited to the private task folder and PC logs. The two inference passes use singleton batches and a physical deletion with no refill. Release the GPU on process exit. [C09][C10][N01]

Once the shared training source and cohort selection exist, run the formal CPU builder for shard 00008 using the exact source in the bundle [C07][C08][C11]. Call the build subcommand, record bytes, member count, duration, the selected membership digest, and one row read from the published database [C11]. The source data and the selection are read-only [C11][C12]. Preserve the resulting model pack for later staging. Published raw transfers and the two other model/analysis processes can proceed independently. Full-epoch training and production release are outside this dispatch. [N01]

Acceptance plan: bind the executable, source bundle, remote exits and resulting Linux library, record actual update and inference properties, and keep actual counts and any unsupported feature or build error. An occupied device, mismatched bundle, failed update or missing physical member cannot satisfy the corresponding property. The one-step measurement is conditional on the input size and has no steady-state or batch-size extrapolation on its own. A separate paired media measurement will use the completed shard. Active release is the v4 check discipline [C13][N01].

```access
READ | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime
WRITE | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime
READ | pc | T5\cl820_labdrive_loader\exec\transport.py
RUN | pc | T5\cl820_labdrive_loader\exec\transport.py
READ | pc | /home/thsxw/cl464/venv310/bin/python
NOWRITE | pc | /home/thsxw/cl464/venv310/bin/python # dormant 142 CLI branch
READ | 118 | /home/thsxw/cl820
READ | 118 | /home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202/shards/00008.json
READ | 118 | /home/thsxw/labdrive_home/ndpnet_densetnt_womd_train_20261202/training
NOWRITE | 118 | /home/thsxw/labdrive_home/ndpnet_densetnt_womd_train_20261202/training # formal build reads the source only [C11]
NOWRITE | 118 | /home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202/shards/00008.json # formal build reads the selection only [C11]
WRITE | 118 | /home/thsxw/ndpnet_densetnt_dense_linux_20261202
RUN | 118 | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\compile_and_run.py
RUN | 118 | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\native_step.py
RUN | 118 | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\build_first.py
```

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\118_feasibility\DELIVERY_118_TWO_MODEL_FEASIBILITY.md | ad4b640403856bbe5e99d8cd677b2fde8323d0b4a80e77695b1b8e075ad102ce
C02 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\DELIVERY_DENSETNT_WOMD_SOURCE_AND_CPU_SAMPLE.md | ef883d2f39bc70d2a6c33969d4cc10f222aff3bd10852d8aff6a7f9dfceb4ecd
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\formal\native\utils_cython.pyx | 65b2a8c61534572cd915f80247e6425947b335ba016008377f75f7e37cb2c1c7
C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\formal\native\modeling\decoder.py | e51830e628c73fac020f81a26636379f6be38b746c68bae4d23f10310c2ba589
C05 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\utils_cython.c | ee1d132821022ce0a040334ad8fa737cfbbff8a7b5782cbaef8af375c6cc936d
C06 | exec | T5\cl820_labdrive_loader\exec\transport.py | 4edd621460af459f5a0dbcfcf5eb1165a157e349ba0de125947b57847c1ebab3
C07 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\source_sample.tar.gz | 92dbb637d96face0ebddfeba267cb7f5e488ac5b3edc8055e745b8b8b5103c46
C08 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\source_bundle.json | 34787726f3b316be33d633f8194c2af56ec708e9c13e3c7841d7fe46f3e80aff
C09 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\compile_and_run.py | c1a18ce1cf67c2ea1e645162b90df1195f7847e8d3697b19303e192937a3e007
C10 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\native_step.py | 9b07f2a095b800b3237cf4c150418b02a37c789333612d1b2586466b281e9a6a
C11 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\build_first.py | 7bcf4bb4a0098c070c6acd62208ec07d05e3f59c251245e0b34953739e168c53
C12 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\shared_raw_landing\SUPPLEMENT_SINGLE_SHARED_TRAIN_LANDING.md | 570aa07300da75a49278f4d13cdcfcb455fbf08d28a51b73a35251816a612098
C13 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | Engineering scope, proposed measurements and negative dispositions.
```
