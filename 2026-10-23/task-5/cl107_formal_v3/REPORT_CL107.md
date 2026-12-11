# REPORT CL107（2026-11-07，本地；B.2 裁定后续做 B 与 C）

PROMPT：`cl107_formal_v3/PROMPT_CL107_formal_v3_local.md`，SHA `d51b3ac8…` 一致。

本轮只做了本地工作：没有连服务器，没有发 SSH，没有申请启动，没有碰 PID 301192。本轮结束后核对过，以下文件全部一致，未被改动：
- `cl104_repack/FINAL_SHA_CL104r2.txt` 和 `FINAL_SHA_CL106r2.txt`；
- `cl99_formal/DELIVERY_MANIFEST_FORMAL.sha256`（124 项）；
- `T8_ROOTS_FINAL.json`、`job_rb.py`、`job_wk.py`。

`cl107_formal_v3\` 以外，没有任何文件比 PROMPT 新，也没有新的 `.pyc`。

第一轮（A 段，并在 B.2 停下）的结果不变，见第 7 节。用户随后对 B.2 作出裁定：选 a；`exp_name` 改为 `cl107-formal-v3-s20261006`；运行名、部署目录、写入域全部新建。本轮据此完成 B 和 C，0013–0020 仍为待填。

## R8 第二段（2026-11-08，签字后：回填、stdin、启动核对、申请终稿）

只做了本地工作，没有连服务器，没有申请启动。rev10、`cl104_repack\`、`cl98_server_test_d0_tools\` 和预跑证据都没有改动；`run_formal_v3.py` 的检查逻辑也没有改。

### 1. 签字版核对

- `FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md` = `d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6`，一致；PROMPT `3f8744d3…` 一致。
- 与 v1.1（`8e2839f9…`）逐行比较，差异全在第 6 节签字：
  - 签字表三行已填写；
  - 表后多了一个空行和一段「签字对象」说明，写明本文件是在 v1.1 上只填签字表而成。这段在签字表之外，但仍在第 6 节内。
- **需要留意：** 签字表的「日期时间」一栏写的是 11:26，并注明取自签字消息的发送时间，因为用户原文此处为占位「HH:MM」，未填具体时刻。这个时刻不是用户亲自写的，我没有改动它。

### 2. 回填与重跑

| 步骤 | 结果 |
|---|---|
| `make_roots_v3.py` | `T8_ROOTS_V3.json` `2167f64a…` → `243a50ae0dab46e89e02ba4467e9c69f021c4a09578e5c36753a2ba55f9ebd25`；`FINAL_V3`，`pending_roots` 0；20 根的 `basis` 都是 `{…/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md, d847c1c5…}` |
| `make_run_formal_v3.py` | `run_formal_v3.py` 中的 `ROOTS_SHA` 改为新根表；`DIFF_run_formal_v2_to_v3.diff` → `1f151a85…` |
| 写入 stdin | 照 v2 的 `cl99_formal/set_stdin_sha.py` 做法：用 `runner_common_cl98.prepare(run_formal_v3.GATE)` 在本地算出 stdin（不联网，不写文件），得到 `726d2f36098886057a1e00ebf5ac12184fecda36d802c8c9128a1860d6bafcbf`，916,933 B；problems 为空，`decision_problems` 为空。写入 `EXPECTED_STDIN_SHA` 后重算，结果相同（stdin 不含 runner 字节）。`run_formal_v3.py` → `4699149ac6b976a89f05876abbd67e6cceffac84ac634b8ccd8c9ffee176d2db` |
| `make_config_diff_v3.py` | 96 处不同，458 处相同，`outside_allowed` 为空，`v2_reproduced` 为 true，pending 0；`FORMAL_CONFIG_v3_DRAFT.json` 仍是 `b0822be1…`（`basis` 不在入口配置里）；`CONFIG_DIFF_v2_TO_v3.json` `ca5ac2d1…` → `d2607af4d1d56ebb1385f679b23dd7934e894cbf063d7fd8517409e3b2bfdf44`（runner 常量 `EXPECTED_STDIN_SHA`、`ROOTS_SHA` 变了，属于允许范围） |

**注意：** 写入 stdin 用的辅助脚本放在 scratchpad，没有放进本目录。所以再跑一次 `make_run_formal_v3.py`，`EXPECTED_STDIN_SHA` 会回到 `PENDING`；`DIFF_run_formal_v2_to_v3.diff` 里这一行写的也是 `PENDING`。

### 3. 启动核对

`LAUNCH_CHECK_VS_PRERUN_S02.json` = `a9ca005b1fe22a8fa60b2fcf9a7f8a6b909951a8a7179ff67a30f9ee0451cac9`：`passed: true`，`problems` 为空。允许的差异有三类：workers 判定经裁定放行；20 根的 `basis.sha256`；两项冻结 SHA 标记。

第一次运行同样判为通过，但输出里 `inputs.workers-ruling.sha256` 记成了 `"d"`。原因是 r8 我写的代码把 `load()` 返回的 SHA 字符串直接存进了 `docs`，取第 1 个字符时就只剩 `"d"`。这只是记录字段的错误：绑定文件的 SHA 已由 `load()` 核对过，判定逻辑本身没错。
- 已修正为与其他输入一样存 `(doc, sha)`：`check_launch_vs_prerun.py` `2de90c22…` → `f15fe7570582a607fcdee761cff5d8adfdc4898f5d88296c57d49b82ab4ace3f`，只改了一行，拆成两行。
- `--out` 不覆盖已有文件，所以第一次的输出改名为 `LAUNCH_CHECK_VS_PRERUN_S02_run1_SUPERSEDED.json`（`abf5a2ff…`）保留，然后重跑。两次输出只差这一个字段。
- 现有测试没有覆盖 CLI 的输入记录，所以 39 项没能发现这个错误。没有新增测试。

### 4. 门 3 记录与申请终稿

- `GATE3_SIGNOFF_RECORD_v3_DRAFT.md` `4d10523f…` → `00048604586499af9e27bf61410137b9511854b6a08290a74bbf715e06ac3db1`：
  - 依据表更新了 runner、`CONFIG_DIFF` 和申请；新增 stdin、根表、签字版、启动核对结果；
  - 数据一行改为指向签字版；
  - 偏离清单中「H5 重排」一行改为指向签字版；
  - 启动前提 1–3 标为已满足；第 5 项指向申请终稿。
  - 仍是草稿，签字栏空着。
- `FORMAL_RUN_APPLICATION_v3.md`（新，终稿）= `1fae13dfe7469dc5964840cfe98c47df0536b3d889c0181c44a09ccd4c24148a`：
  - 由草稿 `FORMAL_RUN_APPLICATION_v3_DRAFT.md`（`7d0c9054…`，保留未改）更新而成；
  - 标题写明「待用户批准」；
  - 写入签字版、根表、stdin、runner 和启动核对的 SHA；
  - workers 改写为「预跑 `inconclusive`，由 1104 裁定采用」，身份改写为 s01、s02 两次 `identity_passed`；
  - 新增披露第 6 条（顺序 A），新增 (e) 批准一节；
  - (d) 通过条件 2 补入 `--workers-ruling` 这一条。
- 草稿到终稿的 diff 见 `DIFF_CL107_r8_part2.diff`。

### 5. 测试

`test_results/WSL_TESTS_CL107_p2.txt`：`Ran 39 tests in 2.273s` / `OK`。

**diff：** `DIFF_CL107_r8_part2.diff`，证据目录除外。其中 `FORMAL_RUN_APPLICATION_v3.md` 是相对草稿比较的。

## R8 第一段（2026-11-08，门 3 前的本地准备）以及补充 v1.1

**核对过程：**
- PROMPT `PROMPT_CL107r8_gate3_prep_local.md`：`3f8744d3…`，一致。
- 清单：`a6d794b1…`，一致。
- 三份裁定：
  - 1100：`a808ae18…`，一致；
  - 1357：`23f4994a…`，一致；
  - 1104：第一次核对得到 `facfe532…`，与绑定值 `281c3d77…` 不符，我停下报告。审查方更正第 9 行后重核为 `281c3d77535a396822410f2980fd00bbe33b44783c327d10ec24dc180dbfe6f1`，此后才动手。
- 改动前已整目录备份。

本轮只在本地做，没有连服务器。rev10、`cl104_repack\`、`cl98_server_test_d0_tools\`、s01 和 s02 的证据，以及评估侧草稿，都没有改动。

### 1. workers 裁定的绑定

- **`WORKERS4_RULING_BINDING.json`**（`5d81128b…`）：由脚本从两次 read_01 的证据读出。判定文件和 identity 的完整 SHA 先按 `FILE_NAME_MAP.json` 核对，再核对两份读取报告里都有这些 SHA；脚本同时断言两次的新 manifest 都是 `3ffda6be…`。启动核对以 s02 为准。
- **`check_launch_vs_prerun.py` 新增内容：**
  - 第 36 行：`T5`，用于把绑定文件里的相对路径解析到 task-5；
  - 第 95–126 行：`file_sha`、`ruling_path`、`workers_ruling_problems`；
  - 第 128 行起：`check()` 增加两个参数 `workers_ruling` 和 `ruling_file_sha`。判定文件的 state 不是 `workers4_confirmed` 时：
    - 没有传入裁定，就报「needed workers4_confirmed or a bound workers ruling」（第 147 行）；
    - 传入了裁定，就核对四项：绑定中 `launch_check_prerun` 那一条点名的判定文件 SHA、identity SHA、run_id、判定 state，都与传入的预跑文件一致；同时磁盘上裁定文件的 SHA 等于绑定里记录的值；
  - 第 177 行：新参数 `--workers-ruling PATH SHA`；第 194 行读取磁盘上的裁定文件。
  - 其余核对（身份、来源链、根表、配置、冻结标记）完全没有改。
- **试运行（不是测试清单内的项目）：** 用 s02 的真实文件、这份绑定和当前未签字的启动材料运行，结果唯一的失败是 20 根的 basis SHA 尚未签字，这是预期的；workers 判定经裁定放行，其余核对全部通过。

### 2. 顺序偏离登记 `DEVIATION_TRAINING_ORDER_A.md`

- 正文以 CL110 Q4 的建议措辞为底稿，方括号处已按事实填写。注意：PROMPT 写的是第 260–268 行，但 `response.md` 只有 210 行，Q4 的措辞在第 146–150 行；这份文件的 SHA 是 `4a8520a5…`，与 1100 裁定引用的一致。
- 文中的引用都已核对：
  - `base_dataset.py:528`、`train_entry.py:665`、`autobot.py:388`、`autobot.yaml:17`、1357 裁定第 11 行；
  - `ROOT_COMPOSITION.md` `cfbc99b4…`；
  - `batch_count_audit.json`：`sum_S` 705,832、`sum_A` 705,826，6 个 class I 分别在批次 0002、0003、0005、0008、0013、0019，`N_match` true。
- 按 PROMPT 写明了三项限定（DDP 未核实、D2 未裁定、结论限定于冻结预测器），以及四项预先写定的诊断。
- **停下待选：** 诊断里的「日期分段」和「诊断总体」需要做选择。文中列了候选，没有替你选定：
  - D-a / D-b / D-c：按月份分段、按等数量分成三段、按是否落在训练数据的日期范围内分段；
  - P-a / P-b / P-c：开发 matched 总体、dev 的 2,915 个锚点、7a 抽样名单。

### 3. 门 3 签结记录草稿 `GATE3_SIGNOFF_RECORD_v3_DRAFT.md`

- 全部取值都附了出处；预算和运行策略逐项与 v2 对照，不同的只有 workers、运行身份与路径、根，以及批准行。
- 偏离清单列了四项：顺序 A、H5 重排及等价补充、workers 4 裁定、单卡 `auto`（相对于上游 `train.py:58` 的 `ddp`）。
- 写明了五项启动前提，签字栏留空。

### 4. 测试（WSL）

`test_results/WSL_TESTS_CL107_r8.txt`：`Ran 39 tests in 1.682s` / `OK`。即原有 35 项，加上 `TestWorkersRuling` 新增的 4 项（第 505 行起）：
- 有裁定且绑定一致 → 通过；
- 裁定点名的是另一次预跑 → 失败；
- 裁定文件内容被改动 → 失败；
- 不带裁定、state 为 inconclusive → 失败。

### 5. 补充 v1.1

- `FREEZE_EQUIVALENCE_ADDENDUM_v1_1_FOR_SIGNATURE.md`（`8e2839f9…`）由 v1（`a947e528…`，保留未改）生成，只改了第 5 节最后两条：
  - 「s02 复核」改为 s02 的实际结果：identity 的完整 SHA `e579f47d…`、`identity_passed`、新 manifest 与 s01 相同、两次一致；
  - 「s01 的 workers 判定」改为「两次预跑的 workers 判定均为 inconclusive，workers 4 由 1104 裁定采用」，并附裁定的完整 SHA。
- 其余字节不变，包括标题行仍写「v1（签字版，2026-11-08）」。
- diff 见 `DIFF_ADDENDUM_v1_to_v1_1.diff`（`1f62138a…`）：只有 2 行删除、2 行新增。

### 6. 第二段：等用户签字后的执行清单（本轮不做）

1. 把签好的等价补充以 `FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md` 的名称存入（签的是 v1.1 的内容）。
2. 依次重跑 `make_roots_v3.py`（回填 20 根的 `basis.sha256`）、`make_run_formal_v3.py`、`make_config_diff_v3.py`，生成正式 v3 的启动 stdin。正式 v3 的启动 stdin 由 `run_formal_v3.py` 在本地检查时算出。
3. 用 s02 的预跑文件（identity `e579f47d…`、判定 `f6c521b4…`、config `9b694320…`、job `4273adf9…`，`--prerun-code-sha 2ace5fc2…`）、`--workers-ruling WORKERS4_RULING_BINDING.json` 和新的启动材料运行 `check_launch_vs_prerun.py --out …`，保存输出。
4. 更新门 3 草稿和正式申请 v3 中的 SHA。
5. 交回审查方。

**diff：** `DIFF_CL107_r7_to_r8.diff`（证据目录除外）。

### 7. 补记：诊断口径选定（2026-11-08）

用户为顺序 A 的诊断选定了两项口径：
- **日期分段：D-b。** 把诊断总体中的 vehicle-day 按日期排序，等数量分成三段；同一日期内按 vehicle_day 字符串排序。
- **诊断总体：P-a。** 用 V1_2 §3.3 的开发 matched 总体，与最低门共用同一批预测。
- **不取 D-c 的理由（审查方给出，用户采纳）：** 开发 matched 与 full 的日期全部落在训练日期范围内，按 D-c 分段会有一段为空。
- **执行时点：** 诊断 2、3 在评估侧方法冻结之后、首次查看 dev 结果时执行。

改动分两次，每次都只动下面列出的文件，以及随之更新的清单：

- **第一次**
  - 改动：`DEVIATION_TRAINING_ORDER_A.md` 第 4 节写入以上选定，SHA 从 `af9d5194…` 变为 `29ee285d…`。
  - diff：`DIFF_DEVIATION_r8b.diff`；清单的 diff 见 `DIFF_LIST_r8b.diff`（清单从 `22a86210…` 变为 `df60926e…`）。
- **第二次**
  - 登记里的理由出处改为「审查方给出，用户采纳」，SHA 变为 `39b042474ea8cb7392ae67a6a7b3e58ddf82bae0474c62b20b9eb38b6d578146`。
  - `GATE3_SIGNOFF_RECORD_v3_DRAFT.md`：偏离清单改为「已选定 D-b + P-a（2026-11-08）」，并在两处引用登记的地方写上登记的 SHA。
  - 本报告补记本节。
  - diff：`DIFF_CL107_r8_DbPa.diff`。

## R7（2026-11-08，预跑后的三件事；C 部分停下）

**开工前核对：**
- PROMPT `PROMPT_CL107r7_after_prerun_local.md`：`a68f4eee…`，一致
- 清单 `FINAL_SHA_CL107.txt`：`6ec02f8e…`，一致
- `STATUS_READ_01_REPORT_PRERUN.md`：`c3df356b…`，一致
- 改动前已整目录备份

本轮只做本地工作，没有连服务器。rev10、`cl104_repack\`、`cl98_server_test_d0_tools\`、s01 的部署目录和证据都只读，没有改动。

### A. PSS 计数规则与第二次预跑 s02

**`job_prerun.py`：**
- 第 525 行新增 `MIN_SAMPLES = 3`。
- `_PssSampler` 的 docstring（第 537 行起）写明新规则和改动原因。
- `record()`：删掉按区间长度推算的门槛 `max(3, floor((t1−t0)/interval) − 1)`，只保留 `in_interval ≥ 3`（第 607–608 行）。
- 输出字段 `expected_min_samples` 改名为 `min_samples`，固定为 3（第 620 行）。
- `workers_verdict` 的 docstring 同步（第 183 行）。
- 其余判定条件没有改：首次采样在 t0 + 2×间隔 之内、末次采样在 t1 − 2×间隔 之后、最大间隔 ≤ 3×间隔、late 不计入、`incomplete == 0`、没有异常、`alive_at_stop`、`t_start_sampler ≤ t0`。
- 新的启动锁 `take_start_lock`（第 293 行起，第 314 行调用）：在写入域中以 O_EXCL 创建 `prerun.lock.<lock_tag>`；文件已存在就以 `stopped_locked` 结束。对共享的 repack 进程锁仍照旧加 flock。第 8 行的「只写」清单也补上了这个锁文件。

**runner：**
- `run_prerun_start.py` 现在只启动 s02：批准行 `批准 CL107：重排后预跑作业 s02 脱离启动`，gate 名 `prerun_s02`，部署目录 `P/code/task_CL107_prerun_s02`，写入域 `P/runtime/task_CL107_prerun_s02`，`lock_tag` 为 `s02`，写入 job.json。s01 的用过的值保留在 `S01_USED`，只作记录。远端脚本 `REMOTE_SRC` 没有改。
- `run_prerun_status.py` 改为两个阶段：s01 原样保留（批准行和 stdin `05b3ba9f…` 都不变，重算核对过）；s02 用新的批准行 `批准 CL107：重排后预跑作业 s02 状态读取` 和新的 gate 名 `prerun_status_s02`。
- `set_prerun_sha.py` 改为写入 s02 的两项 SHA。

**s02 的 stdin（由 `set_prerun_sha.py` 生成）：**
- 启动：`f1dfb6014659a731682e04ac27caf5f65e24140fa05775eb51ca71ce869c33ab`
- 状态读取：`5ef16c6832233e8622749d4faff4f0b5f838ae469c67df8535ce1867d193b43f`

**规则文本：** 已同步到 `job_prerun.py` 的 docstring、`PRERUN_REQUEST_DRAFT.md`（开头新增 r7 段落、第 2 节的 stdin 表、第 3 节第 2 步和 PSS 规则）以及申请 v3（第 100、115 行）。

**测试**（WSL，`test_results/WSL_TESTS_CL107_r7.txt`）：`Ran 35 tests in 1.756s` / `OK`，即原有 32 项加新增 3 项。

新增 3 项，`TestPssR7`，第 349 行起：
- s01 workers 2 的真实参数（123 次、最大间隔 1.031 s、首末端点同 read_01）→ 判为 valid；
- 最大间隔 3.5 s → invalid；
- 区间内只有 2 次 → invalid。

**按新规则改写的原有断言**（判定结果都没变，仍是 invalid / inconclusive）：

| 测试 | 行号 | 原断言 | 新断言 | 改动原因 |
|---|---|---|---|---|
| `test_too_few_samples_inconclusive` | 第 299–301 行 | `in_interval < expected_min_samples` | 判为 invalid，且原因是「last counted sample」 | 字段已删；新规则下这个用例由末次采样的端点条件拦下：采样在 t1 前 9.9 s 就停了 |
| `test_review_counterexample_ninth_completes_in_join` | 第 321–323 行 | 元组 `(9, 8, 1, 9)` | 元组 `(9, 8, 1, 3)`，并断言原因是「last counted sample」 | 复审反例现在由端点条件拦下：末个计入的采样在 t1 前 2.95 s 结束 |
| 缺口用例、首次过晚用例 | 第 329、337 行 | 引用 `expected_min_samples` | 引用 `min_samples` | 只是字段改名 |

### B. 冻结等价补充签字版

新文件 `FREEZE_EQUIVALENCE_ADDENDUM_v1_FOR_SIGNATURE.md`，SHA `a947e5288e3034f860dc3e40f7db8f687a211c8e3caa69bcd8d6644c4a51a64a`：
- 按复审 v7 R6，把开头和 §6 统一成一份正式文本：签字后生效，在内容等价范围内接收；不改原冻结记录；不授权训练。
- §5 写入了第 ③ 环，依据是 s01 的身份结果，写明了范围限定，并规定 s02 两次结果不同就停下。
- 附录 A 逐字收录 `EQUIVALENCE_TABLE.md`（`b5961616…`），生成脚本核对过附录与原文件逐字节相同；正文同时写明 JSON 的 SHA（`2e57cd44…`）。
- 签字栏为签字人、日期时间、签字原文三项，都留空。
- 草稿 v0 没有改动，与备份逐字节相同。

**签字后的步骤（本轮不回填）：**
1. 签字版以 `FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md` 的文件名放进本目录。
2. 依次重跑 `make_roots_v3.py`（脚本会读取签字版的 SHA，回填到 20 根的 `basis.sha256`）、`make_run_formal_v3.py`、`make_config_diff_v3.py`。
3. 再重跑 `set_prerun_sha.py`。根表变了，s02 的启动 stdin 也会跟着变；如果那时 s02 还没启动，就要用新的 stdin。

### C. 评估侧登记绑定 V1_2 —— **停下（C.4）**

**核对：** V1_2 的 SHA 为 `9e69eb484969e2f9bf224880da41befdcbb4d35f8c71eeacc8a0110b504c9583`，与给定值一致；它也列在同目录 `FROZEN_SHA256SUMS_V1_2.txt` 的第 1 行。

**冲突：** 在 `A_all` 的动作定义上，v0.70 与 V1_2 不一致。

| 来源 | 位置 | 原文 |
|---|---|---|
| V1_2 | §4.2 第 171 行 | 「动作`(o,i)`：在`o`的原始张量槽位原位换入`i`，其余agent槽位、ego与地图原始内容不变……若需重新排序或改变其他物理输入才能运行，停止做接口修订，不能仍声称原位swap。」 |
| v0.70（`cl70_stage2_protocol/STAGE2_PROTOCOL_OF_RECORD_v0_70_DRAFT.md`，`63919e86…`） | §3 第 32–33 行 | 「删除 D(o)：从 S0 去掉 o，保持其余对象的原生相对顺序，压紧，尾部补齐……替换 R(o,i)：先 D(o)，再把 i 放入最后一个占用槽」 |

- v0.70 自己在第 12 节第 3 项把这一点列为「相对已批准登记的修订项（须单独登记）」。
- `RESEARCH_CLAIM_FRAMEWORK_v1.md` 第 3 节第 47–50 行也按 v0.70 的写法记为已裁定（10/24 12:17）。

PROMPT C.1 要求 (a) 的 `L_w` 和 `H_w`「用同一个 `A_all`」，而这两份文件对 `A_all` 里的单个动作定义不同：一个是原位换入，一个是删除压紧后补到末位。所以按 C.4 停下，没有生成 `EVAL_SIDE_REGISTRATION_ADDENDUM_v1_DRAFT.md`，评估侧草稿 v0 也没有改动。

**供裁定时参考的其他事实：**
- PROMPT 说结构零和 NA 规则在 V1_2 §5.1「第 211 行」；实际在第 210 行，第 211 行是空行。
- §5.1 第 204–207 行（J、D_w、H_w）、第 175 行（exact oracle 的命名限制）、§5.3（第 225–229 行）、第 237–243 行（5 折、`SHA256("selector-fold-v1|"+vehicle_day)`、折隔离），都已逐行核对，内容与 PROMPT 所述一致。
- 「修订稿 V0_1 §2 的模型集合」没有找到唯一对应的文件。`RESEARCH_CLAIM_FRAMEWORK_v1.md` 第 79 行引用的是 `HEADROOM_ORDINAL_VALIDITY_MINIMAL_AMENDMENT_V0_1`（未冻结），组合为 {WF, AutoBot} × {signed-response, H_cv, G_direct}。这一项在裁定后需要确认具体所指。

### 交回

- diff：`DIFF_CL107_r6_to_r7.diff`。证据目录不在 diff 内，但已列入新清单。
- 第 ③ 环的原文见补充 v1 第 5 节。

## R6（2026-11-08，按定向复审 v7 修正预跑和启动核对）

**SHA 核对：**
- PROMPT `PROMPT_CL107r6_review7_fixes_local.md`：`3f61dc03…`，一致
- 复审 `cl108_cross_review/cross_review_07/response.md`：`77a30ecd…`，一致
- 改动前的清单是 `76f06f22…`，已整目录备份；本目录所有文件都与该清单一致

本轮只做本地工作，没有连服务器。rev10、`cl104_repack\`、`cl98_server_test_d0_tools\` 都只读，没有改动。另外核对过以下两个文件与备份逐字节相同：
- 评估侧登记草稿 `EVAL_SIDE_REGISTRATION_ADDENDUM_v0_DRAFT.md`，本轮未碰；
- `run_formal_v3.py`，其检查逻辑没有改。

没有碰到停止条件。

### 按 v7 条目逐条说明

| v7 条目 | 文件与行号 | 改动 |
|---|---|---|
| **P3 残留（R2，BLOCKER）** | `job_prerun.py` 512 起（`_PssSampler`） | docstring 写明有效性规则；每次采样记下 `time.monotonic()` 的开始和结束（552 行）；`start()` 记下 `t_start_sampler`（563 行） |
| | `job_prerun.py` 573 起（`record(t0, t1)`） | 有效计数只算结束时刻 ≤ t1 的完整采样，`join()` 期间才完成的计入 `late`；同时检查 `expected_min_samples = max(3, floor((t1−t0)/间隔) − 1)`、首个采样在 `t0 + 2×间隔` 内开始、末个采样在 `t1 − 2×间隔` 之后结束、开始时刻之间的最大间隔 ≤ `3×间隔`、`t_start_sampler ≤ t0`；输出 `invalid_reasons` |
| | `job_prerun.py` 482、490 | `t0` 取 `just_before` 返回前一刻（`loader_pass` 紧接着开始计时），`t1 = t0 + wall_s` |
| | `job_prerun.py` 179 起（`workers_verdict`） | docstring 更新；第 197 行输出无效原因 |
| | 规则文本 | 同时写进 `PRERUN_REQUEST_DRAFT.md` 第 71 行起和申请 v3 第 100 行 |
| **C1 残留（R3，MAJOR）** | `job_prerun.py` 135–176 | `IN_ORDER_SINCE`（附依据）、`torch_version_tuple`、`loader_order_problems`、`final_identity_state` |
| | `job_prerun.py` 379 | 序列比较通过后，只有 loader 条件全部满足才写 `identity_passed`，否则写 `loader_order_unverified` |
| | `job_prerun.py` 447 起 | `loader_record` 增加 `worker_init_fn`；第 22 行的终态列表加入 `loader_order_unverified` |
| | 规则文本 | `PRERUN_REQUEST_DRAFT.md` 第 57 行起；申请 v3 第 107 行 |
| **P2 残留与冻结标记（R4，MAJOR + MINOR）** | `job_prerun.py` 37、288 起、295、320、333、384、499、615 | 新增 `provenance()`；主进程生成 `run_id` 并传给子进程；`identity.json` 带 `job_sha256` / `config_sha256` / `prerun_code_sha256` / `run_id`；主进程核对子进程写出的这几项；判定文件带同样几项，外加 `identity_sha256` |
| | `check_launch_vs_prerun.py` 9、23 | docstring 与用法说明 |
| | `check_launch_vs_prerun.py` 71 起 | 新增 `provenance_problems`：判定、identity、config、job 四者的 SHA 互相一致；`run_id` 一致；`prerun_code_sha256` 和 `job.json` 绑定的 `job_prerun.py` 都等于传入的 `--prerun-code-sha`（129 行） |
| | `check_launch_vs_prerun.py` 88–99 | 启动侧两项冻结字段**无条件**要求为 `MADE_AT_START_FROM_THE_FILE_LISTS` |
| | 规则文本 | 申请 v3 (d) 节第 121、125、129 行；`PRERUN_REQUEST_DRAFT.md` 第 63 行起 |
| **P1 措辞（MINOR）** | `job_prerun.py` 429 | 构建说明改为：在已审的应用层构造器中没有发现 NumPy 随机调用；第三方构造器内部没有完全审计；预跑省略了模型构建 |
| | `PRERUN_REQUEST_DRAFT.md` 第 128 行 | 原来的「只消耗 torch 的随机数」改为同样的表述 |
| | `SOURCE_AUDIT_C1_P1.md` 第 48、52、64、67 行 | 「就说明」「说明差异来自」改为「需要进一步诊断」；补注前序路径上还有 `apply_gpu_allocator_limit`（`train_entry.py:667`；依第 370–372 行，在 `null` 时直接返回）；补写「随机数被消耗不保证排列不同」以及预跑通过的限定 |

### 依据和局限

- **`in_order` 的版本门槛 2.6：** 依据是 PyTorch 2.6 发布说明，本地无法离线核实。本地 torch 2.8.0 的 `dataloader.py:261` 已有这个参数；服务器上是 2.11，属性应当存在，所以 `None` 分支在本次运行中不应触发。
- **两个时钟：** `t1 = t0 + wall_s` 中，`t0` 用 `time.monotonic()`，`wall_s` 用 `perf_counter` 测得。在 Linux 上两者都是 `CLOCK_MONOTONIC`。区间起点比 `loader_pass` 的真实起点早一条语句。

### stdin、测试、diff

- **新的预跑启动 stdin：** `dfa3513433885015e1a1e8af14d1583cc476d976e43ddedc037df7999ead72b1`。`job_prerun.py` 改为 `52ff2d8c…`，所以 stdin 随之改变，`19ccb000…` 作废。状态读取 stdin 不变，仍是 `05b3ba9f…`。
- **测试（WSL）：** `Ran 32 tests in 1.983s` / `OK`，原文在 `test_results/WSL_TESTS_CL107_r6.txt`。
  - 原有 24 项全部重跑。其中 P3 的两项「两次都有效」用例原先依赖真实线程计时，改为确定的时间线，以免受调度抖动影响；断言没有变。P4 的用例补上了来源字段。
  - 新增 8 项：P3 覆盖 4 项（复审反例、缺口过大、首次采样过晚、正常覆盖与原规则一致）；C1 2 项（`in_order=False`、sampler 类名不符）；P2 2 项（判定来自另一次预跑、启动侧冻结字段不是标记）。
- **diff：** `DIFF_CL107_r5_to_r6.diff`。

## R5 续（2026-11-08，停止条件 3(i) 已放行，完成第 4–6 条）

**用户的放行：** 「Accept, continue 4–6」。理由是：模型构建早于打乱，只会让预跑误判失败（`identity_mismatch`），不会误判通过；正式 v3 与旧运行走同一条 rev10 路径，模型构建对 NumPy 状态的影响两边相同。这条推理已补写在 `SOURCE_AUDIT_C1_P1.md` (i) 末尾，并注明：预跑已记录 `numpy_state_before_build`，出现 mismatch 时与旧运行 `run_events.jsonl` 中 `shuffle_trace` 事件的同名值对比。

本轮只做本地工作，没有连服务器；`cl104_repack\` 和 `cl98_server_test_d0_tools\` 没有改动。

### 复审各条处理情况（本表取代下方 R5 节中的同名表）

| 条目 | 处理 | 文件与行号 |
|---|---|---|
| P3（BLOCKER） | 已改 | `job_prerun.py`：30（`import math`）、134 起（verdict 的 docstring 和 PSS 门，151）、424（`record(wall_s)` 的调用）、443 起（`_PssSampler`：475–481 捕获异常；487–488 `alive_at_stop`；493–499 `error`、`expected_min_samples`、`valid`）。规则同时写入 `PRERUN_REQUEST_DRAFT.md` 第 62–71 行和申请 v3 第 100 行 |
| E3 | 已改 | `make_addendum.py`：28–29、169 起（`shared_order_only`）、228–239 和 255（`evidence_valid`）、283 和 287（表头）、326、335（`evidence_complete`）、355（`--order-only-sha`） |
| C1 | 已改（只记录） | `job_prerun.py`：363、373 起（`loader_record`）；申请 v3 第 107 行说明其范围；静态审计见 `SOURCE_AUDIT_C1_P1.md` (ii)(iii) |
| P1(1) | 已审计，用户已放行 | `SOURCE_AUDIT_C1_P1.md` (i)，含放行推理和 mismatch 时的对照方法 |
| P1(2) | 已改 | 申请 v3 第 106 行；`PRERUN_REQUEST_DRAFT.md` 第 81 行：预跑只证明数据集索引序列的身份，不重新哈希 H5，文件字节由正式入口的 `check_read_binding` 核对 |
| P2 | 已新增 | `check_launch_vs_prerun.py`（新文件）：`ALLOWED_*` 在 28–29 行，`check()` 在 66 行，`main()` 在 99 行；申请 v3 新增 (d) 节（第 117 行起），写成启动前必做步骤，输出附在批准材料里。`run_formal_v3.py` 的检查逻辑没有改 |
| E1 | 已改 | 补充第 16、18 行：`h5_path` 为绝对路径并解析到对应的新 `0.h5`，其他字段不变；verify 核对的是解析后的目标，不核对字面写法 |
| E2 | 已改 | 补充第 14 行：比较的是逻辑值字节（变长字符串比较带长度前缀的元素内容），不是 HDF5 原始存储字节 |
| A1 | 已改 | 补充 §6 签字段落草稿（第 82 行起）：签字只在「内容等价」范围内接收所列新文件；保留原接收条件（0001、0008 为残余接收）；不证明第 ③ 环，也不授权训练 |
| P4 | 已改 | `PRERUN_REQUEST_DRAFT.md` 第 79 行：「不修改旧运行目录、不加载其 checkpoint，只读取已绑定的旧 manifest」 |
| V1 | 已收录 | `EVAL_SIDE_REGISTRATION_ADDENDUM_v0_DRAFT.md` (a)：原样收录 Minimal wording，以及「observed over the evaluated action set」的说明 |
| V2 | 已写明 | 同一文件 (b)：「不加入（用户裁定，理由见复审 V2）」 |
| V3 | 已收录 | 同一文件 (c)：原样收录 Minimal wording，并附「vehicle-day 分组不能消除共享车辆/日期依赖」的限定 |

`EVAL_SIDE_REGISTRATION_ADDENDUM_v0_DRAFT.md` 的文件头按你的更新写为「依据该裁定；措辞待定稿后写定 SHA，须在正式训练启动前冻结」，并引用 `plan_2026-10-31_first_training/RULINGS_2026-11-08_0030_eval_side.md`（`bba0e635…`）。文中没有写成「已登记」。4 段英文引文都逐段对照过，与复审原文的文字完全一致（规范化空白后比较）。

### stdin、测试、diff

- **预跑启动 stdin：** `19ccb000d106574ea36c96ccb05bae7b69ddc17aa04c0077f33147155e957ca6`，重跑 `set_prerun_sha.py` 确认没有变化，因为本节没有改 `job_prerun.py` 和根表。状态读取 stdin 仍是 `05b3ba9f…`。
- **测试（WSL）：** 原文在 `test_results/WSL_TESTS_CL107_r5b.txt`：`Ran 24 tests in 4.269s` / `OK`。其中 P3 5 项、E3 2 项、P4 4 项（PROMPT 列了四条，全部写了），原有第 1–4 项 13 项。
- **`check_launch_vs_prerun.py` 的覆盖：** 只在测试 fixture 上跑过。真实的预跑结果文件要等预跑之后才有。
- **diff：** `DIFF_CL107_r4_to_r5.diff` 已重新生成，覆盖 r5 整轮。

## R5（2026-11-08，按跨家族复审 v6 修正；在第 3 条 (i) 停下）

**SHA 核对：**
- PROMPT `PROMPT_CL107r5_review_fixes_local.md`：`5e0de902…`，一致
- 复审原文 `cl108_cross_review/cross_review_06/response.md`：`1360a2c7…`，一致
- 用户裁定 `plan_2026-10-31_first_training/RULINGS_2026-11-08_0030_eval_side.md`：`bba0e635…`，一致
- 改动前的清单是 `24c972b6…`，已整目录备份；本目录所有文件都与该清单一致

本轮只做本地工作，没有连服务器；`cl104_repack\` 和 `cl98_server_test_d0_tools\` 没有改动。

**停止原因：** 第 3 条 (i) 的静态审计发现，`train_entry.py:673` 的模型构建（`rt.build_model(cfg)`）早于第 674 行的 `build_data`，而后者内部 `base_dataset.py:528` 的 `np.random.shuffle` 才是数据集打乱。这正是 PROMPT 文末列出的停止条件。所以第 1–3 条已完成，第 4 条（`check_launch_vs_prerun.py`）、第 5 条（措辞）和第 6 条（评估侧登记草稿，包括你本次更新的内容）都没有做，P4 脚本的三项测试也没有写。详见 `SOURCE_AUDIT_C1_P1.md`：静态阅读没有在 `AutoBotEgo` / `BaseModel` 的构造器里找到 NumPy 随机调用；Lightning 和 `nn.Module` 的内部无法判断；预跑省略模型构建，最坏结果是 `identity_mismatch`，不会误判通过。

### 复审各条处理情况

| 条目 | 处理 | 文件与行号 |
|---|---|---|
| P3（BLOCKER） | 已改 | `job_prerun.py`：`import math`（30）；`_PssSampler` 的 docstring（443 起）；`loop` 捕获任何异常，记下文本并停止（475–481）；`stop` 先记 `alive_at_stop`（487–488）；`record(wall_s)` 新增 `error`、`expected_min_samples = max(3, floor(wall_s/interval) − 1)`、`valid`（493–499）；调用处传入 `run['wall_s']`（424）；`workers_verdict` 的 docstring 和 PSS 有效性门，任一次 `valid` 不为真就判 `inconclusive` 并写原因（134 起，第 151 行）。`PRERUN_REQUEST_DRAFT.md` 第 62–71 行写入了同一规则 |
| E3 | 已改 | `make_addendum.py`：`ORDER_ONLY_SHA` / `ORDER_ONLY_ROWS`（28–29）；`shared_order_only()` 只核一次：取最近证据目录中的 `job/order_only.jsonl`，要求 SHA、`passed`、705,832 行三方相等、0 处不一致（169 起）；逐根 `evidence_valid`：summary 和 verdict 都要 `passed is True`、`problem_count == 0`、verdict 的 root 和 mode 对得上、done 中的 order-only 副本 SHA 等于共享结果，否则停下（228–239，255）；`v3_freezable` 改名为 `evidence_complete`，并说明含义（335 起）；表头标「一次共享结果的副本」（283、287）；新增 `--order-only-sha` 参数（355）。附带说明：0007 的副本来自 pilot 自己的预检，与 rest 预检输出字节相同（`5aa2b4b5…`），这一点已写进 note |
| C1 | 只加记录 | `job_prerun.py`：`loader_record()`（373 起，在 363 行调用），按 `train_entry.py:687–693` 构建 loader 但不迭代，记录 `train_shuffle`、sampler 和 batch_sampler 类名、`in_order`、torch 版本、dataset 与包装层的 `__mro__`、collate 的限定名，不作判定。静态审计 (ii)(iii) 见 `SOURCE_AUDIT_C1_P1.md` |
| P1(1) | 审计后**停下** | `SOURCE_AUDIT_C1_P1.md` (i)：模型构建早于打乱，触发停止条件，等裁定 |
| P1(2) | 未做 | 属于第 5 条措辞，因停止未做 |
| P2 | 未做 | 第 4 条，因停止未做 |
| E1、E2、A1、P4 | 未做 | 第 5 条，因停止未做 |
| V1、V2、V3 | 未做 | 第 6 条（`EVAL_SIDE_REGISTRATION_ADDENDUM_v0_DRAFT.md`），因停止未做。你的更新（00:30 裁定 `bba0e635…`：(a) 加、(b) 不加、(c) 加；文件头写法；V1、V3 原样收录 Minimal wording，(b) 写「不加入（用户裁定，理由见复审 V2）」）已记下，裁定解除停止后照做 |

### 随之重新生成的文件

| 文件 | 新值 | 说明 |
|---|---|---|
| `EQUIVALENCE_TABLE.json` | `2e57cd44…` | 新增 `evidence_complete`、`shared_order_only`、逐根 `evidence_valid`；20 根的数据值不变 |
| `EQUIVALENCE_TABLE.md` | `b5961616…` | |
| `T8_ROOTS_V3.json` | `2167f64a…` | 只有等价表 SHA 变化 |
| `run_formal_v3.py` | `ac7a8296…` | 只有 `ROOTS_SHA` 一行变化 |
| `FORMAL_CONFIG_v3_DRAFT.json` | `b0822be1…`，未变 | |
| 配置 diff | 96 处，`outside_allowed=[]` | |
| 补充、申请、预跑三份草稿 | | 只同步了 SHA |

### stdin

- **新的预跑启动 stdin：** `19ccb000d106574ea36c96ccb05bae7b69ddc17aa04c0077f33147155e957ca6`。`job_prerun.py` 和根表都变了，所以 stdin 随之改变；上一轮的 `ee70489a…` 作废。
- **状态读取 stdin：** 不变，`05b3ba9f…`。
- 停止条件裁定之前，这个启动 stdin 不应申请。

### 测试（WSL）

原文在 `test_results/WSL_TESTS_CL107_r5.txt`：`Ran 20 tests in 4.824s` / `OK`。其中：
- P3 新增 5 项；
- E3 新增 2 项；
- 原有第 1–4 项共 13 项。第 4 项的辅助函数改为默认带 `valid: True` 的 PSS 记录；第 1 项的 fixture 增加了共享 order-only 文件。

### diff

`DIFF_CL107_r4_to_r5.diff`。

## R4（2026-11-07，用 rest read_05 补齐 0016–0020，写入终态和顺序证据）

本轮只在本地做，没有连服务器。

- **证据核对：** 证据是 `cl104_repack/evidence/repack_status_rest/read_05/attempt_01`，SSH 退出码 0，读取时刻 23:35 CST。以下文件都按 `FILE_NAME_MAP.json` 定位，逐个核了 SHA 和大小，全部一致：
  - `files/8cc2dfc81e8c4c5d_rows.jsonl`：`4a960c391fa0ae16c02b464c80974c6583bf1aa52f2ef194f9050ae7464a152d`
  - `files/ee974d2665995e3d_terminal.json`：`28cf6e1207a0d6c1c7da2f4484a41e31ce117b00b821061887b7cad99751c99a`，`state=completed_verified`，`t_unix` 换算为 2026-11-07 21:14:59 CST
  - `order_only.jsonl`：`5aa2b4b5…`
- **依次重跑：** `make_addendum.py`（代码未改，`74648398…`）→ `make_roots_v3.py` → `make_run_formal_v3.py` → `make_config_diff_v3.py`。结果：
  - 证据目录 8 个，20 根全部已填，0 根待填；
  - `EQUIVALENCE_TABLE.json`：`473776f77c8e4c72eb799fd37721074392918e8c27e1a617518722b28cdcc3f0`
  - `EQUIVALENCE_TABLE.md`：`526738ecb0cfec7c3d328faa522befb0ff53b2a5098844e2a996a04494f4f6a6`
  - `T8_ROOTS_V3.json`：`8aca303bca76093ddeffdb66c12d803067619b3658ea69fc2ff298db549e78f5`
  - `run_formal_v3.py`：只有 `ROOTS_SHA` 一行变化，`4470f855…`
  - `FORMAL_CONFIG_v3_DRAFT.json`：`b0822be1…`
  - 配置 diff 仍是 96 处，`outside_allowed=[]`，v2 仍可复现
- **0016–0020 五行：** 都是 verify passed、0 个 problem，同输入 order-only 为 true，关闭前后用量相同。

  | 根 | h_count | 旧 → 新 0.h5 SHA | 旧 → 新 file_list SHA | verify / problems | order-only | small drift count / max / p99 / median (MiB) | u_before = u_after | committed 字节 | artifact_id / token | done 引自 |
  |---|---|---|---|---|---|---|---|---|---|---|
  | 0016 | 31464 | `2a1ab746…` → `02c09b2e25da64245d96eab7bfa387d603f68eaac1b8a132a9aeb73d8696ed1e` | `3e9a3d41…` → `fb3b35ec70152f04c5f788bd80dc499f189f32f7df27f2556a227450f93d0994` | True / 0 | True | 471960 / 18.21 / 1.300 / 1.5e-05 | 21441007616 | 21455101952 | `5dde4ce7…` / `8ced0c5c…` | read_04 |
  | 0017 | 42567 | `28bcd6ca…` → `c1e0face8077923c48224837bb296814995972c146982162697b4a8d49ee7b13` | `e2b60303…` → `1f6a3cc55cc42d793e8a005dee031218e55be9f40828793e7ab033fb8e922d7c` | True / 0 | True | 638505 / 34.31 / 1.300 / 1.5e-05 | 29008015360 | 29031796736 | `fca064ec…` / `39fce0e7…` | read_04 |
  | 0018 | 37754 | `94e1e48c…` → `6acac6ebb6f2f074061377ef2f1e6f3a0c997691175c3bc5161e5cea8ccf91c0` | `cd1b1f96…` → `548fca47956d9928bc50a577283b7c344d63e2cc38a75a164d53aa1aaa981469` | True / 0 | True | 566310 / 10.48 / 1.300 / 1.5e-05 | 25728450560 | 25748590592 | `c7526d06…` / `b9d20b25…` | read_04 |
  | 0019 | 37185 | `fbc77d8e…` → `98df8edd1a43e3cfe919f1b1ff599f207b08df391837d8fc302cc4071fde3f50` | `c73c499a…` → `d02532ea5f0c4fbdf45e2a4845e33104969cce2a491be0c42be841c3a838abe8` | True / 0 | True | 557775 / 40.63 / 1.300 / 1.5e-05 | 25340723200 | 25360031744 | `6f6f3907…` / `1476bcba…` | read_05 |
  | 0020 | 31456 | `7d5f4be2…` → `4096423baba3aba4e338bbefae07299171f00deeb6347f798a4303dada5ef544` | `9f641440…` → `03699ef4a8c53f7d2fd4575208d2347600cd6a54707f1f08e2c7f3b5252c0f52` | True / 0 | True | 471840 / 16.25 / 1.300 / 1.5e-05 | 21435568128 | 21454852096 | `e7b74c46…` / `6d877bfd…` | read_05 |

  0016–0018 的 done 记录引自 read_04。read_05 里也有这几份，脚本会核对两份的 SHA，不同就停下；这里相同，脚本按规则取最先读到的那份。
- **补充草稿 §5：** 改写为剩余阶段终态（路径、SHA、服务器时间），以及按三环如实写出的顺序证据：
  - ① 预检 `--order-only`：2026-11-06 23:14:22 CST，`order_only.jsonl` `5aa2b4b5…`，只读原始 `file_list`，重放 705,832 行，0 处不一致。20 根的 `order_only_same_inputs` 都是这一次结果的副本，`output_sha256` 相同。
  - ② 各根 `verify --root`：核对新 `file_list` 的键与键顺序和原来相同（`verify_repack.py` 第 160–161 行）。
  - ③ 正式读取路径上的序列身份：待预跑。

  草稿里没有写「重排后全量顺序核对」这几个字。§4 改为 20 根已填，删去了待填表。
- **占位：** 只剩 20 根 `basis` 的签字版 SHA（`__CL107_PENDING_USER_SIGNATURE__`）。`FORMAL_CONFIG_v3_DRAFT.json` 中的两项冻结 SHA 写的是标记 `MADE_AT_START_FROM_THE_FILE_LISTS`，这是启动时按 a4 规则生成的字段，v2 申请也没有预先填写，所以不算占位，但这里注明。v3 本地检查只剩 20 项，全部是「the acceptance basis is not bound」。
- **`set_prerun_sha.py`：** 照跑，生成成功。
  - 预跑启动 stdin：`ee70489a9b3f01a1c2030b5baa15ab8053d0ff41b7ca71b98ce99a6a6357d79d`
  - 预跑状态 stdin：不变，`05b3ba9f…`
  - 正式 v3 的 stdin 仍为 `PENDING`，因为补充还没签字。
  - `run_prerun_start.py` 改了一行注释，不在 stdin 内；改完重跑，SHA 不变。
- **其他草稿：** 申请 v3 草稿和预跑草稿中的根数、SHA、stdin 和前置条件说明都已同步。
- **测试**（第 1、2 项，WSL）：`Ran 6 tests in 1.127s` / `OK`，原文在 `test_results/WSL_TESTS_CL107_r4.txt`。
- **diff：** `DIFF_CL107_r3_to_r4.diff`。

## R3（2026-11-07，用 rest read_03 补齐 0013–0015）

本轮只在本地做，没有连服务器。

- **证据核对：** 证据是 `cl104_repack/evidence/repack_status_rest/read_03/attempt_01`，服务器时间 2026-11-07 14:11 CST，SSH 退出码 0。`files/8cc2dfc81e8c4c5d_rows.jsonl` 的 SHA 是 `887e3ea833f9bc8c7360080cba3f05bfa649ca2774bd1c29119c8cd5666d4710`，与给定值相同。脚本按 `FILE_NAME_MAP.json` 定位文件，逐个核 SHA 和大小，全部一致。
- **重跑结果：** `make_addendum.py`（`74648398…`，本轮没有改代码）读了 6 个证据目录，填了 15 根，待填 5 根。
- **原依据列：** 上一轮已经加入。本轮核对过：20 根都有原依据；0001 和 0008 带「原为 CLOSED_RESIDUAL 经裁定接收…」的注明。
- **acceptance_state：** 上一轮已改为 COMMITTED，本轮核对过：`T8_ROOTS_V3.json` 中 15 根是 (COMMITTED, COMMITTED)，5 根是（占位, COMMITTED）。
- **0013 的 committed 行引用的是 read_02：** 这一行在 read_02 和 read_03 的 rows.jsonl 中完全相同，脚本已核对过。表引用 read_02，是因为脚本取它最先读到的那份。0014 和 0015 的 committed 行只在 read_03 里。
- **新表的 SHA：**
  - `EQUIVALENCE_TABLE.json`：`f16b069e79881a5adb71941b77e4debfd0c1182e1c94862879067d86586a27a9`
  - `EQUIVALENCE_TABLE.md`：`3ebc100fa7b203f41a0e78c7ee27e035f40dceeb6cc393f847d694eabb63f351`
- **0013–0015 三行：** 三根都是 verify passed、0 个 problem、同输入 order-only passed、关闭前后用量相同，原依据都是 v2 的 BATCH_RECEIPT。

  | 根 | h_count | 旧 → 新 0.h5 SHA | 旧 → 新 file_list SHA | small drift count / max / p99 / median (MiB) | u_before = u_after | committed 字节 | artifact_id / token |
  |---|---|---|---|---|---|---|---|
  | 0013 | 33947 | `fec0a79c…` → `d4b53f92e97ca9a304d2d82ecd7c2883dcd4c97e673342a5990801fe06aa98cd` | `c36c9428…` → `89943762b285cd48e7a5dfa0134b50e4dd90dea38b7a8e33fbff00bfe79443e8` | 509205 / 26.00 / 1.300 / 1.5e-05 | 23132938240 | 23149350912 | `15eb1d56…` / `da1e0d18…` |
  | 0014 | 35426 | `45c39bd1…` → `2c1b30108d1147f225694b7363c6209fced2fefeef72ef328f8a661c481c2a49` | `0e615704…` → `a1c9d83c8df6b8b97ecc50aeebd888036cdb95e56e88a44fc20edb1f0ce50bcb` | 531390 / 19.50 / 1.300 / 1.5e-05 | 24140693504 | 24158142464 | `7d6def9b…` / `708252d3…` |
  | 0015 | 43764 | `d38b6bbf…` → `7a321a9b283d1d908ee2d9758f60c400e95548de994033fe45b017143bd16bbc` | `b9485ff8…` → `6584a9b056fcd985ad0d144d80a092d281612ab43c352bf3a83d5bcd628b44cc` | 656460 / 17.55 / 1.300 / 1.5e-05 | 29823639552 | 29847076864 | `c1868589…` / `451f2327…` |

- **仍待填：**
  - 0016：read_03 中已 committed（token `8ced0c5c…`），但还没有 done 记录和 verify 输出；
  - 0017–0020：证据中没有任何记录。

  read_03 里没有 terminal 行。
- **随之重新生成的文件：**
  - `T8_ROOTS_V3.json`：`ead61056…`
  - `run_formal_v3.py`：只有 `ROOTS_SHA` 一行变化，`94d0ccaa…`
  - `FORMAL_CONFIG_v3_DRAFT.json`：`6e00abba…`
  - `CONFIG_DIFF_v2_TO_v3.json`：仍是 96 处，`outside_allowed=[]`，根表超出允许范围的字段为空，v2 仍可复现
  - 预跑启动 stdin 仍为 `PENDING`，因为还有 5 根待填；状态 stdin 不变，仍是 `05b3ba9f…`
  - 补充草稿 §4、申请 v3 草稿、预跑草稿中的根数和 SHA 都已同步。
- **测试**（第 1、2 项，WSL）：`Ran 6 tests in 1.236s` / `OK`，原文在 `test_results/WSL_TESTS_CL107_r3.txt`。
- **diff：** `DIFF_CL107_r2_to_r3.diff`。

## R2（2026-11-07，配对裁定和「原依据」列）

用户对配对作出裁定，审查方同时更正了上一轮的说法：上一轮要求写 ACCEPTED，是没有核对 v2 约定造成的。按裁定：20 个新根一律写 (ledger COMMITTED, acceptance COMMITTED)；`basis` 仍指向签字版补充；`run_formal_v3.py` 的配对检查不改；`token` 和 `ledger_state` 写证据中的实际值，已确认。本轮只改了下面两处，以及由此引起的 SHA 变化。

1. **配对：**
   - `make_roots_v3.py` 改为写 `acceptance_state='COMMITTED'`，`open_ruling` 字段换成 `pair_ruling`，docstring 同步更新。
   - 依次重新生成：`T8_ROOTS_V3.json`（`16be1e92…` → `ae0cbd29e28e74be4f14475903bb9c42bb9a9ca6061539fd3358dd2d9e65470b`）、`run_formal_v3.py`（只有 `ROOTS_SHA` 一行变化，`1e6025e6…` → `dda42088…`）、`CONFIG_DIFF_v2_TO_v3.json`。
   - `make_config_diff_v3.py`：既然 `token` 和 `ledger_state` 已确认，把它们加入根表允许字段，并更新说明文字。现在 `fields_outside_the_ruled_list=[]`，配置 diff 仍是 96 处，`outside_allowed=[]`。
   - 根表 diff 中，`acceptance_state` 的变化只剩 0001 和 0008 两根（ACCEPTED → COMMITTED）。
   - v3 的本地检查从 57 项降到 45 项：12 项配对问题消失；剩下的是 `basis` 未签字 20 项，加上 8 根占位引起的 25 项。
   - 预跑状态 stdin 不变，仍是 `05b3ba9f…`；预跑启动仍为 `PENDING`。
2. **「原依据」列：**
   - `make_addendum.py` 新增读取 v2 根表 `T8_ROOTS_FINAL.json`（按 SHA `8b6c1a8a` 核对；可用 `--roots-table` / `--roots-sha` 指定）。每根写入 `original_basis`，即 v2 中该根 basis 的路径和 SHA，待填的根也写。
   - 18 根是 BATCH_RECEIPT（17 根）或 D_PARENT_RECEIPT（0006）；0001 和 0008 是 `ACCEPTANCE_*.json`。
   - 凡是 v2 中为 (CLOSED_RESIDUAL, ACCEPTED) 的根，即 0001 和 0008，另加注明：「原为 CLOSED_RESIDUAL 经裁定接收，重排只改物理布局，不改变内容与接收条件」。
   - 重新生成：`EQUIVALENCE_TABLE.json` 为 `1b1f74f0…`，`.md` 为 `dc12ca56…`，加了第 14 列。
   - 补充草稿 §4 加了 20 行原依据表，并更新了表和脚本的 SHA。
   - 正式申请 v3 草稿中，a3 和 (c) 节的配对说明同步改写。
3. **测试**（WSL，原文见 `test_results/WSL_TESTS_CL107_r2.txt`）：
   - 第 1 项的 fixture 增加了一份 v2 根表，并在原有用例中补了原依据和注明的断言，没有新增用例。
   - 与配对相关的是第 2 项：它的 diff 覆盖 v3 根表和配置。
   - 末尾行：`Ran 6 tests in 1.217s` / `OK`。
   - 另外在本地跑了 `binding_checks`，配对问题为 0；这不在测试清单内。
4. **diff：** `DIFF_CL107_r1_to_r2.diff` 包含本轮改动的 7 个文件：`make_addendum.py`、`make_roots_v3.py`、`make_config_diff_v3.py`、`run_formal_v3.py`、`tests/test_cl107.py`、补充草稿和申请 v3 草稿。`make_config_diff_v3.py` 改动前没有留副本，它的 r1 文本是把本轮两处替换反向还原得到的。新的清单见 `FINAL_SHA_CL107.txt`。

下面第 0–7 节是上一轮的原文。其中凡是与 R2 冲突的地方（`ACCEPTED`、配对待裁定、57 项、`16be1e92`、`1e6025e6`），以 R2 为准。

## 0. 结论

| 段 | 状态 |
|---|---|
| A 等价补充 | 草稿和生成脚本完成。12 根已填，8 根待填；补充文中加了「签字版将作为 basis」一段 |
| B 配置 v3 与申请 v3 | 已生成新根表、`run_formal_v3.py`、v3 配置草稿、`CONFIG_DIFF_v2_TO_v3.json` 和申请 v3 草稿。v2 由原规则逐字节复现。diff 共 96 处，全部在允许范围内。**v3 不可冻结**，原因见第 2 节 |
| C 预跑工具 | 已写作业、启动 runner、状态 runner 和申请草稿。状态 stdin 为 `05b3ba9f…`。启动 stdin 在 8 根补齐之前做不出 |
| 测试（WSL） | 第 1–4 项共 13 个用例，全部 OK；第 5 项 33/33 OK、18/18 OK |

## 1. B 段做了什么（只在裁定允许的范围内改动）

1. **`T8_ROOTS_V3.json`**（`16be1e92…`），由 `make_roots_v3.py` 从旧表和等价表生成。
   - 每根写入：新 `h5_dir`、新 `train_data_path`、新 `artifact_sha256`（新 `0.h5`）、新 `file_list_sha256`；`acceptance_state` 写 `ACCEPTED`。
   - `basis` 写 `{P/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md, __CL107_PENDING_USER_SIGNATURE__}`。
   - 8 根待填的根，上述字段都是 `__CL107_PENDING_ROOT_EVIDENCE__`。
   - 每根的 v2 原值原样保留在 `v2` 下。
   - 等签字版放进本目录后，重跑脚本就会自动换上实际 SHA。
2. **`run_formal_v3.py`**（`1e6025e6…`），由 `make_run_formal_v3.py` 对 v2 的 `run_formal.py`（`e99be98b`，只读）做 11 处固定的文本替换得到。每处必须恰好命中一次，diff 见 `DIFF_run_formal_v2_to_v3.diff`。逐处列出：

   | # | 改动 | 依据 |
   |---|---|---|
   | 1 | docstring | 说明 |
   | 2 | `sys.path` 改为 `cl98_server_test_d0_tools` | 文件位置不同 |
   | 3 | `APPROVAL_LINE` 改为 `批准 CL107：正式运行 v3 等卡脱离启动` | 运行身份；v2 的批准行不能启动 v3 |
   | 4 | `EXPECTED_STDIN_SHA` 改为 `'PENDING'` | 派生 SHA |
   | 5 | `DECISIONS.load_num_workers` 由 2 改为 4 | B.1 |
   | 6 | `ROOTS_REL` / `ROOTS_SHA` 改为 v3 根表 | B.2 a |
   | 7 | `PATHS.deploy_dir` / `write_domain` 改为 `task_CL107_formal_v3` | 输出路径 |
   | 8 | `EXP_NAME` 改为 `cl107-formal-v3-s20261006`，`RUN_ID` 改为 `formal-s20261006-v3` | 裁定 |
   | 9 | `make_payload` 的 static 中加入签字版补充，部署到 `frozen/`，权限 `0444` | B.2 a：只读部署，路径和 SHA 受绑定 |
   | 10 | 新增 `signed_addendum()`：每根的 `basis` 必须等于部署路径加签字版的实际 SHA | 同上 |
   | 11 | `GATE` 的远端文件指向 `cl99_formal/remote_formal_start.py` | 文件位置不同；远端文件本身未改 |

   - `remote_formal_start.py`：**0 行改动**。签字版的部署走现有的 `static` / `write_read_back` 机制，权限 `0444`。
   - `job_formal.py`：未改。
   - rev10：未改，`entry_code_sha256` 不变。
3. **`make_config_diff_v3.py`** 通过现有 `make_config_diff.py` 的 `run_config_of`，分别用 v2 和 v3 两个 runner 自己的规则生成配置，再逐字段比较。比较范围包括配置、启动载荷、机器申请和 runner 常量。
   - **复现核对：** 用这套方法重新生成的 v2 机器申请 SHA 为 `4e3e74bf…`，作业载荷 SHA 为 `847e810e…`，都与 v2 申请 a4 中的值相同。
   - **结果：** 96 处不同，`outside_allowed=[]`；458 处相同。
   - **输出：** v3 配置 `FORMAL_CONFIG_v3_DRAFT.json`（`05ca786a…`），diff `CONFIG_DIFF_v2_TO_v3.json`（`ddfa9cf8…`）。
4. **`FORMAL_RUN_APPLICATION_v3_DRAFT.md`**：沿用 v2 的结构，列出与 v2 不同的全部字段；写明这是从头运行，不设 parent，不做 F8② 续跑，不使用旧 checkpoint。

### 配置 diff 逐字段表（train_roots 以外；train_roots 共 60 处 = 20 根 × 3 个字段，其中 8 根是占位值）

| 路径 | v2 → v3 | 理由 |
|---|---|---|
| `config.exp_name` | `cl99-formal-s20261006` → `cl107-formal-v3-s20261006` | B.2 裁定 |
| `config.load_num_workers`；`payload.common.load_num_workers`；`payload.decisions.load_num_workers`；`application.runs[0].load_num_workers`；`application.decisions.load_num_workers`；`runner.DECISIONS.load_num_workers` | 2 → 4 | B.1 |
| `config.run_identity`；`application.runs[0].run_identity`；`payload.runs[0].id`；`payload.steps[0].id`；`runner.RUN_ID` | `formal-s20261006-main` → `formal-s20261006-v3` | 新运行身份 |
| `config.output_dir`；`application.runs[0].output_dir` | `…/task_CL99_formal/formal-s20261006-main` → `…/task_CL107_formal_v3/formal-s20261006-v3` | 输出路径 |
| `config.write_domain`；`payload.write_domain`；`payload.common.write_domain`；`runner.PATHS.write_domain` | `…/runtime/task_CL99_formal` → `…/runtime/task_CL107_formal_v3` | 输出路径 |
| `payload.deploy_dir`；`runner.PATHS.deploy_dir` | `…/code/task_CL99_formal` → `…/code/task_CL107_formal_v3` | 输出路径 |
| `config.controlled_stop.control_path`；`payload.runs[0].control_path`；`application.runs[0].controlled_stop.control_path`；`runner.CONTROL_PATH` | 换成新部署目录下 `formal-s20261006-v3.stop_request.json` | 由运行身份派生 |
| `config.formal_run_application.path`、`config.frozen_h_manifest.path`、`config.frozen_root_record.path` | 换成新部署目录下的 `frozen/` | 派生 |
| `config.formal_run_application.sha256` | `4e3e74bf…` → `739f4681…` | 派生 SHA |
| `payload.common.exp_name`；`runner.EXP_NAME` | 同 `exp_name` | 裁定 |
| `runner.APPROVAL_LINE` | v0.99 的批准行 → `批准 CL107：正式运行 v3 等卡脱离启动` | 运行身份 |
| `runner.EXPECTED_STDIN_SHA` | `91fcfb1f…` → `PENDING` | 派生 |
| `runner.ROOTS_REL`、`runner.ROOTS_SHA`、`runner.BINDINGS[1].path/sha256` | `T8_ROOTS_FINAL.json 8b6c1a8a…` → `T8_ROOTS_V3.json 16be1e92…` | B.2 a |
| `config.train_roots[i].{h5_dir, train_data_path, artifact_sha256}` | 旧根 → 新根 | B.1 |

`frozen_h_manifest.sha256` 和 `frozen_root_record.sha256` 在启动时按原规则生成，v2 和 v3 在 diff 中都写同一个标记，所以 diff 里不显示差异。实际值会不同：manifest 行带新 artifact SHA，根记录带新 file_list SHA 和新 basis。这一点已在 diff 文件中注明。

## 2. v3 仍不可冻结：待裁定项和待填项

1. **(R2 已裁定：一律写 COMMITTED/COMMITTED，配对检查不改；以下是上一轮的原文)** 裁定要求写 `acceptance_state=ACCEPTED`，而新根在账本中的实际状态是 COMMITTED。`run_formal.py` 的 `binding_checks` 调用 `tpack_t8r2/run_t8.py:191` 的 `roots_problems`，这个检查只接受 (COMMITTED, COMMITTED) 和 (CLOSED_RESIDUAL, ACCEPTED) 两种配对，所以本地会以「ledger COMMITTED with acceptance ACCEPTED」拒绝 12 根。补充事实：
   - v2 表中有 18 根本来就是 (COMMITTED, COMMITTED)，只有 0001 和 0008 是 (CLOSED_RESIDUAL, ACCEPTED)；
   - 入口 `entry_samples.py:14` 接受 COMMITTED 和 ACCEPTED 两种。

   可选做法，请裁定：
   - (i) 在 `run_formal_v3.py` 中允许 v3 根使用 (COMMITTED, ACCEPTED) 配对。这超出了本次允许的范围，我没有改。
   - (ii) `acceptance_state` 写 COMMITTED。这与裁定的文字不符。
   - (iii) 在账本中把新根转成 CLOSED_RESIDUAL。这要改服务器账本，需另行批准。
2. **`token` 和 `ledger_state` 写新根的实际值。** 它们是重排 token 和 COMMITTED，都来自证据，不在裁定点名的字段之内。不写的话，`remote_formal_start.py:238–241` 用新 `h5_dir` 核对实时账本时必然失败。`CONFIG_DIFF` 的 `roots_table.fields_outside_the_ruled_list` 中列了这两项，请确认。
3. **待填：** 0013–0020 的 `h5_dir`、`train_data_path`、`artifact_sha256`、`file_list_sha256`、`token`、`ledger_state`。原因是这些根还没有 done 记录和 verify 证据（0013 已 committed，0014–0020 没有记录）。
4. **签字：** 等价补充还没有签字，所以 `basis` 的 SHA 是占位值。

本地检查现在给出 57 项问题：
- `basis` 未绑定：20；
- COMMITTED/ACCEPTED 配对：12；
- 占位值引起的 SHA 格式和配对问题：8 + 8 + 8；
- token 重复：1（8 根占位值相同）。

签字版文件不存在，所以载荷生成失败，**做不出 stdin**。这是预期结果。

## 3. C 段：预跑工具

`job_prerun.py` 中凡是做判定的部分，都调用绑定 SHA 的原函数：

| 用途 | 原函数 |
|---|---|
| 冻结清单 | 正式启动的 `read_frozen` 及其辅助函数（用 ast 只取定义） |
| v3 配置 | `job_formal.run_config`。作业还会核对它与本地草稿逐字段相同，只有两项冻结 SHA 例外 |
| 读取路径 | rev10 的 resolve / `load_runtime` / `check_bound_sources` / `check_read_layout` / `resolve_model_config` / `seed_all` / `ShuffleTrace` / `build_dataset` / `build_manifest` / `manifest_bytes` / `check_membership` |
| 身份比较 | `compare_manifest_identity.main` |
| 吞吐 | `job_repack.Job.loader_pass` / `evict` / `manifest_keys` / `resident_fraction` |
| 内存 | WK r2 的 `proc_tree` / `proc_kib` / `meminfo` |

另外几点：

- 身份步骤在单独的子进程中运行，所以吞吐测量所在的进程从未装载过全量数据集。
- 前置条件：剩余阶段的 `terminal.json` 状态为 `completed_verified`。远端启动脚本和作业各核一次。
- 锁：作业对 `repack.process.lock` 加 `flock` 并持有到结束，不创建这个文件；拿不到就以 `stopped_locked` 结束。
- 账本：没有找到要求预占的规则，所以不预占，也不调用账本。
- 批准行：`批准 CL107：重排后预跑作业脱离启动` 和 `批准 CL107：重排后预跑作业状态读取`。
- stdin：状态读取为 `05b3ba9ffa36fac4fd75f670e31e12d802cbb913af45f1c908c60645f97d97d3`；启动暂无。补齐后的生成顺序见 `PRERUN_REQUEST_DRAFT.md` 第 6 节。
- 启动只用一次 SSH，不重试。
- 估计耗时约 40 min–1 h（推断）。依据：pilot 的驱逐约 601 s，读取约 166 s；全量装配时间没有直接测量过。

**本地核对（不是测试清单中的项目）：**
1. 在 scratchpad 中，只为这次核对放行 8 根占位，跑启动 runner 的第 2 步：绑定 0 个问题，远端脚本 token 扫描干净，identity 扫描为空，编译 ok，stdin 687,901 B。
2. 在 WSL 中，对部署副本跑了以下检查，都正常：
   - ast 取定义成功；
   - 作业端生成的 v3 配置与本地草稿相同；
   - 真实 `/proc` 下的 `meminfo` 和 PSS 采样能读出值。

真实数据读取和 torch 路径只能在服务器上跑，本地没有覆盖。

## 4. 测试（WSL Ubuntu-22.04，numpy 1.21.5，h5py 3.6.0，HDF5 1.10.7，`PYTHONDONTWRITEBYTECODE=1`）

原文输出见 `test_results/WSL_TESTS_CL107_r1.txt`；第一轮的输出保留在 `WSL_TESTS_CL107.txt`。

| 项 | 用例 | 原文末尾行 |
|---|---|---|
| 1 `make_addendum.py` | fixture 证据生成一张表；旧 SHA 与 v2 不符时停下；有根缺证据时标「待填」 | 合并在下面一行 |
| 2 配置 v3 diff（允许字段按裁定更新） | 实际 v2→v3 只含允许字段；改 `learning_rate` 就失败；改 `train_roots[0].h_count` 或 `caps.other` 就失败 | 合并在下面一行 |
| 3 预跑身份比较 | 序列相同 → 通过（含映射）；交换两行 → `identity_mismatch`；少一行 → `identity_mismatch` | 合并在下面一行 |
| 4 判定规则 | 4 等于 2 → confirmed；4 快但超过 M → not_confirmed；4 慢 → not_confirmed；驻留 = 10% → inconclusive | `Ran 13 tests in 0.817s` / `OK` |
| 5a CL104 `test_repack.py` | | `Ran 33 tests in 6.613s` / `OK` |
| 5b CL106 `test_job_repack.py` | | `Ran 18 tests in 11.436s` / `OK` |

## 5. 新文件及用途

| 文件 | 用途 |
|---|---|
| `make_addendum.py` | 从本地状态证据生成逐根等价表，绑定不符就停，缺证据标「待填」 |
| `EQUIVALENCE_TABLE.json` / `.md` | 本轮的等价表：12 根已填，8 根待填 |
| `FREEZE_EQUIVALENCE_ADDENDUM_v0_DRAFT.md` | 等价补充草稿，未签字；签字版将作为 basis |
| `make_roots_v3.py` | 从旧根表和等价表生成 v3 根表 |
| `T8_ROOTS_V3.json` | v3 根表草稿，`DRAFT_NOT_FREEZABLE` |
| `make_run_formal_v3.py` | 对 v2 runner 做 11 处固定替换，生成 v3 runner 和 diff |
| `run_formal_v3.py` | 正式 v3 启动 runner，现在会在本地检查时拒绝 |
| `DIFF_run_formal_v2_to_v3.diff` | `run_formal.py` 到 v3 的逐行 diff |
| `make_config_diff_v3.py` | 按原规则生成 v2/v3 配置并逐字段 diff，含允许字段的检查 |
| `FORMAL_CONFIG_v3_DRAFT.json` | v3 入口配置草稿：冻结 SHA 是标记，8 根是占位值 |
| `CONFIG_DIFF_v2_TO_v3.json` | v2→v3 的逐字段 diff、v2 复现核对、根表 diff |
| `FORMAL_RUN_APPLICATION_v3_DRAFT.md` | 正式申请 v3 草稿：与 v2 的全部差异，以及待裁定项 |
| `job_prerun.py` | 预跑作业：身份核对，以及 workers 2/4 的吞吐和内存测量 |
| `run_prerun_start.py` | 预跑启动 runner：一次 SSH，8 根补齐前做不出 stdin |
| `run_prerun_status.py` | 预跑状态 runner：只读，stdin 为 `05b3ba9f…` |
| `set_prerun_sha.py` | 把当前 stdin SHA 写回两个预跑 runner |
| `PRERUN_REQUEST_DRAFT.md` | 预跑申请草稿：批准行、stdin、估计耗时、披露 |
| `tests/test_cl107.py` | 测试清单第 1–4 项，共 13 个用例 |
| `test_results/WSL_TESTS_CL107.txt`、`WSL_TESTS_CL107_r1.txt` | 第一轮和本轮的测试原始输出 |
| `REPORT_CL107.md`、`FINAL_SHA_CL107.txt` | 本报告和 SHA 清单 |

## 6. 所有「待填」项及原因

| 项 | 原因 |
|---|---|
| 等价表、v3 根表和 v3 配置中 0013–0020 的各字段 | 证据中还没有 done 记录和 verify 输出。0013 已 committed，token `da1e0d18…`；0014–0020 没有任何记录 |
| `basis.sha256`（20 根） | 等价补充未签字 |
| 补充 §5 的全量 order-only 结论和剩余阶段终态 | 剩余阶段还没有终态 |
| 正式 v3 的 stdin、预跑启动的 stdin | 依赖上面几项，以及第 2 节第 1、2 条的裁定 |

## 7. 第一轮（A 段）结果，保留

- `make_addendum.py` 在 5 个证据目录上运行，12 根已填、8 根待填。
- 已填的 12 根：verify 全部通过、0 个 problem；同输入 order-only 全部通过；关闭前后用量相同；small drift 的 max 在 11.05–52.64 MiB 之间；committed 合计 281,150,689,280 B。

不申请启动，等审查方核过。
