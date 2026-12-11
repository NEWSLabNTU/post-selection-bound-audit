# 2026-10-21 更新：split v2、依赖结构、缓存协议与当前阶段

说明：本节是对 10/16–10/20 既有台账的增量更新。原有 nuPlan 全量目录、11 个 ZIP 的逐对象哈希、AV2/WOMD 调查、mini 转换和缓存实测继续保留；下面明确哪些旧结论已被 v2 取代。冻结名单始终以本地文件及 SHA256 为准。

## 一、旧数据计划已由 split_registration_v2 取代

旧文中“历史 184 仅作排除、开发 80 保持原样、283 天仍待划分、第二阶段确认来源未定”的规划不再是当前执行边界。现在唯一有效的数据边界是 `split_registration_v2`：

| 集合 | vehicle-day | recording | DB 分片 | DB 未压缩字节 | 用途 |
|---|---:|---:|---:|---:|---|
| train_pool_v2 | 139 | 564 | 5,315 | 544,535,990,272 | 模型训练；这些天的全部 recording |
| development_v2_full | 40 | 146 | 1,572 | 240,021,991,424 | 调参、流程、按 vehicle-day 交叉拟合 |
| development_v2_matched | 40 | 40 | 469 | 75,369,410,560 | 从 full OOF 中每天固定 1 个 recording，用于方差/MDE 规划 |
| confirmation | 243 | 243 | 2,430 | 414,119,731,200 | 7b 全部冻结后的一次性确认研究 |
| sealed20 | 20 | 20 | 158 | 11,494,260,736 | 继续封存 |

关键门禁：

* 1,649 个 recording 已机械归入 7 个互斥类别，合计闭合；train/development/confirmation/sealed 在 vehicle-day 层面两两不交。
* v1 原确认侧 283 天的 recording 哈希选择已全部重算；移出 40 个开发日后，剩余 243 天与 v1 逐项相同，差异 0。
* development full 同一天的全部 recording 必须位于同一折；matched 只能从 full 的 OOF 结果截取，不能另建一套模型或折。
* 当前选择性解压白名单严格等于 `train_pool_v2 ∪ development_v2_full`：710 个 recording、179 个 vehicle-day、6,887 个 DB 成员，预计未压缩 784,557,981,696 字节。confirmation、sealed20 及其他 recording 均不在白名单。
* 正式登记：`D:\Codex\NewsLab RTX5090\数据集\split_registration_v2\split_registration_v2.json`，SHA256 `3ae01ecfb11cc4bff439a86367d124633ac92f5b93203f2fc6ca9c51b9ee503b`。

## 二、新发现：vehicle-day 互斥不等于 243 个独立统计单位

本轮只读取 split CSV 的 ID 元数据，没有打开任何 DB：

* confirmation 243 天只有 27 个 `veh-*` 车辆编号标识和 86 个日期；23 个车辆标识跨多日复用，单个标识最多覆盖 27 天；62 个日期含多个 vehicle-day，单日最多 7 个。
* 按“共享车辆编号标识或共享日期”连边，243 天形成 150、92、1 三个连通块。
* train 为 139 天、28 个车辆标识、60 个日期；development full 为 40 天、14 个车辆标识、34 个日期。
* train 与 confirmation 共享 26 个车辆标识和 44 个日期；development 与 confirmation 共享全部 14 个开发车辆标识和 29 个日期。

解释限制：`veh-*` 是从日志名提取的登记 token，仅凭 token 不能证明跨日一定是同一物理车辆，也不能从共同日期证明路线相同，所以 27 不能直接当“真实有效样本量”。但是这些结果足以否定“vehicle-day 名单互斥已经证明 243 天独立”。B 线能隔离确认标签参与拟合，却不会自动消除车辆/日期层面的潜在相关。

后续必须在查看 confirmation 结果前冻结处理方式：先在允许的开发数据上诊断车辆标识/日期依赖，并预注册敏感性；如果无法合理支持日级近似独立，正式总体置信区间门保持关闭，只报告点估计、范围和敏感性，不能在确认结果出来后挑有利的分组方法。也不能直接把三个连通块当 cluster，因为 3 个 cluster 不足以支持常规 cluster 推断。

## 三、选择性解压的当前边界

* 11 个 nuPlan DB ZIP 与地图包的下载和完整性校验已经完成；11/11 ZIP 通过字节数、远端/本地 multipart ETag、SHA256、中央目录 DB 成员数和 recording 数，0 个 hard stop。此前台账中的逐对象表继续有效。
* 服务器现在只执行上述 6,887 个 train/development DB 成员的纯字节选择性解压。该阶段可以检查 ZIP/目标字节和 CRC，但不能把 DB 作为数据库打开，不能执行 SQL、读取标签、转换或训练。
* 当前解压完成并不自动授权下一阶段。必须先验收解压报告，再冻结实际配置和时间定义，另行批准转换 pilot。

## 四、转换/cache pilot 名单已在打开 DB 前生成

机械规则：

* `train_pool_v2`：每个登记城市/状态层按 `SHA256("cache-pilot-v1|" + recording_id)` 升序取 2 个，共 10 个。
* `development_v2_full`：每层按 `SHA256("cache-pilot-dev-v1|" + recording_id)` 升序取 1 个，共 5 个。
* 总计 15 个 recording；test 来源保持“未认证”层，不能猜成具体城市。
* 该名单只固定 pilot 身份，不授权打开 DB。遇到缺字段、地图缺失或系统性 schema 不兼容应停止报告，不能临时换同层另一个 recording。

正式 pilot 只测 schema/时间覆盖、ScenarioNet 场景与锚点、样本数、字节和吞吐；不训练、不看预测收益。pilot 不足以保证全量上界，因此全量构建仍需实时硬预算。

## 五、缓存硬预算与生命周期

* 长期共享 ScenarioNet：train+development ≤0.90 TB；未来 confirmation ≤0.50 TB；长期合计 ≤1.40 TB。
* 当前活动 H5：Wayformer train+development ≤2.25 TB；AutoBot ≤1.10 TB；构建中和结束时 `/mnt/disk1` 至少保留 4.00 TB 空闲。
* 两模型 train H5 不默认同时长期保留。固定流程是：构建一个模型 cache → 训练/冻结 checkpoint → 完成 development 研究和复核 → 长期保留 dev/审计 cache、checkpoint、恢复状态、manifest、配置、commit、环境、日志和哈希 → 用户看到精确路径、大小、重建命令和 ETA 后逐项批准，才可删除该模型 train H5 → 再构建下一模型。
* 经批准删除的 train H5 可以从长期保留的 ScenarioNet 层机械重建，但不是零成本；mini 先验为每模型约 1–3 天，最终必须由 pilot 实测。
* 不能用“一轮做完就自动清缓存”的方式运行，也不能删除 ScenarioNet、development/confirmation 必需缓存或不可重建证据。

mini 工程实测仍是缓存风险的直接依据：Wayformer train+val 54,601,312,325 字节，AutoBot train+val 24,720,018,809 字节；同一批场景被展开为 train 31,027、val 5,052 个目标样本。Wayformer 平均约 1.513 MB/样本，AutoBot 约 0.685 MB/样本。正式缓存不能按 DB 或 ScenarioNet 字节做简单一比一估算。

## 六、研究输入和 7a 计数边界

* 主模型为 Wayformer 和 AutoBot；统一称“代表性公开预测架构”，不在未核对公开基准时称 nuPlan SOTA。
* 非目标 agent 上限：Wayformer `K=31`，AutoBot `K=14`。
* 完整单次 swap 动作数固定为 `A=K×max(N−K,0)`；`N<=K` 时没有合法 swap。exact full-outside oracle 必须穷举全部合法动作，不完整枚举不得使用 exact 名称。
* 主损失是 ego Top-1 ADE，统一评分 +0.1 至 +3.0 秒的 30 个 10 Hz 时刻。
* 机制分解是同一原始 query 槽位几何项 + Top-1 槽位切换项；“模态重排”和“分数重排”不是两个独立现象。
* 7a 只做数据侧 N/L/A、合法窗口/recording/day、动作量和分层吞吐样本，不加载 checkpoint、不做前向。MTR 仍需 matched development 至少 15/40 天且至少 100 个窗口有合法 swap，并另行冻结 CUDA/训练链，才可提议进入后续确认 family。

## 七、新发现的协议窄冲突：2 秒与步长网格

协议 v1.2 一处把训练候选锚点写成“2 秒规则网格”，另一处规定从 `{2,4,6,8,10,12,16,20}` 秒中按缓存预算机械选择最终共同步长。如果不澄清，500 锚点/vehicle-day 上限和缓存预算会因执行顺序得到不同结果。

建议的最小勘误：2 秒只是最细母网格；每个候选步长都从原始 recording 时间轴重新执行相位映射、资格检查、去重和 500/日上限，不能先把 2 秒清单封顶再二次抽稀。由预算规则选出的第一个可行值才是正式共同步长。该勘误必须在任何 DB 语义读取/转换 pilot 前冻结，不能交给执行方临场解释。

## 八、STAT-SPEC 当前状态

* 已实现 B 线的“窗口→recording→vehicle-day”等权聚合、三种子损失平均、四个 family 位置、城市分层 vehicle-day studentized bootstrap 候选代码；9 项单元检查通过。
* 已实现 7a 的 `N/L/A` 计数和四层吞吐样本选择；3 项单元检查通过。
* 正式规模合成验证要求每个情景 2,000 个外层、每次 10,000 个内层重抽。独立有限方差零效应的 family false-positive 复核线固定为 0.0646201915；依赖情景是失败压力，不要求日级方法神奇保持名义覆盖。
* 独立有限方差零效应的正式基线已完成：2,000 个外层模拟、每次 10,000 次重抽，四结局 family false-positive rate 为 0.0305（Monte Carlo SE 0.00385），低于预注册复核线 0.0646201915；四个结局在全部 2,000 次外层中均可用。对应 bootstrap 索引 SHA256 为 `9161af3c87954a6b477de3df54f853ae1a08bcf4f027dae50210f45657074e70`。
* 该结果只说明实现在“独立、有限方差、零效应”合成条件下未暴露明显错误，不能证明真实 243 天独立，也不放行真实总体置信区间。真实车辆/日期依赖门仍保持关闭。

## 九、下一条垂直路径

1. 完成并验收当前纯字节解压，不追加 DB 语义工作。
2. 冻结只解决“2 秒母网格/最终共同步长”的窄勘误。
3. 只读核对服务器实际 UniTraj/ScenarioNet commit、patch、YAML、历史/未来长度、采样频率、缺帧规则与时间映射，形成配置锁。
4. 单独批准 15-recording pilot，实测 ScenarioNet/H5 规模和吞吐；不训练、不看收益。
5. 机械选择共同训练步长，完成 7a、候选历史信息审计和 STAT-SPEC。
6. 顺序构建 Wayformer/AutoBot cache 和训练；训练前仍需确认 GPU 无他人任务。完成 development 与 STAT-DATA 后，才可申请一次性打开 confirmation；sealed20 继续关闭。

## 十、证据位置

* split v2：`D:\Codex\NewsLab RTX5090\数据集\split_registration_v2\`
* 冻结协议：`D:\Codex\NewsLab RTX5090\冻结实验协议与数据边界\`
* nuPlan 下载报告：`D:\Codex\2026-10-16\referenced-chatgpt-conversation-this-is-an\outputs\nuplan_download_result\NUPLAN_DOWNLOAD_2026-10-16.md`
* mini/S2B 工程报告：`D:\RTX5090\S2B_logs\S2B_MINI_PIPELINE_2026-10-17.md`
* 本轮正式归档目录：`D:\Codex\NewsLab RTX5090\数据集\pretraining_readiness_2026-10-21\`；完整文件清单和哈希见该目录的 `MANIFEST.json` 与 `SHA256SUMS.txt`。
