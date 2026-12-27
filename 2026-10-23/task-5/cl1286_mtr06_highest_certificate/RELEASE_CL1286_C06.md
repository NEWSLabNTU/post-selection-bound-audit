# CL1286 | 06 最高精度单行账本及全窗复核 [N01]
Tier 2 - An unsupported assertion invalidates the decision. Retain evidence and withhold further action on failure.
Action: run T5\cl1286_mtr06_highest_certificate\activate86.sh

科研（9） · 2026-12-15 17:35 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

## 登记、读法和实测 [C40][C01][C09][C16][C17][C24]

签署 B 第 8 行锁定 C09 的 Annex W，第 263、266–267 行绑定 64 路、实际保留六路、原正式摆放和独立单动作账，后续同次许可下先正式后证书，用正式选择及支持集、证书不重拟合，噪声和非自车另账不在此列 [C40][C16][C09]。C17 第 293–298 行的存储和差异口径沿用，超线留档调查，生成账本不含放行科学读数 [C40][C09][C17][C01]。

原入口 C03 及 C21 第 101–135 行按窗依次出动作，每次仅一行，载明动作键、张量与对象身份 [C40][C03][C04][C21]。每窗为一个 NPZ，side_json 是一维 uint8，另 11 列的类型与维度取 C20 第 137–146 行，包括 64 路 float32 概率、64×30×2 坐标、实际六路及次序、首选、编辑与坐标来源，目录沿用 HEADER、RUN_IDENTITY、w、LEDGER、READBACK [C40][C03][C17][C18][C20][C21][C22][C32]。C19 第 78–93 行实际调用 C18 的 stream，C23 用原字节做了单片试读，#9450 以证书模式核对原账顺序并读首片 931 动作全为一行，未调用目标提供方和计分 [C40][C18][C19][C20][C23][C24][C25]。

## 仅一条接续 [C40][C01][C02][C33][C34]

[C40] 仅向 241 发送一次 C34，独占新根 /home/thsxw/cl1286_mtr06_gpu0，五件原文逐一核回，tmux 仅挂等待器，C35 只读状态 [C40][C01][C02][C08][C11][C26][C27][C28][C30][C31][C32][C33][C34][C35]。F 的原进程自行完成回读且退出为零、四项摘要与回读分母复核通过才许计算 C，仍是原 241 GPU0 UUID、原构建、同终态权重、highest、两项 TF32 关闭，依赖、每窗输入和卡位按 C11 C32 C33 复核 [C40][C01][C02][C03][C04][C05][C06][C10][C11][C12][C13][C14][C26][C27][C28][C32][C33][C36][C37]。

[C40] C30 与 C18 字节相同，新首片先过其 read_shard 及 C20 字段校验才做第二窗，逐窗复核摘要、动作次序、张量与摆放，末尾原回读，5,858 窗共 3,150,786 动作 [C40][C01][C18][C20][C21][C22][C30][C32][C33]。每窗独占落片提交，锁内子进程受信号中断按 C33 自动接续，已提交片仅核回不再前向，未提交窗从该窗开始，任何校验或科学异常停止，保留原件 [C40][C01][C32][C33]。三组均按前 30 帧最大单坐标绝对差严格大于 1 mm 数动作，首选各取各自，保留六路用返回次序，64 路用相同编号，另列交集与编号变化，旧 32 窗对照保留，额外记录逐动作超线位置 [C40][C01][C07][C15][C17][C29][C31][C32][C38][C39]。不读评估源，不评分，不发 07、08，不改登记，不覆盖 [C40][C01][C32][C33][C34]。

SUPERSEDED-OK womd_production_s06.py 是 C05 C06 的原推理来源，nvme_resume 另属续训 [C03][C05][C06]。
SUPERSEDED-OK ssh_log.py 是 C25 记录的 241 通道，cl447_s15 不适用 [C08][C25]。

```access
READ | pc | T5\cl1284_mtr06_highest_full
READ | pc | T5\cl131_post_seed2_tools\phase_b
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ | pc | T5\cl1286_mtr06_highest_certificate
WRITE | pc | T5\cl1286_mtr06_highest_certificate\*
READ | 241 | /home/thsxw/mtr_formal_241
READ | 241 | /home/thsxw/cl870_mtr_5090_short/venv
READ | 241 | /home/thsxw/cl1284_mtr06_gpu0
READ | 241 | /home/thsxw/cl1286_mtr06_gpu0
WRITE | 241 | /home/thsxw/cl1286_mtr06_gpu0/*
```

```claims
C01 | sha | T5\cl1286_mtr06_highest_certificate\OWNER_CL1286.txt | 86f400b2000381f4942bba0cc64ca802dd9f9292e7b84448a3ebac15391e1998
C02 | sha | T5\cl1220_multiobj_readiness_and_deployment\DEPLOYMENT_RULE_CL1220.md | 0f2d1fdb01712ae412806b4e0efedcbd6278d978906e45a44a9f857f8fe0f426
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\gpu0_a0016_20261209\womd_production_s06.py | c982acf726d8bd61f37ea6aa67f76a863f8bfff925fc8fc8cd6f6d7f1afed692
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\gpu0_a0016_20261209\womd_throughput_gpu0.py | f46d41d7b0a308d1f1c68213b61c5a0399bc64b8fcb84791736b086c18422bb2
C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6596_10.4.42.241\request.txt | d8506e2019a29be0f540c096c6fdf1bed4eb0c2b58526e31a07e82af0746574f
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\copies\241__s06_formal__RUN_IDENTITY.json | 0f81d9197123a7ce04205ac533a505de42b2621c64d0e388ab14c7aadb1bfb27
C07 | sha | T5\cl1282_mtr06_same_device\high82.py | eb5dc08dcd9ee92739d2535d0d4cff33a75982327390295afbf342bd6fd4b311
C08 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C09 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C10 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9444_10.4.42.241\stdout.txt | 38d6627eb63a91deb0778ed8a3b2782cfdbfdb3d021beee18ea110fd1707af65
C11 | sha | T5\cl1284_mtr06_highest_full\pre84.sh | 925efd0191fef1e496e63a7f1b8d7177e0f57b9b54f6a6d434ee3d45e9329142
C12 | sha | T5\cl1284_mtr06_highest_full\produce84.py | 8289da8cbabb0eeb109626ecaba59f35ca877e2a3879ee5791d1a0aa0cb085da
C13 | sha | T5\cl1284_mtr06_highest_full\run84.sh | 64194b34e9d601cc7e98f087036b199c23d04bd2b130f451d89bcedb524bd323
C14 | sha | T5\cl1284_mtr06_highest_full\activate84.sh | 21f337fcc57377c8b6930e7d20747f520c0ec26f46016d8a6aace844b82d3fc8
C15 | sha | T5\cl1282_mtr06_same_device\SUMMARY_CL1282.tsv | c09b978ef8580599cb3d7752071abceca6f53010e2a915407912070ef6481944
C16 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_B_WOMD.md | 4736ff5a01541999178b98d6b0212f87e9f5d42d524908ffc3bb010093124f26
C17 | sha | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | e14decb1144a8547196afdfe2f729b92a7e9120b3f6436adfd2a820e1c2de24a
C18 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\adapter.py | a169a705b0640b3ceb74bf2ced0113b58fccdfcbe0630da9db16ec736747deca
C19 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1152_pc\mtr\paired_mtr.py | 89a0ae8501b96d78528e67f6e83860e109e06faf9e2a7574dea748c186cd2f6b
C20 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\msrc\verify_mtr06.py | 6d9e66da845ee73a3ae35f88f365de8288d7b5f709ab47f85018b50915fefa0e
C21 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\label_free_entry\work\entry.py | 3ac8dca533cb1f5c0b17ca900ca479c870d4d0a81e86f6aceab4a7369a4352fe
C22 | sha | T5\cl131_post_seed2_tools\tools\cl131\ledger.py | 45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5
C23 | sha | T5\cl1286_mtr06_highest_certificate\proof86.sh | 36ec48c5fc723475b9f36ef824534db60b26c9b11b33b881c79018032e4def2b
C24 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9450_10.4.42.241\stdout.txt | 8aec25c97b471d8ba4bdcbc23aa82cc7de529ac1d802377b100d7732d6ca799e
C25 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9450_10.4.42.241\meta.json | 5975b6d32d1d6a5b78b86fd062c91465f72c91452da129dd8edb63ddd3504e07
C26 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9445_10.4.42.241\stdout.txt | 316f8bb0afb79c3fe772866a09c21c6437eb573edd73accd17590c03fc05c446
C27 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9446_10.4.42.241\stdout.txt | 4b5e5e51a0365aa3b7233ae77597411d3b4905020fa2fc2248dfe3ee71282150
C28 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9451_10.4.42.241\stdout.txt | 6d8944d31c51ff12788209a5e5fb5a044e91b53c7f79fb83e7b157150739aa67
C29 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9443_10.4.42.241\stdout.txt | a40f83d74b062b250b22181df419ff87aaf7c2bc2a0a2591c0195b7596b2916f
C30 | sha | T5\cl1286_mtr06_highest_certificate\downstream.py | a169a705b0640b3ceb74bf2ced0113b58fccdfcbe0630da9db16ec736747deca
C31 | sha | T5\cl1286_mtr06_highest_certificate\sample_HC.json | 8d1e1cd4706993d714fc060d63523bda67e132f7503251e680d7057545713ff9
C32 | sha | T5\cl1286_mtr06_highest_certificate\produce86.py | 7cc9ef802c41b2ab5bafc7e70d078c66ed8f6d2d6a22fbd11781fc09c75e12e1
C33 | sha | T5\cl1286_mtr06_highest_certificate\run86.sh | 7222e794e5d9ea642ddaea356ed2df43dd2346417b84bc4677748310f338ae24
C34 | exec | T5\cl1286_mtr06_highest_certificate\activate86.sh | 088bf684954e6a6ece34935a949a8314086cb602eb8718be22ad57cb01990b6b
C35 | sha | T5\cl1286_mtr06_highest_certificate\status86.sh | 04328fa72cfb9f262239f7e6748558ff9adf7efa6afc9234b822af9888365974
C36 | sha | T5\cl1284_mtr06_highest_full\RELEASE_CL1284_F06_r3.md | 3fd893bb34ee7d5b2538dd5d57fb53df05e18ce571c867bb524bcfcdfa732b40
C37 | sha | T5\cl1284_mtr06_highest_full\CLAIMS_RELEASE_CL1284_F06_r3.txt | dd48ae0f8b61154f23e6c177cd4e5bfafed9979fe707902ce099f13474017ab1
C38 | sha | T5\cl1282_mtr06_same_device\PLAN_CL1282_MTR06_DECISION_r2.md | 06bf7e5d5002c327b9d724ca5ad72d91cbbb5d9b25de7442a3f61a7872e57c97
C39 | sha | T5\cl1282_mtr06_same_device\summarize82.py | 7d4bb5329ae486a8b410efc8ba70125eb34c06bb43cd87829d039fd6d748e0eb
C40 | plan | CL1286.MTR06.GPU0.F-readback-then-certificate.checkpoint
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
