# Compare the formal DenseTNT loader on the owner NAS and the second local NVMe

Tier 1 - An incorrect read-rate or space estimate could constrain the formal training order and host placement. The observation can be repeated on the preserved shard.
Action: run T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\compare_pack_media.py

The coordinator requested paired measurements on identical bytes to decide where the training loader should read. Use the completed training shard and formal loader from the verified CPU build and the deployed task runtime [C01][C02]. Read the first 512 selected shard members in the order inherited from the first physical seed. Copy the model pack into a new private NAS directory and time staging the same bytes from there to a new private local NVMe directory [C03]. Run the real database lookup, unpickling and decompression on both media. Preserve work in the foreground, hide GPUs, and avoid changing global cache settings. Schedule this after the shared raw upload and away from the other model's paired storage comparison [C03][C04][N01].

The private sample order is generated from the existing owner source tables and accepted shard-level center list [C03]. Record a single filesystem-specific cache-eviction hint and a subsequent warm reading per medium, exact physical and logical bytes, hold the row sequence fixed, and check the model pack hash. A process-local hint cannot establish a cold NAS server cache. The results will support a training-read location decision and a one-shard occupancy estimate conditioned on the eventual census. No full run is authorized here. Use the bound 118 transport, preserve the terminal receipt and classify losses of space or permission explicitly [C03][C05][N01].

```access
READ | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime
WRITE | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime
READ | 118 | /home/thsxw/ndpnet_densetnt_dense_linux_20261202
WRITE | 118 | /home/thsxw/ndpnet_densetnt_dense_linux_20261202/run02
NOWRITE | 118 | /home/thsxw/ndpnet_densetnt_dense_linux_20261202 # writes limited to run02 order file [C03]
READ | 118 | /home/thsxw/labdrive_home
NOWRITE | 118 | /home/thsxw/labdrive_home # source reads and one private named destination [C03]
READ | 118 | /home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202/shards/00008.json
NOWRITE | 118 | /home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202/shards/00008.json # select train IDs [C03]
WRITE | 118 | /home/thsxw/labdrive_home/ndpnet_densetnt_dense_packs_20261202
WRITE | 118 | /mnt/renegade/ndpnet_densetnt_dense_packs_20261202
RUN | 118 | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\compare_pack_media.py
```

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\formal_shard00008.txt | 7738b5f1944cf9d78e9a260183aaed9d96f528aa3a6fd25b5a66495c00d56947
C02 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\source_bundle.json | 34787726f3b316be33d633f8194c2af56ec708e9c13e3c7841d7fe46f3e80aff
C03 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\compare_pack_media.py | aed26b01c1e34fdf432208b7540d95e1ae5c0521ddbeb10ade313d66e9b2d133
C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\shared_raw_landing\SUPPLEMENT_SINGLE_SHARED_TRAIN_LANDING.md | 570aa07300da75a49278f4d13cdcfcb455fbf08d28a51b73a35251816a612098
C05 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\SUPPLEMENT_DENSE_LINUX_NATIVE_SAMPLE.md | e037a4f9e84d33d18973f8985a0d9470a428f572946f87ed96cae13cbf2e2cdb
N01 | nocode | Authorized timing, limitations and scope.
```
