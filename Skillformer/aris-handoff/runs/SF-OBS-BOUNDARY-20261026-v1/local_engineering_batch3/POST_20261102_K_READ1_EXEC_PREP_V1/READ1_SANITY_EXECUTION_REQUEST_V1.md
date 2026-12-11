# 读取一 SANITY_FIRST 执行请求（待 Claude 复审、待用户单独批准）

合同 SF-OBS-BOUNDARY-20261026-v1。此文件仅为具体请求，不是执行授权。

## 候选范围与输入

从固定 SHA 的本地 parents CSV、stat report 选 D0/V0/A 各两个，先按分片数，再总字节数、父日志名排序。没有打开服务器文件或 DB。共6父日志、13分片：

| role | parent | 分片 |
|---|---|---:|
| D0 | 2021.09.30.19.11.40_veh-44 | 1 |
| D0 | 2021.08.25.18.10.09_veh-28 | 2 |
| V0 | 2021.06.14.13.29.49_veh-16 | 1 |
| V0 | 2021.07.06.18.22.12_veh-35 | 1 |
| A | 2021.08.30.14.36.46_veh-08 | 4 |
| A | 2021.10.18.14.24.40_veh-28 | 4 |

最终顺序及每分片 path/size/mtime 由 `BUNDLES_V3/sanity_spec.json` 固定（SHA `838034e0461c01ade7ae9bd3f8ad4c0151445aacb6330db6071cd951abb79449`）。

上传 plan：`BUNDLES_V3/sanity_upload_plan.json`，SHA `816e5126f2dfabe417fd022d778c63ab17ce05839cf5ef1b1d64500e0f9f84aa`，entry=`k_read1_sup`。

读取 plan：`BUNDLES_V3/sanity_read_plan.json`，SHA `87db335e7cbc6b4ea8b7aa88ff9476c0c86b5b0fc2456eeda151ae0f7243d8db`，entry=`k_read1_sur`。

`BUNDLES_V1`、`BUNDLES_V2` 是开发历史，不用于执行；执行只用 BUNDLES_V3。plan 绑定 gate/runner/common/remote controller 全部源码 SHA；manifest 另列全部原件。

## 申请的两个独立动作

1. **upload**：自己的新唯一子目录 `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/k_read1_20261102_sanity_v1`，若已存在即失败，不复用/覆盖/清理。只上传 reader v2（`4b322da9…6c7dd`）、其8个固定 SHA生产模块、spec.json，共10文件；每个上传后重读核 SHA、regular/non-symlink/single-link。此动作不打开 DB。
2. **read**：只在同目录写 report.json、reader.stderr，复核10文件 SHA后运行原 reader v2。D0/V0 的 D2 会读 `lidar_pc.timestamp`、`ego_pose.timestamp`、token 元数据并调用生产 timeline/anchors；D4 对 D0/V0/A 检查 pose 行存在性。A 不调用 timeline、不读取 pose timestamp。DB 仅限 spec 声明且在 `/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted` 下的文件，只读且 size/mtime 绑定，不读 B。

每动作分别 init → open → runner一次 → **先close** → 读证据 → record-result。没有自动重试、清理或重连。read open 要求同root/spec的 upload 已闭锁并登记 PASS。两个动作均全锁初始化，不共享一次批准。

## 限额、共存和时间

- reader试跑上限600秒。负载门禁最长1800秒，30秒采样一次，连续两次 hard与conservative均通过才放行。hard：load1≤24、MemAvailable≥8 GiB、IO PSI some/full avg60≤10/5；conservative≤2/1。等待失败样本完整保留，门槛不放宽。
- upload远端整条命令上限1920秒，SSH本地1950秒；read远端2460秒，SSH本地2490秒；timeout-kill后无重连。reader独立CPU/地址空间8GiB/文件大小与wall限额。
- 报告原文上限 **134,217,728字节（128 MiB）**，SSH stdout总上限 **188,743,680字节（180 MiB）**，SSH stderr上限 **1,048,576字节**，输入脚本≤2 MiB。接收时执行流量上限，解base64前检查声明大小，解码后重算SHA和大小，本地落盘后再次重算SHA。
- 远端环境清空 CUDA_VISIBLE_DEVICES；使用既有固定解释器，不安装包、不修改环境；不接触另一主线路径、环境、data/h5、runtime或GPU。
- 共存使用 evidence **v1五项**：coexistence_decision_path、coexistence_decision_sha256、coexistence_other_mainline_job_name、coexistence_user_decision_verbatim、coexistence_other_mainline_reply_sha256。固定 `POST_20261102_T8_COEXISTENCE/T8_COEXISTENCE_DECISION_V1.json`，SHA `7d2a41b15444397e08a16d88d9bda30cb6cb1ac23eae54bf29536de260e51f67`。用户原文与另一主线回复 SHA 必须逐字取该JSON，job=T8。不得套用时钟链 evidence v2三项格式。
- 每次open必须有用户新的明确动作批准、Claude交付复审PASS SHA、occupancy_window_id、用户担保hold且未释放、VPN已连/本机唤醒，以及T8之外下一动作至少60分钟的确认。hold释放仍需用户决定；本执行链不自动修改另一主线状态。
- 批准时填 local expires_at、server_expires_at、24小时内固定的真实clock_measurement路径/SHA；server_expiry=local_expiry+offset。runner再扣完整RTT、30秒漂移和300秒安全余量。试跑现无新时钟授权，不自行测时。实际expiry还需足够覆盖动作完整预算。

## 可复核的命令模式与方法记录

固定本机解释器：`C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe`；所有Python命令带 `-I -B`。

gate真实入口为本目录 `k_read1_gate_v1.py`。对每个plan分别执行：

```text
python.exe -I -B <本目录>\k_read1_gate_v1.py init --policy <真实policy> --before-sha256 <当前SHA> --plan <对应plan绝对路径> --plan-sha256 <上列SHA> --request <本请求绝对路径> --request-sha256 <manifest所列本请求SHA> --audit <新本地audit路径>
python.exe -I -B <本目录>\k_read1_gate_v1.py open --policy <真实policy> --before-sha256 <当前SHA> --plan <同plan> --plan-sha256 <同SHA> --approval <用户批准JSON> --approval-sha256 <批准JSON的SHA> --audit <新open audit>
python.exe -I -B <本目录>\k_read1_runner_v1.py --policy D:\Codex\Skillformer\aris-handoff\config\execution_policy.json --plan <对应plan绝对路径> --plan-sha256 <上列SHA>
python.exe -I -B <本目录>\k_read1_gate_v1.py close --policy <真实policy> --before-sha256 <当前SHA> --plan <同plan> --plan-sha256 <同SHA> --open-audit <本次open audit> --open-audit-sha256 <SHA> --execution-started yes|no --audit <新close audit>
python.exe -I -B <本目录>\k_read1_gate_v1.py record-result --policy <真实policy> --before-sha256 <当前SHA> --plan <同plan> --plan-sha256 <同SHA> --audit <新result audit>
```

**只对上述runner命令单独申请require_escalated**，upload/read各一次；不对gate、preparer、整段shell或任意Python通配前缀提权。操作前保存实际命令/提权方法记录；runner同时写METHOD.json（argv、payload SHA/大小、shell=false、最大一次SSH）。该记录不伪称能自行检测外层实际提权，外层审批记录由执行者另存。

本地证据固定在 `local_engineering_batch3/KR1/<entry>/ATTEMPT1/`。SSH为固定OpenSSH argv+一次Popen，stdout/stderr以二进制保存。SUMMARY记录本地UTC起止和服务器原始UTC起止；可换算北京时间供用户转交。如SSH未成功或超时没有服务器回执，服务器时刻明确记不可得及原因，不用本机时钟伪造。

exit0→PASS；exit3→`MISSING_POSE_REQUIRES_USER`，先保留完整逐父缺行/时间戳并交用户，不能作正常完成或失败重试；超时/超限/其它失败→`FAILED_NO_RETRY`，异常hold保留。提权拒绝也先close，按记录目录是否存在如实登记未启动或已启动，不重开原动作。

## 试跑后的全量时限

用返回envelope的reader_seconds（排除门禁等待）计算：本次13个唯一分片，D2访问D0/V0的5片，D4访问13片，共18次分片访问。报告同时列 D2 timeline_row_count；本地scope保留各父原始frames，A只作存在性统计。

报告提供总秒/唯一分片、总秒/18次分片访问及总秒/D2有效timeline帧三个诊断速率，并写明混合D2+D4开销、冷暖缓存和T8共存争用，不假定线性保证。全量有3295唯一分片、D2 2873片、总6168次访问，D2预估14,173,470帧。按分片与帧两种外推取较大者，加入明确写出的保守余量后交用户决定；超过编译21600秒则先提出方案，不放宽门槛或自行拆动作。全量请求的实际时限当前保持“等试跑实测后填写”。
