# 固定预算轨迹预测输入选择文献查新报告

2026-10-24 UTC · selection_literature_update_2026_10_24_v0_1

## 决策摘要

原 V3 的克制定位基本可保留，证据边界需进一步收紧。现有工作已分别覆盖绝大多数技术动作；没有依据把“删后补”“随机参照”“冻结后审计”或“大 oracle 小策略”单独当成新机制。本次未发现与当前全部约束同构的公开方案，但这是有限查新结论，不是优先权证明。具体主张修订见 `CLAIM_NOVELTY_UPDATE.md`，逐篇机制与证据粒度见 `LITERATURE_MATRIX.csv`，版本及一手链接见 `SOURCES.json`。

## 比较对象与严格语义

研究对象依任务说明及 V3，不由文献重定义：冻结预测器，固定最大输入 K。一次合法 swap 删除当前输入的 o，保留其他 agent 的原生相对顺序并压紧，将原截断外 i 放在尾部。仅删除臂使用相同剩余顺序并尾补空。逐动作定义 `Gswap = J0 − Jswap`、`Gdel = J0 − Jdelete`、`F = Jdelete − Jswap`，因此 `Gswap = Gdel + F`。策略总体 U 是其含弃权行为的收益，不能不加区分地把逐动作 Gswap 与总体 U 混写。

当前报告口径仍为历史策略开发 OOF 预选，确认集不再挑赢家；U、gGdel、gF、gFexcess 对全部合格窗口零扩展，使用共同日等权。随机联合分布为 uniform legal pair，因此 outgoing 的边际按该行合法 incoming 数加权；固定 o 的随机填补才是该行均匀。辅助 D 采用 gate-matched 参照，它本身不是另一可执行策略。以上只是本次文献比较的既定约束，不是新批准的统计方案。

总体 swap oracle 含 no-op；行 F oracle 固定策略实际 gate/o；fixed-gate deletion oracle 固定 gate、在可交换 outgoing 集内选删除。三者支持不同，各自最大值不能相加，也不能用其他论文的 mode oracle、子集归因或特权车道输入直接代换。

H 只作同动作支持下的事后最优参照；不把 headroom 对可兑现收益的预测效度重新设为主问题。AutoBot/Wayformer、nuPlan 的 train/dev/独立确认，以及按车辆与日期依赖结构处理的推断均是既定计划，不是本轮已完成的结果。

## 最关键的文献关系

- **固定输入预算已有直接先例。** Snapshot 被精确消歧为 Uhlemann、Zhou、Mohr、Lienkamp 的行人轨迹预测论文，而不是泛指 snapshot forecasting。其输入选七邻居；ASPILin 使用四类语义邻车。两者均包含非纯距离的选择比较，不能把“找进更相关但更远的 agent”称为首次。Snapshot 消融是否复用同一冻结 checkpoint 未明确；当前 main 代码排序/截断/尾补零也不证明论文各臂权重相同。[Snapshot v2](https://arxiv.org/html/2409.01971v2)、[ASPILin v5](https://arxiv.org/html/2405.13152v5)
- **删除和随机化不是空白。** YMWA 对固定模型作图边删除、随机新增与跨比赛随机替换；其中跨比赛随机替换用于边际 Shapley，并在联盟/替换上平均，不是本题固定其余 K−1 个输入、从当前合法截断外集合逐行均匀填补。它既是必须承认的近机制先例，也不能被写成完全相同的实验。[YMWA §3及附录 B](https://lmb.informatik.uni-freiburg.de/Publications/2022/MB22/paper-explainable-trajectory-prediction-iclr.pdf)
- **冻结模型扰动与随机删除已有。** CausalAgents 的等数量随机删除控制匹配删除数量，不匹配同一 o；它的 v2 包含 Wayformer。XHGP/WIMP 还提供插入或替换对象的情景分析。不能把它们排除为“没有用 swap 这个词”，但它们没有在已读部分建立本题的同场景合法 one-swap 账本。[CausalAgents §3.3–4.1](https://arxiv.org/html/2207.03586)、[XHGP §5.3](https://research.chalmers.se/publication/538330/file/538330_Fulltext.pdf)
- **相邻检索不能混为同一候选域。** SmartRefine 检索预测路径附近上下文并训练 refiner；原 backbone 可固定不代表整个预测函数不变。TrajICL 推断权重冻结、固定数量示例检索及随机基线均已存在，但检索的是示例记录，不是当前场景周边 agent。[SmartRefine](https://arxiv.org/html/2403.11492v2)、[TrajICL 会议全文](https://papers.neurips.cc/paper_files/paper/2025/file/46f0114c06524debc60ef2a72769f7a9-Paper-Conference.pdf)
- **因果解释不继承。** Sim-to-Real Causal Transfer 的删除后反事实未来来自重新模拟；本题在固定记录未来上重跑模型损失，不能借同一“删除”字样获得现实因果解释。[Sim-to-Real §3.2–3.3](https://arxiv.org/html/2312.04540)

## 关键问题的回答

| 问题 | 文献证据支持的回答 |
|---|---|
| 既有文献是否区分删去和补入 | 已有分开的删除/插入/替换扰动；未在本次已读材料识别出本题同 o、同路径的完整增益分账。不可说前作完全没研究补入。 |
| 是否有同删除对象随机填补 | YMWA 有对被替换邻居进行随机化的近机制先例；候选来自其他比赛，估计对象是边际 Shapley。本题的当下同场景合法行内均匀填补没有找到完整同构先例。 |
| 是否区分可执行策略和 oracle | 是。SSI 并列报告历史筛选与事后最佳单删，动作域/目标非完全匹配；ASPILin 比较预测与真值中间车道；WIMP 的 oracle 是地图 polyline，不是 agent。 |
| 是否已有固定预算完整 one-swap | 固定预算已有；本次未找到已声明合法 outgoing×incoming 的局部完整账本，并带本题 no-op/gate/o 分层 oracle 的工作。 |
| 是否只是术语不同 | 有大量实质动作重叠；剩余差异是候选域、冻结预测函数、槽位语义、匹配参照与推断目标的联合约束，不宜包装成全新算法。 |

## 版本与可核实程度

Super Agents 官方页和 v2 全文实际可见，修订日期为2026-10-22；不能因年份较新就排除，也不延伸为独立核实 IEEE DOI。SSI 官方元数据写 MIRU 2025，未独立核其正式会议 DOI。Snapshot/WACV Workshops 与 EdgeVTP/CVPR Workshops 的状态由作者官方 repository 核实，出版社直链403时使用公开 arXiv 作者全文，没有绕过。ASPILin 以 v5 现标题为准，旧标题只作消歧。CausalAgents 较早作者 PDF 的 Pathformer 与 v2 的 Wayformer 不混用。详见 SOURCES 与 SEARCH_LOG。

“未报告”均指已读章节、算法、表和明确列出的代码路径；不是仓库全量代码审计，也不是对所有版本作否定断言。除 Snapshot 的指定选择代码外，未逐行核实现；没有复现运行、模型前向、训练、数据加载或性能测量。

## 交付与完整性

- `CLAIM_NOVELTY_UPDATE.md`：简洁新颖性结论与 V3 逐项更新。
- `LITERATURE_MATRIX.csv`：每篇一行，动作、预算、模型状态、oracle、随机控制、数据指标、证据定位、重叠与局限。
- `SOURCES.json`：公开一手来源及版本元数据；不是网页或 PDF 的字节快照。
- `SEARCH_LOG.md`：搜索范围、查询、排除与访问局限。
- `INPUT_MANIFEST.json` 与 `INPUT_SHA256SUMS.txt`：原报告副本及公开来源元数据的大小/hash；原 V3、V2 保留原字节。
- `SHA256SUMS.txt`：交付文件完整性；同级 tar.gz 和 `.sha256` 用于传输核对。

校验只覆盖格式、来源标识/版本、链接与定位字段完整性、原输入字节一致及打包完整性；不替代生产验收或原始数据复核。云端包交由父任务在用户本机新目录归档；本报告不声称本机落地已完成，该状态必须由父任务核实。

已完成交叉文献审稿及结构检查：矩阵15行、18列，source_id、标题和主链接与JSON逐行一致；68条去重查询；原报告两份大小与给定SHA256一致。CSV采用UTF-8 BOM便于中文表格软件读取，不含公式或可执行内容；未新增未请求的Excel格式。

本轮没有修改冻结 protocol/policy，没有创建新检验族、运行功效模拟或改变实验关键路径。V3 的旧实验数据只作为用户提供背景，不当作本轮验证结果；V2 的旧状态不作现状。研究的统计确认与部署价值仍待其本来的后续证据。
