# 执行任务 CL v0.88：C-2 恢复（R1b）——新配置与 C-2 工具新版的本地实现与测试（只本地）

状态：DRAFT_FOR_REVIEW。启动粘贴行：「批准 CL v0.88：C-2 恢复配置与工具本地实现」。用户批准原文将另存为批准附言并绑定；本提示、`RULING_2026-10-30_1451_recovery_scope.md`（af50be48017feba2e86bcf38c3d9f75a2ef2114a3d5c865d19f334df5e540666）与附言冲突时，以附言优先、其次裁定记录。建议新开本地会话执行。

目的：为 C-2 剩余部分（第 3 批以新身份重写，再续 0004、0005、0001）准备新配置与新版 C-2 工具，并在本地实现与测试。本任务不连服务器，不部署，不预检，不启动；这三步以后各自另批。

## 0. 边界

- **只本地**：不 SSH，不以任何方式连服务器；不运行任何工具的服务器模式；不改任何既有文件，包括驱动、配置、旧工具、旧证据、提示、附言与报告。只在 `D:\Codex\2026-10-23\task-5\cl88_c2r_tools\` 下新建文件。
- **驱动 v4.1 保持不变是目标，不是已证事实**：§3 的全链引用检查或测试若发现必须改驱动，停止并报告具体位置与原因，不改驱动，不扩大实现范围。
- **历史不重置**：v0.83.2 / v0.83.3 / v0.83.4 与 CL v0.87 的全部旧尝试证据继续绑定，新工具运行前逐项核对。v0.83.4 的那次 launch（退出码 0，驱动在第 3 批停止）登记为旧配置上已用掉的一次启动，不计入、也不抵消新工具的启动机会。新的运行机会只能来自新的明确批准行。
- **再次异常的处理**：新工具在任何异常下都是报告后停止；不自动重试，不预设残留份数，不预设 MemoryMax 或其他资源参数的调整。内存状态读数只作环境背景记录，不作通过或失败判据，读取失败不得触发对任何进程发信号。
- **措辞**：不写「原因已查明」，不给未来失败概率，不写「失败一定安全」。历史可以登记为「此前约 18 次 WRITE 未被杀，第 3 批 1 次」。
- **按原规则**：`python -B` 运行；不产生 `__pycache__`；不安装包；遇到不确定的路径、版本或逻辑就停下报告，不猜。

## 1. 依据（先核全 SHA，任一不符即停）

**驱动与配置**
- 驱动：`cl83_driver_v4_1\serial_driver.py` 4ef75682df94664a36b240d25438eba19868f3da462b02ad60da1b2997d4fd70。
- 原配置：`cl83_driver_v4_1\config\SERIAL_CONFIG_C2_v4_1_DRAFT.json` b8515647266b414ea9187e349760f9d7c1661baf90eb123cac81ebe6e58c451f。
- 部署清单：`cl83_driver_v4_1\PAYLOAD_MANIFEST_v4_1_DRAFT.json` 4e340c5c3054299192ab6f12d4dc059add9c1387ae8a56e6f38562283ca6ca79。
- 裁定记录：`cl83_driver_v4_1\ruling\RESUME_EXCEPTION_RULING_dev-v1.json` 790968edfb041654115b2aabc2b6454abe0a433ecac21092aa5b7db2ced12d87。
- 其余 10 个部署代码文件：本地副本在 `cl76_supplement_6_7\deploy\task_CL76_supplement_v1\`，全 SHA 以清单 `code_files` 为准。

**旧工具 v0.83.4**
- `cl83_4_c2_tools\` 下：`remote_c2_v4_1.py` f5b7dc5f3660a08d0b71839d8bb6fed42387ed2d38b6a00860c14ced719f8b5f；`run_c2_v4_1.py` fd62e9aba6fd92d8b70eba86043442e02d120fbadf80fcc06c95c72da0208e7c；`poll_c2.py` 543a7eb793450c89c6c57826b65354ed21c69e79167597482c7e1d540a6c0d21；`REPORT.md` 37d7f214c5b7d99e31be7d002c8bbd27eb14e30e63a9cde2d1d588282896abca；`APPROVAL_NOTE_CL_v0_83_4.md` 3d07b2147dceb6acb920419aa48a150896d0bbfec4b52183b70ad9daf4ad69ba。
- 测试目录：`cl83_4_c2_tools\tests\`。

**运行与取证**
- `cl83_4_preflight\APPROVAL_NOTE_CL_v0_83_4_preflight.md` 7b684d8cda700d0d7aa7ced223b222e0c6c166d9ba19fec8faa09047df99a94b。
- `cl83_4_stage_c\APPROVAL_NOTE_CL_v0_83_4_stage_C.md` 3ec50e4da6c2292557e0cbbe7ffbb644dc84b83c408add45c3ed8a4fd3f72ae7。
- `cl83_4_stage_c\STAGE_C_RUN_REPORT.md` 6e5210989a692d939cc519d3f822418311fc9e8348d7aa817fdb172f19a50279。
- `cl87_c2_0003_readonly_check\CL87_REPORT.md` 235272e45c57d3c0ff53baa91b6c54188196186f850f0f004aa094e905e44c0d。
- `cl87_c2_0003_readonly_check\evidence\check\attempt_01\stdout.jsonl` 79c378e37487081e9e47f1769d811ad8502110ca7952ace47db1900c4d930f9d。
- `cl87_c2_0003_readonly_check\evidence\decoded_from_attempt_01\BATCH_RECEIPT.json` 9af605d4580b977043d7dc200d2f4f20b50b3c68da20d610a1b36abc128c957f。

**旧证据与 progress 基线**
- 旧证据清单 584103793af33e5750bbd8aa9a06d3bd6be0bf6b5d4eb439cd1f55197b27c35b：CL87 生成，覆盖 `cl83_2_c2_tools\evidence\`、`cl83_3_c2_tools\evidence\`、`cl83_4_c2_tools\evidence\` 共 156 个文件；文件为 `cl87_c2_0003_readonly_check\evidence\old_evidence\AFTER_SSH.sha256`。
- 服务器 `progress.jsonl` 在 CL87 观测时为 17,451 B、15 行，SHA c892f9afc9099a1efbe1c1e218d54883a36ecfd09ba6eb677ced3b27a841898c。审查方已核：它逐字节等于本地 13 行副本 `cl75_driver_v4\stage_c\evidence\receipt_reads\progress.jsonl.server`（074964ee202192bac5ab7e54b964793cbbdf4e1b7b2f2b250930880c276f72f0）加上 CL87 stdout 中的第 14、15 行。执行方须重算确认。

**第 0002 批的已提交身份**（执行方须与运行报告 §3.1 及 CL87 stdout 的账本行逐项核对）
- token 5e3dbde305b14ebca3652c817aadcb1c，task_id `cl63-train-s02-batch-0002-autobot-full`。
- output_root `/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0002-autobot-full`。
- 回执 `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0002/run-1793324090858532204/BATCH_RECEIPT.json`，SHA c00634d7fbbc63f2f3a421389f4fc10ae40bcb1ab4ad060b985be9d8faa96de2。

**旧第 0003 批**（只作登记与核对，不进入驱动的执行路径）
- token 611e9a08aea748da82d08b5ffd6a941d，task_id `cl63-train-s02-batch-0003-autobot-full`。
- 产物根 `/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0003-autobot-full`。
- 回执 `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0003/run-1793324090858532204/BATCH_RECEIPT.json` 9af605d4…（全写见上）。
- close_held：`residual.tree_state_sha256` 9631bc5d3c3a90d87fea1ad34752fee4708d6cc6d5987c1c94a3979df3164ae7，`committed_residual_bytes` 25,492,054,016，`artifact_id` 7556a083028048c9a066986af7d16b82，7 个文件、8 个条目。

## 2. P1：新配置 `config\SERIAL_CONFIG_C2R_v4_1_DRAFT.json`

以 b8515647 为底，只做以下改动，其余字节级保持（JSON 重排序须说明）。给出与原配置的结构化 diff。

1. **sequence 中 `train-s02-batch-0003` 条目**：
   - `task_id` 改为 `cl88-train-s02-batch-0003-autobot-full-r2`；
   - `output_root` 改为 `/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0003-autobot-full-r2`；
   - 其余字段一律不变，包括 `a_targets`、`scene_manifest`、`conversion_binding`、`targets`、`sample`、`judgement`。
   - 这两个值是审查方的拟定值，以用户批准为准。
2. **`resume.start`** 改为 `train-s02-batch-0003`；**`execution_list`** 改为 `[0003, 0004, 0005, 0001]`（全名）。
3. **`resume.prior_committed`** 追加第 0002 批一项，格式同既有各项，值见 §1。其余 14 项不变。`stopped_pending_ruling`（dev-v1）与 `accepted`（0008）保持字节相同。
4. **新增 `c2r` 块**（不供驱动读取，供工具核对）：
   - `derived_from`：原配置的文件名与 SHA b8515647…；
   - `superseded_0003`：旧第 0003 批的 token、task_id、产物根、回执（绝对路径 + SHA）、close_held 的 residual 各字段；
   - `ruling`：本提示与裁定记录的 SHA。
5. 原 `c2` 块原样保留，它记录的是原配置的出处。`status` 保持 `DRAFT_NOT_FROZEN`；`revision` 改为说明本次 R1b 改动。
6. **加载核验**：用驱动 v4.1 原样的 `load_config`（含 `check_resume_config` 与 `unbound()`）在本地加载新配置。若因新增的 `c2r` 键或其他原因被拒，停止并报告，不改驱动，也不为通过加载去删改用户要求保留的内容。

## 3. P2：驱动全链引用检查（不改驱动；交 `DRIVER_REFERENCE_CHECK.md`）

逐处抄行号与原文，列出驱动 v4.1、`d_parent.py`、`supervisor.py` 中以下引用：
- 读取 sequence 条目 `task_id` 与 `output_root` 的位置；
- 由 `batch_id` 派生的路径与名字：控制目录 `control/<batch_id>/<run_tag>/`、unit 名 `h5-<batch_id>-<随机>`、`batch_receipts()`（第 1037 行）、`progress.jsonl` 各行；
- 账本 `reserve`、`authorize_write`、`hold`、`close_held`、`commit` 的入参。

对「同一 `batch_id` 的第二次运行、使用新身份」逐项给出结论，标「源码已证」或「须测试证」：
- (a) 启动核对能通过：已有回执都不是 COMMITTED（第 1284 行）；新产物根不存在（第 1294 行）；前序批全部覆盖，0002 在 `prior_committed` 中，0006 不在 sequence 里；
- (b) 新 run_tag 目录与旧 run 目录分开，旧目录与其中文件不被读写；
- (c) 凡挑选回执的地方都按 run_tag 或 token 选，不取「最新一个」，也不会误选旧 FAILED 回执；
- (d) `progress.jsonl` 只追加，第 16 行起为新运行的行，与第 15 行（旧 run_tag）可区分；
- (e) 账本调用使用新 task_id 与新产物根，不触及旧 token 611e9a08…；
- (f) dev-v1 例外与 accept-residual 路径不受影响。

任何一项需要改驱动才能成立，就停止并报告。

## 4. P3：C-2 工具新版（新建于 `cl88_c2r_tools\`，由 v0.83.4 派生，交 diff）

文件：`remote_c2r_v4_1.py`、`run_c2r_v4_1.py`、`poll_c2r.py`。

**授权行**（各自另批，本任务一个也不批准）：
- deploy：「批准 CL v0.88 阶段 B：deploy」
- preflight：「批准 CL v0.88 只读预检：preflight」
- launch：「批准 CL v0.88 阶段 C：launch」

**4.1 历史核对（任何模式、任何 SSH 之前）**
- 旧证据清单 584103…（156 个文件）逐文件 SHA 不变，不多、不少、不改；
- CL87 `evidence\check\attempt_01\` 的 6 个文件全 SHA 不变；
- 各旧版本的登记状态按原工具中的 `PRIOR_ATTEMPT`、`V833_ATTEMPT` 及 v0.83.4 的 preflight / launch 记录判定，规则沿用 D-l / D-r；
- v0.83.4 launch 登记为「旧配置上已用掉的一次启动」，不得据此拒绝或放行新版本的启动；
- 任何不符即停，不推断。

**4.2 deploy**
- 只写一个新文件：`/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/serial_config_c2r_v4_1.json`，排他创建、只读权限，写后核 SHA；
- 代码目录 `code/task_CL83_h5_serial_v4_1/` 只核不写（14 个文件 SHA）；
- 目标文件已存在就停止。重试规则沿用 v0.83.2 的部署前拒绝规则（退出码 3、未进入写分支、新编号批准行）。

**4.3 preflight / launch 判据**
- 由 v0.83.4 的 35 项逐项改写，交「旧判据 → 新判据」对照表，至少包括：
  - 新配置的绑定文件，两条出处项（`c2.derived_from`、`c2r.derived_from`）按 D-q 方式本地核验后从服务器绑定中精确移除；
  - 执行列表的产物根全不存在：0003-r2、0004、0005、0001；
  - 旧 0003 残留存在且未变：名与大小同 CL87 表；stat 遍历的 tree_state 等于 9631bc5d…（与 dev-v1 同法，只作隔离与计费核对，不是内容验收）；
  - 账本：611e9a08… CLOSED_RESIDUAL 且 actual 25,492,054,016；5e3dbde3… COMMITTED；973eb53b534e4845af2ae608751484f2 HELD；无 ACTIVE 行；
  - 0002 回执 SHA c00634d7…；dev-v1 残留的既有核对不变；
  - `progress.jsonl` SHA 等于 c892f9af…（15 行）；
  - 控制目录清单：CL87 观测的 24 个名字；deploy 之后加新配置文件；
  - 进程扫描规则 SUPP1 1–5、(sd-pam) D-k 不变；
  - 四闸按新 future（0003-r2、0004、0005、0001）重算；
  - 服务器时间改由 `date` 与 `/etc/timezone` 取得，不再调用 `timedatectl`。
- **内存状态快照**（preflight 与 launch 都输出，附服务器时间，不作判据）：
  - `oomctl dump` 只保留全局头部与 `user@<uid>.service` 分支；
  - `user@<uid>.service` 的 `memory.pressure`；`/proc/pressure/memory`；`/proc/meminfo` 的 MemAvailable、SwapTotal、SwapFree；
  - 累计量与快照分开标注；缺权限或缺字段如实记录。
- **launch**：新版本内只有一次；参数固定为 start `train-s02-batch-0003`、through `train-s02-batch-0001`；全部判据成立才调用一次启动器，否则零次；驱动以分离方式启动，同原样。

**4.4 poll_c2r.py**
- 间隔 ≥ 1800 s，沿用既有的一次只读 SSH，不增加连接频率，不新增常驻进程；基线 15 行；驱动 PID 与 start_ticks 取自新版 launch 记录。
- 只认新 run_tag 的行，按 0003 → 0004 → 0005 → 0001 逐行核：0003 行须带新 token 与新产物根；第 15 行（旧 run_tag）留作基线。出现重复、乱序或矛盾即报告后停。
- 每次附带 §4.3 的内存状态读数，标注同上。
- 停止条件同 v0.83.4：非 COMMITTED、驱动消失、到达时限、SSH 失败，一律报告后停，不重试，不干预驱动。

## 5. 测试（本地）

- **单元测试**：覆盖全部改动。须包含：历史篡改（任一旧证据改动、增加、缺失均停止）、deploy 只写一个文件、判据对照表各项的正反例、轮询隔离（旧 0003 行被忽略；新运行出现重复 0003 行或乱序时停止）、内存读数失败不影响判据也不触发信号。
- **回归**：v0.83.4 原测试原样运行，失败项登记为「原测试未过项及替代覆盖」，不得改写成「旧回归全部通过」。
- **WSL 真实驱动演练**：驱动 v4.1 原样，fixture 包括旧第 0003 批的 FAILED run 目录、15 行 `progress.jsonl`、旧残留根、带旧 CLOSED_RESIDUAL 行的账本 mock。验证 §3 的 (a)–(f)：驱动接受起点、新 run_tag 目录、第 16 行、旧文件逐字节不变。
- **其余**：WSL 真实内核下的进程扫描与 (sd-pam) 测试沿用；绑定失败按项列出。

## 6. 交付（交付后停）

`cl88_c2r_tools\REPORT.md`，内容包括：
- 提示、裁定记录、附言与实现的逐条对应；
- 新配置及其 diff、加载核验结果；
- `DRIVER_REFERENCE_CHECK.md` 的结论；
- 三个工具及其 diff，判据对照表；
- 各模式的 stdin SHA；
- 测试与证据的 SHA；
- 未决与需要用户裁定的事项（含 task_id 与产物根命名）。

本任务不部署、不预检、不启动、不连服务器。
