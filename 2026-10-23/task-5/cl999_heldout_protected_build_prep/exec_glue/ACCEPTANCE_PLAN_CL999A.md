# CL999A 验收计划：留出集无标签套用连接代码 `apply_heldout.py`

写于 2026-12-06，首次运行之前。被验对象是本目录的 `apply_heldout.py`（摘要见 `records/PLAN_SHA256.txt`，与本计划同时记下）。检查脚本是 `tools/acceptance_checks.py` 与 `tools/compare_packages.py`。全部检查都在 241 的一次性演练目录 `/home/thsxw/cl999_glue_rehearsal/r1` 上运行，输入是 CL965 第一阶段重试用过的开发集无标签输入和替身交接物。某一行的违规情形如果没有被拒，这一行不算通过；期望值不为让检查通过而改。

| 性质 | 检查脚本 | 必须通过的情形 | 单字段违规，必须被拒 |
| --- | --- | --- | --- |
| P0 模块按摘要原样载入，导入只取自一个固定目录 | `acceptance_checks.py p0` | 演练代码根里 33 个模块逐个等于驱动内嵌摘要表（第一阶段清单 C06、第二阶段绑定 C07、位移模块 C08/C09、v5 清单 8bc12a07 的逐文件摘要），内嵌 v5 表重算出 8bc12a07 | 代码根副本里 `displacement.py` 末字节翻转一位 → `verify_code` 拒绝并点名该文件；另一副本多放一个空 `numpy.py` → 以“unexpected file”拒绝 |
| P1 输入只有获批的无标签输入，读集隔离沿用第一阶段 | `acceptance_checks.py p1` | strace 记录的每个成功读打开都落在代码根、配置所列输入与读根、私有区、运行库或伪文件系统里，没有一个落在其外或含禁用片段；拒绝探针至少一次 `EACCES`、零次打开成功 | 在轨迹末尾加一行成功打开 `…/source.h5` → 被标为违规；配置的 `read_roots` 多加一个 `.h5` 路径 → `load_config` 以“declared input path not allowed”拒绝 |
| P2 交接物只由配置路径加回执里的交接物摘要核对后载入；演练只用替身 | `acceptance_checks.py p2` | 三系统替身交接物各载入 56 个字段，身份 `mode` 为 `standin`；真实模式加载器直接拒绝（未绑定，见报告） | 同一替身按 `real` 模式载入 → 拒绝；配置里交接物摘要改一位十六进制 → 在解码前拒绝 |
| P3 标签前可读的只有退出状态、计数与合并位 | `acceptance_checks.py p3` | `PUBLIC.json` 只有 `exit_status`、`merged_bit`、`decision_coverage` 三个键，前两者与包装器写的 `RC`、`PASS` 一致，计数只含覆盖比较的六个整数；驱动的标准输出与错误流都指向 `/dev/null`，驱动在流不是 `/dev/null` 时拒绝运行 | 在同一摘要里加一个 `member_count` 字段 → 检查拒绝 |
| P4 封存包按规格第 8 条与 v1.1 位移份额清单组织，每系统一份，每个文件有摘要 | `acceptance_checks.py p4` | `seal_manifest.json` 所列共 10 个文件摘要全部复算相符；`common.npz` 含键序、α、录制／车日／城市／车辆／日期、资格与覆盖、暴露的逐日标志与两种命中键尺度、代码表；每系统 `system_<id>.npz` 含各臂的分数、动作与输出、M2 映射及其摘要和计数、两个 W 池、A-S、P_diff 与分格、诊断计数、首轮参照，`displacement/<id>.json` 含 v1.1 清单各项（S 行号、两组出手标志、D′/D″、两个分点、两组成员、σ′π′σ″π″、两个逐窗指标、安慰剂种子与假组、三项核对）；`package.json` 有封存时刻 | 从一个系统的元数据副本里删掉 `actions.M2.map_sha256` → 检查报缺这一项 |
| P5 驱动到封存为止，不含连接标签的代码路径 | `acceptance_checks.py p5` | 驱动源码的 AST 里没有 `bands`、`postlabel`、`read_after_connection`、`apply_increments`、`check_closure`、`h5py`、`truth`、`labels` 等名字；代码根里没有这类文件；运行后从代码根载入的模块里没有这类模块；`label_join_count` 为 0 | 在驱动源码副本末尾加 `import postlabel` → 扫描检出 `postlabel` |
| P6 与 `apply_dev_retry.py` 的演练结果在相同输入上逐字段相同 | `compare_packages.py` | 旧包 `stage1_r2_retry/private` 与新包逐文件、逐字段比较（数组比 dtype、形状与字节）；差异只能出现在预先列明的字段：`common.codes`、`common.eligibility`、`displacement/<id>.json` 的 `code_digests`、`displacement/sha256.json`、`package.json` 的 `artifacts` 与 `staged_utc`，各自来源写在脚本里 | 在内存里把新包一个系统 `actions.N6.score` 的一个有限元素加 1 → 比较检出至少一处差异 |

不比较的文件及原因：旧入口的 `verification.json`（第一阶段验收证据，新驱动改写 `driver_evidence.json`）、`one_recording_per_day/`（第一阶段的合成分支，不属于留出驱动）、两次运行各自的 `read.trace`。

自有工具（检查脚本、比较脚本、启动生成器）出错时按 12-06 的裁定修正后重跑，各版本与输出都保留并在报告里列出；被验模块或驱动给出与本计划不符的结果、或需要改情形与期望值时停下报告。
