# 原始 WSL 探查：z_stats 追加审阅

日期：2026-10-15（Asia/Shanghai）。本分项只阅读主线程已生成的 `ORIGINAL_WSL_PROBE.json`，没有再启动 WSL 命令、执行历史命令、训练、模型前向或反序列化；没有修改原 `Z_STATS_TRACE.md`。

证据文件：

`C:/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/vae_source_investigation_v1/ORIGINAL_WSL_PROBE.json`

SHA256：`40085da57ad4e92d7e07ed3f4f20033bcbe172dffb3003d41fa3485c94393dab`。

## 结论

**这次访问的是原 WSL 路径，新增了现场文件身份核对，但尚未恢复 z_stats 的生成脚本或生成命令。** `source_matches` 的 31 组命中均为 VAE 训练/加载示例、统计文件消费者、配置、评估资产核验或测试代码；没有一处显示“指定 encoder + 指定输入 → 计算 mean/std → 保存当前 z_stats”的生成过程。

`history_matches` 中只有两个历史文件：`/home/thsxw/.bash_history` 有 9 条相关行，`/home/thsxw/.python_history` 无相关命中。9 条中可辨认的完整命令是诊断/顺序核验或查找文件；没有统计生成命令。

本结论严格限于该 probe 的访问范围。原始 WSL 的 `/root` 历史和 IPython 有 4 个 PermissionError，不能写成“所有历史均无生成命令”或“全盘不存在生成器”。

## 1. 本轮现场覆盖与限制

probe 根目录：

1. `/home/thsxw/real-Skillformer-master/real-Skillformer-master`
2. `/home/thsxw/real-Skillformer`
3. `/home/thsxw/Wayformer-NuPlan-master (1)/Wayformer-NuPlan-master`

`source_files_considered=160`；`files_read` 记录 167 项（包含源码及另外的身份核验/日志项目），不是 167 个独立生成脚本。相关原项目源码、文件身份与 history 命中均已按 probe 中的记录审阅。

未能访问的 4 项：

- `/root/.bash_history`
- `/root/.python_history`
- `/root/.zsh_history`
- `/root/.ipython`

probe 报告 `project_code_imported=false`、`history_commands_executed=false`、`model_forward=false`、`training=false`、`raw_arrays_or_databases_opened=false`、`file_writes=false`。这些是该 probe 的记录，本分项没有额外扩张现场访问。

## 2. 最值得保留的原路径、行号和命中性质

| 路径 | 行号 | 命中内容的性质 |
|---|---:|---|
| `/home/thsxw/real-Skillformer-master/real-Skillformer-master/Wayformer/wayformer.py` | 23 | `torch.load(config.z_stats_path, map_location='cpu')`；加载消费者 |
| `/home/thsxw/real-Skillformer/Wayformer/wayformer.py` | 26 | 同样是 z_stats 加载消费者 |
| master 项目 `Wayformer/wayformer_config.py` | 167 | `z_stats_path='z_stats.pt'`；路径配置 |
| `/home/thsxw/real-Skillformer/Wayformer/wayformer_config.py` | 169 | 同样是路径配置 |
| 两个项目的 `train_VAE.py` | 44、47、50 | 文档中的 VAE extract/train 示例；不能当作实际执行历史，也不是统计生成命令 |
| 两个项目的 `train_VAE.py` | 85、440、749、754 | `ego_trajs.npy` 的默认路径；不能证明实际 z_stats 使用了该文件 |
| `/home/thsxw/.bash_history` | 889 | `"use_z_norm", "z_stats_path",`；单行片段，缺上下文，不能定性为生成命令 |
| `/home/thsxw/.bash_history` | 1628 | `"z_stats.pt",`；单行字符串，缺上下文，不能定性为生成命令 |

已将 `.bash_history:889` 与 `:1628` 作为唯一尚值得定点取上下文的两处线索通知主线程。它们也可能只是配置字段或资产清单；当前不能凭猜测补全命令。其他 history 命中为指定 `--vae-weights` 的诊断命令和查找 `ego_trajs.npy` 的命令，没有显示 encoder 统计与保存步骤。

`vae_named_logs` 只列出 master 的 `pth/trajectory_vae_8d_loss.csv`，未含输入 SHA、encoder SHA、统计生成命令等绑定标识，probe 也没有把该 loss 日志视作权重到生成过程的证明。

## 3. 新增的重要身份事实：两个目录共享 stats，但 best 权重不同

probe 的 `artifact_identity`：

| 原 WSL 目录 | 文件 | SHA256 |
|---|---|---|
| `/home/thsxw/real-Skillformer-master/real-Skillformer-master` | `z_stats.pt` | `13edb8f53390f02a9aae2d5d3186dce0ef8666d9a6f501853ef5447d1fa7a2b9` |
| 同上 | `pth/trajectory_vae_8d_best.pth` | `2006c18213da648f06d0cca11e6dda80844906ab33a054d2ca5b4129dc2f0d30` |
| 同上 | `pth/trajectory_vae_8d.pth` | `fa21416e7908fb03f8e702b05a3c18bed6519ac299b8bcd5bc1e3c6637250551` |
| `/home/thsxw/real-Skillformer` | `z_stats.pt` | `13edb8f53390f02a9aae2d5d3186dce0ef8666d9a6f501853ef5447d1fa7a2b9` |
| 同上 | `pth/trajectory_vae_8d_best.pth` | `9918138beece445613918bc2c2e9528df3ef8837844347a47e8f15dff96300a9` |

当前登记所用的是 master 的 best SHA `2006c182…0d30` 与 stats SHA `13edb8f5…a2b9`。另一目录有**同一个 stats，但不同的 best 文件**。这不证明统计与当前 encoder 不匹配，也不证明发生泄漏；它直接说明不能以“文件相邻”“都叫 best”“项目目录相同/相关”来认证 stats 的生成 encoder。需要同期生成代码/命令、输入清单和 encoder 哈希才能解决这一点。

相关原源码身份：

| 源码 | SHA256 |
|---|---|
| master `train_VAE.py` | `d804147cff306ec8bab881995cb8851bfa945ef6426a6545c81707e17b8fd85f` |
| `/home/thsxw/real-Skillformer/train_VAE.py` | `4b7c401308220083166fe630301c7ad914a3de2a705698170f5198d50a92b09c` |
| master `Wayformer/wayformer.py` | `e08487c16d5aa370b0bdf01b64c1a98f6bdfaa4b2d914d2f6128641bd75100f8` |
| `/home/thsxw/real-Skillformer/Wayformer/wayformer.py` | `a8181bcd829f519e84b7804644b528dd5b9c47751c1974d0acb83b311af473bb` |

## 4. 对原 trace 的补充，不替代原结论

原 trace 的本机 Documents/Downloads 范围已经扩展到主线程实际检查的原 WSL 项目。现存身份链更扎实，但 **z_stats 的输入来源、encoder 版本、统计定义与选择过程依然未绑定**。不能把这一轮未命中当成“已证明只用了 mini”；也不能把未恢复视为“已证明使用开发80”。

在上述 history 两处上下文得到进一步核实之前，本 addendum 只记录现有事实，不新增假设、运行生成器或修订 Q2 锁定项。
