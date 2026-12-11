# CL579d：N（r2c）启动裁定，第 2 版（按 22:16 起的新规则重写）
Tier 2 - if this is wrong we lose 241 time and a new N package (no truth is involved in N); recovered by the driver's own stop records and a new ruling.
Action: launch p14_native_driver.py
写于 2026-11-23 22:30（UTC+08:00），审查方 CL286 会话；规则版本：research-core 与 v4 核对纪律（cl635 发布）。

输入：第 2 节所列文件。写入：本机包内的批准文件与记录目录；241 上本任务的远端根。下游：真值阶段放行前的门（N 的结果作为演练记录计入）。花费：不读真值；241 上本任务进程会运行十几到几十小时。

**收件：** 交付了 `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\REPORT_CL286_CL579A_N_R2C_FOR_REVIEW.md` 的 Codex 会话（CL286 执行方）[C01]。别的会话收到本文件：不执行，回复用户即可。

**取代：** `D:\Codex\2026-10-23\task-5\cl579c_cl286_n_launch_ruling\LAUNCH_CL286_N_R2C.md` [C02]。那份写于新规则之前，没有送到 CL286 执行方，作废。改动有三处：附 v4 核对纪律；完成记录的位置改正（见第 6 节，原写法少了一层 `invocation_*` 目录）；增加第 3 节步骤 1 的服务器只读核对，用来防止在 CL308 收尾前误启动。

## 0 发送条件

用户发送本文件，即批准用 r2c 包启动 N 一次。用户在下面三件事都成立后才发送：
1. CL308 第二波的封存与验收已经结束；
2. CL490 与 CL298/CL436 两个会话已确认：从生成批准文件到 N 结束，不向正式访问日志追加；
3. 用户的电脑在运行期间开机、联网。

`--cl308-window-released` 依据第 1 条打开。第 1 条另由第 3 节步骤 1 在 241 上只读核对 [C14]。本文件不授权任何删除。

## 1 用途

N 是噪声对照真值阶段的全规模合成演练：真实顺序、生产代码路径、合成教师，不读真值。它要证明：真值阶段（15 个角色、6 个父进程 CL168 事务、C1 断点续跑、两个反例、逐切片比较）能一次跑通，不白用真值访问次数。

## 2 依据（第 0 步用脚本核对，不符即停）

- 本文件旁的 CLAIMS 收据：要存在，最后一行是 `RESULT: PASS`，其中记录的摘要等于你收到的本文件的摘要。
- 交付清单 `SHA256SUMS_CL286_CL579A_N_R2C.txt` [C03]，全部行要核对通过。
- 将运行的两个脚本：`approve_n_r2.py` [C04]、`p14_native_driver.py` [C05]。
- 正式访问日志的摘要与最后编号由批准脚本自己核对 [C06][C07]，你不必另写检查。
- 审查方的验收记录与走查（只读）[C08][C09][C10][C11]。
- 核对纪律 v4：`D:\Codex\2026-10-23\task-5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md` [C12]，第 9 节附其 `---` 以下全文。

**第 0 步还要做的：** 对本文件里审查方的每条理由，指出与之矛盾的文件或观察到的状态。只有能给出具体文件或原始输出的矛盾才停下。

## 3 步骤

`PY` = `C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe`；`PKG` = `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision09_cl579a_n_r2c`。

**步骤 1：只读核对。**
- 本机：`PKG\n_resume_records_cl579a` 不存在，`PKG\APPROVAL_N_R2C_01.json` 不存在 [C13][C22]；D 盘可用空间不少于 80 GB [C15]。
- 241（只读，第一条命令是 `nvidia-smi`）：
  - 用户 thsxw 下没有命令行含 `cl308` 的进程 [C14]；
  - 远端根 `/home/thsxw/cl131/cl286_noise_controls_execution/cl579a_p14_n_r2c_01` 不存在 [C16]。
- 任何一项不符：停下报告。

**步骤 2：生成批准文件，只运行一次。**
```
PY -B PKG\approve_n_r2.py --ruling <本文件在你电脑上的完整路径> --ruling-sha <本文件的 64 位 SHA-256，用脚本读> --hours 6 --cl308-window-released --output PKG\APPROVAL_N_R2C_01.json
```
`--hours 6` 只限制上传、准备启动、首次启动这三个动作的开始时间 [C17]。准备约需 1 小时（推算），所以 6 小时有余量。此后的接续不受这个时间窗限制。

**步骤 3：运行驱动，在前台运行到结束或停下。**
```
PY -B PKG\p14_native_driver.py --approval PKG\APPROVAL_N_R2C_01.json
```

## 4 电脑重启或会话断开后

用户重新开机、连上 VPN 后，运行：
```
PY -B PKG\p14_native_driver.py --approval PKG\APPROVAL_N_R2C_01.json --resume
```
- 批准文件用原来那份，不要新生成。
- 首次启动之前 6 小时窗已过：驱动会停下，你停下报告。
- 远端每个角色之后最多等 24 小时应答；停摆超过 24 小时，接续时驱动会停下，你停下报告。

## 5 停下

除 v4 的 A 类之外，下列情形也停下报告，不重试、不改任何文件：
- 驱动抛出异常；
- 写出 `STOP_*.json` 或 `incomplete_records_*.json`；
- 批准脚本报任何不符。

禁止：
- 重复上传、准备、首次启动、续跑或反例（驱动会拒绝，不要绕过）；
- 改动包内任何文件或 `n_resume_records_cl579a`；
- 手工写 241；
- 写正式访问日志；
- 动别人的进程；
- 使用 sudo。

## 6 性质与验收计划

在步骤 2 之前，写一份验收计划（v4 C 节的格式），记下它的摘要，再运行步骤 2；不另起一轮。计划逐条对应下列性质。每行写明：执行这条检查的驱动或比较脚本断言的位置（文件与行）、它守护的约束，以及这条性质不成立时这条断言为什么一定失败。

- P1 第 1 代在 C1 处以 `ack_timeout` 结束，回执依次为 A1、A2、A3、B1、C1，且 C1 无应答 [C18]。守护：断点续跑真的经过了续跑分支。
- P2 第 2 代以 `completed` 结束；每次控制端返回后的观察值都等于期望值 [C19]。守护：续跑用同一个运行号走完全部角色。
- P3 两个反例都零应答，各只执行一次。守护：真值阶段的两条拒绝路径确实会拒绝。
- P4 比较以 `RAW_EXPECTATIONS.json` 的每种子计数完成 [C20]。守护：15 个角色的输出逐切片可比。
- P5 运行结束时正式访问日志的摘要与最后编号未变。守护：N 不占用真值访问记录。
- P6 241 上真实 H5 的打开次数为零（以守卫的拒绝记录为据）。守护：不读真值。

完成的标志是 `PKG\n_resume_records_cl579a\invocation_*\NATIVE_RESULT.json` 已写出。重启后会有新的 `invocation_*` 目录，以写出该文件的那个为准。

交付一份报告，内容：
1. 验收计划及其摘要的记录时间；
2. 每条性质的观察证据；
3. 阶段记录的时间线；
4. 全部 `decision_*.json` 与 `controller_post_*.json` 的列表；
5. `NATIVE_RESULT.json` 全文；
6. 前提文件节；
7. 破坏性命令扫描；
8. SHA256SUMS。

交付后停下。

## 7 工程授权

本机启动方式、日志位置这类小问题，在第 5 节约束内按 v4 E 节自行处理，事后记录；凡是会写 241 的，都不在授权内。允许使用子代理，但子代理的结论要经保存的脚本重新推出，交付要附上子代理工具调用的范围记录，子代理同样受 v4 D 节约束。

## 8 时长

PLAN 的规划值是 14–24 小时，且不含约 133 GB 输入的摘要计算、U32 生成与原始比较 [C21]，实际会更长。

## 9 核对纪律 v4

附 `D:\Codex\2026-10-23\task-5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md` 中 `---` 以下全文（见第 2 节）。

```claims
C01 | sha | T5\cl286_noise_controls_execution\REPORT_CL286_CL579A_N_R2C_FOR_REVIEW.md | bc616fa1bb66e2d0a8f9a5cf3b8c10070fb014f803d860f708db364138a56e63
C02 | sha | T5\cl579c_cl286_n_launch_ruling\LAUNCH_CL286_N_R2C.md | 8aed02828ad377f9c6186971ba50567690210d39f3f278864430e574815aae58
C03 | sha | T5\cl286_noise_controls_execution\SHA256SUMS_CL286_CL579A_N_R2C.txt | 4c3f0b20c926ee7e1ef642b60434f3b327fbfe99c8c2d3b53ac2364a3b337c97
C04 | exec | T5\cl286_noise_controls_execution\amendment04_revision09_cl579a_n_r2c\approve_n_r2.py | a34b89641972fd433f7f9940edc792db03160431a3e9de716a6979ba7c183fbb
C05 | exec | T5\cl286_noise_controls_execution\amendment04_revision09_cl579a_n_r2c\p14_native_driver.py | 08fb068c79d4982536f3a168e3b65273ed27a3651119ac055700d99a25646cb9
C06 | line | T5\cl286_noise_controls_execution\amendment04_revision09_cl579a_n_r2c\approve_n_r2.py | 16 | contains "check('formal journal SHA'"
C07 | line | T5\cl286_noise_controls_execution\amendment04_revision09_cl579a_n_r2c\approve_n_r2.py | 18 | contains "check('formal last number'"
C08 | sha | T5\cl577_cl286_n_prelaunch\GATE_CL286_N_R2C_20261123.md | a524c6dbe3dc19e0bfecb828e26080c3d323b848daeea47f9d3d75ffdb0c4fe4
C09 | sha | T5\cl577_cl286_n_prelaunch\WALK_CL286_N_20261123.md | aae02cec87cf3d8ae41a114ba2bbd4e58bd3db9668a6264ef1b95cc04e9b1839
C10 | sha | T5\cl577_cl286_n_prelaunch\EVIDENCE_CL286_N_20261123.md | 697634956530c6b7b97806e46b598ee6ade92f2b041908f08e543a877c5f74b0
C11 | sha | T5\cl577_cl286_n_prelaunch\WALK_EVIDENCE_CL286_N_R2C_DELTA_20261123.md | 60831ee12ee1feac583cda9a4164bec8c5e00f3e53a6cd115342430fee10620b
C12 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C13 | count | T5\cl286_noise_controls_execution\amendment04_revision09_cl579a_n_r2c\n_resume_records_cl579a* | 0
C14 | server | no process of user thsxw on 241 has cl308 in its command line | executor verifies in step 1
C15 | line | T5\cl286_noise_controls_execution\amendment04_revision09_cl579a_n_r2c\p14_native_driver.py | 21 | contains "free>=80000000000"
C16 | server | remote root /home/thsxw/cl131/cl286_noise_controls_execution/cl579a_p14_n_r2c_01 does not exist on 241 | executor verifies in step 1
C17 | line | T5\cl286_noise_controls_execution\amendment04_revision09_cl579a_n_r2c\p14_native_driver.py | 212 | contains "starting=action in ('upload','prepare_launch','first_launch')"
C18 | line | T5\cl286_noise_controls_execution\amendment04_revision09_cl579a_n_r2c\p14_native_driver.py | 142 | contains "==['A1','A2','A3','B1','C1'] and snap['receipts'][-1]['ack'] is None"
C19 | line | T5\cl286_noise_controls_execution\amendment04_revision09_cl579a_n_r2c\p14_native_driver.py | 128 | contains "if observed!=expected:raise StopResume"
C20 | sha | T5\cl286_noise_controls_execution\amendment04_revision09_cl579a_n_r2c\n_payload\RAW_EXPECTATIONS.json | 72a45d06981c7e5ae321e7b20e3d957225c6395c931dfe6c6dad4be6743402be
C21 | line | T5\cl286_noise_controls_execution\amendment04_revision09_cl579a_n_r2c\n_payload\PLAN.json | 38 | contains "input hashing about 133 GB"
C22 | count | T5\cl286_noise_controls_execution\amendment04_revision09_cl579a_n_r2c\APPROVAL_N_R2C_01.json | 0
```
