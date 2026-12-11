# CL807 种子 20261007 第 6 步验收计划 r1（生产候选派生、AST 比对、绑定与未签放行单）

Tier 2 - 判断错误会让 07 的放行单绑到错种子、错源根、错 NAS 或错 MTR 进程，或让份额计算与 06 不同；只在 PC 的 records 与 142 的 s07_production_prep_r1 暂存，不启动生产、不读标签、不封存，可重做。
Action: none
开始写于 2026-12-07 10:43（台北时间，写前读钟），会话「CL462 接续」（执行方）。依据：负责人两条第 6 步裁定 [C01]（方案 1；份额计算与噪声抽取 AST 与 06 完全相同；续跑形式 (i)；新 07 NAS 绑定与拷贝回执；MTR 绑定放行时在跑的运行；第 103 行改为 run_cl807_s07 及同类身份常数的常设授权；"不发 142" 指不启动生产，允许一次上传、一次计划检查、只读查询 MTR 进程）；派发 46d78c38 第 6 节 [C02]；候选范围说明及补充 01 [C03][C04]；补充 02 第 3 条（08 起步正常后继续 07 第 6 步，两件事不同时在 142 上写同一处）[C05][C06]。

范围：07 的生产候选（入口、NAS 输入模块、MTR 控制模块、续跑包装、内存准入模块）、07 的 NAS 绑定与拷贝回执、07 的 MTR 绑定、未签放行单（状态 DRAFT_NOT_RELEASED），以及 PC 上的模板检查和 142 上的一次计划检查。不在本计划里：07 生产的启动；续跑配置文件（需要父进程写出的 MTR_BASELINE.json 摘要，放行签字、父进程启动之后另经负责人授权，同 06 [C23]）；补充 01 的对照。08 的 GPU 段同时在 MIG 上跑（#2258 起），本计划的步骤都不写 `s08_gates_r1`。

## 0 运行次序

1. R1 派生：`derive_s07_prep_code.py` [C07]，写 `records/s07_production_prep_r1/`（新目录）。
2. R2 派生重跑须拒绝（已存在的输出不被覆盖）。
3. R3 AST 比对：`check_s07_prep_ast.py` [C08]。
4. R4 142 上只读查询 MTR 进程：`read_s07_mtr_identity_142.sh` [C09]，经 ssh142.py。
5. R5 建绑定与未签放行单，并生成上传批文件和计划检查脚本：`build_s07_prep_materials.py` [C10]。
6. R6 PC 上的模板检查：`template_check_s07_local.py` [C11]。
7. R7 派生 diff：`diff_s07_prep_local.sh` [C12]。
8. R8 一次上传到 142 的 `/tmp3/thsxw_wf/cl807/s07_production_prep_r1`（R5 生成的批文件，sftp）。
9. R9 142 上一次计划检查（R5 生成的脚本，经 ssh142.py，`--timeout 600`；依据：06 的同类计划检查 #1973 用了 36 秒，23:20:29–23:21:05）。

每一步的输出存为 `records/` 下的新文件；某步不符即停在该步，不改写输出、不放宽检查；自己工具的缺陷按常设规则修好后以新文件名重跑并留各版。

## 1 性质行

| 行 | 检查脚本及摘要 | 期待值与来源 | 通过例 | 改一个字段的拒绝例 |
| --- | --- | --- | --- | --- |
| R1 计数替换派生 | `derive_s07_prep_code.py` [C07] | 06 原件 5 份摘要相符 [C14]–[C18]；07 门包 WAVE 8d718771…、清单 1ce1ee30… 相符 [C24][C25]。入口第 11（源根 → s07_gates_r1）、12（WAVE）、13（清单）、15（种子）、19（record-only 信息）、65（import run_cl807_s07）、122 与 132（事件 seed）行；NAS 模块第 7（PREP → s07_production_prep_r1）、38 行；MTR 模块第 15（源根）、35（s07_production_prep_r1）、39（种子）、103（from run_cl807_s07）行；续跑包装第 19（种子）、37（s07_resume_memory_v5）、39（源根）行；准入模块逐字节复制。每处出现次数与行号与上列一致，替换后不留 20261006、r4_scopefix_a03、s06_、run_cl807_r2 与 06 的 WAVE/清单摘要，行数不变；剩下提到 06 的文字行（入口第 1 行，MTR 第 1、94 行，准入第 1、53 行的文档串、注释与信息）列出。来源：负责人裁定 [C01]，候选范围说明 [C03][C04] | `DERIVED_FILES 5`，5 行 `DERIVED`，列出的 `KEPT_TEXT` 行 | 任一替换的次数或行号不符 → SystemExit，不写任何文件；R2：同一脚本再跑一次 → `output folder exists`，非零退出 |
| R3 AST 比对（份额计算与噪声抽取不变） | `check_s07_prep_ast.py` [C08] | 对 06 的 AST 只施加上列改动（按行号与旧值，计次）后，`ast.dump` 与 07 文件相等，文档串在内；入口的 `Production` 类（share_worker 与逐窗路径，第 73–109 行）里没有任何允许改动；准入模块逐字节相同；06 门包清单 cf19c196… 的 30 行全部原样出现在 07 门包清单里 [C26][C25]，因此候选从门包导入的份额计算与噪声抽取模块（cl807_forward、cl807_artifacts、cl807_gates、model、gpu_rehearsal_r4、cl807_gpu_admission、wfledger）逐字节与 06 相同，07 新增的 4 行列出（其中 run_cl807_s07.py [C27] 与 run_cl807_r2.py 的差异由 07 门计划的 A1 检查 [C28][C29] 限定） | `AST_CASE` 5 行 OK、`MANIFEST_CASE` OK、4 个自检 CAUGHT、`AST_TOTAL 10 UNEXPECTED 0`、`AST_RESULT PASS` | 自检 4 例各改一处，均须报出：share_worker 里一个常数改动；入口第 122 行种子退回 20261006；MTR 第 103 行退回 run_cl807_r2；清单一行摘要改动。实际文件出现清单外差异 → 停报 |
| R4 MTR 进程只读查询 | `read_s07_mtr_identity_142.sh` [C09]（只读 /proc、nvidia-smi 与运行目录 `cl829-mtr-nuplan-s20261006-a0002`；MTR 的配置与生产者文件在派发的 MTR READ 路径之外，不打开） | GPU 1 上恰一个计算进程；登记守卫源 dcb15f83… 相符；60 步时序窗新鲜（≤60 秒），用登记核 `timing_window` 取，同 `capture()`；打印一行 `CL807_S07_MTR_IDENTITY`，含 run_end_record。来源：派发第 6 节第 1 条 [C02]；负责人裁定第 2 条 [C01] | 一行 JSON，rc 0 | GPU 1 上没有或多于一个进程 → ValueError，不打印；时序窗陈旧 → ValueError。MTR 已结束（run_end_record 为真或无进程）→ 绑定写 none，停在 R5 之前报负责人（派生入口第 46–51 行要求控制绑定，none 需要改代码，超出允许改动） |
| R5 绑定与未签放行单 | `build_s07_prep_materials.py` [C10] | NAS 拷贝回执：06 回执 [C19] 的键只有 cache_path、files、index_sha256、mount、schema、source、total_bytes、windows（无种子、无时间），字节复制；内容身份 INDEX 7f5ba0c4…、2915 窗、2916 文件、字节和、INDEX.json 摘要逐项核对。NAS 绑定：06 绑定 [C20]（先核对同一 dump 逐字节复现）只改 seed 与 copy_receipt_path 两键。MTR 绑定：键集等于 06 的 [C21]；须与 06 绑定是同一进程实例（pid、启动 ticks、完整命令行），配置路径、`--config-sha256` 参数等于 06 的 config_sha256，生产者路径、GPU、比对源相同；producer_sha256 从 06 绑定带入（同一实例；生产时 `identity(full=True)` 重新计算文件摘要）；ruling_source_sha256 = 派发 46d78c38（第 6 节第 3 条）；excess_action record_only；cl807_seed 20261007。放行单：06 已批放行单 [C22] 的键加 statements；seed 20261007，destination `/tmp3/thsxw_wf/cl807/production_s20261007_r1`，run_name 相应，入口与两个模块摘要取派生文件，源 WAVE/清单为 07 的，20 个份额与 06 相同，mtr_excess_action record_only（提议），approval_record 与其摘要为 null，status `DRAFT_NOT_RELEASED`（同 06 模板）；statements 共 7 条：负责人账本裁定（派发第 0 节第 1 条）、r4 第 2.3 节次序（第 0 节第 5 条，附 08 处置已完成的事实 [C33][C34]）、封存前的跨种子核对（第 0 节第 2 条）、MTR record_only 提议与所绑进程、续跑形式 (i) 与包装/准入摘要和续跑文件的时点、NAS 内容身份、不抢占。另写 PREP_SHA256.txt、上传批文件、计划检查脚本，打印各自摘要 | `BUILD_RESULT PASS`；`NAS_BINDING_CHANGED_KEYS ['copy_receipt_path', 'seed']`；`MTR_SAME_PROCESS_AS_S06 True`；放行单 status DRAFT_NOT_RELEASED、shares 20、statements 7 | MTR 进程实例与 06 绑定不同 → STOP（生产者摘要不能带入，报负责人）；run_end_record 为真 → STOP；任一输入摘要不符 → STOP；任一输出已存在 → STOP |
| R6 模板检查（派生入口自己的 validate_release） | `template_check_s07_local.py` [C11] | 候选放行单 op template-check：退出 0，`CL807_PRODUCTION_TEMPLATE_OK` 为 status DRAFT_NOT_RELEASED、shares 20、execution false | 实际候选 | 7 个拒绝例，各改一字段，均须非零退出并给出入口自己的信息：seed 20261006；源 WAVE 为 06 的；入口摘要为 06 的；去掉 mtr_excess_action；destination 为 06 的生产目录；少一个份额；对未签候选用 op parent（`separate production approval is required`）。`TEMPLATE_TOTAL 8 UNEXPECTED 0`、`TEMPLATE_RESULT PASS` |
| R7 派生 diff | `diff_s07_prep_local.sh` [C12] | 代码对的改动行数（diff 的 `<` 与 `>` 行）：入口 16（8 行）、NAS 模块 4（2 行）、MTR 模块 8（4 行）、续跑包装 6（3 行）、准入模块 0；NAS 拷贝回执 cmp identical；NAS 绑定 4（2 行）；MTR 绑定与放行单的改动行照实列出 | 上列计数 | 代码对的计数与 R1/R3 的改动表不一致 → 停报 |
| R8 一次上传 | R5 生成的 `records/upload_s07_prep_142.batch`（摘要见 R5 输出，跑前不改） | 先 `mkdir /tmp3/thsxw_wf/cl807/s07_production_prep_r1`，再 put 10 个文件（5 份代码、4 份绑定/回执/放行单、PREP_SHA256.txt）；sftp rc 0 | 实际上传 | 目录已存在 → mkdir 失败，批处理中止（批文件里无 `-` 前缀），不覆盖 |
| R9 一次计划检查（不前向、不提交生产） | R5 生成的 `records/plan_s07_prep_candidate_142.sh`（由 06 的计划检查 [C30] 的做法写成；摘要见 R5 输出，跑前不改） | sha256sum -c：10 个暂存文件、07 门根 WAVE 与清单共 12 行 OK；`production_s20261007_r1` 前后都不存在；在 s07_production_prep_r1 下新建 plan_check_env 和标记文件，TMPDIR/XDG_CACHE_HOME/MPLCONFIGDIR/TORCH_HOME 指向它；审计钩子：本地历史缓存读取、生产目录访问、NAS 写入、plan_check_env 以外的任何写模式打开、mkdir、改名、删除、链接、截断、chmod/utime/chown 都立即拒绝，plan_check_env 内的写入列出；入口 op plan 打印 `CL807_PRODUCTION_PLAN`：seed 20261007、windows 2915、shares 20、execution false、protected_training_admission NOT_RETRIED、index_sha256 7f5ba0c4…、nas_reads 5；实际 NAS 读路径集合 = INDEX.json 加 07 WAVE 的 5 个演练窗；`CL807_S07_NAS_NON_FORWARD_PLAN_PASS`（actual_read_paths 6）；find 列出标记之后 cl807 下（除 s08_gates_r1 与 plan_check_env）以及 ~/.cache、~/.config 下改动的文件，期待 cl807 下为空。来源：负责人裁定第 2 条 [C01]；派发第 6 节 [C02] | 实际暂存的候选 | 任一摘要不符 → sha256sum -c 失败，set -e 停；生产目录存在 → test 失败停；审计钩子拒绝任一访问 → ValueError；读路径集合不同 → ValueError。计划检查只跑一次，失败不自行重跑，停报 |

## 2 已知的覆盖边界

- 审计钩子只看得到 Python 层的打开与文件系统调用，C 扩展内部的写入看不到；find 补看 cl807（除 s08_gates_r1 与 plan_check_env）、~/.cache、~/.config 三处，不看其他目录。
- 计划检查不前向、不碰 GPU（CUDA_VISIBLE_DEVICES 为空），也不做 MTR 准入（NOT_RETRIED）；份额计算在 GPU 上的行为由 R3 的 AST 相同和门包成员逐字节相同来保证，不在此实测。
- MTR 绑定是 R4 时点的快照。放行签字后父进程启动时，`capture()` 重新核对 pid、启动 ticks、命令行、配置与生产者文件摘要、最近一次 run_start；不符即拒绝，绑定须重建。
- 生产者摘要是从 06 绑定带入的（同一进程实例的条件下），本次没有重新计算；MTR 配置摘要取进程自己的 `--config-sha256` 参数。
- 08 起步说明里披露的启动脚本偏差（`pending08` 记录删去等）记在 [C32]，与本计划无关，但交付报告里一并列出。

## 3 停报项

- R3 出现清单外差异，或任何改动会触及份额计算与噪声抽取。
- MTR 已结束或换了进程实例（R4/R5）。
- 任一输入摘要不符、任一输出已存在。
- 上传目标目录已存在。
- 计划检查任一项不符；142 上 s07_production_prep_r1 以外出现本计划的写入。
- 08 的 GPU 段出现派发停报项（另按补充 02 处理）。

## 4 交付

R1–R9 各自的输出文件（路径与摘要）；派生 diff；AST 比对输出；MTR 查询原始输出；未签放行单及其摘要；计划检查原始输出；实际时间；本计划及其摘要；差错与披露。报告过 v6 提交门后交审查（6）一次把关，再交负责人签。

```claims
C01 | sha | cl807_wayformer_noise_production/records/OWNER_RULINGS_S07_STEP6_20261207.txt | 8df8ccb8eeadd0015a3d162d2b7f3bac750f1c8e3cd34340889d797f1143c309
C02 | sha | cl807_wayformer_noise_production/DISPATCH_CL807_S07_S08_GATES_20261206.md | 46d78c385a950abf81d114055b15cc48d886c1a3220bba20ba0c039fe7cd7c2b
C03 | sha | cl807_wayformer_noise_production/records/STEP6_CANDIDATE_SCOPE_NOTE_S07_20261207.md | 2161349735721bd692f9a907534846a70d9fcc432d13e8e7f39437ad58460371
C04 | sha | cl807_wayformer_noise_production/records/STEP6_CANDIDATE_SCOPE_NOTE_S07_SUPP01_20261207.md | 6b849199319d034a29ab4df036e5cc586aa58f81e00b4a0675fac079e11016d5
C05 | sha | cl807_wayformer_noise_production/SUPPLEMENT_02_CL807_S07_S08_GATES_S08_GPU_BEFORE_S07_PRODUCTION.md | d7bda0f92ef58ebef66735555e4c5c5f6bcab07b1cf2d53957551058231fad87
C06 | sha | cl807_wayformer_noise_production/records/OWNER_DECISION_S08_GPU_BEFORE_S07_PRODUCTION_20261207.txt | 91e1b9f40c0a7c44917732327287370a7804ff101ef8d6b05f827dcb4bc09c3f
C07 | sha | cl807_wayformer_noise_production/records/s07_prep_tools/derive_s07_prep_code.py | 867d069dc42f5f55cf8d5cf934c08954762f0f81513511163b0db4ecbac34f15
C08 | sha | cl807_wayformer_noise_production/records/s07_prep_tools/check_s07_prep_ast.py | 1cde569f0cd1a14a02d29b56572f6088e2429c1d46f1211ff0dc2375ab14a2e3
C09 | sha | cl807_wayformer_noise_production/records/s07_prep_tools/read_s07_mtr_identity_142.sh | 26cb76beeed9024efca86163381c01c724ba9a40a4d4472304164d5e290305a8
C10 | sha | cl807_wayformer_noise_production/records/s07_prep_tools/build_s07_prep_materials.py | 8f3ed1443654bde3d15de846cd492ad6aea55f5131ee131da4079ad8e589fca4
C11 | sha | cl807_wayformer_noise_production/records/s07_prep_tools/template_check_s07_local.py | f79b4f8ae3216db7debfbedec9d1759c58cbd8dbf1cb79a95cc1d59c91e858b3
C12 | sha | cl807_wayformer_noise_production/records/s07_prep_tools/diff_s07_prep_local.sh | 031e872b9cc5baaf67b3406cac56b916e5a758c97ead3b8754a293864dc563df
C13 | sha | cl807_wayformer_noise_production/records/s07_prep_tools/inspect_s07_prep_inputs.py | 73e37010d978d98d8cfccdc2aa61fca9e0bc1f6eb7b125a200f8a40aeac79708
C14 | sha | cl807_wayformer_noise_production/code/run_cl807_production_nas_r4.py | a0df1c7ce9d6ea7b7053e6f79dee9f40e4bb9a28d43d8d9bb3d12385ae91a25c
C15 | sha | cl807_wayformer_noise_production/code/cl807_nas_input_r1.py | e3cf1d70eba7fe1657050ec7fb4dc52ffba72e52814edbf3a28422654e3995b1
C16 | sha | cl807_wayformer_noise_production/code/cl807_mtr_record_r4.py | 4ad6e0452aacd8f3a5121f2e8c836d312cf8c8f6269d02c12160e9a71d498ce1
C17 | sha | cl807_wayformer_noise_production/code/run_cl807_resume_memory_v5.py | 951e6420381ad4543abee485a12e5db9d4ec3e1c76979375ee984ed4f93f81c1
C18 | sha | cl807_wayformer_noise_production/code/cl807_mig_memory_admission_v5.py | a860b81ad397c711f30708a230b48af37053edb770c8ca3c6692e97150a79449
C19 | sha | cl807_wayformer_noise_production/NAS_COPY_RECEIPT_S06.json | 0d68a41a337585908ce22614c5cee58d853effb636d8053fab0b3cf5a7953671
C20 | sha | cl807_wayformer_noise_production/NAS_INPUT_BINDING_S06_r1.json | 623a916e127b23997522e5463b2441dc1a54faa0ddf8bbaa46250585025ef485
C21 | sha | cl807_wayformer_noise_production/MTR_WATCH_BINDING_S06_RECORD_r4.json | 830217cda859eca08658a62ab200aaa15c2701d384f15600ccb39e86e62b3c78
C22 | sha | cl807_wayformer_noise_production/PRODUCTION_RELEASE_APPROVED_CL807_S06_NAS_r4.json | cb90f81867dcd0ed25e097a869b3cbc3d556e99702d1e512aad3893ce4227f23
C23 | sha | cl807_wayformer_noise_production/CONTINUATION_S06_MIG_MEMORY_v5.json | 232c09b5b4be26bda3c55224098b473e39154f1a0d74331dba3060c5613265be
C24 | sha | cl807_wayformer_noise_production/records/package_s07_gates_r1/WAVE.json | 8d718771c42098519e62c25e5d19c2fb0c2a750d3e28fdb0ba2e762952176e48
C25 | sha | cl807_wayformer_noise_production/records/package_s07_gates_r1/BUNDLE_SHA256.txt | 1ce1ee304235513843365f15d7d3ad060fa8969a1e9e15ce9c435b7d12720236
C26 | sha | cl807_wayformer_noise_production/records/package_scopefix_r2/BUNDLE_SHA256.txt | cf19c196b68c41521d037c19abaa5f71982ff756860e10215fe757761ec1c8bf
C27 | sha | cl807_wayformer_noise_production/code/run_cl807_s07.py | ee11728638acb624e1f75d73220f4fbd5c4e4719f5210c651f8e3caac6fe0722
C28 | sha | cl807_wayformer_noise_production/records/check_s07_revision_ast.py | afb9a25cb972f93d90961e33641c6e21f4b7482f0d4ba0c580c735debb144e22
C29 | sha | cl807_wayformer_noise_production/records/PLAN_S07_A1_AST_CHECK_OUTPUT.txt | 6bdbc6c4e061069ed95eb7b3ca49a481250933db7b5eaa701b22323c7ca2e692
C30 | sha | cl807_wayformer_noise_production/records/plan_s06_nas_candidate_142.sh | 31cf72e257b24077e54a01f060feb60ccf829656de215a19b53383822fe6f4db
C31 | sha | cl807_wayformer_noise_production/records/CL807_S07_GPU_RECEIPTS_RAW.txt | 70d77e43640a046fda400d32686586d8e4f824888bbb8385acf72b9c6fb003d5
C32 | sha | cl807_wayformer_noise_production/records/STEP0_SUPPLEMENTS_01_02_CL807_S07_S08_20261207.md | 160e45e3fed61ed264d8013189ffe71888cefad0ceec5a12f4b4dda3542bd2ac
C33 | sha | cl788_wayformer_ledger_stage_b/records/s08_disposition_142_copies_20261206_02/DELIVERY.json | c3e934b67efe7770ce98ce75d740edd2a9d354abded27f3e43a2df8633764fe4
C34 | sha | cl788_wayformer_ledger_stage_b/records/s08_disposition_142_copies_20261206_02/access_check.json | ef0e694064eda5d5aeefb93fffb90e1dff6b582065737166475948612467b694
C35 | sha | cl807_wayformer_noise_production/records/verify_plan_claims.py | 0805e28f355ee516a5252b1ccb1a06a71b59bd5ac7d76c3a99999390967e9281
```
