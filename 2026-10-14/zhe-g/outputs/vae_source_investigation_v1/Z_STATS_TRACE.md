# z_stats 来源追查：生成链与实际加载链

日期：2026-10-15（Asia/Shanghai）。本轮为只读来源调查；只新增本 Markdown。不执行 SSH、训练、模型前向、重新生成统计或不安全反序列化。旧文件未修改。

## 结论

**实际使用的 z_stats 文件身份及下游加载方式能够追到；生成它的输入数据与 encoder 版本仍不能绑定。** 本轮在 Documents/Codex 各日期项目与 Downloads 的源码、配置以及既有来源审计材料中，没有找到原 z_stats 的生成脚本、生成命令、输入 manifest 或 encoder SHA256。

不能把下游代码中存在 `vae.encode(...)[0]` 当作“它就是原 z_stats 的生成方式”：那些调用是旧辅助运动网络的训练标签构造，读入 z_stats 后使用，不能解释该统计文件本身怎样产生。也不能由 VAE 当前输入 `ego_trajs.npy` 的已知来源，反推 z_stats 必然使用同一份输入或同一 encoder。

这不是发现泄漏。它意味着仅凭当前恢复的机器证据，不能确认 z_stats 的原始估计、验证、选择过程全部未接触开发 80。既有 mini-only 作者声明与名单隔离的条件性证据应与精确生成链缺失分别报告，不能相互替代。

## 1. 本轮实际搜索范围

顶层根目录：

- `C:/Users/12254/Documents/Codex/`
- `C:/Users/12254/Downloads/`

检索词：`z_stats`、`z_mean`、`z_std`、`latent_mean`、`latent_std`、`trajectory_vae_8d_best`、`ego_trajs`，并追加 `torch.save` 与 mean/std/stat/latent 组合、latent 的 mean/std 调用等生成端形式。

范围包括 `.py`、`.sh`、`.yaml`、`.yml`、`.toml` 源码和配置、相关文件名、既有来源审计 JSON 的相关字段；Downloads 另在 `.md`、`.txt`、`.json` 中检索相关词以定位可能的附带源码。最终补做包含隐藏文件、忽略 Git ignore 规则的源码检索：**181 个文件命中上述词，stderr 为空**；命中主要是重复归档的加载代码、配置及来源审计代码，没有恢复生成端。

Downloads 的这轮相关词检索只命中 `Q2_core_lock.md`，未发现独立的 z_stats 生成源码或 notebook。Documents/Codex 的文件名清单发现唯一 notebook 是无关的 `2026-09-26/zhe-f/outputs/HW1_Python_Colab.ipynb`；另行只检查其 13 个 code cell 的 source，没有相关命中，没有提取或解释 outputs。

排除目录：`.git`、`node_modules`、`__pycache__`、`deps`、`*_deps`、`torch271`、`site-packages`，以及名为 `sealed*`、`quality*` 的目录。首次文件名遍历因第三方依赖目录权限报错；后续显式排除上述依赖目录的源码检索无报错。不能把搜索结论扩展为“整个硬盘绝对不存在生成脚本”。

未新访问：原始 DB、封存或质量集数据/标签、未来评估结果、SSH/聊天凭据、系统历史数据库、远端文件、GitHub 网络资源或其他磁盘分区。只阅读已经保存的历史来源审计中与 z_stats/源码相关的摘要或片段；没有执行其中记录的任何历史命令。大 JSON 按键或源码片段定向提取，未把旧审计的完整目录清单当成新的现场核验。

`.pt` 的身份/静态容器检查由并行主审计执行，本分项未调用 `torch.load`，也未执行 pickle。

## 2. 当前登记的文件身份

以下两份已保存配置的 SF 资产字段完全相同：

- `data_size_learning_curve_v1/teacher_manifest.json:specs.SF`
- `cross_backbone_validation/config.server.json:models.SF`

| 项目 | 登记值 |
|---|---|
| z_stats 路径 | `/root/autodl-tmp/confirmation_assets_v1/projects/skillformer/z_stats.pt` |
| z_stats SHA256 | `13edb8f53390f02a9aae2d5d3186dce0ef8666d9a6f501853ef5447d1fa7a2b9` |
| VAE 路径 | `/root/autodl-tmp/confirmation_assets_v1/projects/skillformer/pth/trajectory_vae_8d_best.pth` |
| VAE SHA256 | `2006c18213da648f06d0cca11e6dda80844906ab33a054d2ca5b4129dc2f0d30` |

这里只提取 SF 资产字段，没有读取 teacher_manifest 的封存组名单。

发现的现存本机副本路径包括：

- `C:/Users/12254/Documents/Codex/2026-10-07/referenced-chatgpt-conversation-this-is-an-4/work/nested_assets/z_stats.pt`
- `C:/Users/12254/Documents/Codex/2026-10-07/referenced-chatgpt-conversation-this-is-an-4/outputs/source_provenance_followup_v2/received/z_stats.pt`

实际副本的新哈希与静态 zip/pickle 元数据，以并行主审计的现场结果为准，本分项不冒称已经重复执行该检查。

## 3. 可恢复的下游加载链

下表中的相对路径均以此绝对根目录为前缀：

`C:/Users/12254/Documents/Codex/2026-10-07/referenced-chatgpt-conversation-this-is-an-4/outputs/`

| 源码及行号 | 本轮核实的行为 | 不能由此推出的事 |
|---|---|---|
| `data_size_learning_curve_v1/common.py:29–33`，`donor_protocol()` | 读取 motion_protocol，指定实际 `vae_weights.pt`、`z_stats.pt`，分别 SHA256 对照登记值 | 资产哈希不能证明统计生成时的数据来源 |
| `cross_backbone_validation/legacy/skill_future_selector_v1_1/data.py:19` | `sources()` 将实际 z_stats 文件哈希与 manifest 对照 | 不提供生成命令或 encoder 身份 |
| `cross_backbone_validation/legacy/skill_future_selector_v1_1/learning.py:46–54`，`vae_and_stats()` | VAE strict load；`eval().requires_grad_(False)`；读取 `mean` 与 `std`，reshape 为 `(1,8)`，std 下限 `1e-4`，检查有限值 | 只能证明当前使用方式，不证明 mean/std 来自哪个 encoder、哪批轨迹或何种方差定义 |
| 同文件 `learning.py:90–93` | 辅助运动网络训练时，当前 VAE 编码目标轨迹取 mu，用已加载 z_stats 标准化成监督标签 | 这是消费者，不是 z_stats 的生成器 |
| `cross_backbone_validation/legacy/skill_context_selector_v2/motion.py:21–23` | `_assets()` 直接复用上述 `vae_and_stats()` | 不新增来源证据 |
| 同文件 `motion.py:203–211` | 加载旧运动辅助网络及冻结 VAE/z_stats | 只绑定运行时资产 |
| 同文件 `motion.py:214–235` | 历史输入产生 q，符合条件的 agent 用 `vae.decode(q*zstd+zmean)` 得到轨迹 | q 的训练数据无交集，不能自动证明 z_stats 的原始数据也无交集 |
| 原 SF `Wayformer/wayformer.py:22–29` | `use_z_norm` 开启时读取 stats 并注册 `z_mean/z_std` buffers；否则用 0/1 | 这也是消费者，没有保存统计来源 |

原 SF 源码的本机副本位置：

`C:/Users/12254/Documents/Codex/2026-09-24/referenced-chatgpt-conversation-this-is-an-2/work/Real-Skillformer-Master/Wayformer/wayformer.py`

上述链接足以说明 z_stats 会影响旧运动前端的标签标准化和部署解码，而不仅是报告时的无关缩放；因此来源缺项应保留在 Q2 执行前核对清单。

## 4. 旧来源审计提供什么

既有 `source_provenance_followup_v2/HISTORICAL_INPUT_BINDING.json:z_statistics` 记录了同一 z_stats SHA256、归档成员名以及静态 pickle 字符串：

```text
z_stats/data.pkl
z_stats/data/0
z_stats/data/1
z_stats/version

mean, std, torch FloatStorage, cpu, collections OrderedDict
```

其 `source_provenance_field_present=false`。这份旧文件证明的是当时检查的文件身份与结构；不等于本轮重新执行二进制检查，也没有隐藏的轨迹清单或 encoder 哈希。

既有 `HISTORICAL_PROVENANCE_STATUS.json:components.z_statistics` 明确记录：

```text
certified: false
evidence_grade: same_file_SHA_across_projects_and_servers_two_numeric_vectors_only
remaining: No generating script/run/input/encoding-model SHA found ...
```

`local_search_results.latent_statistics_generator_recovered` 也是 false。旧 `HISTORICAL_SOURCE_PROBE.json` 和 `EXPLICIT_LOCAL_PROJECT_AUDIT.json` 的相关原项目片段只展示加载、标准化、注册 buffers 与配置引用，未找到统计生成代码。

旧审计对现存 VAE 输入轨迹的来源匹配，与 z_stats 是两条不同的证据链。即使旧 VAE 输入文件能完整映射到 mini，也缺少“该输入文件 + 指定 encoder + 预处理 + mean/std 计算定义 → 当前 z_stats SHA256”的历史绑定。

## 5. 仍不能回答的具体问题

| 问题 | 当前证据状态 |
|---|---|
| 原 z_stats 实际用了哪些 recordings、窗口或轨迹 | 没有恢复输入 manifest；不能据文件名推断 |
| 用的是当前 VAE encoder，还是较早/较晚权重 | 没有 encoder checkpoint SHA 或同期命令绑定 |
| 统计的是 encoder mu，重参数化样本 z，还是其他量 | 下游按 8 维 latent 使用，但生成方式未知 |
| 是否包含 train、validation、checkpoint 选择或后续人工选择来源 | mini-only 声明需按其原范围解释；机器记录未逐项恢复 |
| mean/std 的具体预处理、单位、样本权重、std correction | 没有生成源码；加载端 std clamp 并不能补出这些定义 |
| 生成时是否完整限制在 mini | 有既有作者声明的条件支持；没有本轮新增的同期生成证据 |

不应通过重新跑 encoder/重算 z_stats 来“补成”历史来源证据：新的重建只会产生新的实验与资产，需要独立登记，不能证明旧文件过去如何产生。本轮没有这样做。

## 6. 可采用的准确措辞

> 本机已恢复的配置与加载代码，将当前管线绑定到固定 SHA256 的 VAE 与 z_stats；z_stats 作为冻结 latent 均值/标准差用于辅助运动前端。针对当前源码、相关项目和历史来源审计的追加检索，仍未恢复 z_stats 的原始生成脚本、输入 manifest 及 encoder checkpoint 身份。故来源范围沿用既有 mini-only 声明的条件性证据，不能称精确历史生成链已认证；也没有证据据此认定发生泄漏。Q2 正式执行前，应对这个未决项按既定协议明确处理并留存版本，而非静默将其标记为通过。

## 7. 本轮重新计算的文本证据 SHA256

以下路径沿用第 3 节的绝对根目录。

| 相对路径 | SHA256 |
|---|---|
| `data_size_learning_curve_v1/common.py` | `26b85d4dae7644e59417b4410dc7c93b106949be9739fa37ca107a7fe9370560` |
| `cross_backbone_validation/legacy/skill_future_selector_v1_1/learning.py` | `5fe4e3e2982cd6c5af36aa1374280c745405b20d81ac6b1ed3901337e0fd748d` |
| `cross_backbone_validation/legacy/skill_context_selector_v2/motion.py` | `a178b5715825a6cc09a9a1d2fc687e342632a3fc2e086aefab8b2947e7e2e27a` |
| `cross_backbone_validation/legacy/skill_future_selector_v1_1/data.py` | `7f64dcd827bf8f72eb1e16bf288221e80682aa734cd1f981730e3c72d09536fa` |
| `cross_backbone_validation/cross_backbone/common.py` | `a441ace9b170ce8bc2733b3544bb1baac52a7c0f3b98285c98ca91ea801bcb42` |
| `cross_backbone_validation/config.server.json` | `b13a535ef574d27d37af3ee863878dd2be5d4f5173de3d7270eb1397d4f4f6a3` |
| `data_size_learning_curve_v1/teacher_manifest.json` | `bd6113e2831b2505c4121cfeb2d9108df4e5563e8cc3cea03e5d062321773c29` |
| `source_provenance_followup_v2/HISTORICAL_PROVENANCE_STATUS.json` | `fd737301c9a2dd77e0d74da74f3a6da4a42fb1682a84971cb7c9b9b4fb11cbf2` |
| `source_provenance_followup_v2/HISTORICAL_INPUT_BINDING.json` | `358e73adc91c6bce64c7ff8bd903ba6728c4c60584b8c5320e74eaff6e889803` |
| `source_provenance_followup_v2/HISTORICAL_SOURCE_PROBE.json` | `8972776c671d45eb19a3b5c16d7ae102216411585245b8767c17ed6a8eacedef` |
| `local_source_scope_audit_v3/EXPLICIT_LOCAL_PROJECT_AUDIT.json` | `11d641031a3390cf5ac7235a22ab746aedbae97f8fa7ad32ef0b9486e4dca704` |
| `time_source_audit_v1/source/SF/train_VAE.py` | `d804147cff306ec8bab881995cb8851bfa945ef6426a6545c81707e17b8fd85f` |

本轮检查该 `train_VAE.py` 的编码和权重保存函数时，没有发现 `z_stats` 生成分支；VAE 训练源码的更完整来源调查由并行分项交付，本文件不把训练代码存在误称为实际运行证据。
