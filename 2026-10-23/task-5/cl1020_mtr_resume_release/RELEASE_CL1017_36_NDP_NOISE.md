# 放行 CL1017-36-R：NDPNet 三颗噪声，243 GPU0，多进程等待程序 r36 [C01]

Tier 2 - 判错的代价是 243 GPU0 上的噪声跑错、白跑，或者拖慢 08 主账本。恢复途径：不读标签，段可以重跑；08 让路规则还在 [N01]。
Action: release [C02]

写于 2026-12-12 16:41，会话「科研（7）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：NDPNet/DenseTNT 执行会话，即交付 `T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\DELIVERY_CL1017_34_NDP_NOISE_PARALLEL_20261212.md` 的那个会话，答它的补充 36 回执 [C03]。

## 1 已核

- 等待程序 r36 与 34 版逐行比过，只差第 286–287 行一处 [C04][C05]。原来那里写"推算晚了就停领新段"，现在改为记一行 `NDP_NOISE_FORECAST_LATE` 后继续领段。这正是补充 36 要的 [C06]。
- 配置没有改 [C07]。
- 入口沿用 CL1017-33 的候选字节 [C08]，与上游 r3 只差第 115 行（正幅 N2 不取 O 动作）[C09]。
- 34 版已审过的几处不变：每段跑完就核对；零幅全部通过之前不领正幅段；测到真实峰值之前不加第二路；08 的六成线；起跑要等 07 跑完且读回通过、卡上只剩 08 一个进程 [C03]。

## 2 放行

放行 JSON 是本目录下的 `RELEASE_CL1017_36_NDP_NOISE.json`，摘要 `f82729b20864585723115030f941fdbc8d159a4bc586acf513730192c0616c86` [C10]。它写明了三样东西 [C10]：
- 等待程序 `061bd8efd110913e466b93ee7cee49951ad6821443e265e79859a53d4b23ef4c` [C02]；
- 配置 `779a6a3100b630bb3d0484e697ed189d5437f76cb2e9e36b6e143e855678264a` [C07]；
- `approved: true`。

做法：
- 照 CL1017-33 交付写的步骤，把入口、等待程序、配置和这份 JSON 放到 243 上的独立发布目录 [C08]。入口装成 `n0_ledger_r3.py`，不覆盖上游。
- 在 tmux 里脱离运行等待程序，参数是 `--config`、`--release`、`--release-sha`，`--release-sha` 填上面的 JSON 摘要 [C11]。
- 什么时候起跑，由等待程序自己判断 [C03]。

## 3 你要报的

1. 挂起后的读回：进程号、tmux 名、`NDP_NOISE_ARMED` 那一行要等起跑时才出现；挂起时先报等待状态 [N01]。
2. 起跑以后报这几样 [N01]：
   - 第一段的真实显存峰值；
   - 第一次加路的记录；
   - 满一小时时 08 的速度，以及噪声的总速度。
3. 若出现 `NDP_NOISE_FORECAST_LATE`，当场报告，不要停 [C06]。

```access
READ   | pc  | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger
WRITE  | pc  | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\*
READ   | pc  | T5\cl1020_mtr_resume_release
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 243 | /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203
READ   | 243 | /home/thsxw/ndpnet_densetnt_evalprep_20261203_s07_20261210
READ   | 243 | /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203_s08_20261211
WRITE  | 243 | /home/thsxw/ndpnet_noise_CL1017_33_a01
WRITE  | 243 | /mnt/disk1/thsxw/ndpnet_noise_CL1017_33_a01
```

SUPERSEDED-OK ssh_log.py 本线 243 的记录包装；ssh_log_cl447_s15.py 是 CL447 专用变体

```claims
C01 | sha | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1017_36_NDP_NOISE_FORECAST_NO_STOP.md | bd98ab0ef9b850aedcd3eab606ea5cc14ae64c958d5755021887c8e00f9c939f
C02 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\WAIT_NDP_NOISE_CL1017_36_CANDIDATE.py | 061bd8efd110913e466b93ee7cee49951ad6821443e265e79859a53d4b23ef4c
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\DELIVERY_CL1017_34_NDP_NOISE_PARALLEL_20261212.md | 1bee2eea6447d4dfa5055681a1dcfe0a4ce428544f195ed9278e5cc058a9b400
C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\DIFF_CL1017_34_TO_36.txt | bae3957a84d793af8c49e501fe41db7a8da93afbfec3946fd61af08cb9dd03b0
C05 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\WAIT_NDP_NOISE_CL1017_34_CANDIDATE.py | 4f83be7a8f52199525d6d456d1f90c72fb900783c2be435ce1b82f57889170cd
C06 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\WAIT_NDP_NOISE_CL1017_36_CANDIDATE.py | 286 | contains "NDP_NOISE_FORECAST_LATE"
C07 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\CONFIG_NDP_NOISE_CL1017_34_CANDIDATE.json | 779a6a3100b630bb3d0484e697ed189d5437f76cb2e9e36b6e143e855678264a
C08 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\PREP_CL1017_33_NDP_NOISE_243_20261212.md | fe5c658f9e87dc1d4b67d9ad77c6b986314b25e5ea9e1aac6d23c300f6ea1ff1
C09 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\n0_ledger_r3_cl1017_33_candidate.py | 115 | contains "if amplitude == 0 or not k.startswith('O:')"
C10 | sha | T5\cl1020_mtr_resume_release\RELEASE_CL1017_36_NDP_NOISE.json | f82729b20864585723115030f941fdbc8d159a4bc586acf513730192c0616c86
C11 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\WAIT_NDP_NOISE_CL1017_36_CANDIDATE.py | 341 | contains "--release-sha"
N01 | nocode | coordinator's release conditions
```
