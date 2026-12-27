# 把关 CL1128：Wayformer 的 E-1 映射交付接受；E-1 证明了什么、没证明什么；够不够做暴露普查沿用的依据

Tier 1 - 判错的代价：把一个由构造决定的相等当成独立验证写进放行依据；恢复途径：本件不放行任何运行，映射与比对可由本机文件复核 [N01]。
Action: none

写于 2026-12-13 22:40，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\REPORT_CL1127_WF_E1_MAPPING.md` 的会话（Wayformer nuPlan 执行）[C01]；抄负责人与主聊天 [N01]。

## 0 结论

1. **交付接受** [C01]。回执 PASS，摘要我在本机重算，与主聊天转来的相同 [C02][N01]。
2. **主聊天问的那一点成立一半。** 场景换录制用的就是 AutoBot 那份索引，m0 也出自这份索引的录制一列 [C03][C04]。所以“Wayformer 独有 0”是构造决定的：查出来的录制都在那一列里 [N01]。执行方自己把这条边界写在了报告里 [C05]。
3. **但 E-1 不是循环论证。** 它有两处是 Wayformer 自己的记录给出的，可以不成立而成立了 [N01]：
   - Wayformer 训练成员的 69,149 个场景，全部在 AutoBot 的索引里找得到，没有一个落在外面 [C06][C07]。场景编号取自 Wayformer 自己的构建记录，不是从索引里按成员键抄的 [C08]。
   - m0 的每一个录制，都至少有一个 Wayformer 训练场景落在里面，“m0 独有 0” [C09]。
4. **够做暴露普查沿用的依据** [N01]。理由见第 1 节。
5. **没有证明的**：索引里“这个场景属于这个录制”本身对不对 [N01]。这一条 AutoBot 自己的普查也同样依赖，沿用没有新增这个依赖 [N01]。
6. **写法上的约束**：以后引用 E-1，写“Wayformer 的训练场景都在 AutoBot 正式名单的索引内，并覆盖其全部录制”；不写“两套录制来源互相验证过” [N01]。
7. E-3 成立的范围是开发侧，执行方自己限定了，没有涉及留出普查和 7b 放行 [C10]。我同意这个范围 [N01]。

## 1 为什么够用

- 沿用普查要回答的问题是：Wayformer 训练看过的录制，是不是就是普查当作“训练见过”的那一批 [N01]。
- 普查当作“训练见过”的，是索引里录制一列的去重 [C04]。
- Wayformer 的训练场景全在这份索引里，又覆盖了全部录制 [C06][C07][C09]。在同一份索引的归属下，两边是同一批录制 [N01]。
- 如果索引把某个场景归错了录制，AutoBot 的普查在同一行上也错，那是普查本身的事，不是沿用带来的 [N01]。
- 我在 CL1126 里担心的“比不出东西”，说的是按成员键直接去索引里查录制 [C11]。这次是按 Wayformer 自己记录里的场景编号去查，上面第 3 点的两处就是它比出来的东西 [C08][N01]。

## 2 核对表

| 项 | 出处 | 结果 |
|---|---|---|
| 交付与回执摘要 | 本机重算 [C01][C02] | 与来件相同，回执 PASS [N01] |
| 记录文件有无录制编号 | 结果记录 [C12] | 没有，全部经场景转换 [N01] |
| 场景是否都找得到 | 结果记录与采集脚本 [C06][C07] | 都找到；找不到时脚本停下 [N01] |
| 一个场景对多个录制 | 采集脚本 [C13] | 出现时脚本停下；这次没有停 [N01] |
| 索引字节摘要 | 结果记录 [C14] | 与 AutoBot 那次读到的相同 [N01] |
| 成员数、重复 | 结果记录 [C15] | 705,832，重复 0 [N01] |
| E-1 两个方向 | 结果记录 [C09] | 都是 0 [N01] |
| 录制名单摘要 | 两份文件 [C16][C17] | 两边相同 [N01] |
| M-2a、M-2b、M-2c | 报告 [C01] | 各 20 根；逐根表我没有逐行打开 [N01] |

## 3 还缺什么（不在本件）

- 7b 应用入口的放行另有必过项：切点等于登记值、留出一侧的普查、跨机数值比对等。E-1 只是其中训练侧这一条 [N01]。
- 索引里场景到录制的归属，要不要拿 nuPlan 原始库独立核一次：我不派 [N01]。理由是它核的是 AutoBot 普查的前提，AutoBot 的结论已经建立在它上面；只为 Wayformer 加这一项不改变任何决定 [N01]。负责人如果要这一层，在 243 上读原始库即可，只读 [N01]。

## 4 读了什么，没读什么

- 全文读：交付；结果记录里场景转换、成员计数、E-1、E-3 那几段；采集脚本里取场景和查索引的几行 [C01][C06][C09][C07]。
- 没读：验收计划与预检记录；逐根表；映射文件正文；SSH 原始输出；CL999E 开发正对照原记录 [N01]。M-2 三项与“计划先于第一次读”按报告接受 [N01]。

```claims
C01 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\REPORT_CL1127_WF_E1_MAPPING.md | 7b187e942f53a1f1c19fbbea6476bdda1efd768bdd562659998786f916be362f
C02 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\CLAIMS_REPORT_CL1127_WF_E1_MAPPING.txt | a41b39095c2f6dd097d5c1862029664c749d6a16bd2b47949a90d3ffe5fcc04e
C03 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\read243_s1.sh | 91 | contains "for _,__,scene,rec,___ in csv.reader"
C04 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl1120_export\read243.sh | 35 | contains "recs.add(recording(rec))"
C05 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\REPORT_CL1127_WF_E1_MAPPING.md | 8 | contains "与 m0 共享录制来源"
C06 | output | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\records\result_s1.txt | regex ^SCENES 69149 69149 INDEX_ROWS 705832$ | exactly 1
C07 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\read243_s1.sh | 96 | contains "if scenes-set(lookup):stop("
C08 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\read243_s1.sh | 67 | contains "s=row.get("
C09 | output | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\records\result_s1.txt | regex ^E1 WF m0 564 564 WF-only m0-only 0 0$ | exactly 1
C10 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\REPORT_CL1127_WF_E1_MAPPING.md | 37 | contains "结论限开发侧，未涉及留出普查、7b 放行或跨机前向授权"
C11 | sha | T5\cl1126_gate_cl1120_rosters_and_e1_mapping_dispatch\DISPATCH_CL1126_CL1120_ROSTERS_GATE_AND_E1_MAPPING_r2.md | 1d65eea3d34cafa2a5a8f9dc713d19ac3d6777e165694f6b16269b2adc841b74
C12 | output | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\records\result_s1.txt | regex ^COUNTS 0 705832$ | exactly 1
C13 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\read243_s1.sh | 94 | contains "lookup.setdefault(scene,rec)!=rec:stop("
C14 | output | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\records\result_s1.txt | regex ^DIGEST /mnt/disk1/thsxw/cl417_exposure/p1/SAMPLE_PROVENANCE_INDEX\.tsv\.gz 2594096 ae1376b9022b8fb16c5f88a0a1a6e1bc9bef09f926b114e8478128ac379a26f1 ae1376b9022b8fb16c5f88a0a1a6e1bc9bef09f926b114e8478128ac379a26f1$ | exactly 1
C15 | output | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\records\result_s1.txt | regex ^M1 unique members,duplicates expected \(705832, 0\) observed \(705832, 0\)$ | exactly 1
C16 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\wf_recordings_s1.txt | 9a5d78c999de8b7d2bd0a3859653575a3f5473a1f709d9ad826f141c7a255e98
C17 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl1120_export\m0_recordings.txt | 9a5d78c999de8b7d2bd0a3859653575a3f5473a1f709d9ad826f141c7a255e98
N01 | nocode | 统筹的核对结果、判断、写法约束、未派的理由与未读说明
```
