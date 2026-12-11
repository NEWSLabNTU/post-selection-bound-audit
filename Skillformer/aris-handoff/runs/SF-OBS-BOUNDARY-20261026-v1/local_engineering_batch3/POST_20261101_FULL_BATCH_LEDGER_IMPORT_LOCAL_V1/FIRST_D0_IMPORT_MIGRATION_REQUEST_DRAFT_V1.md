# 首个 D0 非重跑导入迁移请求草案 v1

状态：**DRAFT / NOT AUTHORIZED / NOT EXECUTABLE**。本稿用于复审，不是服务器请求、账本迁移批准或 execution policy 变更。

## 固定对象

- 合同：`SF-OBS-BOUNDARY-20261026-v1`
- 角色/父日志：`D0 / 2021.05.14.00.01.18_veh-30`
- 原 attempt：`first_d0_extract_v1_20261031_attempt1`
- 原 request：`51a9eb19fca32dec6a3b79a1461e9a9e46e60540a08e460cf01a1a48b4f79e79`
- 原 policy：`f28110e5c29bffb055bcdba496df931324922188b2101c7e94dc97fc75ee3223`
- receipt v2 本地工具：`7bf5f506e6e3a9d3666ca827ea80d89a791b11f45ce01861cb725b9ca2c51357`
- 复审 086 回复：`267045c8c4c6c364f08774c6967fd8339debadb366a4d79430d55cd0d4031b44`
- full-stat v3：`b2de1b37e88bf7b2b3f3d4622d6c2e98a8a8f340114728c0d2cf0d17a46019d6`
- Las Vegas map report v4：`9cb106840284f3f2ad5a1236b6f66cb40a1d8931e841f94bfc13683034f876ff`
- 本地就绪快照的 D0 head：revision 8，`b894caf4a47a36676eb0302b42b9717fa65d81689713b600425450022e0aad24`

## 将来动作 A：metadata-only receipt v2（需单独批准）

建议只读原运行目录：

`/mnt/disk1/thsxw/skillformer_obs_boundary_v1/runs/first_d0_extract_v1_20261031_attempt1`

建议把 spec、acceptance decision 和输出 receipt 写入一个新的导入目录：

`/mnt/disk1/thsxw/skillformer_obs_boundary_v1/runs/first_d0_ledger_import_v2_attempt1`

不得写回、改名、清理或重新生成原 attempt 的任何文件。动作只允许：

- 重哈希固定白名单证据；
- 解析 summary/manifests/exclusions/supervisor receipt；
- 对 manifest 列出的数组做 `lstat`/元数据身份记录，不读取数组内容；
- 读取已上传的 full-stat 和 Las Vegas map report；
- 写新目录中的 spec、decision、receipt 和执行证据。

receipt v2 的服务器部署路径和 SHA 回读尚未确定，所以本稿故意不给可执行命令。正式请求必须在批准前补齐：工具上传或既有文件核验、四项资源预检、确切解释器、执行器、shell=False 原始字节传输、超时、stdout/stderr 落盘、SSH 断线验收和唯一 evidence 目录。

## 将来动作 B：本地账本迁移（需另行批准）

只有动作 A 的 receipt 被白名单回读并复审 PASS 后，才生成可执行 transition 文件。届时必须重新核对权威 D0 head；如果它不是本快照的后代、或父日志不再是无历史的 `NOT_STARTED`，立即停止。

允许的两步只有：

1. `NOT_STARTED → RUNNING`，固定原 attempt/request/policy；
2. `RUNNING → ENGINEERING_ACCEPTED`，固定新回读 receipt v2 的本地绝对路径和 SHA。

两步各产生新的不可变 revision。禁止跳过 RUNNING、禁止直接引用 completion markdown 或 review response 作为 terminal record、禁止覆盖当前 head、禁止在失败后自动重试。

## 当前阻塞

1. 本目录代码和测试尚未跨模型复审；
2. receipt v2 在服务器上的确切路径/是否已存在尚未核实；
3. acceptance decision 文件尚未由用户批准后生成；
4. 数组元数据只能在服务器原运行目录验证；
5. 非 JSON 证据的内容 SHA 本轮没有重算；
6. 两个将来动作都没有用户执行授权；
7. 真实 policy 没有为这两个动作建 gate。

任一阻塞未解除时，本草案不得转成命令。

