# VAE与z_stats来源追查报告

日期：2026-10-15，Asia/Shanghai。范围：既有VAE的训练/选模、z_stats生成及实际加载资产身份。**完成本轮有限追查，未认证全部历史来源。** 本轮未训练、未执行目标或辅助模型前向，未修改Q1结果或Q2锁定文件。

## 1. 结论及一处重要更正

**恢复的VAE训练脚本没有独立验证集；best按训练重建损失选取。** 上游SF的`train`和`val`轨迹合并为一个NPY，整个NPY进入训练DataLoader。因此“验证集大概率也是mini”不是这份脚本的准确描述。应改成：如果历史运行使用该脚本与这份输入，自动best选择没有引入训练NPY以外的独立验证数据。

这一条件尚不能删掉：现存源码、输入NPY、400行训练日志与当前best权重之间，没有同期运行ID或输入/权重哈希绑定；脚本外是否比较和选择过其他权重，也没有恢复到充分记录。**源码语义已厘清，不等于历史运行链已经认证。**

z_stats的原生成脚本、实际输入清单、encoder权重版本仍未找到。其mini-only范围有既有作者声明支持，但没有新增的同期生成证据。未知不能记为无交集，也不能据此认定发生泄漏。

## 2. 证据逐项判断

|问题|本轮结论|证据边界|
|---|---|---|
|当前VAE实际文件身份|已核实，本机副本及原WSL master工程均为登记的`2006c182…0d30`|哈希证明文件相同，不证明输入/选模来源|
|当前z_stats实际文件身份|已核实，本机两份及原WSL工程均为`13edb8f5…a2b9`|不能反推生成输入或encoder|
|恢复脚本如何选best|唯一训练loader的在线batch重建loss均值最低epoch；无独立验证循环，无早停|只对这份源码成立；不能排除历史命令覆盖参数或脚本外人工选模|
|现存VAE输入来自哪里|沿用前轮1460行来源恢复：mini43，等于SF train+val缓存多重集合；本轮重新核对输入文件哈希|本轮没有重跑轨迹映射，也不能由现存输入推断历史每次运行都读取它|
|mini与开发80是否隔离|沿用前轮mini52与开发80在recording、vehicle-day的零交集核对|前提是实际训练/生成/选择范围确实限于这个上界|
|z_stats如何生成|未恢复|下游标签构造和解码不是原统计生成器|
|是否存在开发80泄漏证据|本轮没有发现|“未发现”不是证明全部历史选择都未接触开发80|

当前原件路径：

- VAE：`C:/Users/12254/Documents/Codex/2026-10-07/referenced-chatgpt-conversation-this-is-an-4/work/nested_assets/vae_weights.pt`，218,221字节，SHA256=`2006c18213da648f06d0cca11e6dda80844906ab33a054d2ca5b4129dc2f0d30`。
- z_stats：同目录`z_stats.pt`，999字节，SHA256=`13edb8f53390f02a9aae2d5d3186dce0ef8666d9a6f501853ef5447d1fa7a2b9`。

这修正了前轮审计中“限定目录未找到实际VAE副本”的状态；原审计保留不覆盖。将来迁移平台，仍须再次校验实际待加载副本。

## 3. 训练与选模的实际源码语义

详见[VAE_TRAINING_SELECTION_TRACE.md](C:/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/vae_source_investigation_v1/VAE_TRAINING_SELECTION_TRACE.md)。

已恢复的`train_VAE.py`：

1. 从SF的train/val两份缓存抽取轨迹，合并保存NPY；训练函数读取全部NPY，没有再分VAE训练/验证集。
2. 只有一个训练DataLoader；每个epoch训练时累计batch重建loss，取均值`epoch_r`，严格低于历史最小时保存epoch末state作为best。
3. best不是按独立验证loss、总加权loss或固定epoch末模型重新评分全训练集选择。训练完整运行指定epochs，无早停。
4. 输入NPY可以由参数指定；某些分支在NPY已存在时跳过抽取。所以抽取默认值本身不绑定历史实际输入。

现存loss CSV共400条，epoch0–399；最小recon在epoch398。**只有在CSV与当前权重确属同一次该脚本运行时，才能推出当前best是epoch398。** 本轮没有把它写成已证事实。

原WSL master工程当前`train_VAE.py`的SHA256与恢复源码一致：`d804147cff306ec8bab881995cb8851bfa945ef6426a6545c81707e17b8fd85f`。9月24日本机副本仅CRLF/LF不同，统一换行后全文一致。

## 4. z_stats：身份已知，生成谱系未知

详见[Z_STATS_TRACE.md](C:/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/vae_source_investigation_v1/Z_STATS_TRACE.md)和[原WSL补充](C:/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/vae_source_investigation_v1/WSL_Z_STATS_ADDENDUM.md)。

加载链清楚：读取mean/std，冻结VAE；旧辅助运动网络以标准化latent为标签，部署时将输出q还原为`q*std+mean`后解码。统计量会影响特征与部署，不是无关的报告缩放。

静态zip目录与pickle opcode检查发现：VAE容器保存encoder/decoder参数名，z_stats保存mean/std两组张量，没有输入清单、encoder哈希或生成命令字段。未调用`torch.load`、未解析执行pickle对象、未运行模型。

还核实了一个限制：原WSL中两个工程的z_stats哈希相同，但同名best权重不同。

|WSL工程|best权重SHA256|z_stats SHA256|
|---|---|---|
|`/home/thsxw/real-Skillformer-master/real-Skillformer-master`|`2006c18213da648f06d0cca11e6dda80844906ab33a054d2ca5b4129dc2f0d30`|`13edb8f53390f02a9aae2d5d3186dce0ef8666d9a6f501853ef5447d1fa7a2b9`|
|`/home/thsxw/real-Skillformer`|`9918138beece445613918bc2c2e9528df3ef8837844347a47e8f15dff96300a9`|同上|

这不证明统计量与任何权重不匹配，也不证明泄漏；它说明“在同一目录下”不能绑定生成时的encoder。

## 5. 本轮具体查了什么

- Documents/Codex各日期项目、Downloads中相关源码/配置、来源审计与备份证据记录。z_stats分项追加包含隐藏文件、无视Git ignore的源码搜索，181个命中文件仍未恢复生成端；依赖、封存/质量目录明确排除。旧归档只利用已保存的来源审计中相关成员证据，不重开其中评估结果。
- 精读两份恢复的VAE源码和现存VAE训练loss；旧来源审计的相关字段按键提取。
- 对三份本机VAE/z二进制作身份与静态容器检查；27个明确本机证据文件建立SHA快照。
- VS Code历史只读5个entries.json资源索引，没有VAE/z_stats相关资源版本。
- 只读探查现有Ubuntu WSL中的三个已知原工程，160份相关源码/日志进入检查，31个文件有检索词匹配，核对5份VAE/z文件身份及两份可读用户历史。没有找到统计生成命令或新的权重—输入同期绑定。
- 对`.bash_history`两处z_stats引用定点读取前后各15行：第889行属于已有目标checkpoint的配置字段检查；第1628行属于备份打包required清单。两处都不是z_stats生成命令。历史文本中出现的模型加载代码**未执行**。

WSL源码/日志/历史只读脚本不经shell启动文件、不导入工程、不打开DB/轨迹数组、不执行历史命令。启动已有WSL发行版会改变系统运行状态；这与研究文件写入分开记录。没有SSH或GPU计算。

检索并非无边界：`/root`下三种历史与IPython目录四项PermissionError，未提升Linux用户权限继续读取；不把未读范围称为“没有记录”。没有挂载/修改旧磁盘镜像、读取系统凭据或无关聊天记录。

## 6. 执行问题如实记录

1. 首次广域文件名枚举遇到第三方依赖目录拒绝访问，后续排除依赖目录后继续相关源码查找。
2. 一次大JSON输出过宽，输出混入旧来源审计已保存的无关目录/元数据；没有将其作为VAE来源依据，后续改为按字段提取。
3. 一次仅用于显示摘要的本机临时Python命令因GBK输出编码失败；改为ASCII转义摘要。没有影响证据原件。
4. 普通沙箱查询WSL状态返回E_ACCESSDENIED；经过工具权限审查的只读查询成功，运行前无已运行发行版。后续调用现有Ubuntu并直接运行本目录stdlib脚本。
5. WSL首次probe因检查`/root/.bash_history`时PermissionError提前退出，exit1；该次不能视为完整搜索。保留attempt1脚本/日志，修复为记录权限缺口并跳过，attempt2正常完成、exit0；权限缺口仍原样报告。未提权读取root历史。

所有问题均为来源调查执行问题，不是Q1/Q2数值实验重做；没有模型前向或训练。调查过程不改变任何“正式分析只运行一次”的记录。

## 7. 对课题和下一步的判断

**本轮足以修正验证/选best的叙述，但不足以关闭全部来源门。** 缺的材料是：

- 将当前best权重、实际输入NPY、训练脚本和运行命令绑定在一起的同期记录；
- 脚本外是否曾根据非mini数据比较/选择VAE权重的事实；
- z_stats的原生成代码、输入范围、encoder身份与计算定义。

优先价值在原训练时期未纳入现有搜索的命令、运行目录或备份。继续重复搜索同一批加载代码不能增加这几条来源证据；文件名、修改时间、训练loss相近也补不出缺失的历史绑定。若没有新的材料入口，应把本轮搜索作为有限追查的终点，不持续消耗计算预算。

不建议为了“查历史”自动重训VAE或重算z_stats；重建只能产生新资产，不能证明旧资产的历史。只替换统计量还会改变旧运动网络的反标准化/解码，不能视为无影响修补。

资源最省的后续是：继续不依赖该事实的CPU适配与人工核验；Q2正式冻结/执行前，明确作版本化处置。若保留旧前端，应将其定位为**条件于这些固定旧资产的开发比较，选择来源未完全核实**，不能同时声称全流程无泄漏或独立确认。当前上位锁定文件要求处理来源事项，本报告不自行豁免该门。

若研究目标需要来源可审计的证据，再另立协议，评估可审计前端、相应运动网络/标签及冻结预测器关系的处理成本；不在本轮静默替换既定资产。最终独立确认和公开数据/模型复现仍须建立自己的来源隔离证据。swap与删除共用前端，也不自动抵消潜在数据适应性。

## 8. 交付文件

- [训练/选模源码追查](C:/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/vae_source_investigation_v1/VAE_TRAINING_SELECTION_TRACE.md)
- [z_stats追查](C:/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/vae_source_investigation_v1/Z_STATS_TRACE.md)
- [本机静态检查代码](C:/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/vae_source_investigation_v1/inspect_evidence.py)及`SOURCE_SNAPSHOT.json`、`BINARY_STATIC_INSPECTION.json`
- [原WSL只读检查代码](C:/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/vae_source_investigation_v1/probe_original_wsl.py)及`ORIGINAL_WSL_PROBE.json`、两次run日志
- `WSL_HISTORY_CONTEXT.json`：两处历史引用的上下文；`EDITOR_HISTORY_SEARCH.json`：VS Code资源索引搜索

本目录SHA清单仅作本轮交付校验，不是Q2协议冻结。原Q2主锁定文件及前轮来源审计保留原样。
