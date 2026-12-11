# 执行任务 CL v0.50：内存对照续跑（子进程边界补齐 + d49 收尾 + 一次隔离部署）

你是本任务的执行方。审查方（另一个 Claude 会话）和用户负责审查与审批。本提示由用户转交给你，**它只授权下面写明的 A–E 五步**，其余一律不做。遇到本提示没覆盖的情况，停在当前步骤，写清现状，交回用户，不要猜。

## 0. 安全约束（原文，全部有效）

- 「执行任何任务前必须先 `nvidia-smi` 检查」（每段服务器端脚本开头都要运行并记录）
- 「不要 kill 或修改任何其他用户进程，尤其不要动 `nvidia-cuda-mps-server`」
- 「不允许使用 `sudo`」
- 「不要把大型数据集复制到 `/home`」
- 「不要删除服务器已有文件，除非确认是本次迁移自己创建的」（本任务不删除任何文件）
- 「不要安装或升级服务器 NVIDIA driver，不要安装系统级 CUDA toolkit」
- 「遇到不确定的数据路径、依赖版本或实验逻辑时停下来告诉我，不要猜」
- 「不要向任何已存在的终端发送输入。需要查看状态时，新开只读命令（基于密钥的 SSH，加 -o BatchMode=yes），只读取文件和进程状态，不写入、不终止任何进程。」（本提示 B 步与 D 步写明的例外除外）
- 「凡是需要登录、认证或接受条款才能进行的列举或下载……一律不尝试。不得读取、调用或复用本机/服务器已有的 gcloud、AWS、浏览器 cookie、token……或其他认证状态」
- 「未经用户再次明确批准，不得下载任何完整数据集。」
- SSH 只用 `ssh -i` 加 `-o BatchMode=yes`，并校验主机指纹；不得查看、打印、复制或传输私钥内容。直接沿用 D v0.49 `deploy_once.py` 里的 `SSH=[...]` 参数列表。
- 不碰生产账本、生产调度器、两笔生产 HELD、生产输出目录、共享地图根目录。
- 不修改 C 的任何文件，不手改任何账本，不建假目录，不预热缓存，不 monkeypatch `platform`，不关闭或放宽守卫。

**停止规则**：如果一个问题需要改进程生命周期、账本语义、授权边界或数据定义才能解决，立即停下报告，不要当作“小修”处理。

## 1. 背景（先读这些文件再动手）

- 本地根目录：`D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\`
- D v0.49 交付：`task_D_v0_49_memory_tensor_compare\`
  - 先读：`REPORT.txt`、`evidence\FINAL.json`、`evidence\service.json`、`evidence\controller.stderr`、`package\` 下所有文件、`deploy_once.py`、`readback.py`、`platform.py.source`
- 新交付目录（你建）：`task_CL_v0_50_memory_compare_resume\`（本提示放在这里）
- 服务器：沿用 D v0.49 的 SSH 参数；服务器 Python：`/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python`
- d49 隔离根：`/mnt/disk1/thsxw/unitraj_av2_v1/isolation/d49_mem_a1`
- 新隔离根（本次唯一新建的服务器目录）：`/mnt/disk1/thsxw/unitraj_av2_v1/isolation/cl50_mem_a1`

**D v0.49 停在哪里（已核）**：兼容性 worker 在 `native_memory.py:13 import h5py` 时停下，原因是 Python 3.10 的 `platform._Processor.from_subprocess`（`platform.py:757–761`）调用了 `subprocess.check_output(['uname','-p'], stderr=subprocess.DEVNULL, text=True)`，被 C 的同步字体守卫 `C/sync_font_discovery.py:115` 拒绝。真实场景比较 0/151 对，生产未动。

收尾时还有一个问题：`run_comparison.py:86` 的 `assert actual==service` 比较了包含 `parent_pid` 在内的整份身份；部署父进程退出后，调度器的 PPID 变成 1，断言失败，SIGTERM 没有发出去。所以 d49 的测试调度器（PID 2322945）仍然存活，两笔测试 HELD 也未关闭。

## 2. A 步：只读预检（不写服务器任何文件）

写 `preflight_readonly.py`，用一条新的 SSH 命令在服务器上用上面的 Python 运行一段只读脚本，结果保存到本地 `preflight\`。记录：

1. `nvidia-smi` 输出。
2. `platform` 模块文件：解析后的路径应为 `.../envs/unitraj_cu128/lib/python3.10/platform.py`，SHA256 应为 `87e7d2f54b21b290b35dfa2bdcb66e4d80a275be8c9b6abd0fae3ceb3dd62547`。只 import 并读 `__file__`，**不要**调用 `platform.processor()` 或 `platform.uname()`。
3. `subprocess.py`：路径与 SHA256 应为 `53bb0d0780e166ef4ae94f3b2a817a8aae49a84d899db1f4c31f933d429057d6`。
4. `uname` 可执行文件：
   - 在该 SSH 会话的 `PATH` 下 `shutil.which('uname')` 的结果，以及 `resolve()` 后的真实路径；真实路径的各级目录不得是符号链接，策略里用的就是这个真实路径；
   - SHA256、文件模式（不得 setuid/setgid，可执行）；
   - 读 `/var/lib/dpkg/info/coreutils.md5sums`（只读），找到对应 `bin/uname` 或 `usr/bin/uname` 的行，比对 MD5；
   - 记录 `PATH` 原值和 `sys.version`。
5. 文本解码参数：`w=io.TextIOWrapper(io.BytesIO())` 的 `w.encoding`、`w.errors`，以及 `locale.getpreferredencoding(False)`。
6. d49 状态：
   - `/proc` 中 PID 2322945 的身份：start_ticks 应为 637478986，SID 与 PGID 都应为 2322945，并记录当前 PPID；
   - writer 2322947（start_ticks 637479103）与 controller 2322946（start_ticks 637479086）应已不在，或同 PID 的 start_ticks 已不同；
   - 以只读 URI（`?mode=ro`）打开 `d49_mem_a1/test.sqlite3`，列出 ACTIVE/HELD 记录。应恰好两笔 HELD：
     - `93830df983bb407f8311a6e1a1bfb559`：task `d49-compatibility-runtime`，根 `.../d49_mem_a1/compatibility/runtime`，reserved 67,702,784，actual 20,480；
     - `dd5ca3e72db44cd6b5bdbf55a375a429`：task `d49-compatibility-publish`，根 `.../d49_mem_a1/compatibility/reports`，reserved 33,820,672，actual 8,192。
7. `cl50_mem_a1` 必须不存在；记录磁盘 free 字节数。

任何一项与上面不符：停止，不进入 B 步。

## 3. B 步：d49 收尾（本提示明确授权，但仅限以下动作）

写 `cleanup_d49.py`，用一条新的 SSH 命令执行。顺序不能颠倒：账本操作要靠这个仍然存活的测试调度器，所以**先关两笔 HELD，再停调度器**。

1. 运行 `nvidia-smi`。
2. 重新核对调度器的四个**不可变身份字段**：pid=2322945、start_ticks=637478986、session_id=2322945、process_group_id=2322945。`parent_pid` 只记录，不比较。核对 writer 与 controller 已退出。任一不符就停下，什么都不做。
3. 通过 `LedgerClient({'kind':'unix','path':'.../d49_mem_a1/s'})` 调用 `status()`，确认 ACTIVE/HELD 恰好是上面两笔。
4. 用 `close_held` 关闭这两笔：
   - `token`：对应 token；
   - `expected_task_id`：对应 task；
   - `expected_output_root`：对应根目录；
   - `worker_pid=2322947`，`worker_start_ticks=637479103`。

   两笔的返回都应为 `CLOSED_RESIDUAL`，且 `files_modified_or_deleted=False`。如果任何一次被拒，停止，**不发信号**，直接报告。
5. 再调用一次 `status()`，确认没有 ACTIVE/HELD。
6. 发信号前立即再核一次四个不可变字段，一致才对 2322945 发 **SIGTERM**。只对这一个进程发，只发一次。
7. 最多轮询 10 秒 `/proc/2322945/stat`，记录它是否退出。默认 SIGTERM 下 socket 文件 `s` 会残留，这在预期之内，**不要删除**。
8. 把每一步的输入和返回保存到本地 `cleanup\`。

## 4. C 步：新版本实现（只在本地写，最小改动）

把 `task_D_v0_49_memory_tensor_compare\package\` 整个复制到 `task_CL_v0_50_memory_compare_resume\package\`。

- `package\C\` 下的文件**逐字节不改**，复制后核对 SHA 与 d49 的 `FILES.json` 一致。
- 下面没有列到的文件一律不改；尤其 `exact_inputs.py`、`native_memory.py`、`pairs.json` 和两份 read config 都不能动。

### 4.1 新增 `package\child_policy.py`（只给对照 worker 用，不进入任何生产路径）

用途：在 C 的字体调用点之外，再精确放行一个调用点，其余子进程路径照旧一律拒绝。

**放在 worker 模块顶层导入**，也就是在 `install_no_detach_boundary` 把 `fork_exec` 换成 denied 之前导入。它从 C 的 `sync_font_discovery` 导入 `bound`、`validate_policy`、`_POPEN`、`_FORK_EXEC`，并断言 `_FORK_EXEC` 是内建函数（`type(_FORK_EXEC).__name__=='builtin_function_or_method'`）。

**策略文件 `package\platform_policy.json`**：
- `schema`：`"comparison-sync-platform-uname-v1"`；
- `production_authorized`：`false`；
- `platform_module`：`{path, sha256}`，取 A 步的值，应为 `87e7d2…`；
- `subprocess_module`：`{path, sha256}`，与字体策略中的一致；
- `executable`：`{path, sha256}`，取 A 步的 uname 实际路径与 SHA，并且 A 步的 dpkg MD5 必须已经匹配；
- `class`：`"_Processor"`；`function`：`"from_subprocess"`；`command`：`["uname","-p"]`；
- `keywords`：`{"stderr":"subprocess.DEVNULL","text":true}`；
- `timeout_seconds`：`10`；`max_stdout_bytes`：`4096`；
- `binding_scope`：`"COMPARISON_WORKER_ONLY_NOT_PRODUCTION"`。

**`validate_platform_policy(binding)`**（写法参照 C 的 `validate_policy`）：
- 用 `bound()` 校验三个文件；可执行文件不得 setuid/setgid，且可执行；`subprocess_module` 必须等于 `Path(subprocess.__file__).resolve()`；`source.name=='platform.py'`；timeout 在 1..30，stdout 上限在 1..65536。
- AST 检查（三条都必须成立）：
  - 模块顶层恰有一个 `ClassDef _Processor`，其 body 内恰有一个 `FunctionDef from_subprocess`；
  - 该函数内 `func` 为 `Attribute(Name('subprocess'), …)` 的 Call 恰有一个，`attr=='check_output'`，恰有一个位置参数，其 `literal_eval` 等于 `["uname","-p"]`；
  - keywords 恰为两个：`stderr=Attribute(Name('subprocess'),'DEVNULL')` 和 `text=Constant(True)`。
- 返回该调用的 `line` 与 `end_line`。对服务器版本，预期为 757–761。

**类 `SyncChildPolicy(font_binding, platform_binding, runtime_guard)`**：

把 C 的 `SyncFontDiscovery` 推广为“当前活动绑定”。下面三个方法都要做出来。

- **`check_output(*args, **kwargs)`**：取 `frame=sys._getframe(1)`。
  - 匹配字体：条件与 C 的 `check_output` 完全相同，包括函数名、模块名 `matplotlib.font_manager`、解析后的文件路径、调用行范围、argv 相等、无 kwargs。
  - 匹配 platform，以下条件全部成立：
    - `co_name=='from_subprocess'`；
    - `f_globals['__name__']=='platform'`；
    - `str(Path(co_filename).resolve())` 等于策略路径；
    - 行号落在 `line..end_line`；
    - `len(args)==1`，`type(args[0]) is list`，且 `args[0]==['uname','-p']`；
    - `set(kwargs)=={'stderr','text'}`，`type(kwargs['stderr']) is int`，`kwargs['stderr']==subprocess.DEVNULL`，`kwargs['text'] is True`。
  - 此时已有活动调用，或两者都不匹配：把调用者文件、函数、行号、模块名、`repr(args)`（截断到 500 字符）、kwargs 键名、原因写入 `self.rejected`（probe 期间加 `probe: true`），然后 `raise RuntimeError("subprocess call is not a verified synchronous child callsite")`。
- **执行**（两种绑定共用，写法同 C 的 font 分支）：
  - 每次启动前重新校验策略；然后 `guard.authorize_remaining()`；`argv=[策略可执行路径, *args[0][1:]]`；设置 `self.active={thread, binding, argv, executable, audit_used, fork_used}`。
  - `_POPEN(argv, executable=路径, stdin=DEVNULL, stdout=PIPE, stderr=PIPE（字体，同 C）/ DEVNULL（platform，与原调用一致）, close_fds=True, shell=False, start_new_session=False, preexec_fn=None)`；`finally` 中 `active=None`。
  - 子进程身份校验与 C 相同：父 PID 为本进程，SID/PGID 与本进程相同。然后 `communicate(timeout)`。
  - receipt 记录：绑定名、argv、pid、identity、状态、返回码、stdout 的 SHA 和字节数；platform 还要记录解码后的字符串。之后调用 `guard.authorize_remaining()` 并检查 stdout 上限。
  - 返回码非零：抛 RuntimeError 并停止，和 C 一样 fail-closed。
  - 返回值：字体返回 bytes（同 C）；platform 按 3.10 Popen 文本模式解码，即 `w=io.TextIOWrapper(io.BytesIO())`，`stdout.decode(w.encoding, w.errors).replace('\r\n','\n').replace('\r','\n')`。
- **`permit_audit(event,args)`** 和 **`guarded_fork_exec(*args, **kwargs)`**：逻辑与 C 相同，只是把 `self.policy["executable"]["path"]` 换成 `self.active["executable"]`，fork_exec 的 21 参数形状检查逐条保留。`permit_audit` 返回 False 时，把该事件、可执行文件、argv（截断后）和最近 8 层栈（文件:行:函数）写入 `self.rejected`，probe 期间加 `probe: true`。
- **`install()`**：
  - 设置 `guard.sync_font_discovery=self`（RuntimeGuard.audit 读的就是这个属性名）、`subprocess.check_output=self.check_output`、`_posixsubprocess.fork_exec=self.guarded_fork_exec`；如有 `subprocess._fork_exec` 也一并替换。
  - 返回 `{policy:'comparison-sync-child-v2', font_policy_binding, platform_policy_binding, verified_calls:{font:[...], platform:{line,end_line,argv}}, child_calls:self.receipts, rejected_calls:self.rejected, native_direct_syscalls_covered:False}`。
- **`install_comparison_boundary(font_binding, platform_binding, guard)`**：先调用 C 的 `install_no_detach_boundary(None, guard)`，它负责封锁 os/posix 的 detach 和 fork_exec；再构造并 `install()` 本策略；最后把 C 返回的 `blocked_entrypoints` 和 `policy` 并入结果，后者记为 `base_policy`。

### 4.2 `compare_worker.py`（只改这三处）

1. 顶层 `import child_policy`，位置在 `sys.path.insert(0,str(PKG/'C'))` 之后、任何守卫安装之前。
2. 把 `boundary=install_no_detach_boundary(plan['font_policy'],guard)` 换成 `boundary=child_policy.install_comparison_boundary(plan['font_policy'],plan['platform_policy'],guard)`。
3. 只在 compatibility 阶段运行守卫探针：位置在守卫安装之后、`import torch` 之前，期间把 `probing` 标志置为 True。四个探针都必须抛出 RuntimeError，结果记入 `checks['child_policy_probes']`。任何一个没有抛出，worker 立即失败退出。
   - P1：`subprocess.check_output(['true'])`
   - P2：`subprocess.Popen(['true'])`
   - P3：`os.system('true')`
   - P4：`subprocess.check_output(['uname','-p'], stderr=subprocess.DEVNULL, text=True)`（参数正确但调用者错误，必须被拒）

### 4.3 `run_comparison.py`（只改这些）

- 账本 task id 前缀从 `d49-` 改为 `cl50-`。
- 把边界断言换成以下几条：
  - `policy=='comparison-sync-child-v2'`；两个 binding 与 plan 一致；
  - 所有 `child_calls` 为 `SYNCHRONOUS_WAIT_RETURNED` 且返回码为 0；
  - 所有 `rejected_calls` 都带 `probe: true`；
  - compatibility 阶段的 probe 拒绝数等于 4，且每个探针都在 `checks['child_policy_probes']` 中记为通过；comparison 阶段的 probe 拒绝数等于 0。
- 收尾停止检查：
  - 只比较 `pid, start_ticks, session_id, process_group_id`，同时记录当前 `parent_pid`；
  - 进程已不在：记 `SERVICE_ALREADY_ABSENT`，不发信号；
  - 有字段不一致：记录后不发信号；
  - 全部一致：发 SIGTERM，最多轮询 10 秒并记录是否退出；
  - 全部写入 `SERVICE_STOP.json`。
  - 这一段的异常要捕获并写入文件，不能覆盖已写好的 `FINAL.json`。

### 4.4 `plan.json`

- `font_policy.path` 改为 `.../cl50_mem_a1/pkg/font_policy.json`，SHA 不变（文件不变）。
- 新增 `platform_policy: {path: .../cl50_mem_a1/pkg/platform_policy.json, sha256}`。
- `schema` 改为 `cl50-native-memory-input-comparison-v1`。
- 其余字段（预算、上限、batch_size=1、pairs、配置哈希、difference_policy、endpoint 说明）一律不变。
- 改完后重新生成 `FILES.json`：包含 package 下除 FILES.json 自身以外的所有文件。

### 4.5 `deploy_once.py` 与 `readback.py`（复制 D 的后修改）

- 根目录改为 `cl50_mem_a1`；`PKG=HERE/'package'`。
- 外部未结承诺的列表加入 `P/'isolation/d49_mem_a1/test.sqlite3'`。
- 部署时，除字体策略外，还要校验 `platform_policy.json` 中三个文件的 SHA。
- 保持只部署一次（检查 `DEPLOY_RESULT.json` 不存在），不重试。
- 其余（C 代码 SHA 断言、nvidia-smi、4 TB 门槛、先预占再落文件、新测试账本与 endpoint 和生产不同）一律不变。
- `readback.py`：从服务器 `LAUNCH.json` 读出 controller 与 service 的 PID，报告其 `/proc` stat；读回文件列表中加入 `SERVICE_STOP.json`。

### 4.6 本地检查（全部通过才能进入 D 步）

1. 对所有 .py 运行 `py_compile`。
2. 用 `task_D_v0_49_memory_tensor_compare\platform.py.source`（SHA `87e7d2…`）跑 AST 校验，应返回 757–761。再构造三个反例副本，都必须被拒：argv 不同、多一个 keyword、函数内有两个 check_output。
3. 运行 `exact_inputs.selftest()`，结果与 D 本地的一致。
4. `package\C\` 的 SHA 与 d49 的 `FILES.json` 一致；`FILES.json` 与实际文件一致。
5. 本机是 Windows，没有 POSIX 的 fork_exec，所以守卫在 Linux 上的行为不在本地声称已测；它由服务器上的四个探针和 compatibility 阶段检验。

## 5. D 步：一次隔离部署

- 运行 `deploy_once.py`，只运行一次。
- 之后用 `readback.py` 只读读回，间隔不短于 10 分钟；比较阶段内部上限为 3600 秒。
- 部署后最多等待 75 分钟；到时仍未结束就报告现状，不发信号，不重试。
- 本步唯一授权的进程终止，是 `run_comparison.py` 收尾时按 4.3 停掉 cl50 自己的测试调度器。若它没停成，报告即可，不要手动处理。

## 6. 立即停止的情况

- A 步任何一项不符。
- B 步任何拒绝或身份不符。
- C 步本地检查任何一项失败。
- 部署失败。
- 出现任何非 probe 的被拒子进程调用：此时只报告记录下来的调用点，**不新增放行条目**。
- 任何断言失败、超限，或接口外的写入。

停下后不要修了再部署，等审查。

## 7. E 步：交付

在 `task_CL_v0_50_memory_compare_resume\` 中交付以下内容：

- **`REPORT.md`**（中文），写这些：
  - 改动清单：文件、SHA，以及与 d49 的 diff 摘要；
  - A 步预检结果；
  - B 步收尾的每一步返回、两笔 HELD 的最终状态、信号与退出观察；
  - 部署结果；
  - compatibility 阶段：child_calls（含 uname 输出）、四个探针、h5py 导入后的进展；
  - 比较状态：`EXACT_MATCH_ALL`、`DIFFERENCES_BRANCH_3` 或 `STOPPED`；两模型各自完成的目标对数（期望各 1,463）、完成的场景数（期望 151）；若有差异，写第一处差异的场景、模型、目标、字段路径和差异描述（原样摘录 events.jsonl，不解释原因）；
  - 耗时与峰值资源；
  - 测试账本最终状态；
  - 残留：cl50 调度器、socket 文件、未关的 HELD。
- **`HANDOFF.json`**：机器可读的状态、哈希和阻塞项。
- **`evidence\`**：读回的原始文件。

结论只写观测到的事实，不写“可以恢复生产”之类的判断。差异如何归类（按事先固定的三个分支）由审查方来做。
