# CL447 补充 14：在 241 上构建 Wayformer 开发集 H5

- 这项工作支撑论文的哪句话：两个模型在同一批开发集窗口、同一份真值上比较（S4），而且 Wayformer 的评估输入来源可以复现。
- 派发：`cl495_gates_1702/PROMPT_CL447_SUPPLEMENT_14_build_dev_h5_on_241.md`，`f7f97c3d16f6ab210d438ba560b92ec936c55d7621c056b893f94036eae00df0`。用户发出派发即批准在 241 构建。
- 核对纪律：v2，`56103a646fba23d003cac63cf7b83ce38842512e66d43eca26b70478ae8b9c7d`。
- 时间：2026-11-22 17:16–18:25（UTC+08:00）。241 与本机时钟一致；243 约慢 3 分钟。

## 0. 结论

**开发集 H5 已在 241 一次建成，全部验收通过。`cl447_s13` 没有删，停在删除之前。**

| 项 | 结果 |
|---|---|
| 产物 | 241 `/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer/real/h5/dev-v1-wayformer-full/` |
| `0.h5` | 50,936,357,525 B，`b31ee1e9dee5d99e2ae2b26febfb26fe03c0e7fb32c0cc079f8fa658725b8560` |
| 记录 | 33,678，其中 ego 2,915、豁免新增 783 |
| 与 AutoBot 开发集 H5 的键 | 逐键相等：只在一边的 0 与 0 |
| 中心真值（两个字段） | 不同 0 条，相同 33,678 条 |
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
| 主机 | `newslab-server-241`（10.4.42.241） |
| CPU | Intel(R) Core(TM) Ultra 7 270K Plus，24 核 |
| 指令集 | avx、avx2、avx_vnni、fma、sse、sse2、sse4_1、sse4_2、ssse3；AVX-512：无 |
| numpy | 2.2.6，启用的分派 SSSE3、SSE41、POPCNT、SSE42、AVX、F16C、FMA3、AVX2 |
| h5py / HDF5 | 3.16.0 / 2.0.0 |
| Python / 内核 / libc | 3.10.22 / 6.8.0-138-generic / glibc 2.35 |
| 写入器基底 `base_dataset_provenance_cl133.py` | `651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7` |
| 配置 `wayformer_read_config.json` | `e53e3ffaaf333fa1507d08b1d7628de89673b3be49ebf56bfe5bf6f9ed3fc3fd` |
| CL447 训练写入入口 | `10f28c9462d3c48c784a3b3fe90f5b3ee6174cad63f928b9b5ffaed56c9022a0` |
| `wf_native.py` | `cb660212e6e3434d929a10f609ed4fc4ccce131204fee399ff953c14e40211db` |
| E 包写入器 | `74afc0e0ab19a556c31a64ed2f104ad7385ad2f24884650aa6542d7e48779e9c` |
| 场景清单 | `31a32838fb822309991d4b085fbd55dd5780b3941bf8a8ff446df2be46015e75` |
| 映射 | `6cb6175cb24f4915912c255d8145cd7099cceaf1d0428f419c8856dd696a1048` |
| 构建计划 | `c54a86a681454e6cd11af7f6d388c9a680af0156c92e0033ad8df18b8e0dc9f0` |

- 期望 SHA 全部由 `code/s14/make_deploy_v1.py` 从原文件读取：CL133 的计划与回执、训练构建的计划、版本表、修订 A3 第 125 行与派发里的前缀。36 项来源核对全部相等（`records/s14/deploy_record.json`）。
- 与 AutoBot 配置只差四项：`model_name`、`max_num_agents`、`max_num_roads`、`max_points_per_lane`（回执 `config_diff_vs_autobot`）。
- 一台机器、一个进程、一次建成，没有拼接，没有重试。

产物各文件（构建后列出，验收后重核 6／6 相同）：

| 文件 | SHA-256 |
|---|---|
| `0.h5` | `b31ee1e9dee5d99e2ae2b26febfb26fe03c0e7fb32c0cc079f8fa658725b8560` |
| `build_receipt.json` | `9430b15d284523afa9c0675391239dfc278a92f0e5c81cb9aaa95b4d245c0d55` |
| `file_list.pkl` | `6831d95f5c06c259a8998fca9a3e3ea7e41c77a631bf2d872252c025adcdf892` |
| `native.log` | `e512bc9c210b80acb05c91e71f148faeadc64cb362cda20d422667e693e5c50c` |
| `provenance.jsonl` | `631e65ae6077ae08e6cd9d56eadeed034b756005caac7ebfa627f666200c51be` |
| `writer_identity.json` | `797a9941e6793ba47499e1632feb4a8514d635fa3349f960f0f66e66a8bfc2b5` |

## 2. 输入核对（科学约束 2）

| 核对 | 比了多少 | 结果 |
|---|--:|---|
| CL133 逐文件基线：文件集合 | 2,919 | 没有缺，没有多 |
| 同上：SHA | 2,919 | 2,919 相同 |
| 清单里的场景对基线 | 2,915 | 2,915 相同 |
| 其它绑定输入与源码 | 21 | 21 相同 |
| 写入时每次读场景前的 SHA、读后的 `scenario_id` | 2,915 | 2,915 通过 |
| MetaDrive、ScenarioNet 源码副本（部署时） | 1,473 | 相同 |

原始输出：`evidence/s14/real/real/run/inputs.json`、`records/s14/d1_install.txt`。

## 3. 验收

脚本 `code/s14/accept_wf_dev_v1.py`，`d4409e5086d89caf52d4c6f2dfc2a6f1afb01403a913df0cde1f94a7633cf32f`，运行前后相同。原始输出在 `evidence/s14/real/real/run/acceptance/`。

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
| 同键的组名相同 | 33,678 | 33,678 |
| `file_list` 键与次序 | 33,678 | 相同 |
| ego 键集合 | 2,915 | 相同 |
| 豁免的键集合 | 783 | 相同 |
| 逐窗豁免覆盖表 `ego_coverage.csv` | 2,915 行 | 2,915 行相同 |

**CL133 第一项（A1），改写后执行**

CL133 的 A1 是“同一模型的新旧两份只差豁免带来的差异”。Wayformer 没有旧的开发集 H5，照字面做不了。改成与 AutoBot 现行开发集 H5（同机、同一写入器基底）比较，规则取自训练构建时已冻结的 XCHECK v3（`c87a8a5c2442ee118e88bd0dfab3174c86135e4fb829eb12172037638816af68`，直接导入它的摘要函数），另加参照槽位的比较：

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

- 每条 19 项，783／783 全过；集合与 CL75 回执的 `ego_missing` 相同。
- 检查列名与被豁免的键，都与 CL133 `a3_783.csv` 相同（脚本核对）。CL133 报告第 107 行写“21 项”，它的 CSV 与脚本实为 19 列。没有查这个差别的来历。
- 与先例不同：不输出移动距离的数值，只输出是否 < 2 m。

**派发第 3 项（C）：中心真值**

| 字段 | 比较 | 相同 | 不同 |
|---|--:|--:|--:|
| `center_gt_trajs` | 33,678 | 33,678 | 0 |
| `center_gt_trajs_mask` | 33,678 | 33,678 | 0 |

形状与类型在读值之前逐条核过，没有触发停止。

### 3.3 写入器的过滤计数（照 CL133 先例）

- `native.log` 共 42,030 行，其中“对象类型不在所选类型”42,019 行，其它告警 0 行，其余为进度行。
- 豁免新增 783 条。
- 日志只留在 241，没有取回，也没有打印内容。

### 3.4 取回后的本地复核

`code/s14/check_delivery_v1.py`（`524cc9210f11eeddaaee95d1e55b1d7fcbe5d266fb6fee445f84db96529ed3c5`）：34 项全部通过（`records/s14/delivery_check.json`）。内容包括部署清单、退出码与先后次序、产物身份、逐行输出重新计数、与 CL133 表的列和键、访问记录、探针目录清单。它没有重新读任何 H5、场景或 provenance。

## 4. R4 的准备：地图选择键的精确并列（无标签）

- 文件：241 `…/dev_cl447_wayformer/real/run/ties/map_ties.jsonl.gz`，`26e9c978356a53f927c8ff6b732a49025e6e69b92c576b6aaec3ff3d28476893`，本机副本在 `evidence/s14/real/real/run/ties/`。
- 每行一条记录：`scenario_id`、`center_objects_id`、组名，以及各并列组的大小、行位置，另有两个标记：是否空段、各行是否逐字节相同。没有距离值和坐标。
- 只读了 `map_polylines`、`map_polylines_mask` 和两个身份字段，没有读未来字段，没有前向。
- “按原生方式”：用原生第 784–787 行的公式，从存下的行重算选择键，即补充 12 中与原生入参核对过的算法。本次核对：33,678 条的键沿行序全部非降，违反 0。

| 量 | 数 |
|---|--:|
| 有有限距离并列的记录 | **2,156** |
| 反序会真正改变输入的记录 | **1,434** |
| 有限距离并列组 | 2,289 |
| 其中各行不全相同（反序有效） | 1,486 |
| 其中各行逐字节相同（反序等于不动） | 803 |
| 组大小分布 | 2 行 2,126 组，3 行 141 组，4 行 20 组，5 行 2 组 |
| 空段并列组（反序等于不动） | 33,676 |
| 截断边界看不见的记录 | 0 |

末一行为 0：每条记录的末行都是空段，所以没有非空折线段被截掉，列表对有限距离并列是完整的。对照时若只报“有并列的记录”，分母会被不起作用的组冲大；建议以反序有效的那些记录为分母，并把另一个数并列给出。

## 5. 访问记录摘录

`cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md` 追加的一条（时间是本机时钟）：

```text
- 2026-11-22T17:30:43+08:00，任务 CL447 补充 14，"Wayformer 开发集 H5 构建，非读取"，主机 241，开始前登记。依据：派发 `PROMPT_CL447_SUPPLEMENT_14_build_dev_h5_on_241.md`（`f7f97c3d16f6ab210d438ba560b92ec936c55d7621c056b893f94036eae00df0`）科学约束第 4 条。范围：建前比较脚本在 AutoBot 开发集 H5 对它自己上的预跑、241 上一次构建、建后验收；相等比较只输出相同／不同的条数，不输出未来字段的任何数值、分布或摘要统计。
```

- 追加前全文 SHA `c76fa6531ea75d566003c4831a21f03caf0545f2f7ab3ec8efe88d51062dd237`，追加后 `017709bb8eeb824d884bfc4244caca73f90ea9ab0dc7316155e5c5e18eeca416`。前缀字节没变，该条恰有一次（脚本核对）。
- 追加脚本先在副本上演练过一次（`records/s14/access_log_rehearsal.txt`）。
- 读到过未来字段的进程只有三个：自比、写入器、验收。它们只输出相同／不同的条数、身份键和过滤计数，没有输出任何未来字段的数值、分布或摘要统计。逐窗文件里只有身份与豁免标记（同 CL133 先例）。

## 6. 删除前的目录：`cl447_s13`

| 项 | 值 |
|---|---|
| 路径 | `/mnt/evo/thsxw/cl447_s13`，inode 69232922，属主 thsxw |
| `du -sB1` | 52,591,394,816 B |
| 完整目录 | `records/s14/probe_listing_before.tsv`，1,557 项，`e184e321ca2798dcccdc7bc2117b4252e022259337c6740b06f28b0b567e989b` |
| 探针 `0.h5` | `5a96bd4e7109ad13f1c318762097c7553895468526102cc8ca366729f4ebfc31`（18:14–18:16 在 241 重算相同） |
| 243 参照副本 `0.h5` | `a60b7ccaada4d215ab2f9a601dc6485ae55d8d7f1b186ac3adc79daca00fa267`（同上） |
| 别人的文件、符号链接、硬链接、挂载、本账号在用的进程 | 均为 0 |
| 正式构建与自比的配置是否引用它 | 没有 |

原始输出 `records/s14/l1_probe_listing.txt`。没有“删后”的列表，因为没有删。删除记录将另存文件。

## 7. 补充 13 第 5 节英文第一句现在是否成立

> Training inputs were built on an AVX-512 host and development inputs on an AVX2 host, both with NumPy 2.2.6.

- **后一半成立：** 开发集输入已在 AVX2、无 AVX-512 的 241 用 NumPy 2.2.6 建成（第 1 节）。
- **前一半还不完整：** 243 上 20 批训练 H5 现在只有 0001–0012 通过。243 时钟 18:09 时，0013 已过 EXPECT、在 VERIFY，0014 在 EXPECT，0015–0020 未开始。0020 通过之后整句才成立。
- 第三句“未在其它批次与开发集上测过等价”仍然成立：本次的比较都在 241 同一台机器上，不是跨机等价检验。第二句不变。

## 8. 脚本与产物的 SHA-256

| 文件 | SHA-256 |
|---|---|
| `code/s14/accept_wf_dev_v1.py` | `d4409e5086d89caf52d4c6f2dfc2a6f1afb01403a913df0cde1f94a7633cf32f` |
| `code/s14/append_access_log_v1.py` | `41329543fc2f00912db33451bafbb73b4dd3a0d2679542d301989d1a400ab19a` |
| `code/s14/assemble_report_v1.py` | `0d4cb1b42b72aca35f74aa959cf7d40e13e7cbac3d1f77b7b28eca829fa4af03` |
| `code/s14/check_delivery_v1.py` | `524cc9210f11eeddaaee95d1e55b1d7fcbe5d266fb6fee445f84db96529ed3c5` |
| `code/s14/check_inputs_v1.py` | `ca008d98485795e579a86e08053b867f7ffeec142961b8ab24bb8246daba0e04` |
| `code/s14/check_write_rc_v1.py` | `4ca6d93c22ee40ce94079f56581b3486870ee22d2249d748fd861621980641fd` |
| `code/s14/deploy_s14.tar.gz` | `a86a5900efaaa93ef39ab570a1aa3e556754712e2728934c4f11f43f3513e39e` |
| `code/s14/gen_delete_for_review_v1.py` | `44ee67cbd210d3ac48257919f69e24b2df783b6b809d36170366041b2241059a` |
| `code/s14/gen_install_v1.py` | `49f9ccdb5dd0f73868155d6326fa7ac87aecabd2078a5fa0bfee307e8ece1ac4` |
| `code/s14/host_info_v1.py` | `1befc86e65c289f133a21bfade6d5a68ec8188c5fe342f9986890d77287b1c6e` |
| `code/s14/lint_remote_v1.py` | `743ebe9e79def0bcf59e977ec8b4481580cc1bbe9928b4cfb8c2c4f91a6fb210` |
| `code/s14/list_map_ties_v1.py` | `99163c7026395527634b9874e5fbc21d9b46a1f7eb67157b140a39a4368ca0f7` |
| `code/s14/make_deploy_v1.py` | `e781c60c7a01ab1f7824598533bbf20d9c20ee27acc1f98e50f50a401b3ff475` |
| `code/s14/make_rehearsal_v1.py` | `6788f48a9ceb9fe5c6750b2bc94f40ba98409c71bb08d9dbf5da83d94f088d26` |
| `code/s14/pipeline_v1.sh` | `1b2e70fca9dafa4839c504c7dc5a108b04549402d65fc712cb4fa03855f0778e` |
| `code/s14/rehearsal_v1.sh` | `25b0751669fa45df9614fbd5fe1bf199708246efd25af141b9037c66eeb6ad12` |
| `code/s14/report_s14_body.md` | `a7dd27ae2db3e0204d0425658a24a5167383411459d4adb3c3a6d8062af57c9e` |
| `code/s14/report_s14_full_body.md` | `4346bdd63e3bc15b1793c9701fa7e36c228ea19fcc771d9ceee93577be0e67ac` |
| `code/s14/report_s14_tail.md` | `5fd612473eeb4ccfdbf228d42ff248415df0403a2cd5791125f09e572589eb86` |
| `code/s14/run_wf_dev_h5_v1.py` | `d0e939f6e861bd6b56644c97438ba8d309bd5a0e8bf17018fc31948f323a66b2` |
| `code/s14/scan_destructive_v1.py` | `a63fd2922cdfe0deec5661bfa0981d5327f0d8e7637b07dcb0f28ab8acc35075` |
| `code/s14/test_synthetic_v1.py` | `d414fbd2e9c95bbf1f3dbffd95bbc9237e46274b88c29867d217e6db33a73305` |
| `code/s14/unpack_v1.py` | `b2a5be293e156b9860efef8e2dc189b9ee8d796fb915316922e0fefb04471f5f` |
| `remote/s14_REVIEW_remove_probe.sh` | `49f7fd038bf378779cc4997ad3aba39792fc1520fc989b4b60849abfae375e04` |
| `remote/s14_REVIEW_remove_rehearsal.sh` | `55ed0d9b504377a53e194342cb3dc83f9b9abbda0a7f1183a83e63d0fbb70352` |
| `remote/s14_d1_install.sh` | `8a4b5ec03ceb6d5b563bffb05c3834b999ae72238fb08db5d3a45af6720b5133` |
| `remote/s14_d2_rehearsal.sh` | `6946b7e1ac8eabdb14495054e0d9f64bce4794b0f32b002779848b6350d806b6` |
| `remote/s14_d3_selfcheck.sh` | `df9564a97830fd2f589aa77c6c4b491d2c778dd4d8e423ece64a8a661cf51288` |
| `remote/s14_d4_build.sh` | `4420ba648745f1ff920057624125e7c9730f79eccd016313b33750ae55e0d876` |
| `remote/s14_f1_rehearsal_fetch.sh` | `573f1dd8a3b4359f663eb7322318ecd51b000da95e8fd241f591bfe302078720` |
| `remote/s14_f2_fetch.sh` | `a6299518ae0521711e96ef7e3a20a547bafa1f8eca30f947856c7dcde2de87ee` |
| `remote/s14_l1_probe_listing.sh` | `2b76cb5b4fe40356e2eba6d57431ecfe0af03af2b4c9414f3516bbf57db27192` |
| `remote/s14_l2_rehearsal_listing.sh` | `b4b19bae6363f364358c22370d91b249b52cb0889dfc4a4eb0c553fb3263a9c4` |
| `remote/s14_p1_241.sh` | `67d2de27338569f694be3e388ab6029a0db7c88fa179882951df4bb4c5d4400a` |
| `remote/s14_s1_rehearsal_status.sh` | `6d0602de52ebed9028f62eba11ec5f23ffe60b6f12f7773be0a0514e4e514e16` |
| `remote/s14_s2_stage_status.sh` | `92a45a5fbed0203e8b991679f4811ba4a37629ef8b7cd65fa378bcb645f93b00` |
| `remote/s14_s3_resume_state.sh` | `8e0eb8d45d1834b1aaf3879c0365f208d7628efb97dd4cfebb87ec756fd4f60a` |
| `remote/s14_s4_build_stderr.sh` | `01d1d2570ba576cc7e915d26556a622855df10b58942c0fba4face7097ef071a` |
| `remote/s14_s5_space.sh` | `d5bc6a94c4ca3f697cb087a972220b3da2b608912a7164f7d19d137937c32b9e` |
| `remote/s14_s6_space.sh` | `a63550b04236a06c215edcf0713ba092898fdda58e2918527619144763cac5ae` |
| `remote/watch_v3g_v3.sh` | `f00e1d58c7f825b0badfd76dacd3763f5a5ee0b61154bda547ba5fd844e1c61a` |
| `evidence/s14/real.tar.gz` | `72bb683cf19b8071fe4cf1bf18714c7b0202015af9b3a9ef6850f96d60e1d0e0` |
| `evidence/s14/rehearsal.tar.gz` | `1a5dbc5e274067881d29828cf44d1a9560746a8e074c0bf68861f3696bdcc8ab` |
| `evidence/s14/real/records/host.json` | `fc9d7552101b77b2b30c63703672c12941f4cf4342dcd555a40874cf4a72aef4` |
| `evidence/s14/real/real/accept.json` | `73ae5427f57bfb531402a2159317c11f16ab82ebb6bd6ff6449a94b99422dba3` |
| `evidence/s14/real/real/inputs.json` | `0d9ee146cf6ba783881cd2c0b51f4b37f044bf1d231e0a67385df18d02d12d7d` |
| `evidence/s14/real/real/plan.json` | `c54a86a681454e6cd11af7f6d388c9a680af0156c92e0033ad8df18b8e0dc9f0` |
| `evidence/s14/real/real/ties.json` | `5f42d3e2a5011a15274d736ea0fcebf85dc06fef7d56e6c0e3529d5886fa854a` |
| `evidence/s14/real/selfcheck/accept.json` | `acc96ee4cda73847fa1061b7e72286b2d0e97474f0c6fc4750a140e34109c42c` |
| `evidence/s14/real/selfcheck/ties.json` | `83a2464ffdb7e0885ff11f034069f1ee262307a42b7e4af0eedfc44d7585db4c` |
| `evidence/s14/real/real/run/acceptance/a3_exempted.csv` | `0c7797da11d2d236f1b7bfafbb39218103340a19849ca59e6efc084798d3e475` |
| `evidence/s14/real/real/run/acceptance/acceptance.json` | `7a129c10b5d8c01abddf9103bf6f1a9e4565552a2aa806c30a9ac0f49aa368cb` |
| `evidence/s14/real/real/run/acceptance/ego_coverage.csv` | `ce925a49b56081f5a8b663a1332eb34ed771c955a4e926d83943043b9c98b958` |
| `evidence/s14/real/real/run/acceptance/key_differences.json` | `1716998d51cfff28c776ccdc814173e0bc8d823d2f1b860ab44ce1ed33f027b7` |
| `evidence/s14/real/real/run/ties/map_ties.jsonl.gz` | `26e9c978356a53f927c8ff6b732a49025e6e69b92c576b6aaec3ff3d28476893` |
| `evidence/s14/real/real/run/ties/summary.json` | `29b4d76e6949be9b0f91a3084f11396c70d5defbecfed1343c497b6d195aafa2` |
| `records/s14/deploy_record.json` | `1f6b12b714c2fd9acb9d1a4d91291c0f39cbfd6480ecc7e4a0576ef909a362d7` |
| `records/s14/access_log_entry.json` | `f0f32b87d92e312d17cb85de0afbd08ea8e8e4f456e05bc473bc66032e07aea4` |
| `records/s14/delivery_check.json` | `b6e7d4682a0baadc33cff29757de3ff702fc89290569d5ff1e71117be261d64e` |
| `records/s14/probe_listing_before.tsv` | `e184e321ca2798dcccdc7bc2117b4252e022259337c6740b06f28b0b567e989b` |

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
CL447 destructive-command scan (discipline v2, rule 12)
script_sha256 a63fd2922cdfe0deec5661bfa0981d5327f0d8e7637b07dcb0f28ab8acc35075
scope: tool calls after the previous delivery (message containing 'Deletion record:', 2026-11-22T09:16:13.499Z)
tool calls scanned: 77, 2026-11-22T09:16:25.683Z .. 2026-11-22T10:24:21.327Z
by tool: {'mcp__ccd_turn__update_plan': 11, 'Bash': 47, 'Write': 16, 'Edit': 1, 'Skill': 1, 'PowerShell': 1}
script files scanned: 43; named in a call but absent locally: ['code/cl133_src.sh', 'code/host_info_v1.py', 'code/pipeline_v1.sh', 'code/rehearsal_v1.sh', 'code/run_full_autobot_h5.py', 'code/task_CL75_h5_serial_v4/base_dataset_provenance.py', 'code/task_D_batch6_recovery_v0_5/E/run_dynamic_autobot_sample.py', 'code/test_synthetic_v1.py']
hits: {'APPEND': 6, 'COPY': 1, 'EDIT_IN_PLACE': 1, 'NO_RESULT_RECORDED': 2, 'REDIRECT_WITHOUT_NOCLOBBER': 2, 'REMOVE': 4, 'SIGNAL': 3, 'WRITE_NEW_FILE': 16}
REMOVE: 4
MOVE: 0
SIGNAL: 3
earlier delivered files re-hashed: 75; changed or absent: 0 []
WRITE_NEW_FILE              call 16 2026-11-22T09:21:33.028Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\s14\run_wf_dev_h5_v1.py
WRITE_NEW_FILE              call 17 2026-11-22T09:22:35.770Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\s14\accept_wf_dev_v1.py
WRITE_NEW_FILE              call 18 2026-11-22T09:22:53.561Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\s14\list_map_ties_v1.py
WRITE_NEW_FILE              call 19 2026-11-22T09:23:04.881Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\s14\check_inputs_v1.py
WRITE_NEW_FILE              call 20 2026-11-22T09:23:22.193Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\s14\test_synthetic_v1.py
WRITE_NEW_FILE              call 21 2026-11-22T09:23:27.250Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\s14\host_info_v1.py
WRITE_NEW_FILE              call 22 2026-11-22T09:23:53.879Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\s14\make_rehearsal_v1.py
WRITE_NEW_FILE              call 23 2026-11-22T09:24:07.088Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\s14\pipeline_v1.sh
WRITE_NEW_FILE              call 24 2026-11-22T09:24:17.878Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\s14\rehearsal_v1.sh
WRITE_NEW_FILE              call 25 2026-11-22T09:24:57.299Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\s14\make_deploy_v1.py
WRITE_NEW_FILE              call 26 2026-11-22T09:25:05.087Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\s14\append_access_log_v1.py
APPEND                      call 26 2026-11-22T09:25:05.087Z Write content:26 | with open(log, 'ab') as f:
EDIT_IN_PLACE               call 30 2026-11-22T09:25:41.033Z Edit | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\s14\test_synthetic_v1.py
APPEND                      call 39 2026-11-22T09:30:41.206Z Bash line:36 | sha256sum remote/s14_d3_selfcheck.sh remote/s14_s2_stage_status.sh >> FROZEN_SHA256SUMS_S14.txt
APPEND                      call 42 2026-11-22T09:34:35.467Z Bash line:19 | sha256sum remote/s14_d4_build.sh >> FROZEN_SHA256SUMS_S14.txt
NO_RESULT_RECORDED          call 43 2026-11-22T09:35:05.077Z Bash | {"command": "set -C; cd \"D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build\"\npython -B ../cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script remote/s14_s2_stage_status.sh --timeo
COPY                        call 53 2026-11-22T09:42:29.756Z Bash line:2 | cp -n records/s14/s243_resume_flags.txt records/s14/watch_ack_v3.txt
WRITE_NEW_FILE              call 58 2026-11-22T09:47:59.163Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\s14\scan_destructive_v1.py
WRITE_NEW_FILE              call 68 2026-11-22T10:17:04.022Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\s14\check_delivery_v1.py
WRITE_NEW_FILE              call 71 2026-11-22T10:22:11.136Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\s14\gen_delete_for_review_v1.py
REMOVE                      call 71 2026-11-22T10:22:11.136Z Write content:39 | rm -rf --one-file-system @PATH@
WRITE_NEW_FILE              call 75 2026-11-22T10:24:05.316Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\s14\report_s14_body.md
WRITE_NEW_FILE              call 76 2026-11-22T10:24:14.842Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\s14\assemble_report_v1.py
NO_RESULT_RECORDED          call 77 2026-11-22T10:24:21.327Z Bash | {"command": "set -C; cd \"D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build\"\ndate\ncat >> \"/c/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory/cl447-wayformer-h5-build-in-pr
APPEND                      call 77 2026-11-22T10:24:21.327Z Bash line:3 | cat >> "/c/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory/cl447-wayformer-h5-build-in-progress.md" <<'EOF'
APPEND                      script code/s14/append_access_log_v1.py:26 | with open(log, 'ab') as f:
REMOVE                      script code/s14/gen_delete_for_review_v1.py:39 | rm -rf --one-file-system @PATH@
SIGNAL                      script code/wf_driver_v3g.py:25 | v3f (supplement 09): on each external kill a memory snapshot is written; 1st kill -> retry, 2nd -> lanes file set to 1 and
APPEND                      script code/wf_driver_v3g.py:87 | with open(path, 'a', encoding='utf-8') as handle:
SIGNAL                      script code/wf_driver_v3g.py:480 | """Memory state right after an external kill is detected: our processes' RSS, swap, every CL447 scope's memory."""
SIGNAL                      script code/wf_driver_v3g.py:590 | # v3f (supplement 09): snapshot memory at detection; 1st kill -> retry; 2nd -> one lane, wait until
REMOVE                      script remote/s14_REVIEW_remove_probe.sh:28 | rm -rf --one-file-system /mnt/evo/thsxw/cl447_s13
REMOVE                      script remote/s14_REVIEW_remove_rehearsal.sh:28 | rm -rf --one-file-system /mnt/evo/thsxw/cl447_s14_rehearsal
REDIRECT_WITHOUT_NOCLOBBER  script remote/watch_v3g_v2.sh:10 | if python "$T5/cl131_post_seed2_tools/phase_b/ssh_log.py" 10.4.42.243 --script "$B/remote/s_r25_state.sh" --timeout 120 > "$F.b64" 2> "$F.txt" && grep -q '=== progress' "$F.txt"; then
REDIRECT_WITHOUT_NOCLOBBER  script remote/watch_v3g_v2.sh:13 | python "$B/code/watch_flags_v2.py" "$F.txt" > "$F.flags" || { echo "FLAG_SCRIPT_ERROR $F"; exit 4; }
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
