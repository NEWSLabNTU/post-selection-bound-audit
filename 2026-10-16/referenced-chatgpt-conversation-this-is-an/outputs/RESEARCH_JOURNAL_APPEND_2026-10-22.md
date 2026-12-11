# 三十五、nuPlan 全量准备、实验协议冻结与缓存工程门禁（10/20–10/22）

## 1. 查新与研究方向收敛（10/20）

本轮围绕三个具体问题做了定向查新：事后 oracle agent-selection headroom 能否预测可执行策略的真实部署收益；输入 agent 扰动下的 Top-1 headroom 是否主要来自多模态分数/槽位排序变化；固定 K 下由截断外换入 agent 并核算时延或调用次数是否已有同设定工作。检索覆盖 2025–2026 年公开工作，重点为 2026 年 7 月以后；逐篇核对了 Super Agents、Selective Social-Interaction、RDAR、Snapshot、IMPACT、Rethinking Training & Inference、CausalAgents、You Mostly Walk Alone、Curb Your Attention 等工作的相关方法与实验。

查新结论：没有发现同时满足“跨模型比较 oracle 与兑现收益、统一核算成本”的完全重合工作，但 Super Agents 和 Selective Social-Interaction 已构成强部分重合，因此不能宣称首次比较 oracle 与可执行策略。宽泛的“重排会影响 Top-1”已有工作；尚未确认有人系统证明“输入 agent 扰动产生的 Top-1 收益主要由槽位排序变化贡献”。固定预算选择 agent、远邻选择与效率分析也已有前作；尚未发现完整相同的“冻结模型、固定 K、截断外一进一出、oracle/可执行策略配对并成本匹配”的审计。

研究定位因此收窄为：审计 oracle headroom 对预登记、只用历史信息的策略族收益是否具有预测效度，并同时报告机制和成本；贡献更接近新的问题定义、测量协议与部署审计框架，而不是新的因果理论或全新的学习范式。另对 response-aware selection 做了定向查新：广义的 agent importance、反事实删除、交互响应预测均非原创；可能的新意只在“冻结预测器下固定 K 边界 swap，以 factual/swapped 输出的有符号响应训练低成本选择器，再配对审计 oracle、兑现和成本”这一窄组合，仍须以后续实验证据支撑。

## 2. split_registration_v1/v2 与最终数据边界（10/20）

只读取 11 个 ZIP 的中央目录和既有名单，未解压、未打开 DB。v1 完成 1,649 个 recording、15,910 个 DB 分片的目录级身份登记；随后在查看任何模型结果前无条件采用 v2，不产生 v1 模型。v2 把旧开发 80 个 vehicle-day 及其同日 recording 整体并入训练侧，并从原确认侧按城市最大余数配额和 SHA256(vehicle_day)机械选出 40 个新开发日。

当前唯一有效边界：train_pool_v2 为 139 个 vehicle-day、564 个 recording、5,315 个 DB 分片、544,535,990,272 个未压缩字节；development_v2_full 为 40 日、146 个 recording、1,572 个分片、240,021,991,424 字节；development_v2_matched 为同 40 日各固定 1 个 recording，共 40 个；confirmation 为 243 日各 1 个 recording、2,430 个分片、414,119,731,200 字节；sealed20 为 20 日、20 个 recording，继续封存。

1,649 个 recording 已机械归入 7 个互斥类别并完全闭合：train 564、development matched 40、development 同日未选 106、confirmation selected 243、confirmation 同日未选 631、sealed selected 20、sealed 同日阻断 45。v1 原确认侧 283 日的 recording 选择已重新计算；移出 40 个开发日后，剩余 243 日与 v1 逐项一致，差异为 0。开发选择器在 full 口径按 vehicle-day 分组交叉拟合；matched 只从 full 的 OOF 结果中抽取固定 recording，用于方差/MDE 规划，不能另训练一套模型。

选择性解压白名单严格等于 train_pool_v2 与 development_v2_full 的并集：710 个 recording、179 个 vehicle-day、6,887 个 DB 成员，预计未压缩 784,557,981,696 字节。confirmation、sealed20 与其他同日 recording 均不在白名单。正式 split v2 登记 JSON 的 SHA256 为 3ae01ecfb11cc4bff439a86367d124633ac92f5b93203f2fc6ca9c51b9ee503b。

## 3. 选择性解压与工程验收（10/21）

11 个 nuPlan ZIP 和地图包已下载并完成完整性核验；11/11 ZIP 均通过对象字节数、远端/本地 multipart ETag、SHA256、中央目录 DB 成员数和 recording 数检查，没有 hard stop。随后只对上述 6,887 个白名单成员执行纯字节选择性解压；该阶段不把 DB 作为数据库打开，不执行 SQL，不读取标签，不转换、不训练。

执行器在 WSL 独立临时目录使用假字节 ZIP 做了 46/46 个合成故障与安全测试：覆盖全局门禁、白名单、路径逃逸、符号/硬链接、锁冲突、空间不足、CRC、断点恢复、no-clobber 发布、iowait 监控、输入哈希和失败交付。测试证明实现与边界一致，但不替代服务器真实 ZIP、挂载语义和 DB 内容验证。

## 4. 新发现的数据依赖结构

仅用 split CSV 中的 ID 元数据审计发现：confirmation 的 243 个 vehicle-day 只包含 27 个 veh-* 标识和 86 个日期；23 个车辆标识跨多日复用，62 个日期包含多个 vehicle-day。按“共享车辆标识或共享日期”连边后，243 日几乎形成 150、92、1 三个连通块。train 与 confirmation 共享 26 个车辆标识和 44 个日期；development 与 confirmation 共享全部 14 个开发车辆标识和 29 个日期。

veh-* 只是从 log 名提取的登记 token，不能据此证明跨日必为同一物理车辆；共享日期也不能证明路线相同。因此不能把 27 当作真实有效样本量，也不能把三个连通块直接当 cluster。但该结果足以否定“vehicle-day 名单互斥即证明 243 个单位近似独立”。数据切分仍能防止确认标签参与拟合，却不自动消除车辆/日期潜在相关。正式总体区间必须在看 confirmation 结果前冻结依赖处理与敏感性方案；若无法支持日级近似独立，则只报告点估计、范围和敏感性，不事后挑选有利分组。

## 5. 冻结实验协议的主要结构

主模型为 Wayformer 与 AutoBot，统一称代表性公开预测架构，不未经核对称 nuPlan SOTA。MTR 只有在 matched development 至少 15/40 日且至少 100 个窗口存在合法 swap，并另行冻结 CUDA 扩展和训练链后，才可提议进入扩展 family。非目标 agent 预算为 Wayformer K=31、AutoBot K=14。

主动作空间采用完整固定 K swap：每个窗口对原生 Top-K 内任一非目标槽位 o 和截断外任一合格 agent i 做原位一进一出，合法动作数 A=K×max(N−K,0)；N≤K 时强制弃权、收益记 0。未穷举全部合法动作不得称 exact full-outside swap oracle。候选只允许使用决策时历史可见信息，交换时须同步更新历史、类型、有效性、mask 和派生关系，未涉及字段必须逐元素保持不变。

主损失为 ego Top-1 ADE（+0.1 至 +3.0 秒的 30 个 10 Hz 时刻）。多模态机制按原始 query 槽位做恒等分解：动作收益 D=R_geom+R_switch；这只是给定槽位对应下的记账分解，不能单独证明因果机制。“模态重排”和“分数重排”不是两个独立现象。结果先在 recording 内平均，再在同 vehicle-day 的 recording 间平均，最后 vehicle-day 等权。

统计设计区分 A/B 两线：A 线在开发和确认内部按 vehicle-day 分组做 OOF 审计；B 线只在 development full 训练并锁定全部拟合组件，再到 confirmation 仅评估。1% ADE 保留为预登记实用幅度；兑现率门槛由同一 1% 幅度机械派生，不另设任意的 10%；Spearman 只作描述性，不设 0.20 通过线。确认性 B 线预定四个参数，使用城市分层、日级配对 studentized bootstrap，10,000 次、PCG64 seed 20261021，并以四个 98.75% 区间构成 Bonferroni 同时覆盖。该方法依赖近似独立和有限方差，真实依赖门仍未关闭。

选择器的主成本档每窗只能调用目标预测器一次；候选构造、辅助网络、selector 和一次目标前向均计入端到端时延。larger-K 基线从 K+4、K+8、K+16、2K 中选择不超过完整 signed-response 管线中位时延 110% 的最大可运行 K′。开发阶段冻结后，confirmation 不重新选择。

## 6. 缓存预算、步长勘误与可重建性

mini 实测显示缓存远大于原始 DB/ScenarioNet：Wayformer 约 1.513 MB/目标样本，AutoBot 约 0.685 MB/样本；相同场景会展开为大量目标样本。因此长期保留共享 ScenarioNet，但两模型 train H5 不默认同时长期保留。冻结预算为：train+development ScenarioNet ≤0.90 TB，未来 confirmation ScenarioNet ≤0.50 TB；Wayformer 活动 H5 ≤2.25 TB，AutoBot ≤1.10 TB；构建中及结束时 /mnt/disk1 至少保留 4.00 TB 空闲。一个模型完成训练、开发研究与复核后，只在向用户报告精确路径、大小、重建命令和 ETA，并获得逐项批准后，才可删除该模型 train H5。长期 ScenarioNet、development/confirmation 必需缓存、checkpoint、manifest、配置、环境与审计证据不得自动删除。被批准删除的 train H5 可以从 ScenarioNet 机械重建，但不是零成本。

协议曾同时出现“2 秒规则网格”和“从 {2,4,6,8,10,12,16,20} 秒按预算选共同步长”的歧义，已通过冻结勘误解决：2 秒只是最细母网格；每个候选步长必须从原始 recording 时间轴重新做相位映射、资格检查、去重和 cap，不能先把 2 秒名单封顶再抽稀。跨步长要求 cap 前 U_s⊆U_2，且相同 nominal anchor 的资格和 actual timestamp 映射一致；同时校验理论网格数量，不能只查 timestamp%stride=0。每个 vehicle-day 的 cap 验收固定为 N_after=min(N_before,500)，不是仅检查 N_after≤500。

科学步长只由冻结预算决定，实时共享盘空间不足只能 STOP/PAUSE，不能临场换成更粗 stride。若 pilot 外推判定某步长可行而全量实际超限，也只能停止并另立协议，不能现场改 stride。

## 7. 训练前准备、合成验证与 Gate F 停止（10/21–10/22）

打开 DB 前已按固定哈希生成 15-recording pilot：train 每个 split×city 层 2 个，共 10 个；development full 每层 1 个，共 5 个。pilot 身份固定，不允许遇到不兼容后临时换同层 recording。分层覆盖预检显示完整 train/development 和 pilot 都恰好覆盖相同的 10 个 split×city 层，H_full=H_pilot，通过。

本机已实现 7a 的 N、L=max(N−K,0)、A=K×L 计数工具和分层吞吐抽样；B 线日级聚合及城市分层 studentized bootstrap 候选实现通过单元检查。独立、有限方差、零效应的正式合成门运行 2,000 个外层、每次 10,000 次重抽，四结局 family false-positive rate=0.0305，低于预登记复核线 0.0646201915。该结果只验证实现未在该合成条件下暴露明显错误，不证明真实 confirmation 日独立。

10/22 对服务器实际 ScenarioNet/UniTraj writer、配置和 schema 做了只读 Gate F 审计，没有打开 DB、转换或启动 GPU。ScenarioNet 每个 scenario 写独立 pickle，同时累计可变 summary/mapping；场景长度、agent 数、地图和交通灯 payload 都可变，raw DB bytes 不能作为单一合理上界，也没有 recording 级原子发布或写入硬限额。Wayformer/AutoBot 共用 UniTraj BaseDataset writer；在 32 逻辑核服务器上默认生成 16 个持续增长的 worker H5，一个 H5 会聚合多个 scenario/recording，并另写全局 file_list.pkl。即使主要张量 padding 固定，HDF5 元数据、group/dataset、字符串和 worker 固定开销仍使 bytes/target_count 无法单独构成严格上界；原生 writer 也没有 recording 级隔离、manifest 有界 shard 或覆盖 flush/close 的硬限额。

因此 Gate F 正式结论为：ScenarioNet、Wayformer H5、AutoBot H5 均为 MULTICOMPONENT_REQUIRED + UNESTIMABLE_STOP。Gate S pilot 不得启动。当前停止不是模型或数据失败，而是现有 writer 无法满足已经冻结的预算可证明性和原子发布要求。

## 8. 下一步构想与当前停止点

当前最短垂直路径不是立即转换，而是另行设计并审计协议适配 writer，不改预测网络：ScenarioNet 使用 recording 专属 staging，并对场景 pickle、summary、mapping 提供 schema 可证明上界或底层写入硬限额；H5 改为 recording 专属、manifest 声明的有界 shard，固定每 shard 最大 target/group 数，并覆盖 write/flush/close 元数据；建立多组件计费表，使组件字节闭合到最终物理字节；冻结 Wayformer/AutoBot 正式配置；用 CPU 合成测试覆盖超限、零 target、部分失败、no-clobber、恢复与原子发布。

只有该设计再次通过 Gate F，才可由用户单独批准 15-recording pilot。pilot 之后按冻结规则机械选择共同 stride、完成 7a 计数、候选信息边界与训练配置，再顺序构建 Wayformer/AutoBot cache 和训练。训练必须在 GPU 无他人任务且另行授权时进行。development 与 7b 全部冻结、依赖结构问题得到预先处理后，才可申请一次性打开 confirmation；sealed20 继续关闭。
