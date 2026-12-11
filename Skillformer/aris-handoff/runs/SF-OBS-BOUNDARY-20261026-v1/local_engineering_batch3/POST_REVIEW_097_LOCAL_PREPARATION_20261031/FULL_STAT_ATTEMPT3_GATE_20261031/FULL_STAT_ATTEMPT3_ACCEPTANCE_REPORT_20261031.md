# full-stat 第 3 次尝试验收报告

日期：2026-10-31  
合同：`SF-OBS-BOUNDARY-20261026-v1`  
结论：**请求 v2 第 6 节工程验收 PASS**。这只是固定路径 metadata stat 验收，不是提取、训练或科学结论。

## 1. 执行边界

- 用户只批准 n=3 一次尝试；复审 095/097/098、runner v2、请求 v2、脚本、request JSON、更新器 v3 和初始 policy 的 SHA 均在启动前精确匹配。
- `FULL_STAT_EXECUTE_V2_ATTEMPT3` 启动前不存在。
- open 与 close 使用默认本地权限，没有网络提升。
- 只有确切 runner 命令申请了 `sandbox_permissions=require_escalated`，理由为“仅用于用户已批准的 full-stat 第 3 次”。提升请求已发出并获准，runner 执行一次；宿主接口未暴露是否出现人工确认界面，因此该项记为“无法确定”。执行方式记录 SHA-256：`422de6b56bff86ffc3c784b13518d1d708f46950d11f54a11f255c3162b868e2`。
- runner 返回后，在读取 open/runner 证据前先执行 close。close exit 0；真实 policy SHA-256 为 `a4f0f8797bf70e51cfc6bfa92696b611d9ef94d1adfa8582bfcb243235dd670b`，19 个授权开关全部 false，`execution_forbidden=true`，计数为 3/3/3。
- 没有第 4 次、重试、清理、门槛放宽、stat 报告上传、地图复查、提取或其他服务器动作。

## 2. policy 审计链

- 批准 JSON SHA-256：`d7916b34910eabf88eef964c297a7fb998e5db23b22b986bf853936804a22685`。
- open audit SHA-256：`e57bafa6483cec38b22531d03eb60ef1905217543ef8124c4ee3193b3da1322e`。
- open：policy `ffa1c2e1…f171` → `e3244511…c36b`；恰好四个开关为 true；其他 45 个顶层条目相等；目标值外原始字节不变。
- close audit SHA-256：`c8da37841007f9a9396edc1f05f53b534f1486d3eaa37a3fbf867a5644478f3f`。
- close：before SHA 从 open audit 取得，`e3244511…c36b` → `a4f0f879…670b`；四个开关恢复 false；其他 45 个顶层条目相等；目标值外原始字节不变。

## 3. 服务器预检

stderr 完整内容：

```text
PREFLIGHT load1=11.08 mem_available_kib=41690916 io_some_avg60=0.00 io_full_avg60=0.00
```

| 闸门 | 实际值 | 门槛 | 结果 |
|---|---:|---:|---|
| load1 | 11.08 | ≤ 24.0 | PASS |
| MemAvailable | 41,690,916 KiB | ≥ 8,388,608 KiB | PASS |
| I/O PSI some avg60 | 0.00 | ≤ 10.0 | PASS |
| I/O PSI full avg60 | 0.00 | ≤ 5.0 | PASS |

## 4. 请求 v2 第 6 节逐项验收

| 条件 | 证据 | 结论 |
|---|---|---|
| returncode 0 | receipt returncode `0`；runner outer exit `0` | PASS |
| 无 transport error | `transport_error=null` | PASS |
| stdin stream complete | `stream_complete=true`，2,553 字节，脚本 SHA 与绑定一致 | PASS |
| stdout 为 canonical v3 | pinned runner 只有在 `canonical(report)==raw` 且 schema 为 `skillformer_parent_shard_stat_report_v3` 时才返回当前 PASS 状态 | PASS |
| 352 个父日志 | 报告 352，请求 352 | PASS |
| 3,295 个 DB | 报告字段与逐父日志重算均为 3,295 | PASS |
| 4 个地图文件 | 报告 4，请求 4 | PASS |
| 父日志和 DB 身份逐项相等 | role/archive/city/shard count/父日志总大小及每个 path+size 独立复核，错误数 0 | PASS |
| 地图身份逐项相等 | location/version/path/size/approved SHA 逐项复核，错误数 0；本次未重算地图 SHA | PASS |
| 禁止内容读取与列目录 | `data_opened=false`、`map_content_opened=false`、`directory_listed=false` | PASS |

runner 状态为 `REMOTE_REPORT_FIXED_PATH_GATE_PASS_PENDING_REQUEST_ACCEPTANCE`；上述独立核对完成后，本报告将请求第 6 节登记为 PASS。

## 5. 实际规模与证据

- DB 总大小：`335,370,305,536 B`。
- 4 个地图总大小：`1,282,191,360 B`。
- 合计：`336,652,496,896 B`，与 canonical 请求中的预期身份相符。
- SSH step 墙钟：`1.907 s`。
- stdout：1,093,148 B，SHA-256 `b2de1b37e88bf7b2b3f3d4622d6c2e98a8a8f340114728c0d2cf0d17a46019d6`。
- stderr：87 B，SHA-256 `0653fed138558defb5320b9e223e671a16d1c9aa6e6c1823936985de75693eac`。
- receipt SHA-256：`efc21eeecd1e0868c1662dc60cb6b23597657654ee7470f31085f939a5f0edfe`。
- summary SHA-256：`6e225d3b3654822db9424a37633ecd49d422ec21a5bd2a352ce4d6fc2a8f7869`。
- 机器可读验收：`REQUEST_V2_SECTION6_ACCEPTANCE.json`。

## 6. 停止边界

full-stat 已通过，但这不授权 stat 报告上传、四城市地图复查、首个 D0 导入、提取或第 4 次尝试。所有后续动作仍需另行准备、复审和用户逐项批准。本报告不作科学分析，未自审，等待 Claude cross-family 复审。
