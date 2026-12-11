# CL254 代码冻结记录

冻结时间：2026-11-18 10:14（+08:00，243 时钟），在训练集正式前向（10:14:40 启动）与 dev 真值读取之前。冻结之后不改代码。

规格：`SPEC_CL254_v1_1.md` `a3828752ca8c4c3929af4e9a4affb68d9f4900c7c72cfc139c01fe61fdfabefb`；补充 01、补充 02（审查方，11-18）。

## 1. 冻结的文件（SHA-256）

本任务新写：

| 文件 | SHA-256 |
|---|---|
| `code/cl254_core.py` | `e1457b229ba90e058362e79421c04207270e4c36fcec9d8fe7c874f270171ec0` |
| `code/cl254_train.py` | `3a64d931162a7516dc5fbe8b340863501ee5ac13b2cc2335d3785e27376b6cf3` |
| `code/cl254_dev.py` | `9459086a5c203177a487e5a51841bd3dba78a08772c3482ecfe12c27cce464b6` |
| `code/cl254_pack.py` | `e3477f13ad590057d460d51e5b16ff0c0a237d5b3e3e53ecd49c2501da9baa44` |
| `code/tests/test_cl254.py` | `281f99c998af6309d04c00260c14a66b24773314e5de6f5e9ea002bb19644319` |

沿用、未改（来自 CL248 / CL247 的代码目录）：

| 文件 | SHA-256 |
|---|---|
| `code/cl240_core.py` | `00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40` |
| `code/cl243_core.py` | `5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8` |
| `code/cl244_core.py` | `97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c` |
| `code/cl244_run.py` | `667a4efa702d9881910ef8a16e8c8def8113cd775e458ce90f3556516bef1702` |
| `code/cl247_core.py` | `4234d407a9d2a1a5632e5a5c21efb92f440e7ce5d563216a3a700adf1b65a4db` |

cl131 工具：tools_sha256 `914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26`（241、243、本机相同）。

配置与部署包：

| 文件 | SHA-256 |
|---|---|
| `deploy_cl254_train_v2.tar`（243） | `4f48a886a435e0bb46bdc6f8a920af96b0342f6c359f7df23c8c093b23e48ef1` |
| 其中 `config_train.json` | `942082a31095ac7b4e8caf3212dd0de0cc604dd6278ab7a3611945577b52cbae` |
| 其中 `bound_seed2.json` | `f8ef0dcbeb9ed7c8e9edf39d649e6940afca32f4212139b81ed92e97bcd1c0b6` |
| `deploy_cl254_dev_v2.tar`（241） | `95d04754d6a67ef8d395e249c471b6eef4bfa73b6e427dad0f7ec8433bf6f99d` |
| 其中 `config_real.json` | `5ded0a4c5a83613f3724bc51773313fd0655c3312cab33b0c6e6efbadb1117b4` |
| 其中 `a3_783.csv` | `b40aafc4dd72ec5abfb251dd8af8aeb876dc87c73397596c396a940b2691070d` |

各文件的完整清单见 `deploy_cl254_train_v2.sha256`、`deploy_cl254_dev_v2.sha256`。冻结的就是 11-18 02:30 起部署在两台机器 `v2/` 下的版本，前向路径核对、清点之后的两次空跑都用它；冻结时没有再改动。

## 2. 与补充 02 的关系

`cl254_train.py` 里的常量 `PATH_TOL_M = 1e-5` 与 `PATHCHECK.json` 里的 `criterion`、`pass: false`、返回码 3 对应的是规格 v1.1 原来的判据。补充 02 把判据改为 1e-3 m（全部 6 个模态、60 帧）且 Top-1 相同，并写明已有结果按新判据通过、不需要重做。因此没有改这个常量，也没有重跑核对；`pathcheck` 子命令不被 `run` 调用，这个常量不影响训练集部分或 dev 部分的任何数值。判据是在看到核对结果之后修改的。

## 3. 冻结前的测试与空跑

- 单元测试（任务书列出的那些，共 10 个）：本机、243、241 均 10 / 10 通过。
- 243 合成数据空跑（两个合成根目录，假模型，不用 GPU）：清点 → 前向 → 表 → 等待 dev 表 → 反向，返回码 0（`v2/dry2`；第一次空跑 `v2/dry` 在等待 dev 表 3 小时后按设计以返回码 5 退出，原因是当时 241 的空跑还没结束）。
- 241 空跑（替身真值，不构造 `H5Truth`，不读 dev H5 的未来字段）：返回码 0；无标签核对全部通过；六格之和与总量之差 0.0 mm。空跑里 G_dev10 与 CL244 不逐位相同是预期的（替身真值）。

## 4. 代码审查结论：dev 未来字段的读取路径

`cl254_dev.py` 中 dev 的真值只在第 149、162 行经 `cl131.scoring.H5Truth`（构造时先执行 `check_split`）读取；脚本里没有 `h5py` 导入，也没有对 dev H5 的其他打开。`cl254_pack.py` 只读缓存里的 S0 输入字段和账本 S0 输出。`cl254_train.py` 只在 243 上运行，那里没有 dev H5。
