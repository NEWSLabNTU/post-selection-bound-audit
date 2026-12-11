# 第三模型设计页草稿 · MTR 部分 r10（文件名带 _r7：照差异确认 CL783 改两处——本说明与 8.2 节第 2 行的范围 [C424]；_r6 照复审 CL783 [C422] 改十处，见其把关记录 [C423]；_r5 在 8.9 节补一项欠账，_r4 改两处；不带后缀与带 _r2 的两份被提交检查拒绝，作废；登记评估装批条款；地图方案乙与训练配置；WOMD 帧数；LambdaLR 适配的披露）

Tier 3 - 本页签字即登记 MTR 的评估装批条款（第 10 节）与第 11 节的配置；写错的代价是第一个 MTR 账本建在有缺口的条款上，或训练配置与登记不符；恢复途径是签字前的 GPT 一侧复审，签字后只能另行登记偏离。
Action: none
写于 2026-11-30 02:19，CL779 审查会话（接手 CL722 线，交接 [C401]）。本文件取代 r9 [C402]。相对 r9 的改动：新增第 10 节（MTR 评估装批条款，即条款草稿 r5 [C403] 改为绑定已签字的 Wayformer 修订 03 r10 [C404][C405]，其余逐字不变）与第 11 节（地图方案乙与训练配置、WOMD 帧数、LambdaLR 适配、人行横道单点段、WOMD 评估输入）；第 2 节表两行、第 6 节一句、8.2 节第 2 行与两项决定、8.3 节装批两候选、8.4 节与 8.5 节各一处、8.8 节账本体积、8.9 节按此更新；引用标签由 M/N/R 改为 C 加数字（M→C1xx，N→C2xx，R→C3xx，编号不变），以便提交检查逐条核验。其余文字与 r9 逐字相同，由本目录的生成脚本从 r9 逐处替换得到；_r6 另改第 5、6、7 节与第 8 节若干句，并改第 10 节第 3.2 条末句（最高分并列时的核对判据）与第 3.6 条（装批比较里取代 S4(b) 的“Top-1 相同”），这两处是规则改动，不只是绑定。输入：r9、条款 r5、修订 03 r10 及其签字记录、CL722 线的裁定与把关（见第 10、11 节引用）。写入目标：本目录。下游：整页送 GPT 一侧复审，负责人对确切字节签字；签字后第 10 节条款登记，MTR 第一个正式账本之前生效。可能的花费：无。本页须在 AutoBot 留出集揭示之前锁定（r9 原句，保留）。

## 1 服务的句子

原句是“固定预算下事后挑选对象的收益空间不可靠，以及其背后的机制，在五个模型上成立，其中两个模型的代码不来自 UniTraj。”[C106]。这句话出自旧主审查会话 11-27 的派发，不是负责人的话，也不是登记句；登记的同向一行写明不写“得到验证”“普遍成立”[C306]。负责人 11-28 10:51 裁定改弱、不出现“成立”[C314]。改后的句子（审查方的措辞，待负责人确认）：“固定预算下事后挑选对象的收益空间不可靠这一结果及其机制读数，由 AutoBot 承担确认；在另外四个模型上按登记的读法逐项并列报告，其中两个模型的代码不来自 UniTraj。” MTR 在这句话里是第三个 UniTraj 内的模型，由我们自己训练（负责人 11-27 已裁定自训、走 UniTraj 实现，原话在台账当日条目），做法照 Wayformer 次要复现计划：同一批训练记录、同三颗种子、固定槽数、逐项并列、差异只收窄结论。

## 2 已定、待定与出处

| 项 | 状态 | 内容与出处 |
|---|---|---|
| 实现 | 已定 | UniTraj 里的 MTR。142 上将装载的 39 个相关文件里 38 个与上游提交相同，不同的 base_dataset 与 241 的那一份相同 [C101] |
| 数据集 | 已定 | nuPlan 与 WOMD 都训（不对称方案） |
| 轮数 | 负责人提过 | 每颗种子 40 轮，与配置文件默认相同 [C107] |
| 槽数 | **已定** | 31 个周围对象（总 32 槽）。负责人原话：“槽数：31。 计数已经支持，上一轮给过表。”[C133] |
| 地图配置 | **已定：方案乙（r10，见第 11 节）** | 负责人原话：“地图配置：先按方案乙建一批实测，再定。 同意设计页 3.1 节的顺序。”[C134] 两套方案见第 3 节 |
| 槽数与方案怎么定 | 主审查会话的意见 | 不单独问询，并入本页锁定前送 GPT 一侧的复审 |
| 确定性 | **已裁：登记一条偏离** | 正式训练用原核，加三项条件；确定反向只作验收工具。条文见第 6 节，原文在 [C139][C140] |
| 暴露重训 | **已裁：MTR 不做** | 负责人原话记录在偏离草稿第 1 节 [C144] |
| 删除与替换的写法 | 待定（主审查会话同意，负责人未定） | 我的建议：主线照已登记的压紧语义，另做原位写回对照，与 Wayformer 的做法相同；MTR 上“置掩码等价于对象不存在、训练见过”是 cl654 的读码结论 [C105] |
| Top-1 与模态身份 | **模态身份已裁；两项待登记** | 负责人 11-28 08:52 确认模态身份取同一个查询序号 [C208][C209]。读码结论（已核实，未运行）：64 路分数先做 softmax [C210]，NMS 按分数降序排好 [C211]，第一轮取的就是分数最高的那一路 [C212]；所以 Top-1 等于 64 路里分数最高的查询，它的身份与轨迹不经过 NMS 的取舍。留下的 6 个分数是 64 路 softmax 里的 6 个，和小于 1，Wayformer 计划里“概率和偏离 1 即停”的数值门不能照搬。两项待登记（并列规则、概率加权 ADE 的权重）见 8.2 节；r10：两项写进第 10 节第 3.2、3.5 条，随本页签字定 |
| 意图点文件 | **已裁：两个数据集各自重聚** | 负责人 22:45 的裁定，取代 22:23 的“直接用自带文件”；记录在偏离草稿第 1 节 [C143]。要登记的性质见第 3.4 节 |
| 检查点 | 待登记 | 照 Wayformer 计划取最后一轮 |

## 3 地图配置：两套方案并列

三套现成配置（已核实，读配置文件原文）：

| 配置 | 对象上限（含目标） | 地图范围 | 折线上限 | 每条点数 |
|---|---|---|---|---|
| UniTraj 默认的 MTR [C108][C109][C110] | 64 | 100 | 768 | 20 |
| Beyond Accuracy 的 MTR [C111][C112][C113] | 32 | 150 | 256 | 20 |
| 我们的 Wayformer 正式配置 [C114] | 32 | 100 | 384 | 30 |

**方案甲：整套照 Beyond Accuracy（32 / 256 / 150 / 20）。方案乙：只改对象上限（32 / 768 / 100 / 20）。**

**r6 更正对本节其余文字的影响（下面表格与理由里凡与这里冲突的，以这里为准）：**

- 两套方案里“地图范围 150 与 100”的差别在构建里不起作用。两套方案实际的差别限于折线上限 256 与 768。
- 表中“地图范围 100，与我们的 Wayformer 相同”不成立：MTR 的候选是整个场景地图切出的段，没有 100 米的筛选；Wayformer 有。论文方法部分要照实写两者地图输入的取法不同。
- 第 3.1 节理由里“两套的地图范围不同，输入得整套重建”不成立。两套取的都是同一排序下最近的若干条，256 条是否就是 768 条的前 256 条、因而能否不重建而截取，是推断，没有核。负责人“先按方案乙建一批实测，再定”的裁定不受影响。
- 要数的量相应改为：每个训练样本在折线上限之前的候选段数（同一场景的各目标共用一个值，统计按样本键加权），报超过 256 的比例与分位数。
- 我的错误：r3 起写这一条时读的是开关关着的那个函数，没有先看 MTR 配置里的开关。

读码结论（已核实，读的是解码器取地图折线的函数全文；未运行）：

- 数据一侧（r6 更正，已核实，读函数全文，未运行）：UniTraj 自带的 MTR 配置与 Beyond Accuracy 的 MTR 配置都开着手工切段 [C148][C149]，构建据此走手工切段的函数 [C150]。这个函数不读地图范围；它把整个场景的地图按点间距断开、每 20 个点切成一段，段数超过折线上限时按到偏移中心的距离取最近的“折线上限”条 [C151]。先按范围筛、再取最近的那条路径 [C115] 是开关关着时走的，我们的 Wayformer 走的是它。
- 解码器一侧，每层给每个查询凑一个折线集合：先取离同一个偏移中心最近的 256 条作基础集，个数是“256 与输入折线数的较小者”[C116]；再按该查询当前预测的航点取最近的 128 条 [C117]；两者拼起来排序去重 [C118]。
- **所以折线上限为 256 时，基础集就是输入里的全部有效折线，动态取来的 128 条全是重复项、被去掉；每个查询在每一层看到的都是同一个全集。动态收集在方案甲下不起作用。** 主审查会话的这条假设成立。
- 折线上限为 768 时，输入折线多于 256 条的场景里动态收集才起作用。我们的数据里这样的场景占多少没有数过，是未知。

| | 方案甲（整套 Beyond Accuracy） | 方案乙（只改对象上限） |
|---|---|---|
| 与 Beyond Accuracy 的关系 | MTR 的模型代码相同，配置与它在 Waymo 上用的相同（它在 AV2 上把地图范围定为 100 [C126][C127]），删除一侧可以逐模型对照 | 模型代码相同，地图配置不同；对照时要写明 |
| 与 MTR 原设计的关系 | 解码器的动态地图收集不起作用（上面的读码结论）；Beyond Accuracy 的 MTR 用的就是这套配置，它的论文怎么写这一点我没有查 | 地图一侧保持 UniTraj 默认，动态收集保留 |
| 与我们另两个模型的关系 | 地图范围 150，与我们 Wayformer 的 100 不同（AutoBot 正式配置的地图范围我这次没有核） | 地图范围 100，与我们的 Wayformer 相同 |
| 代价 | 折线少，显存与构建体积小（未实测） | 折线是甲的三倍，显存、训练时间与构建体积更大（未实测）；共卡更难 |
| 论文里怎么写 | “MTR 采用 Beyond Accuracy 的配置（32 个对象槽、256 条折线、范围 150 米）；该配置下解码器的动态地图收集退化为对全部折线的注意力。” | “MTR 采用 UniTraj 的默认配置，对象上限改为 32（31 个周围对象），与 Wayformer 的预算相同。” |

**我的决定（待负责人裁）：方案乙。**
- 理由：我们问的是固定对象预算下挑对象的事，改动应当落在对象上限这一处，地图保持模型的原设计，结论才是“原设计的 MTR 在 31 个对象预算下”的结论；方案甲关掉了 MTR 解码器的一个标志性部件，审稿人可以说那不是 MTR。与 Beyond Accuracy 的可比性本来就有限：它取验证最优检查点、6 条里最小的 ADE、6 秒，我们取最后一轮、Top-1、3 秒 [C105]，地图再对齐也换不来逐数可比。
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
- 生成这类文件的脚本在仓库里：对训练集里各中心对象最后一个有效未来位置做 64 类聚类，按对象类型分开，写到配置所指的路径 [C128][C129]。它用的是训练标签，不触及受保护的评估标签；聚类器没有显式设随机种子，两次运行是否相同我没有核。
- Beyond Accuracy：它的仓库里这两个文件与 UniTraj 的逐字节相同 [C130][C131]，它的 MTR 配置指向同一个 6 秒文件 [C132]，全仓库的配置与代码里没有别处改这个键。所以它在 AV2 与 Waymo 上都直接用了自带的 6 秒文件。**更正主审查会话意见里的一处：Beyond Accuracy 没有 nuPlan，它的数据集配置是 AV2、nuScenes、Waymo 三个；“它在 nuPlan 上是否直接用”这个问题不成立，能回答的是它在自己的两个数据集上都直接用。**

我的决定（待负责人裁）：两个数据集都直接用自带的 6 秒文件，不重新聚类。
- 理由：与方案乙同一条原则，改动落在对象上限一处，其余照发布的样子；UniTraj 默认与 Beyond Accuracy 都这样用；我们训练 60 帧未来，时域与文件一致；自车是车辆一类，文件够用。
- 主要风险与会改变决定的证据：这 64 个锚点不是按我们的数据聚的，若与 nuPlan 自车 6 秒终点的分布差得远，精度会受损。可在建好的那一批训练输入上做一项只用训练标签的检查：训练样本的终点到最近锚点的距离分布；若很大比例的终点离所有锚点都远，或 MTR 过不了最低可用性门，改为在各自训练集上重新聚类并登记为偏离。
- 不选的方案：在 nuPlan 与 WOMD 的训练集上各自重新聚类。不选是因为它引入一个我们自己造的部件，还要另外处理聚类的随机性。

### 3.3 “终点离锚点多远算远”的判据（负责人要求在看数之前写定 [C136]；下面是候选，数值未裁定）

**本节的判据候选随 22:45 的裁定作废**：既然各自重聚，就不再需要“多远算远”的触发线。距离比与被用到的锚点个数改作描述量，两个数据集都报，不设门 [C139]。

负责人的建议（他自己标为假设）[C137]：拿 WOMD 训练集上的同一个统计量当参照，nuPlan 明显更差才算远。我同意用 WOMD 作参照，补三点并给一个可以写定的形式：

- **统计量。** 对每个训练样本，取目标对象最后一个有效未来位置（聚类脚本用的同一个量 [C129]），算它到 64 个车辆锚点里最近一个的距离 d。nuPlan 与 WOMD 各在先建的那一批训练输入上算。这项只用训练标签。
- **候选判据。** 记 WOMD 上 d 的第 95 百分位为 q。S 为 nuPlan 样本里 d 大于 q 的比例；两边贴合程度相同时 S 等于 5%。候选：S 超过 10% 记为“远”，触发重新聚类并登记为偏离。**10% 这个数没有像样的推导**（它是“尾部质量翻倍”），按负责人的规矩不能由我自己定：并入本页锁定前送 GPT 一侧的复审，在任何一个 d 被算出来之前写定。
- **我对这个参照的三点保留。** (a) 方向：nuPlan 自车在市区低速、停驻多，终点可能比 WOMD 更靠近原点，d 反而更小；那时距离判据会轻松通过，但 64 个锚点里真正被用到的可能很少。所以另报一个量、不作判据：被至少千分之一样本选为最近锚点的锚点个数，两边并列。(b) 参照的前提是这份文件在 WOMD 上“够用”；它在哪个数据集上聚的仍是未知，我们能说的是 Beyond Accuracy 用它在 Waymo 上训出了可用的 MTR，而它在 Waymo 上的训练目标是否与我们相同没有查清 [C105]。(c) 真正的硬判据仍是登记的最低可用性门；这一项是开训前的预警，用来少白训一次。
- 两边都要有一批按 MTR 配置建好的训练输入才能算，所以 WOMD 也要先建一批。


### 3.4 意图点各自重聚：要登记的性质与对排期的影响

性质的全文在偏离草稿第 6.1 节 [C139]，负责人 22:51 已同意 [C140]，这里不重抄，只列对本页别处有影响的三条：

- 聚类脚本先构建训练集，所以聚类排在全量构建之后；先建的那一批做显存与时间测量时仍用自带文件。
- 每个数据集聚一次，三颗训练种子共用，训练前存档并记摘要；聚类用一个单独登记的种子；同一输入跑两次产物逐项相同才算固定。
- “改动落在对象上限一处”改为两处：对象上限与意图点。论文方法部分照实写。

我原先主张直接用自带文件；负责人裁定重聚，我照办。它带来一条我认为要写明的代价：MTR 不再是“除对象上限外照发布的样子”，与 Beyond Accuracy 的 MTR 在意图点上也不同了。


## 4 与 Wayformer 的关系：能共用的与不能共用的

- 能共用的是按 31 槽算出的逐窗 N 与 L：定义相同（21 帧历史内至少一帧有效的非目标对象），与模型无关。nuPlan 开发集 31 槽下 N 大于槽数的窗口占 65.7%，63 槽下 30.2% [C119][C120]；WOMD 探针总体 31 槽下 54.5%，63 槽下 17.0% [C121][C122]；r7 补：正式评估窗口的计数已回并已把关，保留的 5,858 个窗口上 31 槽为 55.43%、63 槽为 18.50% [C176][C177]。
- **MTR 的输入要重新构建，不与 Wayformer 共用。** 地图折线的条数、每条点数与属性维数都不同，对象张量的属性维数也随模型不同；能复用的是窗口名单、对象身份与名单规则，不是输入文件。
- 名单里当前帧无效的对象，其先后次序由实现决定（Wayformer 线已查明并要求写进方法部分）；MTR 的输入一次建成后以存档为准，不重新生成。

## 5 评估前向会算损失并读真值的处置

- 事实（已核实）：MTR 的前向在训练态与评估态都调用解码器的损失计算 [C123]，损失计算读取目标对象的未来真值轨迹 [C124]。评估态返回的预测取自解码器输出，按代码不经过损失；这一句是读码结论，未运行。
- 要登记的性质（怎么实现由执行方定）：(a) 对受保护的评估集，送进模型的未来字段一律是清零后的输入，损失值算出即弃，不落盘、不进任何输出；(b) 冻结评估入口之前，在替身批次上把未来字段改成另一组值，评估态输出须逐位不变，这项检查不需要标签；(c) 损失路径里若有断言因清零的未来而报错，停下报告，不改模型代码去绕。
- 与已有做法的关系：AutoBot 与 Wayformer 用过的 WOMD 评估缓存（CL250 线）当时是先清零未来再写缓存；MTR 的 WOMD 评估输入不存未来字段（第 11 节第 5 条），评估适配器在内存里补齐五个未来字段，(b) 的两种合成内容也在内存里给（_r6 改）；nuPlan 各评估集照访问门登记，构建记“构建，非读取”。

## 6 确定性（已裁，条文原文在偏离草稿 [C139] 与补充 01 [C140]，以那两份为准）

- 偏离的是 10-30 裁定里的两类要求：对 MTR 两个自编注意力算子，“不支持就报错停止”不起作用，改由归因测试界定它们是不确定性的全部来源；“逐步损失一致”与“检查点状态一致”在正式训练所用的原核上不作要求，改在换上确定反向的验收配置、预先固定的短段上照原文验收。样本身份与次序、初始模型状态仍在正式配置上照原文验收。
- 负责人的三项条件：启动前指定被评分的运行；检查点发布时存逐张量摘要并两机各存一份；未经裁定不给重跑打分。另加一句：不得依据训练曲线决定重启。
- 评估前向的无标签检查在任何开发集打分之前做：重复前向、换批内位置与换批次构成、五个标签键换合成内容而输出不变。换批检查在全部开发窗口的原始输入上做一遍。通过线沿用 Wayformer 计划的两级结构，其中“Top-1 序号相同”一条在装批比较里由第 10 节第 3.6 条取代：Top-1 翻转计数并报告、本身不判失败，另按修订 03 第 3 节的可及条件核完整性；0.1 mm 调查线、1 mm 坐标线、失败比较的留存、重复前向与合成输入两项检查照旧（_r6 改；这一处改的是偏离草稿 S4(b) [C139] 的已裁条文，随本页签字生效）；~~不过时的补救是评估改单样本前向~~（r10 作废，由第 10 节第 3.6 条取代：不过时，该比较在查明原因前不进科学解读，失败的比较留存，证书账本不升为登记账本，正式装批的任何改动由负责人裁），不放宽容差。合成内容一项与第 5 节的 (b) 是同一项检查，以这里的写法为准；它与换批检查是两项，分别判，因为依赖未来输入的输出在两种装批下也可能逐位相同（_r6 改）。
- 这条偏离让我们失去的：不能再用“两次运行逐项相同”证明某次入口修订没有改变 MTR 的训练；检查点丢失即不可重建。
- 我对这份草稿没有异议。读的范围：草稿 r2 与补充 01 全文；它们引用的 10-30 裁定原文与噪声对照登记补充 03 我没有另读。


## 7 排卡与数据（未定，列事实）

- 两张 A100 各 40,960 MiB，11-27 21:28 的读数各已用约 33 GiB [C101]。GPU 0 上有 MIG 子实例（142 停步报告所述 [C125]），MTR 排卡前要查清 MIG 的划分与能否在其中一份上跑。MTR 的峰值显存没有实测。
- MTR 的训练与评估输入要按 31 槽与定下的地图配置构建，**nuPlan 与 WOMD 都要重建**（负责人：“MTR 在 WOMD 上也要重建输入，这份不能漏。”[C138]）。nuPlan 截断前场景库的位置在摸查中（`T5\cl671_mtr_design_draft_and_scene_survey\` 下的派发）；WOMD 转换场景现状的摸查派发在本目录。WOMD 评估窗口的输入受 WOMD 登记与访问日志约束，构建记“构建，非读取”。
- **nuPlan 场景库（摸查报告 [C141]，执行方 11-27 22:31 至 22:35 的读数）：** Wayformer 用过的 20 个训练入口在 243 上都在；第 0002 至 0020 批的入口是索引目录，索引所指的场景实体今天是否齐全没有核。开发集场景库在 241 与 243 各有一份，两份是否逐文件相同没有核。243 的数据盘可用约 5.2 TB。转换器版本与转换时间没有能归到这些场景库上的记录。
- **WOMD 场景库（摸查报告 [C142]，执行方 22:43 至 22:47 的读数）：** 正式训练用的转换场景在 241 的 `converted_v2` 下，100 个分片目录，与正式训练配置的 100 个根一一对应，样本合计 486,484。评估一侧 20 个分片目录都在。训练数据的转换没有记下环境名与包版本，所以训练与评估两侧是否同一转换器版本不能确认；训练一侧在转换写盘前删去了待预测对象列表，评估一侧保留全部源字段。
- **两个要先解决的问题。** (a) 241 存 WOMD 的那块盘只剩约 50 GB，MTR 在 WOMD 上的输入放不下，要另定写到哪里。(b) AutoBot 的 WOMD 训练配置里写的缓存路径在盘上已不存在，根目录下的 `cache_v2` 现在是一个符号链接，指向哪里没有读。它不挡 MTR 的构建（MTR 从转换场景重建），但 WOMD 这条线自己要查清。
- 我的建议（待负责人定）：nuPlan 的 MTR 输入在 243 构建，构建前先由执行方第 1 步核一批索引所指的场景实体在不在；WOMD 的 MTR 输入写到哪台，等 241 上在跑的训练结束后再定，或把约 34 GB 的转换场景拷到盘空的主机上建。（_r6：本条已被取代，只留作来历。负责人 11-29 23:22 裁定 WOMD 评估输入在 241 上建、评估分片不离开 241 [C406]；WOMD 的 MTR 输入按 [C407] 第 3 节在 241 构建，评估输入已建成，见第 11 节第 5 条。）

## 8 竞争解释、对照、分辨率、结果表、最强构造、代价（r7 写全；写着“待实测”的格子等先建的那一批与试训的读数）

### 8.1 这些读数在论文句子里的位置

MTR 照 Wayformer 次要复现计划的结构做：同一套读数、同一套读法，运算对象换成 MTR；两模型配对的是评估窗口，不做跨模型检验 [C102]。第一轮（开发集）θ 的跨模型读法按 8.6 节裁定的规则；在 nuPlan 开发集上，登记的“在又一个架构上观测到同方向的结果”这句话写不出来，能写的是并列的位置句（原因见 8.6 节）。跨模型的支撑因此主要落在描述量、噪声对照与留出集的读数上，这一句是推断。nuPlan 与 WOMD 各判一次。MTR 自己的复现计划（Wayformer 计划那样的逐项表）还没有写；它在本页锁定之后写，在第一个 MTR 标签产生之前冻结。

### 8.2 竞争解释与区分它的观察

| # | 竞争解释 | 它能造出什么 | 本设计里区分它的观察 | 状态 |
|---|---|---|---|---|
| 1 | 对噪声取最大值 | 每窗在 31L 个替换里取最大，没有真实效应也得到正的收益空间 | 噪声对照的单对象与全对象平移搜索曲线、固定 32 次抽取的对照：同样次数的随机扰动取最大，与收益空间并列（计划 2.4 节，MTR 照做） | 有区分观察 |
| 2 | 取决于装批方式的数值偏差 | 赢家身份、近零读数的符号、同赢家份额与窗内秩相关这一类；~~造不出几十毫米的收益空间~~（_r6 撤回：Top-1 换成另一个查询时，即使各条轨迹逐条相同，收益空间也可以变几十毫米，复审 CL783 第 2 条的反例；装批影响的大小由第 10 节的实测比较给出） | 见 8.3 节；r10：批量正式账本加单样本证书账本，开发集同一次访问里两份都打分，对修订 03 第 5A 节覆盖的读数作两种装批的实测比较（第 10 节；噪声对照与非自车不在内，_r7 改） | r10：已定（负责人 11-29 23:22 [C406]） |
| 3 | 训练不可逐位复现 | 一颗种子不再对应一个可重建的模型；“跨种子不迁移”里含同种子重训也会有的波动 | 不区分，也不需要区分：论文写“三次独立训练”，被评分的运行在启动前指定（第 6 节），不写“差异来自种子” | 范围写法，已裁 |
| 4 | 配置改动带来的弱模型 | 31 槽、重聚的意图点、折线上限使 MTR 偏离发布状态，收益空间来自一个被削弱的模型 | 最低可用性门：失败则该检查点不作收益空间的科学解读 [C172]；原生误差并列报告；意图点的两个描述量。31 槽的 MTR 与 63 槽的 MTR 之间的差别本设计不区分，论文的话限定在“31 个对象预算下的 MTR” | 一处取舍，照实写 |
| 5 | 共同的已实现未来 | 各次训练的赢家在同一条真值上打分，赢家一致可以来自真值而非输入 | 重测一支的迁移参照与归一化量，以及扰动目标一支的对应量（计划 2.4 节） | 有区分观察 |
| 6 | 代数上必然 | 收益空间取“与 0 比的最大值”，必非负；策略的兑现不会超过它 | 结论不靠收益空间大于 0 本身，靠策略兑现对 Δ 的位置、兑现比与迁移比；阳性对照见 8.4 节 | 有区分观察 |
| 7 | 按车日或录制聚集 | 带太窄 | 日级带与聚类带、三级等权（计划第 6 节）。WOMD 没有车日，照 WOMD 自己的登记 | nuPlan 有；WOMD 待其登记 |
| 8 | MTR 特有：评估态 64 路经 NMS 留 6 条，分数不归一 | 输入的微小改动可以换掉留下的 6 条 | 登记原文：模态编号取模态概率最高的那个，切换指示是动作下的编号与原始输入的编号不同 [C213]；同模态的收益空间是不切换的动作上的最大收益与 0 的较大者 [C214]。MTR 上编号取查询序号 [C209]；Top-1 是 64 路里分数最高的查询，不经过 NMS 的取舍（第 2 节），所以切换指示与同模态的收益空间都从 NMS 之前的 64 路输出算，不出现“原始输入的 Top-1 查询在变体里被 NMS 压掉”的缺失。NMS 够得着的是 minADE@6 与留下哪 6 条。换模态份额并列报 Top-1 终点位移 [C209] | **r8：已有定义**；并列规则与概率加权 ADE 的权重待登记 |

**第 8 条的说明与两项待登记（r8）。** 裁定第 2 条里“同模态的量从 NMS 之前的 64 路里按原始输入 Top-1 的序号取”一句，对上登记原文后的写法是：在 64 路输出上定每个动作的 Top-1 查询序号，序号与原始输入相同的动作算不切换，同模态的收益空间在这些动作上取最大。台账 08:47 条担心的缺失不会出现，原因见上表。另一种读法（不管变体的 Top-1 是谁，都拿原始输入 Top-1 那一路在变体里的轨迹打分）是登记里没有的新量，我不加：它不服务第 1 节的句子，AutoBot 与 Wayformer 上也没有登记对应的量。相邻意图点之间的切换轨迹可以几乎不动，所以 MTR 的换模态份额不与另两个模型的直接比，这一句是假设，未核。

- 并列规则（我的决定，待负责人裁）：64 路最高分并列时取查询序号最小的一路，在模型之外从 64 路输出算。理由：Wayformer 计划的规则是取首个最高、保留原序 [C234]；NMS 里降序排序对并列分数的先后，代码没有写明，是否稳定我没有查。无标签检查的性质：全部开发窗口的原始输入上，模型外算出的 Top-1 轨迹与模型返回的 6 条里分数最高的一条逐位相同（_r6：最高分并列时照第 10 节第 3.2 条判）。不选的方案：直接用模型返回的第一条；并列时它取决于排序实现。r10：照此写进第 10 节第 3.2 条，随本页签字定。
- 概率加权 ADE 的权重（我的决定，待负责人裁）：在 64 路上算，用 64 路 softmax 概率。理由：登记补充 01 要求直接用账本里存的模态概率、不重新归一化、概率和偏离 1 即停 [C215]；64 路 softmax 的和为 1，这条门原样适用，而且不随 NMS 留下哪 6 条而变。不选的方案：把留下的 6 个分数重新归一化；它与“不重新归一化”相悖。代价与会改变决定的证据：与 AutoBot、Wayformer 的 6 模态加权量模态数不同，并列时写明；账本要存 64 路输出，体积见 8.8 节，（_r6 删去原来“排不下时改存 64 路概率与逐路 ADE 所需最小量”的退路：逐路 ADE 恢复不了第 10 节第 3.3 条要的逐查询坐标差，存储以第 10 节第 3.1 条为准。）minADE@6 照旧用 NMS 留下的 6 条。r10：照此写进第 10 节第 3.1、3.5 条，随本页签字定。与登记口径的对照（负责人 01:21 要求在 r10 核）：登记补充 01 写明“概率加权 ADE 直接用账本里存的模态概率加权，不重新归一化；某个动作的概率之和与 1 相差超过 1e-6 时停下报告”[C215]。64 路 softmax 的和为 1，这道门原样适用，检查与权重都施于这个 64 维向量本身。~~留下的 6 个分数和小于 1，要过门只能重新归一化~~（_r6 更正：其余 58 个合计不超过 1e-6 时，6 个也能过门，所以“只能”说过头了）；选 64 路的理由是模态总体本来就是 64 个查询（第 10 节第 3.1、3.5 条）；代价是与 AutoBot、Wayformer 的 6 模态加权量模态数不同，并列时写明。

### 8.3 数值偏差这一条：核到的事实、范围、MTR 的两个候选

**核到的事实（读代码与记录原文；未运行任何模型）**

- AutoBot，nuPlan 开发集：账本工具把每个窗口的动作排成一列，原始输入在最前，按批大小从头切块，批不跨窗口 [C153]。我按这一装批、批大小 128，从逐窗对象数算出的窗数、批数、动作数，与噪声对照代码冻结记录里三颗种子的数逐数相同 [C154][C157]。三颗种子各自按同一分批重做完整零幅账本，8,745 片与正式账本逐位一致 [C155]。
- 这种装批下，1,688,922 个动作里有 1,382,526 个不在原始输入所在的第一批，2,915 个窗口里 2,200 个多于一批 [C158]。所以“变体与原始输入不同批”是多数情形。
- AutoBot，WOMD：三颗种子的正式账本用的是同一个工具包、同一个分批函数、批大小 128。入口把批大小写成常数并把它传给同一个分批函数 [C160][C161][C163]；入口断言的工具包摘要等于本机这份工具包按同一规则算出的摘要 [C162][C164]；种子 3 的账本头存有批大小 128 [C165]；种子 1、2 的账本头本机只存了摘要，我用已存的字段加批大小 128 重建后摘要相符，换成别的批大小都不相符 [C166]。WOMD 的入口另有一组“换序”前向单独成批，我读了入口全文，它不在收益读数的动作列里。
- Wayformer：正式账本我没有找到任何记录；台账里执行方 11-27 19:46 的读数是两颗种子训练到 130 与 128 轮（共 150 轮）。计划管着的是：噪声对照“各用本种子账本 batch、实际尾批、不跨窗、不加陪同行”[C167]，评估批大小列在待裁事项里待签 [C168]。**所以回复 [C152] 第 4 节里“Wayformer 的账本已做完”这半句与记录不符；Wayformer 的评估装批现在还能选。** 31 槽专用的账本工具我没有找到（没有在 T5 根目录递归找）。
- r8：负责人 11-28 08:52 确认 Wayformer 的单样本前向吞吐与 MTR 的一并测 [C208][C216]。Wayformer 的评估装批与 MTR 的一起等吞吐读数再定；计划里评估批大小本来就列在待签 [C168]。

**范围（四层）**

1. 同一窗口里各候选减的是同一份原始输入的输出，原始输入一侧的偏差是全窗共同的平移：不改变谁是赢家，移动的是靠近零的读数的符号。能改变赢家的是各变体彼此之间的位置差（不同的行、不同的批、不满的尾批）。前半句的依据是账本结构（原始输入是每窗动作列的第 0 个）；打分代码我没有读，这一层按推断写。（_r6 补：共同平移不改变各替换之间的次序，但可以改变它们与弃权的比较，从而改变收益空间。）
2. 这种差随装批方式固定，同一装批下可重现 [C155]，不是每次运行都变的随机量。措辞用“取决于装批方式的数值偏差”。
3. ~~它够得着赢家身份与近零读数，够不着收益空间的大小~~（_r6 撤回：下面是 AutoBot 上的观测，不是对 MTR 的界）：AutoBot 上批内位置与批次翻转的实测上界约 0.19 mm [C169]，赢家差中位数 0.499 mm，合法删除收益 27.71 与 32.27 mm [C170]。MTR 上这几个数是多少待实测。
4. 假设，未核：动作次序固定，批内位置与“删第几槽、换入第几个候选”绑在一起。位置带来的偏差若对某些位置有稳定方向，会跨种子、跨窗口一致地偏向某些动作，抬高同赢家份额这一类读数。检验：换批检查里把同一动作放到不同位置，看 Top-1 与轨迹差是否随位置有方向。这项检验要写进偏离草稿 S4(b) 的做法里。

**负责人 11-28 08:52 的裁定（r8）。** AutoBot 开发集账本不重做；位置方向性检查排在 AutoBot 留出集揭示之前 [C208][C217]。

**AutoBot 留出集账本的状态（r8 查，读留出登记冻结件；没有连服务器）。** 登记写明：7b 获批前不读取、不列出留出数据 [C218]，不打开、不列、不构建任何留出输入 [C219]；次序是批准、受保护构建与核对、无标签前向与账本、封存、连接标签 [C220]；账本的保留内容、预算及其余安排在 7b 定 [C221]。7b 的批准记录，我在台账含“7b”的各行与总交接主文件里没有找到。据此留出集账本还没有生成；这一句是从记录推断。含义有两条。第一，检查结果要赶在 7b 绑定留出集账本的装批之前回来，比“揭示之前”更早。第二，结果不好时的补救是在 7b 里给留出集账本另定装批（单样本前向，或原始输入与各动作固定批内位置），代价是前向时间，不涉及标签。检查的通过线沿用已登记的容差门 [C145]；“有方向”怎么判还没有推导，先问 Codex 与 Fable，再请负责人定。

**MTR 的评估装批：两个候选并列，现在不定**（r10：负责人 11-29 23:22 裁定“MTR 评估用批量加证书”[C406]；下表与下面的倾向段作废，留作来历；登记条文见第 10 节。证书账本把候选甲的单样本前向作为第二份账本保留下来，同一次访问里两份都打分，所以第 2 条竞争解释由实测直接回答，不靠两级线界定。）

| | 候选甲：单样本前向 | 候选乙：批量前向，加已裁的两级线与单样本补救 |
|---|---|---|
| 对第 2 条竞争解释 | 从构造上消掉：每个动作的输出取决于它自己的输入，不取决于同批的别的行 | 靠全量换批检查的实测来界定；第 4 层的方向性检验要另做 |
| 零幅一支 | 与原账本自然同装批 | 须与原账本用同一种装批，否则判读停在第一步 [C140] |
| 前向次数（每颗种子） | nuPlan 开发集 2,563,170 次，单窗最多 8,557 次 [C156]；WOMD 正式窗口 3,150,786 次，单窗最多 7,441 次 [C159]。噪声对照的前向另计，没有算 | 次数相同，按批走 |
| 耗时 | 待实测（单样本前向每秒多少次） | 待实测 |

我的倾向（等吞吐读数，不是决定）：吞吐排得下就选甲。理由：甲把一条竞争解释从“量过、在线内”变成“不存在”；乙即使过了两级线，1 mm 的通过线与赢家差中位数仍是同一量级 [C169][C170]。会改变倾向的证据：单样本吞吐使三颗种子、两个数据集连同噪声对照排不进可用的卡时。试训派发里把“单样本前向每秒多少次”列为要取回的读数。

### 8.4 对照

- **阳性，打分管线：** 构造轨迹与伪真值核对，以原始输入的输出作伪真值时原生误差为 0、各动作收益不大于 0 [C167]。
- **阳性，策略管线：** 登记的阳性对照，五项策略的兑现均值里最大的一项须严格大于 Δ [C171]。台账记着 AutoBot 策略阶段的阳性对照没有通过（r8 读了报告：五项里最大的一项是 0.53 mm，Δ 为 3.19 mm，状态为未通过 [C232]）；MTR 上它同样可能不通过，8.6 节单列一行。
- **阴性：** 零幅一支，期望与原账本逐位相同（r10：零幅一支照正式账本的装批，第 10 节第 1 条）；同样次数的随机扰动搜索（对第 1 条）；五个标签键换成合成内容而输出不变（第 6 节）。

### 8.5 分辨率

- 抽样单位：nuPlan 是车日，开发集 40 个车日、2,915 个窗口，31 槽下有对象可换的 1,915 个 [C119]。WOMD 正式窗口 5,858 个，31 槽下有对象可换的 3,247 个 [C159]；WOMD 没有车日，抽样单位照 WOMD 自己的登记。
- 能分辨的最小效应：登记的 Δ，即该模型三颗种子开发集原生误差日等权均值的平均的 1%（Wayformer 计划的定义；_r6：MTR 的 Delta_MTR 由第 10 节第 2.1 条定义，读数编号沿用 Wayformer 计划，MTR 的对应表在 MTR 的计划里写）。日级带的半宽在标签之前算不出来。
- 数值下限：r10 起为每个覆盖读数在两种指定装批之间的实测差（第 10 节，修订 03 第 5A 节），以及覆盖读数的事先界；噪声对照与非自车不在实测比较内，minADE@6 与概率加权 ADE 没有事先界（_r6 改）。
- 带半宽先验（r8 补；读 AutoBot 策略阶段报告的 θ 表，由脚本重算 [C222]）：AutoBot 在 nuPlan 开发集、40 个车日、名义 98.75% 带下，三系统平均的 θ1 至 θ4 点值为 −1.01、−0.67、−0.17、−0.17 mm，带半宽为 1.18、1.17、0.73、0.86 mm，合 Δ 的 0.37、0.37、0.23、0.27 倍 [C223][C224][C225][C226]。逐系统的带半宽在 0.165 至 2.638 mm 之间，最宽的合 Δ 的 0.83 倍 [C233]。四条三系统平均的带都含 0，上端都在 Δ 之下。逐系统的点值符号在 AutoBot 自己的三个系统之间就不一致：θ2 与 θ3 都是两负一正 [C227][C228]。
- 对 MTR 的含义（推断）：同样 40 个车日时，逐系统的带大致能把 Δ 量级的 θ 与 0 分开，分不开 1 mm 以下的符号。WOMD 上 AutoBot 的 θ 我没有找到，WOMD 没有先验。

### 8.6 结果表（nuPlan 与 WOMD 各判一次；分类取自登记读法，不设新的数值线）

第一轮、开发集对开发集，逐个 θ 判，不设四个 θ 合起来的裁决 [C308]。每个模型按登记的名义带对 0 分三态（带在 0 之下、含 0、在 0 之上），对各自的 Δ 也按带分三态；格子与逐字的句子在修订 02 的草稿第 3 节 [C305]，这里只列格子。

| 格 | 条件 | 论文写什么 | 下一步 | 我的概率 |
|---|---|---|---|---|
| 门失败 | 最低可用性门不过 | 报告失败；该检查点不作收益空间的科学解读 [C172] | 查配置，重训另行登记 | 见概率文件 r3 [C309] |
| 1 | 至少一方的带含 0 | 不写方向句；写位置句，附各自阳性对照是否通过 | 并列进五模型表 | 同上 |
| 2 | 两方同侧，对 Δ 的状态相同且都不含 Δ | 登记的同向一行 | 同上 | 同上 |
| 3 | 两方同侧，对 Δ 一个在下一个在上 | 登记的并列一行，写明大小不同 | 同上 | 同上 |
| 4 | 两方同侧，至少一方的带含 Δ | 不写大小的比较 | 同上 | 同上 |
| 5 | 两方的带分在 0 的两侧 | 登记的方向相反一行，点名这个 θ | 先看 8.2 节各条在该模型上的读数 | 同上 |

另有一句正文点名句：某个模型 θ1 的带整条在 0 之上时，不论落在哪一格，正文照实写出 [C307]。

另外两类读数不按 θ 分区：噪声对照的搜索读法与重测读法，各照计划 2.4 节的分支输出原句；策略阳性对照未通过时照登记的降级条款。

**读法的来历（r9）。** 登记读法没有定义“同向”“方向相反”。问询两方与一轮反驳之后的提案见把关记录 [C303][C304]；负责人 11-28 10:51 裁定同意，并改两处：对 Δ 的位置也用带判；第 1 格与新多出的第 4 格的句子逐字写定，含带阳性对照说明的位置句与 θ1 的点名句 [C307]。他另裁：修订要点明改的是登记里“不设新的门槛”那一句；Wayformer 的开发集打分等修订登记完再做 [C310][C311]。

- 事先看清的后果：AutoBot 开发集四个 θ 的三系统平均带都含 0（8.5 节），所以 nuPlan 开发集上，凡两方都有状态的比较都落在第 1 格；对方没有状态（点不有限或带不可用）时按修订 02 第 2 节的无状态出口，不写格子句（_r6 改）。五格里第 2 至 5 格在 nuPlan 开发集上到不了；它们对 WOMD 与以后的比较才起作用。这一轮 θ 的跨模型比较分量很轻。
- 字面的点值符号分类在每次比较旁印出；按重算，一个与 AutoBot 均值相同的模型在四个 θ 里至少一个反号的概率约一半 [C312]，这是不用纯符号读法的理由。
- 名义带固定了三颗种子，对训练随机性偏窄；θ1 三颗种子之间折成平均的标准误约 0.67 mm，大于车日重抽的 0.42 mm [C313]，只有两个自由度。修订的披露段照实写。
- MTR 的计划照抄同一条规则，在第一个 MTR 标签之前冻结。

### 8.7 最强构造：带进来的教训

- 弱选择器的教训（mini 预实验与策略阶段）：MTR 上的策略族照 Wayformer 计划，用本模型自己的收益重新拟合，不搬别的模型的权重。
- 数值偏差的教训：评估装批在读任何标签之前定，零幅一支与原账本的装批一起定。
- “核实某项”的条文在启动前确认证据届时存在：被评分运行的指定与保存安排排在启动之前；检查点的逐张量摘要与两机各存一份在检查点发布时做（第 6 节；_r6 更正）。

### 8.8 代价

- 评估前向：见 8.3 节的次数；耗时待吞吐读数。
- 训练：40 轮乘 3 颗种子乘 2 个数据集；每轮时间与峰值显存待试训。
- 数据构建：Wayformer 20 批在 243 上成功尝试合计约 89.9 小时是旧读数（台账 11-28 07:14、07:21 两条），MTR 的构建入口开的进程数不同，不能直接当预估；先建的那一批给实测。
- 真值访问：nuPlan 开发集与留出、WOMD 各照各自的登记，次数在 MTR 的计划里写。
- 账本体积（r8，脚本从前向次数算；按每个动作存各路前 30 帧 xy、单精度）：存 6 路时 nuPlan 开发集每颗种子约 3.4 GiB、WOMD 约 4.2 GiB [C237][C238]；存 64 路时约 36.7 GiB 与 45.1 GiB [C235][C236]。8.2 节概率加权 ADE 的决定用到 64 路。r10：正式与证书两份账本各存 64 路（第 10 节第 3.1 条），nuPlan 开发集每颗种子约 73.3 GiB、WOMD 约 90.1 GiB（上面两个字节数各乘 2，未另计逐动作的 64 路概率与 6 条身份，这两项每动作约 0.3 KB）。

### 8.9 本页锁定前还欠的（r10 更新）

1. 整页送 GPT 一侧复审，负责人对确切字节签字。签字一并定：第 1 节改后的句子；8.2 节的并列规则与概率加权 ADE 的权重（第 10 节第 3.2、3.5 条）；第 10 节条款；第 11 节的配置。
2. 已定，移出本表：评估装批（第 10 节）；地图方案（第 11 节）。
3. AutoBot 位置方向性检查：r10 不改原文，状态以那条线的记录为准。
4. 噪声对照在 MTR 上的前向次数（nuPlan 已有每颗种子 30,051,639 次、WOMD 36,420,498 次的读数，见交接 [C401] 第 1 节；登记在 MTR 的计划里写）。
5. 删除与替换的写法、检查点两行（第 2 节表里仍是待定或待登记）。
6. WOMD 上没有 θ 的先验。
7. MTR 自己的复现计划（Wayformer 计划那样的逐项表）在本页签字之后写，第一个 MTR 标签之前冻结；Delta_MTR 的定义以第 10 节第 2.1 条为准。
8. 意图点各自重聚排在全量构建之后（第 3.4 节）；正式训练派发与启动前的 WALK、EVIDENCE 另写。
9. **8.6 节补第二轮两项终点与噪声对照的结果区间与对应句子**（负责人 11-28 11:39 第 4 条“MTR 及后续模型含第二轮与噪声对照：同意，照它说的补设计页 8.6 节”[C420]）。r9 与 r10 都还没有补；要先读噪声对照登记的读法分支与留出登记的两带读法。本页签字定的是第 10、11 节与第 1 项所列各点；这一项在 MTR 第一个标签之前补齐并另签。（_r5 补：_r4 漏列了这一项。）

## 9 读了什么、没读什么

读了全文：UniTraj 与 Beyond Accuracy 的 MTR 配置文件；解码器取地图折线的函数与调用它的循环一段；MTR 前向函数；数据集基类里筛地图折线的一段。读了一部分：损失计算函数里读真值的各行；Wayformer 配置里对象与地图四行。本稿另读了：聚类脚本全文；Beyond Accuracy 的 AV2 数据集配置与说明文件里讲地图预处理的两行；两个意图点文件的操作码。没读：编码器的局部注意力怎样处理地图折线（不决定上面的结论）；MTR 数据集类；聚类所用的随机数来源。

r7 另读了全文：台账自 11-27 20:50 起的各条；交接、回复与发现记录；偏离草稿 r2 与补充 01；AutoBot 账本工具的分批函数所在文件前 140 行；WOMD 账本入口第三版全文与种子 3 版本的差异；噪声对照代码冻结记录的闸 V 一节；Wayformer 计划的范围段、1.1 节、2.4 节、第 3 节表、第 6 节、第 7 节。没读：打分代码；噪声对照的生产代码；Wayformer 计划其余各节；MTR 的 NMS 代码；AutoBot 各 θ 的开发集结果表；r6 第 1 至 7 节所引的各源文件（沿用 r6 的引用）。

r8 另读了全文：交接与裁定记录及两份引用核对回执；r7；上一份交接 [C178] 的正文；台账自 11-28 08:19 起的各条；NMS 函数与 MTR 的出口函数、评估态前向的出口一段；AutoBot 策略阶段报告的摘要一节、θ 表与阳性对照一节。读了一部分：登记修订冻结件的 B3 末尾至 B5 开头；登记修订补充 01 含“模态”的各行；留出登记冻结件含“7b”“账本”的各行；Wayformer 计划 v0.2 的第 1 节与第 6 节、第二稿的范围段、1.1 节表与来源表；总交接主文件讲留出登记的一节；留出登记修订 r7 含“ledger”“7b”的各行。没读：打分代码；噪声对照的生产代码；AutoBot 的账本工具与换批检查的代码（写方向性检查的问询与派发之前要读）；最低可用性门的定义；偏离草稿 r2 与补充 01（沿用 r7 的引用）；研究日志。

r9 另读了全文：裁定记录与回执；台账自 11-28 10:19 起的各条（两个会话对提案的意见）；问询的两份答复、Codex 的补充答复与对反驳的回复；Wayformer 计划修订 01；计划第二稿读法一节各行与带的一段。197 份裁定记录检索“同向”“方向相反”无命中。没读：阳性对照的登记原文（策略阶段登记所引各行）；Wayformer 训练线近期的派发里有没有会自动开始开发集打分的步骤。

## 10 MTR 评估装批条款（随本页签字登记；正文英文，取自条款草稿 r5 [C403]，只把绑定从修订 03 草稿 r9 改为已签字的 r10 [C404]；_r6 照复审 CL783 第 1、3 条改第 3.2 条末句与第 3.6 条，见 [C423]）

负责人 11-29 23:22 裁定 MTR 评估用批量加证书 [C406]；11-30 01:21 裁定条款草稿 r5 随本页 r10 签。下面条文中的“section 1, 2 …”指修订 03 r10 的各节，唯一例外是写明“section 10.x of this page”的地方，指本页第 10 节的各小节；“MTR design page r9 / r10”指本页的 r9 与本版。（_r4 改：负责人 01:45 指出第 10.1 条原写“the MTR binding of section 2”，按本说明会读成修订 03 的第 2 节；条款草稿 r5 里那是它自己的第 2 节，并入时加了这句说明才产生冲突。）

These clauses register the MTR evaluation packing on nuPlan development by applying Wayformer Amendment 03 r10 (SHA-256 6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301, signed by the owner on 2026-11-30 01:29 [C404][C405]) to MTR, with the bindings and substitutions below. Where the two texts differ, this section governs for MTR. They enter the MTR design page r10 verbatim and are signed with it.

### 10.1 Applied sections

Sections 1 (items 1 to 4), 2, 3, 4, 5, 5A and 6 of Amendment 03 r10 apply to MTR on nuPlan development, with every Wayformer-specific name replaced by the MTR binding of section 10.2 of this page: batched formal ledger in groups of 128 within a window; single-sample certificate ledger; integrity checks; Top-1 changes counted in every packing comparison without failing by themselves; best-action certificate; the a-priori bounds with the strict two-direction range and existence condition for the covered readings; the exact comparison of section 5A, including its scope, estimand, reporting, integrity check against the bound, staging of derived products and primacy items; and the three-axis writing rules. The noise controls follow the formal ledger's batching and, like the non-ego arm, are outside the exact comparison.

### 10.2 MTR bindings

1. **Threshold.** Delta_MTR is the MTR counterpart of Delta_WF registered in the MTR design page: 0.01 times the mean over MTR's three registered seeds of the day-equal-weighted development S0 Top-1 ADE, in mm, computed from MTR's formal ledgers and locked before any MTR policy gain, formal or certificate, is computed. Every Delta in the applied sections reads Delta_MTR. Seeds, support, readings and their identifiers are those of the MTR design page r10.
2. **Access.** The certificate ledger of an MTR seed is scored in the MTR formal scoring access that follows the usability gate F3 on the matched subset, after MTR's formal outputs for that access are written with their digests and receipt; the order and independence of section 5A item 2 apply.
3. **Timing.** These clauses are registered with the MTR design page r10 before the first formal MTR ledger is built and before any comparison between the two packings is seen; the external publication time is recorded independently of either event.

### 10.3 MTR substitutions

1. **Mode outputs and storage.** MTR's evaluation output has 64 query trajectories and a 64-way softmax over their scores, of which NMS keeps 6. Each ledger stores, per action: the 64 post-softmax probabilities in query order, the 64 query trajectories (first 30 frames, xy), and the identities and order of the 6 NMS-kept queries in that packing. Any compact storage keeps at least these.
2. **Top-1.** Top-1 is the query with the highest stored post-softmax probability; at an exact tie, the lowest query index; computed outside the model from the stored 64-way vector. The integrity check of section 2.1 compares the stored Top-1 with this rule, and the 64 probabilities must be finite and sum to one within 1e-6. The label-free check of the MTR design page r9 (the trajectory computed outside the model equals the highest-scored of the model's 6 returned trajectories on every development original) is retained as follows: where the highest probability is unique, the model's highest-scored returned trajectory must equal the trajectory of that query; at an exact tie, the model's returned winner must be one of the maximising queries and the ledger's Top-1 must be the lowest maximising query index. The NMS identities and order actually returned are stored per packing (item 1).
3. **Per-action differences.** e(a) uses the Top-1 query trajectories of the two passes over the 30 scoring frames. The coordinate line and e6(a) are taken over the 64 query trajectories compared query index by query index.
4. **Reach.** The margin and the largest probability difference of section 3 are taken over the stored 64-way vector.
5. **Readings on kept trajectories.** minADE@6 uses the 6 trajectories kept in each packing; the probability-weighted ADE uses all 64 probabilities without renormalisation. Both are covered by the exact comparison of section 5A only [C404]; they have no a-priori bound.
6. **Changed-batch failure.** This section replaces the remedy of the MTR design page r9 (switching evaluation to single-sample when the changed-batch line fails) and its two undecided packing candidates. If the coordinate line fails, the comparison does not enter scientific reading until the cause is found, the failed comparison is kept, the certificate ledger is not promoted to the registered ledger, and any change of the formal packing is the owner's ruling. For packing comparisons it also replaces the identical-Top-1 condition of S4(b) of the MTR determinism deviation: Top-1 changes are counted under section 3 of Amendment 03 r10 and do not fail a comparison by themselves; the investigation and coordinate thresholds of S4(b) stay. The other label-free checks of r9 (all development originals, future-field masking and its synthetic independence check, forward determinism, designated run and checkpoint receipts) are retained.

### 10.4 Outside these clauses

MTR on WOMD is registered with MTR's WOMD readings; these clauses carry over when that registration is written, disclosing what is known at that time. Any MTR held-out certificate ledger is decided at MTR's 7b step with the held-out registration.

## 11 r10 新定的配置与工程改动（随本页签字登记）

1. **地图方案乙与训练批量。** 768 条折线、地图一侧照 UniTraj 默认，对象上限 32（31 个周围对象）；微批 64、梯度累积 4 步，每个完整的累积组见 256 个样本，与 UniTraj 默认的 train_batch_size 256 相同 [C409]；一轮末尾不满 4 个微批的组按训练器的实际做法处理，执行方在正式训练的交付里记下尾组做法，本页不登记“每次更新恰好 256 个”（_r6 改）；开启 expandable_segments；输入以 lzf 压缩存放。依据：事先写定的规则判定为乙（压缩后每样本 0.432 MB、八进程解码每样本 2.80 ms，都在规则线内）[C407][C408]。披露一处与默认不同的数值行为：MTR 的折线编码器用 BatchNorm1d [C410]，归一化统计在每个微批内（该微批的有效折线行）计算，梯度累积不会把四个微批合起来算（_r6 改）；把关记录判断影响很小，这是推断，没有测 [C411]。论文方法部分照实写。
2. **WOMD 的帧数。** 历史 21 帧、未来 60 帧，与 AutoBot 在 WOMD 上的训练登记相同 [C414]，也与 Wayformer 的 WOMD 模块草稿 v0.4 相同（未冻结）[C419]；负责人 11-29 23:22 要求 MTR 照 AutoBot 与 Wayformer 在 WOMD 上的同一个数 [C415]。
3. **LambdaLR 适配（工程改动，披露）。** 部署的 MTR 给 LambdaLR 传 verbose=True，所装的 Torch 不接受这个参数 [C412][C413]。正式训练入口用试训时的同一种适配：在 fit 里去掉这一个日志参数，构造完成后复原；优化器、学习率调度、步数不变 [C418]。论文的实现说明写一句。
4. **人行横道单点段。** 构建代码不改，方法部分写明沿用 UniTraj 中 MTR 的切分规则 [C416][C421]；它与 MTR 官方仓库是否相同没有核（_r6 改）。
5. **WOMD 评估输入。** 已在 241 上按“建不是读”构建：5,858 个窗口，14 个历史、地图与身份字段，未来字段 0 个，访问记录写入 CL250 的公开记录 [C417]。第 5 节与第 6 节的无标签检查（解码器在评估态也复制未来字段，五个标签键换合成内容而输出不变）仍在任何账本之前做。

r10 另读了全文：交接 CL778；修订 03 r10 与签字记录；条款草稿 r5；负责人 11-29 23:22 与 11-28 15:46 的裁定记录；补充 04 把关与事先规则的决定；登记补充 01 的概率加权一句；WOMD 训练登记第 40 行 [C401][C403][C404][C405][C406][C407][C215][C414][C416]。读了一部分：试训 Phase B 把关 r2 的第 14、51 行，Phase C 把关的第 35 至 39 行，UniTraj 的 MTR 配置第 51 行。没有重读 r9 其余各节引用的原文（r10 未改那些文字）。

```claims
C101 | sha | T5\cl669_gate_three_deliveries\GATE_CL669_THREE_DELIVERIES_r2.md | daae739c0acbef0b15216f1a0b9fc84f975db8b52162ed7282ec5b7075a08758
C102 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C103 | sha | T5\cl665_third_model_142_checks_and_ndpnet\DEV_WINDOW_COUNTS_BY_K_run2.txt | 1f4cb639cdc6a4e2cc948fdde6f6e23ad1c775bbae02324312e1e16d3bd8f3e2
C104 | sha | T5\cl667_cl665_revisions_and_two_dispatches\WOMD_PROBE_CL196_COUNTS_BY_K_run1.txt | 91af095dcefe2e81744d0fef96eac3843cfa56949be1f48c8546613a463602e7
C105 | sha | T5\cl654_cl649_report_gate\GATE_CL649_REPORT_r2.md | 2d620b63691068a2699fbb2d56dc51cdaaecff3f55cd5ca961793c46ef1b215d
C106 | line | T5\cl654_cl649_report_gate\GATE_CL649_REPORT_r2.md | 9 | contains "在五个模型上成立，其中两个模型的代码不来自 UniTraj"
C107 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 41 | contains "max_epochs: 40"
C108 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 55 | contains "max_num_agents: 64"
C109 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 56 | contains "map_range: 100"
C110 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 57 | contains "max_num_roads: 768"
C111 | line | T5\cl649_three_model_tech_survey\repos\beyond_accuracy\unitraj\configs\method\MTR.yaml | 55 | contains "max_num_agents: 32"
C112 | line | T5\cl649_three_model_tech_survey\repos\beyond_accuracy\unitraj\configs\method\MTR.yaml | 56 | contains "map_range: 150"
C113 | line | T5\cl649_three_model_tech_survey\repos\beyond_accuracy\unitraj\configs\method\MTR.yaml | 57 | contains "max_num_roads: 256"
C114 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 303 | contains "range 100、384 条路、每条 30 点"
C115 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\datasets\base_dataset.py | 786 | contains "topk_idxs = np.argsort(polyline_center_dist, axis=-1)[:, :num_of_src_polylines]"
C116 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\MTR.py | 537 | contains "base_dist.topk(k=min(num_polylines, num_base_polylines)"
C117 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\MTR.py | 550 | contains "dynamic_dist.topk(k=min(num_polylines, num_waypoint_polylines)"
C118 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\MTR.py | 561 | contains "sorted_idxs = collected_idxs.sort(dim=-1)[0]"
C119 | output | T5\cl665_third_model_142_checks_and_ndpnet\DEV_WINDOW_COUNTS_BY_K_run2.txt | regex K=31 N_gt_K=1915 share=0.6569 | exactly 1
C120 | output | T5\cl665_third_model_142_checks_and_ndpnet\DEV_WINDOW_COUNTS_BY_K_run2.txt | regex K=63 N_gt_K=881 share=0.3022 | exactly 1
C121 | output | T5\cl667_cl665_revisions_and_two_dispatches\WOMD_PROBE_CL196_COUNTS_BY_K_run1.txt | regex K=31 N_gt_K=3243 share=0.5447 | exactly 1
C122 | output | T5\cl667_cl665_revisions_and_two_dispatches\WOMD_PROBE_CL196_COUNTS_BY_K_run1.txt | regex K=63 N_gt_K=1014 share=0.1703 | exactly 1
C123 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\MTR.py | 58 | contains "loss, tb_dict, disp_dict = self.motion_decoder.get_loss()"
C124 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\MTR.py | 653 | contains "center_gt_trajs = self.forward_ret_dict['center_gt_trajs']"
C125 | line | T5\cl471_wayformer_training\REPORT_CL665_142_READONLY_STOP_20261127.md | 86 | contains "GPU 0 按已存 CL471 watcher 读数有一个 MIG 子实例"
C126 | line | T5\cl649_three_model_tech_survey\repos\beyond_accuracy\README.md | 57 | contains "Waymo uses the method defaults (150 m)"
C127 | line | T5\cl649_three_model_tech_survey\repos\beyond_accuracy\unitraj\configs\dataset\av2.yaml | 11 | contains "map_range: 100"
C128 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\k_means.py | 43 | contains "kmeans = KMeans(n_clusters=64)"
C129 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\k_means.py | 31 | contains "ego_gt = inputs['center_gt_trajs'][..., :2]"
C130 | sha | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\cluster_64_center_dict_6s.pkl | c4239e2f6261e1811de43fcf5a65e19245cf0cc1bbb281c52119bf250d7bab88
C131 | sha | T5\cl649_three_model_tech_survey\repos\beyond_accuracy\unitraj\models\mtr\cluster_64_center_dict_6s.pkl | c4239e2f6261e1811de43fcf5a65e19245cf0cc1bbb281c52119bf250d7bab88
C132 | line | T5\cl649_three_model_tech_survey\repos\beyond_accuracy\unitraj\configs\method\MTR.yaml | 24 | contains "cluster_64_center_dict_6s.pkl"
C133 | ruling | T5\cl674_survey_ruling_design_r4_womd_survey\RULINGS_2026-11-27_2223_mtr_slots_map_intention.md | 5 | contains "槽数：31。 计数已经支持，上一轮给过表。"
C134 | ruling | T5\cl674_survey_ruling_design_r4_womd_survey\RULINGS_2026-11-27_2223_mtr_slots_map_intention.md | 6 | contains "地图配置：先按方案乙建一批实测，再定。"
C135 | ruling | T5\cl674_survey_ruling_design_r4_womd_survey\RULINGS_2026-11-27_2223_mtr_slots_map_intention.md | 7 | contains "意图点文件：同意直接用自带的 6 秒文件，但要补一条。"
C136 | ruling | T5\cl674_survey_ruling_design_r4_womd_survey\RULINGS_2026-11-27_2223_mtr_slots_map_intention.md | 9 | contains "这个判据要在看数之前写定。"
C137 | ruling | T5\cl674_survey_ruling_design_r4_womd_survey\RULINGS_2026-11-27_2223_mtr_slots_map_intention.md | 10 | contains "我的建议（假设）：拿 WOMD 训练集上的同一个统计量当参照"
C138 | ruling | T5\cl674_survey_ruling_design_r4_womd_survey\RULINGS_2026-11-27_2223_mtr_slots_map_intention.md | 11 | contains "MTR 在 WOMD 上也要重建输入，这份不能漏。"
C139 | sha | T5\cl675_mtr_determinism_deviation_draft_r2\DEVIATION_DRAFT_MTR_DETERMINISM_20261127_r2.md | 817b12b48eae0f3a8e67216b0c354189c57f58da7bd71abbe4f2624f77630de4
C140 | sha | T5\cl676_supplement_01_to_deviation_draft_r2\SUPPLEMENT_01_TO_DEVIATION_DRAFT_r2.md | f303b76e33f695aa9ba76ea797eef8adbed84989bf7b9bcb649eefdcf786b2da
C141 | sha | T5\cl671_mtr_design_draft_and_scene_survey\REPORT_CL671_SCENE_SURVEY_20261127.md | 6340510cdacca2b90f4c09dd92b0278d7ff5b607d43594b07b1e8ccd2c91b1fa
C142 | sha | T5\cl250_womd_eval_ledger_forward\cl674_scene_store_survey\REPORT_CL674_WOMD_SCENE_STORE_SURVEY_20261127.md | e28c085138be5e8ee1e8a9198e955c5f1d1fb1f4d22b302738966b804dbf7352
C143 | line | T5\cl675_mtr_determinism_deviation_draft_r2\DEVIATION_DRAFT_MTR_DETERMINISM_20261127_r2.md | 15 | contains "意图点改为“两个数据集各自重聚”，取代 22:23 裁定记录的第 3 句"
C144 | line | T5\cl675_mtr_determinism_deviation_draft_r2\DEVIATION_DRAFT_MTR_DETERMINISM_20261127_r2.md | 10 | contains "我决定 MTR 不做暴露重训。"
C145 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 139 | contains "轨迹最大差 ≤ 1e-3 m 且 Top-1 槽位相同"
C146 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 143 | contains "账本把批大小绑定进头部，批次不跨窗口"
C147 | sha | T5\cl678_nuplan_mtr_pilot_build_two_hosts\STOP_CL678_MAP_BRANCH_20261128.md | a62022b598e0e2846890829f905e6eee88144537738cf3614e89b7ae505032d8
C148 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 62 | contains "manually_split_lane: True"
C149 | line | T5\cl649_three_model_tech_survey\repos\beyond_accuracy\unitraj\configs\method\MTR.yaml | 62 | contains "manually_split_lane: True"
C150 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\datasets\base_dataset.py | 409 | contains "if self.config.manually_split_lane:"
C151 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\datasets\base_dataset.py | 914 | contains "topk_idxs = np.argsort(dist, axis=1)[:, :num_of_src_polylines]"
C152 | sha | T5\cl682_reply_to_cl681_findings\REPLY_CL682_TO_CL681_FINDINGS.md | 315aa0def42b53d929429677da525bb2d5aeb6b0b2e096372f5253aafd22f373
C153 | sha | T5\cl681_autobot_batch_layout_and_womd_counts_gate\FINDINGS_CL681_BATCH_LAYOUT_AND_GATE_WOMD_COUNTS.md | 169370fb73150b0ae9144ff75125f553abe1a31cd9f1de42a888564f6d46eeda
C154 | line | T5\cl286_noise_controls_execution\amendment02\authority\CODE_FREEZE_CL286.md | 275 | contains "2,915 窗、14,828 批、1,688,922 个动作"
C155 | line | T5\cl286_noise_controls_execution\amendment02\authority\CODE_FREEZE_CL286.md | 284 | contains "8,745"
C156 | output | T5\cl684_design_r7_section8\count_forwards_cl684_run1.txt | regex NUPLAN_DEV K=31 batch=128 \{"actions": 2563170, .*"max_window": 8557 | exactly 1
C157 | output | T5\cl684_design_r7_section8\count_forwards_cl684_run1.txt | regex NUPLAN_DEV reference from CODE_FREEZE_CL286.md:275 \[2915, 14828, 1688922\] equal True | exactly 1
C158 | output | T5\cl684_design_r7_section8\count_forwards_cl684_run1.txt | regex NUPLAN_DEV K=14 batch=128 \{"actions": 1688922, "actions_not_in_first_batch": 1382526, .*"windows_more_than_one_batch": 2200 | exactly 1
C159 | output | T5\cl684_design_r7_section8\count_forwards_cl684_run1.txt | regex WOMD K=31 batch=128 \{"actions": 3150786, .*"max_window": 7441, .*"windows": 5858, "windows_L_gt0": 3247 | exactly 1
C160 | line | T5\cl250_womd_eval_ledger_forward\forward_cl250_r3.py | 23 | contains "BATCH = 128"
C161 | line | T5\cl250_womd_eval_ledger_forward\forward_cl250_r3.py | 162 | contains "L.run_window(adapter, meta, arrays, BATCH, store)"
C162 | line | T5\cl250_womd_eval_ledger_forward\forward_cl250_r3.py | 213 | contains "assert tools_sha256() == '914a27ae"
C163 | line | T5\cl250_womd_eval_ledger_forward\forward_cl250_s3.py | 162 | contains "L.run_window(adapter, meta, arrays, BATCH, store)"
C164 | output | T5\cl684_design_r7_section8\womd_ledger_header_check_cl684_run1.txt | regex LOCAL_CL131_TOOLS_SHA256 914a27ae | exactly 1
C165 | output | T5\cl684_design_r7_section8\womd_ledger_header_check_cl684_run1.txt | regex SEED 20261008 header batch_size=128 tools_equal_local=True | exactly 1
C166 | output | T5\cl684_design_r7_section8\womd_ledger_header_check_cl684_run1.txt | regex SEED 2026100[67] header_digest_match_by_batch_size \{"1": false, "32": false, "64": false, "128": true, "256": false, "512": false\} | exactly 2
C167 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 276 | contains "各用本种子账本 batch、实际尾批、不跨窗、不加陪同行"
C168 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 414 | contains "需签实际 train/eval batch"
C169 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 500 | contains "The changed-batch pass criterion remains at most 1 mm with identical Top-1"
C170 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 497 | contains "a 0.499 mm median seed-1 winner gap and legal deletion gains of 27.71 and 32.27 mm on seeds 1 and 2"
C171 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 36 | contains "最大值严格大于 Δ_WF 才通过"
C172 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 383 | contains "最低可用性门失败"
C173 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 45 | contains "同模态 H"
C174 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 381 | contains "结论依赖模型"
C175 | sha | T5\cl684_design_r7_section8\OUTCOME_PROBABILITIES_CL684.md | b0728cc7e74dad24eb6503d901ad02d52a90431a52866ded8e68b0ddfd6f9a57
C176 | line | T5\cl250_womd_eval_ledger_forward\cl667_window_counts\REPORT_CL667_WOMD_WINDOW_COUNTS_20261127.md | 16 | contains "3,247（55.43%）"
C177 | line | T5\cl250_womd_eval_ledger_forward\cl667_window_counts\REPORT_CL667_WOMD_WINDOW_COUNTS_20261127.md | 17 | contains "1,084（18.50%）"
C178 | sha | T5\cl683_design_section8_handoff\HANDOFF_CL683_DESIGN_SECTION8.md | 2b6aa03d4844f63e5e84a70e6b779c85562145e1daf8f003e7cc261c775f7076
C179 | sha | T5\cl679_cl678_step0_ruling_and_design_r6\DESIGN_MTR_THIRD_MODEL_DRAFT_20261128_r6.md | c17cf1258c3cd21ec5fbad4208afe6a96f7d6264cc2e432071822eee3cb1d929
C201 | sha | T5\cl685_design_r8_handoff\HANDOFF_CL685_DESIGN_R8.md | 77db58e12f1a9615423d82ee3ae32b1bf7bf3f9eb53d5c5415d5bfa9828647e3
C202 | sha | T5\cl684_design_r7_section8\DESIGN_MTR_THIRD_MODEL_DRAFT_20261128_r7.md | 06e6827c97d2f44100fe6650a7784ce4b6f111bc2d0934f303039e8aa7b9d356
C203 | sha | T5\cl685_design_r8_handoff\RULINGS_2026-11-28_0852_three_items.md | 4687102e3b50ed47927f1b3e7343501e53bae2f1b3a88455117811382b3243e7
C204 | sha | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd
C205 | sha | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_ADDENDUM_01.md | 7f8aeb9bd1519902ea5d4b4f8ef50aab18bbf718db987b44a7fd5a20507448c5
C206 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C207 | sha | T5\cl231_policy_stage_real_run\REPORT_CL231.md | acd8d4e5eb064f62def7ae2ebcb0c5dbb544f4bb7eb009e3ff684c859934447f
C208 | ruling | T5\cl685_design_r8_handoff\RULINGS_2026-11-28_0852_three_items.md | 9 | contains "我确认"
C209 | line | T5\cl685_design_r8_handoff\RULINGS_2026-11-28_0852_three_items.md | 16 | contains "换模态份额并列报 Top-1 终点位移"
C210 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\MTR.py | 783 | contains "pred_scores = torch.softmax(pred_scores, dim=-1)"
C211 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\motion_utils.py | 28 | contains "sorted_idxs = pred_scores.argsort(dim=-1, descending=True)"
C212 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\motion_utils.py | 46 | contains "cur_idx = point_val.argmax(dim=-1)"
C213 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 309 | contains "m_w(a) = 动作 a 下模态概率最高的模态编号"
C214 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 313 | contains "H^same_w = max(0, 不切换的动作上的最大 D)"
C215 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_ADDENDUM_01.md | 27 | contains "不重新归一化"
C216 | line | T5\cl685_design_r8_handoff\RULINGS_2026-11-28_0852_three_items.md | 15 | contains "Wayformer 的单样本前向吞吐与 MTR 的一并测"
C217 | line | T5\cl685_design_r8_handoff\RULINGS_2026-11-28_0852_three_items.md | 17 | contains "位置方向性检查排在 AutoBot 留出集揭示之前"
C218 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 27 | contains "7b 获批前不读取、不列出"
C219 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 339 | contains "7b 批准前不打开、不列、不构建任何留出输入"
C220 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 298 | contains "无标签前向与账本"
C221 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 185 | contains "其余安排在 7b 定"
C222 | sha | T5\cl686_design_r8\theta_bands_cl686.py | 0e505991a485b1a6557d5effe03189736d378092f4e566ef60ffd8a3ecc929ea
C223 | output | T5\cl686_design_r8\theta_bands_cl686_run2.txt | regex mean3 pt=-1\.006 band=\[-2\.188,\+0\.176\] half=1\.182 .*half_over_DELTA=0\.37 | exactly 1
C224 | output | T5\cl686_design_r8\theta_bands_cl686_run2.txt | regex mean3 pt=-0\.669 band=\[-1\.842,\+0\.505\] half=1\.173 .*half_over_DELTA=0\.37 | exactly 1
C225 | output | T5\cl686_design_r8\theta_bands_cl686_run2.txt | regex mean3 pt=-0\.168 band=\[-0\.900,\+0\.565\] half=0\.732 .*half_over_DELTA=0\.23 | exactly 1
C226 | output | T5\cl686_design_r8\theta_bands_cl686_run2.txt | regex mean3 pt=-0\.168 band=\[-1\.027,\+0\.690\] half=0\.858 .*half_over_DELTA=0\.27 | exactly 1
C227 | output | T5\cl686_design_r8\theta_bands_cl686_run2.txt | regex sys3 +pt=\+0\.310 | exactly 1
C228 | output | T5\cl686_design_r8\theta_bands_cl686_run2.txt | regex sys2 +pt=\+0\.055 | exactly 1
C229 | sha | T5\cl687_outcome_probabilities_r2\OUTCOME_PROBABILITIES_CL687_r2.md | 47173929b45236552a336df52df2333dc912a621e9c8c8f48d5c004b51ddb854
C230 | line | T5\cl192_wayformer_plan\WAYFORMER_REPLICATION_PLAN_v0_2_DRAFT.md | 80 | contains "复现的读法只描述方向与相对 0、Δ_WF 的位置，不设新的门槛"
C231 | line | T5\cl231_policy_stage_real_run\REPORT_CL231.md | 954 | contains "带上端对 0"
C232 | line | T5\cl231_policy_stage_real_run\REPORT_CL231.md | 111 | contains "status `fail`"
C233 | output | T5\cl686_design_r8\theta_bands_cl686_run2.txt | regex PER_SYSTEM_HALF min=0\.165 max=2\.638 max_over_DELTA=0\.83 n=12 | exactly 1
C234 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 308 | contains "取首个最高，保留原序"
C235 | output | T5\cl686_design_r8\ledger_volume_cl686_run1.txt | regex NUPLAN_DEV actions=2563170 queries=64 bytes=39370291200 GiB=36\.7 | exactly 1
C236 | output | T5\cl686_design_r8\ledger_volume_cl686_run1.txt | regex WOMD actions=3150786 queries=64 bytes=48396072960 GiB=45\.1 | exactly 1
C237 | output | T5\cl686_design_r8\ledger_volume_cl686_run1.txt | regex NUPLAN_DEV actions=2563170 queries=6 bytes=3690964800 GiB=3\.4 | exactly 1
C238 | output | T5\cl686_design_r8\ledger_volume_cl686_run1.txt | regex WOMD actions=3150786 queries=6 bytes=4537131840 GiB=4\.2 | exactly 1
C301 | sha | T5\cl686_design_r8\DESIGN_MTR_THIRD_MODEL_DRAFT_20261128_r8.md | 610f71556b4cec93a4471e2b6eab6ab6dddade9bd726d3c493aa291402f68460
C302 | sha | T5\cl692_rulings_direction_reading\RULINGS_2026-11-28_1051_direction_reading.md | 04cdb06e96026fb6424541e8decca83586b084dc12c2ad7e00a13f45b0ad0253
C303 | sha | T5\cl691_direction_reading_answers_gate\GATE_CL691_DIRECTION_ANSWERS.md | 7dce44d27ae3909ea23cc5a41ec0a757a1c6c74acb34b7d47caa4d883ece1aec
C304 | sha | T5\cl691_direction_reading_answers_gate\GATE_CL691_CODEX_REPLY.md | f041b2f30db59a9b7c624710621b933a476a090d59d010147351e4ed5bb134aa
C305 | sha | T5\cl785_wayformer_amendment_02_r4\AMENDMENT_02_WAYFORMER_NUPLAN_v1_0_DRAFT_r5.md | bcfad16050330152765aeb9331da36f571dd897a911ec810b4916d809170b932
C306 | line | T5\cl192_wayformer_plan\WAYFORMER_REPLICATION_PLAN_v0_2_DRAFT.md | 84 | contains "普遍成立"
C307 | ruling | T5\cl692_rulings_direction_reading\RULINGS_2026-11-28_1051_direction_reading.md | 9 | contains "规则同意，按这份意见改两处：Δ 的位置也用带判"
C308 | line | T5\cl691_direction_reading_answers_gate\GATE_CL691_CODEX_REPLY.md | 31 | contains "不设四个 θ 合起来的裁决"
C309 | sha | T5\cl694_outcome_probabilities_r3\OUTCOME_PROBABILITIES_CL694_r3.md | 89e8e0e9c574e5034c4aca11fcc4e1936d36d54adbcfde3cf426d93004652ad4
C310 | ruling | T5\cl692_rulings_direction_reading\RULINGS_2026-11-28_1051_direction_reading.md | 10 | contains "修订点明改的是登记里"
C311 | ruling | T5\cl692_rulings_direction_reading\RULINGS_2026-11-28_1051_direction_reading.md | 12 | contains "Wayformer 的开发集打分等修订登记完再做"
C312 | output | T5\cl691_direction_reading_answers_gate\sign_probs_cl691_run1.txt | regex AT_LEAST_ONE_OPPOSITE conditional=0\.521 predictive=0\.643 | exactly 1
C313 | output | T5\cl691_direction_reading_answers_gate\sign_probs_cl691_run1.txt | regex THETA1 between_seed_sd=1\.165 se_of_three_seed_mean=0\.673 | exactly 1
C314 | ruling | T5\cl692_rulings_direction_reading\RULINGS_2026-11-28_1051_direction_reading.md | 11 | contains "不出现"
C401 | sha | T5\cl778_cl722_handoff\HANDOFF_CL778_CL722_MTR_WAYFORMER_AFTER_BUILDS.md | 2d65f71377e6c05a4ebc62667cc512f8778d61bf940250d4a97f9f6e0ce76778
C402 | sha | T5\cl695_design_r9\DESIGN_MTR_THIRD_MODEL_DRAFT_20261128_r9.md | 7ecc25579ef1714a4875600e0e6588500196a2f8cb59a83a0978b0eef0269fd1
C403 | sha | T5\cl779_wayformer_amendment_03_packing\MTR_PACKING_CLAUSES_FOR_DESIGN_R10_DRAFT_r5.md | 756eb75b739975b750b0c67bd90edf89c752568f4cfb2837e34dca97708372e1
C404 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301
C405 | sha | T5\cl779_wayformer_amendment_03_packing\SIGNATURE_2026-11-30_0129_WAYFORMER_AMENDMENT03_r10.md | f2dd26e597e79203137666ad1dbd42e22b918b61ef6ba938b73c63de90e7b39d
C406 | ruling | T5\cl722_mtr_trial_dispatch\RULINGS_2026-11-29_2322_builds_and_mtr_packing.md | 3 | contains "第 3 项照你的决定：MTR 评估用批量加证书"
C407 | sha | T5\cl722_mtr_trial_dispatch\GATE_SUPP04_AND_DECISIONS_MAP_SCHEME_WOMD_HOST.md | 6d6d6919e81a31b4005032832bd1fbd6efbf28bce871015529179a13cd2984b4
C408 | line | T5\cl722_mtr_trial_dispatch\GATE_SUPP04_AND_DECISIONS_MAP_SCHEME_WOMD_HOST.md | 31 | contains "So 乙: 768 polylines, micro-batch 64 with accumulation 4"
C409 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 51 | contains "train_batch_size: 256"
C410 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\MTR_utils.py | 36 | contains "nn.BatchNorm1d"
C411 | line | T5\cl722_mtr_trial_dispatch\GATE_CL722_PHASE_C_AND_RECOMMENDATION.md | 36 | contains "I judge this immaterial"
C412 | line | T5\cl722_mtr_trial_dispatch\GATE_CL722_PHASE_B_AND_SUPPLEMENT_02_PHASE_C_r2.md | 51 | contains "passes `verbose=True` to `LambdaLR`"
C413 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0073_10.2.15.142\stdout.txt | regex ^TypeError: LambdaLR\.__init__\(\) got an unexpected keyword argument | exactly 1
C414 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 40 | contains "历史 21 帧、未来 60 帧"
C415 | ruling | T5\cl722_mtr_trial_dispatch\RULINGS_2026-11-29_2322_builds_and_mtr_packing.md | 3 | contains "MTR 照同一个数"
C416 | ruling | T5\cl718_rulings_1546_and_trial_training_handoff\RULINGS_2026-11-28_1546_three_items.md | 9 | contains "人行横道单点段：不改"
C417 | sha | T5\cl722_mtr_trial_dispatch\DELIVERY_CL722_SUPPLEMENT_06_WOMD_EVAL_BUILD_20261130.md | 3e4b6d3f7b6a544eb9feea0bbaedf54fb94863521be9db93bb226c16742aa18e
C418 | line | T5\cl722_mtr_trial_dispatch\GATE_CL722_PHASE_B_AND_SUPPLEMENT_02_PHASE_C_r2.md | 14 | contains "the adapter drops one logging keyword of `LambdaLR`"
C419 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 12 | contains "21 历史＋60 未来"
C420 | ruling | T5\cl699_rulings_1139_strengthening\RULINGS_2026-11-28_1139_strengthening.md | 12 | contains "MTR 及后续模型含第二轮与噪声对照：同意，照它说的补设计页 8.6 节"
C421 | line | T5\cl718_rulings_1546_and_trial_training_handoff\RULINGS_2026-11-28_1546_three_items.md | 23 | contains "核不到时写“UniTraj 中 MTR 的切分规则”"
C422 | sha | T5\cl783_mtr_design_r10\REVIEW_CL783_CODEX.md | eb8fd6b176db0ee7d7231b1ac8bb09504da7757a733a8ba0cbdfa9c50684d864
C423 | sha | T5\cl783_mtr_design_r10\GATE_CL783_CODEX_REVIEW_r2.md | 24a046d8ffb192e883d29bad6c99dfb60066c24d387ad9bb96a0a908d9ac021a
C424 | sha | T5\cl783_mtr_design_r10\CONFIRM_CL783_CODEX.md | 393f23245c1bd03d393fea457a96247b39deb481e0dc54f178e2654b1937b69d
```
