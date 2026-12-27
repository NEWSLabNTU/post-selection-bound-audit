# 把关与派发 CL1126：CL1120 两份名单交付接受（开发窗两边相同，训练录制没核成）；E-1 缺的映射由 Wayformer 线从它自己的训练 H5 产物记录里取（243，只读）；CL1116 做到第 1 步，243 分担仍不放行

Tier 1 - 判错的代价：拿一份来自别的模型的映射去比，E-1 变成自己比自己，暴露普查在没有核实的名单上被沿用；恢复途径：本件全是只读和 PC 上的比对，可以重做 [N01]。
Action: read-only

写于 2026-12-13 22:20，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：
- 第 2 节的派发：交付 `T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1120_rosters\REPORT_CL1120_WF_AC.md` 的会话（Wayformer nuPlan 执行）[C01]。
- 抄：交付 `T5\cl999_heldout_protected_build_prep\exec_build\cl1120_export\REPORT_CL1120_B_r2.md` 的会话（AutoBot 留出线），没有新任务 [C03]；负责人与主聊天 [N01]。

本件取代同目录未交出的首稿 DISPATCH_CL1126_CL1120_ROSTERS_GATE_AND_E1_MAPPING.md（提交门因标注拒绝：只读动作下不认 plan 声明；回执保留；实质与判据未改）[N01]。

转发即可执行。本件不含读真值、读留出或确认名单、停任何进程、在服务器上写任何东西的授权 [N01]。

## 0 结论

1. **两份交付都接受** [C01][C03]。回执都是 PASS，摘要我在本机重算，与主聊天转来的相同 [C02][C04][N01]。
2. **E-2 通过**：两边开发窗键各自无重复，两个方向的差集都是 0，两份文件摘要相同 [C05][C06][C07]。
3. **E-1 没有核成，执行方没有拿别的东西代填，这是对的** [C08]。三颗的训练成员数核实了，三颗成员相同、次序不同 [C09][C01]。缺的是成员到录制编号的对应，f20 的成员键里没有录制编号 [C10][C19]。
4. **E-3 没有沿用，没有重跑** [C08]。
5. **映射由谁出：Wayformer 线自己，243，只读，CPU** [N01]。来源是它的训练 H5 每个产物目录里的逐条记录文件，不是 AutoBot 的索引，理由见第 1 节 [C11]。
6. **不推迟盲拟合放行包**（12-14 18:00）[N01]。E-1 管的是暴露普查能不能沿用，那是 7b 应用入口的依据 [C12]；盲拟合用的是开发窗，开发窗这一侧已经核成 [C05]。E-1 要在应用入口放行之前补上 [N01]。
7. **CL1116 有交付，做到第 1 步（只读事实表），第 2 步没有进** [C13][C14]。跨机数值没有比过，**243 分担仍不放行** [N01]。细节见第 3 节。

## 1 为什么映射要从 Wayformer 自己的产物取

- m0 的 564 个录制，是 AutoBot 那份索引里录制一列的去重 [C15][C16]。如果 Wayformer 成员的录制也从同一份索引查，E-1 两边就出自同一列，比不出东西 [N01]。
- Wayformer 的训练 H5 是另外构建的，每个产物目录里有自己的逐条记录文件 [C11]。构建时和 AutoBot 同一批逐项对过键、次序和记录对 [C17]。所以它自己的记录是独立的一份，拿它和 m0 比才有信息 [N01]。
- 那个记录文件里有没有录制编号这一栏，我没有看过文件，不知道 [N01]。有的情形和没有的情形都写在第 2 节 [N01]。

## 2 派发（Wayformer 线）：取映射，补 E-1

**读什么**（243，只读，nice 19）：20 个训练根的产物目录里的 `provenance.jsonl` [C11]。目录的写法以 CL447 终报为准，样子是 `/mnt/disk1/thsxw/cl447_wayformer_h5/h5/<根名>/` [C18]。根名用 f20 里的 20 个 [C09]。

我写性质，检查脚本和验收计划由你写，计划摘要在第一次读之前记下 [N01]。

| 编号 | 性质 | 护的是什么 | 检查在哪种改动下报出 |
|---|---|---|---|
| M-1 | 映射覆盖 CL1120 已核实的全部训练成员，每个成员对到一个录制编号 [N01] | 漏掉的成员不会悄悄不参加比对 [N01] | 去掉一个成员时检查报缺 [N01] |
| M-2 | 每个根的记录文件，和 f20 里那个根绑的是同一个产物 [N01] | 映射追得到 f20，不是另一次构建的 [N01] | 把一个根的产物摘要换掉时检查报不符 [N01] |
| M-3 | 映射里不带任何标签量，落到 PC 的是成员键和录制编号两栏 [N01] | 不把训练标签带出服务器 [N01] | 多带一栏时检查报出 [N01] |

- M-2 用 CL447 已有回执里记的 `0.h5` 摘要去对 f20 的 `artifact_sha256`，**不要重算 `0.h5`**：那是 20 个几十 GB 的文件，盘是别人也在用的 [N01]。
- 记录文件里**有**录制编号：照 M-1 到 M-3 取，然后在 PC 上做 E-1（训练录制集合与 m0 两个方向的差集）和 E-3，判据照 CL1025 第 3 节不变 [C20]。三颗成员相同，一份录制名单即可，交付里写明这一点的依据 [C09]。
- 记录文件里**没有**录制编号、只有场景一级的标识：可以再读 AutoBot 那份索引，用它的场景和录制两栏把场景换成录制 [C15][C21]。这时 E-1 的结论要写明它靠的是构建时那次逐项核对，不是独立的两份 [C17]。
- 两种都不成（文件不在 243 上、栏位对不上）：报文件在不在、有哪些栏名、一条样例，停下。**不要去 142 找，不要重建** [N01]。
- 243 的卡上现在有别人的任务，这件事不用卡 [C22]。

**交付**：映射文件的行数、无重复、SHA-256；E-1 两个方向的差集大小；E-3 的结论；读了哪些路径 [N01]。差集非空照报，停下 [N01]。

共同的照 CL1120 第 4 节：交付附 claims 块并过 commit_gate；标注类拒绝是工程问题，补标签重过，保留被拒回执；MISMATCH 仍停。工程问题自己修了接着做，逐次列出。检查纪律 v4 照旧 [C23][C24]。允许子代理，代理的结论要由保存的脚本重新推出 [N01]。

## 3 CL1116（跨机前向比对）做到哪一步

- 有交付，一份第 1 步的只读事实表，回执 PASS [C13][C25]。主聊天没见到，是因为它在 22:16 才落盘，这是按文件时间说的 [N01]。
- **它查出一件我不知道的事：三颗开发集正式账本是在 142 的 GPU0 MIG 上产的，不是 241；241 上的是复制件** [C26]。我的 CL1116 把 142 整个列为不碰，写的时候没有读账本的生产记录，派发里自己注明了没读 [N01]。这一条改变“以哪台为基准”，比对的参照是账本本身，这一点不变 [N01]。
- 243 当时：卡上有 NDPNet 08 和另一个账户的任务，执行方没有进第 2 步 [C14]。登记的两个候选解释器路径在 243 上都不存在，Wayformer 环境有没有，没有验 [C27]。
- 所以：跨机数值没有比，**243、133、139 分担 Wayformer nuPlan 前向都不放行** [N01]。
- 我欠的：留出前向原定在哪台机器上跑，我没有查。如果不是 142 的那块 MIG，那一台也要过同样的比对。12-14 12:00 前查完，写进 CL1116 的补充 [N01]。

## 4 核对表

| 项 | 出处 | 结果 |
|---|---|---|
| 两份交付与回执的摘要 | 本机重算 [C01][C02][C03][C04] | 四个都与来件相同 [N01] |
| 开发窗两边差集 | 比对记录 [C05] | 两个方向都是 0 [N01] |
| 负例做了没有 | 比对记录 [C28] | 删一窗检出缺项 [N01] |
| m0 录制数与重复 | 核对记录 [C16] | 564 个，重复 0 [N01] |
| 训练成员总数 | 身份记录 [C09] | 705,832，互异 [N01] |
| E-1 的状态 | 覆盖记录 [C08] | 未知，E-3 不沿用 [N01] |
| AutoBot 首稿被退 | 报告与留存回执 [C03][C29] | 标注缺失，补标签重交，数据与判据未变；工程问题 [N01] |
| Wayformer 线一处自修 | 报告 [C01] | Windows 改写 Linux 路径分隔符，原检查保留；工程问题 [N01] |
| 计划先于第一次读 | 两份报告 [C01][C03] | 按报告与文件时间接受，原始记录我没有逐份打开 [N01] |

## 5 读了什么，没读什么

- 全文读：两份交付；CL1116 第 1 步报告；AutoBot 的核对记录；Wayformer 的比对记录；覆盖记录的头尾；身份记录里成员计数那几行 [C01][C03][C13][C16][C05][C08][C09]。
- 没读：两边的采集脚本与验收计划全文；两份 SSH 原始输出；CL447 终报除被引那几行以外的部分；243 上的任何文件 [N01]。所以第 2 节的目录写法是照 CL447 终报抄的，记录文件的栏位我没有写 [N01]。

```access
READ   | pc  | T5\cl1126_gate_cl1120_rosters_and_e1_mapping_dispatch
READ   | pc  | T5\cl1120_dispatch_wf_census_rosters_142_and_autobot_export
READ   | pc  | T5\cl1025_wf_nuplan_postfit_three_segments
READ   | pc  | T5\cl447_wayformer_train_h5_build
READ   | pc  | T5\cl471_wayformer_training
READ   | pc  | T5\cl999_heldout_protected_build_prep\exec_build\cl1120_export
READ   | pc  | T5\cl635_skills_release_active
READ   | pc  | T5\wayformer_posttraining_ports
WRITE  | pc  | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\*
READ   | 243 | /mnt/disk1/thsxw/cl447_wayformer_h5/h5/*/provenance.jsonl
READ   | 243 | /mnt/disk1/thsxw/cl417_exposure/p1/SAMPLE_PROVENANCE_INDEX.tsv.gz
FORBID | 142 | *
FORBID | 118 | *
```

```claims
C01 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1120_rosters\REPORT_CL1120_WF_AC.md | 9eacb55777c42f92d7b3e2ae2208a3394f757e33d2708cb5b97013fd2673dc91
C02 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1120_rosters\CLAIMS_REPORT_CL1120_WF_AC.txt | ad9f15755f4411ae91f36341cac441f3b1e5d14a0048e38722380b13d898e60e
C03 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl1120_export\REPORT_CL1120_B_r2.md | 92c1c4f04737ed28085a676a1381a27799d9cd167870e4af09c5315c1e8cb17d
C04 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl1120_export\CLAIMS_REPORT_CL1120_B_r2.txt | 7130dd399e9c0aa192e09ef131a616da07e13bfefb81f5a11db8bb2a81d756cb
C05 | output | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1120_rosters\records\e2.txt | regex ^expected 0 0 observed WF-only AB-only 0 0$ | exactly 1
C06 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1120_rosters\wf_dev.txt | 0841ebaa09cfebcb24c44e4cc3ab297cf9154f0919498f2c3362849a79f1e703
C07 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl1120_export\dev_window_keys.txt | 0841ebaa09cfebcb24c44e4cc3ab297cf9154f0919498f2c3362849a79f1e703
C08 | output | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1120_rosters\records\coverage.txt | regex ^E1 unknown \(no WF recording mapping\), E2 True E3 eligible False$ | exactly 1
C09 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1120_rosters\records\identity_r2.txt | 41 | contains "unique expected 705832 observed 705832"
C10 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1120_rosters\REPORT_CL1120_WF_AC.md | 37 | contains "按 (root_id, record_key) 给出 recording_id"
C11 | line | T5\cl447_wayformer_train_h5_build\REPORT_CL447_FINAL20_20261123_1255.md | 259 | contains "provenance.jsonl"
C12 | line | T5\cl1120_dispatch_wf_census_rosters_142_and_autobot_export\DISPATCH_CL1120_WF_CENSUS_ROSTERS_142_AND_AUTOBOT_EXPORT.md | 3 | contains "沿用暴露普查，7b 的一项依据不成立"
C13 | sha | T5\wayformer_posttraining_ports\policy31\cl1116_xhost\REPORT_CL1116_STEP1_READONLY_A01.md | f63a74ade02e37f36725d495f9c9e66f7b6c35ba640fcf42e59700c025be09c0
C14 | line | T5\wayformer_posttraining_ports\policy31\cl1116_xhost\REPORT_CL1116_STEP1_READONLY_A01.md | 22 | contains "不进入第 2 步的 243 GPU 核对"
C15 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl1120_export\read243.sh | 34 | contains "for root, sample, scene, rec, day in csv.reader"
C16 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl1120_export\records\verification.txt | 16 | contains "m0_recordings.txt rows 564 duplicates 0 sorted yes LF"
C17 | line | T5\cl447_wayformer_train_h5_build\REPORT_CL447_FINAL20_20261123_1255.md | 563 | contains "R5 cross-check against AutoBot's same batch: keys, order, training-order keys, provenance pairs, values"
C18 | line | T5\cl447_wayformer_train_h5_build\REPORT_CL447_FINAL20_20261123_1255.md | 977 | contains "/mnt/disk1/thsxw/cl447_wayformer_h5/h5/train-s02-batch-0001-wayformer-full-a2/0.h5"
C19 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1120_rosters\REPORT_CL1120_WF_AC.md | 20 | contains "record_key 形式如 train-s02-batch-0001_sample-0-0-0"
C20 | sha | T5\cl1025_wf_nuplan_postfit_three_segments\DISPATCH_CL1025_WF_NUPLAN_POSTFIT_THREE_SEGMENTS_r3.md | 577b4dafa1c35afbce2eb15d574a911110282874213884499750a79d3dfc90f8
C21 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl1120_export\records\verification.txt | 10 | contains "INPUT /mnt/disk1/thsxw/cl417_exposure/p1/SAMPLE_PROVENANCE_INDEX.tsv.gz expected ae1376b9022b8fb16c5f88a0a1a6e1bc9bef09f926b114e8478128ac379a26f1"
C22 | line | T5\wayformer_posttraining_ports\policy31\cl1116_xhost\REPORT_CL1116_STEP1_READONLY_A01.md | 22 | contains "计算进程有本线 NDPNet 08"
C23 | sha | T5\cl1120_dispatch_wf_census_rosters_142_and_autobot_export\DISPATCH_CL1120_WF_CENSUS_ROSTERS_142_AND_AUTOBOT_EXPORT.md | b4692d7d7fe0002292f0bb9ae9c5ce32bf091e61db524294faee8a2c7defa97c
C24 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C25 | output | T5\wayformer_posttraining_ports\policy31\cl1116_xhost\CLAIMS_REPORT_CL1116_STEP1_READONLY_A01.txt | regex ^RESULT: PASS$ | exactly 1
C26 | line | T5\wayformer_posttraining_ports\policy31\cl1116_xhost\REPORT_CL1116_STEP1_READONLY_A01.md | 8 | contains "原生产均为 142 的 GPU0 MIG"
C27 | line | T5\wayformer_posttraining_ports\policy31\cl1116_xhost\REPORT_CL1116_STEP1_READONLY_A01.md | 24 | contains "登记的两个候选解释器路径均不存在"
C28 | output | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1120_rosters\records\e2.txt | regex ^E2 remove expected \(\['rec01.2.ego'\], \[\]\) observed \(\['rec01.2.ego'\], \[\]\)$ | exactly 1
C29 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl1120_export\CLAIMS_REPORT_CL1120_B.txt | b23fdae977ae0fa7eca92528870378ddb72933f6e6715d4a9294a04a4720b8f3
N01 | nocode | 统筹的核对结果、决定、要求、范围、欠账与未读说明
```
