# CL1310 | 241 接续后 CUDA 故障记录 [C001]
Tier 2 - A duplicate would waste GPU time. Stop on failure or conflict.
Action: none

2026-12-16 17:55 台北 · 科研（10） · CL635 research-core 与 research-analysis · v6 [C002][C003]

**当前未在生产。** 241 的 MTR WOMD 06 在新进程中复核原账，首个未提交窗前向报 CUDA 驱动错误。17:53:18 台北时间执行退出 1。没有新增提交或论文读数。NAS 已恢复，当前障碍在设备侧。[C004][C005][C006][C007][C008][C009][C010][C011][C012][C013][C014][C015]

## 本次接续

17:32:10 再开机后，17:39 的 #9553–9556 核到原 sshfs 挂载、首末轮副本及末轮张量回执相符。两张 GPU 均可见，GPU0 空闲，GPU1 已有其他进程。五件部署和原日志摘要相符，原锁可取。只更新接续脚本的本次开机时间绑定。#9557 于 17:40:33 原卡提交，三份旧件已原样归档，原运行程序和科学口径不变。[C016][C017][C018][C019][C020][C021][C022][C023][C024][C025][C026][C027][C004][C028][C029][C030][C031][C032][C033][C034][C035][C036][C037][C014]

#9561 显示已通过 5,858 窗输入、原 F 绑定、检查点与构建核验，进入 highest，首片通过。#9566 上一次定期回报为 2,950 窗、1,643,880 动作，new 0。#9567 堆栈在 produce86.py 第 255 行进入未提交窗的 run_window，落在模型局部注意力前向。未见 FIRST_NEW。结合第 247–282 行原序处理、此前和事后的连续断点，可推断已走到从零计的索引 2979，即第 2,980 窗。报错行无法定位底层硬件故障。[C038][C039][C040][C041][C042][C005][C006][C007][C008][C009][C010][C015][C043][C022][C013]

## 保留状态与现场判断

#9572 于 17:54:35 核得提交记录、结果片、诊断各 2,979 份，非空、各自唯一、暂存硬链接相符，连续编号未退。尚余 2,879 窗。#9570 再核 NAS 及末轮回执通过。上次的挂载缺失已经解除。[C013][C044][C045][C012][C046][C047][C022][C015]

GPU0 仍可列出，原驱动 610.57.04。#9569、#9573 用原解释器、原卡 UUID 各自新进程，仅调用 CUDA 驱动初始化，17:54:03 与 17:54:46 均返回 999，未发模型作业。GPU1 从正常可查变为 Unknown Error，#9571 观察到 04:00.0 链路速度 Unknown，宽度读数 63，02:00.0 对应 GPU0 仍可查询。设备节点可访问，普通账户看不到系统内核日志。未能证明 GPU1 是 GPU0 报错的原因，也未能据此判断物理损坏。未重置设备、改驱动、停他人进程或切换显卡。[C019][C025][C008][C048][C049][C050][C051][C052][C011][C053][C054][C055][C056][C057][C058][C059][C060][C061][C062][C063][C064][C065]

## 现在需要负责人决定的事项

请实验室检查 241 本次启动至 17:54 的 NVIDIA Xid 和 PCIe 错误，恢复原 GPU0 的 CUDA 初始化能力。若再次重启，仍须恢复原挂载。接续原 06 已授权，实际恢复后核同机同卡同构建、挂载及原回执，原锁下保留本次故障记录并复核断点。暂不重投，避免重复占卡。若必须改卡、改构建或迁机，先重审 F 与 C 的同环境可比性。[C004][C035][C036][C037][C014][C015][C008][C052][C011][C012][C059][C066]

```claims
C001 | sha | T5\cl1310_keyan10\OWNER_CL1310.txt | 7b1665082e6cac70a0dcc767656f8ed019847df8a1ad9fb11c87d50705ae3df7
C002 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C003 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C004 | sha | T5\cl1310_keyan10\OWNER_AFTER_MOUNT.txt | dece824f5fb2b4ef19445ae86841383ab43c2b17bec3c4478268fb6573e6cf21
C005 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9566_10.4.42.241\stdout.txt | 05e0b87c78b13baca0df63eb43ab398994791ebfb651ef41017f6a1daf7af40e
C006 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9566_10.4.42.241\request.txt | 415b83202de4a04d84fa7c4ea379ba5668800348bca2a7e2ecfdd574f37b710b
C007 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9566_10.4.42.241\meta.json | 157e0d3ab62956f096aa4f183e8eed000305fb12a0e15ae89548ab06a700766c
C008 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9567_10.4.42.241\stdout.txt | 78643ad645c6122b44b421fb79a687b5ecac799f809a8925be95a42d622bd2c0
C009 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9567_10.4.42.241\request.txt | 3f5e8db960d23f6f05ed04fcc148708c14393a53d38a3153702af9e3415ef3d5
C010 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9567_10.4.42.241\meta.json | dc6197f05b817399f12a6d483e0deb028b4feed82a883ec4ca5dd7ebc34dabda
C011 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9569_10.4.42.241\stdout.txt | 46c4e78d56f1f0b60b20a6e5fb0d582a28c83d7768989289ceb3b3678ae6ecd4
C012 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9570_10.4.42.241\stdout.txt | fb52de99f3cbf5f7e2cc551d5f83412c933501e4797a2db8d10daa1d5b834f79
C013 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9572_10.4.42.241\stdout.txt | 83ff2c252cdd653b19176b7d351f60d965fefd17c3fcbd9c391b62a921319c1b
C014 | sha | T5\cl1286_mtr06_highest_certificate\run86.sh | 7222e794e5d9ea642ddaea356ed2df43dd2346417b84bc4677748310f338ae24
C015 | sha | T5\cl1286_mtr06_highest_certificate\produce86.py | 7cc9ef802c41b2ab5bafc7e70d078c66ed8f6d2d6a22fbd11781fc09c75e12e1
C016 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9553_10.4.42.241\stdout.txt | a9cd6030da8587063f3880afacdd4b1b8fdb9a3ffe180b6bf1ad263908f5eda8
C017 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9553_10.4.42.241\request.txt | 8cdcb18abaf386b586b7e2ba988d298d2aa05fea2e8bb14ec1b5a9e5a71bed4f
C018 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9553_10.4.42.241\meta.json | d8f5156e3a26f3fa4214a817d583b28a17fb794c22b27811b6ce244ba8e2ca32
C019 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9554_10.4.42.241\stdout.txt | eafd807c691a9d4bdbb666b8c171973d289864e3b00483178b3024d3bb41ddd2
C020 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9554_10.4.42.241\request.txt | cb32a4fb4bc33c9168c86761819ce2d2a22a407cc50735b61332559d5b09f101
C021 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9554_10.4.42.241\meta.json | 22e30c7e4d178f23f162f47b29168e5c7541d7eadfd4e0cf04938c2643d4f34b
C022 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9555_10.4.42.241\stdout.txt | 53eeab4dbefadd11418cb8a80329bdc24f8932676f940fe8a572eac535b0af37
C023 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9555_10.4.42.241\request.txt | 556f4795338f5fe68074b1ee39b10d5125c1ae3816a2b2be111c99bc5c1f9deb
C024 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9555_10.4.42.241\meta.json | 8b07face03ccff1a86fd6fae39e4f79da73988b35685901fdd7b09eb3585627e
C025 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9556_10.4.42.241\stdout.txt | 90189c6efc1daf0a027c227a575c35b9a20e9aff9de2284e6696bf4f0ca75a2d
C026 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9556_10.4.42.241\request.txt | cae8110cf01db2737ea754512fdd03b7ab0ff4030a504591cb73cfd8b925093e
C027 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9556_10.4.42.241\meta.json | ad8bf44460e293909d41661f0072cc05fc56e2be94303fcc6e7bf354cee64c28
C028 | sha | T5\cl1310_keyan10\resume_boot1732.sh | df87433bf23871b8b7a41a59004df0893fb429c32a5602bf73b752c62d17465d
C029 | sha | T5\cl1310_keyan10\BOOT1732_CL1310.md | 1ca6344b19a0272d98742a6ebd9243cd78f3b733911b911ca293481076aa6131
C030 | sha | T5\cl1310_keyan10\CLAIMS_BOOT1732_CL1310.txt | eb94916b535f27a4a8b22225c8e3bf0c41a43ce3523628f4aada6aee0e40ec66
C031 | sha | T5\cl1310_keyan10\continue_after_mount.sh | 8e2701459d4d1fd2ba95af1e55e73a9b4a101527c7ac4b4053d11f8badfafc24
C032 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9557_10.4.42.241\stdout.txt | 74ca689dadc8a53054a4c4bd541d2c48f7a9593c44b2c15b637a70ffde94ef01
C033 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9557_10.4.42.241\request.txt | 77433eae272fbba2d80394efbd955b1b81f2e2edddf174c475743ad462ebacae
C034 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9557_10.4.42.241\meta.json | 0e6b9ef3661903a6269c9972918937505798904ca2d9618585b1df92253cdc12
C035 | sha | T5\cl1286_mtr06_highest_certificate\OWNER_CL1286.txt | 86f400b2000381f4942bba0cc64ca802dd9f9292e7b84448a3ebac15391e1998
C036 | sha | T5\cl1286_mtr06_highest_certificate\RELEASE_CL1286_C06.md | adb2bcabe01be703c3097a8ff81fe337471e8380c6716865c27965bb87e015fa
C037 | sha | T5\cl1286_mtr06_highest_certificate\CLAIMS_RELEASE_CL1286_C06.txt | 82addb7f65e7caee1bfdecb87afb0cb03052ecbd9ab9d80ea0a2f80f7874ff2a
C038 | sha | T5\cl1310_keyan10\progress_boot1732.sh | b4fda379f4f8564a39778273a430660fcbaedd2471f08905d2acb7dc82506da2
C039 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9561_10.4.42.241\stdout.txt | 3120ea562d803ccb7f69735cc48aab880858346a64172bf4968a09f1b707aa23
C040 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9561_10.4.42.241\request.txt | 415b83202de4a04d84fa7c4ea379ba5668800348bca2a7e2ecfdd574f37b710b
C041 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9561_10.4.42.241\meta.json | 3d5e2cda84932cbe88a23927767abb809b80a959b2f46e6c5dbe71da0c73b1ef
C042 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9565_10.4.42.241\stdout.txt | cd218557fa12733abe710b5a36c04becbbc709e4a24bae4b597fa07d35fcc87a
C043 | sha | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\gpu0_a0016_20261209\womd_throughput_gpu0.py | f46d41d7b0a308d1f1c68213b61c5a0399bc64b8fcb84791736b086c18422bb2
C044 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9572_10.4.42.241\request.txt | 556f4795338f5fe68074b1ee39b10d5125c1ae3816a2b2be111c99bc5c1f9deb
C045 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9572_10.4.42.241\meta.json | 32ca78b51c13ac44413f72a42810674dcb7c57d63c2015dda57d63cdb20624f7
C046 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9570_10.4.42.241\request.txt | 8cdcb18abaf386b586b7e2ba988d298d2aa05fea2e8bb14ec1b5a9e5a71bed4f
C047 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9570_10.4.42.241\meta.json | 576957b64b38fec14ae7a32122b502e1c36fb76056b817ee1c08f4085248115b
C048 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9567_10.4.42.241\stderr.txt | 5faddea017bbb0a2b7a1cd0829982d3b926af283326aca14c6c7e78b3caf7097
C049 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9568_10.4.42.241\stdout.txt | 9f4728bdebdffe44a40792da4d62777b518a4f433f3b4cca6e1bb30885fb8be5
C050 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9568_10.4.42.241\request.txt | e6da181567c54847083ea3686c87f94f68a8aa9e9f369eab87d2ac36d3213bd9
C051 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9568_10.4.42.241\meta.json | 6d7bbbe4cac91648112f6cf169d8ec8d093263b91422f761c0386fd0bf02db68
C052 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9568_10.4.42.241\stderr.txt | 8f760cf9b6ce583cf0980a61cfdfe8facb456b1909f3767880356e3ecc21369a
C053 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9569_10.4.42.241\request.txt | 2b60c133fa2a5038a358422d29ad830c1fc5abe9e36fff0375d8f53145bc8a39
C054 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9569_10.4.42.241\meta.json | 20688607d3dc91fde39eb6bd2f016f1db1faba6bf30d917ff215d28dbad488bc
C055 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9571_10.4.42.241\stdout.txt | 09b3e604384511dad0378b1f61500d41d9e55e360199cfe3c2787097969c12de
C056 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9571_10.4.42.241\request.txt | d7ce8a50cbfc1dd126e937e1cc482643dd9d6c10f9df3ee9ba990b71175f8aa4
C057 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9571_10.4.42.241\meta.json | c5a89b61a78acce400cadd3934b614bf9f8f3b39ab99aa714d7825c5e8c7e40e
C058 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9571_10.4.42.241\stderr.txt | 23bc7892c93b416355ada1bf4bc6775492cf2abd587f8051060f48548ff17d0e
C059 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9573_10.4.42.241\stdout.txt | 8b29e0c02f3aada63997434927844f06794bb1e880eb17db8887100d4327b16b
C060 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9573_10.4.42.241\request.txt | 2b60c133fa2a5038a358422d29ad830c1fc5abe9e36fff0375d8f53145bc8a39
C061 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9573_10.4.42.241\meta.json | 656f87800c18fc11c3b81e1eb8ef351898c1b7762544b49c2060bdd62b88d6bb
C062 | sha | T5\cl1310_keyan10\failure_gpu.sh | c50ee55080773be19bb5c961f188611aa1f28d58ffaaa38dbda4d7c3e67d9ec3
C063 | sha | T5\cl1310_keyan10\driver_state.sh | d7cb66932fcf4c36f8be720a7eeccdf84cf8be9ad3b14621c8b8f680c0572464
C064 | sha | T5\cl1310_keyan10\cu_status.sh | e7d07be5a28bbe406162348379fd750fecda5b112e78551524be852425cf5924
C065 | sha | T5\cl1310_keyan10\driver_readonly.sh | d68f1810f527935d8a1340f19246b4e21812f3eeecf2f486641ac023002d4b77
C066 | sha | T5\cl722_mtr_trial_dispatch\SUPPLEMENT_09_CL722_WOMD_VIA_OWNER_MOUNT.md | 775947007c28f607e49cfc5b9f4d78dd59a7a60aa2425d8b38b79ddf1a417e42
```
