# Ledger and journal excerpts for NDPNet / DenseTNT handoff

Read via connected Google Docs tools in this handoff session. Excerpts preserve paragraph text and Google Docs startIndex; this is a targeted extract, not a full ledger snapshot. Historical statements can be superseded by later entries. No new scientific ruling is made here.

## 假设与推理台账
Document ID: 10Gp9ISPRjDkLHQgAeH4K-lFnHNSqGpf4rc4UEgaKFKU
Revision ID: AHj4eMS9GcrLpTsG8R0xGTp3Qx4zFdppi3ArQKzohX24xh8IgbfewhEBv2rGuQTGmirTKLZrAiOQgheQaWGibaEeAbakWNEoCGWyC_uZV8o

### startIndex 531
H1 额外前向是否带来可兑现的误差增量信息：未获支持；事后对比中 F3、F2 相对 F1 的带上端都 < Δ；增量主要在 S0 自己的 6 个模态（F1），不在额外前向（CL248）。

### startIndex 624
H2 选择胜过同信息修正，是靠门槛还是靠动作结构：两者都有，各约 0.35 mm，远小于 Δ（CL248 补充 02）。

### startIndex 685
H3 翻模态：选择超出修正的价值集中在翻到另一原生模态的窗口：未检验；CL248 支持“S0 信号能识别该改的窗口”，不支持“必须换对象”。

### startIndex 756
H4 事后空间大小不代表决策时可兑现价值：部分支持（仅 nuPlan dev、AutoBot）。

### startIndex 805
H5 速度层偏差的来源：流程解释基本排除；模型性质与分布偏移未分开。

### startIndex 840
H6 决策时可兑现的收益主要是速度层偏差修正：主体支持，但不是全部。

### startIndex 875
H7 S0 原生模态信号 + 设门槛的修正：未检验（CL248 的事后线索，+3.10，带含 0；集中在少数几天，种子 1 去掉 3 天后基本消失）。

### startIndex 951
H8 C-med 是模型自带偏差的修正还是目标域再校准：未检验（Fable 第 14 轮提出；偏差表目前在 dev 折上拟合）。

### startIndex 14563
H1 额外前向是否带来可兑现的误差增量信息（机制部分主假设）

### startIndex 17518
CL253（11-18 10:26，报告 45a7877d…，60 / 60 个交付文件 SHA 与 SUMMARY 抽查已核；回归核对逐位通过）：五个终点的三系统平均全部为丁。E1 = S(F3) − S(F1) = −2.12 [−4.26, +0.02]；E2 = CG(F3) − CG(F1) = −0.12 [−1.95, +1.72]；E3 = 投票 − 概率差距 = +0.12 [−1.70, +1.93]；E4 = −2.24 [−4.41, −0.07]；E5 = −1.48 [−3.33, +0.36]。按规格 6.1 事先写定的读法：关闭。结论（范围照规格）：在 AutoBot、nuPlan dev 上，线性特征、投票、门槛三种使用方式下，换对象的前向相对一次前向都没有 ≥ Δ 的可兑现增量。单系统上 E3 有两颗种子为戊，只作描述。状态：主假设“额外前向带来增量信息”在所检验的范围内被否定。注意区分：这里否定的是换对象前向作为信息来源；换对象前向作为执行器的价值见 H10，结论相反。

### startIndex 20961
H4 事后空间大小不代表决策时可兑现价值（论文核心观点之一）

### startIndex 21642
CL253 的 D 部分（11-18，已核）：原生 6 模态的事后上界 H̄_nat = 194.4，供体安慰剂下仍得到 160.5，比值 0.826（可替换窗口 0.830；三颗种子 0.831、0.834、0.812）；反号 0.767；旋转 0.073。对照换对象：0.776、0.710、0.173。按预写读法（ρ_nat ≥ 0.5），原生模态的事后上界同样主要不特定于真实未来，H4 在第二种动作集上重复出现；审查方事先的预测区间 0.6–0.9 命中。旋转只剩 7%，说明原生模态之间的差别几乎都沿同一条轴。供体与 CL240 相同这一点由逐位核对证明。状态：部分支持 → 两个动作集上都成立（仍限 nuPlan dev、AutoBot）。

### startIndex 29325
H10 方向先验 + 换对象作为有界执行器（选择的可兑现价值）

### startIndex 213337
- Checked by me on the web: Selective Social-Interaction 0.376/0.377/0.314 and -8.1% FLOPs hold; its gradients are Gumbel-Softmax, not straight-through as Codex wrote; Super Agents Tables I and III hold, attribution uses ground truth; Park repo AGPLv3, checkpoints not released, all five models in UniTraj; NDPNet Apache-2.0 with WOMD weights, QCNet-based; MTR page has no WOMD weights.

### startIndex 213724
- Sealed vs now: two selectors at ≤3 days 0.60→0.40 (Snapshot firm, attention rank conditional); Beyond Accuracy as policy 0.50→0.05; Super Agents 0.35→0.05; non-UniTraj deletion-side within a week 0.45→0.55 (NDPNet on WOMD); max-corrected precedent 0.10→0.05.

### startIndex 213985
- Revised leaning, not acted on before the staged discussion: Snapshot-style collision-risk rule as a registered arm; attention rank if readable; Beyond Accuracy and Super Agents as hindsight comparators in positioning; NDPNet on WOMD for deletion-side statistics after Fable's B answer.

### startIndex 214885
- UniTraj 之外的模型（Codex 所报）：WOMD 原生有公开检查点的是 NDPNet 一个（约一周）；QCNet、Forecast-MAE 等都是 AV2，而我们 11-14 已放弃 AV2。

### startIndex 218516
- B 题两份比较：WOMD 上不一致，Codex 找到 NDPNet（带链接），Fable 没找到任何公开的非 UniTraj 检查点；我打开了 NDPNet 的模型页，仓库存在、Apache-2.0、说明页为空，检查点是否在 WOMD 上训练目前只有 Codex 的读数，定第三个模型前要核。AV2（QCNet、Forecast-MAE 等）与 nuPlan（只有规划器）两份一致。

### startIndex 221128
- 新假设（未检验）：MTR、DenseTNT、NDPNet 都没有原生的对象上限，训练时看全场景；强加 14 个对象的名单时基线本身是分布外输入，“从截断之外换入”在它们身上没有原生含义。因此第三模型最干净的检验是“原生全输入、只做删除”的投影符号分析（L、K）；强加预算的替换实验作次要并披露分布外。依据：三模型总交接 8b3fab2b 的容量与输入掩码记录（合成夹具，Dot 的读数），以及 CL187 任务书原文（已核实）。

### startIndex 221345
- 我的倾向：留 MTR（可加 NDPNet），不做 DenseTNT，不要五个模型；各用原生历史、时刻取我们窗口的同一时刻；不可执行的动作记未定义不记零；建议停掉 Dot 的 20,000 合成历史队列，合成收益表不进入论据。

### startIndex 222375
- 同轮讨论第三模型：负责人说明三模型工作仅为先验筛选；不选 C；认为 A、B 都不完整；同意留 MTR 与 NDPNet，问 DenseTNT 为何不做（Beyond Accuracy 为 2 数据集 5 模型）；11/21 帧未定；同意输出重排对比放引言或附录。审查方回应见当轮回复：承认“五个没必要”的理由不成立，改为 DenseTNT 可作删除侧第五个模型的候选（条件是训练划分查清），并提出把预算 K 当作自变量的统一做法（假设，待讨论）。

### startIndex 224937
- 负责人原话要点：三模型实验是额度耗尽期间 Codex 做的必要性探路，只能证明 MTR、NDPNet、DenseTNT 值得考虑纳入跨模型/数据集复现；后续怎么做由我们的实验设计和计划决定，不由这些结果决定；审查方此前的思考是跟着 Codex 的意见走的。

### startIndex 225375
2026-11-27 11:11 第三模型讨论（续）：自训、DenseTNT 输入、MTR 实现

### startIndex 225512
- 审查方查证（网页检索）：UniTraj 论文明写集成 AutoBot、MTR、Wayformer 三个模型，仓库说明支持 nuPlan；DenseTNT 原论文用的是向量化编码（地图与对象都是折线），官方代码面向 Argoverse。

### startIndex 225632
- 审查方更正上一轮的一句话：“DenseTNT 的栅格输入，谁来训练都一样”是错的。栅格是 Codex 所选的那份 M2I 发布权重的输入变体，不是 DenseTNT 的固有属性；自训时可选向量版，对象是离散折线，固定名单照常适用。

### startIndex 225750
- 审查方建议（待负责人裁定）：进主表的新增模型一律自训、不用公开权重；MTR 走 UniTraj 实现；DenseTNT 用向量版；“非 UniTraj 代码”的质疑由 NDPNet 与 DenseTNT 承担；主要风险是两个原生代码模型的 nuPlan 数据适配工程量。

### startIndex 229508
- 核对范围：报告 565 行与出处附件 485 行全文读完；自写脚本全量核对，452 条代码出处在所标提交与行上的文字全部相同，23 条论文引文都找到，10 条网页出处 7 条成立、2 条否定陈述不矛盾、1 条取不到；决定结论的条目另开了代码上下文（UniTraj 的 MTR、M2I、NDPNet、Beyond Accuracy 仓库与论文文本）。没有发现不成立的事实陈述；涉及运行时行为的结论全是未实测的推断，报告的标注恰当。

### startIndex 230083
- 对第三模型线的含义（推断）：“名单、删除、替换、换序、ego 的 Top-1”在 MTR、DenseTNT（M2I 纯向量版）、NDPNet、DeMo、ForecastMAE 上都有定义，但删除的实现逐模型不同；DenseTNT 的评估须每个样本单独成批，基线与它的变体不得同批，否则补齐量与删除共线；DenseTNT 与 NDPNet 的 11 帧历史在数据侧写死，改 21 帧不是改一个配置值。

### startIndex 230285
- 审查方对执行方提请的四处的决定（待负责人裁）：MTR 不改算子、先实测、若检查点不逐位相同则请负责人登记偏离（触及 10-30 14:03 的裁定原话，不能自定）；DenseTNT 模型代码不动、评估批大小 1、另加一项不需要标签的补齐敏感度验收；NDPNet 照 README 配置原样复现并披露；子代理的那次检索不算越出纪律 D，另请执行方补四个子代理的范围记录。

### startIndex 230472
- 未核：子代理各自的记录；NDPNet 论文原文；一切运行时行为；各项工作量估计。日志未更新，留给主审查会话并入下一节。

### startIndex 230713
- 四处裁定事项：主会话同意把关会话的决定（MTR 先实测、不逐位则请负责人登记偏离；DenseTNT 不改模型、评估单样本成批；NDPNet 照发布配置；子代理检索不越界），第 1 处须负责人裁。

### startIndex 231147
- 负责人原话：MTR 确定性“如果没有的话可以问询一轮（fable调用api，codex由我转发）”；MTR 40 轮可在 142 用 A100 训，显存够时或可与 Wayformer 共卡；问题 B“先采取不对成方案”，做完有时间再考虑 DenseTNT 与 NDPNet 的 nuPlan 训练；对象数计数“可以做”。

### startIndex 231733
- 已核实：refs 里的 NDPNet paper.pdf（50199dc3）是另一篇同名文章（少样本细粒度图像分类，arXiv:2106.06988），不是轨迹预测的 NDPNet；朝向损失一条仍未核。

### startIndex 231964
2026-11-27 20:32 不对称方案确认；取 NDPNet 论文的派发（DISPATCH_CL657_FETCH_NDPNET_PAPER.md，67ca5b8f）

### startIndex 232051
- 负责人 20:29 确认（原话）：“AutoBot、Wayformer、MTR 在 nuPlan 和 WOMD 上都训；DenseTNT 和 NDPNet 先只在 WOMD 上训，有时间再考虑它们的 nuPlan 训练。”第三模型线的交接（cl656）他已发出。

### startIndex 232185
- 已核实：NDPNet 仓库 README（ad7d1705）的引用条目给出论文题目（Hu 等，CVPR 2026，Perceiving the Near, Reasoning the Distant），Paper 徽章给出 CVF 开放获取的 PDF 地址。派发给 Codex：下载到 refs，首页题目与第一作者对照 README，不动放错的那份，不做内容分析。commit_gate PASS。

### startIndex 232658
- 同意其顺序（先问询包，同轮写 142 只读核对并入计数）与“名单代码以 142 实际副本为准”。不对称方案负责人已于 20:29 确认（见 20:32 条）；NDPNet 论文的取回派发已写（cl657）。

### startIndex 232765
2026-11-27 20:34 CL657 验收：NDPNet 论文取回（NDPNet_CVPR2026_Hu_paper.pdf，925fbb7a）

### startIndex 233360
- 四点：不对称方案的确认原话；问询包发出前的倾向与缺漏审查交给调 Fable API 的 Claude Code 会话（不用 Codex；这是我的意见，负责人未表态）；NDPNet 论文已取回，朝向损失一处请其对照代码与式 (6) 重新给四段式决定；第三模型方案须在 AutoBot 留出集揭示前锁定。commit_gate PASS。旧主会话到此不再接新任务。

### startIndex 234606
- 未办（本轮没有写）：142 上的只读核对派发与对象数计数；NDPNet 朝向损失对照论文式 (6) 的重新决定。两件都要先读完各自的管辖文件再写。

### startIndex 234831
- 负责人 20:49 决定新开会话接这两件：142 只读核对派发并入对象数计数；NDPNet 朝向损失对照论文式 (6) 的重新决定。

### startIndex 238206
2026-11-27 21:04 CL665 第二件：NDPNet 朝向一致性损失的重新决定（cl665_third_model_142_checks_and_ndpnet\DECISION_CL665_NDPNET_HEADING_LOSS_r2.md，a64d41eb…，commit_gate PASS；未带 r2 的是被拒收草稿）

### startIndex 238376
- 读了论文提取文本全文与损失文件 102 行全文。已核实：式 (6) 是朝向对朝向；论文没有说 NDPNet 的预测朝向来自朝向输出头（它写 HiVT、SceneT 的朝向由位置插值得到，QCNet 用独立头，三者都加了这项损失），也没写轮数、批大小与开关。旧主会话“论文描述的损失对应开 output_head 的分支”这一推断不成立：不开头的分支左边是位置差分得到的朝向，同样合式 (6) 的形式，错在右边取了 x 方向尺度参数。

### startIndex 239067
2026-11-27 21:09 CL666：CL665 交付（142 只读核对派发、NDPNet 朝向损失决定）把关（cl666_cl665_delivery_gate\GATE_CL665_DELIVERY_r2.md，ac3cf2e9…，commit_gate PASS；未带 r2 的是被拒草稿）

### startIndex 239562
- NDPNet：同意维持说明文件的命令、冻结前读检查点超参数。式 (6) 原式我核过，是朝向对朝向。“论文的数出自更早的代码”说过头：论文正文已写了只对车辆生效的类型掩码，两组数的划分与指标名也不同。符号一条的前提（真值张量最后一维是朝向）没核。披露现在不定。

### startIndex 240712
- NDPNet 决定 r3（a2629a7f…）取代 r2：核对表第 7 项撤回“发布的代码晚于论文版本、论文的数出自更早的版本”，只留核实过的三点（两组数不同；README 写其成绩为修正后第 31 轮；论文正文已写车辆类型掩码）。我的错：r2 没看到论文正文已有类型掩码就下了版本先后的结论。符号一条的前提已核：真值目标张量 4 维，最后一维是未来朝向减当前朝向并绕回（transforms\target_builder.py），损失取的正是最后一维；按代码字面增量与式 (6) 符号相反，未运行验证。我的错：r2 把这个当场能核的前提留成了未核。披露两条现在不定。

### startIndex 241262
2026-11-27 21:17 CL668：CL667 交付（142 派发新稿、241 的 WOMD 计数派发、NDPNet 检查点取回派发、NDPNet 决定新稿）把关（cl668_cl667_delivery_gate\GATE_CL667_DELIVERY.md，e9923cb6…，commit_gate PASS）

### startIndex 241723
- NDPNet：真值张量最后一维是朝向差（已核），符号相反一条的前提补上，仍是读码结论未运行；决定不变；披露等检查点超参数读出后再定。

### startIndex 244137
- NDPNet 检查点取回（Codex）：接受。我读反汇编原文，已核实：作者发布的检查点里保存的超参数为 output_head 假、pose_ac 与 head_ac 真、pose_lr 0.5、head_lr 0.1，与 README 命令逐项相同。对假设的含义：“README 命令就是发布模型所用的开关”由推断变为有直接证据（该检查点是否就是 README 成绩那一个，仍是 README 的说法）；NDPNet 决定 r3 不变，不开朝向头。

### startIndex 244653
- A3（我直接读回执里存下的转换器源码，已核实）：ScenarioNet 0.0.1 的 nuPlan 转换器每条车道写中心线、多边形、进出与左右邻车道编号；道路块里的车道另把左边界写成独立线要素；没有按车道的右边界，没有边界在中心线上的起止下标。NDPNet 接 nuPlan 时边界要自己推（推断），现在不挡事。

### startIndex 245768
- 读了 CL669 记录全文；我另核了三处（已核实）：NDPNet 检查点反汇编里 output_head 为假、pose_ac 与 head_ac 为真、权重 0.5 与 0.1；142 重算输出里 39 个文件 38 同 1 异、base_dataset.py 与 241 相同、两张卡已用约 33 GiB；Beyond Accuracy 仓库的 MTR 配置是对象上限 32、地图折线上限 256、40 轮、批 256（UniTraj 默认是 64 与 768）。

### startIndex 246816
- 补读：142 停步报告全文、回执原始输出里转换器源码的车道与边界两段、范围记录正文、NDPNet 取回目录的记录与脚本导入行。CL669 的三项接受我都同意（已核实）。

### startIndex 251656
- 我的错误：20:34 条的推断“论文描述的损失对应开朝向头的分支”说过了，论文没说 NDPNet 有朝向头（见 DECISION r3 核对表第 2 项）；撤回。检查点超参数显示发布配置不开朝向头，照 README 训的决定我同意。

### startIndex 253645
- Codex 撤回同种子整轮重复训练，已核实；分歧关闭。它的收窄（三次训练是三个联合实现，界定不了重训波动；各次训练的读数分开列）对五个模型都适用，属论文写法，备忘录未动。

### startIndex 259059
- 已核实：Wayformer 计划第 500 行（2026-11-21 12:36 已签）：0.19 mm 批内位置与 0.187 mm 批次翻转上界是 AutoBot 的实测，不是 Wayformer 的；超过 0.1 mm 要在冻结前调查，换批通过条件为不超过 1 mm 且 Top-1 相同。第 497 行：AutoBot dev 种子 1 赢家差中位数 0.499 mm。“判断一次删除有没有效应用 1 毫米”在该计划里未找到出处。DenseTNT 批大小为 1 是 cl654 把关记录第 142 行的建议（理由是批内补齐），不是裁定。

### startIndex 260292
- 我的错误：(1) 22:36 把 0.19 mm 说成 Wayformer 的实测，起因是只看了 L500 被截断的前 260 字符；(2) “1 毫米判别线”我取自投影–符号 v0.10 的 L、K 定义（|D|>1 mm），没有打开登记原文核对就写成了事实，且它不在 Wayformer 计划里；(3) “DenseTNT 已经这样定”说重了，那是 cl654 的建议，负责人未裁。

### startIndex 277722
- 答复里带走的三点：设计页第 1 节“在五个模型上成立”比登记行允许的强（登记行写明不写“普遍成立”）；名义带固定了种子，θ1 的种子间标准误约 0.67 mm，大于车日重抽的 0.42 mm；阳性对照未通过要在跨模型句子旁并列写明。

### startIndex 279842
- 我的错误：设计页第 1 节那句“…在五个模型上成立…”的出处是我 11-27 写的 CL649 派发第 0 节（L9），是我的措辞，不是负责人的话，也不是登记句；“成立”超出登记行允许的写法，应改。

### startIndex 364261
- 意见：卡可用，最大的障碍是盘；NDPNet/DenseTNT 的构建与训练管线尚未就绪且 WOMD 训练输入放不下。先用在“算得多、数据少”的事：Wayformer 评估（批量账本 + 噪声对照 + 证书，约 67 h）搬到 118，挤出 142 GPU1 给 MTR 训练。同一模型的三颗种子放同一种卡。先做只读普查（账号、盘、网速、环境、他人使用），并核 Wayformer 计划有无评估主机条款。

### startIndex 449551
- 已核：HANDOFF_CL774（我 11-29 22:08 写）第 2 节把 118 的候选排成“并行训 MTR 种子”在前、“NDPNet 与 DenseTNT 输入与入口未就绪，就绪之后再上”在后。负责人原话是“比如说在上面并行训练 NDPNet 和 DenseTNT”。这个排序是我的决定，交接里没有标明未经他确认。

### startIndex 449716
- T5 中 DenseTNT/NDPNet 最后的工作在 11-27（cl665–cl669：NDPNet 航向损失、发布检查点超参），之后没有审查会话负责（推断，按目录名与时间）。五模型规模要它们，这是真正的缺口。

### startIndex 450202
- 裁定：118 上 MTR 短测只测每步时间与显存峰值；确定性验收与 A100/4090 跨硬件是否允许、怎么披露，交 Wayformer装批修订审查(2) 定；118 优先给 DenseTNT 与 NDPNet，MTR 只用空档。

### startIndex 452340
- 推断：DenseTNT/NDPNet 在 T5 可见的最后进展是 11-27 的 NDPNet 朝向损失决定与检查点超参数核对（cl667–cl669）；DenseTNT 只有来源审计。11-28 之后的目录我没能扫（全目录检索第三次被系统拦下，未重试）。4 天内就绪的可能性低。

### startIndex 452483
- 建议：MTR 的 WOMD 三颗种子全部放 118（同一数据集同一种卡，CL774 第 31 行原建议），nuPlan 三颗留 142；跨数据集的硬件差异只需披露。确定性验收与此安排由 Wayformer装批修订审查(2) 定。DenseTNT/NDPNet 仍无负责会话。

### startIndex 452766
- 负责人 09:57：MTR 先用 118 空档（DenseTNT/NDPNet 4 天内不就绪）；不采用“第三颗回 142”，建议 WOMD 三颗全在 118、nuPlan 三颗留 142；最终排法与确定性验收由 Wayformer装批修订审查(2) 定；本线不再新开测量。

### startIndex 454475
- 推断：每颗受 lab drive 供数限制约 33–47 h，三颗串行约 100–142 h（4.2–5.9 天），142 MIG 约 171 h；另一张卡留给其他人与 DenseTNT/NDPNet。

## research journal
Document ID: 13OvjsBpRcafXCryYniaprs05XfaFgGQOw8pL8etjHjk
Revision ID: AHj4eMTjXYLtXuw7l53MndwNKaoZjU_rKUKFwDD_CSxoY05fg2ePR8UUQNmqaSluDKIzVuINDyw3gLNC0sZzoHMfaBWZtJdUF4VM241KcV4

### startIndex 580766
- 文献：就“冻结轨迹的重排”（即用模式重选改进基线的已有工作，对应 Jerry 11-23 的提醒）由 Gemini、Codex、Claude 各出一份答复；RECTOR（arXiv 2605.25095）是先例。

### startIndex 580875
- 第三模型：Codex Dot 以公开权重和合成数据对 MTR、DenseTNT、NDPNet 做了可行性探路（用户说明：只是必要性探路，因未给数据集故只能用合成数据）。

### startIndex 580962
- 台账与日志在此期间未更新。

### startIndex 580978
135. 2026-11-27 07:44–11:44（UTC+08:00）：恢复后核对 Codex 统筹；M_X v3 终态与 M_Y 放行、启动；第三模型讨论转回我们自己的设计；Beyond Accuracy 原文核对

### startIndex 582485
- 用户 11:41：论文写作备忘先不改，因为我恢复后的分析受 Codex 框架影响，写进备忘会造成破坏；等讨论后再定。

### startIndex 582546
- 我的错误：第三模型上跟随 Codex 的前提与议程，并在其上添加登记外的新设计；说“DenseTNT 的栅格输入谁来训练都一样”是错的（栅格是 M2I 那份权重的变体，原版是向量化）；审预查请求时没用包装器的禁词规则先过一遍就写“可发”，多费一轮；把 CL308 终审与 CL447 短记录列为未办而没先查交接（两项早已结案）；commit_gate 被拒两次（一处匹配计数按行算、一处摘要未绑定）。

### startIndex 582749
- 下一步：等三模型摸底报告，再定五个模型的组成、两个数据集上的训练范围与轮数；M_Y 的两项比对派发；Wayformer 明早训完后发 R4 地图次序对照；WOMD 与 nuPlan 正式读取、留出集揭示、M_Y 训完后的打分各自待讨论；留出集修订的签署记录随下次推送补上。

### startIndex 583264
- 三模型技术摸底（CL649，Claude Code）交付 565 行报告；把关交给新开的审查会话（T5 cl653 交接，cl654 把关记录 r2）：485 条出处全量核对无不成立；运行时结论全是读代码的推断。主会话没有读报告正文。

### startIndex 583384
- 负责人 20:20 的意见：MTR 在 142 用 A100 训（40 轮），显存够时或可共卡；先走不对称方案（AutoBot、Wayformer、MTR 两个数据集都训，DenseTNT 与 NDPNet 先在 WOMD；后一句是我的理解，待他确认）；对象数计数可以做；MTR 确定性若无把握就问询一轮。

### startIndex 583641
- refs 里的 NDPNet paper.pdf 是另一篇同名的图像分类文章，轨迹预测 NDPNet 的论文仍未取到。

### startIndex 583703
- Wayformer 两颗种子 19:46 为 130 与 128 轮（执行方读数），约 11-28 11:20 训完；之后做 R4 地图次序对照。

### startIndex 588197
- Wayformer 20261006 dev 打分：CL812 派发 r2（e8fc72e4…）交新执行会话“Wayformer dev打分入口执行”；第 0 步停步后补充 01（c6791407…）：两入口前置核对分开，入口二以 access_gate 的 settled 为准，正式落盘后的证书故障改用 rehearsal_r5_exec_01 配对小账本演练。F3 要等 CL807 的名次检查与 B10 同步门；证书账本因训练护栏（+10.0191%）停在 818 窗，不在关键路径上。

### startIndex 588447
- 组会报告只写实质结果：AutoBot 单样本装批稳健性，以及选定 MTR、DenseTNT、NDPNet 检验 UniTraj 特异性。

### startIndex 588518
- 我的错误：B4 只凭报告行下判断；问“主读数在哪些幅度”前没查登记；补充 07 分析三处错（拿 16 次演练比 400 次正式、“五个数量级”说过头、√14/√31 解释错）；以为 Wayformer 版 CL286 代码已存在；周进度把已签字的修订 02 说成待签；台账时间未照钟写；两次编造 --expect-sha 摘要；S≠R 等价式漏了锚帧无效对象在前的情形；核 CL812 r2 时漏了入口一被套上证书核对、818 窗走不到正式落盘后；说正对照 r3 可直接签，负责人复审后查出四处（异号点值、差异以外未改的矛盾句、δ 表述、共同有效日）。教训：设计页把关读全文，不只读差异。

### startIndex 588815
- 下一步：CL807 建码、无标签门与演练，之后放行长跑；Wayformer dev 打分入口建好后在 CL807 两道门之后做 F3；CL417 台账建成后写训练标签打分派发，放行包第二轮送审；CL286 读真值讨论材料；CL722 中继自 13:29（243 不响应）无新记录，须问 CL722 会话；WOMD 评估输入怎么建待讨论；CL804 我的来源清单；skill 提议卡待保存。


