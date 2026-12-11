2026-10-11 来源追查补充：三项完整历史来源仍未认证。按用户最新要求，取消带不确定性的development-only放行选项；不得forward/gain/headroom/训练，20个封存raw recordings完全不触碰。以 outputs/source_provenance_followup_v2/上游来源追查报告.md 与最新PROVENANCE_GATE.json为准。下文及上一阶段ZIP保留为历史快照。

本轮：数据清单、使用记录核验与普通数据扩量

目的：为fixed-budget downstream-conditioned agent selection准备按recording预先分池的数据。本轮下载/完整性已通过，上游完整来源认证尚未通过；没有forward、gain/headroom评估、selector/risk训练或GPU计算。不能把“新持有”写成“所有上游均未见”。

|位置|nuPlan DB分片|recordings|说明|
|---|---:|---:|---|
|旧服务器|1388|147|val1381分片/142 recordings；mini7分片/7 recordings，与val有2个recording重叠|
|新服务器扩量前|66|12|旧val分片的副本，不能算新数据|
|本机D盘|64|52|D:/Wayformer-Nuplan-dataset/nuplan-v1.1/mini|

去重后原始数据共184个recordings。原100、已评估20、旧D12、完整mini52历史范围及旧封存3的并集覆盖所有现有recordings；没有新的严格未使用recording。多数原始候选未forward并不意味着来源独立。

重要来源修正：1195-sample缓存来自42个recordings，但历史mini/VAE/z/训练开发排除协议覆盖52个。42缓存不是历史训练全清单；曾用42进行排除的声明过强。旧D12中3个recordings落在该52范围；最近64场景中61场景属于这3个recordings，只有3场景/3recordings不在已知mini范围内。因此64场景以及其中4个dangerous scenes/2episodes不可作为已认证完整前端隔离的独立确认/危险监督。个体训练泄漏没有被直接证明，预测数值不变；原始报告/zip保留，附加明确来源修正。原100与52列表无recording交集，但仍是反复开发数据，不是新的confirmation。

扩量名单在raw DB下载前冻结：

|官方nuPlan v1.1来源|普通开发recordings|封存测试recordings|
|---|---:|---:|
|boston|20|5|
|pittsburgh|20|5|
|singapore|20|5|
|vegas_1|20|5|

新增100个recordings，各下载1个SHA预选DB分片，来自100个不同vehicle-day。排除全部已知历史recording及同车同日；SHA选择不使用D、危险标签、future GT或model输出。四城市均衡是预定开发采样，不能称自然城市频率。新20个测试recordings只做字节级下载/CRC/SHA完整性校验，未SQLite查询、未预处理、未读取语义labels或forward；文件设为只读。旧3个封存recordings保持原样。

下载压缩payload 3.435GB，落盘数据库 5.868GB；按HTTP byte range取官方ZIP内已固定成员，未下载全部约258GB归档，也未下载sensor blobs。实际路径：/root/autodl-tmp/data_expansion_audit_v1/new_data/ordinary_development 与 sealed_confirmation。原有maps保持不变。

完成核验：100个文件CRC32与SHA256、来源object ETag、partition及code注册SHA、与已知来源的recording和vehicle-day去重、测试集只读权限通过。普通场景数量、native agent eligibility、headroom以及危险事件数量尚未计算；100 recordings不是100 scenes，也不是100危险events，不代表已经满足数据消融的功效门槛。

下一阶段应在ordinary development上另行冻结场景采样/模型接入与headroom审计协议；封存测试继续不参与方法、budget、threshold或stopping设计。此任务没有启动下一阶段。

本机常见目录与D盘inventory存在非数据相关依赖/回收站目录访问失败，完整记录保留；不能把这些访问失败当作全机完全无其他数据的证明。现有可访问nuPlan原始文件已纳入。

上游历史使用审计（100行详表：100_recordings_historical_usage.csv）：

|组件|查到的证据|新100 recordings的结论|
|---|---|---|
|SF直接backbone训练|冻结checkpoint实际SHA、内嵌训练合同、完成记录与数据清单相互绑定；33训练+9开发recordings|直接拟合/开发无交集；继承VAE/z历史仍未完整认证|
|WF backbone|本机与服务器checkpoint SHA一致；现存1195训练/265验证缓存token解析到43/42 recordings；与训练steps相符|现存缓存无交集，但未找到该checkpoint训练时缓存版本的完整绑定；历史未知|
|VAE/front-end、z统计|权重SHA一致；当前训练脚本、轨迹文件和mini52排除范围|已知mini范围无交集；完整历史源、CLI输入/缓存版本与权重绑定缺失|
|Motion donors|5个权重实际SHA及train scene/recording清单验证|直接拟合无交集；继承前端历史未知|
|A/B selectors|60个冻结权重实际SHA及80场景训练清单验证|直接拟合无交集；stopping/normalization沿用旧100协议；继承依赖历史未知|
|Risk|R0/R-sham/R1共90个outer训练元数据和权重SHA验证|train/validation限定旧100，无新100；继承依赖历史未知|

硬门槛：PROVENANCE_GATE.json保持CLOSED_PENDING_UPSTREAM_PROVENANCE。禁止新数据的scene eligibility、feature extraction、forward、gain/headroom、selector性能评估与risk训练。20个sealed confirmation不读取标签、不预处理、不做“好不好用”的检查。只有补齐checkpoint绑定的完整来源，或用户明确接受带来源不确定性的development-only用途后，才能另行讨论继续；后一种情况也不解除sealed confirmation。训练包split名称本身既不能证明这些模型见过，也不能证明没见过。

进一步澄清旧64场景修正：WF现存缓存与这64场景的tokens和recordings均无交集。因此61/64落在mini52排除范围，指完整VAE/z/前端来源尚未认证，不等于证明WF backbone训练见过61场景。原始数值保留；严格全链条未见数据的声明撤回。

尚需的具体证据：WF原训练cache版本/来源清单与checkpoint绑定；VAE训练及验证轨迹来源与权重绑定；z统计使用的轨迹来源/生成记录。未找到这些证据是unknown，不是已证实overlap，也不是clean。