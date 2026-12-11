# 审查方附页 r6：v1.3 冻结记录 r3（与冻结记录 r3 一起送审、一起签）

级别 3 - 写错的代价是冻结后有人照包内测试清单重跑、看到 P34 失败或读数里的 “test value” 字样而误判包有问题，或照冻结记录的旧句判错驱动结果，或看门狗失效时链停住无人处置；恢复途径是本页与冻结记录 r3 [C01] 一起交 GPT 一侧差异确认、一起签字，签字前可改。
Action: none
写于 2026-11-30 10:44，审查方。skills 发布 `T5\cl635_skills_release_active`。取代附页 r5b [C36]：r5b 用服务器系统时钟计时，时钟向前跳会提前触发；并误写“晚不超过一个轮询间隔”，实为至多两个（Codex 的 CL796 确认 [C37]）。r5b 取代 r4b [C33]：r4b 的条件 (b) 让负责人在看门狗消失 60 s 后就结束组进程，会丢掉本可按时得到的读数；条件 (a) 混用两个计时起点，会在时限前触发（Codex 的 CL793 确认 [C34]）。r4b 取代 r3 [C29]：r3 第 4 节写由执行方结束组进程，而执行方的 SSH 包装器拒绝结束进程；r3 的“看门狗不在”条件会命中正常收尾。两处由负责人指出（2026-11-30 10:23）。r3 取代 r2b [C12]（再往前取代 r1 [C02]）：r2b 第 2 节的不改理由写错了，并缺第 3、4 节。依据：Codex 的 CL791 确认 [C13] 与审查方把关 CL792 [C14]；绑定冻结记录 r3 与 final2 [C03]，前两节的事实不变（把关 CL789 [C04]）。

## 0 本页的地位

- 本页补充冻结记录 r3 [C01]，不改它的任何字节。负责人的签字记录同时点名两份文件的摘要。
- 解锁文件只绑定冻结记录本身：解锁键 `freeze_record_v1_3_sha256` 要等于派生入口收到的冻结记录文件的摘要 [C05]。真实运行时传入的冻结记录是 r3。本页不进解锁，它的绑定靠签字记录。

## 1 包内 P34 已被包外 P34F 取代

- final2 包里的 `tests/test_cl739_supp09_r3_fix1.py` 与最终包逐字节相同，其中 `P34NormalCaseVsR4` [C06] 拿恒等组读数与 r4 逐值比较，要求零差异。包内 07 副本是 07 冻结候选，合成表读数的 `addendum07_sha256` 是它的摘要 cc02811c…，r4 一侧是测试值，这一项必然不同，所以这个测试按设计会失败。它留在包里不改、不运行。
- 取代它的是包外的 `tools/test_cl739_supp11_p34.py`（P34F，[C07]）：同样比较两项策略的 05 输出与读数，只豁免 `addendum07_sha256` 一项，并核它等于包内副本的摘要。它在 241 上随 final2 跑过，G_direct、P_del 两项都只差这一键且值等于 cc02811c…，两个必须失败例照旧失败，30 项通过 [C08]；241 上用的这份工具摘要经部署时核对 [C09]。
- 放在包外的原因：补充 11 要求最终包与 r5 包只差两个文件；补充 12 又要求 final2 与最终包只差两个文件（看门狗与 05 发布方式）。放进包就多一个。
- 日后要在 final2 上重跑测试的人：测试清单用补充 12 在 241 上跑的那 30 项，其中 P34 换成 P34F。

## 2 合成表读数的 `binding` 字段仍写 “test value”

- 读数文件的 `binding` 字段：真实表上记 “CL739 unlock key addendum07_sha256”，`addendum07_sha256` 取自已核过的解锁 [C10]；合成表上记一段固定文字，末尾写 “(test value until the frozen addendum 07 is bound)” [C11]，`addendum07_sha256` 取包内副本的摘要。
- 包内副本已是 07 冻结候选，这段固定文字不再准确。它只出现在合成表的读数里，不含摘要，真实运行不走这一支。
- 不改的原因：改它要动 `run_planted.py` 的代码字节（不只是注释），就要出新包、在 241 上重做验证；而它对真实读数没有任何作用。（r2b 写“final2 就不再只差两个文件”不对：`run_planted.py` 本来就是 final2 的两个改动文件之一。）

## 3 驱动对组的判定（取代冻结记录 r3 里“`DONE.json` 在就记 complete”一类句子）

- 组进程退出后，驱动看 `DONE.json` 里记的 rc：为 0 记 complete，否则记 fit_incomplete [C15]；两者都不重跑、不停链；进程退出码与标准错误都不看。05 在拟合有失败时把 rc 记为 1 [C16]。
- 冻结记录 r3 “补充 09”一节里的“`DONE.json` 在，就记 complete”[C17] 与同节另一处同样写法，是在拟合都成功的情形下说的；按本条读。
- 没有 `DONE.json` 时：标准错误含内存不足字样记 oom 并停链，否则记工程失败、新开尝试目录重跑（照 05 的底表）。

## 4 看门狗自身失效时的限度与运行监视规则

- 限度：看门狗进程已经起来、却在发 SIGKILL 之前退出时，组进程照常计算但没有时限。三种情形：到时限时起发布线程失败 [C18]；启动时起读管道线程失败 [C19]；看门狗子进程启动后因解释器出错等原因立即退出。（启动看门狗的 `Popen` 本身报错不在此列：它在第 3 节的异常处理之内 [C30]，记为第 3 节失败、写失败记录，不会无时限地算下去。）
- 这不花访问、不改 05 的任何输出：05 输出、`DONE.json` 与 `MANIFEST.json` 在第 3 节之前已发布 [C20]。按下面的规则处置，第 3 节得到的时间与看门狗正常时相同（到登记的时限 3600 s [C31] 为止），所以结果与看门狗正常时一致：按时完成的照常得到读数，到时限仍未完成的记“未算出”。
- 运行监视规则（写进真实运行派发；执行方只读发现、停下报告，结束组进程由负责人手动做）：
  - 执行方经 SSH 包装器发不出结束进程的命令：包装器的拒绝规则含 kill [C21]，按规矩不许绕过。所以执行方不结束任何进程。
  - 对象：恒等组（第 3 节只在 family 1、draw 0、level 0 的组里跑 [C22]）里，标准错误已有 `section 3 start` 标记 [C23]、还没有 `section 3 complete` [C24] 也没有以 `section 3 failed` 开头的标记 [C25] 的组进程。
  - 计时：执行方在恒等组那一段至多每 60 s 只读轮询一次，每次同时读服务器的 `/proc/uptime`（开机以来的秒数，单调递增，不受系统时钟调整影响）。某组标准错误里第一次看到 `section 3 start` 时的读数记为 S。标记总在第一次看到之前打出，所以 now − S 不大于该组进入第 3 节后的真实时间：下面的条件只会晚触发、不会早触发。晚的部分来自两处，第一次看到标记的延迟与看到超过阈值的延迟各至多一个轮询间隔，合计至多 120 s；晚触发只多花墙钟，不影响读数（看门狗不在时超过 3600 s 才完成的按下文记“未算出”）。不用“组进程已运行秒数减标记秒数”：前者从进程启动算，后者从参数解析之后算 [C26][C32]，两者起点不同，会早触发。（看门狗自己的时限用的是系统时钟 [C35]，所以系统时钟向前跳时它本身也会提前结束组进程；监视改用单调时钟，不会因此再提前。）
  - (a) 看门狗在、组进程活着、now − S > 3705 s：停下报告，负责人手动结束组进程。看门狗本应在 3600 + 15 + 30 = 3645 s 内结束它，3705 s 再留 60 s 余量。
  - (b) 看门狗不在、组进程活着：now − S > 60 s 时报告“看门狗不在，这一组没有时限”，不结束任何进程，继续轮询。组进程自己打出 complete 或 failed 标记，就照常收尾。若 now − S > 3600 s 仍活着且没有这两种标记，停下报告，负责人手动结束组进程，与看门狗正常到时限的处置相同。60 s 避开 `section 3 start` 标记与看门狗进程起来之间的空档 [C27]；看门狗在的判据是命令行含 `s07_watchdog.py` 且脚本后第一个参数是该组进程号。
  - 看门狗不在时第 3 节若在 3600 s 之后（轮询间隔之内）才打出 `section 3 complete`，按时限记“未算出”：判据是 `section 3 complete` 与 `section 3 start` 两个标记的秒数之差（同一起点）大于 3600。
  - 排除已有 complete 或 failed 标记的组，是因为正常收尾时组进程先打标记、再让看门狗退出、然后才退出 [C28]，这段里“看门狗已不在而组进程还活着”属于正常。
  - 触发后：执行方把只读查到的进程号、S 与报告时的 `/proc/uptime` 读数、看门狗是否在、原始输出所在 SSH 记录写进监视日志，停下报告。
  - 真实运行派发写明：恒等组排在有人值守的时段跑，执行方在这一段持续只读轮询。
- 不改包的理由：改代码最彻底的做法是看门狗启动时与组进程做一次存活握手，再加到时限时起线程失败也直接发信号，三种情形都能覆盖；但那要出新包、241 重做验证、冻结记录再修订。有人值守加只读监视同样覆盖三种情形，且不缩短第 3 节可用的时间。

```claims
C01 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\FREEZE_RECORD_v1_3_r3.md | c3e931b0b71f4b2d96143664dbcbe7489ee33ae943fd49831ad03e9e7de58d5c
C02 | sha | T5\cl784_cl739_prelaunch_r2\ANNEX_FREEZE_RECORD_v1_3_REVIEWER.md | 23ff90ed275f2a18cec8bc6872639f01a00961e78b660e087ec71ccb39ad30d4
C03 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\V1_3_PACKAGE_CL739_final2.tar | 4fda9784756124002c99c0132b473213a7e7ded36f09ee6549d95b571c62933a
C04 | sha | T5\cl789_cl739_gate_supp13\GATE_CL789_SUPP13_DELIVERY_r2.md | c5b5897e900e4c0de1e00b90562e2f77d25ad96695383ab844b9e2e72463e899
C05 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 100 | contains "('freeze_record_v1_3_sha256', a.freeze_record)"
C06 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\tests\test_cl739_supp09_r3_fix1.py | 96 | contains "class P34NormalCaseVsR4(S8Base):"
C07 | sha | T5\cl739_v1_3_and_stage0_dispatch\tools\test_cl739_supp11_p34.py | c92c75b2f401d5f36b15a0c3648552920e2730abbbe9e017ddf36ab1ba7b2acd
C08 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\fetch_final2\tests_supp11.log | bd0ca9bd6dbc4f6234c1ff2da5324b08e93d6f4634a3ec704407fede56241b1d
C09 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\3259_10.4.42.241\stdout.txt | 47 | contains "c92c75b2f401d5f36b15a0c3648552920e2730abbbe9e017ddf36ab1ba7b2acd  tools_final/test_cl739_supp11_p34.py"
C10 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 117 | contains "'binding': 'CL739 unlock key addendum07_sha256'"
C11 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 120 | contains "(test value until the frozen addendum 07 is bound)"
C12 | sha | T5\cl790_cl739_prelaunch_r4\ANNEX_FREEZE_RECORD_v1_3_REVIEWER_r2b.md | 5dc465457aa315865cb5c982c82fd3eb9a5a4983b42d882f4fe50274b68dc260
C13 | sha | T5\cl791_cl739_diff_confirm_gpt\CONFIRM_CL791_CODEX.md | 46d234119eb499841dbe84020aaf70a53b757c92bbeb2f4517e6f3326761e60a
C14 | sha | T5\cl792_cl739_gate_cl791\GATE_CL792_CL791_CONFIRM_r2.md | d9e4c281e12900b3948b2f0d16f4b1b05c4c824b7f83d9640b5ed7dbae9cb7ac
C15 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\driver_planted.py | 385 | contains "outcome = 'complete' if d['rc'] == 0 else 'fit_incomplete'"
C16 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 442 | contains "rc = 1 if failures else 0"
C17 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\FREEZE_RECORD_v1_3_r3.md | 260 | contains "就记 complete"
C18 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\s07_watchdog.py | 64 | contains "threading.Thread(target=publish, daemon=True).start()"
C19 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\s07_watchdog.py | 43 | contains "threading.Thread(target=reader, daemon=True).start()"
C20 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 443 | contains "atomic_output(os.path.join(a.out, 'DONE.json'))"
C21 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | 10 | contains "DENY = re.compile"
C22 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 456 | contains "if a.family == 1 and a.draw == 0 and a.level == 0:"
C23 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 516 | contains "mark('section 3 start')"
C24 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 557 | contains "mark('section 3 complete')"
C25 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 573 | contains "mark('section 3 failed (%s)' % reason)"
C26 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 294 | contains "'elapsed_s': round(time.time() - t0, 3)"
C27 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 519 | contains "wd = start_watchdog("
C28 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 558 | contains "stop_watchdog(wd)"
C29 | sha | T5\cl792_cl739_gate_cl791\ANNEX_FREEZE_RECORD_v1_3_REVIEWER_r3.md | 60f720946b95409a9f3f81f112cf853835763087b500edf72bb1c0f2435268cf
C30 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 474 | contains "wd = subprocess.Popen("
C31 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 49 | contains "S07_TIMEOUT_S = 3600"
C32 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 290 | contains "t0 = time.time()"
C33 | sha | T5\cl794_cl739_monitor_rule\ANNEX_FREEZE_RECORD_v1_3_REVIEWER_r4b.md | 3e0ca246258b761e393fe4d5e83d78597f363d275270a041afda31b4db94c47f
C34 | sha | T5\cl794_cl739_monitor_rule\CONFIRM2_CL793_CODEX.md | 05f9740c0291fa4c76d4db9b987b881c10929f8eee0932e54bee07bef23fe721
C35 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\s07_watchdog.py | 44 | contains "remaining = timeout_s - (time.time() - t0)"
C36 | sha | T5\cl795_cl739_gate_cl793\ANNEX_FREEZE_RECORD_v1_3_REVIEWER_r5b.md | 22a5b1433a672c7bf813525c27e7f0962324a5e525271c0e5fab31cdf33b685a
C37 | sha | T5\cl795_cl739_gate_cl793\CONFIRM3_CL796_CODEX.md | 6fe562ff6edcef1b6135479db1da1fd418d26c54d3300ab675d953ef259ff3cd
```
