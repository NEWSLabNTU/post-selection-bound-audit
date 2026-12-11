# CL v0.98 WK 本地开发：进度记录（2026-11-03 约 11:00，未完成，未交付）

依据核对过：提示 54da938b…、裁定 f14209a9…，SHA 都一致。没有连接服务器，rev9 字节没改。

## 已完成

- **A（T8 读回）：** `make_rb_inputs.py` → `RB_INPUTS.json`（4d9c2a3f…）、`remote_rb_start.py`、`job_rb.py`、`run_rb.py`、`run_rb_status.py`；`t8_readback.py` 直接取 T8 原字节（2545b22f…）。
- **B（workers 短测）：** `make_wk_window.py` → `wk_window_indices.json`（7eeabda0…）、`wk_cpu.py`、`job_wk.py`、`remote_wk_start.py`、`run_wk.py`、`run_wk_status.py`、`set_stdin_sha.py`。
- **测试：**

  | 测试 | 环境 | 结果 |
  |---|---|---|
  | `tests/test_remote_wk.py` | WSL | 130/130 通过 |
  | `tests/test_remote_rb.py` | WSL | 46/46 通过，在下面的修正之前 |
  | `tests/test_run_wk.py` | Windows | 216/216 通过 |
  | `tests/test_wk_entry.py` | Windows，真实入口 | TheLeaves、TheVerificationRuns、TheReadBack、TheWindowSegment、TheCpuConsumer 的 digest 均通过 |

- **文档：** `DIFF_WK_from_T7_T8.diff`（修正前生成，需重生成）、`READ_WRITE_LIST_WK.md`、`READ_WRITE_LIST_RB.md`、`WK_EXECUTION_REQUEST_DRAFT.md`（B）。

## 真实入口测试发现并已修正

`job_rb.py` 原来要求 checkpoint 的 `epoch == 1`，但 Lightning 的这个字段从 0 计。现在改为检查 `cl89_meta.epoch_completed == 1`、`at_epoch_boundary`、`global_step`。修正之后：

- WSL 的 A 测试和变异测试要重跑；
- **A 的启动 stdin SHA 已变，需要重跑 `set_stdin_sha.py`**（旧值 908f1596… 作废）。

## 未完成

1. **两个 worker 的 Windows 记录：** `TheCpuConsumer.test_two_workers…` 在 Windows 上用 spawn 启动 worker，第一次运行卡到 600 s 超时。已改为 300 s 后结束本测试自己的进程树并记录；正在后台重跑，结果写 `test_results/wk_cpu_two_workers_windows.json`。
2. **变异测试：**
   - WSL 的 `mutation_check_wk.py` 在后台运行，可能被关机打断，要整体重跑；
   - Windows 的 `mutation_local_wk.py` 还没跑。
3. **重跑：** 全部测试、`set_stdin_sha.py`；重新生成 `DIFF_WK_from_T7_T8.diff`。
4. **还要写：**
   - `RB_EXECUTION_REQUEST_DRAFT.md`（A 的申请）；
   - `FINAL_SHA_WK.txt`（完整 SHA 清单）；
   - `REPORT_WK.md`（测试与变异测试结果、与提示的不同点；B 申请第 7 节已列）。
5. **B 申请第 1 节的 stdin SHA，** 在全部重跑后要再核一遍。

## 状态

两个申请都未批准，没有 SSH。

## 补记（关机前最后一项结果）

两个 worker 的 Windows 重跑已结束，测试记为跳过，原因已查明：Windows 用 spawn 启动 worker，worker 在反序列化数据集时会正常导入 `unitraj.datasets`。这会执行入口的路由刻意不执行的 `__init__.py`，而桩里没有 `MTR_dataset`，于是 `ModuleNotFoundError`。这是本机 spawn 方式的结果。服务器是 Linux、Python 3.10，默认用 fork，不会重新导入；但服务器上 workers > 0 的路径本机没有验证过，要写进报告和 B 申请的第 7 节。

## 续做（同日）

已全部完成并交付，见 `REPORT_WK.md`。A 的启动 stdin 改为 e9a83ca0…，B 不变。
