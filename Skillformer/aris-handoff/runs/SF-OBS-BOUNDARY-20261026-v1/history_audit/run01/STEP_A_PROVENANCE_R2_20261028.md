# 第 A 步与第 E 步：R2（`/home/thsxw/real-Skillformer`）的代码溯源

只审阅了 H1b 导出的代码原件和配置骨架（`run01/r2/scan/exports/`），以及两个根目录 `containers.csv` 中的 `sha256` 列，没有再读取 R2 本身，也没有读取任何结果数值。

## 1. R2 是什么
- 本项目的早期副本：Wayformer 和 VAE 的训练代码、`eval.py`、`z_stats.pt`、一份 VAE 权重、一个 `wayformer_test` checkpoint，以及两份场景缓存 `config/ex_list_nuplan_{train,val}.pkl`。缓存的每一行都经过 zlib 压缩，与主项目树相同，审计工具读不出其中的 token。
- `.git` 之外共 65 个文件。ID 命中只有 5 处，都是 IDE 配置文件 `.idea/workspace.xml` 里的 12 位十六进制串：它们都映射不到 mini，也都不在 ID 字段中。
- R2 中没有以 token 命名的结果目录或媒体文件，也没有序号文件。

## 2. 数据来源与选模（与主项目树对照）
- `nuplan_data_processor.py` 和 `utils/dataset.py` 与主项目树逐字相同。
- R2 的 `Wayformer/wf_dataset.py:249–281` 同样用 `NuPlanScenarioBuilder(data_root=config.DATA_PATH, db_files=None)` 读取全部 DB，场景筛选器同样是 `get_filter_parameters`；val 与 train 的区别只在每类场景的数量。
- R2 的 `train_wf.py:25–28, 49–50, 75`：train 和 val 都来自 NuplanDataset，按 `val_loss` 选模。
- 数据根目录：R2 代码中的字面路径是 `/home/thsxw/Wayformer-Nuplan-dataset/nuplan-v1.1/mini`（`Wayformer/wayformer_config.py`）和 `/home/ethanyu/nuplan/dataset/nuplan-v1.1/splits/mini`（`utils/config.py`），**都是 mini**。
- R2 的 `eval.py:43–70, 203–212`：在 `NuplanDataset('val', val_ratio=0.1)` 上评估 checkpoint，把 minADE、minFDE、missRate 的**总体平均值**写入 `eval.txt`；同时可以输出最多 10 张逐场景预测图 `plots/sample_{n}.png`。

**结论：** R2 不带来新的 E2 判定。它的训练、选模和评估都只用到 mini，与主项目树的 E2-推断（52 个 mini 父日志）相同，所以不另写 R2 的 E2 文件。

## 3. 资产（第 E 步，详见 `run01/asset_provenance.json`）
| R2 资产 | SHA-256（前 12 位） | 与主项目树的关系 | 是否在 P0 资产账本中 |
|---|---|---|---|
| `z_stats.pt` | `13edb8f53390` | 与主项目树的 `z_stats.pt` 逐字节相同 | 是 |
| `pth/trajectory_vae_8d_best.pth` | `9918138beece` | 只存在于 R2（更早的 VAE） | 否 |
| `output/wayformer_test/version_0/checkpoints/epoch=69-val_loss=….ckpt`（与同目录的 `last.ckpt` 相同） | `deb184e04f7a` | 只存在于 R2（更早的 Wayformer） | 否 |
| `config/ex_list_nuplan_train.pkl`、`config/ex_list_nuplan_val.pkl` | `25b86254d5d0`、`02f52b112201` | 只存在于 R2，与主项目树的 cache 不同 | 否 |

主项目树正在使用的 `z_stats.pt` 与 R2 中的完全相同，说明它来自 R2 那一时期以 mini 训练的管线。这一点对第 6.2 节“证明旧资产不会进入确认性流程”有直接意义，会写进报告。

## 4. 无法归属的逐场景图片（只披露，不计入任何父日志）
- `output/wayformer_test/version_0/plots/sample_1.png` 至 `sample_10.png`：`eval.py` 在 mini 验证集前若干个场景上画的逐场景预测图。
- `Media/*.png`（9 张，例如 `Failure_case.png`、`merge.png`）：场景示意图。
- 这些文件名里没有 token、前缀或已证明的序号。按方案第 3 节 B 和第 5 节，无法归属到具体父日志，也不触发 U（U 只适用于携带 token 的上下文）。从代码看，它们显示的应是 mini 场景，而 20 个已分配的 mini 父日志在主项目树中已经是 E3。
