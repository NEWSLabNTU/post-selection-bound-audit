# 派发 CL1077：放行预查之后 118 两张卡接 DenseTNT 零幅 N1（闸 R 那一臂），按窗口分片，作为候选 [C01]

Tier 2 - 判错的代价是 118 两张卡白跑至多约 30 卡时；恢复途径：零幅臂不读标签，一片是一个单位，任何一片都可以重做，产物都在新目录 [N01]。
Action: run [C02]

本件取代同一文件夹里文件名带 RELEASE 或 CANDIDATE 的两份（过门被拒，未发出）[N01]。
写于 2026-12-13 11:58，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：「NDPNet 和 DenseTNT 训练准备（2）」，接在把关 CL1076 之后 [C01]。
发出本件即为批准第 2 节；不必等我 [N01]。
依据：负责人的规则是卡不空着（主聊天转述 11:50 的话，我没有存快照）[N01]；噪声是辅助线，主线有东西要上 118 时它让卡 [C03]。

## 0 为什么不等预查结果就可以接

零幅 N1 的行在两种放法下都要用：甲放法下它对 133 主账本的 S0 过闸 R [C04]；乙放法下它对 118 自己的 S0 比，12-11 的 95 窗里两者逐位相同 [C05]。所以预查有没有窗超差，都不影响这一臂该不该跑，只影响它将来对谁比 [N01]。

「候选」的意思：产物先不算登记的闸 R 结果；你交来作业脚本、分片清单和逐片核对后，我按摘要把关，过了才算数 [N01]。

实跑走查和证据清单我写在两份文件里，放行以它们为准 [C06][C07]。

## 1 排法

- 每颗种子零幅 N1 一遍约 9.84 卡时 [C08]。
- 卡 A 跑 06，卡 B 跑 07；先空出来的那张接 08 [N01]。三颗跑完约 30 卡时，两张卡约 15 到 20 小时 [N01]。
- 预查（把关 CL1076 第 3 节）的空跑和 S0 全窗先做完；它只占一张卡十来分钟，另一张卡可以同时做下面的正对照 [C01]。
- 跑完三颗、或有一颗停下，回报；那时我已按预查读数定了甲或乙，接下来的臂另放行 [N01]。

## 2 你要做

1. **正对照（第一件跑的事）**：r4 用 `N1:0` 跑 06 的 95 个首小时窗，与 12-11 入口 r1 在 118 上写的同一批行逐位比 [C02][C05]。这一步是 r4 的 N1 路径第一次在 118 的真权重上跑 [C06]。12-11 的运行目录若已不在，改为对这批窗在 118 上新算的 S0 行逐位比，并在报告里写明 [N01]。
2. **分片**：5,858 个窗分成互不相交、合起来正好全集的若干片，清单存档并记摘要；片的大小由你定（建议一片不超过一小时）[N01]。入口不能续跑，每片一个新输出目录 [C09]。
3. **作业脚本**（你写，摘要在第一次运行前记下，在 118 的 tmux 里跑）[N01]。每片开始前它要做并记下：
   - 这张卡上没有别的计算进程才开始；有就等，不停任何进程 [N01]。
   - `/` 的可用空间不低于 30 GB 才开新片 [C10]。这个下限取自你报的每颗零幅两臂合计 20.83 GB，留出一颗的量 [C10]。
   - torch、numpy、cudnn、CUDA 的版本和这张卡的型号；每片开始和结束时这张卡的进程表 [C07]。入口自己不记这些，243 今天查原账本时缺的就是它们 [C07]。
4. **逐片核对**（你的脚本，CPU）[N01]：
   - 键：每片的行键集合等于按窗表枚举的 N1 键 [C11]。反例：去掉一行必须失败 [C12]。
   - 对 118 自己的 S0：每一行与同窗 S0 行逐位相同 [C05]。出现不逐位相同的行，停这颗种子，现场保留，报 [N01]。反例：改一个字节必须被数到 [C13]。
   - 对 133 主账本的 S0（闸 R 的读数）：最大差超 1e-3 m 或首选不同的行数、最大差 [C04]。这是读数，超差不停，照报 [N01]。反例：把一行挪 2e-3 m 必须被数到 [C14]。
5. **让卡**：收到我发来的 118 主线派发时，在片的边界停下你自己的进程，报停在哪一片 [N01]。

不做的事 [N01]：不读标签；不跑正幅；不跑 N2（闸 V 留在 133，另放行）；不动别人的或别的线的进程；不删任何东西；不写访问块以外的路径。

## 3 工程问题和停线

属工程问题，你自己修了接着跑，次数不限，逐次列出 [N01]：路径、目录、环境、作业脚本、分片清单、核对脚本自身的错；某一片因卡或进程出错而作废，重做这一片。条件是 r4 的字节和判据不变，没有删任何东西 [N01]。

停下来报 [N01]：正对照不逐位相同；N1 行与 118 的 S0 不逐位相同；权重身份或各摘要对不上；要改 r4；空间低于下限；原因说不清。

## 4 你要报的

作业脚本、分片清单、核对脚本及其摘要；每片的回执和核对结果；每颗的合计（行数、对 118 的 S0 逐位相同行数、闸 R 读数）；版本和进程表记录；实际卡时；自行修复清单 [N01]。

报告过门时只因标注被拒，属工程问题：补标注、重过门、留下被拒回执并列出改动行；MISMATCH 仍然停 [N01]。检查纪律 `T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md` [C15]。

## 5 我读了什么

- 全文：r4 入口；12-11 的作业脚本和首小时比对脚本；闸 R 的登记条文 [C02][C16][C17][C04]。
- 没有读：12-11 的零幅自检脚本全文（只看了它的结果行）；正幅读数基准的条文（零幅臂用不到，正幅放行前读）；118 我没有连 [N01]。

```access
READ   | pc  | T5\cl1077_release_dense_n1_zero_candidate_118
READ   | pc  | T5\cl1076_gate_ndp_p2_and_dense_r4_s0_precheck
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
READ   | pc  | T5\cl428_womd_addendum04_freeze
READ   | 118 | /home/thsxw/ndpnet_densetnt_dense_linux_20261202
READ   | 118 | /mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1
READ   | 118 | /home/thsxw/dense_x118_20261211
READ   | 118 | /home/thsxw/cl820/cl823/venv
READ   | 118 | /home/thsxw/dense_s0pre118_20261213
WRITE  | 118 | /home/thsxw/dense_n1zero118_20261213
```

SUPERSEDED-OK GATE_CL1076_DENSE_R4_AND_S0_PRECHECK_118_r2.md 这是该把关的最新一版，也是发出的那一版
SUPERSEDED-OK noise_ready118_02.txt 这是就绪报告绑定的那份记录

```claims
C01 | sha | T5\cl1076_gate_ndp_p2_and_dense_r4_s0_precheck\GATE_CL1076_DENSE_R4_AND_S0_PRECHECK_118_r2.md | 23e5f5bf67e12922faf6949d662cceda45159c837cf2f92cc9c883911405f056
C02 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r4.py | b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461
C03 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1927_NOISE_PRIORITY.md | 5 | contains "先把论文主线，结论主句给做好，再补充辅助实验"
C04 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 211 | contains "最大绝对差 ≤ 1e-3 m 且 Top-1 相同"
C05 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\X118_SUMMARY_20261211.txt | 17 | contains "SELF_R0 rows 53723 bitwise_equal 53723 outside_tolerance 0"
C06 | sha | T5\cl1077_release_dense_n1_zero_candidate_118\WALK_DENSE_N1_ZERO_118_20261213.md | 6f5ca22bf30ee7b9e715128e86bbba6d83748a28f3f8bf3b8be6d7d90386baf4
C07 | sha | T5\cl1077_release_dense_n1_zero_candidate_118\EVIDENCE_DENSE_N1_ZERO_118_20261213.md | e709cc526234f256f126975549b6a92c909be2a14f28404d23b2205d584bd6e4
C08 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\noise118_readiness\HOURS118_20261213.txt | 14 | contains "PASS_HOURS 118 M 10.83 N1 9.84"
C09 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r4.py | 391 | contains "exist_ok=False"
C10 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\noise118_readiness\HOURS118_20261213.txt | 23 | contains "STORAGE_GB without_O zero 20.83"
C11 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r4.py | 130 | contains "items.append((f'N1:{o}:{q}', base, None, None, {base[o]: displacement(rng, amplitude)}))"
C12 | plan | CL1077.N1zero-missing-row
C13 | plan | CL1077.N1zero-one-byte
C14 | plan | CL1077.N1zero-row-moved-2e-3
C15 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C16 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\code\x118_job.sh | ea7c91cc2d959b5893f4b7093e716e3e44ed1cbc7c365ef89f8761f368dcc800
C17 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\code\compare_first_hour.py | 4adf5a9419c99f1d1ff226c9794b096c6573cb1d76907af6accd09e99d5c99be
N01 | nocode | 统筹的结论、要求、停止条件与阅读说明
```
