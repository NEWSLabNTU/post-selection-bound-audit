# VAE来源补查：原项目外层与两台服务器

日期：2026-10-15（Asia/Shanghai）。用户新增原训练目录与两台SSH连接后，执行本轮只读补查。本报告追加于[上一轮追查](C:/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/vae_source_investigation_v1/REPORT.md)，不覆盖其原始记录，不修改Q2锁定文件。

## 1. 本轮结论

**没有恢复新的z_stats生成脚本、输入/encoder清单，或将当前VAE best权重绑定到实际训练输入的同期运行记录。** 新证据确认了备份和服务器中的文件身份与源码一致，增加的是历史资产一致性的支持，不能升级成训练与全部选择来源均已认证。

前轮重要更正保持：恢复的`train_VAE.py`没有独立VAE验证集，best按训练batch重建loss均值选择。SF train/val缓存被合并成一个训练NPY，不能读成VAE有独立验证桶。该源码事实不能替代历史实际运行绑定，也不能排除脚本外的人工选择。

目前没有发现开发80泄漏的实证；来源未完全恢复同样不能写成已证明无泄漏。既有mini-only声明及mini52/开发80名单零交集的条件支持保持原证据等级。

## 2. 用户提供路径的外层检查

路径：`/home/thsxw/real-Skillformer-master`，对应用户提供的WSL UNC路径。外层实际只有：

- `.idea/`
- `real-Skillformer-master/`（前轮已查的内层源码）
- `skillformer_cloud_transfer.tar.gz`，934,902,206字节
- `skillformer_r2_cloud_minimal.tar.gz`，97,668,013字节

检查外层6份IDE XML，没有恢复VAE/z_stats相关运行配置。即使有配置，也只能支持配置存在，不能证明实际运行及其输出权重身份。

两份旧备份均完成tar头遍历；只读取筛选后的相关源码/训练记录及指定资产指纹，不向磁盘解压、不执行代码、不解析数组或模型对象：

|备份|遍历成员数|读取源码数|结果|
|---|---:|---:|---|
|cloud_transfer|3,450|36|有同一best、last、z_stats、loss CSV、恢复的输入NPY和训练源码；无新增生成端/同期运行绑定|
|r2_cloud_minimal|3,001|20|有同一best、last、z_stats、loss CSV和训练源码；无新增生成端/同期运行绑定|

cloud_transfer中的`ego_trajs.npy` SHA256为`209f27948cf6a90f3266744ccc45cd16a4a71b17bd6bdf8374b3106773d06773`，与前轮恢复的mini43输入一致；只做字节哈希，没有重跑轨迹映射。两份归档中的best、z_stats、loss CSV及train_VAE源码均与既有登记一致。

**共同打包是一条备份一致性证据，不是某次训练确实读取该NPY并输出该best的同期manifest。** 不用归档成员时间推断训练与选模来源。

原始输出：`OUTER_DIRECTORY_INVENTORY.json`、`PARENT_RECORDS_PROBE.json`、`PROBE_RUN.json`；执行脚本：[probe_parent_records.py](C:/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/vae_source_investigation_v2/probe_parent_records.py)。

## 3. 两台服务器现场检查

均使用已有SSH密钥/主机密钥校验；不读取或输出认证秘密。通过SSH标准输入直接执行stdlib Python，不上传脚本文件，不运行shell历史，不导入工程或PyTorch。

|用户连接|主机实际身份|检查范围及结果|
|---|---|---|
|52950 / connect.bjb2.seetacloud.com|autodl-container-3qpgehnrj1-d02e8493|22份不同源码，8个相关匹配文件，2份VAE/z资产身份；没有发现VAE命名训练日志|
|48329 / connect.bjb1.seetacloud.com|autodl-container-cf62499659-e84c6e05|65份不同源码，22个相关匹配文件，9份指定资产身份（包括不同的last）；VAE loss CSV与已有副本相同|

指定根目录包括存在时的`confirmation_assets_v1/projects/skillformer`、`skillformer-project`、`seed_training_transfer_received_v1/assets/projects/skillformer`和`selector_risk_veto_v1/assets`，并查看`/root/autodl-tmp`等指定顶层的相关候选文件名。没有对整台服务器作无边界扫描。

表中源码总数按`files_read`的不同源码路径重算，包含顶层源码；原始脚本的`source_files_considered`仅递归部分为21/63，不含顶层另读的1/2份源码。原始JSON保留，不覆盖计数。

两台服务器本轮都没有找到脚本列明的用户shell/Python历史文件或相应IPython历史条目；这是指定位置未恢复历史，不能推断过去从未执行过生成命令。项目命中的z_stats代码仍是加载端、配置或迁移资产字段，没有恢复生成端。

登记best副本均为：

`2006c18213da648f06d0cca11e6dda80844906ab33a054d2ca5b4129dc2f0d30`

登记z_stats副本均为：

`13edb8f53390f02a9aae2d5d3186dce0ef8666d9a6f501853ef5447d1fa7a2b9`

last权重`trajectory_vae_8d.pth`有不同哈希是不同资产，不把它误报成best不一致。文件身份一致不证明历史输入/encoder来源。

原始输出在`server_52950_attempt2/PROBE.json`和`server_48329_attempt2/PROBE.json`，含逐文件路径、SHA256、源码匹配行及读范围。脚本：[probe_server_records.py](C:/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/vae_source_investigation_v2/probe_server_records.py)。

## 4. 服务器旧转移包与完整性问题

52950指定顶层没有本轮列明的三份转移包。48329检查了：

|包|读取状态|相关发现|
|---|---|---|
|skillformer_cloud_transfer.tar.gz|80个成员后ReadError；不完整|79,298,560字节，gzip校验遇EOFError，不作完整包“无记录”的判断|
|skillformer_r2_cloud_minimal.tar.gz|完整遍历3,001个成员、读20份源码|同一训练源码、best、last、z_stats和loss CSV；无新增生成证据|
|training_transfer.tar.gz|完整遍历1,900个成员、读20份源码|登记best与z_stats、同一源码；无新增生成证据|

对不完整cloud_transfer作了进一步只读比对：

- 服务器整个79,298,560字节的SHA256：`117e3dba19feccacbf5f2e4f11a74dd68d9407b7ba5d4878efbeb178f9826608`。
- 原WSL完整934,902,206字节备份的前79,298,560字节，SHA256完全相同。

因此服务器文件是原WSL完整包的**精确字节前缀**。原WSL完整包本轮已完成上述相关记录检查；不拿服务器部分读取冒充完整搜索，也不推断截断发生的原因或日期。本轮没有修复、覆盖、删除、重新传输这个旧文件。

证据：`ARCHIVE_COMPARISON.json`、`WSL_ARCHIVE_PREFIX.json`、`server_48329_integrity/PROBE.json`及服务器归档probe。它们证明本轮所见文件的完整性关系，不证明历史运行输入。

## 5. 执行记录及限制

- UNC直接访问返回找不到路径；改由现有WSL中的stdlib只读脚本确认外层实际存在。没有据UNC失败断言目录不存在。
- 首次两台服务器均能用已有密钥连接并核对主机名；非交互PATH中`python3`不存在，首次probe exit127且没有执行调查脚本。随后定位已有`/root/miniconda3/bin/python`，不安装/激活/修改环境，attempt2成功。
- 首次失败输出和PID/时间记录保留于`server_52950/`、`server_48329/`；成功记录另存attempt2，不覆盖失败。远端探查脚本哈希与本机SSH进程PID记录于各自`RUN.json`。
- archive probe捕获了上述ReadError并记录不完整状态；随后只读gzip/字节前缀核验，不将错误隐藏成“完整无结果”。
- 没有SSH传输权重/数据包到服务器，没有运行训练、目标或辅助模型前向，没有执行Q1/Q2分析。远端脚本未请求任何文件写入；原备份大小和mtime在读取前后相同。读取可能更新系统atime，不能将其混写成所有元数据逐位不变。
- 未打开封存/质量集内容及评估结果。归档中的非选中载荷只为流式前进而由解压层跳过，没有解释或作为证据。读取的NPY/模型资产只做字节哈希。
- 本轮独立执行，没有新增或委派子代理工作。

## 6. 对后续实验的建议

用户提供的外层目录和两台服务器已完成本轮指定范围的补查，未改变核心未决项。若没有另一个具体的原始日志/脚本/备份入口，建议停止重复搜索同批副本，也不为追溯旧历史自动重训或重算统计量。

我建议继续可独立进行的CPU实现核验；在Q2正式冻结/训练之前，将来源处置写成可审阅的新版本记录。保留现有前端时，结论限定为“条件于固定旧资产的开发比较，选择/生成谱系未完全恢复”，保留mini-only声明的条件支持；不声称整条管线已完整证明无交集，也不把未知写成泄漏。该处置不能由本报告静默代替上位锁定文件的来源要求。

重算z_stats不能证明旧统计量过去怎么生成；直接替换还会改变旧运动网络的反标准化与解码。若决定采用全新可审计前端，需要另行登记受影响的网络、标签、冻结预测器关系和预算。本轮没有作这一选择，也没有开始相应计算。
