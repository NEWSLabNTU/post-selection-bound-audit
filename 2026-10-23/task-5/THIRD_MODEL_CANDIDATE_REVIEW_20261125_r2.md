# 第三个轨迹预测模型的候选核查
Tier 1 - 权重来源或评分对象错配会使跨模型结论失效；可从发布记录、源码与配对输入重新核查。[C01][C02][C03]
Action: none

CL635 active / v4，公开资料查证于 2026-11-25（台北）。本报告供 AutoBot 留出揭盲前的候选讨论使用。现有比较对象是自车、至多 14 个周围对象，并希望检验 UniTraj 之外的实现。既有调查记录了放弃 AV2 的决定。[C04][C05]

## 1　建议

**NDPNet 列为条件性首选，暂缓锁定。** 它具备本轮短名单中最完整的三项证据：作者明确发布了 WOMD 权重、代码派生自 QCNet、自车可以用稳定轨迹 ID 对应到模型输出。主要成本是保持删除前后输入和评分口径一致的适配与核验。可先考虑冻结权重的推理方案；旧调查的“约一周”是工程估计，本轮没有计时。即使后续复现成功，结论也只覆盖指定的自车与限额输入配置。[C04][C05] [作者发布表与代码归属](https://github.com/HuaHu-yizhou/NDPNet#-pretrained-checkpoints)

### 权重来源的证据强度

| 可核问题 | 公开证据与结论 |
|---|---|
| 论文研究了哪些数据？ | CVPR 2026 论文摘要列出 AV2 和 WOMD，WOMD 结果按 3、5、8 秒报告。这只支持论文实验范围。[论文摘要](https://openaccess.thecvf.com/content/CVPR2026/html/Hu_Perceiving_the_Near_Reasoning_the_Distant_Coherent_Long-Horizon_Trajectory_Prediction_CVPR_2026_paper.html) |
| 代码支持什么？ | README 的 Training on Waymo 示例用 WOMD v1.3.0，历史 11 步、未来 80 步。数据类文档字符串写 v1.2.0；测试入口加载指定 checkpoint 和 WaymoDataset。二者都不能证明训练该文件时的实际版本。[训练说明](https://github.com/HuaHu-yizhou/NDPNet#-training-on-waymo) · [WaymoDataset 类定义](https://github.com/HuaHu-yizhou/NDPNet/blob/main/datasets/waymo_dataset.py) · [测试入口](https://github.com/HuaHu-yizhou/NDPNet/blob/main/test.py) |
| 发布方把哪一份权重归到 WOMD？ | README 的 Pretrained Checkpoints 表中 WOMD 行直达 Pahok/NDPNet。所见修订 `3227807` 只列一份模型文件 `NDPNet.ckpt`，131 MB。文件页 Xet Pointer Details 的 **SHA256** 已逐字核录于 C10 的 SHA256 字段；权重未下载复算。[C10]代码项目与模型页分别标注 Apache-2.0。[作者发布表](https://github.com/HuaHu-yizhou/NDPNet#-pretrained-checkpoints) · [文件清单](https://huggingface.co/Pahok/NDPNet/tree/main) · [文件指针](https://huggingface.co/Pahok/NDPNet/blob/main/NDPNet.ckpt) |
| 可以怎样表述训练来源？ | 可写“作者发布的 WOMD 预训练权重”。模型卡正文为空，未见把训练划分、版本、训练日志或 epoch 31 绑定到该文件的清单。README 的 epoch 31 属于结果表说明。若论文要声称训练样本与某一评价集隔离，需要额外的划分证据。[模型卡](https://huggingface.co/Pahok/NDPNet) · [Results / Waymo](https://github.com/HuaHu-yizhou/NDPNet#-results) |

## 2　哪些可从源码确认，哪些需要适配

| 环节 | 已核行为 | 对比较的影响 |
|---|---|---|
| 自车与评分目标 | `get_agent_features` 由 `sdc_track_index` 取轨迹 ID，再求节点行 `av_index`。另由 `tracks_to_predict` 生成 `target_mask`。验证与测试以该 mask 取对象；批处理会给自车行号加图偏移。[数据类，get_agent_features](https://github.com/HuaHu-yizhou/NDPNet/blob/main/datasets/waymo_dataset.py#L224-L310) · [预测器，validation_step / test_step](https://github.com/HuaHu-yizhou/NDPNet/blob/main/predictors/NDPNet.py#L356-L449) | 输出第一维对应对象行。适配器应在目标筛选前，以场景 ID 和自车轨迹 ID 选取精化轨迹及其分数，核对批内偏移。自车未入官方评分清单时仍须得到同一自车的有效预测。 |
| 周围对象、地图与历史 | 数据类默认纳入历史至少一次有效的轨迹，节点数取决于场景。地图由单独函数构建，包含车道等要素及交通信号字段。训练示例给出半径图参数。原生对象纳入过程没有 14 槽或删除后补足到 14 的操作。[对象及地图构建](https://github.com/HuaHu-yizhou/NDPNet/blob/main/datasets/waymo_dataset.py#L211-L353) · [训练配置](https://github.com/HuaHu-yizhou/NDPNet#-training-on-waymo) | 在构图前固定同一组 ID，删除时从该组去掉指定 ID，保留其余可见节点。可重算受删除影响的边；需核对图内无槽外对象参与消息传递。比较两臂固定自车与保留对象历史、有效性、地图及信号。限额属于外加条件，动态行为未测。 |
| 坐标、轨迹模态与时点 | `test_step` 取对象最后历史帧的位置和航向，将对象局部二维预测旋转、平移回场景系。精化位置、模式分数按对象索引，参数默认六模态。提交分支筛分数、取 `4::5` 再调用 NMS；验证分支用有效 mask 更新 minADE、minFDE 等指标。[预测器，验证、导出及参数](https://github.com/HuaHu-yizhou/NDPNet/blob/main/predictors/NDPNet.py#L356-L449) · [模式数默认值](https://github.com/HuaHu-yizhou/NDPNet/blob/main/predictors/NDPNet.py#L509) | 应先取自车原始预测，按原研究的坐标、时点、模态选择和有效帧规则计分。单位是每场景同一自车的位移误差（米）及删除前后的配对差；ADE 跨有效时点平均，FDE 对齐指定末时点。公开榜单跨指定对象聚合，不能替代配对误差。实际加载形状、原项目的精确计分条款及交集均未现场验证。 |

**足以改变推荐的最小证据。** 后续若获授权，可构造一个自车不在 `tracks_to_predict`、至少有 15 个有效邻居的纯合成场景；给自车非零平移及旋转，用已知局部点核对坐标变换。固定 14 个邻居后删除其中一个。通过条件是两臂输出均命中同一自车，ID 差集恰为指定对象，第 15 个未进入，保留对象的历史、地图、信号一致，评分器用相同的时点、有效帧及模式规则并复得手算位移。单字段反例可把删除后的一个保留 ID 换成第 15 个；即使数量仍为 13 也必须判失败。若冻结权重始终无法对该自车给出有效输出，或任务所需历史、时域不能在相同信息下对齐，应撤回首选；若适配核对通过，可进入锁定讨论。上述案例尚未实施，亦不能验证真实权重训练划分。[C02][C03]

## 3　其余候选为何不替代首选

下表按决定性障碍截断核查。“未知”表示所核一手材料未建立该项。外链权重未下载，未把代码许可证自动套到独立托管的权重。AV2 单目标基准以指定焦点对象为评价单位，改成 WOMD 自车会同时引入域与目标的变化。[C04][C05]

| 候选 | 权重身份、代码与权重许可 | 任务适配及选择 |
|---|---|---|
| QCNet | 作者发布 `QCNet_AV2`，代码 Apache-2.0；单独权重条款未知。 | 原示例 50 历史步、60 未来步，按半径建图，表列 K=1/6。沿原设置需重新取得 AV2；迁移到 WOMD 要重做历史、地图、目标与限额解释。即使免重训也成为跨域比较。[Training、Pretrained Models、License](https://github.com/ZikangZhou/QCNet) |
| Forecast-MAE | 有 MAE 预训练权重和下游 Forecast-MAE (fine-tune) 权重，做预测应选后者。仓库与外链权重许可未核明。 | 作者分别提供 AV2 单对象及多对象评价入口。下游已微调可免原任务重训；迁到 WOMD 的坐标、历史、槽位与自车评价仍需另证。[Training、Evaluation、Results and checkpoints](https://github.com/jchengai/forecast-mae) |
| HPTR | AV2 有版本化权重 `zhejun/hptr_av2_ckpt/av2_ckpt:v0`。软件标非商业 Creative Commons；权重独立条款未核。 | 相对位姿、多线段模型支持两个基准；作者说明不分享 WOMD 预训练模型。AV2 配置为 50→60 步，WOMD 为 11→80，提交支持 K=6。用已发布文件会引入域差，沿 WOMD 训练另需算力。[作者说明与 License](https://github.com/zhejz/HPTR) · [论文 §4](https://proceedings.neurips.cc/paper_files/paper/2023/file/b37c2e26b75ee02fcabd65a2a0367136-Paper-Conference.pdf) |
| DeMo | 作者分别链接 DeMo 与 DeMo+RealMotion，代码和外链权重许可未核明。 | 仓库提供 AV2 数据入口及位移误差表；WOMD 权重、原生自车评分和 14 对象删除接口未获证实。加入 RealMotion 还要另行对齐其时序输入。[数据说明与 Results and checkpoints](https://github.com/LogosIntelligenceLab/DeMo) |
| EP_F、EP_Q | 两种多项式模型都有对应 checkpoint；代码库 BSD-3-Clause，权重独立条款未核。 | 作者表把 A2 作为域内，WO 作为域外；同一权重链接用于两域。跨域示例使用 5 秒历史、4.1 秒预测，以 K=1/6 位移误差评价。能在 Waymo 评价并不能补足 WOMD 原生训练证据。[Preprocessing、Pretrained Models & Results、License](https://github.com/continental/everything-polynomial) |
| 原生 MTR | 作者仓库代码 Apache-2.0；100% WOMD 结果行链接到 YAML，测试命令引用本次训练输出的 epoch 30 文件。所核入口没有建立可获取权重的身份或许可。 | WOMD 运动预测任务接近。只有配置时仍需取得作者权重或重训；换用 UniTraj 移植版会保留本研究要排查的流程因素。[Main Results](https://github.com/sshaoshuai/MTR#main-results) · [训练与评价说明](https://github.com/sshaoshuai/MTR/blob/master/docs/TRAIN_EVAL.md) |
| Snapshot | `snapshot_main.pth` 等置于仓库，项目 Apache-2.0；单独权重声明未知。 | 发布基准预测 AV2 行人，表列 ADE/FDE。旧调查记录七邻居设置。改用车辆自车和 14 邻居将改变目标类型和上下文。[C04] [Pretrained Models & Results](https://github.com/TUMFTM/Snapshot#pretrained-models--results) |
| nuPlan 的 PlanTF、PLUTO、Diffusion Planner、GameFormer-Planner | 前三者由既有清单列为公开规划器；GameFormer-Planner 的具体发布权重未核明。版本与权重许可不作采用依据。[C04][C05] | 自车规划产生要执行的行为，闭环得分包含规划后果；邻车预测分支也无法直接给出本任务的自车预测误差。改用这一组要另立比较问题。[PlanTF 模型与评价](https://github.com/jchengai/planTF) · [PLUTO 规划入口](https://github.com/jchengai/pluto/blob/main/src/planners/pluto_planner.py) · [Diffusion Planner 闭环评价](https://github.com/zhaomy06/Diffusion-Planner) |

## 4　核查范围与记录

**第 0 步。** 原派发和两次恢复裁定均与对应回执摘要一致，回执末行均为 PASS。三份指令、两份既有清单及 v4 见文末。旧清单的分歧是权重来源待证，本次用作者发布表和单文件元数据解决到发布者标注层面。没有发现与定稿裁定相抵触的证据。[C01][C02][C03][C04][C05][C06]

**验收依据。** 身份由发布表、文件名、修订与元数据共同定位；代码支持、论文实验和训练记录分别判断。每个候选以可定位的权重或排除理由收尾。后续动态条件及单字段反例见第 2 节。本地文档用裁定所列 v4 门禁检查 claims；相邻回执记录实际结果，只证明本地引用与文件身份。[C03][C06][C07]

**前提与未读。** 第 1、3 节研究约束来自 C01、C04、C05。第 2 节适配依据是列出的作者源码，工作边界来自 C02、C03。C06、C07、research-core 技能及三份来文回执属于流程材料。工具是 commit_gate.py 和本会话扫描器；扫描器与其原样输出置于 records/third_model_review_20261125/ 下。[C08][C09] Codex 自身记录扫描至定稿前共 20 次外层调用；嵌套调用人工补核为指定文件读取与散列、本会话记录定位、公开网页请求、本次文件生成和本地门禁。扫描之后增加的操作是输出摘要、报告写入、提交及回执核验。该记录仅覆盖本会话，无服务器命令。此前调查全文、保护目录、留出内容与真实权重未读；未遍历项目根目录。

**保留的首次错误。** 前两项按 C02 恢复，第三项按 C03 恢复；当时均未执行模型或对真实报告作出门禁判定。

```text
Failed to fetch https://raw.githubusercontent.com/HuaHu-yizhou/NDPNet/main/predictors/ndpnet.py: (404) Not Found
Failed to fetch https://huggingface.co/Pahok/NDPNet/commit/3227807d1630bc1b9d7f2757fe8ef854245a0e62: Cache miss
FileNotFoundError: [Errno 2] No such file or directory: '--help'
```

```claims
C01 | sha | DISPATCH_THIRD_MODEL_CANDIDATE_REVIEW.md | 260469ca738ba4fe5d2b7eac39847b85f30b4bf61e45cccf891b9d67d500be1d
C02 | sha | RULING_THIRD_MODEL_PUBLIC_SOURCE_RESUME.md | 9448135bae8607b89c5b4eff44bf20d8fe76e15c8e9fb0d980a8b0a0d2af229d
C03 | sha | RULING_THIRD_MODEL_REPORT_COMMIT_r2.md | 3947353cbe4ec8f5defe7035b0781608161fb6c5933401988f825084389597ca
C04 | sha | cl639_cl638_survey_gate/FACTS_CL638_FOR_STAGED_DISCUSSION_r2.md | f7ad71d48605b5ffea3ac4fb40b9d670b345c341bed4980c72f9a2b99b3ba3d1
C05 | sha | cl642_cl638_fable_r2_recovery/FACTS_CL638_ADDENDUM_FABLE_r2.md | f08b3b11b08d4947b528eaf237f7560c1fb332f6b858115d57967da3a4f2d26f
C06 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C07 | sha | cl635_skills_release_active/ENVIRONMENT.md | 436ba76f569da16f8abee9f131e26aa4ca2516977e27e06d9ab05dad26da9d5f
C08 | sha | records/third_model_review_20261125/scan_calls.py | 7da0141df835a641c4c3c355d709f87aebdee8333b580865d3e05c8c31a8aea0
C09 | sha | records/third_model_review_20261125/scan.txt | ae4839ef7a34097cbad9571a3b1b8a01ad19dcccd6293fca26c391dfd157d7cf
C10 | sha | records/third_model_review_20261125/publisher_pointer_metadata.txt | dde50e177c98657fdef77aee23ae34980df9df82392a0f516b6b1a5d6286f5f5
```
