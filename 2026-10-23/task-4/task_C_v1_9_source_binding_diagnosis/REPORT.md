# C 源提交差异：只读本机初步定位与最小补证

结论：C v1.9 的拒绝不能直接放宽。已确认原 commit 把发布文件与
`.runtime` 辅助树一并计费/哈希，却没有保存辅助文件逐项历史清单。
现有材料能定位到 batch6 recording ordinal 0 的整树变化，以及提交后的
`.runtime/tmp` 目录元数据变化，仍不能定位消失/改写文件的具体相对路径，
更不能证明是合法 cleanup。未改任何 C/D 运行代码或验证条件。

## 已核实的事实

- recording：2021.05.21.11.47.54_veh-27，213 scenes；token
  `560a406f2fa64e5bb5cda5bd2aced0ca`，artifact
  `e0f76ce88bf842b9b6a76e53b536ddec`。
- 原提交 937,721,856 B；D v0.34 当前树 937,713,664 B，少 8,192 B。
- 原整树 SHA `153e6d76ec5f51b11248f7184b372a5d1b0a68eaad713ed8404497abe3c0848f`；
  当前 `afa2b0fe28684895d55c2640b39e70072b77267ca55abf2051a1ab0f0d5f472c`。
- 其余 23 recording 当前 allocated 等于原提交；D 的本次 blocker 脚本仅给
  首个差异 recording 计算当前整树 SHA，不能据此称其余 23 个整树 SHA 已通过。
- v0.33 的全部 3,532 发布场景 SHA 与 recording manifest 一致，summary/mapping
  键序闭合。这不等价于完整原 commit tree 不变。
- v0.33 还保存了 rec0 当前 manifest/summary/mapping 的 SHA，但取证在 commit
  之后，不能倒称这些就是原 commit 时的逐文件 SHA。
- rec0 ledger committed_unix_ns = 1792841155911467207。D v0.34 当前差异取样时刻
  为服务器 2026-10-24T21:45:15.149980981+08:00。缺乏逐文件时间线，无法把变化
  精确定位为某次 recording 后、batch 失败时或进程退出时。

## 原调用路径与绑定范围

1. `production_entry.py:32-40,104-105`：授权后创建 `.runtime/tmp/cache/mpl/numba`，
   设置 TMPDIR/TMP/TEMP/XDG_CACHE_HOME/MPLCONFIGDIR/NUMBA_CACHE_DIR。
2. `anchor_81_adapter.py:58-65` 才按调用导入 NuPlan/MetaDrive/速度适配器；后者
   转调 ScenarioNet。辅助写入可能来自依赖，但本机材料未提供相关依赖的现场
   清理证据或历史文件名，故不判定其创建/清理了具体文件。
3. `production_entry.py:51-68`：C 自己的 `.next.tmp` 经 xb 写入、fsync、rename
   后 checkpoint；正常成功路径不会把此临时名留待提交后再删除。
4. `production_entry.py:110-149`：写 scenes、summary、mapping、production_manifest
   后 commit。manifest 的 `published` 只给各场景 SHA，没有 summary/mapping 或
   `.runtime` 每项哈希、长度、分配量历史清单。
5. `native_h5_ledger_adapter.py:13-33,74-80`：allocated 包含根、所有文件及目录；
   SHA 按排序后的所有常规文件，相对路径 UTF-8+NUL+文件原字节累计，包含
   `.runtime` 文件；目录本身不进 SHA。函数名 sha256_manifest 返回一个字符串，
   没有写出可逐项比较的 manifest。allocated、checkpoint、SHA 是依次读取，
   不是一个冻结文件系统快照。
6. `cross_stage_ledger.py:452-478`：保存 caller 给的总字节与单个 SHA；提交事件
   仅 token/artifact_id/actual_allocated_bytes。不存在逐文件历史表。
7. `recording_dispatcher.py:219-239,296-298`：同一进程逐 recording 调用；commit
   后只恢复环境变量，不清理文件，也不重启进程/卸载 SDK 模块。环境变量恢复
   不证明依赖内部缓存、打开句柄或退出 finalizer 已结束。
8. D v0.27 adapter 将 stdout 转 stderr；bound_io 捕获后写 batch work 下的
   dispatch.stdout/stderr，不在 recording 树中。所读 C 与这两处 D 路径未见
   recording 提交后显式删除或日志追加。服务端退出时 unlink socket 与此无关。

因此，差额可包含目录分配变化；整树 SHA 又表明文件相对路径集合或文件字节
至少有变化（也需考虑读时并发）。不能由 8 KiB 推断“恰好两个文件”或“一个
4 KiB 文件加一个目录”。首 recording 与首次 SDK 导入重合只是线索，不是因果证明。

## 已收到 D v0.35：目录时间线进一步定位

原提交事件 19:25:55.911494；`.runtime/tmp` 当前 mtime/ctime 为
20:09:58.348830；D 的 dispatcher exit 记录为 20:10:12.160649（同一服务器时钟）。
即目录改变发生于提交后约 2642.44 秒、exit 记录前约 13.81 秒。D 没有找到
具体 cleanup 日志；原辅助逐文件清单确实未登记。四个现存非场景文件是
`.runtime/mpl/fontlist-v390.json`、summary、mapping、production_manifest。
现存 fontlist 时间早于 commit；现存三个发布 metadata 的 SHA 仅能与 v0.33
退出后基线比对一致。不能把这些事实改写成已定位某个删除操作。

## tempfile/module 缓存生命周期：代码能确定与待证项

确定：D v0.27 `bind_runtime_rows.py` 的前置名单绑定只直接使用 SQLite/标准库，
没有直接 import NuPlan/MetaDrive/ScenarioNet。C anchor adapter 在第一次
build_converted_anchor 内才直接导入这些 SDK，位于 configure_process 之后。
这给“首次 SDK 导入拿到 rec0 runtime 路径”提供明确调用顺序；不证明具体
依赖实际在该时点建立何种缓存，也不排除其他前置库的间接行为。

确定：本机只读 inspected Python 3.9.13 tempfile.py（不是服务器环境）显示：
`gettempdir` 仅在全局 tempdir is None 时选择目录并缓存；候选取自 TMPDIR/TEMP/TMP；
`_sanitize_params` 在 dir=None 时使用该缓存；TemporaryDirectory 构造会登记
weakref finalizer，cleanup/_cleanup 最终调用 rmtree。对应本机源码 SHA：
`4238c9026ad22f767df5f647c61cc5ada3ca96c1ae140836f6dcbdd4c031c1d4`。
此次只读取源码，没有创建临时目录或执行清理。服务器版本/源码尚未由 C 获得，
本机源码只用于明确要核对的机制，不能代替服务器因果证据。

C 未重置 tempfile.tempdir、未清空 sys.modules、未重建 SDK 模块缓存、未在
recording commit 之前建立“整个进程及依赖已结束写该 runtime”的屏障。因此
restoreenviron 只恢复环境字典，不足以保证已缓存路径或 finalizer 随之换目录。
如果目标环境首次缓存命中 rec0，后续 default-dir tempfile 调用可能继续落到
rec0，模块导入时缓存的路径/对象也可能一直存活到 batch 进程退出。这里的
条件分支仍未被现场文件创建者/生命周期证据闭合。

架构上的风险边界已明确：recording commit 早于同一进程及 SDK 生命周期结束，
而 runtime 又属于该 recording 的 commit tree。当前不能证明该边界引起了这次
8 KiB 变化，也不能保证只是退出清理、没有后续录制期间写回。若 D 在已完成
2-recording 隔离测试同样发现 rec0 commit 后变化，需将第 7–20 批常规路径的
runtime 所有权/提交时点列为修复决定，不以调整源复用校验替代修复。

## 给 D 的剩余最小只读证据

只限 rec0 root：
`.../train-s02-batch-0006/scenes/recordings/000000`。

1. D v0.35 已提供当前非 scenes 清单/目录 stat 与历史字段缺失说明，不重复索取。
   对已结束的 2-recording 隔离运行，同口径比对 first/second 的 commit 与当前树，
   以现有记录定位 first runtime 时间线；不为诊断重跑转换。
2. 读取同一部署解释器的 tempfile.py（gettempdir/_gettempdir、_sanitize_params、
   TemporaryDirectory/cleanup）与完整 SHA。读取而非执行 SDK 导入；若现场已有
   module 路径缓存/导入时刻记录，提供原记录，不伪造已退出进程的 tempdir 值。
3. 仅沿已识别文件/SDK 导入链，查实际已部署源码中的路径初始化、缓存返回、
   写入及 cleanup 注册；每个候选给具体文件/函数/源码 SHA，注明是否只是可行路径。
   先不要扩展成所有包的扫描；没有动作证据就不能指定责任模块。
4. batch2–5 first 的相似检查仅由 D 根据用户所定顺序推进；allocated 相等不等于
   hash 相等。复现 first-only 模式增加系统性嫌疑，不自行完成具体文件归因。

## 源绑定决定暂缓，不预设替代规则

按根转达的最新用户要求，先定位具体文件及改动时间，再决定复用绑定规则。
未知辅助差异不能自动变成忽略规则；不允许 allocated <= 原提交替代 equality，
也不能把当前 scene proof 当原整树 PASS。若原历史字节证据最终不可得，须在
根的决定中显式承认这个不可恢复缺口，不能通过代码假装历史一致性已经证明。
本轮没有提出或实施可执行的 legacy 例外，没有生成任何替代批准标志。

无论最终证据模式如何，原 937,721,856 B 提交不改为当前较小值，原 24 项
13,609,668,608 B 均保留；不释放 8,192 B，不重新 reserve recording。原新旧 HELD
与 _quiescent 规则不变。本问题只阻塞 index-only 源复用验收；常规真实微批既已
通过，不重跑，不扩审整个工程。

## 本轮状态

已完成：本机 D v0.34 报告/原始 blocker、v0.35 报告/对照结果、v0.33 metadata、
原 failure receipt 和相关 C v1.8/D v0.27 调用路径只读核对；只读检查本机标准库
tempfile 源码并明确其不是部署环境证据。未连接服务器；未新增测试运行；未改代码、
生产账本、源产物、HELD 或校验接口。具体文件归因与源绑定修订：PENDING_EVIDENCE
及根的方案决定，不是已执行或获准放宽。
