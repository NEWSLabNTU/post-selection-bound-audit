# 验收计划：b1 手写标记脚本（补充 CL1069 第 2 节）

| 性质 | 检查 | 必须通过 | 必须失败（拒写） |
|---|---|---|---|
| 只在 WF WOMD 07 的 150/150 结束记录出现后才写 | rehearse_b1_marker.py | A_launch_rc1 | R_wf_149、R_wf_not_finished、R_wf_readcheck_only |
| GPU0 有进程或查询失败时不写 | 同上 | A_launch_rc1 | R_gpu_busy、R_gpu_query_fails |
| 已有 CHAIN_DONE.json 时不写、不覆盖 | 同上（写成后再调一次） | 六个写成的情形 | R_done_exists，以及每个写成情形的第二次调用 |
| b1 还在跑或还在等时不写 | 同上 | C_died_after_launch | R_b1_running、R_compare_running、R_waiter_waiting |
| 三种情形按补充的表判 | 同上 | A 三例、B 一例、C 两例 | R_called_no_launch（表里没有的状态，拒写并回报） |
| 内容如实：started 按实际，另有 manual、case、reason、时间、CL1069 | 同上 | 六个写成的情形 | 无单独反例，字段逐项比对 |
| 不加 --write 时什么都不写 | 同上（每例先空跑一次） | 全部 | 空跑后出现文件即 FAIL |

真实写入只用一次，且要先有负责人的同意。
