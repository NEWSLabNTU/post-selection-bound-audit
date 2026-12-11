# CL557 收到与据此做的准备

写前读钟：2026-11-23 09:47（+08:00）。本记录不发起任何远端调用，不改任何已交付文件。

## 1 收到

- 裁定 `RULING_CL308_SEAL_CHECK_PREP_ACKNOWLEDGED.md` 用 `sha256sum -c` 核过，相符（摘要见文末，由 sha256sum 生成）。
- 第 1 节四项认可，不需要动作：`SubagentHandback` 不登记；解析修正与案例 6 属 B 节；08 读取照状态记录第 5 节四步；守卫字段的加严认可。

## 2 第 2 节第一点：08 报告逐项给观察值与预期

- 新增 `resume01/seal_branch_values.py`：取 `check_seal_03.py` 的文本、停在它的 exec 之前，只加打印行（每项核对加 VALUE got / VALUE want；A2 时刻、钉绑定的种子、守卫区间、CHAIN_ENDED 原文的 DETAIL 行；08 才走的分支加 TAG）。不增、不删、不改任何比较。
- 新增 `resume01/compare_check_lines.py`：比较两份输出里的 PASS / DIFFERENT / NOT IN REHEARSAL / 汇总行，须逐行相同。
- 两个脚本先冻结于 `records/SEAL_VALUES_PRE_RUN.sha256` 再跑；在已存的 07 演练输出（#2091 的 RAW）上各跑一次：
  - `SEAL_REHEARSAL_20261007_VALUES_OUTPUT.txt`：rc 0，67 项都有 VALUE 行，checks 67, different 0。
  - `SEAL_REHEARSAL_20261007_VALUES_COMPARE_OUTPUT.txt`：69 行对 69 行，SAME。
- 07 上 TAG 不打印（只在 08）；DETAIL 只走到 A2 时刻与 G2 区间两处。07 存档的封存文件时间 ≤ 封存结束刻、验收文件时间 ≤ 验收结束刻，在 DETAIL 里可见（07 上这条上界不参与判定）。
- 08 的程序在状态记录第 5 节第 3 步之后加两步：同一目录跑 `seal_branch_values.py 20261008 <目录>`，再跑 `compare_check_lines.py`（核对输出对 VALUES 输出）；不是 SAME 即停（第 1 条）。报告按带 TAG 的各项列出观察值与预期，并单独标明这是这些分支第一次在真实输出上执行；S6/S7/S8 的“本波”三项预期在 08 上为 False，另标。

## 3 第 2 节第二点：s89 的守卫行

- 其余 6 个分区照旧用 s89。若分区核对“guard: no unchecked tick since arming”不为 0：停下报告（这是封存开始前的分区核对不一致，照 CL541 用一次已批的暂停行），该分区的 `RAW.txt` 不列入任何交付清单，状态记录与报告不引用那一行，只报计数。
- 看门脚本 s84 每次读数带 `CHECKS.jsonl` 的末行；其原始输出 `records/watch_w2b/` 从未列入交付清单，今后也不列。s84 对未查事件本就报事件、看门脚本随即退出。
- 08 的读取模板 s91 _02 只传干净的守卫刻与未查事件的计数，不受影响。

## 4 摘要

```
b52e922e9ed001cb85f48c86f7caf5ad316227042b403874c8c8eea652b60109 *../../cl557_cl308_seal_check_prep/RULING_CL308_SEAL_CHECK_PREP_ACKNOWLEDGED.md
533b6ed6512ef6efdda069a8f33612c6e7df483294d4dc6523806336b6a43410 *records/SEAL_VALUES_PRE_RUN.sha256
1af7e11ff1c7015c703be1552b67d8916c078ce31c503057c4e7334c72f6703a *resume01/seal_branch_values.py
783c18da229a8465157de99bd880d844e6c57829285ca22900d1d2a8f68828d1 *resume01/compare_check_lines.py
f5bce0cea682936ea82749925a0ba9a57f45abf27df975648d9456b70dad4ab2 *records/SEAL_REHEARSAL_20261007_VALUES_OUTPUT.txt
792c50d92c9ffd9d1a7717c7bffd7785139031f376536e6189ba788a367803aa *records/SEAL_REHEARSAL_20261007_VALUES_COMPARE_OUTPUT.txt
```
