# VAE 训练、所谓 val 与 best 选择：源码及历史证据追查

日期：2026-10-15（Asia/Shanghai）。本轮只读源码、CSV和旧来源审计元数据；没有执行这些代码，没有SSH、训练、模型前向、PyTorch/pickle反序列化或新DB访问。只新增本说明，不改旧文件。

## 1. 本轮最重要的发现

**已恢复的 `train_VAE.py` 没有独立 VAE 验证集，也没有以验证损失选 best。** 它将上游 SF 的 `train` 与 `val` 缓存轨迹合成一个NPY，整个NPY交给同一个训练DataLoader；`best` 取训练过程中各batch重建损失均值最低的epoch末参数。完整跑完指定epochs后另存last和best，没有早停。

这里的 `val` 首先是**上游 SF 数据缓存的模式名**，不能读成“VAE独立验证集”。这是完整训练函数与保存逻辑的源码事实，不是根据 `modes=('train','val')` 默认值推测。

同时，源码、现存输入和loss文件仍不能唯一证明**当前使用的best权重实际由哪次运行、哪个输入快照产生**，也不能排除脚本外曾有人工选权重或另行比较。新增证据收窄了“自动best选择语义”的不确定性，未恢复完整历史运行绑定。

## 2. 逐行源码证据

主要逐行核对文件：[SF/train_VAE.py](C:/Users/12254/Documents/Codex/2026-10-07/referenced-chatgpt-conversation-this-is-an-4/outputs/time_source_audit_v1/source/SF/train_VAE.py)。832行，30,143字节，SHA256=`d804147cff306ec8bab881995cb8851bfa945ef6426a6545c81707e17b8fd85f`。

|问题|实际代码及行号|能够确认的语义|
|---|---|---|
|来源抽取|83–174：对每个mode加载NuplanDataset；151–156取`mapping['labels'][:, :2]`，追加到同一个`all_trajs`；173–174堆叠保存|默认train/val只是上游两个来源；抽取后未保留独立VAE验证桶|
|实际入口|791–795明确传入`modes=('train','val')`|若运行该抽取分支，两个mode都进入同一输出NPY|
|已有NPY分支|784–788：若`extract_and_train`且输出NPY已存在，跳过抽取，直接使用已有文件；778、810–818允许`--mode train --npy_path ...`|不能仅凭抽取默认值确定历史训练输入；已有文件和命令行可决定输入|
|NPY读取|196–204：读取全部NPY为`self.data`|没有按train/val、recording或随机比例切分VAE输入|
|统计与训练loader|484–490：整个dataset计算锚定loss所需全局统计，再建立唯一`DataLoader(dataset, shuffle=True)`|`val_ratio`没有在VAE训练函数内形成验证集|
|训练状态|503：`model.train()`；515–537对唯一loader做loss与优化器更新|训练函数内没有验证loader、独立eval/no_grad验证循环|
|best判据|539–548累计训练batch损失；545 `epoch_r=epoch_recon/n_batches`；551–554严格更小时保存当前epoch末state|best依据在线训练batch重建loss的批均值，不是总加权loss，也不是验证loss；批均值不是额外用固定epoch末模型重评整个训练集|
|保存时点|508固定`for epoch in range(epochs)`；575–588在循环后保存last与best|无早停；best只是同次轨迹中训练重建loss较低的检查点|
|日志列|566–573和594–598|只记录`epoch,recon,kl,anchor,jac`，没有val loss、输入SHA或运行身份|

函数默认epochs=400（445）；命令行最后将args.epochs传给训练函数（823）。源码在别处有演示性或接口性的`eval()`，但它们不构成上述训练函数的验证流程。

## 3. 两份源码及归档链

另逐行核对：[2026-09-24工作副本](C:/Users/12254/Documents/Codex/2026-09-24/referenced-chatgpt-conversation-this-is-an-2/work/Real-Skillformer-Master/train_VAE.py)。其原字节SHA256为`364e3d0b29df01dbd17e50b5a7c15e0d275ba7ec2c7cf56cdd686c0fe6cb0402`，30,975字节、832行。将CRLF统一为LF后，全文与上述time_source副本**逐字符相同**，SHA256变为同一`d804…85f`；原字节差异由换行解释，不是不同训练逻辑。

旧 `time_source_audit_v1/EVIDENCE_MANIFEST.csv` 第28行把SF副本绑定到历史服务器路径 `/root/autodl-tmp/confirmation_assets_v1/projects/skillformer/train_VAE.py`，文件哈希同为`d804…85f`。这是旧快照清单的记录，本轮没有连接服务器重新取文件。

旧 `local_source_scope_audit_v3/PARENT_ARCHIVE_SOURCE_AUDIT.json` 的 `archives[*].evidence` 还记录了两个旧父目录归档中相同源码：

- `/home/thsxw/real-Skillformer-master/skillformer_cloud_transfer.tar.gz`：成员`./train_VAE.py`，SHA256=`d804…85f`。
- `/home/thsxw/real-Skillformer-master/skillformer_r2_cloud_minimal.tar.gz`：成员`train_VAE.py`，SHA256相同。

这些是已存档的旧归档审计结果，本轮没有重新打开这两个WSL归档。它们支持源码版本一致，不能把归档成员时间解释为训练运行证明。

旧 `DOWNLOADS_ARCHIVE_SOURCE_AUDIT.json` 记录检查过10个Downloads实验归档；其已记录证据中没有`train_VAE.py`或VAE训练loss成员，主要保存后续使用时的资产身份。这个“未发现”仅限该旧审计已记录范围，不声称所有历史文件均不存在。

## 4. loss CSV 能够说明什么

逐行读取：[VAE_loss.csv](C:/Users/12254/Documents/Codex/2026-10-07/referenced-chatgpt-conversation-this-is-an-4/outputs/source_provenance_followup_v2/received/VAE_loss.csv)。

- SHA256=`52c27bd6d31a8f04582950cac3c00fbf8062135a598d07872ac7768b5dfd9400`。
- 表头第1行：`epoch,recon,kl,anchor,jac`。
- 共400条记录，epoch为0–399。
- 第400行是epoch398，其recon=`0.011535464048696062`，为全表最小；第401行epoch399的recon=`0.01763556773463885`。

**事实：** 该日志列型与已恢复脚本一致，最低训练重建loss在398。

**条件推断：** 若这个CSV确实与当前best权重来自同一次、未经其他处理的上述脚本运行，该脚本会选epoch398末参数为best，epoch399末参数为last。

**仍未证实：** CSV没有权重SHA、输入NPY SHA、运行命令、训练样本清单或其他运行ID，不能仅由epoch398最低就宣称当前`trajectory_vae_8d_best.pth`已绑定到epoch398。本轮也没有执行模型来尝试从权重反推这些事实。

## 5. 输入来源与声明：沿用什么、不能升级什么

旧 `HISTORICAL_INPUT_BINDING.json`（单行JSON，使用`summary`及`npy`字段定位）记录恢复NPY `[1460,30,2]`，SHA256=`209f27948cf6a90f3266744ccc45cd16a4a71b17bd6bdf8374b3106773d06773`；1460行均可映射到43个recordings。旧 `HISTORICAL_PROVENANCE_STATUS.json` 第9–12、72–80行记录与SF train+val缓存多重集合完全一致，但明确未恢复历史权重到实际输入的绑定。**“SF val样本进入这份VAE输入”不能重写成“VAE在SF val上独立验证”。**

旧 `AUTHOR_MINI_ONLY_ATTESTATION.json` 第4、5–10行保存作者原话及范围：原始WF训练、VAE训练、z统计生成均只使用mini。关于mini52与本开发80的零交集，前轮已分别核对recording与vehicle-day；本说明不重复读取开发或封存样本。

据此，最稳妥表述是：

> 已恢复源码的自动best选择只依赖同一NPY的训练重建loss，没有额外VAE验证集。作者mini-only来源声明及既有recording隔离核对仍提供条件支持；历史实际NPY至权重绑定、脚本外验证或人工选择过程尚未完整恢复。

不存在独立VAE验证循环的源码事实，**不证明作者历史上从未另做验证或人工选择**。若需要更强的“所有训练/选择均未接触开发80”表述，缺的是那部分历史运行/人工选择事实，而不是让作者虚构一份本源码中不存在的VAE验证集。

## 6. 仍需的精确材料

优先寻找同次训练日志/命令或输入manifest，能同时绑定：当前best权重SHA、输入NPY SHA、具体训练脚本SHA及运行ID。另核实是否曾在该脚本之外比较多个VAE权重，或根据非mini数据表现挑选best/last/其他版本；若有，列出参与选择的recordings范围。若历史材料不可恢复，保持条件式来源措辞即可，不把文件缺失自动当成重训要求。

`z_stats`的生成脚本、输入清单和encoder身份仍需另项追查；本源码的`compute_global_stats`只是物理锚定loss所用速度/横移统计，不是`z_stats.pt`的mean/std生成器，不能把两者混同。

## 7. 本轮读取证据及指纹

除第3节另一工作副本外，下表根目录均为 `C:/Users/12254/Documents/Codex/2026-10-07/referenced-chatgpt-conversation-this-is-an-4/outputs/`。JSON较长时用字段路径定位，避免把不同节点的相同行号当成唯一身份。

|读取文件（相对根）|SHA256|本轮所用位置|
|---|---|---|
|`time_source_audit_v1/source/SF/train_VAE.py`|`d804147cff306ec8bab881995cb8851bfa945ef6426a6545c81707e17b8fd85f`|全文核对；83–174、196–224、439–601、778–827|
|`time_source_audit_v1/EVIDENCE_MANIFEST.csv`|`c94eeb70dc6543dc0673203cdff815acdf423e531c773e5028351601cb994e8b`|第28行train_VAE身份|
|`source_provenance_followup_v2/received/VAE_loss.csv`|`52c27bd6d31a8f04582950cac3c00fbf8062135a598d07872ac7768b5dfd9400`|1–401行，仅VAE训练loss|
|`source_provenance_followup_v2/HISTORICAL_SOURCE_PROBE.json`|`8972776c671d45eb19a3b5c16d7ae102216411585245b8767c17ed6a8eacedef`|`roots`、VAE loss的`files`项、`source_matches`的train_VAE项|
|`source_provenance_followup_v2/HISTORICAL_PROVENANCE_STATUS.json`|`fd737301c9a2dd77e0d74da74f3a6da4a42fb1682a84971cb7c9b9b4fb11cbf2`|VAE来源限制及当前输入比较|
|`source_provenance_followup_v2/HISTORICAL_INPUT_BINDING.json`|`358e73adc91c6bce64c7ff8bd903ba6728c4c60584b8c5320e74eaff6e889803`|既有NPY/summary元数据，不重新加载NPY或原缓存|
|`local_source_scope_audit_v3/AUTHOR_MINI_ONLY_ATTESTATION.json`|`1afe53c6ff029c808ba8da09003098dc4963cdf85b8bb14d4ce6a2b6094f0986`|第4–12行作者声明范围|
|`local_source_scope_audit_v3/EXPLICIT_LOCAL_PROJECT_AUDIT.json`|`11d641031a3390cf5ac7235a22ab746aedbae97f8fa7ad32ef0b9486e4dca704`|根路径、VAE文件身份及train_VAE源码片段|
|`local_source_scope_audit_v3/PARENT_ARCHIVE_SOURCE_AUDIT.json`|`6838224d61908921a12a875eb10e64aba34e3f95eb8835e43e0af38a1c8ae3e8`|`archives[*].evidence`中的train_VAE成员与身份|
|`local_source_scope_audit_v3/DOWNLOADS_ARCHIVE_SOURCE_AUDIT.json`|`107df7fd42c6eb6915b9ebdbe0165a6b72e48a005ecf12eb8d9f8182fefbb4a9`|10个已审归档的成员证据目录，不将后续使用清单当训练manifest|

本轮另试探了已知WSL源码UNC路径，返回不存在；未启动WSL、未恢复/挂载磁盘。Downloads仅列文件名，未打开与VAE无关的prompt或归档结果。

**检索范围说明：** 一次针对旧time_source目录的内容检索范围过宽，夹带了该目录旧候选/目录元数据及旧SF checkpoint元数据的匹配行；未用于本项结论。随后收窄为上表明确VAE源码、训练loss及来源文件，没有访问新Q2结果或封存/质量数据。没有把目录级检索噪音作为VAE来源证据。
