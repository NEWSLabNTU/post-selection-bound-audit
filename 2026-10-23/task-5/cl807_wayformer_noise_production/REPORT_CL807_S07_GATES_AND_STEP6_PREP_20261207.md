# CL807 种子 20261007 交付：合并与 S5、GPU 段、第 6 步生产候选与未签放行单（2026-12-07）

Tier 2 - 若有错，07 的放行单会绑到错种子、错源根、错 NAS 或错 MTR 进程，或份额计算与 06 不同；候选只暂存在 PC 的 records 与 142 的 s07_production_prep_r1，未启动生产、未封存、未读标签，可重做。
Action: none（不启动生产；放行单由审查（6）一次把关后交负责人签）
写于 2026-12-07 10:52（台北时间），会话「CL462 接续」（执行方），派发 46d78c38 第 1 节第 4–6 步 [C01]，负责人第 6 步两条裁定 [C02]，负责人改序决定与补充 02 [C03][C04]。[N01]

## 1 合并与 S5（第 4 步）

- 合并 02:00:57–02:02:25 退出 0 [C06]。
- S5：S5_TOTAL 20、UNEXPECTED 0、S5_RESULT PASS，两个自检均报出 [C05]。

## 2 GPU 段（第 5 步）

- 链于 02:05:01 起（#2231）[C07]。
- 零幅 02:05:01–05:00:10、演练 05:00:10–05:05:13、access 05:05:13–05:48:50，三段都退出 0，链 exit 0（末次读数 #2256）[C08]。
- 逐窗证据行：生产 R 1915、V 2915，演练 R 4、V 5 [C09][C10]。
- 与 06 相同：06 的 R 为 1,915 个有候选窗，V 为全部 2,915 窗 [C11]。
- 06 的零幅阶段约 3 小时 2 分钟；07 为 2 小时 55 分 09 秒 [C11][C08]。
- 八份门回执（演练与生产各 R、V、B10、RANK）全部 pass（#2257）[C12]。
- MTR 只记录（派发第 6 节第 3a 条）[C01]。
  - 07 的 B0 为 0.8172 秒 [C13]。
  - GPU 段内的完整小时与 B0 之比：02 时 1.2708、03 时 1.094、04 时 1.0074 [C13]。
  - CPU 分片在跑的 23 时至 01 时为 1.3961 至 1.6508，按派发只记录，未减分片 [C13][C01]。

## 3 第 6 步：生产候选与未签放行单

计划 `ACCEPTANCE_PLAN_CL807_S07_PRODUCTION_PREP_r1.md` 于 10:43 写成，首跑前核声明 35/35 并记下摘要 [C14][C15]。各步按计划次序运行，结果如下表 [N01]。

| 步 | 输出 | 结果 |
| --- | --- | --- |
| R1 计数替换派生 | `records/DERIVE_S07_PREP_CODE_OUTPUT.txt` | 5 份文件，每处替换的次数与行号相符，无 06 身份残留 [C16][C17] |
| R2 派生重跑须拒绝 | `records/DERIVE_S07_PREP_CODE_RERUN_MUSTFAIL_OUTPUT.txt` | `output folder exists`，非零退出 [C18] |
| R3 AST 比对 | `records/CHECK_S07_PREP_AST_OUTPUT.txt` | AST_TOTAL 10、UNEXPECTED 0、PASS；4 个自检全部报出 [C19][C20] |
| R4 MTR 只读查询（#2262） | `records/CL807_S07_MTR_IDENTITY_RAW.txt` | GPU 1 上只有 pid 632320，60 步窗新鲜 [C21] |
| R5 绑定与未签放行单 | `records/BUILD_S07_PREP_MATERIALS_OUTPUT.txt` | BUILD_RESULT PASS；MTR 与 06 绑定同一进程、同一运行、同一时序文件 [C22][C23] |
| R6 PC 模板检查 | `records/TEMPLATE_CHECK_S07_LOCAL_OUTPUT.txt` | 候选通过；7 个单字段拒绝例全部被入口拒绝，8/0 PASS [C24] |
| R7 派生 diff | `records/S06_TO_S07_PRODUCTION_PREP.diff` | 代码改动行：入口 16、NAS 4、MTR 8、续跑包装 6、准入 0；NAS 回执逐字节相同 [C25][C26] |
| R8 一次上传 | `records/CL807_S07_PREP_UPLOAD_RAW.txt` | mkdir 加 10 个文件，rc 0 [C27] |
| R9 一次计划检查（#2263） | `records/CL807_S07_PREP_PLAN_CHECK_RAW.txt` | 通过，见下列各项 [C28][C29][C30] |

R9 计划检查的结果 [C28][C29][C30]：

- 12 个摘要 OK [C45]。
- 生产目录前后都不存在 [C29][C45]。
- 计划事件：seed 20261007、2915 窗、20 份、execution false、准入 NOT_RETRIED [C45]。
- 实际 NAS 读路径 6 条，与 INDEX 加 5 个演练窗一致 [C28]。
- plan_check_env 内外都没有写入 [C30][C28]。
- find 在 cl807 下（除 s08_gates_r1）、~/.cache、~/.config 下没有列出任何改动 [C45]。

### 3.1 改动清单（R1、R3、R7 一致）

- 入口 `run_cl807_production_nas_r4.py`：第 11 行源根改为 s07_gates_r1；第 12–13 行改为 07 门根的 WAVE 与清单摘要；第 15 行种子；第 19 行信息里的 06 改为 07；第 65 行 import run_cl807_s07；第 122、132 行事件 seed。`Production` 类内无改动 [C20]。
- NAS 模块：第 7 行 PREP 改为 s07_production_prep_r1；第 38 行种子 [C20]。
- MTR 模块：第 15 行源根；第 35 行 s07_production_prep_r1；第 39 行种子；第 103 行 from run_cl807_s07 [C20]。
- 续跑包装（形式 (i)）：第 19 行种子；第 37 行尝试目录 s07_resume_memory_v5；第 39 行源根。准入模块逐字节相同 [C20]。
- 06 门包清单 30 行全部原样在 07 门包清单里，07 只新增 4 行；份额计算与噪声抽取所用门包模块与 06 逐字节相同 [C20]。
- 保留未改的 06 字样只在文档串、注释和一条准入信息里（入口第 1 行，MTR 第 1、94 行，准入第 1、53 行）[C17]。

### 3.2 放行单与绑定

- 未签放行单 `records/s07_production_prep_r1/PRODUCTION_RELEASE_CANDIDATE_CL807_S07_r1.json` 89467f63bcb682b77790792fca255783ecc21e5fb1bb21bc9a17008b1a70c1fa [C31]。142 上同名文件在 `/tmp3/thsxw_wf/cl807/s07_production_prep_r1`，计划检查核过摘要 [C28]。
  - status DRAFT_NOT_RELEASED，approval_record 与其摘要为 null [C31]。
  - destination `/tmp3/thsxw_wf/cl807/production_s20261007_r1`，20 份与 06 相同 [C31]。
  - 源 WAVE 8d718771…、清单 1ce1ee30…；mtr_excess_action record_only，为提议，负责人签字即决定 [C31][C01]。
  - statements 共 7 条，写明：账本裁定、r4 第 2.3 节次序（附 08 处置已完成的事实）、封存前的跨种子核对、MTR 提议与所绑进程、续跑形式 (i) 及续跑文件的时点、NAS 内容身份、不抢占 [C31][C22]。
- NAS：新拷贝回执与 06 的逐字节相同，因为回执里没有种子和时间。新绑定只改 seed 与 copy_receipt_path 两键；内容身份 INDEX 7f5ba0c4…、2915 窗、2916 文件 [C33][C26][C22]。
- MTR 绑定 524eee8a…：pid 632320、run bb2dada56e5546769cbf5c08950e2de9，与 06 绑定同一进程实例；与 06 的差别只在 at、baseline、baseline_age_s、baseline_policy、cl807_seed、ruling_source_sha256 [C32][C22][C23]。
  - producer_sha256 从 06 绑定带入（生产者文件在派发的 MTR READ 路径之外，本次未打开）[C40][C22]。
  - 配置摘要取进程自己的 `--config-sha256` 参数，等于 06 的 [C40][C22]。
  - ruling_source_sha256 为派发 46d78c38 [C22][C01]。

### 3.3 覆盖边界

- 计划检查不前向、不碰 GPU、不做 MTR 准入。份额计算在 GPU 上的行为由 R3 的 AST 相同和门包成员逐字节相同来保证，未实测 [C14]。
- 审计钩子只看 Python 层的打开与文件系统调用；find 只补看三处目录 [C14]。
- MTR 绑定是 10:45:51 的快照。父进程启动时 `capture()` 会重新核对进程、配置与生产者文件、最近一次 run_start，不符即拒绝，须重建绑定 [C21][C14]。

## 4 待审查（6）与负责人

- 请审查（6）对未签放行单与本报告一次把关；之后由负责人签（status 改为 approved 并给 approval_record）[N02]。
- 续跑配置文件需要父进程写出的 MTR_BASELINE.json 摘要，只能在签字、父进程启动之后另经负责人授权写，同 06 [C31][N02]。
- 不抢占：若在 08 的 GPU 段结束前签字，07 生产等 08 这一段跑完再接 MIG [C04]。
- 补充 02 第 0 步披露的 08 启动脚本偏差，待负责人处置：删去 `pending08` 记录及其预检字段，改写抬头与 env_basis 文字，超出"只改种子与根"。按补充 02 第 9 条，08 段未重启 [C37]。

## 5 差错与披露

- 约 10:40 我用一段 python 内联 heredoc 读 07 WAVE 的字段，违反"每项检查写成脚本"的规则。这是只读查看，结果没有作为检查结论；同样的字段随后由 R5 的构建脚本（`07 WAVE identity differs` 一项）和 R9 计划检查正式核对 [C41][C28]。
- MTR 查询草稿在首跑前改过一次：去掉了读取 MTR 配置与生产者文件的两行，因为派发访问块的 MTR READ 只列运行目录。改时草稿未运行、摘要未写入任何记录、无文件引用；计划记的是改后的摘要 [C40][C14]。
- 第 6 步的第一份范围说明漏了 MTR 第 103 行，已在补充 01 报出，负责人随后批准 [C44][C02]。
- 本报告的第一稿名为 `REPORT_CL807_S07_GATES_AND_STEP6_CANDIDATE_20261207.md`，v6 提交门拒绝（文件名含 CANDIDATE 须声明 Kind；时间须用 NOW 占位；三行缺标签）。第一稿与拒绝回执原样保留在 `records/REPORT_S07_STEP6_DRAFT01_GATE_REFUSED.md`、`records/CLAIMS_REPORT_S07_STEP6_DRAFT01_GATE_REFUSED.txt`；本稿改名并补正 [N01]。

## 6 文件

- 计划与声明核对：`ACCEPTANCE_PLAN_CL807_S07_PRODUCTION_PREP_r1.md`、`records/PLAN_S07_PREP_r1_CLAIMS_CHECK.txt` [C14][C15]。
- 工具：`records/s07_prep_tools/` 下的 derive、AST 比对、MTR 查询、构建、模板检查、diff 脚本；生成的上传批文件与计划检查脚本 [C38][C39][C40][C41][C42][C43][C35][C36]。
- 暂存件清单：`records/s07_production_prep_r1/PREP_SHA256.txt` [C34]。
- 运行输出：R1–R9 各自的输出文件 [C16][C18][C20][C21][C46][C47][C49][C48][C45]。

```claims
C01 | sha | T5\cl807_wayformer_noise_production\DISPATCH_CL807_S07_S08_GATES_20261206.md | 46d78c385a950abf81d114055b15cc48d886c1a3220bba20ba0c039fe7cd7c2b
C02 | sha | T5\cl807_wayformer_noise_production\records\OWNER_RULINGS_S07_STEP6_20261207.txt | 8df8ccb8eeadd0015a3d162d2b7f3bac750f1c8e3cd34340889d797f1143c309
C03 | sha | T5\cl807_wayformer_noise_production\records\OWNER_DECISION_S08_GPU_BEFORE_S07_PRODUCTION_20261207.txt | 91e1b9f40c0a7c44917732327287370a7804ff101ef8d6b05f827dcb4bc09c3f
C04 | sha | T5\cl807_wayformer_noise_production\SUPPLEMENT_02_CL807_S07_S08_GATES_S08_GPU_BEFORE_S07_PRODUCTION.md | d7bda0f92ef58ebef66735555e4c5c5f6bcab07b1cf2d53957551058231fad87
C05 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_MERGE_STATUS_01_RAW.txt | regex ^S5_TOTAL 20 UNEXPECTED 0 | exactly 1
C06 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_MERGE_STATUS_01_RAW.txt | regex ^=== merge.exit: 0 | exactly 1
C07 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_GPU_CHAIN_START_RAW.txt | regex CL807_S07_GPU_CHAIN_STARTED \{"at": "2026-12-07T02:05:01 | exactly 1
C08 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_GPU_CHAIN_STATUS_15_RAW.txt | regex ^=== exit.txt: 0 | exactly 1
C09 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_GPU_CHAIN_STATUS_15_RAW.txt | regex ^1915 production_R_windows.jsonl | exactly 1
C10 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_GPU_CHAIN_STATUS_15_RAW.txt | regex ^2915 production_V_windows.jsonl | exactly 1
C11 | line | T5\cl807_wayformer_noise_production\REPORT_CL807_FULL_RV_PASS_AND_REHEARSAL_PROGRESS_20261203.md | 10 | contains "R 为 1,915 个有候选窗"
C12 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_GPU_RECEIPTS_RAW.txt | regex CL807_S07_GPU_RECEIPTS total=8 not_pass_or_mismatch=0 | exactly 1
C13 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_GPU_CHAIN_STATUS_15_RAW.txt | regex "B0_s": 0.8172 | exactly 1
C14 | sha | T5\cl807_wayformer_noise_production\ACCEPTANCE_PLAN_CL807_S07_PRODUCTION_PREP_r1.md | 4179531b34f12f739749d29690820037698967c2a340d34a628422dc4ed40ac2
C15 | output | T5\cl807_wayformer_noise_production\records\PLAN_S07_PREP_r1_CLAIMS_CHECK.txt | regex ^CLAIMS 35 DIFFERING 0 | exactly 1
C16 | sha | T5\cl807_wayformer_noise_production\records\DERIVE_S07_PREP_CODE_OUTPUT.txt | 5f6d58f9ac914124537fbd7f8d50aabf331e4e06cd5ab99d80fd48d618e766c1
C17 | output | T5\cl807_wayformer_noise_production\records\DERIVE_S07_PREP_CODE_OUTPUT.txt | regex ^DERIVED_FILES 5 folder s07_production_prep_r1 | exactly 1
C18 | output | T5\cl807_wayformer_noise_production\records\DERIVE_S07_PREP_CODE_RERUN_MUSTFAIL_OUTPUT.txt | regex ^output folder exists | exactly 1
C19 | output | T5\cl807_wayformer_noise_production\records\CHECK_S07_PREP_AST_OUTPUT.txt | regex ^AST_RESULT PASS | exactly 1
C20 | sha | T5\cl807_wayformer_noise_production\records\CHECK_S07_PREP_AST_OUTPUT.txt | 7b02f957aead832aed317676cf76a036b3d24d51dff066d2af93bae41cbde3f7
C21 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_MTR_IDENTITY_RAW.txt | regex ^CL807_S07_MTR_IDENTITY \{"at": "2026-12-07T10:45:51 | exactly 1
C22 | output | T5\cl807_wayformer_noise_production\records\BUILD_S07_PREP_MATERIALS_OUTPUT.txt | regex ^BUILD_RESULT PASS | exactly 1
C23 | output | T5\cl807_wayformer_noise_production\records\BUILD_S07_PREP_MATERIALS_OUTPUT.txt | regex ^MTR_SAME_PROCESS_AS_S06 True run_id_same_as_s06 True timing_same_as_s06 True | exactly 1
C24 | output | T5\cl807_wayformer_noise_production\records\TEMPLATE_CHECK_S07_LOCAL_OUTPUT.txt | regex ^TEMPLATE_TOTAL 8 UNEXPECTED 0 | exactly 1
C25 | sha | T5\cl807_wayformer_noise_production\records\S06_TO_S07_PRODUCTION_PREP.diff | f2455d3ca00ea9e324983534c3df779ba202e9122e4779f8798b6ea71cf816c7
C26 | output | T5\cl807_wayformer_noise_production\records\DIFF_S07_PREP_LOCAL_OUTPUT.txt | regex ^CMP .* identical$ | exactly 1
C27 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_PREP_UPLOAD_RAW.txt | regex ^rc=0 | exactly 1
C28 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_PREP_PLAN_CHECK_RAW.txt | regex ^CL807_S07_NAS_NON_FORWARD_PLAN_PASS | exactly 1
C29 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_PREP_PLAN_CHECK_RAW.txt | regex ^=== production absent after: yes | exactly 1
C30 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_PREP_PLAN_CHECK_RAW.txt | regex ^CL807_S07_PLAN_WRITES_INSIDE_ENV \[\] | exactly 1
C31 | sha | T5\cl807_wayformer_noise_production\records\s07_production_prep_r1\PRODUCTION_RELEASE_CANDIDATE_CL807_S07_r1.json | 89467f63bcb682b77790792fca255783ecc21e5fb1bb21bc9a17008b1a70c1fa
C32 | sha | T5\cl807_wayformer_noise_production\records\s07_production_prep_r1\MTR_WATCH_BINDING_S07_RECORD_r1.json | 524eee8aea99417ac671a2197a2eb5e548211831406550a01e47a2d29b54a61c
C33 | sha | T5\cl807_wayformer_noise_production\records\s07_production_prep_r1\NAS_INPUT_BINDING_S07_r1.json | 6f76f0e7f0cf67aa114539b0fd4a76a915989e81a681fa8568ae640f2c4974db
C34 | sha | T5\cl807_wayformer_noise_production\records\s07_production_prep_r1\PREP_SHA256.txt | 4a13f2a1ad1f1a337f8b1d326ad25415141186b1e3c148e886d19618f7a397b1
C35 | sha | T5\cl807_wayformer_noise_production\records\upload_s07_prep_142.batch | bbad05576111838a1d081d78ab7a4e1f0bb43f42794babd60b9e7d9218bb3978
C36 | sha | T5\cl807_wayformer_noise_production\records\plan_s07_prep_candidate_142.sh | acf1d563902ec36d93c875d094a41bd663085e1bc9b712f570ee33cab16f1654
C37 | sha | T5\cl807_wayformer_noise_production\records\STEP0_SUPPLEMENTS_01_02_CL807_S07_S08_20261207.md | 160e45e3fed61ed264d8013189ffe71888cefad0ceec5a12f4b4dda3542bd2ac
C38 | sha | T5\cl807_wayformer_noise_production\records\s07_prep_tools\derive_s07_prep_code.py | 867d069dc42f5f55cf8d5cf934c08954762f0f81513511163b0db4ecbac34f15
C39 | sha | T5\cl807_wayformer_noise_production\records\s07_prep_tools\check_s07_prep_ast.py | 1cde569f0cd1a14a02d29b56572f6088e2429c1d46f1211ff0dc2375ab14a2e3
C40 | sha | T5\cl807_wayformer_noise_production\records\s07_prep_tools\read_s07_mtr_identity_142.sh | 26cb76beeed9024efca86163381c01c724ba9a40a4d4472304164d5e290305a8
C41 | sha | T5\cl807_wayformer_noise_production\records\s07_prep_tools\build_s07_prep_materials.py | 8f3ed1443654bde3d15de846cd492ad6aea55f5131ee131da4079ad8e589fca4
C42 | sha | T5\cl807_wayformer_noise_production\records\s07_prep_tools\template_check_s07_local.py | f79b4f8ae3216db7debfbedec9d1759c58cbd8dbf1cb79a95cc1d59c91e858b3
C43 | sha | T5\cl807_wayformer_noise_production\records\s07_prep_tools\diff_s07_prep_local.sh | 031e872b9cc5baaf67b3406cac56b916e5a758c97ead3b8754a293864dc563df
C44 | sha | T5\cl807_wayformer_noise_production\records\STEP6_CANDIDATE_SCOPE_NOTE_S07_SUPP01_20261207.md | 6b849199319d034a29ab4df036e5cc586aa58f81e00b4a0675fac079e11016d5
C45 | sha | T5\cl807_wayformer_noise_production\records\CL807_S07_PREP_PLAN_CHECK_RAW.txt | b32718d8667385c83feed0e70fd10ff174b95c29149413b921fcafd09aff78fd
C46 | sha | T5\cl807_wayformer_noise_production\records\BUILD_S07_PREP_MATERIALS_OUTPUT.txt | 73294207da826cab7aefc2ca13283c41cab4032867f5602faaf556bee3ee0ac6
C47 | sha | T5\cl807_wayformer_noise_production\records\TEMPLATE_CHECK_S07_LOCAL_OUTPUT.txt | decaa9c9e4b465995e1d752cd9726924f6a7a349899fc78391171074f92f6542
C48 | sha | T5\cl807_wayformer_noise_production\records\CL807_S07_PREP_UPLOAD_RAW.txt | 0855fb8da20963e20d08f07d697db60aa866c392205857148c0219fd7eb6478a
C49 | sha | T5\cl807_wayformer_noise_production\records\DIFF_S07_PREP_LOCAL_OUTPUT.txt | e47d1f76debac0345b99b73a8a2ed5b2c39e68eb62e7c60072b3f8bf1d387b52
N01 | nocode | my reading, statement of what I did, or disposition; not an assertion about what existing code does
N02 | nocode | a request or next step for the reviewer or owner; not an assertion about what existing code does
```
