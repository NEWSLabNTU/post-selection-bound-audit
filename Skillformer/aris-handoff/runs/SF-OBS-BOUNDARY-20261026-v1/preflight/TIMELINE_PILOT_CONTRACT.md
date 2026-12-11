# 实验室时间线预检（阶段 A pilot）执行合同（待批准）

合同：`SF-OBS-BOUNDARY-20261026-v1`。状态：`LOCAL_IMPLEMENTED / REMOTE_EXECUTION_NOT_AUTHORIZED`。日期：2026-10-28。本文件取代 `TIMELINE_PILOT_CONTRACT_20261028_001436.md`（复审 024 PASS，但元数据规则比错了列，原文件保留）和更早的 `TIMELINE_PILOT_CONTRACT_20261027_233847.md`（复审 023 BLOCK）。

这是 preregistration `execution_plan.A1_x_only_preflight` 的第一步。在你单独、明确批准第 7 节那一条命令之前，什么都不会在服务器上执行。

## 0. 本合同绑定的工具版本

| 文件 | SHA-256 |
|---|---|
| `D:\Codex\Skillformer\aris-handoff\tools\lab_timeline_probe_v1.py`（流式发送到服务器的唯一程序） | `54da32e5680d7e1e1717df6d1762f752b4fa9d16efcfdacaeecfd179f48682be` |
| `D:\Codex\Skillformer\aris-handoff\tools\validate_timeline_probe_v1.py`（本地验收） | `4b318880837089ddc1cc75cb11751072cfee700e09acaa4e5d59ff89488d9410` |
| `D:\Codex\Skillformer\aris-handoff\tools\test_lab_timeline_probe_v1.py` | `e79f4f0fab2498d2ae964455740fa3eabc9e216234c1ab1a807b8e4fa078e564` |

- 第 7 节的命令会先在本地用 `certutil` 计算探针的哈希，与上表做整行精确比对；不一致时以退出码 8 停止，不会连接服务器。所以你批准的，就是上表这份被复审过的字节。
- 复审后如果有任何改动，以最终验证记录中的哈希为准，并且命令中的哈希必须同步更新、重新提交你审批。

## 1. 目的

1. **父日志的元数据核验。** 读出每个 DB 分片 `log` 表中的 `logfile / vehicle_name / location / map_version / date / timestamp`，逐条核对分片属于登记的 recording。规则见第 6 节。全部检查都通过的 recording，才算合同 §5 所要求的“经过元数据核验的父日志”。
2. **B5 窗口规则的可行性。** 读出每帧的 `lidar_pc.timestamp`，把同一 recording 的全部分片合成一条时间线，按已登记的 B5 规则计算 anchor 和有效窗口。

阶段 A 只抽 4 条 recording（每个城市 1 条），目的是实测单个 DB 的读盘量和耗时，用来给阶段 B（全部 489 条）定预算；同时也会第一次看到 `log` 元数据的真实格式。阶段 B 另行审批，本次不请求。

## 2. 读什么、不读什么

- **登记文件。** 只读五个 SHA-256 已固定的登记 CSV（与 schema-only 预检相同）。每个文件一次最多读 8 MiB，先核对哈希再解析，最多 10,000 行。
- **allowlist 全量检查（只在内存中进行）。** 全部 6,887 行，每一行的 DB 文件名都必须属于它登记的 recording，且路径不重复；否则失败。这样，被选 recording 的任何分片都不可能挂在别的 recording_id 下被漏读。
- **候选池。** 只由登记字段推导：
  - 储备池 = `train_pool_v2` 去掉所有含已知 117 条暴露 recording 的 vehicle-day，再去掉 `test` 命名空间，预期 356 条 / 94 个 vehicle-day；
  - V0 = `development_v2_full` 去掉 `test`，预期 133 条 / 36 个 vehicle-day。
  - 117 条暴露 ID 内置在脚本中，并用哈希 `105bed04…` 自检。推导结果与登记容量不一致、与 confirmation/sealed20 有交集，或者池中出现 4 个城市以外的标签，都直接失败。
- **选样。** 每个城市取 `SHA256("SF-OBS-BOUNDARY-20261026-v1|timeline-pilot-v1|" + recording_id)` 最小的一条，共 4 条。本地校验器会重新计算并核对。
- **DB 读取。**
  - 只打开这 4 条 recording 登记的分片。每个分片必须：路径在提取根目录下，不含 `..`，链路上没有 symlink，是普通文件，大小与登记一致。
  - 打开方式：`mode=ro&immutable=1`，`query_only=ON`，`temp_store=MEMORY`，`trusted_schema=OFF`，禁止加载扩展。
  - 读数据之前，先在只允许读 `sqlite_master.type/name/sql` 的 authorizer 下确认 `lidar_pc` 和 `log` 都是普通表；如果是视图、虚拟表或缺失，直接失败。
- **列级 authorizer。** 只允许读 `lidar_pc.timestamp` 和 `log.{vehicle_name, date, timestamp, logfile, location, map_version}` 这 7 列，其余一律拒绝。被拒绝的包括：坐标与位姿、`lidar_pc` 的 token 和 `filename`、`log.token`、`SELECT *`、所有函数，以及装上 authorizer 之后的任何 PRAGMA。本地测试在位置列里埋了哨兵值，验证这些值读不到，也不会出现在输出中。
- **说明。** 时间线覆盖整条 recording，所以每个窗口中 3 s 未来段的*帧时间戳*也会被读取，用来判断这一段是否完整。时间戳不含任何位置或运动信息。

## 3. 窗口规则的落地方式（需要你确认的解读）

- 合并去重排序后，相邻帧间隔不超过 0.15 s 的连续部分构成一个“段”。
- **网格起点（按已登记文字的字面意思）：** “第一个具备完整 2 s 历史的时刻”= 第一个持续时间至少 2 s 的段的起点 + 2 s；之后每 5 s 一个网格点（`t_k = 起点 + 5 s × k`），只要 `t_k + 3 s ≤ 最后一帧` 就继续。复审 023 指出，我原先写的“第一帧 + 2 s”只在开头 2 s 内没有间隔时才与字面一致，现已改正。
- **有效：** `[t_k − 2 s, t_k + 3 s]` 整体落在同一个段内。无效的网格点照样计数，不移动网格去回避间隔。
- **anchor 身份：** `(recording, t_k 微秒)`。正式提取时取离 `t_k` 最近的帧，距离相同时取较早的一帧。
- **输出：** 每条 recording 的段边界（只有时间戳）、起点、网格点数、有效 anchor 数和有效 `k` 区间。有了段边界，校验器能完整复算全部 anchor；以后如果你要改用其他读法，也不必再读一次服务器。
- **代用说明（请你知情）：** B5 写的是“ego 位姿间隔超过 0.15 s”。这里用 `lidar_pc` 的帧时间戳代替，`ego_pose` 表不读，以免读到位置列。lidar 帧与位姿流的间隔不一定完全相同，所以这里的窗口计数是**暂定值**；正式提取每条记录时，会再按真实位姿检查一次，不合格的窗口记为无效并计数。

## 4. 限界与 fail-closed

- **解释器：** `python3 -I -S -B -`，脚本经 stdin 传入，服务器上不落地脚本、不生成 `.pyc`。只用标准库；不导入 nuPlan 或项目代码；不列数据目录，也不运行 `find/sort`。CPython 的导入机制会访问标准库目录，但不会碰数据或项目目录。
- **优先级：**
  - `nice -n 19`，`ionice -c3`，每个 DB 之后暂停 50 ms。
  - `ionice -c3` 只是最低 I/O 优先级，实际效果取决于数据盘的 I/O 调度器：BFQ 下接近“空闲时才读”，mq-deadline 下会排到最后但仍会被调度，`none` 下没有效果。这些措施都不是硬配额。
- **时间：** 内部 alarm 300 s，外部 `timeout` 330 s（`--kill-after=5s`）。SQLite progress handler、读取循环和每个 DB 之后都会检查截止时间。没有 pty，即使 SSH 断开，远端进程也会在上限内自行结束。
- **读盘预算：** 每个 DB 读完后检查 `/proc/self/io` 的 `read_bytes`，超过 2048 MiB 立即中止；最多超出一个 DB 的读取量。
- **规模：** 单库最多 400,000 帧；`log` 表最多 4 行；输出最多 4 MiB。
- **fail-closed：** 安全或完整性异常一律中止整次运行，以退出码 2 退出，不重试。这类异常包括：哈希不符、容量不符、文件名或路径不符、symlink、存在 sidecar、打开前后文件身份（device/inode/size/mtime/ctime）发生变化、authorizer 拒绝、超时、超预算。
- **stdout 只在最后写一次。** 如果 alarm 恰好打断这次写入，可能留下不完整的 stdout，但这时退出码一定是 2，按第 6 节的验收规则不会被接受。
- 元数据不一致和没有帧的 recording 属于数据性质，不会中止运行，而是如实报告。

## 5. 无法消除的影响

- **atime：**
  - 每个被打开的 DB 的 atime 可能更新一次（挂载为 `relatime`），输出会统计发生变化的文件数。
  - 五个登记 CSV 上次是在 2026-10-26 读的，已超过 relatime 的 24 小时窗口，这次的 atime **很可能**也会更新。
  - atime 更新不会改变 ctime，不会触发身份检查。
- **page cache：**
  - 被扫描的 `lidar_pc` 和 `log` 页会进入缓存。内核预读还可能把相邻的其他表页（如 `ego_pose`、`lidar_box`）一并带进内核缓存。
  - `lidar_pc` 原始行的其他列字节也会经过 SQLite 的进程内页缓存。
  - 准确的保证是：这些值**不会被解码进 Python，也不会写入输出**。
  - 阶段 A 约 40 个分片，量级预计在百 MB 以内，实测见输出的 `read_bytes`。不会做 cache drop，以免反过来干扰另一主线。
- **写入证据：** 输出会包含探针自身的 `write_bytes` 和 `wchar` 增量，在写 stdout 之前测量。验收要求 `write_bytes == 0`。
- **其他：** SSH 登录会留下常规的认证与登录记录；SSH、`timeout` 和 Python 会占用少量 CPU 与内存。
- **immutable 前提：** `immutable=1` 要求这些提取出来的 DB 在运行期间没有任何写入者。脚本会检查 sidecar 和文件身份，但无法证明不存在瞬时的原地修改。**执行前需要你确认另一主线不会写这些文件。**

## 6. 输出与本地验收

- stdout 只有一行 JSON，保存在本地运行目录；stderr 另存。服务器上不写任何结果。输出包含：常量与约束；两个候选池的计数与 489 行身份字段（只有身份信息）；4 条被选 recording 的分片元数据、元数据检查、段边界与窗口统计；I/O 与耗时实测。
- **元数据核验规则。** 一个父日志算“已核验”，需要同时满足：
  - 每个分片的 `log` 恰好 1 行；
  - 每个 `logfile` 等于 recording ID，或以 “recording ID + `_`” 开头；
  - 每个 `log.location` 等于登记的城市标签（`boston`、`las_vegas`、`pittsburgh`、`singapore`）；
  - 每个 `log.map_version`（去掉可能的 `.gpkg` 后缀）是该城市的 nuPlan 地图名：`us-ma-boston`、`us-nv-las-vegas-strip`、`us-pa-pittsburgh-hazelwood`、`sg-one-north`；
  - 每个 `vehicle_name` 中的数字按整数等于 recording 的 `veh-NN`（例如 `8` 等于 `veh-08`）。

  列的含义依据 nuplan-devkit 源码：`NuPlanDB.map_name` 返回 `log.map_version`；文档示例用 `location='boston'`、`vehicle_name='35'`。复审 024 发现我原先拿地图名去比 `location`，照原样运行会让 4 条记录全部核验失败，现已改正。

  这是第一次接触真实的元数据格式。如果某项因为格式差异不通过（例如车号写法不同），我会如实报告，并在阶段 B 之前提出规则修订，交你批准，不会自行放宽。
- **本地校验器** `tools/validate_timeline_probe_v1.py` 只读、不写文件，必须传入 `--expected-stage pilot --approved-max-read-mib 2048`。它会：
  - 逐层核对键集合，不允许出现任何多余字段；
  - 核对约束与已批准的 7 列一致；
  - 核对候选池计数、城市与命名空间规则，以及排除日不与储备池相交；
  - 每条结果的身份字段必须与登记池行一致；
  - 重算选样；
  - 用段边界完整复算网格起点、网格点、有效 anchor 和区间；
  - 用同一套函数复算元数据检查；
  - 核对读盘预算等于批准的 2048 MiB 且没有超出；
  - 要求 `write_bytes == 0`。
- 只有同时满足以下三条，才接受这份证据：命令退出码为 0；stdout 是完整的 JSON；校验器返回 VALID。元数据核验结果另行报告。

## 7. 待批准的唯一命令

由我在 PowerShell 中执行（不经 Git Bash，避免 MSYS 改写 `/d /c` 这类参数）。命令自带工作目录切换，只使用绝对路径：

```text
cmd.exe /d /c "cd /d D:\Codex\Skillformer && if exist D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\preflight\timeline_pilot_run01\stdout.json (exit /b 9) else ((certutil -hashfile D:\Codex\Skillformer\aris-handoff\tools\lab_timeline_probe_v1.py SHA256 | findstr /i /x /c:54da32e5680d7e1e1717df6d1762f752b4fa9d16efcfdacaeecfd179f48682be >nul || exit /b 8) && (type D:\Codex\Skillformer\aris-handoff\tools\lab_timeline_probe_v1.py | ssh.exe -T -o BatchMode=yes -o ConnectTimeout=10 -o ServerAliveInterval=15 -o ServerAliveCountMax=4 -o StrictHostKeyChecking=yes -o ForwardAgent=no -o ClearAllForwardings=yes thsxw@10.4.42.243 timeout --signal=TERM --kill-after=5s 330s nice -n 19 ionice -c3 python3 -I -S -B - --stage pilot --timeout-seconds 300 --max-read-mib 2048 --throttle-ms 50 > D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\preflight\timeline_pilot_run01\stdout.json 2> D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\preflight\timeline_pilot_run01\stderr.txt))"
```

- **退出码：**
  - 0 成功；
  - 2 探针 fail-closed；
  - 124 或 137 超时；
  - 255 SSH 失败；
  - 8 本地哈希不符，没有连接服务器；
  - 9 运行目录里已有结果，拒绝覆盖；
  - 其他任何非 0 值（例如 1 表示意外异常、ionice 或重定向失败，127 表示远端缺少程序）也都算失败。
- 运行目录 `timeline_pilot_run01\` 已在本地建好，目前为空。覆盖保护和 `certutil` 精确匹配都已用无害的替身命令在本地验证过。
- 一次批准只覆盖这一次运行。如需重跑，必须换新的运行目录，并重新审批。

执行后在本地运行验收（只读，不连服务器）：

```text
python -I -B D:\Codex\Skillformer\aris-handoff\tools\validate_timeline_probe_v1.py D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\preflight\timeline_pilot_run01\stdout.json --expected-stage pilot --approved-max-read-mib 2048
```

不管成功还是失败，结果和影响都会立即如实报告。执行之后，服务器动作重新上锁。

## 8. 放行条件

1. 本地测试通过：Windows 上 33 项（跳过 3 项 Linux 专属），WSL 系统 Python 3.10.12（与服务器同版本）上 33 项全部通过。
2. fresh reviewer 复审通过。
3. 你确认三件事：另一主线不会写这些提取出来的 DB；现在适合跑一次低优先级读盘（预计几分钟）；第 3 节的网格起点和 anchor 身份解读。
4. 你看到本合同后，明确批准第 7 节的那一条命令。

## 9. 之后的步骤（本次不请求）

- 阶段 B 将依据阶段 A 实测的单库读盘量与耗时，以及元数据格式，提出全部 489 条 recording 的读盘、时间上限、执行时段，以及必要时的元数据规则修订，单独审批。
- 拿到全部时间线证据后，在本地按 B4 规则分配角色、生成记录级 manifest；角色冻结是一个需要你批准的冻结步骤。
