# 7b 已签记录第 5 节第 12 项声明勘误：12-05 那次目录遍历打印的录制目录名是 15 个，不是 20 个

Kind: supplement
Tier 1 - 写错的代价是 7b 声明里那一处例外的范围记错；恢复途径：本件只追加，不改已签字节，可再出勘误。
Action: none
写于 2026-12-07 13:10，会话「留出线7b」。本件追加于已签批准记录 [C01] 与签署存档 [C02] 之后，不改它们的任何字节；随下一次推送加时间戳。负责人要求“15/20 出勘误记录” [C03]。[N01]

## 1 勘误

- 原文：声明写的是一次只读目录遍历打印了 20 个录制目录名 [C04]。这个 20 出自 12-05 的停止报告 [C05]。[N01]
- 更正：打印出来的是 45 行目录路径，其中录制目录名 15 个，另 30 行是这些录制目录下的子目录。[C06][C07][N02]
- 依据（只用行数与目录结构，没有看任何名字）：
  - 12-05 停止报告自己写了每个录制目录下带两个子目录 [C05]；按此，20 个录制目录应打印 60 行。[N02]
  - 那份输出里禁开的一段只有 45 行 [C08]，与 15 个录制目录各 1 行、加 30 个子目录相合。[N02]
  - 受保护构建方按 12-05 命令的同一范围重数：published 下第 1 层 15 个目录、第 2 层 30 个，形如录制编号且会被当时的过滤打印出来的 15 个 [C06][C07]。[N02]
- 不变的部分：那次遍历没有打开其中任何文件；处置不变，7b 批准后由受保护构建方只报这些名字与获批录制的重合个数，不报名字 [C04]。重合个数由正式受保护构建按上面的范围报告。[N01]

```claims
C01 | sha | T5\cl997_heldout7b_approval_package\APPROVAL_RECORD_7B_DRAFT_v3.md | 816d8a181895559d414bc02c273c9560529da8ec8d71855f975a89e69a49e11f
C02 | sha | T5\cl997_heldout7b_approval_package\APPROVAL_RECORD_7B_SIGNED.md | 14ecc30ad46600b984a77e89b26554b3bd3d8b1878e371c6709e08e9adb04e8a
C03 | ruling | T5\cl999_heldout_protected_build_prep\OWNER_MESSAGE_2026-12-07_1303.txt | 11 | contains "15/20 出勘误记录"
C04 | line | T5\cl997_heldout7b_approval_package\APPROVAL_RECORD_7B_DRAFT_v3.md | 51 | contains "打印了 20 个录制目录名"
C05 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\STOP_CL968_H5PRE_01.md | 17 | contains "每个带 `control`、`scenarios` 两个子目录"
C06 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6206_10.4.42.243\stdout.txt | 82 | contains "OVERLAP20 entries 45; overlap 0; level 1 dirs 15; level 2 dirs 30"
C07 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6206_10.4.42.243\stdout.txt | 83 | contains "printable 15; distinct recording ids among printable 15"
C08 | line | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_01_CL968_H5_PRECHECK.md | 10 | contains "第 317 至 361 行"
N01 | nocode | scope of the erratum and what stays unchanged
N02 | nocode | the corrected count and its derivation from line counts and directory structure only
```
