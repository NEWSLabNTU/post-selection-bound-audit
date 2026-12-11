# CODE FREEZE — CL1005 AutoBot 多对象补充分析（nuPlan 开发集，探索性）

- 设计页：`T5\cl1005_multi_object_design\DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md`，SHA-256 `20dcab0f4d7b7e359e93870bb424375fb32b636d9854b8eea0e134bba16f904e`（开工时实测一致）。
- 冻结于 2026-12-11 15:2x（+08:00），在第 84 条访问日志和真实运行启动之前。冻结后不改代码；真实运行只做一次，失败即停下报告。

## 冻结的文件（241 `/home/thsxw/cl131/cl1005_multiobj/v3/`，本机 `code\`）

| 文件 | SHA-256 |
|---|---|
| `deploy_cl1005_v3.tar` | `d1392e2073f563ac69285951287b59a98b7a18137c10932b4719d1921ac4ae88` |
| `cl1005_run.py` | `c986f6b56516047e960abb3b079ffd61010df0a91d00599d8bd40113d85f6b28` |
| `cl1005_core.py` | `4bd5962d8070742bd8bf9eb389ae7df68d7370163b019cf241fd49084a8abae4` |
| `config_real.json` | `54eca2883270d60e3b919d96b026219fd2dbcd5b6d62a81eb5b2b0fc8ed12cd3` |
| `config_dry.json` | `07bc150fca209c13adcf63b253185def2f6e24bf7736f4734bbf1fd9934fe627` |
| `tests/test_cl1005.py` | `da4d74e29c4259e53edc7e4f4470b53fdf9d0e42f33a097b0864211f418ddd28` |

另 14 个绑定文件原样取自 CL259 的 `code\`（cl240_core/run、cl243_core、cl244_core/run、cl245_core/run、cl247_core、cl248_core/run、cl253_core/run、cl259_core/run），SHA 与 CL259 一致，由 `config_real.json` 的 `bound_code_sha256` 在运行时逐个核对。

## 版本经过（干跑用替身真值，没有读真值）

| 版本 | 改动 | 干跑结果 |
|---|---|---|
| v1（tar `5e18851d…`，`cl1005_run.py` `a9dcb239…`，config 线程 8） | — | 在 20261006 第一项回归停下（退出 4）：`total|baseline` 逐位相同，`total|C|F0`、`total|CG|F0` 不逐位相同 |
| v2（tar `2cd52679…`，代码同 v1，config 线程 4，环境 `OMP/MKL/OPENBLAS_NUM_THREADS=4`） | 线程数 8 → 4，与 CL253/CL259 相同；岭回归的末位随 BLAS 线程数变 | 三颗都通过全部回归和第 4 节第二项；三颗合并时 `cl253_run.avg_tree` 遇到一颗有值、另一颗为 None 的标量抛 TypeError（退出 1） |
| v3（本冻结） | `cl1005_run.py` 加本地 `avg_tree`：同 `cl253_run.avg_tree`，但遇缺值返回 None 而不报错；加一项单元测试（共 8 项） | 退出 0，56:08；三颗全部检查为 true（`results\dry3\dry_out\RUN_CHECKS.json` `2ea9d1e2…`） |

检查本身三个版本都没有改。

## 检查（失败即停，不改检查）

1. 第 4 节第一项（标签无关，`check1`，在 v1 目录用 v1 代码跑；`check1` 这段代码 v1 到 v3 没有改动）：三颗全部 2,915 个窗口、各 16,088 个单动作组合，张量与 `cl131.semantics.build_actions` 逐位相同；CPU 前向与账本输出最大 |Δxy| 分别 8.96e-5、3.70e-4、1.99e-4 m，Top-1 变化 0（容差 ≤ 1e-3 m 且 Top-1 相同，CL135 §4 所引 11-11 裁定）。`v1/check1_out/CHECK1.json` `292a7c5f…`。
2. 真实运行内、任何组合前向之前，逐颗：baseline、C|F0、CG|F0 与 CL259 存档逐位相同；贪心第一步对 200 个先验与 `cl259_core.pick_dhat` 分数逐位、动作相同；由第一步重建的 S(F0) 合计逐窗逐位等于 CL259/CL253 存档、出手集合相同；经 k 路径的 S_1 出手与收益逐位等于 S(F0)（第 4 节第二项）；H_1 等于 CL240 `H`，H′_1 等于 CL240 `Hp_donor` 与 CL253 `D|H_swap_donor`（逐位）。任一不过写 `CHECK_FAILED.json` 退出 4，不做组合前向。
3. 标签对账：重算单动作真值收益与标签表 D 的最大差 ≤ 1e-6 mm。

## 运行设置

241，只用 CPU（`CUDA_VISIBLE_DEVICES` 为空），torch 与 BLAS 线程都是 4，`nice -n 19`；输出 `/home/thsxw/cl131/cl1005_multiobj/real/out/`（SUMMARY、RUN_CHECKS、逐窗标量），逐帧误差、r̂ 与真值坐标只在内存里。
