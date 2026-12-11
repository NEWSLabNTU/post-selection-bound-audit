# 缓存成本结构审计表 v1（冻结前草案）

日期：2026-10-22（Asia/Shanghai）  
状态：`DRAFT_FOR_USER_REVIEW`；只规定审计和停止条件，不授权读取DB、运行转换或生成pilot。

## 1. 审计对象

分别对以下writer填写一份，不得合并：

1. nuPlan → ScenarioNet；
2. ScenarioNet → Wayformer H5；
3. ScenarioNet → AutoBot H5。

记录仓库URL、commit、文件路径、函数/类、配置文件、配置哈希、环境lock哈希和输出格式版本。只接受实际执行路径，不能用文档推测代替代码证据。

## 2. 结构清单

逐项记录`存在/不存在/未知`、代码证据和计费办法：

| 结构 | 必查内容 | 允许处理 |
|---|---|---|
| artifact/file固定开销 | header、index、metadata、close-time结构 | 独立artifact/file组件或冻结上界 |
| recording/shard固定开销 | 每recording、每shard是否重复 | 独立组件 |
| per-anchor数据 | 是否由多个target共享 | anchor组件 |
| per-target数据 | 固定shape/dtype与否 | target组件 |
| 可变payload | agent/map/string/变长数组 | logical payload bytes组件或固定padding |
| 压缩 | 算法、level、chunk、dictionary、跨样本共享 | 必须证明计费组件仍可归属；否则停止 |
| 零样本行为 | 是否创建空文件/索引 | artifact组件或明确0 |
| 临时文件 | staging、spill、索引重写 | 峰值账本，不得混入最终发布字节 |

任一关键项为`未知`，审计不得通过。

## 3. 单组件模型准入

H5的`bytes/target_count`只有全部满足时才能标为`SINGLE_UNIT_APPROVED`：

- 每个target写入固定schema，shape与dtype冻结；
- 不存在未单列的per-anchor、per-recording或per-file数据；
- 固定容器开销已作为独立组件或由冻结上界覆盖；
- 可变数组已固定padding，或其逻辑payload另立组件；
- 压缩和分片不会引入未计费的结构性变化；
- full census能在选择`s*`前精确得到全部target计费量。

ScenarioNet的`bytes/raw_DB_bytes`采用同样原则：必须证明raw DB bytes对所有实质输出组件都是合理计费量，并且固定/场景/可变payload开销已覆盖；否则不能使用。

## 4. 多组件模型

若单组件不成立但各项可归属，状态为`MULTICOMPONENT_REQUIRED`。在pilot前冻结组件集合C。推荐最小候选为：

`C = {artifact_or_file, anchor, target, logical_payload_bytes}`。

实际集合必须由writer结构决定，可删减但须给代码证据。对每个预算层h、组件c：

- 全量精确计费量：`X_(h,c)`；
- pilot recording计费量：`x_(r,c)`；
- pilot可归属物理字节：`b_(r,c)`；
- 压力率：`q_(h,c)=max(b_(r,c)/x_(r,c))`；
- 贡献：`ceil(X_(h,c)×q_(h,c))`。

物理字节必须恰好归属一次；所有组件pilot字节之和应等于最终发布字节。共享、重复或无法归属均停止。

## 5. 分层覆盖硬规则

预算层默认是`research_split × city`。只要`X_(h,c)>0`，必须有同一`h,c`的正计费pilot观测。没有则`UNESTIMABLE_STOP`。

在任何转换前，先从冻结train/development登记表生成`H_full`，从固定15-recording manifest生成`H_pilot`，机械断言`H_full = H_pilot`，保存逐层recording数、差集和输入SHA256。缺层立即`PILOT_LAYER_COVERAGE_STOP`。Gate F若预先改变组件分层，则在相应writer pilot前按组件重新检查；H5还须在Gate C后用正计费量复查。

禁止：

- `GLOBAL_MAX_FALLBACK`；
- 从其他city或split借率；
- 看过pilot结果后合并层；
- 临时增加“表现合适”的pilot recording。

仅当pilot前的代码/配置审计证明组件生成规则与split/city无关，才可预先定义更粗层；证据、层定义和哈希必须随协议一同冻结。

## 6. 原子写入契约

- 预算预检原子：一个manifest声明且有可证明或可强制冻结字节上界的shard/file，只属于一个recording；
- staging：每个recording独立目录/组；
- 发布原子：一个完整recording的全部shard/file；
- 发布方式：同文件系统、no-clobber原子重命名；
- 写前检查：在创建/打开/写入下一shard前执行；
- 发布前检查：用该recording的实际staged bytes精确执行；
- shard上界来源只允许`SCHEMA_PROOF`或`WRITER_HARD_LIMIT`。前者必须覆盖最大元素数、dtype、padding、容器/索引和压缩最坏情况；后者必须在extent增长/低层写入前拒绝越界请求，并覆盖buffer flush、文件close元数据及文件系统分配粒度，同时约束文件长度与实际分配口径；整个限额预先计入预算与峰值；
- pilot观测最大、均值、分位数或经验压缩率不能作为shard上界；
- 无界追加、跨recording共享文件、未知或仅经验性的下一shard上界：`UNESTIMABLE_STOP`。

## 7. 必填结论

每个writer只能填一个状态：

- `SINGLE_UNIT_APPROVED`；
- `MULTICOMPONENT_REQUIRED`；
- `UNESTIMABLE_STOP`。

并附：组件表、分层覆盖预检、全量计费量来源、pilot字节归属方法、分片上界证明或硬限额实现及对抗测试、零样本规则、压缩规则、临时峰值规则、所有证据哈希。审计输出在任何pilot执行前冻结。
