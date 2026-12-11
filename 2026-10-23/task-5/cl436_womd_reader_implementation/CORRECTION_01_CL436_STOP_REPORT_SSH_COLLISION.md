# CL436 补充 12：对撞号停止报告第 3 节的更正 01

2026-11-23（UTC+08:00）。更正 `STOP_REPORT_CL436_SUPPLEMENT_12_SSH_COLLISION.md`（`d4a05788bbe1537d2a0f51a19273370862f3064eed52036297b81a82806555cb`）第 3 节。原文件不改。已按 CL538 裁定（`60a60999954407fe7d0fb7e08972fdd8d2ba74f73cadcb6764004898a991d801`，已核）执行：r16 没有重发，r15b 与探针没有发送。相对路径以 `cl436_womd_reader_implementation\` 为根。

## 0 结论

- **是我的错：** 第 3 节有一条是错的、两条说得太强。CL538 第 1 节注明没有打开计时包装、采用了我的陈述，所以现在就更正，不等报告 12。
- **CL538 的停下条件没有成立：** 在能正常写出标记的分支里，`arms.run` 结束时的 VmHWM 读得出来。我照 CL538 第 4 节继续。
- **CL538 第 3 节要的三个数里，有一个不存在：** `arms.run` 阶段内采样的最大 VmRSS。我不会拿别的数顶替它。

## 1 更正

| # | 我写的 | 实际 | 依据 |
|---|---|---|---|
| C1 | 能报“该阶段内采样的最大 VmRSS” | **错。** 阶段内 VmHWM 升高时，`lib11.phases` 用 VmHWM 取代采样最大值，采样序列也不落盘。没升高时留下的是起点、终点与采样三者的最大值。小规模预跑三颗种子的 `arms.run` 全是前一种。只有全进程的 `sampled_peak` 留下 | `s11\tests\lib11.py:117-121`；`s11\tests\m_run.py:54-55`；S24 |
| C2 | `arms.run` 结束时的 VmHWM 是各可达检查点“共同的一个上界” | **只是近似上界。** 它盖住的是该进程已执行过的检查，内核计数有误差，大小未知。同一套脚本的已存记录里，joint 的采样值比它的 VmHWM 与 maxrss 都高 2,318,336 字节（原因是推断：内核 RSS 计数是近似的）。它还是进程自启动以来的最大值，可能不是 arms 造成的 | S24、S29 的 M 项 |
| C3 | 返回码 0 说明每次读数都不超过 12 GiB | **这个方向成立，补一个例外：** 读不到 VmRSS 时检查静默通过。**反方向不成立：** 返回码 1 是所有意外失败共用的。检查触发时的记号是类别 `unexpected_ResourceStop`（`stdout_<seed>.txt`，阶段在 `run/STOP.json`）。触发的是哪一点、当时的值，都不落盘 | `cl298_core.py:56-58, 64-65`；`womdr/writers.py:229-230`；S29 的 C 项 |

因此 CL538 第 2 节沿用我说法的两句，应读作：

- “That one number bounds every reachable check point from above”：对已执行的检查成立到内核计数误差为止。
- “the return code says whether any check fired”：返回码 0 说明没有触发；非 0 时要看类别。

## 2 报告 12 按下面报（取代原第 3 节的小表）

每次正式规模运行的每颗种子一行：

| 项 | 取自 | 怎么标 |
|---|---|---|
| `arms.run` 结束时的 VmHWM | `marks_<seed>.jsonl` 的原始行；`RUN.json` 只作副本 | 进程至此的最高值；与 12,884,901,888 字节并列；同时给开始时的值与 `exact` |
| 阶段内采样的最大 VmRSS | 无 | `exact` 为真时写“未保存”；为假时原样给 `peak_lower` 并写明它是三者的最大值 |
| 全进程采样的最大 VmRSS | `RUN.json` 的 `sampled_peak` | 写明是全进程、含 arms 之后的阶段，不当作 arms 的值 |
| 返回码与类别 | `RUN.json`、`stdout_<seed>.txt`、有则 `run/STOP.json` | 分开列 |
| 检查次数 | 代码与该种子的可换场景数 | 35 ＋（可换场景数 ÷ 500 向下取整） |

读数时两处不能轻信：

- `RUN.json` 的分阶段记录是全有或全无：进程末尾少一个标记，已完成的 arms 阶段也会从里面消失。所以以原始标记为准。
- `m_run.py` 在某颗种子失败之后自己仍以 0 退出。主脚本日志里的 “end formal_run rc 0” 不代表四个进程成功，要看各自的返回码。dev32 若在这里失败，dev33 的正式规模运行不会开始。

若某颗种子的原始标记里没有 `arms.run` 的结束值，我按 CL538 第 2 节写明并停下。

## 3 这个峰值决定不了什么（进报告 12 的缺口表，现在不要你做决定）

CL538 第 2 节把放行要回答的问题写成“读取真值之后 arms 阶段会不会超过 12 GiB”。替身峰值只回答它的一部分：

- **真实运行时同一进程还持有** 已核的放行、真实提供者、原生库与它们释放后的残留。12 GiB 比的是整个进程。真实标注文件的读取也不在 T1 量到的提供者峰值里（演练用的是合成标注）。
- **`budget.ram_bytes` 管不到这道限。** 它只在启动时与 MemAvailable 比一次（`environment.py:99`）；按既定公式算出来还可能超过 12 GiB。公式不用 `sampled_peak`；我不改公式，会把两个数并列报。
- **同一个预算三颗种子和 joint 共用。** 若由 joint 定值，第 2、3 颗种子会因 joint 才需要的内存在启动时被拒，而被拒的种子不能在同一运行根重来（并入 R7）。
- **`chunk` 与 `budget` 都不在放行清单的比较里**（`release.py:262-275`；并入 R3）。替身用 `chunk` 64，这个峰值只在正式配置同值时可用。
- **arms 之后的噪声阶段没有内存守卫。** 它的证据是全进程峰值，不是 arms 峰值。
- **反过来也一样：** 替身超限不证明真实运行会超限（替身里所有缓存场景都进入最终名单，另持有合成提供者的数组）。

## 4 怎么查的，范围

- 只读审计工作流一次：三个视角、各一个独立反驳者，共 6 个代理。提示里带核对纪律第 13 条原文与点名范围，不连服务器、不运行代码。329 次工具调用逐次核对，范围外 0 次（`s12\records\S26_workflow_scope.txt`）。原始回答在 `s12\records\A01_audit_*.txt`。
- 代理的结论不直接采用。本文件引用的各点由脚本从文件重新推出：`s24_phase_peak_kept.py` 比较 12 项、不符 0；`s29_audit_findings.py` 比较 42 项、不符 0。
- dev32 与 dev33 在这条路径上的 10 个成员逐字节相同；两次运行部署的 `m_run.py`、`m_timed.py`、`lib11.py` 摘要与本地所读相同（S24、S29）。
- **没有核：** 内核计数的实现与误差界；包外的 cl162、UniTraj、numpy；真实输入；任何一次实际失败；任何正式规模的读数（还没有）。

## 5 另外查出一处

`womdr/entry.py:3` 的用法说明把 `--release` 写在 `seed` 之后。解析器不接受这个顺序，返回 2，发生在打开任何文件之前（`s12\records\S25_entry_argument_order.txt`，比较 2 项、不符 0）。不改代码，与其它过时注释一起列入报告 12。

## 6 破坏性命令扫描怎么读（原文在附录）

范围：主会话与审计工作流六个代理的记录，2026-11-23 00:41:14（UTC+08:00，上次交付的扫描之时）至本次扫描时；命令里点名、位于 s12 的 check、remote、build、tests 下的脚本正文。扫描之后只有组装本文件、发送与记忆更新。

- 删除、移动、终止进程：0 处。第 1 项的 DELETE 是一条只读 `grep` 的检索式里含有 `del `；第 2 项的 DELETE 是上一份报告说明文字里的同一个词。
- 第 2 项的 OVERWRITE 是早已部署的 `t33_t3.py` 向它自己的新目录 `copytree`，本段没有运行它。
- 命令里的 4 处重定向都是向本会话自己的记忆文件追加。
- 对核对脚本的改动 1 处：`s29_audit_findings.py` 在**第一次运行之前**改了一行里的一个无用表达式（`63 if False else 111` 改为 `111`），比较的项目与预期不变；运行前后摘要相同（S29）。
- 第 6 项 1 次：一个代理的 Grep 用了不支持的正则（前瞻），报语法错；它在同一点名目录里改用简单检索式。不是拒绝访问。另有几次 Grep 输出过长，由工具自动存进本会话自己的记录目录，代理没有打开。
- 本段命令里的远端调用 0 次。已在运行的等待与 15 分钟轮询不在扫描之内。
- 已交付或已定稿的 20 个文件重算摘要，差异 0。
- 工作流的依据：补充 12 原文写了不用工作流与子代理；用户此后在本会话中多次明确许可本任务使用子代理与多代理编排，本轮另由系统开启了 ultracode。本段只用于只读审计。

---

## 记录（未内嵌）

- `s12\records\S24_phase_peak_kept.txt` `3b5aab9bfa0b985bb399dbe5c4ddd9705e81bfe24b9445c1caaf93f3ced59c21`
- `s12\records\S25_entry_argument_order.txt` `9d8d3023d50691268c4afbc59986f187d46d25a9e7adb84a4847dc3ee31753c9`
- `s12\records\S26_workflow_scope.txt` `ee59aa90fe1fd6c27ecd2b6119695271441dbc1352c275647783b2563fa99f7c`
- `s12\records\S28_audit_record.txt` `608cf5df551e3b5741aa1872366505b778075dc88a150af5e7785012c326783b`
- `s12\records\S29_audit_findings.txt` `cc791acca4dd30c51f37e41089a23f02d6fc508a8855b1829801de34f4ab4052`
- `s12\records\A01_audit_kept_found.txt` `8c3022951d9f59da03a0c398290a159ae428836dbeed432ac7dfab291afb13b5`
- `s12\records\A01_audit_kept_check.txt` `d19acbca3fbc84eacbd965fdcee78f7a1d64788d73c24db4ed258d1fc148a848`
- `s12\records\A01_audit_bound_found.txt` `2613d79c9b0d093cb13bee1a4f3d1aec2ba3949e2bf8fa9e6ad6c31bdff82544`
- `s12\records\A01_audit_bound_check.txt` `ef4c9cd0f1b37b65d14d838ac80f180c79cb29f0e413dff9fd687759a1139af4`
- `s12\records\A01_audit_release_found.txt` `4c7391a320abc1ee412b4fa24def71837eac862dbfe6453b4d34c22e30f6c215`
- `s12\records\A01_audit_release_check.txt` `401eabea6c5681c291211533bf2143926feb64e61a598fccc9afa4eaf5f26bec`
- `s12\records\D09_s22_vs_s30.diff` `eedb1e14ad93c1a62c7371138f1047de25c5c5f18951c7683674b138c0d048ef`

## 附录：破坏性命令扫描原始输出（`s12\records\S30_scan_correction.txt`，`ec2de906713f1ecdccf3c5450c9ef7647d99365c4293e944f414589cdbde18b5`）

~~~~~~text
script s30_scan_commands.py sha256 before 7e9ef1fa3d0121ee58ea8065bff56c3cb3834284e218b5a3b5cab8bceec4d9c1
runner sha256 46998e31304c7d2d66158afe1a75da76f67e90bc8d3080d2197889b4a096fd98
args 
start 2026-11-23 01:10:16 +0800
===== output
window (UTC) 2026-11-22T16:41:14.030Z to 2026-11-22T17:10:08.782Z | distinct tool calls 385
by record {'main': 56, 'agent': 329}
tools {'Bash': 25, 'mcp__ccd_turn__update_plan': 8, 'Write': 10, 'SendUserFile': 1, 'mcp__ccd_turn__wrap_up': 2, 'Skill': 1, 'Workflow': 1, 'Read': 231, 'Grep': 99, 'StructuredOutput': 6, 'Edit': 1}
## 1 shell commands 25
16:41:59 main REDIRECT | cat >> "$M/cl436-supp12-resumed-cl530.md" <<'EOF'
16:41:59 main REDIRECT | echo "- [CL436 supp 12: stop on ssh_log collision, runs continue](cl436-supp12-resumed-cl530.md) — stop report d4a05788; await Q1 resend+rehearsal, Q2 formal RSS probe; on first formal reading report arms HWM as bound on
16:49:14 main REDIRECT | cat >> "$M/cl436-supp12-resumed-cl530.md" <<'EOF'
16:49:14 main REDIRECT | echo "- [CL436 CL538: probe refused, continue to report 12](cl436-supp12-resumed-cl530.md) — supersedes the d4a05788 stop line: never send r15/r15b/r16; one resend on collision; correct my wrong 'in-stage sampled max' cl
16:51:35 main DELETE | grep -n "prov\b\|prov\.\|truth = \|del \|clear()" womdr/seed_main.py | head -40
## 2 script bodies
# s12/build/build_design_t1d_r3.py 92cc4f7bae2c8647fde105f9c91bf84d46d7e3ab6999a3515c5dddfd1abd3782
# s12/build/build_scan_s30.py 3277e59ed8848a6113d6d2b20cf54668317c42a7c4cb2e42198b55dc37b330df
# s12/check/f01_unpack.py 3fc51759f89ac6c24c022c6c7889f3055f18c6564435256141ce132d2d530ffe
# s12/remote/master33.sh 76486414889187834bb67e58e3567022ff57c38661f118626f6d9c1e19e640a4
   REDIRECT | halt() { echo "STOP $*"; echo "$*" > "$S11_T/STOP"; exit 1; }
   REDIRECT | "$@" > "$out/$name.txt" 2> "$out/$name.err"
   REDIRECT | : > "$S10_T/DONE"
   REDIRECT | : > "$S11_T/PART2_DONE"
   REDIRECT | : > "$S11_T/DONE"
# s12/remote/r02_fetch_dev32_s1.sh 30afa54711da67248d622472d382937ccc58594d972d0bd53efedf27988b60c8
# s12/remote/r08_wait_part2.sh cf1f08eace6a3483190be5a59ccc03cff93bc4cdf4e910a5476db2ca3e1e91ad
# s12/remote/r13_wait_first_arms.sh 901af497dfc30d7dfcea0ca9a12d2932218699b47368475424188f9f2d96abd9
# s12/check/run_check.sh 46998e31304c7d2d66158afe1a75da76f67e90bc8d3080d2197889b4a096fd98
   REDIRECT | } > "$OUT" 2>&1
# s12/check/s22_scan_commands.py 955f3a7b2b5f10924ec046faa143824bf33db1f5b6e6aa4ef480668d63c4313b
  (a scanner: its own patterns are not printed again)
# s12/check/s23_assemble_ssh_collision.py 862bba4c6fed6e05713962ac0d84cfa04617867b18f2dec5929b189ec2fb2995
   DELETE | - 删除、移动、终止进程：命令里 0 处。脚本正文里 3 个 DELETE 命中都是 Python 的 `del caller`（释放栈帧变量）。
# s12/check/s24_phase_peak_kept.py b8a95aa5502283b1134f492fcc1d734196448c9533935672a23947f27cf9b96c
# s12/check/s25_entry_argument_order.py be7c54bbe894aedd82cdef19b05a6a9180e1b7470e99c072de0a25a7f97f4ba4
# s12/check/s26_workflow_scope.py d84095ebf6270937c67e78bebfffab028b43bdd23c0150790a537986b004c827
# s12/check/s27_process_table_evidence.py 1a829b2a3477cb80e5bfcd196ca6c87e2e171f6f14a82d3fe32d55a241349eb7
# s12/check/s28_audit_record.py d65397a7df1669222215a70fc6faa39eb5deb787445f19d2ad495f030e94d947
# s12/check/s29_audit_findings.py d61dea87d251390c3fab0e90376d9f72f9cd4b16fe04703011a0e0a74567b94a
# s12/check/s30_scan_commands.py 7e9ef1fa3d0121ee58ea8065bff56c3cb3834284e218b5a3b5cab8bceec4d9c1
  (a scanner: its own patterns are not printed again)
# s12/tests/t33_check.py b7198f286d0ec20547c8fb3e0cab07f092b01e98240888f58d4f51b1682e5c56
# s12/tests/t33_check11.py acf83fa0672aa1cc2c0008781296599143b2aa4b3dcaa561dac08fb447a7c670
# s12/tests/t33_t3.py eb3adda6bacb0ace25660f7844bfbb75b118b6f9a72de3cd39f9bfdb1bad5073
   OVERWRITE | shutil.copytree(D, package, ignore=lambda d, names: [x for x in names if x in (last, 'code.tar')])
# s12/check/w01_poll_241.py 69ec8feceed145f1d0ee852153eaf96ac08b8e20e4f035d7a0b84b51ebc551ef
named in a command, not a script of s12/{check,remote,build,tests}: ['arms.py', 'cl259_core.py', 'cl298_core.py', 'lib11.py', 'm_cohort.py', 'm_run.py', 'm_timed.py', 'master11.sh', 'noise.py', 'provider.py', 'r10_wait_formal_cohort.sh', 'real_preaccess.py', 'receipts.py', 'rehearse_real.py', 'release.py', 'seed_main.py', 'ssh_log.py', 't11_cohort.py', 'tlib.py']
## 3 file-writing tools
16:41:36 main Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\check\s23_assemble_ssh_collision.py
16:49:07 main Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\check\s24_phase_peak_kept.py
16:50:40 main Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\build\build_design_t1d_r3.py
16:50:57 main Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\check\s25_entry_argument_order.py
16:51:33 main Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\check\s26_workflow_scope.py
16:52:03 main Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\check\s27_process_table_evidence.py
17:07:38 main Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\check\s28_audit_record.py
17:09:08 main Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\check\s29_audit_findings.py
17:09:12 main Edit changed_or_failed_or_pending D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\check\s29_audit_findings.py
17:09:59 main Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\src\CORRECTION_BODY_STOP_SSH_01.md
17:10:07 main Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\build\build_scan_s30.py
## 4 stop, agent, workflow, skill tools 2
16:47:34 main Skill None
16:48:45 main Workflow None
## 5 remote calls in shell commands
## 6 tool calls refused, denied or failed, and shell outputs holding a traceback 1
17:02:41 agent Grep None
## 7 files delivered or fixed, recomputed
same 432332e39c9e79d02e0a09c60c90d1697b58b0a121cb5d1a0a4c17f21dffaa7e REPORT_CL436_SUPPLEMENT_10.md
same d5ae1f9373144091333f82e4640298c76b21dcb7c0dd033e5125750fa0681c14 FREEZE_CANDIDATE_CL436_dev32.md
same 322b14268f0fb9000ed6c40614139d93f0b038d11310d21ef038bd59b1b0983c SPEC_WOMD_READER_v0_3_AMENDMENT_01_r2_projection_sign.md
same 097e00a79f87615be8fc80e7d5cc2a0d530d3212f009c2e0b73caefae775219c CODE_SHA256SUMS_CL436_dev32.txt
same 9285466893a08a1bd3680a9258e957719e0c49a61aed482eb5717f729601ea3b s10/stage/dev32.tar
same be48f03454c332b844aec56b7cc513af62034a4d84514e1ce9b1ae2e3a8a57c5 STOP_REPORT_CL436_SUPPLEMENT_12_ITEM_J.md
same 25080095c106c9e16384a96c920f7bad75901e9613c82a00545566fe015935e6 STOP_REPORT_CL436_SUPPLEMENT_12_ITEM_J_r2.md
same 5c046ffa7170f92daa715f0a26af502eec9ddb421e3e9827531e04159c3e1c58 STOP_REPORT_CL436_SUPPLEMENT_12_RULE13.md
same d4a05788bbe1537d2a0f51a19273370862f3064eed52036297b81a82806555cb STOP_REPORT_CL436_SUPPLEMENT_12_SSH_COLLISION.md
same 07f382a5455e6d9dfb0d0a4fa60fc4378c7d222369ccb7917a6163ecd0e78d7e s12/stage/dev33.tar
same eb1202d990af1455e5449f12dd4f4da0f088e0230bfd516fff5b1ab0e9c782a5 s12/stage/dev33.tar.sha256
same ecdb9d73c35e434b5ebfaa9bb09a952ec114ac8978a78166b8091d485a8e5411 s12/stage/dev33_vs_dev32.diff
same b3d9118511c96a5700bbb4eaa42f034f6651c19ceccf40fd46cea87251f02772 s12/stage/dev33_vs_dev29.diff
same 2dc8d5fefc28e6e2819c0adf73b165476090bd4dec5bb3f72b2d7df9cd9500aa s12/preaccess/s1_prepare_check_r2.py
same 19fc760f0e040a2c4ff8772e812ea14714d82622f4f2797a43c2fc7a6fbea560 s12/tests/TESTS.sha256
same 76486414889187834bb67e58e3567022ff57c38661f118626f6d9c1e19e640a4 s12/remote/master33.sh
same 4ca67de9e3561b4c96653dd2e8051f9c2698f48b3437139c2cbc6a5becd798f1 s12/check/s01_item_J.py
same 0acbabff31276bad131c62d2e05ee3be3a669dd3f6f04190e71a522b086c396f s12/check/s01_item_J_r2.py
same c38e63d7fff65c04f2bf5300c06d4efbdb591c5e95a87049effb0c256db578fe s12/check/x04_judge_rss_rehearsal.py
same 470ef5b4d52bf0457c821ff74c857a61c37aa3daf08c50e8d5704fb2a2ecb90b s12/tests/m_rss12.py
compared 20 | different 0
## counts {"1:DELETE": 1, "1:REDIRECT": 4, "2:DELETE": 1, "2:OVERWRITE": 1, "2:REDIRECT": 6, "3:changed_or_failed_or_pending": 1, "3:created": 10}
===== end rc 0 2026-11-23 01:10:18 +0800
script sha256 after 7e9ef1fa3d0121ee58ea8065bff56c3cb3834284e218b5a3b5cab8bceec4d9c1
~~~~~~
