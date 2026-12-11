# REPORT_CL649：MTR、DenseTNT、NDPNet 技术摸底，另含 DeMo 与 ForecastMAE（补充 01）

级别 1 - 写错的代价是按错误的技术事实安排模型自训；恢复途径是训练启动前的放行检查再核一次本报告里被决策用到的事实。
Action: none
执行方：Claude Code 会话（Fable 5.2），2026-11-27。依据：派发 `DISPATCH_CL649_THREE_MODEL_TECH_SURVEY.md`（sha256 `77404f5f2ee6085c3138213a5b32621ab8f6584bd30855fe6b794c4b7a3ac4ba`）与补充 `SUPPLEMENT_01_TO_CL649.md`（sha256 `3ca33ec0444c5b7beb59591974eb2f6900b54362227e45db211a407505f22399`），核对纪律 v4。全程只读公开代码与论文：没有连接服务器，没有训练，没有下载数据集或权重，没有读任何标签或评分输出。

## 0 先说结论

1. **三种动作在五个候选模型上都能定义，但“删除”的正确做法各不相同。** MTR 用置掩码；NDPNet 用删节点；DenseTNT 用去掉折线；DeMo 与 ForecastMAE 用置填充掩码。“只置零不改掩码”在每个模型里都不是训练见过的形态，都不应使用。逐项见第 8 节汇总表。
2. **确定性要求（两次独立启动、检查点逐位相同）是最大的工程风险，五个模型里没有一个按现成代码能保证。** MTR 的自编注意力算子反向用原子加；NDPNet 依赖图聚合的散列加和；DenseTNT 的训练进程没有设种子；DeMo 依赖编译的状态空间算子。这些都是读代码得出的判断，没有实测；每个模型都需要在目标显卡上先做一次“两次启动比对”再排期。
3. **原生对象槽数：MTR 在 UniTraj 里默认 64（含目标），Beyond Accuracy 把五个模型统一配成 32；NDPNet 与 DenseTNT 原生没有槽数上限，K 由我们定并须在训练时就按同一规则筛选。**
4. **“代码不来自 UniTraj”这半句：** DenseTNT 与 NDPNet 走各自原生流水线时可以照写；若把模型接进 UniTraj 的数据流水线，只能写“模型实现不来自 UniTraj”。MTR、DeMo、ForecastMAE 都在 UniTraj（或其派生仓库）里，不能用这半句。
5. **Beyond Accuracy 的四个事实与补充 01 里审查方读到的一致。** 另查到论文与其代码仓库之间的若干不一致，见第 5 节。

事实与建议分开：第 2 至 6 节只写事实（每条标已核实、推断或未查到），建议集中在第 7 节。

## 1 做法与读法

- **代码版本。** 六个公开仓库克隆到 `repos\`。前五个的提交号由脚本记录在 `records\pin_commits.txt`；第六个（Beyond Accuracy）是之后克隆的，提交号记在 `records\anchors_ba_run1.json` 的每条出处里：

| 仓库 | 提交 | 提交号来源 |
|---|---|---|
| vita-epfl/UniTraj | `dea7c7447bb5ea68d907ef7e6f50cbcad80e7476` | 前缀 `dea7c744` 取自 [C04] 的导入路径，克隆后解析为完整提交号 |
| sshaoshuai/MTR（官方，作对照） | `a5ba7bdafa09a1a355cc34f8a895499a2b14ddb3` | 克隆时默认分支的头 |
| Tsinghua-MARS-Lab/DenseTNT | `a07c237ea883b320aedf5e505185589ec4f88d76`（默认分支 argoverse2）；另读了 origin/main 分支 | 克隆时默认分支的头 |
| Tsinghua-MARS-Lab/M2I | `a0ac39245216c678cfd39dcbca6f121cc3d59da9` | [C03] |
| HuaHu-yizhou/NDPNet | `814544e98171f2bd1e27e63f99aa4ba6794f05ab` | [C03] |
| beyond-accuracy/beyond-accuracy | `6432c5996e7700051f8b2b62020d8bfa0a38d363` | 项目主页的 Code 链接，克隆时默认分支的头 |

- **行号。** 正文里形如〔UT base_dataset.py:622〕的出处，行号全部由脚本 `scripts\resolve_anchors.py` 从文件里取：每条事实登记一行代码原文，脚本在固定提交的文件里逐行比对，找不到就报错。没有一个行号是手写的。仓库简称：UT 为我们所用的 UniTraj，MTR官方、DT原仓库、M2I、NDPNet、BA仓库 依次对应上表。每条出处的完整路径、提交号、代码原文见附件 `REPORT_CL649_SOURCES.tsv`。引用派发输入文件（[C02]、[C04]）时写的行号来自读文件工具的输出。
- **标注。** 已核实：从代码或论文原文读出。推断：给出依据。未查到：查不到，不猜。
- **分工。** MTR 一节是我自己读的代码。DenseTNT、NDPNet、Beyond Accuracy、DeMo 与 ForecastMAE 四部分由四个子代理（Opus 5.5）各自通读代码后交回事实清单；我对每份清单用同一个脚本解析行号，核对了每个出处编号与它支撑的句子是否对应，并对决定结论的条目自己打开代码复核。复核了哪些、没复核哪些，写在第 9.2 节。
- **工作量估计**一律是推断，按一人一个工作日计，不含训练的卡时。
