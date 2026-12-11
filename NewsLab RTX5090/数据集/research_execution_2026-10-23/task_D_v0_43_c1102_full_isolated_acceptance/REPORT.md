# D v0.43：一次新版隔离验收已停止，生产未变

结论：C v1.10.2 的两个真实 Linux 对照通过；Matplotlib 两个已绑定的同步 `fc-list` 调用也实际成功。真实 D CLI 首个 recording 在 NuPlan 地图初始化的写入边界处失败。未重试、未继续第二个 recording、未进入 index-only；不能申请生产恢复。

## 直接失败证据

原文：`RuntimeError: write outside reserved roots: /mnt/disk1/thsxw/unitraj_av2_v1/data/raw/nuplan/maps/extracted/nuplan-maps-v1.0/.maplocks`。

实际调用链：`recording_worker.py:70` → `production_entry.py:117` → `anchor_81_adapter.py:97` → ScenarioNet `utils.py:495` → `NuPlanScenario.map_api:203` → `map_factory.py:60/48` → `gpkg_mapsdb.py:84 os.makedirs(self._map_lock_dir, exist_ok=True)` → `runtime_contract.py:255` 拒绝。

这是已执行测试中的运行时写入保护拒绝，不是工具审批拒绝。拒绝的是 mkdir 尝试，不能据此声称地图内容已被修改，也不能因 `exist_ok=True` 就将其当成已证无副作用。未读取新源码推断修法，未扩大允许路径或修改数据目录。

完整 native failure、同步字体子进程记录、writer 退出证据和两笔预占回执均在 `server_evidence/regular/run/isolated-full151-plus1/dispatch.stderr`；外层 `FAILED.json` 保留 `retry=false`、`next_batch_dispatched=false`。

## 六项验收逐项状态

1. **真实 regular 两 recording：未通过。** 新隔离命名空间 `d43_full_a1`，实际 D CLI 只执行一次。writer PID/start-ticks 为 `576270/633548013`，SID/PGID 都为 576270，父进程 576258。父 `Popen.communicate` 已返回 exit 1。首笔发布根只有两个空目录，场景文件 0；第二发布根不存在。本轮没有 publication commit、runtime close 或下一笔派发，因此不能声称“提交后退出零差异”或成功时序已验收。
2. **完整 151 场景新旧 SHA：未运行。** 输入仍是原锁定完整 recording＋tiny companion，没有重选；因新场景数 0，无法开展对照。
3. **三段计时：未齐。** 外层真实 D CLI 为 41.378461832 秒。失败结果未保存完整 spawn→ready、conversion、cleanup 三段时间，不从消息时间或 helper 时间倒推。两次字体 helper 均 wait 返回 0、同 writer SID/PGID，且早于 writer 退出；这只证明本次明确观测到的两个 helper，不证明任意 native 后代绝不逃逸。
4. **batch6 index-only 和边界用例：本轮均未运行。** 24 recording/3532 scenes、exact、minus-unit、overmax/no-HELD、extra-HELD、旧路径拒绝与语义/key-order，均因停止规则未继续，未沿用旧版 PASS。
5. **历史 batch2–6 重新绑定：本轮未生成。** 原场景 SHA、metadata 语义和缺失辅助文件历史基线的三类旧证据原样保留；未制作新 registry 或扩大原 PASS。
6. **预算/余量：隔离初始与实际 reserve 闸已执行；生产草案未重新放行。** 原四道 hard reject 仍在实际 D 入口，初始预测及两笔 reserve 回执保留。后续 436 runtime、15 index 的生产算术草案不是实时通过证据，更不是生产批准。

## 两个新版 Linux 对照

`CONTROL_RESULT.json` exit 0，来自本轮部署，不复用 v1.10.1：

- 反例 worker 576176 退出后，持有测试输出文件的 descendant `576177/633546888` 仍属 SID/PGID 576176；fence 明确拒绝，后代按测试设计自然到期，无信号。
- 正例 writer 576198 退出，责任域检查 PASS；15 个较早无关身份被排除，`unrelated_cwd_fd_reads=0`。已知 sd-pam 的 stat 被记录，未再访问其 cwd/fd；本轮并未重新证明其不可读性，只验证已有无关身份不被纳入责任域访问。

范围仅 `CONTROLLED_WRITER_DOMAIN_ONLY`，不声称全机或任意 native syscall 的绝对完整性。

## 残留与四列余量

| 对象 | 实际提交 / HELD 实记 | 预占 | 最大预占 | 写前峰值需求 |
| --- | ---: | ---: | ---: | --- |
| 首笔 publish | 提交 0；HELD 8,192 B | 1,382,875,136 B | 1,382,875,136 B | 未完整记录，不可得 |
| 首笔 runtime | 提交 0；HELD 765,952 B | 67,174,400 B | 67,174,400 B | 未完整记录，不可得 |

publish token `74032d8a92cb420cb8a9661e4fb35e91`；runtime token `01eec45926cd4385b00e34e9aea56311`。两笔均 HELD，合计 reserved 1,450,049,536 B，账本未写预占 1,449,275,392 B。没有调用 close-held，没有删除文件。runtime 的 preexit HELD 真实测量时间和 actual 在原回执；该数字不冒充退出后树占用。

测试控制证据另已提交 540,672 B，不混入场景成功提交。旧 d41 失败测试也未关闭、删除或复用，本轮启动前保守扣其未用预占 1,450,029,056 B；实际落盘已体现在 df，不重复扣。

## 生产和退出边界

前后生产规范业务 SHA 均为 `53ea93eac51f2bce94bf5f18703c3793e30809489f00034707a09cbc29ecb771`；计数 355 reservations / 357 artifacts / 46,718 events / 3 budgets / 2 metadata。生产四对象仍只有 PID 893054 打开，两笔生产 HELD 未变。生产第6批恢复、7–20、任何 H5/训练均未运行。

本轮自有隔离 scheduler 576217 在 CLI/直接 writer 已退出后按既有 harness 正常结束（exit -15），不是生产服务。最终只读检查 controller 576199、dispatcher 576258、writer 576270、隔离 scheduler 576217 均不存在，隔离账本及 socket 无 opener。没有向现有终端输入，也未对他人进程发信号。

## 版本与交接

- C HANDOFF：`f44f2e34e6f8e46dff7f23500f5871526debddb6a62937823a24088a1fc1fbe7`；33 项本机登记文件核验、17 个部署代码文件核验均通过。
- 本轮实际隔离计划：`be16d41d48890092ec14ef220a633fb08ed856158b9dbcf1f126008d4e0c0c36`。
- 部署清单：`3a82e51e92f0d8aa55c70ffcce3252259eba03439775a0442292a26c45fd7203`。
- 完整字段、相关代码 SHA 和结果 SHA 见 `RESULT.json`、`HANDOFF.json`、`VERSION_MANIFEST.json`。

剩余决定：由根会话评估实际 SDK 地图锁的写入位置与预占责任域。当前尚未证明这可由不改变数据/生命周期/授权边界的局部修正解决。按本轮失败即停规则，不自行加白名单、移动地图、修代码、再启动测试或生产；本轮已结束，所有未完成项明确保留为未验收。
