# EXPERIMENT_PLAN — S1–S9 执行计划

绑定合同：`SF-OBS-BOUNDARY-20261026-v1`。科学定义以 [research_contract.md](../idea-stage/docs/research_contract.md) 为准。本文的文件名除注明现有者均为拟产物/拟实现，不能误认为已经生成或验证。

所有 S1–S9 是完整证据的必需项。阶段验收看产物和正确性，不以结果是否正向决定是否记作完成。用户已补充允许本机 mini 小规模 pilot；初始 smoke 仅检查环境/身份/codec，阶段状态见 [tracker](EXPERIMENT_TRACKER.md)。

## 执行顺序

1. P0：来源、当前工作区、环境和历史接触范围核验；拟定四角色及预算。
2. S1–S4：构造协议、观测、六动作、solver；用合成数据及 D0/V0 做正确性和吞吐 pilot。
3. S6：在 D0/V0 上做三 q×三 head 配对训练与搜索。可在 S2 接口稳定后与 S3/S4 研发并行，但不能提前读取 B。
4. G1：冻结全部参数、数据清单、代码、选择规则、checkpoints、A 动作、投影设置和统计方案。未填字段或必需依赖失败则不得进入正式评分。
5. S5、S7：在冻结预测条件下评分 B cell 动作及 native 配对投影；不再用结果反馈训练或 solver。
6. S8、S9：汇总不确定性、执行预先承诺的证伪与主张判定。

原提案用 S1–S9 命名方法模块；本计划把正式 S5 的 B 开启放在 native/solver 选择完成之后，以落实原方案的 B 不参与任何选择。pilot 不得借用正式 B 来“先看趋势”。

## P0 — 已有资产与启动前提

输入：本地工程、ResearchStudio 原文、旧资产说明、权限和资源范围。现有工程详见 [盘点](../audit/LOCAL_PROJECT_INVENTORY.zh.md)。

待产物：`runs/<protocol_id>/preflight/source_manifest.json`、`asset_ledger.json`、`history_exposure.json`、`environment.json`、`budget.json`。源码版本需同时绑定 HEAD 和实际工作区内容。既有 changes 不恢复、不覆盖；在未来获准的独立实验目录继承并记录必要差异。

验收：能说明每个 checkpoint/cache/normalization 的来源与允许角色；所有路径解析到同一套本地工程；历史 100 父日志排除集合继续有效。不能确定旧 codec 来源时，计划 D0/V0 重训路径，而非在相同旧 codec 上宣称干净 A/B。环境版本文档仅是历史证据，实际兼容性还需授权后测试。

## S1 — 数据角色、身份与公共记录

拟实现 `analysis/interface_protocol.py::make_log_splits`。

输入：授权日志元数据、身份、配置及来源账本。输出四份父日志清单、每条记录的 role/log/scene/anchor/窗口/单位/坐标、历史排除账本、公共记录规则与计数。

必检：四角色父日志互斥；同录制 DB 片段不拆分；D0/V0 与 A/B 独立；缺失 anchor 标 unknown，不能拿 seed 时间冒充；窗口不重叠规则与去重规则可执行。数据不足为 precondition_blocked，不能压缩掉独立测试。

## S2 — 观测擦除与嵌套分组

拟实现 `analysis/interface_observations.py::{erase_channels,fit_nested_cells}`；接入本地 `data_processor.build_mapping` 时明确 labels 只属于评分/拟合调用，分组函数不可访问它。

输入：D0 的 agents/matrix、有效 mask、冻结特征规范。输出三个 q adapter、E→M→N 分组模型、D0 归一化、cell ID、占用和公共有效集。

必检：改变被移除通道不能改变该 q 的可见输入/模型输出；移除邻车/地图同时封闭 attention；ego/坐标不变；track/agent token 不进分组；空 token 行为无 NaN。用同记录验证 Y 与 codec reconstruction 参考对 q 不变。

## S3 — A 上无约束/聚合动作

拟实现 `analysis/conditional_interface.py::fit_cell_actions`。

输入 A、cell ID、冻结 codec。输出 a/b/s/u、n_c、V/R、b-a、校准 posterior means 和身份缓存。u 是逐时间点二维几何中位数；实现要处理重复点、零距离、非唯一/未收敛状态。

必检：已知小样本可核对均值/几何中位数，计量单位和形状正确；不得访问 B；占用不足遵循冻结规则。所有证据缓存记录来源集合。

## S4 — p/v 以及 native 投影求解器

拟实现 `analysis/decoder_projection.py::project_trajectory` 和受限 ADE 求解入口。

p 使用平方均值目标；v 使用与 u 完全相同的 A ADE；native 使用 raw 目标平方距离。起点池分别为合同规定的 `n_c+R+2` 与 `R+2`，必须记录实际去重数。V0 比较一阶/拟牛顿、容差和强化搜索阶梯。

输出：各起点/迭代目标轨迹、latent、最好已达 p/v、状态与耗时；每条失败保留原因。必检：D 参数不更新、z 梯度有效、native 路径拿不到 Y_B；不增加 latent box；失败不会被误认为高 G 机制证据。

## S5 — 冻结后的独立 cell 评分

拟实现 `analysis/interface_protocol.py::evaluate_cell_arms`。**正式运行依赖 G1；研发测试可用合成数据或明确标注的 V0，不能读正式 B 结果。**

输入冻结 a/b/p/s/u/v、公共 B、A 的 G/V/R 分层。输出逐记录 ADE/FDE/平方位移、a→p/a→b/p→b、sham 与 v−u；连续与分层结果、偏差和覆盖率。

必检：六动作同记录同权重；G 并列不借 B 打破；低占用与 solver-indeterminate 均计数；不因结果不好删除 cell。

## S6 — 三 q×三 head 配对训练

拟扩展 `Wayformer/wayformer.py`，提供新受控入口/配置 `configs/interface_diagnostic.yaml`（旧仓库是 `config/`，新目录是否采用此名称在实现时统一）。复用已有 train_wf 数据/模型接口，但修正动态 seed、val_loss 选择及有效配置路径问题。

在 D0 训练，在 V0 选择。主两臂相同 mean SmoothL1/beta/reduction 和 ADE checkpoint 规则；joint 记录 λ/use_z_norm 并保留 False 默认。实现显式 seed、JSON effective config、失败退出码、每个 job 的独立输出位置。

run 网格为 `q×head×seed×codec×trial`；raw 没有物理 codec 依赖，可以在不破坏配对/预算的情况下复用同一已冻结 raw run，必须在清单中声明复用关系，不能虚增样本数。S/C/J 未登记前不展开生产网格。

输出 checkpoints、搜索账本、V0 选择记录、参数量/FLOPs/训练用量与冻结后的 B 预测。不得根据 B 重新选择 checkpoint 或恢复训练。

## G1 — 正式 B 开启条件

`config/preregistration.json` 的 `unresolved` 项全部有测试前依据；core 合同仍为 v1；四角色、历史接触范围、common population、q 目标对比、所有 seed/codec/grid、solver、统计及预算已冻结；来源合格；各必需模块验证通过；原始预测产生过程无 B 未来依赖。

锁定版本与时间写入 `runs/<protocol_id>/freeze_record.json`；记录实际授权与测试数据开放方式。新字段是本协议规定的拟产物，不是 ARIS 原生自动实现。缺任一项先交付缺口报告。

## S7 — native raw 输出配对投影

调用 S4，输入 S6 的同一 raw 预测与 A 全局 posterior 均值。每个 q、seed、codec 输出实际 raw 与投影轨迹，保存不读取当前未来的证据，冻结后在同 B 评分。

必检：相同 scene encoder；不能用 Y_B/μ(Y_B) 初始化；不能仅记录 latent error 代替输出干预；报告全部投影状态与前后 ADE/FDE。

## S8 — 风险与不确定性报告

拟实现 `analysis/report_interface_boundary.py`。

输出 `q×head` ADE 风险/Δ、六动作对比、native 投影前后、日志聚类区间、所有 seeds/codecs/搜索、排除量、solver 状态、成本。bootstrap 以父日志重采样，但保持记录加权估计量。失败 job 和缺失配对必须出现在 completeness 报告中。

## S9 — 结果到主张

输入 S8 锁定报告，输出 `CLAIM_DECISION.json` 和中文解释。分别填写 C1/C2：limited_support / not_supported / indeterminate；逐条对照合同六项证伪条件，并绑定 run、统计和缺项。

运行完成、验收完成与主张支持分开报告。若仅完成 pilot，不能标全套完成。不得自动追加消融、改题、切换指标或写“已验证”的正向论文。

## 执行器必须补齐的控制

ARIS 原生 `experiment-queue` 在审计版本中把 stuck 视作 phase complete，并凭输出文件存在判 completed。项目本地补丁已修复 F01/F02 并通过 2026-10-26 工程自检；正式使用仍须为实际 job 提供独立 validator、唯一输出、已登记预算与数据/协议冻结，不能仅把 tracker 的词改成 accepted。补丁状态见 `../audit/ARIS_QUEUE_HARDENING_20261026.md`。

每个 job 的最终成功证据应在退出码 0、产物 schema/记录数/有限数值/本 run 身份校验通过后才生成；唯一输出目录，原子提交最终标记。阶段必须所有 MUST_RUN 成功才可放行。超时、预算、并发、重试由执行层控制，单纯提示“注意预算”不足。

当前允许本机有界 mini smoke；不因该授权自动执行 installer、完整 native 训练、queue、watchdog 或外部 reviewer API。mini 对工程验证足够与 mini 对完整统计证据足够是两件事；正式数据可从实验室完整 nuPlan 选子集。之后推进 P0/S1–S4 时，必须先登记本次接触范围，保持正式 B 隔离。

