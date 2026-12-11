# tools04 与首批 runtime v3 真实条目初始化及批准信息报告

状态：`BOTH_ENTRIES_INITIALIZED_FULLY_LOCKED / POLICY_COPY_BOUNDARIES_PASS / SERVER_NOT_CONTACTED / UNAPPROVED`。

## 1. Claude review 169

Claude Opus 5.5 / Anthropic，cross-family，会话不是 fresh；判定 PASS、0 blocking。canonical 与 trace response SHA 均为 `80e9abb21d6a30246fca5ddd6356a77840858caddf04acd5e0844614357a00d5`。该 PASS 只允许用户决定初始化，不授权服务器动作。

## 2. 顺序初始化结果

用户决定后，真实 policy 只执行两次本地 gate v9 `init`，没有 open：

1. `scaleout_batch_rcharv4tools04`：policy `3c5598a92c713dc55b6982782641b835137e0eecc2636501f869d6d141f02794` → `778f4b5958eb681d48e47aad8214b98f3cfbd6dd7848298ca65d115b4eb5a6b3`；其余 64 条相等；audit SHA `452a48d385eec1da72943f18150ff39661671bc27d76dae21c9ba24acb8aab4a`。
2. `scaleout_batch_full_d0_batch02_runtime_v3`：policy `778f4b59…a6b3` → `e5f4b3e74b77121e6d1e2a39462e527b51441ffd9e6bb4d1310b12fe4813f145`；其余 65 条相等；audit SHA `a21154335c5ea77ec58f30f5952cae94b87778dfcaea2c842caef4ae5a80fdbe`。

当前两个条目均为 `ALL_OPERATIONAL_SWITCHES_LOCKED`，`execution_forbidden=true`、`active_action=null`、18 个授权开关全 false；control-upload 和 batch-extract 均 attempts 0 / NOT_STARTED。23:00 前没有打开任何真实 gate。

## 3. 真实条目 policy 副本边界

测试 v1 因复用的历史夹具把 approval batch_id 写死为 tools03，被本地 gate 在 SSH 前拒绝；失败保留，真实 policy 未改。v2 只修测试夹具，SHA `4a00cfa220c32cfd645cc6ad7334545a444ca408f50f098791eb3ba09607254d`，Windows Python 3.9 `-I -B` exit 0：

- tools04 已初始化条目副本：control-upload 到 `ssh.exe` 的 `Popen` 前，随后副本重新上锁；
- runtime-v3 已初始化条目副本：control-upload 到 SSH 前；synthetic record-result PASS 后，真实 driver v13/run_batch 到首个 worker SSH 前；
- 真实时钟通过 validate_plan，cutoff `23:37+08:00`；8/8 CUDA 空值链通过；
- 只替换最终 SSH `Popen`，没有创建 SSH 进程；真实 policy 与权威 ledger 未改。

汇总结果 SHA `ffef0892e3e5c97158d9405bdbcac5f2ed3e1ee2371671db4d2aca92e6bbedaf`；runtime 详细结果 SHA `33327385a48796c75689d10e9cbbf7eed2f7b7d081cf69a361aca20058a18a17`。

## 4. 固定对象（批准文本必须完整绑定）

### tools04

- entry / batch：`scaleout_batch_rcharv4tools04` / `rcharv4tools04`；
- request SHA：`8773f9c52df7f7568e8a1bfb83811d8580956d74c72b8f167b44727ef74af436`；
- runner v3 SHA：`b8d0f995d1d8bddf6b35889271a5e5cc1d53471887aa8bdfacbbcf581aa8f68c`；
- plan / script / manifest SHA：`f270cce22b38b423342b7a2d3f7df370124df9bbf4eb790dc8ed106b616c32bf` / `875854d3e54d4ed1d6c0f46f143747e4d418269d57d86e80698e60e2445ad101` / `56ba84e79a861d4b9b9eb8cb486be9c8b81f75bd6a3f3ca756e30a9879378ad8`；
- review SHA：`80e9abb21d6a30246fca5ddd6356a77840858caddf04acd5e0844614357a00d5`。

固定命令：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v3.py' 'rcharv4tools04' 'control-upload'
```

### 首批 runtime v3

- entry / batch：`scaleout_batch_full_d0_batch02_runtime_v3` / `full_d0_batch02_runtime_v3`；
- request SHA：`349285438a8f48fc827514439c6ad6e7e2f95138d99bc1a80523bd1042c9f2fb`；
- runner v3 / driver v13 SHA：`b8d0f995d1d8bddf6b35889271a5e5cc1d53471887aa8bdfacbbcf581aa8f68c` / `630d26c4579c48c8ddb9b6179bd125eabb2ec7d4b9bda11de2a6185e1137fad9`；
- plan / script / manifest SHA：`e591054e0811b4356c50c1276ec426b8eff57de2baee337edebe1ffdd3502e5f` / `109e24a773df422da718f7495dc2e39a9f5e496a609cff50108081b753cd81ac` / `d199b796d5d7e3361f1173e8bbbaec72c7e18639f327b668ad5b9882f688c325`；
- clock / D0 ledger SHA：`88db68b656b738c9b4bc42a2cff4399bdebbab4fbb694226720a09a910b07a03` / `b894caf4a47a36676eb0302b42b9717fa65d81689713b600425450022e0aad24`；
- review SHA：`80e9abb21d6a30246fca5ddd6356a77840858caddf04acd5e0844614357a00d5`。

固定命令按顺序各最多一次：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v3.py' 'full_d0_batch02_runtime_v3' 'control-upload'
```

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v3.py' 'full_d0_batch02_runtime_v3' 'batch-extract'
```

## 5. Claude 起草批准文本时必须写明

1. 当前真实 policy SHA 为 `e5f4b3e74b77121e6d1e2a39462e527b51441ffd9e6bb4d1310b12fe4813f145`；每个动作返回后先 close 再读证据。
2. 打开每个真实 gate 前先读本机时间；任何 SSH 不得早于 `2026-11-01 23:00:00+08:00`。
3. tools04 必须在 `23:20` 前完成并工程验收 PASS 才可继续首批。它若更晚才 PASS，工具可供未来复用，但首批 v3 bundle 不再启动。
4. 首批 control-upload 必须验收并 record-result PASS 后才可打开 batch-extract；到 `23:37` 尚未进入提取时不得打开 batch-extract，bundle 不再使用。
5. 当前另一主线/T7 事实、VPN、本机唤醒、occupancy_window_id 和用户担保必须由用户在批准时重新确认；若 T7 仍运行，绑定已复审共存决定及回复 SHA `a70a32f1bb99aedfbf26bf891551d74d59b68e9387f410bd078474a507ad0b5c`。T7 之外的新动作仍须确认。
6. gate 的最低 quiet window 是 control-upload 20 分钟、batch-extract 60 分钟；tools04 请求因最长等待要求占用窗口至少覆盖 40 分钟。占用不到期，失败、断线、超时或状态不明时停止并继续占用，由用户决定释放。
7. 三个动作分别写 approval JSON 和执行方式记录，只对各自固定 runner 命令请求 `sandbox_permissions=require_escalated`。不重试、不清理、不自动重连、不放宽门槛。
8. 本批准范围不得扩展到 GPU、训练、K、A4、calib04、其他父日志或 T7 文件读取。

本报告不是批准；服务器动作仍为零，三个 action attempts 仍为零。
