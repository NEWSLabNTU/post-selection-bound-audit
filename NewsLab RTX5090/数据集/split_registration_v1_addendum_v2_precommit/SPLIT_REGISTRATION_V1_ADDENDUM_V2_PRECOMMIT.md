# split_registration_v1 附录：v2 无条件采用的预先承诺

日期：2026-10-20（Asia/Shanghai）

## 1. 关联的不可变 v1 基线

本附录不修改 `split_registration_v1` 的任何既有文件。它引用并锁定以下基线：

- `split_registration_v1.json` SHA256：`c61d36bf9239dbc0ae0ebe8dc136b5dd5630b37247c51d9d66668d85ab329de6`
- `SPLIT_REGISTRATION_V1_REPORT.md` SHA256：`78b5207a75f84ce8d5d93fcf746fdf5cac70245285b1ce8e1a1cb5459343a95e`
- v1 `SHA256SUMS.txt` 自身 SHA256：`b6f0c03f2bd68ca0dfd3e38bda2818d595bffafc768557f2fa579bee0f0f9f9e`

若上述任一哈希不匹配，本附录失效并停止，不得继续生成 v2。

## 2. 现在锁定的决定

**无条件采用 `split_registration_v2`，不再设置“训练小时数或样本数不足才触发”的阈值。**

理由：

1. 模型强度是本轮重测成立的前提；继续保留已经反复使用的旧开发80个vehicle-day，价值低于将其完整并入训练。
2. 无条件采用v2可消除看到小时数或转换样本数后再主观判断“够不够”的自由裁量。
3. 新确认集预计保留243个vehicle-day，仍处于此前计划的200–300个独立vehicle-day范围内；其实际模型特定检验力另行按本附录第7节评估。

本决定在任何DB解压、ScenarioNet转换、模型训练或模型结果查看之前作出。

## 3. 强制执行顺序

1. 保持v1全部文件及哈希不变。
2. 仅利用v1已经登记的ZIP中央目录元数据，生成并核验 `split_registration_v2`。
3. v2全部名单、互斥断言、提取白名单和SHA256通过后，才允许按v2白名单选择性解压。
4. 解压和转换后先完成第7a阶段：真实小时数、转换有效样本数、各模型输入截断/可swap窗口数、有效recording和有效vehicle-day、读盘吞吐；同时锁定显著性水平、多重比较规则和最小有意义效应。第7a不需要模型输出。
5. 第7a登记及哈希通过后，才允许在v2训练池上训练预测模型。**不得产生任何v1模型。**
6. 模型训练完成后、接触确认集之前，在matched开发集上完成第7b阶段：生成开发侧预测，估计vehicle-day级配对差值方差，并计算检验力或最小可检测效应。
7. 第7b登记、模型checkpoint、选择器超参数、交叉拟合规则和全部分析代码冻结并哈希后，才允许接触确认集并执行确认研究。

## 4. v2集合定义

### 4.1 训练集

`train_pool_v2` 是以下两个vehicle-day集合的并集，并包含这些vehicle-day下的全部recording：

- v1 `train_pool_extended` 的59个vehicle-day、257个recording；
- v1旧开发集的80个vehicle-day，包括原名单80个recording和同日阻断227个recording，共307个。

因此v2训练池的固定目录级规模为：

- 139个vehicle-day；
- 564个recording；
- 5,315个DB分片；
- 323,500,295,185个压缩成员字节；
- 544,535,990,272个未压缩DB字节。

旧开发80个vehicle-day一旦进入v2训练池，不再具有开发或确认用途。

### 4.2 新开发集

从v1确认侧的283个vehicle-day中，按第5节规则机械选择40个完整vehicle-day。登记两种使用口径：

- `development_v2_full`：包含选中40个vehicle-day下的全部recording；仅用于调参、流程跑通和一般开发诊断。
- `development_v2_matched`：每个选中vehicle-day只保留1个recording，选择规则与确认集相同；仅用于确认集样本量、方差与检验力规划。

两者共享相同40个vehicle-day；`development_v2_matched` 必须是 `development_v2_full` 的子集，不是新的独立切分。

### 4.3 确认集

- 从v1确认侧283个vehicle-day中移除新开发集的40个，固定剩余243个vehicle-day。
- 每个vehicle-day仍按 `SHA256(recording_id)` 规则机械选择1个recording。
- v2代码必须把v1的 `vehicle_day -> selected_recording_id` 映射读作门禁，并执行逐项断言：剩余vehicle-day集合恰为 `v1的283天 − 新开发40天`；对每个剩余vehicle-day均有 `v2_selected_recording_id == v1_selected_recording_id`；差异条数必须为0。v2仍须重新输出名单、逐项比较证据和哈希，不得只凭推理假定一致。

### 4.4 封存集

v1 `sealed20` 的20个名单recording及45个同日blocked recording保持原状，既不进入训练，也不进入开发或确认。

## 5. 新开发40个vehicle-day的分层机械选择

### 5.1 分层总体

采用v1确认侧283个vehicle-day的既有城市层：

| 城市层 | vehicle-day总体数 |
|---|---:|
| las_vegas | 164 |
| singapore | 46 |
| 未认证 | 26 |
| boston | 25 |
| pittsburgh | 22 |
| 合计 | 283 |

test归档继续归入“未认证”，不得凭车号猜测城市。

### 5.2 最大余数法名额

每层原始配额为 `40 × N_city / 283`。先取下整，再将余下2个名额按小数余数从大到小分配；若余数完全相同，以城市层规范字符串的UTF-8字节序升序打破平局。

| 城市层 | 原始配额 | 下整 | 小数余数 | 最终名额 |
|---|---:|---:|---:|---:|
| las_vegas | 23.180212 | 23 | 0.180212 | 23 |
| singapore | 6.501767 | 6 | 0.501767 | 6 |
| 未认证 | 3.674912 | 3 | 0.674912 | 4 |
| boston | 3.533569 | 3 | 0.533569 | 4 |
| pittsburgh | 3.109541 | 3 | 0.109541 | 3 |
| 合计 | 40 | 38 | — | 40 |

精确名额固定为：**las_vegas 23、singapore 6、未认证4、boston 4、pittsburgh 3。**

### 5.3 层内选择键

1. 对规范形式 `YYYY.MM.DD_veh-NN` 的精确 `vehicle_day` UTF-8字节计算小写 `SHA256(vehicle_day)`，不加盐。
2. 每个城市层按 `(sha256_hex, vehicle_day的UTF-8字节序)` 升序排列，取本层前n个。
3. 开发日选择使用 `vehicle_day`；确认/匹配开发的recording选择使用 `recording_id`。两者输入域不同、分别排序，不得把一个哈希值复用于另一个选择。
4. 保存每层全部候选、哈希、排名、名额及是否入选，以便完全复算。

Boston仅4天、Pittsburgh仅3天；开发集的分城市数值只作诊断，不得用于分城市结论、分城市模型选择或可靠的分城市方差估计。

## 6. 开发集的双口径与等权规则

1. 调参和流程开发可以使用 `development_v2_full` 的全部recording。
2. 估计确认集方差、最小可检测效应和检验力时，只能使用 `development_v2_matched`：每个vehicle-day恰好1个recording，结构与确认集一致。
3. 所有指标先在窗口内形成配对差值，再按recording聚合，最后按vehicle-day等权汇总；不得让窗口或recording较多的vehicle-day获得更大权重。
4. full口径得出的窗口级或recording级方差不得替代matched口径的确认集精度估计。

## 7. 选择器训练位置与分阶段检验力登记

### 7.0 选择器训练位置的预先承诺

沿用Q2已经验证过的“评估集合内部交叉拟合”设计，但将分组边界统一加强为：**选择器按vehicle-day分组交叉拟合；开发集只用于超参数选择、阈值/成本设定和流程跑通，不用于训练一个随后直接应用到全部确认集的单一选择器。** 在确认集中每个vehicle-day只有一个recording，因此与Q2的按recording分组等价；在 `development_v2_full` 中同一天可能有多个recording，必须整天进入同一折。

强制约束：

1. 每个评估vehicle-day只允许使用由“不包含该vehicle-day任何recording”的训练折拟合出的选择器进行预测；同一vehicle-day的全部recording和窗口必须进入同一折，禁止recording级或窗口级随机拆分造成同日泄漏。
2. 交叉拟合的折数、vehicle-day折分配算法、随机种子（如有）、特征、标签、损失、超参数搜索空间、成本定义和最终选择规则必须在第7b结束时冻结并哈希；若Q2已有权威实现，应记录其路径、版本和SHA256，并明确登记本次从recording分组加强为vehicle-day分组的差异，不得凭记忆重写其他口径。
3. `development_v2_full` 的全部recording用于选择器调参、流程和开发侧交叉拟合训练；折分组单位始终是vehicle-day。`development_v2_matched` 只是在full的out-of-fold结果中，每个vehicle-day机械保留预先指定的那1个recording，用于模拟确认集的单位结构和计算方差/检验力；不得另行只用40个matched recording训练一个较弱选择器。
4. 由于最终选择器采用确认集内部按vehicle-day分组交叉拟合，40个开发vehicle-day无需承担最终确认选择器的全部训练样本量；40天只承担调参、流程和近似方差估计。Boston仅4天、Pittsburgh仅3天，开发侧分城市结果不作推断。

### 7a：训练前的数据侧登记

不得用统一的“总场景数”代表所有模型。对Wayformer、AutoBot以及未来若纳入的MTR，分别登记：

1. 总转换窗口数；
2. 超过该模型agent输入上限、因而存在截断的窗口数和比例；
3. 真正满足固定K swap定义的窗口数；
4. 至少含1个可swap窗口的recording数和vehicle-day数；
5. 每个vehicle-day的可swap窗口分布。

第7a只使用转换数据、模型输入构造规则、各模型自己的agent选择规则和K，不加载训练后checkpoint，不运行模型前向，不读取确认结果。

在第7a登记中还必须为每个模型/主张写入非占位的固定值或规则：显著性水平、检验方向、family定义、多重比较校正、最小有意义效应、主指标、vehicle-day聚合规则及低功效时的报告方式。上述协议文件及代码必须先哈希，随后才允许训练。

开发窗口既有审计中约16%（MTR）、48%（Wayformer）、74%（AutoBot）的截断比例只能作为规划先验；其来源应写作“开发窗口”，不得写作mini。正式数值必须在v2转换数据上按模型分别重算。

### 7b：训练后、确认集之前的开发侧登记

训练好的预测模型只能在 `development_v2_full` / `development_v2_matched` 上完成开发与冻结，不得提前运行确认集。第7b分别对每个模型执行：

1. 冻结预测模型checkpoint及SHA256；
2. 在 `development_v2_full` 的全部recording上按vehicle-day分组交叉拟合选择器，生成每个开发recording的out-of-fold结果；任何训练折都不得包含对应评估vehicle-day的其他recording；
3. 从上述full口径out-of-fold结果中，只取 `development_v2_matched` 预先指定的每个vehicle-day那1个recording，计算vehicle-day级配对差值方差；
4. 使用第7a已锁定的显著性水平、多重比较规则和最小有意义效应，分别计算243个确认vehicle-day的预期检验力或最小可检测效应：oracle类结局可按该估计直接执行预设判断；`P_swap`、`P_del`等依赖选择器的策略类结局必须标记为“近似、可能偏保守”，因为开发侧选择器每折只由约32个vehicle-day训练，而确认侧每折预计可由约190个vehicle-day训练；
5. 冻结最终选择器协议、超参数、fold规则、分析代码和全部SHA256，然后才解除确认集访问门禁。

若第7b发现某模型检验力不足，必须在接触确认集之前留痕处理。oracle类结局可按第7a预设规则决定是否降为探索性/低功效或另立版本；策略类结局不得仅凭开发侧近似检验力偏低就降级主张或改变数据边界，必须结合第7a的数据侧有效vehicle-day、开发/确认交叉拟合训练规模差异和保守性说明作预先登记的综合判断。若最终另立数据版本并改变训练/开发/确认边界，当前模型立即失效，必须在新版本上从头训练并重新完成7b。不得在看到任何确认结果后回拨vehicle-day。当前Wayformer与AutoBot路线不得因未来可能加入MTR而静默改变v2边界。

## 8. 停止点

本附录只固定决策和算法，不生成v2名单、不解压、不打开DB、不转换、不训练。下一项工作应是基于v1目录登记生成 `split_registration_v2`，完成全部断言与哈希后停止，等待解压授权。
