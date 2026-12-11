# 嵌套SF项目专项复核与两项来源记录的作用

日期：2026-10-15（Asia/Shanghai）。本轮按用户新请求，明确检查内层：

`/home/thsxw/real-Skillformer-master/real-Skillformer-master`

它对应`\\wsl.localhost\Ubuntu-22.04\home\thsxw\real-Skillformer-master\real-Skillformer-master`。通过现有WSL直接读取，未把UNC可访问性当成目录存在性的依据。

## 1. 两项信息是否重要，是否每个后续实验都需要

**重要，但要区分“运行所需资产”与“来源证据”。**

|项目|运行时的用途|缺失会限制什么|
|---|---|---|
|`z_stats.pt`文件本身|当前运动前端的latent标签标准化与预测解码；需要实际mean/std|缺文件或身份不符会影响管线执行/数值|
|z_stats生成记录|通常不是推理输入；用于确认统计量的输入、encoder版本和生成/选择范围|不能完整认证数据隔离及历史可复现性；不等于数值必然有错|
|VAE权重本身|当前辅助前端以及SF预测器涉及VAE计算|权重身份或内容改变可能改变特征、预测和收益|
|best权重到训练输入的同期绑定|通常不是运行时输入；用于将这份实际权重与具体训练/选择数据关联|不能由现存NPY来源直接证明当前权重的全部训练/选择来源|

当前Q2预登记的P_swap和P_del都保留VAE产生的未来描述，因此两者都继承该来源限制。共用前端不能自动消除潜在的数据适应性。也不能仅因为原生Top-K/随机策略没有自己的VAE选择器，就说它们完全不涉及VAE：SF目标预测器本身具有VAE解码部分，见[SF predict实现](C:/Users/12254/Documents/Codex/2026-09-24/referenced-chatgpt-conversation-this-is-an-2/work/Real-Skillformer-Master/Wayformer/wayformer.py:89)；旧跨骨干`config.server.json:models.SF`也登记了该VAE资产。

不采用这套VAE/latent前端的预测器或管线，不会因此需要这两个特定历史记录。对继续采用同一固定资产的多次实验，应保留统一的版本化来源说明，不必每次重复全盘追查。记录缺失不自动使已完成数值实验作废，也不自动要求全部重做；但是“整个管线未见评估数据”的表述仍需对应来源证据。当前Q2原锁定文件的来源事项不能被本报告自行标成通过。

## 2. 本次确实新增的证据：内层IDE运行配置

此前专项源码搜索没有覆盖这份内层IDE配置；本轮已补上。它与前轮检查的**外层**`.idea`不是同一套文件。

文件：`.idea/workspace.xml`，SHA256：

`660cae6ebf8060373e71799a315a733ad2cbb5037d77451ef2efc74be2c40f20`

已保存：

- 名为`train_VAE`的临时Python运行配置；
- 工作目录`$PROJECT_DIR$`；
- 脚本`$PROJECT_DIR$/train_VAE.py`；
- `PARAMETERS`为空，`MODULE_MODE=false`；
- 一条`coverage/real_Skillformer_master$train_VAE.coverage`引用，runner为`coverage.py`，保存的MODIFIED为`1783662163489`。

这比单有源码多了一条IDE活动线索。空参数与已恢复源码的默认入口相容：默认`extract_and_train`，默认输入/输出NPY为`./traj_data/ego_trajs.npy`，默认400 epochs；该NPY若已存在则跳过抽取。但是配置可能被编辑，未绑定当时的源码、输入与输出哈希；配置或覆盖率引用也不能单独证明训练成功完成。

已查内层项目的coverage位置、WSL用户的已存在IDE cache候选位置，以及本机Windows `C:/Users/12254/AppData/Local/JetBrains/PyCharm2025.1/coverage` 中的相关文件名，未恢复该VAE coverage文件。Windows对应IDE/coverage目录存在，但本轮未找到名称含VAE或Skillformer的文件。不能把“引用存在”写成“已读到实际执行覆盖率”。未扫描任意其他磁盘或所有IDE历史备份。

## 3. 内层目录具体检查范围

在明确排除的原始数据/依赖、封存/质量、诊断池和缓存目录之外，完成350个文件名/大小的清单检查。实际读取189份文本/配置/源码，49份含相关检索词；没有时间上限中断、没有读取错误。读取时记录的文件大小/mtime前后均相同，不将其扩大为整个磁盘的完整性证明。

本轮增加了隐藏`.idea`配置、普通文本及备份后缀筛查，不仅是`.py`搜索。在该范围内没有找到notebook，也没有`.bak/.old/.orig/.save/.py~`备份文件。对脚本识别为输出/结果路径的文本作内容排除并保留清单；普通README、设计和既有审计说明仍在文本搜索范围内，不能将此表述为所有旧结果文字绝未被读取。本轮仅将来源相关字段用于结论，不利用其中旧结果调整Q2。notebook若存在只允许读取代码单元，本轮无相关文件。

通过“保存函数+mean/std”共标出7个词法候选：VAE训练本身、可视化导出、旧回归探针和测试。这些候选保存的是权重、可视化数组、回归模型或测试数据；不能把`mean/std`字样直接当作z_stats生成端。恢复的训练函数`compute_global_stats`仍是物理锚定损失所用统计，不是latent mean/std生成器。

关键原始记录：[NESTED_PROBE.json](C:/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/vae_source_investigation_v3/NESTED_PROBE.json)，含逐文件路径、SHA256、匹配行、排除目录与跳过的内容类型。

## 4. 本地Git历史复核

内层确有`.git`。本轮只读检查本地已有refs、reflog和源码对象，没有联网fetch，没有checkout/reset、stash操作、维护或写出lost-found。禁用Git可选锁。

- 已有refs为本地main及origin/main；tip均为`f963a8d0d3bbb6aedde789d05acf1799cce59702`。
- `git rev-list --all --count`为6。
- 在声明范围内读取35个不同的历史源码blob，7个有关键字匹配；没有达到500个对象的上限，也没有跳过超过2MB的候选或发生Git命令错误。
- `train_VAE.py`在`0dee62e552218d328e0cfae1bd0e9ea9b50ddb6f`中加入，提交记录日期为2026-07-26T16:48:37+08:00；其blob SHA256与已恢复源码同为`d804147cff306ec8bab881995cb8851bfa945ef6426a6545c81707e17b8fd85f`。
- 源码历史中z_stats相关项仍是加载和配置；没有恢复生成脚本。没有z_stats或ego_trajs相关的路径历史条目，不能把未纳入Git的资产当作已由Git追溯。

这些结果仅针对当前refs可达的声明源码范围和保存的reflog元数据；不声称未提交、已删除且不可恢复的文件从未存在。未读取历史模型/数组blob。

原始记录：[GIT_PROBE.json](C:/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/vae_source_investigation_v3/GIT_PROBE.json)，保存只读Git命令、退出状态、源码对象ID、SHA256与匹配行。

## 5. 是否改变此前来源判断

**有新增线索，但尚未补齐两个核心缺口。**

1. 当前best权重、实际训练NPY和具体运行之间仍缺同期绑定；IDE配置不记录输出权重/输入哈希，现存loss CSV也没有这类字段。
2. z_stats的生成代码、实际输入、encoder身份和计算定义仍未恢复。

已恢复源码没有独立VAE验证集、best按训练重建loss选取的结论继续成立，但仍只对这份源码的自动流程成立。作者mini-only声明与名单隔离继续提供条件支持；未发现泄漏并不等于全部历史选择已完整认证。

因此建议保持此前处置：不自动重训、不用新生成文件冒充旧历史；继续不依赖该事实的CPU准备。若保留旧资产做Q2，应在正式冻结/训练前按原协议明确、版本化处理来源限制，报告为条件于固定旧资产的开发比较；独立确认或更强的未见数据主张另需相应来源依据。

## 6. 代码、操作边界与验证

- [嵌套目录专项脚本](C:/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/vae_source_investigation_v3/probe_nested_files.py)
- [本地Git源码检查脚本](C:/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/vae_source_investigation_v3/probe_git_sources.py)
- [IDE引用定点检查脚本](C:/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/vae_source_investigation_v3/probe_ide_references.py)

本轮仅在本机WSL与相关Windows IDE目录只读调查，没有重连服务器、训练、目标或辅助模型前向，没有读取封存/质量数据或修改Q2锁定文件。原工程不写入，新脚本和交付只写本目录；WSL运行状态与可能的访问时间更新不冒充研究文件内容改变。目录SHA清单是交付校验，不是Q2协议冻结。
