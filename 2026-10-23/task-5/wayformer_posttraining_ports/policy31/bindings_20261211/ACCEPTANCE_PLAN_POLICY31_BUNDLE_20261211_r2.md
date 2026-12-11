# Wayformer nuPlan 31 槽开跑前验收计划（证据引用校订）
Tier 1 - 若验收错，会把合成接口验证误当成真正可用的生产运行；保留原输出，停在放行前核查。
Action: none
本版只校订引用与一处登记摘要抄写，不改原验收属性。原预跑计划按 C08 保留。

范围：负责人仅要求准备正式候选包，并在 241 CPU 上以合成三片走一次同一个入口。正式配置不执行，真实评分数据及留出均不打开。下列反例用于验收设计，不改变已生成回执或生产文件。[C01][C02]

## 同一入口与单次演练

共用已绑定启动模块 `policy31.bindings_20261211.bound_launch`（摘要 bbf006e84f15660d0350b5db791dabbac737026bde9d4aadfa3754e84367e91c [C06]），按相同参数接口依次调用 `--stage convert` 与 `--stage fit`。合成用单独签名配置、241 CPU；正式候选配置摘要 d576452a7cad5de61ebfc5860a0052b1716a1d1ff23ca68f2887d0f72aba1cd0 [C07]，其中真实模式需要对应批准文件及正式访问记录，不在本次演练范围。验收 A1/A2/A3 分别用该入口的 `require_six_equal`、`require_31_rows`、`require_numeric_delta`。[C06]

合成使用新目录、独立生成的输入和小运行预算；要看到同一入口从打分格式转换、三片组装、策略读取，到 own、V-add、V-loso 的选择及报告落盘。CPU、合成 cohort 和小预算是明确差异，不把它们当真实数据验收、完整 GPU 显存测量或正式放行。[C01][C02][C06]

| 编号 | 检查与期望来源 | 一个符合情形 | 一个单点违反（其他字段不变） | 必记证据 |
|---|---|---|---|---|
| A1 | 以 v1.2 own 为唯一对照[C02]；V-add、V-loso 各自重建的三颗 G_direct 动作、三颗选择，共六个文件逐字节匹配。诊断目录和共用重建目录分开；不比较诊断输出和 own。依据 CL224 冻结记录及此前审核通过的适配。 [C02][C05][C06] | 每个变体的六个相对路径齐全，每个文件与 own 的同路径精确匹配。 | 仅改 V-add 的 20261007 G_direct 动作 CSV 中任一字节；验收必须拒绝该对比，其余文件仍可匹配[C06]。 | 两组各六个相对路径、匹配结论，任一差异触发不验收。 |
| A2 | 按冻结的 Wayformer 31 槽规则逐窗数替换行；可替换窗的 D 行为 31，R 行为 31×L；L=0 不产策略 D/R 特征行[C01][C06]。用合成输入的各窗 L 算合成期望；正式只比较已核回执中的 2915/1915 窗、替换 2484681 行、删除 59365 行以及每窗公式[C04][C06]。必须看列宽 111/43，不把所有实际删除动作数等同于策略删除训练行数。 [C01][C04][C06] | 合成某个可替换窗 L=2，替换 62 行、删除 31 行；三颗按同一窗和动作索引装配，shape 与总行数一致。 | 只把该窗记录的替换行数从 62 改为 61；验收必须拒绝，不能用别窗多一行抵消。 | 输入窗数、可替换窗数、每窗公式、R/D 总行数、列宽和三片对齐摘要。 |
| A3 | 正式锁定的全精度 Δ=2.4881979157507845 mm，每个模式读到的实参和回写 CONFIG 中的数值一致；合成也传相同数值，不用 synthetic 默认值或 AutoBot 数值。依据 CL1001 锁定件。 [C03][C06] | own、additive、loso_mean 的实际输出 CONFIG 均保持该数，记录同一来源。 | 仅把一个模式实参改为显示值 2.488；校验拒绝，其他两个模式不变不能补救[C06]。 | 三个模式的 CONFIG 精确数值，或在读取输入前拒绝。 |

交付：保留实际调用、入口和配置的预跑摘要、合成输出与报告回执，明确例子/反例是验收定义还是实测；不能宣称已执行未运行的反例。接受本验收只说明合成路径符合所列属性。真实仍须审核确切绑定、登记每次访问、负责人按声明范围批准，再读取相应打分或拟合。[C02][C05][C06]

```claims
C01 | sha | cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C02 | sha | cl224_policy_label_variants/FREEZE_RECORD_v1_2.md | 3d809ffc4090c783d286313cb9997bf626821af1ddd820c1936dc73ce95c0577
C03 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/delta_wf_lock_real_01/DELTA_WF.json | de864fdda84cf37d0a26027d393a39b78ed9cd83cd56395117c4e17c273a751e
C04 | sha | cl131_post_seed2_tools/phase_b/ssh_log/6785_10.4.42.241/stdout.txt | 1069a40df0535c4d42e550ce69d6e4986d3959f957115214c27b94bf2d594494
C05 | sha | wayformer_posttraining_ports/policy31/bindings_20261211/WAYFORMER_NUPLAN_POLICY31_PREFIT_BINDINGS_20261211.md | 57463e084999cf00524178e6701c3d34ed729f3b91f4b51392a17546f442631b
C06 | sha | wayformer_posttraining_ports/policy31/bindings_20261211/bound_launch.py | bbf006e84f15660d0350b5db791dabbac737026bde9d4aadfa3754e84367e91c
C07 | sha | wayformer_posttraining_ports/policy31/bindings_20261211/FORMAL_PROFILE_CANDIDATE.json | d576452a7cad5de61ebfc5860a0052b1716a1d1ff23ca68f2887d0f72aba1cd0
C08 | sha | wayformer_posttraining_ports/policy31/bindings_20261211/ACCEPTANCE_PLAN_POLICY31_BUNDLE_20261211.md | 00fd5cc041ada0d3885f39ab51e80773ac5a55d5c3bbc0e7f7779ae25f0f152b
```
