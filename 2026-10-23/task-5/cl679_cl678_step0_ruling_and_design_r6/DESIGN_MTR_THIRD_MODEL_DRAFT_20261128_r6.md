# 第三模型设计页草稿 · MTR 部分 r6（更正地图一节：MTR 的发布配置走手工切段分支，地图范围一项不起作用）

级别 1 - 这是草稿，不是冻结件；写错的代价是按不对的事实去定 MTR 的配置与数据构建，白费若干天；恢复途径是冻结前的跨家族复审与训练启动前的放行检查。
Action: none
写于 2026-11-28 07:37，审查方（写出 CL669 把关记录 [M01] 的审查会话）。收件：负责人与主审查会话。本文件取代 `T5\cl677_surveys_gate_and_design_r5\` 下的 r5 稿，改动限于第 3 节：r5 写“数据一侧先按地图范围筛折线”，对 MTR 不成立，由执行会话第 0 步的停止记录 [M47] 指出，我核对后更正。r4 第 3.2 节里我的决定与第 3.3 节的判据候选已被负责人 22:45 的裁定取代（同 r5）。输入：UniTraj 与 Beyond Accuracy 两个仓库里的配置与 MTR 解码器代码、Wayformer 计划 [M02]、两份计数输出 [M03][M04]、cl654 把关记录 [M05]。写入目标：本目录。下游：负责人定槽数与配置方案；定了之后本页补全结果区间表与封存概率，再走冻结前的复审。可能的花费：无。本页须在 AutoBot 留出集揭示之前锁定（交接里登记过的先后）。

## 1 服务的句子

“固定预算下事后挑选对象的收益空间不可靠，以及其背后的机制，在五个模型上成立，其中两个模型的代码不来自 UniTraj。”[M06] MTR 在这句话里是第三个 UniTraj 内的模型，由我们自己训练（负责人 11-27 已裁定自训、走 UniTraj 实现，原话在台账当日条目），做法照 Wayformer 次要复现计划：同一批训练记录、同三颗种子、固定槽数、逐项并列、差异只收窄结论。

## 2 已定、待定与出处

| 项 | 状态 | 内容与出处 |
|---|---|---|
| 实现 | 已定 | UniTraj 里的 MTR。142 上将装载的 39 个相关文件里 38 个与上游提交相同，不同的 base_dataset 与 241 的那一份相同 [M01] |
| 数据集 | 已定 | nuPlan 与 WOMD 都训（不对称方案） |
| 轮数 | 负责人提过 | 每颗种子 40 轮，与配置文件默认相同 [M07] |
| 槽数 | **已定** | 31 个周围对象（总 32 槽）。负责人原话：“槽数：31。 计数已经支持，上一轮给过表。”[M33] |
| 地图配置 | **先实测再定** | 负责人原话：“地图配置：先按方案乙建一批实测，再定。 同意设计页 3.1 节的顺序。”[M34] 两套方案见第 3 节 |
| 槽数与方案怎么定 | 主审查会话的意见 | 不单独问询，并入本页锁定前送 GPT 一侧的复审 |
| 确定性 | **已裁：登记一条偏离** | 正式训练用原核，加三项条件；确定反向只作验收工具。条文见第 6 节，原文在 [M39][M40] |
| 暴露重训 | **已裁：MTR 不做** | 负责人原话记录在偏离草稿第 1 节 [M44] |
| 删除与替换的写法 | 待定（主审查会话同意，负责人未定） | 我的建议：主线照已登记的压紧语义，另做原位写回对照，与 Wayformer 的做法相同；MTR 上“置掩码等价于对象不存在、训练见过”是 cl654 的读码结论 [M05] |
| Top-1 | 待登记 | 评估态 64 路经 NMS 留 6 条，6 个分数不归一，取最大者 [M05]；Wayformer 计划里“概率和偏离 1 即停”的数值门不能照搬 |
| 意图点文件 | **已裁：两个数据集各自重聚** | 负责人 22:45 的裁定，取代 22:23 的“直接用自带文件”；记录在偏离草稿第 1 节 [M43]。要登记的性质见第 3.4 节 |
| 检查点 | 待登记 | 照 Wayformer 计划取最后一轮 |

## 3 地图配置：两套方案并列

三套现成配置（已核实，读配置文件原文）：

| 配置 | 对象上限（含目标） | 地图范围 | 折线上限 | 每条点数 |
|---|---|---|---|---|
| UniTraj 默认的 MTR [M08][M09][M10] | 64 | 100 | 768 | 20 |
| Beyond Accuracy 的 MTR [M11][M12][M13] | 32 | 150 | 256 | 20 |
| 我们的 Wayformer 正式配置 [M14] | 32 | 100 | 384 | 30 |

**方案甲：整套照 Beyond Accuracy（32 / 256 / 150 / 20）。方案乙：只改对象上限（32 / 768 / 100 / 20）。**

**r6 更正对本节其余文字的影响（下面表格与理由里凡与这里冲突的，以这里为准）：**

- 两套方案里“地图范围 150 与 100”的差别在构建里不起作用。两套方案实际的差别限于折线上限 256 与 768。
- 表中“地图范围 100，与我们的 Wayformer 相同”不成立：MTR 的候选是整个场景地图切出的段，没有 100 米的筛选；Wayformer 有。论文方法部分要照实写两者地图输入的取法不同。
- 第 3.1 节理由里“两套的地图范围不同，输入得整套重建”不成立。两套取的都是同一排序下最近的若干条，256 条是否就是 768 条的前 256 条、因而能否不重建而截取，是推断，没有核。负责人“先按方案乙建一批实测，再定”的裁定不受影响。
- 要数的量相应改为：每个训练样本在折线上限之前的候选段数（同一场景的各目标共用一个值，统计按样本键加权），报超过 256 的比例与分位数。
- 我的错误：r3 起写这一条时读的是开关关着的那个函数，没有先看 MTR 配置里的开关。

读码结论（已核实，读的是解码器取地图折线的函数全文；未运行）：

- 数据一侧（r6 更正，已核实，读函数全文，未运行）：UniTraj 自带的 MTR 配置与 Beyond Accuracy 的 MTR 配置都开着手工切段 [M48][M49]，构建据此走手工切段的函数 [M50]。这个函数不读地图范围；它把整个场景的地图按点间距断开、每 20 个点切成一段，段数超过折线上限时按到偏移中心的距离取最近的“折线上限”条 [M51]。先按范围筛、再取最近的那条路径 [M15] 是开关关着时走的，我们的 Wayformer 走的是它。
- 解码器一侧，每层给每个查询凑一个折线集合：先取离同一个偏移中心最近的 256 条作基础集，个数是“256 与输入折线数的较小者”[M16]；再按该查询当前预测的航点取最近的 128 条 [M17]；两者拼起来排序去重 [M18]。
- **所以折线上限为 256 时，基础集就是输入里的全部有效折线，动态取来的 128 条全是重复项、被去掉；每个查询在每一层看到的都是同一个全集。动态收集在方案甲下不起作用。** 主审查会话的这条假设成立。
- 折线上限为 768 时，输入折线多于 256 条的场景里动态收集才起作用。我们的数据里这样的场景占多少没有数过，是未知。

| | 方案甲（整套 Beyond Accuracy） | 方案乙（只改对象上限） |
|---|---|---|
| 与 Beyond Accuracy 的关系 | MTR 的模型代码相同，配置与它在 Waymo 上用的相同（它在 AV2 上把地图范围定为 100 [M26][M27]），删除一侧可以逐模型对照 | 模型代码相同，地图配置不同；对照时要写明 |
| 与 MTR 原设计的关系 | 解码器的动态地图收集不起作用（上面的读码结论）；Beyond Accuracy 的 MTR 用的就是这套配置，它的论文怎么写这一点我没有查 | 地图一侧保持 UniTraj 默认，动态收集保留 |
| 与我们另两个模型的关系 | 地图范围 150，与我们 Wayformer 的 100 不同（AutoBot 正式配置的地图范围我这次没有核） | 地图范围 100，与我们的 Wayformer 相同 |
| 代价 | 折线少，显存与构建体积小（未实测） | 折线是甲的三倍，显存、训练时间与构建体积更大（未实测）；共卡更难 |
| 论文里怎么写 | “MTR 采用 Beyond Accuracy 的配置（32 个对象槽、256 条折线、范围 150 米）；该配置下解码器的动态地图收集退化为对全部折线的注意力。” | “MTR 采用 UniTraj 的默认配置，对象上限改为 32（31 个周围对象），与 Wayformer 的预算相同。” |

**我的决定（待负责人裁）：方案乙。**
- 理由：我们问的是固定对象预算下挑对象的事，改动应当落在对象上限这一处，地图保持模型的原设计，结论才是“原设计的 MTR 在 31 个对象预算下”的结论；方案甲关掉了 MTR 解码器的一个标志性部件，审稿人可以说那不是 MTR。与 Beyond Accuracy 的可比性本来就有限：它取验证最优检查点、6 条里最小的 ADE、6 秒，我们取最后一轮、Top-1、3 秒 [M05]，地图再对齐也换不来逐数可比。
- 主要风险与会改变决定的证据：方案乙的显存与时间若使三颗种子乘两个数据集在可用的卡上排不下，改用方案甲；若实测我们的数据里输入折线很少超过 256 条，两套在这个部件上的差别就很小，那时按代价选甲。两项都要先测：峰值显存与每轮时间用短段实测，折线条数用构建时的无标签计数。
- 不选的方案：方案甲。它的好处是与前作配置逐项相同，不选的原因见上。

### 3.1 执行顺序（主审查会话 22:11 的意见，我同意）

1. 先按方案乙建**一批**训练输入，不全量建。
2. 在这一批上做三项测量：短段训练的峰值显存；每轮时间；输入折线超过 256 条的场景占比（构建时的无标签计数）。
3. 三个数回来，由负责人定方案，再全量构建。

理由：若方案乙排不下而要改回方案甲，两套的地图范围不同，输入得整套重建；先建一批，最多白建一批。这一批的构建与短段训练各自另写派发，本页不批准任何运行。

### 3.2 意图点文件

**本节下面“我的决定”一段已被负责人 22:45 的裁定取代，作废；查证的事实仍然有效。**

查证（已核实，读仓库文件；未运行）：

- UniTraj 自带两个意图点文件，6 秒与 8 秒各一个；6 秒那个里只有车辆一类的 64 个点，8 秒那个有车辆、行人、骑车人三类（我对两个文件做了操作码层面的反汇编，没有加载）。MTR 的配置指向 6 秒文件。
- **6 秒文件是在哪个数据集上聚类的，仓库里没有记录**：说明文件没有提，提交历史里它只出现在首次提交。从“只有车辆一类”推不出是哪个数据集，这一点是未知。
- 生成这类文件的脚本在仓库里：对训练集里各中心对象最后一个有效未来位置做 64 类聚类，按对象类型分开，写到配置所指的路径 [M28][M29]。它用的是训练标签，不触及受保护的评估标签；聚类器没有显式设随机种子，两次运行是否相同我没有核。
- Beyond Accuracy：它的仓库里这两个文件与 UniTraj 的逐字节相同 [M30][M31]，它的 MTR 配置指向同一个 6 秒文件 [M32]，全仓库的配置与代码里没有别处改这个键。所以它在 AV2 与 Waymo 上都直接用了自带的 6 秒文件。**更正主审查会话意见里的一处：Beyond Accuracy 没有 nuPlan，它的数据集配置是 AV2、nuScenes、Waymo 三个；“它在 nuPlan 上是否直接用”这个问题不成立，能回答的是它在自己的两个数据集上都直接用。**

我的决定（待负责人裁）：两个数据集都直接用自带的 6 秒文件，不重新聚类。
- 理由：与方案乙同一条原则，改动落在对象上限一处，其余照发布的样子；UniTraj 默认与 Beyond Accuracy 都这样用；我们训练 60 帧未来，时域与文件一致；自车是车辆一类，文件够用。
- 主要风险与会改变决定的证据：这 64 个锚点不是按我们的数据聚的，若与 nuPlan 自车 6 秒终点的分布差得远，精度会受损。可在建好的那一批训练输入上做一项只用训练标签的检查：训练样本的终点到最近锚点的距离分布；若很大比例的终点离所有锚点都远，或 MTR 过不了最低可用性门，改为在各自训练集上重新聚类并登记为偏离。
- 不选的方案：在 nuPlan 与 WOMD 的训练集上各自重新聚类。不选是因为它引入一个我们自己造的部件，还要另外处理聚类的随机性。

### 3.3 “终点离锚点多远算远”的判据（负责人要求在看数之前写定 [M36]；下面是候选，数值未裁定）

**本节的判据候选随 22:45 的裁定作废**：既然各自重聚，就不再需要“多远算远”的触发线。距离比与被用到的锚点个数改作描述量，两个数据集都报，不设门 [M39]。

负责人的建议（他自己标为假设）[M37]：拿 WOMD 训练集上的同一个统计量当参照，nuPlan 明显更差才算远。我同意用 WOMD 作参照，补三点并给一个可以写定的形式：

- **统计量。** 对每个训练样本，取目标对象最后一个有效未来位置（聚类脚本用的同一个量 [M29]），算它到 64 个车辆锚点里最近一个的距离 d。nuPlan 与 WOMD 各在先建的那一批训练输入上算。这项只用训练标签。
- **候选判据。** 记 WOMD 上 d 的第 95 百分位为 q。S 为 nuPlan 样本里 d 大于 q 的比例；两边贴合程度相同时 S 等于 5%。候选：S 超过 10% 记为“远”，触发重新聚类并登记为偏离。**10% 这个数没有像样的推导**（它是“尾部质量翻倍”），按负责人的规矩不能由我自己定：并入本页锁定前送 GPT 一侧的复审，在任何一个 d 被算出来之前写定。
- **我对这个参照的三点保留。** (a) 方向：nuPlan 自车在市区低速、停驻多，终点可能比 WOMD 更靠近原点，d 反而更小；那时距离判据会轻松通过，但 64 个锚点里真正被用到的可能很少。所以另报一个量、不作判据：被至少千分之一样本选为最近锚点的锚点个数，两边并列。(b) 参照的前提是这份文件在 WOMD 上“够用”；它在哪个数据集上聚的仍是未知，我们能说的是 Beyond Accuracy 用它在 Waymo 上训出了可用的 MTR，而它在 Waymo 上的训练目标是否与我们相同没有查清 [M05]。(c) 真正的硬判据仍是登记的最低可用性门；这一项是开训前的预警，用来少白训一次。
- 两边都要有一批按 MTR 配置建好的训练输入才能算，所以 WOMD 也要先建一批。


### 3.4 意图点各自重聚：要登记的性质与对排期的影响

性质的全文在偏离草稿第 6.1 节 [M39]，负责人 22:51 已同意 [M40]，这里不重抄，只列对本页别处有影响的三条：

- 聚类脚本先构建训练集，所以聚类排在全量构建之后；先建的那一批做显存与时间测量时仍用自带文件。
- 每个数据集聚一次，三颗训练种子共用，训练前存档并记摘要；聚类用一个单独登记的种子；同一输入跑两次产物逐项相同才算固定。
- “改动落在对象上限一处”改为两处：对象上限与意图点。论文方法部分照实写。

我原先主张直接用自带文件；负责人裁定重聚，我照办。它带来一条我认为要写明的代价：MTR 不再是“除对象上限外照发布的样子”，与 Beyond Accuracy 的 MTR 在意图点上也不同了。


## 4 与 Wayformer 的关系：能共用的与不能共用的

- 能共用的是按 31 槽算出的逐窗 N 与 L：定义相同（21 帧历史内至少一帧有效的非目标对象），与模型无关。nuPlan 开发集 31 槽下 N 大于槽数的窗口占 65.7%，63 槽下 30.2% [M19][M20]；WOMD 探针总体 31 槽下 54.5%，63 槽下 17.0% [M21][M22]，正式评估窗口的计数未回。
- **MTR 的输入要重新构建，不与 Wayformer 共用。** 地图折线的条数、每条点数与属性维数都不同，对象张量的属性维数也随模型不同；能复用的是窗口名单、对象身份与名单规则，不是输入文件。
- 名单里当前帧无效的对象，其先后次序由实现决定（Wayformer 线已查明并要求写进方法部分）；MTR 的输入一次建成后以存档为准，不重新生成。

## 5 评估前向会算损失并读真值的处置

- 事实（已核实）：MTR 的前向在训练态与评估态都调用解码器的损失计算 [M23]，损失计算读取目标对象的未来真值轨迹 [M24]。评估态返回的预测取自解码器输出，按代码不经过损失；这一句是读码结论，未运行。
- 要登记的性质（怎么实现由执行方定）：(a) 对受保护的评估集，送进模型的未来字段一律是清零后的输入，损失值算出即弃，不落盘、不进任何输出；(b) 冻结评估入口之前，在替身批次上把未来字段改成另一组值，评估态输出须逐位不变，这项检查不需要标签；(c) 损失路径里若有断言因清零的未来而报错，停下报告，不改模型代码去绕。
- 与已有做法的关系：WOMD 评估输入当时就是先清零未来再写缓存；nuPlan 各评估集照访问门登记，构建记“构建，非读取”。

## 6 确定性（已裁，条文原文在偏离草稿 [M39] 与补充 01 [M40]，以那两份为准）

- 偏离的是 10-30 裁定里的两类要求：对 MTR 两个自编注意力算子，“不支持就报错停止”不起作用，改由归因测试界定它们是不确定性的全部来源；“逐步损失一致”与“检查点状态一致”在正式训练所用的原核上不作要求，改在换上确定反向的验收配置、预先固定的短段上照原文验收。样本身份与次序、初始模型状态仍在正式配置上照原文验收。
- 负责人的三项条件：启动前指定被评分的运行；检查点发布时存逐张量摘要并两机各存一份；未经裁定不给重跑打分。另加一句：不得依据训练曲线决定重启。
- 评估前向的无标签检查在任何开发集打分之前做：重复前向、换批内位置与换批次构成、五个标签键换合成内容而输出不变。换批检查在全部开发窗口的原始输入上做一遍。通过线沿用 Wayformer 计划的两级结构；不过时的补救是评估改单样本前向，不放宽容差。这一条与第 5 节的 (b) 是同一项检查，以这里的写法为准。
- 这条偏离让我们失去的：不能再用“两次运行逐项相同”证明某次入口修订没有改变 MTR 的训练；检查点丢失即不可重建。
- 我对这份草稿没有异议。读的范围：草稿 r2 与补充 01 全文；它们引用的 10-30 裁定原文与噪声对照登记补充 03 我没有另读。


## 7 排卡与数据（未定，列事实）

- 两张 A100 各 40,960 MiB，11-27 21:28 的读数各已用约 33 GiB [M01]。GPU 0 上有 MIG 子实例（142 停步报告所述 [M25]），MTR 排卡前要查清 MIG 的划分与能否在其中一份上跑。MTR 的峰值显存没有实测。
- MTR 的训练与评估输入要按 31 槽与定下的地图配置构建，**nuPlan 与 WOMD 都要重建**（负责人：“MTR 在 WOMD 上也要重建输入，这份不能漏。”[M38]）。nuPlan 截断前场景库的位置在摸查中（`T5\cl671_mtr_design_draft_and_scene_survey\` 下的派发）；WOMD 转换场景现状的摸查派发在本目录。WOMD 评估窗口的输入受 WOMD 登记与访问日志约束，构建记“构建，非读取”。
- **nuPlan 场景库（摸查报告 [M41]，执行方 11-27 22:31 至 22:35 的读数）：** Wayformer 用过的 20 个训练入口在 243 上都在；第 0002 至 0020 批的入口是索引目录，索引所指的场景实体今天是否齐全没有核。开发集场景库在 241 与 243 各有一份，两份是否逐文件相同没有核。243 的数据盘可用约 5.2 TB。转换器版本与转换时间没有能归到这些场景库上的记录。
- **WOMD 场景库（摸查报告 [M42]，执行方 22:43 至 22:47 的读数）：** 正式训练用的转换场景在 241 的 `converted_v2` 下，100 个分片目录，与正式训练配置的 100 个根一一对应，样本合计 486,484。评估一侧 20 个分片目录都在。训练数据的转换没有记下环境名与包版本，所以训练与评估两侧是否同一转换器版本不能确认；训练一侧在转换写盘前删去了待预测对象列表，评估一侧保留全部源字段。
- **两个要先解决的问题。** (a) 241 存 WOMD 的那块盘只剩约 50 GB，MTR 在 WOMD 上的输入放不下，要另定写到哪里。(b) AutoBot 的 WOMD 训练配置里写的缓存路径在盘上已不存在，根目录下的 `cache_v2` 现在是一个符号链接，指向哪里没有读。它不挡 MTR 的构建（MTR 从转换场景重建），但 WOMD 这条线自己要查清。
- 我的建议（待负责人定）：nuPlan 的 MTR 输入在 243 构建，构建前先由执行方第 1 步核一批索引所指的场景实体在不在；WOMD 的 MTR 输入写到哪台，等 241 上在跑的训练结束后再定，或把约 34 GB 的转换场景拷到盘空的主机上建。

## 8 本页还没有的（冻结前必须补）


已经可以写下的一条竞争解释（来自偏离草稿的补充 01 [M40]，负责人 22:51 指出范围要说准）：

- **数值噪声。** AutoBot 开发集上，换批内位置与换批次构成的实测上界约 0.19 mm，赢家差中位数约 0.5 mm。噪声够得着的是“谁是赢家”与靠近零的符号读数；够不着的是收益空间的大小，约 0.2 mm 的噪声造不出几十毫米的收益。所以这条竞争解释的对象写成“赢家身份与近零读数”。MTR 上这两个数是多少要等第 6 节的全量换批检查。
- **AutoBot 协议对批的规定（负责人请查的一件事）。** 阶段二修订写明：评估一律用最高矩阵乘精度并开确定性算法；换序与换批次构成的容差是轨迹最大差不超过 1e-3 m 且 Top-1 相同 [M45]；账本把批大小绑定进头部，批次不跨窗口，同一窗口内不同动作的收益带约 1e-4 m 量级以内的数值噪声 [M46]。**原始输入与各变体在批内各占第几个位置，这几行没有规定；账本生成代码怎么排，我没有读。** 这一点对 AutoBot、Wayformer、MTR 三者都要补查，MTR 另有一条：零幅一支与原账本须用同一种装批方式或都用单样本前向 [M40]。

竞争解释与各自的区分观察、阳性与阴性对照、分辨率、结果区间表与封存概率、代价。这些要等槽数与方案定了才能写实；现在硬写只会是空话。

## 9 读了什么、没读什么

读了全文：UniTraj 与 Beyond Accuracy 的 MTR 配置文件；解码器取地图折线的函数与调用它的循环一段；MTR 前向函数；数据集基类里筛地图折线的一段。读了一部分：损失计算函数里读真值的各行；Wayformer 配置里对象与地图四行。本稿另读了：聚类脚本全文；Beyond Accuracy 的 AV2 数据集配置与说明文件里讲地图预处理的两行；两个意图点文件的操作码。没读：编码器的局部注意力怎样处理地图折线（不决定上面的结论）；MTR 数据集类；聚类所用的随机数来源。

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
M26 | line | T5\cl649_three_model_tech_survey\repos\beyond_accuracy\README.md | 57 | contains "Waymo uses the method defaults (150 m)"
M27 | line | T5\cl649_three_model_tech_survey\repos\beyond_accuracy\unitraj\configs\dataset\av2.yaml | 11 | contains "map_range: 100"
M28 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\k_means.py | 43 | contains "kmeans = KMeans(n_clusters=64)"
M29 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\k_means.py | 31 | contains "ego_gt = inputs['center_gt_trajs'][..., :2]"
M30 | sha | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\cluster_64_center_dict_6s.pkl | c4239e2f6261e1811de43fcf5a65e19245cf0cc1bbb281c52119bf250d7bab88
M31 | sha | T5\cl649_three_model_tech_survey\repos\beyond_accuracy\unitraj\models\mtr\cluster_64_center_dict_6s.pkl | c4239e2f6261e1811de43fcf5a65e19245cf0cc1bbb281c52119bf250d7bab88
M32 | line | T5\cl649_three_model_tech_survey\repos\beyond_accuracy\unitraj\configs\method\MTR.yaml | 24 | contains "cluster_64_center_dict_6s.pkl"
M33 | ruling | T5\cl674_survey_ruling_design_r4_womd_survey\RULINGS_2026-11-27_2223_mtr_slots_map_intention.md | 5 | contains "槽数：31。 计数已经支持，上一轮给过表。"
M34 | ruling | T5\cl674_survey_ruling_design_r4_womd_survey\RULINGS_2026-11-27_2223_mtr_slots_map_intention.md | 6 | contains "地图配置：先按方案乙建一批实测，再定。"
M35 | ruling | T5\cl674_survey_ruling_design_r4_womd_survey\RULINGS_2026-11-27_2223_mtr_slots_map_intention.md | 7 | contains "意图点文件：同意直接用自带的 6 秒文件，但要补一条。"
M36 | ruling | T5\cl674_survey_ruling_design_r4_womd_survey\RULINGS_2026-11-27_2223_mtr_slots_map_intention.md | 9 | contains "这个判据要在看数之前写定。"
M37 | ruling | T5\cl674_survey_ruling_design_r4_womd_survey\RULINGS_2026-11-27_2223_mtr_slots_map_intention.md | 10 | contains "我的建议（假设）：拿 WOMD 训练集上的同一个统计量当参照"
M38 | ruling | T5\cl674_survey_ruling_design_r4_womd_survey\RULINGS_2026-11-27_2223_mtr_slots_map_intention.md | 11 | contains "MTR 在 WOMD 上也要重建输入，这份不能漏。"
M39 | sha | T5\cl675_mtr_determinism_deviation_draft_r2\DEVIATION_DRAFT_MTR_DETERMINISM_20261127_r2.md | 817b12b48eae0f3a8e67216b0c354189c57f58da7bd71abbe4f2624f77630de4
M40 | sha | T5\cl676_supplement_01_to_deviation_draft_r2\SUPPLEMENT_01_TO_DEVIATION_DRAFT_r2.md | f303b76e33f695aa9ba76ea797eef8adbed84989bf7b9bcb649eefdcf786b2da
M41 | sha | T5\cl671_mtr_design_draft_and_scene_survey\REPORT_CL671_SCENE_SURVEY_20261127.md | 6340510cdacca2b90f4c09dd92b0278d7ff5b607d43594b07b1e8ccd2c91b1fa
M42 | sha | T5\cl250_womd_eval_ledger_forward\cl674_scene_store_survey\REPORT_CL674_WOMD_SCENE_STORE_SURVEY_20261127.md | e28c085138be5e8ee1e8a9198e955c5f1d1fb1f4d22b302738966b804dbf7352
M43 | line | T5\cl675_mtr_determinism_deviation_draft_r2\DEVIATION_DRAFT_MTR_DETERMINISM_20261127_r2.md | 15 | contains "意图点改为“两个数据集各自重聚”，取代 22:23 裁定记录的第 3 句"
M44 | line | T5\cl675_mtr_determinism_deviation_draft_r2\DEVIATION_DRAFT_MTR_DETERMINISM_20261127_r2.md | 10 | contains "我决定 MTR 不做暴露重训。"
M45 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 139 | contains "轨迹最大差 ≤ 1e-3 m 且 Top-1 槽位相同"
M46 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 143 | contains "账本把批大小绑定进头部，批次不跨窗口"
M47 | sha | T5\cl678_nuplan_mtr_pilot_build_two_hosts\STOP_CL678_MAP_BRANCH_20261128.md | a62022b598e0e2846890829f905e6eee88144537738cf3614e89b7ae505032d8
M48 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 62 | contains "manually_split_lane: True"
M49 | line | T5\cl649_three_model_tech_survey\repos\beyond_accuracy\unitraj\configs\method\MTR.yaml | 62 | contains "manually_split_lane: True"
M50 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\datasets\base_dataset.py | 409 | contains "if self.config.manually_split_lane:"
M51 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\datasets\base_dataset.py | 914 | contains "topk_idxs = np.argsort(dist, axis=1)[:, :num_of_src_polylines]"
```
