# 已登记CPU子集比较：设计与执行说明

日期：2026-10-15（Asia/Shanghai）。本说明在计算完成后编写，用于交接和审阅；不是新增预登记，也不修改原代码、冻结记录、结果或Q2锁定文件。

## 1. 这一步要回答什么

依据[第十一版注册第7节](C:/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/composition_run_v3/protocol/registration_v11_main_swap.md:81)，检查严格匹配筛选之后，真实侧可供事后搜索的收益，与同窗口更完整动作集合有多大差别。

本次落实的是已经登记的比较，不重新设计供体、调整卡尺或选择新的窗口。比较只使用本场景候选的既有结果，不计算未匹配候选的供体收益。

## 2. 设计如何落实

### 2.1 同窗口比较三个集合

仅使用每份组合对照中至少有一个匹配候选的合格窗口。

|集合|具体构造|直接来源|
|---|---|---|
|配对子集 A′|原冻结pairs表中该窗口的全部真实侧(o,i)动作|`pairs_{模型}_{角色}.csv.gz`|
|自然集 A_nat|该窗口所有`natural=1`的候选，与全部H合法换出者组合|冻结`scalar_audit`；不要求候选有可用供体，也不要求最终匹配成功|
|完整集 A_H|H动作映射中的该窗口全部动作|`action_map_{模型}.npz`|

四份分别为SF_main、SF_swap、WF_main、WF_swap。这里`swap`角色指目标集与供体库互换的分析，不是另一个策略。

程序核对动作身份唯一、候选各有完整K个换出者，以及`A′ ⊆ A_nat ⊆ A_H`。CSV名次从1开始，H数组索引从0开始，使用H映射逐一查找，不假定匹配动作是一个连续切片。

### 2.2 三个集合共用同一预算

每窗口由配对子集决定：

`M′ = min(64, 配对子集动作数)`

三个集合都在这个M′下计算期望最好正收益：从该集合均匀、不放回选M′个动作，取`max(0, 最大收益)`，再求其精确期望。0对应允许不操作。

实现采用降序收益的组合概率公式，而不是重新随机采样：

`E_M(D) = Σ_j max(0,D_(j)) × C(n−j,M−1) / C(n,M)`

其中D_(j)为第j大的收益。M等于集合大小时，该量就是集合中的最好正收益。

固定M时，扩大集合可能加入低收益动作、稀释被抽中好动作的机会。因此不能硬性要求三个集合的headroom随集合大小单调，也不把“子集/全部”截断到[0,1]。

### 2.3 另外比较合格与不合格窗口

这一部分使用每窗口H原预算`M_H=min(64,H完整动作数)`，与上面的M′区别开。

|份|角色目标窗口|合格|不合格|
|---|---:|---:|---:|
|SF_main|236|195|41|
|SF_swap|238|204|34|
|WF_main|233|192|41|
|WF_swap|226|196|30|

不合格窗口仅指同一角色目标集内没有最终匹配动作的窗口，不包括另一角色、只作供体的recordings或N≤K窗口。不给不合格窗口虚构M′，也不把它们的headroom填0。

## 3. 数值从哪里来

先核对了H修复后分析源码[analyze.py](C:/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/h_run_v1/analysis_code_r2/analyze.py)，确认它实际计算swap收益的表达式。三个集合全部使用同一来源：

|指标|旧存盘基线|旧存盘动作后值|逐动作收益D|
|---|---|---|---|
|SF/WF Top-1 ADE|`complete.json:J0`|`gains.npz:J1`|基线−动作后值，转float64计算|
|WF minADE@6|`complete.json:baseline_metrics.minADE`|`gains.npz:minADE`|该指标自己的基线−动作后值|

不混入本次composition的新前向结果；`gains.npz:D`只用于核对它是否等于旧基线减旧J1，容差沿用H的1e−12 m。

本机原来没有完整H逐窗swap缓存，因此从服务器只读补取：

`/root/autodl-tmp/data_size_learning_curve_v1/data/{SF,WF}/{sid}/{complete.json,gains.npz}`

共933个模型内窗口、1,866个文件、21,267,108字节；同一场景在不同模型下分别计数。下载白名单与预期哈希来自H原分析的`analysis_r2/inputs_sha256_SF.json`、WF对应清单，并与H动作映射核对窗口身份。

文件落在新目录：

`C:/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/q1_subset_comparison_v1/inputs/h_cache/`

全部1,866个文件按原大小及SHA256验证通过。没有读取原始DB、封存集或质量集，没有新增预测器前向。

## 4. 聚合、区间和支持诊断

- **主口径：recording等权。** 先在每个recording内平均属于当前格的窗口，再对有该格窗口的recordings等权。合格与不合格两桶各自重新计算桶内均值。
- **副口径：窗口等权。** 对属于当前格的窗口等权。
- **差额：** 子集−完整集、子集−自然集。
- **比值：** 用上述相同权重的聚合量之比，不平均单窗口比值。
- **量纲：** headroom与差额均输出mm及相对基线值；相对值的分母为同一批窗口、同一权重、同一指标的旧基线ADE。
- **自助表：** 复用`composition_run_v3/analysis_prepared/bootstrap_{模型}_{角色}.npz`中的旧`group_draws`，不产生新随机数。主分析完整目标组均30，SF互换29，WF互换28；没有该格窗口的组仍保留在抽样人口中。
- **重抽：** 同一张表用于所有集合、指标、分子分母及合格/不合格桶，重复抽中的组重复计权。整群抽样保留recording内所有窗口，所以预先算出的recording内均值在重复抽取该群时不变，程序据组抽中次数重加权。
- **区间：** B=10,000；95%百分位；`numpy.quantile(..., method='linear')`。全样本零分母记未定义；任一个自助样本无窗口或分母为0，该格整段区间不报告，不删样本、不加epsilon。
- **支持诊断：** 各格保留G_c、按分母组权重计算的G_eff、最大组占比和参考条件标志。参考条件不足不作为改规则或删格的理由。

## 5. 实际执行顺序与时间

1. 写执行计划，核实H实际数值来源和本机文件缺项。
2. 编写统计函数、数据适配与执行代码；用人工数据测试，并独立审阅口径。
3. 只读补拷H缓存，按H旧清单逐文件核对；真实比较尚未启动。
4. 28项测试全部通过；核对真实输入的结构、角色窗口数、动作映射与旧抽样表。
5. `prepare`写入1,906项输入的路径/大小/哈希清单，冻结10个文件，包括代码、计划、测试、测试输出、输入清单与传输说明。
6. `run`先核对冻结代码及全部输入，再写START；一次完成真实比较，写输出前再次核对全部输入。
7. 写完成标记与输出SHA256清单；之后独立只读核对哈希及从逐窗结果汇总到主表的计算。

|记录|北京时间（2026-10-15）|证据|
|---|---|---|
|冻结|13:28:04.576|[CODE_FREEZE.json](C:/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/q1_subset_comparison_v1/CODE_FREEZE.json)|
|START|13:28:10.105|[START.json](C:/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/q1_subset_comparison_v1/START.json)，CPU分析PID 35884|
|完成|13:28:17.023|[COMPLETE.json](C:/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/q1_subset_comparison_v1/results/COMPLETE.json)|

START至完成约6.9秒，不包括输入补拷、测试与冻结准备。环境为本机Windows、Python 3.12.14、NumPy 2.3.5，仅使用CPU。

冻结文件自身SHA256：

`2101e11eb46e6c827fddc21756a3b24ac26711287d6decf14daa60ebae24cb54`

## 6. 代码与文件导航

以下链接均指向实际本机文件。

|文件|职责/入口|
|---|---|
|[compare.py](C:/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/q1_subset_comparison_v1/compare.py)|总入口：`prepare`冻结；`run`一次计算、写表并校验输入|
|[stored_gain](C:/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/q1_subset_comparison_v1/compare.py:92)|明确H各指标的旧基线与旧动作后值|
|[matched_indices](C:/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/q1_subset_comparison_v1/compare.py:102)|1基CSV名次到H动作行号的映射|
|[role_structure](C:/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/q1_subset_comparison_v1/compare.py:134)|构造目标窗口、自然集、配对子集并核对旧自助表|
|[subset_stats.py](C:/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/q1_subset_comparison_v1/subset_stats.py)|`em`精确期望；`evaluate_cell`加权聚合、配对组重抽与支持诊断|
|[test_subset_stats.py](C:/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/q1_subset_comparison_v1/test_subset_stats.py)|16项统计人工测试|
|[test_compare.py](C:/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/q1_subset_comparison_v1/test_compare.py)|12项来源、映射和角色范围人工测试|
|[fetch_h_cache.py](C:/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/q1_subset_comparison_v1/fetch_h_cache.py)|仅补拷白名单旧缓存，核对归档成员与大小/哈希|
|[check_connection.py](C:/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/q1_subset_comparison_v1/check_connection.py)|传输排查时的一次只读SSH连通性检查|
|[EXECUTION_PLAN.md](C:/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/q1_subset_comparison_v1/EXECUTION_PLAN.md)|计算前写定、随后纳入冻结的实施口径|
|[INPUTS.json](C:/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/q1_subset_comparison_v1/INPUTS.json)|1,906项输入清单|
|[test_output.txt](C:/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/q1_subset_comparison_v1/test_output.txt)|28项测试通过记录|

### 调用方式（等价命令）

以下按绝对路径整理与当时调用等价的命令，供核查，不是逐字shell日志；实际测试的输出还保存到了`test_output.txt`。本说明没有再次执行它们。`prepare/run`对已有冻结或START会拒绝重复运行，不应删掉这些标记后原地重跑。

```powershell
$py = 'C:\Users\12254\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe'
$taskRoot = 'C:\Users\12254\Documents\Codex\2026-10-14\zhe-g\outputs\q1_subset_comparison_v1'
& $py -B -m unittest discover -s $taskRoot -p 'test_*.py' -v
& $py -B "$taskRoot\compare.py" prepare
& $py -B "$taskRoot\compare.py" run
```

`-B`用于禁止生成Python字节码缓存，避免导入时增加缓存文件，不改变统计计算。

## 7. 测试与交付核查

人工测试覆盖：小集合穷举与E_M一致、允许不操作、M=1/M=n、并列和全负、固定M下嵌套集合不保证单调；两种加权与和之比；重复组抽样、空格、零分母；H各指标自己的旧基线；1基/0基跨段映射；完整自然集不能缩成有供体的候选；主/互换角色白名单与无目标组排除；缺失、重复、非有限及结构错误。

真实计算及交付核查结果：

- H原来的主S统计复现：SF Top-1、WF Top-1、WF minADE@6三项与原输出差均为0；旧`gains:D`一致性差也为0。
- 1,906项输入计算前后哈希、大小不变；10个冻结文件不变。
- 原`SHA256SUMS.txt`中的1,918项及完成标记内4份输出哈希全部核对一致。
- 从逐窗结果独立重算六个recording主格，与汇总表最大差约2.84×10⁻¹⁴ mm；报告两表198个打印数值均在显示精度内一致。
- 共180格，均可计算；本轮没有无窗口或零分母的自助样本。10格支持参考条件不足，仍按描述性口径保留。
- 新增预测器前向0次；Q2未启动；旧H、G及组合对照结果未改写。

## 8. 传输异常及说明文件中的不一致

传输过程详见计算前已写定并冻结的[TRANSFER_NOTES.md](C:/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/q1_subset_comparison_v1/TRANSFER_NOTES.md)：

1. 受限环境中的首次连接未能解析服务器域名。
2. 网络可用环境下的整包stdin/tar传输300秒超时，停止的是本任务自己的本机SSH客户端；该次尚未落入缓存文件。
3. 单独只读连通性检查成功；改为每批最多64个白名单文件、关闭stdin传输。最终1,866文件全部通过旧哈希核对。

这些是只读回拷的重试，没有重跑冻结的组合分析或新模型前向，没有写服务器文件。SSH客户端PID记在`local_logs/local_pids.jsonl`，回拷证据见`inputs/H_CACHE_COPY_VERIFICATION.json`。

**计划文字与实际范围有一处不一致：** `EXECUTION_PLAN.md`第1节写了“禁止服务器操作”，但实际执行了上述只读补拷和连通性检查。该表述过宽；真实计算前的`TRANSFER_NOTES.md`已明确补拷范围，两个文件都保留并纳入冻结。本说明如实补记这处不一致，不把原计划倒改为已与执行完全相符。

## 9. 结果在哪里、能说明什么

- [结果报告 REPORT.md](C:/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/q1_subset_comparison_v1/results/REPORT.md)：主表、合格/不合格窗口表及解释边界。
- [cells.csv](C:/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/q1_subset_comparison_v1/results/cells.csv)：180格，两种加权、mm/相对值、差与比值、区间和支持诊断。
- [window_statistics.csv](C:/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/q1_subset_comparison_v1/results/window_statistics.csv)：逐模型、角色、窗口、指标的动作数、预算、基线及headroom。
- [results.json](C:/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/q1_subset_comparison_v1/results/results.json)：完整结构化结果与H原统计复现检查。

主分析的子集/全部真实侧headroom比值为SF Top-1 0.9289、WF Top-1 0.8709、WF minADE@6 0.7844；互换分别为0.8984、0.9470、0.9942。它们只描述当前合格窗口、固定预算下的真实侧机会差异，没有“代表性通过”判据，也不授权外推未匹配候选的供体收益。

**文件保留方式：** 本说明及其独立`.sha256`是计算完成后的新增交付文件，不属于原冻结的10文件或原1,918项清单。原`CODE_FREEZE.json`、`SHA256SUMS.txt`、START和结果完成标记均不修改。
