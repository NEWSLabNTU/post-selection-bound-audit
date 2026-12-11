# 训练步长、Cap500与缓存预算勘误 v1（冻结版）

日期：2026-10-22（Asia/Shanghai）
状态：`APPROVED_AND_FROZEN_PRE_DB`。
批准时间：2026-10-22 10:34:21 +08:00。
批准结论：`APPROVE FOR FREEZE`。
来源候选SHA256：`d11eaf48f9970bf0fb9c77e2770c69187b9e77af192135cb269d507851faa3c1`。
父协议：`EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_2.md`，SHA256 `9e69eb484969e2f9bf224880da41befdcbb4d35f8c71eeacc8a0110b504c9583`。

本冻结版合并并取代下列审阅草案的规范内容；下列文件保留为推理和修订历史：

- `PROTOCOL_ERRATUM_STRIDE_REV2_DRAFT.md`，SHA256 `d6cef482ffb2f35bd1a83324370e870d5b2b60e70aea026018414502965f07fb`。
- `CAP500_EXACT_ACCEPTANCE_REV3_DRAFT.md`，SHA256 `e4b35637fa89297347fb2366197af07bb8aa0f27a08a36d50fbd3d17d2a1b7ce`。
- `BUDGET_EXTRAPOLATION_ALGORITHM_V1_DRAFT.md`，SHA256 `45ee9a47454fed5954cc157089b07391047e16c9ab093e781f3271816bb8a5e4`。
- `CACHE_COST_MODEL_AUDIT_SCHEMA_V1_DRAFT.md`，SHA256 `7e35e9c5a7faac29a7aa9198a6a944b578b4e90cff31f1432441dca4f9f90f50`。

本次批准只授权冻结协议文本，不授权打开DB、转换、构建缓存、训练或访问confirmation/sealed数据。下一步仅可在另行执行授权下进行pilot分层覆盖预检和Gate F只读writer/config/schema审计。父协议未被本文件明确替换的条款继续有效。

已知且接受的非blocker风险：15-recording observed-max可能在小样本层高估单位成本，导致选择比实际所需更粗的`s*`并牺牲训练数据效率。该风险不允许事后改步长；低估风险仍由可证明/可强制shard上界和全量写前停止规则约束。

## 1. 修改范围和解释

本勘误替换父协议中固定“2秒训练网格”与候选步长选择之间的冲突，补齐完整网格、跨步长映射一致性、Cap500精确验收和预算外推规则。数据切分、开发/确认15秒网格、模型范围、目标类型、动作空间、指标与统计规则不变。

每vehicle-day最多500个训练锚点继续保留。500是控制单日训练暴露和时间覆盖的工程采样上限，没有论文、学习曲线或既有实验能证明它是训练充分性的最优阈值。139个训练日对应最多69,500个物理锚点；每锚点的全部合格VEHICLE目标另计。模型强度仍由冻结的训练充分性及最低可用性证据判断，不能由Cap500本身推出。

## 2. 候选网格的完整定义

训练候选步长集合固定为：

`S = {2,4,6,8,10,12,16,20}` 秒。

2秒是最细候选，不是预先确定的正式步长。所有运算使用整数微秒，以Unix时间零点为统一相位。

对recording r，授权源ego观测时间戳的闭包络为`[L_r,R_r]`。空时间轴记为无候选，不用其他recording替补。对步长s令`h=s×1,000,000`：

- `j_min = ceil(L_r/h)`；
- `j_max = floor(R_r/h)`；
- `G_(r,s) = [j×h for j_min <= j <= j_max]`；
- 理论数量为`max(0,j_max-j_min+1)`。

边界恰好落在格点时包含该点。候选域先完整生成，历史/未来覆盖、缺帧和来源资格随后按冻结规则判定。完整性验收同时比较理论列表、数量、唯一性、首尾与相邻差值；`timestamp % h == 0`单独不能证明没有漏点。按连续片段优化生成时，必须证明其合格结果等价于完整包络基准，并保留每个被跳过格点的拒绝依据。

配置锁先冻结原生时间单位、采样间隔、历史/未来长度、缺帧规则及来源有效性。本勘误不从mini结果猜填这些值。若上述闭包络定义与实际可信时间域不兼容，停止并修订协议，不能由执行代码自行换端点。

## 3. 映射、资格和去重不依赖步长

单点函数定义为：

`E(recording_id, nominal_timestamp_us; source_hash, config_hash)`。

接口不能接收stride或依赖此前访问点的可变状态。它在冻结ego时间轴上选择最近观测，平局取较早；用整数条件`2×abs(delta_us) <= native_interval_us`核对半采样间隔容差。最近点不合格时拒绝该名义点，不能移动到另一个更远点。不得跨缺失时段、DB分片或场景片段拼接监督。

同一物理窗口的身份为`(recording_id, actual_anchor_timestamp_us)`。多个来源内容一致时按父协议全序选择规范来源；内容冲突停止。选择规范来源不能依赖stride或遍历顺序。每个名义点保存资格、原因、actual时间、偏差、来源及配置哈希；多个名义点映射到同一actual时间时保留别名关系，物理窗口只保留一次。

令`U_(r,s)`为合格映射并按物理身份去重后的集合。因为每个s是2秒的整数倍且相位相同，必须满足：

- `G_(r,s) subseteq G_(r,2)`；
- `U_(r,s) subseteq U_(r,2)`；
- 每个共同nominal键在s与2秒计算中的资格、拒绝原因、最近源时间、actual时间、偏差及规范来源逐字段相同。

只在`s_b`是`s_a`整数倍时要求`G_(r,s_b) subseteq G_(r,s_a)`及对应U集合关系。4秒与6秒等互不整除候选不要求彼此嵌套。

允许安全复用通过逐键验证的无状态单点映射缓存；禁止把已经Cap500的2秒清单作为其他候选输入。

## 4. Cap500精确验收

对训练vehicle-day d和候选s，合并d在冻结train_pool_v2中的全部recording。令`U_(d,s)`为这些recording在前述步骤后的物理锚点集合，`N_before=|U_(d,s)|`。按父协议键：

`(actual_anchor_timestamp_us, recording_id UTF-8 bytes, anchor_id UTF-8 bytes)`

严格排序为列表`L_(d,s)`。

- 若`N_before<=500`，期望列表`E_(d,s)=L_(d,s)`。
- 若`N_before>500`，对`i=0,...,499`取零起始索引：

`index_i = floor((2i+1)×N_before/1000)`，

期望列表由这些索引对应的元素组成。

实际输出`A_(d,s)`必须同时满足：

1. `N_after = min(N_before,500)`；
2. 身份唯一且属于`U_(d,s)`；
3. 规范排序后逐项等于`E_(d,s)`；
4. 每个候选、每个vehicle-day分别通过，不能只核对全池总数；
5. 保存输入/输出身份哈希及cap排除身份。

Cap500后的`A_(d,s)`不要求属于`A_(d,2)`，也不假设候选随步长增加而数量或字节单调。

为防错误的`N_before`自证正确，逐点账本还必须满足：

- `N_grid = N_rejected + N_eligible_nominal`；
- `N_eligible_nominal = N_before + N_duplicate_aliases`；
- `N_before = N_after + N_cap_excluded`。

账本必须支持从理论格点独立重建U和期望Cap列表。模型target过滤、H5写入失败或batch数不能作为本节的`N_after`。

## 5. Gate F：预算计费结构必须先审计

在查看本轮任何pilot输出字节前，分别审计ScenarioNet、Wayformer H5和AutoBot H5的实际writer代码、配置与文件格式，并冻结审计文件及SHA256。审计至少覆盖：固定文件/容器/索引开销、per-recording/file/shard开销、per-anchor数据、per-target数据、可变长度逻辑payload、dtype/shape/padding/chunk/压缩、零样本行为、字节归属，以及每项全量计费量能否在预算决策前精确取得。

审计结论只能是：

- `SINGLE_UNIT_APPROVED`：单一计费量有代码/格式依据，固定开销已单列或有冻结上界；
- `MULTICOMPONENT_REQUIRED`：预先冻结组件，例如`artifact/file + anchor + target + logical_payload_bytes`；
- `UNESTIMABLE_STOP`：存在无法归属或无法预先精确计数的实质组件。

只有证明“每target固定schema、无未计费per-anchor数据、固定文件开销已单列/上界化、可变数组固定化或另计、压缩与分片不引入未计费变化”时，H5才允许使用`bytes/target_count`。ScenarioNet的`bytes/raw_DB_bytes`也只是通过同类审计后才能使用的特例。

对冻结组件c、预算层h，完整数据的精确计费量记为`X_(h,c)`，pilot的同层计费量和可归属字节记为`x_(r,c), b_(r,c)`。若`X_(h,c)>0`但没有同一层正计费pilot，或字节无法归属，立即`UNESTIMABLE_STOP`。**删除全部跨层借率与`GLOBAL_MAX_FALLBACK`。**

只有在pilot前从代码与配置证明某组件的生成规则与split/city无关，才可预先把该组件定义到更粗冻结层；不得看过pilot结果后合并层。

## 6. 两道预算门的固定顺序

固定15-recording pilot名单不变，SHA256：`01aa312ee62441249b93f7c915db050c8803ae71f216bab4cc3c4465ebe3b645`。预算层固定为`(research_split, city)`；train和development不合并，城市/状态为Boston、Las Vegas、Pittsburgh、Singapore、未认证。

在任何转换前，先从冻结的train/development登记表机械生成全量存在层集合`H_full`，再从固定15-recording manifest生成`H_pilot`。必须满足`H_full = H_pilot`并保存逐层recording数、差集、输入哈希与检查结果；缺任一层立即`PILOT_LAYER_COVERAGE_STOP`，不得启动ScenarioNet pilot。Gate F若为某组件预先定义了更粗合法层，仍须在该writer pilot前按组件重跑覆盖检查；Gate C之后、Gate H之前须用精确正计费量再次确认每个`X_(m,h,c)>0`的层/组件有正计费pilot候选，否则在写H5 pilot前`UNESTIMABLE_STOP`。

### 6.1 Gate S：ScenarioNet

固定15个recording逐个隔离转换。记录raw DB字节、最终ScenarioNet字节、文件/场景数、临时峰值、耗时与兼容性。若字节不能按recording归属，先修订测量接口。

仅当Gate F批准raw DB bytes为单一计费量时，对预算层h定义：

`q_SN(h)=max_pilot(scenario_bytes_r/raw_db_bytes_r)`。

令`D_h`为split v2登记中该层全部raw DB字节：

`Bhat_SN=sum_h ceil(D_h×q_SN(h))`。

若Gate F要求多组件，则对每层/组件使用：

`q_SN(h,c)=max_pilot(b_(r,c)/x_(r,c))`；

`Bhat_SN=sum_(h,c) ceil(X_(h,c)×q_SN(h,c))`。

唯一决策值称为“逐层逐组件观测最大经验压力估计（observed-max stress estimate）”；它不是总体数学上界。ratio-of-totals和均值只作描述。某层/组件缺有效样本、转换不完整或不兼容时为`UNESTIMABLE_STOP`，不从别层借率或换recording。

`Bhat_SN<=900,000,000,000`才可申请完整train+development ScenarioNet构建授权。预测超限为`SCENARIONET_PREDICTED_BUDGET_STOP`。实际构建执行第9节写前门禁；预算超限为`SCENARIONET_ACTUAL_BUDGET_STOP`。恰好等于上限仍通过。改变H5 stride不能解决ScenarioNet超限。

### 6.2 Gate C：完整共享层上的全量普查

完整ScenarioNet实际通过后，扫描全部564个训练recording和146个development full recording，不构建正式模型H5、不运行模型前向。

对全部训练候选执行第2–4节，得到精确Cap500清单；development执行固定15秒、每recording最多20个锚点。用冻结的非前向target资格逻辑，对Wayformer和AutoBot分别计算每recording的精确目标样本数`T_m(r,s)`。两个模型共享原始锚点manifest，target过滤差异另记。

若精确target身份只能通过正式H5构建或GPU前向才能确定，Gate C停止并修订接口；不得用raw字节、recording时长或mini均值代替。

### 6.3 Gate H：H5字节率

对固定15个recording，严格使用Gate C在完整vehicle-day中选中的锚点身份，构建各候选的隔离pilot H5；development固定15秒版本只需一份。未被整日Cap500选中的pilot锚点不能加回。

对模型m、pilot recording r、口径k记录最终字节、Gate F冻结的各组件计费量及可归属字节、目标数、anchor数、文件/shard数、逻辑payload字节、临时峰值与耗时。目标身份和计数须与Gate C一致。

不得用`max(target_count,1)`模糊吸收固定开销；固定文件/容器开销须单列为artifact/file组件，除非Gate F已有另一种代码可证的冻结上界。

对层h、组件c定义：

`q_H5(m,h,c)=max_pilot_all_strides_and_dev(b_(mrkc)/x_(mrkc))`。

最大值跨全部候选与固定development，故所有候选共享同一套分层、分组件压力率。若`X_(m,h,c)>0`却无同层可计费pilot、目标计数不一致、字节不可归属或构建不完整，该模型全部候选为`UNESTIMABLE_STOP`；不从其他层借率。

## 7. s*的唯一选择公式

Gate C和Gate F给出每个完整recording、组件的精确计费量`X_m(r,s,c)`；训练部分依候选s，development固定15秒。令`h(r)`为预算层：

`Bhat_m(s)=sum_(r,c) ceil(X_m(r,s,c)×q_H5(m,h(r),c))`。

模型H5固定预算为：

- Wayformer train+development：2,250,000,000,000字节；
- AutoBot train+development：1,100,000,000,000字节。

唯一正式步长为：

`s*=min{s in S: Bhat_W(s)<=2.25e12 and Bhat_A(s)<=1.10e12}`。

必须按数值升序计算并保存全部候选，不二分查找、不假设单调。无候选通过为`NO_STRIDE_FITS_STOP`。两个模型使用同一个冻结原始锚点manifest；不能为某模型单独稀疏。

每个候选保存网格、资格、去重、逐日cap、目标数、各组件计费量、描述估计、决策压力估计、层/组件贡献及SHA256。选择公式不接收实时df、模型收益、训练稳定性或另一个模型已经观察到的全量压缩率。

## 8. 固定预算和实时空间分离

科学步长只由第5–7节固定数据预算与外推算法决定。实时共享盘空闲量不改变`s*`。

每个运行阶段另建峰值账本，计入原ZIP、解压DB、ScenarioNet、保留dev缓存、当前H5、临时文件、checkpoint、动作标签和日志；已经反映在df中的文件不得重复扣除。启动和运行中必须确保完成剩余计划峰值后仍保留4,000,000,000,000字节。

- 固定数据预算仍满足、实时余量不足：`SPACE_PAUSE`；空间恢复后继续同一`s*`。
- 不能因他人使用共享盘而换stride、删样本或改manifest。

## 9. 原子发布单元与写入前门禁

下列单位写死：

- **预算预检原子**：一个由manifest声明、具有可证明或可强制冻结字节上界的shard/file；只属于一个recording，禁止跨recording共享。
- **暂存单元**：当前recording专属staging目录/组中的全部未发布shard/file。
- **提交/发布原子**：一个完整recording的全部产物；精确复核后用同文件系统、no-clobber原子重命名发布。部分recording不计为完成。

若格式天然是一recording一文件，则`shard=file=recording`。`frozen_upper_bound(next_shard)`只允许来自以下二者之一：

1. `SCHEMA_PROOF`：由冻结schema、最大元素数、dtype、固定padding、容器/索引上界及压缩最坏情况逐项推导的数学上界；保存推导、代码位置、配置和SHA256。
2. `WRITER_HARD_LIMIT`：writer/受限输出容器在任何文件extent增长或低层写入发生前检查剩余额度，并拒绝会跨界的写请求；还必须预留并约束buffer flush、文件close时的索引/元数据及文件系统分配粒度。硬限额须同时覆盖数据预算采用的文件长度口径与空间门采用的实际分配口径，计入staging与峰值账本，并由越界/flush/close对抗测试及代码SHA256证明。

pilot观测最大值、均值、分位数、经验压缩率或“通常shard大小”均不是上界。若两种机制均不存在，或压缩/元数据最坏情况未被覆盖，立即`UNESTIMABLE_STOP`，不得创建该shard。若使用硬限额，其整个限额在写前预算式中计费；不能等写到上限后再检查。

若writer会无界追加、下一shard无合格冻结上界或必须跨recording共享，pilot前即`UNESTIMABLE_STOP`，除非先冻结合格分片布局。

在创建、打开或写入每个新shard之前，必须同时验证：

`published_bytes + current_recording_staged_bytes + frozen_upper_bound(next_shard) <= fixed_data_budget`；

以及按阶段峰值账本计算的4 TB实时空间保留。前者失败为`BUDGET_BREACH_STOP`，后者失败为`SPACE_PAUSE`，均发生在任何新字节写入前。若实际大小仍超过冻结上界，说明已冻结的证明或硬限额未真正实现，立即`IMPLEMENTATION_MISMATCH_STOP`；但该事后检查只用于发现实现违约，不能替代写前防穿透机制。

recording全部产物完成后，发布前再按实际暂存总字节验证：

`published_bytes + staged_recording_actual_bytes <= fixed_data_budget`。

通过后才原子发布；失败保留暂存证据，不记为已发布。分片上界、暂存峰值及剩余阶段峰值都必须在pilot前由配置锁给出，不能按本次压缩结果临时缩小。

## 10. 全量H5构建和失败规则

每个模型按父协议顺序生命周期构建。执行第9节写前门禁；每发布一个完整recording，核对累计实际字节，并用剩余精确组件计费量和冻结率更新压力估计。该检查只决定继续或停止。

- 第9节任一shard写前或recording发布前预算式不成立：`H5_ACTUAL_BUDGET_STOP`，保留证据并另立协议；不得现场改用下一个stride。
- 身份、目标计数、writer行为、文件归属或hash与冻结输入不一致：`IMPLEMENTATION_MISMATCH_STOP`。
- 实时空间不足：`SPACE_PAUSE`。
- 不自动删除文件，不遗漏尾部recording，不以模型特定抽稀凑预算。

若一个模型已训练，另一模型随后预算失败并导致未来协议改变锚点，旧模型不得冒充使用新共同数据；新版本须明确是否重建缓存及重训。

## 11. 审计输出

至少生成：

- pilot输入与所有代码/config/environment哈希；
- pilot分层覆盖预检及差集；Gate F格式/成本结构证据、计费组件、分片上界证明/硬限额证据与状态；
- ScenarioNet逐recording实测、层/组件观测最大经验压力率、点估计和Gate S结论；
- 全量G/E/U/A逐点账本、每日Cap500验收、原始锚点manifest；
- 两模型逐target身份与每recording逐组件计费量；
- H5 pilot逐recording/候选实测、层/组件观测最大经验压力率与缺层停止记录；
- 全候选预算表、唯一`s*`决策记录、阶段峰值账本；
- 所有停止/暂停事件及现有文件清单；
- SHA256总清单。

所有外推、计数和选择使用冻结参考实现或经逐项等价验证的执行实现。合成测试只验证逻辑，不替代真实转换器验收。

## 12. 冻结状态和执行边界

本文件已由获批候选复制生成；内容完整性由同目录`.sha256`侧车和`SHA256SUMS.txt`确认。以后任何科学规则、预算、分层、组件、步长候选或停止条件的修改必须新建版本，不得覆盖本文件。执行提示词、配置锁输入契约和7a输入契约必须引用本冻结文件及其SHA256。

协议冻结本身不自动运行服务器任务。实际顺序为：pilot分层覆盖预检 → Gate F配置/格式/计费结构/分片上界审计 → 单独授权Gate S pilot → 审核Gate S结果并授权完整ScenarioNet → Gate C全量普查 → Gate H层/组件正计费覆盖预检 → Gate H pilot与s*冻结 → 单独授权全量H5构建。confirmation和sealed20继续关闭。

