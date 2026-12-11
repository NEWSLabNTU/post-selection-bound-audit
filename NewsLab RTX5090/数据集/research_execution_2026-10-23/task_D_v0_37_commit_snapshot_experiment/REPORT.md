# D v0.37：提交后 runtime 变动的单次隔离实证

## 结论先行

唯一一次新增的 2 recording / 2 anchor 真实隔离运行完成，实际 D CLI exit 0。原 C/D 生产模块没有改写；仅测试 wrapper 包住真实 `LedgerClient.commit`，原请求调用一次，原回执原样返回。

第一 recording 在真实提交返回时为 **3,518,464 B**；第二 recording 提交后复查仍完全相同；dispatcher 进程退出后为 **3,510,272 B**，减少 **8,192 B**。消失的具体对象为：

| 相对路径 | 类型 | logical B | allocated B | 提交时 SHA-256 |
|---|---|---:|---:|---|
| `.runtime/tmp/tmpkqw1u_k6` | 目录 | 4,096 | 4,096 | 不适用 |
| `.runtime/tmp/tmpkqw1u_k6/_remote_module_non_scriptable.py` | 文件 | 2,355 | 4,096 | `8205b16956fb264841ecd8644784a0d157f87df79b17c16825dc1163433ce5d8` |

除此之外仅父目录 `.runtime/tmp` 的 mtime/ctime 改变；无其他文件/目录新增、删除或内容变化。第二 recording 为 **4,493,312 B**，全部逐项不变。新测试文件均保留；上述自动清理由原库退出回调执行，不是 D 删除命令。

## 真实提交基线与时序

证据目录 `final_evidence/files/observer/` 包含每次快照的完整相对路径、类型、logical、allocated、SHA、inode、mtime_ns、ctime_ns、读取开始/结束及稳定性。

- `commit-000000.json`、`commit-000001.json`：均由实际 dispatcher PID **2823920 / start-ticks 632842924** 内，在真实 RPC 成功返回之后、返回 BoundedRPC/WriterSession 之前采集。两次树 SHA 和 allocated 都精确等于该次真实 commit request，原 token/artifact_id/回执完整保存。
- `rec0-after-rec1-commit.json`：第二笔 commit 之后复查第一根，与第一基线逐项完全一致。
- `observer_completed_in_dispatcher.json`：两个真实 observer 回调恰好一次各自完成；时间 `1792851186214882575 ns`。
- `.runtime/tmp` 退出后的 mtime/ctime 为 `1792851186335958058 ns`，晚于上述 marker；仅作为元数据变更时间，不单独当作内容操作日志。
- `dispatch.exit.json`：exit 0，finished `1792851192759926796 ns`。随后父控制器读取 `exit-000000.json`、`exit-000001.json`，不是事后模拟提交基线。
- 无重试、无超时、无输出溢出。取回快照时测试控制器与测试调度器均不存在；测试调度器由自有 harness 在校验身份后正常结束。

## 已定位的生命周期链

运行中直接读取已经加载的对象，没有调用 `gettempdir` 或任何 cache getter：

1. 第一笔 commit 时 `tempfile.tempdir` 指向第一根 `.runtime/tmp`。
2. 第二笔 commit 时 TMPDIR/TMP/TEMP 等环境已指向第二根，但 `tempfile.tempdir` 仍指向第一根。
3. 两次均读到已加载模块 `torch.distributed.nn.jit.instantiator._TEMP_DIR`，其对象名精确等于消失的 `tmpkqw1u_k6`。
4. 实际服务器 `instantiator.py` 第 21–23 行：创建 `tempfile.TemporaryDirectory()`、取其 `.name`、`atexit.register(_TEMP_DIR.cleanup)`；第 87–89 行以该目录生成模块路径，第 143–144 行命名 `non_scriptable` 模块。
5. 实际 Python `tempfile.py` 第 298–310 行缓存 tempdir；第 798–802 行设置临时目录/finalizer，第 841–843 行 cleanup 调用 rmtree。
6. 已绑定 C v1.9 的 `production_entry.py:32–40` 把 runtime 环境设在 recording 内；`recording_dispatcher.py:241–246` 同进程转换并仅恢复 `os.environ`，不重置已经加载的 tempfile/Torch 对象。

因此本次隔离运行已用**真实 owner + 两次提交基线 + 退出差异 + 实际 atexit 源码**闭合：进程级临时资源进入第一根已提交树，退出清理使它的整树 allocated/hash 改变。只改环境并未迁移进程级缓存。没有 hook/拦截 cleanup 本身，故不把 ctime 单独说成对删除系统调用的追踪。

实际只读源码：

- `owner_source/instantiator.py`，服务器完整路径 `/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/lib/python3.9/site-packages/torch/distributed/nn/jit/instantiator.py`；SHA `567d1314ee27ff0b3bd22e7c4d1157246469de25e7a3183d96debe167b193615`。
- `owner_source/tempfile.py`，同环境 `lib/python3.9/tempfile.py`；SHA `6f8317b2d048bbc85cdd54ac0e329c5ad33a57290ee4be39bf7f04db1daee68f`。

## 范围、安全与账目

新根 `/mnt/disk1/thsxw/unitraj_av2_v1/isolation/d37_obs_a1`。独立 SQLite `regular/test.sqlite3`、socket `regular/s`、输出/工作/observer 目录。解释器仍为已部署 `convert_nuplan/bin/python -B`，CPU process 1、内部线程 1。启动前与每次只读取回均先运行 nvidia-smi，未用或干预 GPU。

复用已登记 tiny01 的两个原锚点，没有新挑选；不运行 H5、Wayformer、模型前向、生产 index-only 或后续批次。observer 证据在 recording 外，纳入隔离配置已有 4 GiB fixed-overhead envelope，不冒充逐 recording artifact 的计费部分；实际 D 控制证据仍经其原 RPC 记账。隔离最终 20 笔预占均 COMMITTED，无 ACTIVE/HELD。两 recording 提交 8,011,776 B，index 提交 40,960 B；第一根之后的 8,192 B 自动清理差保留原提交记录，不篡改它。

生产只做前后只读快照，规范业务记录 SHA 均为 `53ea93eac51f2bce94bf5f18703c3793e30809489f00034707a09cbc29ecb771`，计数保持 355 reservations / 357 artifacts / 46,718 events / 3 budgets / 2 metadata。四对象唯一 opener 仍为原 scheduler PID 893054。两个原 HELD 未改；没有 close、重启生产服务或续跑。

## 对当前恢复决定的影响与剩余步骤

已有 v0.36 样本/生产首根均呈现 8,192 B 差异，本次实证提供了可重现机制；但**不能补造历史生产提交时逐文件清单**，不能把历史所有差异无条件判为同一原因。v0.33 的 3,532 scene SHA、身份和键序闭合仍有效，但不替代原 auxiliary 全树提交绑定。

现有 index-only 严格 source binding 保持原样并继续阻断。常规真实微批转换/index 已完成；batch6 真实规模 index-only、exact/minus-one/over-max 等后续隔离验收尚未完成，不可称两路径全 PASS。

交 C/根会话的最小技术事项：使进程生命周期 runtime 与不可变 recording 提交边界一致（例如独立、受预算约束的 runtime namespace，或确保产生临时对象的进程结束后再封存提交；具体修改由 C 决定），并提出既有历史记录的明确安全绑定方案。不能简单忽略 `.runtime`、减去 8,192 B 后假定旧 tree SHA 一致，也不能修改旧 ledger/artifact。任何旧源绑定调整仍需根会话明确审证据和范围。

已有实测：本轮实际 CLI 总耗时和 dispatcher 耗时见 `RESULT.json`（约一分钟）；先前 3,532 文件 SHA 补证约 95 秒。待 C 安全接口就绪后，剩余隔离运行才可据此估为分钟至数十分钟；当前无法承诺生产恢复时间，仍有代码/绑定方案与验收决定，不是等待转换算力。

当前调查到此停止，不再重复微批或扩大历史扫描。生产 close/index6/gate6/7–20 均未获本轮执行。
