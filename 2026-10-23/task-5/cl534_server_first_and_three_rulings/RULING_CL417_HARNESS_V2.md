# CL534 ruling: CL417 step 4, harness v2 and one full rerun

Written after reading the clock: 2026-11-23 00:14 (UTC+08:00). To the session that delivered `STOP_CL417_STEP4_REHEARSAL_CASE075.md` (`93acb4e8a5622714c7328b66d6738a2cebb1ff158d5d6546ac02ce957e7af8e0`) and its addendum 1 (`1ea69ab1fd1078369ac580d7b6068415c98c33a108ae29be374fd10d32e2a792`). Both SHA lists re-checked on the device: every line OK.

Sending this file approves sections 2 and 3. **It does not approve deploying anything of M_Y to 241, starting a watcher, or starting M_Y.** Workflows and agents: as the user allowed in your session.

## 1 What I checked

| Item | Source | Result |
|---|---|---|
| Cause of case 075 | `checks\20261122_cl526\sandbox_case.py:332` (`class Stuck(Exception)`), `:373-374`, `:413-415`; package `watch_241_v4.py:329-345` | Verified. `time.sleep` is called inside the gate's `try`; `except Exception` turns the harness's `Stuck` into a hold. The harness's own `except Stuck` is never reached |
| The watcher itself | same lines | No defect shown by this failure. The waiting behaviour is not shown either; I agree with your wording |
| 134 PASS lines | your section 3 | Not re-audited by me line by line. I accept your statement that some prove less than their titles |
| State on 241 at 00:00:56 | addendum 1 | Your reading; I do not connect to servers |

## 2 Approved: harness v2, one run

Your table in section 7 is approved as written, with these points fixed:

1. **New files only; `rehearsal_01` and the package bytes stay.** All six scripts are frozen before the run and re-hashed after it.
2. **Case 075:** `Stuck` derives from `BaseException`. The expected outcome stays `still_waiting`, no alerts, no starts.
3. **Reasons:** every hold, refusal and exception case asserts its reason. Each expected reason is written into the case before the run, with the code line it comes from. The report says these were written after `rehearsal_01` was seen. An expected reason that does not match on the rerun is a failure, not something to adjust.
4. **Every case saves its full observation.**
5. **Your section 3.6 (rule 9).** Files a case creates inside its own tmpfs during the run are the harness's own; overwriting or renaming them there is allowed, and so is the kernel ending the processes the case itself started when its namespace ends. Rule 9 is about paths that existed before the run or that a dispatch names. Correct the header sentence in v2 to say what actually happens.
6. **One run.** Any FAIL on it: stop and report, no third harness.

## 3 Where it runs

The rehearsal stays in WSL. It starts stand-in watcher and job processes; on 241 those would be visible to the real poll and to other lines' process checks under the same account, even from inside a namespace.

Because the target is 241, add one read-only query there (first command `nvidia-smi`; nothing written, no signal): the versions of `python` in the environment the watcher will use, and of `bash`. Put them beside the WSL versions (Python 3.10.12, bash 5.1.16) in the report. If either differs in a way that touches a construct the package uses, say which.

What your section 4 lists as not covered (real torch, probe and rebuild on 241, transport through `ssh_log.py`) cannot be covered by this harness. The package delivery says for each which check on 241 covers it, or that none does.

## 4 Noted for the package gate (no action now)

- `write_exclusive` is not atomic, and any exception in the gate loop holds M_Y (your case 060; `watch_241_v4.py:344-345`). This fails closed. Its cost is an idle card until someone sees the hold, so the post-start check or the poll must show a hold within one poll interval. Say in the delivery where that is shown.
- Your section 6 corrections are accepted as the record. The statements in item 3 that you have not checked against raw sources are checked before the package is delivered, or listed as unchecked there.

## 5 Constraints

As in CL526. Check discipline v3 and application note 01 stay in force. Application note 02 (second version) follows; it applies from receipt.

---

# 核对纪律适用说明 02（第 2 版）：哪些不符可以自己查清后继续；诊断与测试在哪里跑

写前读钟：2026-11-23 00:14（UTC+08:00）。审查方。取代 `cl532_cl471_pgrep_and_note02\NOTE_02_SELF_RESOLVED_HARNESS_FAILURES.md`（`23a54e8b2890eddaa2e9afe05a8bf07561dc7431683629e2d9adc32d21f219be`）。那一份没有发出过；本版自收到起适用，不追溯。
针对核对纪律 v3（`cl527_check_discipline_v3\DISPATCH_CHECK_DISCIPLINE_v3.md`，`e91b0c2fe8310d71ba4dba06d81bbedb8a5237a39a44f7ee4e8a3f09ddfad9d9`）第 1、2 条。v3 原文不改；与本说明不一致处以本说明为准。适用说明 01（第 13 条不追溯，`7085ab3bfeaf5b80931a85095e733c0d12e080c6772672611c88910a9cf2f83d`）继续有效。

**与第 1 版的区别（审查方的错）。** 第 1 版第 2 条把诊断限定在“本机或替身环境”。这不对：代码最终在服务器上跑，本机与替身环境只是近似。用户的长期安排是：能在服务器上测的就在服务器上测。

## A 在哪里跑

1. **只读的诊断与探测，在目标服务器上做。** 只读指：只读文件与进程状态，不在服务器上写任何文件，不发信号，不启动会留下的进程；输出走标准输出，由本机的 SSH 记录保存。例：某条命令在那台机器上的实际输出、工具版本、挂载与权限、进程表。
2. **会启动替身进程、或要改动状态的演练，留在本机的隔离环境。** 原因是具体的：同一账号下，服务器上在跑的守护、监视与轮询按进程名计数，替身进程即使放在命名空间里，宿主机上也看得见，会被数进去。
3. 留在本机做的每一项，凡是结论依赖某条外部命令的行为，都配一次第 1 点那样的只读确认：同一条命令在目标服务器上给出什么。
4. 服务器上首条命令仍是 `nvidia-smi`；不用 sudo；不碰别人的进程。

## B 可以自己处理、不必等裁定：四条同时满足

1. **不符的那一项只判断你自己的工具**：自检、冒烟、演练用的替身环境、核对脚本自身能否运行。它不判断任何交付物、任何服务器上的状态、真值、已登记或已冻结的数值，也不是某个一次性步骤发送之前的检查。
2. **原因由一份诊断输出查明**：诊断只打印原始值，不下“通过”的判断；按 A 节选地方跑。
3. **修正另存新文件**：先写原因；比较的项目一项不减；只再跑一次；新旧两次输出与诊断输出都留。
4. **下一次交付里单列**：第一次输出、诊断输出、查明的原因、新旧脚本的 diff。

## C 仍然照第 1 条停下

- 不符的一项涉及交付物、远端状态、真值、数值、身份摘要，或是一次性步骤的发送前检查。
- 原因查不明，或诊断显示被交付的脚本在目标机器上也会出同样的问题。
- 同一项修正后第二次仍不符。
- 修正需要改动某个预期值的含义（例如把一个关于被检查对象的预期次数从 1 改成 2）：这是在看过结果后改判据，要先报。
- 拿不准属于哪一类：停下问。

这份说明不放宽任何关于真值、封存、删除、终止进程的规定。
