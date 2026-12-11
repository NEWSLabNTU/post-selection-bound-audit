# CL v0.87 P1：本地源码核清（train-s02-batch-0003 WRITE 失败的源码层事实）

执行日期 2026-10-30（本机 UTC+08:00）。只读本地副本，不 SSH。依据：提示 v2 `PROMPT_CL_v0_87_c2_0003_forensics_readonly_v2.md`（63b8d8cea2669d7c77cc110280287f152f40489bb8ed83b710ad383a201eee11）与批准附言 `APPROVAL_NOTE_CL_v0_87.md`（dea298ef0f439d7534380d91532512da6fc1da0bf6be6e1fa104dbbd1b7c50b4），附言优先。

路径简写：`SD` = `cl83_driver_v4_1\serial_driver.py`（4ef75682…）；`DP` = `cl76_supplement_6_7\deploy\task_CL76_supplement_v1\d_parent.py`（1f6d777b…）；`SV` = 同目录 `supervisor.py`（4c741ed7…）；`RW` = 同目录 `run_full_autobot_h5.py`（e7f999e0…）；`BP` = 同目录 `base_dataset_provenance.py`（8eb457b6…）；`ES` = 同目录 `expected_set.py`（99d29000…）；`VF` = 同目录 `verify_full_h5.py`（a379a0df…）；`VR` = 同目录 `v4_rules.py`（a3b31653…）；`CFG` = `cl83_driver_v4_1\config\SERIAL_CONFIG_C2_v4_1_DRAFT.json`（b8515647…）。

注意：同一部署目录下另有一份 `serial_driver.py`（1,375 行），不是 v4.1 部署件；本文的 `SD` 一律指 `cl83_driver_v4_1\serial_driver.py`（1,638 行，SHA 等于清单 `code_files`）。

每项末尾标「源码已证」或「源码未定、列为 P2 读取项」。只抄源码与登记事实，不推断失败原因。

---

## 1. WRITE 的进程层级与单元参数

**命令行**（`DP` 第 55–60 行，原文）：

```python
def shell_command(unit, memory_max, python, supervisor, plan_path):
    """The §2 command line, verbatim structure."""
    return ['systemd-run', '--user', '--scope', '--unit=' + unit, '-p', 'MemoryMax=%d' % memory_max,
            '-p', 'MemorySwapMax=0', '-p', 'TasksMax=64', '-p', 'CPUQuota=100%', '--',
            'unshare', '--user', '--map-root-user', '--mount', '--pid', '--fork', '--mount-proc', '--',
            python, '-B', '-I', supervisor, plan_path]
```

本批代入值：
- `unit`：`h5-train-s02-batch-0003-22dd2d1e`。由 `DP` 第 51–52 行 `'h5-%s-%s' % (batch_id, secrets.token_hex(4))` 生成，经 `SD` 第 405 行取得；该值是登记事实，见运行报告 §3.2。
- `memory_max`：`SD` 第 416 行传入 `bcfg['memory_max_bytes']`，即 `CFG` 第 104 行的 `12884901888`。
- `python`：`CFG` 中的 `…/envs/unitraj_cu128/bin/python`。
- `supervisor`：`code_dir` + `/supervisor.py`。`code_dir` 为 `/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL83_h5_serial_v4_1`。
- `plan_path`：`bdir / 'plan_write.json'`（`SD` 第 399 行）；`bdir` 为 `control / bid / run_tag`（`SD` 第 1293 行）。

**驱动的直接子进程与 returncode**（`DP` 第 92–130 行）：
- 第 97 行 `proc = subprocess.Popen(command, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=err)`：`command[0]` 为 `systemd-run`，所以驱动 `Popen` 出来的 PID 就是 `systemd-run` 进程的 PID。
- 第 98 行把这个 PID 记为 `outer = {'pid': proc.pid, 'start_ticks': proc_start_ticks(proc.pid)}`。
- 第 126 行 `returncode = proc.wait()`，是这个 PID 的退出状态。
- 按 Python `subprocess` 的约定，负值 `-N` 表示该进程被信号 N 终止，所以 `-9` 即被 SIGKILL 终止。这是 Python 标准库的约定，不在本地源码内。
- `systemd-run --scope` 是否在同一 PID 上 exec 成 `unshare`，属 systemd 的实现。同样，`unshare --fork` 是 fork 子进程去 exec 监督器、父进程等待，属 util-linux 的实现。两者本地源码都不证。
- 按 `SV` 第 2–5 行的设计说明，监督器是新 PID 命名空间的 PID 1（设计文本）。

**`-9` 在这条链上可能由哪些进程的 SIGKILL 产生（只列候选，不排序）**：
- (a) `outer` PID 本身收到 SIGKILL。即 `systemd-run`，若已 exec 则为 `unshare`。
- (b) 监督器（命名空间 PID 1）收到 SIGKILL，再由 `unshare --fork` 以信号退出的方式转发给 `outer`。是否转发、怎样转发属 util-linux 的实现，本地源码不证；P2 只记 `unshare --version`。
- 源码层的对照事实：worker 或检查器单独被信号终止时，监督器在 `SV` 第 212–216 行记录 `worker_exit`（`os.waitstatus_to_exitcode`，信号终止为负值），继续走第 289–326 行，写回执后 `return 0 if ok else 1`。`__main__` 的异常路径（第 330–335 行）为 `code = 2`。监督器自身的显式返回值只有 0、1、2、90（90 为第 225–227 行）。这些都是正整数退出码；它们经 `unshare` 后是否仍是同一退出码，属 util-linux 的实现，本地源码不证。

源码已证：命令行结构；`outer` = `Popen` 的直接子进程（`systemd-run` 的 PID）；`returncode` 是该 PID 的 `wait()` 结果。源码未定、列为 P2 读取项：`unshare --version`、`systemd-run --version`。exec 与信号转发语义，P2 只记录版本，不据此下结论。

## 2. `killed_by_parent` 的语义

`DP` 第 99–112 行原文：

```python
    lines, killed_by_parent = [], None
    ...
        if kill_after is not None and now - t0 > kill_after and not killed_by_parent:
            children = outer_children(proc.pid)
            for child in children:
                os.kill(child, 9)
            killed_by_parent = 'validation_kill_supervisor:%s' % children
        if now - t0 > wall_seconds and not killed_by_parent:
            subprocess.run(['systemctl', '--user', 'kill', '--signal=SIGKILL', unit + '.scope'],
                           capture_output=True, timeout=30)
            killed_by_parent = 'outer_wall_timeout'
```

- `killed_by_parent` 只在两条路径上赋值：validation kill（第 104–108 行，仅当传入 `kill_after`）与 `outer_wall_timeout`（第 109–112 行）。
- `SD` 第 416–418 行调用 `D.launch_shell(unit, …, wall + 600, str(bdir / ('shell_%s.stderr' % role.lower())), on_line=on_line)`，没有传 `kill_after`。所以本次调用中 validation kill 路径的条件 `kill_after is not None` 不成立。
- 传入的 wall：`SD` 第 407 行 `wall = bcfg['wall_seconds']`，第 418 行传 `wall + 600`。本批为 `CFG` 第 2103 行的 21,600 + 600 = **22,200 s**。
- 本批 WRITE 的实际时长为 **1,356.6 s**：登记的 `shell_start` 10:54:18.792 至 `shell_end` 11:16:55.407，即第 4 次轮询 `measured.WRITE.shell_seconds` 的 1356.61。两数并列记录，不作推论。
- **`null` 只表示驱动的这两条终止路径未执行，不表示没有任何进程被终止，也不识别信号来源。**

源码已证。

## 3. 退出证明

**`DP.exit_proof`（第 133–150 行）**

四个条件（第 145 行原文）：

```python
ok = ('ActiveState=active' not in show.stdout and not members and not outer_alive and not references)
```

1. scope 非 active：第 140–141 行 `systemctl --user show <unit>.scope -p ActiveState -p LoadState` 的输出中不含 `ActiveState=active`。
2. scope cgroup 无成员：第 142 行 `scope_processes(unit)`，即第 63–73 行扫 `/proc/*/cgroup` 中含 `/<unit>.scope` 的进程。
3. outer PID 身份已消失：第 143 行 `proc_start_ticks(outer['pid']) == outer['start_ticks']` 为 False。
4. 无进程引用产物根：第 144 行 `refs(Path(output_root), {os.getpid()})`。`refs` 即 `C._processes_referencing`（`SD` 第 431 行），属服务器常驻的 `cross_stage_ledger`，不在本任务部署清单内。

收敛与返回：
- 15 s 收敛：第 133 行默认 `settle_seconds=15.0`，第 136 行设 `deadline`。第 146 行 `if ok or time.monotonic() > deadline:` 才返回，否则第 149 行 `time.sleep(0.5)` 再试；`attempts` 计次。从不发信号（第 135 行文档串 "never signals"）。
- 返回字段（第 147–148 行）：`ok`、`attempts`、`systemctl_show`、`scope_members`、`outer_pid_alive`、`product_references`。

**`SD.make_proof`（第 429–452 行）在其上追加的两项**：
- 第 432 行 `rx = load_json(run['receipt_path'])`。WRITE 的 `receipt_path` 为 `product_dir/supervisor_receipt.json`（第 420 行与第 80 行 `RECEIPT_NAME['WRITE']`）。
- 第 433 行 `p['receipt_plan_sha256_matches'] = bool(rx) and rx.get('plan_sha256') == run['plan_sha256']`。
- 第 434 行 `p['swap_peak_zero'] = bool(rx) and str((rx.get('cgroup_final') or {}).get('memory.swap.peak')) == '0'`。
- 第 435 行 `ok = p['ok'] and p['receipt_plan_sha256_matches'] and p['swap_peak_zero']`。
- 第 436–449 行只对 VERIFY/ACCEPT_VERIFY 追加 `section_1_1_scope*`，WRITE 不适用。
- 第 450 行 `p['ok'] = ok`，覆盖 `DP.exit_proof` 的 `ok`。所以 `steps.exit_proof_WRITE.result.ok` 是综合值，四个底层条件的读数要看同一 `result` 的其他字段。
- 返回字段：`DP.exit_proof` 的 6 个字段，加 `receipt_plan_sha256_matches`、`swap_peak_zero`。

**驱动日志与回执中各记什么**：
- 第 451 行 `log(event='exit_proof', batch_id=bcfg['batch_id'], role=run['role'], ok=ok)`：驱动 stdout 日志的 `exit_proof` 事件只含 `t_ns`、`event`、`batch_id`、`role`、`ok` 五个键。日志中没有底层字段。
- 底层字段全文只在 BATCH_RECEIPT 的 `steps` 中：`SD` 第 864–865 行 `p = proof(run)`、`step('exit_proof_WRITE', result=p)`。
- `SD` 第 866–867 行：

```python
        if not p['ok']:
            raise D.Stop('exit proof failed after WRITE')
```

- `D.Stop` 即 `DP` 第 152–153 行 `class Stop(RuntimeError)`。第 931 行把 `receipt['failure']` 记为 `'%s: %s' % (type(exc).__name__, exc)`，即登记的 "Stop: exit proof failed after WRITE"。

**既成记录**：本批的综合退出证明已经产生、结果为 false（驱动日志 `exit_proof` 11:16:55.437 `ok false`）。这是既成记录，后续任何扫描都不能追溯改写它。

源码已证：条件、收敛方式与字段位置。源码未定、列为 P2 读取项：BATCH_RECEIPT `steps.exit_proof_WRITE.result` 全部字段（`attempts`、`systemctl_show`、`scope_members`、`outer_pid_alive`、`product_references`、`receipt_plan_sha256_matches`、`swap_peak_zero`），以及驱动日志 `exit_proof` 行原文。

## 4. supervisor 回执的写出时点

`SV`（4c741ed7…）原文摘录：

- **文件头第 9 行（设计说明原文）**：「product dir.  Any abnormal end is the end of PID 1: the kernel then kills the whole namespace.」这是设计文本，不是本次观测。
- **拒绝条件（第 225–227 行）**：`if os.getpid() != 1:` → 打印 `supervisor_refused`，`return 90`。
- **信号处理**：第 234–235 行 `for sig in (signal.SIGHUP, signal.SIGTERM, signal.SIGINT): signal.signal(sig, on_signal)`。
  - 提示 v2 写的是「第 223–224 行」。按 4c741ed7，第 223–224 行是 `def main(argv):` 与 `started = time.time_ns()`，处理器注册在第 234–235 行；本文以实际行号为准。
  - `on_signal` 在第 74–75 行，只设 `STOP['reason'] = 'signal_%d'`。
  - 主循环第 284–285 行见到 `STOP['reason']` 就退出循环，第 290 行 `kill_all()` 终止命名空间内其他进程，随后写 `status` 为 `FAILED` 的回执（第 315–316 行）。
  - 只覆盖这三个信号；SIGKILL 无法被捕获（内核语义，非本地源码）。
- **心跳（第 278–281 行）**：

```python
        if now >= next_beat:
            emit({'kind': 'heartbeat', 't_ns': time.time_ns(), 'memory_current_max': peak['memory.current_max'],
                  'swap_current_max': peak['memory.swap.current_max']})
            next_beat = now + max(1, shell['heartbeat_seconds'])
```

  - `heartbeat_seconds` = 10：`DP` 第 274 行；v4.1 由 `SD` 第 346 行 `shell_section` 给出，同为 10。
  - `peak` 来自第 270–276 行，每轮读本 cgroup 的 `memory.current`、`memory.swap.current` 取最大值。cgroup 路径由第 124–128 行从 `/proc/self/cgroup` 的 `0::` 行得出。
- **回执写出**：
  - 流程末尾第 318–322 行只在 `product` 非空时用 `'xb'` 写一次：`with open(os.path.join(product, shell['receipt_name']), 'xb') as handle:`，然后 `write`、`flush`、`os.fsync`。
  - 写出之前依次为：第 290 行 `kill_all()`；第 291–299 行至多 10 s 的回收；第 300 行 `namespace_empty_before_receipt`；第 305–308 行 `cgroup_final` 读取（`memory.peak`、`memory.events`、`memory.swap.current`、`memory.swap.peak`、`memory.swap.events`、`pids.peak`、`pids.events`、`memory.current`）；第 311 行 `product_listing`（对产物目录逐文件 `lstat`，并对 ≤ 256 MiB 的文件算 SHA-256）。
- **退出行**：
  - 第 323–325 行 `emit({'kind': 'supervisor_exit', 'status': …, 'stop_reason': …, 'worker_exit': …, 'receipt_sha256': hashlib.sha256(data).hexdigest(), 'receipt': receipt if not product else None})`。WRITE 有 `product`，所以该行的 `receipt` 为 None，只带 SHA。
  - 异常时第 332–333 行 `emit({'kind': 'supervisor_error', 'error': …})`，`code = 2`。

**现有事实**：观测时（第 4 次轮询，服务器时钟 11:37:15）未见 `supervisor_receipt.json`。本文不写任何关于监督器执行到哪一行的句子：到达打开语句后仍可能打开失败、写入失败或未完成持久化，观测前文件状态也可能变化。

源码已证：写出机制与写出前的顺序。源码未定、列为 P2 读取项：
- 驱动日志中是否有本批的 `supervisor_exit` 或 `supervisor_error` 行；
- BATCH_RECEIPT `serial.runs.WRITE.lines_tail` 与 `steps.shell_WRITE.last_line`；
- `shell_write.stderr`；
- 产物目录当前清单。

## 5. 驱动对 supervisor 输出行的记录方式

- **驱动日志去向**：`SD` 第 113–114 行 `log(**kw)` 把 `{'t_ns': …, **kw}` 以 JSON 行打印到 stdout。`detach`（第 1601–1617 行）在第 1606 行把子进程 stdout/stderr 定向到 `control / (tag + '.stdout.log')` 与 `.stderr.log`。`tag` 为 `'driver-%s-%s-%d' % (sub, argv[4], time.time_ns())`（第 1625 行），本次即 `driver-run-train-s02-batch-0002-1793324090620804401.stdout.log`（launch 记录 `logs`）。
- **`on_line`（第 412–415 行）**：

```python
        def on_line(row):
            seen['n'] += 1
            if row.get('kind') != 'heartbeat' or seen['n'] % 30 == 1:
                log(event='supervisor_line', batch_id=bcfg['batch_id'], role=role, row=row)
```

  - 写入驱动日志的行：每个非心跳行，以及计数 `n % 30 == 1` 时的心跳行。`n` 计全部行，包括 `worker_started`。按 10 s 心跳，约每 300 s 一行。
  - `on_line` 由 `DP` 第 122–123 行对每一行调用；非 JSON 行以 `{'raw': …[:2000]}` 记录（`DP` 第 117–120 行）。
- **shell stderr**：`SD` 第 418 行 `str(bdir / ('shell_%s.stderr' % role.lower()))`，即批次控制目录 `C/train-s02-batch-0003/run-1793324090858532204/shell_write.stderr`。`DP` 第 96 行以 `'xb'` 打开，承接 `systemd-run`、`unshare` 与监督器本身的 stderr。worker 的 stdout/stderr 另写到命名空间内 tmpfs 的 `/tmp/work/worker.stdout|.stderr`（`SV` 第 259–262 行），只经回执的 `worker_stdout`/`worker_stderr`（第 303 行 `tail()`）带出。
- **回执中保留的字段**：
  - `DP.launch_shell` 返回 `lines`（全部行）与 `stderr[-20000:]`（第 128–130 行）。
  - `SD` 第 422 行 `runs[role] = compact_run(run)`。`compact_run`（第 336–341 行）保留 `unit`、`command`、`returncode`、`outer`、`started_unix_ns`、`ended_unix_ns`、`killed_by_parent`、`role`、`plan_sha256`、`wall_seconds`、`receipt_path`，外加 `line_count`、`lines_head`（前 2 行）、`lines_tail`（后 3 行）、`stderr_tail`（末 4,000 字符）。
  - `runs` 经 `serial['runs']`（第 1303 行）写入 `receipt['serial']`（第 1382 行）。所以 `unit`、`command`、`outer`、`started/ended` 位于 BATCH_RECEIPT 的 **`serial.runs.WRITE`**，不在 `steps.shell_WRITE`。
  - `steps.shell_WRITE`（第 862–863 行）只有 `returncode`、`killed_by_parent`、`last_line`（全部行的最后一行）、`stderr_tail`（末 2,000 字符）与 `t_ns`。
- **最后一次心跳去哪里找**：
  - (i) 驱动日志中本批的 `supervisor_line` 行，按上面的抽样规则；
  - (ii) BATCH_RECEIPT `serial.runs.WRITE.lines_tail`（最后 3 行，不经抽样）与 `steps.shell_WRITE.last_line`。

源码已证。读到的实际行列为 P2 读取项。

## 6. WRITE worker 的组成与产物文件的写出顺序

- **worker 入口**：`DP.build_plan` 第 278 行 WRITE 用 `run_full_autobot_h5.py`。第 294 行 worker argv 为 `[python, '-B', '-I', code_dir/run_full_autobot_h5.py]`，`SD` 第 400 行追加 plan 路径。
- **计划字段**：第 277 行 `receipt_name` 为 `'supervisor_receipt.json'`。第 290 行 `checker_mode` 为 `'READ_ONLY_PRODUCTION'`，`checker_timeout_seconds` 为 `cfg['checker_timeout_seconds']`；本配置为 7200。v4.1 的 `shell` 段由 `SD` 第 344–348 行 `shell_section` 给出（`max_files` 16、`hash_limit_bytes` 256 MiB、`heartbeat_seconds` 10）。
- **检查器在 WRITE worker 内运行**：`RW` 第 285–289 行 `subprocess.run([sys.executable, '-B', str(checker), '--plan', …], …, timeout=int(plan['checker_timeout_seconds']), check=False)`。检查器是 WRITE worker 的子进程，与 worker 同在监督器的命名空间与 scope 内。
- **产物文件由谁、在哪个阶段写出**（按源码顺序）：

| 顺序 | 文件 | 写出者与行号 | 阶段 |
|---|---|---|---|
| 1 | `writer_identity.json` | `RW` 第 251–253 行 `quota.write_new` | `prepare()` 通过后第一写 |
| 2 | `full_sample.json` | `RW` 第 254 行 | 同上 |
| 3 | `identities.json` | `RW` 第 255 行 | 同上 |
| 4 | `0.h5` | `RW` 第 268–269 行调用 `W.native_write`（E 写入器 74afc0e0，`RW` 第 33 行 `WRITER_SHA`）→ `process_data_chunk(0)` → `BP` 第 116、119 行 `h5py.File(hdf5_path, 'w')` | 原生写入中 |
| 5 | `provenance.jsonl` | `BP` 第 117 行 `open(os.path.join(self.cache_path, 'provenance.jsonl'), 'x', …)  # CL61-PROVENANCE` | 原生写入中，与 `0.h5` 同一函数 |
| 6 | `native.log` | `RW` 第 270–272 行 `finally:` 中 `quota.write_new(output / 'native.log', log.getvalue().encode())`；内容为第 265–267 行重定向的原生写入 stdout/stderr | `native_write` 返回或抛出之后 |
| 7 | `file_list.pkl` | `RW` 第 274 行 | `native_write` 正常返回之后 |
| 8 | `checker_plan.json` | `RW` 第 282–284 行 | 检查器启动前 |
| 9 | `checker.stdout.json`、`checker.stderr` | `RW` 第 290–291 行 | 检查器结束后 |
| 10 | `gate_report.json` | `RW` 第 312–315 行 | worker 末尾，异常时也写 |
| 11 | `supervisor_receipt.json` | `SV` 第 318–322 行 | worker 退出、`kill_all`、`cgroup_final` 之后 |

关于第 4、5 行的定位：
- E 写入器不在 §1 绑定清单内。表中第 4 行的调用链只为定位，取自本机同 SHA 的副本 `task_D_batch6_index_gate_native_v0_4\package\E\run_dynamic_autobot_sample.py`（74afc0e0ab19a556c31a64ed2f104ad7385ad2f24884650aa6542d7e48779e9c）：
  - 第 413 行 `ds.cache_path = str(output)`；
  - 第 418–423 行把唯一允许的 `h5py.File(…, 'w')` 限定为 `output/0.h5`；
  - 第 427 行 `return ds.process_data_chunk(0)`。
- 因此 `provenance.jsonl` 与 `0.h5` 都写在产物目录，`BP` 第 88 行另一处 `file_list.pkl` 写出点不在此调用链上。

**与第 3 批目录清单的对照**：第 4 次轮询（11:37:15）清单有 7 个文件：`0.h5`、`file_list.pkl`、`full_sample.json`、`identities.json`、`native.log`、`provenance.jsonl`、`writer_identity.json`。表中第 8–11 行的文件观测时未见。本表只用于解释清单，不据此写「写入器已完成」，也不据此推断进程在何处停止。

源码已证：写出者与源码顺序。源码未定、列为 P2 读取项：当前目录的 `stat`、`native.log` 的头 20 行与尾 120 行、`writer_identity.json` 全文、`provenance.jsonl` 末 2 行。

## 7. 账本结算与 close_held

`SD` `ledger_settle` 在第 797–824 行。提示 v2 写「第 795–812 行」；按 4ef75682，`def ledger_settle` 在第 797 行，`hold`/`close_held` 在第 801–808 行，status 回读在第 816–824 行。

```python
        actual = tree_state(output)['actual_allocated_bytes'] if output.exists() else 0
        step('hold', result=client.hold(token=token, actual_written_bytes=actual, reason=receipt['failure'][:1000]))
        kwargs = {'token': token, 'expected_task_id': cfg['task_id'], 'expected_output_root': str(output)}
        if last['outer'] and last['outer'].get('start_ticks') is not None:
            kwargs.update(worker_pid=last['outer']['pid'], worker_start_ticks=last['outer']['start_ticks'])
        if output.exists():
            step('close_held', result=client.close_held(**kwargs))
            receipt['status'] = 'FAILED_HELD_CLOSED'
```

- `hold`：`actual_written_bytes` 取 `tree_state(output)['actual_allocated_bytes']`。`tree_state` 即 `C._tree_state`（`SD` 第 1328 行传入），属服务器常驻的 `cross_stage_ledger`。
- `close_held`：`worker_pid`、`worker_start_ticks` 取 `last['outer']`。本批即 WRITE 的 `run['outer']`：第 861 行 `last['outer'] = run['outer']`，异常发生在第 867 行，此前未启动 EXPECT。
- 第 816–819 行再调用一次 `client.status()`，把该 token 的 `state` 与 `actual_written_bytes` 记入 `receipt['ledger_state']` 与 `receipt['ledger_actual_written_bytes']`。第 824 行 `status_label`。
- `ledger_client.py`（b048aabe…）第 26–42、56–63 行：`hold`、`close_held`、`status` 都是同一 UNIX socket 的一行 JSON 请求（`{"op": …, **payload}`，`sort_keys=True`）。`status` 的请求字节为 `{"op": "status"}\n`，与 `poll_c2.py` 第 75 行相同。
- `worker_exit_proof`（mode `PID_START_IDENTITY_EXITED`）由账本服务端生成，针对的是 outer PID 身份。服务端 `cross_stage_ledger.py` 常驻服务器，不在本任务部署清单内，本地不证其判定细节。

源码已证：驱动侧的调用与参数来源。源码未定、列为 P2 读取项：
- BATCH_RECEIPT `steps.hold`、`steps.close_held` 全文，含 `residual` 的 `file_count`、`entry_count`、`logical_file_bytes`、`actual_allocated_bytes`、`tree_state_sha256` 与 `worker_exit_proof`；
- 账本 status 中三个 token 的行。

## 8. 验收条件表

由绑定源码逐项核出。「本批证据状态」只用三种措辞：已存在（指出文件与字段）、观测时未见、本任务未读、待 P2。本任务不调用 `accept_residual`，不写「可以验收」或「不可能验收」。

**正常提交路径**：`SD` `run_train_batch` 第 827–934 行，提交判据 `product_acceptance` 在第 488–500 行，`ok` 表达式在第 493–495 行。**验收路径**：`SD` `accept_residual` 第 1463–1600 行。

| # | 条件 | 来源行号 | 正常提交路径是否要求 | accept_residual 是否要求 | 本批证据状态 |
|---|---|---|---|---|---|
| 1 | WRITE 综合退出证明 `ok`（`DP.exit_proof` 四条件 + `receipt_plan_sha256_matches` + `swap_peak_zero`） | `SD` 864–867、429–452；`DP` 133–150 | 要求 | 不要求（验收不读 WRITE 的 shell 或证明） | 已产生，结果 false（驱动日志 `exit_proof` 11:16:55.437 `ok false`，运行报告 §3.2 / poll_004.json `driver_log.non_heartbeat_tail`） |
| 2 | WRITE supervisor 回执存在且 `plan_sha256` 相符 | `SD` 432–433 | 要求（经 #1） | 不要求 | 观测时未见（poll_004.json `products["train-s02-batch-0003-autobot-full"]` 无 `supervisor_receipt.json`） |
| 3 | WRITE 回执 `cgroup_final["memory.swap.peak"] == "0"` | `SD` 434 | 要求（经 #1） | 不要求 | 观测时未见（回执未见） |
| 4 | WRITE `returncode == 0`，或 `train_write_accept` 九项全部成立 | `SD` 869–874、456–474、483–485 | 要求 | 不要求 | 已存在：`returncode` -9（驱动日志 `shell_end`，poll_004.json）。`write_accept` 未执行：第 867 行在其前抛出 |
| 5 | EXPECT shell：退出证明 `ok` 且 `returncode == 0` | `SD` 875–885 | 要求 | 验收路径改为 ACCEPT_EXPECT（#14） | 观测时未见（本批未启动 EXPECT；驱动日志无 EXPECT `shell_start`） |
| 6 | `judge_expected` 结果 PASS：EXPECT_INVALID 各项 / MEMBERSHIP_MISMATCH / PENDING_REVIEW / ORDER_VIOLATION / S_NE_H / D_BLOCKED | `SD` 886–892、662–788；`VR` 152–203（membership、classify_d）、240 起（apply_rulings） | 要求 | 要求（对 ACCEPT_EXPECT 产出的 `accdir/expected_set.json`，第 1549–1551、1560–1561 行） | 观测时未见（本批无 `expected_set.json`；`verification_status` FAILED_BEFORE_JUDGEMENT） |
| 7 | VERIFY shell：退出证明 `ok`（含 `section_1_1_scope_ok`）且 `returncode == 0` | `SD` 893–904、436–449 | 要求 | 验收路径改为 ACCEPT_VERIFY（#16） | 观测时未见（未启动 VERIFY） |
| 8 | `product_checks`：文件数 ≤ 16、无非常规条目、单文件 ≤ 预留 | `DP` 238–268；`SD` 493 | 要求 | 不要求（`accept_residual` 不调用 `product_checks`） | 本任务未读、待 P2（P2 第 6 节 `stat`；第 4 次轮询为 7 个文件） |
| 9 | WRITE/VERIFY 回执 `write_no_oom_no_swap`、`verify_no_oom_no_swap`（`memory.events` 的 `oom`/`oom_kill` 为 0，`sampled.memory.swap.current_max == 0`，`memory.swap.current == "0"`） | `DP` 249–255、261；`SD` 494–495 | 要求 | 不要求 | 观测时未见（WRITE 回执未见；VERIFY 未启动） |
| 10 | `verify_receipt_status == 'WORKER_EXIT_0'`、`verification_status == 'PASS'` | `SD` 494–495 | 要求 | 验收要求 ACCEPT_VERIFY 报告 PASS 且 `version == 'v2.2'`（#16） | 观测时未见 |
| 11 | `write_pair`：WRITE 回执 `WORKER_EXIT_0` 且 `gate_report` PASS，或 `write_accepted` 且 FAILED + FAIL | `SD` 491–492 | 要求 | 不要求 | 观测时未见（回执与 `gate_report.json` 均未见） |
| 12 | EXPECT 回执 `WORKER_EXIT_0` 且 `receipt_clean`（无 OOM、无 swap、`memory.swap.peak == "0"`） | `SD` 497–499、325–333 | 要求 | 要求（ACCEPT_EXPECT 回执，第 1556、1562–1563 行） | 观测时未见 |
| 13 | 两次快照相等；`actual_allocated_bytes ≤ reservation`；`commit` RPC | `SD` 911–925 | 要求 | 不要求（验收不调用任何账本写接口，第 1453–1460 行 `StatusOnly`） | 观测时未见（未到该步） |
| 14 | 验收参数与配置一致：`cfg['acceptance']` 中有该 `batch_id`，`token`、`output_root`、`expected_tree_state_sha256` 相符；`sequence` 条目 `output_root` 与 `scene_manifest.sha256` 相符 | `SD` 1474–1479 | 不适用 | 要求 | 已存在（`CFG` 第 6 行起 `acceptance`：只有 train-s02-batch-0008 一项，token b7e7505a…） |
| 15 | 配置登记的 `close_receipt` 文件 SHA 相符 | `SD` 1492（`bound_bytes`） | 不适用 | 要求 | 已存在（同 #14；配置中无本批的 `close_receipt` 绑定） |
| 16 | (a) 产物目录存在且非符号链接 | `SD` 1496–1497 | 不适用 | 要求 | 本任务未读、待 P2（第 4 次轮询时存在） |
| 17 | (a) close_held 记录 `token` 相符且 `state == 'CLOSED_RESIDUAL'`；`files_modified_or_deleted is False`；`residual.tree_state_sha256` 等于期望值；当前 `tree_state` 等于 `residual` 各字段 | `SD` 1503–1510 | 不适用 | 要求 | 本任务未读、待 P2（BATCH_RECEIPT `steps.close_held`） |
| 18 | (b) 账本行 `state == 'CLOSED_RESIDUAL'`；`actual_written_bytes == close.committed_residual_bytes`；`task_id`、`output_root` 相符 | `SD` 1514–1523 | 不适用 | 要求 | 已存在（poll_004.json `result.ledger.run_tokens`：token 611e9a08… state CLOSED_RESIDUAL，actual_written_bytes 25,492,054,016）。`committed_residual_bytes`：本任务未读、待 P2 |
| 19 | (b) `close.worker_exit_proof.mode == 'PID_START_IDENTITY_EXITED'` | `SD` 1524–1525 | 不适用 | 要求 | 本任务未读、待 P2 |
| 20 | (b) 无进程引用产物目录 | `SD` 1517、1526–1527 | 要求（经 #1 第 4 条） | 要求 | 本任务未读、待 P2（第 7 节本账号进程引用扫描） |
| 21 | 裁定文件（可选 `--ruling`）`validate_ruling` 无问题 | `SD` 1530–1539；`VR` 210–227 | 不适用 | 仅在给出 `--ruling` 时要求 | 本任务未读、待 P2（本任务不涉及裁定） |
| 22 | (c) ACCEPT_EXPECT 读产物的 `checker_plan.json` | `ES` 第 171–172 行 `wplan = json.loads((product / 'checker_plan.json').read_text(…))['batches'][0]` | 正常路径的 EXPECT 也读（同一 worker） | 要求（worker 内读取） | 观测时未见（第 4 次轮询清单无 `checker_plan.json`） |
| 23 | (c) ACCEPT_VERIFY 读产物的 `file_list.pkl`、`provenance.jsonl` | `VF` 第 199–200 行 | 正常路径的 VERIFY 也读 | 要求（worker 内读取） | 已存在（poll_004.json 清单：`file_list.pkl` 18,037,402 B，`provenance.jsonl` 17,192,931 B；内容本任务未读） |
| 24 | (d) 验收 shell 前后产物身份不变，`tree_state` 等于期望值 | `SD` 1568–1571 | 不适用 | 要求 | 本任务未读、待 P2 |

**两条路径的差异**（照实列出，不作判断）：
- 正常提交路径要求、`accept_residual` 不要求的：#1–#4（WRITE 的退出证明、WRITE 回执及其 `plan_sha256`/`swap.peak`、WRITE 返回码或 `write_accept`）、#8、#9、#11、#13。
- `accept_residual` 要求、正常提交路径不适用的：#14–#19、#21、#24。
- 其中 #14、#15 依赖配置的 `acceptance` 条目。当前绑定配置 b8515647 只登记 train-s02-batch-0008。

源码已证：条件与行号。本批状态中「本任务未读、待 P2」的各项列为 P2 读取项。

## 9. 本地副本即部署代码

`cl83_driver_v4_1\PAYLOAD_MANIFEST_v4_1_DRAFT.json`（4e340c5c3054299192ab6f12d4dc059add9c1387ae8a56e6f38562283ca6ca79）的 `code_files` 共 11 项。本地副本 SHA-256 逐项全写比较，结果见下表。

| 文件 | 清单 `code_files` SHA-256 | 本地副本 SHA-256 | 相等 |
|---|---|---|---|
| serial_driver.py（`cl83_driver_v4_1\`） | 4ef75682df94664a36b240d25438eba19868f3da462b02ad60da1b2997d4fd70 | 4ef75682df94664a36b240d25438eba19868f3da462b02ad60da1b2997d4fd70 | 是 |
| d_parent.py | 1f6d777b9ee3aa4209fa339c72ee06cd87f7e4d3b70b94a34e184410fbe7dc03 | 1f6d777b9ee3aa4209fa339c72ee06cd87f7e4d3b70b94a34e184410fbe7dc03 | 是 |
| supervisor.py | 4c741ed77d90312e10b6d3931385c454e6e43a47d3aef5fbcd1109e042f1f97f | 4c741ed77d90312e10b6d3931385c454e6e43a47d3aef5fbcd1109e042f1f97f | 是 |
| run_full_autobot_h5.py | e7f999e01b81b05f3f9ed730a1b226de112078fe29493c7157bdab6b36f23e0f | e7f999e01b81b05f3f9ed730a1b226de112078fe29493c7157bdab6b36f23e0f | 是 |
| v4_rules.py | a3b31653b8baf6aecfeb82dc18ef8eba4b692b32aa49e958b5c68eba6f24b30b | a3b31653b8baf6aecfeb82dc18ef8eba4b692b32aa49e958b5c68eba6f24b30b | 是 |
| verify_full_h5.py | a379a0df8cab35e55349d0c0a9ea12d9e2db5384afd5122731984a881d4ee3dd | a379a0df8cab35e55349d0c0a9ea12d9e2db5384afd5122731984a881d4ee3dd | 是 |
| expected_set.py | 99d29000aa949bea1eeae9c390687d0066cce1cbe7fb19af2a8e2484a08f0568 | 99d29000aa949bea1eeae9c390687d0066cce1cbe7fb19af2a8e2484a08f0568 | 是 |
| ledger_client.py | b048aabe884bdafe7c627fd6a7977b5b8f7bd74296b0bc255b14cc11296b2805 | b048aabe884bdafe7c627fd6a7977b5b8f7bd74296b0bc255b14cc11296b2805 | 是 |
| shared_budget.py | 69d650f2bc327bb638a092f662dfe29052483f15addf8ccb8d01ba40d3d973b4 | 69d650f2bc327bb638a092f662dfe29052483f15addf8ccb8d01ba40d3d973b4 | 是 |
| base_dataset_provenance.py | 8eb457b6c74432e0a992d125aae9375d0746180d1aaba9bca5834ae65d3427b6 | 8eb457b6c74432e0a992d125aae9375d0746180d1aaba9bca5834ae65d3427b6 | 是 |
| dev_filter_confirm.py | c2751410426a99b5e2aec662c993fe33d1d4b9b117ccf32d4ead0cde76608dc0 | c2751410426a99b5e2aec662c993fe33d1d4b9b117ccf32d4ead0cde76608dc0 | 是 |

除 `serial_driver.py` 外，其余 10 个文件位于 `cl76_supplement_6_7\deploy\task_CL76_supplement_v1\`。11 项全部相等，本地副本即部署代码（按清单登记）。服务器上实际文件的 SHA 不在本任务读取范围内（§3.2 未列）。

源码已证（本地比较）。

---

## 附：提示 v2 行号与绑定源码实际行号的差异（照实登记，未改原提示）

| 提示 v2 所写 | 绑定源码实际 |
|---|---|
| `SV` 信号处理「第 223–224 行」 | 第 234–235 行（第 223–224 行为 `def main` 与 `started = …`） |
| `SD` `ledger_settle`「第 795–812 行」 | 第 797–824 行 |
| `SD` `compact_run`「第 338 行起」 | `def` 在第 336 行，`keep` 在第 338 行 |
| `SD` `receipt_clean`「第 326–333 行」 | `def` 在第 325 行，主体为第 326–333 行 |
