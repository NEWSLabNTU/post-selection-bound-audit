# CL133 第 1 步：dev H5 与 dev 场景 243 → 241

状态：**完成，传输后核对全部通过**（2026-11-11 17:10 +08:00）。

## 方式

- 由 241 用已有拉取密钥 `~/.ssh/id_pull243` 从 243 拉取，`rsync -a --partial`。
  - 243 端：`--rsync-path="nice -n 19 ionice -c2 -n7 rsync"`。
  - 241 端：`nice -n 19`。
  - 单路，按顺序进行，不并行。
- 脚本：`tools/step1_transfer.sh`（SHA `abd47dc7…7b65d`），241 上的副本是 `/home/thsxw/cl133/step1_transfer.sh`，日志在 `/home/thsxw/cl133/logs/step1.log`（本地副本 `evidence/step1/`）。
- 第一次通过 ssh 管道上传脚本时传成了空文件（SHA `e3b0c442…`），启动后什么也没做：没有建目录，没有写入。之后改用 scp 上传，SHA 核对一致后才正式运行。
- 243 上没有写入任何文件。

## 空间

| 时点 | `/mnt/evo` 可用 |
|---|---|
| 传输前（15:41） | 274,095,501,312 B |
| 传输后（17:10） | 230,696,955,904 B |

传输后剩余约 230.7 GB，高于 150 GB 的底线。

## 路径（241，保持源的相对结构）

根目录 `D = /mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/`

| 对象 | 243 源（`P = /mnt/disk1/thsxw/unitraj_av2_v1`） | 241 目标 |
|---|---|---|
| dev H5 | `P/data/h5/dev-v1-autobot-full/0.h5` | `D/data/h5/dev-v1-autobot-full/0.h5` |
| provenance | 同目录 `provenance.jsonl` | `D/data/h5/dev-v1-autobot-full/provenance.jsonl` |
| dev 场景 | `P/data/scenarionet/task_D_dev_anchors_2026-10-23_v1/`（整个目录） | `D/data/scenarionet/task_D_dev_anchors_2026-10-23_v1/` |
| 场景清单 | `P/code/task_CL75_h5_serial_v4/inputs/dev_scene_manifest.json` | `D/code/task_CL75_h5_serial_v4/inputs/dev_scene_manifest.json` |
| 窗口清单 | 同目录 `dev_targets_ego.csv.gz` | `D/code/task_CL75_h5_serial_v4/inputs/dev_targets_ego.csv.gz` |

## 字节数与 SHA（241 上算全文）

| 文件 | 字节 | 241 实测 SHA-256 | 记录值 | 结果 |
|---|---|---|---|---|
| `0.h5` | 22,508,087,979 | `3b1639a87f504c8edcff776302c139f704786d2fdc6d3b1ece85ac97ed04944c` | CL82 第 141 行 | 一致 |
| `provenance.jsonl` | 14,788,605 | `3ee3a65e3f66a626f8e9cd9a7184bbd714048a9c104abe7bf95a33776049968a` | CL82 第 145 行 | 一致 |
| `dev_scene_manifest.json` | 1,242,201 | `31a32838fb822309991d4b085fbd55dd5780b3941bf8a8ff446df2be46015e75` | 派发 / v4 配置 | 一致 |
| `dev_targets_ego.csv.gz` | 206,310 | `b8437ddb1b3bac204eeed86d3a992d6efeeb65127414cdf5af593395439c8b28` | 派发 / v4 配置 | 一致 |

## 场景目录

- **逐文件 SHA：** manifest 带有逐文件 SHA，所以逐个对照。
  - 2,915 个 pkl 全部一致：0 个不符，0 个缺失；241 上也没有 manifest 以外的 pkl。
- **大小：** 241 与 243 的逐文件大小清单完全相同，共 2,919 个文件。
- **总字节：**
  - 全部文件 11,124,757,221 B，其中 pkl 11,106,979,649 B。
  - 账本提交值 11,130,961,920 B 是预占或分配口径，与文件字节数不同，这里不作比较。
- **pkl 以外的 4 个文件（原样一并复制）：**
  - `dataset_mapping.pkl`，`6cb6175c…`，与 v4 配置绑定值一致；
  - `dataset_summary.pkl`，`b8ade823…`；
  - `production_manifest.json`，`9b5e688b…`；
  - `.runtime/mpl/fontlist-v390.json`，`ada520ea…`，这是 matplotlib 的运行缓存，与数据无关。
- **基线存档：** 每个文件的 SHA 存在 241 的 `/home/thsxw/cl133/logs/sha_scenes_all_files.txt`，本地副本在 `evidence/step1/sha_scenes_all_files.txt`，作为以后核对的基线。

## 耗时

| 段 | 开始 | 结束 | 用时 |
|---|---|---|---|
| 清单 ×2 + provenance | 15:41:42 | 15:41:45 | 3 s |
| 场景（11.12 GB） | 15:41:45 | 16:15:04 | 33 min 19 s |
| 0.h5（22.51 GB） | 16:15:04 | 17:08:14 | 53 min 10 s |
| 241 上算 SHA | 17:08:14 | 17:10:08 | 1 min 54 s |
| 合计 | 15:41:42 | 17:10:08 | 1 h 28 min 26 s |
