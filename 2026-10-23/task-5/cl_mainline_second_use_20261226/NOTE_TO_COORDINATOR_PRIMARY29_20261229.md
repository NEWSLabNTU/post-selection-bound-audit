# 给统筹：三条主线的缺口，几处已有现成答案

Tier 1 - 若这里有错，丢的是一次排期与准入判断；原件都在，可重核 [N01]。
Action: none
写于 2026-12-29 01:29，主线总表（二）（Claude 对话）。收件：负责人；由他决定转不转统筹 [N01]。这是意见，不是批准；批准只看负责人自己的话 [N01]。不含任何研究数值 [N01]。

## 一　P12：无标签的轨迹，早就有整件分开的来源

审批单要求“无标签必须落实到整个成员”，不许先开混存件再选列 [C01]。这条是对的，也做得到。证据索引没有引下面两份程序 [N02]。

- 做深第一批的 `deep_02.py` 写明：四格的轨迹来自无标签的评价账本，误差来自另外的首读记录 [C02][C03]。
- AutoBot 与 Wayformer 的轨迹分片逐件按摘要核过再开 [C04][C05]。它们从分片里取的是轨迹、分数、首选序号和动作序号 [C06][C07]。
- DenseTNT 的统一 B 账本由 `deep_dt_b_02.py` 读，先核清单、索引与来源摘要 [C08][C09]。
- 两份程序都带文件守卫：点名以外的文件、带真值字样的路径，一律拒开 [C10][C23]。第一批交付的 24 行打开记录里，真值字样路径都是 0 [C11]。

**怎么接** [N02]：
1. 只取这两份程序里读账本的那一半，和守卫。它们另外还读首读记录里的误差，那一半不要。
2. 名单、折、动作次序由账本自带的序号和名单文件重建，不从首读记录取。首读的 `actions.jsonl`、`store_*.npz`、`REDUCED.bin` 都不进准入名单 [C12]。
3. 特征：NDPNet、DenseTNT 的 `k31_a.jsonl` 与 AutoBot 历史表，做强第二批开过，路径在程序里 [C13][C14]。当时只取车速，所以整件有没有标签字段，先由原岗报键名再定 [N02]。Wayformer 的特征来源我没有查到，请原岗报 [N02]。
4. 校准、岭回归、门位、赢家，都由本轮造的目标重新算。它们缺首读原件，不挡演练 [N02]。

## 二　P12：建议的四处改法

- **“各一次”只该管真值，不该管造数演练。** 造的目标可以重跑 [N02]。工程失败，修好在同一范围里再跑，留首错就行；碰到标签或越出名单，才停下报负责人 [N02]。
- **缺签收不作前置。** 账本摘要与首读绑定的相同，就可以用 [N02]。A19 到 A22 照旧补，不拦演练 [N02]。
- **先量一格的用时和内存。** 审批单没有写。可参照的一趟：MTR 真实账本配造的真值，全程 10 小时 41 分 [C15]；单颗 06 用了 4 小时 1 分，而更早那次只有 75 分钟 [C16]。
- **先起 Wayformer 与 AutoBot。** 两格的分片都有逐件摘要，来源最清楚 [N02]。

还没接完的两处要如实写在前面：完整抽次没有跑过，现场读入没有接过 [C17][C18]。所以批了也不会马上起跑 [N02]。

## 三　241 的连接，是三条主线共同的前提

A19 在 00:25:57 起连 241 超时，退出 255，现场脚本没有运行 [C19]。P12 与两条评分线都在 241 上 [N02]。请先核 241 通不通，并把它写在主线状态的第一行 [N02]。连接超时、脚本没有起跑的，不算用掉一次，恢复后照原请求重发 [N02]。

## 四　P06 的“权威本”，旧程序里写着在哪

旧 Wayformer 07 判定的对账程序，把远端日志的增量接到本机这一份 [C20]；统筹自己的核对程序也指着它 [C21]：

```
T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md
```

我只看了它在不在，没有打开 [N02]。缺的是“谁来保管”，这没有历史凭据可查，只能由负责人指定 [N02]。

## 五　P06、P09 的提供人，建议直接指定

往回找“当时谁持有”，已经问过两岗，都不能确认 [C22]。再问一圈也不会有新答案 [N02]。建议 [N02]：

| 职责 | 建议由谁 | 理由 |
|---|---|---|
| 共用日志保管与对账 | 统筹 | 只有它看得到每条线的次序 |
| 241 运行环境的参照 | 118 原岗量，统筹核 | 量的人和核的人分开就够 |
| P09 在 241 的写端与主机 | Wayformer nuPlan 142 原岗 | 写端是它写的，三颗账也是它交的 |
| P09 主件的独立回读 | 统筹另指一岗，不用 142 原岗，也不占科研（11） | 保住“写的人不核自己” |

指定的是职责，不是读标签的许可 [N02]。P06 四笔、P09 评分仍各自由负责人批 [N02]。

SUPERSEDED-OK deep_02.py 只作出处；DenseTNT 一格改用 deep_dt_b_02.py 的读法 [N02]

```claims
C01 | line | T5\cl_mainline_coord_resume_20261226\takeover\P12_WOMD_29A_EVIDENCE.md | 22 | contains "禁止先开后筛"
C02 | sha | T5\cl1329_keyan11\deep_1225\deep_02.py | 72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2
C03 | line | T5\cl1329_keyan11\deep_1225\deep_02.py | 5 | contains "trajectories come from the label-free evaluation ledgers"
C04 | line | T5\cl1329_keyan11\deep_1225\deep_02.py | 688 | contains "'AB shard'"
C05 | line | T5\cl1329_keyan11\deep_1225\deep_02.py | 736 | contains "'WF shard'"
C06 | line | T5\cl1329_keyan11\deep_1225\deep_02.py | 690 | contains "'traj', 'probs', 'top1', 'a_type', 'o_slot', 'i_index'"
C07 | line | T5\cl1329_keyan11\deep_1225\deep_02.py | 738 | contains "q['trajectory'], q['probability'], q['top1']"
C08 | sha | T5\cl1329_keyan11\deep_1225\sec2\deep_dt_b_02.py | dfe7f157843669b41efb597f7c6b2c2df845192d7f849d98495034a1c76aeaf9
C09 | line | T5\cl1329_keyan11\deep_1225\sec2\deep_dt_b_02.py | 178 | contains "meta['stream_sha256'] == e['payload']"
C10 | line | T5\cl1329_keyan11\deep_1225\deep_02.py | 987 | contains "guard refused a truth-word path"
C11 | line | T5\cl1329_keyan11\deep_1225\deliv\DELIV_DEEPEN_B1_20261225_r2.md | 234 | contains "真值字样路径都是 0"
C12 | line | T5\cl1329_keyan11\deep_1225\deep_02.py | 4 | contains "actions.jsonl action_ade; AutoBot store_"
C13 | line | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | 110 | contains "k31_a.jsonl"
C14 | line | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | 112 | contains "FEATURES_WOMD_HISTORY.csv"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.md | 72 | contains "共 10 小时 41 分"
C16 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.md | 15 | contains "用了 4 小时 1 分，比 12-25 那次的 75 分钟慢得多"
C17 | line | T5\cl1329_keyan11\primary_29a\block_29g\HANDOFF_BLOCK_29G.md | 30 | contains "未跑完整抽次"
C18 | line | T5\cl1329_keyan11\primary_29a\block_29g\HANDOFF_BLOCK_29G.md | 34 | contains "未接现场读写"
C19 | line | T5\cl436_womd_reader_implementation\s12\records\admin_29b\records\A19_29B_TERMINAL_12763.json | 1 | contains "ssh_connect_timeout_before_session"
C20 | line | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\exec\reconcile_real_f3.py | 4 | contains "cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md"
C21 | line | T5\cl_mainline_coord_resume_20261226\takeover\link_dev0607_receipt26_r2.py | 38 | contains "cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md"
C22 | line | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_PRIMARY_29_AND_QUEUE.md | 11 | contains "均不能确认现保管"
C23 | line | T5\cl1329_keyan11\deep_1225\sec2\deep_dt_b_02.py | 288 | contains "def guard(out, cfg)"
N01 | nocode | 本件的定级、收件与性质
N02 | nocode | 我的判断、建议与没有查到的事
```
