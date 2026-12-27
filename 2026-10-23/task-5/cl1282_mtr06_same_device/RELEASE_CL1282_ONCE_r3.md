# CL1282 | 241 GPU0 · 06 已批 32 窗唯一执行 [C17][C01][C03][N01]
Tier 2 - An unsupported assertion invalidates the decision. Retain evidence and withhold further action on failure.
Action: run T5\cl1282_mtr06_same_device\activate82.sh

科研（9） · 2026-12-15 16:53 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

本次仅执行负责人选择的 32 窗同卡诊断 [C17][C01][C03]。按既定判定树和样本，不追加 medium 前向，最高精度每窗按 128 与 1 各一次，核原动作键、输入、训练入口、权重、有限性和顺序。禁用评估源，不拟合、不评分、不改变正式账或判据。计算超时 3,590 秒并留退出余量，单次上限一小时 [C01][C02][C03][C04][C09][C11][C12][C13]。

241 本地时间见 #9422、#9423。GPU0 UUID 与原正式记录相符，C06 的 40 项及 96 份样本依赖与 C07 对齐。仅由 C10 原通道下发 C14 一次，先核空闲与 UUID [C17][C01][C03][C14]。仅新建 /home/thsxw/cl1282_mtr06_gpu0，原处不存在方可独占落地 high82.py 与 run82.sh，按 C12、C13 回核并再查空闲后由服务器 tmux 启动 [C17][C01][C03][C08][C12][C13][C14]。C15 只读进度，C16 收最终摘要与比较统计。异常停报，不重试，不触及 GPU1 的运行，不清理 [C17][C01][C03][C05][C06][C07][C08][C10][C11][C12][C13][C14][C15][C16]。

SUPERSEDED-OK ssh_log.py 是 C05、C07 的原主通道，cl447_s15 不适用 [C05][C07][C10]。

```access
READ | pc | T5\cl1282_mtr06_same_device
READ | pc | T5\cl131_post_seed2_tools\phase_b
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE | pc | T5\cl1282_mtr06_same_device\*
READ | 241 | /home/thsxw/mtr_formal_241
READ | 241 | /home/thsxw/cl870_mtr_5090_short/venv
READ | 241 | /home/thsxw/cl1282_mtr06_gpu0
WRITE | 241 | /home/thsxw/cl1282_mtr06_gpu0/*
```

```claims
C17 | plan | CL1282.MTR06.GPU0.identity-before-one-launch.32
C01 | sha | T5\cl1282_mtr06_same_device\PLAN_CL1282_MTR06_DECISION_r2.md | 06bf7e5d5002c327b9d724ca5ad72d91cbbb5d9b25de7442a3f61a7872e57c97
C02 | sha | T5\cl1282_mtr06_same_device\CLAIMS_PLAN_CL1282_MTR06_DECISION_r2.txt | eece86d72ef71606f67d233d240943480b1163bf5d99fe37c0ce478084194bc7
C03 | sha | T5\cl1282_mtr06_same_device\OWNER_CL1282.txt | af3d53cd85a3697d420b45d9a4d8decc8e6916a75cd548621cdc3afb23d72f1a
C04 | sha | T5\cl1282_mtr06_same_device\sample82.json | c00ca27faca5b4fa18b989736a1bb7a3ba56a56fcc98894123c83be26fa2fd02
C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9422_10.4.42.241\stdout.txt | 643c3c7907ab9f62f26ba2bfc5e3d15d03e0ffeaae1693ea1d578b8b2a650e45
C06 | sha | T5\cl1282_mtr06_same_device\inventory82.sh | 0e5dc67d7f540764b1c386c03f1dfdd840d821126b8d7295892f276b6bed8eec
C07 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9423_10.4.42.241\stdout.txt | 7ca3ebdf828b8c962b01f063831d821f2de141a8df604f89ba6a1f0717a96964
C08 | sha | T5\cl1220_multiobj_readiness_and_deployment\DEPLOYMENT_RULE_CL1220.md | 0f2d1fdb01712ae412806b4e0efedcbd6278d978906e45a44a9f857f8fe0f426
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\highest.py | 2bc3ea1128bdf3e4f130329cd0c740dacf11fa1ad1122ae6990805c3f5e3d546
C10 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C11 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6596_10.4.42.241\request.txt | d8506e2019a29be0f540c096c6fdf1bed4eb0c2b58526e31a07e82af0746574f
C12 | sha | T5\cl1282_mtr06_same_device\high82.py | eb5dc08dcd9ee92739d2535d0d4cff33a75982327390295afbf342bd6fd4b311
C13 | sha | T5\cl1282_mtr06_same_device\run82.sh | cf51e037bf1f84c45d750b0be7ba7cc513229dc6cd9350490eb157ba28d36f97
C14 | exec | T5\cl1282_mtr06_same_device\activate82.sh | 39f1c75d99f078d2574f71c1d85342f978b7470da80e649644adf9d441af4ded
C15 | sha | T5\cl1282_mtr06_same_device\view82.sh | 34ef186f1e3e95d688f6cc1c37a7aa4ea2f62ef5d8ce65f5f5ac12ab2cf09bf9
C16 | sha | T5\cl1282_mtr06_same_device\collect82.sh | aceeed4128601118a1d31993274281df4641d43b06ed9916aa38db1c699b0874
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
