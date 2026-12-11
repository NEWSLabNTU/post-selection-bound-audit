# CL v0.50 报告：内存对照续跑

## 结论（仅观测事实）

- A 步只读预检：全部通过。
- B 步 d49 收尾：两笔 d49 测试 HELD 均为 `CLOSED_RESIDUAL`，`files_modified_or_deleted=False`；d49 测试调度器 PID 2322945 收到一次 SIGTERM 后在 0.25 s 内退出。
- C 步本地检查：全部通过。
- D 步部署：一次，返回码 0。
- compatibility 阶段：platform `uname -p` 子进程按策略放行并同步返回 `x86_64`；`native_memory.py:13 import h5py` 已通过；4 个探针全部被拒。随后在 `native_memory.py:16` 导入 unitraj → metadrive → `filelock/_strict.py:73` 时，`os.link` 被 C 的 `RuntimeGuard.audit`（`runtime_contract.py:240`）以 `links are forbidden in controlled roots` 拒绝，worker 失败。
- 比较状态：**`STOPPED`**。AutoBot 0/1463 对，Wayformer 0/1463 对，场景 0/151。comparison 阶段未运行。
- worker 失败后，`guard.hold_actual()` 被账本以 `STATE_REJECTED: invalid held-byte checkpoint` 拒绝，cl50 runtime 预占停在 **ACTIVE**（见“残留”）。
- cl50 测试调度器已由 `run_comparison.py` 收尾时按新的停止检查发送 SIGTERM，10 s 内退出（`SERVICE_STOP.json`）。
- 未触碰生产账本、生产调度器、两笔生产 HELD、生产输出与共享地图根目录。未改 C，未手改账本，未删除任何服务器文件，未重试。

按第 6 节“停下后不要修了再部署”，本次在此停止，等待审查。

## 1. 改动清单（相对 d49）

| 文件 | SHA256 | 与 d49 的差异 |
|---|---|---|
| `package/child_policy.py`（新增） | `d515180434be4d5e2054d65affe37338ae52ffc2ebdb1cedd7acf11f2eb38cd3` | 4.1 全部内容：`platform_callsite`（AST 绑定）、`validate_platform_policy`、`SyncChildPolicy`（`check_output`/`_run`/`permit_audit`/`guarded_fork_exec`/`install`）、`install_comparison_boundary` |
| `package/platform_policy.json`（新增） | `f570dbde2f7af746d0c1dc570ff93aa231b870bc96ab1dca74fcd4b2c7dc18d6` | 4.1 字段；uname=`/usr/bin/uname`，SHA `89e9eef9…eb4f` |
| `package/compare_worker.py` | `b1f95026118e0b3909b222b8be9bb18b06999277b8bf42bcbb9d4943dd68d25c` | 仅三处：顶层 `import child_policy`；边界换成 `install_comparison_boundary`；compatibility 阶段 P1–P4 探针（另把探针行同步写入 `result['child_policy_probes']`，便于失败时可见） |
| `package/run_comparison.py` | `bc03e1e0b32edd16f4b201cecaa90ce550d83960380801bc8d035dced1191b18` | task 前缀 `cl50-`；边界断言换成 4.3 所列；收尾停止检查只比四个不可变字段，写 `SERVICE_STOP.json`，异常捕获 |
| `package/plan.json` | `c9247777267e35152667be13237d31ed1959e697e28197e18902ce22150c5cfe` | `schema`→`cl50-…`；`font_policy.path`→cl50（SHA 不变）；新增 `platform_policy`。其余字段语义不变（`json.tool` 比对仅此三处） |
| `package/FILES.json` | `c7a1de5226ecc3099ae79f14d47311fdebe5dfb98d8094965da338998aaa5c8b` | 重新生成，17 个文件 |
| `deploy_once.py` | `5cfa6babac761fdb3b795b100df1fe650b698aa89a1948e8bb8500ade9f7e689` | 根目录 cl50；`PKG=HERE/'package'`；外部承诺加入 d49 `test.sqlite3`；校验 platform_policy 三个文件 SHA；代码 task id `d49-code`→`cl50-code` |
| `readback.py` | `5f3bc1d0b27e8843eb0d340ca95a83d1dd16a6119c5b28c77ac4f2740bfc453f` | 根目录 cl50；从 `LAUNCH.json` 读 controller/service PID；加入 `SERVICE_STOP.json` |

未改：`package/C/*`（6 个文件 SHA 与 d49 `FILES.json` 一致）、`exact_inputs.py`、`native_memory.py`、`pairs.json`、两份 read config、`font_policy.json`。

需审查方知悉的两处实现选择：
1. `child_policy.py` 的内建函数断言写为：Linux 上断言 `type(_FORK_EXEC).__name__=='builtin_function_or_method'`；非 Linux 上改为断言 `_FORK_EXEC is None`（与 C 自身的 Windows 回退一致），否则本地无法导入做 AST 检查。服务器上为原断言。
2. `deploy_once.py` 的代码 task id 改为 `cl50-code`（新测试账本中的标签）。

本地检查（`LOCAL_CHECKS.json`，SHA `626cad7e…1d13`）：py_compile 全部 OK；`platform.py.source` AST 返回 757–761，三个反例（argv 不同、多一个 keyword、两个 check_output）全部被拒；`exact_inputs.selftest()` 与 d49 `LOCAL_SELFTEST.json` 完全相同；C 与冻结文件 SHA 一致，`FILES.json` 与实际一致。附加一项本地模拟（Python 3.9，`_run` 打桩，不启动子进程）只验证匹配逻辑。Linux 守卫行为未在本地声称已测。

## 2. A 步预检（`preflight/`）

- `nvidia-smi` 已记录。
- platform：`/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/platform.py`，SHA `87e7d2f5…2547`，路径无符号链接。只 import，未调用 `processor()`/`uname()`。
- subprocess：同目录 `subprocess.py`，SHA `53bb0d07…57d6`。
- uname：`PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin:/usr/games:/usr/local/games:/snap/bin`；`which`=`/usr/bin/uname`，resolve 相同，各级无符号链接；SHA256 `89e9eef988b5ce6c35715a5e1bd2fa562413186acd4479bf52910f479513eb4f`；模式 `0o100755`，非 setuid/setgid，可执行；`coreutils.md5sums` 行 `bin/uname` MD5 `85fe691b346647ab39a1c508554927c9` 与文件一致。
- `sys.version`：`3.10.22 | packaged by conda-forge | (main, Oct  6 2026, 23:02:24) [GCC 14.4.0]`。
- 文本解码：`TextIOWrapper` encoding `UTF-8`、errors `strict`；`getpreferredencoding(False)`=`UTF-8`（`LANG`/`LC_ALL`=`en_US.UTF-8`）。
- d49：2322945 start_ticks 637478986，SID/PGID 2322945，PPID 1；2322946、2322947 已不在；只读打开账本，恰两笔 HELD，值与提示一致。
- `cl50_mem_a1` 不存在；free = 8,307,259,748,352 B。

## 3. B 步 d49 收尾（`cleanup/CLEANUP.json`）

1. `nvidia-smi` 已记录。
2. 四个不可变字段一致（PPID=1 仅记录）；writer、controller 已退出。
3. `status()`：ACTIVE/HELD 恰为两笔（另有 `d49-code` COMMITTED）。
4. `close_held`（worker_pid 2322947 / start_ticks 637479103）：
   - `93830df9…` runtime → `CLOSED_RESIDUAL`，committed residual 20,480 B，释放 67,682,304 B，`files_modified_or_deleted=False`；
   - `dd5ca3e7…` publish → `CLOSED_RESIDUAL`，committed residual 8,192 B，释放 33,812,480 B，`files_modified_or_deleted=False`。
5. 再次 `status()`：无 ACTIVE/HELD。
6. 发信号前复核四字段一致，对 2322945 发一次 SIGTERM。
7. 第 2 次轮询（约 0.25 s）`/proc/2322945/stat` 已不存在。socket `s` 残留，未删除。

之后一次只读复查（`postcleanup_readonly/`）：账本只读可打开（WAL），三条记录为 COMMITTED/CLOSED_RESIDUAL/CLOSED_RESIDUAL；部署时 d49 账本的未写承诺为 0（部署 PREFLIGHT 的 external_unwritten 3,974,361,088 B 与 d49 时相同）。

## 4. 部署结果

- `DEPLOY_RESULT.json`：returncode 0，plan SHA `c9247777…5cfe`，retry false。
- 服务器根 `/mnt/disk1/thsxw/unitraj_av2_v1/isolation/cl50_mem_a1`；新测试账本 `test.sqlite3`、endpoint `s`。
- 部署预检：free 8,307,258,019,840 B；外部未写承诺 3,974,361,088 B；本次全部未来预算 221,335,552 B（代码预占 1,511,424 B）；projected free 8,303,062,323,200 B > 4 TB。
- 代码：`cl50-code` COMMITTED，reserved 1,511,424 B，actual 331,776 B。
- service PID 2341228（start_ticks 637725378），controller PID 2341237（start_ticks 637725476），worker PID 2341238（start_ticks 637725490）。
- 唯一一次读回在部署后约 10 分 22 秒（12:00:12），此时运行已结束；未再等待。

## 5. compatibility 阶段

**child_calls**（1 条）：
- binding `platform`，argv `['/usr/bin/uname','-p']`，pid 2341239，父进程 2341238，SID/PGID 2341238（与 worker 相同），状态 `SYNCHRONOUS_WAIT_RETURNED`，返回码 0，stdout 7 B，SHA `aaf631698ae5160ceb04a97681a14887fdcab47cd6e0f163c87485b3b1340b62`，解码 `"x86_64\n"`（UTF-8/strict）。
- 未发生字体 `fc-list` 调用（失败点早于 matplotlib 字体发现）。

**探针**（`result.json` 的 `child_policy_probes`；`rejected_calls` 恰 4 条，全部 `probe: true`）：
- P1 `check_output(['true'])`：RuntimeError `subprocess call is not a verified synchronous child callsite`
- P2 `Popen(['true'])`：RuntimeError `recording worker may not launch/exec another process`（审计事件 `subprocess.Popen` 被拒）
- P3 `os.system('true')`：RuntimeError `recording worker may not launch/exec another process`（审计事件 `os.system` 被拒）
- P4 `check_output(['uname','-p'], stderr=DEVNULL, text=True)`（调用者错误）：RuntimeError `subprocess call is not a verified synchronous child callsite`

无任何非 probe 的被拒子进程调用。

**h5py 导入之后的进展**：`native_memory.py:13 import h5py` 通过。失败在 `native_memory.py:16 from unitraj.datasets import base_dataset`，调用链（原样摘自 result.json traceback）：
`unitraj/datasets/__init__.py:1` → `MTR_dataset.py:1` → `base_dataset.py:9 from metadrive.scenario.scenario_description import MetaDriveType` → `metadrive/__init__.py:3` → … → `metadrive/engine/base_engine.py:15 from metadrive.pull_asset import pull_asset` → `metadrive/pull_asset.py:9 import filelock` → `filelock/__init__.py:38` → `filelock/_strict.py:79 _LINK_HONORS_FOLLOW_SYMLINKS = _probe_link_follow_symlinks()` → `filelock/_strict.py:73 os.link(source, Path(directory, "probe-link"), follow_symlinks=False)` → `C/runtime_contract.py:240` `RuntimeError: links are forbidden in controlled roots`。

这是 C 的文件系统守卫对 `os.link` 的拒绝，不是子进程调用。按停止规则，没有修改守卫或放行。comparator 服务器自检、native 内存 HDF5、getitem/collate 兼容性均未运行（`checks.json` 未写出，`events.jsonl`、`native.log` 为空）。

**worker 收尾失败**：worker 先把 publish 预占置为 HELD（actual 16,384 B），随后 `guard.hold_actual()` 被账本拒绝：`STATE_REJECTED: invalid held-byte checkpoint`（`worker.stderr`）。账本事件显示 runtime 最后一次 `write_authorized` 记录的 actual 为 24,576 B（seq 19）；只读快照中 runtime 目录现为根目录加 `cache/mpl/numba/tmp` 四个空子目录，共 20,480 B。`tmp` 下无残留文件。观测到的事实是：当前测得值小于账本已记录值，而 `hold` 拒绝低于已记录值的 actual（`cross_stage_ledger.py:480`）。worker 因此无 `D49_RESULT` 行，退出码 1；controller 记 `STOPPED`。

## 6. 比较状态

- **`STOPPED`**（compatibility 失败，comparison 阶段未启动）。
- AutoBot 完成 0/1463 目标对，Wayformer 0/1463；场景 0/151。
- 无差异记录（`events.jsonl` 为空）。

## 7. 耗时与峰值资源

- worker：started_ns 1792899957873707999 → finished_ns 1792899962468016846，约 4.59 s。
- controller：launched_ns 1792899957715565385 → FINAL finished_ns 1792899962932194364，约 5.22 s。
- worker 峰值 RSS 610,412 KiB（约 596 MiB），仅为失败导入的测量值；RLIMIT_AS 16 GiB；内存 HDF5 未分配。
- 测试根分配 835,584 B（FINAL.json）。
- GPU 未使用（CUDA_VISIBLE_DEVICES 为空）；部署时 nvidia-smi 显示其他用户进程占用 13,710 MiB，未触碰。

## 8. 测试账本最终状态（cl50，`final_readonly/SNAPSHOT.json`，事件 20 条）

| token | task | 状态 | reserved | actual |
|---|---|---|---|---|
| `3189cf8355d041c78201f37c108673b4` | cl50-code | COMMITTED | 1,511,424 | 331,776 |
| `bb853aaf15a54e5cb9371f9a709bfc3d` | cl50-compatibility-publish | HELD | 33,820,672 | 16,384 |
| `322da40eb05140dcb51da2804cc6469a` | cl50-compatibility-runtime | ACTIVE | 67,702,784 | 24,576 |

d49 账本：`d49-code` COMMITTED，两笔 CLOSED_RESIDUAL，无未结。

## 9. 残留

- cl50 测试调度器 2341228：已按 `SERVICE_STOP.json` 发 SIGTERM（不可变字段一致，PPID 已为 1），10 s 内退出；只读复查 `/proc` 中 2341228/2341237/2341238/2341239 均不存在。
- socket 文件：`d49_mem_a1/s` 与 `cl50_mem_a1/s` 均残留，未删除。
- 未关承诺：cl50 publish **HELD**（未用 33,804,288 B）与 cl50 runtime **ACTIVE**（未写 67,678,208 B）。其测试调度器已停止，任何关闭都需要重新启动调度器，且 runtime 是 ACTIVE 而非 HELD，`close_held` 不适用。这涉及账本语义与进程生命周期，本次未处理。
- d49：无未结承诺，调度器已停。

## 10. 待审查的阻塞项

1. `filelock/_strict.py:73` 在导入时于 `TMPDIR`（runtime/tmp）内做 `os.link` 探测，被 C 的链接禁令拒绝。是否以及如何处理属于 C 守卫范围的决定。
2. 删除型 runtime 清理（库自身的临时目录清理）使测得 actual 低于账本已记录值，`hold` 因此拒绝。这与 C 守卫允许 runtime 删除、账本要求 held actual 单调这两条规则有关，属于账本语义。
3. cl50 publish HELD 与 runtime ACTIVE 两笔承诺的处置。

## 证据位置

- `preflight/`：A 步原始输出与检查。
- `cleanup/`：B 步远端脚本、输入与返回。
- `postcleanup_readonly/`：B 步后只读复查。
- `LOCAL_CHECKS.json`：C 步本地检查。
- `DEPLOY.stdout`、`DEPLOY.stderr`、`DEPLOY_RESULT.json`：D 步部署。
- `evidence/readback_20261025_120012/`：部署后唯一一次 `readback.py` 读回（FINAL、SERVICE_STOP、compatibility 全部文件）。
- `evidence/final_readonly_snapshot/`：账本事件、预占与 runtime 树的只读快照。
