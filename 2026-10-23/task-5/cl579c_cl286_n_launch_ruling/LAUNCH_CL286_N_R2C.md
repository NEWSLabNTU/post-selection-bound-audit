# CL579c：N（r2c）启动裁定

写于 2026-11-23 18:45（UTC+08:00），写前读过钟。

**收件：** 交付了 `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\REPORT_CL286_CL579A_N_R2C_FOR_REVIEW.md`（`bc616fa1bb66e2d0a8f9a5cf3b8c10070fb014f803d860f708db364138a56e63`）的会话。

## 0 发送条件

用户发送本文件，即批准用 r2c 包启动 N 一次。用户在下面三件事都成立后才发送：

1. CL308 第二波封存与验收已经结束；
2. CL490 会话、CL298/CL436 会话都已确认：从生成批准文件起，到 N 结束为止，不向正式访问日志追加；
3. 用户的电脑在运行期间开机、联网（时段用户已同意）。

所以你收到本文件，就表示这三件事都已成立；`--cl308-window-released` 就是按第 1 条打开的。本文件不授权任何删除。

## 1 用途

N 是噪声对照真值阶段的全规模合成演练：真实顺序、生产代码路径、合成教师，不读真值。它要证明：真正的真值阶段（15 个角色、6 个父进程 CL168 事务、C1 断点续跑、两个反例、逐切片比较）能一次跑通，不会白白用掉真值访问次数。

## 2 依据（开始前用脚本核对，不符就停）

- 交付清单：`D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\SHA256SUMS_CL286_CL579A_N_R2C.txt`（`4c3f0b20c926ee7e1ef642b60434f3b327fbfe99c8c2d3b53ac2364a3b337c97`），全部行要核对通过；
- `approve_n_r2.py`：`a34b89641972fd433f7f9940edc792db03160431a3e9de716a6979ba7c183fbb`；
- `p14_native_driver.py`：`08fb068c79d4982536f3a168e3b65273ed27a3651119ac055700d99a25646cb9`；
- 正式访问日志 `D:\Codex\2026-10-23\task-5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md`：`017709bb8eeb824d884bfc4244caca73f90ea9ab0dc7316155e5c5e18eeca416`，最后编号 46。批准脚本会自己核对这两项（`approve_n_r2.py:16–18`），你不用另写检查；
- 审查方的验收记录与走查（只读）：
  - `D:\Codex\2026-10-23\task-5\cl577_cl286_n_prelaunch\GATE_CL286_N_R2C_20261123.md`（`a524c6dbe3dc19e0bfecb828e26080c3d323b848daeea47f9d3d75ffdb0c4fe4`）
  - `D:\Codex\2026-10-23\task-5\cl577_cl286_n_prelaunch\WALK_CL286_N_20261123.md`（`aae02cec87cf3d8ae41a114ba2bbd4e58bd3db9668a6264ef1b95cc04e9b1839`）
  - `D:\Codex\2026-10-23\task-5\cl577_cl286_n_prelaunch\EVIDENCE_CL286_N_20261123.md`（`697634956530c6b7b97806e46b598ee6ade92f2b041908f08e543a877c5f74b0`）
  - `D:\Codex\2026-10-23\task-5\cl577_cl286_n_prelaunch\WALK_EVIDENCE_CL286_N_R2C_DELTA_20261123.md`（`60831ee12ee1feac583cda9a4164bec8c5e00f3e53a6cd115342430fee10620b`）

## 3 只做这三步

以下 `PY` 指 `C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe`，`PKG` 指 `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision09_cl579a_n_r2c`。

**第 1 步：核对。** 按第 2 节核对。另外确认 `PKG\n_resume_records_cl579a` 不存在（18:45 时不存在），D 盘可用空间不少于 80 GB（18:44 时为 119,629,877,248 字节）。

**第 2 步：生成批准文件，只运行一次。**

```
PY -B PKG\approve_n_r2.py --ruling D:\Codex\2026-10-23\task-5\cl579c_cl286_n_launch_ruling\LAUNCH_CL286_N_R2C.md --ruling-sha <本文件的 64 位 SHA-256，用脚本读> --hours 6 --cl308-window-released --output PKG\APPROVAL_N_R2C_01.json
```

`--hours 6` 只限制三个动作必须在这段时间里开始：上传、准备启动、首次启动（`p14_native_driver.py:212`）。准备约需 1 小时（推算），所以 6 小时有余量。此后的接续不受这个时间窗限制。

**第 3 步：运行驱动。**

```
PY -B PKG\p14_native_driver.py --approval PKG\APPROVAL_N_R2C_01.json
```

在前台运行到结束，或运行到停下。

## 4 电脑重启或会话断开后

用户重新开机、连上 VPN 后，执行：

```
PY -B PKG\p14_native_driver.py --approval PKG\APPROVAL_N_R2C_01.json --resume
```

批准文件用原来那份，不要新生成。注意两种情况：

- 如果停摆时还没完成首次启动、而 6 小时窗已经过去，驱动会停下。这时不要重新生成批准文件，停下并报告。
- 远端每个角色之后最多等 24 小时应答。停摆超过 24 小时，接续时驱动会停下，也是停下并报告。

## 5 停下的条件（停下后不重试，不改任何文件，报告给审查方）

- 驱动抛出任何异常，或写出 `STOP_*.json`、`incomplete_records_*.json`；
- 第 2 节任何核对不符；
- 批准脚本报任何不符（包括正式日志的摘要或最后编号变了）；
- 不明白时，停下来问，不要猜。

禁止的做法：
- 重复上传、重复准备、重复首次启动、重复续跑、重复反例（驱动本身会拒绝；不要绕过它）；
- 修改包里的任何文件，或修改 `n_resume_records_cl579a`；
- 手工 SSH 到 241 做任何写操作；
- 向正式访问日志写入；
- 动别的用户的进程；使用 sudo。

## 6 完成后交付

运行完成的标志是 `PKG\n_resume_records_cl579a\NATIVE_RESULT.json` 已写出。交付一份报告，内容如下：

1. 时间线：每个阶段记录的序号、事件名、时间；
2. 每一个 `decision_*.json` 与 `controller_post_*.json` 的列表（期望值与观察值）；
3. `NATIVE_RESULT.json` 全文；
4. 运行结束时正式访问日志的摘要；
5. 241 上 `P14_DENIED` 的计数，取自驱动取回的输出；
6. 工具调用的范围记录与破坏性命令扫描；
7. 交付清单（SHA256SUMS）。

完成的判据就是驱动和比较脚本自己的断言，以及 `RAW_EXPECTATIONS.json`（`72a45d06981c7e5ae321e7b20e3d957225c6395c931dfe6c6dad4be6743402be`）。不要另加判据，也不要另跑检查。交付后停下。

## 7 工程授权与子代理

- 本机启动方式、日志落盘位置这一类小问题，可以在第 5 节的约束内自行处理，事后记录。凡是会写 241 的，都不在授权内。
- 允许使用子代理。子代理的结论进入交付前，要用保存的脚本重新推出；交付要附上子代理工具调用的范围记录；子代理同样受第 13 条和服务器安全约束。

## 8 检查纪律

附上 v3 第 12 行到文末的全部规则，以及三份适用说明：

- `D:\Codex\2026-10-23\task-5\cl527_check_discipline_v3\DISPATCH_CHECK_DISCIPLINE_v3.md`（`e91b0c2fe8310d71ba4dba06d81bbedb8a5237a39a44f7ee4e8a3f09ddfad9d9`）
- `D:\Codex\2026-10-23\task-5\cl530_rule13_application\NOTE_RULE13_APPLICATION.md`（`7085ab3bfeaf5b80931a85095e733c0d12e080c6772672611c88910a9cf2f83d`）
- `D:\Codex\2026-10-23\task-5\cl534_server_first_and_three_rulings\NOTE_02_r2_SELF_RESOLVED_AND_WHERE_TO_RUN.md`（`60a5cb6e65fa358902889cb0ec8019656a3e90bde565a94dc0e6de9b8329a185`）
- `D:\Codex\2026-10-23\task-5\cl536_rulings_0025\NOTE_02_r2_SUPPLEMENT_01.md`（`d048f2c0da4b1babec74b460c0bc6982bee3a3afdbaddb6a365584d6fb7346e1`）
