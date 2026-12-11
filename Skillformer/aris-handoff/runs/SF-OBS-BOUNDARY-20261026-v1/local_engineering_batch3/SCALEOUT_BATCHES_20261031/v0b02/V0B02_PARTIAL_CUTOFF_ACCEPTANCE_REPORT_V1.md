# v0b02 cutoff 部分完成工程验收报告 v1

结论：`PASS / PARTIAL_BATCH_ACCEPTED_PREFIX_VALIDATED_LOCAL_ONLY`。

## 1. 运行终态

- runner v4 仅运行一次，退出码 1；状态 `STOPPED_AT_START_CUTOFF`，原因 `no new parent may start at/after cutoff`。
- 计划 10 个父日志；前 5 个形成严格计划前缀并全部 `ENGINEERING_ACCEPTED`；余下 5 个未启动且保持 `NOT_STARTED`。
- `unclosed_running_parent=null`；没有失败或遗留 RUNNING 父日志；没有重试、清理或自动重连。
- runner 返回后已先 close；全部授权开关恢复 false，之后才读取证据。

## 2. 固定验收器

- 证据组装器仅从已存本地证据生成固定 spec，不连接服务器、不打开数组；组装结果接受 5、deferred 5。
- `validate_full_batch_acceptance_v4.py` SHA-256 `7e077fd39738b254d1d5f929537e62d5fdd57d1b560c32c2566ce2a2d7e8d067`，exit 0。
- acceptance spec SHA-256 `314277663a02ba9f5d0d19f40107f2aa4fb7951ff30c6b1abddc5e0fe4cc6c06`。
- validation result SHA-256 `819eac1e98d9f61bb18239b15ae821dd3bcf172b13222ee603d301a0cc440eea`。
- pre-ledger revision 66 SHA `8169adf6…345`，post-ledger revision 76 SHA `d8ac7be5…42db`，正好对应 5 个父日志各两次状态转换。
- control-upload 在同一 spec 中复核为 PASS，30 个上传文件。

## 3. 工程量

- 合计 records / formal exclusions / extractor grid：`3,882 / 577 / 4,459`，逐父日志和合计均满足 `records + exclusions = extractor_grid`。
- 最大 read / rchar / output 限额比例：`0.314438 / 0.336719 / 0.708706`。
- 最大 RSS：`1,433,568 KiB`；五个父日志 GNU wall 合计 `511.76 s`。
- 15 个门禁样本全部保留；hard-fail 0，conservative-fail 5。load1 `6.65–12.32`，最小 MemAvailable `33,857,008 KiB`，最大 I/O PSI some/full `5.05/4.84`。仅在连续保守门槛通过后放行，门槛未放宽。
- 五条 worker request → worker argv → extraction argv 均固定；`CUDA_VISIBLE_DEVICES=` 恰好一次且为空。未使用 GPU。

## 4. 每条 SSH 时序

服务器时刻列使用固定时钟 offset `-243 s` 从本机时刻换算，不是新增服务器读取。

| 父日志 | 本机 SSH 起止（+08:00） | 服务器换算起止（+08:00） | 门禁等待 s |
|---|---|---|---:|
| `2021.06.15.14.48.10_veh-38` | 19:28:06.115–19:33:12.334 | 19:24:03.115–19:29:09.334 | 152.521 |
| `2021.06.15.15.06.36_veh-47` | 19:34:12.760–19:35:29.990 | 19:30:09.760–19:31:26.990 | 31.013 |
| `2021.06.15.17.10.27_veh-47` | 19:36:30.419–19:39:23.310 | 19:32:27.419–19:35:20.310 | 61.509 |
| `2021.06.15.17.59.36_veh-38` | 19:40:23.740–19:42:13.814 | 19:36:20.740–19:38:10.814 | 31.109 |
| `2021.06.17.11.59.07_veh-38` | 19:43:14.210–19:45:49.186 | 19:39:11.210–19:41:46.186 | 31.016 |

## 5. 边界与收尾

- 本报告是工程验收，不是科学结论；没有打开数值数组、运行 loader、分析排除原因或授权下一批。
- 余下 5 个父日志必须从已验证 post-ledger head 生成新 plan；本批不自动重试。
- 用户已明确授权：已启动父日志全部验收通过时按部分完成登记，先 record-result，再释放 `wk1103b-clock-hold`。
