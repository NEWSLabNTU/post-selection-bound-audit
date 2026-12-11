# 缓存预算外推算法 v1（待审）

日期：2026-10-22（Asia/Shanghai）
状态：`DRAFT_FOR_USER_REVIEW`；不授权读取DB、转换、构建全量缓存或训练。
绑定父协议：`EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_2.md`，SHA256 `9e69eb484969e2f9bf224880da41befdcbb4d35f8c71eeacc8a0110b504c9583`。
绑定步长修订草案：`PROTOCOL_ERRATUM_STRIDE_REV2_DRAFT.md`。
绑定Cap500补充草案：`CAP500_EXACT_ACCEPTANCE_REV3_DRAFT.md`。

## 1. 结论与设计选择

固定15-recording转换pilot不能直接估计整vehicle-day执行Cap500后的总锚点：训练pilot的10个recording中9个只覆盖所在vehicle-day的一部分。本算法不再从局部recording推测整日封顶，而采用两道门：

1. 15-recording pilot标定ScenarioNet体量；通过固定0.90 TB门后才构建完整train+development共享ScenarioNet。
2. 在完整共享ScenarioNet上对全部564个训练recording和146个开发recording做只读锚点/目标普查，精确形成每个候选步长的Cap500后计数；15-recording pilot随后只标定H5每个目标样本连同文件开销的经验字节率。

这个顺序使步长选择使用精确全量锚点和目标数，抽样误差只保留在“计费量对应多少物理字节”。决策值使用pilot内的`observed-max stress estimate（观测最大经验压力估计）`，不使用事后挑选的点估计或置信区间。该估计不是总体数学上界，因此全量构建仍有固定硬停止规则。

## 2. 不可变输入

冻结前记录路径和SHA256：

- `train_pool_v2_recordings.csv`：564 recording、139 vehicle-day、544,535,990,272 raw DB bytes。
- `development_v2_full_recordings.csv`：146 recording、40 vehicle-day、240,021,991,424 raw DB bytes。
- `cache_conversion_pilot_manifest.csv`：固定15个recording，不临时换样本。
- 城市/状态层固定为 `{boston, las_vegas, pittsburgh, singapore, 未认证}`；预算层为 `(research_split, city)`，train和development不合并。
- 候选步长为 `{2,4,6,8,10,12,16,20}` 秒；开发始终为15秒、每recording最多20个锚点。
- Wayformer和AutoBot的已解析配置、转换代码、缓存代码、环境lock及哈希。任何影响字段形状、dtype、压缩、分片或过滤的改动使pilot失效。
- 在任何pilot产物生成前冻结的缓存成本结构审计、计费组件、输出分片规则及其SHA256。不得看过pilot字节后再选择更有利的分母或合并层。

所有字节均用十进制整数。全部公式使用整数或有理数，最终向上取整；不得用二进制TB与十进制预算混算。

在任何转换前，从冻结登记表生成完整预算层集合`H_full`，从固定15-recording manifest生成`H_pilot`。必须机械验证`H_full = H_pilot`，保存各层recording数、差集和输入SHA256；缺层即`PILOT_LAYER_COVERAGE_STOP`，不启动pilot。若Gate F预先合法地改变某组件分层，须在对应writer pilot前按组件重跑覆盖检查；Gate H还须在Gate C精确计数后检查所有正计费层/组件均有正计费pilot候选。

## 3. Gate F：缓存格式与计费结构硬审计

本门必须在查看本轮pilot输出字节之前完成。分别审计ScenarioNet writer以及Wayformer、AutoBot H5 writer的实际代码、配置和格式，至少记录：

1. 每个最终文件/容器的固定头、索引、元数据和关闭时开销；
2. 只随recording、文件或shard数量变化的固定开销；
3. 随anchor数量变化、但不随target数量变化的数据；
4. 随target数量变化的数据；
5. 可变长度数组、字符串、地图/agent数量等逻辑payload；
6. dtype、shape、padding、chunk、压缩算法及压缩是否跨样本/文件共享；
7. 零anchor/零target时是否建文件；
8. 每个组件的字节能否在pilot中独立归属，以及其全量计费量能否在预算决策前精确得到。

审计结论只允许三种：

- `SINGLE_UNIT_APPROVED`：证明一个单一计费量足以覆盖结构，且固定开销已单列或有冻结上界；
- `MULTICOMPONENT_REQUIRED`：冻结组件集合，例如`artifact/file + anchor + target + logical_payload_bytes`；
- `UNESTIMABLE_STOP`：存在无法归属的共享开销、无法预先计数的可变组件，或压缩行为使当前模型无法形成可审计压力估计。

只有同时证明以下条件时，H5才可退化为`bytes/target_count`单组件模型：每个target对应固定schema；不存在未计费的per-anchor数据；文件/容器固定开销已单列或有冻结上界；可变数组已固定padding或其逻辑payload另行计费；压缩/分片不引入未计费的结构变化。ScenarioNet的`bytes/raw_DB_bytes`同样只是待审计的单组件特例，不是默认事实。

对冻结组件c、预算层h，令全量精确计费量为`X_(h,c)`。pilot记录必须给出同层、同组件的计费量`x_(r,c)`和可归属物理字节`b_(r,c)`。若`X_(h,c)>0`却没有同层正计费pilot，或字节不能归属，则为`UNESTIMABLE_STOP`。**不得从其他split/city借率。**

若格式审计在看pilot前从代码和配置证明某组件的生成规则与split/city无关，可以在本门中预先把该组件改为更粗的冻结层；必须写明证明、规则和哈希。不得在pilot结果出现后临时合并层。

## 4. Gate S：ScenarioNet层

### 4.1 pilot实测

对固定15个recording逐个隔离转换，记录：raw DB bytes、ScenarioNet最终发布字节、临时峰值、场景数、文件数、转换耗时以及兼容性结果。不得把多个recording共用文件的总字节任意分摊；若转换器无法隔离归属，先修订测量接口。

若Gate F批准`raw_DB_bytes`为ScenarioNet的单一计费量，对每个预算层h，pilot记录集合为P_h，定义观测最大经验压力率：

`q_SN(h) = max_{r in P_h}(scenario_bytes_r / raw_db_bytes_r)`。

若Gate F要求多组件，则以下各式以第3节通式替换：

`q_SN(h,c)=max_{r in P_h, x_(r,c)>0}(b_(r,c)/x_(r,c))`；

`Bhat_SN=sum_(h,c) ceil(X_(h,c)×q_SN(h,c))`。

若某层/组件缺有效pilot、转换不完整、缺字段或地图不兼容，Gate S为`UNESTIMABLE_STOP`。不从其他城市借率，也不换recording。

### 4.2 决策估计与门限

在单组件获批时，令D_h为登记CSV中该层全部raw DB bytes：

`Bhat_SN = sum_h ceil(D_h * q_SN(h))`。

同时报告按层ratio-of-totals点估计，但它不参与通过判定。唯一决策值为上述逐层逐组件观测最大经验压力估计。

- `Bhat_SN <= 900,000,000,000`：Gate S预测通过，可另行授权完整train+development ScenarioNet构建。
- 超过：`SCENARIONET_PREDICTED_BUDGET_STOP`，不能靠增大H5训练步长解决。

完整构建执行第8节的shard写入前检查与recording发布前复核；超过900,000,000,000时执行`SCENARIONET_ACTUAL_BUDGET_STOP`。恰好等于上限仍通过。实时空间不足另记`SPACE_PAUSE`，不修改预算或科学规则。

## 5. Gate C：全量锚点与目标普查

Gate S实际完成并通过后，扫描完整train+development ScenarioNet，不构建正式模型H5、不运行模型前向。该扫描是全量计数，不是抽样外推。

对每个训练候选s：

1. 按rev2生成完整名义网格、映射、资格记录和物理窗口去重。
2. 在每个完整vehicle-day的全部登记recording上执行Cap500。
3. 验证`N_after=min(N_before,500)`及精确身份列表。
4. 对Wayformer、AutoBot分别运行冻结的非前向目标资格/`trajectory_filter`计数逻辑，记录每个recording、vehicle-day、预算层的目标样本数`T_m(r,s)`。

development只计算冻结15秒/20锚点规则，得到`T_m(r,dev15)`，并加入每个候选的train+development总数。若目标资格只能通过构建H5或GPU前向确定，Gate C停止，先修订接口；不得以raw字节或mini均值代替精确目标数。

普查须保存逐点账本、Cap500前后manifest、每模型目标身份manifest及SHA256。Wayformer和AutoBot的原始锚点manifest相同；目标过滤差异另表登记。

## 6. Gate H：模型H5字节率标定

### 6.1 pilot构建口径

对固定15个recording，使用Gate C已经选定的全量日内锚点身份。某个pilot recording中未被整日Cap500选中的锚点不得重新加入。对全部候选步长分别构建隔离、可归属的pilot H5；开发部分只构建一次15秒版本。

每个模型m、pilot recording r、候选/开发口径k记录：实际最终发布字节、Gate F冻结的各组件计费量及可归属字节、目标样本数、anchor数、文件/shard数、逻辑payload字节、临时峰值和构建耗时。目标身份和各计数必须与Gate C及格式审计一致。

不得为了“吸收固定开销”而机械定义`max(target_count,1)`。固定文件/容器开销必须作为artifact/file组件单列，除非Gate F已经用代码证据给出另一种冻结且可验证的上界。

### 6.2 固定压力率

对预算层h与冻结组件c：

`q_H5(m,h,c) = max_{r,k in pilot layer h, x_(mrkc)>0}(b_(mrkc) / x_(mrkc))`。

最大值跨该模型的全部训练候选和固定开发pilot取值，故所有候选共享同一套分层、分组件压力率；不能让某个步长因偶然压缩更好而获得更低率。

只要某个`X_(m,h,c)>0`而该层没有可计费pilot产物、字节无法归属、目标计数不一致或构建不完整，该模型所有候选为`UNESTIMABLE_STOP`。不存在任何全局最大回退或跨层借率。

ratio-of-totals和按层均值只作描述，不参与决策。

## 7. 每个候选的固定估计与s*选择

Gate C与Gate F给出每个完整recording、组件的精确计费量`X_m(r,s,c)`：训练使用候选s，development使用固定15秒。令h(r)为冻结预算层：

`Bhat_m(s) = sum_(r,c) ceil(X_m(r,s,c) * q_H5(m,h(r),c))`。

不得用实时df、模型收益、训练稳定性或先构建模型的实际压缩率修改另一个模型的估计规则。任何层/组件缺失均按前述规则停止，不存在回退分支。

唯一科学选择为：

`s* = min { s : Bhat_Wayformer(s) <= 2,250,000,000,000 and Bhat_AutoBot(s) <= 1,100,000,000,000 }`。

按数值升序枚举全部候选后取最小通过值；不二分查找，不假设估计值单调。无候选通过则`NO_STRIDE_FITS_STOP`。

选择记录同时保存全部候选的精确锚点数、目标数、各组件计费量、描述估计、决策压力估计、层/组件贡献和SHA256。`s*`和两个模型共同原始锚点manifest在任何全量训练H5构建前冻结。

## 8. 全量实际构建：原子单位与写前门禁

三个概念固定如下，不得由实现自行替换：

- **预算预检原子**：一个manifest声明、大小具有可证明或可强制冻结上界的shard/file；每个shard只属于一个recording，禁止跨recording共享。
- **暂存单元**：当前recording的专属staging目录/组，包含该recording尚未发布的全部shard/file。
- **提交/发布原子**：一个完整recording的全部产物；通过精确复核后，以同文件系统、no-clobber原子重命名发布。部分recording不得记为完成。

若原生格式天然是一recording一文件，则`shard=file=recording`。下一shard上界只允许两种来源：

- `SCHEMA_PROOF`：从冻结schema、最大元素数、dtype、固定padding、容器/索引上界和压缩最坏情况推导数学上界；
- `WRITER_HARD_LIMIT`：在任何文件extent增长或低层写入前拒绝会越过限额的请求，并预留/约束buffer flush、文件close时索引/元数据及文件系统分配粒度；同时覆盖数据预算的文件长度口径与空间门的实际分配口径。整个限额在写前纳入预算和staging峰值。

两者都必须保存代码、配置、推导/对抗越界测试和SHA256。pilot观测最大值、均值、分位数和经验压缩率不构成上界。若writer会无限追加、下一shard没有上述合格上界，或文件只能跨recording共享，则在pilot前`UNESTIMABLE_STOP`。

**每次创建、打开或写入下一shard之前**，必须计算：

`published_bytes + current_recording_staged_bytes + frozen_upper_bound(next_shard) <= fixed_data_budget`。

同时按阶段峰值账本检查实时空间。预算式不成立则`BUDGET_BREACH_STOP`；空间式不成立则`SPACE_PAUSE`。两项检查均发生在任何新字节写入前。shard关闭后记录实际大小；若仍超过冻结上界，立即`IMPLEMENTATION_MISMATCH_STOP`。该事后检查只能暴露证明/硬限额实现违约，不能被当作防止预算穿透的主要机制。

recording全部shard完成后，在发布前以实际暂存总字节做第二次精确检查：

`published_bytes + staged_recording_actual_bytes <= fixed_data_budget`。

通过才发布；失败保留暂存证据但不计入已发布数据。下一shard上界、暂存峰值和剩余阶段峰值必须在pilot前由writer配置锁给出；不能用本次实时压缩结果临时缩小。

## 9. 全量实际构建与失败规则

两个模型按父协议顺序生命周期分别构建。严格执行第8节写前门禁；每发布一个完整recording，累计实际字节并用剩余精确组件计费量乘冻结率更新压力估计。这些检查只决定继续或停止，不得改变s*。

- 当前或安全预测下一发布将超过模型固定H5上限：`H5_ACTUAL_BUDGET_STOP`，保留证据，另立协议；不自动尝试下一stride。
- 阶段峰值账本不能在实时df下保留4,000,000,000,000字节：`SPACE_PAUSE`，空间恢复后继续同一s*。
- 身份、目标计数、文件归属、hash或writer行为与pilot不一致：`IMPLEMENTATION_MISMATCH_STOP`。
- 不自动删除、不漏掉尾部recording、不以模型特定抽稀让一个模型单独通过。

实际超限证明pilot最大经验率没有覆盖总体异质性；失败必须保留，不能改写为原候选预测通过。

## 10. 该算法能解决和不能解决的问题

能解决：整日Cap500不再从局部pilot推算；每个候选的全量锚点/目标数精确；步长选择不受实时共享盘波动影响；哪个预测值参与决策已唯一化；pilot失败和全量失败均有固定停止语义。

不能保证：15-recording中的观测最大经验压力估计不是总体数学上界，不能保证全量绝不超限。写前硬停止把剩余不确定性限制为工程完成风险，而不是允许越预算或事后改科学规则。若希望降低停止概率，应在读取pilot结果前另行批准并冻结更大的标定名单；不能看完15个结果后挑选有利样本扩容。

## 11. 执行前仍需完成

1. 先完成pilot分层覆盖预检；再完成Gate F成本结构审计，冻结组件、分层、归属、全量计数来源、零样本行为、可证明/可强制分片上界和recording发布布局。
2. 确认Gate C无需模型前向即可精确得到目标资格；否则修订实现计划。
3. 把本算法、rev2、Cap500 rev3合并为一个规范文本，消除重复条款。
4. 为Gate S/C/H生成具体输入输出schema、执行提示词和验收测试。
5. 用户审核合并稿后才生成`APPROVED_AND_FROZEN_PRE_DB`版本及总SHA256清单。

