# 四城市 D0 地图对齐复查请求 v2（未批准，一次只可一城）

状态：`UNAPPROVED / PENDING_CROSS_FAMILY_REVIEW / ALL_SWITCHES_FALSE`  
合同：`SF-OBS-BOUNDARY-20261026-v1`

## 1. 固定顺序、读取范围与资源上限

每次批准只能运行一个城市，且顺序不可跳过：

| 顺序 | 城市 | 固定 D0 父日志 | DB 分片 | S（B） | M（B） | 物理 read_bytes 上限（B） | 逻辑 rchar 上限（B） | 请求 SHA-256 |
|---:|---|---|---:|---:|---:|---:|---:|---|
| 1 | 新加坡 | `2021.09.10.07.07.06_veh-49` | 6 | 154,406,912 | 317,575,168 | 2,619,465,728 | 2,424,799,232 | `cd37b326815c15f718da7e8cdafc19a666d1cacb3fc4dc7abe577fc350b9ee10` |
| 2 | 波士顿 | `2021.09.07.15.28.24_veh-40` | 6 | 278,966,272 | 254,087,168 | 2,680,537,088 | 2,669,084,672 | `fb59b8be03cd5dc6bdf144f94b0bf0c3d9db454aef0f45028e9e17a75e5ad6e7` |
| 3 | 匹兹堡 | `2021.09.03.17.40.20_veh-42` | 3 | 313,593,856 | 186,761,216 | 2,647,838,720 | 2,538,291,200 | `0995da0c228571bc06c3ecc53980080232d28d9dfbdad92757f985533c9bf318` |
| 4 | 拉斯维加斯 | `2021.05.14.18.15.19_veh-35` | 27 | 2,883,121,152 | 523,767,808 | 5,554,372,608 | 14,164,426,752 | `8ccef3a52e3ff8c072adfede4132c9e5a059582036aa48197a419c0fa5c5068f` |

公式为 `physical=S+M+2,147,483,648`、`rchar=4*(S+M)+536,870,912`。地图工具子进程墙钟 900 秒、远端包装 1,080 秒、本机单次 SSH 1,200 秒；prepare 240 秒、SCP 300 秒，因此本机最坏总时间为 1,740 秒（29 分钟）。每次 prepare 和 execute 均检查 `load1<=24.0`、`MemAvailable>=8,388,608 KiB`、I/O PSI `some avg60<=10.0`、`full avg60<=5.0`。

监督器的 `--output-root` 是尚不存在的 `$RUN/visible_output`，地图报告仍直接写 `$RUN/report.json`。因此本流程的 `final_output_bytes` 预期且必须等于 0，监督器登记的 64 MiB visible-output 上限在此布局下不起约束作用。实际输出约束是 `prlimit --fsize=50,331,648`，即 report、stdout、stderr 每个单文件最多 48 MiB；脚本另写 `artifact_sizes.txt` 记录三者实际大小。

地图工具只接受这四个冻结 D0 父日志，只读请求白名单中的 `log.logfile/map_version`、`ego_pose timestamp/x/y`、地图 `meta` 与 `baseline_paths`。不得读取 A、B、future/target/label，不得访问 `data/h5` 或 `runtime`。

## 2. 另一主线窗口硬门槛

读 DB 的进程会引用 `/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2`。每次用户批准必须明确确认另一主线当前没有服务器动作，且下一次 preflight/launch 至少 **35 分钟**以后。gate v5 与 runner v2 都硬编码检查 35 分钟；34 分钟必拒绝。依据是本机最坏 29 分钟、服务器时钟约慢 4 分钟，并保留额外余量。stat-report-upload 和 map-reports-readback 不引用该目录，仍为 20 分钟。

## 3. 固定实现与控制文件

- runner v2：`9d5024494c4dee444940981ebb705902f1dc963da0f87e7a0e361a111b4f871f`
- gate v5：`d110eb0bba32c9f79f5cd071607ed303fc0f4c5258376766df38524792fc99d7`
- prepare v1：`ddc667b4d0df8ea17fd5e4c6dda9801d576dbcf4839fd4cf1e887ec0d8f9937b`
- execute v2：`b98a030ca4574c8838347b8970a25db913b753b4bdc778a754f1f9da02ec0b47`
- 服务器已有 map tool v4：`3d49d6ca618cb8552ef1d5508ab843d06ab442139324c8eafee33103bf4b4368`
- 服务器已有 supervisor v4：`cb9c70905eebe0176c966a24aa8082629b906b53b275eeac4029a45c32bc279f`
- frozen helper：`fd4dd9f0fa9abf2055d28f546df89542a57c521929e394d96514f893cc2f7377`
- frozen parents.csv：`ff525b696b2e1cae5876a0576ba560f8c578712e47b5f44ac4bcf67b1424b4ca`

四份 canonical v4 请求和 SHA 保持不变。prepare 只新建本线唯一 attempt 目录；SCP 只写其中 `request.json.partial`；execute 验证后原子改名并写 report、receipt、stdout/stderr、GNU time、压力、硬限制和实际文件大小。失败产物原样保留。

## 4. 未来每城批准后的确切命令和结果登记

gate v5 检查 stat-report-upload 已 PASS、该城市是首个未 PASS 城市、前城均 PASS，并只打开 map-recheck 的硬编码开关。open/close/record-result/approve-retry 都不提权。只对以下命令申请 `sandbox_permissions=require_escalated`：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_evidence_runner_v2.py' 'map-recheck'
```

执行器返回或宿主拒绝提权后先 close，再读证据。验收和 cross-family 回复落盘后，必须用 gate v5 `record-result` 登记 PASS 或 FAILED；结果未登记时下一尝试被拒绝。城市 FAILED 后 gate 拒绝重开，只有 `approve-retry` 带用户批准原文把该城转为 `RETRY_APPROVED` 后，新的单独批准才可再开。

## 5. 验收与停止

只有 transport 三步成功，map report 为 v4、固定 D0 身份一致、`aligned_by_precommitted_rule=true`、`future_target_or_label_read=false`、`directory_listing=false`，supervisor v4 为 completed、leader exit 0、group clear、最终计量完整、无错误/触发、read_bytes/rchar 不超表中门槛、`final_output_bytes=0`，且 report/stdout/stderr 实际大小均不超 48 MiB，才能登记该城工程 PASS。runner exit 0 仍需逐项核对。

任一前城未 PASS、身份/SHA/mtime/size 不符、预检超限、工具/请求已存在、读盘/时间/地址空间/fsize 超限、SSH/SCP/提权失败，均停止且不重试、不清理、不放宽；不得自动进入下一城。本请求不授权报告回传以外的提取、训练或科学分析。
