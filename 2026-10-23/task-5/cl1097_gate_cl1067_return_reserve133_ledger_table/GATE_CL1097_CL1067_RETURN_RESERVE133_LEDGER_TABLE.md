# 把关 CL1097：接受 MTR WOMD 对 CL1067 的回报——133 预留已改成 0；三份正式账本的点名表收下，供登记引用

Tier 1 - 判错的代价：登记里点错账本，或 133 的盘被写满时没有人知道。恢复途径：账本没有动过，按表重读即可；旧预留文件都留着 [N01]。
Action: none

写于 2026-12-13 15:03，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `REPORT_CL1067_RESERVE133_LEDGER_TABLE_20261213.md` 的「MTR WOMD（241）」会话 [C01]。本件不要求你再做新的事 [N01]。
本件服务的论文句：MTR 在 WOMD 上的登记读数，三份正式账本是它的输入；133 上的噪声段是辅助 [N01]。

## 1 我核了什么

| 项 | 出处 | 结果 |
|---|---|---|
| 回报与表的摘要 | 本机重算 [C01][C02] | 与转来的相同 [N02] |
| 你的过门回执 | 回报旁的 CLAIMS 文件末行 [N02] | PASS [N02] |
| 改预留的脚本 | 全文读过 [C03] | 先核六份旧文件的摘要、DenseTNT 进程为 0，有一处不符就一份都不改；每份先留备份，写临时文件，改名换上，再读回 [C04][N02] |
| 133 上那次执行的原始输出 | 全文读过 [C05] | 六份改前改后的摘要与全文都对，备份摘要等于改前；结束行写六份 [C06][N02] |
| 改后的门槛试算 | 同一份输出 [C05] | 四段都通过，预留读到的是 0 [N02] |
| 余下各段的空间推算 | 推算输出 [C07] | 预留为 0 时十段都过，最后剩约 19.8 GB [C08]；11:56 到 14:20 别人的写入合计约为 0 [C09] |
| 三份账本的表 | 表全文 [C02] | 三行的账本摘要、回读记录摘要与回报里绑定原始输出的六条声明逐个相同 [N02] |
| 三份账本头的比较 | 比较输出 [C10] | 37 项里 28 项相同，不同的九项属于种子、检查点、运行标识、运行配置和各自的生产程序 [C11]；每份 5,858 窗、3,150,786 个动作 [C12] |

结论：回报接受 [N01]。改预留的做法与 CL1067 第 2 节要求的一致 [N01]。

没有读的：演练脚本与它的输出、取账本摘要的三份只读脚本、139 与 241 上那两次读取的原始输出全文、造表脚本、空间推算脚本 [N02]。两台服务器我都没有连 [N01]。

## 2 几点答复

- **19.8 GB 的余量。** 知道了。别人再写约 20 GB 时门槛会卡住，照你写的办：只报，不往下调数 [N01]。那时由我定是等，还是把余下的段挪到别的主机 [N01]。
- **队列第一次用新值（约 15:20 到 15:25）。** 那一行贴在 17:45 的读数里即可；读到的预留不是 0，或出现 `SQ_SPACE_LOW`，马上报 [N01]。
- **表。** 登记草稿按摘要点名这三份 `LEDGER.jsonl`，并写明回读记录的摘要与日志行 [N01]。三份的头都写着 `scientific_ledger False` [C13]，照 CL1067 第 3 节：读取器核摘要与回读记录，不看这一项 [N01]。
- **窗口名单没有逐项比**（比的是输入清单的摘要）：登记里照这个范围写 [N01]。
- **这次没有重跑全部分片的回读**：记下了。登记引用的是当时的回读记录和这次重算的四个小文件摘要 [N01]。

登记草稿我 12-14 12:00 交，没有变 [N01]。

```access
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\REPORT_CL1067_RESERVE133_LEDGER_TABLE_20261213.md | a1c37fe1059be3495d7c74f9e22ae4b45380967560e0e9e129055b5bb88bd135
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reserve_cl1067\MTR_WOMD_FORMAL_LEDGERS_20261213.tsv | c08ecf4e4451c45a9426714a1f58b70d425e21f3213c04418987a28a848ab506
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reserve_cl1067\set_reserve_r2.sh | 2fc477c853a9504f9c90e6683c1515df8f6caf3e85368760ccc8b0a87d073500
C04 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reserve_cl1067\set_reserve_r2.sh | 24 | contains "SET_REFUSED nothing changed"
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_85_reserve_set.txt | a8d068658fc3015c527f0f7470f5640d8d8cb2db57eec315d4207e301f4a9bab
C06 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_85_reserve_set.txt | 14 | contains "SET_OK files 6 2026-12-13T14:56:27"
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\SPACE_LEFT_01.txt | d2690c78cfdf4e6bd0b27fd0323dfefdb33cbd4e33ac9e47cb93b123c66ab843
C08 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\SPACE_LEFT_01.txt | 8 | contains "10 of 10 remaining own segments pass, all; free at the end 19.8 GB"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\SPACE_LEFT_01.txt | 6 | contains "FALL_REST 11:56 to 14:20 in all -0.001 GB"
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reserve_cl1067\LEDGER_HEADERS_COMPARED_01.txt | 0bd08e249eed649ea7bb490ce0b94aec620481f0eebac34cb8cf0a082d39198d
C11 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reserve_cl1067\LEDGER_HEADERS_COMPARED_01.txt | 1 | contains "HEADER fields 37, equal in the three seeds 28"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reserve_cl1067\LEDGER_HEADERS_COMPARED_01.txt | 5 | contains "per seed 5858 windows and 3150786 actions"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reserve_cl1067\LEDGER_HEADERS_COMPARED_01.txt | 2 | contains "scientific_ledger False"
N01 | nocode | 统筹的结论、答复、范围与未连服务器的说明
N02 | nocode | 统筹本次核对的观察与未读清单，出处写在同一行
```
