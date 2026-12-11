# CL244 代码冻结记录（真值读取之前）

写于 2026-11-17 15:3x（UTC+08:00），执行方 Claude Code。规格 `SPEC_CL244_v1_0.md` `7f650e9e23de709365d67adcc71a42c640774f0272698237896576a18c1862ef`；裁定 `RULING_CL244_STOP_01_by_reviewer.md` `36e82f8bc0d8453950d6cab3a63e5a4b680dec5d4fae709c09a2a54237fb7419`；派发 `7e91b058…892f`。

| 文件 | SHA-256 | 来源 |
|---|---|---|
| `code/cl240_core.py` | `00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40` | CL240 冻结文件原样 |
| `code/cl243_core.py` | `5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8` | CL243 冻结文件原样 |
| `code/cl244_core.py` | `97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c` | 新增 |
| `code/cl244_run.py` | `667a4efa702d9881910ef8a16e8c8def8113cd775e458ce90f3556516bef1702` | 新增（两遍结构沿用 CL243 `cl243_run.py`） |
| `code/config_real.json` | `1533bf66f5b60eeb078ccb531877d64e73823e7cf93d6fc5e0eb91ed839eaf08` | 新增 |
| `code/config_dry.json` | `62f345614f8865286bbdc49b71cb2d7a41b4e5fe89aab0539179d3d2763297ea` | 新增 |
| `code/tests/test_cl244.py` | `63a3e2b7795dd0b6d64de3a9a1f58a4f40c96aef34a562b38eef02974377b4bc` | 新增 |
| `deploy_cl244_v1.tar` | `3e700920694685638bdaa0fd57daea596503710280562ceb74f465eea4f2db91` | 以上 7 个文件 |

运行时只读调用 241 上冻结的 v1.2 代码（`core.py` `933547df…`、`labels.py` `8aaa2dfd…`、`report.py` `96f85996…`、`features_v1.py` `aed1535f…`、`stat_inference.py` `f102a34b…`）与 CL243 的输出（`SUMMARY.json`、三个 `ACTIONS_s*.csv`），由 `config_real.json` 的 `files` 在运行开始时逐个核对。

冻结前已完成（#327，2026-11-17 14:36–15:27）：
- 241 上合成测试 8 项通过；
- CL243 回放：96 个配对差（逐系统与三系统平均）与 CL243 逐位一致；
- 三个系统的干跑（真实账本与标签表 + 合成替身真值，不构造 H5Truth、不调用 `check_split`），rc = 0。
