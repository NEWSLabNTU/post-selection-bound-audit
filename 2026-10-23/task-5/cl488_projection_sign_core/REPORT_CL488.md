# CL488 · 冻结前锚点第 1 步

**通过。** 8 项合成测试通过。三颗种子的干跑比较覆盖 2,806 个标量，差异 0 项。全程使用合成目标，正式开发集锚点留待另行派发。

## 比较范围

CL474 历史干跑仅保存完成日志和返回码。此次调用绑定版本的 analyze(dry=True) 单独遍历生成参照，先写 reference_dry.json，再独立遍历生成 candidate_dry.json。两条路径共用原版合成目标、模式选择函数与伴随表字段定义。历史执行没有可供比较的聚合快照。真实开发集结果、全量正式窗口和未来站点未参加此项比较。

| 对象 | 实际比较的标量 |
| --- | ---: |
| 20261006 · 三口径 × 三动作组的完整伴随表 | 684 |
| 20261006 · 锚点摘要、供体序列与合成目标摘要 | 23 |
| 20261007 · 三口径 × 三动作组的完整伴随表 | 684 |
| 20261007 · 锚点摘要、供体序列与合成目标摘要 | 23 |
| 20261008 · 三口径 × 三动作组的完整伴随表 | 684 |
| 20261008 · 锚点摘要、供体序列与合成目标摘要 | 23 |
| 三种子伴随表等权平均 | 684 |
| 主格平均一致率 | 1 |

递归比较键、类型与数组长度。标量包括 1,999 个 float64、792 个整数、9 个布尔值和 6 个字符串。浮点按 8 字节比较。原始差异清单为 run_241/comparison.json，两份聚合原文为 run_241/reference_dry.json 和 run_241/candidate_dry.json。

## 新统计量 · 仅合成目标

L、K、p 分别为损失侧命中比例、余项界认证比例和 1 mm 主格符号一致率。D ≤ g 保证增益侧一致，单列为实现自检。

| 种子 | 窗口 | L（命中/损失） | K（认证/主格） | p（命中/主格） | 增益命中/增益 | 带内动作 | g=0 | 零误差窗帧对 | 空池窗 |
| --- | ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| 20261006 | 117 | 0.898901 (409/455) | 0.938202 (835/890) | 0.948315 (844/890) | 435/435 | 55 | 0 | 0 | 0 |
| 20261007 | 117 | 0.898383 (389/433) | 0.946844 (855/903) | 0.951274 (859/903) | 470/470 | 48 | 0 | 0 | 0 |
| 20261008 | 117 | 0.895745 (421/470) | 0.915462 (823/899) | 0.945495 (850/899) | 429/429 | 76 | 0 | 0 | 0 |

三种子等权均值 L = 0.897676，K = 0.933503，p = 0.948361。三个种子的最大正超界量分别为 0.0 / 0.0 / 0.0 mm。

| 种子 | TV_own | TV_donor | 本窗 Δ（负、零、正） | 供体 Δ（负、零、正） |
| --- | ---: | ---: | --- | --- |
| 20261006 | 0.898901 | 0.312842 | -0.898901 / 0.000000 / 0.898901 | -0.312842 / 0.000000 / 0.312842 |
| 20261007 | 0.898383 | 0.355094 | -0.898383 / 0.000000 / 0.898383 | -0.355094 / 0.000000 / 0.355094 |
| 20261008 | 0.895745 | 0.330319 | -0.895745 / 0.000000 / 0.895745 | -0.330319 / 0.000000 / 0.330319 |
| 种子均值 | 0.897676 | 0.332752 | -0.897676 / 0.000000 / 0.897676 | -0.332752 / 0.000000 / 0.332752 |

逐种子 B 与带内 D 分布、切换拆分、Top-1 对照、供体分类计数、窗口聚类区间及 NA 复制数均见 run_241/new_dry.json。

## 合成测试与真值门

首次执行记录见 run_241/first_run.log。每行是一项实际执行的测试方法。

| 测试方法 | 已比较内容 |
| --- | --- |
| `test_all_primary_variants_and_distributions` | L/K/p 与分子分母、增益侧、切换与未切换两格、Top-1、B 及带内 D 的分布项。 |
| `test_cluster_intervals_and_site_mean` | 两个相同窗口下五个统计量的全部复制及区间；混入零贡献窗口后缺类记 NA，单种子和窗口集合不同时的合并规则。 |
| `test_geometry_and_analytic_band` | 四个删除动作和基线的 D、g、B，切换、零左边界、g=B 右边界、带内外、双侧界与大位移分支。 |
| `test_matched_donor_support` | 增益/损失三符号计数、三个差值和 TV；加入空池及全空池时主格、同支持表和伴随表供体格。 |
| `test_mean_of_seed_ratios_and_qualifier` | 不同种子分母下的等权均值、精确 0.80 边界和跨档标记。 |
| `test_modes_and_exact_ties` | 并列含概率赢家、并列不含赢家、唯一最优和模式编号切换。 |
| `test_strict_cuts_and_tiers` | 恰为 ±1 mm 及相邻浮点值，精确 0.50/0.80 和略低于边界的大整数比，零分母。 |
| `test_zero_error_counterexample` | 29 帧无位移与最后一帧零误差；两个动作的 D、B、零投影，窗帧去重，无合格动作的窗口排除。 |

run_241/gate_calls.json 记录 H5Truth = 0、check_split = 0、HDF5 文件打开尝试 = 0。计数覆盖合成测试和两条干跑路径。CL488 未写共享 DEV_TRUTH_ACCESS_LOG.md。没有执行冻结、时间戳或第 2 步。

主机及版本见首次日志首行。配置 stride = 25。计算与作业退出码分别为 0、0。241 记录开始 2026-11-22T15:13:22+08:00、结束 2026-11-22T15:14:23+08:00，用时 1:00.93，峰值常驻内存 126,624 KiB。

run_241/source_before.log、source_after.log 是运行前后七份文件的核对原文。run_241/bindings.json 记录原版依赖实测 SHA。

## 运行前绑定

以下清单在首次运行之前写入报告，原文字节保存在 CHECK_SHA256.before。

```text
fa00ddd23e986c6e461349913ec178fdb1cf6310e7ef30309997e6386647aa3c  IMPLEMENTATION_SPEC_v1.md
67a947f1ea1b63dbfa9531065381027d3f587f0ff3749eae3334b277743cc685  cl485_core.py
74cd5ee88a731fd9cc0ac480b7be99a894d515e13f213d56ea7f79a824631106  test_cl485_core.py
ba23a1a58acab6ff0a089eba0b0eb8a7a2fcdd6cf169e42cd1466c7e570e09ed  check_step1.py
e950aaeb96c3c4251882c774c8ba44271b68f2e8ed0b0a4999fbd8b4f6b704f3  run_once.sh
16b82172e1111a5fb89e32157c98f852fa3c969b0364d7a8a810279f21eb3fcb  PROMPT_CL488_cl485_core_and_anchor_step1.md
3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b  ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md
```

## 输出文件 SHA-256

以下为 241 原始输出的摘要。本报告本身和其余交付文件的最终摘要另列在 SHA256SUMS_CL488.txt。

```text
9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa  run.rc
9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa  calculation.rc
0c5cd556ac8df1bf516e459c1722b74b8d5b2a7573144e6f51ff9d2d290f1a3a  run.time
b7010e99fd0dabe8872075ceb67757192c698a9ce185ecc7c8cc9b2ae0676c7a  started
59e63dc969e98338f72f747432a47a1d03b45d8833f5af05fa5364b4decceef9  ended
e32daa901c25c15b3b567d58403720ff8449a7dbedd788a7fabb2a01c424401f  source_before.log
e32daa901c25c15b3b567d58403720ff8449a7dbedd788a7fabb2a01c424401f  source_after.log
8c5cd374f0c8fd739192cf70078aa1e8cb878cbc753bdff1c82f73f776dcad5d  gate_calls.json
9f3d3beab2e4f19f71d25f10febdf3318f46475042e19c306f17ffda2670c102  bindings.json
0250b75576fac159031e5b6fe877989b23f74f7ff38a5ef06fa1e0b14a86452d  first_run.log
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  launcher.log
811c761f50c42ff92c10150f486f11d219d250ae6ad7f4fc7893cfc773128dfe  gpu_before.log
7ae5895b9efcf4f2b29d8463f27efe6d61d5b3d9b451b86ae7900704f3e668ef  new_dry.json
6f6f3079cbdd4e8882e36e0489df2f156853f8c071f3d62fb95817bba3b97217  candidate_dry.json
6f6f3079cbdd4e8882e36e0489df2f156853f8c071f3d62fb95817bba3b97217  reference_dry.json
8da95676bfbf550730307a4d072870806b0d90e46e1246c41da4038ca0a34bb4  comparison.json
```
