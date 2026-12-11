# 把关记录：留出受保护构建正式运行派发 CL999C 与 WALK、EVIDENCE、15/20 勘误

Tier 2 - 若错，正式构建停在半路或产物不能用，丢的是时间与一次重跑；由新根目录重建恢复，本派发不读真值、不删文件。
Action: approve pb243_job_v4.sh [C05] pb241_job_v4_r2.sh [C06]
输入：下列四份文件与它们绑定的两个作业脚本（只读）。写入：只写本文件。下游：负责人转「留出H5前提」执行。花费：243、241 的 CPU 与盘，无 GPU [N01]。

写于 2026-12-07 13:16，会话「科研（5）」（统筹），skills release `T5\cl635_skills_release_active`，审查工具 v6 r3 [N01]。

## 1 核对表

| 项 | 来源 | 结果 |
|---|---|---|
| 四份文件摘要与回执 | 设备上重算；四份回执末行 | 摘要与交付一致，回执均 PASS [C01][C02][C03][C04] |
| 绑定作业即演练过的版本 | 243 作业摘要等于补充 03 报告所绑；241 作业 r2 摘要等于补充 04 报告所绑 | 一致 [C05][C06][C07] |
| 50 GB 上限取消已写入 | 派发第 4 步 PB_MARGIN 为 600 GB，依据写明为按开发集估计 | 与统筹 12:42 的决定一致 [N02] |
| 241 的十分之一规则 | 派发第 5 步 | 已写入 [N02] |
| 不删、不用 GPU、清单只报行数 | 派发第 0 节 | 已写入 [N02] |
| 勘误不改已签字节 | 勘误文件抬头与第 1 节 | 只追加，依据只用行数与目录结构 [C04] |
| 正式规模未演练的两步 | WALK 第 52 行 | 第 11、24 步时长与占用为估计，失败可在新根目录重来 [C02] |

## 2 结论

放行。WALK 与 EVIDENCE 不送 GPT 侧跨族审：本步是二级、不读真值、可在新根目录重建；跨族审留给留出读取那一步 [N03]。

```access
READ   | pc  | T5\cl999_heldout_protected_build_prep
READ   | pc  | T5\cl997_heldout7b_approval_package
READ   | pc  | D:\Codex\NewsLab RTX5090\数据集\split_registration_v2\confirmation_recordings.csv
WRITE  | pc  | T5\cl999_heldout_protected_build_prep\exec_build
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 243 | /mnt/disk1/thsxw/unitraj_av2_v1
WRITE  | 243 | /mnt/disk1/thsxw/unitraj_av2_v1/cl999_heldout_build
READ   | 241 | /home/thsxw
WRITE  | 241 | /home/thsxw/cl999_heldout_build
FORBID | pc  | T5\cl149_seed2_usability_gate
```

本访问块照抄派发 [C01] 的访问块，统筹本身不连服务器 [N01]。

```claims
C01 | sha | T5\cl999_heldout_protected_build_prep\DISPATCH_CL999C_PROTECTED_BUILD_RUN.md | 4a17f78f17b4aec75ebfdddab0e1699161f5035ae779a2a2b6985680bad2807f
C02 | sha | T5\cl999_heldout_protected_build_prep\WALK_CL999_PROTECTED_BUILD_20261207.md | 24cd3d84309d9322aa86ca8195cfc4281c783d0f34963bfda42d3b43bcaab224
C03 | sha | T5\cl999_heldout_protected_build_prep\EVIDENCE_CL999_PROTECTED_BUILD_20261207.md | 74ca8877188be588146f73dfa2ded0cb2fd8e84b100c1e396551f0e26f697fc5
C04 | sha | T5\cl999_heldout_protected_build_prep\ERRATUM_7B_STATEMENT_ITEM12_15_NOT_20.md | 996951b7c9afe876fe49e16a5637a19bab16ca0d33157d5f78aecde4bd2d12f0
C05 | exec | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb243_job_v4.sh | c4a77316a930dda0447cf4d1e02ce65fba0faa5058212df807eb194176c0b0d9
C06 | exec | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb241_job_v4_r2.sh | 770767f127398c93ce6d3b7a460e146ee6aedf0977642e2aafaa645a708ae908
C07 | sha | T5\cl999_heldout_protected_build_prep\exec_build\REPORT_CL999B_SUPP04.md | fceccdc2b4c46f4defbe3945d98bcaf51e44fd1e11bd2d693132da6a600e1353
N01 | nocode | header lines written by the coordinator; no statement about code
N02 | nocode | results of the coordinator's reading of the dispatch text on 2026-12-07 after 13:15; no statement about code
N03 | nocode | the coordinator's decision under the owner's 12:40 delegation for this line; no statement about code
```
