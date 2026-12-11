# 旧 dev80 完整账本：同 outgoing 的精确均匀 incoming 对照

状态：**COMPLETED_EXPLORATORY / NOT CONFIRMATORY**。本次没有新增模型前向，只读取旧账本并做 CPU 汇总。

## 身份与完整性

- 全量 swap cache：`q1_subset_comparison_v1/inputs/h_cache`。
- `H_CACHE_SOURCE_MANIFEST.json` 的 1,866 个条目全部逐文件核验 size+SHA256，通过 1,866/1,866；manifest SHA256 为 `7ee3ca5129603e8751b266d0f31c3fdfc6d22f9fe23af9910aef69b16fd9b4b5`。
- 每窗动作向量长度均严格等于 `K*(N-K)`；动作索引按 `o*(N-K)+(i-K)` 还原。报告 oracle 的动作收益与 cache 中该动作逐窗完全一致（最大绝对差 0），`complete.json` 的 J0 与 oracle J0 最大差 0。
- 删除账本来自 `h_run_v1/formal/records_{SF,WF}.csv`；按同一个 scene 和同一个 outgoing rank 配对。恒等式 `H = G_del + F` 最大残差为 0。

## 结果（recording 等权；单位 m）

|旧模型|活动窗/全部窗|H（swap oracle 总收益）|同 outgoing 删除收益 G_del|oracle 插入增量 F|固定同 outgoing、incoming 均匀的 F|oracle F 超过同-o均匀F|F/H|超额/H|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|SF|474/474|0.112931|0.078341|0.034589|-0.009449|0.044039|0.3063|0.3900|
|WF（active only）|457/459（2 noop）|0.143340|0.087661|0.055679|-0.019231|0.074910|0.3884|0.5226|

这里 `F=J_delete(o*)-J_swap(o*,i)`；均匀对照固定 oracle 选中的 outgoing `o*`，对该窗全部合法 incoming 精确取均值，不是 Monte Carlo。逐窗 oracle 超额非负是 oracle 在完整 swap 动作集取最大值的机械结果，不能当可学习策略证据。SF 共 59 recordings；WF 共 58 recordings。oracle 量不含训练 seed，因此上表不是三 seed 平均。三 seed 只属于后续 Q2 策略评估。

按主总体把 WF 两个 oracle-noop 窗口以 `H=G_del=F=0` 保留后，recording 等权为 `H=0.143209049`、`G_del=0.087599084`、`F=0.055609965`，故 `W(G_del)/W(H)=0.611687`、`W(F)/W(H)=0.388313`。原先的 `0.143340` 是排除两个 noop 后的 active-only 均值；二者差 `0.000130693 m` 完全来自人口口径，不是跨平台数值桥接误差。对于 noop 窗口没有 oracle-selected outgoing，因此“固定同 outgoing 的均匀 incoming”本身未定义，不能把它们伪造为一个随机 outgoing 对照。

窗口等权结果见 JSON；关键值为 SF `F_oracle=0.040899`、`F_uniform=-0.007770`、超额 `0.048669`，WF 分别为 `0.065824`、`-0.020368`、`0.086192`。

## 能与不能说明什么

旧 dev80 上，oracle 总收益的大部分仍来自删除同一 outgoing，但 oracle 选对 incoming 后的补入增量并非近零；相反，固定同 outgoing 的均匀 incoming 平均为负。这支持继续研究“检索哪个外部对象”而非只做删除，但仅是旧模型、旧 mini、事后 oracle 的方向性证据。它不提供部署策略表现，不代表新 WF/AutoBot，也不能给新确认性检验提供先验成功概率。若实际策略的 `U<0`，即使其 `F>0` 也只是在修补一次有害删除，不能称可部署改进。

机器可读结果：`EXACT_SAME_OUTGOING_UNIFORM_SUMMARY.json` 与 `EXACT_SAME_OUTGOING_UNIFORM_PER_WINDOW.csv`。
