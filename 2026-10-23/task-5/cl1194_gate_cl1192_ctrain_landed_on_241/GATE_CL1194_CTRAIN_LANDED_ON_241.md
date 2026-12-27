# 把关 CL1194：六张 C-train 表已到 241，收下；读取线可以签收

Tier 0 - 判错的代价：读取线绑到坏文件，读之前的摘要核对会拦住；恢复途径：118 原件还在，重搬一次 [N01]。
Action: none

写于 2026-12-14 15:33，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
对象：「NDPNet和DenseTNT训练准备（2）」的交付 [C01]。收件：同一会话，以及 WOMD 读取线的会话 [N01]。

**结论：收下，没有要改的，也没有新派工 [N01]。**

## 1 逐项核对

| 项 | 出处 | 结果 |
|---|---|---|
| 18 个文件从 118 到网盘、再到 241，大小和摘要 | 两台的原始输出，我的脚本逐个对清单 [C02][C16] | 全部相同 |
| 241 上落完后又重读一遍 | 同上 [C03] | 全部相同 |
| 到站标记里的清单和摘要 | 同上 [C04] | 与落点一致 |
| 发出去的脚本就是交付绑定的那两份 | 连接记录里的脚本摘要 [C05] | 一致 |
| 脚本里嵌的程序和电脑上的一致，没有删除、移动、杀进程的命令 | 解开两份脚本 [C06][C07] | 通过 |
| 搬运程序先过反例再搬真文件 | 两台各 6 条 [C08][C09] | 都对 |
| 只读；没有打印表里的数值 | 落点列表 [C10]；程序和输出我读过全文 [N01] | 通过 |
| 118 全窗核对用 r7 起跑 | 起跑记录 [C11] | 144 片，8 个进程 |
| 118 零幅 N2 挂上 | 记录 [C12] | 处理器上 86 行逐位相同，在等主账本 |

## 2 给读取线的话

- 训练表的位置：241 的 `/home/thsxw/womd_recv_v1/ctrain/`，到站标记 `LANDED_CL1192.json` [C13]。
- 签收时按清单 [C14] 再核一遍 18 个摘要，就可以填进收件清单的训练表那一行 [N01]。
- 这里只有 DenseTNT 和 NDPNet 的表。别的模型的表不在这里，归各自的线 [N01]。

## 3 交付里另外两点

1. 96 片时最大的单个库约 0.51 GiB，上限是 1 GiB [C15]。这是推算的，等正幅包里的实测 [N01]。
2. 网盘 12 小时不回来时怎么办，执行方说已补上、测试在跑 [N01]。我还没看到代码，等正幅包到了再核 [N01]。

## 4 我读了什么

- 全文：交付、验收计划、首次运行前记的摘要、搬运程序和它调用的拷贝程序、反例程序、两份脚本、两台的原始输出、第一次连接失败的输出 [N01]。
- 没读：正幅包的新代码，还没交付 [N01]。
- 服务器现场没有另外连接核实，依据是连接记录 [N01]。

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1192_ctrain_relay\DELIVERY_CL1192_CTRAIN_ON_241_20261214.md | 12a4f8b1cfff921c27d001044e8be807adb8c17d24c4debcf5f2202ce8fd13d3
C02 | output | T5\cl1194_gate_cl1192_ctrain_landed_on_241\CHECK_CL1194.txt | regex ^OK +\S+ digests equal the list | exactly 2
C16 | output | T5\cl1194_gate_cl1192_ctrain_landed_on_241\CHECK_CL1194.txt | regex ^OK +sizes on the share and on 241 equal | exactly 1
C03 | output | T5\cl1194_gate_cl1192_ctrain_landed_on_241\CHECK_CL1194.txt | regex ^OK +241 second read equals the list | exactly 1
C04 | output | T5\cl1194_gate_cl1192_ctrain_landed_on_241\CHECK_CL1194.txt | regex ^OK +mark  | exactly 2
C05 | output | T5\cl1194_gate_cl1192_ctrain_landed_on_241\CHECK_CL1194.txt | regex ^OK +\S+ is the script that was sent | exactly 2
C06 | output | T5\cl1194_gate_cl1192_ctrain_landed_on_241\CHECK_CL1194.txt | regex ^OK +\S+ bundle code equals the PC copy | exactly 2
C07 | output | T5\cl1194_gate_cl1192_ctrain_landed_on_241\CHECK_CL1194.txt | regex ^OK +\S+ risky commands . observed \[\] | exactly 2
C08 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1192_ctrain_relay_01 | regex ^PASS  | exactly 6
C09 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\8358_10.4.42.241\stdout.txt | regex ^PASS  | exactly 6
C10 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\8358_10.4.42.241\stdout.txt | regex ^-r--r--r-- .* [CR]\w+_2026100[678] | exactly 18
C11 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_checks03_start | regex ^2026-12-14T15:19:15\+0800 JOB_START .* shards 144 to do 144 workers 8  | exactly 1
C12 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1193_state_after_arm | regex ^2026-12-14T15:20:48\+08:00 SHARD_RC dry_\S+ rc=0 .*.equal_rows.: 86 | exactly 1
C13 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\8358_10.4.42.241\stdout.txt | regex FINAL /home/thsxw/womd_recv_v1/ctrain/LANDED_CL1192\.json 32707aea3b8dc609e8db03bb6f33a943197e0edc8043a3c5ecdeb9d679d14e97 files 18$ | exactly 1
C14 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\final\TABLE_DIGESTS_01.txt | 674fc0c1ee5e0ebdfd77f055a8e56f04be7253f8a651421fa979a7829e08cbe7
C15 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\outputs\LARGEST_96_01.txt | regex largest single database 0\.51 GiB of 1 GiB$ | exactly 1
N01 | nocode | 统筹的判断、范围和阅读记录；如实列出
```
