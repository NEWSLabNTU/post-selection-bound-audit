# CL417 tight/wide 来源、剔窗结果与科学解释复核
Tier 1 - 错误会影响 dev 描述性结果和论文解释；保存原件，按冻结来源和方法复核。
Action: none

采用本机 research-core（摘要前缀 2c40ce9e8df2）和 research-analysis；按 ENVIRONMENT 的 v5 规则提交。本件是既有结果的独立审阅，不派发新实验、不修改生产代码或增加测试/检查器。离线计算保存在 analyze_delivery.py 和 recomputation.json。[C01][C02][N01]

## 决定

接受本次交付作为冻结 §3、§4 的 tight/wide 普查与首对剔窗结果。已核材料中未发现改变来源权限、配对支持、计数或冻结统计口径的实质问题；本项可以计为完成，纳入 dev 结果及论文附录。无需因此补跑模型、评分或新增敏感性分析。[C03][C04][C05][C06][C07][N01]

这一判断依据来源和计算链审阅、逐窗安全状态重数、覆盖重数及点值算术复核。并不声称本机重跑了现场距离匹配或从逐窗得分重聚合：原坐标按授权留在 243，原逐窗评分切片位于 241，本轮没有回取它们或连接服务器。[C02][C06][C07][N01]

## 来源与实际执行

| 项目 | 实际依据 | 独立判断 |
|---|---|---|
| 授权及血缘 | 已批准接续件；ACCESS_STARTED 的授权摘要、成员清单、锚点、SDK 和实际驱动摘要；打包驱动与运行绑定相同 | 来源按本次明确批准的 DB 历史锚点范围执行。22 件本地交付产物及交付索引所列原始 SSH 文件逐件摘要一致。[C02][C03][C08][C09] |
| 投影覆盖 | PROJECTION_RECEIPT 与 #5786 | 69,149 个训练场景锚点加 2,915 个 dev 窗，共 72,064 个登记锚点；564/146 条训练/dev 录制，6,588 个 DB。三名单锚点为 69,149 / 58,149 / 57,649，不混同训练样本计数。[C08][C10][C11] |
| 位置与时间 | run_db_anchor_census.py:276、301；绑定的 SDK 查询函数及地图查询 | SQLite 只读连接；用登记 token 对应的 EgoState.waypoint 与 lidar 时间。按同 token 的地图元数据核对应城市平面，未采用 scene-relative 坐标。连接复用替换的是 SDK execute_one，SQL 和 EgoState 构建保持原函数口径。[C06][C12][C13][N01] |
| 普查规则 | run_db_anchor_census.py:335、364 及后续三态聚合 | 时间使用闭区间候选，距离按含等号阈值；成员归属保留，核实命中优先于不可判定，车日同样聚合。两档对应冻结规则。[C04][C06][C14][C15][N01] |
| 不可判定的来源 | PROJECTION_RECEIPT | 记录的未认证项为 dev 260 锚点、训练 3,500 锚点的城市认证；没有报告缺 ego 点、非有限值或时间冲突。260 不能直接当作不可判定窗数：还需在时限内有可能匹配的候选，故 m0 最终为 101/146。[C02][C10][N01] |
| 剔窗与聚合 | run_tight_wide_aggregate.py；绑定 reporting.py、sources.py、d5.daily_tables、d5_reports.point | 沿首对原切片，按本档 m0=1 在两臂剔除相同窗；先窗差、再录制均值、日均值和块均值，Y 翻号，e 为两目标块等权。现有实现与冻结估计对象相符。[C04][C07][C16][C17][N01] |
| P6 | 两写入者关闭回执、P6 原件和 SSH 包装器顺序 | 聚合于 #5793 结束，后续 #5796、#5797 等复核在后；P6 状态 pass，各地条目与同一基线清单一致。使用包装器顺序，不拿两台主机的本地钟直接排先后。[C02][C18][C19] |

## 数字核对

以下计数是从逐窗安全状态和冻结身份表独立重数，未直接照抄汇总表。两档三名单各块的三态窗数/日数、分母、比例、命中训练录制数及安全键一致；tight 命中包含于 wide。[C02]

| 档 | m0 命中 / 核实未命中 / 不可判定 | 命中 X/Y/其余 | 剔后共同窗 | 剩余录制/车日 |
|---|---|---|---|---|
| tight | 10 / 2,804 / 101 | 0 / 1 / 9 | 2,905 | 146 / 40 |
| wide | 71 / 2,698 / 146 | 2 / 1 / 68 | 2,844 | 146 / 40 |

三指标的覆盖一致：tight 的 X/Y/其余窗数为 915/699/1,291；wide 为 913/699/1,232。录制分别保留 46/35/65，车日 16/10/14，没有剔空日。不可判定窗保留。[C02]

下表点值来自绑定的全精度聚合结果；本轮独立复算 e=(e_X+e_Y)/2、与首对原值的差及最大变化，并将原支持点值与既有终局原件逐项对照。24 个剔窗后点值（两档×三指标×四个量）已逐项核对算术；这不替代原始逐窗到块均值的另一次重算。[C02][C05][C20][N01]

| 指标 | 首对原 e | tight e | 相对原值 | wide e | 相对原值 |
|---|---|---|---|---|---|
| J | −2.590457144650 | −2.562181436990 | +0.028275707660 | −2.263941324635 | +0.326515820015 |
| H | −2.512119510774 | −2.481255875082 | +0.030863635692 | −2.412292164677 | +0.099827346098 |
| Hdel | −1.441733167023 | −1.381683297108 | +0.060049869916 | −1.294024984542 | +0.147708182481 |

单位 mm，上表展示 12 位小数，运算保存原浮点全精度。三项 e 最大绝对变化为 wide J 的 0.3265158200147775 mm，交付的 +0.327 mm 舍入正确。这个最大值限定于 e；不是 e_X、e_Y、c 全部量的最大变化。[C02]

其他点值均已核对，值得写入解释的细节有：[C02][N01]

- tight 未剔 X 窗，三项 e_X 均与原值相同；两档均剔同一个 Y 窗，故各指标两档的 e_Y 相同。wide J 的变化来自 e_X 增加 0.5964802247097918 mm 和 e_Y 增加 0.056551415319763265 mm 的等权平均。[C02]
- c(J) 从 14.075709143105858 变为 tight 的 13.665927017279431、wide 的 13.748184683664409 mm。H 的 c 从 0.08616118691412732 变为 wide 的 −0.08431023936289225 mm；因此不能把“三项 e 未翻号”扩写成“所有点值均未翻号”。[C02]
- X 块 mX 残余命中两档均为 0，Y 块 mY 两档均为 1。后者安全键为 2021.05.13.23.44.53_veh-35 的登记窗，匹配训练录制 2021.05.14.00.01.18_veh-30，cross_date=true。属于不同日期标签的邻近，不反驳按登记编号/日期执行的删表。[C02][C04][N01]

## 对现有结论的影响

**可以增加的结果句：**“按冻结的 tight/wide 历史锚点时空邻近定义，分别剔除原训练池核实命中的 10 和 71 个窗后，首对 J、H、Hdel 的 e 点值仍为负；两档对三指标 e 的最大绝对变化为 0.327 mm，全部录制与车日仍有有效支持。”这是预定描述性敏感性，不是新增方向显著性结论。[C02][C04][N01]

我的科学判断：这表明首对负点值在剔除本次核实邻近窗后保留。wide 的 71 个命中中 68 个位于其余对照块，直接进入 e 的目标块合计剔了 3 个窗；因此要分别看 e 与 c，不能用总剔窗数夸大对主对比的扰动。[C02][N01]

两对终局继续是 J、H 未达冻结精度目标，Hdel 达精度目标但方向未定。原因是本项按冻结条款只重聚合首对点值和覆盖，没有更改两对主估计或其带。首对与第二对的异号点值及训练随机路径解释仍需保留；本项提供的是不同来源的支持敏感性证据。[C04][C20][N01]

101/146 个不可判定窗按规则保留，故本项结论范围是“已核实的历史锚点邻近集合”；不把它改称已排除所有共同观测或已识别暴露机制。无需为这句范围说明追加测试或重新认证城市。本轮把预定缺项完成即可。[C02][C04][N01]

## 阅读与计算边界

已读：交付报告全文、索引和本地原件；普查与聚合驱动全文、启动脚本的执行逻辑与内嵌输入身份；SDK 两个实际查询、冻结 §4、原日级聚合与点值函数；投影/访问/关闭/P6 回执及对应 SSH 记录。复用了同摘要的既有设计和终局解释，不重新审计无改动训练链。[C02][C03][C04][C06][C07][N01]

本机计算：22 件交付原件及所列 SSH 文件摘要、逐窗三态与车日状态、各块覆盖、命中键/包含关系、24 个剔窗点值相关算术与原值对照、最大 e 变化、P6 基线条目一致性。计算未发现差异。没有读取现场坐标、原始 DB、真实标签或远端逐窗评分；因此不把这些未重算部分写成独立数值重跑成功。[C01][C02][N01]

```claims
C01 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\review_results\analyze_delivery.py | 771c38f4f2c001f1cd1c7db9676316da427d080f98eb466b18ad4e1e86ae76e2
C02 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\review_results\recomputation.json | dd71cb5e4ec32ed4c53c2846f7d4ca991fc4879fa566961dab3409022c9ca53e
C03 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\executor_delivery\TIGHT_WIDE_DELIVERY.json | 3b231a18b0db2398d135fb5668f4b3a26acc4fe798d0d1be956e55187b5b6bb6
C04 | sha | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
C05 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\executor_delivery\TIGHT_WIDE_EXCLUSION.json | 0f84c02e6108065fbd0d2c80cfcc29364a96c47cbb9b4139bf3b1cbc055330ea
C06 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\executor_delivery\run_db_anchor_census.py | 4f3f150eb5caf728c59d6995c069fb11de11d1b1b5a133ad274cd6b1bd440ba0
C07 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\executor_delivery\run_tight_wide_aggregate.py | 2559e8f8b1ca707b825cc380a5faa704995c073c9c3a2e70b3546a9a706691e2
C08 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\executor_delivery\ACCESS_STARTED.json | c5ddcd09128d6c0b15b6fed12a676fc8500e7957ebe757dcf832d6713e285639
C09 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\CONTINUE_DB_ANCHOR_CENSUS.md | d8a5bdb6569026271920b58a221dc7390285fc6006da2a543c9932b10d6f4641
C10 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\executor_delivery\PROJECTION_RECEIPT.json | df85dd7e93a8fe423c2f6b5e0fc37e72e70be038d363eb1c5740eda5813ae5e4
C11 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5786_10.4.42.243\stdout.txt | 43ae312a4720d3434a8c820cdb711f18fa5686edef6c1e38c3c8ca5fe4793378
C12 | line | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\executor_delivery\run_db_anchor_census.py | 276 | contains "mode=ro"
C13 | line | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\executor_delivery\run_db_anchor_census.py | 301 | contains "state.waypoint"
C14 | line | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\executor_delivery\run_db_anchor_census.py | 342 | contains "math.hypot"
C15 | line | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\executor_delivery\run_db_anchor_census.py | 364 | contains "bisect.bisect_left"
C16 | line | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\executor_delivery\run_tight_wide_aggregate.py | 77 | contains "d5.daily_tables"
C17 | line | T5\cl770_cl417_eval_implementation\cl770_production_binding_fix_01\upstream\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5.py | 73 | contains "def daily_tables"
C18 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\executor_delivery\P6_after_terminal.json | 875f4dc9b5bcb37ab8afd79637fa0cb78ca7e1b0c72ed899db1ac168ed4d4b91
C19 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5797_10.4.42.241\stdout.txt | a3143e5108426bdc9f42d4566f4ed45a6b2fb3da1e64bc13bbb657e3a53fcdcc
C20 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\terminal_report.json | 69afbf4895a37d86a949f6f3d750446ef2e2052b181b0a77a7ab1ebbebd5641a
N01 | nocode | 审阅范围、科学解释与本次处置；不将身份核验和算术复核冒称现场距离或逐窗评分的独立重跑。
```
