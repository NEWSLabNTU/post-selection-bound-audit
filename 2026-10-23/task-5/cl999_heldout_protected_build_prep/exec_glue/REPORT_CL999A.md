# REPORT CL999A：留出集无标签套用连接代码 `apply_heldout.py`

派发 `DISPATCH_CL999A_APPLY_GLUE.md`（cb57b358…82dd），回执 `CLAIMS_DISPATCH_CL999A_APPLY_GLUE_4.txt`（末行 PASS）。写于 2026-12-07。

## 0. 开头三项

- **驱动摘要**：`apply_heldout.py` = `ea55d505a8bd35b7aea3e89001548b50cb76a0b68987cc616719b385ba2e5ed6`（2026-12-06T23:50:10+0800 首次运行前记入 `records/PLAN_SHA256.txt`，之后未改）。
- **演练与旧入口是否逐字段相同**：**是，差异只在预先列明的字段**。三个系统的 `system_<id>.npz` 完全相同：每份 3,272 个数组全部按 dtype、形状、字节比较，元数据各 9,673 个标量叶加 3,271 个数组引用，两边一致，0 处差异。`common.npz`、三份 `displacement/<id>.json`、`displacement/sha256.json`、`package.json` 的差异全部落在计划第 P6 行列明的字段里，来源见 §2。
- **没有走到的步骤**：①留出集无标签输入的载入（没有绑定的载入器，§3.1）；②真实交接物与 CL984 三张真实回执；③受保护构建的真实输出（安全键和回执是替身，格式可能要与 CL999B 对齐）；④真实暴露管线；⑤失败分支：合并位 0 的退出 2、中途异常的部分封存、Landlock ABI 不足；⑥真实主机、盘位核算和真实规模的耗时。逐步见 `WALKTHROUGH_CL999A.md`。

**一项验收没过：P1。** 原因在我自己的检查脚本（禁用片段 `label` 匹配到了必须载入的已绑模块 `prelabel.py`）。按计划原文这一行不算通过；要让它通过就得改这一行必须通过情形的含义，所以停下等裁定，见 §1.1。

## 1. 验收结果（计划 `ACCEPTANCE_PLAN_CL999A.md`，df31f4ea…，首次运行前记录）

| 行 | 结果 | 必须通过的情形 | 单字段违规 | 记录 |
| --- | --- | --- | --- | --- |
| P0 | PASS | 34 个文件按摘要核对（33 个模块加驱动），v5 清单重算 8bc12a07 | `displacement.py` 翻一位被拒并点名；多放 `numpy.py` 以“unexpected file”被拒 | #6166 |
| P1 | **FAIL** | 拒绝探针 `EACCES` 1 次、打开 0 次；但违规列表里有 `code/prelabel.py` | 植入的 `.h5` 打开被标出；配置加 `.h5` 读根被 `load_config` 拒绝 | #6176、#6180 |
| P2 | PASS | 三系统替身各 56 字段，`mode = standin`；留出载入器直接拒绝 | 替身按 `real` 载入被拒；交接物摘要改一位在解码前被拒 | #6176 |
| P3 | PASS（补了一例） | `PUBLIC.json` 只有三个键，与 `RC`、`PASS` 一致，覆盖六个整数 | 加 `member_count` 被拒；流拒绝的补充例见 §1.2 | #6176、#6185 |
| P4 | PASS | 清单 10 个文件摘要全部复算相符，公共、系统、v1.1 字段无缺项，有封存时刻 | 删掉 `actions.M2.map_sha256` 被报缺 | #6176 |
| P5 | PASS | 驱动 AST 无禁用名，代码根无标签侧文件，代码根载入 30 个模块、标签侧 0 个，`label_join_count` 0 | 植入 `import postlabel` 被检出 | #6176 |
| P6 | PASS | 意外差异 0；比较第 02 版另核数组名集合与叶数（§2） | `actions.N6.score` 一个元素加 1 被检出 | #6176、#6182 |

### 1.1 P1：失败原因与待裁定事项

原始值（#6180，只读诊断 `tools/p1_diag_241.sh`，只扫已存的轨迹）：
- 含驱动禁用片段的轨迹行：`label` 4 行，全是 `code/prelabel.py`，其中 3 次成功打开，分别是代码核对、导入、收尾再核；另 1 次是不存在的 `__pycache__/prelabel.cpython-310.pyc`，ENOENT。`scenario` 4 行，全是运行环境里 `scenarionet` 包的元数据：`__editable__.scenarionet-0.0.1.pth`、它的 finder `.pyc`，以及 `scenarionet-0.0.1.dist-info/entry_points.txt` 两次。`.h5`、`truth`、`unlock`、`sealed`、`confirmation`、`judgement`、`real_fit`、`cl149_seed2_usability_gate` 都是 0 行。
- 代码根 `prelabel.py` 的摘要是 `0bfe9ee2…cbdb1`，等于 C08。
- 原因：`acceptance_checks.py` 的 `classify` 对落在代码根、输入、私有区的打开也套用驱动的输入禁用片段表（`FORBIDDEN_INPUT_TOKENS`，其中 `label` 是我自己加的，派发列的是 truth、真值、sealed、封存、confirmation、judgement）。C08 的文件名本身含 `label`，派发又要求载入它。
- 覆盖上还有一处要说明：同一函数对运行库路径（解释器环境目录）不套禁用片段，所以上面四行 `scenarionet` 元数据被归为 `runtime`，没有报出。它们是 Python 启动时 `site` 处理 `.pth` 和读入口点表产生的，不是场景数据。现版 P1 并不覆盖运行库路径的片段检查。

没有改检查脚本，也没有重跑 P1。请「留出线7b」裁定（我的建议是 A）：
- **A.** 写 P1 第 2 版（新文件），只在已存轨迹上重跑，不重跑驱动：代码根内的打开改为按“路径恰好是绑定摘要表里的文件”判定（字节已由 P0 和收尾再核保证）；其余所有成功打开（包括运行库路径）都套禁用片段，并把上面四行 `scenarionet` 元数据逐个点名写进计划，作为已知的环境元数据。这改变了 P1 必须通过情形的写法，所以需要裁定。
- **B.** 维持现版 P1 为 FAIL，由审稿方另行核对读集。

### 1.2 P3：补测流拒绝

计划 P3 的必须通过情形包括“驱动在流不是 `/dev/null` 时拒绝运行”，但 `acceptance_checks.py p3` 没有测这一句（正例只能由运行 RC 0 间接证明，因为守卫在 `:421-423`，在任何输入之前）。按 12-06 的规则，这算自有工具缺项，期望值不变，所以补了 `launch/f_p3_stream_241.sh`（#6185）：标准输出指向文件、私有区为 `checks/p3_stream/private` 新目录。结果：退出 3，`apply_error.txt` 末行 `Refused: the driver requires private standard streams`，私有区只有 `apply_error.txt` 和 `PUBLIC.json`（`{"decision_coverage":null,"exit_status":3,"merged_bit":0}`），标准输出 0 字节，轨迹里打开配置、输入或 cl131 读根的次数为 0。`CHECK p3_stream PASS`。

## 2. 演练逐字段比较

旧包：`/home/thsxw/cl131/cl965_apply_entry/stage1_r2_retry/private`（`apply_dev_retry.py`，staged 2026-12-05T09:02:02Z）。新包：`/home/thsxw/cl999_glue_rehearsal/r1/private`。输入相同：开发集无标签输入、R1 替身交接物和公开回执、CL965 合成暴露的复刻。

第 01 版 `tools/compare_packages.py`（#6176）只顺着元数据里的数组引用比较，也不打印叶数。为了核实覆盖面，加了第 02 版 `tools/compare_packages_02.py`（#6182）：差异表和判定原样导入第 01 版，另外核对数组名全集、比较全部数组（不论是否被引用），并打印两边的叶数。两版都是 PASS，第 01 版的输出保留。

| 文件 | 差异 | 来源 | 叶数核对 |
| --- | --- | --- | --- |
| `system_20261006/07/08.npz` | 0 | — | 各 3,272 个数组（3,271 个被引用加 `metadata`）全部字节相同；元素 2,909,725 / 3,959,222 / 2,522,681 |
| `common.npz` → `codes` | 键集不同：旧表多 7 个 CL965 入口文件，新表多 27 个 | 代码表是驱动暂存的模块集合，不是 CL965 的代码清单 | +20 |
| `common.npz` → `eligibility` | 新增 `decision_coverage`、`protected_coverage`、`safe_keys_sha256`；`coverage_digest` 改为受保护回执的摘要（093ac89f…）；`source` 改为替身说明 | 资格改由受保护安全键与回执给出（第二阶段接口） | +6 +4 +1 |
| `common.npz` 其余（键序、α、录制、车日、城市、车辆、日期、`eligibility.keys`、暴露） | 0 | — | 合计 20,664 → 20,695，+31 = 20 + 11，对上 |
| `displacement/<id>.json` × 3 → `code_digests` | 同上，代码表不同 | 同一张代码表传给 `prelabel.seal_prelabel` | 各 +20（83,313→83,333、148,313→148,333、59,713→59,733） |
| `displacement/sha256.json` | 三个摘要不同 | 上面三份 JSON 含代码表 | 3 → 3 |
| `package.json` → `artifacts`、`staged_utc` | `common.npz`、`displacement/sha256.json` 的摘要和封存时刻不同 | npz 内嵌 zip 时间戳与代码表；封存时刻 | 10 → 10 |

不比较：旧入口的 `verification.json`（新驱动写 `driver_evidence.json`）、`one_recording_per_day/`（CL965 的合成分支）、两次运行的 `read.trace`。

## 3. 真实运行前必须解决的事项（需要裁定）

1. **留出无标签载入器没有绑定。** `cl449.inputs.LabelFree` 要求 `folds_csv` 和 `expected_fold_counts`，规格 §6.2 禁止给新日期编折，所以已绑代码里没有能载入留出输入的载入器。驱动的真实分支 `load_heldout_system`（`:374-375`）直接抛 `HeldoutLoaderNotBound`。按派发“需要改才能串起来时停下报告”，我没有改 `inputs.py`，也没有写新载入器。需要裁定：在受保护构建之前另写并绑定一个留出载入器（不用折、窗口集取自受保护安全键），还是走别的路径。
2. **顺序缺陷（本版不得用于真实运行）。** 在 `('heldout','real')` 模式下，第一个系统的真实交接物会先在 `:479` 被打开，然后才在 `:480` 因载入器未绑定而拒绝。下一版必须在配置阶段（`load_config`，任何输入之前）就拒绝没有绑定载入器的真实模式，或者把载入器放到交接物之前。
3. **受保护回执格式是本驱动约定的。** 安全键用第二阶段 `protected_eligibility.py` 的格式（`{key, qualified}` 列表、按 UTF-8 排序）；回执字段 `safe_keys_sha256`、`coverage`、`source` 是我定的。CL999B 的受保护构建若输出别的格式，需要对齐（我没有读 `exec_build`）。
4. 真实暴露管线的产物格式按 CL965 合成暴露记录复刻（`pipeline_sha256`、按城市与车日排序的日、标志与命中键），真实产物到时要核对。

## 4. 其他说明

- 已绑模块一个字节都没改。`bands.py`（9d394c0e…）和 `postlabel.py`（1fadad15…）只以摘要写进驱动的 `CL949_POST_JOIN` 表与证据，没有复制到代码根，也没有导入。
- `cl162/__init__.py`、`core.py`、`features_v1.py` 取自 `cl449_v5_frozen/frozen/cl162v12`，与 CL224 树里的同名文件逐字节相同（#6162）。`cl131` 整个包 12 个文件都暂存了，因为 `common.tools_sha256()` 会对自身目录下的全部 `.py` 求摘要。
- 读集：strace 成功打开计数为代码、输入、私有区 61,562 次，运行库 2,301 次，伪文件系统 6 次，`/etc` 1 次，失败或仅路径 1,050 次（#6176）。没有打开任何 `.h5`，也没有路径含 truth、真值、sealed、封存、confirmation、judgement。
- 我没有连 243，没有打开封存切分清单、留出场景或 H5、三份真实交接物、盲终拟合封存目录、`real_fit`、`cl149_seed2_usability_gate` 或开发集访问日志，也没有读 `exec_build`。私有区内容只由验收脚本在 241 上读取（P4 复算摘要、P5 读载入模块表），没有读出到本机。
- 241 上的写入只在 `/home/thsxw/cl999_glue_rehearsal/r1`，每次写入前都查过 `df`（/home 剩余约 2.37 TB）。没有碰别人的进程或 MPS，没有用 sudo，只用 CPU（`CUDA_VISIBLE_DEVICES=""`）。
- 远端时限的依据：驱动运行没有设时限，靠本地轮询（参照第一阶段 24.5 分钟的耗时）；检查用 900 秒（P0 在暂存里只用了几秒，比较读约 60 MB 的 npz）；状态与诊断用 120–180 秒。

### 4.1 自有工具的修正与补充（各版本都保留）

| 文件 | 摘要 | 为什么 |
| --- | --- | --- |
| `launch/c_status_241.sh` | a925fafb… | 原版：#6168 在 `set -e` 下，`PUBLIC.json` 还不存在时 rc 1 |
| `launch/c_status_241_02.sh` | b590d54c… | 去掉 `set -e`，缺文件也能继续（#6169–#6171） |
| `launch/c_status_241_03.sh` | 78d20ecc… | 加每个进程的已用时间与 CPU 时间（#6172、#6175） |
| `tools/p1_diag_241.sh` | b55d1702… | P1 失败的只读诊断（#6180） |
| `tools/compare_packages_02.py`、`launch/e_compare02_241.sh` | e7c2b417…、987bcbdf… | 比较补数组名全集与叶数（#6182） |
| `launch/f_p3_stream_241.sh` | 5a4a1d1e… | P3 补测流拒绝（#6185）。首次运行前把 `ls` 改成 `LC_ALL=C`（草稿内修改） |
| `tools/syntax_check_02.py` | 5c776fe6… | 解析检查纳入新的 Python 文件 |

计划摘要记录之前，`acceptance_checks.py` 和计划有过草稿修改：P2 字段数改为 `len(FIELDS)` = 56，模块数从 31 改为 33。

**违反规则一处：** 写好 `compare_packages_02.py` 后，我在本机用了一次行内 `python -c` 做语法解析，违反“检查一律写成脚本”的规则。随后用脚本 `syntax_check_02.py` 重做了这项检查（SYNTAX PASS）。

### 4.2 SSH 调用（都经 `ssh_log.py` 原版，每次先执行 `nvidia-smi` 与 `free -g`）

我的调用：#6160–#6164（只读探查）、#6166（暂存与 P0）、#6167（启动）、#6168–#6172 与 #6175（状态）、#6176（P1–P5 与比较）、#6180（P1 诊断）、#6182（比较第 02 版）、#6185（P3 流拒绝）。#6165、#6173、#6174、#6177、#6178（CL999B 连 243）和 #6179、#6181 是其他会话的调用。我的调用的输出和元数据副本都在 `records/ssh_<n>_*`。

## 5. 交付文件

见 `SHA256SUMS_CL999A.txt`。要点：`apply_heldout.py`、`ACCEPTANCE_PLAN_CL999A.md`、`records/PLAN_SHA256.txt`、`WALKTHROUGH_CL999A.md`、`tools/`、`launch/`、`records/`（含 #6176 检查与比较的原始输出、#6182、#6185）。

交付后停下，由「留出线7b」把关。待裁定：§1.1 P1（A 或 B）、§3.1 留出载入器、§3.2 顺序缺陷的修法、§3.3 回执格式的对齐。
