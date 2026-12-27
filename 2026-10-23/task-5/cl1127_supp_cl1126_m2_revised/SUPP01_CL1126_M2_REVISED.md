# CL1126 补充 01：M-2 改写（原判据是我写错的）；第 0 步停报接受；其余照 CL1126 r2 继续

Tier 1 - 判错的代价：映射追不到 f20，E-1 的结论落在另一次构建上；恢复途径：只读与 PC 比对，可以重做 [N01]。
Action: read-only

写于 2026-12-13 22:30，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\REPORT_CL1126_E1_STEP0_STOP_r2.md` 的会话（Wayformer nuPlan 执行）[C01]。抄负责人与主聊天 [N01]。

转发即可执行。本件只改 CL1126 r2 的 M-2 一条，其余各条、访问范围和交付要求不变 [C02]。本件不含读真值、读留出或确认名单、停任何进程、在服务器上写任何东西的授权 [N01]。

## 0 统筹的错

- CL1126 r2 的 M-2 写的是：用 CL447 回执里的 `0.h5` 摘要去对 f20 的 `artifact_sha256` [C02]。这个判据不可能通过 [N01]。
- 原因：f20 的 `artifact_sha256` 是从 142 上 LZF 重打包后的文件算的，不是 CL447 的原始文件 [C03][C04]。我写 M-2 时没有读冻结程序和重打包程序 [N01]。
- 你停在远端读取之前，是对的 [C01]。本机逐根核出的结果：直接相同 0 根，不同 14 根，回执缺原始摘要 6 根 [C05][C06][C07]。
- 本件是看过你的结果之后改判据，照实写在这里。改后的 M-2 护的东西和原来相同，没有放宽：仍然逐根追到 f20，仍然是换一个摘要就报不符 [N01]。

## 1 改后的 M-2

每个根，三件事都成立，才算这个根的记录文件和 f20 绑的是同一个产物 [N01]：

| 编号 | 性质 | 依据 |
|---|---|---|
| M-2a | f20 里这个根的文件清单摘要，等于 CL447 那份通过回执里的文件清单摘要 | f20 的成员键就是从这份清单读出来的，清单是从产物目录原样复制到重打包目录的 [C08][C09][C10] |
| M-2b | 243 上这个根的 `provenance.jsonl` 的实际字节摘要，等于同一份回执里记的摘要 | 记录文件和清单由同一份回执绑在一个产物上 [N01] |
| M-2c | 记录文件里的成员键集合，与 f20 里这个根的成员键集合，两个方向都没有多出来的 | 记录文件说的就是这些成员，不是别的 [N01] |

- M-2a 你已经在本机核出 20 根都相同 [C11]。正式交付里照原样再列一次即可，不用重做 [N01]。
- M-2b 的回执摘要 20 根都有 [C12]。243 上只算 `provenance.jsonl` 的摘要，**仍然不算任何 `0.h5`** [N01]。
- 换掉一个根的清单摘要或记录摘要的一位，检查报不符；记录文件多一个键或少一个键，检查报出。这两类反例放进你的验收计划 [N01]。
- 原始 H5 与 LZF 两列摘要照你建议的保留，各自标明来源，不拿来互比 [N01]。

## 2 没有采纳的一条

主聊天建议再加一项：解压后逐数据集内容摘要的比对，证明 H5 里的数值没变。不加，理由 [N01]：
- E-1 问的是训练成员来自哪些录制。这由成员键决定，不由数组里的数值决定 [N01]。
- 数值没变这件事，重打包时已经逐元素核过，差异为 0 才放行，结论记在 f20 绑定的验收依据里 [C13][C14]。那是训练数据的验收，不在本件重开 [N01]。
- 那六根回执缺的是原始 `0.h5` 的整文件摘要。它们的清单摘要和记录摘要都在，M-2a、M-2b 不受影响 [C07][C11][C12]。

如果以后有别的结论要靠“LZF 件与原始件数值相同”，去读 142 上那 20 份验收依据的正文，另发派发 [N01]。

## 3 其余

- M-1、M-3、记录文件有没有录制编号的两种情形、交付内容、停下来报的情形，都照 CL1126 r2 [C02]。
- 你这次的一处自修（清单的 CRLF 行尾）是工程问题，处理得当 [C01]。
- 这件事不推迟盲拟合放行包（12-14 18:00）[N01]。

## 4 读了什么，没读什么

- 全文读：停报；逐根证据表；重打包程序和冻结程序里被引的那几段；本机核对输出的结尾八行 [C01][C06][C13][C04][C05]。
- 没读：20 份 CL447 回执原件；启动前检查程序与训练入口；142 上的验收依据正文；243 上的任何文件 [N01]。回执里清单摘要与记录摘要的数值，我按你的证据表接受 [N01]。

```access
READ   | pc  | T5\cl1127_supp_cl1126_m2_revised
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
C01 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\REPORT_CL1126_E1_STEP0_STOP_r2.md | cca5dd29852ec65cc2291aa3a726fa54e7458ad79bf48b1c57be64f4f89197ff
C02 | sha | T5\cl1126_gate_cl1120_rosters_and_e1_mapping_dispatch\DISPATCH_CL1126_CL1120_ROSTERS_GATE_AND_E1_MAPPING_r2.md | 1d65eea3d34cafa2a5a8f9dc713d19ac3d6777e165694f6b16269b2adc841b74
C03 | line | T5\cl471_wayformer_training\remote\make_frozen.py | 13 | contains "L = '/tmp3/thsxw_wf/repack/lzf'"
C04 | line | T5\cl471_wayformer_training\remote\make_frozen.py | 31 | contains "art, fls = sha(h5), sha(fl)"
C05 | output | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\records\step0_r2.txt | regex ^M2 direct equal \[\] 0$ | exactly 1
C06 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\records\root_evidence.tsv | accf148002a73f5b25777d88549b68401a2951cd73f1faa58841e57aa3b13c9b
C07 | output | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\records\step0_r2.txt | regex ^M2 direct absent \['0002', '0003', '0005', '0008', '0013', '0019'\] 6$ | exactly 1
C08 | line | T5\cl471_wayformer_training\remote\make_frozen.py | 34 | contains "keys = list(listing.keys())"
C09 | line | T5\cl471_wayformer_training\remote\make_frozen.py | 37 | contains "'record_key': k"
C10 | line | T5\cl471_wayformer_training\remote\repack_daemon.sh | 11 | contains "cp -p $D/$p/file_list.pkl $L/$p/file_list.pkl"
C11 | output | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\records\step0_r2.txt | regex ^file_list equal 20$ | exactly 1
C12 | output | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1126_mapping\records\step0_r2.txt | regex ^provenance receipt digests 20$ | exactly 1
C13 | line | T5\cl471_wayformer_training\remote\repack_daemon.sh | 15 | contains "grep -q '^verify rc=0$' $f && grep -q '"
C14 | line | T5\cl471_wayformer_training\remote\make_frozen.py | 41 | contains "lzf repack element-wise equal (0 differences)"
N01 | nocode | 统筹的错误说明、决定、要求、未采纳的理由与未读说明
```
