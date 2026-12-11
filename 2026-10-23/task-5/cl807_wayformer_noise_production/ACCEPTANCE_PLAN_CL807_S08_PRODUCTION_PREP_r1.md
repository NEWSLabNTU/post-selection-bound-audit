# CL807 种子 20261008 第 6 步验收计划 r1（以已签 07 r2 为底的生产候选派生、AST 比对、绑定与未签放行单）

Tier 2 - 判断错误会让 08 的放行单绑到错种子、错源根、错 NAS 或错 MTR 进程，或让份额计算与噪声抽取与 07 不同；只在 PC 的 records 与 142 的 s08_production_prep_r1 暂存，不启动生产、不读标签、不封存，可重做。
Action: none
开始写于 2026-12-07 19:24（台北时间，写前读钟），会话「CL462 接续」（执行方）。依据：负责人 08 第 6 步裁定 [C01]（不另写范围说明；07 第 6 步两条裁定 [C02] 延伸到 08；以已签的 07 r2 为底，计数替换只改种子相关的身份常数 07→08；份额计算与噪声抽取部分与 07 的 AST 完全相同，出现清单外的差异即停报；MTR 绑定为建放行单时仍在跑的运行，若已结束写 none 并说明；先写验收计划并记摘要，再派生、AST 比对、绑定、未签放行单，交审查（6）把关后交负责人签）；派发 46d78c38 第 6 节与第 1 节第 29 行（08 的第 6 步在 `s08_production_prep_r1`）[C03]。

范围：08 的生产候选（入口、NAS 输入模块、MTR 控制模块、续跑包装、内存准入模块）、08 的 NAS 绑定与拷贝回执、08 的 MTR 绑定、未签放行单（状态 DRAFT_NOT_RELEASED），以及 PC 上的模板检查与 MTR 结束处理桩测试、142 上的一次计划检查。底稿是负责人已签的 07 r2：`records/s07_production_prep_r2` 的 PREP_SHA256.txt [C05] 所列 9 个文件，已签放行单 [C04] 及其批准记录 [C06]。不在本计划里：08 生产的启动；续跑配置文件（需要父进程写出的 MTR_BASELINE.json 摘要；裁定 11:03 第 4 条 [C31] 只授权了 07 的续跑文件，08 是否同样随签字获得授权，放行单里请负责人签字时写明）；跨种子核对。07 生产（`production_s20261007_r1`，放行单 r2，14:44:45 提交 [C42]）同时在 MIG 上跑，本计划的步骤都不写它的两处写入点（`production_s20261007_r1`、`s07_production_prep_r2/production_exec_01`），也不发任何信号给它。

## 0 运行次序

1. R1 派生：`derive_s08_prep_code.py` [C08]，写 `records/s08_production_prep_r1/`（新目录）。
2. R2 派生重跑须拒绝（已存在的输出不被覆盖）。
3. R3 AST 比对：`check_s08_prep_ast.py` [C09]，标准输出单独存为 `records/CHECK_S08_PREP_AST_OUTPUT.txt`（不附加 rc 行，R5 读它的最后两行；rc 记入运行日志）。
4. R4 142 上只读查询 MTR 进程：`read_s08_mtr_identity_142.sh` [C10]，经 ssh142.py，`--timeout 120`（依据：07 的同一查询 #2273 [C45] 在运行日志 RUN_LOG_S07_PREP_r2.md 里记为 12:16:58–12:16:59，约 1 秒）。
5. R5 建绑定与未签放行单，并生成上传批文件和计划检查脚本：`build_s08_prep_materials.py` [C11]。
6. R6 PC 上的模板检查：`template_check_s08_local.py` [C12]。
7. R7 PC 上的 MTR 结束处理桩测试：`test_s08_mtr_end_r1.py` [C13]，对派生的 08 MTR 模块跑 07 r2b 桩测试 [C36] 的 9 例。
8. R8 派生 diff：`diff_s08_prep_local.sh` [C14]。
9. R9 上传前 df（sftp 批文件 `df_s08_prep_142.batch` [C15]，/tmp3 可用须 ≥ 1 TB），再一次上传到 142 的 `/tmp3/thsxw_wf/cl807/s08_production_prep_r1`（R5 生成的批文件，sftp）。
10. R10 142 上一次计划检查（R5 生成的脚本，经 ssh142.py，`--timeout 600`；依据：07 r2 的同类计划检查 #2275 [C41] 在运行日志 RUN_LOG_S07_PREP_r2.md 里记为 12:20:53–12:21:20，约 27 秒）。

本计划的摘要在任一工具首跑前记入 `records/PLAN_DIGEST_RECORD_S08_PREP_r1.txt`，claims 由 `verify_plan_claims.py` [C44] 核对，输出存 `records/PLAN_S08_PREP_r1_CLAIMS_CHECK.txt`。

每一步的输出存为 `records/` 下的新文件；某步不符即停在该步，不改写输出、不放宽检查；自己工具的缺陷按常设规则修好后以新文件名重跑并留各版（新版工具的摘要在其首跑前记入运行日志 `records/RUN_LOG_S08_PREP_r1.md`）。

## 1 性质行

| 行 | 检查脚本及摘要 | 期待值与来源 | 通过例 | 改一个字段的拒绝例 |
| --- | --- | --- | --- | --- |
| R1 计数替换派生（以已签 07 r2 为底） | `derive_s08_prep_code.py` [C08] | 07 r2 的 PREP_SHA256.txt [C05] 相符，5 份代码 [C22]–[C26] 的摘要与它所列及已签放行单 [C04] 里的入口、NAS 模块、MTR 模块摘要一致，放行单 status 为 approved；08 门包 WAVE [C16]、清单 [C17] 相符。入口第 11（源根 → s08_gates_r1）、12（WAVE → df238b6f…）、13（清单 → 0d5f7db3…）、15（种子）、19（record-only 信息 07 → 08）、65（import run_cl807_s08）、122 与 132（事件 seed）行；NAS 模块第 7（PREP → s08_production_prep_r1）、38（种子）行；MTR 模块第 19（源根）、41（s08_production_prep_r1）、45（种子）、166（from run_cl807_s08）行；续跑包装第 19（种子）、37（s08_resume_memory_v5）、39（源根）行；准入模块逐字节复制。每处出现次数与行号与上列一致，替换后不留 20261007、s07_、run_cl807_s07 与 07 的 WAVE/清单摘要，行数不变；剩下提到 06/07 的文字行（文档串与注释）以 KEPT_TEXT 列出。来源：负责人裁定 [C01][C02] | `DERIVED_FILES 5`，5 行 `DERIVED`，列出的 `KEPT_TEXT` 行 | 任一替换的次数或行号不符 → SystemExit，不写任何文件；R2：同一脚本再跑一次 → `output folder exists`，非零退出 |
| R3 AST 比对（份额计算与噪声抽取与 07 相同） | `check_s08_prep_ast.py` [C09] | 对 07 r2 文件的 AST 只施加上列改动（按行号与旧值，计次）后，`ast.dump` 与 08 文件相等，文档串在内；入口的 `Production` 类（share_worker 与逐窗路径，第 73–109 行）里没有任何允许改动；准入模块逐字节相同；08 门包清单 [C17] 与 07 门包清单 [C18] 各 34 行，恰有 3 行不同且是所列 3 对（PRODUCTION_BINDINGS_CL788.json d23bf877 → e05e764a，即加了 08 checkpoint 的绑定文件；门计划 b6928f96 → 99f6dbe6；种子门脚本 run_cl807_s07.py ee117286 → run_cl807_s08.py 0545e0fb），其余 31 行相同，因此候选从门包导入的份额计算与噪声抽取模块（cl807_forward、cl807_artifacts、cl807_gates、model、gpu_rehearsal_r4、cl807_gpu_admission、wfledger）逐字节与 07 相同；入口以 base 导入的种子门脚本 [C21] 对 run_cl807_s07.py [C20] 的 AST 只差第 28 行 SEED、第 29 行 BINDINGS_SHA、第 87 行一条拒绝信息里的种子 | `AST_CASE` 5 行 OK、`MANIFEST_CASE` OK、`GATE_SCRIPT_CASE` OK、6 个自检 CAUGHT、`AST_TOTAL 13 UNEXPECTED 0`、`AST_RESULT PASS` | 自检 6 例各改一处，均须报出：share_worker 里一个常数改动；入口第 122 行种子退回 20261007；MTR 第 166 行退回 run_cl807_s07；MTR 模块结束处理常数 END_STATES 改动；清单一行摘要改动；门脚本 SEED 退回 20261007。实际文件出现清单外差异 → 停报 |
| R4 MTR 进程只读查询 | `read_s08_mtr_identity_142.sh` [C10]（由 07 的查询 [C38] 改 7 行，见 R8 diff：注释、守卫源路径 s08_gates_r1、事件名 S08；只读 /proc、nvidia-smi 与运行目录 `cl829-mtr-nuplan-s20261006-a0002`；MTR 的配置与生产者文件不打开） | GPU 1 上恰一个计算进程；登记守卫源 dcb15f83… 相符；60 步时序窗新鲜（≤60 秒），用登记核 `timing_window` 取，同 `capture()`；打印一行 `CL807_S08_MTR_IDENTITY`，含 run_end_record。来源：派发第 6 节第 1 条 [C03]；裁定 [C01][C02] | 一行 JSON，rc 0 | GPU 1 上没有或多于一个进程 → ValueError，不打印；时序窗陈旧 → ValueError：只读查询至多再做 2 次，间隔 ≥ 2 分钟，各存新文件，仍不成则停报。MTR 已结束（run_end_record 为真或无进程）→ 绑定为 none，停在 R5 之前报负责人（派生入口要求控制绑定，none 需要改代码，超出允许改动） |
| R5 绑定与未签放行单 | `build_s08_prep_materials.py` [C11] | 读 R3 输出，须以 `AST_TOTAL 13 UNEXPECTED 0`、`AST_RESULT PASS` 结尾，且含 5 份派生代码的摘要。已签 r2 与其未签候选 [C07] 只差 approval_record、approval_record_sha256、status 三键，批准记录摘要相符。NAS 拷贝回执：07 回执 [C29]（即 06 的字节）的键只有 cache_path、files、index_sha256、mount、schema、source、total_bytes、windows（无种子、无时间），字节复制；内容身份 INDEX 7f5ba0c4…、2915 窗、2916 文件、字节和、INDEX.json 摘要逐项核对。NAS 绑定：07 r2 绑定 [C28]（先核对同一 dump 逐字节复现）只改 seed 与 copy_receipt_path 两键。MTR 绑定：07 绑定 [C27] 的键集；读数须与 07 绑定是同一进程实例与同一运行（pid、启动 ticks、完整命令行、run_id、时序文件路径/设备/inode、配置路径与 `--config-sha256` 参数、生产者路径、GPU、输出与谱系路径、run_start、比对源都相同）；改动的键只能在 at、baseline、baseline_age_s、baseline_policy（种子一处）、cl807_seed 之内；producer_sha256 与 ruling_source_sha256 从 07 绑定带入。放行单：已签 07 r2 的键；seed 20261008、destination `/tmp3/thsxw_wf/cl807/production_s20261008_r1`、run_name 相应、入口与两个模块摘要取派生文件、源 WAVE/清单为 08 的、两个绑定的路径与摘要为 08 的、approval_record 与其摘要为 null、status DRAFT_NOT_RELEASED、statements 换为 8 条，20 个份额与 mtr_excess_action record_only 不变；改动的键恰为这 12 个。statements 8 条：负责人账本裁定（派发第 0 节第 1 条“08 is treated the same once its disposition is done”，附 08 处置 [C33][C34]）；r4 第 2.3 节次序（三个正式账本在建单前都已存在，06/07/08 门 WAVE 的 formal 摘要 [C43][C19][C16]，08 的 CPU 与 GPU 门已在其正式账本上通过 [C39][C40]，无次序变更）；封存前的跨种子核对；MTR record_only 提议与所绑进程（与 07 绑定同一实例与运行）及结束处理（07 r2 的补充 03 [C30] 决定 1）；续跑形式 (i) 与包装/准入摘要，续跑文件在父进程启动后写（同 06 [C32] 与 07），11:03 第 4 条是否延伸到 08 请负责人签字时写明；NAS 内容身份；次序（07 生产退出、MIG 空出后 08 才占用，不抢占）；派生说明（以已签 r2 为底，只改种子身份常数，引 R3 输出摘要）。另写 PREP_SHA256.txt、上传批文件、计划检查脚本（07 r1 计划模板 [C35] 计数替换：08 的目录、生产目录、门根、事件名；find 剪掉 07 生产的两处写入点与 plan_check_env），打印各自摘要 | `BUILD_RESULT PASS`；`NAS_BINDING_CHANGED_KEYS ['copy_receipt_path', 'seed']`；`MTR_READING … same_process_and_run_as_s07_binding True … run_end_record False`；放行单 status DRAFT_NOT_RELEASED、shares 20、statements 8 | MTR 读数与 07 绑定不是同一实例或运行 → STOP（生产者摘要不能带入，报负责人）；run_end_record 为真 → STOP（写 none 并说明，报负责人）；AST 输出不是通过 → STOP；任一输入摘要不符 → STOP；任一输出已存在或派生目录里有代码以外的文件 → STOP |
| R6 模板检查（派生入口自己的 validate_release） | `template_check_s08_local.py` [C12] | 候选放行单 op template-check：退出 0，`CL807_PRODUCTION_TEMPLATE_OK` 为 status DRAFT_NOT_RELEASED、shares 20、execution false | 实际候选 | 7 个拒绝例，各改一字段，均须非零退出并给出入口自己的信息：seed 20261007；源 WAVE 为 07 的；入口摘要为 07 已签入口的；去掉 mtr_excess_action（`08 MTR record-only ruling is not bound`）；destination 为 07 的生产目录；少一个份额；对未签候选用 op parent（`separate production approval is required`）。`TEMPLATE_TOTAL 8 UNEXPECTED 0`、`TEMPLATE_RESULT PASS` |
| R7 MTR 结束处理桩测试（08 模块） | `test_s08_mtr_end_r1.py` [C13]（07 r2b 桩测试 [C36] 只改模块路径、run_cl807_s08 桩名与种子、文档串首行与用法行） | 07 在 07 模块上 9/9 通过 [C37]；08 模块与 07 模块 AST 只差 R3 所列 4 处常数，期待同样 9/9：T1 活跃基线、T2 流陈旧 → 75、T3/T3b 进程消失无结束记录 → 拒绝/75、T4 份额中途出现结束记录 → 不中止并写 mtr_end、T5 结束后开始的份额与父进程捕获 → baseline None 带记录、T6/T7 记录指向别的运行 → 拒绝/75、T8 空记录重读 | `SUMMARY 9/9` | 每例本身含拒绝期待；任一例不符 → 停报（不改测试条件） |
| R8 派生 diff | `diff_s08_prep_local.sh` [C14] | 代码对的改动行数（diff 的 `-` 与 `+` 行）：入口 16（8 行）、NAS 模块 4（2 行）、MTR 模块 8（4 行）、续跑包装 6（3 行）、准入模块 IDENTICAL；NAS 拷贝回执 IDENTICAL（0d68a41a…）；NAS 绑定 4（2 行）；MTR 绑定、放行单、PREP_SHA256 的改动行照实列出；门脚本 run_cl807_s07.py → run_cl807_s08.py 6（3 行）；MTR 查询 07 → 08 14（7 行） | 上列计数 | 代码对的计数与 R1/R3 的改动表不一致 → 停报 |
| R9 上传前 df 与一次上传 | `df_s08_prep_142.batch` [C15]；R5 生成的 `records/upload_s08_prep_142.batch`（摘要见 R5 输出，跑前不改） | df：/tmp3 可用 ≥ 1 TB（取 sftp df 的 Avail 列，单位 KiB，须 ≥ 1,000,000,000 KiB，比 1 TB 略严）。上传：先 `mkdir /tmp3/thsxw_wf/cl807/s08_production_prep_r1`，再 put 10 个文件（5 份代码、4 份回执/绑定/放行单、PREP_SHA256.txt）；sftp rc 0 | 实际 df 与上传 | 可用不足 1 TB → 不上传，停报；目录已存在 → mkdir 失败，批处理中止（批文件里无 `-` 前缀），不覆盖 |
| R10 一次计划检查（不前向、不提交生产） | R5 生成的 `records/plan_s08_prep_candidate_142.sh`（摘要见 R5 输出，跑前不改） | sha256sum -c：9 个暂存文件、PREP_SHA256.txt、08 门根 WAVE 与清单共 12 行 OK；`production_s20261008_r1` 前后都不存在；在 s08_production_prep_r1 下新建 plan_check_env 和标记文件，TMPDIR/XDG_CACHE_HOME/MPLCONFIGDIR/TORCH_HOME 指向它；审计钩子：本地历史缓存读取、08 生产目录访问、NAS 写入、plan_check_env 以外的任何写模式打开、mkdir、改名、删除、链接、截断、chmod/utime/chown 都立即拒绝，plan_check_env 内的写入列出；入口 op plan 打印 `CL807_PRODUCTION_PLAN`：seed 20261008、windows 2915、shares 20、execution false、protected_training_admission NOT_RETRIED、index_sha256 7f5ba0c4…、nas_reads 5；实际 NAS 读路径集合 = INDEX.json 加 08 WAVE 的 5 个演练窗；`CL807_S08_NAS_NON_FORWARD_PLAN_PASS`（actual_read_paths 6）；find 列出标记之后 cl807 下（除 production_s20261007_r1、s07_production_prep_r2/production_exec_01 与 plan_check_env）以及 ~/.cache、~/.config 下改动的文件，期待 cl807 下为空。来源：裁定 [C01][C02] 第 2 条；派发第 6 节 [C03] | 实际暂存的候选 | 任一摘要不符 → sha256sum -c 失败，set -e 停；生产目录存在 → test 失败停；审计钩子拒绝任一访问 → ValueError；读路径集合不同 → ValueError。计划检查只跑一次，失败不自行重跑，停报 |

## 2 已知的覆盖边界

- 审计钩子只看得到 Python 层的打开与文件系统调用，C 扩展内部的写入看不到；find 补看 cl807（除 07 生产的两处写入点与 plan_check_env）、~/.cache、~/.config 三处，不看其他目录。07 生产与 MTR 自己在 ~/.cache、~/.config 下的改动也会被列出，照实写出，不归给本计划。
- 计划检查不前向、不碰 GPU（CUDA_VISIBLE_DEVICES 为空），也不做 MTR 准入（NOT_RETRIED）；份额计算在 GPU 上的行为由 R3 的 AST 相同与门包成员逐字节相同来保证，不在此实测。
- MTR 绑定是 R4 时点的快照。08 生产要等 07 生产退出才启动，其间 MTR 可能结束：父进程启动时 `capture()` 先看所绑运行自己的结束记录，有则以它代替时序基线（R7 的 T5）；没有则重新核对 pid、启动 ticks、命令行、配置与生产者文件摘要、最近一次 run_start，不符即拒绝，绑定须重建。
- 生产者摘要是从 07 绑定（由 06 绑定带入）带来的，本次没有重新计算（同一进程实例的条件下）；MTR 配置摘要取进程自己的 `--config-sha256` 参数。
- R7 在 PC 上用替身进程、桩 GPU 列表与人工时序文件测试 08 模块的结束处理；/proc 读取与真实 nvidia-smi 在 PC 上不能跑，identity() 本身由 R3 证明与 07 相同。
- 续跑文件不在本计划里；其授权是否随签字延伸到 08，由负责人签字时写明。

## 3 停报项

- R3 出现清单外差异，或任何改动会触及份额计算与噪声抽取。
- MTR 已结束（写 none 并说明）或换了进程实例或运行（R4/R5）。
- 任一输入摘要不符、任一输出已存在。
- /tmp3 可用不足 1 TB；上传目标目录已存在。
- 计划检查任一项不符；142 上 s08_production_prep_r1 以外出现本计划的写入。
- 07 生产停在 75 或别的非零退出（按 07 已签放行单与续跑规则另行处理，本计划暂停在当前步）。

## 4 交付

R1–R10 各自的输出文件（路径与摘要）；派生 diff；AST 比对输出；MTR 查询原始输出；桩测试输出；未签放行单及其摘要；计划检查原始输出；实际时间；本计划及其摘要；差错与披露。报告过 v6 提交门后交审查（6）一次把关，再交负责人签。

```claims
C01 | sha | cl807_wayformer_noise_production/records/OWNER_RULINGS_S08_STEP6_20261207.txt | 93c75970e5f6f7064baeb4baa7ff98de752e90186398428c83f085ac232f8418
C02 | sha | cl807_wayformer_noise_production/records/OWNER_RULINGS_S07_STEP6_20261207.txt | 8df8ccb8eeadd0015a3d162d2b7f3bac750f1c8e3cd34340889d797f1143c309
C03 | sha | cl807_wayformer_noise_production/DISPATCH_CL807_S07_S08_GATES_20261206.md | 46d78c385a950abf81d114055b15cc48d886c1a3220bba20ba0c039fe7cd7c2b
C04 | sha | cl807_wayformer_noise_production/records/s07_production_prep_r2/PRODUCTION_RELEASE_APPROVED_CL807_S07_r2.json | 35c620da1937faa031db288f9bfe3fde323bb6b91ba42b4ece241dcccb3955df
C05 | sha | cl807_wayformer_noise_production/records/s07_production_prep_r2/PREP_SHA256.txt | 6ec5c4fdc27c29ffe57f5cf001be2baf348a005d61bf2be1c540e38a377e1349
C06 | sha | cl807_wayformer_noise_production/records/s07_production_prep_r2/APPROVAL_RECORD_CL807_S07_RELEASE_R2.txt | 31dbdd2b4e6ebd57abdb38b8c3b3bc4277d63ba5c711c91f34ade79a85e08d5a
C07 | sha | cl807_wayformer_noise_production/records/s07_production_prep_r2/PRODUCTION_RELEASE_CANDIDATE_CL807_S07_r2.json | 5569ad7d1aa4566a3ee9523fdeface2364fd87c609158d4c559e462e3e174308
C08 | sha | cl807_wayformer_noise_production/records/s08_prep_tools/derive_s08_prep_code.py | 8409c05dd5bd58a997d1f6c7fd2e96c7297cc181786f42c0b25e29517b380019
C09 | sha | cl807_wayformer_noise_production/records/s08_prep_tools/check_s08_prep_ast.py | 5598c4680a519304c457c5e9c8b2c7bcccf76a58160efa457a89ed53e91846d9
C10 | sha | cl807_wayformer_noise_production/records/s08_prep_tools/read_s08_mtr_identity_142.sh | ca4bcec40ad500a978ca66d2424c6889b7bfb91c4c0a3931f3b6f43aaf40275b
C11 | sha | cl807_wayformer_noise_production/records/s08_prep_tools/build_s08_prep_materials.py | 635f0a7686b892045d240ae094ff7ba643b9781ff55e2da1f5f049a20c11f4c4
C12 | sha | cl807_wayformer_noise_production/records/s08_prep_tools/template_check_s08_local.py | fedcf99b8a6efb8087d207666fc44d23ece57cda08aa6c7eb9a1bfcd635fd81d
C13 | sha | cl807_wayformer_noise_production/records/s08_prep_tools/test_s08_mtr_end_r1.py | 5b65b974f0804139638b474208cf74dd04fadb8b37538960cca681d79620f6d1
C14 | sha | cl807_wayformer_noise_production/records/s08_prep_tools/diff_s08_prep_local.sh | 24d2658d8fe209a303896abfc9416a451b290dfd24026efd43e603e655ac52b2
C15 | sha | cl807_wayformer_noise_production/records/df_s08_prep_142.batch | 9da34f836cefc864e086abb39ce028646cf96674b42ac106db1849126892a73c
C16 | sha | cl807_wayformer_noise_production/records/package_s08_gates_r1/WAVE.json | df238b6f0d7b119aa1b567859d988041f6d17275dc6af85d098b8b7e6b5fae16
C17 | sha | cl807_wayformer_noise_production/records/package_s08_gates_r1/BUNDLE_SHA256.txt | 0d5f7db357eeb641fc709a11b8d326bba4c1779d98ac7cdcf552df47d11b9afe
C18 | sha | cl807_wayformer_noise_production/records/package_s07_gates_r1/BUNDLE_SHA256.txt | 1ce1ee304235513843365f15d7d3ad060fa8969a1e9e15ce9c435b7d12720236
C19 | sha | cl807_wayformer_noise_production/records/package_s07_gates_r1/WAVE.json | 8d718771c42098519e62c25e5d19c2fb0c2a750d3e28fdb0ba2e762952176e48
C20 | sha | cl807_wayformer_noise_production/code/run_cl807_s07.py | ee11728638acb624e1f75d73220f4fbd5c4e4719f5210c651f8e3caac6fe0722
C21 | sha | cl807_wayformer_noise_production/code/run_cl807_s08.py | 0545e0fb192c632cdf972b77ce2440029825d2848f3c754d86564ade27240741
C22 | sha | cl807_wayformer_noise_production/records/s07_production_prep_r2/run_cl807_production_nas_r4.py | 05750714f248d6a2151b5498112c9aae3fe1dd2b6d4df9f141db0ae84d058f0c
C23 | sha | cl807_wayformer_noise_production/records/s07_production_prep_r2/cl807_nas_input_r1.py | b3db42392d516ca05afbcb2e2f7cac05149814015f8ce5aac81285ef760e1950
C24 | sha | cl807_wayformer_noise_production/records/s07_production_prep_r2/cl807_mtr_record_r4.py | 1232c6347aff5f9412220c345d3fe93f31f334c730810d5471d9945f92bc07b9
C25 | sha | cl807_wayformer_noise_production/records/s07_production_prep_r2/run_cl807_resume_memory_v5.py | b950112a8ddbb647c97f3714f54aa47a6036867a5325f98e6e57bc241ab42408
C26 | sha | cl807_wayformer_noise_production/records/s07_production_prep_r2/cl807_mig_memory_admission_v5.py | a860b81ad397c711f30708a230b48af37053edb770c8ca3c6692e97150a79449
C27 | sha | cl807_wayformer_noise_production/records/s07_production_prep_r2/MTR_WATCH_BINDING_S07_RECORD_r1.json | 524eee8aea99417ac671a2197a2eb5e548211831406550a01e47a2d29b54a61c
C28 | sha | cl807_wayformer_noise_production/records/s07_production_prep_r2/NAS_INPUT_BINDING_S07_r2.json | 13930d80ddbfd5345d737b14c2f658b6c14cbffe9a4806ffa98f6d077c34997f
C29 | sha | cl807_wayformer_noise_production/records/s07_production_prep_r2/NAS_COPY_RECEIPT_S07.json | 0d68a41a337585908ce22614c5cee58d853effb636d8053fab0b3cf5a7953671
C30 | sha | cl807_wayformer_noise_production/SUPPLEMENT_03_CL807_S07_STEP6_MTR_END_AND_CONTROLS_FIRST.md | 041beb1fa8d11333c66b234fdf33ecb78657741965eb4e473cf7f3f9ccc70cf4
C31 | sha | cl807_wayformer_noise_production/records/OWNER_RULINGS_S07_S08_SUPP01_20261207_1103.txt | ce5e5bf925ec6abf4c4cc26290d87e912983b30f61700cbb441184b8bb607fe8
C32 | sha | cl807_wayformer_noise_production/CONTINUATION_S06_MIG_MEMORY_v5.json | 232c09b5b4be26bda3c55224098b473e39154f1a0d74331dba3060c5613265be
C33 | sha | cl788_wayformer_ledger_stage_b/records/s08_disposition_142_copies_20261206_02/DELIVERY.json | c3e934b67efe7770ce98ce75d740edd2a9d354abded27f3e43a2df8633764fe4
C34 | sha | cl788_wayformer_ledger_stage_b/records/s08_disposition_142_copies_20261206_02/access_check.json | ef0e694064eda5d5aeefb93fffb90e1dff6b582065737166475948612467b694
C35 | sha | cl807_wayformer_noise_production/records/s07_prep_tools/build_s07_prep_materials.py | 8f3ed1443654bde3d15de846cd492ad6aea55f5131ee131da4079ad8e589fca4
C36 | sha | cl807_wayformer_noise_production/records/s07_prep_tools_r2/test_s07_mtr_end_r2b.py | 438c7d4ac4fb61ac0b4543aa9f2216a5e84e3447822e255571bab55a2b565a77
C37 | sha | cl807_wayformer_noise_production/records/TEST_S07_MTR_END_R2B_OUTPUT.txt | 776d9b53829851cca26c7ac79ddbd8942d772491bd990548f0e9516c0452da79
C38 | sha | cl807_wayformer_noise_production/records/s07_prep_tools/read_s07_mtr_identity_142.sh | 26cb76beeed9024efca86163381c01c724ba9a40a4d4472304164d5e290305a8
C39 | sha | cl807_wayformer_noise_production/REPORT_CL807_S08_GPU_SEGMENT_20261207.md | 422e14372a24f36722a58d27fd9ef0fd3a3111b2e4444b91ea48370e57c632a3
C40 | sha | cl807_wayformer_noise_production/records/CL807_S08_GPU_RECEIPTS_RAW.txt | 36f63988f97b8159cf40d87add0a5dd363820097830b87f53e4bc2fad08b8142
C41 | sha | cl807_wayformer_noise_production/records/CL807_S07_PREP_R2_PLAN_CHECK_RAW.txt | 0725c33d6546803ab4f8f9c59a90888b9d3a82db6fe0d8196f7c465bdada6c0c
C42 | sha | cl807_wayformer_noise_production/records/CL807_S07_PRODUCTION_LAUNCH_RAW.txt | 84f98056205f0a81b159614116eec6f459fc3e305241c3194013df0555e44ab6
C43 | sha | cl807_wayformer_noise_production/records/package_scopefix_r2/WAVE.json | 46b3ad57e28ae9006cc328195465a5c5ebeda946e75d6938bf5c65d23afa3f7c
C44 | sha | cl807_wayformer_noise_production/records/verify_plan_claims.py | 0805e28f355ee516a5252b1ccb1a06a71b59bd5ac7d76c3a99999390967e9281
C45 | sha | cl807_wayformer_noise_production/records/CL807_S07_MTR_IDENTITY_R2_RAW.txt | 4eb20d0d2f586ac879732496bdb328cf581bbdbeab6a408f9660efee423d31c6
```
