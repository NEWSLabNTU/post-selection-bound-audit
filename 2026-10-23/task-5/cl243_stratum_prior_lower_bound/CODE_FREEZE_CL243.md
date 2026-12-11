# CL243 代码冻结记录（真值读取之前）

写于 2026-11-17 12:3x（UTC+08:00），执行方 Claude Code。规格 `SPEC_CL243_v1_0.md` `12523913cdda32bdc0fa28ac09a0eea1d57da9f6d98bdfcee3000e06e574020a`；派发 `PROMPT_CL243_stratum_prior_lower_bound.md` `dffa27741d478f6ffa9c90ed0302061d44fe3fb8eddfdd9596fc8cdbacaaeae4`。

| 文件 | SHA-256 | 来源 |
|---|---|---|
| `code/cl240_core.py` | `00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40` | CL240 冻结文件原样复用 |
| `code/cl243_core.py` | `5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8` | 新增 |
| `code/cl243_run.py` | `deae4c14dc72f6f11d1d108cbc5ec38c8edea8b952ae9613602308fd91d74a26` | 新增（读账本、读真值的两遍结构沿用 CL240 `cl240_run.py`） |
| `code/config_real.json` | `005b8e8fd6eb9635ba078ce248fa39b391e4d91135310da5482ede1fe3e99fdb` | 新增 |
| `code/config_dry.json` | `0729e00b3c78f41560a498d9e596a47d1025c5778d1f4b48a30e8d2c2eee09e4` | 新增 |
| `code/tests/test_cl243.py` | `5be5355ce2c2149083219f5814d0a26198a9463f0f03abd4a57b699ccd5a5eb4` | 新增 |
| `deploy_cl243_v1.tar` | `7feaa7461a688ca6e62a3d5b7c929a0882d5d137591958f24887f177a7ee26cb` | 以上 6 个文件 |

另调用 241 上冻结的 v1.2 策略代码（只读）：`cl162/core.py` `933547df…`、`labels.py` `8aaa2dfd…`、`report.py` `96f85996…`、`inputs/stat_inference.py` `f102a34b…`，由 `config_real.json` 的 `files` 在运行开始时逐个核对。

冻结前已完成：本机与 241 的合成测试（6 项，含规格第 4 节三项）；241 上一个系统（20261006）的干跑（真实账本与标签表 + 合成替身真值，不构造 H5Truth、不调用 `check_split`），rc = 0。
