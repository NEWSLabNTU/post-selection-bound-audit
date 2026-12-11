# 第 A 步与第 E 步：主项目树的代码溯源（Q3）

审阅对象是 H1 导出的代码原件和配置骨架（`run01/scan/exports/`），另外直接只读了两个代码文件：`Wayformer/wayformer_config.py`（`59cb8f95…`）和 `utils/common_utils.py`（`561a068a…`）。读取前核对过哈希，与 H1 `containers.csv` 的记录一致。整个过程没有读取任何结果数值。

## 1. 数据来源与划分
- **数据根目录：** `Wayformer/wayformer_config.py:93` 中 `DATA_PATH = /home/thsxw/Wayformer-Nuplan-dataset/nuplan-v1.1/mini`。注释中保留了另一台机器上的旧路径 `/home/test/pluto_epi/nuPlan_mini/nuplan-v1.1/splits`。
- **场景构建：** `Wayformer/wf_dataset.py:326–353`。用 `NuPlanScenarioBuilder(data_root=DATA_PATH, db_files=None)` 读取根目录下的全部 DB，场景筛选器来自 `utils/common_utils.py:214–251`：
  - 14 类 nuPlan challenge 场景；
  - 训练集每类 `SCENARIOS_PER_TYPE = 100` 个（`wayformer_config.py:98`），验证集每类 20 个；
  - 不按日志名或 token 筛选。
- **train 与 val 的关系：** 两者都从同一批 DB 中抽取，只是数量不同，没有按日志划分开，可能重叠。

## 2. 旧资产（E2-推断，候选集合为 52 个 mini 父日志）
| 资产 | 训练数据 | 选模 | 证据 |
|---|---|---|---|
| Wayformer checkpoint（`output/wayformer.*/version_*/checkpoints/*.ckpt`） | NuplanDataset 的 train | 用 val 计算的 `val_loss`（`ModelCheckpoint(monitor='val_loss')`；文件名里带有 val_loss） | `train_wf.py:27–29, 50–92` |
| VAE（`pth/trajectory_vae_8d*.pth`） | NuplanDataset 的 train 和 val 两部分场景的**未来轨迹** `labels[:, :2]` | 训练重建损失最低的 epoch | `train_VAE.py:84–174, 505–589, 794` |
| `z_stats.pt` | 与 VAE 相同的轨迹数据 | — | `train_VAE.py:207, 485` |
| cache `temp_config/ex_list_nuplan_val.pkl`（265 行） | NuplanDataset 的 val（`shuffle=False`），每行是 zlib 压缩后的 pickle | — | `wf_dataset.py:315, 356–369` |

- 当时具体抽到了哪些场景无法确定：那几次运行的场景缓存存放在另一台机器上（`temp_file_dir = /home/test/real-Skillformer-master/config`），所以候选集合取全部 mini 父日志，按从严处理。
- 旧资产的哈希见 `run01/scan/containers.csv`，例如 `z_stats.pt`、`pth/trajectory_vae_8d*.pth` 和各 checkpoint。

## 3. 序号文件指向哪个列表（第 12.6 节）
- `visualize_scene_skill_video.py:170–179, 1228–1287` 和 `visualize_rolling_scene_video.py:91–96, 172–182` 中，`--scene-index` 都是 NuplanDataset 缓存的行号，默认模式是 `val`，也就是上表中的 265 行 cache。`output/scene_index5/scene_0005_05ef783070ba_*` 由前者生成，文件名中带有 token 前缀。
- `assets/demo_index{0,5,10,15,20,50,100,200}.gif` 和 `temp_static_vis/demo_index*_static.png` 的生成脚本已不在当前代码中（搜索不到 `demo_index`）。
  - 它们在 git 中首次出现的时间（1785063113 和 1785910956）都晚于本机第一个以 token 命名的产出（1784508412），所以不是“上游”文件。
  - 序号最大为 200，在 265 行的范围内。
  - cache 读不出来，所以无法证明它们指向哪个列表，按第 12.6 节记为“无法映射”。
- 如果 R2 中有它们的生成脚本或可读的 cache，合并时按第 15.3 节处理。

## 4. 继承下来的设计选择（第 6.2 节）
- `config/wayformer.1.json` 的骨架中有 `traj_loss_weight`、`use_z_norm`、`z_stats_path`、`vae_ckpt_path` 等字段（数值已遮盖）。这些选择来自上面那些以 mini 训练、以 `val_loss` 选模的实验，所以它们的来源用到了 mini 父日志，其中包括 B 中的两个 mini 父日志。这一点在报告和论文中披露。
