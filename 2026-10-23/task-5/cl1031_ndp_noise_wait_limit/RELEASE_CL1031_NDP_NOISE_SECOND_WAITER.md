# 放行 CL1031：NDPNet 噪声在 243 GPU0 再起一个等待上限更长的等待程序，r36 字节不变，配置只改 wait_limit_seconds [C01]

Tier 2 - 判错的代价是 243 GPU0 上多一个无人值守的等待程序起错，或者 07 跑完后卡空着没人起噪声。恢复途径：等待期间不占显存、不写文件；噪声不读标签，段可以重跑；起跑标记只能建一次 [N01]。
Action: release [C02]

写于 2026-12-12 20:27，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：NDPNet/DenseTNT 执行会话，即交付 `T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\DELIVERY_CL1017_34_NDP_NOISE_PARALLEL_20261212.md` 的那个会话 [C03]。

## 0 为什么发这份

- 现在的等待程序读配置里的 `wait_limit_seconds`，从它自己起动时算起 [C04]。到点还没等到起跑条件，就抛 `handoff expired` 退出，什么都不写 [C05]。
- 已放行的配置里这个值是 43,200 秒 [C06]。
- 来信转述的 243 读数（Codex 读，我没有核）：07 账本 5,119/5,858 窗，约 12-13 06:45 算完，赶不上 04:44 的等待截止 [C07]。照这个读数，07 跑完时已经没有等待程序在等 [N01]。
- 下午估的 07 完成时刻是 12-13 01:07 [C08]。几个小时里估计挪了几个小时，所以我不拿估计时刻去定等待上限 [N01]。

## 1 我的决定

- 起跑条件、臂、种子顺序、零幅核对、08 的六成线、路数上限，一个都不改 [N01]。
- 只把等待放长：再起一个等待程序。等待程序的字节不变 [C02]；配置只有 `wait_limit_seconds` 一个字段不同，从 43,200 改成 172,800 [C09][C10]。
- 现在这个等待程序不停、不动 [N01]。07 若在它到点之前跑完，由它起跑；否则它到点自己退出，由新的那个起跑 [N01]。
- 不会起两套：谁先见到起跑条件，谁建 `STARTED`；建这个文件是排他的，另一个建不成就退出 [C11][C12]。
- 172,800 秒的依据写在走查件的 "Waits" 一节 [C13]。

没采用的做法是现在就让噪声与 07、08 三路同卡，理由三条 [N01]：
- 要改等待程序第 217 行和第 220 行的起跑条件，等于新代码、新演练、新放行 [C14][C15]。
- 08 是主线，噪声不能拖它；六成线量的是 07、08 两路同卡时的速度，三路同卡没有基线 [C16]。
- 换来的只是 07 跑完之前这几个小时里的一路噪声 [N01]。

## 2 放行

放行 JSON 是 `T5\cl1031_ndp_noise_wait_limit\RELEASE_CL1031_NDP_NOISE_WAIT.json`，摘要 `75dbac07452189e6214e276294a0d4ddcf04e1a88dbe24f2636745afdc268f55` [C17]。它写明三样 [C17]：
- 等待程序 `061bd8efd110913e466b93ee7cee49951ad6821443e265e79859a53d4b23ef4c` [C02]；
- 配置 `5e5ea03aa26c669f6d341e49e8ee7ce3d2dc8ee3aa3c9dcb8e006e0419f0f242`，文件是 `T5\cl1031_ndp_noise_wait_limit\CONFIG_NDP_NOISE_CL1031_WAIT172800.json` [C09]；
- `approved: true` [C17]。

放行 CL1017-36 继续有效，不撤 [C01]。

## 3 你要做

收到就做，要赶在 07 账本跑完之前到位 [N01]。

第 0 步，243 上只读，结果一起报 [N01]：
1. `runtime/STARTED` 不存在，07 的 `exit.txt` 不存在 [N01]。任何一个已经存在：不起新的，把现状连同 GPU0 上的计算进程表报给我 [N01]。
2. 现在的等待程序还在不在：进程号、tmux 名、起动时刻、完整命令行 [C18]。它不在了也照常做第 1 到 3 步，并报它的结束输出 [N01]。
3. 243 上已放的等待程序和配置，摘要分别是第 2 节的等待程序摘要和 `779a6a3100b630bb3d0484e697ed189d5437f76cb2e9e36b6e143e855678264a` [C02][C06]。
4. 我第 0、1 节的每条理由，若有文件或读数与它矛盾，停下来报 [N01]。

第 1 步：把新配置和新 JSON 两个文件放进 243 的 `/home/thsxw/ndpnet_noise_CL1017_33_a01`，用它们现在的文件名，不覆盖任何已有文件；放好后在 243 上回读两个摘要 [N01]。新配置与已放的配置只差一个字段，你可以自己比一遍 [C10]。

第 2 步：照第一个等待程序的起法，用同一个解释器和 243 上同一个等待程序文件，在新的 tmux 会话里脱离运行 [N01]。`--config` 指新配置，`--release` 指新 JSON，`--release-sha` 填第 2 节的 JSON 摘要 [C19]。控制台输出存成文件，文件名新起 [N01]。

第 3 步：起动满五分钟后回读，进程在、控制台文件里没有报错 [N01]。等待期间它不打印任何东西，这是正常的 [N01]。

不做的事：不停、不改现在的等待程序；不碰 07、08 的账本进程；不删任何东西；不读标签 [N01]。

## 4 下面这些是正常的，不算停

- 现在的等待程序到点抛 `handoff expired` 退出 [C05]。
- 一个等待程序起跑以后，另一个按下面三种方式之一结束 [N01]：
  - 建 `STARTED` 时报 `FileExistsError` [C11]；
  - 等到它自己的等待上限 [C05]；
  - 08 跑完时报 `08 terminal before authorized handoff` [C20]。
- 这三种情况下它都没有领过段 [N01]。

## 5 下面这些停下来报

- 第 0 步或第 1 步的摘要对不上 [N01]。
- 新等待程序五分钟内退出：报控制台全文，不重起。现在的等待程序不受影响 [N01]。
- 你下一次读 243 时，07 的 `exit.txt` 已经在，而两个控制台里都没有 `NDP_NOISE_ARMED`：报 GPU0 的计算进程表、07 的 `exit.txt` 和回执 [C21]。

## 6 你要报的

1. 第 0 到 3 步的读回：两个等待程序各自的进程号、tmux 名、起动时刻、命令行；两个新文件在 243 上的摘要；新控制台文件的路径 [N01]。
2. 起跑以后：`STARTED` 里的 `release_sha256` 是哪一份放行的；另一个等待程序怎么结束的 [C21]。其余照放行 CL1017-36 第 3 节 [C01]。

## 7 我读了什么

- 全文读了：等待程序 r36、演练脚本 R2、34 到 36 的差异、放行 CL1017-36 及其 JSON、补充 33 和补充 36 的正文、CL1017-34 交付的正文、CL1017-33 的走查草稿 [C02][C22][C23][C01][C24][C25][C03][C26]。
- 配置：读了窗口切片以外的全部字段；切片只看了段数和窗口总数 [C06]。
- 按角色没有读的，都在起跑以后的路径上，这份件不改那一段，科研（7）在 CL1017-36 审过：入口 `n0_ledger_r3`、两个核对程序、PREP_CL1017_33 交付、补充 32 和补充 34 的正文 [N01]。
- 243 上的状态我一样都没有核，全部来自你的报告和来信转述 [N01]。
- 走查件 `T5\cl1031_ndp_noise_wait_limit\WALK_CL1031_NDP_NOISE_SECOND_WAITER_20261212.md` [C13]。
- 证据清单 `T5\cl1031_ndp_noise_wait_limit\EVIDENCE_CL1031_NDP_NOISE_SECOND_WAITER_20261212.md` [C27]。

```access
READ   | pc  | T5\cl1031_ndp_noise_wait_limit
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
C01 | sha | T5\cl1020_mtr_resume_release\RELEASE_CL1017_36_NDP_NOISE.md | cd0b8fd53c66ffecc7afac47fb2acc99124afc7bd6e55eb876f169874fad8f12
C02 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\WAIT_NDP_NOISE_CL1017_36_CANDIDATE.py | 061bd8efd110913e466b93ee7cee49951ad6821443e265e79859a53d4b23ef4c
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\DELIVERY_CL1017_34_NDP_NOISE_PARALLEL_20261212.md | 1bee2eea6447d4dfa5055681a1dcfe0a4ce428544f195ed9278e5cc058a9b400
C04 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\WAIT_NDP_NOISE_CL1017_36_CANDIDATE.py | 214 | contains "wait_limit_seconds"
C05 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\WAIT_NDP_NOISE_CL1017_36_CANDIDATE.py | 225 | contains "handoff expired"
C06 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\CONFIG_NDP_NOISE_CL1017_34_CANDIDATE.json | 779a6a3100b630bb3d0484e697ed189d5437f76cb2e9e36b6e143e855678264a
C07 | line | T5\cl1031_ndp_noise_wait_limit\EXTRACT_USER_MESSAGE_20261212_2018.txt | 15 | contains "07 约明早 06:45 算完，噪声未起跑，很可能赶不上 04:44 的等待截止"
C08 | line | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1017_33_NDP_NOISE_ARMS_AND_START.md | 14 | contains "07 约 12-13 01:07 跑完"
C09 | sha | T5\cl1031_ndp_noise_wait_limit\CONFIG_NDP_NOISE_CL1031_WAIT172800.json | 5e5ea03aa26c669f6d341e49e8ee7ce3d2dc8ee3aa3c9dcb8e006e0419f0f242
C10 | line | T5\cl1031_ndp_noise_wait_limit\CHECK_WAIT_CONFIG_01.txt | 10 | contains "RESULT ONE_FIELD_ONLY"
C11 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\WAIT_NDP_NOISE_CL1017_36_CANDIDATE.py | 229 | contains "start_token"
C12 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\WAIT_NDP_NOISE_CL1017_36_CANDIDATE.py | 74 | contains "def exclusive(path,obj)"
C13 | sha | T5\cl1031_ndp_noise_wait_limit\WALK_CL1031_NDP_NOISE_SECOND_WAITER_20261212.md | c901d9db55c8d389ec668697e3bbff24f05327bbf46eefc012889a16a78402f5
C14 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\WAIT_NDP_NOISE_CL1017_36_CANDIDATE.py | 217 | contains "exact_exit(s07)"
C15 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\WAIT_NDP_NOISE_CL1017_36_CANDIDATE.py | 220 | contains "len(mem)==1 and len(own)==1"
C16 | line | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1017_33_NDP_NOISE_ARMS_AND_START.md | 28 | contains "噪声不能拖它"
C17 | sha | T5\cl1031_ndp_noise_wait_limit\RELEASE_CL1031_NDP_NOISE_WAIT.json | 75dbac07452189e6214e276294a0d4ddcf04e1a88dbe24f2636745afdc268f55
C18 | line | T5\cl1021_handoff_keyan_8\LEDGER_SNAPSHOT_20261211_1530_20261212_1739.txt | 354 | contains "PID 3887470"
C19 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\WAIT_NDP_NOISE_CL1017_36_CANDIDATE.py | 341 | contains "--release-sha"
C20 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\WAIT_NDP_NOISE_CL1017_36_CANDIDATE.py | 223 | contains "08 terminal before authorized handoff"
C21 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\WAIT_NDP_NOISE_CL1017_36_CANDIDATE.py | 230 | contains "NDP_NOISE_ARMED"
C22 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\REHEARSAL_NDP_NOISE_CL1017_34_R2.py | 26ad3f23124568ad5aff6569d16879ee60819714f43289d3d1c65490eb4314b1
C23 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\DIFF_CL1017_34_TO_36.txt | bae3957a84d793af8c49e501fe41db7a8da93afbfec3946fd61af08cb9dd03b0
C24 | sha | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1017_33_NDP_NOISE_ARMS_AND_START.md | e3d0357033c5f2ca10a5cff4f2cf4cd1a132729a3b69fa23c14387fe595c28d4
C25 | sha | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1017_36_NDP_NOISE_FORECAST_NO_STOP.md | bd98ab0ef9b850aedcd3eab606ea5cc14ae64c958d5755021887c8e00f9c939f
C26 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\WALK_CL1017_33_NDP_NOISE_243_DRAFT.md | 253f06b16bf835fba034614ddfedd5aa0800a2f8bff4237e82dc072c9fca9f60
C27 | sha | T5\cl1031_ndp_noise_wait_limit\EVIDENCE_CL1031_NDP_NOISE_SECOND_WAITER_20261212.md | 6f6f7b565c87189007d0a03c93c636083bdb9511c882faf08b1044b6e78b6204
N01 | nocode | coordinator's release conditions and reading notes
```
