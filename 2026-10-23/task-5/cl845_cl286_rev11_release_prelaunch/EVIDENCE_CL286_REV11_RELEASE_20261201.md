# EVIDENCE_CL286_REV11_RELEASE_20261201：CL286 修订 11 发行链与正式访问的证据清单（增量）
Tier 3 - 如果漏了一行，代价是某项登记或发行条文要求的证据在运行之后再也拿不到，只能用推导顶替；恢复途径是跨家族终审逐条对照发行草稿与 B3 r5 的每个“核对、记录、相同”找漏行。本文件不批准任何事。
Action: none
写于 2026-12-01 14:52，审查会话“CL286读真值审查”，skills 发布 `T5\cl635_skills_release_active` [C01]。

本文件补充真值阶段证据清单 v2 [C02] 与 N 演练的证据清单 [C03]，原文件不改；v2 表中 1–17 号除下面改写的以外照旧适用。走查与行号见同目录的 WALK 文件。`cl286_truth.py` 的行号用 [N01] 标注（文件名含受保护词）。

**结论：有四项现在拿不到（表中 9、15、27、28 号），都在安装或启动之前须补上，不阻断发行批准。** 阻断发行批准的是 WALK 的 F1，不在本清单。

我逐句过了发行草稿修订 11 第 1–184、555–600 行和 B3 r5 第 1–5a 节里的“核对、记录、相同、确认”[C04][C05]，每处一行。

| # | 谁需要（出处） | 证据 | 由谁写（文件:行，在什么条件下执行） | 过了哪一刻就拿不到 | 谁比、何时 | 状态 |
|---|---|---|---|---|---|---|
| 1 | B3 r5 第 5a 节 | 构建与核对的实际命令行、`PYTHONOPTIMIZE` 的读数 | 无代码写；执行方在构建记录里写 | 构建进程开始前 | 审查方读构建回报 | 构建时由执行方记录 |
| 2 | 草稿第 6 项（全部摘要写进发行回报） | 构建器打印的五个文件摘要 | 构建器第 87 行 stdout [C06] | 构建器退出时（只打印不落盘） | 执行方保存原始 stdout | 构建时由执行方保存 |
| 3 | 草稿第 6 项（冻结时刻取实际生成时刻） | 冻结记录的 signed_at 与身份块 | 构建器写冻结记录（第 66–77 行）[C06] | — | 核对器第 37–49 行 [C07] | 运行自己留下 |
| 4 | 草稿第 5 项（v3 只改一处，加两条） | v3 与 v2 的逐字段差 | 构建器第 78–85 行 [C06] | — | 核对器第 53–60 行 [C07] | 运行自己留下（核对器只打印 passed，执行方保存 stdout） |
| 5 | 草稿第 4 项（审查方逐项比较源码候选与本机源码） | 核对树与候选逐文件摘要表 | 审查方脚本 | — | 审查方，安装前 | 待做（工具用 `candidate_root_parity.py` 的同一比法） |
| 6 | 草稿安装段（原状态、日志、恢复） | `ORIGINAL_STATE.json`、`JOURNAL.json`、`RESTORED_FILES.json`、`dir /AL` 列举 | 安装段与恢复段 [C04]；列举由操作员保存 | 安装开始前（原状态） | 审查方读安装回报 | 运行自己留下；列举由执行方保存 |
| 7 | 草稿安装后核对 | 核对器对规范任务根的 stdout | `release_tools` 下的核对器副本 [C04] | — | 审查方 | 执行方保存 |
| 8 | 草稿“后续部署核对”一节（两端 T8 依据摘要一致）[C20] | 远端核对树的逐成员核对输出 | 远端核对器 `--tree` | — | 独立核对者 | 执行方保存 |
| 9 | R5（远端安装） | 远端六项的原状态、替换记录、恢复记录 | **无**：远端安装程序没有写 [C04] | 远端替换开始前 | — | **拿不到，阻断安装** |
| 10 | 草稿第 7 行（P8）[C22] | 241 解释器路径、Python、numpy、h5py 版本，读取时刻；前后脚本摘要 | P8 驱动 `startup_records/<ID>/`（第 9–24 行）[C08] | 每次启动或接续之前 | 执行方对照启动派发里写明出处的期望值（期望值由脚本从演练记录读，不手抄） | 启动时由驱动留下；**驱动从未运行** |
| 11 | 草稿第 98 行（每次启动与接续前 D 盘）[C23] | 本机实际可用字节 | 控制端 `desktop.json`，由第 558 行调用的容量检查写出 [C09][C10] | 每次控制端开始时 | 审查方读证据目录 | 运行自己留下 |
| 12 | 草稿第 99 行（启动后 I/O 类别）[C24] | 真值进程的 I/O 类别与级别，绑定进程号与观测时刻 | 无代码写；执行方只读读取，进程号取自 `remote_launch.json`（控制端第 618 行）[C11] | 进程活着时 | 审查方 | 启动时由执行方记录（脚本未写） |
| 13 | 草稿第 100 行（CL822 第 B 部分复跑）[C25] | 复跑 stdout 与存档 stdout 的逐项比较 | 表格检查脚本 [C12] | 启动前 | 执行方，差异即停 | 启动前由执行方留下 |
| 14 | 草稿 B2（首条编号） | 启动时的日志末号与摘要 | 控制端 `access_start.json`（第 571–572 行）[C13] | 启动时 | 审查方 | 运行自己留下 |
| 15 | B3 r5 第 3 节第 2、3、5 步 | `RUNNING.json`、`LOG_BEFORE.json`、`ENDED.json` | **无脚本** [C05] | 启动前（前两个）；结束时（第三个） | 各线工具、审查方 | **拿不到，阻断启动**（WALK 第 9 节第 11 项） |
| 16 | B3 r5 第 2 节（ENDED 的 15 条条目取自控制端返回值） | 每个角色的编号与追加后摘要 | 控制端写 `<角色>.json`（第 496 行）[C14] | — | 执行方写 ENDED 时照抄 | 运行自己留下 |
| 17 | B3 r5 第 3 节第 5 步（completed 的三个条件） | 控制端返回码、`publication.json`、15 条编号条目 | 控制端第 642–645 行 [C15] | — | 执行方 | 运行自己留下 |
| 18 | B3 r5 第 3 节第 6 步（终止裁定的四项读数） | 远端进程状态、attach 证据目录、对账后的开访证据与日志条目、待补事务 | attach 时控制端第 589–590 行 [C16]；其余为执行方读数 | 裁定前 | 负责人 | 裁定时由执行方留下；推论见 WALK 的 F2 |
| 19 | 草稿 A2（放行时 `paths.run`、`paths.data` 的 df） | 两个文件系统的可用字节 | 无代码写；执行方读数 | 启动时 | 审查方按 WALK 的 F1 决定 | 启动时由执行方记录 |
| 20 | 补充说明 04 的逐次收益分析 | 每个 A 角色的 NPZ 与回执里的 `raw_gains` 字段 | 子进程（771 → 634–708），只在该 A 角色完成时写；写不成只记 `not_written` [N01] | **子进程退出时**：收益只在内存里 | 审查方读回执 | 运行自己留下；写不成则该种子的这几项分析没有数据，须披露 |
| 21 | 登记的每个角色结果 | DATA 下的续跑文件与工作目录的引用 | 子进程（769 → 79–110）[N01] | 子进程退出时 | 接续时按摘要复核（1019–1021）[N01] | 运行自己留下；写不成时见 WALK 的 F1 |
| 22 | 修订 11 的退出码证据 | `actual.json` 里的 `child_exitcode` | 父进程，修订 11 新增的重写（1027–1029）[N01] | — | 接续时 | 运行自己留下 |
| 23 | 规格第 6 节（首次访问核 H5 整文件摘要） | 回执的 `observed_h5_sha256` | A1 子进程，runtime 第 154–158 行 [C17] | A1 打开时 | 运行内比较 | 运行自己留下（v2 第 4 行照旧） |
| 24 | 草稿 A3（H5 大小与 mtime，放行前后） | 两次 stat 读数 | 无代码写；执行方读数 | 启动前与结束后 | 审查方 | 启动时由执行方记录 |
| 25 | v2 表 7 号（numpy 版本） | 同 10 号 | P8 驱动 | 同 10 号 | 同 10 号 | 改由 10 号承担 |
| 26 | 草稿“停止后的操作员回报”（预算行）[C21] | `budget used: N of 15; physical opens: unknown for <roles>` | 无代码写；操作员手写 | 停止时 | 负责人 | 停止时由操作员写 |
| 27 | pre-launch-gate 第 1 节第 11 条（汇总失败时重出报告） | 不读标签的重出报告工具及其在合成产物上的运行记录 | **无** | 第一次访问之前 | 审查方 | **拿不到，阻断启动** |
| 28 | 草稿第 91 行（包外监测） | 心跳与未应答回执的定时读数、报警记录 | **无**：草稿写明未实现 [C18] | 运行中 | 执行方与负责人 | **拿不到，阻断启动** |
| 29 | 正式预检 a–j | `PREFLIGHT_REPORT_CL286.md`、`access_start.json`、`access_end.json` | 远端预检与控制端第 351–369 行 [C19] | — | 审查方 | 运行自己留下 |

## 拿不到的四项怎么补

- 9 号：写远端安装与恢复程序（与本机安装段同形式：先全部守卫、暂存、原状态、日志、逐项替换、失败恢复），经审查后再装。
- 15 号：把 B3 第 3 节的三个动作写成一个脚本，独占创建与原子改名照第 2 节，脚本摘要进启动派发。
- 27 号：写一个只读已落盘 15 份结果、调用冻结汇总函数的工具，先在 N 的合成产物上跑通。
- 28 号：按草稿第 91 行写只读监测，周期 60 秒，同一回执超过 3 分钟未应答即报警 [C18]。

```claims
N01 | nocode | cl286_truth.py（修订 11 候选，摘要 eacdf27403bff7cb0b0f93ddb5e535b8c004d78b68ef01e7b92c4a6b15c22eed）的行号，审查方 14:30-14:45 在设备上逐段打印过；文件名含受保护词，提交检查不允许绑定
C01 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | c2475cffab733c9ba83196a95a5bcdb08b846622c8d1f1cc7ceec05ff36d4d7c
C02 | sha | T5\cl531_cl286_full_read\EVIDENCE_CL286_20261122_v2.md | 8d37c392a3944b0b8868d3c8611a0b5168137b20e61dd7b1cb807dd04f4a1444
C03 | sha | T5\cl577_cl286_n_prelaunch\EVIDENCE_CL286_N_20261123.md | 697634956530c6b7b97806e46b598ee6ade92f2b041908f08e543a877c5f74b0
C04 | sha | T5\cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04_REVISION_11_DRAFT.md | 7a8902c83176f74eee95d62dd883c6be8f1a4cc6e47e3c81fe91894fb8f4ac1d
C05 | sha | T5\cl817_cl286_release_b3_p6\SUPPLEMENT_RELEASE_REV09_B3_SIGNAL_AND_P6_r5.md | 00f81fdd52926f4ae7f6d82eb8369e6c1318c15966947553f2d3c5669613b15f
C06 | sha | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\tests\release_revision01.py | 133e343008946fc0c5b92344a931563fdf87446fed8b35b0e7fc18265a4468f4
C07 | sha | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\tests\verify_release_revision01.py | a3aa2e852f5f0d90cdbff2ed27a538ba39264f585dc97bc7cf11ac386b2526c4
C08 | sha | T5\cl286_noise_controls_execution\amendment04_revision11_prelaunch\p8_startup_versions_driver.py | 235b396e2d62ad6e8676fc79205e1d656cac52ef7c48bbcb4af863e96353e854
C09 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_controller.py | 558 | contains "write_json(evidence / 'desktop.json', desktop_checks(cfg, evidence, log, task / 'REPORT_CL286.md',"
C10 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_preflight.py | 61 | contains "row = dict(target=str(target), existing=str(parent), filesystem=st.st_dev,"
C11 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_controller.py | 618 | contains "local_record(evidence / 'remote_launch.json', launch)"
C12 | sha | T5\cl286_noise_controls_execution\amendment04_revision10_cl822_tables\check_tables.py | 45db1b66d3d4c55b3e5532e4e65c772fb7378e1ef4bae8a73708140ee471bb64
C13 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_controller.py | 572 | contains "write_json(evidence / 'access_start.json', initial)"
C14 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_controller.py | 496 | contains "local_record(Path(evidence) / (role + '.json'), ack)"
C15 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_controller.py | 642 | contains "if not a.preflight and rc == 0 and 'REPORT_CL286.md' in fetched:"
C16 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_controller.py | 589 | contains "previous = connection.rpc('reconcile', identity)"
C17 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_runtime.py | 156 | contains "self.record['observed_h5_sha256'] = observed"
C18 | line | T5\cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04_REVISION_11_DRAFT.md | 91 | contains "同一待应答回执超过 3 分钟未应答即报警"
C19 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_controller.py | 366 | contains "if record['sha256'] != initial['sha256']:"
C20 | line | T5\cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04_REVISION_11_DRAFT.md | 594 | contains "后续派发如获准部署"
C21 | line | T5\cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04_REVISION_11_DRAFT.md | 589 | contains "budget used: N of 15"
C22 | line | T5\cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04_REVISION_11_DRAFT.md | 7 | contains "P8 新增启动留存"
C23 | line | T5\cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04_REVISION_11_DRAFT.md | 98 | contains "每次真值启动和接续前，只读记录本机 D 盘的实际剩余字节数"
C24 | line | T5\cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04_REVISION_11_DRAFT.md | 99 | contains "只读记录本次真值进程实际的 I/O 调度类别与级别"
C25 | line | T5\cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04_REVISION_11_DRAFT.md | 100 | contains "只读复跑 CL822 第 B 部分同一表格检查"
```
