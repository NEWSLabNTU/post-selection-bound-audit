# d0b07 本地准备报告 v1

日期：2026-11-02（Asia/Shanghai）  
合同：SF-OBS-BOUNDARY-20261026-v1  
结论：LOCAL_BUNDLE_VALIDATED / SCHEDULE_PLAN_PREPARED / NOT_REVIEWED / NOT_INITIALIZED / NOT_AUTHORIZED。

## 1. 范围和选择

D0 ledger revision 184 的 SHA-256 为 58395a29f5adff25804565e476dbe252d8b5c503f566a65732f95b6220bb9f64。账本有 82 个 NOT_STARTED；先排除历史首个 D0 2021.05.14.00.01.18_veh-30，再按字典序取前 40 个。所选父日志无重复，全部仍为 NOT_STARTED。

preparer v5 生成 control_upload.sh 大小 801,455 B，小于 runner v4 固定的 1 MiB 上限 1,048,576 B，因此没有缩减父日志数量。城市分布为 Pittsburgh 15、Singapore 25。

- request spec SHA-256：0191eed12c34dd7cf34b625f51accba2922f10de4b1d9bb5cf90082daaea2d55。
- canonical batch spec SHA-256：74c3c202e0c4090229290abc4bad988ea78a1b62cb6f70465f2b6232f44824d4。
- plan / upload list SHA-256：d68ac602308806211e3b6c267391c7cb1f84bdc98c3f3254fc0b342099768ed6 / 59a062f1ed523d87969c9a904c8a756d17f39ba8eaff93373222021c27f9b861。
- control script / manifest SHA-256：acfe593f39dab56c72a558dcf094cfe766a6518bfbd2691938fa6ebb251b4c3a / fb05789d22079355ee2e0f5f2e17fd3d9da810f910cfa6de3db8a8fbf4f137bf。
- planning metrics SHA-256：50f7a3c60cb7aa60c8b63b11ef6ff68b06641474d17262fe4e5b706ab1cea46a。

## 2. 规划量

冻结 grid_points=16,578、valid_anchors_provisional=13,406、284 个 DB 分片、分片字节 8,618,790,912 B。这些不是 extractor grid，也不是结果记录数。

| 城市 | 父日志 | grid | provisional | read 硬上限 B | rchar 硬上限 B | output cap B |
|---|---:|---:|---:|---:|---:|---:|
| Pittsburgh | 15 | 7,149 | 5,684 | 39,010,791,424 | 129,782,628,352 | 1,649,410,048 |
| Singapore | 25 | 9,429 | 7,722 | 66,248,142,848 | 188,387,803,136 | 2,187,329,536 |
| 合计 | 40 | 16,578 | 13,406 | 105,258,934,272 | 318,170,431,488 | 3,836,739,584 |

逐父日志 shard+map 合计 19,359,588,352 B。沿用既有六点 D0/V0 的 read_bytes/(shard+map) 中位数 1.35558785353449，粗估物理读 26,243,622,819 B；缓存和共享负载未覆盖，所以它不是保证或门槛。

活动耗时沿用 max(20, ceil(10 + 0.25 × valid_anchors_provisional))，合计 3,766 s。再加每父日志 30 s 最小双采样间隔及 60 s 冷却、且没有额外等待时，约 7,366 s（2 小时 2 分 46 秒）。逐父日志 timeout+冷却上界 45,600 s；计入每个父日志最多 1,800 s 门禁等待的完整上界 117,600 s。cutoff 会截断后续启动，不保证 40 个全部完成。

## 3. 时间证明

plan 固定：

- mainline_time_clock_basis=local；
- true_start_deadline=2026-11-03T07:00:00+08:00；
- true_next_mainline_action=2026-11-03T09:00:00+08:00；
- policy_expires_at=2026-11-03T07:50:00+08:00。

driver cutoff 为 min(07:00, 09:00-2880s)-300s=06:55。最后一个实际启动的 worker 必严格早于 06:55；本机 worker SSH 上限 3000s，因此严格早于 07:45 返回，早于 07:50 policy expiry 和 09:00 下一动作。

固定时钟记录 t8c1102b SHA-256 为 58c013beed06f35d7ff3d8eefdcb84999dfa186e2331fd39b4be782ca509cbf4，测量于约 2026-11-02 19:52:00.583204+08:00。到 07:50 约 11 小时 58 分，处于 24 小时有效期；未来每个动作启动前仍须重算年龄。

## 4. 本地验证

1. validate_scaleout_bundle_v2 exit 0，结果 SHA-256 e2dd6e92ce1583bb14c37c832479c7abb80c550b2963d6e7ed88698aca9d7c25，状态 STRICT_BUNDLE_VALIDATED_LOCAL_ONLY_NOT_AUTHORIZED。
2. validate_scaleout_batch_static_v1 exit 0，结果 SHA-256 d4fd6f87469519ca4349dd5c181743b0c6d71df83e1790e7323214b8d90d6540，状态 PASS_LOCAL_STATIC_CHECK_NOT_AUTHORIZED。

校验覆盖 40 个父日志的字典序、最新 revision 184、120 个上传文件、ledger 状态、worker request 与真实 driver 生成 argv 的一致性、固定公式和工具 SHA、CUDA_VISIBLE_DEVICES= 恰好一次且为空、历史父日志排除、固定 batch_sources SHA、cutoff 和 expiry 余量。最长本机证据路径 232，小于 240。

## 5. 一次性定时方案

D0B07_ONE_TIME_SCHEDULED_EXECUTION_PLAN_V1.md 固定：最早 04:00 启动 control-upload，最晚 05:30；通过后才进入 batch-extract。每个动作启动前都重新确认真实 gate 已打开、固定时钟记录年龄小于 24 小时、本机时刻仍在相应截止线前。晚于 05:30 时 control-upload 记为未运行；batch-extract 必须严格早于 06:55。

runner 返回或提权被拒后总是先 close、确认全锁，再读证据。任何异常、失败、断线或状态未知均保留 hold，不重试、不清理、不重连。方案没有创建定时器或后台任务；若未来需要执行器代码，须作为二级工具另行测试和复审。

- 一次性定时方案 SHA-256：fad214f7fce48b978d149b5b7374a6a391f206988e04f2c9bb8035cc2e9b9925。

## 6. 未初始化和授权边界

- 执行请求 SHA-256：dc69af166c0a8521d169b20a274d9fafbf59d42cbcf5ac8ebf21bd4fb8d8a8b8。
- 全锁 init draft SHA-256：b50bcf0d8760a44513c8ac2e5a862b8cf0501b1ec47f0284457f32c1aa97d68c。
- 核对时真实 execution_policy.json SHA-256 为 046f3c25095ddbb12f8fdbbbf295ea1d75c90928018c947b11946e8e99d915a5；不存在 scaleout_batch_d0b07 条目。本轮没有修改真实 policy。
- 没有连接服务器、读取 DB/地图/mini/数组/排除文件/另一主线文件或使用 GPU。
- control-upload、batch-extract、定时器、K、A4 和训练均未授权。

本报告是工程准备记录，不是科学结论。Claude 有限核对 PASS 后仍须由用户另行批准真实 policy 初始化和每个服务器动作。
