# CL v0.83.3 报告：C-2 工具补丁——user manager 可执行文件的「(deleted)」形态与跨版本尝试记录

状态：**DRAFT_NOT_FROZEN**。全部在本机完成：
- 没有 SSH、没有部署、没有启动；没有重启或 reexec 任何 user manager；
- `cl83_2_c2_tools\`（含 `evidence\deploy\attempt_01\`）、`cl83_1_c2_tools\`、`cl83_stage_b\`、`cl75_driver_v4\`、`cl83_driver_v4_1\`、`cl81_c2_resume\` 中没有任何文件被改动、增加或删除（§7）；
- 冻结驱动、配置、裁定记录、PAYLOAD 清单都没有动；
- WSL 演练只写 `/var/tmp/cl833_c2`、`/var/tmp/cl833_dk`，以及回归运行所用的 `/var/tmp/cl832_c2`、`/var/tmp/cl831_c2`；用后均已删除，也没有残留进程。

本报告交付后停止。v0.83.3 的阶段 B（deploy）与阶段 C（launch 加只读轮询）各自另批。

缩写：`T5` = `D:\Codex\2026-10-23\task-5`，`OUT` = `T5\cl83_3_c2_tools`，`V832` = `T5\cl83_2_c2_tools`，`V831` = `T5\cl83_1_c2_tools`。

所有"通过"都只是**夹具测试 / 快照演练**意义上的通过。

---

## 0. 核对

**本任务的两份绑定文件**（均相符，均未改动）

| 文件 | SHA-256 | 字节 |
|---|---|---:|
| `OUT\PROMPT_CL_v0_83_3_c2_tools_patch_local.md` | `78dc6b2772dfd6fc991b4a1649ba715750a259f4a9f4059c60bd22102f30d4f1` | 8,817 |
| `OUT\APPROVAL_NOTE_CL_v0_83_3.md` | `b5b25c960935cf77cca5e2dc3da83007b847d42fed16f2ab0ed85e5453fcffc3` | 4,953 |

**提示所列依据**：全部实算全 SHA，19 个文件均与提示一致。

| 文件 | SHA-256 |
|---|---|
| `V832\REPORT.md` | `d77ed128c28d58e9f0ed38ccf9685a3c73040bd9978382808f9c86a871bf8cbc` |
| `V832\remote_c2_v4_1.py` | `98b5b31dc78b7c80a648ed3ffd9d3bdec25520e511edc4a8de9892804e44d907` |
| `V832\run_c2_v4_1.py` | `6940244a76497206ebbc9db1cc16314a4dd1bbd701cccd27b6a9955af0cd238c` |
| `V832\poll_c2.py` | `543a7eb793450c89c6c57826b65354ed21c69e79167597482c7e1d540a6c0d21` |
| `V832\PROMPT_CL_v0_83_2_c2_tools_patch_local.md` | `a527f3deef3c7e3fa45990c6ee323795f247fdc9a1dd2fc6baccf7109d96232d` |
| `V832\APPROVAL_NOTE_CL_v0_83_2.md` | `437fb9e66d52283f81d34d80fcd22c5a9fee53b87e13344fa89c3f430347902e` |
| `V831\PROMPT_CL_v0_83_1_c2_tools_local.md` | `70e838128f257b9d3923a38425050da5db1e48aa25f1e0eaf48a2cc132716d8e` |
| `V831\APPROVAL_NOTE_CL_v0_83_1.md` | `1693fc8c53a4992c447770ef778506857b117bf669998a62e1ec1e971f700b38` |
| `V831\APPROVAL_NOTE_CL_v0_83_1_SUPP1.md` | `4daae3a5f78a882b8bbfe134db3e469f28377b3e44712a6576c7f0f652fc0ae4` |
| `cl83_stage_b\PROMPT_CL_v0_83_stage_B_deploy.md` | `29c20e0c26a8a74fe808f130097ee3a018a677578f662b2545ded34dbbe0ccb2` |
| `cl83_stage_b\APPROVAL_NOTE_CL_v0_83_stage_B.md` | `770191ec4761ef00e0dfabee08a0251bc61a85170f33eceb7d0151411fb74a90` |
| `cl83_stage_b\STAGE_B_REPORT.md` | `01a31cd619d2b0da970f870c631c9884c0ac7e2543c6cce35e53e84a6e6b903d` |
| `cl83_stage_b\STAGE_B_process_scan_pre_deploy.jsonl` | `ca1b65e475caff46d237b46613232b784d26964fa5a0eaada209482d06092ee3` |
| `V832\evidence\deploy\attempt_01\PAYLOAD.json` | `a2ab1dc24076c44a1555ad93e71f84a06e062f74a5de94523457ccd6547cda42` |
| `…\attempt_01\SSH_EXIT.json` | `7bb5f0eeb0099c1cb42acbabbbebdfe659fc2c947f52fa2292445d436cf4881e` |
| `…\attempt_01\attempt.json` | `03d0363a1a09dc49cd4aa944568ab58332a0851c2206b6c8ce14e8cc9f1adfbd` |
| `…\attempt_01\stderr.raw` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `…\attempt_01\stdin.sha256` | `be18e3d38d0aa49f487445e4fdb97806bfa9af40d1b300fa41c577e1c323b7f1` |
| `…\attempt_01\stdout.jsonl` | `d3e0826efba7752a91b7bd4b921347144c506bb4b0c51b081e46f842ba220510` |

- `stdin.sha256` 的内容是 `8c8a0d224ecaaab9f101605d51d2fba891c8c6345640903d313d9119f131395f`，与提示所列的该次 stdin SHA 相同。
- **优先级**：附言 > 提示。v0.83.1、v0.83.2 的提示与附言（含补充附言 1–5）继续有效。
- **附言比提示多出的三项**（审查方附注 (a)–(c)），本次都已落实：
  - 四种允许值逐一配 `st_uid == 0` 测试（§5.1）；
  - 记录原始 exe 字符串与 `st_uid`（§2.1）；
  - 测试能区分实现是否误用了 lstat 或去后缀后的磁盘路径（§5.4 A、C）。

**阶段 B 扫描中服务器父子进程的实测值**（取自 `STAGE_B_process_scan_pre_deploy.jsonl`，用于构造夹具）

| 项 | 值 |
|---|---|
| 父进程 1722553 的 exe | `/usr/lib/systemd/systemd (deleted)` |
| 父 cmdline | `["/lib/systemd/systemd","--user"]` |
| 父 PPID | 1 |
| 父、子 cgroup | 同为 `/user.slice/user-1000090.slice/user@1000090.service/init.scope` |
| start_ticks | 父 529841778，子 529841779 |
| 子 1722555 不可读项 | cwd、exe、fd、root |
| 当时唯一失败项 | `parent_exe_is_system_systemd` |

`st_uid` 等 stat 值在服务器上**从未实测**，见 §6 L1。

---

## 1. 结论摘要

**工具改动**：从 `V832` 复制后修改，只做了提示 §1 的三项。

| 改动 | 内容 |
|---|---|
| (a) D-k | 父 exe 可为四个精确字符串之一；新增 `parent_exe_target_root_owned`，要求父进程正在运行的文件属 root；新增若干只记录、不作条件的观察值 |
| (b) D-l | 编排在任何模式、任何 SSH 之前，先只读核对 v0.83.2 的尝试历史；deploy 跨版本计数；launch 一次性按两个版本合计 |
| (c) 版本号与授权行 | 版本 `cl-v0.83.3`，授权行全部改为 v0.83.3 |

**逐函数比较**（AST 源码段，相对 v0.83.2）

| 文件 | 改 | 新增 | 相同 |
|---|---|---|---:|
| 远端脚本 | `ProcFS`（加 `exe_stat()`）、`companion_first_look`、`user_manager_companion`、`TOOL_VERSION`、`USER_MANAGER_EXES` | `EXE_STAT_FIELDS` | 37 |
| 编排 | `run_mode`、`TOOL_VERSION`、`APPROVALS` | 4 个函数、7 个 `PRIOR_*` 常量 | 37 |
| 轮询 | 无（与 v0.83.2 **逐字节相同**，`543a7eb7`） | 无 | — |

- 以下在 AST 上与 v0.83.2 逐字相同：`deploy_attempt_problems`、`strict_jsonl`、`WRITE_BRANCH`、`gate`、`scan_processes`、`decide_c2_v4_1`、`decide_pre_deploy`、`main`、`launch`、`build_payload`。
- 取自 v4 的 15 个函数仍与 v4 逐字相同。
- 判据、扫描规则、重试闸门、驱动、配置、裁定记录、PAYLOAD 清单一律未改；配置仍为 `b8515647…`。

**测试结果**

| 测试 | 结果 |
|---|---|
| 进程扫描 | 105/105 PASS。其中 v0.83.2 的 42 例期望都未改；新增 63 例 D-k |
| 判据与启动边界 | 6/6 组 PASS。61 个变体，即 v0.83.2 的 58 个加 3 个 D-k；35 项判据每项至少失败一次 |
| 编排重试 | 17/17 PASS |
| 跨版本（D-l） | 34/34 PASS |
| 逐函数比较 | PASS |
| 真实内核 D-k（WSL） | 14/14 项成立 |
| WSL 演练 | W0–W10 全部 PASS |
| 回归：v0.83.2 原测试，字节相同，在新工具上重跑 | 未过的只有 9 例，全部可归因于 D-k、D-l 或版本号，逐例见 §5.6 |
| 回归：v0.83.1 原测试，字节相同，在新工具上重跑 | 全部 PASS；进程扫描输出 `d23ee203…` 与 v0.83.1 原证据逐字节相同 |

**新的 stdin SHA**：远端脚本变了，三种模式的 stdin SHA 都变了（§4.2）。例如 deploy 现为 `6e750e27…`，不再是 `8c8a0d22…`。旧记录仍按旧 SHA 核验。

**仍须注意（§6）**：
- 服务器上父进程正在运行的文件是否属 root、stat 能否读到，从未实测。
- 豁免成立的路径只在伪 `/proc` 上验证过，WSL 没有 `systemd --user`。
- 若阶段 B 的部署前检查因此不成立，工具按设计停止并报告，不现场放宽。

---

## 2. 改动与条款的对应

行号指 `OUT\remote_c2_v4_1.py`（`a74baa8d…`）与 `OUT\run_c2_v4_1.py`（`fd78d1d8…`）。

### 2.1 D-k（提示 §1(a)；附言第 2 项；审查方附注 (a)–(c)）

| 条款 | 实现 |
|---|---|
| 只接受两条既定路径，及各自带一个精确 ` (deleted)` 后缀的形式（提示 1；附言 2 第 1 点） | `USER_MANAGER_EXES`（L44–45）恰为四个字符串。判定是 `pexe in USER_MANAGER_EXES`（L454），即对 readlink 原值做精确相等比较：不去后缀，不 strip，不做大小写或前缀匹配 |
| 后缀前后不得再有任何字符（提示 1） | 精确相等即满足。测试覆盖了 11 种变体 × 2 条基础路径，加 7 条其他路径（§5.1） |
| 属主必须查正在执行的文件：对 `/proc/<父PID>/exe` 做跟随链接的 stat；不能 lstat，不能去后缀后查磁盘路径（提示 2；附言 2 第 2 点） | `ProcFS.exe_stat`（L310–314）为 `os.stat('/proc/%d/exe' % pid)`，跟随链接是默认行为，未传 `follow_symlinks=False`。脚本中没有 `lstat`，也没有对 exe 字符串做去后缀的处理。真实内核上的区分见 §5.4 A、C |
| stat 成功且 `st_uid == 0`，两种形态都要求；stat 失败或 `st_uid != 0` 即不成立（提示 2） | 新检查 `parent_exe_target_root_owned`：`isinstance(pxst, dict) and pxst.get('st_uid') == 0`（L455）。stat 在 `companion_first_look` 中执行（L421–425），异常时记 `parent_exe_stat_error`（`denied`、`gone`、`error:<类型>`），该检查为假 |
| 保留原有身份稳定性、父子关系和可见引用检查（附言 2 第 3 点） | 其余 12 项检查的代码未改；`scan_processes` 逐字未改，可读内容命中目标根或项目根仍停 |
| 记录原始 exe 字符串、`st_uid`、`st_dev`、`st_ino`、`st_nlink`，以及 `st_size`、`st_mode`；`st_nlink` 只登记（提示 1(a) 末段；附言 2 第 3 点；附注 (b)） | 输出 `user_manager_companion[*].parent` 新增三项：`exe_form`（`plain` / `deleted` / 不在四值内为 `null`）、`exe_stat`（六个字段）、`exe_stat_error`。原始 exe 字符串照旧在 `parent.exe`。这些都不参与判定。`st_nlink` 为 0 或 2 都不影响结果（测试 `dk_nlink_*`） |
| 「(deleted)」不证明 apt 升级，也不推出"进程没有异常"（附言 2 末段） | 工具不作此类推断，只记录 `exe_form`；本报告也不作此推断 |

检查项由 13 项变为 14 项。豁免仍要求：全部成立、同形态进程只有 1 个、可读部分无命中。

### 2.2 D-l（提示 §1(b)；附言第 3 项；审查方附注"旧证据缺失"）

`run_mode` 第一步（argv 校验之后、建立证据目录与 SSH 之前）调用 `prior_version_problems()`，结果非空即以 SystemExit 拒绝本模式，三种模式都如此。

| 条款 | 实现 |
|---|---|
| `deploy\` 下恰有 `attempt_01`（提示） | `deploy/` 的条目须恰为 `['attempt_01']`；缺 `deploy/` 或缺 `attempt_01` 也拒绝 |
| 6 个文件的 SHA 与绑定值逐一相等；缺任一即不符（提示；附注） | `PRIOR_ATTEMPT` 绑定 6 个全 SHA；`attempt_01` 内的文件集合须恰为这 6 个（多一个也拒绝），且逐一比对 |
| 日志确为部署前拒绝；以旧 stdin SHA 核验（提示；附言 3 第 1、2 点） | `judge(attempt_01, PRIOR_STDIN_SHA)` 须返回 `[]`，`PRIOR_STDIN_SHA = 8c8a0d22…`。不用本版本的 SHA 去验旧记录：用新 SHA 去验会得到 `stdin SHA differs`（测试已证），所以代码不这样做 |
| 判定函数与 v0.83.2 逐字相同（AST 核对），否则从已绑定的 v0.83.2 runner 只读载入（提示） | `prior_judge()` 每次运行都核对 v0.83.2 runner 的 SHA `6940244a`，再比较两份源码中 `deploy_attempt_problems`、`strict_jsonl`、`WRITE_BRANCH` 的 AST 源码段。相同则用本文件的函数，现状如此，记为 `own (byte-identical …)`；不同则用 `exec(compile(...))` 载入 v0.83.2 runner 并调用其函数，不写字节码。两条分支都有测试 |
| 不存在 `launch\`、`preflight\` 或其他尝试目录；本地测试证据不计（提示） | 允许的条目只有 `deploy` 与 `PRIOR_LOCAL`（`local`、`regression`、`regression_v0831`、`wsl`、`untouched_check.json`）。出现 `launch` 或 `preflight` 时分别报告；其他任何条目都算未登记而拒绝；整个 evidence 树中，除 `deploy/attempt_01` 外，任何名为 `attempt_*` 的条目都拒绝，本地测试目录内也一样 |
| 旧证据变化、多出尝试或缺失，都停止；不能换目录绕过（附言 3 第 1、4 点） | 同上，测试 26 种篡改（§5.3） |
| 新版另算、另冻结新 stdin SHA（附言 3 第 2 点） | v0.83.3 自身的重试闸门 `gate` / `deploy_attempt_problems` 逐字未改，用本版本的 stdin 核验本版本的尝试。新 SHA 见 §4.2 |
| 自己的尝试记在 `OUT\evidence\`，从 1 编号；第 1 次 deploy 标明「总第 2 次」（提示；附言 3 第 3 点） | `across_versions()` 写入 `PAYLOAD.json`、`attempt.json`、`SSH_EXIT.json`：`deploy_attempt_over_versions = n + 1`。n = 1 时 `over_versions_note` 为 `总第 2 次 deploy 尝试；前次为 v0.83.2 attempt_01，部署前拒绝`。`PAYLOAD.json` 另记 `prior_version_check`，含问题列表、所用 judge、旧 stdin SHA |
| launch 一次性按两个版本合计（提示；附言 3 第 4 点） | v0.83.2 的 `launch/` 一出现即拒绝所有模式；本版本自身已有 launch 尝试目录时，由未改的 `gate` 拒绝 |
| 旧版停用，原件和证据保留（附言 3 第 3 点） | 不改 `V832`。v0.83.2 的授权行（含「第 2 次」）在新编排中一律被拒（测试） |

### 2.3 版本号与授权行（提示 §1(c)）

- `TOOL_VERSION = 'cl-v0.83.3'`：远端写入 identity 行，编排写入证据。
- 授权行：
  - `批准 CL v0.83.3 阶段 B：deploy`；本版本内第 n ≥ 2 次加 ` 第 n 次`，n 为 v0.83.3 内的序号
  - `批准 CL v0.83.3 只读预检：preflight`
  - `批准 CL v0.83.3 阶段 C：launch`
- `poll_c2.py` 没有版本常量和授权行，原样保留。它读取的是 `OUT\evidence\launch\`，即本版本的 launch 记录。

---

## 3. 新文件与 SHA（`OUT\` 下）

| 文件 | SHA-256 | 说明 |
|---|---|---|
| `remote_c2_v4_1.py`（936 行） | `a74baa8d86fcb4ab26342bb363eb1346246f4c7d2e921e7da98ef5dc66333dda` | **服务器端脚本** v0.83.3 |
| `run_c2_v4_1.py`（447 行） | `fd78d1d8f92e4bb28f0f721fa54e6044a66bbeb8157b010629f4c5229137b5a8` | **本地编排** v0.83.3 |
| `poll_c2.py`（138 行） | `543a7eb793450c89c6c57826b65354ed21c69e79167597482c7e1d540a6c0d21` | **只读轮询**，与 v0.83.2 逐字节相同 |
| `DIFF_tools_v0832_to_v0833.diff` | `b53abe8ebf9200e5a0f89bf8c40cdccb9c54f6e72c72f146afeb4ac839ffd442` | 工具相对 v0.83.2 的 diff（附录 A） |
| `DIFF_tests_v0832_to_v0833.diff` | `86aafd4beb3ca03d8bb4f6da78623eb327327ddb8864aa3dfddd026396919d63` | 改动过的测试相对 v0.83.2 的 diff（附录 B） |
| `tests\test_proc_scan.py` | `3b3ca7bc56de8cd65366fd193f1166b8fa4c882736479cfa1a16c500cb09fac3` | 105 例 |
| `tests\test_decide_c2_v4_1.py` | `9be42ea09671cb0b2498ae66d684a3900346e84a92ff7c23a2bc98e5e93bbd7e` | 6 组，61 个变体 |
| `tests\test_runner_retry.py` | `c8affbff439625b85d869bf81f578b6c90582008a29535328ecbc69a3f451066` | 17 例 |
| `tests\test_cross_version.py`（新） | `3edda371ce9095fb7e97615967f5e9582b7a0880dd827dfc56abd9f662b2a946` | D-l，34 例 |
| `tests\test_unchanged_vs_v0832.py`（新） | `6de3ca27ef8665720547fdccd630ed34ae30d166b0c9eb0fef7616f7a67f7d0a` | 逐函数比较 |
| `tests\wsl_dk_real_kernel.py`（新） | `921412b54de1d67d347857136b7371c8fd05f913f3c5746cdf00a9ca8358808f` | 真实内核 D-k |
| `tests\rehearse_c2_tools_wsl.py` | `6c290f5f73dd89cd6fdf6fb53aab74feb2cd687d1719f16616c10e50f46b7fa9` | W0–W10，树为 `/var/tmp/cl833_c2` |
| `tests\check_untouched.py` | `ab591bf35fbeedd78eddf5cf09c974bf9e2e5384e3aed3482336ccaad7c75738` | 6 个目录，对照开工快照 |
| `tests\run_regression.py` | `f7e1a968d116e69cb22f7f425c5e75372e5f2d7f8272fdc5356d2fc3e8d6f183` | 与 v0.83.1、v0.83.2 相同 |
| `tests_v0832\`（7 个文件） | 与 `V832\tests\` 逐字节相同：`21935fdf`、`adf4d393`、`f7e1a968`、`08634bd4`、`31d81272`、`32205506`、`c01818fc` | v0.83.2 原测试副本，放在新工具目录下即测新工具 |
| `tests_v0831\`（5 个文件） | 与 `V832\tests_v0831\` 逐字节相同：`5d70796c`、`ed79eddc`、`f7e1a968`、`e320d0f4`、`d97474ec` | v0.83.1 原测试副本 |
| `evidence\START_SNAPSHOT.sha256` | `9c360dfb3268e00b2429b29d276fddfc9d5cd4a763d59929255b46c5fa79b46b` | 开工时 6 个受保护目录的全量 SHA，270 个文件 |
| `evidence\local\test_proc_scan.out.json` | `2b3f355994ce8d8bad035b4cbc22b7fddd1bd7c85a590bec0360950a459975ee` | 105/105 |
| `evidence\local\test_decide_c2_v4_1.out.json` | `4652aba5136e469111a8c2aa95ed1f77b03e14354b7e0aa3c46985a7bf7717a4` | 6/6 |
| `evidence\local\test_runner_retry.out.json` | `3671b63f2b22f85a2702588b30c01f3c09d9e1a6a914184b7c30ce759dcdf1c6` | 17/17 |
| `evidence\local\test_cross_version.out.json` | `7fce168c378863d6f3c59a7abac28cdac9c292f48ac0f69c7581486704850ad4` | 34/34 |
| `evidence\local\test_unchanged_vs_v0832.out.json` | `8041be282b4f2ff3a562c54dfe492c0c347906aeb211ba4f9517c58bd0e5613d` | PASS |
| `evidence\wsl\wsl_dk_real_kernel.out.json` | `97e07e77577b221deb651564269c394eac70b725d18edaaee4fba77fc9fbee8b` | 14/14 |
| `evidence\wsl\rehearse_c2_tools_wsl.out.json` | `bc0e6e5ea41763f13d805fb4280271bac925bd5db4bc322e274acdc13d93d15b` | W0–W10 |
| `evidence\regression_v0832\test_proc_scan.out.json` | `f928cf37e3b204e90e50c045e28032a94b3f98b97558e4d859ee1fd6b19b4385` | 37/42，§5.6 |
| `evidence\regression_v0832\test_decide_c2_v4_1.out.json` | `c1d5914073721c667ca2fd442ba66fada66aabb9477ca714e8b09ef3ea5d9ddf` | 5/6 组，§5.6 |
| `evidence\regression_v0832\test_runner_retry.out.json` | `1951aa480d1506a2d913cef9cedcefe5371294538ab47c325674234882695c19` | 15/17，§5.6 |
| `evidence\regression_v0832\test_unchanged_vs_v0831.out.json` | `f0742bbbcb7233cc3a2e2ce91f85c0738186084efb57253d142707756920aa26` | 编排部分 FAIL，§5.6 |
| `evidence\regression_v0832\rehearse_c2_tools_wsl.out.json` | `e4776b786a9b269212fa9c2f4f1f3c85d54cb316257069d60a86970ffa454ef9` | W0–W10 全部 PASS |
| `evidence\regression_v0831\test_proc_scan.out.json` | `d23ee203cf49c0ca56ea7ffd314d81b9ba18995e6e75a51b2f71513e39675226` | **与 v0.83.1 原证据相同** |
| `evidence\regression_v0831\test_decide_c2_v4_1.out.json` | `8934dd86cf408b95fdd1d88475cafaaf6b6e0a9d837c153f47a098b6d35abd54` | 6/6 |
| `evidence\regression_v0831\rehearse_c2_tools_wsl.out.json` | `04b4bbbae073f4ad318aadd17ce86c5224f5a1176f0ab6523cac32d7f16f14dd` | W0–W8 |
| `evidence\regression_v0831\`、`regression_v0832\`、`regression_current\` 中的 `run_regression.out.json` | 均为 `aa40deeecb5cd1d6e20f38d2ce16c72f62296520050e3c0929a63b58e1c7aa40` | **与 v0.83.1、v0.83.2 原输出相同** |
| `evidence\regression\`（8 个文件） | 与 `V832\evidence\regression\` 同名文件逐一相同 | 由 `run_regression.py` 生成 |
| `evidence\RUN_RC.txt` | `cb2c3dd562346efe42211a5f834235fc53bbb5cabb7b4867ff93890767d860f4` | 每次运行的退出码 |
| `evidence\untouched_check.json` | `682d96381c39fab2ed1b9c2a29a1e746a0086d0548a8b9e336acfabbcc5c2fe4` | §7 |

另有：
- 本次生成的 `*.stderr.txt` 均为空（`e3b0c442…`）。唯一的例外是 `evidence\regression\cl81_test_c2_local_v4_1.stderr.txt`（`7b805405…`）：这是已知的 CL81 `KeyError`，与 v0.83.1、v0.83.2 逐字节相同。
- 各证据中记录的工具 SHA：远端 `a74baa8d`，编排 `fd78d1d8`。

---

## 4. 三种模式：本地命令、远端命令与 stdin SHA

### 4.1 本地命令（在 `T5` 下；均未执行）

```bash
python -B cl83_3_c2_tools/run_c2_v4_1.py deploy "批准 CL v0.83.3 阶段 B：deploy"
```

部署前被拒后在本版本内重试（第 2 次；以此类推，n 为 v0.83.3 内的序号）：

```bash
python -B cl83_3_c2_tools/run_c2_v4_1.py deploy "批准 CL v0.83.3 阶段 B：deploy 第 2 次"
```

```bash
python -B cl83_3_c2_tools/run_c2_v4_1.py preflight "批准 CL v0.83.3 只读预检：preflight"
```

```bash
python -B cl83_3_c2_tools/run_c2_v4_1.py launch "批准 CL v0.83.3 阶段 C：launch"
```

```bash
python -B cl83_3_c2_tools/poll_c2.py 1800 6 13
```

- 每次调用先只读核对 `V832\evidence\`（§2.2），再走本版本的闸门，然后才发出 SSH。
- 证据写到 `OUT\evidence\<mode>\attempt_NN\`，共 6 个文件。
- v0.83.3 的第 1 次 deploy 在 `PAYLOAD.json`、`attempt.json`、`SSH_EXIT.json` 中写明 `总第 2 次 deploy 尝试；前次为 v0.83.2 attempt_01，部署前拒绝`。

### 4.2 远端命令（与 v0.83.1、v0.83.2 相同）

```text
ssh -i C:\Users\12254\.ssh\id_ed25519 -o BatchMode=yes -o StrictHostKeyChecking=yes -o UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts -o HostKeyAlgorithms=ssh-ed25519 -o ConnectTimeout=15 thsxw@10.4.42.243 /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -I -
```

- **stdin**：`PAYLOAD_B64 = '<payload JSON 的 base64>'\n`，后接 `remote_c2_v4_1.py`（v0.83.3）全文。
- **本地超时**：5 h。

**按当前绑定文件算出的 stdin SHA**：载荷与 v0.83.2 相同，只是远端脚本不同。

| 模式 | stdin SHA-256 | 字节 |
|---|---|---:|
| deploy | `6e750e276177bf2b1c30f9bd83ba192324282aaec28cfbfb05927a6948de524e` | 776,783 |
| preflight | `5832e00d3e73252c4608b7511047f014aca167e194fbefc19711c7d23a856385` | 97,003 |
| launch | `2db148df347a7df4f103c6771a48f9cbc87662465c0b3de0690429fe01f6f647` | 96,999 |

- **对照**：v0.83.2 的 deploy stdin 为 `8c8a0d22…`，只用于核验旧记录 attempt_01。
- **launch 全部成立时**，远端执行的启动命令不变：

```text
<cfg python> -B -I P/code/task_CL83_h5_serial_v4_1/serial_driver.py launch C/serial_config_c2_v4_1.json b8515647266b414ea9187e349760f9d7c1661baf90eb123cac81ebe6e58c451f train-s02-batch-0002 train-s02-batch-0001
```

- **轮询**：`python -B -I -S -`，stdin 为 `poll_c2.py` 的 `POLL` 脚本（未改）。
- **退出码**：与 v0.83.2 相同。
  - deploy：3 = 部署前拒绝，4 = 写入失败，0 = 部署且全部成立，5 = 部署但判据不全；
  - preflight：0 / 3；
  - launch：3 = 未启动，0 = 已启动，5 = 启动命令失败。

---

## 5. 测试结果（夹具测试 / 快照演练）

### 5.1 进程扫描 `tests\test_proc_scan.py`：105/105 PASS

**fixture 改动**（相对 v0.83.2，只有这一处）：
- `FakeFS` 增加 `exe_stat()`，从表中的 `exe_stat` 取值；
- 基准 user manager 的运行文件 `st_uid` 为 0。

v0.83.2 的 42 例**期望都未改，全部通过**。

**新增 63 例 D-k**：每个停止例都核对 `failed` **恰好**等于所改的那一项。

| 组 | 用例数 | 结果 |
|---|---:|---|
| 服务器实测形态：父 exe `…systemd (deleted)`，其余取阶段 B 的值，`st_uid` 0 | 1 | **豁免成立，扫描通过**。`exe_form = deleted`；历史对照 pid、start_ticks、ppid 全等 |
| 同上，`st_uid` 1000090 或 1 | 2 | 停止，`failed == ['parent_exe_target_root_owned']` |
| 四种允许值各配 `st_uid` 0（附注 (a)） | 4 | 全部豁免成立；`exe_form` 分别为 plain、plain、deleted、deleted |
| 四种允许值各配 `st_uid` 非 0 | 4 | 全部停止，只因属主 |
| `st_nlink` 为 0 或 2（只登记） | 2 | 豁免成立，值已记录 |
| 后缀与前后字符变体（各 × 2 条基础路径）：无空格、尾随空格、`(deleted)` 两次、全角括号、`(DELETED)`、前导空格、两个空格、制表符、尾随换行、全角空格、尾随 `/` | 22 | 全部停止，`failed == ['parent_exe_is_system_systemd']`，`exe_form` 为 `null` |
| 其他路径加 ` (deleted)`：`/home/thsxw/…`、`/tmp/…`、`systemd-x`、`/usr/local/lib/…`、`/usr/bin/…`、相对路径、含 `..` | 7 | 全部停止，只因路径（运行文件为 root） |
| 路径与属主同时不符 | 1 | 两项都失败 |
| stat 失败：EACCES、ENOENT、EIO，以及无 `st_uid` | 4 | 停止，只因属主；记录 `exe_stat_error` 为 `denied`、`gone`、`error:OSError` |
| 路径名是系统路径，但运行文件属非 root | 1 | 停止 |
| 四值正确，其余条件之一不满足：PPID ≠ 1、无 `--user`、父 cgroup 为 session scope、子 cgroup 不同、父子关系变化、父 start_ticks 变化、子 start_ticks 变化、父非本账号、父 fd 不可读、父晚于子启动 | 10 | 全部停止，`failed` 恰为该项 |
| 父进程不存在 | 1 | 停止（含 `parent_alive`、`parent_exe_target_root_owned`） |
| 两个同形态 `(sd-pam)` | 1 | 停止，加 `more_than_one_sd_pam`，两个都不豁免 |
| 可读内容命中：子 cwd 在目标根、子 fd 在项目根、父 fd 在目标根 | 3 | 全部停止；前两例 `failed` 为空，仍因引用 / 项目进程停止 |

12 项其他条件中，`cmdline_exactly_(sd-pam)` 不能单独失败：候选本身就按这一条筛选，不满足的进程不会成为候选，而是直接按规则 4 停止。这一点由 v0.83.2 原有的两例覆盖（`(sd-pam) x`、`sd-pam`）。其余 11 项都已逐项覆盖。

### 5.2 判据与启动边界 `tests\test_decide_c2_v4_1.py`：6/6 组 PASS

- 61 个变体，每个恰好只让指定集合失败；35 项判据每项至少失败一次。
- v0.83.2 的 58 个变体期望未改。
- 新增 3 个变体：

| 变体 | 结果 |
|---|---|
| `dk_server_form_deleted_root_owned` | 全部成立 |
| `dk_server_form_deleted_not_root_owned` | 恰两项进程判据失败 |
| `dk_suffix_variant_no_space` | 恰两项进程判据失败 |

- 启动边界 10 例与 v0.83.2 相同；真实 `launch()` 的 argv 末段仍恰为 `0002 0001`。
- 15 个 v4 函数仍逐字相同。

### 5.3 编排 `tests\test_runner_retry.py` 17/17 PASS；跨版本 `tests\test_cross_version.py` 34/34 PASS

**test_runner_retry**：17 例对应 v0.83.2 的 17 例，只按 §1(b)(c) 改了两处。
- `test_first_deploy_runs_and_records`：版本为 v0.83.3；`PAYLOAD.json` 与 `attempt.json` 都记 `deploy_attempt_over_versions = 2` 与「总第 2 次…」；`prior_version_check.problems == []`。
- `test_approval_lines_are_v0_83_2` 改名为 `…_v0_83_3`：v0.83.3 的三条授权行；以下 5 条一律被拒，不 SSH：
  - v0.83.1 的 deploy 行；
  - v0.83.2 的 deploy、deploy 第 2 次、preflight、launch 行。
- 其余 15 例与 v0.83.2 相同，均通过；每次调用都对真实的 `V832\evidence\` 做了核对。

**test_cross_version**

| 用例 | 结果 |
|---|---|
| 真实 `V832\evidence\`（只读）→ deploy、preflight、launch | 三种模式都放行，各 SSH 1 次（假 SSH）；judge 为 `own (byte-identical to v0.83.2 6940244a …)`；deploy 记「总第 2 次」，launch 记两个版本合计第 1 次 |
| 真实证据的临时副本 | 放行 |
| 副本中 6 个文件逐一改动（各追加 1 字节） | 6 例，每例在三种模式下都拒绝，不 SSH，不建证据目录 |
| 副本中 6 个文件逐一删除 | 6 例，同上 |
| `attempt_01` 多一个文件；缺 `attempt_01`；缺 `deploy/`；缺整个 evidence | 4 例，同上 |
| 增加 `deploy\attempt_02`（空目录 / 完整复制）；`deploy\` 下多一个文件 | 3 例，同上 |
| 增加 `launch\`（空 / 含 `attempt_01`）；增加 `preflight\attempt_01` | 3 例，同上 |
| 换目录绕过：`launch_v2\attempt_01`；`local\attempt_01`；顶层未登记文件 | 3 例，同上 |
| `stdout.jsonl` 改为 `deployed: true` | 拒绝（SHA） |
| 绑定的 v0.83.2 runner 被改（临时副本） | 拒绝（SHA mismatch） |
| 本文件的判定函数源码被改（`own=` 注入） | 改用 v0.83.2 runner 中的函数；对真实 attempt_01 用旧 SHA 仍返回 `[]` |
| 判定函数 AST 比较 | `deploy_attempt_problems`、`strict_jsonl`、`WRITE_BRANCH` 与 v0.83.2 相同 |
| 用新 deploy stdin SHA `6e750e27…` 去验旧记录 | 得到 `stdin SHA differs`；用旧 SHA 得到 `[]`。工具只用旧 SHA |
| 本版本自身已有 `launch\attempt_01` | launch 拒绝（one-shot） |
| 用 v0.83.2 的「第 2 次」行 | 拒绝：须用 `批准 CL v0.83.3 阶段 B：deploy` |

每例结束后都核对：真实 `V832\evidence\` 的 38 个条目哈希不变。

### 5.4 真实内核 `tests\wsl_dk_real_kernel.py`：14/14 成立

环境：WSL Ubuntu-22.04，内核 6.18.33.2-microsoft-standard-WSL2，uid 1000，无 sudo。树为 `/var/tmp/cl833_dk`，已删除。

| 例 | 实测 |
|---|---|
| **A** 本用户复制的 `/usr/bin/sleep`，运行后删除 | readlink = `/var/tmp/cl833_dk/sleeper (deleted)`；`exe_stat`：`st_uid` 1000、`st_nlink` 0、`st_ino` 233123、`st_dev` 2096、`st_size` 35336、`st_mode` 0o100755。不在四值内，`st_uid` ≠ 0：**新规则因路径与属主均不符而拒绝** |
| A 的区分（附注 (c)） | 删除后把原路径改为指向 root 的 `/usr/bin/true` 的符号链接。此时：对 `/proc/<pid>/exe` 做 lstat 得到链接自身（S_IFLNK，uid 1000）；对去后缀的路径做 stat 得到 **uid 0**（ino 11752，另一个文件）；而 `exe_stat` 得到正在运行的那个文件（uid 1000，ino 233123）。三者不同，实现取的是第三种 |
| **B** 本用户复制的 `/bin/bash`，以 argv[0] `/lib/systemd/systemd`、带 `--user` 运行，子进程为不可转储、cmdline 恰为 `(sd-pam)` 的进程；复制件随后删除 | 真实 `/proc` 上的 `scan_processes`：候选不豁免，进入 `unreadable_same_account`。`failed` 为 `parent_exe_is_system_systemd`、`parent_exe_target_root_owned`、`parent_ppid_is_1`、`parent_cgroup_in_user_manager_service`。`--user` 条件成立（名字和参数都在，仍被拒）。记录的原始 exe 为 `/var/tmp/cl833_dk/systemd (deleted)`，`exe_stat.st_uid` 1000、`st_nlink` 0，`exe_form` 为 `null` |
| **C** 本用户运行 root 所属的 `/usr/bin/sleep` | `exe_stat.st_uid` 0，而 lstat 链接得到 uid 1000：stat 确实跟随了链接 |
| **D** WSL 中是否有本用户的 `systemd --user` | **没有**。PID 1 为 `/init`，其 exe readlink 被拒（EACCES）。所以无法对真实的 user manager 做两项检查 |

### 5.5 WSL 演练 `tests\rehearse_c2_tools_wsl.py`：W0–W10 全部 PASS

与 v0.83.2 的同名例逐项相同（树为 `/var/tmp/cl833_c2`，已删除）。

W9 增记父进程运行文件的 stat：伪 user manager 实际运行的是 root 所属的 `/usr/bin/python3.10`，所以 `parent_exe_target_root_owned` 成立（`st_uid` 0，`st_nlink` 1）。W9 仍因路径、PPID、cgroup 三项停止，与 v0.83.2 相同。

### 5.6 回归：v0.83.2 与 v0.83.1 的全部测试，原样在新工具上重跑

运行的是 `tests_v0832\`、`tests_v0831\` 中与原件逐字节相同的副本。结果逐项如下：

| 原测试 | 结果 | 未过的用例与依据 |
|---|---|---|
| v0.83.2 `test_proc_scan.py`（42 例） | 37 PASS，5 未过 | 未过的 5 例：`sd_pam_companion_of_real_user_manager_exempt`、`sd_pam_with_the_10_24_identity_exempt_comparison_equal`、`sd_pam_other_identity_exempt_comparison_differs`、`sd_pam_cgroup_v1_name_systemd_line_accepted`、`sd_pam_exempt_but_other_ssh_session_still_stops`。每例的 `failed` 都**恰为** `['parent_exe_target_root_owned']`。原因：v0.83.2 的 FakeFS 没有 `exe_stat()`，调用时报 `AttributeError`，记为 `exe_stat_error: error:AttributeError`。按 **D-k**「stat 失败即不成立」，豁免不再成立。第 5 例的期望是"豁免，只因另一 SSH 会话而停"，现在是两者都停。补上 `exe_stat` 后（§5.1），这 5 例在新测试中都按原期望通过 |
| v0.83.2 `test_decide_c2_v4_1.py`（6 组） | 5/6 组 PASS | 未过的 1 个变体：`sd_pam_companion_of_real_user_manager` 期望全部成立，现为两项进程判据失败。原因与上同（D-k，伪 /proc 无 stat）。其余 57 个变体、启动边界、复用比较都通过 |
| v0.83.2 `test_runner_retry.py`（17 例） | 15 PASS，2 未过 | `test_first_deploy_runs_and_records`：断言 `tool_version == 'cl-v0.83.2'`，现为 v0.83.3（**§1(c)**）。`test_approval_lines_are_v0_83_2`：断言 v0.83.2 的授权行，现为 v0.83.3（**§1(c)**）。其余 15 例（重试、拒绝、launch 一次性、preflight 可重复）全部通过，且每次都经过 D-l 核对 |
| v0.83.2 `test_unchanged_vs_v0831.py` | 远端 PASS、轮询 PASS、v4 复用 PASS；编排 FAIL | 它以 v0.83.2 时的预期集合比较 v0.83.1。新编排多出 `top_segments`、`prior_judge`、`prior_version_problems`、`across_versions` 四个函数，都是 **D-l** 所加，所以集合不等。本版本的对应测试是 `test_unchanged_vs_v0832.py`（PASS） |
| v0.83.2 `rehearse_c2_tools_wsl.py` | W0–W10 全部 PASS | 树为 `/var/tmp/cl832_c2`，已删除 |
| v0.83.2 `run_regression.py`；v0.83.1 `run_regression.py` | 输出均为 `aa40deee…` | 与 v0.83.1、v0.83.2 原输出相同 |
| v0.83.2 `check_untouched.py` | 未运行 | 绑定的是 v0.83.2 开工快照，由本版本扩展版代替（§7） |
| v0.83.1 `test_proc_scan.py`（20 例） | 20/20 PASS | 输出 `d23ee203…` 与 v0.83.1 原证据、v0.83.2 回归输出**逐字节相同**。v0.83.1 的 `(sd-pam)` 例本来就停止（伪父进程不满足真实 user manager 的条件），新规则不改变它 |
| v0.83.1 `test_decide_c2_v4_1.py` | 6/6 PASS | — |
| v0.83.1 `rehearse_c2_tools_wsl.py` | W0–W8 全部 PASS | 树为 `/var/tmp/cl831_c2`，已删除 |
| v0.83.1 `check_untouched.py` | 未运行 | 同上，由扩展版代替 |

**期望改变的范围**：
- 原样重跑中未过的共 9 例：D-k 6 例，即 5 个扫描例加 1 个判据变体；§1(c) 2 例；D-l 1 例，即逐函数比较中的编排部分。
- 本版本自己的测试（`tests\`）中，v0.83.2 原有用例**没有改变期望**，只改了 fixture（`exe_stat`）以及 §1(c) 的版本号与授权行。

### 5.7 逐函数比较 `tests\test_unchanged_vs_v0832.py`：PASS

| 文件 | 改 | 新增 | 删 | 相同 | 文件逐字节相同 |
|---|---|---|---|---:|---|
| `remote_c2_v4_1.py` | `ProcFS`、`companion_first_look`、`user_manager_companion`、`TOOL_VERSION`、`USER_MANAGER_EXES` | `EXE_STAT_FIELDS` | 无 | 37 | 否 |
| `run_c2_v4_1.py` | `run_mode`、`TOOL_VERSION`、`APPROVALS` | `top_segments`、`prior_judge`、`prior_version_problems`、`across_versions`、`PRIOR_DIR`、`PRIOR_EV`、`PRIOR_RUNNER`、`PRIOR_ATTEMPT`、`PRIOR_STDIN_SHA`、`PRIOR_LOCAL`、`PRIOR_SAME` | 无 | 37 | 否 |
| `poll_c2.py` | 无 | 无 | 无 | 11 | **是** |

两份脚本的模块 docstring 都有改动：首行版本号，加一段 v0.83.3 说明。

---

## 6. 局限与阻点（未放宽）

**L1. 服务器上父进程运行文件的 stat 从未实测。**
- 阶段 B 只记录了 readlink（`/usr/lib/systemd/systemd (deleted)`），没有 `st_uid`、`st_nlink` 等。
- 推断（未验证）：被 apt 等替换的系统二进制，原 inode 属 root，所以 `st_uid` 应为 0，`st_nlink` 可能为 0。
- 推断（未验证）：`/proc/<pid>/exe` 的 stat 与 readlink 所需权限相同；阶段 B 中父进程的 exe 可读，所以 stat 也应可读。
- 若服务器上 stat 失败或 `st_uid ≠ 0`，部署前检查不成立，工具按设计停止并报告。`user_manager_companion[*].parent.exe_stat` 或 `exe_stat_error` 会写明实际值。

**L2. 豁免成立的路径只在伪 `/proc` 上验证过。**
- WSL 没有 `systemd --user`（§5.4 D），本地无法构造真实的 root 所属 user manager。
- 真实内核上验证过的部分：
  - `(deleted)` 后缀的实际格式（一个半角空格加 `(deleted)`）；
  - 已删除文件的 `exe_stat` 给出的是运行中的那个文件（`st_nlink` 0）；
  - stat 跟随链接，且与 lstat、去后缀路径的结果不同；
  - 不符时拒绝。

**L3. 「(deleted)」的成因未闭合。**
- 按附言，本工具不把它当作 apt 升级的证明，也不据此推断进程正常。
- 条件只是"四个精确字符串之一，且运行文件属 root"，加上原有 12 项。

**L4. v0.83.2 的旧工具仍在磁盘上。**
- 按裁定它已停用，但文件可执行。
- 若有人再运行它并产生 `attempt_02` 或 `launch\` 等，v0.83.3 将在所有模式下永久拒绝（D-l 设计如此），须另行裁定。

**L5. 其他 SSH 登录、tmux、空闲 shell 仍会阻断。**
- 与 v0.83.2 相同，须在阶段 B / C 前由使用者退出。工具不 kill。

---

## 7. 未改动核对（`evidence\untouched_check.json`）

基准是开工时（读完提示与附言、改任何文件之前）对 6 个目录取的全量 SHA，`evidence\START_SNAPSHOT.sha256`，共 270 个文件。

| 目录 | 文件数 | 结果 |
|---|---:|---|
| `T5\cl75_driver_v4\` | 138 | 逐字节相同，无新增 / 缺失 / `__pycache__`；勘误 `ERRATUM_SERIAL_RUN_REPORT_v4_r1.md` 仍为 `ad8b49f5b0c039a95a23017fe297125ef48592d8e772530f08dfc24a240c1016` |
| `T5\cl83_driver_v4_1\` | 34 | 逐字节相同 |
| `T5\cl81_c2_resume\` | 13 | 逐字节相同 |
| `T5\cl83_1_c2_tools\` | 29 | 逐字节相同；`REPORT.md` 仍为 `29e6b165…` |
| `T5\cl83_2_c2_tools\` | 52 | 逐字节相同；`REPORT.md` 与三个工具 SHA 如 §0；`evidence\` 条目仍为 `deploy, local, regression, regression_v0831, untouched_check.json, wsl`；`deploy\` 下仍只有 `attempt_01`，6 个文件 SHA 全部相符 |
| `T5\cl83_stage_b\` | 4 | 逐字节相同；`STAGE_B_REPORT.md`、扫描 jsonl 的 SHA 如 §0 |

`T5` 各顶层目录与 `OUT\` 下都没有 `__pycache__`：所有运行都用了 `python -B`，测试中设置 `sys.dont_write_bytecode`，v0.83.2 runner 用 `exec` 载入。新工作只写 `OUT\` 与上述 WSL 临时目录，后者均已删除。

---

## 8. 未决项（待裁定）

| # | 事项 |
|---|---|
| D-m | **登记的本地测试证据名单**：`PRIOR_LOCAL` 为 `local`、`regression`、`regression_v0831`、`wsl`、`untouched_check.json`，即提示 §1(b) 所列。`V832\evidence\` 下出现名单外的任何条目，都按"未登记"拒绝，名单内目录中出现 `attempt_*` 也拒绝。若用户本意是只排除 `launch`、`preflight` 与 `attempt_*`，以用户说明为准 |
| D-n | **判定函数的比较范围**：除提示点名的 `deploy_attempt_problems` 外，还比较了它所依赖的 `strict_jsonl` 与 `WRITE_BRANCH`。三者任一不同，都改用 v0.83.2 runner 载入的函数。这比提示更严，结果不放宽 |
| D-o | **v0.83.3 内的 deploy 重试**：对本版本前次尝试的判定（同一 stdin、退出码 3 等）沿用 v0.83.2 的闸门，未改。授权行中的 n 是 v0.83.3 内的序号；证据另记两个版本合计的序号（n + 1） |
| D-p | **`poll_c2.py` 原样保留**：docstring 仍写 v0.83.2，代码中没有版本相关逻辑。它从 `OUT\evidence\launch\` 读取启动记录，launch 一次性已由编排按两个版本合计保证 |

v0.83.2 的 D-g 已由本次 D-k 裁定，D-i 已由 D-l 裁定。D-h（cgroup 条件）、D-j（launch 一次性口径）不变。

---

## 9. 停止点

本报告交付后停止。下列事项各自另批：
- **阶段 B**：v0.83.3 deploy，一次 SSH，授权行 `批准 CL v0.83.3 阶段 B：deploy`。这是累计第 2 次 deploy 尝试。v0.83.2 的「第 2 次」行不能使用。
- **阶段 C**：v0.83.3 launch 一次，加 `poll_c2.py` 只读轮询。

执行前，本账号的其他 SSH 登录、tmux 与空闲 shell 须由使用者自行退出。

---

## 附录 A：三个工具相对 v0.83.2 的 diff 全文（`DIFF_tools_v0832_to_v0833.diff`）

`poll_c2.py` 与 v0.83.2 逐字节相同，diff 为空。

```diff
--- cl83_2_c2_tools/remote_c2_v4_1.py (v0.83.2)
+++ cl83_3_c2_tools/remote_c2_v4_1.py (v0.83.3)
@@ -1,4 +1,4 @@
-"""CL v0.83.2 C-2 server side for driver v4.1 (stdin to python -B -I -; the runner prepends PAYLOAD_B64).  One mode per
+"""CL v0.83.3 C-2 server side for driver v4.1 (stdin to python -B -I -; the runner prepends PAYLOAD_B64).  One mode per
 call (PAYLOAD['mode']), one SSH per call.  -B keeps bytecode out of the code dir, -I keeps the user site / environment
 out; no -S: the deployed v4_rules (imported by the driver's load_config / start_problems) needs numpy.
   deploy     pre-deploy criteria (target code dir absent, config file absent, control dir = expected state, payload =
@@ -17,7 +17,12 @@
 v0.83.2 (approval note 19:50): one structural exception in the scan -- the user manager's companion `(sd-pam)` of this
 account (user_manager_companion): its unreadable items are recorded instead of stopping, everything readable is still
 read and checked against the target roots; at most one such process; no PID binding (the 10/24 identity is a
-comparison only).  ProcFS gains cgroup(); the identity rows carry the tool version."""
+comparison only).  ProcFS gains cgroup(); the identity rows carry the tool version.
+v0.83.3 (approval note 21:33, D-k): the parent's exe readlink may be either system systemd path, each also with exactly
+the suffix ` (deleted)` (four strings, nothing stripped or matched loosely), and the file the parent is running --
+stat of /proc/<ppid>/exe, following the link -- must be owned by root (new check parent_exe_target_root_owned; a
+failed stat does not hold).  Recorded only: the raw exe string, its form (plain / deleted), st_uid, st_nlink, st_ino,
+st_dev, st_size, st_mode.  ProcFS gains exe_stat()."""
 import base64
 import hashlib
 import json
@@ -34,8 +39,11 @@
 FIXED_START, FIXED_THROUGH = 'train-s02-batch-0002', 'train-s02-batch-0001'  # D4: the formal launch arguments
 PLAN = ('train-s02-batch-0002', 'train-s02-batch-0003', 'train-s02-batch-0004', 'train-s02-batch-0005', 'train-s02-batch-0001')
 MODES = ('deploy', 'preflight', 'launch')
-TOOL_VERSION = 'cl-v0.83.2'
-USER_MANAGER_EXES = ('/usr/lib/systemd/systemd', '/lib/systemd/systemd')  # the system systemd binary (readlink of exe)
+TOOL_VERSION = 'cl-v0.83.3'
+# the system systemd binary (readlink of exe), plain or unlinked since the process started (D-k: exact strings only)
+USER_MANAGER_EXES = ('/usr/lib/systemd/systemd', '/lib/systemd/systemd',
+                     '/usr/lib/systemd/systemd (deleted)', '/lib/systemd/systemd (deleted)')
+EXE_STAT_FIELDS = ('st_uid', 'st_nlink', 'st_ino', 'st_dev', 'st_size', 'st_mode')
 SD_PAM_HISTORY = {'pid': 1722555, 'start_ticks': 529841779, 'ppid': 1722553,
                   'source': 'task_D_v0_40 PREFLIGHT_BLOCKER.md 84a7753a / PROC_PREFLIGHT_RAW.json b34a0ad6 (2026-10-24)'}
 
@@ -299,6 +307,12 @@
     def cgroup(self, pid):
         return open('%s/%d/cgroup' % (self.root, pid)).read()
 
+    def exe_stat(self, pid):
+        """stat following the link /proc/<pid>/exe: the file the process is running, also when it has been unlinked
+        (not lstat of the link, not the path with ` (deleted)` stripped)."""
+        st = os.stat('%s/%d/exe' % (self.root, pid))
+        return {k: getattr(st, k) for k in EXE_STAT_FIELDS}
+
 
 def err_kind(exc):
     if isinstance(exc, (FileNotFoundError, ProcessLookupError)):
@@ -398,11 +412,17 @@
 
 
 def companion_first_look(fs, pid, st):
-    """First reads for a `(sd-pam)` candidate: its parent (stat, uids, every item) and both cgroups."""
+    """First reads for a `(sd-pam)` candidate: its parent (stat, uids, every item, stat of the running exe) and both
+    cgroups."""
     ppid = st['ppid']
     pst = fs.stat(ppid)
     look = {'parent_pid': ppid, 'parent_stat': pst, 'parent_uids': fs.uids(ppid) if pst else None,
-            'parent_items': read_items(fs, ppid) if pst else {}}
+            'parent_items': read_items(fs, ppid) if pst else {}, 'parent_exe_stat': None}
+    if pst:
+        try:
+            look['parent_exe_stat'] = fs.exe_stat(ppid)
+        except Exception as exc:
+            look['parent_exe_stat_error'] = err_kind(exc)
     for who, p in (('child', pid), ('parent', ppid)):
         try:
             look[who + '_cgroup'] = cgroup_path(fs.cgroup(p))
@@ -417,9 +437,11 @@
     account's real user manager only if all hold, the stability items re-read at the end of the scan.  The parent is
     the real user manager not by a name: its exe resolves to the system systemd binary, its cmdline has `--user`, it is
     a child of pid 1, fully readable, of this account, and its cgroup is this account's user@<uid>.service, the same
-    cgroup as the child's; parent / child start ticks and the parent-child relation unchanged."""
+    cgroup as the child's; parent / child start ticks and the parent-child relation unchanged.
+    v0.83.3 (D-k): the exe readlink is one of the four USER_MANAGER_EXES strings and the running file is owned by root."""
     pst, pitems = look['parent_stat'], look['parent_items']
     pexe = pitems.get('exe') if isinstance(pitems.get('exe'), str) else None
+    pxst = look.get('parent_exe_stat')
     pcmd = pitems.get('cmdline') if isinstance(pitems.get('cmdline'), list) else None
     service = '/user.slice/user-%d.slice/user@%d.service' % (own_uid, own_uid)
     pcg = look.get('parent_cgroup')
@@ -430,6 +452,7 @@
         'parent_same_account': bool(look['parent_uids']) and look['parent_uids'][1] == own_uid,
         'parent_fully_readable': pst is not None and not any(isinstance(v, dict) and 'error' in v for v in pitems.values()),
         'parent_exe_is_system_systemd': pexe in USER_MANAGER_EXES,
+        'parent_exe_target_root_owned': isinstance(pxst, dict) and pxst.get('st_uid') == 0,
         'parent_cmdline_has_--user': bool(pcmd) and '--user' in pcmd,
         'parent_ppid_is_1': pst is not None and pst['ppid'] == 1,
         'parent_started_before_child': pst is not None and pst['start_ticks'] <= rec['start_ticks'],
@@ -443,6 +466,8 @@
                for k, v in (('pid', rec['pid']), ('start_ticks', rec['start_ticks']), ('ppid', rec['ppid']))}
     return {'ok': all(checks.values()), 'checks': checks, 'failed': sorted(k for k, v in checks.items() if not v),
             'parent': {'pid': look['parent_pid'], 'exe': pexe, 'cmdline': pcmd, 'ppid': pst and pst['ppid'],
+                       'exe_form': (None if pexe not in USER_MANAGER_EXES else 'deleted' if pexe.endswith(' (deleted)') else 'plain'),
+                       'exe_stat': pxst, 'exe_stat_error': look.get('parent_exe_stat_error'),
                        'start_ticks': pst and pst['start_ticks'], 'uids': look['parent_uids'], 'cgroup': pcg,
                        'unreadable': sorted(k for k, v in pitems.items() if isinstance(v, dict) and 'error' in v)},
             'child_cgroup': look.get('child_cgroup'), 'cgroup_errors': {k: look[k] for k in ('child_cgroup_error', 'parent_cgroup_error') if k in look},
--- cl83_2_c2_tools/run_c2_v4_1.py (v0.83.2)
+++ cl83_3_c2_tools/run_c2_v4_1.py (v0.83.3)
@@ -1,4 +1,4 @@
-"""CL v0.83.2 C-2 local runner for driver v4.1: ONE ssh per call, one mode per call.
+"""CL v0.83.3 C-2 local runner for driver v4.1: ONE ssh per call, one mode per call.
 argv: <deploy|preflight|launch> "<approval line>"   (the line must equal approval_line(mode, n); it is written to the
 evidence together with the attempt number n)
 Attempt gates (v0.83.2, approval note 19:50 item 2; every earlier attempt dir is kept, nothing is overwritten):
@@ -10,9 +10,17 @@
              output, an unclear result -- refuses (exit 255 with no output is NOT taken as "never connected").
   launch     one-shot: any earlier launch attempt dir, whatever its outcome, refuses.
   preflight  may be repeated.
+v0.83.3 (approval note 21:33, D-l): before any SSH, in every mode, the v0.83.2 history is checked read-only
+(prior_version_problems): cl83_2_c2_tools/evidence holds exactly the registered deploy/attempt_01 (6 files, full SHAs
+bound) and, apart from it, only the local test evidence; deploy_attempt_problems -- byte-identical to v0.83.2 (checked
+on the AST source segments, otherwise loaded from the bound v0.83.2 runner) -- returns [] for it with the OLD stdin SHA
+8c8a0d22...  Anything else (a changed or missing file, attempt_02, launch/, preflight/, any other attempt entry)
+refuses.  This version's own attempts are numbered from 1 in its own evidence/; its deploy attempts carry the count
+over both versions (attempt 1 = the 2nd deploy attempt in all); launch is one-shot over both versions.
 Server side: remote_c2_v4_1.py (stdin; python -B -I -, site-packages needed for numpy).  The payload is built only from
 bound local files, each SHA-checked here (see build_payload); deploy adds the file contents.  SSH parameters as in
 v4 stage B / C: -i, BatchMode=yes, StrictHostKeyChecking=yes."""
+import ast
 import base64
 import datetime
 import hashlib
@@ -29,9 +37,22 @@
 R2 = T5 / 'cl61_h5_contract/stage1r2/code'
 P = '/mnt/disk1/thsxw/unitraj_av2_v1'
 REMOTE_SCRIPT = HERE / 'remote_c2_v4_1.py'
-TOOL_VERSION = 'cl-v0.83.2'
-APPROVALS = {'deploy': '批准 CL v0.83.2 阶段 B：deploy', 'preflight': '批准 CL v0.83.2 只读预检：preflight',
-             'launch': '批准 CL v0.83.2 阶段 C：launch'}
+TOOL_VERSION = 'cl-v0.83.3'
+APPROVALS = {'deploy': '批准 CL v0.83.3 阶段 B：deploy', 'preflight': '批准 CL v0.83.3 只读预检：preflight',
+             'launch': '批准 CL v0.83.3 阶段 C：launch'}
+# D-l: the v0.83.2 history (read only)
+PRIOR_DIR = T5 / 'cl83_2_c2_tools'
+PRIOR_EV = PRIOR_DIR / 'evidence'
+PRIOR_RUNNER = (PRIOR_DIR / 'run_c2_v4_1.py', '6940244a76497206ebbc9db1cc16314a4dd1bbd701cccd27b6a9955af0cd238c')
+PRIOR_ATTEMPT = {'PAYLOAD.json': 'a2ab1dc24076c44a1555ad93e71f84a06e062f74a5de94523457ccd6547cda42',
+                 'SSH_EXIT.json': '7bb5f0eeb0099c1cb42acbabbbebdfe659fc2c947f52fa2292445d436cf4881e',
+                 'attempt.json': '03d0363a1a09dc49cd4aa944568ab58332a0851c2206b6c8ce14e8cc9f1adfbd',
+                 'stderr.raw': 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855',
+                 'stdin.sha256': 'be18e3d38d0aa49f487445e4fdb97806bfa9af40d1b300fa41c577e1c323b7f1',
+                 'stdout.jsonl': 'd3e0826efba7752a91b7bd4b921347144c506bb4b0c51b081e46f842ba220510'}
+PRIOR_STDIN_SHA = '8c8a0d224ecaaab9f101605d51d2fba891c8c6345640903d313d9119f131395f'
+PRIOR_LOCAL = ('local', 'regression', 'regression_v0831', 'wsl', 'untouched_check.json')  # local test evidence, not attempts
+PRIOR_SAME = ('deploy_attempt_problems', 'strict_jsonl', 'WRITE_BRANCH')  # the judge and what it uses
 WRITE_BRANCH = ('code_deployed', 'config_written', 'deploy_failed', 'deploy_verified', 'preflight_verdict',
                 'launch_command', 'driver_started')
 SSH = ['ssh', '-i', r'C:\Users\12254\.ssh\id_ed25519', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes',
@@ -284,11 +305,93 @@
     return n, problems
 
 
-def run_mode(argv, ssh=None, ev_root=None):
-    """One call: gate, then one SSH (injectable for tests), then every evidence file of the attempt."""
+def top_segments(src, names):
+    """Source segments of the named top-level functions / assignments (None for an absent name)."""
+    out = dict.fromkeys(names)
+    for n in ast.parse(src).body:
+        key = n.name if isinstance(n, (ast.FunctionDef, ast.ClassDef)) else \
+            n.targets[0].id if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name) else None
+        if key in out:
+            out[key] = ast.get_source_segment(src, n)
+    return out
+
+
+def prior_judge(prior_runner=None, own=None):
+    """(deploy_attempt_problems to judge the v0.83.2 attempt with, how): this file's own when it and what it uses are
+    byte-identical to the bound v0.83.2 runner, otherwise the v0.83.2 runner's own, loaded read-only (no bytecode).
+    own: the source to compare instead of this file (tests only)."""
+    path, want = prior_runner or PRIOR_RUNNER
+    raw = path.read_bytes()
+    if sha(raw) != want:
+        raise SystemExit('SHA mismatch: %s' % path)
+    old = top_segments(raw.decode('utf-8'), PRIOR_SAME)
+    if all(old.values()) and top_segments(own or Path(__file__).read_text(encoding='utf-8'), PRIOR_SAME) == old:
+        return deploy_attempt_problems, 'own (byte-identical to v0.83.2 %s: %s)' % (want[:8], ', '.join(PRIOR_SAME))
+    ns = {'__name__': 'run_c2_v4_1_v0_83_2', '__file__': str(path)}
+    exec(compile(raw.decode('utf-8'), str(path), 'exec'), ns)
+    return ns['deploy_attempt_problems'], 'loaded from v0.83.2 %s (own copy differs)' % want[:8]
+
+
+def prior_version_problems(prior_ev=None, prior_runner=None):
+    """D-l: ([] = the v0.83.2 history is exactly the registered deploy attempt_01, proven a pre-deploy refusal; info).
+    Read only; judged with the OLD stdin SHA, never this version's."""
+    ev = prior_ev or PRIOR_EV
+    try:
+        judge, how = prior_judge(prior_runner)
+    except (SystemExit, Exception) as exc:
+        return ['v0.83.2 runner not usable as judge: %s' % exc], {'judge': None}
+    info = {'evidence': str(ev), 'judge': how, 'stdin_sha256': PRIOR_STDIN_SHA}
+    if not ev.is_dir():
+        return ['v0.83.2 evidence dir missing: %s' % ev], info
+    problems = []
+    for name in ('launch', 'preflight'):
+        if (ev / name).exists():
+            problems.append('v0.83.2 %s/ exists (%s)' % (name, 'launch is one-shot over both versions' if name == 'launch' else 'not registered'))
+    other = sorted(p.name for p in ev.iterdir() if p.name not in ('deploy', 'launch', 'preflight') + PRIOR_LOCAL)
+    if other:
+        problems.append('v0.83.2 evidence has unregistered entries: %s' % other)
+    stray = sorted(p.relative_to(ev).as_posix() for p in ev.rglob('attempt_*') if p.relative_to(ev).as_posix() != 'deploy/attempt_01')
+    if stray:
+        problems.append('v0.83.2 attempt entries other than deploy/attempt_01: %s' % stray)
+    a = ev / 'deploy' / 'attempt_01'
+    if not (ev / 'deploy').is_dir() or not a.is_dir():
+        return problems + ['v0.83.2 deploy/attempt_01 missing'], info
+    names = sorted(p.name for p in (ev / 'deploy').iterdir())
+    if names != ['attempt_01']:
+        problems.append('v0.83.2 deploy/ holds %s, not exactly [attempt_01]' % names)
+    files = sorted(p.name for p in a.iterdir())
+    if files != sorted(PRIOR_ATTEMPT):
+        problems.append('v0.83.2 deploy/attempt_01 holds %s, not exactly the 6 registered files' % files)
+    for name, want in sorted(PRIOR_ATTEMPT.items()):
+        got = sha((a / name).read_bytes()) if (a / name).is_file() else None
+        if got != want:
+            problems.append('v0.83.2 deploy/attempt_01/%s SHA %s, registered %s' % (name, got, want))
+    try:
+        problems += ['v0.83.2 deploy/attempt_01: %s' % p for p in judge(a, PRIOR_STDIN_SHA)]
+    except Exception as exc:
+        problems.append('v0.83.2 deploy/attempt_01 not judgeable: %r' % exc)
+    return problems, info
+
+
+def across_versions(mode, n):
+    """D-l: the attempt counted over v0.83.2 and v0.83.3 (v0.83.2: one deploy attempt, refused before deploying)."""
+    if mode == 'deploy':
+        note = ('总第 2 次 deploy 尝试；前次为 v0.83.2 attempt_01，部署前拒绝' if n == 1 else
+                '总第 %d 次 deploy 尝试；前次为 v0.83.2 attempt_01（部署前拒绝）与 v0.83.3 attempt_01..%02d' % (n + 1, n - 1))
+        return {'deploy_attempt_over_versions': n + 1, 'over_versions_note': note}
+    if mode == 'launch':
+        return {'launch_attempt_over_versions': n, 'over_versions_note': '两个版本合计第 %d 次 launch 尝试；v0.83.2 无 launch 尝试' % n}
+    return {}
+
+
+def run_mode(argv, ssh=None, ev_root=None, prior_ev=None):
+    """One call: the v0.83.2 history, the gate, then one SSH (injectable for tests), then every evidence file."""
     if len(argv) != 3 or argv[1] not in APPROVALS:
         raise SystemExit('usage: run_c2_v4_1.py <mode> "<approval line>"; modes: %s' % sorted(APPROVALS))
     mode, approval = argv[1], argv[2]
+    prior, prior_info = prior_version_problems(prior_ev)
+    if prior:
+        raise SystemExit('%s refused (v0.83.2 history): %s' % (mode, json.dumps(prior, ensure_ascii=False)))
     ev = (ev_root or HERE / 'evidence') / mode
     ev.mkdir(parents=True, exist_ok=True)
     payload = build_payload(mode)
@@ -303,7 +406,8 @@
     (adir / 'stdin.sha256').write_text(sha(script) + '\n', encoding='utf-8')
     (adir / 'PAYLOAD.json').write_text(json.dumps({**summary_payload(payload), 'remote_script_sha256': sha(REMOTE_SCRIPT.read_bytes()),
                                                    'runner_sha256': sha(Path(__file__).read_bytes()), 'tool_version': TOOL_VERSION,
-                                                   'approval_line': approval, 'attempt': n},
+                                                   'approval_line': approval, 'attempt': n, **across_versions(mode, n),
+                                                   'prior_version_check': {'problems': prior, **prior_info}},
                                                   indent=1, sort_keys=True, ensure_ascii=False), encoding='utf-8')
     start = datetime.datetime.now(datetime.timezone.utc)
     try:
@@ -312,7 +416,7 @@
     except subprocess.TimeoutExpired as exc:
         rc, out, err, note = None, exc.stdout or b'', exc.stderr or b'', 'local timeout'
     end = datetime.datetime.now(datetime.timezone.utc)
-    result = {'mode': mode, 'attempt': n, 'approval_line': approval, 'tool_version': TOOL_VERSION,
+    result = {'mode': mode, 'attempt': n, **across_versions(mode, n), 'approval_line': approval, 'tool_version': TOOL_VERSION,
               'local_clock_utc_start': start.isoformat(), 'local_clock_utc_end': end.isoformat(), 'exit_code': rc, 'note': note,
               'stdout_bytes': len(out), 'stderr_bytes': len(err), 'stderr_tail': err.decode('utf-8', 'replace')[-2000:],
               'stdin_sha256': sha(script)}
```

## 附录 B：改动过的测试相对 v0.83.2 的 diff 全文（`DIFF_tests_v0832_to_v0833.diff`）

新增的 `tests	est_cross_version.py`、`tests	est_unchanged_vs_v0832.py`、`tests\wsl_dk_real_kernel.py` 是新文件，SHA 见 §3。`tests	est_unchanged_vs_v0831.py` 不在 `tests\` 中，其原样副本在 `tests_v0832\`。`testsun_regression.py` 未改。

```diff
--- cl83_2_c2_tools/tests/test_proc_scan.py (v0.83.2)
+++ cl83_3_c2_tools/tests/test_proc_scan.py (v0.83.3)
@@ -1,4 +1,12 @@
-"""CL v0.83.2: unit tests of scan_processes (remote_c2_v4_1.py v0.83.2) against a fake /proc.
+"""CL v0.83.3: unit tests of scan_processes (remote_c2_v4_1.py v0.83.3) against a fake /proc.
+
+Derived from the v0.83.2 file (tests_v0832/test_proc_scan.py, unchanged copy kept): its 42 cases with one fixture
+change and no changed expectation, plus the D-k cases (prompt §2, approval note 21:33 items 2 and 4).
+  * FakeFS answers exe_stat() (stat of the running file of /proc/<pid>/exe) from the table key `exe_stat`; the
+    baseline user manager's running file is owned by root (st_uid 0);
+  * D-k: the stage B server values, the four allowed exe strings, the suffix and path variants, the owner, a failed
+    stat, the other conditions under the deleted form, visible references; each stop case changes one thing.
+CL v0.83.2:
 
 Derived from the v0.83.1 file (tests_v0831/test_proc_scan.py, unchanged copy kept): the same 20 cases, with two
 fixture changes and one changed expectation, plus the (sd-pam) cases of prompt §2 / approval note item 1.
@@ -54,8 +62,13 @@
     return p
 
 
+def exe_stat(uid=0, nlink=1, ino=2621530, dev=2049, size=1744592, mode=0o100755):
+    return {'st_uid': uid, 'st_nlink': nlink, 'st_ino': ino, 'st_dev': dev, 'st_size': size, 'st_mode': mode}
+
+
 def user_manager(**kw):
     p = proc('systemd', 1, 700, U, ['/lib/systemd/systemd', '--user'], exe='/usr/lib/systemd/systemd', cwd='/', cgroup=UM_CG)
+    p['exe_stat'] = exe_stat()
     p.update(kw)
     return p
 
@@ -130,6 +143,11 @@
     def cgroup(self, pid):
         return self._get(pid, 'cgroup')
 
+    def exe_stat(self, pid):  # v0.83.3: what os.stat (following the link) of /proc/<pid>/exe gives
+        if 'exe_stat' not in self.t.get(pid, {}):
+            raise FileNotFoundError(2, 'No such file')
+        return self._get(pid, 'exe_stat')
+
 
 def run(table, **kw):
     return scan_processes(FakeFS(table, **kw), SELF, U, P, TARGETS, DAEMON, WATCH)
@@ -180,6 +198,120 @@
     return c['exempt'] is False and cond in c['failed'] and pid in pids(r, 'unreadable_same_account')
 
 
+DELETED = '/usr/lib/systemd/systemd (deleted)'
+ALLOWED = ('/usr/lib/systemd/systemd', '/lib/systemd/systemd', '/usr/lib/systemd/systemd (deleted)', '/lib/systemd/systemd (deleted)')
+SERVER_CHILD, SERVER_UM = 1722555, 1722553
+
+
+def server_table(exe=DELETED, st=None, um=None, child=None):
+    """The stage B scan values (STAGE_B_process_scan_pre_deploy.jsonl ca1b65e4): parent 1722553 exe `exe`, cmdline
+    /lib/systemd/systemd --user, PPID 1, start 529841778; child 1722555 `(sd-pam)` start 529841779, cwd / exe / fd /
+    root denied; both cgroups .../user@1000090.service/init.scope.  st: the stat of the running file (default uid 0)."""
+    c = unreadable(proc('(sd-pam)', SERVER_UM, 529841779, U, ['(sd-pam)'], cgroup=UM_CG))
+    c.update(child or {})
+    t = with_({SERVER_CHILD: c}, drop=(UM,))
+    t[SERVER_UM] = user_manager(start=529841778, exe=exe, exe_stat=exe_stat() if st is None else st)
+    t[SERVER_UM].update(um or {})
+    return t
+
+
+def comp_of(r):
+    return next(c for c in companion(r) if c['pid'] == SERVER_CHILD)
+
+
+def exempt_ok(form=None):
+    def check(r):
+        c = comp_of(r)
+        assert c['exempt'] is True and c['failed'] == [] and c['checks']['parent_exe_target_root_owned'] is True, c['failed']
+        assert set(c['parent']['exe_stat']) == {'st_uid', 'st_nlink', 'st_ino', 'st_dev', 'st_size', 'st_mode'}
+        assert form is None or c['parent']['exe_form'] == form, c['parent']['exe_form']
+        assert not r['unreadable_same_account']
+    return check
+
+
+def stops_exactly(conds, extra=None):
+    def check(r):
+        c = comp_of(r)
+        assert c['exempt'] is False and c['failed'] == sorted(conds), c['failed']
+        assert SERVER_CHILD in pids(r, 'unreadable_same_account')
+        assert extra is None or extra(c) is not False
+    return check
+
+
+def dk_cases():
+    # the server form: exempt with a root-owned running file, stops with any other owner
+    case('dk_server_form_deleted_root_owned_exempt', server_table(), True,
+         lambda r: exempt_ok('deleted')(r) is None and comp_of(r)['parent']['exe'] == DELETED
+         and all(comp_of(r)['history_comparison'][k]['equal'] for k in ('pid', 'start_ticks', 'ppid')))
+    case('dk_server_form_deleted_owner_1000090_stops', server_table(st=exe_stat(uid=U)), False,
+         stops_exactly({'parent_exe_target_root_owned'}, lambda c: c['parent']['exe_stat']['st_uid'] == U))
+    case('dk_server_form_deleted_owner_1_stops', server_table(st=exe_stat(uid=1)), False, stops_exactly({'parent_exe_target_root_owned'}))
+    # the four allowed strings, each with st_uid 0 (approval note item 4; reviewer note (a))
+    for i, exe in enumerate(ALLOWED):
+        case('dk_allowed_%d_%s_root_owned_exempt' % (i + 1, exe.replace('/', '_').replace(' ', '_')), server_table(exe=exe), True,
+             exempt_ok('deleted' if exe.endswith(' (deleted)') else 'plain'))
+        case('dk_allowed_%d_%s_owner_not_root_stops' % (i + 1, exe.replace('/', '_').replace(' ', '_')), server_table(exe=exe, st=exe_stat(uid=U)), False,
+             stops_exactly({'parent_exe_target_root_owned'}))
+    # st_nlink is recorded only: 0 (unlinked) or 2 with a root-owned running file still exempt
+    case('dk_nlink_0_recorded_not_a_condition', server_table(st=exe_stat(nlink=0)), True,
+         lambda r: exempt_ok('deleted')(r) is None and comp_of(r)['parent']['exe_stat']['st_nlink'] == 0)
+    case('dk_nlink_2_recorded_not_a_condition', server_table(st=exe_stat(nlink=2)), True, exempt_ok('deleted'))
+    # suffix variants (both bases) and leading / trailing characters: each fails exactly the path condition
+    for base in ('/usr/lib/systemd/systemd', '/lib/systemd/systemd'):
+        for tag, exe in (('no_space', base + '(deleted)'), ('trailing_space', base + ' (deleted) '), ('twice', base + ' (deleted) (deleted)'),
+                         ('fullwidth_parens', base + ' （deleted）'), ('upper_case', base + ' (DELETED)'), ('leading_space', ' ' + base + ' (deleted)'),
+                         ('two_spaces', base + '  (deleted)'), ('tab', base + '\t(deleted)'), ('trailing_newline', base + ' (deleted)\n'),
+                         ('fullwidth_space', base + '　(deleted)'), ('plain_trailing_slash', base + '/')):
+            case('dk_suffix_%s_%s_stops' % (tag, base.replace('/', '_')), server_table(exe=exe), False,
+                 stops_exactly({'parent_exe_is_system_systemd'}, lambda c, exe=exe: c['parent']['exe'] == exe and c['parent']['exe_form'] is None))
+    # other paths with ` (deleted)` (root-owned running file, so only the path fails)
+    for tag, exe in (('home', '/home/thsxw/systemd (deleted)'), ('tmp', '/tmp/systemd (deleted)'), ('systemd_x', '/usr/lib/systemd/systemd-x (deleted)'),
+                     ('usr_local', '/usr/local/lib/systemd/systemd (deleted)'), ('usr_bin', '/usr/bin/systemd (deleted)'),
+                     ('relative', 'usr/lib/systemd/systemd (deleted)'), ('dotdot', '/usr/lib/systemd/../systemd/systemd (deleted)')):
+        case('dk_other_path_%s_deleted_stops' % tag, server_table(exe=exe), False, stops_exactly({'parent_exe_is_system_systemd'}))
+    case('dk_other_path_and_owner_both_fail', server_table(exe='/tmp/systemd (deleted)', st=exe_stat(uid=U)), False,
+         stops_exactly({'parent_exe_is_system_systemd', 'parent_exe_target_root_owned'}))
+    # the stat of the running file fails -> does not hold (recorded)
+    case('dk_exe_stat_denied_stops', server_table(st=DENIED), False,
+         stops_exactly({'parent_exe_target_root_owned'}, lambda c: c['parent']['exe_stat'] is None and c['parent']['exe_stat_error'] == 'denied'))
+    case('dk_exe_stat_gone_stops', server_table(st=GONE), False,
+         stops_exactly({'parent_exe_target_root_owned'}, lambda c: c['parent']['exe_stat_error'] == 'gone'))
+    case('dk_exe_stat_unexpected_error_stops', server_table(st=OSError(5, 'I/O error')), False,
+         stops_exactly({'parent_exe_target_root_owned'}, lambda c: c['parent']['exe_stat_error'] == 'error:OSError'))
+    case('dk_exe_stat_without_uid_stops', server_table(st={'st_nlink': 0}), False, stops_exactly({'parent_exe_target_root_owned'}))
+    # a fixture whose plain disk path would be root-owned but the RUNNING file is not: only exe_stat counts (the fake
+    # gives the implementation no other source; the real-kernel distinction is wsl_dk_real_kernel.py)
+    case('dk_running_file_not_root_although_path_name_is_system', server_table(st=exe_stat(uid=U, nlink=0)), False,
+         stops_exactly({'parent_exe_target_root_owned'}))
+    # the four strings right, one of the other conditions not (deleted form, root-owned running file)
+    case('dk_deleted_ppid_not_1_stops', server_table(um={'ppid': 2002}), False, stops_exactly({'parent_ppid_is_1'}))
+    case('dk_deleted_no_user_flag_stops', server_table(um={'cmdline': ['/lib/systemd/systemd', '--system']}), False,
+         stops_exactly({'parent_cmdline_has_--user'}))
+    case('dk_deleted_parent_cgroup_session_scope_stops', server_table(um={'cgroup': SESSION_CG}, child={'cgroup': SESSION_CG}), False,
+         stops_exactly({'parent_cgroup_in_user_manager_service'}))
+    case('dk_deleted_child_cgroup_differs_stops', server_table(child={'cgroup': SESSION_CG}), False, stops_exactly({'child_cgroup_equals_parent'}))
+    case('dk_deleted_parent_child_relation_changed_stops', server_table(), False, stops_exactly({'parent_child_relation_unchanged'}),
+         reparent_after={SERVER_CHILD: (2, 1)})
+    case('dk_deleted_parent_start_ticks_changed_stops', server_table(), False, stops_exactly({'parent_start_ticks_unchanged'}),
+         restart_after={SERVER_UM: 3})
+    case('dk_deleted_child_start_ticks_changed_stops', server_table(), False, stops_exactly({'child_start_ticks_unchanged'}),
+         restart_after={SERVER_CHILD: 2})
+    case('dk_deleted_parent_other_account_stops', server_table(um={'uids': [0, 0, 0, 0]}), False, stops_exactly({'parent_same_account'}))
+    case('dk_deleted_parent_fd_unreadable_stops', server_table(um={'fd': DENIED}), False, stops_exactly({'parent_fully_readable'}))
+    case('dk_deleted_parent_started_after_child_stops', server_table(um={'start': 529841780}), False, stops_exactly({'parent_started_before_child'}))
+    case('dk_deleted_parent_vanished_stops', with_({SERVER_CHILD: unreadable(proc('(sd-pam)', 1722999, 529841779, U, ['(sd-pam)'], cgroup=UM_CG))}, drop=(UM,)),
+         False, lambda r: comp_of(r)['exempt'] is False and 'parent_alive' in comp_of(r)['failed'] and 'parent_exe_target_root_owned' in comp_of(r)['failed'])
+    case('dk_deleted_second_sd_pam_stops_both', server_table(child=None) | {1722556: unreadable(proc('(sd-pam)', SERVER_UM, 529841790, U, ['(sd-pam)'], cgroup=UM_CG))},
+         False, lambda r: 'more_than_one_sd_pam' in r['stop_reasons'] and not any(c['exempt'] for c in companion(r)))
+    # visible references still stop, whatever the exe form and owner
+    case('dk_deleted_readable_target_reference_stops', server_table(child={'cwd': DEV}), False,
+         lambda r: comp_of(r)['exempt'] is False and comp_of(r)['failed'] == [] and pids(r, 'references') == [SERVER_CHILD])
+    case('dk_deleted_readable_project_root_reference_stops', server_table(child={'fd': {'3': P + '/logs/x.log'}}), False,
+         lambda r: comp_of(r)['exempt'] is False and pids(r, 'project_processes') == [SERVER_CHILD] and not r['references'])
+    case('dk_deleted_parent_fd_on_target_is_not_the_child_but_parent_is_scanned', server_table(um={'fd': {'0': '/dev/null', '7': DEV + '/0.h5'}}), False,
+         lambda r: SERVER_UM in pids(r, 'references'))
+
+
 def main():
     # ---------- the 20 cases of v0.83.1 (one with a changed expectation, marked) ----------
     def base_check(r):
@@ -284,6 +416,9 @@
          lambda r: companion(r)[0]['exempt'] is False and pids(r, 'references') == [1722555] and bool(companion(r)[0]['readable_target_hits']))
     case('sd_pam_exempt_but_other_ssh_session_still_stops', with_({**sdpam(), 2101: unreadable(proc('sshd', 500, 201, U, ['sshd: thsxw@pts/3']))}), False,
          lambda r: companion(r)[0]['exempt'] is True and pids(r, 'unreadable_same_account') == [2101])
+
+    # ---------- new in v0.83.3: D-k (prompt §1(a) / §2; approval note 21:33 items 2 and 4) ----------
+    dk_cases()
     out = {'cases': RESULTS, 'details': DETAILS, 'remote_sha256': hashlib.sha256((TOOLS / 'remote_c2_v4_1.py').read_bytes()).hexdigest(),
            'status': 'PASS (夹具测试通过)' if all(v == 'PASS' for v in RESULTS.values()) else 'FAIL'}
     print(json.dumps(out, indent=1, ensure_ascii=False, default=str))
--- cl83_2_c2_tools/tests/test_decide_c2_v4_1.py (v0.83.2)
+++ cl83_3_c2_tools/tests/test_decide_c2_v4_1.py (v0.83.3)
@@ -1,4 +1,7 @@
-"""CL v0.83.2 (derived from tests_v0831/test_decide_c2_v4_1.py, kept unchanged): the `(sd-pam)` variant of v0.83.1
+"""CL v0.83.3 (derived from tests_v0832/test_decide_c2_v4_1.py, kept unchanged; no changed expectation): three D-k
+variants added -- the stage B server form (parent exe `... (deleted)`, running file root-owned: all criteria hold),
+the same with a running file not owned by root, and a suffix variant (both: the two process criteria fail).
+CL v0.83.2 (derived from tests_v0831/test_decide_c2_v4_1.py, kept unchanged): the `(sd-pam)` variant of v0.83.1
 now uses a companion of a real user manager and passes (the approved exception; the only changed expectation); two
 variants added: (sd-pam) under a parent that is not a real user manager, and (sd-pam) with a readable target reference.
 CL v0.83.1: local tests of the C-2 criteria (remote_c2_v4_1.decide_c2_v4_1 / decide_pre_deploy), the launch
@@ -217,6 +220,12 @@
             {'processes_no_other_job_reference_or_unreadable', 'dev_residual_no_process_reference'}),
         'sd_pam_with_readable_target_reference': (lambda o, c, p: o['scans'].update(final=TPS.run(TPS.with_(TPS.sdpam(cwd=dev_out)))),
                                                   {'processes_no_other_job_reference_or_unreadable', 'dev_residual_no_process_reference'}),
+        # v0.83.3 (D-k)
+        'dk_server_form_deleted_root_owned': (lambda o, c, p: o['scans'].update(final=TPS.run(TPS.server_table())), set()),
+        'dk_server_form_deleted_not_root_owned': (lambda o, c, p: o['scans'].update(final=TPS.run(TPS.server_table(st=TPS.exe_stat(uid=TPS.U)))),
+                                                  {'processes_no_other_job_reference_or_unreadable', 'dev_residual_no_process_reference'}),
+        'dk_suffix_variant_no_space': (lambda o, c, p: o['scans'].update(final=TPS.run(TPS.server_table(exe='/usr/lib/systemd/systemd(deleted)'))),
+                                       {'processes_no_other_job_reference_or_unreadable', 'dev_residual_no_process_reference'}),
         'other_ssh_session_of_this_account': (lambda o, c, p: (o['scans'].update(isolation=scan_with(other_ssh)),
                                                                o['isolation_files'].update(scan_ok=False),
                                                                o.update(isolation=[{'path': 'a', 'open': 'NOT_OPENED_ACTIVE_REFERENCE_OR_SCAN_NOT_CLEAN'}])),
--- cl83_2_c2_tools/tests/test_runner_retry.py (v0.83.2)
+++ cl83_3_c2_tools/tests/test_runner_retry.py (v0.83.3)
@@ -1,4 +1,9 @@
-"""CL v0.83.2: local tests of the attempt gates of run_c2_v4_1.run_mode (prompt §1(b), approval note item 2).
+"""CL v0.83.3 (derived from tests_v0832/test_runner_retry.py, kept unchanged): the same 17 cases on the v0.83.3
+runner, its gate unchanged; changed only where prompt §1(b)/(c) changes the result: the version and approval lines
+are v0.83.3 (test_approval_lines_are_v0_83_3, also refusing the v0.83.2 lines), and the first deploy records the
+count over both versions (总第 2 次).  The v0.83.2 history check runs on every call against the real
+cl83_2_c2_tools/evidence (read only); its own cases are tests/test_cross_version.py.
+CL v0.83.2: local tests of the attempt gates of run_c2_v4_1.run_mode (prompt §1(b), approval note item 2).
 The SSH call is replaced by a fake that returns canned remote outputs (rows shaped like remote_c2_v4_1's), each in a
 fresh temporary evidence root; the real payload / stdin are built every call.  Checked: when a deploy retry is
 allowed (every earlier attempt: exit exactly 3, complete output, pre-deploy refusal, deployed=false, no write-branch
@@ -103,10 +108,13 @@
     a = root / 'deploy/attempt_01'
     pay = json.loads((a / 'PAYLOAD.json').read_text(encoding='utf-8'))
     att = json.loads((a / 'attempt.json').read_text(encoding='utf-8'))
-    assert ran and calls == 1 and pay['approval_line'] == LINE['deploy'] and pay['attempt'] == 1 and pay['tool_version'] == 'cl-v0.83.2'
+    assert ran and calls == 1 and pay['approval_line'] == LINE['deploy'] and pay['attempt'] == 1 and pay['tool_version'] == 'cl-v0.83.3'
     assert att['exit_code'] == 3 and att['approval_line'] == LINE['deploy'] and sorted(p.name for p in a.iterdir()) == \
         ['PAYLOAD.json', 'SSH_EXIT.json', 'attempt.json', 'stderr.raw', 'stdin.sha256', 'stdout.jsonl']
-    return {'files': sorted(p.name for p in a.iterdir())}
+    note = '总第 2 次 deploy 尝试；前次为 v0.83.2 attempt_01，部署前拒绝'
+    assert pay['deploy_attempt_over_versions'] == att['deploy_attempt_over_versions'] == 2 and pay['over_versions_note'] == att['over_versions_note'] == note
+    assert pay['prior_version_check']['problems'] == [] and pay['prior_version_check']['stdin_sha256'].startswith('8c8a0d22')
+    return {'files': sorted(p.name for p in a.iterdir()), 'over_versions_note': note, 'prior_version_check': pay['prior_version_check']}
 
 
 def test_retry_after_pre_deploy_refusal_allowed_with_count(root):
@@ -115,7 +123,7 @@
     ran, calls, _ = call(root, 'deploy', second(2), 'refused')
     assert ran and calls == 1 and tree(root / 'deploy/attempt_01') == before
     pay = json.loads((root / 'deploy/attempt_02/PAYLOAD.json').read_text(encoding='utf-8'))
-    assert pay['approval_line'] == second(2) and pay['attempt'] == 2
+    assert pay['approval_line'] == second(2) and pay['attempt'] == 2 and pay['deploy_attempt_over_versions'] == 3
     ran, calls, _ = call(root, 'deploy', second(3), 'refused')
     assert ran and calls == 1 and (root / 'deploy/attempt_03').is_dir()
     return {'attempts': sorted(p.name for p in (root / 'deploy').iterdir())}
@@ -225,13 +233,19 @@
     return {'attempts': sorted(p.name for p in (root / 'preflight').iterdir())}
 
 
-def test_approval_lines_are_v0_83_2(root):
-    assert R.APPROVALS == {'deploy': '批准 CL v0.83.2 阶段 B：deploy', 'preflight': '批准 CL v0.83.2 只读预检：preflight',
-                           'launch': '批准 CL v0.83.2 阶段 C：launch'}
-    assert R.approval_line('deploy', 2) == '批准 CL v0.83.2 阶段 B：deploy 第 2 次' and R.approval_line('launch', 1) == R.APPROVALS['launch']
-    ran, calls, msg = call(root, 'deploy', '批准 CL v0.83.1 阶段 B：deploy', 'refused')
-    assert not ran and calls == 0
-    return {'lines': R.APPROVALS, 'retry_example': R.approval_line('deploy', 2)}
+def test_approval_lines_are_v0_83_3(root):
+    assert R.APPROVALS == {'deploy': '批准 CL v0.83.3 阶段 B：deploy', 'preflight': '批准 CL v0.83.3 只读预检：preflight',
+                           'launch': '批准 CL v0.83.3 阶段 C：launch'}
+    assert R.approval_line('deploy', 2) == '批准 CL v0.83.3 阶段 B：deploy 第 2 次' and R.approval_line('launch', 1) == R.APPROVALS['launch']
+    refused = {}
+    for mode, line in (('deploy', '批准 CL v0.83.1 阶段 B：deploy'), ('deploy', '批准 CL v0.83.2 阶段 B：deploy'),
+                       ('deploy', '批准 CL v0.83.2 阶段 B：deploy 第 2 次'), ('preflight', '批准 CL v0.83.2 只读预检：preflight'),
+                       ('launch', '批准 CL v0.83.2 阶段 C：launch')):
+        ran, calls, msg = call(root, mode, line, 'refused' if mode == 'deploy' else 'launch_refused')
+        assert not ran and calls == 0 and 'needs the approval line' in msg, (line, msg)
+        refused[line] = msg
+    assert not any((root / m).exists() and any((root / m).iterdir()) for m in ('deploy', 'preflight', 'launch'))
+    return {'lines': R.APPROVALS, 'retry_example': R.approval_line('deploy', 2), 'refused': refused}
 
 
 def main():
--- cl83_2_c2_tools/tests/rehearse_c2_tools_wsl.py (v0.83.2)
+++ cl83_3_c2_tools/tests/rehearse_c2_tools_wsl.py (v0.83.3)
@@ -1,4 +1,8 @@
-"""CL v0.83.2 (derived from tests_v0831/rehearse_c2_tools_wsl.py, kept unchanged; tree /var/tmp/cl832_c2): W0-W8 as
+"""CL v0.83.3 (derived from tests_v0832/rehearse_c2_tools_wsl.py, kept unchanged): the same W0-W10 on the v0.83.3
+tools, tree /var/tmp/cl833_c2; W9 additionally records the parent's exe form and the stat of its running file (the
+name-only user manager runs the root-owned python3, so parent_exe_target_root_owned holds there and W9 still stops on
+the path / PPID / cgroup evidence).  The deleted-exe case on a real kernel is wsl_dk_real_kernel.py.
+CL v0.83.2 (derived from tests_v0831/rehearse_c2_tools_wsl.py, kept unchanged; tree /var/tmp/cl832_c2): W0-W8 as
 in v0.83.1, plus W9 -- a non-dumpable process whose cmdline is exactly `(sd-pam)` under a process that only CLAIMS to
 be the user manager (argv[0] /lib/systemd/systemd, `--user`, but exe python3, not a child of pid 1, not in a
 user@<uid>.service cgroup) must stop, and records whether /proc/<pid>/cgroup is readable for a non-dumpable process on
@@ -42,9 +46,9 @@
 import rehearse_stage_b3_wsl as RB3  # noqa: E402
 from build_c2_config import key_diff  # noqa: E402
 
-T = '/var/tmp/cl832_c2'
+T = '/var/tmp/cl833_c2'
 P = T + '/P'
-KILL = '[/]var/tmp/cl832_c2/'      # pkill -f pattern that does not match the shell running pkill itself
+KILL = '[/]var/tmp/cl833_c2/'      # pkill -f pattern that does not match the shell running pkill itself
 LAST = {}                          # raw stdout and stdin SHA of the last run_case (W10)
 FAKE_UM = r'''
 import os, subprocess, sys, time
@@ -496,7 +500,9 @@
          'name_and_user_flag_were_present': bool(comp) and comp[0]['parent']['cmdline'][:1] == ['/lib/systemd/systemd']
          and '--user' in comp[0]['parent']['cmdline'] and 'parent_cmdline_has_--user' not in comp[0]['failed'],
          'stopped_as_unreadable_same_account': bool(comp) and comp[0]['pid'] in [p['pid'] for p in final['unreadable_same_account']],
-         'child_unreadable_recorded': bool(comp) and {'cwd', 'exe', 'fd'} <= set(comp[0]['unreadable'])}
+         'child_unreadable_recorded': bool(comp) and {'cwd', 'exe', 'fd'} <= set(comp[0]['unreadable']),
+         'parent_exe_stat_recorded': bool(comp) and set((comp[0]['parent'].get('exe_stat') or {})) == {'st_uid', 'st_nlink', 'st_ino', 'st_dev', 'st_size', 'st_mode'}
+         and comp[0]['parent']['exe_form'] is None}
     out['W9_preflight_sd_pam_under_name_only_user_manager'].update(
         sd_pam_checks=c, sd_pam_ok=all(c.values()), sd_pam=comp and {k: comp[0][k] for k in ('pid', 'exempt', 'failed', 'parent', 'child_cgroup',
                                                                                               'cgroup_errors', 'unreadable', 'history_comparison')})
--- cl83_2_c2_tools/tests/check_untouched.py (v0.83.2)
+++ cl83_3_c2_tools/tests/check_untouched.py (v0.83.3)
@@ -1,77 +1,64 @@
-"""CL v0.83.1: the three directories this task must not change, each against its bound record:
-  cl75_driver_v4  -- the full SHA snapshot taken at the start of the CL v0.83 session (138 files, the CL v0.84 erratum
-                     ad8b49f5... among them) -> identical;
-  cl83_driver_v4_1 -- every file in STAGE_A_REPORT_v4_1.md §4 plus the report (d23c8e2f), prompt and note; no other
-                      file except empty *.stderr.txt;
-  cl81_c2_resume  -- every file of CL81_REPORT.md §2 P2; no other file except empty *.stderr.txt.
-argv: <path of the CL v0.83 start snapshot (sha256sum format)>"""
+"""CL v0.83.3: the directories this task must not change (prompt §0, §3), against the full SHA snapshot taken at the
+start of this task (evidence/START_SNAPSHOT.sha256, sha256sum format, relative to T5) and their own bound records:
+  cl75_driver_v4    138 files, the erratum ERRATUM_SERIAL_RUN_REPORT_v4_r1.md ad8b49f5... among them;
+  cl83_driver_v4_1, cl81_c2_resume, cl83_1_c2_tools, cl83_stage_b;
+  cl83_2_c2_tools   with evidence/deploy/attempt_01 (its 6 files against the SHAs bound in prompt §0 / the runner).
+Every directory: identical to the snapshot (same file set, same bytes), no __pycache__.
+argv: <START_SNAPSHOT.sha256>"""
 import hashlib
 import json
-import re
 import sys
 from pathlib import Path
 
-T5 = Path(r'D:\Codex\2026-10-23\task-5')
-EMPTY = 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'
+HERE = Path(__file__).resolve().parent
+TOOLS = HERE.parent
+T5 = TOOLS.parent
+sys.dont_write_bytecode = True
+sys.path.insert(0, str(TOOLS))
+import run_c2_v4_1 as R  # noqa: E402
+
+DIRS = ('cl75_driver_v4', 'cl83_driver_v4_1', 'cl81_c2_resume', 'cl83_1_c2_tools', 'cl83_2_c2_tools', 'cl83_stage_b')
+BOUND = {'cl75_driver_v4/ERRATUM_SERIAL_RUN_REPORT_v4_r1.md': 'ad8b49f5b0c039a95a23017fe297125ef48592d8e772530f08dfc24a240c1016',
+         'cl83_2_c2_tools/REPORT.md': 'd77ed128c28d58e9f0ed38ccf9685a3c73040bd9978382808f9c86a871bf8cbc',
+         'cl83_2_c2_tools/remote_c2_v4_1.py': '98b5b31dc78b7c80a648ed3ffd9d3bdec25520e511edc4a8de9892804e44d907',
+         'cl83_2_c2_tools/run_c2_v4_1.py': '6940244a76497206ebbc9db1cc16314a4dd1bbd701cccd27b6a9955af0cd238c',
+         'cl83_2_c2_tools/poll_c2.py': '543a7eb793450c89c6c57826b65354ed21c69e79167597482c7e1d540a6c0d21',
+         'cl83_stage_b/STAGE_B_REPORT.md': '01a31cd619d2b0da970f870c631c9884c0ac7e2543c6cce35e53e84a6e6b903d',
+         'cl83_stage_b/STAGE_B_process_scan_pre_deploy.jsonl': 'ca1b65e475caff46d237b46613232b784d26964fa5a0eaada209482d06092ee3',
+         'cl83_1_c2_tools/REPORT.md': '29e6b165bbf28a46a2fc765dc659ccf235476c541bfcfccbe2f85279ea472f2f',
+         **{'cl83_2_c2_tools/evidence/deploy/attempt_01/' + k: v for k, v in R.PRIOR_ATTEMPT.items()}}
 
 
 def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
 
 
-def snap(root):
-    return {p.relative_to(root).as_posix(): sha(p) for p in sorted(root.rglob('*')) if p.is_file()}
-
-
-def table(text, start, end):
-    sec = text[text.index(start):text.index(end)]
-    return {p.replace('\\', '/'): s for p, s in re.findall(r'^\| `([^`]+)`[^|]*\| `([0-9a-f]{64})` \|', sec, re.M)}
-
-
-def compare(root, want):
-    now = snap(root)
-    empty = {k for k, v in now.items() if k.endswith('.stderr.txt') and v == EMPTY}
-    return {'files_now': len(now), 'listed': len(want), 'mismatch': sorted(k for k in want if now.get(k) != want[k]),
-            'unlisted_other_than_empty_stderr': sorted(set(now) - set(want) - empty), 'pycache': [k for k in now if '__pycache__' in k]}
-
-
 def main(argv):
-    out = {}
-    old = {}
-    for line in Path(argv[1]).read_text().splitlines():
-        h, p = line.split(' *', 1)
-        old[p.strip()[len('cl75_driver_v4/'):]] = h
-    now = snap(T5 / 'cl75_driver_v4')
-    out['cl75_driver_v4'] = {'files_now': len(now), 'files_in_cl83_start_snapshot': len(old), 'identical': now == old,
-                             'erratum_sha256': now.get('ERRATUM_SERIAL_RUN_REPORT_v4_r1.md'),
-                             'erratum_is_known': now.get('ERRATUM_SERIAL_RUN_REPORT_v4_r1.md') == 'ad8b49f5b0c039a95a23017fe297125ef48592d8e772530f08dfc24a240c1016',
-                             'pycache': [k for k in now if '__pycache__' in k]}
-    d41 = T5 / 'cl83_driver_v4_1'
-    want = table((d41 / 'STAGE_A_REPORT_v4_1.md').read_text(encoding='utf-8'), '## 4. ', '## 5. C-2')
-    want.update({'STAGE_A_REPORT_v4_1.md': 'd23c8e2fcf2817efce3e986137557d8ae597d9bd0b212ef5bd243441628abd70',
-                 'PROMPT_CL_v0_83_driver_v4_1_local.md': 'de68bee7da311f307cc97d652b82852cc0f00fb2e342ef4664e3640a9411c152',
-                 'APPROVAL_NOTE_CL_v0_83.md': '6e37ea53d586446378b633a08251c3e27aa600d288e5cb510aad7ee1baea87f8'})
-    out['cl83_driver_v4_1'] = compare(d41, want)
-    out['cl81_c2_resume'] = compare(T5 / 'cl81_c2_resume', table((T5 / 'cl81_local_prep/CL81_REPORT.md').read_text(encoding='utf-8'), '### P2', '### P3'))
-    # v0.83.2: cl83_1_c2_tools against the full snapshot taken at the start of CL v0.83.2 (argv[2]), and its REPORT §3
-    old1 = {}
-    for line in Path(argv[2]).read_text().splitlines():
-        h, p = line.split(' *', 1)
-        old1[p.strip()[len('cl83_1_c2_tools/'):]] = h
-    d1 = T5 / 'cl83_1_c2_tools'
-    now1 = snap(d1)
-    rep1 = table((d1 / 'REPORT.md').read_text(encoding='utf-8'), '## 3. ', '## 4. ')
-    rep1 = {k.split('（')[0]: v for k, v in rep1.items()}
-    out['cl83_1_c2_tools'] = {'files_now': len(now1), 'files_in_v0832_start_snapshot': len(old1), 'identical_to_snapshot': now1 == old1,
-                              'report_sha256': now1.get('REPORT.md'), 'report_is_29e6b165': now1.get('REPORT.md') == '29e6b165bbf28a46a2fc765dc659ccf235476c541bfcfccbe2f85279ea472f2f',
-                              'report_section3_rows': len(rep1), 'report_section3_mismatch': sorted(k for k in rep1 if now1.get(k) != rep1[k]),
-                              'pycache': [k for k in now1 if '__pycache__' in k]}
-    out['ok'] = (out['cl75_driver_v4']['identical'] and out['cl75_driver_v4']['erratum_is_known']
-                 and all(not out[k]['mismatch'] and not out[k]['unlisted_other_than_empty_stderr'] and not out[k]['pycache']
-                         for k in ('cl83_driver_v4_1', 'cl81_c2_resume'))
-                 and out['cl83_1_c2_tools']['identical_to_snapshot'] and out['cl83_1_c2_tools']['report_is_29e6b165']
-                 and not out['cl83_1_c2_tools']['report_section3_mismatch'] and not out['cl83_1_c2_tools']['pycache'])
+    snap = {}
+    for line in Path(argv[1]).read_text(encoding='utf-8').splitlines():
+        h, p = line.split(' ', 1)
+        snap[p.lstrip('*').strip()] = h
+    out, ok = {}, True
+    for d in DIRS:
+        now = {p.relative_to(T5).as_posix(): sha(p) for p in sorted((T5 / d).rglob('*')) if p.is_file()}
+        old = {k: v for k, v in snap.items() if k.startswith(d + '/')}
+        pyc = sorted(p.relative_to(T5).as_posix() for p in (T5 / d).rglob('__pycache__'))
+        r = {'files_now': len(now), 'files_in_start_snapshot': len(old), 'identical': now == old,
+             'changed': sorted(k for k in old if k in now and now[k] != old[k]), 'missing': sorted(set(old) - set(now)),
+             'new': sorted(set(now) - set(old)), 'pycache': pyc}
+        ok &= r['identical'] and not pyc
+        out[d] = r
+    out['bound'] = {k: {'sha256': sha(T5 / k), 'ok': sha(T5 / k) == v} for k, v in BOUND.items()}
+    out['cl75_driver_v4']['is_138_files'] = out['cl75_driver_v4']['files_now'] == 138
+    out['cl83_2_c2_tools_evidence_entries'] = sorted(p.name for p in (T5 / 'cl83_2_c2_tools/evidence').iterdir())
+    out['cl83_2_c2_tools_deploy_entries'] = sorted(p.name for p in (T5 / 'cl83_2_c2_tools/evidence/deploy').iterdir())
+    ok &= all(v['ok'] for v in out['bound'].values()) and out['cl75_driver_v4']['is_138_files']
+    ok &= out['cl83_2_c2_tools_deploy_entries'] == ['attempt_01']
+    out['t5_pycache'] = sorted(p.relative_to(T5).as_posix() for p in T5.glob('*/__pycache__')) + \
+        sorted(p.relative_to(T5).as_posix() for p in (T5 / 'cl83_3_c2_tools').rglob('__pycache__'))
+    ok &= not out['t5_pycache']
+    out['ok'] = ok
     print(json.dumps(out, indent=1))
-    return 0 if out['ok'] else 1
+    return 0 if ok else 1
 
 
 if __name__ == '__main__':
```
