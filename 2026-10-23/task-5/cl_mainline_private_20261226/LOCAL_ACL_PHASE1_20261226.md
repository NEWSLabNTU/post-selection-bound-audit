# 本机旧件第一批访问权限回执

Tier 2 - 范围错误会中断其他账户的读取或留下过宽权限。原清单逐项保留路径、所有者和访问控制列表，可核查恢复。〔[C01][C03]〕
Action: none

## 完成范围

**第一批 15 处已核。** 其中 13 处原先向普通用户或已验证用户授予访问权限，现收紧至本机原账户。另两处已符合决定，原样保留。共计 40 个目录、305 个文件。路径、文件类型、所有者和文件数前后一致。新建上层目录及本回执不计入旧件。〔[C01] 9–24、35–43，[C02] 7、11，[C03][C04][C06]〕

| 相对任务目录 | 目录数，含根 | 原文件数 | 核后文件数 | 处理 |
|---|---:|---:|---:|---|
| cl_mainline_board6_20261225 | 1 | 17 | 17 | 已收紧 |
| cl_mainline_consult_deepen_20261225 | 5 | 33 | 33 | 已收紧 |
| cl_mainline_ruler_audit_20261225 | 5 | 34 | 34 | 已收紧 |
| cl_mainline_consult_strengthen_20261225 | 5 | 34 | 34 | 已收紧 |
| cl_mainline_consult_baseline_20261226 | 6 | 35 | 35 | 已收紧 |
| cl_mainline_consult_second_use_20261226 | 5 | 30 | 30 | 已收紧 |
| cl_mainline_consult_three_models_20261223 | 4 | 16 | 16 | 已收紧 |
| cl_mainline_dense_role_20261222 | 1 | 11 | 11 | 已收紧 |
| cl_mainline_dense_s6_20261223 | 1 | 7 | 7 | 已收紧 |
| cl_mainline_logic_20261222 | 1 | 5 | 5 | 已收紧 |
| cl_mainline_operations_20261222\dense_board_ii_20261222 | 1 | 1 | 1 | 原已合规，未改 |
| cl_mainline_sj_20261223 | 1 | 4 | 4 | 已收紧 |
| cl_mainline_sj_20261224 | 1 | 2 | 2 | 已收紧 |
| cl_mainline_sj_20261225 | 1 | 42 | 42 | 已收紧 |
| cl_mainline_board_dense_20261222 | 2 | 34 | 34 | 原已合规，未改 |

## 做法和边界

1. 2026-12-26 14:24:06（UTC+08:00）备份前表。与此前六处清单核对，210 个对象路径、所有者和原权限一致。对新增范围先取访问元数据，未打开研究内容、封存判断、私表或数据原件。〔[C03][C05][N01]〕
2. 只在这 13 个原有目录根取消向上继承、设置原账户继承至目录和文件的完全控制。未改动任务根目录和执行线目录。首次回读时系统同时标记自动继承状态，检查器曾因额外的 AI 标志停下。核过首处的实际授权，再核清其余各处的变更前状态后继续。没有重置首处或放宽允许账户。〔[C01][C03][C04][N01]〕
3. 2026-12-26 14:25:16（UTC+08:00）复核。307 个原对象的权限已收紧，另 38 个未动。15 个根的访问控制列表都已阻断向上继承，各有一条仅授予本机当前账户的显式规则，其他 330 个子项均从上层继承，未发现额外授权。复查 345 项仍与后表一致。这里只核权限与路径，不能追溯历史读取或证明外部桥接进程的身份。〔[C03][C04][N01]〕
4. 新上层目录为 **cl_mainline_private_20261226**。创建时设置为只允许当前账户，前后表的创建和回读已检验该账户下的新件继承。未做跨账户或外部桥接测试。〔[C01] 33–43，[N01]〕

**第二批暂缓。** 混放执行便条和审阅件的目录、十二个早期目录等 06 主结果封存后，按决定先用无关文本核跨会话读取。此件没有启动这一步，也不改变实验权限。〔[C01] 26–31〕

本件由 Codex 核对。原清单和核后清单都留在当前账户的专用目录。原目录的文件内容没有经此操作改写，未作逐文件内容核验。〔[C03][C04][N01]〕

```claims
C01 | sha | T5\cl_mainline_threeway_20261226\DECISION_LOCAL_ACL_20261226.md | 3a3ff4b13b4ef384fbb3c44b427b5d7d28234ec9f521f1b7256c1652a3e9b7d7
C02 | sha | T5\cl_mainline_owner_20261226\OWNER_MTR_FIRST_READ_ACL_SUPP01_1409_20261226.txt | b9e036f68490847dccb944703c778384d41c73cb99bc9e17554967692f66984f
C03 | sha | T5\cl_mainline_private_20261226\ACL_PHASE1_BEFORE_20261226.json | b694fca443ce14ba3ead85d89279a56d28f53316d133674dc8234a70270a4d1a
C04 | sha | T5\cl_mainline_private_20261226\ACL_PHASE1_AFTER_20261226.json | af119db84bdf1569e3f110d6adace8facfffa047a346db72360922f2f76ccdfa
C05 | sha | T5\cl_mainline_board_dense_20261222\codex_science_20261226\ACL_BEFORE_6SETS.json | 79550239deaae4815a856fa4bd5e385c56bad8db6b3e17620ba3354bc2bfa1fb
C06 | sha | T5\cl_mainline_threeway_20261226\CLAIMS_DECISION_LOCAL_ACL_20261226.txt | b5df218917fa90c4885a4c68f29881995f522407244971a8de5a58fcbd97913d
N01 | nocode | 本机本轮目录权限操作和后续逐项复核，未接站，原清单与核后清单见前述绑定
```
