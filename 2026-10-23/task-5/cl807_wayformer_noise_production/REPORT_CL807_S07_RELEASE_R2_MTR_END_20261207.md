# CL807 种子 20261007 第 6 步：07 放行单 r2（MTR 结束处理）交付（2026-12-07）

Tier 2 - 若有错，07 生产会在 MTR 正常结束时停下，或在 MTR 仍在训练时停止看护，或 r2 绑到错的模块、绑定或目录；r2 只暂存在 PC 的 records/s07_production_prep_r2 与 142 的 /tmp3/thsxw_wf/cl807/s07_production_prep_r2 两个新目录，未启动生产，r1 的目录未写，可重做。
Action: none（不启动生产；r2 由审查（6）对与 r1 的差别一次把关，之后由负责人签）
写于 2026-12-07 12:33（台北时间），会话「CL462 接续」（执行方）。[N01]
依据：补充 03 [C01]；负责人对补充 03 的决定，签第 0 节两条，第 2 条中把 CL137 写回比较放在 07 生产之后的一句不采用 [C02][C06]；负责人 11:03 的四条裁定 [C03]。

## 1 结论与请求

- r2 的 CPU 部分、一次上传和一次 142 计划检查都已做完并通过，逐步结果见第 3 节 [C15][C19][C21][C28][C37]。
- 未签放行单 r2 为 `records/s07_production_prep_r2/PRODUCTION_RELEASE_CANDIDATE_CL807_S07_r2.json`，摘要前缀 5569ad7d，status 为 DRAFT_NOT_RELEASED [C44][C16]。
- 142 上同名文件在 `/tmp3/thsxw_wf/cl807/s07_production_prep_r2`，计划检查核过它的摘要 [C40]。
- 请审查（6）对 r1→r2 的差别一次把关；之后请负责人签 r2（status 改为 approved 并给 approval_record）[N02]。
- 请负责人在签字前定一处说法：剩余风险触发后，剩余份额的续跑是否也由 11:03 第 4 条覆盖、不另行请示（第 5 节）[C04][C07][N02]。

## 2 r2 改了什么

### 2.1 文件对照（D1 diff 与 A1 AST）

| 文件 | r2 与 r1 的关系 |
| --- | --- |
| `run_cl807_production_nas_r4.py`（入口） | r1 原字节 [C32][C19] |
| `run_cl807_resume_memory_v5.py`（续跑包装） | r1 原字节 [C32][C19] |
| `cl807_mig_memory_admission_v5.py`（显存准入） | r1 原字节 [C32][C19] |
| `NAS_COPY_RECEIPT_S07.json` | r1 原字节 [C32] |
| `MTR_WATCH_BINDING_S07_RECORD_r1.json` | r1 原字节；Q1 读到 MTR 未变，按补充 03 原样带入 [C32][C14] |
| `cl807_nas_input_r1.py`（NAS 模块） | 只改第 7 行 PREP 为 s07_production_prep_r2 [C32][C19][C70] |
| `NAS_INPUT_BINDING_S07_r2.json` | 只改 copy_receipt_path 一键 [C17][C32] |
| `cl807_mtr_record_r4.py`（MTR 控制模块） | 结束处理，见 2.2 [C43][C20] |
| `PRODUCTION_RELEASE_CANDIDATE_CL807_S07_r2.json` | 改动的键恰好是 nas_input、statements、training_control [C16][C32] |

### 2.2 MTR 控制模块（A1 列出的全部改动）

- 未变：kernels、identity、admission_probe、record_only_observer、GUARD、GUARD_SHA、SOURCE、imports 与文档串 [C20]。
- load_control 只改一处目录常量，s07_production_prep_r1 改为 s07_production_prep_r2 [C20]。
- capture_live、validate_live 是 r1 的 capture、validate_sample 改名，函数体相同 [C20]。
- 新增的名字与声明一致，共 8 个：END_SCHEMA、END_STATES、end_record_path、ended、unless_ended、capture、validate_sample、end_aware_observer；没有删除，也没有未声明的名字 [C20]。
- gpu_context 有改动，下面几条是我对 r2 代码的读法 [C43][C20]。
  - 结束记录路径为 `<output>/runs/<run_id>/run_end_record.json`，须与所绑时序文件同一目录，否则拒绝 [C43]。训练入口的运行目录同样是 `<output>/runs/<run_id>` [C51]。
  - 07 所绑运行的记录路径为 `/tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002/runs/bb2dada56e5546769cbf5c08950e2de9/run_end_record.json` [C48]。
  - 有效记录须满足：schema 为 cl99-run-end-record-v1，run_id 等于所绑 run，terminal_state 为 finished 或 controlled_stopped，run_identity 等于所绑 run_start 的 root_id；否则以 "MTR end record does not name the bound run" 拒绝 [C43]。
  - 训练入口只在 finished 与 controlled_stopped 两种终态写这份记录，字段名与上面相同 [C52][C53]。
  - 训练入口先建文件再写入、不改名 [C54][C08]。所以读到空的或不完整的 JSON 时，隔 0.2 秒再读，最多再读 5 次，仍不可读就拒绝 [C43]。
  - 记录出现以前，r1 的各项检查照旧；某项检查失败时再看一次结束记录，没有记录就照 r1 抛出 [C43][C20]。
  - 进行中的份额：监视器每次轮询先看结束记录；第一次看到时写 `<receipt>.mtr_end.json`，含记录路径与 SHA-256，此后这个份额不再检查 MTR [C43]。
  - 之后的份额与父进程重启：capture 写结束形式的基线（baseline 为 null，带 mtr_end）；MTR 准入回执带 mtr_end 和 mtr_checks 的 skipped 说明；不起 MTR 监视线程 [C43]。

### 2.3 放行单 r2 的说明

- MTR 一条：照补充 03 第 0 节第 1 条写结束处理，附 12:17:00 的复读和剩余风险原句 [C48][C66]。
- 续跑一条：照 11:03 第 4 条写，并引负责人 12:05 原话"续跑文件随我签署的放行单一起获得授权，不另行请示"[C49][C05][C07]。r1 这一条要求续跑文件另经负责人授权才写，r2 不再保留这一要求 [C71][C32]。
- 次序一条：08 段退出后，MIG 依次跑补充 01 的 07 对照、08 对照、07 的 CL137 写回比较，各按补充 01 的准入；之后接 07 生产，须 r2 已签 [C50][C02]。
- 补充 03 第 2 条里 CL137 写回比较排在 07 生产之后的那一句，负责人未采用 [C06][C67]。
- 对照未通过各自核对时按补充 01 处理，不挡 07 生产，这句照补充 03 第 3 节写入次序一条 [C50][C68]。
- 新增一条修订说明，statements 共 8 条 [C16]。

## 3 检查结果（按计划次序）

计划 `ACCEPTANCE_PLAN_CL807_S07_PRODUCTION_PREP_r2.md` 的摘要前缀为 764e9702，12:16:48 记下摘要，早于它所列任何工具的首跑；声明核对 PASS [C08][C10][C09]。下表各步时间取自 `records/RUN_LOG_S07_PREP_r2.md`，来源是 date、stat 或 ssh142 日志 [C11][C72]。[N01]

| 步 | 时间 | 输出 | 结果 |
| --- | --- | --- | --- |
| Q1 MTR 复读（#2273） | 12:16:58–12:16:59 | `records/CL807_S07_MTR_IDENTITY_R2_RAW.txt` | 12:17:00 读数：所绑进程仍在，基线窗到 epoch 36，无结束记录 [C12][C13][C14] |
| B1 构建 | 12:17:09 | `records/BUILD_S07_PREP_R2_OUTPUT.txt` | BUILD_R2_RESULT PASS；MTR 与 r1 绑定相同 [C15][C14] |
| B1 重跑须拒绝 | 12:17:18 | `records/BUILD_S07_PREP_R2_RERUN_MUSTFAIL_OUTPUT.txt` | `STOP r2 folder exists`，rc 1 [C18] |
| A1 AST | 12:17:18 | `records/CHECK_S07_PREP_R2_AST_OUTPUT.txt` | R2_AST_TOTAL 10、UNEXPECTED 0；4 个自检全部报出 [C19][C20] |
| T1 模板检查 | 12:17:32 | `records/TEMPLATE_CHECK_S07_R2_LOCAL_OUTPUT.txt` | 候选通过，7 个单字段拒绝例全被拒，8/0 PASS [C21] |
| S1 桩测试（r1 测试） | 12:18:19 | `records/TEST_S07_MTR_END_R2_OUTPUT.txt` | 8/9，T1 不过，是测试自身的缺陷，见下 [C26][C27] |
| S1 桩测试（r2b 测试） | 12:19:45 | `records/TEST_S07_MTR_END_R2B_OUTPUT.txt` | 9/9 PASS [C28][C29] |
| D1 diff | 12:20:11 | `records/DIFF_S07_PREP_R1_R2.txt` | 5 份 IDENTICAL，其余 5 份（含 PREP_SHA256.txt）列出 diff [C32][C33] |
| df | 12:20:28 | `records/CL807_S07_PREP_R2_PREUPLOAD_DF_RAW.txt` | /tmp3 可用 2569290228 KiB，高于 1 TB [C34] |
| U1 上传 | 12:20:39–12:20:41 | `records/CL807_S07_PREP_R2_UPLOAD_RAW.txt` | 新建 r2 目录，传 10 个文件，rc 0 [C35][C36] |
| P1 计划检查（#2275） | 12:20:53–12:21:20 | `records/CL807_S07_PREP_R2_PLAN_CHECK_RAW.txt` | 通过，见下 [C37][C38][C39][C40][C41] |
| 与 r1 计划检查比对 | 12:24:28 | `records/CMP_S07_PLAN_CHECK_R1_R2.txt` | 四行结果与 r1 逐字节相同 [C42] |

P1 计划检查 [C41]：

- 12 个摘要 OK，即 r2 目录的 10 个文件加 07 门根的 WAVE 与清单 [C40]。
- 生产目录在检查前后都不存在 [C39]。
- 实际 NAS 读路径 6 条，NAS 写 0，plan_check_env 外写 0，未提交生产，准入未重试 [C37]。
- plan_check_env 内的写入为空 [C38]。
- 改动扫描（cl807 下除 s08_gates_r1 与 plan_check_env，加 ~/.cache、~/.config）未列出任何文件 [C41]。
- 读路径清单、计划事件、写入与通过四行与 r1 的计划检查逐字节相同 [C42]。

T1 模板检查：输出文件与 r1 的输出逐字节相同，两者摘要都是 decaa9c9 开头，因为输出行里不含目录名或放行单名 [C24][C25]。工具读的是 r2 目录与 r2 放行单（工具第 21、23 行）[C22][C23]。

S1 桩测试：

- r1 测试的 T1 要求准入回执带比值，但桩时序文件在基线之后没有新行，区间 0 行、比值为 None；这是 r1 代码本来的行为，不是 r2 模块的问题 [C27][C73][N01]。
- r2b 只在 T1 里加 1 秒等待，让基线之后有时序行；摘要在它首跑前记入运行记录 [C31][C73]。
- r1 测试与它的输出原样保留 [C30][C26]。

各性质行对应的结果：

| 行 | 依据 | 结果 |
| --- | --- | --- |
| Q1 | B1 的 MTR_READING_R2 行 | 与 r1 绑定相同，无结束记录 [C14] |
| M1 | S1 T4、T5 | 份额进行中出现结束记录：不中止，写 mtr_end 回执带路径与 SHA-256，份额跑完；结束后开始的份额：capture 为结束形式，续跑检查通过，准入回执带记录路径与 SHA-256，不起 MTR 线程 [C28] |
| M1 应失败 | S1 T3、T3b、T6、T7 | 进程消失、流陈旧、无记录：份额开始、capture、续跑检查都拒绝，进行中的份额以 75 中止；记录写的是别的 run：拒绝，或进行中以 75 中止 [C28] |
| M2 | S1 T1 | 活的基线：准入带区间与比值，无中止 [C28] |
| M2 应失败 | S1 T2 | 进程在、无记录、流陈旧：以 75 中止，信息为 training timing stream went stale [C28] |
| M3 | A1 | 改动与声明一致，4 个自检全部报出 [C19][C20] |
| M4 | S1 T3–T5、T8 | 三种情形都在 PC 上用桩进程、GPU 列表、时序文件与结束记录跑过；空记录 0.5 秒后写完可读，一直为空则拒绝 [C28] |
| R1 | B1、D1 | 改动键与 statements 数见第 2 节 [C16][C32] |
| R2 | T1 | 1 例通过、7 例被拒 [C21] |
| S2 | U1、P1 | r2 目录新建；P1 只在 plan_check_env 内写 [C36][C38][C37] |

## 4 MTR 读数与 08 段

- Q1 于 12:17:00：所绑 pid 632320 仍在它的 GPU 上，基线窗 60 行，末行在 epoch 36，无结束记录 [C12][C13][C14]。
- 补充 03 估计这个 MTR 运行约在 12-08 午夜到清晨结束 [C74]。按此，07 生产开始后会碰到 MTR 结束，r2 的结束处理会用上 [N01]。
- 08 链 12:20:16 的第 7 次读数：零幅阶段尚未退出，生产 R 1246 行、V 1888 行 [C61][C62][C63][C64]。我按 15 分钟一读继续看守 [N01]。

## 5 剩余风险、续跑说法与次序

- 剩余风险，照补充 03 第 2 节只报不修：若 MTR 最后一次存 checkpoint 时时序流静默超过 60 秒，而结束记录尚未出现，进行中的份额仍以 75 结束 [C04][C48]。S1 的 T2 就是这一行为 [C28]。
- 另一种情形：MTR 若不是正常结束，训练入口不写结束记录，r2 就和 r1 一样停下 [C53][C43]。
- 补充 03 第 31 行说剩余份额"在负责人届时给出的授权下续跑"[C04]。
- 负责人 11:03 第 4 条说续跑文件"随负责人签署的放行单一起获得授权，不另外请示"[C07]；12:05 又说"续跑文件随我签署的放行单一起获得授权，不另行请示"[C05]。
- r2 的 MTR 一条照抄补充 03 的剩余风险原句，续跑一条照第 4 条，所以剩余风险触发后的续跑，r2 里两句说法不一 [C48][C49][N01]。
- 请负责人定：若第 4 条也覆盖这种续跑，我另做 r3 只改 MTR 一条的末句（新文件名，r2 保留），或由负责人在 approval_record 里写明；若不覆盖，r2 照签，触发时我停下请示 [N02]。
- 次序：08 段退出后，我先逐个运行三个带准入的启动脚本，每个都做读回与核对，然后接 07 生产，须 r2 已签 [C02][C50]。
- 三个脚本依次为 07 对照、08 对照、CL137 写回比较 [C75][C76][C77]。补充 01 的工具 11:57:57 已备齐，此后到这份报告为止没有向 142 发送任何补充 01 的东西 [C78]。

## 6 覆盖边界

- 真实的 identity() 要读 /proc 与 nvidia-smi，不能在 PC 上跑；S1 用桩代替，A1 证明 identity() 与 r1 相同 [C08][C20]。
- S1 跑的是登记的 GPURehearsal 监视器（2 秒轮询），只把 os._exit(75) 换成记下 75 [C08]。
- P1 只跑入口的 plan 操作，到不了父进程的 capture 和份额，结束分支没有在 142 上跑过 [C08]。
- 真实的结束记录还不存在；字段名取自 PC 上的训练入口副本，补充 03 说明它与 r1 MTR 绑定的生产者摘要相同 [C52][C79]。
- 份额计算与噪声抽取在 GPU 上的行为，仍由 r1 的 AST 结果与入口原字节保证，未实测 [C19][C32][N01]。

## 7 差错与披露

- 本段有一次误发的空内联 `python - <<'EOF'` heredoc，没有内容，什么也没跑；它违反"每项检查写成脚本"的规则，没有结果被当作检查结论 [N01]。
- df 的 sftp 批里多写了一行 `ls -ld`，sftp 不支持，批在 df 之后以 rc 1 结束；df 读数已打印，上传批里没有这一行 [C34][C55]。
- S1 的 r1 测试缺陷与 r2b，见第 3 节 [C26][C31]。
- AST 工具与构建工具在计划记下摘要以前改过：AST 工具改用 deepcopy 并修正 added 的运算优先级；构建工具删去一行空操作，并钉住两份输入摘要。当时都未运行、未被引用，计划记的是改后的摘要 [C08][C09][N01]。
- 本报告第一次过 v6 门被拒：SUPERSEDED-OK 一行的标签在分号之后，前半句里的英文 only 没有标签 [C81]。第一稿（已填时）原样保留在 `records/REPORT_S07_RELEASE_R2_DRAFT01_GATE_REFUSED.md`，拒绝回执是报告旁的 `CLAIMS_REPORT_CL807_S07_RELEASE_R2_MTR_END_20261207.txt` [C80][C82]。本稿改了那一行，恢复 NOW 占位，并加上这一条 [N01]。

## 8 文件

- 计划、摘要记录与声明核对 [C08][C10][C09]。
- 工具在 `records/s07_prep_tools_r2/`：构建、AST、模板检查、桩测试 r1 与 r2b、diff 脚本 [C57][C58][C59][C30][C31][C60]。
- 暂存件清单 `records/s07_production_prep_r2/PREP_SHA256.txt` [C45]；NAS 绑定 r2 [C46]；MTR 模块 r2 [C43]。
- 生成的上传批与计划检查脚本 [C55][C56]。
- 运行记录 `records/RUN_LOG_S07_PREP_r2.md` [C11][C72][C73]。
- r1 放行单被 r2 取代，未改动 [C47]。

SUPERSEDED-OK test_s07_mtr_end_r2.py r2b changes the test's own T1 wait and nothing else, and r1 is kept with its 8/9 output [C30][C31]

```claims
C01 | sha | T5\cl807_wayformer_noise_production\SUPPLEMENT_03_CL807_S07_STEP6_MTR_END_AND_CONTROLS_FIRST.md | 041beb1fa8d11333c66b234fdf33ecb78657741965eb4e473cf7f3f9ccc70cf4
C02 | sha | T5\cl807_wayformer_noise_production\records\OWNER_DECISIONS_S07_SUPP03_20261207_1205.txt | 8d0909a572d14cb956f2e538aac45c8a6fd84c06cc4218ad979a07385196b6f9
C03 | sha | T5\cl807_wayformer_noise_production\records\OWNER_RULINGS_S07_S08_SUPP01_20261207_1103.txt | ce5e5bf925ec6abf4c4cc26290d87e912983b30f61700cbb441184b8bb607fe8
C04 | line | T5\cl807_wayformer_noise_production\SUPPLEMENT_03_CL807_S07_STEP6_MTR_END_AND_CONTROLS_FIRST.md | 31 | contains "under an authorization the owner gives at that time"
C05 | line | T5\cl807_wayformer_noise_production\records\OWNER_DECISIONS_S07_SUPP03_20261207_1205.txt | 7 | contains "续跑文件随我签署的放行单一起获得授权，不另行请示"
C06 | line | T5\cl807_wayformer_noise_production\records\OWNER_DECISIONS_S07_SUPP03_20261207_1205.txt | 6 | contains "一句不采用"
C07 | line | T5\cl807_wayformer_noise_production\records\OWNER_RULINGS_S07_S08_SUPP01_20261207_1103.txt | 6 | contains "它随负责人签署的放行单一起获得授权，不另外请示"
C08 | sha | T5\cl807_wayformer_noise_production\ACCEPTANCE_PLAN_CL807_S07_PRODUCTION_PREP_r2.md | 764e9702d147ccb0a8be9e881fdc48efe5b14f35ed7eb1880a59b87ef6022b11
C09 | output | T5\cl807_wayformer_noise_production\records\PLAN_S07_PREP_r2_CLAIMS_CHECK.txt | regex ^RESULT PASS | exactly 1
C10 | output | T5\cl807_wayformer_noise_production\records\PLAN_DIGEST_RECORD_S07_PREP_r2.txt | regex recorded 2026-12-07 12:16:48 before the first run of any tool it names | exactly 1
C11 | line | T5\cl807_wayformer_noise_production\records\RUN_LOG_S07_PREP_r2.md | 3 | contains "12:16:48 plan ACCEPTANCE_PLAN_CL807_S07_PRODUCTION_PREP_r2.md"
C12 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_MTR_IDENTITY_R2_RAW.txt | regex ^CL807_S07_MTR_IDENTITY \{"at": "2026-12-07T12:17:00 | exactly 1
C13 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_MTR_IDENTITY_R2_RAW.txt | regex "end_epoch": 36, | exactly 1
C14 | output | T5\cl807_wayformer_noise_production\records\BUILD_S07_PREP_R2_OUTPUT.txt | regex ^MTR_READING_R2 2026-12-07T12:17:00\+08:00 same_as_r1_binding True run_end_record False | exactly 1
C15 | output | T5\cl807_wayformer_noise_production\records\BUILD_S07_PREP_R2_OUTPUT.txt | regex ^BUILD_R2_RESULT PASS | exactly 1
C16 | output | T5\cl807_wayformer_noise_production\records\BUILD_S07_PREP_R2_OUTPUT.txt | regex ^RELEASE_R2_CHANGED_KEYS \['nas_input', 'statements', 'training_control'\] statements 8 status DRAFT_NOT_RELEASED | exactly 1
C17 | output | T5\cl807_wayformer_noise_production\records\BUILD_S07_PREP_R2_OUTPUT.txt | regex ^NAS_BINDING_CHANGED_KEYS \['copy_receipt_path'\] | exactly 1
C18 | output | T5\cl807_wayformer_noise_production\records\BUILD_S07_PREP_R2_RERUN_MUSTFAIL_OUTPUT.txt | regex ^STOP r2 folder exists | exactly 1
C19 | output | T5\cl807_wayformer_noise_production\records\CHECK_S07_PREP_R2_AST_OUTPUT.txt | regex ^R2_AST_TOTAL 10 UNEXPECTED 0 | exactly 1
C20 | sha | T5\cl807_wayformer_noise_production\records\CHECK_S07_PREP_R2_AST_OUTPUT.txt | eb32a9a3b0caa7e0f739353986b6abf029d3d4877594bac53d4df36c1c9af5fa
C21 | output | T5\cl807_wayformer_noise_production\records\TEMPLATE_CHECK_S07_R2_LOCAL_OUTPUT.txt | regex ^TEMPLATE_TOTAL 8 UNEXPECTED 0 | exactly 1
C22 | line | T5\cl807_wayformer_noise_production\records\s07_prep_tools_r2\template_check_s07_r2_local.py | 21 | contains "records/s07_production_prep_r2"
C23 | line | T5\cl807_wayformer_noise_production\records\s07_prep_tools_r2\template_check_s07_r2_local.py | 23 | contains "PRODUCTION_RELEASE_CANDIDATE_CL807_S07_r2.json"
C24 | sha | T5\cl807_wayformer_noise_production\records\TEMPLATE_CHECK_S07_LOCAL_OUTPUT.txt | decaa9c9e4b465995e1d752cd9726924f6a7a349899fc78391171074f92f6542
C25 | sha | T5\cl807_wayformer_noise_production\records\TEMPLATE_CHECK_S07_R2_LOCAL_OUTPUT.txt | decaa9c9e4b465995e1d752cd9726924f6a7a349899fc78391171074f92f6542
C26 | output | T5\cl807_wayformer_noise_production\records\TEST_S07_MTR_END_R2_OUTPUT.txt | regex ^SUMMARY 8/9 | exactly 1
C27 | output | T5\cl807_wayformer_noise_production\records\TEST_S07_MTR_END_R2_OUTPUT.txt | regex ^FAIL T1 | exactly 1
C28 | output | T5\cl807_wayformer_noise_production\records\TEST_S07_MTR_END_R2B_OUTPUT.txt | regex ^SUMMARY 9/9 | exactly 1
C29 | sha | T5\cl807_wayformer_noise_production\records\TEST_S07_MTR_END_R2B_OUTPUT.txt | 776d9b53829851cca26c7ac79ddbd8942d772491bd990548f0e9516c0452da79
C30 | sha | T5\cl807_wayformer_noise_production\records\s07_prep_tools_r2\test_s07_mtr_end_r2.py | ec6eced7ca90576337007d8a7d336052de31fe3fc9e0316de94609638016fee6
C31 | sha | T5\cl807_wayformer_noise_production\records\s07_prep_tools_r2\test_s07_mtr_end_r2b.py | 438c7d4ac4fb61ac0b4543aa9f2216a5e84e3447822e255571bab55a2b565a77
C32 | sha | T5\cl807_wayformer_noise_production\records\DIFF_S07_PREP_R1_R2.txt | 67178f184d5dac78b805f7e1cceb5c82d8a370b732478c58ee5457ab2e855743
C33 | output | T5\cl807_wayformer_noise_production\records\DIFF_S07_PREP_R1_R2.txt | regex ^=== .*: IDENTICAL  | exactly 5
C34 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_PREP_R2_PREUPLOAD_DF_RAW.txt | regex 2569290228 | exactly 1
C35 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_PREP_R2_UPLOAD_RAW.txt | regex ^rc=0 | exactly 1
C36 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_PREP_R2_UPLOAD_RAW.txt | regex ^sftp> mkdir /tmp3/thsxw_wf/cl807/s07_production_prep_r2 | exactly 1
C37 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_PREP_R2_PLAN_CHECK_RAW.txt | regex ^CL807_S07_NAS_NON_FORWARD_PLAN_PASS \{"actual_read_paths": 6, "local_history_reads": 0, "NAS_writes": 0, "writes_outside_plan_check_env": 0, "production_submitted": false, "admission_retried": false\} | exactly 1
C38 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_PREP_R2_PLAN_CHECK_RAW.txt | regex ^CL807_S07_PLAN_WRITES_INSIDE_ENV \[\] | exactly 1
C39 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_PREP_R2_PLAN_CHECK_RAW.txt | regex ^=== production absent [a-z]*: yes | exactly 2
C40 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_PREP_R2_PLAN_CHECK_RAW.txt | regex : OK | exactly 12
C41 | sha | T5\cl807_wayformer_noise_production\records\CL807_S07_PREP_R2_PLAN_CHECK_RAW.txt | 0725c33d6546803ab4f8f9c59a90888b9d3a82db6fe0d8196f7c465bdada6c0c
C42 | output | T5\cl807_wayformer_noise_production\records\CMP_S07_PLAN_CHECK_R1_R2.txt | regex ^CMP .* identical | exactly 4
C43 | sha | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\cl807_mtr_record_r4.py | 1232c6347aff5f9412220c345d3fe93f31f334c730810d5471d9945f92bc07b9
C44 | sha | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\PRODUCTION_RELEASE_CANDIDATE_CL807_S07_r2.json | 5569ad7d1aa4566a3ee9523fdeface2364fd87c609158d4c559e462e3e174308
C45 | sha | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\PREP_SHA256.txt | 6ec5c4fdc27c29ffe57f5cf001be2baf348a005d61bf2be1c540e38a377e1349
C46 | sha | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\NAS_INPUT_BINDING_S07_r2.json | 13930d80ddbfd5345d737b14c2f658b6c14cbffe9a4806ffa98f6d077c34997f
C47 | sha | T5\cl807_wayformer_noise_production\records\s07_production_prep_r1\PRODUCTION_RELEASE_CANDIDATE_CL807_S07_r1.json | 89467f63bcb682b77790792fca255783ecc21e5fb1bb21bc9a17008b1a70c1fa
C48 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\PRODUCTION_RELEASE_CANDIDATE_CL807_S07_r2.json | 124 | contains "Residual risk, reported and not fixed (supplement 03 section 2)"
C49 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\PRODUCTION_RELEASE_CANDIDATE_CL807_S07_r2.json | 125 | contains "the continuation file is authorized together with the release the owner signs, with no separate request"
C50 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\PRODUCTION_RELEASE_CANDIDATE_CL807_S07_r2.json | 127 | contains "seed-07 control, seed-08 control and seed-07 CL137 writeback comparison in that order"
C51 | line | T5\cl829_mtr_formal_training_entry\exec\entry_r3\train_entry.py | 548 | contains "run_dir = os.path.join(output, 'runs', run_id)"
C52 | line | T5\cl829_mtr_formal_training_entry\exec\entry_r3\train_entry.py | 779 | contains "'schema': 'cl99-run-end-record-v1', 'terminal_state': state_name"
C53 | line | T5\cl829_mtr_formal_training_entry\exec\entry_r3\train_entry.py | 773 | contains "Only finished and controlled_stopped settle"
C54 | line | T5\cl829_mtr_formal_training_entry\exec\entry_r3\train_entry.py | 785 | contains "files.write_new(os.path.join(run_dir, 'run_end_record.json')"
C55 | sha | T5\cl807_wayformer_noise_production\records\upload_s07_prep_r2_142.batch | bc89179ecbbf74c9160d59d8e8c0e79e91dc883f6566ff52349a71cd38234810
C56 | sha | T5\cl807_wayformer_noise_production\records\plan_s07_prep_r2_candidate_142.sh | d918c0089153d3dab5f9d31b2b00020a1174c11e31fe96ec88112218d92ca884
C57 | sha | T5\cl807_wayformer_noise_production\records\s07_prep_tools_r2\build_s07_prep_r2.py | d04be803303090de43eb4848ab6d71a67b7c0a50ab1a9c2201764a0b0d3365df
C58 | sha | T5\cl807_wayformer_noise_production\records\s07_prep_tools_r2\check_s07_prep_r2_ast.py | eabcb85dd1ea013f039050f8092f9fd1dbf56d1f18c7202c6de2a10a99b95860
C59 | sha | T5\cl807_wayformer_noise_production\records\s07_prep_tools_r2\template_check_s07_r2_local.py | d33e6e8eb942840fbda495d751af25dd027c50a9cb663c2e50dcf8c10d34df35
C60 | sha | T5\cl807_wayformer_noise_production\records\s07_prep_tools_r2\diff_s07_prep_r2_local.sh | 3804eb84de0e772a1212c10aebab79f8b1ea3a4349ea6fc1eda0b0b697be8db0
C61 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_GPU_CHAIN_STATUS_07_RAW.txt | regex ^2026-12-07T12:20:16 | exactly 1
C62 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_GPU_CHAIN_STATUS_07_RAW.txt | regex ^=== zero_exit.txt: absent | exactly 1
C63 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_GPU_CHAIN_STATUS_07_RAW.txt | regex ^1246 production_R_windows.jsonl | exactly 1
C64 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_GPU_CHAIN_STATUS_07_RAW.txt | regex ^1888 production_V_windows.jsonl | exactly 1
C66 | line | T5\cl807_wayformer_noise_production\SUPPLEMENT_03_CL807_S07_STEP6_MTR_END_AND_CONTROLS_FIRST.md | 13 | contains "production stops watching MTR for the rest of the run and records the end"
C67 | line | T5\cl807_wayformer_noise_production\SUPPLEMENT_03_CL807_S07_STEP6_MTR_END_AND_CONTROLS_FIRST.md | 14 | contains "so it runs after 07 production"
C68 | line | T5\cl807_wayformer_noise_production\SUPPLEMENT_03_CL807_S07_STEP6_MTR_END_AND_CONTROLS_FIRST.md | 37 | contains "A control that fails its own checks is handled under supplement 01 and does not hold 07 production"
C70 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\cl807_nas_input_r1.py | 7 | contains "PREP=Path('/tmp3/thsxw_wf/cl807/s07_production_prep_r2')"
C71 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r1\PRODUCTION_RELEASE_CANDIDATE_CL807_S07_r1.json | 125 | contains "only under a separate owner authorization"
C72 | line | T5\cl807_wayformer_noise_production\records\RUN_LOG_S07_PREP_r2.md | 14 | contains "12:20:53-12:21:20 P1 plan check #2275 rc 0"
C73 | line | T5\cl807_wayformer_noise_production\records\RUN_LOG_S07_PREP_r2.md | 9 | contains "adds a 1 s wait in T1 only, before its first run"
C74 | line | T5\cl807_wayformer_noise_production\SUPPLEMENT_03_CL807_S07_STEP6_MTR_END_AND_CONTROLS_FIRST.md | 18 | contains "it ends around midnight to early morning of 12-08"
C75 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s07\launch_controls_a1_142.sh | 58f0e9a08c20592151b7cfeb9ea744c58f6e02d634396cb0a04c42460fdba807
C76 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s08\launch_controls_a1_142.sh | dbd7586f2ec48d1ac7197e4c7506639f4e1bf127bbb4ff8a2a7428071b48f3ba
C77 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\cl137wf\launch_cl137wf_a1_142.sh | 5369f0021f5061782805101ce161406c3cb06eed300a587c1436fdc64cc3bf85
C78 | line | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\records\RUN_LOG.md | 41 | contains "nothing sent to 142 since #2270"
C79 | line | T5\cl807_wayformer_noise_production\SUPPLEMENT_03_CL807_S07_STEP6_MTR_END_AND_CONTROLS_FIRST.md | 20 | contains "The PC copy read for this has the producer digest that r1's MTR binding names"
C80 | sha | T5\cl807_wayformer_noise_production\records\REPORT_S07_RELEASE_R2_DRAFT01_GATE_REFUSED.md | d3f171929f854cbec5c07bd3403055877cfc385952c39d0b1f33787a1896e5e4
C81 | output | T5\cl807_wayformer_noise_production\CLAIMS_REPORT_CL807_S07_RELEASE_R2_MTR_END_20261207.txt | regex ^line 149: expectation without claim tag: SUPERSEDED-OK | exactly 1
C82 | sha | T5\cl807_wayformer_noise_production\CLAIMS_REPORT_CL807_S07_RELEASE_R2_MTR_END_20261207.txt | 87a105b8e4fea1bc5355e2d69d5bce689ba4184b459973407b1262c609851f04
N01 | nocode | my reading, statement of what I did, or disposition; not an assertion about what existing code does
N02 | nocode | a request or next step for the reviewer or owner; not an assertion about what existing code does
```
