# 组合对照元数据计数（composition_meta_v1）报告

日期：2026-10-14（UTC 08:16–08:25）。本轮只做元数据与数量统计；无模型前向、无匹配、无卡尺/尺度/自然性阈值、未读取任何结果。只报数量，不作解读。

完成状态：第 0 步 通过；A 完成；B 完成；C 完成。无停止事项。

---

## 1. 环境（第 0 步 1、收尾 1）

| 服务器 | 模式 | nvidia-smi（前/后） | 数据盘 /root/autodl-tmp | 内存 | nproc |
|---|---|---|---|---|---|
| 48329（bjb1） | GPU 模式 | RTX 4090，1 MiB / 24564 MiB，0%，No running processes（前后一致） | 50G，已用 46G，可用 4.4G（92%） | 1007G，可用 948G | 128 |
| 52950（bjb2） | 无卡模式（用户确认） | `/usr/bin/nvidia-smi: Permission denied`（前后一致） | 450G，已用 323G，可用 128G（72%） | 1007G，可用 835G | 128 |

- 全部计算在 48329 上用 CPU 进行（numpy + sqlite3，没有导入 torch）；52950 只做了前置/收尾检查，没有读取或写入任何数据。
- 环境变量：`PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES= OMP/MKL/OPENBLAS/NUMEXPR_NUM_THREADS=1`，以 `nice -n 19` 运行；Python 为 `/root/miniconda3/bin/python`（3.10.8），没有安装任何东西。
- 我启动的进程（登记在 `server/pids.txt`）：62249、62289、62330（meta_count.py），62400（render_tables.py）；收尾时四个都已结束（`server/env/pids_final.txt`）。没有对其他进程做任何操作。
  - 62249 停止：日志写进了 `out/`，导致脚本自己的“out 目录须为空”检查失败。
  - 62289 停止：我写的 `log.logfile == recording` 核对过严（logfile 是分片名，例如 `…_veh-35_00435_00495`）。改为核对 logfile = DB 文件名、且以 recording 名开头。
  - 两次都是脚本自身的检查问题，不涉及数据。日志与 STOPPED 文件保留为 `run1_stopped_selfcheck.log`、`run2_STOPPED.json`。62330 为正式运行。
- 目录：运行前 `/root/autodl-tmp/composition_meta_v1/` 和本机 `outputs/composition_meta_v1/` 都不存在。
- 快照比对：已对读取的既有目录在运行前、后各做一次文件清单、大小与 mtime 快照，共 38,664 条，结果 **IDENTICAL**（`server/snapshots/compare.txt`）。覆盖范围：`data_size_learning_curve_v1`；`data_expansion_audit_v1`（不含 `new_data/sealed_confirmation`，未列出）；`h_inventory_v1`、`h_precount_v1`、`h_precount_v2`、`time_source_audit_v1`、`neighbor_split_audit_v1`；以及两份 `Wayformer/utils.py`。
- 披露：运行前快照之前的第 0 步定位阶段，我用 `ls`/`cat`/`sed`/`grep` 只读查看过以下内容：
  - 代码：`h_precount_v1/precount.py`、`h_inventory_v1/inventory.py`、`data.py`、两份 `utils.py`、`mini_audit.py` 的片段；
  - 结构信息：`h_inventory_v1/structure.json` 的 K、窗口数、swap 总数与类别计数字段，`inventory.md` 中含 474/459 的行；
  - `time_source_audit_v1` 中 `TIME_SOURCE_TABLE.csv` 与对照表 md 的开头。
  这些都不是误差或指标字段；`h_run_v1` 与 `h_precount_v2` 的输出均未打开。

## 2. 输入定位（第 0 步 2）

| 项 | 路径 / 出处 | SHA256 |
|---|---|---|
| a. 开发窗口清单 | `data_size_learning_curve_v1/plan.json` 的 `queue`（994 个，每个模型各 994 个文件夹）+ `feature_index/{SF,WF}/<scene_id>.json` 的 N、K、group；开发窗口取 N > K 的窗口：SF 474、WF 459（与 `h_inventory_v1/structure.json` 的 windows_with_N_gt_K 一致） | plan.json `abb5e9d2…b4bda4` |
| b. 窗口 → recording | `queue[i].group`（= log 名）与 `feature_index.group` 一致；SF 59、WF 58 个 recordings。代码出处 `data_size_learning_curve_v1/data.py:81,137` | data.py `ac7fe27e…0213fb` |
| c. 车辆编号与日期 | 由 log 名得到（`data_expansion_audit_v1/audit_partition.py:11` 的 `day()`：前 10 字符 + `|` + veh 编号）；另读 DB `log.vehicle_name` 作核对 | audit_partition.py `6ac3c9ca…2cfd` |
| c. location | 每个 recording 对应 1 个 DB 分片（`queue[i].file`，位于 `new_data/ordinary_development/`）；只读 `log` 表的 `location, logfile, vehicle_name, map_version`，用 `mode=ro&immutable=1` 打开 | 59 个 DB 的 SHA256 见 `out/files_read.csv`，均与 `new_data_manifest.csv`（`92c83761…6a0a`）一致 |
| c. 绝对起止时间 | 该 DB 分片中 MergedPointCloud 通道 `lidar_pc.timestamp` 的 MIN/MAX（µs）。SQL 沿用 `neighbor_split_audit_v1/local_part/mini_audit.py:34-40` | mini_audit.py `7011fc6a…8518` |
| d. location → 城市 | 未找到冻结的 `city_location_map.json`：两台服务器上都没有 `quality_plan_v1`，48329 全盘也没有搜到该文件。按规定只读 `log.location`，取值恰为四个城市名本身：las_vegas、us-ma-boston、us-pa-pittsburgh-hazelwood、sg-one-north。没有无法确定的取值；与 plan.json 的 `city_by_group`（vegas_1/boston/pittsburgh/singapore，来自 `log.map_version`，见 data.py:82）0 处不一致 | — |
| e. 轨迹标识 | `data/<m>/<sid>/complete.json` 只取 `tokens`（长度 = N、无重复）；SF 另核对 `pools/<sid>.json` 的 `agent_tokens` 与 tokens 完全相同（474/474）。tokens 是 nuPlan `agent.track_token`（`utils.py` 的 `track_token_ids` 映射，返回 `masked_tokens`），由各 log DB 的 track 表生成，schema 只保证在单个 log 内唯一；实测 59 个 recordings 之间没有任何共享 token | — |
| f. N、K | N 取自 feature_index，与 pool 行数、tokens 长度一致；K：SF 18、WF 19（plan.json，feature_index 逐窗口核对） | — |
| f. 类型来源 | pool 第 5:8 列 = PEDESTRIAN / VEHICLE / BICYCLE 的 one-hot：SF `confirmation_assets_v1/projects/skillformer/Wayformer/utils.py:183-185`，WF `selector_selection_conditioned_v1/direct_wayformer/Wayformer/utils.py:179-181` | SF `5a45d9f0…84b0`；WF `1173d204…4335` |
| f. 帧有效性 | 缺失帧为全 1 行（`output_agents = torch.ones((num_agents, T, 9))`：SF utils.py:261，WF utils.py:247）；有效帧判定为第 5:8 列 ∈{0,1} 且和为 1（与 H 相同）。实测：全部无效帧都是全 1 行（例外 0）；所有 agent 在各有效帧上的类型都不变（例外 0） | — |
| 封存核对 | `data_expansion_audit_v1/NEW_DATA_PARTITION.json` 的 `sealed_confirmation_groups`（20 个）与 `existing_sealed_confirmation_groups`（3 个）：与开发 recordings 交集为 0 | `d385980d…9d82b3` |
| 模型工程根目录 | `data_size_learning_curve_v1/teacher_manifest.json` 的 `specs.*.project_root` | `bd6113e2…3c29` |

本轮读取的文件共 4,390 个：plan.json 1；feature_index 994×2；SF 窗口文件 1,422（native.npz、complete.json、pools json，各 474）；WF 窗口文件 918（native.npz、complete.json，各 459）；DB 59；partition 1；manifest 1。逐个 SHA256 见 `out/files_read.csv`。没有打开 gains.npz、features*.npz、evaluation/、h_run_v1 或任何 sealed 路径（脚本中的 guard 会对这些路径抛错）。complete.json 解析后只取出 `tokens`，其余字段没有访问、打印或保存。

## 3. A：依赖分组

实现方式：`code/meta_count.py`。对每个模型，在它自己的开发 recordings 上两两判定 a / b / c / 缺失时间回退四类关系，用并查集求连通分量。组标识 = sha256（组内 recording 名升序、以 `\n` 连接）。“只因 c 而合并的组” = 去掉 c 边后会拆成多个分量的组。

| 量 | SF | WF |
|---|---|---|
| recordings | 59 | 58 |
| a 同 vehicle-day | 0 | 0 |
| b 共享轨迹标识 | 0 | 0 |
| c 同城且时间区间重叠 | 0 | 0 |
| 缺失时间回退 | 0（缺失时间的 recording 0 个） | 0（0 个） |
| 依赖组 G | 59 | 58 |
| 多于 1 个 recording 的组 | 0 | 0 |
| 只因 c 而合并的组 | 0 | 0 |
| 不同轨迹标识数 / 出现在 >1 个 recording 中的 | 11,995 / 0 | 11,840 / 0 |
| 锚点不在 DB 时间区间内的窗口 | 0 | 0 |

- 两个模型共有 58 个 recordings。只在 SF 中出现的是 `2021.09.09.18.47.17_veh-45`（us-pa-pittsburgh-hazelwood），它在 WF 中没有 N>K 的窗口。在共有的 58 个 recordings 上，两个模型的分组一致，组标识也一致（58/58）。
- DB 分片时间跨度：最短 59.95 s，中位 209.95 s，最长 850.95 s。
- 输出：`out/recordings.csv`（a 表）；`out/edges.csv`（b 表，因为没有关系，只有表头）；`out/db_metadata.csv`（DB 元数据与核对列）；`out/windows.csv`（逐窗口 N、K、c_w、按类型的 c 与供体实例数）。

## 4. B 与 C 的表

全部表格见 [out/tables.md](server/out/tables.md)（由 `counts.json` 渲染；B1 总量、B2 组规模、B3 c_w、B4 供体池；C 对每个模型、每个 s 给出 a–d）。摘要：

| | SF | WF |
|---|---|---|
| recordings / 窗口 / G | 59 / 474 / 59 | 58 / 459 / 58 |
| 各城市 G（LV / BOS / PIT / SG） | 20 / 16 / 14 / 9 | 20 / 16 / 13 / 9 |
| 每组窗口数 min / 中位 / max | 1 / 8 / 20 | 1 / 8 / 20 |
| 窗口最多的组占比 | 0.0422（20/474） | 0.0436（20/459） |
| Σc_w（核对） | 9,516 ✓（车辆 5,323 / 行人 4,163 / 自行车 30） | 9,025 ✓（4,534 / 4,463 / 28） |
| 供体实例（20 帧有效、非 ego） | 18,048 | 17,746 |
| 去重供体轨迹（recording + token） | 11,995 | 11,840 |
| 跨窗口类型冲突的去重轨迹 | 0 | 0 |

C 的 T / D 组数（每个城市内按组标识升序取前 n_T）：

| s | SF T 组 | SF D 组 | WF T 组 | WF D 组 |
|---|---|---|---|---|
| 2/3 | 39 | 20 | 39 | **19（<20）** |
| 3/5 | 35 | 24 | 35 | 23 |
| 1/2 | 30 | 29 | 30 | 28 |

- 所有组合下 T 组数都 ≥ 20。按城市看，每个城市的 n_T 都 < 20（单城最多只有 20 个组）。
- 没有只有一个组的城市，也没有空城市。
- 按规定，这里的组数只是分配上限，本步没有做任何匹配。

## 5. 需要人工决定的事项

1. **窗口集合的口径**：任务书写的是“data/{SF,WF}/ 下的 scene_id，应分别为 474 与 459 个”，但该目录下每个模型各有 994 个 scene_id。474/459 是其中 N > K 的窗口（与 H 结构核对、Σc_w 完全吻合），本轮按此口径执行，请确认。
2. **起止时间口径**：本轮用的是每个 recording 实际下载的那一个 DB 分片的 lidar_pc 时间区间（60–851 s）。原始 log 的其他分片没有下载，所以整个 log 的完整区间不可得。如果规则 c 本意是整个 log 的区间，重叠判定可能不同；要取得完整区间需要下载，本轮没有做。
3. **规则 a/b/c 都没有产生关系**：G 等于 recordings 数。分区本身就是按 vehicle-day 每天只取 1 个 recording（NEW_DATA_PARTITION 的 `independence_unit`），所以规则 a 在这批数据上不可能成立。由此 C 的拆分实际上是按 recording 名 SHA256 排序的确定性拆分。
4. **供体池口径**：本轮把每个窗口中全部非 ego 的 pool 行（Top-K 内外都算）中 20 帧都有效的计为供体实例。是否只算截断外的行，或另加其他条件，需要确认。
5. **截断外候选的类型**：取最后一个有效帧的 one-hot。实测类型在帧间从不变化，所以取哪一帧对计数没有影响。
6. **WF 在 s = 2/3 时 D 组数为 19（<20）**；自行车各格的计数很小（总计 SF 30 / WF 28），部分 city×type 的比值为 0 或无定义（“—”）。具体数值见 tables.md。
7. **SF 独有的 recording**：`2021.09.09.18.47.17_veh-45` 只出现在 SF 中，因此两个模型在 pittsburgh 的组数不同（14 对 13），拆分结果也随之不同。

## 6. 文件

本机 `outputs/composition_meta_v1/`：
- `report.md`
- `code/`：meta_count.py、render_tables.py、snapshot.sh，均为本轮新写，没有复制既有脚本。
- `env/`：52950 前后记录。
- `server/`：服务器目录的完整副本，包括 out/、snapshots/、env/、pids.txt、日志和 SHA256SUMS。复制后 21 个文件逐一核对 SHA256，全部 OK。

主要输出 SHA256：

| 文件 | SHA256 |
|---|---|
| out/counts.json | feb975901524fb46105b2577812d752348f7e3a19b721e2d76685c4599ecebb1 |
| out/recordings.csv | a8c4d64c01db3c4746e81770aa4528859ae2e77636844971709dfbe143ff74e1 |
| out/edges.csv | dd9fad0a7527becef38747aa8d9bd8a2c99ffb13ac341969eda8b975b2038c93 |
| out/db_metadata.csv | 12b11806048cb52afe98e08c96a720bff1635df52b0b87698ee11bd3635026d2 |
| out/windows.csv | a438179b1c72433346b4db6629d97f7efcfbde5259ca4c42ea2bbfe2d9134807 |
| out/tables.md | 5cdaff5732333bca2028ce2ecf9d35df44f6510c209044ee8f8bc5f95d2eb164 |
| out/files_read.csv | f12457aaf35242d9c9bba90a5ebdccb89fc93fe6afd4c4bee58b3a39f3afa7b0 |

本轮到此结束，不自动开始其他工作。
