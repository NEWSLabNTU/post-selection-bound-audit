# CL999G 补充 04：开发集正对照已通过，照 CL999G 第 1、2 节写接标签入口，并只用合成标签做 A、B、C 演练；不读任何标签 [C03][C04]

Tier 1 - 判错的代价是接标签入口漏算、算错登记输出，或次序错；恢复途径：本件不读任何标签，只写代码、用合成标签演练，可改可重跑。
Action: run postlabel_analysis.py [C01]
写于 2026-12-08 21:17，会话「留出线7b」。收件方：「留出套用连接」，最近交付 `exec_glue\cl999g\REPORT_CL999G_SUPP03.md` [C02]。[N01]

## 0 把关

- 正对照通过：2915 窗的轨迹与掩码都是相同 2915、不同 0，留出构建根打开 0 次 [C05][C06]。cl149 第 83 条照授权写成，少的两个字段不补 [C02]。[N01]

## 1 要做的

- 照 CL999G 第 1、2 节 [C03] 写入口并做 A、B、C 演练，性质不变。以下几处按补充 01 到 03 的结果落实：[N01]
  - 读标签只用已核的读取器 `ho7b_join_reader.py` [C07] 的留出模式；演练用替身放行单与替身 H5，在演练根之内。任何测试都不以真实留出 H5 为目标 [C08]。[N01]
  - O8、B1/O17、B3 的 v₀ 与数值 L 由入口从一份 v₀/L 封存件取；入口按参数接收它的路径与清单摘要，先核清单再用。[N01]
  - 演练：在演练根里用替身生成一份 v₀/L 封存件，窗口键与开发集替身封存包一致，带自己的清单摘要。本轮不读真实的 `private_ho7b_v0L_a1`。真实封存件只在正式放行时核清单摘要 3b6b5bcd [C09]，路径与摘要写进放行单。[N01]
  - 入口核 v₀/L 的窗口键与 a1 覆盖逐键相等，正式运行时是 4817 个 [C10]；不等就在读标签之前停。[N01]
  - 留出访问记录照补充 01 第 5 节，由读取器写，演练只写替身文件。[N01]
- B 组在 CL999G 所列违例之外加一条：v₀/L 封存件少一个窗或多一个窗，必须在读标签之前被拒 [C10]。[N01]
## 1a 补列的定义文件与绑定（答复 STOP_CL999G_SUPP04_SCOPE [C11]）

- 本轮范围不缩小。以下文件逐个给读权限，摘要是我从原文件算出的，入口与验收计划按摘要绑定：[N01]
  - 策略阶段登记冻结件 [C12]；Stage 2 修正登记冻结件 [C13]；WOMD 补充说明 04 冻结件 [C14]；[N01]
  - CL490 v0.10：冻结记录 [C15]、条文（文件名带 CANDIDATE，就是冻结记录绑定的那份）[C16]、实现规格 [C17]、代码 `cl485_core.py` [C18]、`cl474_core.py` [C19]；第三个代码模块 `cl240_core.py` 用 a1 代码根里按同一摘要绑定的那份 [C20]，不另取；[N01]
  - 开发集策略管线冻结代码 `cl162\report.py` [C33]（冻结记录 [C34]；它的第 62–64 行算 H、W、H^del）。它从同包导入 `core` [C35]，并按路径载入 stat_inference [C36]。所以同包的 `core.py` [C37] 与 `__init__.py` [C38] 一并列入；这两个摘要由我从原文件算出，冻结记录里没有逐文件列出。三个文件按摘要复制到 241 的 `W/code_g1/inputs/cl162/`，作为独立的包载入。不要和 a1 代码根里的 `frozen/cl162v12/cl162` 混用：那里的 `core.py` 是另一版，摘要不同 [C39]。[N01]
  - 冻结的 `stat_inference.py` [C21]：按摘要复制到 241 的入口代码根 `W/code_g1/inputs/stat_inference.py`，载入时核摘要。[N01]
- 每个登记输出都绑冻结条文的行号：登记第 1.6 节表第 33 至 52 行逐行一项 [C22]，θ 与十二项批调用绑第 4.2 节 [C23]，v1.1 绑其第 4 节 [C24]。开发集已经算过的量，入口按摘要原样载入开发集的冻结代码复用，不重写；需要的开发集代码不在已绑集合内就停下报告。[N01]
- H：定义绑 Stage 2 修正登记第 269 行 [C40]；连续指标版 H 的出处绑 Stage 2 第 B4 节 [C27]；另绑留出登记第 279 行与第 153 行 [C25][C26]、策略阶段登记第 182 行 [C28]；开发集算 H 的代码是 `report.py` 第 62–64 行 [C33]；不按补充计划第 57 行的说法写。FDE 版的 H 没有登记先例，只在补充分析 (b) 里用，照计划处理 [C29]。[N01]
- CL999G 第 1.1 条的核对改为三处：`seal_manifest.json` 本身核 a1 记录里的摘要 [C30]；清单所列 10 个文件逐个核清单；`PUBLIC.json` 与 `read.trace` 核 CL999F 记录里各自的摘要 [C31][C32]。三处数值都由你的脚本从原记录读出，不手抄。[N01]
- 你这轮的 `s04\NOTES_S04.md` 直接沿用。[N01]

- 验收计划逐行列出：登记第 1.6 节表行、第 4.2 节两类调用、v1.1 补充第 4 节、补充分析计划各项 → 函数 → 合成测试；计划摘要在第一次运行前记下 [C03]。[N01]
- 不读留出标签，也不读开发集标签。[N01]

## 2 交回与停下

- 交回：代码与摘要清单、验收计划、A、B、C 三组原始记录。交回后停下。下一步归我：写接标签 WALK、EVIDENCE 与放行单 [C03]。[N01]
- 要读任何标签、改已绑模块或封存件、改冻结的登记定义才能往下做：停下报告。不懂的地方停下问，不猜。[N01]

```access
READ   | pc  | T5\cl999_heldout_protected_build_prep
READ   | pc  | T5\cl965_heldout7b_apply_entry\exec2
READ   | pc  | T5\cl949_heldout_v1_1_scripts\exec_r2
READ   | pc  | T5\cl413_rulings_1635_freeze_heldout
READ   | pc  | T5\cl943_keyan2_heldout_v1_1_freeze
READ   | pc  | T5\cl439_heldout_blind_final_fit\out
READ   | pc  | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md
READ   | pc  | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md
READ   | pc  | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md
READ   | pc  | T5\cl489_push59\staging\push59_2026-11-22\FREEZE_RECORD_PROJECTION_SIGN_v0_10.md
READ   | pc  | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md
READ   | pc  | T5\cl488_projection_sign_core\IMPLEMENTATION_SPEC_v1.md
READ   | pc  | T5\cl488_projection_sign_core\cl485_core.py
READ   | pc  | T5\cl474_projection_sign_deletion_minade6\code\cl474_core.py
READ   | pc  | T5\cl162_policy_pipeline_code\code\inputs\stat_inference.py
READ   | pc  | T5\cl162_policy_pipeline_code\code\cl162\report.py
READ   | pc  | T5\cl162_policy_pipeline_code\code\cl162\core.py
READ   | pc  | T5\cl162_policy_pipeline_code\code\cl162\__init__.py
READ   | pc  | T5\cl162_policy_pipeline_code\FREEZE_RECORD_v1_1.md
WRITE  | pc  | T5\cl999_heldout_protected_build_prep\exec_glue
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 241 | /home/thsxw/cl999_glue_rehearsal
READ   | 241 | /home/thsxw/cl999_ho7b_decision/code_r3
READ   | 241 | /home/thsxw/cl999_ho7b_decision/code_g1
WRITE  | 241 | /home/thsxw/cl999_ho7b_decision/code_g1/inputs
WRITE  | 241 | /home/thsxw/cl999_glue_rehearsal/join_build
```

```claims
C01 | exec | T5\cl965_heldout7b_apply_entry\exec2\postlabel_analysis.py | 37b506e8b0ab35cc05bc891c8ccc9e63c1c6c31acbfc84f9a22a64d3a830e28e
C02 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\REPORT_CL999G_SUPP03.md | 8324cf13becc3863b67afffdf426157fe893e2730dc8315ec885efde583c8dda
C03 | sha | T5\cl999_heldout_protected_build_prep\DISPATCH_CL999G_LABEL_JOIN_ENTRY_BUILD.md | 99b886da9d416f67b99eaa0cfed8d94c3b85ec0d41a57132623cf466392cb5b0
C04 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 102 | contains "Actual J and paired-J cuts belong only to the later label join"
C05 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6517_stdout.txt | regex .traj_same.: 2915 | exactly 1
C06 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6517_stdout.txt | regex opens naming the held-out build root: 0 | exactly 1
C07 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\code\ho7b_join_reader.py | e0839712c4903cbac6d68dc09974bba038a839ebfdcc3b022b518279926f99b5
C08 | ruling | T5\cl999_heldout_protected_build_prep\OWNER_MESSAGE_2026-12-08_1807.txt | 3 | contains "任何测试都不得以真实留出 H5 为目标"
C09 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\REPORT_CL999G_SUPP02.md | regex 3b6b5bcdb8adfcbd96da1dddc602a8475dbfa0ee8f7d279fb536faa383eb6b59 | exactly 1
C10 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | regex .expected_rows.:4817 | exactly 1
C11 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\STOP_CL999G_SUPP04_SCOPE.md | 28352bcbb419301e46d58e55134608459e027680f3f1122d61e46dc97bac4d7b
C12 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 3e59ed9967e2060c440ea8218d9bba2c4b76680cae951f9dc4c8bf7f5a8945de
C13 | sha | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd
C14 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C15 | sha | T5\cl489_push59\staging\push59_2026-11-22\FREEZE_RECORD_PROJECTION_SIGN_v0_10.md | 3fb122e495c6e212b006673f8f90e2275ccc200184d2c27892f4bac2fb454bbf
C16 | sha | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b
C17 | sha | T5\cl488_projection_sign_core\IMPLEMENTATION_SPEC_v1.md | fa00ddd23e986c6e461349913ec178fdb1cf6310e7ef30309997e6386647aa3c
C18 | sha | T5\cl488_projection_sign_core\cl485_core.py | 67a947f1ea1b63dbfa9531065381027d3f587f0ff3749eae3334b277743cc685
C19 | sha | T5\cl474_projection_sign_deletion_minade6\code\cl474_core.py | 5998c8fea6c6321c06d7ebbfe775d28458dcb8f6d9c884dc8778f84e4e73a945
C20 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 74 | contains "00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40"
C21 | sha | T5\cl162_policy_pipeline_code\code\inputs\stat_inference.py | f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df
C22 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 33 | contains "总体与覆盖"
C23 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 101 | contains "4.2　带的范围与算法"
C24 | line | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | 69 | contains "## 4 报什么"
C25 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 279 | contains "H 为相对 S0 的单次替换空间"
C26 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 153 | contains "两颗种子各自的事后最优替换空间 H"
C27 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 307 | contains "## B4. 模态切换与连续指标"
C28 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 182 | contains "替换类策略对 H̄（替换 oracle）"
C29 | line | T5\cl999_heldout_protected_build_prep\PLAN_HO7B_SUPPLEMENTARY_ANALYSES_v1.md | 57 | contains "与登记 H 的取法相同"
C30 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | 15 | contains "5267164302ee196511b09c69ce518ea09d17cf0547f135a8940fc6854b737daf bytes 910"
C31 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | 17 | contains "./PUBLIC.json"
C32 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | 25 | contains "./read.trace"
C33 | sha | T5\cl162_policy_pipeline_code\code\cl162\report.py | 96f859966533474638c144a3a2a90a2e8dcce50582d58d50c41f5d889c70c2fa
C34 | sha | T5\cl162_policy_pipeline_code\FREEZE_RECORD_v1_1.md | 034288e07da7fab50b8ea2c8dd3da483aae05918a3071b88902da93adbade3b5
C35 | line | T5\cl162_policy_pipeline_code\code\cl162\report.py | 13 | contains "from .core import"
C36 | line | T5\cl162_policy_pipeline_code\code\cl162\report.py | 44 | contains "spec_from_file_location"
C37 | sha | T5\cl162_policy_pipeline_code\code\cl162\core.py | 44d0ecd497666e39da15241f794acdd37fc676ac73e54ea621d8b1ce041e1eca
C38 | sha | T5\cl162_policy_pipeline_code\code\cl162\__init__.py | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C39 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 83 | contains "933547dfeb81e5cd035ca8416772cae0f255fd37bece3e6b106a4d9cad1b6a60"
C40 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 269 | contains "H_w = max(0, max_{a∈A_w} D_w(a))"
N01 | nocode | go-ahead for the join entry build and synthetic rehearsals under CL999G sections 1-2
```
