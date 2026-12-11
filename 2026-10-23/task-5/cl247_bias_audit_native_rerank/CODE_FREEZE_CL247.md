# CL247 代码冻结记录（真值读取之前）

写于 2026-11-17 19:5x（UTC+08:00），执行方 Claude Code。规格 `SPEC_CL247_v1_0.md` `310613e7ee6d242c0d3a6453de226054516701334a449333036132beb38d4d8f`；派发 `PROMPT_CL247_bias_audit_native_rerank.md` `681aec7922720a4117a05deb63155172fa981ae4b2cbe1bb5a92663a836784d2`。

| 文件 | SHA-256 | 来源 |
|---|---|---|
| `code/cl240_core.py` | `00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40` | CL240 冻结文件原样 |
| `code/cl243_core.py` | `5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8` | CL243 冻结文件原样 |
| `code/cl244_core.py` | `97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c` | CL244 冻结文件原样 |
| `code/cl247_core.py` | `4234d407a9d2a1a5632e5a5c21efb92f440e7ce5d563216a3a700adf1b65a4db` | 新增（`grid_candidates` 照 CL245 `cl245_core.py` 的设计） |
| `code/cl247_run.py` | `5ecfe8d7bc5bff108c376e3e120f24ec259ccc8d3d4a90e4472d5075893b36d7` | 新增（两遍结构沿用 CL244 `cl244_run.py`） |
| `code/config_real.json` | `391d9aff413b3f0ca0a57207b66178d7f983587511c842c4b9e40840f6659194` | 新增 |
| `code/config_dry.json` | `1eade4bd5d82b969c0e40946440070ba7ab193fa5ff82c2fc772f86dd8ae15dc` | 新增 |
| `code/tests/test_cl247.py` | `f755addc3ea2b8afe14b448f16cf05fa199a5b35b499d6a41b0d2a4cbd6ce79a` | 新增 |
| `deploy_cl247_v3.tar` | `2a0031d5f15626156c43850a8364848f75c9b473c65904550ca6ff67a4878516` | 以上 8 个文件；241 `/home/thsxw/cl131/cl247_bias/v3/` |

运行时只读调用 241 上冻结的 v1.2 代码（`core.py` `933547df…`、`labels.py` `8aaa2dfd…`、`report.py` `96f85996…`、`features_v1.py` `aed1535f…`、`stat_inference.py` `f102a34b…`）与 CL244 的输出（`SUMMARY.json` `84aa7171…`、三个 `PER_WINDOW_s*.csv`），由 `config_real.json` 的 `files` 在运行开始时逐个核对。

冻结前已完成：
- v1（#348，17:39–）：测试 16 项通过，CL244 回放 15 项逐位一致；干跑在第 2 个系统的分解核对处停止——干跑用合成真值算 Dsw + Din，却与真实标签表 D 比较，属于干跑的假失败。修正为与同一真值重算的 D(a) 比较（恒执行），与标签表比较只在真实运行执行。
- 本机模拟环境（合成 dev 结构、账本、缓存，150 个窗口）全流程运行，另发现并修正一处干跑崩溃（CL244 未出手窗口 best 为空串）。
- v2（#354，18:19–19:51）：测试 16 项通过（含 `features_v1.last2_velocity` 对照）；CL244 回放 15 项逐位一致；三个系统的干跑（真实账本与标签表 + 合成替身真值，不构造 H5Truth、不调用 `check_split`）rc = 0，用时 1:31:56。
- v3（#376，19:54–19:55）：只把读真值之后的两类核对（CL244 逐位复现、分解恒等式）由"抛错"改为"记录标志"，避免核对失败时丢弃已读真值的全部输出、需要第二次读取；数据一致性核对（标签对账、真值跨种子一致、Top-1 一致、历史步长）仍抛错。测试 16 项通过，CL244 回放 15 项逐位一致；未再干跑（改动只删去两处 raise，本机模拟环境复验通过）。
