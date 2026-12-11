# CL447 补充 12：选择差异的只读刻画

- 派发：`cl487_cl447_build_on_142/PROMPT_CL447_SUPPLEMENT_12.md`，SHA-256 `0c56fd439b983241d1ed872f43a512b1c601e93d9cf7aa986cf9ebd5e2465c9b`。
- 本文件取代 `REPORT_CL447_SUPPLEMENT_12_PREDELETE.md`（`930a3ae4fa8cf6548d74c26cbf6b3dfc1de79287bf2305a25269d49512dd2788`，原文件不改）。改动有三处：记录用户的保留决定；更正第 3 节一处说得过头的描述（见 5.2）；更新状态。
- **状态：第 1–4 项完成。v3g 已启动。第 5 项没有执行：用户在对话里答复“Keep it for now”，所以 `/tmp3/thsxw_wf/cl447_b142/` 原样保留，什么都没有删。** 以后若删除，需要用户另行确认，并另出一份记录。
- 范围：只有批次 0001 的两份产物（243 的参照、142 的候选）和它们的训练划分源场景。
- 附表：`REPORT_CL447_SUPPLEMENT_12_TABLES.md`，A 表逐条列 570 条，B 表逐条列 414 条。

## 0. 结论

1. **换掉的智能体全部在当前帧无效，距离值全部是 1e10。** 570 条样本里共换了 2,200 个次（两边各 1,100），当前帧有效的为 0 个、0 条样本。属于派发里的第一种情况。
2. **这些“填充项”不是空槽。** 2,200 个次全部是历史 21 帧中至少有一帧有效的真实智能体，换掉它们会改变模型看到的历史轨迹。其中 838 个次最后一次出现时离中心智能体不到 50 m，54 个次不到 10 m。
3. **智能体的并列全部是 1e10。** 换序和换人涉及的 6,864 个槽位，两边的距离值都恰为 1e10。本批 15,772 条样本的候选里，没有任何一对有限距离并列。
4. **地图相反：414 条的并列全部是有限距离，没有一个是 1e10。** 862 个换序位置上，两边的距离相同，x、y 和掩码逐字节相同，不同的是方向列或类型列。其中 406 个是只有 1 个有效点的短段，456 个是多点折线段。
5. **报告 11 §2.5 有两处错误，在此更正**（见第 5 节）。审查记录 `GATE_CL447_S10_S11_AND_RULINGS_1446.md` 第 4 行沿用了它们。

“对当前有效的智能体是确定的”只在本批得到观察上的支持，代码并不保证：第 624 行没有并列时的次序规则，别的批次若出现有限距离并列，仍可能不同。其余 19 批没有查。

### 需要审查方知悉：源场景里含有训练划分的未来帧

距离值是按派发允许的“从源场景重算”得到的：用未改动的原生 `preprocess` 读训练场景。

- 场景文件含全时长轨迹，`preprocess` 会整体载入内存，它的目标筛选也用到未来帧。
- 传给 `get_agent_data` 的未来数组已置零。脚本没有读两份 H5 的任何未来数据集，也没有输出或比较未来值。
- 没有接触开发集、确认集、封存集和 WOMD。

我按“训练场景不属于本任务所说的真值”理解。若审查方的定义不同，请裁定是否要登记。

## 1. 570 条“集合不同”的样本

脚本从两份 `provenance.jsonl` 的 `slot_object_ids` 重新找出这些样本，与 `compare_v1.json` 核对了条数：槽位不同 1,963，其中集合不同 570、只是换序 1,393；地图不同 414。四个数都相等。

| 项 | 值 |
|---|--:|
| 样本数 | 570（来自 83 个场景） |
| 只在参照中出现（个次） | 1,100 |
| 只在候选中出现（个次） | 1,100 |
| 当前帧有效 | 0 个次，0 条样本 |
| 当前帧无效 | 2,200 个次，570 条样本 |
| 距离值恰为 1e10 | 2,200 |
| 历史中至少一帧有效 | 2,200 |
| 截断处（第 32 与第 33 名）并列于 1e10 的样本 | 570 |
| 当前帧有效数小于 32 的样本 | 570 |

每条样本每边换掉的个数：

| 个数 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|--:|--:|--:|--:|--:|--:|--:|
| 样本数 | 294 | 140 | 74 | 25 | 27 | 1 | 9 |

最后一次有效时离中心智能体的距离（取自产物的 `obj_trajs_last_pos`，中心坐标系）：

| 距离（m） | <10 | 10–30 | 30–50 | 50–100 | ≥100 |
|---|--:|--:|--:|--:|--:|
| 个次 | 54 | 368 | 416 | 901 | 461 |

“距离值”与“有效性”的来源：

- 有效性：各自产物的 `obj_trajs_mask[槽位, 20]`。与源场景的有效位逐个比较，2,200 个全部相同。
- 距离值：在 142 上对源场景运行未改动的原生代码，记录第 624 行 `argsort` 的实际入参（float64）。这样复现的前 32 名与候选的 provenance 在 15,772 条上逐条相同。**没有读不准的值。**
- 243 当时的入参没有观察过。间接证据有三项：参照的次序在这些距离值下全部非降；两边所选距离值的多重集全部相同；两边共有的 50,193 个次智能体在四个历史数据集（`obj_trajs`、`_pos`、`_last_pos`、`_mask`）上按 ID 比较逐字节相同。

逐条记录：`evidence/s12/out/set_diff_records.jsonl`、`set_diff_agents.csv`，以及附表 A。

## 2. 智能体汇总

| 项 | 集合不同（570 条） | 只是换序（1,393 条） |
|---|--:|--:|
| 内容不同的槽位 | 2,005 | 4,859 |
| 两边距离都恰为 1e10 | 2,005 | 4,859 |
| 涉及空槽 | 0 | 0 |
| 所有不同槽位都是 1e10 的样本 | 570 | 1,393 |

**距离并列是否全部发生在 1e10：是（就智能体而言）。**

全批 15,772 条的背景（描述）：

| 项 | 样本数 |
|---|--:|
| 候选数超过 32，发生截断 | 13,422 |
| 其中当前帧有效数超过 32（在有效智能体之间截断） | 12,621 |
| 其中当前帧有效数不超过 32 | 801 |
| 截断处并列，且并列值为 1e10 | 622 |
| 截断处并列于有限距离 | 0 |
| 候选中任意位置有有限距离并列 | 0 |
| 有效智能体的距离恰为 1e10 | 0 |
| 被选中的有效智能体集合在两份产物间不同 | 0 |
| 有效智能体所在槽位在两份产物间不同 | 0 |

- 截断处并列的 622 条中，有 570 条在两台机器上选了不同的集合，其余 52 条选了相同的集合。
- 在有效智能体之间截断时，第 32 与第 33 名的最小间距是 6.53e-5 m（`train-s02-batch-0001_sample-0-716-16`）。

## 3. 414 条地图换序的样本

距离值由两份产物按第 784–787 行的公式各自重算。候选一侧与源场景重算时第 788 行的实际入参逐位置相等，414 条均通过。

| 项 | 值 |
|---|--:|
| 换序位置 | 862 |
| 两边距离相同 | 862 |
| 并列值为 1e10 | **0** |
| 并列值为有限距离 | **862** |
| 两边 x、y 与掩码逐字节相同 | 862 |
| 不同的并列值 | 427 个，范围 45.588–1,009.734 |
| 两边距离序列完全相同的样本 | 414 |

距离值是 30 个点到偏移点的距离之和除以有效点数。补零的点也计入和，所以它不是以米计的平均距离，可以很大。逐条的值见附表 B 与 `map_diff_records.jsonl`。

不同的列：

| 列的组合 | 位置数 | 含义 |
|---|--:|---|
| 3,4 | 498 | 方向 x、y |
| 3 | 22 | 方向 x |
| 4 | 12 | 方向 y |
| 15,16 | 318 | 类型独热：6（白色虚线）与 7（白色实线或人行道边） |
| 3,4,16,27 | 12 | 方向，加类型独热 7 与 18（人行横道） |

按有效点数再分（`code/s12/map_tie_points_v1.py`，只读）：

| 折线段 | 位置数 | 只有方向不同 | 只有类型不同 | 方向与类型都不同 |
|---|--:|--:|--:|--:|
| 1 个有效点 | 406 | 392 | 2 | 12 |
| 多个有效点（至少两个不同的 x、y） | 456 | 140 | 316 | 0 |

- 456 个多点段里，198 个是满 30 点的段。这些是 x、y 序列完全相同、方向或类型不同的折线段。
- 406 个单点段只说明两段各有一个点落在同一处，不能说明两条折线重合。
- 414 条样本里有 187 条的换序位置全部是单点段。
- 这些段的来源（切段、共用端点或地图里的重复要素）没有查。产物中的 z 在排序后被置零，所以“相同”只对 x、y 而言。

全批背景：

- 地图发生截断的 2,791 条，截断处全部并列于 1e10（空折线段），没有一条在有限距离处截断。这些并列没有在产物里造成差异。
- 候选中有有限距离并列的样本共 1,069 条，其中 414 条的产物不同。

570、1,393、414 三组的并集恰为 2,328，即报告 11 中全部不同的样本；智能体与地图两类重叠 49 条。

## 4. `base_dataset.py` 原文

全文件 SHA-256 由 `code/s12/excerpt_base_dataset.py` 先核后抄。

```text
# base_dataset.py sha256 c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3
# lines 610-630
 610          obj_trajs_last_pos = np.zeros((num_center_objects, num_objects, 3), dtype=np.float32)
 611          for k in range(num_timestamps):
 612              cur_valid_mask = obj_trajs_mask[:, :, k] > 0
 613              obj_trajs_last_pos[cur_valid_mask] = obj_trajs_pos[:, :, k, :][cur_valid_mask]
 614  
 615          center_gt_final_valid_idx = np.zeros((num_center_objects), dtype=np.float32)
 616          for k in range(center_gt_trajs_mask.shape[1]):
 617              cur_valid_mask = center_gt_trajs_mask[:, k] > 0
 618              center_gt_final_valid_idx[cur_valid_mask] = k
 619  
 620          max_num_agents = self.config['max_num_agents']
 621          object_dist_to_center = np.linalg.norm(obj_trajs_data[:, :, -1, 0:2], axis=-1)
 622  
 623          object_dist_to_center[obj_trajs_mask[..., -1] == 0] = 1e10
 624          topk_idxs = np.argsort(object_dist_to_center, axis=-1)[:, :max_num_agents]
 625  
 626          topk_idxs = np.expand_dims(topk_idxs, axis=-1)
 627          topk_idxs = np.expand_dims(topk_idxs, axis=-1)
 628  
 629          obj_trajs_data = np.take_along_axis(obj_trajs_data, topk_idxs, axis=1)
 630          obj_trajs_mask = np.take_along_axis(obj_trajs_mask, topk_idxs[..., 0], axis=1)
# lines 780-795
 780              (num_agents, 0, max_points_per_lane))
 781          batch_polylines = np.concatenate(polyline_list, axis=1)
 782          batch_polylines_mask = np.concatenate(polyline_mask_list, axis=1)
 783  
 784          polyline_xy_offsetted = batch_polylines[:, :, :, 0:2] - np.reshape(center_offset, (1, 1, 1, 2))
 785          polyline_center_dist = np.linalg.norm(polyline_xy_offsetted, axis=-1).sum(-1) / np.clip(
 786              batch_polylines_mask.sum(axis=-1).astype(float), a_min=1.0, a_max=None)
 787          polyline_center_dist[batch_polylines_mask.sum(-1) == 0] = 1e10
 788          topk_idxs = np.argsort(polyline_center_dist, axis=-1)[:, :num_of_src_polylines]
 789  
 790          # Ensure topk_idxs has the correct shape for indexing
 791          topk_idxs = np.expand_dims(topk_idxs, axis=-1)
 792          topk_idxs = np.expand_dims(topk_idxs, axis=-1)
 793          map_polylines = np.take_along_axis(batch_polylines, topk_idxs, axis=1)
 794          map_polylines_mask = np.take_along_axis(batch_polylines_mask, topk_idxs[..., 0], axis=1)
 795  
# lines 905-920
 905  
 906              center_offset_rot = common_utils.rotate_points_along_z(
 907                  points=center_offset_rot[:, None, :],
 908                  angle=center_objects[:, 6]
 909              )
 910  
 911              pos_of_map_centers = center_objects[:, 0:2] + center_offset_rot[:, 0]
 912  
 913              dist = np.linalg.norm(pos_of_map_centers[:, None, :] - polyline_center[None, :, :], axis=-1)
 914  
 915              # Getting the top-k smallest distances and their indices
 916              topk_idxs = np.argsort(dist, axis=1)[:, :num_of_src_polylines]
 917              map_polylines = batch_polylines[
 918                  topk_idxs]  # (num_center_objects, num_topk_polylines, num_points_each_polyline, 7)
 919              map_polylines_mask = batch_polylines_mask[
 920                  topk_idxs]  # (num_center_objects, num_topk_polylines, num_points_each_polyline)
```

## 5. 对报告 11 §2.5 的更正

不改已交付的报告 11，以本节为准。

| 报告 11 的说法 | 更正 |
|---|---|
| 第 624、788、916 行的排序造成差异 | 只有第 624、788 行被执行。第 916 行属于 `get_manually_split_map_data`，本配置 `manually_split_lane=false`，不会走到，而且那里也没有 1e10 的赋值。本次运行观察到的 `argsort` 只来自第 624、788 行。 |
| 并列来自“无效项的距离统一赋为 1e10” | 只对智能体成立。地图的 414 条全部是有限距离并列（x、y 相同的单点段或多点段），与 1e10 无关。 |

两台机器排序实现不同（AVX-512 与 NEON）仍是推断，本次没有检验。

### 5.2 对删除前版的更正

| 删除前版的说法 | 更正 |
|---|---|
| 862 个并列位置都是“几何完全重合的折线段” | 说得过头。写那句话时没有看有效点数。实际 406 个是单点段，只是一个点重合；456 个才是 x、y 序列相同的多点段。计数与距离值不变，附表不受影响。 |

## 6. 核对范围

脚本在运行前冻结，见 `FROZEN_SHA256SUMS_S12.txt`。主脚本 `code/s12/characterise_v1.py`，SHA-256 `9179c3a37372419deb82493f08d3eab34b11e958f87b1f172e3ae55a806fd9db`，运行前后相同。运行时间 15:12:17–15:39:06，退出码 0，失败项 0。

| 核对 | 比较的项数与内容 | 结果 |
|---|---|---|
| C0 身份 | 8 个文件的 SHA：`base_dataset.py`、参照 H5 与 provenance、候选 H5、`compare_v1.json`、读配置、场景清单、映射 | 相等 |
| C1 条数 | 4 个：1,963、570、1,393、414 | 相等 |
| C2 输入与覆盖 | 1,416 个场景 SHA；15,772 个组各一次；场景错误 0 | 相等 |
| C3 复现 | 15,772 条的前 32 名与候选 provenance | 相等 |
| C4 有效性 | 2,200 个次：产物掩码与源场景 | 相等 |
| C5 地图距离 | 414 条：候选产物重算与原生入参 | 相等 |
| 附表 | 6 个总数与 `summary.json` | 相等 |
| 地图补查 | 862 个位置：x、y 与掩码两边相同，不同的列与已列出的相同；另核对列表文件 SHA | 相等，不一致 0 |

地图补查的脚本 SHA-256 为 `4318ae6a55997ee8bcf75608d776379a0b22e79592536e028ce433f98dfd7281`，运行前冻结（`FROZEN_SHA256SUMS_S12_MAP_POINTS.txt`）。它只读地图的两个数据集，不在 142 上写任何文件，也没有重算两份 H5 的 SHA。原始输出 `raw/s12/map_tie_points_stdout.txt`，SHA-256 `40a2b8d53db654083460598310fe2be5afb28deb1c6571e989e1e63ea8485fa8`。

没有比较或查看的：

- 其余 19 批；
- 243 当时的排序入参；
- 未来数据集；
- 其它数据集按 ID 对齐后是否相同（按 ID 只比了上述四个历史数据集，且只在 1,963 条槽位不同的样本内）。

运行前的测试：9 项合成用例，另在前两个训练场景上做功能冒烟（只打印行号与形状，不做比较），全部通过。原始输出 `raw/s12/d1_tests.txt`。

原始输出：

- `evidence/s12/out/`，`summary.json` SHA-256 `ac14da43fc9bb4ac04a2e944b3a087e1d08a48248da62ebbccf52583bfe9393e`；
- `evidence/s12/stdout`、`stderr`、`rc`、`sha_before`、`sha_after`；
- 142 全部调用的日志在 `remote/ssh142_log/`。

一次非核对类的故障：第一次取回命令 `remote/s12_s3_fetch.sh` 因同时重算两份 23.9 GB H5 的 SHA，超过 280 秒而超时，归档没有输出。处理时没有改原文件：另存 `s12_s3b_fetch.sh`（只去掉两行 SHA 计算）取回，参照的 SHA 另用 `s12_s4_refhash.sh` 单独算。两次输出都保留：`raw/s12/fetch*`。候选 H5 的 SHA 在第一次已经算出，仍为 `6c8732e0…`；参照 H5 在 15:49:17 仍为 `a60b7cca…`（`raw/s12/refhash_before_delete.txt`）。

## 7. v3g 启动时的三份代码核对

0011 第 3 次尝试 PASS：

- 回执 SHA-256 `56ca7227927cd0b0007c678f4d8a49649d8fb4807cd2b6d5181a5223d72bfb29`，副本 `evidence/s12/BATCH_RECEIPT_0011_attempt3.json`；
- 15,776.1 秒，H==S 为 34,902，XCHECK 通过；
- 14:02:11 起是单路（驱动事件表中此后没有别的外壳启动）；旧驱动 v3e 于 15:22:36 退出。

启动脚本由 `code/make_launch_v3g.py` 从 `code/versions/SHA256SUMS.txt`（`598cdf8ff1606a2ba8ea5958159ee747b781d0b50a2172a71c0c7f4244e7e97e`）生成，生成物 `raw/launch_v3g_generated.sh`（`f68e73ec67f37f9893f464721b2f90f8b47fead6e6a8b71639300375dc1052a3`）。243 上的输出（`raw/v3g_launch_output.txt`，`0d7cf3c93ddd48a698c43c603763ecd935f2e6dfe261101d12e686fe8f69c72a`）：

```text
0011 PASS
CODE3 check against code/versions/SHA256SUMS.txt
code/run_full_wayformer_h5.py: OK
code/verify_full_h5_wf.py: OK
code/wf_native.py: OK
CODE3_OK
code/wf_driver_v3g.py: OK
inputs/wf_config_v5g.json: OK
LAUNCHED_V3G
```

243 时钟 15:53:52 复查：驱动与两路 WRITE 仍在跑，15:33 之后没有失败事件（`raw/s12/s243_state_kept.txt`）。当时 1 分钟负载 59，15:49 曾到 82，swap 基本用尽（剩 244 kB），仍有被外部终止的风险。

243 时钟 15:36:42 查进程：驱动 pid 1991238（`wf_driver_v3g.py`，配置 `ff5603c2…`）在跑；0013、0014 的 WRITE 自 15:33:20 在跑。依据 `raw/s12/s243_state.txt`。243 时钟约慢 3 分钟。

## 8. 目录与 du（保留，未删除）

对象只有 `/tmp3/thsxw_wf/cl447_b142`（目录，属主 thsxw，inode 147849236，不是符号链接）。

```text
28717740032  /tmp3/thsxw_wf/cl447_b142            (du -sh: 27G)
28713926656  /tmp3/thsxw_wf/cl447_b142/mnt_disk1
    3727360  /tmp3/thsxw_wf/cl447_b142/runs
      77824  /tmp3/thsxw_wf/cl447_b142/tools
```

- 完整目录 `raw/s12/listing_before.tsv`：1,680 项（66 个目录、1,614 个文件），SHA-256 `7a044d362c33cdf9c3d9aa44480a2f878479a72d62ea6ba8178d5100bae0c394`，全部属于 thsxw。隔几分钟取的两次相同。
- 没有符号链接、硬链接、其下的挂载点；本账号没有进程在用它。
- `/tmp3/thsxw_wf` 与 `/home/thsxw/cl464` 内没有指向它的符号链接。`/home/thsxw/cl464` 内的文本文件没有引用它（不含虚拟环境与数据文件）；别的位置没有扫。
- 原始输出 `raw/s12/pre_survey.txt`。

用户决定保留之后，15:56:47（142 时钟）又列了一次：

- inode 仍是 147849236，`du -sB1` 仍是 28,717,740,032；
- 完整目录 `raw/s12/listing_kept.tsv` 与删除前那次逐字节相同，SHA-256 `7a044d362c33cdf9c3d9aa44480a2f878479a72d62ea6ba8178d5100bae0c394`；
- 原始输出 `raw/s12/kept_listing.txt`。

没有“删除后”的列表，因为没有删除。目录里的 `NOT_FOR_TRAINING.txt` 仍在：**这份候选产物不得用于训练。** 以下供以后决定是否删除时参考。

若删除会失去什么：

| 内容 | 文件数 | 另有副本吗 |
|---|--:|---|
| 工具、运行记录、候选产物除 H5 外的文件、计划与配置 | 145 | 有：`evidence/s12/cl447_b142_evidence.tar.gz`，SHA-256 `30a0c840390ceaaa2d5f3cb5b3547e83dc56a1ebcdb0df6d492cd2e3ed6a87c2` |
| 243 输入的副本（场景、代码、映射等） | 1,451 | 有：原件在 243。补充 11 转运时按 SHA 核过，这次只按路径对上 |
| 比较脚本测试用的合成小 H5 | 17 | 没有，可由已归档的测试脚本重新生成 |
| 候选 `0.h5`（23,854,441,378 B） | 1 | **没有。** 删除后本次刻画只能先在 142 上重建才可重跑 |

参照产物 `/tmp3/thsxw_wf/data/train-s02-batch-0001-wayformer-full-a2/` 不在此目录内，不删。

## 9. 本任务没有做的事

没有改任何已有代码、数据或产物；没有删除任何东西。142 上只在本任务目录内新增了 `tools/s12/` 与 `runs/s12/`。没有用显卡、sudo、工作流或子代理，没有动 VPN 和别人的进程。243 上只有一次按条件启动 v3g 和若干只读查询。

顺带看到、未作处理：142 的 `nvidia-smi` 报 `WARNING: infoROM is corrupted at gpu 0000:01:00.0`（例如 `raw/s12/d1_tests.txt`）。本任务不用显卡，是否影响在该机上的训练请相关会话判断。
