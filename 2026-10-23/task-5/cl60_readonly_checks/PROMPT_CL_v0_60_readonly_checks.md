# 执行任务 CL v0.60：H5 执行合同前的只读核查

你是执行方。本提示**只授权只读操作**：读本地文件、通过只读 SSH 读服务器文件与系统信息、运行不留痕的内核能力探测（第 2 节明确列出的三条）。不写服务器任何文件，不启动任何后台进程，不改账本，不碰生产输出与他人进程。

安全约束沿用 `task_CL_v0_51_recovery_prep\PROMPT_CL_v0_51.md` 第 0 节原文，全部有效。SSH 参数沿用 `task_CL_v0_50_memory_compare_resume\deploy_once.py` 中的 `SSH=[...]`。每段服务器脚本开头运行并记录 `nvidia-smi`。

结果只写观测到的事实，每项标明“已核 / 未找到 / 无法判断”。找不到就写找不到，不要猜。

## 1. 先读

- 研究日志第四十四、四十五节的要点由用户提供：转换已完成（第 6–20 批 PASS，训练场景 69,149）；H5 与训练未启动；路线为冻结原生 AutoBot 基线，不改排序，不等 Wayformer。
- 本地材料：`D:\Codex\2026-10-23\task-5\` 下的 `autobot_native_baseline_h5_candidate_v0_3`、`h5_native_baseline_inputs_draft_v0_3`、`readonly_h5_inputs_and_filelock_20261026`、`readonly_consumer_binding_20261026`、`h5_budget_and_indices_20261027_RESULT.json`；转换终态 `task_D_recovery_morning_snapshot_20261026\evidence`。
- Task E 的样本 writer（v0.6/v0.7）源码和第 6 批样本 H5 的回执（`task_D_batch6_recovery_approval_final_v0_2\execution_01\`）。
- 协议 `冻结实验协议与数据边界\EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_2.md` 和同目录的 `STAT_INFERENCE_REGISTRATION_V1.md`。

## 2. 服务器内核能力（只读 + 三条不留痕探测）

只读记录：`uname -r`；`/sys/kernel/security/lsm` 的内容；`/proc/sys/kernel/unprivileged_userns_clone`、`/proc/sys/user/max_user_namespaces`、`/proc/sys/kernel/apparmor_restrict_unprivileged_userns`（不存在就写不存在）；`/proc/filesystems` 中是否有 cgroup2；`/sys/fs/cgroup/user.slice/user-<uid>.slice/user@<uid>.service/cgroup.controllers` 的内容；`/dev/shm` 的挂载参数与大小；`MemTotal`、`MemAvailable`、`SwapTotal`；`unshare --version`、`systemd-run --version`。

三条探测，每条都只在进程自身生效，退出即无痕，不写任何文件：
1. `systemd-run --user --scope -p MemoryMax=64M -- /bin/true`，记录返回码和 stderr。
2. `unshare --user --map-root-user --mount --pid --fork --mount-proc -- /bin/sh -c 'mount -t tmpfs -o size=1m none /tmp && df /tmp'`，记录返回码、stdout、stderr。
3. 用 Python `ctypes` 调用 `landlock_create_ruleset(NULL, 0, LANDLOCK_CREATE_RULESET_VERSION)`，记录返回的 ABI 版本或错误码。不施加任何规则。

## 3. E writer 的写入模式（只读源码 + 第 6 批样本回执）

回答：
1. 一批产物由哪些文件组成（H5 文件数、sidecar 列表），第 6 批样本回执中的实际清单与大小。
2. writer 在产物目录内是否有改名、删除、截断或重写（列出源码行）。
3. 原生 H5 记录含哪些字段；是否已包含每个槽位对应的 track ID、padding 标记、中心槽索引；`center_objects_id` 与目标 ID 的对应方式（列出写出该字段的源码行）。
4. writer 的 TMPDIR、缓存目录和 filelock 探测实际落在哪里（源码与环境变量）。
5. 单个目标记录的平均逻辑字节：用第 6 批样本 H5 的逻辑大小除以目标数，写出两个原始数字。

## 4. 场景身份与 A 名单的对应

从 `task_D_v0_47_scene_structure_readonly\` 的代码中摘出它把场景文件对回 A 名单的键（(recording_id, anchor_timestamp_us) 的精确取法：场景内部哪个字段、A 名单哪个字段），引用源码行。确认首批 1,416 个场景的路径与 SHA 记录所在的文件及其 SHA。

## 5. dev 的材料

1. dev 2,915 个场景的目录位置、文件数；是否已有逐文件 SHA 清单（有则给文件与 SHA；没有就写没有，**本轮不要去算**）。
2. dev 场景转换时记录的转换器与配置哈希（10/23 的记录），以及训练批次（v0.27 / 最终生产计划 9aa4e119…）记录的转换器与配置哈希，两组并列，不下结论。
3. 协议与登记文件中关于 dev 逐目标口径的原文（哪些目标进入 dev 的 H5：ego、全部合格目标，还是别的），引用文件与行号；找不到就写找不到。

## 6. 账本现状（只读）

生产账本以 `?mode=ro` 打开：列出所有非终态记录（预期只有旧 1 GiB HELD `973eb53b…`），autobot_h5 阶段的 cap、已提交、已预占；当前 free 字节数；所有隔离账本中未结承诺的合计。

## 7. 交付

`D:\Codex\2026-10-23\task-5\cl60_readonly_checks\` 下：`FINDINGS.md`（中文，按上面编号逐项）、`FINDINGS.json`、`evidence\`。不提出方案，不做建议。
