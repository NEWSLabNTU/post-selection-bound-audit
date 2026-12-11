# CL807 种子 20261008 第 6 步交付：以已签 07 r2 为底的生产候选、AST 比对、绑定与未签放行单（2026-12-07）

Tier 2 - 若有错，08 的放行单会绑到错种子、错源根、错 NAS 或错 MTR 进程，或份额计算与 07 不同；本步只在 PC 与 142 的 s08_production_prep_r1 暂存，不启动生产，可重做 [C05]
Action: none（未签放行单交审查（6）把关一次，再交负责人签；本步不启动 08 生产）
写于 2026-12-07 19:37（台北时间），会话「CL462 接续」（执行方）。
依据：负责人 08 第 6 步裁定 [C01]；延伸到 08 的 07 第 6 步两条裁定 [C02]；底稿为已签 07 r2 放行单 [C04]。

## 1 结果

- 未签放行单 PRODUCTION_RELEASE_CANDIDATE_CL807_S08_r1.json（5d2771ac…），状态 DRAFT_NOT_RELEASED，无批准记录，20 个份额，8 条说明 [C35][C36][C37][C34]。
- 验收计划在任一工具首跑前写成，摘要于 19:27:11 记下，45 条 claims 全部相符 [C05][C06][C07]；各工具摘要也在首跑前记入运行日志 [C08]。
- 计划的 10 行全部通过，没有出现清单外差异，没有停报项 [C21][C22][C29][C47][C49][C66]。
- 份额计算与噪声抽取与 07 的 AST 完全相同：入口 Production 类里没有任何允许改动，08 门包清单与 07 的 34 行里 31 行相同，其余 3 行是所列 3 对 [C17][C18][C19]。
- MTR 在建单时仍在跑（19:27:41 读数）：pid 632320，运行 bb2dada5…，无结束记录，与 07 绑定是同一进程实例与同一运行，所以没有写 none [C28][C25][C27][C26][C31]。
- 请负责人签字时写明一件事：11:03 第 4 条授权的是 07 的续跑文件，是否延伸到 08；放行单第 5 条照此写明，不写明则 08 的续跑文件另行请示 [C03][C38]。

## 2 计划行

| 行 | 结果 | 依据 |
|---|---|---|
| R1 派生 | 5 份文件由已签 07 r2 计数替换派生（19:27:16），准入模块逐字节复制，留下的 6 行（文档串、注释与准入模块里的一条错误信息）原样列出 | [C13][C09][C10][C12][C11] |
| R2 重跑 | 输出目录已存在，按设计拒绝，退出码 1 | [C14][C15] |
| R3 AST | 5 个文件 OK，清单比较 OK，门脚本只差 3 个常数，6 个自检都报出，13 项无意外 | [C16][C18][C19][C20][C21][C22] |
| R4 MTR 查询 | #2319 只读查询，rc 0，读数见上 | [C24][C28][C26] |
| R5 建单 | NAS 绑定只改 2 键，MTR 绑定只改 5 键，放行单对已签 07 r2 恰改 12 键 | [C30][C32][C33][C29] |
| R6 模板检查 | 候选通过，7 个改一字段的拒绝例都被入口自己拒绝 | [C45][C46][C47] |
| R7 结束处理桩测试 | 08 模块 9/9，与 07 模块的结果相同 | [C48][C49][C50] |
| R8 diff | 入口 16 行、MTR 模块 8 行、门脚本 6 行的改动与计划一致，准入模块相同 | [C51][C52][C53][C54][C55][C56] |
| R9 df 与上传 | /tmp3 可用 2507086200 KiB，新目录 mkdir 成功，put 10 个文件，rc 0 | [C58][C59][C60][C61] |
| R10 计划检查 | #2320：12 个摘要 OK，08 生产目录前后都不存在，计划事件 seed 20261008、2915 窗、20 份额、不重试准入 | [C69][C70][C62][C63][C64][C65] |
| R10 续 | 实际 NAS 读 6 条路径，plan_check_env 内无写入，find 在 cl807 下无输出（下一行即 plan_check_env 列表） | [C66][C67][C68] |

## 3 放行单与绑定

- 放行单 5d2771ac…，PREP_SHA256 9aaa63c9… [C35][C42]。
- MTR 绑定与 NAS 绑定已暂存 [C43][C44]。
- 说明第 2 条：三个正式账本在建单前都已存在，08 不会在三者齐备前开始正生产，没有次序变更要记 [C39]。
- 说明第 4 条写明：若 08 父进程启动时 MTR 已写出结束记录，父进程把它写进 MTR_BASELINE.json 代替时序基线（R7 的 T5 例覆盖）[C41][C48]。
- 说明第 7 条：08 生产要等 07 生产退出、MIG 空出才占用，不抢占 [C40]。

## 4 覆盖边界与披露

- 计划检查期间 07 生产在跑，find 剪掉了它的两处写入点；本步没有向它发任何信号，也没有向 142 发验收计划以外的任何东西 [C68][C71]。
- 生产者摘要从 07 绑定带入，没有重新计算，条件是同一进程实例 [C31]。
- 计数辅助脚本是计划记录之后补写的，原因是第一次显示把行截到 140 字符；它的摘要在首跑前记入运行日志 [C57]。
- 本报告前三稿未交付，都留在 records/：第一稿与第二稿在过门前自查撤回（措辞不准），第三稿被 v6 门的 SUPERSEDED 一项拒绝（差异文件有一个同名前缀、较新的计数文件）[C72][C73][C74]。
- 运行日志里第一稿撤回那一行的时刻是手打的，事后用 stat 核对相同，已在日志里补记更正 [C75]。
- 第四稿被 v6 门的 claims 一项拒绝：门读 claim 正则时去掉行尾空格，一条计数正则因此多数一行，另一条留下孤立的反斜杠；这是本报告生成器自己的正则缺陷，结果没有改动。第四稿（已填时）留在 records/，拒绝回执在报告旁 [C76][C77]。

## 5 07 生产现状与下一步

- 07 生产最近一次读数（19:33:10）：launcher 在跑，已完成份额 3 / 20，看守照每 15 分钟一次继续 [C80][C79][C78]。
- 下一步：审查（6）一次把关，再交负责人签字。签字后，08 的启动另照 07 的做法写启动验收计划与启动脚本，等 07 生产退出、MIG 空出再上 [C40][C01]。

SUPERSEDED-OK DIFF_S07R2_S08_PREP.txt the newer DIFF_S07R2_S08_PREP_COUNTS.txt is a per-pair line count made from this diff by count_diff_lines_s08.sh and replaces nothing in it [C52][C57]

```claims
C01 | sha | T5\cl807_wayformer_noise_production\records\OWNER_RULINGS_S08_STEP6_20261207.txt | 93c75970e5f6f7064baeb4baa7ff98de752e90186398428c83f085ac232f8418
C02 | sha | T5\cl807_wayformer_noise_production\records\OWNER_RULINGS_S07_STEP6_20261207.txt | 8df8ccb8eeadd0015a3d162d2b7f3bac750f1c8e3cd34340889d797f1143c309
C03 | sha | T5\cl807_wayformer_noise_production\records\OWNER_RULINGS_S07_S08_SUPP01_20261207_1103.txt | ce5e5bf925ec6abf4c4cc26290d87e912983b30f61700cbb441184b8bb607fe8
C04 | sha | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\PRODUCTION_RELEASE_APPROVED_CL807_S07_r2.json | 35c620da1937faa031db288f9bfe3fde323bb6b91ba42b4ece241dcccb3955df
C05 | sha | T5\cl807_wayformer_noise_production\ACCEPTANCE_PLAN_CL807_S08_PRODUCTION_PREP_r1.md | 1980d4621e336b813e2975d7211eed5037aaa09139747c8220e19959366210ff
C06 | output | T5\cl807_wayformer_noise_production\records\PLAN_DIGEST_RECORD_S08_PREP_r1.txt | regex recorded\ 2026\-12\-07\ 19:27:11\ before\ the\ first\ run\ of\ any\ tool\ it\ names | exactly 1
C07 | output | T5\cl807_wayformer_noise_production\records\PLAN_S08_PREP_r1_CLAIMS_CHECK.txt | regex ^CLAIMS 45 DIFFERING 0$ | exactly 1
C08 | output | T5\cl807_wayformer_noise_production\records\RUN_LOG_S08_PREP_r1.md | regex \-\ tools,\ digests\ before\ first\ run:\ derive_s08_prep_code\.py\ 8409c05d | exactly 1
C09 | output | T5\cl807_wayformer_noise_production\records\DERIVE_S08_PREP_OUTPUT.txt | regex ^DERIVED \w | exactly 5
C10 | output | T5\cl807_wayformer_noise_production\records\DERIVE_S08_PREP_OUTPUT.txt | regex ^DERIVED_FILES 5 folder s08_production_prep_r1$ | exactly 1
C11 | output | T5\cl807_wayformer_noise_production\records\DERIVE_S08_PREP_OUTPUT.txt | regex ^  KEPT_TEXT  | exactly 6
C12 | output | T5\cl807_wayformer_noise_production\records\DERIVE_S08_PREP_OUTPUT.txt | regex DERIVED\ cl807_mig_memory_admission_v5\.py\ a860b81a.*byte\ copy\ identical | exactly 1
C13 | output | T5\cl807_wayformer_noise_production\records\RUN_LOG_S08_PREP_r1.md | regex \-\ 19:27:16\ R1\ derive\ rc\ 0 | exactly 1
C14 | output | T5\cl807_wayformer_noise_production\records\DERIVE_S08_PREP_RERUN_MUSTFAIL_OUTPUT.txt | regex ^output folder exists:  | exactly 1
C15 | output | T5\cl807_wayformer_noise_production\records\DERIVE_S08_PREP_RERUN_MUSTFAIL_OUTPUT.txt | regex ^rc=1$ | exactly 1
C16 | output | T5\cl807_wayformer_noise_production\records\CHECK_S08_PREP_AST_OUTPUT.txt | regex ^AST_CASE \S+ OK  | exactly 5
C17 | output | T5\cl807_wayformer_noise_production\records\CHECK_S08_PREP_AST_OUTPUT.txt | regex ^AST_CASE run_cl807_production_nas_r4\.py OK .*'changes_inside_Production_class':\ \[\] | exactly 1
C18 | output | T5\cl807_wayformer_noise_production\records\CHECK_S08_PREP_AST_OUTPUT.txt | regex ^MANIFEST_CASE 07_vs_08_gate_root OK .*'same':\ 31, | exactly 1
C19 | output | T5\cl807_wayformer_noise_production\records\CHECK_S08_PREP_AST_OUTPUT.txt | regex ^GATE_SCRIPT_CASE run_cl807_s07\.py -> run_cl807_s08\.py OK  | exactly 1
C20 | output | T5\cl807_wayformer_noise_production\records\CHECK_S08_PREP_AST_OUTPUT.txt | regex ^AST_SELFTEST \S+ CAUGHT$ | exactly 6
C21 | output | T5\cl807_wayformer_noise_production\records\CHECK_S08_PREP_AST_OUTPUT.txt | regex ^AST_TOTAL 13 UNEXPECTED 0$ | exactly 1
C22 | output | T5\cl807_wayformer_noise_production\records\CHECK_S08_PREP_AST_OUTPUT.txt | regex ^AST_RESULT PASS$ | exactly 1
C24 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_MTR_IDENTITY_RAW.txt | regex ^\[ssh_log\] #2319 host=10\.2\.15\.142 rc=0$ | exactly 1
C25 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_MTR_IDENTITY_RAW.txt | regex ^CL807_S08_MTR_IDENTITY .*"pid":\ 632320,\ "pid_start_ticks":\ "278703683" | exactly 1
C26 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_MTR_IDENTITY_RAW.txt | regex ^CL807_S08_MTR_IDENTITY .*"run_end_record":\ false | exactly 1
C27 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_MTR_IDENTITY_RAW.txt | regex ^CL807_S08_MTR_IDENTITY .*"run_id":\ "bb2dada56e5546769cbf5c08950e2de9" | exactly 1
C28 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_MTR_IDENTITY_RAW.txt | regex ^CL807_S08_MTR_IDENTITY \{"at":\ "2026\-12\-07T19:27:41\+08:00" | exactly 1
C29 | output | T5\cl807_wayformer_noise_production\records\BUILD_S08_PREP_MATERIALS_OUTPUT.txt | regex ^BUILD_RESULT PASS$ | exactly 1
C30 | output | T5\cl807_wayformer_noise_production\records\BUILD_S08_PREP_MATERIALS_OUTPUT.txt | regex NAS_BINDING_CHANGED_KEYS\ \['copy_receipt_path',\ 'seed'\] | exactly 1
C31 | output | T5\cl807_wayformer_noise_production\records\BUILD_S08_PREP_MATERIALS_OUTPUT.txt | regex MTR_READING\ 2026\-12\-07T19:27:41\+08:00\ same_process_and_run_as_s07_binding\ True\ run_end_record\ False | exactly 1
C32 | output | T5\cl807_wayformer_noise_production\records\BUILD_S08_PREP_MATERIALS_OUTPUT.txt | regex MTR_BINDING_CHANGED_KEYS_VS_S07\ \['at',\ 'baseline',\ 'baseline_age_s',\ 'baseline_policy',\ 'cl807_seed'\] | exactly 1
C33 | output | T5\cl807_wayformer_noise_production\records\BUILD_S08_PREP_MATERIALS_OUTPUT.txt | regex RELEASE_CHANGED_KEYS_VS_S07_SIGNED_R2\ \['approval_record',\ 'approval_record_sha256',\ 'destination',\ 'entry_sha256',\ 'nas_input',\ 'run_name',\ 'seed',\ 'source_manifest_sha256',\ 'source_wave_sha256',\ 'statements',\ 'status',\ 'training_control'\] | exactly 1
C34 | output | T5\cl807_wayformer_noise_production\records\BUILD_S08_PREP_MATERIALS_OUTPUT.txt | regex RELEASE\ PRODUCTION_RELEASE_CANDIDATE_CL807_S08_r1\.json\ [0-9a-f]{64}\ status\ DRAFT_NOT_RELEASED\ shares\ 20\ statements\ 8 | exactly 1
C35 | sha | T5\cl807_wayformer_noise_production\records\s08_production_prep_r1\PRODUCTION_RELEASE_CANDIDATE_CL807_S08_r1.json | 5d2771acc39cb069fc12be0439a6155965069c257fda01a4addcbc45226bad84
C36 | output | T5\cl807_wayformer_noise_production\records\s08_production_prep_r1\PRODUCTION_RELEASE_CANDIDATE_CL807_S08_r1.json | regex "status":\ "DRAFT_NOT_RELEASED" | exactly 1
C37 | output | T5\cl807_wayformer_noise_production\records\s08_production_prep_r1\PRODUCTION_RELEASE_CANDIDATE_CL807_S08_r1.json | regex "approval_record":\ null, | exactly 1
C38 | output | T5\cl807_wayformer_noise_production\records\s08_production_prep_r1\PRODUCTION_RELEASE_CANDIDATE_CL807_S08_r1.json | regex The\ owner\ is\ asked\ to\ state\ at\ signing\ whether\ it\ extends\ to\ seed\ 08 | exactly 1
C39 | output | T5\cl807_wayformer_noise_production\records\s08_production_prep_r1\PRODUCTION_RELEASE_CANDIDATE_CL807_S08_r1.json | regex Seed\ 08\ does\ not\ start\ positive\ production\ before\ all\ three\ exist,\ so\ there\ is\ no\ change\ of\ order\ to\ record\. | exactly 1
C40 | output | T5\cl807_wayformer_noise_production\records\s08_production_prep_r1\PRODUCTION_RELEASE_CANDIDATE_CL807_S08_r1.json | regex Order:\ seed\ 08\ production\ takes\ the\ MIG\ only\ after\ seed\ 07\ production\ \(production_s20261007_r1 | exactly 1
C41 | output | T5\cl807_wayformer_noise_production\records\s08_production_prep_r1\PRODUCTION_RELEASE_CANDIDATE_CL807_S08_r1.json | regex If\ the\ record\ already\ exists\ when\ seed\ 08's\ parent\ starts,\ the\ parent\ writes\ it\ into\ MTR_BASELINE\.json | exactly 1
C42 | sha | T5\cl807_wayformer_noise_production\records\s08_production_prep_r1\PREP_SHA256.txt | 9aaa63c9361280381a0fe2128143aa93ae818dcd765ca5efa90c25da39953fff
C43 | sha | T5\cl807_wayformer_noise_production\records\s08_production_prep_r1\MTR_WATCH_BINDING_S08_RECORD_r1.json | 9f2892e59f8a17b930d5cb3c9459fa0b604ad6f2e97581657da33e2eb5510788
C44 | sha | T5\cl807_wayformer_noise_production\records\s08_production_prep_r1\NAS_INPUT_BINDING_S08_r1.json | 5e3f139daea0a94f279121536a31f5cd21fcc82322ea236a0d5ed25226e162c6
C45 | output | T5\cl807_wayformer_noise_production\records\TEMPLATE_CHECK_S08_OUTPUT.txt | regex ^TEMPLATE_CASE candidate_template_check OK exit 0  | exactly 1
C46 | output | T5\cl807_wayformer_noise_production\records\TEMPLATE_CHECK_S08_OUTPUT.txt | regex ^TEMPLATE_MUSTFAIL \S+ CAUGHT  | exactly 7
C47 | output | T5\cl807_wayformer_noise_production\records\TEMPLATE_CHECK_S08_OUTPUT.txt | regex ^TEMPLATE_TOTAL 8 UNEXPECTED 0$ | exactly 1
C48 | output | T5\cl807_wayformer_noise_production\records\TEST_S08_MTR_END_R1_OUTPUT.txt | regex ^PASS T | exactly 9
C49 | output | T5\cl807_wayformer_noise_production\records\TEST_S08_MTR_END_R1_OUTPUT.txt | regex ^SUMMARY 9/9$ | exactly 1
C50 | output | T5\cl807_wayformer_noise_production\records\TEST_S07_MTR_END_R2B_OUTPUT.txt | regex ^SUMMARY 9/9$ | exactly 1
C51 | sha | T5\cl807_wayformer_noise_production\records\DIFF_S07R2_S08_PREP.txt | 31e3d4ae38431b269a83fbb19ee3dd6f07b05ea8f6b7ba819e76eb5c165ffd86
C52 | sha | T5\cl807_wayformer_noise_production\records\DIFF_S07R2_S08_PREP_COUNTS.txt | cc9cb5b5493ccedfa2281e444dcc846d8f7cf2a72987e36d93b498c9d7d08b2a
C53 | output | T5\cl807_wayformer_noise_production\records\DIFF_S07R2_S08_PREP_COUNTS.txt | regex ^1 run_cl807_production_nas_r4\.py 16 changed$ | exactly 1
C54 | output | T5\cl807_wayformer_noise_production\records\DIFF_S07R2_S08_PREP_COUNTS.txt | regex ^3 cl807_mtr_record_r4\.py 8 changed$ | exactly 1
C55 | output | T5\cl807_wayformer_noise_production\records\DIFF_S07R2_S08_PREP_COUNTS.txt | regex ^5 cl807_mig_memory_admission_v5\.py 0 IDENTICAL$ | exactly 1
C56 | output | T5\cl807_wayformer_noise_production\records\DIFF_S07R2_S08_PREP_COUNTS.txt | regex ^11 run_cl807_s07\.py 6 changed$ | exactly 1
C57 | output | T5\cl807_wayformer_noise_production\records\RUN_LOG_S08_PREP_r1.md | regex \-\ helper\ s08_prep_tools/count_diff_lines_s08\.sh\ 08789f88 | exactly 1
C58 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_PREP_PREUPLOAD_DF_RAW.txt | regex ^ +[0-9]+ +[0-9]+ +2507086200  | exactly 1
C59 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_PREP_UPLOAD_RAW.txt | regex ^sftp> mkdir /tmp3/thsxw_wf/cl807/s08_production_prep_r1$ | exactly 1
C60 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_PREP_UPLOAD_RAW.txt | regex ^sftp> put  | exactly 10
C61 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_PREP_UPLOAD_RAW.txt | regex ^rc=0$ | exactly 1
C62 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_PREP_PLAN_CHECK_RAW.txt | regex : OK$ | exactly 12
C63 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_PREP_PLAN_CHECK_RAW.txt | regex ^=== production absent before: yes$ | exactly 1
C64 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_PREP_PLAN_CHECK_RAW.txt | regex ^=== production absent after: yes$ | exactly 1
C65 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_PREP_PLAN_CHECK_RAW.txt | regex ^CL807_PRODUCTION_PLAN .*"protected_training_admission":\ "NOT_RETRIED",\ "seed":\ 20261008,\ "shares":\ \[\["N1",\ 0,\ "R"\],\ .*\["N2",\ 1,\ "S"\]\],\ "windows":\ 2915\} | exactly 1
C66 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_PREP_PLAN_CHECK_RAW.txt | regex CL807_S08_NAS_NON_FORWARD_PLAN_PASS\ \{"actual_read_paths":\ 6,\ "local_history_reads":\ 0,\ "NAS_writes":\ 0,\ "writes_outside_plan_check_env":\ 0,\ "production_submitted":\ false,\ "admission_retried":\ false\} | exactly 1
C67 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_PREP_PLAN_CHECK_RAW.txt | regex ^CL807_S08_PLAN_WRITES_INSIDE_ENV \[\]$ | exactly 1
C68 | line | T5\cl807_wayformer_noise_production\records\CL807_S08_PREP_PLAN_CHECK_RAW.txt | 23 | contains "=== plan_check_env"
C69 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_PREP_PLAN_CHECK_RAW.txt | regex ^\[ssh_log\] #2320 host=10\.2\.15\.142 rc=0$ | exactly 1
C70 | output | T5\cl807_wayformer_noise_production\records\RUN_LOG_S08_PREP_r1.md | regex \-\ 19:30:09\-19:31:01\ R10\ plan\ check\ \#2320\ rc\ 0 | exactly 1
C71 | output | T5\cl807_wayformer_noise_production\records\RUN_LOG_S08_PREP_r1.md | regex Nothing\ else\ sent\ to\ 142\. | exactly 1
C72 | output | T5\cl807_wayformer_noise_production\records\RUN_LOG_S08_PREP_r1.md | regex \-\ 19:33:22\ report\ draft\ 1\ \(r1\ generator,\ sha\ 4f94af18\)\ withdrawn\ on\ self\-review | exactly 1
C73 | output | T5\cl807_wayformer_noise_production\records\RUN_LOG_S08_PREP_r1.md | regex \-\ report\ draft\ 2\ \(r2\ generator,\ sha\ ef4a425b\)\ withdrawn\ on\ self\-review | exactly 1
C74 | output | T5\cl807_wayformer_noise_production\records\RUN_LOG_S08_PREP_r1.md | regex \-\ 19:35\ report\ draft\ 3\ \(r3\ generator,\ sha\ 7deb60e2\)\ refused\ by\ the\ v6\ gate,\ SUPERSEDED\ stage | exactly 1
C75 | output | T5\cl807_wayformer_noise_production\records\RUN_LOG_S08_PREP_r1.md | regex \-\ SLIP\ \(correction\ to\ the\ line\ beginning\ "19:33:22\ report\ draft\ 1"\):\ that\ time\ was\ typed,\ not\ read\. | exactly 1
C76 | output | T5\cl807_wayformer_noise_production\records\RUN_LOG_S08_PREP_r1.md | regex \-\ report\ draft\ 4\ \(r4\ generator,\ sha\ before\ fill\ 4ead5f33\)\ refused\ by\ the\ v6\ gate,\ claims\ stage,\ 2\ flags | exactly 1
C77 | sha | T5\cl807_wayformer_noise_production\CLAIMS_REPORT_CL807_S08_STEP6_PREP_20261207.txt | 69b82faba7c60abc53eaa653a5cae17466502e59c74bb2332ab7da561c881cd5
C78 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_PRODUCTION_PROGRESS_20_RAW.txt | regex "finished_shares":\ 3,.*"total_shares":\ 20\} | exactly 1
C79 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_PRODUCTION_PROGRESS_20_RAW.txt | regex "launcher_alive":\ true, | exactly 1
C80 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_PRODUCTION_PROGRESS_20_RAW.txt | regex "at":\ "2026\-12\-07T19:33:10\.008\+08:00" | exactly 1
```
