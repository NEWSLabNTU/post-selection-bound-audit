# 把关 CL1040：CL1031 的回报（243 上 NDPNet 噪声的后备等待程序）接受，照原放行继续等

Tier 1 - 判错的代价：把一个没起对的后备等待程序记成到位，07 账本跑完时没有程序起噪声；恢复途径：等待期间不占显存、不写文件，可以再读一次状态 [N01]。
Action: none

写于 2026-12-12 21:22，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
本件取代同目录没有发出的前一稿 `GATE_CL1040_CL1031_SECOND_WAITER_243.md`：那一稿过门被拒，原因是两条绑定的引文里带了竖线，这一稿把引文缩短，实质没有改 [N01]。
收件：交付 `T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\REPORT_CL1031_SECOND_WAITER_243_r2.md` 的会话 [C01]。243 上 NDPNet 噪声这条线以后的件都发给这个会话 [N01]。

## 1 我核对了什么

| 项 | 出处 | 结果 |
|---|---|---|
| 报告与回执 | 摘要与来信一致 [C01]；回执末行 PASS [C02] | 相符 [N01] |
| 跑的是 PC 上这一份起动脚本 | 发送记录里的请求摘要等于脚本摘要 [C03][C04] | 相符 [N01] |
| 第 0 步先查起跑标记与 07 的结束文件 | 脚本第 13 行，放好文件后在第 4093 行再查一次 [C05][C06] | 两次都查了 [N01] |
| 原等待程序还在，243 上的程序与旧配置摘要相符 | 发送记录输出第 3、4、5、7 行 [C07][C08][C09][C10] | 相符 [N01] |
| 两个新文件在 243 上的摘要 | 输出第 9、11 行 [C11][C12]，等于放行 CL1031 写的两个摘要 [C13][C14] | 相符 [N01] |
| 不覆盖已有文件 | 脚本第 30 行：目标已存在就停 [C15]；写入用不覆盖的方式 [C16] | 是 [N01] |
| 新等待程序的起法 | 脚本第 4098 行：同一个解释器、同一个等待程序文件、新配置、新放行 JSON 及其摘要、新的控制台文件 [C17]；输出第 14 行 [C18] | 与放行第 3 节第 2 步一致 [C19] |
| 满五分钟后的回读 | 第二份发送记录输出第 5 至 10 行：新进程已运行 304 秒，两个控制台都是 0 字节，没有起跑标记，07 没有结束文件 [C20][C21][C22][C23][C24] | 相符 [N01] |
| 07、08 的账本进度 | 输出第 10、18 行 [C25][C26] | 与报告写的数相同 [N01] |

243 的时钟比 PC 慢约三分多钟：同一次发送，PC 记的开始时刻和 243 打印的时刻见 [C27][C28]。以后比较两边事件的先后，请两个时刻都写 [N01]。

## 2 结论

- 回报接受。后备等待程序到位，放行 CL1031 与放行 CL1017-36 都继续有效，什么都不用改 [C19][N01]。
- 你没有改 07、08、原等待程序、旧配置和起跑条件，这一点我从起动脚本全文读到的也是这样 [C04]。
- 没有要负责人裁定的事 [N01]。

## 3 下一次回报

照放行 CL1031 第 6 节第 2 项 [C19]：
- 起跑以后报：起跑标记里的放行摘要是哪一份；另一个等待程序是怎么结束的 [N01]。
- 原等待程序到点自己退出属于正常，不算停 [C19]。
- 放行 CL1031 第 5 节的三种情形照旧停下来报 [C19]。

## 4 我读了什么

- 全文读了：报告、起动脚本里载荷以外的全部行、两份发送记录的输出与元数据 [C01][C04][C29][C30]。
- 没有读：起动脚本里两段 base64 载荷的内容。它们解出来的文件在 243 上按摘要核对过，摘要等于 PC 上已审的两份 [C11][C12][N01]。
- 243 上的状态我没有连，全部来自你的发送记录 [N01]。

```access
READ   | pc  | T5\cl1040_gate_cl1031_second_waiter_243
READ   | pc  | T5\cl1031_ndp_noise_wait_limit
READ   | pc  | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger
```

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\REPORT_CL1031_SECOND_WAITER_243_r2.md | 416817f3be3c5390a078b3c4c593e4a8e5055b1c6797f6bbf88fd14ddfb443e5
C02 | output | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\CLAIMS_REPORT_CL1031_SECOND_WAITER_243_r2.txt | regex ^RESULT: PASS$ | exactly 1
C03 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7182_10.4.42.243\meta.json | 5 | contains "0fb205ecfb5cc100775095df1e38f37405b76e6ac345c8daad9c2e72a0e5759f"
C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\CL1031_STAGE_SECOND_WAITER.sh | 0fb205ecfb5cc100775095df1e38f37405b76e6ac345c8daad9c2e72a0e5759f
C05 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\CL1031_STAGE_SECOND_WAITER.sh | 13 | contains "if test -e runtime/STARTED"
C06 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\CL1031_STAGE_SECOND_WAITER.sh | 4093 | contains "if test -e runtime/STARTED"
C07 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7182_10.4.42.243\stdout.txt | 3 | contains "3887470 Sat Dec 12 16:40:30 2026"
C08 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7182_10.4.42.243\stdout.txt | 4 | contains "WAIT_NDP_NOISE_CL1017_36_CANDIDATE.py: OK"
C09 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7182_10.4.42.243\stdout.txt | 5 | contains "CONFIG_NDP_NOISE_CL1017_34_CANDIDATE.json: OK"
C10 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7182_10.4.42.243\stdout.txt | 7 | contains "CL1031_STEP0_OK"
C11 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7182_10.4.42.243\stdout.txt | 9 | contains "5e5ea03aa26c669f6d341e49e8ee7ce3d2dc8ee3aa3c9dcb8e006e0419f0f242  CONFIG_NDP_NOISE_CL1031_WAIT172800.json"
C12 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7182_10.4.42.243\stdout.txt | 11 | contains "75dbac07452189e6214e276294a0d4ddcf04e1a88dbe24f2636745afdc268f55  RELEASE_CL1031_NDP_NOISE_WAIT.json"
C13 | sha | T5\cl1031_ndp_noise_wait_limit\CONFIG_NDP_NOISE_CL1031_WAIT172800.json | 5e5ea03aa26c669f6d341e49e8ee7ce3d2dc8ee3aa3c9dcb8e006e0419f0f242
C14 | sha | T5\cl1031_ndp_noise_wait_limit\RELEASE_CL1031_NDP_NOISE_WAIT.json | 75dbac07452189e6214e276294a0d4ddcf04e1a88dbe24f2636745afdc268f55
C15 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\CL1031_STAGE_SECOND_WAITER.sh | 30 | contains "STOP_TARGET_EXISTS"
C16 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\CL1031_STAGE_SECOND_WAITER.sh | 35 | contains "(set -C; base64 -d >"
C17 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\CL1031_STAGE_SECOND_WAITER.sh | 4098 | contains "exec $interp -B $prog --config $cfg --release $rel --release-sha 75dbac07452189e6214e276294a0d4ddcf04e1a88dbe24f2636745afdc268f55 > $con 2>&1"
C18 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7182_10.4.42.243\stdout.txt | 14 | contains "3109583 Sat Dec 12 20:53:02 2026"
C19 | sha | T5\cl1031_ndp_noise_wait_limit\RELEASE_CL1031_NDP_NOISE_SECOND_WAITER.md | a957ebaa6c027de870424ecd1f5dfa6c1e0f91fd0d7630858eee87e27125582d
C20 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7184_10.4.42.243\stdout.txt | 5 | contains "304 /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/venv/bin/python -B WAIT_NDP_NOISE_CL1017_36_CANDIDATE.py --config CONFIG_NDP_NOISE_CL1031_WAIT172800.json"
C21 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7184_10.4.42.243\stdout.txt | 6 | contains "0 /home/thsxw/ndpnet_noise_CL1017_33_a01/wait_cl1017_36.log"
C22 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7184_10.4.42.243\stdout.txt | 7 | contains "0 /home/thsxw/ndpnet_noise_CL1017_33_a01/wait_cl1031_172800.log"
C23 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7184_10.4.42.243\stdout.txt | 8 | contains "NO_STARTED"
C24 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7184_10.4.42.243\stdout.txt | 9 | contains "S07_NO_EXIT"
C25 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7184_10.4.42.243\stdout.txt | 10 | contains "NDP_LEDGER_PROGRESS windows=5173 actions=2921357"
C26 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7184_10.4.42.243\stdout.txt | 18 | contains "NDP_LEDGER_PROGRESS windows=2695 actions=1575166"
C27 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7182_10.4.42.243\meta.json | 4 | contains "2026-12-12T20:56:22+08:00"
C28 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7182_10.4.42.243\stdout.txt | 1 | contains "2026-12-12T20:53:02+08:00"
C29 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7182_10.4.42.243\stdout.txt | 171073b0bdf91296c2759f90b986c3352043ef9ee6c3618bbf390f04a45244bb
C30 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7184_10.4.42.243\stdout.txt | 25b029364984c167dfccde99fadccf4c668b51cb9c270bbec4174b36eb57daeb
N01 | nocode | 统筹的判断、范围与阅读说明
```
