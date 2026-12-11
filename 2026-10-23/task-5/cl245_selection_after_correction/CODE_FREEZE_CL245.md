# CL245 代码冻结记录（真值读取之前）

写于 2026-11-17 17:3x（UTC+08:00），执行方 Claude Code。规格 `SPEC_CL245_v1_0.md` `097348a29e994a90f1d1739c153f27b9274ec7e0f818d85b4475344e9c933e0e`；派发 `PROMPT_CL245_selection_after_correction.md` `fa7f1045a31813a3c9a0df9beda06a644cfd0b2fc3a62cdedafb0bc48974733d`。

| 文件 | SHA-256 | 来源 |
|---|---|---|
| `code/cl240_core.py` | `00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40` | CL240 冻结文件原样 |
| `code/cl240_run.py` | `59f038e09a86734fa70638f65eb3e9c5f9a0aa9003f74d1f13db55ddc20e10ad` | CL240 冻结文件原样（用其 `Agg`、`summarize`、`read_wq`、`load_module`、`strip`） |
| `code/cl243_core.py` | `5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8` | CL243 冻结文件原样 |
| `code/cl244_core.py` | `97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c` | CL244 冻结文件原样 |
| `code/cl244_run.py` | `667a4efa702d9881910ef8a16e8c8def8113cd775e458ce90f3556516bef1702` | CL244 冻结文件原样（用其 `load_env`、`paired`、`strip`） |
| `code/cl245_core.py` | `d41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb` | 新增 |
| `code/cl245_run.py` | `8619be90f12af7eee460009605e424b8761cacce2ed049e4eb45ffbe9be2b096` | 新增 |
| `code/config_real.json` | `6f6afd0eb8bca57bdc1a59269f16c1de04f43fcbccbc55bdbe0a5e6f20e2602e` | 新增 |
| `code/config_dry.json` | `c521c6f63f4362185ee07a2139007ab24ee3a91563fc6d5ff0f6d67fda1459a5` | 新增 |
| `code/tests/test_cl245.py` | `602a04ab04bbe6c5c5440c72c4265c54586ef5f9c94a5222a4d94173d6b4573b` | 新增 |
| `deploy_cl245_v1.tar` | `18d29fababd8e1ef8958133c94a1b0cf9829416a394b3c87e156542f09e0b615` | 以上 10 个文件 |

运行时只读调用 241 上冻结的 v1.2 代码与特征表、标签表，以及 CL240、CL244 的输出（`SUMMARY.json` 与三个逐窗文件），由 `config_real.json` 的 `files` 在运行开始时逐个核对。

冻结前已完成（#337，2026-11-17 16:39–17:29）：
- 241 上合成测试 6 项通过；
- CL244 回放：用 CL244 的逐窗 C-med（P10）收益，经"恒不出手的 S-PI-c"总收益代码，3 个系统与三系统平均的 U 及带与 CL244 逐位一致（4 / 4）；
- 三个系统的干跑（合成替身真值，不构造 H5Truth、不调用 `check_split`），rc = 0，用时 49:49。
