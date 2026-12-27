# 派发 CL1120：补 CL1025 第 3 节缺的两边名单（只读）——Wayformer 线读 142 上 11 个训练控制文件，AutoBot 留出线导出 m0 录制名单与开发窗键

Tier 1 - 判错的代价：在没有逐项比过的名单上沿用暴露普查，7b 的一项依据不成立；恢复途径：本件全是只读和 PC 上的比对，可以重做 [N01]。
Action: read-only

写于 2026-12-13 21:56，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
本件有两个收件会话，各做自己那一节 [N01]：
- 甲节与丙节：交付 `T5\wayformer_posttraining_ports\policy31\cl1025_postfit\REPORT_CL1025_EXPOSURE_REUSE_READINESS_A02.md` 的会话（Wayformer nuPlan 执行）[C01]。
- 乙节：交付过 `T5\cl999_heldout_protected_build_prep\exec_build\cl999e\REPORT_CL999E.md` 的会话（AutoBot 留出线）[C02]。

转发即可执行。本件是 CL1025 第 3 节的补充，CL1025 其余不变 [C03]。本件不含读真值、读留出或确认名单、停任何进程、在 142 上写任何东西的授权 [N01]。

## 0 为什么做

- Wayformer 线报：E-1、E-2 没有核成，缺两边的逐项名单，没有沿用普查 [C04]。我接受了这份报告 [C05]。
- 我在 CL1025 里写过，PC 上的训练记录不够时把 142 的路径告诉我，我补访问范围 [C06]。这就是那份补充 [N01]。
- 允许用子代理和工作流。代理的结论要由保存下来的脚本重新推出才能写进交付；交付附代理工具调用的范围记录 [N01]。

## 1 甲节（Wayformer 线）：142 上 11 个文件，只读

放开的就是你报告里列的那 11 个路径 [C07]，照抄在访问块里。别的 142 路径仍然不碰 [N01]。

- 这些路径出自训练守护进程的代码，文件在不在没有查过 [C04]。不在的照实报，不要去别处找 [N01]。
- 只读，不写、不发信号、不用 sudo。142 的那块盘别人也在用，读的时候 nice 19，一次读完 [N01]。
- 先核配置、运行谱系与 f20 摘要三者对得上，再取成员到录制编号的映射；不读训练样本数组 [C08]。
- 产出：三颗各一份实际训练录制编号的文本（每行一个，排序，无重复），各自的行数与 SHA-256；三颗是否相同 [N01]。
- 开发侧：照你报告说的，从 241 已绑定的缓存索引导出 2,915 个开发窗的规范键（录制编号、实际锚点时间戳、ego）[C09]。这在 CL1025 的访问范围内 [C03]。
- 你连 142 的方式如果本线没有，停在这里报我 [N01]。

## 2 乙节（AutoBot 留出线）：两份导出

| 编号 | 要的 | 约束 |
|---|---|---|
| A-1 | 普查用的 m0 录制编号全集，文本，每行一个，排序；行数与 SHA-256 | 你的报告写 m0 的录制是 564 个 [C10]；导出的行数由你的脚本打印，我不预设 [N01] |
| A-2 | 开发侧正对照用的开发窗规范键全集（录制编号、实际锚点时间戳、ego），文本，排序；行数、有无重复、SHA-256 | 同上 [N01] |

- 只读你 CL999E 交付里已经绑定的普查输入；位置以你的交付为准，在这次的交付里写明读了哪些路径 [N01]。
- **不导出**：留出或确认一侧的任何东西，包括车日标志、命中键、属性文件、留出窗口清单 [N01]。导出件里只有训练录制编号和开发窗键 [N01]。
- 导出件落在 PC，路径见访问块。服务器上不写 [N01]。
- 这两份名单从已有产物里取不出来的话，说明缺哪一步，停下报我，不要重跑普查 [N01]。

## 3 丙节（Wayformer 线）：两边名单都到 PC 之后的比对

照 CL1025 第 3 节的 E-1、E-2、E-3 原样做，判据和必须失败的情形都不变 [C03]：
- E-1：三颗 Wayformer 训练录制集合与 m0 逐项比，报两个方向的差集大小 [N01]。
- E-2：两边开发窗键逐项比，报两个方向的差集大小 [N01]。
- E-3：两条都成立才按摘要沿用开发侧普查产物；任一条不成立，列出差异停下，不重跑 [N01]。

比对在 PC 上做，不连服务器 [N01]。

## 4 共同的

- 交付末尾附 claims 块并通过 commit_gate。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注（缺 C 或 N 标签、期望词或代码断言未标、手写时刻），算工程问题，不属纪律 A 第 6 类：补上标签，或改写措辞而不改实质与判据，重新过闸，保留被拒的回执，并列出改了哪几行。出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C11]。
- **工程问题** [N01]：连接、路径、工具、脚本的毛病自己修了接着做，逐次列出。停下来报的：要碰留出、确认或受禁目录；142 的文件不在；比对出现非空差集（照报）。
- 每条线各自的 SSH 记录工具照旧写它自己的记录目录 [N01]。

## 5 我读了什么

- 读了：第 3 节报告全文；CL1025 派发第 56 到 84 行；AutoBot 普查报告第 66 到 79 行 [C01][C03][C02]。
- 没读：训练守护进程代码；142 的任何现场记录；AutoBot 普查的程序与输入清单 [N01]。所以 142 的 11 个路径是照你的报告抄的，乙节的服务器路径我没有写 [N01]。

```access
READ   | pc  | T5\cl1120_dispatch_wf_census_rosters_142_and_autobot_export
READ   | pc  | T5\cl1025_wf_nuplan_postfit_three_segments
READ   | pc  | T5\cl471_wayformer_training
READ   | pc  | T5\cl999_heldout_protected_build_prep\exec_build\cl999e
READ   | pc  | T5\cl999_heldout_protected_build_prep\exec_build\cl1120_export
READ   | pc  | T5\cl635_skills_release_active
READ   | pc  | T5\wayformer_posttraining_ports
WRITE  | pc  | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1120_rosters\*
WRITE  | pc  | T5\cl999_heldout_protected_build_prep\exec_build\cl1120_export\*
READ   | 241 | /home/thsxw/cl788/full01_20261130_s05/full/cache
READ   | 142 | /tmp3/thsxw_wf/formal_v3_2/configs/formal-s20261006-v1.json
READ   | 142 | /tmp3/thsxw_wf/formal_v3_2/configs/formal-s20261007-v1.json
READ   | 142 | /tmp3/thsxw_wf/formal_v3_2/configs/formal-s20261008-v1.json
READ   | 142 | /tmp3/thsxw_wf/formal_v3_2/daemon_state.json
READ   | 142 | /tmp3/thsxw_wf/train/formal-s20261006-v1/RUN_LINEAGE.jsonl
READ   | 142 | /tmp3/thsxw_wf/train/formal-s20261007-v1/RUN_LINEAGE.jsonl
READ   | 142 | /tmp3/thsxw_wf/train/formal-s20261008-v1/RUN_LINEAGE.jsonl
READ   | 142 | /tmp3/thsxw_wf/formal_v3_2/frozen/FREEZE_RECORD_f20.json
READ   | 142 | /tmp3/thsxw_wf/formal_v3_2/frozen/frozen_h_manifest_f20.jsonl
READ   | 142 | /tmp3/thsxw_wf/formal_v3_2/frozen/frozen_roots_f20.json
READ   | 142 | /tmp3/thsxw_wf/formal_v3_2/frozen/train_roots_f20.json
FORBID | 118 | *
```

```claims
C01 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\REPORT_CL1025_EXPOSURE_REUSE_READINESS_A02.md | e52ed778cd87bd7e4f13a90a315f9a5b20f220ae440c567c38a69a05efe58707
C02 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\REPORT_CL999E.md | dc177f9d7a66749b40a4099a32f3d4fb904a3a4f78696693e7bdaf757c0c1e33
C03 | sha | T5\cl1025_wf_nuplan_postfit_three_segments\DISPATCH_CL1025_WF_NUPLAN_POSTFIT_THREE_SEGMENTS_r3.md | 577b4dafa1c35afbce2eb15d574a911110282874213884499750a79d3dfc90f8
C04 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\REPORT_CL1025_EXPOSURE_REUSE_READINESS_A02.md | 42 | contains "未对 142 做存在性查询"
C05 | sha | T5\cl1119_gate_wf_nuplan_cl1025_sections_3_4_5\GATE_CL1119_WF_NUPLAN_CL1025_SECTIONS_3_4_5.md | 0b4127bdc18b843cfa6219abad97e3d27fbb581c8c8cea1352558234335f50ba
C06 | line | T5\cl1025_wf_nuplan_postfit_three_segments\DISPATCH_CL1025_WF_NUPLAN_POSTFIT_THREE_SEGMENTS_r3.md | 72 | contains "把要读的 142 路径告诉我，我补访问范围"
C07 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\REPORT_CL1025_EXPOSURE_REUSE_READINESS_A02.md | 21 | contains "/tmp3/thsxw_wf/formal_v3_2/configs/formal-s20261006-v1.json"
C08 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\REPORT_CL1025_EXPOSURE_REUSE_READINESS_A02.md | 16 | contains "不读训练样本数组"
C09 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\REPORT_CL1025_EXPOSURE_REUSE_READINESS_A02.md | 17 | contains "Wayformer 从 241 已绑定 CACHE INDEX 提取同 3 元组"
C10 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\REPORT_CL999E.md | 74 | contains "P1 索引 m0 的录制 564 个"
C11 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 统筹的决定、要求、范围、约束与阅读说明
```
