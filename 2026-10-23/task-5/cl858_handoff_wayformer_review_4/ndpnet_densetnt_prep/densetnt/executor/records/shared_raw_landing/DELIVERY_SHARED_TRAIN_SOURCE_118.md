# One verified WOMD training source is available to both models on 118

Tier 1 - A missing or misidentified source could contaminate both model builds. The published files can be compared to the bound raw and membership manifests.
Action: none

The account-owned SSHFS mount on 118 exposes one shared physical copy at /home/thsxw/labdrive_home/ndpnet_densetnt_womd_train_20261202 [C01][C02]. Its training directory contains the 100 named training TFRecords and their original manifest. The 118 final read saw all 100 and 43,399,739,986 B [C02]. The membership_v1 directory holds the original membership certificate, physical membership JSONL and three physical seed orders. Each JSONL is 139,239,605 B. Counting all 106 files, the published payload occupies 43,956,709,742 logical bytes. [C01][C02][C03][C04]

The producer on 241 validated the raw and member manifests and streamed one file at a time into a new private owner-NAS directory. Each file reached its final name after source-stream SHA-256, fsync, and independent read-back through the NAS mount. The first delivery published both reference manifests, all four physical lists and shard 00008. The next delivered the other 99 different shards. Both recorded SSH exits were zero. The 118 consumer independently hashed its first actual TFRecord, membership and all three orders and then checked the final inventory. The source bytes passed directly from 241 to the owner mount. Both lines can now consume the same paths. [C01][C02][C03][C04][C05][C06][C07]

Published data are restricted to the assigned training splits and production identities. One published member file and its three permutations retain the original 486,484-row reference population. Any selection imposed by training is a separate derived product on 118. The initial named locations on 118 were checked before writing; completeness elsewhere in unrelated directories was outside scope. The final free space, quotas and external NAS cache state were not measured here. [C07][C08][N01]

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\shared_raw_landing\118_first.txt | 41553c6ec69ab1e998b2d5d49262b7b99bc552961c27939ff8a5cce52f21fa05
C02 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\shared_raw_landing\118_all.txt | 800982a246150675aba3234146874eadb3bf2589ca6d7fd4afd4e2cb15f9eca5
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\shared_raw_landing\ssh_241_first\0001_10.4.42.241\stdout.txt | 46cf10ccf96820edb2c045eccdd93da6a9f1ba81c737f0a2784840c2a25d97de
C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\shared_raw_landing\ssh_241_remaining\0001_10.4.42.241\stdout.txt | b3b931c488c70b14f34e19f0268e28380395fb9b599972ff1b9cd84ef9570a28
C05 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\shared_raw_landing\ssh_241_first\0001_10.4.42.241\meta.json | 88fc1c50930e009ea7d1b92c41fb56356f45ac701daea4fa30d69f9d0fb33472
C06 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\shared_raw_landing\ssh_241_remaining\0001_10.4.42.241\meta.json | 685d36a8221c3ecba5b8d0c27a67ab357abf3a934a8feb9df46fec9c600880df
C07 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\shared_raw_landing\SUPPLEMENT_SINGLE_SHARED_TRAIN_LANDING.md | 570aa07300da75a49278f4d13cdcfcb455fbf08d28a51b73a35251816a612098
C08 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\DELIVERY_DENSETNT_WOMD_SOURCE_AND_CPU_SAMPLE.md | ef883d2f39bc70d2a6c33969d4cc10f222aff3bd10852d8aff6a7f9dfceb4ecd
N01 | nocode | Scope and remaining open dependencies.
```
