# CL667 派发：取回 NDPNet 作者发布的检查点，只读出它保存的超参数与参数名（给 Codex）

级别 0 - 写错的代价是取错文件或读不出超参数，把关时再认一次；恢复途径是换一个文件名重新下载。
Action: read-only
写于 2026-11-27 21:14，审查方（写出 NDPNet 朝向损失决定的那个审查会话）。收件：Codex（取回 NDPNet 论文的那个会话或新开一个均可）。输入：本文件与 NDPNet 仓库的 README [C01]。写入目标：下面第 2 节点名的新目录与其中的新文件，别的文件一律不动。下游：审查会话据此核对 NDPNet 发布成绩所用的开关。可能的花费：一次约 131 MB 的下载（大小是审查方从网页读到的，未核）；不连服务器，不读任何数据集、标签与分数。负责人已同意这次下载。

## 1 取哪个文件

- README [C01] 的 Pretrained Checkpoints 一节给出 Hugging Face 上的模型页地址 [C02]。地址由你从 README 原文读出，不要凭印象搜同名模型。
- 取该模型页 `main` 分支下的检查点文件（审查方从网页读到的文件名是 `NDPNet.ckpt`；以页面实际所列为准，页面上若有多个检查点文件，全部列出名字与大小后停下报告，不自行挑选）。

## 2 要做的事（就这四件）

1. 新建目录 `T5\cl649_three_model_tech_survey\refs\NDPNet_HF_checkpoint\`，把检查点原样下载进去，文件名不改。
2. 写 `FETCH_RECORD.txt`：实际下载的地址、模型页显示的提交标识（看得到就记）、下载时间（看钟）、文件字节数与 SHA-256。
3. **不加载这个文件。** 它是来源未经我们核实的序列化文件，加载会执行其中的代码。不得调用 `torch.load`、`pickle.load`、`pickle.loads`、Lightning 的任何载入函数，也不得 `import torch` 之后去读它。允许的读法是两种：用 `zipfile` 列出压缩包成员（名字与大小）；用 `pickletools.genops` 或 `pickletools.dis` 对其中的 `data.pkl` 做反汇编（只解析操作码，不执行）。
4. 写一个脚本 `read_hparams_no_load.py`（先存成文件、记下 SHA-256 再运行），产出三个文件：
   - `ZIP_MEMBERS.txt`：成员总数；名字不以 `data/` 目录里的张量块结尾的成员逐个列出，张量块只报个数与合计字节数。
   - `PICKLE_DISASSEMBLY.txt`：`data.pkl` 的完整反汇编文本。
   - `HPARAMS_AND_HEAD_KEYS.txt`：从反汇编的字符串操作数里，(a) 找出 `hyper_parameters` 这个键是否出现；(b) 对 `output_head`、`pose_ac`、`head_ac`、`pose_lr`、`head_lr`、`output_dim`、`num_modes` 这七个名字，各打印它在反汇编里出现的每一处及其后紧跟的 5 条操作码原文（值由审查方自己读，你不用解释）；(c) 列出所有含 `head` 字样（不分大小写）的字符串操作数，去重后按字母序。

## 3 验收性质

- `FETCH_RECORD.txt` 里的 SHA-256 与你对落盘文件重算的一致，字节数与页面显示的大小相符（页面按 MB 显示，写明两个数即可）。
- 脚本源码里不出现 `torch`、`pickle.load`、`pickle.loads`、`Unpickler`、`lightning` 这些字样（`pickletools` 允许）；你用一条文本检索自查并把输出附上。
- `HPARAMS_AND_HEAD_KEYS.txt` 里 (b) 的每一处都带它在 `PICKLE_DISASSEMBLY.txt` 里的行号，审查方能对回原文。

## 4 停下来报告的情况

- 页面需要登录、同意协议、付费或验证码。
- 文件不是 zip 压缩包（`zipfile.is_zipfile` 为假），或包里没有以 `data.pkl` 结尾的成员：只交 `FETCH_RECORD.txt` 与这一事实，不换别的办法去读。
- 目标目录或目标文件名已存在：不覆盖，停下报告。
- 反汇编里找不到 `hyper_parameters`：照实写“没有”，照常交付 (c)，不去别处找配置。

## 5 不要做的事

不要运行、加载或评估模型；不要安装新的包；不要下载该页面之外的任何东西；不要总结、推断或评价“作者用了哪套配置”，那是审查方的事；不要改仓库与其他任何文件；不要加上面没列的测试或脚本。交付就是点名目录里的检查点、记录、脚本与三个输出，加一句话回报各文件的路径与 SHA-256。

```claims
C01 | sha | T5\cl649_three_model_tech_survey\repos\NDPNet\README.md | ad7d17057016201b317d4789fbaccbb4fc85926bb3524d23461151bfa80f0994
C02 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\README.md | 65 | contains "huggingface.co/Pahok/NDPNet"
```
