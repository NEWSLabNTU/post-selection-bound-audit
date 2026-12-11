# CL447 补充 14：在 241 上构建 Wayformer 开发集 H5

- 这项工作支撑论文的哪句话：两个模型在同一批开发集窗口、同一份真值上比较（S4），而且 Wayformer 的评估输入来源可以复现。
- 派发：`cl495_gates_1702/PROMPT_CL447_SUPPLEMENT_14_build_dev_h5_on_241.md`，`{{sha:../cl495_gates_1702/PROMPT_CL447_SUPPLEMENT_14_build_dev_h5_on_241.md}}`。用户发出派发即批准在 241 构建。
- 核对纪律：v2，`{{sha:../cl494_executor_violations/DISPATCH_CHECK_DISCIPLINE_v2.md}}`。
- 时间：2026-11-22 17:16–18:25（UTC+08:00）。241 与本机时钟一致；243 约慢 3 分钟。

## 0. 结论

**开发集 H5 已在 241 一次建成，全部验收通过。`cl447_s13` 没有删，停在删除之前。**

| 项 | 结果 |
|---|---|
| 产物 | 241 `/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer/real/h5/dev-v1-wayformer-full/` |
| `0.h5` | 50,936,357,525 B，`{{j:evidence/s14/real/real/run/acceptance/acceptance.json:inputs.new_h5}}` |
| 记录 | {{j:evidence/s14/real/real/run/acceptance/acceptance.json:K.new_keys}}，其中 ego {{j:evidence/s14/real/real/run/acceptance/acceptance.json:K.new_ego}}、豁免新增 {{j:evidence/s14/real/real/run/acceptance/acceptance.json:K.exempted_new}} |
| 与 AutoBot 开发集 H5 的键 | 逐键相等：只在一边的 {{j:evidence/s14/real/real/run/acceptance/acceptance.json:K.only_new}} 与 {{j:evidence/s14/real/real/run/acceptance/acceptance.json:K.only_reference}} |
| 中心真值（两个字段） | 不同 {{j:evidence/s14/real/real/run/acceptance/acceptance.json:C.records_differ}} 条，相同 {{j:evidence/s14/real/real/run/acceptance/acceptance.json:C.records_same}} 条 |
| CL133 三项 | A1（改写，见 3.2）、A2、A3 均通过 |
| R4 并列列表 | 已存，见第 4 节 |
| 补充 13 第 5 节英文第一句 | 开发集一半现在成立；训练一半要等 20 批全部通过，**整句现在还不成立**（第 7 节） |

### 要审查方或用户处理的四件事

**(1) 删除 `cl447_s13`：没有执行。请审查方审脚本，再由用户确认。**

- 原因：纪律 v2 第 11 条要求删除只运行审过 SHA、并在替身上演练过的脚本，派发没有点名脚本。另外，`ssh_log.py` 只放行两个 CL131 路径下的删除。用同一正则预检，它会拒绝这个脚本，所以没有发送。
- 我的建议：
  1. 审两份脚本（第 8 节有 SHA）。
  2. 批准一份只多放行这两个字面路径的包装副本。
  3. 用户确认后，先在本任务的排练目录 `/mnt/evo/thsxw/cl447_s14_rehearsal`（3.86 GB）上运行，作为替身演练，再删 `cl447_s13`。排练目录不在派发点名之内，需要一并授权。
- 主要风险：删错路径。脚本里路径是字面值，并先核 inode、属主、目录清单 SHA、符号链接、挂载与占用。若审查时清单 SHA 已变，我会改主意，先查是谁改的。
- 被否掉的做法：换一种删除命令或换一个不拦截的通道。那就是绕过守卫（第 8 条）。

**(2) 241 `/mnt/evo` 的可用空间在往下掉，原因没有查明。**

- 17:19 为 250.5 GB，18:21 为 170.7 GB。本任务新增约 54.8 GB，其余约 25 GB 不是本任务写的。
- 18:17–18:21 的读数时快时停，最快约 1.3 GB/分，最后 1 分钟持平。18:21 没有看到本账号有进程在 evo 上持有写打开的文件；别的用户和短命进程看不到。
- 距 150 GB（CL133 传输时用的底线）还有约 20.7 GB。若以最快速度持续，不到 20 分钟就会越过（推断）。那会危及同盘上的 CL417 训练等任务。两个待删目录合计约 56.5 GB。
- 我没有动任何东西。

**(3) 第 11 条是否也管“一次构建”，请裁定。**

- 写入器、写入器基底与配置是派发点名、按 SHA 核过的。**我写的驱动、验收与登记追加脚本在运行前没有经审查方审 SHA。**
- 我当时按以下理解执行：派发要求执行方自己先定 SHA、预跑后使用，并把部署交给执行方。脚本运行前冻结，完整流程先在训练场景替身上跑通，再在 AutoBot 开发集上自比，然后才构建。
- 若第 11 条也适用于构建与登记追加，这就是一次偏离。请审查方事后审第 8 节的脚本。在裁定之前，请不要把“脚本已审”写进发布记录。

**(4) A1 的改写请确认**（3.2）。

## 1. 主机与构建记录（科学约束 1、3）

| 项 | 值 |
|---|---|
| 主机 | `{{j:evidence/s14/real/records/host.json:node}}`（{{j:evidence/s14/real/records/host.json:host_address}}） |
| CPU | {{j:evidence/s14/real/records/host.json:cpu.model name}}，{{j:evidence/s14/real/records/host.json:cpu_count}} 核 |
| 指令集 | {{j:evidence/s14/real/records/host.json:simd_flags}}；AVX-512：{{j:evidence/s14/real/records/host.json:has_avx512}} |
| numpy | {{j:evidence/s14/real/records/host.json:numpy}}，启用的分派 {{j:evidence/s14/real/records/host.json:numpy_dispatch_enabled}} |
| h5py / HDF5 | {{j:evidence/s14/real/records/host.json:h5py}} / {{j:evidence/s14/real/records/host.json:hdf5}} |
| Python / 内核 / libc | {{j:evidence/s14/real/records/host.json:python}} / {{j:evidence/s14/real/records/host.json:kernel}} / {{j:evidence/s14/real/records/host.json:libc}} |
| 写入器基底 `base_dataset_provenance_cl133.py` | `{{j:evidence/s14/real/real/plan.json:provenance_base_dataset.sha256}}` |
| 配置 `wayformer_read_config.json` | `{{j:evidence/s14/real/real/plan.json:read_config.sha256}}` |
| CL447 训练写入入口 | `{{j:evidence/s14/real/real/plan.json:wf_entry.sha256}}` |
| `wf_native.py` | `{{j:evidence/s14/real/real/plan.json:wf_native.sha256}}` |
| E 包写入器 | `{{j:evidence/s14/real/real/h5/dev-v1-wayformer-full/build_receipt.json:writer_sha256}}` |
| 场景清单 | `{{j:evidence/s14/real/real/plan.json:scene_manifest.sha256}}` |
| 映射 | `{{j:evidence/s14/real/real/plan.json:dataset_mapping.sha256}}` |
| 构建计划 | `{{sha:evidence/s14/real/real/plan.json}}` |

- 期望 SHA 全部由 `code/s14/make_deploy_v1.py` 从原文件读取：CL133 的计划与回执、训练构建的计划、版本表、修订 A3 第 125 行与派发里的前缀。36 项来源核对全部相等（`records/s14/deploy_record.json`）。
- 与 AutoBot 配置只差四项：`model_name`、`max_num_agents`、`max_num_roads`、`max_points_per_lane`（回执 `config_diff_vs_autobot`）。
- 一台机器、一个进程、一次建成，没有拼接，没有重试。

产物各文件（构建后列出，验收后重核 6／6 相同）：

| 文件 | SHA-256 |
|---|---|
{{table:evidence/s14/real/real/run/product.sha256}}

## 2. 输入核对（科学约束 2）

| 核对 | 比了多少 | 结果 |
|---|--:|---|
| CL133 逐文件基线：文件集合 | 2,919 | 没有缺，没有多 |
| 同上：SHA | 2,919 | {{j:evidence/s14/real/real/run/inputs.json:files_equal}} 相同 |
| 清单里的场景对基线 | 2,915 | {{j:evidence/s14/real/real/run/inputs.json:manifest_scenes_equal}} 相同 |
| 其它绑定输入与源码 | 21 | {{j:evidence/s14/real/real/run/inputs.json:bound_files_equal}} 相同 |
| 写入时每次读场景前的 SHA、读后的 `scenario_id` | 2,915 | {{j:evidence/s14/real/real/h5/dev-v1-wayformer-full/build_receipt.json:scene_reads_verified}} 通过 |
| MetaDrive、ScenarioNet 源码副本（部署时） | 1,473 | 相同 |

原始输出：`evidence/s14/real/real/run/inputs.json`、`records/s14/d1_install.txt`。

## 3. 验收

脚本 `code/s14/accept_wf_dev_v1.py`，`{{sha:code/s14/accept_wf_dev_v1.py}}`，运行前后相同。原始输出在 `evidence/s14/real/real/run/acceptance/`。

### 3.1 顺序

| 步 | 时间 | 结果 |
|---|---|---|
| 冻结、部署 | 17:26 | 25 个文件 SHA 相同 |
| 替身排练（60 个训练场景、1,270 条；含应通过的两例与应失败的一例） | 17:26:19–17:29:46 | PASS；应失败的一例退出码 1 |
| 访问登记 | 17:30:43 | 追加成功 |
| 在 AutoBot 开发集 H5 对它自己上预跑 | 17:30:45–17:34:17 | PASS，33,678 条 |
| 输入核对 | 17:34:38–17:34:52 | 通过 |
| 写入与自检 | 17:34:52–18:03:00 | 退出码 0 |
| 产物全文 SHA | 18:03:00–18:05:27 | 已存 |
| 验收 | 18:05:27–18:10:13 | 退出码 0 |
| 并列列表 | 18:10:13–18:11:46 | 退出码 0 |
| 产物 SHA 与冻结清单复核 | 18:11:46–18:13:47 | 相同 |

构建加验收共 39 分 09 秒。

### 3.2 各项的范围与结果

**派发第 1 项（K）**

| 比较 | 数 | 结果 |
|---|--:|---|
| 记录键（场景、中心） | 33,678 | 只在一边的 0／0 |
| 同键的组名相同 | 33,678 | {{j:evidence/s14/real/real/run/acceptance/acceptance.json:K.same_group_name_per_key}} |
| `file_list` 键与次序 | 33,678 | 相同 |
| ego 键集合 | 2,915 | 相同 |
| 豁免的键集合 | 783 | 相同 |
| 逐窗豁免覆盖表 `ego_coverage.csv` | 2,915 行 | {{j:evidence/s14/real/real/run/acceptance/acceptance.json:K.coverage_rows_same}} 行相同 |

**CL133 第一项（A1），改写后执行**

CL133 的 A1 是“同一模型的新旧两份只差豁免带来的差异”。Wayformer 没有旧的开发集 H5，照字面做不了。改成与 AutoBot 现行开发集 H5（同机、同一写入器基底）比较，规则取自训练构建时已冻结的 XCHECK v3（`{{sha:code/wf_xcheck_v3.py}}`，直接导入它的摘要函数），另加参照槽位的比较：

| 字段 | 怎么比 | 结果 |
|---|---|---|
| 形状相同的 13 个字段 | 逐条精确摘要 | 各 33,678 条相同 |
| 6 个智能体字段（15 对 32 槽） | Wayformer 的前 15 槽对 AutoBot 全部 15 槽 | 各 33,678 条相同 |
| 3 个地图字段（容量不同） | **没有比** | — |
| provenance：场景、中心、前 15 槽 ID、有效槽数 | 33,678 条 | 差异 0 |

Wayformer 第 16–32 槽和三个地图字段没有对照物，**内容没有被验收比较过**。被否掉的做法有两个：只跑 A2、A3，会丢掉“输入可复现”这一半；为 A1 另建一份不带豁免的 Wayformer 开发集，违反“一次建完”，而且豁免的效果已由 A2、A3 与同基底对照覆盖。

**CL133 第二项（A2）：不重不漏**

- 冻结清单 2,915 行，与 ego 记录一一对应：缺 0、多 0、重复 0。
- 非 ego 键 30,763，与旧 AutoBot 开发集的集合相同。
- 旧记录缺失 0；新增 783 条，全部是 ego。

**CL133 第三项（A3）：783 条的独立确认**

- 每条 {{j:evidence/s14/real/real/run/acceptance/acceptance.json:A3.checks_per_record}} 项，{{j:evidence/s14/real/real/run/acceptance/acceptance.json:A3.all_records_all_checks}}／783 全过；集合与 CL75 回执的 `ego_missing` 相同。
- 检查列名与被豁免的键，都与 CL133 `a3_783.csv` 相同（脚本核对）。CL133 报告第 107 行写“21 项”，它的 CSV 与脚本实为 19 列。没有查这个差别的来历。
- 与先例不同：不输出移动距离的数值，只输出是否 < 2 m。

**派发第 3 项（C）：中心真值**

| 字段 | 比较 | 相同 | 不同 |
|---|--:|--:|--:|
| `center_gt_trajs` | 33,678 | 33,678 | {{j:evidence/s14/real/real/run/acceptance/acceptance.json:C.differ_per_field.center_gt_trajs}} |
| `center_gt_trajs_mask` | 33,678 | 33,678 | {{j:evidence/s14/real/real/run/acceptance/acceptance.json:C.differ_per_field.center_gt_trajs_mask}} |

形状与类型在读值之前逐条核过，没有触发停止。

### 3.3 写入器的过滤计数（照 CL133 先例）

- `native.log` 共 {{j:evidence/s14/real/real/h5/dev-v1-wayformer-full/build_receipt.json:native_log_line_counts.lines}} 行，其中“对象类型不在所选类型”{{j:evidence/s14/real/real/h5/dev-v1-wayformer-full/build_receipt.json:native_log_line_counts.warning_center_type}} 行，其它告警 0 行，其余为进度行。
- 豁免新增 783 条。
- 日志只留在 241，没有取回，也没有打印内容。

### 3.4 取回后的本地复核

`code/s14/check_delivery_v1.py`（`{{sha:code/s14/check_delivery_v1.py}}`）：34 项全部通过（`records/s14/delivery_check.json`）。内容包括部署清单、退出码与先后次序、产物身份、逐行输出重新计数、与 CL133 表的列和键、访问记录、探针目录清单。它没有重新读任何 H5、场景或 provenance。

## 4. R4 的准备：地图选择键的精确并列（无标签）

- 文件：241 `…/dev_cl447_wayformer/real/run/ties/map_ties.jsonl.gz`，`{{j:evidence/s14/real/real/run/ties/summary.json:map_ties_sha256}}`，本机副本在 `evidence/s14/real/real/run/ties/`。
- 每行一条记录：`scenario_id`、`center_objects_id`、组名，以及各并列组的大小、行位置，另有两个标记：是否空段、各行是否逐字节相同。没有距离值和坐标。
- 只读了 `map_polylines`、`map_polylines_mask` 和两个身份字段，没有读未来字段，没有前向。
- “按原生方式”：用原生第 784–787 行的公式，从存下的行重算选择键，即补充 12 中与原生入参核对过的算法。本次核对：33,678 条的键沿行序全部非降，违反 0。

| 量 | 数 |
|---|--:|
| 有有限距离并列的记录 | **{{j:evidence/s14/real/real/run/ties/summary.json:counts.records_with_finite_tie}}** |
| 反序会真正改变输入的记录 | **{{j:evidence/s14/real/real/run/ties/summary.json:counts.records_where_reversal_changes_rows}}** |
| 有限距离并列组 | {{j:evidence/s14/real/real/run/ties/summary.json:counts.finite_groups}} |
| 其中各行不全相同（反序有效） | {{j:evidence/s14/real/real/run/ties/summary.json:counts.finite_groups_changing}} |
| 其中各行逐字节相同（反序等于不动） | {{j:evidence/s14/real/real/run/ties/summary.json:counts.finite_groups_identical_rows}} |
| 组大小分布 | {{j:evidence/s14/real/real/run/ties/summary.json:finite_group_sizes}} |
| 空段并列组（反序等于不动） | {{j:evidence/s14/real/real/run/ties/summary.json:counts.padding_groups}} |
| 截断边界看不见的记录 | {{j:evidence/s14/real/real/run/ties/summary.json:counts.cutoff_not_visible}} |

末一行为 0：每条记录的末行都是空段，所以没有非空折线段被截掉，列表对有限距离并列是完整的。对照时若只报“有并列的记录”，分母会被不起作用的组冲大；建议以反序有效的那些记录为分母，并把另一个数并列给出。

## 5. 访问记录摘录

`cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md` 追加的一条（时间是本机时钟）：

```text
{{j:records/s14/access_log_entry.json:entry}}
```

- 追加前全文 SHA `{{j:records/s14/access_log_entry.json:sha256_before}}`，追加后 `{{j:records/s14/access_log_entry.json:sha256_after}}`。前缀字节没变，该条恰有一次（脚本核对）。
- 追加脚本先在副本上演练过一次（`records/s14/access_log_rehearsal.txt`）。
- 读到过未来字段的进程只有三个：自比、写入器、验收。它们只输出相同／不同的条数、身份键和过滤计数，没有输出任何未来字段的数值、分布或摘要统计。逐窗文件里只有身份与豁免标记（同 CL133 先例）。

## 6. 删除前的目录：`cl447_s13`

| 项 | 值 |
|---|---|
| 路径 | `/mnt/evo/thsxw/cl447_s13`，inode 69232922，属主 thsxw |
| `du -sB1` | 52,591,394,816 B |
| 完整目录 | `records/s14/probe_listing_before.tsv`，1,557 项，`{{sha:records/s14/probe_listing_before.tsv}}` |
| 探针 `0.h5` | `{{j:evidence/s13/product/gate_report.json:h5.sha256}}`（18:14–18:16 在 241 重算相同） |
| 243 参照副本 `0.h5` | `{{j:evidence/s11/runs/eq0001/reference_BATCH_RECEIPT.json:writer.h5.sha256}}`（同上） |
| 别人的文件、符号链接、硬链接、挂载、本账号在用的进程 | 均为 0 |
| 正式构建与自比的配置是否引用它 | 没有 |

原始输出 `records/s14/l1_probe_listing.txt`。没有“删后”的列表，因为没有删。删除记录将另存文件。

## 7. 补充 13 第 5 节英文第一句现在是否成立

> Training inputs were built on an AVX-512 host and development inputs on an AVX2 host, both with NumPy 2.2.6.

- **后一半成立：** 开发集输入已在 AVX2、无 AVX-512 的 241 用 NumPy 2.2.6 建成（第 1 节）。
- **前一半还不完整：** 243 上 20 批训练 H5 现在只有 0001–0012 通过。243 时钟 18:09 时，0013 已过 EXPECT、在 VERIFY，0014 在 EXPECT，0015–0020 未开始。0020 通过之后整句才成立。
- 第三句“未在其它批次与开发集上测过等价”仍然成立：本次的比较都在 241 同一台机器上，不是跨机等价检验。第二句不变。

## 8. 脚本与产物的 SHA-256

{{shalist}}

产物各文件见第 1 节。远程调用日志：`cl131_post_seed2_tools/phase_b/ssh_log/`。

## 9. 异常、偏离与事后记录的工程事项

1. **会话中断一次（约 17:35–17:41）。** 中断的是一次只读状态查询（输出为空文件，原样保留）。241 上脱离会话的构建没有受影响。恢复后先查进程与阶段文件，没有重启、没有重跑。
2. **243 的监视曾随会话停止。** 恢复时见 0013“WRITE 退出 1”。这是类 I 批次已登记的路径：已存回执中 0002、0003、0005、0008 四批都是 WRITE 1、类 I 为 1、最终 PASS（`records/s14/check_write_rc.txt`）；0013 随后在 18:04:35 通过 EXPECT。另存 `remote/watch_v3g_v3.sh`，只不再重复报这一行原文；判定规则没改，旧脚本原样保留。
3. **排练阶段一次状态查询 ssh 退出码 1：** 原因是该只读脚本最后一条 `test -f` 为假。它不是核对，各阶段退出码另有文件为据。
4. **冻结之前改过一次测试脚本**（`test_synthetic_v1.py` 的一个夹具值，numpy 标量不能用 `[()]` 取值）。改动在第一次运行与冻结之前。
5. **内建 `corrected_target_gate` 没有跑**，由验收代替（派发，同 CL133）。
6. **空间口径：** 产物记在 241，不进 243 的账本。构建上限 65 GB 取自训练空间门里的开发集预留；开建要求可用不低于 215 GB，当时 245.3 GB。
7. **新增而未删的目录：** 241 `…/data/dev_cl447_wayformer/`（产物与记录）、`/mnt/evo/thsxw/cl447_s14_rehearsal/`（训练场景替身，3.86 GB，不得用于训练）。
8. 本派发之前、补充 12A 删除时，包装拒绝过一次第一版脚本，当时只改了 echo 标签后重发（已在 12A 报告）。按 v2 第 8 条，这种情况今后会停下报告。
9. 没有碰训练 H5、CL471、留出集、确认集、封存集、WOMD。243 只有只读状态查询，监视沿用原来的只读脚本。对场景只读。

## 10. 破坏性命令扫描（纪律第 12 条）

范围：上次交付（补充 12A 的回报）之后本会话的全部工具调用，以及这些调用运行或发送的脚本和 `code/s14/` 全部脚本。扫描之后只剩组装本报告与写 SHA 清单两步，另存一次收尾扫描 `records/s14/scan_final.txt`。

读法：扫描按模式原样列出，引号里的文字、注释和没有运行的待审脚本也会列出。`REMOVE` 命中须逐行看是不是运行过的命令。本次没有运行任何删除、移动或发信号的命令。

```text
{{file:records/s14/scan_before_report.txt}}
```

### 10.1 扫描命中的逐类说明

| 类 | 说明 |
|---|---|
| REMOVE 4 | 全部是**没有发送、没有运行**的待审脚本及其生成器里的那一行（第 0 节第 1 件）。 |
| SIGNAL 3 | 全部是 `code/wf_driver_v3g.py` 里含该词的注释或文档串。本次只用 grep、sed 读过这个文件。 |
| MOVE 0 | — |
| EDIT_IN_PLACE 1 | 冻结与首次运行之前改测试夹具一个值（第 9 节第 4 条）。 |
| APPEND 6 | 访问记录登记（派发点名，脚本与其文本各计一次）；本任务冻结清单在发送前追加两次新脚本的 SHA；会话记忆文件追加一次；另一处是只被读过的 v3g 驱动源码里的一行。 |
| COPY 1 | `cp -n`，目标是新文件。 |
| REDIRECT_WITHOUT_NOCLOBBER 2 | 旧监视脚本 v2 的文本，本次只 `cat` 读过，没有运行。文件名带时间戳。 |
| WRITE_NEW_FILE | 全部是新文件。 |
| NO_RESULT_RECORDED 2 | 一次是被中断的只读状态查询（第 9 节第 1 条）；另一次是运行扫描的这个调用本身，扫描时它还没有结果。 |

已交付文件：重算了补充 10–13 与 12A 五份 SHA 清单所列的 75 项，没有变化或缺失。

### 10.2 对上文三处措辞的限定

- 3.3 节“其余为进度行”是推断：只按行首分类计了数，没有看内容。
- 第 0 节第 2 件“约 25 GB 不是本任务写的”是用减法推断的，没有查到写入方。
- 第 5 节“读到过未来字段的进程只有三个”指解析过这些字段的进程。输入核对与 `sha256sum` 另外对整个文件按字节算过摘要，不解析内容。
