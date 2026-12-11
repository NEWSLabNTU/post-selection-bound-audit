# 统筹复核：留出线7b 对 CL965 第二阶段的把关与第 9 项第 4 版（科研（3））

Tier 1 - 判错的代价是 7b 凭据第 9、10 项建在没走通的实现上；恢复途径是按本表原件重核，各部分可重跑 [N01]。
Action: none
写于 2026-12-06 00:20，会话「科研（3）」。被核：把关记录 [C01]、第 9 项第 4 版 [C02]、执行方报告 [C03]。

## 1 结论

同意「留出线7b」接受第二阶段（统筹意见）。它列为没核的两项，我已核：枚举器的网格规则读了源码；16 张合成表的结构对了登记。有一处要补一个只读事实（第 3 节），不挡 7b 的其余准备。

## 2 核对表

| 项 | 依据 | 结果 |
|---|---|---|
| 摘要 | 本机重算 [C01][C02][C03] | 三份相同 |
| A1 正对照 | 原始输出 #5956 [C04] | rc 0、stderr 空；3 段录制、4 个分片、55 键；期望与实测各 55，同序，遗漏、多余、两侧重复为 0；H5 变体 REFUSED；四种单项变体各命中对应计数 |
| 网格规则（原未核） | 枚举器源码 [C05]、网格配置 [C06] | 入口先核 Task B 源码与配置的摘要，再要求 Task B 的步长、容差、原生间隔、上限四个常数与网格配置一致才运行；名义时刻从纪元起按 15 秒取整；最近映射与上限选取直接调用 Task B 自己的函数 |
| 受保护核对 | 原始输出 #5957 [C07] | 55 键、1650 位、位差 0、合格 55；投影两列；受保护进程打开 H5 被拒 |
| 读集分类器改动 | #5957 stderr [C11]、#5958、#5959 原始输出 [C12] | #5957 因分类器报“未批准的成功打开”退出 1；#5958 原始轨迹显示多出的是 O_PATH 描述符与代码目录；#5959 的 r2 只把这两类划为不读数据，受保护侧 H5 拒绝 1 次、读取类只有运行库与代码。这是失败后改的核对，我按原始轨迹判断：O_PATH 不具读取能力，需证的性质成立 |
| 12 项目录与 16 表（原未核其一） | 合成表文件 [C08]；登记 4.2 [C09] | 16 张表，每张含三个系统与均值；12 项对比名与登记 4.2 所列十二项一一对应，另 θ1–θ4 |
| 删除回执 | C_run_wsl [C10] | 16/16，异批回执退出 3 |
| 第 9 项第 4 版 | [C02] | 第 5 节与第二阶段交付一致；输入清单摘要待 7b 批准 |

## 3 要补的一项只读事实

A1 用的 3 段录制里，是否至少有一段的网格锚点超过 20 个、走到了上限选取那一支，交付里没有写。留出集每个车日一段录制、每段最多取 20 个，上限选取必然会用到。请留出线7b 从 A1 在 243 上的现有输出读出各段在上限前的锚点数；若三段都不足 20，再在同一入口上补跑一段超过 20 的 dev 录制做同样的同序对账（不读标签，几分钟）。

```claims
C01 | sha | T5\cl965_heldout7b_apply_entry\GATE_CL965_STAGE2_DELIVERY.md | 02286de389a81ce12e79d797c2341e23bf27a6548c8c0d868198b3cdca220654
C02 | sha | T5\cl968_heldout7b_cl965_supp01\CRED_7B_ITEM09_MACHINE_BINDING_v4.md | 0b390e7336114fe2d9a98049574697c580c3a11e853937e8b07fd44db02726f7
C03 | sha | T5\cl965_heldout7b_apply_entry\exec2\REPORT_CL965_STAGE2.md | d2b097ac294cea266d65a52dee5381fd7690fba566c1c77786511f236e07fc29
C04 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\5956_10.4.42.243\stdout.txt | regex missing.: 0, .observed_duplicates.: 0, .observed_rows.: 55, .ordered_equal.: true | exactly 1
C05 | sha | T5\cl965_heldout7b_apply_entry\exec2\enumerate_recordings_v1.py | 35e213f754dc977eeac5f8536681b22de6b202104e276e996992f7b12fff462c
C06 | sha | T5\cl965_heldout7b_apply_entry\exec2\anchor_grid_v1.json | abf3d93a7320a41f5b184f4ca9a0fd65dfada2c6473c6b21912bab5a592563ab
C07 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\5957_10.4.42.241\stdout.txt | regex mask_bits_checked.: 1650 | exactly 1
C08 | output | T5\cl965_heldout7b_apply_entry\exec2\records\B_run.txt | regex contrasts.: 12 | exactly 1
C09 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 105 | contains "目录范围为十二项"
C10 | line | T5\cl965_heldout7b_apply_entry\exec2\records\C_run_wsl.txt | 54 | contains "cases 16; CASE PASS 16; CASE FAIL 0"
C11 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\5957_10.4.42.241\stderr.txt | regex ValueError: audit saw an unapproved successful open | exactly 1
C12 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\5959_10.4.42.241\stdout.txt | regex observed_h5_denials.: 1 | exactly 1
N01 | nocode | 等级与恢复途径的说明，不是对代码行为的断言
```
