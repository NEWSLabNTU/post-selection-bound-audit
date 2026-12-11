# CL253 代码冻结记录（真值读取之前）

写于 2026-11-18 04:09–04:10（UTC+08:00，干跑结束之后、ssh_log #431 启动真实运行之前；本行的时间在启动后按 241 时钟订正过一次，其余内容未改），执行方 Claude Code。按规格 v1.1 执行：`SPEC_CL253_v1_1.md` `722f9ac2a54a61b9eb9d06025f92a8bbf7c7dd8878d2b420193cdb892285e154`；派发 `PROMPT_CL253_v1_1.md` `fe7396835b604fb9c6145f5898a7b0fafb37ca9fa1e87f23b804d62e64ead2ac`；修订 `AMENDMENT_01_CL253.md` `9d972de2d4a28f96d7ee76065aafc889b08d456a27649d73fc41ea42519ce213`。

| 文件 | SHA-256 | 来源 |
|---|---|---|
| `code/cl240_core.py` | `00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40` | 被绑定，原样 |
| `code/cl240_run.py` | `59f038e09a86734fa70638f65eb3e9c5f9a0aa9003f74d1f13db55ddc20e10ad` | 被绑定，原样 |
| `code/cl243_core.py` | `5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8` | 被绑定，原样 |
| `code/cl244_core.py` | `97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c` | 被绑定，原样 |
| `code/cl244_run.py` | `667a4efa702d9881910ef8a16e8c8def8113cd775e458ce90f3556516bef1702` | 被绑定，原样 |
| `code/cl245_core.py` | `d41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb` | 被绑定，原样 |
| `code/cl245_run.py` | `8619be90f12af7eee460009605e424b8761cacce2ed049e4eb45ffbe9be2b096` | 被绑定，原样 |
| `code/cl247_core.py` | `4234d407a9d2a1a5632e5a5c21efb92f440e7ce5d563216a3a700adf1b65a4db` | 被绑定，原样 |
| `code/cl248_core.py` | `2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de` | 被绑定，原样 |
| `code/cl248_run.py` | `c599b5e18785f7e8388db6fb60b10148c2ea14ff4f5ceaf46cd8f209a011c4c9` | 被绑定，原样（只随包携带；新驱动不导入它，CL248 v1.1 模式的代码段从它复制） |
| `code/cl253_core.py` | `e04ffb3f232609ebbd24c65346b313816028de9789edaed4accb54ccb8e0b9b2` | 新增 |
| `code/cl253_run.py` | `d3890adef2f7920abf4160db68b0e9a3bf1f93316ce10233e5ca29b55490205f` | 新增（以 `cl248_run.py` 为底本） |
| `code/config_real.json` | `b5aa34317069aff1b9d58fdd2899530bc2f9a0218c73a46589fceadcc03f5bff` | 新增 |
| `code/config_dry.json` | `b03c5ac30cfe16d8694fea1cbb55c81f69d5a8c78501d70e11d311ef4350d7a3` | 新增 |
| `code/tests/test_cl253.py` | `8a6ba7c92f03e0b07b2ac0370d70fc7503f03e581956cbb56239d509f6c54635` | 新增 |
| `deploy_cl253_v1.tar` | `a7d63bb123297c60f9c311a19d2566fea93a51b05856122c466f3368c69df057` | 以上 15 个文件 |

冻结前已完成（都不读真值，不构造 `H5Truth`，不调用 `check_split`）：

- 241 `cl253_swapinfo/v1/`（ssh_log #410，2026-11-18 01:53）：合成测试 6 项通过（`tests.log` `34f44523…`）。
- 同一目录的三系统干跑（替身真值公式与 CL245 / CL248 干跑相同），01:53:32 – 04:08:55，用时 2:15:23，rc = 0（`dry_out/SUMMARY.json` `6f282d2e…`，`RUN_CHECKS.json` `656e21f1…`）：
  - 规格第 1 节回归核对的干跑版：`C|F1`、`CG|F1`、`S|F1`、`CGc|F0`、`Sc|F0` 五列逐窗总收益与基线，对 241 上 CL248 v1.1 的干跑输出 `cl248_fwdinfo/v2/dry_out/PER_WINDOW_TOTALS_s*.csv`，三个系统全部逐位相同；每折的 α、C 的 λ、CG 的 λ / τ 也相同。
  - H̄_nat 对 CL247 干跑 `SUMMARY.json`（`cl247_bias/v2/dry_out`）8 / 8 逐位相同。
  - 用 CL240 的供体重算的换对象供体安慰剂上界，对 CL245 干跑的 `A_etilde0`（同一替身真值、CL240 代码路径）每个系统与三系统均值逐位相同。
  - B 部分运行内核对（选出的 (α, λ) 单独成网格、τ = −∞ 时 CG 逐窗等于 C）三个系统通过。
  - D 部分"e′ = e 走安慰剂路径"：干跑的替身真值不是 float32 可表示的数，有 6 / 5 / 0 个窗口不逐位相同，最大差 5.7e-14 mm（真实运行中照实记录，不作为中止条件）。
- 本机（不连 241，不读任何真实数据）：合成测试 6 项通过；用合成的窗口结构与合成账本把 `cl248_run.py` 与 `cl253_run.py` 各跑一遍，五列总收益逐位相同；把参照值改动 1e-9 后新驱动以 rc = 4 停下，只写 `REGRESSION_FAILED.json`。

已知的一处表述问题（不影响真实运行）：干跑时 `RUN_CHECKS.json` 中 `all_identical` 一栏写成了干跑标记字典而不是布尔值（Python 的 `and` / `or` 返回操作数）；真实运行时该表达式的值是布尔值。冻结后不改。

冻结之后不改代码。真实运行只做一次。
