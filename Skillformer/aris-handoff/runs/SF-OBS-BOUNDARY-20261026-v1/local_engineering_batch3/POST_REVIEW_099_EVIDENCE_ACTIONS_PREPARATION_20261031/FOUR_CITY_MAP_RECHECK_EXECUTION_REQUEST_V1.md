# 四城市 D0 地图对齐复查请求 v1（未批准，一次只可一城）

状态：`UNAPPROVED / PENDING_CROSS_FAMILY_REVIEW / ALL_SWITCHES_FALSE`  
合同：`SF-OBS-BOUNDARY-20261026-v1`

## 1. 固定顺序、读取范围与相互影响

每次批准只能运行一个城市，且顺序不可跳过：

| 顺序 | 城市 | 固定 D0 父日志 | DB 分片 | S（B） | M（B） | 物理 read_bytes 上限（B） | 逻辑 rchar 上限（B） | 请求 SHA-256 |
|---:|---|---|---:|---:|---:|---:|---:|---|
| 1 | 新加坡 | `2021.09.10.07.07.06_veh-49` | 6 | 154,406,912 | 317,575,168 | 2,619,465,728 | 2,424,799,232 | `cd37b326815c15f718da7e8cdafc19a666d1cacb3fc4dc7abe577fc350b9ee10` |
| 2 | 波士顿 | `2021.09.07.15.28.24_veh-40` | 6 | 278,966,272 | 254,087,168 | 2,680,537,088 | 2,669,084,672 | `fb59b8be03cd5dc6bdf144f94b0bf0c3d9db454aef0f45028e9e17a75e5ad6e7` |
| 3 | 匹兹堡 | `2021.09.03.17.40.20_veh-42` | 3 | 313,593,856 | 186,761,216 | 2,647,838,720 | 2,538,291,200 | `0995da0c228571bc06c3ecc53980080232d28d9dfbdad92757f985533c9bf318` |
| 4 | 拉斯维加斯 | `2021.05.14.18.15.19_veh-35` | 27 | 2,883,121,152 | 523,767,808 | 5,554,372,608 | 14,164,426,752 | `8ccef3a52e3ff8c072adfede4132c9e5a059582036aa48197a419c0fa5c5068f` |

公式固定为 `physical=S+M+2,147,483,648`、`rchar=4*(S+M)+536,870,912`，由服务器已有 supervisor v4 最终计量门禁。单文件上限 48 MiB、可见输出 64 MiB、每进程地址空间 8 GiB；地图工具子进程墙钟 900 秒、远端包装 1,080 秒、本机单次 SSH 1,200 秒。每次 prepare 和 execute 都重新检查 `load1<=24.0`、`MemAvailable>=8,388,608 KiB`、I/O PSI `some avg60<=10.0`、`full avg60<=5.0`。

地图工具只接受这四个冻结 D0 父日志，读取请求中列明的 `log.logfile/map_version`、`ego_pose timestamp/x/y`、地图 `meta` 与 `baseline_paths`。不得读取 A、B、future/target/label，不得访问 `data/h5` 或 `runtime`。

重要影响：读 DB 的进程会打开另一主线目录 `/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2` 下的固定分片。每次用户批准必须明确确认另一主线当前没有服务器动作，并给出足以覆盖本次上限的窗口；本门禁最低要求为下一次 preflight/launch 至少 20 分钟以后。没有该确认就不得打开。

## 2. 固定实现与控制文件

- runner：`298ccc1e8fcef21ad46483323bbcf1a60643ff1248c165de28b65e265ea5e4d0`
- gate v4：`a845af1630129e5b497fae38865632720d9a49ca05d29f0dea790f89ed627015`
- prepare：`map_recheck_prepare_v1.sh`，`ddc667b4d0df8ea17fd5e4c6dda9801d576dbcf4839fd4cf1e887ec0d8f9937b`
- execute：`map_recheck_execute_v1.sh`，`c5306e7b784751754ca434151143129f2304fd005e589bfb9655b52df427ca95`
- 服务器已有 map tool v4：`3d49d6ca618cb8552ef1d5508ab843d06ab442139324c8eafee33103bf4b4368`
- 服务器已有 supervisor v4：`cb9c70905eebe0176c966a24aa8082629b906b53b275eeac4029a45c32bc279f`
- frozen helper：`fd4dd9f0fa9abf2055d28f546df89542a57c521929e394d96514f893cc2f7377`
- frozen parents.csv：`ff525b696b2e1cae5876a0576ba560f8c578712e47b5f44ac4bcf67b1424b4ca`

四份 canonical v4 请求大小依次为 2,544、2,524、1,863、7,630 B；路径、size、mtime 全部来自已验收 full-stat stdout。prepare 只新建本线唯一 attempt 目录；SCP 只写其中 `request.json.partial`；execute 验证后原子改名、运行复查并写该 attempt 下的 report、receipt、stdout/stderr、GNU time、压力和硬限制记录。失败产物原样保留。

## 3. 未来每城批准后的确切命令

gate v4 会检查 stat-report-upload 已 PASS、该城市是首个未 PASS 城市、前城均 PASS，且只打开 map-recheck 的硬编码开关。open/close 不提权。只对以下命令申请 `sandbox_permissions=require_escalated`：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_evidence_runner_v1.py' 'map-recheck'
```

执行器返回或宿主拒绝提权后先 close，再读证据；执行方式记录要求同 stat-report-upload。城市和编号由 policy 批准记录绑定，命令行不能另传城市或开关。

## 4. 验收与停止

只有 transport 三步均成功，map report 为 v4、固定 D0 身份一致、`aligned_by_precommitted_rule=true`、`future_target_or_label_read=false`、`directory_listing=false`，且 supervisor v4 为 `completed`、leader exit 0、group clear、最终计量完整、无错误/触发、实际 read_bytes/rchar/output 均不超表中门槛，才能提交该城工程验收。runner exit 0 仍需逐项核对。

任一前城未 PASS、身份/SHA/mtime/size 不符、预检超限、工具/请求已存在、读盘/输出/时间/地址空间超限、SSH/SCP/提权失败，均停止且不重试、不清理、不放宽；不得自动进入下一城。本请求不授权报告回传以外的后续提取、训练或科学分析。
