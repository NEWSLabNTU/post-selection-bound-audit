# 实验室时间线预检（阶段 A pilot）执行合同（待批准）

合同：`SF-OBS-BOUNDARY-20261026-v1`。状态：`LOCAL_IMPLEMENTED / REMOTE_EXECUTION_NOT_AUTHORIZED`。日期：2026-10-27。

这是 preregistration 中 `execution_plan.A1_x_only_preflight` 的第一步。本文件只是方案，在你单独、明确批准第 7 节那一条命令之前，什么都不会在服务器上执行。

## 1. 目的

为冻结四角色准备两类证据，全部不涉及轨迹内容：

1. **父日志的元数据核验。** 读出每个 DB 分片 `log` 表中的 `logfile / vehicle_name / location / map_version / date / timestamp`，核对分片确实属于登记的 recording。这样“由文件名推断的父日志”就升级为合同 §5 要求的“经过元数据核验的父日志”。
2. **B5 窗口规则的可行性。** 读出每帧的 `lidar_pc.timestamp`，把同一 recording 的全部分片合成一条时间线，按已登记的 B5 规则统计 anchor 数和有效窗口数。这些数字决定记录级 manifest，也用来检查 B4 分配后 B 的规模。

阶段 A 只抽 4 条 recording（每个城市 1 条），目的是在服务器上实测单个 DB 的读盘量和耗时，用来给阶段 B（全部 489 条）定预算。阶段 B 需要另行审批，本次不请求。

## 2. 读什么、不读什么

- **登记文件。** 只读五个 SHA-256 已固定的登记 CSV，与 schema-only 预检时是同一批。每个文件一次最多读 8 MiB，先核对哈希再解析，最多解析 10,000 行。
- **候选池。** 从登记字段推导，不读任何 DB：
  - 储备池 = `train_pool_v2` 去掉所有含已知 117 条暴露 recording 的 vehicle-day，再去掉 `test` 命名空间，预期 356 条 / 94 个 vehicle-day；
  - V0 = `development_v2_full` 去掉 `test`，预期 133 条 / 36 个 vehicle-day。
  - 117 条暴露 ID 内置在脚本中，并用哈希 `105bed04…` 自检。推导结果与已登记容量不一致时，直接失败。
  - 候选池与 confirmation/sealed20 只要有交集，也直接失败。
- **选样。** 每个城市取一条：对候选 recording 计算 `SHA256("SF-OBS-BOUNDARY-20261026-v1|timeline-pilot-v1|" + recording_id)`，取最小值，共 4 条。规则写死在脚本里，本地校验器会重新计算并核对。
- **DB 读取。**
  - 只打开这 4 条 recording 在 allowlist 中登记的分片。
  - 每个分片都要满足：路径在提取根目录下、不含 `..`、链路上没有 symlink、是普通文件、大小与登记一致。
  - 打开方式：SQLite `mode=ro&immutable=1`、`query_only=ON`、`temp_store=MEMORY`、`trusted_schema=OFF`，并禁止加载扩展。
  - 读数据之前，先在只允许读 `sqlite_master` 的 `type/name/sql` 三列的 authorizer 下确认 `lidar_pc` 和 `log` 都是普通表，不是视图或虚拟表；不是就失败。
- **列级 authorizer。** 只允许读 `lidar_pc.timestamp` 和 `log.{vehicle_name, date, timestamp, logfile, location, map_version}` 这 7 列，其余一律拒绝。被拒绝的包括：
  - 任何坐标或位姿（`ego_pose`、`lidar_box` 等表）；
  - `lidar_pc` 的其他列：token、`ego_pose_token`、`filename`；
  - `log.token`；
  - `SELECT *`、`count()`/`max()` 等函数，以及装上 authorizer 之后的任何 PRAGMA。
  - 本地合成测试在位置列里埋了哨兵值，验证这些值既读不到，也不会出现在输出中。
- **说明。** 时间线覆盖整条 recording，所以每个窗口中 3 s 未来段的*帧时间戳*也会被读取，用来判断这一段是否完整。时间戳不含任何位置或运动信息。SQLite 按页读盘，被扫描表中同一行的其他列会作为字节进入 page cache，但它们的值不会被 SQL 访问，也不会进入程序或输出。

## 3. 窗口规则的落地方式（基于已登记的 B5）

- 同一 recording 的所有分片时间戳合并后去重排序；相邻帧间隔不超过 0.15 s 的连续部分构成一个“段”。
- 网格：`t_k = 第一帧 + 2 s + 5 s × k`，只要 `t_k + 3 s ≤ 最后一帧` 就继续取。
- 有效：`[t_k − 2 s, t_k + 3 s]` 整体落在同一个段内。由于段内间隔都不超过 0.15 s，窗口内不会缺历史帧或未来帧。
- **有一处需要你知情：** B5 写的是“ego 位姿间隔超过 0.15 s”。这里用 `lidar_pc` 的帧时间戳来判断，因为每个 lidar 帧都对应一个 ego 位姿；`ego_pose` 表本身不读，以免读到位置列。正式提取记录时，每个窗口都会再按真实位姿检查一次。
- 输出只包含每条 recording 的第一帧时间、网格点数、有效 anchor 数和有效 `k` 的区间，不输出逐帧列表。

## 4. 限界与 fail-closed

- 解释器：`python3 -I -S -B -`，脚本从 stdin 传入，服务器上不落地脚本、不生成 `.pyc`。只用标准库，不导入 nuPlan 或项目代码，不列目录，不运行 `find/sort`。
- 优先级：`nice -n 19`，`ionice -c3`（idle 类：只在磁盘空闲时读，尽量不与另一主线争 I/O），每个 DB 之后暂停 50 ms。
- 时间：内部 alarm 300 s，外部 `timeout` 330 s；SQLite progress handler 和读取循环都检查截止时间。
- 读盘预算：`/proc/self/io` 的 `read_bytes` 每读完一个 DB 检查一次，超过 2048 MiB 立即中止。阶段 A 的预期远小于这个值。
- 规模：单库最多 400,000 帧；`log` 表最多 4 行；输出最多 4 MiB。
- 安全或完整性异常一律中止整次运行，非零退出，不输出部分结果，也不重试。这类异常包括：哈希不符、容量不符、路径或大小不符、symlink、存在 sidecar、打开前后文件身份（device/inode/size/mtime/ctime）发生变化、authorizer 拒绝、超时、超预算。

## 5. 无法消除的影响

- 每个被打开的 DB 的 **atime** 可能更新一次（挂载为 `relatime`；上次 schema-only 预检已观察到）。输出会统计 atime 发生变化的文件数。
- **page cache**：阶段 A 约 40 个分片的 `lidar_pc` 和 `log` 页会进入缓存，量级预计在百 MB 以内，实测值见输出的 `read_bytes`。不会做 cache drop，以免反过来干扰另一主线。
- SSH、`timeout` 和 Python 本身会占用少量 CPU 与内存。`nice`/`ionice` 只降低调度优先级，并不构成硬配额。
- `immutable=1` 的前提是：这些提取出来的 DB 在运行期间没有任何写入者。脚本会检查 sidecar 和文件身份，但无法证明不存在瞬时的原地修改。**执行前需要你确认另一主线不会写这些文件。**

## 6. 输出与本地验收

- stdout 只有一行 JSON，保存为本地 handoff 文件；stderr 另存。服务器上不写任何结果。输出包含：
  - 常量与约束；
  - 两个候选池的计数与逐行身份字段（`split / vehicle_day / recording_id / archive / city`，共 489 行，只有身份信息，可用于在本地按 B4 规则确定性地分配角色）；
  - 4 条被选 recording 的分片元数据和窗口统计；
  - I/O 与耗时实测。
- 本地校验器 `tools/validate_timeline_probe_v1.py` 只读、不写文件，检查以下各项，任一项不通过都不接受证据：
  - 输出结构严格匹配，不允许出现任何多余字段；
  - 约束与已批准的 7 列一致；
  - 候选池计数一致；
  - 重算选样一致；
  - 重算网格与 anchor 算术一致；
  - 打开的 DB 数与上报的分片数一致；
  - 读盘量不超预算。
- 只有 SSH 退出码为 0、stdout 是完整 JSON、并且校验器返回 VALID 时，才接受这份证据。空输出或截断输出一律视为失败。

## 7. 待批准的唯一命令（工作目录 `D:\Codex\Skillformer`）

```text
cmd.exe /d /c "if exist aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\preflight\timeline_pilot_run01\stdout.json (exit /b 9) else (type aris-handoff\tools\lab_timeline_probe_v1.py | ssh.exe -T -o BatchMode=yes -o ConnectTimeout=10 -o StrictHostKeyChecking=yes -o ForwardAgent=no -o ClearAllForwardings=yes thsxw@10.4.42.243 timeout --signal=TERM --kill-after=5s 330s nice -n 19 ionice -c3 python3 -I -S -B - --stage pilot --timeout-seconds 300 --max-read-mib 2048 --throttle-ms 50 > aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\preflight\timeline_pilot_run01\stdout.json 2> aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\preflight\timeline_pilot_run01\stderr.txt)"
```

- 运行目录 `timeline_pilot_run01\` 已在本地预先建好，目前为空。
- 如果 `stdout.json` 已经存在，cmd 会以退出码 9 拒绝执行，不会覆盖已有证据。这个保护已用无害的替身命令在本地验证过。
- 一次批准只覆盖这一次运行。如需重跑，必须换新的运行目录，并重新审批。

执行后在本地运行验收（只读，不连服务器）：

```text
python -I -B aris-handoff\tools\validate_timeline_probe_v1.py aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\preflight\timeline_pilot_run01\stdout.json
```

不管成功还是失败，结果和影响都会立即如实报告给你。执行之后，服务器动作重新上锁。

## 8. 放行条件

1. 本地测试通过：Windows（跳过 2 项 Linux 专属测试）和 WSL 系统 Python 3.10.12（与服务器同版本）上 26 项测试通过。
2. fresh reviewer 复审通过，确认：读取范围严格受限；不读位置、未来内容或标签；不写服务器；失败时非零退出；各项限界都在执行层落实。
3. 你确认另一主线不写这些提取出来的 DB，并且现在适合跑一次低优先级读盘（预计几分钟）。
4. 你看到本合同后，明确批准第 7 节的那一条命令。

## 9. 之后的步骤（本次不请求）

- 阶段 B 将依据阶段 A 实测的单库读盘量与耗时，提出全部 489 条 recording 的读盘、时间上限和执行时段，并单独审批。
- 拿到全部时间线证据之后，在本地按 B4 规则分配角色、生成记录级 manifest；角色冻结是一个需要你批准的冻结步骤。

工具哈希（复审时的版本）：
- probe `fb975c95412ac75817a5b394b41b68f74ff6139d189591fe49b261c29c2c9fb9`
- validator `6691851c0e89b67524bb5acd7ad8f214e77fcd1809e1b4600c11094f83dab55d`
- tests `f9e47c39dbc4c0302dbbc1eef07a13f413da80f46a84f1fd558dcdc9e00996df`

如果复审后有修改，以最终验证记录中的哈希为准。
