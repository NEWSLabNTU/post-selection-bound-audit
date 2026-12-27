# 把关 CL1094：接受 CL1093 的 133 源码摘要回报；DenseTNT 三颗账本的输入核实到此为止

Tier 0 - 判错的代价是主读取绑定里“三颗同一条流程”这一句要重核；恢复途径：记录都在本机，133 上的只读重算约一秒，可以重跑 [N01]。
Action: none

写于 2026-12-13 14:36，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `DELIVERY_CL1093_SOURCES_DIGEST_133_20261213.md` 的会话 [C01]。本件不要求你再做任何事 [N01]。
本件服务的论文句：DenseTNT 在 WOMD 上的 W4、W2 主读取；这里只管三颗账本能不能当作同一条流程的产物来联合 [N01]。

## 1. 我核了什么

| 项 | 出处 | 结果 |
|---|---|---|
| 交付摘要 | 本机重算 [C01] | 与转来的相同 [N02] |
| 你的过门回执 | 交付旁的 CLAIMS 文件末行 [N02] | PASS [N02] |
| 133 上只跑了一次、退出 0 | 原始输出 [C02] 第 7 行与末行 [N02] | 14:33:23 起，EXIT 0 [N02] |
| 脚本零写入 | 脚本全文读过 [C03] | 只有 find、sha256sum、stat、date、nvidia-smi 等只读命令 [N02] |
| 原始输出里的文件数 | 我自己数的 [C02] | 摘要行 66，文件行 66，环境行 26 [N02] |
| DenseTNT 的 12 个源码文件 | 我用原始输出对上一轮记下的 133 一栏 [C04] | 12 个相同，0 个不同 [N02] |
| 最晚的修改时间与 inode 改变时间 | 我用原始输出的时间列自己算的 [C02] | 2026-12-05 02:14:16 [N02] |
| 06 开跑时间 | 启动记录第 1 行 [C05] | 2026-12-06 14:58:52，晚于上一行 [N02] |
| 64 个文件对清单、26 个环境文件对清单 | 你的逐项输出 [C06] | 全过；这两项我没有自己对清单重算 [N02] |

结论：CL1093 接受 [N01]。

没有读的：`check_sources.py` 全文（只看了取清单的几行）、`SELFTEST_01.txt`、验收计划、准备清单本身、07 与 08 的启动记录 [N02]。

## 2. 三点的裁定

**清单外的两个编译中间文件。** 不算“多出”[N01]。S1 要防的是模型源码被换或被加；这两个是 12-05 编译扩展留下的 `.c` 与 `.o`，时间都不晚于 12-05 02:14:16 [C07][C08]，运行时加载的是清单里的 `.so`，它与清单相同 [N02]。你在运行之前把这两个文件写进了计划，并写明再多一个就判不过，这个处理我认可 [N01]。

**torch 等库只有版本号，numpy 文件夹只有时间。** 接受为披露项，不再补做 [N01]。理由：三颗在同一台机器、同一个环境目录里跑；绑定要的是“同一条流程”，不是把整个运行环境逐字节固定 [N01]。绑定时的句子照你第 4 节写，并带上那三条“不覆盖”[N01]。

**`venv/` 不在访问栏。** 认可，不算越界 [N01]。原因在我：放行件正文要求比环境摘要，访问栏却只列了 `sources` 和 `runtime`，两处不一致 [N01]。你按正文做、只读了两个文件夹里的 `.so`，并在交付里写明，这样处理是对的 [N01]。

## 3. 现在的状态（供绑定用）

- 三颗的回执原件与整库摘要：`receipts_cl1091\LEDGER_DIGESTS_CL1091.tsv` [C09]。
- 06、07 写完后的第一窗口读回：两份原始输出 [C10][C11]；08 的在它自己的终态交付里 [N01]。
- 适配器只差核对表多一条，不进建库和前向（CL1092 的交付与我的逐行比较）[N01]。
- 模型源码自 2026-12-05 02:14:16 起没有被改写，早于三颗开跑；这是磁盘文件的证据，不是进程加载记录 [N01]。
- 没有做的：全表逐行核对（三颗都只读回了第一窗口）；08 相对 06、07 超 1e-3 m 的窗更多（28 对 4 和 16）的原因 [N01]。后一条是两台机器之间的差，不是三颗之间的差，留给正幅噪声那条线，不挡主读取 [N01]。

```access
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
```

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_CL1093_SOURCES_DIGEST_133_20261213.md | 519e75a3aabe5bba520905dd8f655498576a71f631410d122b67c90c815dfc54
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1093_sources133_01.txt | 4061b281727f92b518a5f9f9e5933d1e56e4d7bf382b3f8316dea6383b86f018
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\sources_cl1093\scripts\sources133_01.sh | 743ca4e67d4c7ac7a11d46ba1190bb729bb2907c5098e4f580448af738151d98
C04 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\readback_cl1092\outputs\COMPARE_SOURCES_01.txt | 13 | contains "FILES 12 SAME 11 DIFF 1"
C05 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\full_launch.txt | 1 | contains "2026-12-06T14:58:52.859401+08:00"
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\sources_cl1093\outputs\CHECK_SOURCES_01.txt | 89e140c7a7da641348db80616fd16fc4670930245574290b20efd8f133ca6d94
C07 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\sources_cl1093\outputs\CHECK_SOURCES_01.txt | 18 | contains "utils_cython.o 2665120 bytes 2026-12-05T02:14:16+08:00"
C08 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\sources_cl1093\outputs\CHECK_SOURCES_01.txt | 19 | contains "utils_cython.c 1275641 bytes 2026-12-05T02:14:13+08:00"
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\receipts_cl1091\LEDGER_DIGESTS_CL1091.tsv | 16ab328cec8df519b368c20b6b36f01a37e011c78cbbaab01de2edcf23c3f712
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1092_readback06_final_01.txt | 59adb0c16ba9e57f9c83ad3ff3b3648471a15085f6c1d14bdfc9f0566f5ec988
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1092_readback07_final_01.txt | 3b5093e1ef0b0c4a468ceadf66a7211a5229ce19b13c5d517ecb9cd3dc2703a3
N01 | nocode | 统筹的裁定、范围与状态说明
N02 | nocode | 统筹本次核对的观察与未读清单，出处写在同一行
```
