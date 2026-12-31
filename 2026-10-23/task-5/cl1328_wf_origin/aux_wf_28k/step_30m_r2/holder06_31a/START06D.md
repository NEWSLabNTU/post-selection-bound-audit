# W06 原首颗控制项下的外层窗口设置与实收 [C9150][C9151]
Tier 1 - 原保管岗原账户 [C9150][C9151]。
Action: run
台北 2026-12-31 05:13 至 06:39 前，仅首颗原控制已建立、旧会话已确退、父程序尚未进入、无冲突或撤回时受理，独占与一次读次照原令 [C9150][C9151][C9152][C9163][C9164]。已核 13000 仅提交与专审 0004 同根无原入口必落记录，不据此推定旧会话已退 [C9150][C9159][C9161][C9171][C9172]。修订仅沿已经使用过的外层同命令队列设置本窗，原会话缺席、原受托根未占与锁继续原位核，任一不明即停，仍用原 leader，原订单不再交入 [C9150][C9170][C9173][C9174]。
只准第一条一次，原共用入口不带私参，禁重发、禁提交其他颗、禁另开定位或原输出 [C9150][C9137][C9170]。提交有回执后原岗一次用第二条既有独享命令，专审 0005，核同批是否已有实体入口、父端就绪和原标记，只报行政结果，不轮询，失败不补 [C9150][C9154][C9161]。命令返回不代表实起，启动异常不能推定未用 [C9150]。
SUPERSEDED-OK ssh_log.py 仅原共用口和原同字节独享口各自原用途，CL447 不适用 [C9150][C9137][C9154]。
```powershell
python -IB -X utf8 cl131_post_seed2_tools\phase_b\ssh_log.py 10.4.42.241 --script cl1328_wf_origin\aux_wf_28k\step_30m_r2\holder06_31a\site_k31d.sh --timeout 90
python -IB -X utf8 cl1328_wf_origin\aux_wf_28k\step_30m_r2\holder06_31a\ssh_log.py 10.4.42.241 --script cl1328_wf_origin\aux_wf_28k\step_30m_r2\holder06_31a\handback0607.sh --timeout 90
```
```access
READ | pc | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\holder06_31a\CLAIMS_START06C.txt
READ | pc | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\holder06_31a\START06C.md
READ | pc | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\holder06_31a\ssh_log\0004_10.4.42.241\meta.json
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log\13000_10.4.42.241\meta.json
READ | pc | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\holder06_31a\site_k31d.sh
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log\12999_10.4.42.241\meta.json
READ | pc | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\holder06_31a\ssh_log\0001_10.4.42.241\meta.json
READ | pc | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\holder06_31a\RUN06.md
READ | pc | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\holder06_31a\CLAIMS_RUN06.txt
READ | pc | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\holder06_31a\handback0607.sh
READ | pc | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\holder06_31a\ssh_log\0003_10.4.42.241\meta.json
READ | pc | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\holder06_31a\site_k31c.sh
CHECK | pc | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\holder06_31a\site_k31c.sh
RUN | 241 | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\holder06_31a\site_k31d.sh
CHECK | pc | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\holder06_31a\site_k31d.sh
RUN | pc | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\holder06_31a\ssh_log.py
RUN | 241 | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\holder06_31a\handback0607.sh
CHECK | pc | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\holder06_31a\handback0607.sh
READ | 241 | /usr/bin/tmux
NOWRITE | 241 | /usr/bin/tmux # 原终端 [C9150]
READ | 241 | /home/thsxw/WF_W06_30H/orders
READ | 241 | /home/thsxw/WF_W06_30H/keeper
READ | 241 | /home/thsxw/WF_W06_30H/once
READ | pc | /home/thsxw/cl131/
NOWRITE | pc | /home/thsxw/cl131/  # ssh_log.py:12,36-58 literal only [C9150][C9137]
READ | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/
NOWRITE | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/  # ssh_log.py:12,36-58 literal only [C9150][C9137]
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log  # fresh numbered directory and append index.jsonl [C9150][C9137]
WRITE | 241 | /dev/null # 设备帮助或索引弃流 [C9150]
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
NOWRITE | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python # 原解释器 [C9150]
READ | 241 | /home/thsxw
READ | 241 | /home/thsxw/WF_W06_30H
NOWRITE | 241 | /home/thsxw # 仅原根下本次原令所列位置 [C9150]
WRITE | 241 | /home/thsxw/WF_W06_30H # 限原批独占订单和候选、原控制记录、匿名交入与逐颗一次私存 [C9150]
READ | 241 | /proc/self/stat
NOWRITE | 241 | /proc/self/stat # 原主进程代次 [C9150]
READ | pc | T5\cl_mainline_coord_resume_20261226\takeover\W06_FIRST_BATCH_30H.md
READ | pc | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_W06_FIRST_BATCH_30H.txt
READ | pc | T5\cl_mainline_coord_resume_20261226\takeover\W06_A24_SCOPE_30K.md
READ | pc | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_W06_A24_SCOPE_30K.txt
READ | pc | T5\cl_mainline_coord_resume_20261226\takeover\W06_SOFTWARE_31A.md
READ | pc | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_W06_SOFTWARE_31A.txt
READ | pc | T5\cl_mainline_coord_resume_20261226\takeover\W05_W06_W07_TWO_BATCH_METHOD_28I.md
READ | pc | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_W05_W06_W07_TWO_BATCH_METHOD_28I.txt
READ | pc | T5\cl_mainline_coord_resume_20261226\takeover\records\OWNER_WAYFORMER_FIRST_BATCH_30H.json
READ | pc | T5\cl_mainline_coord_resume_20261226\takeover\records\OWNER_W06_AB_30K.json
READ | pc | T5\cl_mainline_coord_resume_20261226\takeover\records\ORIGINAL_DISPOSITION_30L.json
READ | pc | T5\cl1328_wf_origin\aux_wf_28k\step_30k\cold_only\STATUS_ORIGINAL.txt
READ | pc | T5\cl1328_wf_origin\aux_wf_28k\step_30k\COMMAND_K.txt
READ | pc | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\boot_k.py
READ | pc | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\admission_k.py
READ | pc | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\holder_k.py
READ | pc | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\batch_k.pyz
READ | pc | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\w06.pyz
READ | pc | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\site_k.sh
READ | pc | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\seed_h.sh
READ | pc | T5\cl1328_wf_origin\aux_wf_28k\step_30k\link_30m\seed_h.py
READ | pc | T5\cl1328_wf_origin\aux_wf_28k\step_30k\link_30m\phase_m.py
READ | pc | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\noise_wf.py
READ | pc | T5\cl807_wayformer_noise_production\code\cl807_gates.py
READ | pc | T5\cl1328_wf_origin\admin_29b\HANDOFF_WF_29B.md
READ | pc | T5\cl1328_wf_origin\pc_receipt_trace_1228\records\prior.txt
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log\10438_10.4.42.241\meta.json
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log\10415_10.4.42.241\meta.json
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log\12995_10.4.42.241\meta.json
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log\12998_10.4.42.241\meta.json
READ | pc | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\admit_06_31a.prefix
READ | pc | T5\cl1328_wf_origin\k2\project_r2.sh
READ | pc | T5\cl1328_wf_origin\after_supplement\rank_admin\receive_B.sh
READ | pc | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_W06_31A_r2.md
READ | pc | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_OBSERVE_W06_31A_r2.txt
READ | pc | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt
READ | pc | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
READ | pc | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\SEED.tsv
READ | pc | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\BATCH.tsv
READ | pc | T5\cl1328_wf_origin\aux_wf_28k\step_30k\cold_only\INSTALL_AND_FLOW.txt
READ | pc | T5\cl_mainline_coord_resume_20261226\takeover\A24_W06_HOLDERS_30M.md
READ | pc | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_A24_W06_HOLDERS_30M.txt
READ | pc | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\holder06_31a
WRITE | pc | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\holder06_31a  # 仅保管岗和统筹原账户保留本批独核绑定及逐颗决定 [C9150]
READ | pc | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\holder06_31a\admit06.sh
READ | pc | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\holder06_31a\ssh_log.py
READ | pc | T5\cl_mainline_coord_resume_20261226\takeover\W06_BATCH_31B_r4.md
READ | pc | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_W06_BATCH_31B_r4.txt
READ | pc | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\holder06_31a\candidate06.json
CHECK | pc | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\holder06_31a\admit06.sh
CHECK | pc | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\holder06_31a\ssh_log.py
CHECK | pc | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\site_k.sh
CHECK | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
RUN | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
```

```claims
C9150 | plan | W06_31B.P1-P4
C9100 | sha | T5\cl_mainline_coord_resume_20261226\takeover\W06_FIRST_BATCH_30H.md | 8298a50555446008a14da80e79e3b978c4b80c6f36d51b27b64f2863bb5d8c20
C9101 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_W06_FIRST_BATCH_30H.txt | 6877e3e75fcb8e3f54b0bd6cd64cd2b7e54295ad9462460877b8ec6513f2df29
C9102 | sha | T5\cl_mainline_coord_resume_20261226\takeover\W06_A24_SCOPE_30K.md | de6a79293f3f1634d5f86fba0830c895df00d1ebcc802978dd4d9b43c19b2286
C9103 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_W06_A24_SCOPE_30K.txt | a678119637d77796246dbcb543d766fb2cdc8c61f7ab816d9350a48ef04d8bb9
C9104 | sha | T5\cl_mainline_coord_resume_20261226\takeover\W06_SOFTWARE_31A.md | e8792d59a2d98b3e68643f82fcc35875b010b206879785fa55de9dab5e996623
C9105 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_W06_SOFTWARE_31A.txt | aa8748b000bdaef6f517f2a87d74cae36aebc175089fb271f1a1800c89a20e14
C9106 | sha | T5\cl_mainline_coord_resume_20261226\takeover\W05_W06_W07_TWO_BATCH_METHOD_28I.md | f0e9a6d0a5635ef52cf77cd051eddc09f6a50d9e6ed330cd39f0814a0bec6ed5
C9107 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_W05_W06_W07_TWO_BATCH_METHOD_28I.txt | 5bfd9d623304d2b70d2443780cc5572ce3f412dccd0842f9570c14caf1048a4b
C9108 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\OWNER_WAYFORMER_FIRST_BATCH_30H.json | bf11e6d504751cd3503fca614126088f577edf6b047a776f2f8ef299a252190b
C9109 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\OWNER_W06_AB_30K.json | f4d832f5750652c5aef8a55907a86e127f7196e9f43b97873a782c739eb111b5
C9110 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\ORIGINAL_DISPOSITION_30L.json | 741d3e6d16da1ea5775ca422aa2fab594bd6541142fbc14af599779c5ea2e361
C9111 | sha | T5\cl1328_wf_origin\aux_wf_28k\step_30k\cold_only\STATUS_ORIGINAL.txt | 73d1771818b670eb7ce9c64dda714695251f1cc4cadbd1be59cc305da64ea074
C9112 | sha | T5\cl1328_wf_origin\aux_wf_28k\step_30k\COMMAND_K.txt | c62c41dd76fb113074dafe261d60f35668b79b0af075bf62a5a0b08312081c61
C9113 | sha | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\boot_k.py | 89fe7038b7cb55cf1a814db2e2342f0a21cd79be00aca73f696c2416636da400
C9114 | sha | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\admission_k.py | 8d52f83e2bfee2c1a4bf44e72d78c25bd7de29a6c5fa306d14238d2202e8484f
C9115 | sha | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\holder_k.py | 3ba528bdcedcf0aa8a1663470c79e6bdb7f2cfb84fb5eeb416d9a6c4549f2839
C9116 | sha | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\batch_k.pyz | e64a1dc079263ca42e267c7dff48e9d0326511687cc2b994e7606aa83fd585e4
C9117 | sha | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\w06.pyz | 94f29065cb64936cd46ae3ecfb1b30fa2ecbec684f6aa31689749ad62fe02809
C9118 | sha | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\site_k.sh | ca78b8e933554813bbe4ffe2cbfbd2a4736e024682706fc35486a66c9efe6820
C9119 | sha | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\seed_h.sh | eef53680035745683ffc042a6f2dbf327fb6d97d2d7aa89530b18bae27461f46
C9120 | sha | T5\cl1328_wf_origin\aux_wf_28k\step_30k\link_30m\seed_h.py | 11694c15418cbeece5a94e9861362fbcc7ec11d0fe375b0ff39e57d2c6e47c32
C9121 | sha | T5\cl1328_wf_origin\aux_wf_28k\step_30k\link_30m\phase_m.py | 9dd46a3ae6af1c9f75cc87e894271b5fa20eefa3075fab67f81518fa630ee0b3
C9122 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\noise_wf.py | 65b7112a6727a4b94e31713c45d11fe128e5d452547c161c1b808fff046b1b01
C9123 | sha | T5\cl807_wayformer_noise_production\code\cl807_gates.py | 0ae12f788d8f9d0d5065a931a978a11fa32466948808d36ddf09bc1e761db0e4
C9124 | sha | T5\cl1328_wf_origin\admin_29b\HANDOFF_WF_29B.md | 3f353562082932df26e4d97c30033b81d4f87eb659f3ba9c70d1831a83299c9d
C9125 | sha | T5\cl1328_wf_origin\pc_receipt_trace_1228\records\prior.txt | cc2f8fa2cfcf384a72b4d06e5f5a21cd5bde5b899e21f61dc7604291fdc6f9cd
C9126 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10438_10.4.42.241\meta.json | 7744ba0b0c8a9cba2000256329e4258cc473dfe29fec96a1c1d40b6b6a5f480a
C9127 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10415_10.4.42.241\meta.json | da9494838faaaa27eb73d33c9f052592c3be93ec6e0851c0951751cebb6c2b5f
C9128 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12995_10.4.42.241\meta.json | 0ffdec4273de5b7013fa0a8d261b57f6f31ce5c99a411b937b80a9022d54e282
C9129 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12998_10.4.42.241\meta.json | 1ce902c9370ff91c6cf773c275a002550da5014b0126483478660980907f67ae
C9130 | sha | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\admit_06_31a.prefix | 84061cabe4dc3c01178ce9a1db941c6fa71996e1c26da59c6c18144903baf599
C9131 | sha | T5\cl1328_wf_origin\k2\project_r2.sh | 64dd100a9ca62e7b7b6d16815f50ac945c4883c19d588b3993d8f5fb1ac94efd
C9132 | sha | T5\cl1328_wf_origin\after_supplement\rank_admin\receive_B.sh | 5b71ac34c63da4c1eb0bf6b6523a0f3a5a607a96fea3abddfb0d816ce948bc1e
C9133 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_W06_31A_r2.md | b82a40e86b2423b3511465b6ff451f435c1f89289450f52af1e6032df8db45ba
C9134 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_OBSERVE_W06_31A_r2.txt | f99a88c63c1b800209de47c3df0ec339b6e86a7b66e7d2ef04580d066f8c962b
C9135 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C9136 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C9137 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C9138 | sha | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\SEED.tsv | a99d28d146721cd0c3ccfe85d58a4f2d95fc7c3d73efc94a9b5c41c2481a7cd6
C9139 | sha | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\BATCH.tsv | 86f17dc58436c7b8e99997442239c73dd3611fbdbf5f94d2693dd19635ef2a26
C9140 | sha | T5\cl1328_wf_origin\aux_wf_28k\step_30k\cold_only\INSTALL_AND_FLOW.txt | 4d2ae88796bc4b3cf482c5a4422b863c424f0d2a2b7f34284f4057b1a178aad5
C9141 | sha | T5\cl_mainline_coord_resume_20261226\takeover\A24_W06_HOLDERS_30M.md | 41fce85103694b0020711ca0b890a231662d9ec0aa2c409927b6506c91bced57
C9142 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_A24_W06_HOLDERS_30M.txt | 1aa8e235b9c9de4568407c350d0a05379347971941e76a80bac9c4793a539448
C9151 | sha | T5\cl_mainline_coord_resume_20261226\takeover\W06_BATCH_31B_r4.md | 3725ca0dcaab9115b2dac2843d68c659f65325b12920b94dcb58285717090517
C9152 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_W06_BATCH_31B_r4.txt | b0daf69f1a5495a66415471c98757bf2b1d009d3795c09a5bf9a918247f283af
C9153 | sha | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\holder06_31a\admit06.sh | 89172075a43d9da141ec440b59026bb2bf72382a6dd06609d0f49f65670ff81d
C9154 | exec | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\holder06_31a\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C9155 | sha | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\holder06_31a\candidate06.json | 2288b0046a91dfb756e933dca8fd576a203ad79d2165d040c91fee70c3c3a719
C9159 | sha | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\holder06_31a\site_k31c.sh | 497e651d233be9683498ac2e006759ba52b1467060d0921a9604bda02e3208b2
C9160 | sha | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\holder06_31a\ssh_log\0003_10.4.42.241\meta.json | e74917959a33fdfb97f5a8b9495a1907e3012dd2bcb05ae932971d4bf9ff5152
C9161 | exec | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\holder06_31a\handback0607.sh | dd20d5b269eb5137d605b38a46c1f4b9280658cfb8981d04bf86105cc92feb01
C9162 | sha | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\holder06_31a\CLAIMS_RUN06.txt | e7f606ab15f9968b9c961c2faf1155b7806daa877422c4e329a1648ed2b89982
C9163 | sha | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\holder06_31a\RUN06.md | fb074b91304cadebb92c985e6596702f96552555f749041d3c09d95478c1a40d
C9164 | sha | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\holder06_31a\ssh_log\0001_10.4.42.241\meta.json | c6af5daa5984beca317aded9dd100de42f905d52055e26bb1e5597be2a0332e2
C9165 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12999_10.4.42.241\meta.json | 479a998068baf4d2c8210920f83a836ca9a1f7b2a3dcbf50b7a0e33da1875b6d
C9170 | exec | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\holder06_31a\site_k31d.sh | 931dd16cd49dd8a24585268c7a222c805785aaef07d6aa273c182eb7f795e600
C9171 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\13000_10.4.42.241\meta.json | 77e5651ff17d24417bfb49f20c0e8e6e114dddacc0d43d20149ee9b36cb95af4
C9172 | sha | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\holder06_31a\ssh_log\0004_10.4.42.241\meta.json | d8d5b5b3fc4ac3c5608411967674804498afdd6a912b5ea65ceca2e23431c4fb
C9173 | sha | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\holder06_31a\START06C.md | ecf6203a186b9f2f6fa50c0e4f29f8dd7be0df8e618070d38f2fdb670f593c20
C9174 | sha | T5\cl1328_wf_origin\aux_wf_28k\step_30m_r2\holder06_31a\CLAIMS_START06C.txt | fb1dfd5c272b4ef3a5c3cb464fb996a61b7c3d38c70e61138999ecb0f96d64c8
```
