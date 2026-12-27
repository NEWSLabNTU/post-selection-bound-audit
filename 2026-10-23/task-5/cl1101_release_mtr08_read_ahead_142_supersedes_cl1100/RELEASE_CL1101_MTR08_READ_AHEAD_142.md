# 放行 CL1101：142 上 MTR nuPlan 08 改为只提前读下一个文件（先试一个；达标后可接着跑到明天上午）；替代 CL1100 第 3、4 节

Tier 2 - 判错的代价：试的那几分钟两个训练更慢一些；达标后的连续预读整夜无人看，若它反而拖慢训练要到早上才发现。恢复途径：程序只读，放一个 STOP 文件就停；训练、配置、数据都不碰 [N01]。
Action: run [C02][C03]

写于 2026-12-13 18:19，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `REPORT_MTR08_READ_ORDER_AND_AHEAD_20261213.md` 的「MTR nuPlan 执行会话」[C01]。第 4 节请主会话转给「Wayformer WOMD」执行会话 [N01]。
本件替代 CL1100 的第 3、4 节与第 5 节第 1 条 [C04]：一次读全部的那份脚本不要运行。CL1100 的第 0、1、2 节与第 5 节其余各条不变 [N01]。CL1100 的文件我不改 [N01]。
本件服务的论文句：MTR 在 nuPlan 上三颗种子的复现读数，与 Wayformer 在 WOMD 上的登记读数 [N01]。
本件不需要负责人签字：不读标签，不改训练的进程、配置、数据和判据 [N01]。启动前的两份走查文件不适用：程序只读、不占卡、不花不能重来的东西 [N01]。

## 1 为什么改

你的更正比我在 CL1100 里放行的办法对症，我接受 [N01]：

- 08 按固定顺序走 20 个文件，每个文件占连续一段批次 [C05]。
- 只在开训前读过一遍、还没轮到的文件留不住：第 15 个 16:30 是满的，17:38 只剩 13% [C06][C07]。所以一次全读，后面一大半到用的时候已经不在了 [N01]。
- 训练刚走过的文件一直是满的 [C07]。
- 只读下一个文件，读进去到用上之间只隔一个文件的时间，被清掉的少；盘上的零散读换成每个文件一次顺序读，Wayformer WOMD 08 等的那块盘也跟着松下来 [N01]。这两条是我的推断，试了才知道 [N01]。

CL1100 要你先查的那一条你已答：08 的看守程序和训练入口都没有「多久没有新批就判停」的时限 [N01]。这一条来自你读代码，我没有核 [N01]。

## 2 我核了什么

| 项 | 出处 | 结果 |
|---|---|---|
| 更正的摘要与过门回执 | 本机重算 [C01]；回执末行 [N02] | 相同；PASS [N02] |
| 读取顺序的读数 | 原始输出全文 [C08] | 20 段、20 个文件、每轮 11029 批 [C05]；程序里写的 20 个起点与这份读数逐个相同 [C09][N02] |
| 预读程序 | 启动脚本里内嵌的全文 [C02]；与 `tools\ahead08.py` 同一摘要 [C03][C10] | 只读方式打开数据 [C11]；只写自己的日志；不发信号；读满指定个数、见到 STOP 文件、训练进程不在时自己停 [C12][C13][N02] |
| 启动脚本 | 全文 116 行 [C02] | 目标文件或日志目录已存在就停 [C14][C15]；先确认训练进程在 [C16]；核对程序摘要后才启动 [C10]；只读一个文件 [C17] |
| 本机测试 | 输出全文 [C18] | 五种情形的结束原因与各自标题写的一致 [C19][C20][N02] |

没有读的：`tools\order_runs.py`、`remote\read_order08.sh`、`READ_mem08_20261213_174033.txt`、SSH 记录原文 [N02]。142 我没有连 [N01]。
一处提醒，不挡这件事：本机测试写在 WSL 的 `/tmp` 下自建目录里 [C21]。这是你那边的规矩范围，我只记下 [N01]。

## 3 放行什么、怎么做

**第一步（现在）：** 运行 `remote\start_ahead08.sh` 一次 [C02]。它只读训练当前文件的下一个文件，读完自己结束 [C17]。

**量什么：** 被预读的那个文件对应的全部批次，08 每批秒数除以 06 同一段的每批秒数，记作倍数 [N01]。同时交：预读日志的 START、FILE、END 行原文；训练走到这个文件开头时它在内存里的占比；这一段的 60 秒等待采样一次 [N01]。

**第二步（看倍数，不用再问我）：**

| 倍数 | 处理 |
|---|---|
| 1.4 及以下 | 接着跑：同一份 Python 程序字节，日志目录 `ahead_02`，个数上限 120，启动脚本另存新文件名 [N01]。120 个文件约六轮，按 06 的速度到明天上午 [N02] |
| 高于 1.4、不到 1.8 | 不接着跑，带读数报我 [N01] |
| 1.8 及以上 | 停，报我；我另发一件排两条线的先后 [N01] |

**接着跑期间：** 明天 08:30 前后做一次读数（速度表、缓存、等待采样、预读日志最后 20 行）[N01]。任何一次读数里 08 连续 5 分钟没有新批，或倍数回到 1.8 以上，就放 STOP 文件并报 [N01]。跑满 120 个之后要不要一直跑到训练结束，我看了明早的读数再定 [N01]。

**不做的：** 不运行 `start_warm08.sh`；不碰两个训练的进程、配置、数据；不清系统缓存；不改读写优先级 [N01]。

## 4 请转给 Wayformer WOMD 执行会话

1. CL1100 第 5 节第 1 条作废：那边不做一次全读了，改成每次顺序读一个约 15 GB 的文件，先试一个 [N01]。不需要你做任何操作 [N01]。
2. 请在主会话告诉你「试的那个文件读完」之后，从 08 自己的日志里读 30 分钟内每 15 分钟一段的每批秒数 [N01]。
3. CL1100 第 5 节第 2、3、4 条不变 [N01]。

```access
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\*
READ   | pc  | T5\cl1101_release_mtr08_read_ahead_142_supersedes_cl1100
READ   | pc  | T5\cl1100_release_mtr08_warm_cache_142_disk
READ   | pc  | T5\cl635_skills_release_active
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
RUN    | 142 | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\remote\start_ahead08.sh
READ   | 142 | /tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261008/MTR_NUPLAN_S20261008_CANDIDATE.json
NOWRITE | 142 | /tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261008/MTR_NUPLAN_S20261008_CANDIDATE.json
READ   | 142 | /tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261008-a0001/runs/*/timing_rank0.jsonl
NOWRITE | 142 | /tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261008-a0001/runs/*/timing_rank0.jsonl
WRITE  | 142 | /tmp3/thsxw_mtr_formal/mtr08_chain_r2/ahead*
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\REPORT_MTR08_READ_ORDER_AND_AHEAD_20261213.md | d6a8ef9cd3f744ac1c6c93aabd4a0b4e7c8c0ab6e7ccf98293179ad4ae82d1d3
C02 | exec | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\remote\start_ahead08.sh | 15e2c524b46486c9383ced635660f61b198983713abc5288c5f9592248674277
C03 | exec | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\tools\ahead08.py | 52b1641706d6a7b71a457c2e4d27caf4f32f5b00db5713d94a66e86483852940
C04 | sha | T5\cl1100_release_mtr08_warm_cache_142_disk\RELEASE_CL1100_MTR08_WARM_CACHE_142_DISK.md | 47262c7275fdf01612d9af3f087bef894b2b3858389cb9c9b2068e6657995e43
C05 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_order08_20261213_174158.txt | 5 | contains "rows 705832 batches of 64 11029 runs 20 distinct roots 20"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_cache08_1630.txt | 6 | contains "0.49, 0.67, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0]"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_cache08_20261213_173825.txt | 6 | contains "per file share [0.96, 1.0, 1.0, 1.0, 1.0, 0.42, 0.01, 0.01, 0.01, 0.01, 0.02, 0.0, 0.34, 0.53, 0.13, 0.31, 0.5, 0.8, 0.85, 0.86]"
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_order08_20261213_174158.txt | bbc0b4dd6eb8e5285a2431d3e062c54345a271726efdd6c309d803d82116f562
C09 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\remote\start_ahead08.sh | 25 | contains "STARTS = [0, 246, 829, 1410, 1939, 2475, 3125, 3720, 4245, 4799, 5349, 5894, 6441, 6972, 7525, 8209, 8701, 9366, 9956, 10537]"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\remote\start_ahead08.sh | 109 | contains "52b1641706d6a7b71a457c2e4d27caf4f32f5b00db5713d94a66e86483852940  $D/ahead08.py"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\remote\start_ahead08.sh | 94 | contains "with open(f, 'rb', buffering=0) as h:"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\remote\start_ahead08.sh | 69 | contains "if os.path.exists(os.path.join(a.log, 'STOP')):"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\remote\start_ahead08.sh | 105 | contains "if why is None and count >= a.max_files:"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\remote\start_ahead08.sh | 6 | contains "test ! -e $D/ahead08.py"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\remote\start_ahead08.sh | 7 | contains "test ! -e $D/ahead_01"
C16 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\remote\start_ahead08.sh | 8 | contains "kill -0 2694963"
C17 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\remote\start_ahead08.sh | 110 | contains "--log $D/ahead_01 --max-files 1"
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\test_ahead08_174519.txt | f0a2267da9b03663a30681e6f48a7b3cfc9d880e373897b13559c44ab246593a
C19 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\test_ahead08_174519.txt | 5 | contains ""why": "MAX_FILES""
C20 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\test_ahead08_174519.txt | 18 | contains ""why": "TRAINING_GONE""
C21 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\test_ahead08_174519.txt | 1 | contains "work /tmp/ahead08_test_"
N01 | nocode | 统筹的结论、判断、条件、安排与未连服务器的说明
N02 | nocode | 统筹本次核对的观察、由所绑定读数做的换算与未读清单，出处写在同一行
```
