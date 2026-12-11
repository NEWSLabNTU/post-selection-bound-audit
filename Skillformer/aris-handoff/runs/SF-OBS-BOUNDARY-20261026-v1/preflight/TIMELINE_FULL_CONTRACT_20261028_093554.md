# 实验室时间线预检（阶段 B：全部 489 条）执行合同（待批准）

合同：`SF-OBS-BOUNDARY-20261026-v1`。状态：`LOCAL_IMPLEMENTED / REMOTE_EXECUTION_NOT_AUTHORIZED`。日期：2026-10-28。本文件取代 `TIMELINE_FULL_CONTRACT_20261028_092347.md`（原文件保留）。

这是 preregistration `execution_plan.A1_x_only_preflight` 的第二步。依据：
- 阶段 A 结果 `timeline_pilot_result_20261028_084148.json`（校验 VALID）；
- 元数据规则修订的批准记录 `TIMELINE_METADATA_RULE_REVISION_APPROVAL_20261028_085637.json`。

在你单独、明确批准第 8 节的某一条命令之前，什么都不会在服务器上执行。

## 0. 本合同绑定的工具版本

| 文件 | SHA-256 |
|---|---|
| `D:\Codex\Skillformer\aris-handoff\tools\lab_timeline_probe_v2.py`（流式发送到服务器的唯一程序） | `11585930cdb964fcee2a85668f3e6be96a5aac920f74781124e7cf7bd51d064a` |
| `D:\Codex\Skillformer\aris-handoff\tools\validate_timeline_probe_v2.py`（本地验收） | `0770e49dfad65a17f859312e6e2d9869fc50dd3626f2df13fe4a9db69b88c2c4` |
| `D:\Codex\Skillformer\aris-handoff\tools\test_lab_timeline_probe_v2.py` | `c4f5d7fea0daf5c538c2ad0cc408f3b19b7370c2307965378ea7c5ad11552041` |

- 每条命令都会先在本地用 `certutil` 计算探针哈希，并与上表做整行精确比对；不一致时以退出码 8 停止，不连接服务器。
- 复审后如有任何改动，哈希、命令和本合同都会重新生成，再交你审批。
- 阶段 A 用的 v1 工具和证据保持原样，不改动。

## 1. 目的

对两个候选池的全部 489 条 recording（储备池 356 条，V0 133 条），完成两件事：

1. 父日志元数据核验；
2. B5 窗口时间线计算。

拿到这份证据后，才能在本地按 B4 规则分配角色、生成记录级 manifest。这里给出的窗口计数仍是暂定值，理由与阶段 A 相同：用 lidar 帧时间戳代替位姿间隔。

## 2. 与阶段 A 的差异（只有三处）

1. **元数据 location 规则（已获你批准）。** `log.location` 等于登记的城市标签，或等于该城市的 nuPlan 地图名，二者之一即可。其他四项检查不变。
   - 不接受别的城市的标签或地图名，也不接受带 `.gpkg` 后缀的 location。
   - 用 v2 规则在本地重算阶段 A 已保存的数据，4/4 通过（不连服务器）。
2. **分批。** 新增 `--batch K/N` 参数。全部 489 条按 recording_id 排序后，第 K 批取第 K、K+N、K+2N…个位置（从 1 起数）。
   - 交错分批让每批的城市和池子构成接近，成本也接近。
   - 批次为空时 fail-closed。
   - pilot 阶段只允许 `1/1`。
3. **上限与记录。**
   - schema 名改为 `skillformer_nuplan_timeline_probe_v2`。
   - 输出增加 `batch` 字段，以及 `limits` 字段（记录本次的 `--timeout-seconds` 和 `--throttle-ms`），校验器会核对这两个值与批准值一致，并要求耗时不超过批准的时间上限。
   - full 阶段的硬上限从 v1 的 14,400 s / 80 GiB 收紧为 1,800 s / 16 GiB，输出上限 16 MiB。
   - 实际命令用的值更小，见第 4 节。
   - 批次参数只接受 ASCII 数字的 `K/N` 整串，不接受前后空白、换行或前导零。

其余部分与阶段 A 合同 §2–§4、§6 完全相同，包括：
- 只读 5 个哈希固定的登记 CSV；
- allowlist 全量 6,887 行做归属检查；
- 候选池推导，以及与登记容量 356/94、133/36 的核对；
- `mode=ro&immutable=1` 打开方式和普通表检查；
- 列级 authorizer，只允许 7 列；
- 文件身份前后核对、sidecar 检查、`/proc/self/io` 读盘预算；
- 窗口规则：字面起点、anchor 身份，以及暂定计数的说明（你已于 2026-10-28 确认）。

## 3. 选样

- 每批都会重新推导两个候选池，输出 489 行身份字段（只含身份信息），供本地校验器复算。
- 四批合起来正好覆盖全部 489 条，每条只出现一次。

| 批次 | recording | 储备池 / V0 | las_vegas / singapore / pittsburgh / boston |
|---|---|---|---|
| 1/4 | 123 | 90 / 33 | 40 / 31 / 28 / 24 |
| 2/4 | 122 | 88 / 34 | 40 / 31 / 24 / 27 |
| 3/4 | 122 | 87 / 35 | 40 / 29 / 30 / 23 |
| 4/4 | 122 | 91 / 31 | 39 / 32 / 23 / 28 |

阶段 A 的 4 条 recording 也在其中，会按 v2 规则重新核验，作为统一的一份证据。

## 4. 预算

**估算依据：**
- 阶段 A 实测：44 个分片，读盘 42.2 MB，探针耗时 3.3 s，其中 2.2 s 是每个 DB 50 ms 的停顿。折合每个 DB 读约 0.91 MiB、处理约 25 ms。
- 阶段 A 没有直接测量缓存状态。读盘量（42.2 MB）大于 rchar（30.0 MB），44 个 DB 的 atime 也全部更新，据此推断主要是冷读；如果缓存更冷或磁盘更忙，实际值可能更高。
- 阶段 A 抽到的分片平均 86.6 MB，小于登记子集的平均值 113.9 MB，所以按 1.31 倍放大，取每个 DB 约 1.2 MiB、约 33 ms。
- 分片数没有在本地登记到 recording 级。按登记比例估算：储备池每条约 9.4 个，V0 每条约 10.8 个，合计约 4,790 个；上限是 allowlist 全部 6,887 个。

| | 分片 | 读盘 | 耗时（无争用） | 耗时（处理慢 3 倍） |
|---|---|---|---|---|
| 每批（估计） | 约 1,200 | 约 1.4 GiB | 约 100 s | 约 180 s |
| 四批合计（估计） | 约 4,790 | 约 5.6 GiB | 约 6.6 min | 约 12 min |
| 四批合计（上限 6,887 分片） | 6,887 | 约 8.1 GiB | 约 9.6 min | 约 17 min |

**每批的硬上限：**
- 内部 alarm 600 s，外部 `timeout` 630 s（`--kill-after=5s`）；
- 读盘 4,096 MiB，超出即中止，最多多读一个 DB；
- 输出 16 MiB（预计每批约 0.8 MB）；
- `nice 19`、`ionice -c3`，每个 DB 之后停 50 ms。

这些上限约为估计值的 3 倍。超出内部时间或读盘上限时，这一批以退出码 2 中止；外部 `timeout` 触发时为 124 或 137。两种情况都不输出结果。

## 5. 限界与 fail-closed

与阶段 A 合同 §4 相同，只把时间和读盘上限换成上面的每批值。补充三点：

- **停止规则。** 第 K+1 批只有在第 K 批同时满足第 7 节的三条单批验收条件（退出码 0、完整 JSON、校验 VALID），并且我已向你报告这一批的结果和影响之后，才会开始。任何一条不满足就停止，后续批次都不执行。先如实报告，再由你决定是否重跑或调整；一律不自动重试。
- **暂停阈值。** 即使某一批 VALID，只要它的读盘超过 2.8 GiB（约为每批估计的 2 倍），或探针耗时超过 360 s（约为每批估计上沿的 2 倍），后续批次也先暂停。我报告实测值，由你决定是否继续；打包批准也适用这一条。
- **最多一个进程。** 同一时刻只有一个探针进程（`MAX_PARALLEL_RUNS=1`）。正常结束的批次之间至少间隔 60 s。
- **SSH 断开后的等待。** 远端没有 pty，SSH 断开（退出码 255）或本地中止后，远端探针仍可能运行到它自己的上限（最多 635 s）。这种情况下，至少等 635 s 才会开始任何新的运行。
- **每批前的检查。** 执行前重新核对 `execution_policy.json` 中这一批的授权和你给出的确认时间窗口，以及运行目录为空。

## 6. 对另一主线的影响

- **读盘（估计）：** 四批合计约 5–8 GiB，分成四段，每段约 2–3 分钟。均以最低 CPU/I/O 优先级运行，但 `ionice` 不是硬配额，效果取决于数据盘的调度器。
- **读盘与时间（强制上限，最坏情况）：** 每批最多 4,096 MiB 再加一个 DB 的读取量，最长 635 s（630 s 外部超时加 5 s 强制结束）。四批合计最多约 16 GiB、约 42 分钟，另加批次之间的间隔。
- **page cache：** 被扫描的页会进入内核缓存，估计合计约 5–8 GiB，最坏约 16 GiB。服务器有 64 GB 内存，可能挤掉另一主线已缓存的页。和阶段 A 一样，不做 drop 或 fadvise。
- **atime：** 约 4,800 个 DB 的 atime 可能各更新一次。登记 CSV 的 atime 可能更新。文件内容和 inode、size、mtime、ctime 都不变；任何变化都会中止。
- **写入：** 探针不写任何文件，不留结果文件、脚本或 `.pyc`。验收要求 `write_bytes == 0`。但每次 SSH 登录会在服务器上留下常规的认证与登录记录，共 4 次。
- **其他：** 少量 CPU 和内存（每批 Python 进程预计 < 200 MB）。
- **immutable 前提：** 每批执行前，都需要你确认运行期间另一主线不写这些 DB，并且这个时段适合读盘。

## 7. 输出与本地验收

- 每批的 stdout（一行 JSON）和 stderr 存在各自的运行目录 `timeline_full_run01_b{K}of4\`。这四个目录已在本地建好，都是空的。
- **单批验收**需要同时满足三条：退出码 0；stdout 是完整的 JSON；下面的校验返回 VALID。

  ```text
cmd.exe /d /c "(certutil -hashfile D:\Codex\Skillformer\aris-handoff\tools\validate_timeline_probe_v2.py SHA256 | findstr /i /x /c:0770e49dfad65a17f859312e6e2d9869fc50dd3626f2df13fe4a9db69b88c2c4 >nul || exit /b 8) && (certutil -hashfile D:\Codex\Skillformer\aris-handoff\tools\lab_timeline_probe_v2.py SHA256 | findstr /i /x /c:11585930cdb964fcee2a85668f3e6be96a5aac920f74781124e7cf7bd51d064a >nul || exit /b 8) && python -I -B D:\Codex\Skillformer\aris-handoff\tools\validate_timeline_probe_v2.py D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\preflight\timeline_full_run01_b1of4\stdout.json --expected-stage full --expected-batch 1/4 --approved-max-read-mib 4096 --approved-timeout-seconds 600 --approved-throttle-ms 50"
cmd.exe /d /c "(certutil -hashfile D:\Codex\Skillformer\aris-handoff\tools\validate_timeline_probe_v2.py SHA256 | findstr /i /x /c:0770e49dfad65a17f859312e6e2d9869fc50dd3626f2df13fe4a9db69b88c2c4 >nul || exit /b 8) && (certutil -hashfile D:\Codex\Skillformer\aris-handoff\tools\lab_timeline_probe_v2.py SHA256 | findstr /i /x /c:11585930cdb964fcee2a85668f3e6be96a5aac920f74781124e7cf7bd51d064a >nul || exit /b 8) && python -I -B D:\Codex\Skillformer\aris-handoff\tools\validate_timeline_probe_v2.py D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\preflight\timeline_full_run01_b2of4\stdout.json --expected-stage full --expected-batch 2/4 --approved-max-read-mib 4096 --approved-timeout-seconds 600 --approved-throttle-ms 50"
cmd.exe /d /c "(certutil -hashfile D:\Codex\Skillformer\aris-handoff\tools\validate_timeline_probe_v2.py SHA256 | findstr /i /x /c:0770e49dfad65a17f859312e6e2d9869fc50dd3626f2df13fe4a9db69b88c2c4 >nul || exit /b 8) && (certutil -hashfile D:\Codex\Skillformer\aris-handoff\tools\lab_timeline_probe_v2.py SHA256 | findstr /i /x /c:11585930cdb964fcee2a85668f3e6be96a5aac920f74781124e7cf7bd51d064a >nul || exit /b 8) && python -I -B D:\Codex\Skillformer\aris-handoff\tools\validate_timeline_probe_v2.py D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\preflight\timeline_full_run01_b3of4\stdout.json --expected-stage full --expected-batch 3/4 --approved-max-read-mib 4096 --approved-timeout-seconds 600 --approved-throttle-ms 50"
cmd.exe /d /c "(certutil -hashfile D:\Codex\Skillformer\aris-handoff\tools\validate_timeline_probe_v2.py SHA256 | findstr /i /x /c:0770e49dfad65a17f859312e6e2d9869fc50dd3626f2df13fe4a9db69b88c2c4 >nul || exit /b 8) && (certutil -hashfile D:\Codex\Skillformer\aris-handoff\tools\lab_timeline_probe_v2.py SHA256 | findstr /i /x /c:11585930cdb964fcee2a85668f3e6be96a5aac920f74781124e7cf7bd51d064a >nul || exit /b 8) && python -I -B D:\Codex\Skillformer\aris-handoff\tools\validate_timeline_probe_v2.py D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\preflight\timeline_full_run01_b4of4\stdout.json --expected-stage full --expected-batch 4/4 --approved-max-read-mib 4096 --approved-timeout-seconds 600 --approved-throttle-ms 50"
  ```

  每条校验命令会先用 `certutil` 核对校验器和它加载的探针的哈希（第 0 节），不一致时以退出码 8 停止。校验在本地运行，使用 PATH 上的 Python（目前是 3.9.13），不连服务器。
  校验器会逐层核对键集合、约束、批次字段、候选池、批次选样、身份字段，并复算全部 anchor 和元数据检查。它还要求：读盘预算等于批准的 4,096 MiB 且没有超出；记录的时间上限和停顿等于批准的 600 s 和 50 ms，且耗时不超过 600 s；`write_bytes == 0`。
- **完整性验收**：四批都通过之后，再运行一次覆盖检查。

  ```text
cmd.exe /d /c "(certutil -hashfile D:\Codex\Skillformer\aris-handoff\tools\validate_timeline_probe_v2.py SHA256 | findstr /i /x /c:0770e49dfad65a17f859312e6e2d9869fc50dd3626f2df13fe4a9db69b88c2c4 >nul || exit /b 8) && (certutil -hashfile D:\Codex\Skillformer\aris-handoff\tools\lab_timeline_probe_v2.py SHA256 | findstr /i /x /c:11585930cdb964fcee2a85668f3e6be96a5aac920f74781124e7cf7bd51d064a >nul || exit /b 8) && python -I -B D:\Codex\Skillformer\aris-handoff\tools\validate_timeline_probe_v2.py D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\preflight\timeline_full_run01_b1of4\stdout.json D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\preflight\timeline_full_run01_b2of4\stdout.json D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\preflight\timeline_full_run01_b3of4\stdout.json D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\preflight\timeline_full_run01_b4of4\stdout.json --expected-stage full --coverage 4 --approved-max-read-mib 4096 --approved-timeout-seconds 600 --approved-throttle-ms 50"
  ```

  它要求正好四份输出（`--coverage 4`），按 1→4 的顺序各自 VALID、登记信息完全相同、合起来覆盖 489 条且每条只出现一次。
- 只有覆盖检查也通过，阶段 B 证据才算完整。部分完成的批次会保留并如实报告，但不能单独用于角色分配。
- 元数据核验不通过的父日志会如实列出，不会自行放宽规则。如有新的格式差异，先报告，再提出修订供你批准。

## 8. 待批准的命令

由我在 PowerShell 中执行（不经 Git Bash）。命令只使用绝对路径；每条都带本地哈希门禁（退出码 8）和覆盖保护（退出码 9）。

**建议的批准方式：**
1. 先只批准第 1 批。执行后我报告实测的读盘量、耗时和影响。
2. 第 2–4 批由你决定：
   - 逐批批准；或者
   - 一次批准“按 2→3→4 顺序执行，按第 5 节的停止规则执行”。这种打包批准必须同时写明两项确认（另一主线不写这些 DB；可以读盘）所覆盖的时间窗口，例如“今天 14:00–16:00”。窗口之外的批次不会执行，需要你重新确认。

批次之间的间隔见第 5 节。每次批准只覆盖所列的那几次运行。如需重跑，必须换新的运行目录，并重新审批。

**第 1 批：**

```text
cmd.exe /d /c "cd /d D:\Codex\Skillformer && if exist D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\preflight\timeline_full_run01_b1of4\stdout.json (exit /b 9) else ((certutil -hashfile D:\Codex\Skillformer\aris-handoff\tools\lab_timeline_probe_v2.py SHA256 | findstr /i /x /c:11585930cdb964fcee2a85668f3e6be96a5aac920f74781124e7cf7bd51d064a >nul || exit /b 8) && (type D:\Codex\Skillformer\aris-handoff\tools\lab_timeline_probe_v2.py | ssh.exe -T -o BatchMode=yes -o ConnectTimeout=10 -o ServerAliveInterval=15 -o ServerAliveCountMax=4 -o StrictHostKeyChecking=yes -o ForwardAgent=no -o ClearAllForwardings=yes thsxw@10.4.42.243 timeout --signal=TERM --kill-after=5s 630s nice -n 19 ionice -c3 python3 -I -S -B - --stage full --batch 1/4 --timeout-seconds 600 --max-read-mib 4096 --throttle-ms 50 > D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\preflight\timeline_full_run01_b1of4\stdout.json 2> D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\preflight\timeline_full_run01_b1of4\stderr.txt))"
```

**第 2 批：**

```text
cmd.exe /d /c "cd /d D:\Codex\Skillformer && if exist D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\preflight\timeline_full_run01_b2of4\stdout.json (exit /b 9) else ((certutil -hashfile D:\Codex\Skillformer\aris-handoff\tools\lab_timeline_probe_v2.py SHA256 | findstr /i /x /c:11585930cdb964fcee2a85668f3e6be96a5aac920f74781124e7cf7bd51d064a >nul || exit /b 8) && (type D:\Codex\Skillformer\aris-handoff\tools\lab_timeline_probe_v2.py | ssh.exe -T -o BatchMode=yes -o ConnectTimeout=10 -o ServerAliveInterval=15 -o ServerAliveCountMax=4 -o StrictHostKeyChecking=yes -o ForwardAgent=no -o ClearAllForwardings=yes thsxw@10.4.42.243 timeout --signal=TERM --kill-after=5s 630s nice -n 19 ionice -c3 python3 -I -S -B - --stage full --batch 2/4 --timeout-seconds 600 --max-read-mib 4096 --throttle-ms 50 > D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\preflight\timeline_full_run01_b2of4\stdout.json 2> D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\preflight\timeline_full_run01_b2of4\stderr.txt))"
```

**第 3 批：**

```text
cmd.exe /d /c "cd /d D:\Codex\Skillformer && if exist D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\preflight\timeline_full_run01_b3of4\stdout.json (exit /b 9) else ((certutil -hashfile D:\Codex\Skillformer\aris-handoff\tools\lab_timeline_probe_v2.py SHA256 | findstr /i /x /c:11585930cdb964fcee2a85668f3e6be96a5aac920f74781124e7cf7bd51d064a >nul || exit /b 8) && (type D:\Codex\Skillformer\aris-handoff\tools\lab_timeline_probe_v2.py | ssh.exe -T -o BatchMode=yes -o ConnectTimeout=10 -o ServerAliveInterval=15 -o ServerAliveCountMax=4 -o StrictHostKeyChecking=yes -o ForwardAgent=no -o ClearAllForwardings=yes thsxw@10.4.42.243 timeout --signal=TERM --kill-after=5s 630s nice -n 19 ionice -c3 python3 -I -S -B - --stage full --batch 3/4 --timeout-seconds 600 --max-read-mib 4096 --throttle-ms 50 > D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\preflight\timeline_full_run01_b3of4\stdout.json 2> D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\preflight\timeline_full_run01_b3of4\stderr.txt))"
```

**第 4 批：**

```text
cmd.exe /d /c "cd /d D:\Codex\Skillformer && if exist D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\preflight\timeline_full_run01_b4of4\stdout.json (exit /b 9) else ((certutil -hashfile D:\Codex\Skillformer\aris-handoff\tools\lab_timeline_probe_v2.py SHA256 | findstr /i /x /c:11585930cdb964fcee2a85668f3e6be96a5aac920f74781124e7cf7bd51d064a >nul || exit /b 8) && (type D:\Codex\Skillformer\aris-handoff\tools\lab_timeline_probe_v2.py | ssh.exe -T -o BatchMode=yes -o ConnectTimeout=10 -o ServerAliveInterval=15 -o ServerAliveCountMax=4 -o StrictHostKeyChecking=yes -o ForwardAgent=no -o ClearAllForwardings=yes thsxw@10.4.42.243 timeout --signal=TERM --kill-after=5s 630s nice -n 19 ionice -c3 python3 -I -S -B - --stage full --batch 4/4 --timeout-seconds 600 --max-read-mib 4096 --throttle-ms 50 > D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\preflight\timeline_full_run01_b4of4\stdout.json 2> D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\preflight\timeline_full_run01_b4of4\stderr.txt))"
```

**退出码：**
- 0 成功；
- 2 探针 fail-closed；
- 124 或 137 超时；
- 255 SSH 失败；
- 8 本地哈希不符，没有连接服务器；
- 9 运行目录已有结果，拒绝覆盖；
- 其他非 0 值也都算失败。

不管成功还是失败，结果和影响都会立即如实报告。每一批执行之后，服务器动作都重新上锁。

## 9. 放行条件

1. 本地测试通过：Windows 和 WSL 系统 Python 3.10.12（与服务器同版本）。
2. fresh reviewer 复审通过（same-family provisional）。
3. 每批执行前，你确认两件事：另一主线运行期间不写这些 DB；这个时段可以读盘。打包批准时，确认须写明所覆盖的时间窗口。
4. 你明确批准第 8 节中的具体批次。

## 10. 之后的步骤（本次不请求）

- 覆盖检查通过后，在本地按 B4 规则（固定比例、vehicle-day 整体分配、最大余数）分配角色，生成记录级 manifest。
- 角色冻结是一个需要你批准的冻结步骤。
- 冻结前还需要报告：被元数据核验排除的父日志，以及各角色的暂定窗口数。
- preregistration 登记了一条后备规则：如果按 B4 分配后 B 少于 80 个父日志，在角色冻结前释放 `test` 命名空间。真要用到这条规则，`test` 命名空间的 recording 需要另做一次时间线读取。那次读取不在本合同范围内，届时另行提出、另行审批。
