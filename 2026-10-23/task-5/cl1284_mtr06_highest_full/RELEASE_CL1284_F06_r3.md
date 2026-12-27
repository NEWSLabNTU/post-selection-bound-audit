# CL1284 | MTR WOMD 06 最高精度正式批 · 241 GPU0 [N01]
Tier 2 - An unsupported assertion invalidates the decision. Retain evidence and withhold further action on failure.
Action: run T5\cl1284_mtr06_highest_full\activate84.sh

科研（9） · 2026-12-15 17:15 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

## 唯一一次启动和回读 [C21][C01][C15][C16]
[C21] 本件仅执行负责人批准的 20261006 最高精度正式摆放全量重算与原回读，不含评估、计分、训练、登记变更、另外两颗或覆盖原账 [C01][C03][C05][C09][C15][C16]。按 32 窗既定判定及负责人决定，作用点限定为完成原配置建模与历史身份比较之后、首次计算之前，矩阵乘 highest，两个 TF32 均关，原确定性开、benchmark 关，原 S4b、窗内每批 128 与实际末批、5,858 窗和 3,150,786 动作及逐件回读不改 [C01][C03][C04][C06][C07][C09][C11][C15][C16][C19][C20]。

原 241 GPU0 UUID 为 GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f，现场见 #9444，C14 按原始来源和全量清单逐个核件。[C21] 仅在原位构建及全部依赖比对成功、无缺件和冲突时，用 C08 的记录通道发 C17 一次 [C21][C01][C02][C08][C14][C17]。先后两次确认卡空闲，独占新目录 /home/thsxw/cl1284_mtr06_gpu0，写 C15 C16 并按摘要回核，服务器独立 tmux，核原环境、实际载入版本与终态权重 [C21][C15][C16][C17]。C18 只读进度与退出，任何不符停止，不重试、不清理，GPU1 不动 [C21][C01][C02][C05][C06][C08][C10][C12][C13][C14][C15][C16][C17][C18]。

SUPERSEDED-OK womd_production_s06.py 是 C05 和 C06 原正式账本的实用程序，nvme_resume 另属续训 [C03][C05][C06]。
SUPERSEDED-OK ssh_log.py 是 C13 的原记录通道，cl447_s15 不适用 [C08][C13]。

```access
READ | pc | T5\cl1284_mtr06_highest_full
READ | pc | T5\cl131_post_seed2_tools\phase_b
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE | pc | T5\cl1284_mtr06_highest_full\*
READ | 241 | /home/thsxw/mtr_formal_241
READ | 241 | /home/thsxw/cl870_mtr_5090_short/venv
READ | 241 | /home/thsxw/cl1284_mtr06_gpu0
WRITE | 241 | /home/thsxw/cl1284_mtr06_gpu0/*
```

```claims
C01 | sha | T5\cl1284_mtr06_highest_full\OWNER_CL1284.txt | f9395f6a659d5db8835dfedf55f2b8eb97d128ea1d0d0e09c06d279c917019bb
C02 | sha | T5\cl1220_multiobj_readiness_and_deployment\DEPLOYMENT_RULE_CL1220.md | 0f2d1fdb01712ae412806b4e0efedcbd6278d978906e45a44a9f857f8fe0f426
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\gpu0_a0016_20261209\womd_production_s06.py | c982acf726d8bd61f37ea6aa67f76a863f8bfff925fc8fc8cd6f6d7f1afed692
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\gpu0_a0016_20261209\womd_throughput_gpu0.py | f46d41d7b0a308d1f1c68213b61c5a0399bc64b8fcb84791736b086c18422bb2
C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6596_10.4.42.241\request.txt | d8506e2019a29be0f540c096c6fdf1bed4eb0c2b58526e31a07e82af0746574f
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\copies\241__s06_formal__RUN_IDENTITY.json | 0f81d9197123a7ce04205ac533a505de42b2621c64d0e388ab14c7aadb1bfb27
C07 | sha | T5\cl1282_mtr06_same_device\high82.py | eb5dc08dcd9ee92739d2535d0d4cff33a75982327390295afbf342bd6fd4b311
C08 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C09 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C10 | sha | T5\cl1282_mtr06_same_device\inventory82.sh | 0e5dc67d7f540764b1c386c03f1dfdd840d821126b8d7295892f276b6bed8eec
C11 | sha | T5\cl1282_mtr06_same_device\PLAN_CL1282_MTR06_DECISION_r2.md | 06bf7e5d5002c327b9d724ca5ad72d91cbbb5d9b25de7442a3f61a7872e57c97
C12 | sha | T5\cl1282_mtr06_same_device\site82.sh | 76d5d63ef35383b187879652af7e8ff262ded1f3e67679eb339c1d9830ed7161
C13 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9444_10.4.42.241\stdout.txt | 38d6627eb63a91deb0778ed8a3b2782cfdbfdb3d021beee18ea110fd1707af65
C14 | sha | T5\cl1284_mtr06_highest_full\pre84.sh | 925efd0191fef1e496e63a7f1b8d7177e0f57b9b54f6a6d434ee3d45e9329142
C15 | sha | T5\cl1284_mtr06_highest_full\produce84.py | 8289da8cbabb0eeb109626ecaba59f35ca877e2a3879ee5791d1a0aa0cb085da
C16 | sha | T5\cl1284_mtr06_highest_full\run84.sh | 64194b34e9d601cc7e98f087036b199c23d04bd2b130f451d89bcedb524bd323
C17 | exec | T5\cl1284_mtr06_highest_full\activate84.sh | 21f337fcc57377c8b6930e7d20747f520c0ec26f46016d8a6aace844b82d3fc8
C18 | sha | T5\cl1284_mtr06_highest_full\status84.sh | 70ba7b8a5ae0eb66f7570e69881fca62f4aadde77eb8b6f2df294db908683a27
C19 | sha | T5\cl1282_mtr06_same_device\SUMMARY_CL1282.tsv | c09b978ef8580599cb3d7752071abceca6f53010e2a915407912070ef6481944
C20 | sha | T5\cl1282_mtr06_same_device\DECISION_CL1282.json | 3839a5596ba9cd6020e8dff60bc2a3c65c56fb939d2e1ebd37c08d11b4d7eb99
C21 | plan | CL1284.MTR06.GPU0.identity-and-5858-before-formal-once.readback
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
