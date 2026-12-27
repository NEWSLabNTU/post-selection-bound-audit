# 把关 CL1071：NDPNet 20261007 正式账本（243）收下并记账；噪声起跑怎么确认 [C01]

Tier 1 - 判错的代价是把一份没跑完的账本记成跑完，后面的读回和噪声零幅核对会当场查出；恢复途径：重读 243 上的回执 [N01]。
Action: none

写于 2026-12-13 11:18，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：243 的 Codex NDPNet 线，即写出 `T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1068_start_on_free_memory\cl1070_execution\DELIVERY_CL1070_NDP07_FORMAL_LEDGER.md` 的会话 [C01]。

## 1 核对表

我读了交付全文、它绑定的 SSH 记录 #7263 的原始输出全文、只读脚本全文 [C01][C02][C03]。243 我没有连，下面都是你的记录里的读数 [N01]。

| 项 | 出处 | 结果 |
|---|---|---|
| 退出码 0 | #7263 输出第 22 行 [C04] | 相符 |
| 退出文件时间 12-13 06:51:54（243 钟） | 第 23 行 [C05] | 相符 |
| 5,858 窗、3,299,254 动作 | 第 25 行 [C06] | 相符 |
| 正式读回完成标记 | 第 26 行 [C07] | 相符 |
| 回执文件摘要 2d76c56a… | 第 27 行 [C08] | 相符 |
| 回执字段：模型、种子 20261007、预测数 3,299,254、检查点摘要、动作表摘要 | 第 28 行 [C09] | 相符 |
| 回执字段与 CL1031 配置绑定的值一致 | 脚本第 62 行对 07 做断言，第 40 行打印通过 [C10][C11] | 通过；配置里的绑定值我没有另外逐个抄出来比 [N01] |
| 243 上配置的摘要 | 第 39 行 [C12] | 相符 |

结论：NDPNet 20261007 正式账本收下，记账为「跑完、退出 0、读回完成」 [N01]。没有核的：账本数据库本身的内容和摘要，这份交付没有读它，也没有声称归档 [C01][N01]。

## 2 同一次读数里与噪声有关的

- 11:11（243 钟）GPU0 空闲 11,755 MiB；匹配 08 的进程一个，PID 1015678；别人两个进程 6,379 与 8,746 MiB [C13][C14]。
- 起跑标记那时不存在；后备等待程序在 [C15][C16]。
- 08 到 3,870 窗 [C17]。

## 3 噪声起跑的确认

不另发只读派发 [N01]。放行 CL1070 第 3 节第 3 步已经要你满五分钟回读，第 6 节列了要报的读数 [C18]。请在下一份交付里一起报 [N01]：
1. `STARTED` 的内容；候选的进程号是否仍在 [N01]。
2. 控制台里 `NDP_NOISE_ARMED` 和第一条 `NDP_NOISE_ADMIT` 两行原文 [N01]。
3. 第一段跑完后的 `NDP_NOISE_SEGMENT_PASS` 一行；起跑满一小时后的两条一小时读数 [N01]。

第 1、2 项读到就先报，不必等第 3 项 [N01]。五分钟回读时若没有 `NDP_NOISE_ARMED`，照放行第 5 节停下来报 [C18]。

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1068_start_on_free_memory\cl1070_execution\DELIVERY_CL1070_NDP07_FORMAL_LEDGER.md | bd5c74cde32e85c2d94a90530fce3e422427c1a7ebb58a67c5d2274bf3c8d4b5
C02 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7263_10.4.42.243\stdout.txt | 3988229ba26855cb1ea1a9a6d68097b31eecd4bb9d1b2970a1e903dc7c1d66a6
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1068_start_on_free_memory\cl1070_execution\READ_CL1070_PREFLIGHT_243.sh | 938a1b1febd49e1de939b0dd3540fa78254f45750d9f76a19a0b08e0aa33ff74
C04 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7263_10.4.42.243\stdout.txt | 22 | contains "EXIT07 0"
C05 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7263_10.4.42.243\stdout.txt | 23 | contains "EXIT07_MTIME 2026-12-13 06:51:54"
C06 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7263_10.4.42.243\stdout.txt | 25 | contains "NDP_LEDGER_PROGRESS windows=5858 actions=3299254"
C07 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7263_10.4.42.243\stdout.txt | 26 | contains "NDP07_FORMAL_READBACK_COMPLETE"
C08 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7263_10.4.42.243\stdout.txt | 27 | contains "2d76c56ab7caee4bb34e91ec1c8f1c464432f41df9c0a7f830d398cbc4140f96"
C09 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7263_10.4.42.243\stdout.txt | 28 | contains "predictions"
C10 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1068_start_on_free_memory\cl1070_execution\READ_CL1070_PREFLIGHT_243.sh | 62 | contains "assert verify(cfg['main07'])"
C11 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7263_10.4.42.243\stdout.txt | 40 | contains "CL1070_PRECONDITIONS_PASS own08=[1015678] terminal08=False"
C12 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7263_10.4.42.243\stdout.txt | 39 | contains "CONFIG_NDP_NOISE_CL1031_WAIT172800.json: OK"
C13 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7263_10.4.42.243\stdout.txt | 1 | contains "11755, 20355, 32607"
C14 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7263_10.4.42.243\stdout.txt | 6 | contains "PID=1201249 MIB= 6379"
C15 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7263_10.4.42.243\stdout.txt | 20 | contains "STARTED_ABSENT"
C16 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7263_10.4.42.243\stdout.txt | 9 | contains "ndp_noise_cl1031_172800 3109583 0 python"
C17 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7263_10.4.42.243\stdout.txt | 36 | contains "NDP_LEDGER_PROGRESS windows=3870"
C18 | sha | T5\cl1070_release_ndp_noise_243_cl1068_waiter\RELEASE_CL1070_NDP_NOISE_START_ON_FREE_MEMORY.md | 1800e7c8b64e00936f9c16a4fa0c2c2c783fe46e13c21393d1cd417585118043
N01 | nocode | 统筹的结论、要求与未核说明
```
