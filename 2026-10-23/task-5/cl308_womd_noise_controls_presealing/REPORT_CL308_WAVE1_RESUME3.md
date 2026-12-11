# CL308 第一波第三次续跑回报：拦截修改在 241 上实测通过；真实模式冒烟在载入模型时失败，查到两处只在真实模式下出现的问题，已停下待裁定

开始写于 2026-11-20 17:27:39（+08:00，开写前读的时钟）。交付时的时钟记在文末。

依据的派发：`cl416_gate_cl308_resume2\PROMPT_CL308_WAVE1_RESUME3.md`，SHA-256 `13ae51e77e9b9ce30729a52fd89bc2092631e563d5e91cec48497d26087873cf`，17:16:59 在本机重算，相符。同目录的把关记录 `GATE_RECORD_CL308_WAVE1_RESUME2.md` 已读，本机重算的 SHA-256 为 `69a9bf1d…`。续跑派发 2 及其所引裁定继续有效。

## 1. 结论

1. **准许的代码改动已做，只此一处。**
   - `cl308_common.py` 中 `install_guards` 处理 `BLOCKED` 的几行，照派发第一节改。文件摘要从 `a082da3f…` 变为 `fcbd82b09092b72cdb7064d49103a420e0b5f4ddee5717ab9492ecdef7450e33`。
   - 逐函数摘要对照：32 个单元中只有 `def install_guards` 变化，`_Blocker` 原样保留（第 2 节）。
   - 已部署到 241，新清单 `ctl/manifest_w1r3.sha256` 的 SHA-256 为 `3e4e3e36…`，部署后逐文件核对相符。
2. **第二节第 1 项（拦截实测，241 上、沙箱内、真实入口）：通过。**
   - 三个名字的 `find_spec` 都返回 `None`，`import` 都抛 `ModuleNotFoundError`，探测子模块名也抛 `ModuleNotFoundError`。
   - 删去 h5py 的哨兵后，`import h5py` 仍被 `_Blocker` 挡住；随后哨兵已恢复。
3. **第二节第 2 项（真实模式冒烟）：不通过。三条路径都没有走到前向。**
   - 失败在共同的入口 `load_adapter` → `load_checkpoint_model` 第 98 行 `torch.use_deterministic_algorithms(True)`。torch 2.11 在这里导入 `torch._dynamo`；后者在确定缓存目录时调用 `getpass.getuser()`；沙箱以 `--clearenv` 启动，只设了 `HOME`，没有设 `USER`、`LOGNAME`，沙箱里也没有对应 uid 1000090 的 passwd 记录，于是抛出 `KeyError: 'getpwuid(): uid not found: 1000090'`。
   - 原来的 tensorflow 问题已经消失：探测这一步现在通过了，失败点在它之后。
   - 修它要改 `sandbox.sh`，它在派发准许的改动之外。
4. **为了一次把问题查全，我另跑了一次标明为"诊断"的冒烟。它不算通过的证据（第 4 节）。**
   - 这次只在进程内设了 `TORCHINDUCTOR_CACHE_DIR`，没有动任何部署的文件。`getuser` 那一步由此跳过。
   - 接着在 `install_unitraj` 导入 `unitraj.models.autobot.autobot` 时失败：UniTraj 的 `unitraj/datasets/common_utils.py` 第 4 行在模块顶层就 `import h5py`，而 h5py 正是 CL308 规定要挡住的名字。
   - **在现行规格下，CL308 的工作进程无法载入真实模型。** 旧拦截下也一样：tensorflow 那一步过了之后，同样会挡在这里。
   - 这不是一行能修的事，要规格层面的裁定（第 5 节）。
5. **停在这里。**
   - `work/status/STOP_smoke` 挡住之后所有阶段。
   - 没有写 `GUARD_CHANGE_RECORD.json`，因为派发规定两项都过才写。
   - 没有跑 R、V，没有钉死代码，没有正幅分区。
   - 241 上没有 CL308 的进程。
6. **六份回执的日志里没有 "is blocked"**（第 3 节），沿用的前提在这一点上成立。但在第 5 节的裁定之前，后续各步都不能开始。

## 2. 代码改动的逐函数对照

`wave1/resume3/FUNC_DIGESTS_cl308_common.json`，本机与 241（`ctl/w1r3_notes/FUNC_DIGESTS.json`）各算一次，结果相同。下表是每个单元源码片段 SHA-256 的前 12 位：

| 单元 | 旧 | 新 | |
|---|---|---|---|
| 模块级语句（常量、导入、`install_guards(...)` 调用等） | 7f377e7b865a | 7f377e7b865a | 同 |
| `class _Blocker` / `_Blocker.find_spec` | a3925751f414 / c06f6b333fdd | 同左 | 同 |
| `def install_guards` | ae4d134dcf9e | 5bebb16b38a6 | **变** |
| 其余 29 个单元（`Roster` 及其 5 个方法、`Stop`，以及 `append_line`、`canonical`、`check_yield`、`code_digests`、`cut_torn_tail`、`disk_guard`、`fold_of`、`home_free`、`ledger_dir`、`log`、`now`、`partition_dir`、`read_lines`、`runtime_identity`、`set_torch_threads`、`sha256_bytes`、`sha256_file`、`thread_state`、`tools_sha256`、`write_json_new`、`write_new`） | — | — | 全部相同 |

diff（`wave1/resume3/cl308_common.diff`）：

```
@@ -32,7 +32,10 @@
         sys.meta_path.insert(0, _Blocker())
     for b in BLOCKED:
         if b in sys.modules:
-            raise SystemExit('CL308: %s already imported' % b)
+            if sys.modules[b] is not None:
+                raise SystemExit('CL308: %s already imported' % b)
+        else:
+            sys.modules[b] = None
```

**改动前的本机预查**（只作预查，不算证据）：
- 本机 torch 2.8 / Python 3.9 下，拦截的四点都对；`torch.use_deterministic_algorithms(True)` 与 `import torch._dynamo` 都正常。
- 本机合成测试 `run_local.py` 全部通过：名册、P、T、U、K、伪真值、R、V、封存、验收、钉死与钉死核对、非桩的封存与验收；日志里没有 "is blocked"。日志在 `wave1/resume3/run_local_resume3.log`。

## 3. 第二节第 1 项与六份回执

### 3.1 拦截实测

工作进程的真实入口：`stage.sh` → `sandbox.sh gpu:<UUID>` → `python -I -B work/smoke/cl308_smoke.py`，在 `import cl308_common` 之后检查。记录在 `SMOKE_RESULT.json` 的 `guard` 部分。

| 名字 | 哨兵为 None | `find_spec` | `importlib.import_module` | `import` 语句 | 探测子模块名 |
|---|---|---|---|---|---|
| h5py | 是 | None | ModuleNotFoundError: import of h5py halted; None in sys.modules | ModuleNotFoundError | ModuleNotFoundError |
| tensorflow | 是 | None | 同上（tensorflow） | ModuleNotFoundError | ModuleNotFoundError |
| waymo_open_dataset | 是 | None | 同上 | ModuleNotFoundError | ModuleNotFoundError |

删去 h5py 哨兵后再 `import h5py`，得到 "ImportError: CL308 worker: import of h5py is blocked"，即被 `_Blocker` 挡住；随后哨兵已恢复。环境：Python 3.10.22，torch 2.11.0+cu128，CUDA 12.8。

### 3.2 六份回执的日志里有无 "is blocked"

#684 中逐一 `grep -c`，结果都是 0：

| 日志 | 对应回执 | 次数 | 日志 SHA-256 前 16 位 |
|---|---|---:|---|
| `logs/roster.log` | 名册（11-19 12:16） | 0 | 3942d67465e4b28c |
| `logs/ptu.log` | P、T、U（11-19 12:17） | 0 | 81c1df49a165c3fa |
| `logs/k.log` | K（11-20 10:46） | 0 | 2ccc9906978a98a8 |
| `logs/pseudo.log` | 伪真值（11-20 16:37） | 0 | d703d0a6f0c614b8 |

## 4. 第二节第 2 项：真实模式冒烟

`SMOKE_RESULT.json` 的 SHA-256 为 `930c91761bc023dac96c43080ce6b01ae3cf81476a7b49046226c3787d967faa`，冒烟脚本 `cl308_smoke.py` 的 SHA-256 为 `bd9881a4…`。两者都已取回，在 `wave1/fetched/stop4/`。

**冒烟的写法：**
- 三条路径都用真实的 `load_adapter`（`cl308_gpu.py` 不变）。
  - R 路径：调用真实的 `cmd_r`。
  - V 路径：调用真实的 `cmd_v`，其临时目录与回执目录改到 `work/smoke/root`，不进 `work/gates`。
  - 正幅路径：N1 a0，调用 `F.run_partition`，输出目录在 `work/smoke/root/pos`。它不经过 `cmd_pos`，因为 `cmd_pos` 要求先有钉死与 R、V 的回执。
- 适配器外包一层：第一次真实前向返回后立即中止，记录调用栈、用时与显存峰值。在比较、写分片之前停下，不进任何回执。
- 冒烟脚本放在 `work/smoke/`，不在钉死的代码之内。

**结果：** 三条路径都在入口 `load_adapter` 处失败。由于载入模型在三条路径的 `try` 之前，第一条路径就抛出了，记为 `setup_exception`。回溯的要点：

```
cl308_smoke.py:125 run_path → load_once → cl308_gpu.py:120 load_adapter
 → cl131/model_adapter.py:98 torch.use_deterministic_algorithms(True, warn_only=False)
 → torch/__init__.py:1522 import torch._inductor.config → torch._dynamo → aot_compile.py:17 → package.py:1173
   DynamoCache = DiskDynamoCache(os.path.join(cache_dir(), "dynamo"))
 → torch/_inductor/runtime/cache_dir_utils.py:23 default_cache_dir() → getpass.getuser()
 → pwd.getpwuid(os.getuid()) → KeyError: 'getpwuid(): uid not found: 1000090'
```

**原因：** 沙箱以 `--clearenv` 启动，`sandbox.sh` 第 35–39 行只设了 `HOME`、`TMPDIR`、`XDG_CACHE_HOME`、`MPLCONFIGDIR`、`TORCH_HOME`、`PATH` 等，没有设 `USER`、`LOGNAME`、`TORCHINDUCTOR_CACHE_DIR`。沙箱里的最小 `/etc` 也没有 uid 1000090 的 passwd 记录。正式账本的前向（CL131、CL250）不在这个沙箱里跑，所以没有遇到。

**选卡：** 两张卡都有别的用户在用。显卡 1 剩余 22,543 MiB，选它；准入放行。冒烟只到载入模型之前，没有用到显存。

### 4.1 诊断性冒烟（我自己加的，不算证据）

- 文件 `cl308_smoke_diag.py`，SHA-256 `a376a529…`；结果 `SMOKE_DIAG_RESULT.json`，SHA-256 `9d511a73a02da561e29fdb0fbdb5765c713893912cc828aed0c8e89d37008287`。
- 与上面的冒烟只差一处：在进程里先设 `TORCHINDUCTOR_CACHE_DIR=work/smoke/diag_inductor_cache`。
- 目的：判断 `getuser` 之后是否还有别的只在真实模式下出现的失败，好让裁定一次定全。部署的文件没有动，输出只在 `work/smoke/`。

**结果：**
- 越过了 `use_deterministic_algorithms`（第 98 行）。
- 在第 99 行 `install_unitraj` → `importlib.import_module('unitraj.models.autobot.autobot')` → `base_model.py:8 import unitraj.datasets.common_utils` → `common_utils.py:4 import h5py` 失败，报 "ModuleNotFoundError: import of h5py halted; None in sys.modules"，即被新拦截挡住。

**只读查到的事实**（#687，绑定的 UniTraj 源码 `UniTraj_dea7c744_worker_patch`）：
- `common_utils.py` 在模块顶层 `import h5py`，用到它的只有 `string_dtype` 与两处 `isinstance(h5obj, h5py.Dataset / h5py.Group)`，都在数据缓存的辅助函数里。
- `h5py.File` 只出现在 `base_dataset.py:118、500` 与 `SMART_dataset.py:62`。
- 模型前向的路径上看来不调用 h5py，但不允许 h5py 被导入，就无法导入模型。
- 诊断时 matplotlib 也被导入，在 `work/home/mpl` 下建了字体缓存（`MPLCONFIGDIR` 已指向那里），没有出错。

诊断之后写了 `work/status/STOP_smoke`。

## 5. 需要审查方或用户定的事

### 5.1 h5py：规格要挡，而 UniTraj 模型的导入需要它

这是规格层面的冲突，我不替你们选，下面只列看到的做法：

- **(h1) 在 `sys.modules['h5py']` 放一个占位模块。** `import h5py` 成功，但访问任何属性都抛异常。模型能导入，任何对 h5py 的使用（包括打开 H5 文件）都会失败。要改 `cl308_common.py`。
  - 这与派发第一节"不让被禁的包看起来存在"的考虑相反。h5py 只在模块级被导入，不在 `find_spec` 的探测清单里（torch 探测的是 tensorflow），这一点要裁定是否可接受。
- **(h2) 不再挡 h5py 的导入，只挡打开文件。** 用审计钩子拒绝打开 `.h5`、`.hdf5` 等文件，并检查 `h5py.File` 从未被调用。比现在弱。
- **(h3) 保持规格不变，不在 CL308 的工作进程里载入 UniTraj 模型。** 这要换掉 R、V、正幅三条路径的前向方式，牵动整个设计。

不论哪种，沙箱只读绑定了指定的路径，WOMD 评估真值与 nuPlan 的任何 H5 都不在里面（见 `sandbox.sh` 的绑定清单与 `DENIAL_TEST.json`）。这一层与导入拦截无关，始终有效。

### 5.2 沙箱里的用户名

- **(u1)** `sandbox.sh` 加 `--setenv TORCHINDUCTOR_CACHE_DIR "$T/work/home/torchinductor"`。只影响 torch 的缓存目录，诊断里已证明这样能越过这一步。
- **(u2)** `sandbox.sh` 加 `--setenv USER thsxw --setenv LOGNAME thsxw`，让 `getpass.getuser()` 普遍可用。
- **(u3)** 往沙箱里只读绑定 `/etc/passwd`。

要改 `sandbox.sh`，它在 deploy_s03 的清单之内。

### 5.3 回执与时间

- **回执：** 六份回执的沿用照第三节已获批准。若 5.1、5.2 的改动再动 `cl308_common.py` 或 `sandbox.sh`，沿用要不要再确认，请一并裁定。
- **改后的冒烟：** 照本派发第二节从头做，在任何长阶段之前。改后还可能有别的只在真实模式下出现的问题，冒烟正是为此。

## 6. 用时（`wave1/records/ACTIVE_TIME_LEDGER.md`）

计入判线的部分：

| 项目 | 小时 |
|---|---:|
| 上次截止时 | 8.39 |
| 第 14 行（17:16:59–17:23:14） | 0.10 |
| 第 15 行（17:23:14–17:27:26） | 0.07 |
| 第 16 行（本回报，结束时间见文末） | 0.03 |
| **合计（全部共用）** | **8.59** |

每颗种子各 4.29 小时。

中值预估：
- 共用：8.59 + 改后的冒烟、复核与钉死约 0.5 小时；
- 每颗加上 R、V、正幅、封存与验收的 12.47 小时，约为 17.0 小时；
- 都在每颗 24 小时、合计 48 小时以内。

## 7. 241 上的状态

- **`work/status/STOP_smoke`：** 挡住之后所有阶段。
- **部署的代码：** 只有 `cl308_common.py` 是新的（`fcbd82b0…`），其余 15 个文件与 deploy_s03 相同。新清单为 `ctl/manifest_w1r3.sha256`；旧文件与 diff 在 `ctl/w1r3_notes/`。
- **`ctl/w1r3_notes/`：** 上次的 `STOP_r_20261006` 与 r_20261006 的状态和日志已移到这里，并附说明。
- **`work/smoke/`：** 两个冒烟脚本、两份结果、空的 `root/`、`diag_root/`，以及诊断用的 inductor 缓存目录，约 47 KB。
- 没有 CL308 的进程。没有删除任何已有的文件。

## 8. 与派发不符之处，以及应列入最终签署清单的已披露偏离

1. **诊断性冒烟（第 4.1 节）是我加的，派发里没有。** 它不改部署的文件，不产生回执，只为把问题查全；如审查方认为越界，在此披露。
2. **冒烟的正幅路径没有经过 `cmd_pos`。** `cmd_pos` 要求先钉死与 R、V 的回执，所以改为直接调用 `F.run_partition`，即正幅路径的生产函数。
3. **先归档了 `STOP_r_20261006`，再跑冒烟。** 冒烟里调用的 `cmd_r`、`cmd_v` 会检查 STOP 记录，所以第四节第 1 条的"清掉 STOP"提前到第二节之前，已写说明。
4. **#683 连不上：** 本机 VPN 已断，`rasdial` 显示 No connections。我按规定试了一次 `rasdial NEWSLAB442`（17:22:55，成功），#684 起正常。
5. **照派发第五节，以下各项列为已披露的偏离：**
   - 11-20 10:30 我按名字停掉了 CL250 的本机等待进程；
   - 11-20 11:04:42–11:27:09，在 CL250 第三颗正式前向还在跑时，把 K 的工作进程改为 `ionice -c2 -n7`；
   - 我在续跑 2 的计划里放进了桩模式的 R、V 演练，它们必然不过；
   - 夜里本机等待因电脑睡眠而停。
6. **I/O 的判断范围已按派发第四节第 4 条扩大**，包括 `/mnt/evo/thsxw/` 与我们其他任务的目录；停本机进程只按记下的 PID。本次没有运行任何长阶段，没有改过 I/O 类别。

## 9. ssh_log 编号

| 编号 | 内容 |
|---|---|
| #683 | 连接中止，rc 255，没有执行 |
| #684 | 核对、部署、归档、拦截实测、冒烟 |
| #685 | 诊断冒烟，写 STOP_smoke |
| #686 | 取回，在 `wave1/fetched/stop4/` |
| #687 | 只读查 h5py 与缓存 |

取回本机的只有结果、日志与摘要。没有读任何评估真值，没有碰 `DEV_TRUTH_ACCESS_LOG.md`。

---

交付时的时钟：2026-11-20 17:29:06（+08:00）。账本第 16 行已按此时间记入。
