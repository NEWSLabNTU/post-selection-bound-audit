# Headroom 排序关联审计最小修订候选 v0.1

状态：`DRAFT_NOT_APPROVED`。本文件不修改或替代任何冻结登记，不构成 confirmation、训练或服务器执行授权。拟对齐的正式文件为 `EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_2.md`（SHA256 `9e69eb484969e2f9bf224880da41befdcbb4d35f8c71eeacc8a0110b504c9583`）与 `STAT_INFERENCE_REGISTRATION_V1.md`（SHA256 `a7cbd8224031560805994ebc0d566ac164a5eb42b26d05e2a95c79493cfac2ca`）。

## 1. 唯一主命题与边界

本轮把宽泛“预测效度”操作化为：在同一冻结预测模型与同一 K 下，事后 exact full-outside oracle headroom `H` 能否在未参与策略拟合与选择的 confirmation vehicle-days（不预设日间独立）上，对每一项预登记、仅使用历史信息的冻结策略之原始收益 `U` 作正向顺序排序。只允许表述为 **held-out ordinal association**；不声称 H 在基础误差、密度或动作数之外具有独立增量预测效度，不声称因果性、跨模型/预算可迁移性或研发价值。

本修订不改变模型、K、窗口、动作空间、评分帧、数据名单或既有信息边界，也不依据后续结果扩大研究人口。

只使用 B 线：策略在 `development_v2_full` 40 个 vehicle-day（146 recordings）上完成训练、选择与锁定；进入 confirmation 后，先仅凭历史输入生成并哈希封存全部动作，再产生 oracle 账本。不得混入 confirmation 内部训练的 A 线 OOF 策略。

## 2. 六个主参数

模型 `m∈{Wayformer, AutoBot}`，策略 `p∈{signed-response,H_cv,G_direct}`，逐项定义

`ρ_{m,p}=Spearman(H_{m,d},U_{m,p,d})`。

ties 用 midrank；H 或 U 零方差时记 NA，不解释为零效度。六项逐项完整报告，不作族平均、不选择事后最佳。可靠下界 `>0` 只支持该成员在登记总体内正向排序；可靠上界 `≤0` 反对正向排序；跨 0 为未决。正相关不等于 `U>0` 或具有实际意义，U 的连续分布区间另报；不新增 1% 排序门槛。

## 3. 单位、总体与动作

完全沿用现协议聚合：窗口差值先在 recording 内平均，同日各 recording 均值再等权平均，最后 vehicle-day 等权；三 seed 分别形成单策略后取损失均值，不集成动作、不择优。主总体保留全部监督合格窗口；`N≤K` 的结构性 no-op 保留且 `H=U=0`，不得按 `H>0` 筛选；无合格窗口的日记 NA、不替补。另报预先定义的“至少有一个合法 swap 的窗口”敏感性，仍按同一层级重聚合，并披露人口与覆盖率变化。

`R_swap` 定义补齐为：有合法动作时，对该窗 `A_all` 中每个 legal one-swap 等概率，收益取完整枚举的精确算术均值；无合法动作才 no-op。不得在有合法动作时把 no-op 混入 PMF，也不以随机抽样近似。`S0` 是结构零基线，不作 rank 参数；`B*` 保留原 utility comparison，不冒充整个策略族。

## 4. 预定诊断、正控与声明

至少报告两组诊断：（1）`H` 对 `R_swap` 收益，以及每策略 `H` 对 `D=U−R_swap`；D 衡量相对随机 swap 的定向优势，作为解释诊断；它不自动消除共同动作损失、极值和难度的耦合，也不替代原始 U。（2）全总体与合法-swap人口，以及按开发阶段预定的基础损失、候选动作数分层敏感性；不得看 confirmation 后挑层，Spearman 与分层均不称“消耦”。不默认新增 `g0/g1` 回归。

管线正控为 oracle 动作回放；学习链正控为开发阶段预登记的一项已知可学历史线索及固定训练预算曲线。正控只区分实现/容量失败，不允许无限调参。六项主参数的同时区间或 Holm 方案须在 confirmation 前随依赖方法锁定。原四项 signed-response utility 检验内容保留但建议降为次要；六主与四原不得假称共享同一 95% family。

## 5. 三项方向性待审决定（尚非可执行统计登记）

1. 是否采用上述“逐策略 held-out 顺序范围”作为唯一主命题；
2. 六项顺序主检验与原四项 utility 次要检验的多重性层级；
3. 针对已登记跨日车辆/日期依赖的推断方案另审。若依赖假设不能成立，则只报告有限 confirmation 集描述性关联，不作总体确认；这不阻断既有 pilot。

具体置信区间算法、分层边界、正控任务及验收标准与仿真方案仍须完成后再请求正式冻结；不得把本概念草案当作可执行协议。

