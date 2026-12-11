# CL208 00008 确定性门停止与只读定位报告

**状态：STOP_DETERMINISM；100 分片全量处理未完成。** 先用 CL206 路径在新目录生成 00008，因 `0.h5` 和 `file_list.pkl` 两个完整文件的 SHA 都不等于 pilot，按 brief 第 3 项停止。其他 99 个分片未启动，DONE 数为 0，没有启动 8 路批量任务。

用户追加的四项定位已只读完成；没有再次运行转换或原生预处理，没有修改、规范化覆盖或重排任何产物。下面同时区分文件字节、序列化表示、记录键顺序和真实样本身份，避免把它们混为一谈。

## 一、00008 两次转换出的场景文件是否逐字节相同，差异在哪些字段

对 summary 中全部 **472 对场景 pickle**逐个读取原字节比较，文件名集合一致，两边场景 pickle 合计均为 **329,588,627 B**：

- **77 对逐字节相同；395 对逐字节不同。**
- 反序列化后逐字段比较：**字段值、数组 dtype / shape / 值字节、列表顺序、字典键顺序均未发现差异**。
- 用只读 pickle opcode 跟踪定位到两处 **set 成员的序列化顺序**：

| 字段 | 出现序列化顺序差异的场景数 |
|---|---:|
| `metadata.number_summary.object_types` | 341 |
| `metadata.number_summary.num_traffic_light_types` | 232 |
| 两者并集 | 395 |
| 两者交集 | 178 |

两个集合的成员值完全相同。只在内存中把这两类集合转换成规范顺序后，**395/395 原先不同的场景重新序列化内容相同**；未写回文件。因而这里的字节差异已定位为集合序列化顺序差异，而非轨迹、地图或 summary 数值变化。它不是字典键顺序变化。

辅助文件 `dataset_summary.pkl` 的 SHA 不同；`dataset_mapping.pkl` 逐字节相同。raw_identity 和 conversion_stats 含输出路径 / 耗时，不计入“场景 pickle”的 472 对比较。

逐场景哈希对照表的聚合 SHA 为 `8ce638a26c5a7d4c37d31b0d4a1e2f8f5641ec623e3690c46ae9fe7cd751e66e`；交付不展开场景 ID 或逐对象明细。证据为 `detailed_diagnostic.json`、`pickle_set_diagnostic.json` 及对应只读脚本。

## 二、H5 样本成员和顺序；逐字段数值差异

### 成员与顺序

将真实样本身份定义为 **(scenario_id, center_objects_id)**，不只用原生生成的记录键：

| 核对 | 结果 |
|---|---|
| 两边样本数 | 1,801 / 1,801 |
| 真实身份集合、重复 | 集合完全相同；两边均无重复身份 |
| H5 记录键集合 | 相同 |
| H5 默认键迭代顺序 | 相同 |
| file_list 中记录键顺序 | 相同 |
| 写出顺序中真实目标身份 | **不相同：1,323 / 1,801 个位置对应不同目标** |
| rev11 洗牌后的记录键顺序 | 相同；两边采用同一 NumPy 初始状态与原生一次洗牌 |
| rev11 洗牌后的真实目标身份顺序 | **不相同：1,323 / 1,801 个位置不同** |

所以，“成员相同”成立，“成员和顺序完全一致”不成立。相同 `record_key` 在两份文件中可能指向不同目标；只比较根目录、记录键和顺序的清单不足以发现这种换序。

按真实身份对齐后，**22 个字段 × 1,801 个样本 = 39,622 个 H5 数据集**的名称、dtype、shape 和值字节全部一致，0 个差异。这里没有执行模型前向。这不等于完整 HDF5 文件字节一致，也没有替代 brief 的 SHA 门。

### 统计定义

- “原记录位置”按相同记录键比较，尚未对齐真实目标；出现的大差异包含目标换序，不能解释为同一样本的数值漂移。
- 绝对差：`abs(new − pilot)`；相对差：`abs(new − pilot) / abs(pilot)`。两边均零时取 0；pilot 为零而 new 非零时为 **∞**。采用 CL206 为参照，不用任意 epsilon 隐去零分母。
- 数值不同元素数按数值不相等统计，NaN 对 NaN 视为相同；另外记录每元素原始字节差异，包含 dtype、正负零或 NaN 表示。字符串字段只给不同元素数，绝对 / 相对差标为“—”。
- 表内统计覆盖全部记录；跨 dtype 但同 shape 的数值按 float64 比较，字符串按值比较。`center_objects_id` 有 154 个原位置记录的字符串 dtype 宽度不同，`kalman_difficulty` 有 10 个原位置记录 dtype 不同，均无 shape 差异，已纳入数值 / 字符串计数。身份对齐后这些 dtype 差异也均消失。
- 表中数值显示 12 位有效数字；完整浮点值、位级差异数、dtype 差异及零分母计数见 `detailed_diagnostic.json`。第一遍对不同 dtype 提前返回的统计已由聚焦只读复核修正，原始第一遍记录保存在 `detailed_diagnostic_v1_raw.json` 与 SSH 原文中。

### 模型输入字段

分类依据绑定的 `autobot.py`（SHA `ab3e1f1ef9b6859536c90eb6d817a854dd25780f3cc9b27f86cf0c22cb24a431`）第 354–366 行。`obj_trajs` / `map_polylines` 在实际前向取其 xy 切片并结合 mask；下表按完整存储字段统计，并未运行前向。

| 字段 | 元素总数 | 原记录位置：不同元素 | 最大绝对差 | 最大相对差 | 身份对齐：不同元素 | 最大绝对差 | 最大相对差 |
|---|---:|---:|---:|---:|---:|---:|---:|
| `map_polylines` | 267,412,480 | 43,444,183 | 901.949157715 | ∞ | 0 | 0 | 0 |
| `map_polylines_mask` | 9,221,120 | 537,302 | 1 | ∞ | 0 | 0 | 0 |
| `obj_trajs` | 22,125,285 | 3,146,599 | 996.385253906 | ∞ | 0 | 0 | 0 |
| `obj_trajs_mask` | 567,315 | 40,490 | 1 | ∞ | 0 | 0 | 0 |
| `track_index_to_predict` | 1,801 | 0 | 0 | 0 | 0 | 0 | 0 |

### 损失监督字段

依据 `autobot.py:380–383`；这些是训练真值，不是历史输入特征。

| 字段 | 元素总数 | 原记录位置：不同元素 | 最大绝对差 | 最大相对差 | 身份对齐：不同元素 | 最大绝对差 | 最大相对差 |
|---|---:|---:|---:|---:|---:|---:|---:|
| `center_gt_final_valid_idx` | 1,801 | 466 | 23 | 0.638888888889 | 0 | 0 | 0 |
| `center_gt_trajs` | 432,240 | 315,934 | 152.648727417 | ∞ | 0 | 0 | 0 |
| `center_gt_trajs_mask` | 108,060 | 6,156 | 1 | ∞ | 0 | 0 | 0 |

### 元数据及辅助上下文字段

包括 `kalman_difficulty`、身份、轨迹类别、世界坐标及供其他用途保留的上下文；它们不是上表的 AutoBot 前向输入字段。

| 字段 | 元素总数 | 原记录位置：不同元素 | 最大绝对差 | 最大相对差 | 身份对齐：不同元素 | 最大绝对差 | 最大相对差 |
|---|---:|---:|---:|---:|---:|---:|---:|
| `center_gt_trajs_src` | 1,458,810 | 967,302 | 39689.7539062 | ∞ | 0 | 0 | 0 |
| `center_objects_id` | 1,801 | 1,323 | — | — | 0 | — | — |
| `center_objects_type` | 1,801 | 0 | 0 | 0 | 0 | 0 | 0 |
| `center_objects_world` | 18,010 | 11,900 | 128.610107422 | ∞ | 0 | 0 | 0 |
| `dataset_name` | 1,801 | 0 | — | — | 0 | — | — |
| `kalman_difficulty` | 5,403 | 3,920 | 81.6702513516 | ∞ | 0 | 0 | 0 |
| `map_center` | 5,403 | 0 | 0 | 0 | 0 | 0 | 0 |
| `map_polylines_center` | 1,383,168 | 789,951 | 901.914007545 | ∞ | 0 | 0 | 0 |
| `obj_trajs_future_mask` | 1,620,900 | 236,038 | 1 | ∞ | 0 | 0 | 0 |
| `obj_trajs_future_state` | 6,483,600 | 3,992,728 | 239.127029419 | ∞ | 0 | 0 | 0 |
| `obj_trajs_last_pos` | 81,045 | 54,498 | 227.091033936 | 115898.053987 | 0 | 0 | 0 |
| `obj_trajs_pos` | 1,701,945 | 1,200,707 | 253.847488403 | ∞ | 0 | 0 | 0 |
| `scenario_id` | 1,801 | 0 | — | — | 0 | — | — |
| `trajectory_type` | 1,801 | 746 | 7 | ∞ | 0 | 0 | 0 |

位级计数的补充：原位置 `center_gt_trajs_src` 数值不同 967,302 个元素、原字节不同 967,380 个；原位置 `kalman_difficulty` 数值不同 3,920 个、原字节 / dtype 表示不同 3,922 个。**身份对齐后各字段数值与原字节差异均为 0**。

## 三、两次运行的进程数、线程设置与 NumPy BLAS

这里的进程数指 00008 转换 / 原生写出的**数据处理工作进程**，不包括 SSH、shell、日志包装器、只读诊断进程，也不把其他用户进程计入。

| 项目 | CL206 pilot | CL208 00008 |
|---|---|---|
| 并行分片数 | 1 | 1（门核对，尚未开启 8 路） |
| 转换工作进程数 | 1 | 1 |
| 原生缓存写出工作进程数 | 1 | 1 |
| 转换与写出关系 | 顺序运行，不重叠 | 顺序运行，不重叠 |
| 原生 writer 入口 | 直接 `W.native_write → ds.process_data_chunk(0)` | 同左；未调用 Pool |
| `OMP_NUM_THREADS` | 1 | 1 |
| `MKL_NUM_THREADS` | 1 | 1 |
| `OPENBLAS_NUM_THREADS` | 1 | 1 |
| `NUMEXPR_NUM_THREADS` | 1 | 1 |
| TensorFlow intra/inter op 设置 | 1 / 1 | 1 / 1 |
| DataLoader worker | 未建 DataLoader | 未建 DataLoader |

上述工作进程结构及环境变量有两次已执行 shell 和脚本作为证据：CL206 `run_pilot_241.sh` 与 CL208 `run_00008_gate.sh`。正式配置里的 `load_num_workers=4` 没有用于这两个直接原生写出调用；不能把它误报成 4 个处理进程。

两次使用相同的转换环境、相同的写出环境。本轮在相同环境变量下只读导入 / 查询，**没有运行数据转换或预处理**，获得：

| 阶段（两次相同环境） | NumPy | NumPy 实际加载的 BLAS | 当前查询线程数 |
|---|---|---|---:|
| 转换，Python 3.9.23 `env_stage0_py39_plan2` | 1.23.5 | OpenBLAS 0.3.20，pthreads，Prescott；`numpy.libs/libopenblas64_p-r0-742d56dc.3.20.so` | 1 |
| 写出 / 读取，Python 3.10.22 `unitraj_cu128` | 2.2.6 | OpenBLAS 0.3.29，pthreads，Haswell；`numpy.libs/libscipy_openblas64_-56d6093b.so` | 1 |

额外导入 SciPy 后，写出环境另加载 SciPy 自己的 OpenBLAS 0.3.28，同样为 1 线程；它与 NumPy 的 0.3.29 库分别记录，未混称为同一库。设置了 `MKL_NUM_THREADS=1` 不表示 NumPy 使用 MKL，此处 NumPy 实际加载 OpenBLAS。

**历史测量边界：**两次已退出的数据处理进程没有保存 `threadpool_info` 或内核线程数快照；因此表中 BLAS 库与实际线程数是同一环境、同一显式线程设置下的本轮只读查询，不能冒充两个历史 PID 当时的直接采样。历史可直接证明的是工作进程结构和 shell 中的 `*=1` 设置。Python 3.9 环境没有 threadpoolctl，本轮只读加载另一已存在环境中的纯 Python 检查模块；没有安装包或改变环境。

两个处理 shell 均未显式设置 `PYTHONHASHSEED`；本轮只读探测中该变量也未设置。writer 中的 NumPy / torch seed 操作发生在写出完成后、数据集构建前，不构成写出阶段集合顺序的固定措施。

证据：`blas_probes.json`、`py39_blas_probe.json`、两次执行脚本；完整库路径和检查模块 SHA 均保留。

## 四、file_list.pkl 仅统一路径前缀后是否相同

**仍不相同。** 只在内存把两边各自输出根前缀统一为 `<H5_ROOT>`，不改变记录顺序、目标顺序或数组轴，不写回文件：

| 核对量 | 结果 |
|---|---:|
| 条目数 | 1,801 / 1,801 |
| 记录键及顺序 | 相同 |
| 统一后的 H5 路径值 | 相同 |
| 仍有非路径字段差异的记录 | 1,587 |
| 剩余不同字段 | `kalman_difficulty` |
| 该字段逐记录矩阵累计元素数 | 26,667 |
| 不同元素 | 21,000 |
| 最大绝对差 | 81.6702513516 |
| 最大相对差 | ∞（14 个位置 pilot 为零而 new 非零） |

仅替换路径前缀后，在相同诊断环境重新序列化得到的 SHA：

- pilot：`b12376ef6390277ff23840197e0d73e5f09537d517004f2d6f7109dddfdeadfe`；
- CL208：`00b7e2dca0b59092a7477c227f346ddba117a376770372c2a2c2980e22adec30`。

原因是原生 `process_data_chunk` 在每条 file_info 中存入该场景全部输出目标的 `np.stack([x['kalman_difficulty'] for x in output])`，目标换序同时改变这些重复矩阵的行顺序。额外只读诊断在**真实样本身份对齐，再同步对齐场景目标轴**后，26,667 个元素全部相同，最大绝对 / 相对差均为 0。这是额外诊断，不能把它表述成“仅替换路径前缀即相同”，也没有据此放行严格 SHA 门。

## 五、定位结论及 CL206 描述需纠正之处

1. **转换文件序列化顺序：**标准 summaries 含上述两个集合字段；成员不变而 pickle 中集合成员顺序改变，解释了 395 份场景文件的字节差异。
2. **H5 目标顺序：**绑定的 `base_dataset.py:334–335` 在存在 `tracks_to_predict` 的分支执行 `sample_list = list(ret['tracks_to_predict'].keys())`，随后 `sample_list = list(set(sample_list))`。字符串集合没有稳定的顺序绑定；观测到两次记录键对应的真实目标换序 1,323 次，而按真实身份对齐的全部张量 / 元数据值字节一致。这些证据将本次数据内容差异定位为目标排列，不支持把它归因于 BLAS 数值漂移。未声称已证明所有 HDF5 文件头元数据逐字节相同。
3. **路径：**新的 file_list 正确指向 `cache_v1/training-00008/0.h5`，与 pilot 路径不同，单是此项也会改变整个 pickle 的 SHA。
4. **目标选择口径：**两次转换 metadata 都是 **472/472 带非空 `tracks_to_predict`**，且均有 object_summary。ScenarioNet `waymo/utils.py:408–419` 从原始 WOMD 的 `scenario.tracks_to_predict` 写入该列表。原生 `base_dataset.py:324–335` 只有当此字段不存在时才调用 `trajectory_filter`；本次两份数据均进入现成目标列表分支。因此，**CL206 报告把实际目标选择描述为“所有通过冻结 trajectory_filter 的车辆”不准确，本报告予以纠正**。相同代码路径并不自动等于登记稿所描述的同一目标选择语义。`only_train_on_ego=False` 与车辆类型配置仍然保持原值，但不能据此宣称已执行 trajectory_filter。

没有为了通过确定性门而固定新 seed、排序目标、删 metadata、重写 writer、覆盖产物或修改旧报告文件；CL206 的原始绑定 SHA 保持不变。若继续全量，需要先明确目标选择口径与确定性判据 / 稳定顺序方案；本轮按要求只读定位，未实施这些改变。

## 六、CL208 已执行范围、计数与完整性

### 开工依据

| 文件 | SHA-256 | 结果 |
|---|---|---|
| PROMPT_CL208_womd_train_full_data.md | `1ce394675da2aa9c29c17915fafb0cce86828ed39fe418b65cdb89cd7bebfa8f` | 一致 |
| REPORT_CL206.md | `c62145d2e33775acae87cfa26a855638f627cea23fc8a4ea0862b170368d56a7` | 一致 |
| RULINGS_2026-11-15_1220_delete_copy_and_skip_rule.md | `e7ff36fedb14d5db0764d892a67cd3afcd350008105e4fb5157887a94a7fea90` | 一致 |
| RULINGS_2026-11-15_1111_window_rule_and_disk.md | `22eaf3f11f7143794c6aed67665a7afa41fb716a35ade6db5401794bc9824789` | 一致 |
| TRAIN_SHARDS_v1.txt | `1965287ebc2bd2bc05165b6cf4f150ea69f9372d00c82681a53a9c1363e169b4` | 一致 |
| REPORT_CL207.md | `65cf116c2d3f29929b44ca2513fe87d22b56c1baa2e355b40abeb6aa4be73e24` | 一致 |

CL206 `SHA256SUMS_CL206.txt` 的 80 个文件全部核验通过，清单 SHA 为 `17f9477cdbf86a50065cf823552d7aa12f77dec6cd786f1f022907a25f416293`。远端 CL206 脚本和 raw_verification 绑定通过；沿用 CL206 原始分片 100/100 校验，不重读评估数据。CL207 的 h5_trainorder 基目录仍为空。

开工可用 **612,533,026,816 B**，高于外推量 156,474,169,700 + 保留 100,000,000,000 = **256,474,169,700 B**。空间门通过。

新写域限定为 `/mnt/evo/thsxw/womd_train/cache_v1/`、`converted_v1/`、`cl208_logs/`；pilot 只读。CL206 脚本仅适配分片 / 路径以及明确授权的新异常规则，完整 diff 在 `DIFF_*.diff`。原生 converter 和 writer 源码未改动。

### 分片结果

| 分片 | 场景 | 转换失败 | 已知 Kalman TypeError | 已知空掩码 IndexError | 未知异常 | 已产生样本 | 状态 |
|---|---:|---:|---:|---:|---:|---:|---|
| 00008 | 472 | 0 | 3 | 1 | 0 | 1,801 | STOP_DETERMINISM，未写 DONE |
| 其余 99 个 | 未处理 | 未处理 | 未处理 | 未处理 | 未处理 | 未处理 | 门未放行，未启动 |

100 个分片逐项状态和已有 SHA 在 `shard_status.json`，未处理项使用 null，未伪填为 0。

**本轮已处理部分合计：472 场景、已知跳过 4（3 + 1）、生成 1,801 样本；通过整个 CL208 验收的 DONE 分片为 0。** 这些不是完整 100 分片总数。

两类异常严格按类型、消息和最深位置判定，不设比例线；对原 pilot 的 4 条异常正例以及改消息 / 改位置的反例作了本地核对。未知异常会抛出当前分片 STOP，不修补。本次没有未知异常；触发的是 brief 第 3 项的全局确定性门。

| 00008 产物 | CL206 pilot SHA | CL208 SHA | 结果 |
|---|---|---|---|
| `0.h5` | `8d0274e975997978e69eafd0c172cfa41763b85601eafd9ad5e9f9e5ed8774a0` | `43237d1f5417671273053702468c13f14099f969a11529af1c25491105efde21` | 不一致 |
| `file_list.pkl` | `2291954e13f95ffbdf69abe867b5a6f3d4498b3dc38fa3c7c997188ad20b1d15` | `01578286bada8ce6bce25f1072cedd1831d10066969aa07942f08b123c477b2c` | 不一致 |

比较时已重新读取 pilot 两份文件 SHA，均仍等于 CL206 绑定值。

单根数据集构建与身份核对沿用 CL206 / rev11，计数 1,801、记录键成员、原生洗牌重现及路径检查通过。但完整 100 根数据集没有构建，**100 根身份清单 SHA：未生成**。00008 的单根读取身份清单 SHA 为 `d7298a841c91c4d1d80f8d3608d59c5533aa816dc4d43e12686c277a9c1c53fa`；其记录包含 H5 artifact SHA，不能替代真实目标身份对照。写出记录键顺序清单 SHA 为 `eaf24c105fd7c7523f2db5d77ce0eb116d317ddceba0ac03c246beb66c8c1c2f`，与 pilot 相同，进一步说明仅记录键序列相同不足以证明目标顺序相同。

### 配置差异

00008 与 CL206 的模型 / 预处理参数相同；CL208 不改变历史 21、未来 60、起始 0、最大 agents 15、地图参数或车辆类型。与 nuPlan 正式配置逐键比较的完整 before/after 在 `aggregate_reads/0003_10.4.42.241/config_audit.json`：

| 字段 | 变化 | 登记允许类别 |
|---|---|---|
| `train_roots` | nuPlan 20 根 → 当前门测试 00008 一个根；max_data_num=10^9，starting_frame=0 | 数据根、容量、starting_frame |
| `cache_path` | 改为 `/mnt/evo/thsxw/womd_train`，原生布局定位 `cache_v1/training-00008` | 数据路径 |
| `h5_path_map` | 使用 rev11 的 None 分支；新产物已写在最终主机路径 | 数据路径 |
| `exp_name` | 沿用 CL206 门测试身份 | 运行身份 |
| `run_identity` | 沿用 CL206 门测试身份 | 运行身份 |
| `output_dir` | CL208 分片日志下输出目录 | 输出目录 |
| `write_domain` | CL208 分片日志目录 | 输出目录 |

解析后恰有 exp_name、train_data_path、cache_path、max_data_num、starting_frame 5 项与 nuPlan 不同，其他值相等。100 根最终配置未生成，未用一根配置冒充全量配置。

### 耗时和空间

| 项 | 实测 |
|---|---:|
| 转换 | 25.569228 s |
| 原生写出及 file_list | 69.636413 s |
| 单根 reader 核对 | 0.015291 s |
| writer 脚本整体 | 73.602116 s |
| 第一轮严格 SHA 门及只读差异诊断 | 10.575809 s |
| 新缓存 | 1,232,664,001 B |
| 新转换目录 | 332,076,272 B |
| 上述两者 | 1,564,740,273 B |
| 首次完成检查时任务日志 / 工作目录 | 806,187 B |

00008 于 12:36:37 启动，12:38:38 以退出码 23 结束；按约 10 分钟间隔检查时发现门失败，进程已退出。只运行一个分片，所以未到“每完成 10 个分片”的 df 检查触发点；没有剩余 <100 GB 的事件。用户追加定位后执行的均为只读比较或导入查询，没有重跑数据处理。

最新只读 `df`（2026-11-15T13:00:26+08:00）：

```text
Filesystem         1B-blocks          Used    Available Use% Mounted on
/dev/nvme1n1p1 1967846068224 1351881244672 595944071168  70% /mnt/evo
```

剩余 **595,944,071,168 B（595.944071168 GB）**。共享磁盘余量变化只记录，不调查其他写入。

全程 CPU、`CUDA_VISIBLE_DEVICES=''`；无 optimizer、训练步、模型前向、评估分片读取或 sudo；没有操作其他进程。产物和 pilot 均保留，没有删除或修补。交付仅聚合数字、代码、配置及 SHA，不包含场景 / 对象明细、轨迹或坐标。

## 七、交付与复核

- `REPORT_CL208.md`：本报告。
- `detailed_diagnostic.json`：22 字段最终数值 / 字节统计，含用户四项问题的核心证据。
- `pickle_set_diagnostic.json`：原 pickle opcode 跟踪定位两个集合字段。
- `blas_probes.json`、`py39_blas_probe.json`：当前同环境 / 同线程设置下的只读 BLAS 查询。
- `shard_status.json`：100 分片逐项状态；仅 00008 已生成产物，99 未启动。
- `aggregate_reads/`、`phase_b/ssh_log/`：聚合回读和原始审计日志。
- `SHA256SUMS_CL208.txt`：交付文件校验清单。

所有内存规范化和真实身份对齐只用于解释差异，没有替换原 SHA 门。**当前仍为 STOP_DETERMINISM，不具备开始其余 99 分片的放行结论。**
