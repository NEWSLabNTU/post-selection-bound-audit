# 读取一试跑 read 唯一动作：PASS

日期2026-11-02；合同SF-OBS-BOUNDARY-20261026-v1。范围仅k_read1_sur的6父日志、13分片试跑，未执行全量。

## 执行和闭锁

固定request `cf89b05c…c031`、plan `87db335e…d8db`、gate `c3c98b18…5a28`、runner `94e86130…3776`、Claude回复 `6e694603…4c20` 和时钟记录 `58c013be…cbf4` 全部匹配。前置k_read1_sup为PASS，root和spec完全相同。

用户本次批准原文与evidence v1五项、hold/VPN/awake/60分钟确认、local expiry 00:15与server expiry00:10:58保存到USER_APPROVAL_V1.json，SHA `2092e09494c4353aa55a6235f83e2451e4fa6cf18a8f67915a0ceced4eb64eff`。

真实policy全锁init→open→唯一runner→先close→读证据离线核验→record-result PASS。仅runner命令申请require_escalated；所有gate命令默认权限。runner exit0，reader exit0；最终全部授权开关false、execution_forbidden=true，attempts_started=1。75个非目标条目保持不变，upload仍PASS。

| policy阶段 | SHA-256 |
|---|---|
| 初始 | cce3a984afa4ef8c99d8f6f8917c1c6108c817952389ac8e6b997f608f59c1db |
| init全锁 | df0bfec909d9ebeb15941f44ca7c88ed786bfb1688a171eb461cf50c9421a8b7 |
| open | 223d6c203e2588a35a94b0082e5e92e107bc76d722d4e2afa6f4cd7f4b8e5f53 |
| close | 724e50c0ac8282c32de8c38623fe3fd56278577a44c36bbd6c144db78b483ac2 |
| record-result PASS | 046f3c25095ddbb12f8fdbbbf295ea1d75c90928018c947b11946e8e99d915a5 |

## 本地和服务器起止

| 时钟来源 | 开始 | 结束 |
|---|---|---|
| 本地runner动作包络，北京时间 | 2026-11-02 23:13:36.997468+08:00 | 2026-11-02 23:14:12.387847+08:00 |
| 同一本地记录，UTC | 2026-11-02 15:13:36.997468Z | 2026-11-02 15:14:12.387847Z |
| 服务器原始时钟，UTC | 2026-11-02 15:09:35.716515Z | 2026-11-02 15:10:10.156073Z |
| 同一服务器时钟按+08显示 | 2026-11-02 23:09:35.716515+08:00 | 2026-11-02 23:10:10.156073+08:00 |

本地动作包络35.390379秒；服务器控制程序34.439558秒。服务器原始时间独立保存，不用本机时间替代。启动早于23:29截止。

## 验收与D4逐父日志计数

服务器返回READ_COMPLETE，reader exit0，实际reader wall为 **4.391332293860614秒**。10个既有上传文件读取前SHA复核通过；只在固定自己的root写report.json和reader.stderr。报告89307字节，SHA `2543bd6bba311bfbf97d7bd55afa689af8c9fdc313be93f080846bb3f0d10826`；SSH stdout120773字节，stdout SHA `e0f6bef827bfc3413e4cb9dc6896ba8070795178a151c4d35a5f199c94792e1b`，SSH stderr0字节，reader.stderr也按远端成功门禁确认为0。双端大小上限、base64、SHA和本地落盘后SHA核对均通过。

D2共65340条timeline帧、657条重建anchor行；D4的6父日志缺ego_pose总数为0：

| role | 父日志 | 分片 | D2 timeline帧 | 缺ego_pose行 |
|---|---|---:|---:|---:|
| D0 | 2021.08.25.18.10.09_veh-28 | 2 | 3020 | 0 |
| D0 | 2021.09.30.19.11.40_veh-44 | 1 | 33600 | 0 |
| V0 | 2021.06.14.13.29.49_veh-16 | 1 | 4500 | 0 |
| V0 | 2021.07.06.18.22.12_veh-35 | 1 | 24220 | 0 |
| A | 2021.08.30.14.36.46_veh-08 | 4 | 不读取A pose时间线 | 0 |
| A | 2021.10.18.14.24.40_veh-28 | 4 | 不读取A pose时间线 | 0 |

全部lidar_timestamps_us缺行列表为空。这里只能说明本次6父日志，没有把试跑0缺行推广为全量352父日志0缺行。

负载门禁两样本约30秒，hard/conservative均通过：load1=13.48/12.72；MemAvailable=48383976/49397884KiB；IO some/full avg60分别为0.04/0.02与0.02/0.01。阈值未改。

离线验收使用真实runner.validate_result，校验原始envelope、report字节、SHA/大小、scope、D4逐父计数、生产模块身份、policy已close；随后真实gate record-result再次校验并登记PASS。没有为验收再次连接服务器。

## 每片/每帧耗时及外推边界

既有固定reader只有一次总wall计时，**没有13个分片各自的独立计时**；不能从这一回执恢复每一片的真实独立耗时。下表为同一实测总wall的均摊值，包含导入模块及D2+D4两部分成本，不是单独SQL/单帧处理延迟：

| 分母 | 数量 | 平均秒 |
|---|---:|---:|
| 唯一DB分片 | 13 | 0.337794792秒/片 |
| 分片查询访问（D2 5次＋D4 13次） | 18 | 0.243962905秒/次 |
| D2有效timeline帧 | 65340 | 0.000067207412秒/帧，约67.207微秒 |
| 本地原始帧数元数据，含A | 119801 | 0.000036655222秒/原始帧，约36.655微秒 |

全量6168次分片访问按本次均值线性外推为1504.763秒；D0/V0预估14173470帧按本次均值外推为952.562秒。它们只是**未加余量的诊断外推**：没有包含最长1800秒资源等待、冷暖缓存差异、父日志复杂度与T8共存波动，也未消除选取少分片父日志的偏差。不能直接作为全量保证或获批时限。没有填写/修改全量spec、plan或请求；后续需另存预算版本、复审和用户单独批准。

## 证据与hold

原始证据在 `local_engineering_batch3/KR1/k_read1_sur/ATTEMPT1/`；报告原件为该目录report.json。SUMMARY SHA `6fcf4447c8ceb2f0deecc7669eee281a124a2d243bbfc1c45ff05c1cb509cd6c`；METHOD SHA `41442fb952964716be9edb0c07b76b8750b56d54159a9af3d3a5ad48c39211bb`。精确计数和速率另存READ_SANITY_METRICS_V1.json。

满足本次用户的exit0+证据无误条件，k-read1-sanity-read-hold-20261102于北京时间23:15:05.597068按预先决定自动释放，记录为HOLD_RELEASE_RECORD_V1.json。无重试、清理或自动重连；未使用GPU、未读B、未接触另一主线任何路径/环境。未读取地图、mini、数组或真实排除文件，未运行K/A4/训练；全量未执行。
