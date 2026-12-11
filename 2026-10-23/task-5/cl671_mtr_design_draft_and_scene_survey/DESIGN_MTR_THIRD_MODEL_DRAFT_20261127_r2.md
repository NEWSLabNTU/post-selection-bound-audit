# 第三模型设计页草稿 · MTR 部分（两套配置并列，槽数与方案均待负责人定）

级别 1 - 这是草稿，不是冻结件；写错的代价是按不对的事实去定 MTR 的配置与数据构建，白费若干天；恢复途径是冻结前的跨家族复审与训练启动前的放行检查。
Action: none
写于 2026-11-27 22:04，审查方（写出 CL669 把关记录 [M01] 的审查会话）。收件：负责人与主审查会话。本文件取代同目录下未带 r2 的草稿（逐句复读时发现两句没有出处：说 Beyond Accuracy 论文没写动态收集一事、说 AutoBot 的地图范围是 100；没有交给任何人）。输入：UniTraj 与 Beyond Accuracy 两个仓库里的配置与 MTR 解码器代码、Wayformer 计划 [M02]、两份计数输出 [M03][M04]、cl654 把关记录 [M05]。写入目标：本目录。下游：负责人定槽数与配置方案；定了之后本页补全结果区间表与封存概率，再走冻结前的复审。可能的花费：无。本页须在 AutoBot 留出集揭示之前锁定（交接里登记过的先后）。

## 1 服务的句子

“固定预算下事后挑选对象的收益空间不可靠，以及其背后的机制，在五个模型上成立，其中两个模型的代码不来自 UniTraj。”[M06] MTR 在这句话里是第三个 UniTraj 内的模型，由我们自己训练（负责人 11-27 已裁定自训、走 UniTraj 实现，原话在台账当日条目），做法照 Wayformer 次要复现计划：同一批训练记录、同三颗种子、固定槽数、逐项并列、差异只收窄结论。

## 2 已定、待定与出处

| 项 | 状态 | 内容与出处 |
|---|---|---|
| 实现 | 已定 | UniTraj 里的 MTR。142 上将装载的 39 个相关文件里 38 个与上游提交相同，不同的 base_dataset 与 241 的那一份相同 [M01] |
| 数据集 | 已定 | nuPlan 与 WOMD 都训（不对称方案） |
| 轮数 | 负责人提过 | 每颗种子 40 轮，与配置文件默认相同 [M07] |
| 槽数 | **待定** | 主审查会话与我都主张 31 个周围对象（总 32 槽）；负责人未定 |
| 地图配置 | **待定** | 两套方案见第 3 节 |
| 确定性 | **留空** | 等 MTR 确定性问询的答复，由主审查会话对照后填 |
| 删除与替换的写法 | 待定 | 我的建议：主线照已登记的压紧语义，另做原位写回对照，与 Wayformer 的做法相同；MTR 上“置掩码等价于对象不存在、训练见过”是 cl654 的读码结论 [M05] |
| Top-1 | 待登记 | 评估态 64 路经 NMS 留 6 条，6 个分数不归一，取最大者 [M05]；Wayformer 计划里“概率和偏离 1 即停”的数值门不能照搬 |
| 意图点文件 | 待定 | 自带的 6 秒文件只含车辆一类 [M05]；是否在我们的训练集上重新聚类未定 |
| 检查点 | 待登记 | 照 Wayformer 计划取最后一轮 |

## 3 地图配置：两套方案并列

三套现成配置（已核实，读配置文件原文）：

| 配置 | 对象上限（含目标） | 地图范围 | 折线上限 | 每条点数 |
|---|---|---|---|---|
| UniTraj 默认的 MTR [M08][M09][M10] | 64 | 100 | 768 | 20 |
| Beyond Accuracy 的 MTR [M11][M12][M13] | 32 | 150 | 256 | 20 |
| 我们的 Wayformer 正式配置 [M14] | 32 | 100 | 384 | 30 |

**方案甲：整套照 Beyond Accuracy（32 / 256 / 150 / 20）。方案乙：只改对象上限（32 / 768 / 100 / 20）。**

读码结论（已核实，读的是解码器取地图折线的函数全文；未运行）：

- 数据一侧，先按地图范围筛折线，再按到偏移中心的距离取最近的“折线上限”条 [M15]。
- 解码器一侧，每层给每个查询凑一个折线集合：先取离同一个偏移中心最近的 256 条作基础集，个数是“256 与输入折线数的较小者”[M16]；再按该查询当前预测的航点取最近的 128 条 [M17]；两者拼起来排序去重 [M18]。
- **所以折线上限为 256 时，基础集就是输入里的全部有效折线，动态取来的 128 条全是重复项、被去掉；每个查询在每一层看到的都是同一个全集。动态收集在方案甲下不起作用。** 主审查会话的这条假设成立。
- 折线上限为 768 时，输入折线多于 256 条的场景里动态收集才起作用。我们的数据里这样的场景占多少没有数过，是未知。

| | 方案甲（整套 Beyond Accuracy） | 方案乙（只改对象上限） |
|---|---|---|
| 与 Beyond Accuracy 的关系 | MTR 的模型代码与配置都相同，删除一侧可以逐模型对照 | 模型代码相同，地图配置不同；对照时要写明 |
| 与 MTR 原设计的关系 | 解码器的动态地图收集不起作用（上面的读码结论）；Beyond Accuracy 的 MTR 用的就是这套配置，它的论文怎么写这一点我没有查 | 地图一侧保持 UniTraj 默认，动态收集保留 |
| 与我们另两个模型的关系 | 地图范围 150，与我们 Wayformer 的 100 不同（AutoBot 正式配置的地图范围我这次没有核） | 地图范围 100，与我们的 Wayformer 相同 |
| 代价 | 折线少，显存与构建体积小（未实测） | 折线是甲的三倍，显存、训练时间与构建体积更大（未实测）；共卡更难 |
| 论文里怎么写 | “MTR 采用 Beyond Accuracy 的配置（32 个对象槽、256 条折线、范围 150 米）；该配置下解码器的动态地图收集退化为对全部折线的注意力。” | “MTR 采用 UniTraj 的默认配置，对象上限改为 32（31 个周围对象），与 Wayformer 的预算相同。” |

**我的决定（待负责人裁）：方案乙。**
- 理由：我们问的是固定对象预算下挑对象的事，改动应当落在对象上限这一处，地图保持模型的原设计，结论才是“原设计的 MTR 在 31 个对象预算下”的结论；方案甲关掉了 MTR 解码器的一个标志性部件，审稿人可以说那不是 MTR。与 Beyond Accuracy 的可比性本来就有限：它取验证最优检查点、6 条里最小的 ADE、6 秒，我们取最后一轮、Top-1、3 秒 [M05]，地图再对齐也换不来逐数可比。
- 主要风险与会改变决定的证据：方案乙的显存与时间若使三颗种子乘两个数据集在可用的卡上排不下，改用方案甲；若实测我们的数据里输入折线很少超过 256 条，两套在这个部件上的差别就很小，那时按代价选甲。两项都要先测：峰值显存与每轮时间用短段实测，折线条数用构建时的无标签计数。
- 不选的方案：方案甲。它的好处是与前作配置逐项相同，不选的原因见上。

## 4 与 Wayformer 的关系：能共用的与不能共用的

- 能共用的是按 31 槽算出的逐窗 N 与 L：定义相同（21 帧历史内至少一帧有效的非目标对象），与模型无关。nuPlan 开发集 31 槽下 N 大于槽数的窗口占 65.7%，63 槽下 30.2% [M19][M20]；WOMD 探针总体 31 槽下 54.5%，63 槽下 17.0% [M21][M22]，正式评估窗口的计数未回。
- **MTR 的输入要重新构建，不与 Wayformer 共用。** 地图折线的条数、每条点数与属性维数都不同，对象张量的属性维数也随模型不同；能复用的是窗口名单、对象身份与名单规则，不是输入文件。
- 名单里当前帧无效的对象，其先后次序由实现决定（Wayformer 线已查明并要求写进方法部分）；MTR 的输入一次建成后以存档为准，不重新生成。

## 5 评估前向会算损失并读真值的处置

- 事实（已核实）：MTR 的前向在训练态与评估态都调用解码器的损失计算 [M23]，损失计算读取目标对象的未来真值轨迹 [M24]。评估态返回的预测取自解码器输出，按代码不经过损失；这一句是读码结论，未运行。
- 要登记的性质（怎么实现由执行方定）：(a) 对受保护的评估集，送进模型的未来字段一律是清零后的输入，损失值算出即弃，不落盘、不进任何输出；(b) 冻结评估入口之前，在替身批次上把未来字段改成另一组值，评估态输出须逐位不变，这项检查不需要标签；(c) 损失路径里若有断言因清零的未来而报错，停下报告，不改模型代码去绕。
- 与已有做法的关系：WOMD 评估输入当时就是先清零未来再写缓存；nuPlan 各评估集照访问门登记，构建记“构建，非读取”。

## 6 确定性（留空）

等 MTR 确定性问询的两份答复与主审查会话的对照。已知的事实层见 cl654 把关记录第 7 节第 1 处 [M05]；本页不写任何倾向。

## 7 排卡与数据（未定，列事实）

- 两张 A100 各 40,960 MiB，11-27 21:28 的读数各已用约 33 GiB [M01]。GPU 0 上有 MIG 子实例（142 停步报告所述 [M25]），MTR 排卡前要查清 MIG 的划分与能否在其中一份上跑。MTR 的峰值显存没有实测。
- MTR 的训练与评估输入要按定下的槽数与地图配置构建。nuPlan 截断前场景库的位置另有只读摸查派发（本目录）。

## 8 本页还没有的（冻结前必须补）

竞争解释与各自的区分观察、阳性与阴性对照、分辨率、结果区间表与封存概率、代价。这些要等槽数与方案定了才能写实；现在硬写只会是空话。

## 9 读了什么、没读什么

读了全文：UniTraj 与 Beyond Accuracy 的 MTR 配置文件；解码器取地图折线的函数与调用它的循环一段；MTR 前向函数；数据集基类里筛地图折线的一段。读了一部分：损失计算函数里读真值的各行；Wayformer 配置里对象与地图四行。没读：编码器的局部注意力怎样处理地图折线（不决定上面的结论）；MTR 数据集类；Beyond Accuracy 仓库里是否另有覆盖这三个键的配置。

```claims
M01 | sha | T5\cl669_gate_three_deliveries\GATE_CL669_THREE_DELIVERIES_r2.md | daae739c0acbef0b15216f1a0b9fc84f975db8b52162ed7282ec5b7075a08758
M02 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
M03 | sha | T5\cl665_third_model_142_checks_and_ndpnet\DEV_WINDOW_COUNTS_BY_K_run2.txt | 1f4cb639cdc6a4e2cc948fdde6f6e23ad1c775bbae02324312e1e16d3bd8f3e2
M04 | sha | T5\cl667_cl665_revisions_and_two_dispatches\WOMD_PROBE_CL196_COUNTS_BY_K_run1.txt | 91af095dcefe2e81744d0fef96eac3843cfa56949be1f48c8546613a463602e7
M05 | sha | T5\cl654_cl649_report_gate\GATE_CL649_REPORT_r2.md | 2d620b63691068a2699fbb2d56dc51cdaaecff3f55cd5ca961793c46ef1b215d
M06 | line | T5\cl654_cl649_report_gate\GATE_CL649_REPORT_r2.md | 9 | contains "在五个模型上成立，其中两个模型的代码不来自 UniTraj"
M07 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 41 | contains "max_epochs: 40"
M08 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 55 | contains "max_num_agents: 64"
M09 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 56 | contains "map_range: 100"
M10 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 57 | contains "max_num_roads: 768"
M11 | line | T5\cl649_three_model_tech_survey\repos\beyond_accuracy\unitraj\configs\method\MTR.yaml | 55 | contains "max_num_agents: 32"
M12 | line | T5\cl649_three_model_tech_survey\repos\beyond_accuracy\unitraj\configs\method\MTR.yaml | 56 | contains "map_range: 150"
M13 | line | T5\cl649_three_model_tech_survey\repos\beyond_accuracy\unitraj\configs\method\MTR.yaml | 57 | contains "max_num_roads: 256"
M14 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 303 | contains "range 100、384 条路、每条 30 点"
M15 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\datasets\base_dataset.py | 786 | contains "topk_idxs = np.argsort(polyline_center_dist, axis=-1)[:, :num_of_src_polylines]"
M16 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\MTR.py | 537 | contains "base_dist.topk(k=min(num_polylines, num_base_polylines)"
M17 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\MTR.py | 550 | contains "dynamic_dist.topk(k=min(num_polylines, num_waypoint_polylines)"
M18 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\MTR.py | 561 | contains "sorted_idxs = collected_idxs.sort(dim=-1)[0]"
M19 | output | T5\cl665_third_model_142_checks_and_ndpnet\DEV_WINDOW_COUNTS_BY_K_run2.txt | regex K=31 N_gt_K=1915 share=0.6569 | exactly 1
M20 | output | T5\cl665_third_model_142_checks_and_ndpnet\DEV_WINDOW_COUNTS_BY_K_run2.txt | regex K=63 N_gt_K=881 share=0.3022 | exactly 1
M21 | output | T5\cl667_cl665_revisions_and_two_dispatches\WOMD_PROBE_CL196_COUNTS_BY_K_run1.txt | regex K=31 N_gt_K=3243 share=0.5447 | exactly 1
M22 | output | T5\cl667_cl665_revisions_and_two_dispatches\WOMD_PROBE_CL196_COUNTS_BY_K_run1.txt | regex K=63 N_gt_K=1014 share=0.1703 | exactly 1
M23 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\MTR.py | 58 | contains "loss, tb_dict, disp_dict = self.motion_decoder.get_loss()"
M24 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\MTR.py | 653 | contains "center_gt_trajs = self.forward_ret_dict['center_gt_trajs']"
M25 | line | T5\cl471_wayformer_training\REPORT_CL665_142_READONLY_STOP_20261127.md | 86 | contains "GPU 0 按已存 CL471 watcher 读数有一个 MIG 子实例"
```
