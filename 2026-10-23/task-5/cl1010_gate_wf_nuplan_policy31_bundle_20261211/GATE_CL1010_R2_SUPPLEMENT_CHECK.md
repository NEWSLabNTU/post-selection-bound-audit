# 把关记录 CL1010 补记 r2：Wayformer nuPlan 31 槽候选包的补核交付 [C01]

Tier 1 - 判错的代价是第一次打开开发集打分表时才暴露代码问题，白用一条访问记录；恢复途径：仍未放行、未登记访问，可再补 [N01]。
Action: none
写于 2026-12-11 14:57，会话「科研（6）」，技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
本件补充 GATE_CL1010_WF_NUPLAN_POLICY31_BUNDLE.md，原件不改 [N01]。
结论：G1、G2、G3 接受；G4 由我从已有锁定件查到答案，关闭。执行方一侧的准备至此齐备；仍未放行 [N01]。

## 1 核对表

| 项 | 原件 | 结果 |
|---|---|---|
| 交付摘要 | 补核索引 [C01]；回执 RESULT: PASS | 相符 [N01] |
| 入口改动 | 我自己 diff 旧入口与 r3 [C02] | 只动转换阶段：三颗预留先全部核完，再核三颗账本、回执摘要、回执状态与账本绑定，之后才建输出根并开始投影 [C03]；其余不变 [N01] |
| G1 | 记录 6788 [C04] 第 36、37、45 行 | 20 窗，L 为 0、1、2、3、7 的各 5、5、3、4、3 窗，五折五层五车日每日四窗；只含 L=2 的输入被拒；15 个可替换窗 [C05][C06] |
| G2 | 同记录第 39 至 41、55、57 行 | approved 为假、阶段不符、预留偏移错一字节、表头不符、解锁摘要不符，各自被拒 [C07][C08] |
| G3 | 同记录第 42、43、46、47 行 | 最后一颗回执不符时在建输出根与投影之前被拒；通过例先打印三颗预检通过，再开始第一颗 [C09][C10] |
| A1、A3 更正 | 同记录第 67 至 70 行 | 字符串与数值 2.488 两例都被拒；共用文件违反例改的是 06 [C11] |
| 用时估计的依据 | CL231 三个模式的计时文件 | 8:42:49、5:14:46、4:54:13，我读原件相符 [C12][C13][C14] |

## 2 G4：真实三颗打分表里没有不可评分的窗

- 执行方答“查不到”。我在 Δ_WF 锁定件里查到了：三颗各 2915 条窗记录，不可评分窗数都是 0 [C15]。该数在锁定程序里的算法是窗记录总数减去可评分窗数 [C16]，程序摘要与锁定件所记相符 [N01]。
- 所以投影与转换里遇不可评分窗即中止的那条检查，在这三份已绑定的打分表上不会触发 [N01]。

## 3 还欠的

- 我的 WALK 与 EVIDENCE 未写；写之前要读完转换、组装、两个拟合入口、打分读取与账本模块。241 GPU1 目前不空，这一步不在关键路径上 [N01]。
- 未读：make_bound_fixture_r3.py、make_rehearsal_package_r3.py、新访问草稿全文、验收计划 r1 至 r4 的差异、部署脚本；记录 6788 只读了上表所列各行 [N01]。

```claims
C01 | sha | T5\wayformer_posttraining_ports\policy31\bindings_20261211\REVIEW_POLICY31_CL1010_20261211.md | 0f0b514dc3b65e0c31aa056a1cf6861eab3ae4a8d881b240f86ab1000a398ae9
C02 | sha | T5\wayformer_posttraining_ports\policy31\bindings_20261211\bound_launch_r3.py | ed731f361d13f37b346603f7ccb099e4ee546810b49f117851aba5d226181797
C03 | line | T5\wayformer_posttraining_ports\policy31\bindings_20261211\bound_launch_r3.py | 141 | contains "WF31_ALL_CONVERT_PRECHECKS_PASS"
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6788_10.4.42.241\stdout.txt | 27115c0d72fcb77689176fed27f6f931c32c97febcae3e626bf7b402a9b8fba0
C05 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6788_10.4.42.241\stdout.txt | 36 | contains "folds=5 cities=5 days=5 windows_per_day=4"
C06 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6788_10.4.42.241\stdout.txt | 37 | contains "G1_only_L2"
C07 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6788_10.4.42.241\stdout.txt | 41 | contains "one_byte_offset_seed08"
C08 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6788_10.4.42.241\stdout.txt | 57 | contains "wrong_unlock_sha"
C09 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6788_10.4.42.241\stdout.txt | 43 | contains "WF31_G3_REFUSALS_BEFORE_OUTPUT_OR_PROJECTION"
C10 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6788_10.4.42.241\stdout.txt | 46 | contains "WF31_ALL_CONVERT_PRECHECKS_PASS"
C11 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6788_10.4.42.241\stdout.txt | 68 | contains "A3_delta_rounded"
C12 | line | T5\cl231_policy_stage_real_run\results\logs\own.time | 5 | contains "8:42:49"
C13 | line | T5\cl231_policy_stage_real_run\results\logs\add.time | 5 | contains "5:14:46"
C14 | line | T5\cl231_policy_stage_real_run\results\logs\loso.time | 5 | contains "4:54:13"
C15 | sha | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\records\delta_wf_lock_real_01\DELTA_WF.json | de864fdda84cf37d0a26027d393a39b78ed9cd83cd56395117c4e17c273a751e
C16 | line | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\exec\delta_wf_lock.py | 84 | contains "n_na_windows=len(windows) - len(scorable)"
N01 | nocode | supplement gate record; states what was rechecked and what is still owed
```
