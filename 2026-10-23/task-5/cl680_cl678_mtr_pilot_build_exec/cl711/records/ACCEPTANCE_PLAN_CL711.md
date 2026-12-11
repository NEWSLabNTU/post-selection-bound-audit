# CL711 验收计划（派发 65f32a98；第一次运行前定稿）

所有检查都在同一个脚本里：`cl711/code/cl711_map_counts.py`，sha256 `2da0e8830c7a9500d058d7331372370d872ca8c0d3f7e6dc57ec0c02c07bb268`。

- **自检：** `selftest` 子命令。
- **计数：** `count` 子命令，外面套 A 段的运行器 `code/run_measured.py`（`19f78dad…`）来执行 3 h 上限、记录优先级与资源。
- **行号：** 都是部署版 `base_dataset.py` `c190bd89` 的行号，即 243 上实际导入的那一份。字节取自 cl471 #0158 FIXTURE，存于 `cl711/records/deployed_base_dataset_c190bd89.py.txt`。
- **参数：** 由脚本从配置读出并打印在 `PARAMS` 行，不手抄。
  - MTR 读取配置 `c8e7364b…`（经 `plan_a.json` `38fbdbe7…` 绑定）：point_sampled_interval、vector_break_dist_thresh、num_points_each_polyline、max_num_roads、center_offset_of_map、max_points_per_lane。
  - Wayformer 读取配置 `e53e3ffa…`：center_offset_of_map、map_range。

| 行 | 性质 | 对照值来源 | 必须通过的用例 | 只改一个字段、必须失败的用例 |
|---|---|---|---|---|
| Q1 | 每个样本按构建自己的距离与排序（901–902 段中心，904–911 参照点 = 位置加上按 +heading 旋转的 center_offset，913 距离，916 argsort），报第 256 位与第 768 位的那一段的距离；分按样本键与按场景中位数两行，各报 p0/p5/p25/p50/p75/p95/p100 | 代码与配置 | 1,000 个孤立单点段，到参照点的距离为 2k+1：d256 = 511，d768 = 1535，两种位姿 (0,0,0) 与 (5,−7,π/2)；另把原生 `get_manually_split_map_data` 跑在同一合成样本上，前 768 段的中心与每段有效点数须与我的排序逐位相同 | 参照点换成对象自身位置，d256 须不同（541 ≠ 511） |
| Q1 另核（U4） | 每个样本按这个排序取的前 768 段与产物 `map_polylines_center`、`map_polylines_mask` 逐位相同。中心 xy 在智能体坐标系，容差 = max(1e-3 m, 4 × 场景最大坐标处的 float32 间距)；每段有效点数精确相等。报不符的样本数与行数、最大中心差、差 > 0.5 m 的行数、用到的最大容差、产物位姿与原生位姿的最大差 | 产物 | 同 Q1 的原生对照（合成样本上 0 不符） | 同 Q1 |
| Q2 | 每个样本留下的段的有效点里，落在 Wayformer `get_map_data` 方框内的占比（750–752：严格小于，|x−off_x|<map_range 且 |y−off_y|<map_range，智能体坐标系）；上限 768 取产物全部 768 行，上限 256 取前 256 行（产物保持 argsort 次序，由 U4 核实） | Wayformer 读取配置 | 10 个点，7 个在框内：占比 0.7；原生 `get_map_data` 在同样的点上给出 7 个框内有效点 | 半边长改为一半：占比须不同 |
| Q3 | 每段有效点数（1–20）的分布，按类型列（第 270 行写入的 polyline_type id；产物里是 941–947 的 one-hot）分开。两套口径：(a) 截断前的全部候选段，每个场景一次；(b) 每个样本留下的段。每类另报 ≤2 点的段数与占比，以及混类段数（有效点不止一种类型，计在首点类型下） | 代码 | p5 的合成折线（45、20、1 点，间距 0.5 m，片间跳 >1 m）：直方图 {20:3, 5:1, 1:1} | 断开阈值改为 0.1：66 段，全部 1 点 |
| Q4 | 转换后的场景在 preprocess 之前：每个地图元素取 preprocess 会取的那个数组（238–264），按类型 id 报每条的点数与相邻点 xy 间距的分位数、间距 > 阈值的个数；车道（id 1–3）另报点数 ≥ max_points_per_lane 的条数与占比（这些不重采样，239），以及其中间距 > 阈值的个数与占比；原始类型字符串到 id 的对照与条数全部列出 | 场景文件 | 30 点、间距 0.5：29 个间距、中位数 0.5、>阈值 0 个 | 间距改为 1.5：>阈值 29 个 |

## 未列的性质（执行方自加）

| 行 | 性质 | 防的损失 |
|---|---|---|
| U4 | 见上表 Q1 另核 | 计数用的排序与构建不同，Q1、Q2、Q3(b) 就不是产物里的东西 |
| U5 | 产物样本按 `center_objects_id` 对到原生 `get_interested_agents` 的输出，报对不上的个数，以及 ≤768 候选段而跳过的样本数（这些样本没有第 768 位） | 样本错配，或有样本漏数而没写明 |
| U6 | 每个场景经过 A 段的守卫读取（读前核 SHA，读后核 scenario_id）；报 scene_reads_verified 是否等于场景数 | 读到的不是 A 段那一批场景 |

## 运行顺序

全部在 243 的 `/mnt/disk1/thsxw/cl680_mtr_pilot/cl711/` 下：
1. **自检：** `selftest`，输出写文件。
2. **冒烟：** 前 5 个场景，`--limit-scenes 5`，输出目录 `cl711/smoke`。冒烟只演练流程，结果不作报告用的数。
3. **全量：** 1,416 个场景、全部样本，不抽样，输出目录 `cl711/out`，用运行器套 3 h 上限。
4. **状态查询：** 只读。

每一步都在服务器上脱离会话运行，降优先级（nice 19、ionice -c2 -n7）、单进程，输出写进文件。

产物只读五个字段：`map_polylines`、`map_polylines_mask`、`map_polylines_center`、`center_objects_world`、`center_objects_id`。不打开任何与未来轨迹有关的字段。输出只有计数、距离与占比的统计。
