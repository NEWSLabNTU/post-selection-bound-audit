# 复审 099 后本地准备完成报告（待 Claude cross-family 复审）

状态：`LOCAL_PREPARATION_COMPLETE / NO_SERVER_ACTION / ALL_CURRENT_ACTION_GATES_LOCKED / NOT_SELF_REVIEWED`。

## 1. full-stat PASS 与 policy

- 复审 099 回复 SHA `12196dc4e0511dab40b3b1b7be3b4198a37ef6cc6028674377f5735c3c466e98` 已核实。
- 第 3 次 full-stat 在旧条目登记为 `PASS_ATTEMPT3_REQUEST_V2_SECTION6_ACCEPTED`。首次按键审计证明另外 45 个顶层条目完全相等、目标 value 之外原始字节不变；审计 SHA `966b6f3ca1da1c3766f1b369dd229bed523f6af30482dd43df16c8beaf84e011`。
- 新增独立条目 `post_review_099_scaleout_evidence_actions_20261031`，不再改 `post_review_091` 来管理新动作。初始化审计证明原 46 项完全相等；之后两次按键刷新均证明其他 46 项相等、目标外原始字节不变。
- 最终 policy SHA `e43d8ca08ff9a1cee0099f183b3abb8f98cde4fd63757130a74c9a52b8c84db7`。新条目 21 个 operational authorization 均为 false、`execution_forbidden=true`；旧 full-stat 条目 19 个 action authorization 也全为 false。两个历史字段名含 `*_authorized` 但只是既有已完成动作的事实记录，不是当前开关。

## 2. 新实现与完整 diff

- 通用 gate v4：`update_execution_policy_gate_v4.py`，SHA `a845af1630129e5b497fae38865632720d9a49ca05d29f0dea790f89ed627015`。
  - action 与允许置 true 的开关集合均硬编码；批准 JSON 不能传开关名。
  - 三个 action 各自编号；open 后未启动即 close 会记录 `NOT_RUN`、回滚编号并允许同号重开。
  - open/close 都只替换新 policy 条目的 value，核对非目标条目及前后原始字节。
- 新 runner：`aris-handoff/tools/scaleout_evidence_runner_v1.py`，SHA `298ccc1e8fcef21ad46483323bbcf1a60643ff1248c165de28b65e265ea5e4d0`；仅含 `stat-report-upload`、`map-recheck`、`map-reports-readback`。
- v3 gate → v4 完整 diff：`UPDATE_EXECUTION_POLICY_GATE_V4_V3_FULL.diff`，SHA `4e560e676535a451846d53d6eb7e45bc5ae1417b1fb08f373b4a76c0bf7454e3`。
- server runner v2 → evidence runner v1 完整 diff：`SCALEOUT_EVIDENCE_RUNNER_V1_SERVER_RUNNER_V2_FULL.diff`，SHA `9020e15b64d51e5dfb83cd1b310217b4cc5717161ac746156c823b1a6f751e7e`。
- driver v3、worker v2、监督器、回执、finalizer、server runner v2 均未修改。

## 3. 三个未批准动作

### stat-report-upload

- prepare/finalize SHA：`27e87b4e3c8a44b48f7bf3c4b8e4cb722857baaedc97c4e081f1f0b4ef1490fd` / `3bfc13699b43c90447e932d1690e0542caa38acf0dc960b973817af5a169b777`。
- 请求文档 SHA：`53a0ee0daf771a4baa1a90ae88a95abd01b6454654232d7ee7285b155857fb16`。
- 固定上传第 3 次 stdout 1,093,148 B，SHA `b2de1b37e88bf7b2b3f3d4622d6c2e98a8a8f340114728c0d2cf0d17a46019d6`；只用 `.partial`、回读校验、原子改名，不重跑 stat。

### map-recheck

- prepare/execute SHA：`ddc667b4d0df8ea17fd5e4c6dda9801d576dbcf4839fd4cf1e887ec0d8f9937b` / `c5306e7b784751754ca434151143129f2304fd005e589bfb9655b52df427ca95`。
- 请求文档 SHA：`916dd2f0fc2ae71211c2969c5906ceacd9127d2dea91744890063edc1c0bd09d`。
- 四份 canonical request SHA：新加坡 `cd37b326…9ee10`、波士顿 `fb59b8be…ad6e7`、匹兹堡 `0995da0c…f318`、拉斯维加斯 `8ccef3a5…5068f`；构建审计 SHA `35adb7da8415751cf90b7f770fd6a6cdf7da05d95214845b87ecdba63e6c9de1`。
- 顺序、D0 身份、S/M 及物理/逻辑上限已固定；用服务器已有 supervisor v4 强制最终读盘判定。读 DB 会引用另一主线的 extracted 目录，因此每城未来批准都必须重新确认独占窗口。

### map-reports-readback

- readback 脚本 SHA `95b0a28d4ca889225138a54f1026400f5c816da600b512c338742ab50716ff9c`；请求文档 SHA `2284001a3fabb7fb000a97d32a82d8183d08a7351d3d5e984cea74a7a74ea358`。
- 一次只读一个已 PASS 且在 policy pin 了 path/attempt/report SHA 的城市；4 MiB 上限，不列目录、不写服务器、不重跑地图，验收要求服务器/传输/本地三方 SHA 相同。

三个动作都使用固定四项预检。未来每个动作只允许对确切 runner 命令申请 `sandbox_permissions=require_escalated`；gate open/close 不提权，并须记录宿主执行方式。所有 `.sh` 是命令记录，不是已执行代码。

## 4. 本地合成测试

- Attempt 1 原样保留：gate 8 pass/1 fail（真实 policy 已有新条目后测试仍按“条目不存在”比较）；runner 5/5；AST 编排参数引号错误而未运行。
- Attempt 2 原样保留：PowerShell 函数参数与 `$args` 冲突，三次 Python 均进入 REPL，虽退出 0 但不认作测试证据。
- Attempt 3 为有效证据：gate 9/9、runner 拒绝路径 5/5、Python AST 6/6、五个 shell `bash -n` 5/5，全部 exit 0。summary SHA `a6eabf904da5fa02396c3ee824788f53348a52d04d7cbd476ba31c6096a75bf5`。
- 覆盖：编号错误、城市跳序、runner/request SHA 不符、第五个开关、批准记录夹带开关名、执行/未执行 close、同号重新 open、真实 policy 字节副本其他条目相等。
- `bash -n` 仅因本地沙箱禁止 MSYS/WSL 启动而使用宿主权限执行；未启用网络、未连接服务器、未读真实/mini 数据。

## 5. 边界与下一步

本轮没有服务器连接、端口探测、真实/mini 数据读取、安装、GPU、loader、模型或科学分析，也没有自审。三份请求均是 `UNAPPROVED`。下一步仅交 Claude 做 cross-family 复审；即使 PASS，任何服务器动作仍须用户逐项批准。

driver v4、worker v3、首个 D0 导入、监督器等工具上传、服务器时钟测量和校准均按用户要求延期到四城地图全部 PASS 之后。
