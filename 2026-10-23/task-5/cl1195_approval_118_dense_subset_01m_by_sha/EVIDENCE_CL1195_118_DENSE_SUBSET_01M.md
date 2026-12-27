# 证据清单 CL1195：118 上 DenseTNT 正幅 0.1 m 子集跑完以后还要用到的东西

Tier 2 - 判错的代价：跑完才发现缺一样登记要的记录，要重跑，最多约 44 小时；恢复途径：不读标签，可重做 [N01]。
Action: none

写于 2026-12-14 16:09，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

| 谁要用 | 证据 | 谁写、什么条件下 | 只在何时拿得到 | 谁来比 | 状态 |
|---|---|---|---|---|---|
| 登记：正幅预测在读真值之前封存并取摘要 [C01] | 每个结果库的摘要，和每颗一份总清单的摘要 | 存放程序回读相同后写；合计程序再读一遍写总清单 [C02][C03] | 文件在网盘上就拿得到 | 合计程序；读真值之前再封一次 | 由运行保留。正式封存另做 [N01] |
| 登记：P、T、U、K 在读真值之前全部通过 [C04] | 全窗核对的记录 | 另一个作业，只用处理器，已在跑 [C05] | 随时可重做 | 核对程序自己 | 不由本作业产生；**读真值之前必须全齐** [N01] |
| 登记的随机流、次序、幅度 [C06][C07] | 每条臂落盘的对象号和逐帧位移 | 入口 r7，每个键一行 | 前向那一刻 | `check_pos.py` 另写一遍随机流，从原始场景重算，逐个相等 [C08] | 由运行保留 |
| 打分 | 前 30 帧坐标、六个分数、首选 | 入口 r7 的结果表 | 前向那一刻 | `check_pos.py` 核长度、有限、首选 [C09] | 由运行保留 |
| 论文披露：用的哪个入口、哪份权重 | 入口、权重、窗口表的摘要 | 每个库的说明表；每片的记录 | 运行时 | `check_pos.py` 身份一项 [C10] | 由运行保留 |
| 基准是哪一个 | `main118` 或 `reader133` | 每片的记录 [C11] | 写 `BASELINE` 以后 | 合计程序要求一颗只有一个基准 [C12] | 由运行保留。不影响前向 [N01] |
| 同一台机器上结果能重现 | 两窗四个库的逐行摘要 | 每张卡开头走一遍 | 起跑时 | 和批准的试跑比 [C13] | 由运行保留 |
| 第 31 到 60 帧 | 不存 | 入口只留前 30 帧 | 前向那一刻 | 无 | 运行不保留。WOMD 账本登记的就是前 30 帧 [C14] |

**一个容易用错的地方：** 入口自己写的 `receipt.json` 里，结果库的摘要是空文件的摘要，真摘要在每片的记录里 [C15]。封存和读取只能用每片的记录和合计件 [N01]。

没有“拿不到又要用”的行 [N01]。

```claims
C01 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 22 | contains "对全部正幅预测的存储逐文件取 SHA 并写进冻结记录"
C02 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\nas_store.py | 54 | contains "rows_sha256=want"
C03 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\total_subset.py | 26 | contains "list_sha256=hashlib.sha256("
C04 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 13 | contains "全部核对都不读真值，都在代码冻结之前通过"
C05 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_checks03_start | regex ^2026-12-14T15:19:15\S+ JOB_START .* shards 144 to do 144 | exactly 1
C06 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 30 | contains "幅度序号按本登记列出的顺序从 0 编号"
C07 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 210 | contains "按 scenario_id 的 UTF-8 字节序升序，从 0 编号"
C08 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\check_pos.py | 23 | contains "SeedSequence([20261117, exp, level, index])"
C09 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\check_pos.py | 44 | contains "len(x) != 2880 or len(s) != 48"
C10 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\check_pos.py | 47 | contains "entry=m['n0_sha256'] == x['entry']"
C11 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\subset_job.sh | 47 | contains "cat "$J/BASELINE""
C12 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\total_subset.py | 16 | contains "more than one {k}"
C13 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\same_as_trial.py | 4 | contains "SAME_AS_TRIAL"
C14 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 211 | contains "CL250 锁定的 xy30（前 30 帧的 x、y）"
C15 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\run_shard.py | 2 | contains "the digests in its receipt.json are those of empty files"
N01 | nocode | 统筹的判断、范围与未读未核事项
```
