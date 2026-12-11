# D v0.26：真实两微批端到端完成

## 结论

同一个实际 `production_cli.py run` 已在全新服务器隔离总账中顺序完成原登记四锚点：C v1.8 真实 SDK 转换 → 每 recording 独立提交 → 批末唯一索引 → E v0.12 原生 AutoBot H5/fileobj → 修正 checker → 下一微批。不是 hard-stop/mock 正例。CLI、有限监督器均 exit 0，耗时 101.742 秒。

| 微批 | 场景 / recording | A 精确目标 | 预期 ego 训练目标 | 场景 sdc 映射 | 差异 |
|---|---:|---:|---:|---:|---|
| isolated-tiny-01 | 2 / 2 | 42/42 | 2/2 | 2/2 | missing/unexpected/duplicate/unmapped 全 0 |
| isolated-tiny-02 | 2 / 2 | 36/36 | 2/2 | 2/2 | missing/unexpected/duplicate/unmapped 全 0 |

本轮逐批调用 native `process_data_chunk`；不声称执行了两目录一次联合 `load_data`，该旧验收不由本轮替代。没有模型前向、Wayformer、生产 batch 0002–0020、全量 H5 或训练。没有重新转换首批 1,416 场景。

## 实际调用与版本

- 隔离根：`/mnt/disk1/thsxw/unitraj_av2_v1/isolation/d26_e2e_a2`。
- 实际计划完整 SHA：`6ccaa8a0ea3482ff2f5685eb8b0f9fce6f89dd122bc0fb61b356cccc044a6ce6`；保存于 `server_evidence/config/PLAN.json`。计划的 production/continuation/wayformer/full_h5/training 全 false；单独批准文件只授权 ISOLATION_E2E 两个既定微批。
- 唯一 D CLI SHA：`9a7fbc178fb796b1ffb7f37ec2927896208cbbc31480a552a74c02fff0dd1876`。
- D C adapter SHA：`9472e9b5eb53d6985b146a35f2600f94d998f6ec72ee5a7023fdb55545ce1e35`。
- D E adapter SHA：`10b4f1d0122cd2dedb77f37bf5ae2ad1e2e99a61e1309e2aaaaa74e2c1a8e00c`。
- C dispatcher SHA：`394ccd7f47cc99f177ea3eca74f036ebdda070d97215cc3e20cc73ac645ff829`，直接调用 `RecordingDispatcher.dispatch`，不是手填回执。
- E writer SHA：`97aeb1d48404d38c0137ab2fd578ff5dc2a751bcc0281ffdff21e30064b239a6`，实际 CLI `--plan --plan-sha256 --batch-id --reservation-token`，D 先 reserve，E authorize/commit；没有重复整批预占。
- 修正 checker SHA：`7640ffd1fcc36175f18d671b47629bc1da37cade9a0a70423c1d526b6ef524b2`。
- 共享预占函数 SHA：`7c6935403f60cc34eec04b7536b8b7b90cb5a7f7b0ff918a6945e56d29c12cfe`；逻辑与预占分域，未将含余量上限反传 writer。
- UniTraj commit `dea7c7447bb5ea68d907ef7e6f50cbcad80e7476`；实际 patched base_dataset SHA `c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3`；AutoBot dataset SHA `620f04d3a80dbb66d6c17bd49f2ec09a80d3c735a2034c20392e14e7b8084a41`。
- A 完整 SHA `355221cd865cfa03fc1959d44a4547501b1d8643c67dc0c5a2a7b20bedcc8fb3`；原 tiny 名单 SHA `0d5ae773555cb97b2939fcc0bdb65bc98979e0203e2cb6f623a26c390b69b096`。未重选锚点、未改 A 资格。

每批 `dispatch.launch/exit.json`、`dispatch.result.json`、`e_native.launch/exit.json`、`e_native_receipt.json`、`autobot_sample/checker.stdout.json` 与 `ACCEPTED_BATCH.json` 提供真实 PID/start-ticks、调用参数、逐目标表、独立 sdc 轨迹检查、原生 H5 hash 与 RPC 提交回执。C `index → ../recordings/.../scenarios` 被 E 真正读取且校验，没有改 mapping 或搬迁产物。

## 账目与退出后占用

隔离账本：61 笔预占全部 COMMITTED，ACTIVE=0、HELD=0、inflight=0。

| 类别 | 提交次数 | 提交字节 |
|---|---:|---:|
| recording 场景根 | 4 | 15,314,944 |
| 批末索引 | 2 | 73,728 |
| AutoBot 样本根 | 2 | 55,037,952 |
| D 控制证据文件 | 53 | 294,912 |
| 合计 | 61 | 70,721,536 |

D 的参数、启动身份、stdout/stderr、退出/验收回执逐文件先预占、授权，再写入并提交，不维持跨 C quiescence 的控制 ACTIVE token。子进程输出用各 32 MiB 有界内存管道收集；身份记录成功前有一字节启动屏障；超时不重试、不派发下一批，明确标记子进程可能仍在写而不伪称已退出。

bootstrap 代码包、配置、isolated SQLite/日志和容器目录走一次固定开销 envelope；运行结果记录 bootstrap 文件分配量 30,326,784 B，小于已登记的 4 GiB。最终含证据归档的整个隔离目录为 101,199,872 B。固定开销不再重复加到逐场景均值。各 stage 固定开销在本隔离配置明确为 4 GiB，生产配置未改。

退出后已计费根实测合计 70,705,152 B，较提交少 16,384 B，分别是两批首个 recording 根各少 8,192 B。符合运行时临时目录退出清理的既有量级，但本轮只记录两个时点差，不声称已追踪每次 unlink；没有为差额手改账本或返还额度。D 未发删除命令。两份 H5 退出后完整 SHA 与提交回执一致：

- tiny01 `b4ae299aa31af0fa2bfcd9df1c109b019381612af52dc88141e38cd4925c3346`
- tiny02 `96bd513d517b0aa8deecf33e3d51c9d4216e2e25b5235e4416547b62b2c33fe3`

H5 均保留在服务器原隔离目录，不传回本机、不删除。

## 生产边界和资源证据

生产仅只读取证：本次统一摘要格式下，前后 business hash 均为 `412d02351ed6e78197a37bdcc2c86bcf73e394bb3daa4dd55c43a11950c3e734`，9 reservations / 12 artifacts / 8,820 events / 3 budgets / 2 metadata。该规范化方法不等同旧报告格式，不拿不同格式 hash 横比。前后 DB/WAL/SHM/socket 的 fuser 唯一 PID 均 893054；生产服务未重启，旧 HELD 未操作。

隔离 scheduler PID 1781166，实际 CLI PID 1781167，监督器 PID 1781157；均记录 start-ticks，最终 `/proc` 不存在。隔离调度器在有限 CLI 正常退出后由其创建者正常 TERM（exit -15）；只处理本轮新建服务，不碰生产 PID。原启动 SSH 结束后另一次只读 SSH 见监督器 PPID=1、SID=1781157、无 TTY、stdin=/dev/null、stdout/stderr 为服务器文件。

每次服务器作业先 nvidia-smi；GPU 占用来自既存其他进程，D CPU-only、计算进程 1、数值线程 1。实测可用内存约 35.5 GB、load 约 6.2；实际实时磁盘闸保持 4,000,000,000,000 B，最后 df 可用约 8.3816 TB。无 sudo、现有终端输入、生产 RPC 写或服务端代码修改。

## 失败与反例完整保留

1. a1 在真实任务前的只读预检停止：Python SQLite context manager 只结束事务而未关连接，`fuser` 看到 D 自己 PID 1780101。补显式 `close()` 后以新 a2 路径运行；a1 无隔离账本、转换、H5。不是忽略第二写者，也未重跑任何已转换场景。`attempt1_bootstrap/production_before.json` 保留该事实。
2. 本机计费测试先有配置 cap 错误、沙箱 loopback 权限错误、Windows `os.execv -c` 引号错误。修正测试夹具并显式申请本机 loopback 执行后，实际 RPC 5 文件提交 PASS，unsettled=0；磁盘提供者是明确合成 6 TB，不冒充服务器 df。
3. 当前 D CLI 的 14 个合成正负例全通过，涵盖同入口两批循环、实际 mock 调用次数、计划/sample/model/approval hash、预算、df、新 HELD、目标/SDC 门控失败、派发失败、回执计划错绑、超时。仅证明调度停止行为；不声称在真实数据上人为造成这些失败。真实 C/E 能力由上面的 a2 端到端证明。测试结果保留旧字段 `NOT_RUN_PENDING_HANDOFF` 是该合成夹具自己的未测范围，不能当全局 E2E 状态。
4. 实际 C 转换 stderr 为空；E native 日志有字体解析 INFO（2 次）与未选择对象类型 warning（14 条），没有 traceback，A 目标全量表没有缺失。未扩成地图语义审计。

## 仍不能直接批准生产续跑的最小缺口

**E v0.12 明确只支持隔离模式。** `execute()` 要求 `mode=REAL_SNAPSHOT_ISOLATION`、所有 production/continuation flag=false，并要求 ledger/socket 位于 isolation_root。其正式 20 批名单绑定已存在，但那不等于接受正式生产账本。若把本次 adapter 原样指向生产，会在 E 预检拒绝；不得伪装 isolation 绕过。

需由 E 所有者最小补齐正式生产执行 envelope / 外部批准绑定，继续保留同一 writer/checker/余量函数；D 再绑定正式执行计划和批准参数。C dispatcher 已有生产 branch，不需因本项升级现有 ledger schema 或重启生产调度器。当前没有请求或执行这些生产动作。

当前真实 E2E 使用新空隔离账，未走旧 HELD 精确例外分支；D 中真实 bridge 路径已保留，先前冷副本测试证据继续引用，但不将本次空账正例说成再次验收了生产旧 HELD 分支。正式放行前应在最终生产配置/入口绑定的隔离 admission 复核该分支，而不是增加第二例外。

正式 20 批原冻结计划 SHA 仍为 `ce6cd0d19ee4b1bfcdaaaf8a600392c3ca42ba0d4df1cc0389913befc2e1e7a4`（本轮重新核 hash 相同）。普通 556 recording/556 压力锚点/17,020 目标/520 ego 训练目标仍只是预期；556 场景 sdc 尚未验收。本次 tiny 的 78/4/4 不替代它们，也不替代首批 292/7/8 或最终 705,826 全量 H5 身份核验。

本轮已完成“真实四锚点隔离端到端”；结论不是“正式续跑就绪”。后续发现共同缺陷仍应追溯既有产物。Wayformer 门控仍移到其正式建 H5 前，Correct Wayformer gate binding 尚未执行。
