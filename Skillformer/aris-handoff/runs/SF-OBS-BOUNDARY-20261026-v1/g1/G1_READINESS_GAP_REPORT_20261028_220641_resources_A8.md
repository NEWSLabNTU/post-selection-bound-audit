# G1之前的未满足条件：供用户审阅

合同：`SF-OBS-BOUNDARY-20261026-v1`。初版整理：2026-10-28 21:50:02 +08:00；本版纳入随后用户资源规则与A8送审结果。状态：**DOCUMENTS_ONLY / ROLES_NOT_FROZEN / FORMAL_TEST_LOCKED**。

本轮仅核对现有项目文档并记录用户决定；没有读取fixture、源项目或数据库，没有访问服务器，没有运行训练、实验、测试、G1校验器或冻结操作。此表不是新一次技术验收，文档未记录闭环的事项标为“待证据/待核对”，不假定现场代码一定缺失。

## 1. 当前结论和顺序

**A6已经决定披露、现在不追查，不再是必须追清99个编号的任务。** 已核实：该fixture没有出现B父日志日志名，结构性指标上下文的日志正好是100个已排除panel父日志；限于已有捕获证据，不据此称编号归属或B历史未观察“已证明”。未来冻结评审/论文审稿需要更强证据时，可凭用户新决定重启最小读取草案。U及其余审计缺口保留，A7现在不修复。见[E10](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/run02/AUDIT_REPORT_20261028_214412_A6_decided.md)、[E11](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/AMENDMENT_DECISION_20261028_214412_A6_disclosure.json)。

需要区分三个关口：**父日志/vehicle-day角色冻结 → D0/V0校准和正式训练前的各项冻结 → 最终G1签署及B分阶段开放**。角色冻结不是最终G1，也不开放B目标；后面仍未完成的训练/solver证据，不应被倒置为角色永远无法先冻结的条件。

当前预注册的25个核心项加8个补充项共33项，**0项FROZEN**。这不意味着要重新决定33个科学问题：参数与规则多数已获批准，待补的是实际值/证据、实现一致性和分阶段冻结。历史校验器的“32项未冻结”排除了最终freeze_record自身，本次没有重跑校验器。

## 2. 已完成或已决定，不再重复列为缺口

| 事项 | 现有文档结论 | 边界 |
| --- | --- | --- |
| X-only时间线预检 | 四批共489父日志/130天/4,676分片，覆盖及身份VALID（[E07](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/preflight/TIMELINE_FULL_STAGE_B_SUMMARY.md)） | 暂定窗口不等于正式位姿/输入/目标有效性；原预检授权已关闭 |
| 历史排除与角色提案 | run03：D0 174、V0 133、A 45、B 91；天数41/36/14/26（[E04](D:/Codex/Skillformer/aris-handoff/refine-logs/EXPERIMENT_TRACKER.md)、[E08](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/roles/role_allocation_run03/allocation.json)、[E09](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/preflight/history_exposure_20261028_183320.json)） | 仍未冻结；B≥80，不触发test后备 |
| 科学参数和统计规则 | 已批准G1方案及后续B4/N解释（[E05](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/g1/G1_DECISION_APPROVAL_20261027_224952.json)、[E06](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/g1/G1_INTERPRETATION_CONFIRMATION_20261027_232937.json)、[E02](D:/Codex/Skillformer/aris-handoff/config/preregistration.json)） | 不再问V0来源、50/20/30、三个seed、β/λ、主q、bootstrap、N平均等既定选择 |
| 工程基础 | S1–S8及G1校验器已有工程测试/复审记录；历史总计152项（[E13](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/g1/g1_registration_and_validator_verification_20261027_232703.json)、[E04](D:/Codex/Skillformer/aris-handoff/refine-logs/EXPERIMENT_TRACKER.md)） | 不是正式数据验证或研究结果；登记后的具体待办见下表 |
| 旧资产路线 | 旧资产不进入确认性流程、D0重训/V0选择已定；A4静态检查已完成（[E12](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/A4_OLD_ASSET_CHECK_20261028.md)、[E02](D:/Codex/Skillformer/aris-handoff/config/preregistration.json)） | 尚缺实际新训练与来源证据 |
| A6/A7处理 | A6按本次决定披露、当前不追查；A7接受披露、暂不修复 | 不删除U、不抹去偏离、不自动批准角色冻结 |

run03暂定窗口为D0 60,565、V0 78,141、A 17,245、B 36,565，引用tracker第507行，未重算。旧固定名角色提案仍写run02的B98，旧G1缺口报告仍写21项null、S5/S7/S8不存在，均不能当当前状态；历史文件保留用于追溯。

## 3. 全部尚未闭环的条件、证据及所需决定

下表将相关登记项合并为19项工作条件；第5节逐项覆盖全部33个登记字段，避免遗漏。**“需要用户决定”只说明后续审批点，本轮不向这些操作授予权限。**

| 编号 | 何时需要满足／条件 | 当前状态和缺口 | 证据文件 | 需要用户做的决定 |
| --- | --- | --- | --- | --- |
| R01 | 角色冻结前：最新父日志/vehicle-day角色及排除依据形成同一冻结包 | run03已生成且未冻结：D0 174、V0 133、A 45、B 91；B≥80已满足，不需要启用test后备。当前登记/旧角色提案仍含早期预计值或run02数字，未将最新账本、清单、依据与冻结状态统一绑定。 | [E02](D:/Codex/Skillformer/aris-handoff/config/preregistration.json)、[E04](D:/Codex/Skillformer/aris-handoff/refine-logs/EXPERIMENT_TRACKER.md)、[E08](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/roles/role_allocation_run03/allocation.json)、[E09](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/preflight/history_exposure_20261028_183320.json) | 以后审阅并批准具体run03父日志/vehicle-day角色冻结；本次明确不冻结。无需重选比例、V0来源或再次批准已完成的排除。 |
| R02 | 角色冻结前：历史局限作为冻结依据的整体判断 | A6已决定披露、现在不追查；A7接受披露、暂不修复。主根8个/R2 1个解析失败与未检查结果、其他来源/继承设计局限仍在；报告整体不完整。并未证明B历史未观察。 | [E10](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/run02/AUDIT_REPORT_20261028_214412_A6_decided.md)、[E11](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/AMENDMENT_DECISION_20261028_214412_A6_disclosure.json)、[E12](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/A4_OLD_ASSET_CHECK_20261028.md) | A6不重复请示；在角色冻结包中判断其余已披露缺口是否可接受。若要求更多证据，另作具体决定，不自动重读或修复A7。 |
| R03 | 角色冻结后、各角色正式使用前：正式数据提取/加载、真实位姿窗口与记录清单 | X-only阶段B四批489条覆盖与身份已VALID；其窗口由lidar时间戳代理，尚不能代替真实位姿/有效输入/目标的正式记录。正式适配、加载、隔离和清单绑定缺完成记录；身份与时间线预检不重跑。 | [E07](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/preflight/TIMELINE_FULL_STAGE_B_SUMMARY.md)、[E02](D:/Codex/Skillformer/aris-handoff/config/preregistration.json)、[E13](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/g1/g1_registration_and_validator_verification_20261027_232703.json) | 准备好范围明确的提取合同后，批准D0/V0/A所需读取；B只按R16阶段开放。角色冻结先定父日志/天，不以提前读Y_B为条件。 |
| R04 | 校准或正式运行前：共享GPU、空闲门槛、单任务时限与逐批授权 | 仅一张共享RTX5090；地址、用户名和数据路径待用户后续提供，历史入口不复用。总GPU小时不设上限，原8小时计划上限取消；每任务仍须有时限。启动前无其他计算进程且显存低于阈值，建议1,024 MiB尚待确认；运行中无需让出。共享失败/耗时如实披露，不静默重试。 | [E02](D:/Codex/Skillformer/aris-handoff/config/preregistration.json)、[E14](D:/Codex/Skillformer/aris-handoff/config/execution_policy.json) | 确认显存阈值；后续提供连接/路径，逐次批准服务器操作及每批任务。标定pilot后报告全网格天数，由用户确认一次规模/耗时，再逐批批准运行。此规则登记不授权检测或启动。 |
| R05 | A4校准前：校准专用入口及S6冻结值检查 | S6 formal门禁和G1校验器已有测试/复审；仍记录S6只检查status、缺实际配置与FROZEN值比对。A4要产出U/预算/网格，专用校准门禁未有完成记录，不能用engineering模式绕过。 | [E13](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/g1/g1_registration_and_validator_verification_20261027_232703.json)、[E04](D:/Codex/Skillformer/aris-handoff/refine-logs/EXPERIMENT_TRACKER.md)、[E02](D:/Codex/Skillformer/aris-handoff/config/preregistration.json) | 若继续，决定下一批本地实现/合成测试/复审范围；通过后再批准A4具体执行合同，不重新决定已定校准路线。 |
| R06 | 正式数据使用和G1前：旧资产隔离、重训入口与资产来源 | A4静态检查已确认正式模块不引用旧资产；D0训练/V0选择路线已批准。VAE重训入口、正式S6入口和新资产完整来源账本仍待实现/产出；按旧资产哈希拒绝加载的门禁只是建议。 | [E12](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/A4_OLD_ASSET_CHECK_20261028.md)、[E13](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/g1/g1_registration_and_validator_verification_20261027_232703.json)、[E02](D:/Codex/Skillformer/aris-handoff/config/preregistration.json) | 重训路线无需重选；决定是否把防旧资产门禁纳入下一工程范围，或由等效可核验隔离落实原限制；实际训练按后续合同批准。 |
| R07 | 校准后、正式S6/G1前：合格codec及D0归一化/后验统计 | 没有本线正式D0/V0新codec、V0选模证据、训练身份账本和相关统计量。旧VAE工程smoke不能替代；特征归一化与Gaussian逐维均值/标准差均只能来自D0。 | [E02](D:/Codex/Skillformer/aris-handoff/config/preregistration.json)、[E04](D:/Codex/Skillformer/aris-handoff/refine-logs/EXPERIMENT_TRACKER.md)、[E12](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/A4_OLD_ASSET_CHECK_20261028.md) | 批准具体提取/训练后按已登记规则生成证据；无需凭感觉指定数值。完成后按对应冻结步骤批准。 |
| R08 | D0/A输入准备后、G1前：正式S2中心、K及A输入占用 | 候选K、ARI≥0.8、90%单元占用和n_min=30等规则已登记；实际D0中心、标准化及K_E/K_M/K_N尚无正式证据。 | [E02](D:/Codex/Skillformer/aris-handoff/config/preregistration.json)、[E03](D:/Codex/Skillformer/aris-handoff/refine-logs/EXPERIMENT_PLAN.md)、[E04](D:/Codex/Skillformer/aris-handoff/refine-logs/EXPERIMENT_TRACKER.md) | 批准D0/A输入准备和相应运行后依既定规则冻结，不重新选择科学参数、不用B调K。 |
| R09 | 正式S6前：A4收敛/吞吐标定、更新数U及全网格天数估计 | A4路线已定，仅D0/V0，尚未执行；统一更新数U和单run耗时待证据。总GPU小时无上限，仍须按实测估算全网格墙钟天数，注明共享期间测得的耗时与不确定性。 | [E02](D:/Codex/Skillformer/aris-handoff/config/preregistration.json)、[E05](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/g1/G1_DECISION_APPROVAL_20261027_224952.json)、[E13](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/g1/g1_registration_and_validator_verification_20261027_232703.json) | 先单独批准受限pilot；标定后确认U和全网格规模/预计天数一次。每任务保留时限，每批及每次服务器操作继续独立批准，不把天数确认当全程授权。 |
| R10 | 正式S6前确定方案；S6后、G1前取得产物：网格、codec-2与训练证据 | seeds、既定学习率网格、配对/等预算规则已登记。取消总GPU小时上限不自动增减网格或codec-2；如用户因预计天数或其他约束要求调整，仍须在确认性训练前明确决定。S6后、G1前须取得完整训练账本、V0选择和冻结checkpoint。 | [E02](D:/Codex/Skillformer/aris-handoff/config/preregistration.json)、[E03](D:/Codex/Skillformer/aris-handoff/refine-logs/EXPERIMENT_PLAN.md)、[E04](D:/Codex/Skillformer/aris-handoff/refine-logs/EXPERIMENT_TRACKER.md) | 标定后确认规模/耗时；按单任务时限逐批授权正式训练。任何网格变化需明确决定，不能运行后按结果缩减或加做。 |
| R11 | G1前：S4/S7求解实现与V0选择证据 | 基础工程已通过；逐维Gaussian、正式规模批处理、trace策略/阶梯与B输入raw角色适配缺完成记录。算法族、精度阈值、最终R/rung需合格codec后在V0比较；不能由工程示例直接冻结。 | [E02](D:/Codex/Skillformer/aris-handoff/config/preregistration.json)、[E13](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/g1/g1_registration_and_validator_verification_20261027_232703.json)、[E16](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/g1/G1_DECISION_PROPOSAL.md) | 批准本地补齐/复审及后续V0运行；按登记规则确定数值，不用B结果选solver。 |
| R12 | G1前：A上六动作与分层产物 | S3基础工程已有；正式A、合格codec、cell规则齐备后，仍需a/b/s/u、p/v、V/R/G分层阈值、覆盖和失败账本。几何中位数规则已定，无正式A动作证据。 | [E02](D:/Codex/Skillformer/aris-handoff/config/preregistration.json)、[E03](D:/Codex/Skillformer/aris-handoff/refine-logs/EXPERIMENT_PLAN.md)、[E04](D:/Codex/Skillformer/aris-handoff/refine-logs/EXPERIMENT_TRACKER.md) | 后续批准A动作与求解运行，按预定规则冻结动作/阈值，不因结果方向改变分层。 |
| R13 | G1前：S8/S9判定及公共记录机制与预注册一致 | S5/S7/S8基础工程已经实现，不能再写代码不存在；尚有冻结共同记录输入、C1/C2判定、H_sb、跨q汇总、native N、两档bootstrap等登记后待办，S9最终判定需对齐已批规则。 | [E13](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/g1/g1_registration_and_validator_verification_20261027_232703.json)、[E16](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/g1/G1_DECISION_PROPOSAL.md)、[E02](D:/Codex/Skillformer/aris-handoff/config/preregistration.json) | 决定后续工程准备范围；算法/统计口径不重选，使用合成数据验证并复审，不能先拿B结果调实现。 |
| R14 | 生产运行前、G1前：项目作业清单、产物校验、预算与FLOPs/trace记账 | ARIS队列F01/F02工程补丁已验证，但项目manifest/validator、计数机制与保留策略仍缺闭环；生产队列关闭。G1前需机制、预算和已完成训练的记账；实际B推理计数随获批B推理形成，不要求提前跑B。S7需完整覆盖P_C1，不能自动抽样省预算。 | [E13](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/g1/g1_registration_and_validator_verification_20261027_232703.json)、[E16](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/g1/G1_DECISION_PROPOSAL.md)、[E02](D:/Codex/Skillformer/aris-handoff/config/preregistration.json)、[E14](D:/Codex/Skillformer/aris-handoff/config/execution_policy.json) | 批准具体受限运行方案和预算；若覆盖或存储不足，按既定退路另行决定。不能用队列自检或文件存在代替正式结果验收。 |
| R15 | A8草案复审PASS，待最终决定：公共总体与B目标读取的冻结时序 | 用户要求草案采用固定顺序：角色冻结→另批B输入→冻结预测/投影→用户签G1→Y_B仅有效性→锁定清单/排除原因及哈希→评分入口核对哈希后评分。046文档复审PASS（同家族provisional）；不改合同，但现有执行文件与门禁还不能直接按新序运行。 | [E02](D:/Codex/Skillformer/aris-handoff/config/preregistration.json)、[E03](D:/Codex/Skillformer/aris-handoff/refine-logs/EXPERIMENT_PLAN.md)、[E01](D:/Codex/Skillformer/aris-handoff/idea-stage/docs/research_contract.md)；[A8草案](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/g1/A8_DECISION_DRAFT_20261028_221102.md) | 用户作最终采纳决定后，再同步相关执行说明/登记和入口，必要实现另行复审、运行另批；本轮无新读取或冻结。 |
| R16 | 角色冻结后／最终G1及各读取前：B权限与产物锁定 | 现行B读取仍锁定。A8受审草案把无Y预测/投影准备放在G1签署前，Y_B有效性检查在签署后，清单锁定后评分；不允许用现行formal开关提前放行借道。它还不是生效的执行流程。 | [E02](D:/Codex/Skillformer/aris-handoff/config/preregistration.json)、[E01](D:/Codex/Skillformer/aris-handoff/idea-stage/docs/research_contract.md)、[E03](D:/Codex/Skillformer/aris-handoff/refine-logs/EXPERIMENT_PLAN.md)、[E14](D:/Codex/Skillformer/aris-handoff/config/execution_policy.json) | 分别审阅A8最终决定、B输入提取、无Y产物准备、G1签署、Y_B有效性和评分的具体安排；每次服务器操作独立批准。角色包当前只是审阅索引，不冻结。 |
| R17 | 各首次正式使用前，最迟G1：全部登记项证据/值及冻结状态 | 25项核心+8项补充，共33项均未FROZEN；多数规则已批准，缺的是实际值/证据与正式冻结记录。旧validator的32项未冻结不含test_freeze_record自身，本次未重跑校验。 | [E02](D:/Codex/Skillformer/aris-handoff/config/preregistration.json)、[E13](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/g1/g1_registration_and_validator_verification_20261027_232703.json)、[E05](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/g1/G1_DECISION_APPROVAL_20261027_224952.json)、[E06](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/g1/G1_INTERPRETATION_CONFIRMATION_20261027_232937.json) | 分阶段批准具备证据的冻结包；不重新填已批准的科学选择，不一次把全部状态手动改为FROZEN。 |
| R18 | G1前：最终源码/工作区快照、审阅版本与封存覆盖 | P0快照早于后续工程；旧报告提出S1/S3审阅哈希及封存范围缺口，最新文档未见单独闭环，属于冻结时待核对，不能断言已修复。还需最终代码与全部关键产物/证据一致。 | [E02](D:/Codex/Skillformer/aris-handoff/config/preregistration.json)、[E13](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/g1/g1_registration_and_validator_verification_20261027_232703.json)、[E15](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/g1/G1_READINESS_GAP_REPORT_20261027_211704.md)、[E04](D:/Codex/Skillformer/aris-handoff/refine-logs/EXPERIMENT_TRACKER.md) | 未来批准受限快照/版本核对范围；只在最终代码准备好后进行。本次不读WSL源码、不重新哈希源树。 |
| R19 | 最终G1：完整冻结包验收、freeze_record及签署 | G1 validator已有工程测试/复审，但没有新的G1通过证据和用户签署冻结记录；当前formal_B与formal_test仍false，角色也未冻结。 | [E02](D:/Codex/Skillformer/aris-handoff/config/preregistration.json)、[E03](D:/Codex/Skillformer/aris-handoff/refine-logs/EXPERIMENT_PLAN.md)、[E13](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/g1/g1_registration_and_validator_verification_20261027_232703.json)、[E14](D:/Codex/Skillformer/aris-handoff/config/execution_policy.json) | 前述相关条件满足后，审阅最终冻结包并签署/明确开放方式；本轮不运行validator、不生成签署记录、不更改FROZEN或权限开关。 |

## 4. 供你安排后续工作的决定清单

1. **角色冻结取舍（R01/R02）**：以后是否接受其余已披露局限，以run03父日志和vehicle-day为冻结对象。A6已采纳，不重复审批；本次不冻结。
2. **下一批本地工程准备（R03/R05/R06/R11/R13/R14）**：是否推进数据适配、校准/正式入口与门禁、solver/统计对齐及作业校验的实现、合成测试、复审。现无本轮执行授权，不能顺手开始。
3. **读取/服务器及校准（R03/R04/R07/R09）**：确认拟议空闲阈值，待用户提供入口与数据路径后，分别批准精确范围、单任务时限、每批任务和服务器操作；不设总GPU小时上限，不承诺当前GPU空闲，不解压或挪动现有数据。
4. **正式S6的U、全网格天数和规模（R09/R10）**：等A4标定后报告实测依据及共享影响，交用户确认一次，再逐批批准。无总GPU小时上限，不据此自动增减网格。
5. **公共总体和B开放时序（R15/R16）**：A8文档复审046已PASS（provisional），用户最终决定仍待作出；固定顺序和四条保障见受审草案，不能直接按旧门禁运行。
6. **最终G1（R17–R19）**：证据到齐后分项冻结、核验最终包，再由你签署并另行批准B开放；没有签署就继续锁定。

K、solver选择和精度阈值是待实验产生的证据，不是请你现在主观选择的参数。A动作/分层及新codec等同理，按已批准规则执行并在相应时点冻结。

## 5. 预注册33项逐项对照

统一证据源为[E02](D:/Codex/Skillformer/aris-handoff/config/preregistration.json)；“对应条件”指第3节中同时列出的当前进度证据及所需用户决定。R＝已登记不是已冻结；保留现有status，不在本轮修改预注册。

| # | 登记字段 | 当前文档状态 | 尚需完成／无需重选的部分 | 对应条件 |
| --- | --- | --- | --- | --- |
| 1 | `formal_dataset_manifest` | 规则已登记；值/证据待补 | 正式清单与最新排除/角色/真实窗口证据绑定 | R01 R03 |
| 2 | `historical_exposure_and_exclusions` | 规则已登记；未冻结 | 纳入本次A6决定及其余局限；旧资产排除确认性用途 | R02 R06 |
| 3 | `D0_V0_A_B_parent_log_manifests` | 规则已登记；值/证据待补 | 最新run03父日志/天及相关证据待明确冻结 | R01 |
| 4 | `anchor_identity_and_nonoverlap_rule` | 规则已登记；未冻结 | 规则已定；正式真实位姿窗口与去重核验待完成 | R03 |
| 5 | `source_snapshot_with_local_changes` | G1时须刷新 | 最终工作区快照及审阅/产物版本绑定待刷新 | R18 |
| 6 | `codec_training_and_selection_provenance` | 规则已登记；值/证据待补 | 新D0训练/V0选择及checkpoint来源 | R06 R07 |
| 7 | `normalization_provenance` | 规则已登记；值/证据待补 | 仅D0的特征/物理/后验统计实际值 | R07 |
| 8 | `codec_ids_and_replication_design` | 规则已登记；未冻结 | codec设计已定；预算相关codec-2决定及实际身份 | R10 |
| 9 | `seed_list` | 规则已登记；未冻结 | 1001/1002/1003已批；无需重选，待绑定冻结 | R10 R17 |
| 10 | `search_grid_each_head_and_equal_budget` | 规则已登记；未冻结 | 最终网格及等预算证据，训练前决定降级 | R10 |
| 11 | `training_updates_optimizer_scheduler_precision` | 规则已登记；值/证据待补 | 更新数U待A4；优化器/精度/batch等已定 | R05 R09 |
| 12 | `effective_agent_budget_and_masks` | 规则已登记；未冻结 | 输入预算已定；实际截断/掩码证据及一致性 | R03 R17 |
| 13 | `smoothl1_beta_and_reduction` | 规则已登记；未冻结 | β=1米/mean已定；入口值比对与冻结 | R10 R17 |
| 14 | `joint_lambda_and_use_z_norm_grid` | 规则已登记；未冻结 | λ=2/use_z_norm=false已定；入口与冻结 | R10 R17 |
| 15 | `K_E_K_M_K_N_n_min_and_input_only_selection` | 规则已登记；值/证据待补 | 实际K、D0中心/归一化及A输入占用证据 | R08 |
| 16 | `common_population_and_exclusion_rule` | 规则已登记；未冻结 | 机制实现及冻结时序需澄清；禁止提前读取Y_B | R13 R15 |
| 17 | `G_quantiles_and_V_R_strata` | 规则已登记；未冻结 | 规则已定；A产生实际阈值与分组 | R12 |
| 18 | `reduced_q_confirmatory_contrasts_and_multiplicity` | 规则已登记；未冻结 | ego_only及交并检验已批；实现一致性/冻结 | R13 R17 |
| 19 | `solver_algorithms_hyperparameters_tolerances` | 规则已登记；值/证据待补 | V0算法族比较与最终选择证据 | R11 |
| 20 | `gaussian_R_distribution_and_seed` | 规则已登记；值/证据待补 | D0逐维统计、最终R及实现 | R07 R11 |
| 21 | `geometric_median_solver_and_tolerances` | 规则已登记；未冻结 | 1e-7/20000等已定；正式A求解和冻结 | R12 R17 |
| 22 | `solver_strength_ladder_and_indeterminate_rule` | 规则已登记；值/证据待补 | V0精度阈值/rung、稳定性和覆盖证据 | R11 |
| 23 | `log_bootstrap_confidence_replicates_and_seed_codec_aggregation` | 规则已登记；未冻结 | 规则已定；两档重复数/配对/汇总实现与冻结 | R13 R17 |
| 24 | `formal_compute_job_time_storage_retry_limits` | 资源规则已更新；具体执行仍待批准 | 不设总GPU小时上限；每任务保留时限、每批单独批准；标定后估全网格天数供用户确认一次；每次服务器操作仍单独批准 | R04 R09 R14 |
| 25 | `test_freeze_record` | G1最终产物待生成/签署 | 最终冻结记录与用户签署；不能提前构造通过 | R19 |
| 26 | `history_length` | 规则已登记；未冻结 | 2秒历史/3秒未来等已定；正式数据一致性 | R03 R17 |
| 27 | `cross_fitting` | 规则已登记；未冻结 | 不采用已批；无需重选，待冻结 | R17 |
| 28 | `improvement_sign_convention` | 规则已登记；未冻结 | 负值为改善等已批；实现一致性 | R13 R17 |
| 29 | `flops_accounting` | 规则已登记；未冻结 | 实际参数量、FLOPs和U记账，推理另记 | R10 R14 |
| 30 | `c2_decision_rule` | 规则已登记；未冻结 | H_pb/H_sb/H_vu/N及判定实现；N平均已确认 | R13 R17 |
| 31 | `trace_retention` | 规则已登记；未冻结 | A全trace/native固定2%及不收敛保留，存储约束 | R11 R14 |
| 32 | `s7_coverage` | 规则已登记；未冻结 | 全P_C1覆盖的入口/预算承诺；正式结果在G1后产生 | R14 R16 |
| 33 | `b_opening_and_isolation` | 规则已登记；未冻结 | 分阶段B输入/目标权限、签署检查与角色隔离 | R16 R19 |

## 6. 两项不能倒置的时序

- **公共总体**：P_C1依赖B目标有效性，不能在G1前读取Y_B。用户给定顺序已写入A8草案并获046文档复审PASS，最终用户决定仍待作出；有效性阶段不得内部先算误差，最终清单/原因落盘和哈希先于评分，入口核对哈希。
- **S7产物**：受审A8草案明确无Y的预测/投影在用户签G1之前生成并冻结，正式误差评分在目标有效性检查和清单锁定之后。既有计划/登记/入口还须在最终决定后同步，旧G1/S7 PASS不覆盖新执行流程；本轮没有生成任何B产物。

证据：[E01](D:/Codex/Skillformer/aris-handoff/idea-stage/docs/research_contract.md)、[E02](D:/Codex/Skillformer/aris-handoff/config/preregistration.json)、[E03](D:/Codex/Skillformer/aris-handoff/refine-logs/EXPERIMENT_PLAN.md)，分别重点见合同第8节、预注册common_population/b_opening、计划G1/S7。

## 7. 证据索引与本轮核对范围

- E01：[科学合同](D:/Codex/Skillformer/aris-handoff/idea-stage/docs/research_contract.md)
- E02：[当前预注册](D:/Codex/Skillformer/aris-handoff/config/preregistration.json)
- E03：[S1–S9计划](D:/Codex/Skillformer/aris-handoff/refine-logs/EXPERIMENT_PLAN.md)
- E04：[最新进度记录](D:/Codex/Skillformer/aris-handoff/refine-logs/EXPERIMENT_TRACKER.md)
- E05：[已批准的G1决策](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/g1/G1_DECISION_APPROVAL_20261027_224952.json)
- E06：[B4与N汇总的确认](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/g1/G1_INTERPRETATION_CONFIRMATION_20261027_232937.json)
- E07：[已完成的时间线汇总](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/preflight/TIMELINE_FULL_STAGE_B_SUMMARY.md)
- E08：[run03角色分配说明](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/roles/role_allocation_run03/allocation.json)。本轮状态引用最新tracker对它的记载，不重新计算清单。
- E09：[新版历史排除账本](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/preflight/history_exposure_20261028_183320.json)。本轮状态引用最新tracker对它的记载，不重新计算清单。
- E10：[最新审计披露](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/run02/AUDIT_REPORT_20261028_214412_A6_decided.md)
- E11：[本次A6决定](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/AMENDMENT_DECISION_20261028_214412_A6_disclosure.json)
- E12：[旧资产静态检查](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/A4_OLD_ASSET_CHECK_20261028.md)
- E13：[G1校验器和工程待办记录](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/g1/g1_registration_and_validator_verification_20261027_232703.json)
- E14：[当前执行政策](D:/Codex/Skillformer/aris-handoff/config/execution_policy.json)
- E15：[旧G1缺口报告（历史）](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/g1/G1_READINESS_GAP_REPORT_20261027_211704.md)
- E16：[G1已批准方案与工程任务](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/g1/G1_DECISION_PROPOSAL.md)

两名同家族子代理分别核对登记项和最新进度，结论由主执行者合并；属于文档一致性核对，不是正式代码复审、G1 PASS或角色冻结验收。没有重新哈希/扫描任何源项目或数据。

旧报告的历史缺口与本报告矛盾时，以当前预注册、后续用户决定和最新tracker的明确完成记录为依据；不存在完成记录的项保留待核对，不从旧报告直接断言永久缺失。新信息只能通过未来获批的核对补充。本报告到此交用户审阅，**不执行任何后续步骤，角色仍不冻结**。
