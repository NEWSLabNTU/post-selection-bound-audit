# 用户提供的master源码、README片段及配置：来源审阅

日期：2026-10-15（Asia/Shanghai）。只读分析，不执行README命令或上传代码。

## 结论

1. 用户提供的README片段明确写了`python compute_z_stats.py`，这是**设计/使用说明中的生成入口**，不是该脚本已提交或当年成功执行的证明。用户随后检查库，报告未找到该文件；该事实按用户报告记录，不冒称本轮访问并完整检索了私有仓库全部分支和历史。
2. 上传的`train_VAE.py`与此前本机版本相比，只在两处默认配置路径上不同：新路径是`/home/perfectdoll/project/Wayformer/config/wayformer.1.json`。训练函数与best选择逻辑相同，仍没有z_stats生成代码。
3. 新配置`use_z_norm=true`、`z_stats_path=z_stats.pt`确认SF使用指定统计文件；`temp_file_dir`只给出路径，不列出输入recordings、encoder、生成算法或历史运行ID。相对路径也依赖当时工作目录，不能仅凭文件名绑定具体文件哈希。
4. 该默认路径及其`compute_z_stats.py`、配置文件在当前WSL的明确位置检查均不存在。它可能来自旧环境或不同版本的路径设置；本轮不能判断当时实际工作目录，也不能由当前不存在推断历史上从未存在。

## 两个分支的覆盖边界

用户截图是私有仓库master、14个提交；此前本机Git审阅是main、6个提交。本轮新增的是用户提供的master文件/片段，不等于已经审阅全部14个提交或另一分支。生成脚本可能未提交、已删除或只是说明中引用，当前证据不能在这些解释间作选择。

## 这份配置能与不能说明的事

- 能：SF启用latent归一化，给定z_stats路径和skill-loss权重；VAE源码有明确默认配置位置。
- 不能：z_stats由哪些轨迹、哪版encoder产生，或者当前best权重是否由现存mini输入产生。
- 不把SF的70 epochs、19 agents等配置写成VAE训练的参数；两者是不同训练步骤。也不将这个master配置自动视为H或当前冻结SF的实际配置。

## 当前判断

生成入口的名称变得明确，但两个核心历史缺口仍未闭合。README命令没有执行，模型或统计量没有重新生成。新的配置不构成发生泄漏的证据，也不能把原来源门标成通过。

若后续获得master完整历史，可定向检查提交`a6ad580`及其前后有关资产/生成步骤的变更；截图中的提交说明“Add pretrained VAE weights and z statistics for v25”至多指向资产加入的版本，不是运行记录本身。没有新材料入口时，不重复扫描同一批已查文件，不为补历史自动重训。

保留旧资产做Q2时，仍需在正式执行前按原协议明确来源限制及版本化处置。当前只记录材料，不修改锁定文件、不启动Q2。

## 本轮材料

- 用户上传源码原文：`C:/Users/12254/.codex/attachments/b3f5c3dc-4383-457c-a0b7-bb049969996c/已粘贴的文本.txt`；本目录另存逐字节副本，仅作为文本证据，不执行。
- `master_config_supplied.json`：用户本轮贴出的配置，排版保存，非从GitHub重新下载。
- `SOURCE_COMPARISON.json`：输入哈希、源码差异及AST比较。
- `REFERENCE_PATH_CHECK.json`：当前WSL明确路径存在性检查。

本目录校验清单是交付校验，不是Q2协议冻结。此前报告和Q2锁定文件保持原样。
