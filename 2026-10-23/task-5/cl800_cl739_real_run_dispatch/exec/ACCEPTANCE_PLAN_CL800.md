# ACCEPTANCE_PLAN_CL800（派发 r2 3428ad0d…）

运行前写定；本文件与各工具的摘要在第 1 步首次运行前记入 `exec/records/acceptance_plan_digest_cl800.txt`。第 3–5 步的远端脚本在发送前另记摘要（`exec/records/script_digests_cl800.txt`，逐行追加，不改已有行）。下文 `exec/` = `T5\cl800_cl739_real_run_dispatch\exec\`。

## 第 0 步（已做，作为本计划的前提）

- `exec/tools/check_cl800_step0.py` → `records/check_cl800_step0_run2.out`：100 项 PASS。核了派发摘要、回执、22 条引证；解锁各键对所绑文件；final2 包 49 个成员对 C11；包内三份副本；签字记录与推送报告点名的摘要；演练配置与阶段 0 输出；附页 r6 的行号引证。
- run1 有两项 FAIL：工具从 `stage0.json` 的错误层级取键。这是工具本身的错，按纪律 v4 规则 E 改了工具。第二次运行先撞上语法错误，改正后通过（见交付）。

## 性质与检查

| # | 性质（依据） | 检查 | 期望来源（脚本从原始文件算，不手抄） | 必须失败 |
|---|---|---|---|---|
| 1 | 第 1 步 1–5 项全部相符（派发第 3 节第 1 步） | 远端 `remote/s800_step1_readonly.sh` 只打印观察值；本机 `tools/compare_step1.py` 比对 | 表头与切片：解锁 C12；14 个参照文件：本机 `T5\cl231_policy_stage_real_run\results\runs\own\` 同名文件；对象编号表：#3259 stdout 第 46 行；留存门：C21 的 `retention_gate_sha`；`real_v13` 不在；解释器在；MPS 0；本账号三类进程 0；可用空间 ≥ 10×10⁹ 字节 | `tools/mustfail_step1.py`：表头摘要改一位、一个切片换序、一个参照文件摘要改一位、对象编号表摘要改一位、`real_v13` 已在、有一个 `s07_watchdog` 进程、有 MPS、空间不足、缺一行，各报不符；原样通过 |
| 2 | 真实配置只改派发第 2 步第 2 条所列各项（派发第 3 节第 2 步） | `tools/make_driver_real.py` 生成，`tools/check_driver_real.py` 逐键比对并打印差异 | 允许的差异集合按派发逐条写在检查里；`stage0_expected_sha256` 由 C19 文件算 | `tools/mustfail_driver_real.py`：多改一键（threads）、留下 `budgets`、留下 `rehearsal`、`labels` 指错、阶段 0 摘要改一位、`parallel` 改 3、少一个必加键，各报不符；原样通过 |
| 3 | 部署后 241 上三个文件与 49 个代码文件逐字节相同；配置各键在、`budgets`/`rehearsal` 不在；配置里的路径都存在（派发第 3 节第 2 步第 1、3 条） | 远端 `remote/s800_step2_deploy.sh`（由 `tools/make_step2_script.py` 生成）打印观察值；本机 `tools/compare_step2.py` 比对 | 本机文件摘要；C11 清单 | `tools/mustfail_step2.py`：一个代码文件摘要改一位、一行 OK 改 FAILED、配置摘要改一位、解锁路径不在、`budgets` 在、出现 STOP 行，各报不符；原样通过 |
| 4 | 访问日志只追加、之前的字节不变（派发第 3 节第 2 步第 4 条） | `tools/append_access_log_cl800.py`：追加前记长度与摘要，追加后重读前缀比对 | 追加前的文件 | 不另设（工具在前缀不同时报错退出，不重写） |

## 不读的东西（派发第 2 节第 3 条）

第 1、2 步不读任何标签数组，只读 `HEADER.json` 一个 JSON 文件的 `slices[].header_sha256`。阶段 3 结束前不打开、不打印、不取回 `driver/selection_record.json`、`driver/progress.log`、驱动标准输出、`readout/`、任何组的 `out/` 与 `stdout.log`。监视脚本只打印进程列表、`/proc/uptime`、各组 `STATUS.json`、恒等组 `stderr.log`、`state.json` 各阶段有没有 `end` 键、`driver_rc.txt`、磁盘与显卡读数。

## 第 3–5 步（负责人回“开始”之后）

- 启动脚本 `remote/s800_step3_launch.sh` 发送前记摘要；启动后只读确认驱动进程在。
- 监视：恒等组那一段至多每 60 s 轮询一次（`remote/s800_poll_identity.sh`），其余时间至多每 30 min 一次（`remote/s800_poll_slow.sh`）。判定照附页 r6 第 4 节，由本机 `tools/judge_identity_poll.py` 从 SSH 原始输出算 now − S，与 3705 s、60 s、3600 s 比较。触发即停下报告，不结束任何进程。
- 取回与清单：`remote/s800_fetch.sh` 取回 JSON、CSV、日志与文本（不含 `.npy`）；两边 SHA 清单由 `tools/compare_fetch.py` 比对。

## 我做的取舍

- 空间门槛取 10×10⁹ 字节：底表 70 组 × 59 MB ≈ 4.1 GB，再加派发第 4 节的 5 GB 停下线。
- 驱动本身也以 `nice -n 19` 运行（照演练 `run_r3.sh` 与首轮）；组进程的 `nice` 由驱动自己加。
- 访问日志新条目不编号，用标题“CL800 …”，避免与并行会话的编号冲突。
