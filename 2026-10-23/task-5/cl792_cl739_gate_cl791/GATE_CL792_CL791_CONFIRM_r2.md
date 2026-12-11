# CL792 把关：Codex 的 CL791 差异确认（REVISE）

级别 3 - 写错的代价是签字冻结的包在看门狗失效时让链停住而无人处置，或签字记录里留着会让人照着判错的句子；恢复途径是签字之前，只改审查方文件，包与冻结记录 r3 不动。
Action: none
写于 2026-11-30 10:14，审查方。skills 发布 `T5\cl635_skills_release_active`。对象：确认 [C01]；我的派发 [C02]；final2 代码 [C03]。封存判断在 `cl791s_cl739_diff_confirm_judgement`（摘要前 12 位 e497a39971bc）。

## 1 结论

- Codex 四项里：两项 RESOLVED 我核过成立；看门狗起线程失败这条代码路径成立，但我不改包，用运行时的监视规则关闭它，理由与反驳见第 3 节；措辞两处成立，加上它顺带指出的附页一处理由错，都在审查方文件里改。
- 产出：附页 r3、走查 r5、证据 r5、给 Codex 的反驳与确认派发 CL793。包 final2 与冻结记录 r3 都不动。

## 2 核对表

| # | Codex 的项 | 来源 | 我的核对 | 判断 |
|---|---|---|---|---|
| 1 | 到时限时起发布线程可能抛 RuntimeError，看门狗走到出口处理、不发 SIGKILL | `s07_watchdog.py` [C04][C05][C06] | 起线程那一句不在 try 里；异常一路抛出 `main`，入口处理只打印并 `os._exit` [C06]；SIGKILL 在其后 [C05]。路径成立 | 成立，见第 3 节 |
| 2 | 同一类还有 Codex 没提的：看门狗启动时起读管道线程失败 [C07]，或看门狗解释器本身起不来 | 同上；`run_planted.py` 启动看门狗 [C08] | 这两种情形下组进程照常计算但没有时限；`start_watchdog` 不检查看门狗是否活着 | 我补的，同样处理 |
| 3 | 后果：组进程卡住时驱动一直轮询 [C09] | `driver_planted.py` | 成立。但 05 输出、`DONE.json`、`MANIFEST.json` 都在第 3 节之前发布完 [C10][C11]；组进程一旦被结束，驱动按 `DONE.json` 里的 rc 判 complete 或 fit_incomplete [C12]，读数文件缺失按 07 第 3 节第 9 项记“未算出”。科学结果与看门狗正常到时限完全相同，访问不受影响，损失的只是墙钟 | 工程可用性问题，不是科学或访问问题 |
| 4 | 05 原子发布与驱动解析 RESOLVED | `faults.log` [C13] 第 18、32 行 | 我在 CL789 已核同样两行 | 同意 |
| 5 | 证据第 9 项 RESOLVED | 证据 r4b | 同意 | 同意 |
| 6 | 冻结记录“补充 09”一节与走查 7′ 行把“有 `DONE.json`”写成 complete | 冻结记录 r3 [C14]；走查 r4 [C15]；`run_planted.py` 写 rc [C16] | 成立：拟合有失败时 `DONE.json` 记 rc 1，驱动记 fit_incomplete。冻结记录那几句是 r5 时期的历史原文，按裁定不改，在附页 r3 里写明正确规则并取代；走查是我的措辞错 | 成立，附页 r3、走查 r5 改 |
| 7 | 附页 r2b 第 2 节的不改理由错：`run_planted.py` 已是 final2 两个改动文件之一，改它不会变成第三个 | 附页 r2b [C17] | 成立，是我的错。真正的理由是任何代码字节改动都要出新包、在 241 重做验证，而这段文字对真实读数没有作用 | 成立，附页 r3 改 |
| 8 | 冻结记录与走查 7‴ 没写起线程失败 | 同核对表第 1 项 | 成立 | 附页 r3、走查 r5 补 |

## 3 核对表第 1、2 项的处置：不改包，用运行监视关闭（反驳 Codex 的“改代码”）

- 我的决定：真实运行派发里加一条监视规则：执行方的监视对每个已在标准错误里记下 `section 3 start` 的组进程，若它在标记后 3705 s 仍活着，或它活着而它的看门狗进程已不在，就 SIGKILL 该组进程，并把时间、进程号、标记时间与原因写入监视日志。3705 s 的来历：看门狗本身的上界是 3600 + 15 + 30 = 3645 s，再加 60 s 的日志与时钟余量。冻结记录 r3 不动，附页 r3 写明这一限度和规则，与冻结记录一起签。
- 理由：
  - 触发要两件事同时发生：第 3 节真的挂住（实测最长 214.5 s，时限 3600 s），且到时限那一刻本账号的线程或任务数已满。
  - 发生了也不花访问、不改 05 的任何输出、科学结果与正常超时相同（核对表第 3 项）。
  - Codex 建议的改法（把起线程放进 try）只覆盖它提的那一处；看门狗启动时失败、解释器起不来这两种它没覆盖，监视规则三种都覆盖。
  - 改代码要出 final3、241 重做验证、冻结记录 r4、再一轮确认，换来的只是一种双重故障下的墙钟。
- 主要风险与会改变我决定的情形：真实运行无人监视。运行派发要写明执行方会话在运行期间持续监视；若负责人要让链完全无人值守地跑，我改为出 final3。
- 否决的另一做法：出 final3 只改起线程一句。覆盖面比监视规则窄，成本高一轮。

## 4 封存判断对比

| 问题 | 我送审前的判断 | Codex | 现在 | 原因 |
|---|---|---|---|---|
| CL785 各项是否解决 | 全部 RESOLVED，0.80 | 发布、驱动、证据 RESOLVED；时限 PARTLY | 时限这项的原路径已解决，新路径成立 | 我没想到起线程本身会失败 |
| final2 有无新触发条件 | 无，0.75 | 有：起线程失败 | 有，但不花访问，用监视关闭 | 同上 |
| 记录、附页、走查、证据是否一致 | 一致；最可能挑走查 14′ | 走查 7′、冻结记录、附页理由三处 | 三处都成立 | 我自己的措辞错与理由错 |
| 总体 | CONFIRMED 0.65 | REVISE | — | 校准：我对自己写的文字过于自信 |

## 5 我的错

- CL789 把关记录写 r2 有 156 行、r3 有 277 行：我的脚本按换行切分，把文件末尾换行后的空串也算了一行，实为 155 与 276 行；负责人独立核出 155。结论（只插入）不变。
- 走查 r4 的 7′ 行、附页 r2b 第 2 节的理由，见核对表第 6、7 项。
- CL791 派发的收件人只写了文件名；有两个会话交过同名审阅，以后收件人写完整路径。

```claims
C01 | sha | T5\cl791_cl739_diff_confirm_gpt\CONFIRM_CL791_CODEX.md | 46d234119eb499841dbe84020aaf70a53b757c92bbeb2f4517e6f3326761e60a
C02 | sha | T5\cl791_cl739_diff_confirm_gpt\DISPATCH_CL791_CODEX_DIFF_CONFIRM_V13_FINAL2.md | 4c482225a07ea47c9f56bf8f72a5be52ba6ac8dba41931c0ed8f092bd5c88d72
C03 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\V1_3_PACKAGE_CL739_final2.tar | 4fda9784756124002c99c0132b473213a7e7ded36f09ee6549d95b571c62933a
C04 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\s07_watchdog.py | 64 | contains "threading.Thread(target=publish, daemon=True).start()"
C05 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\s07_watchdog.py | 67 | contains "os.kill(pid, signal.SIGKILL"
C06 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\s07_watchdog.py | 129 | contains "os._exit(code)"
C07 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\s07_watchdog.py | 43 | contains "threading.Thread(target=reader, daemon=True).start()"
C08 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 519 | contains "wd = start_watchdog("
C09 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\driver_planted.py | 422 | contains "rc = proc.poll()"
C10 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 443 | contains "atomic_output(os.path.join(a.out, 'DONE.json'))"
C11 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 462 | contains "section3_phase("
C12 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\driver_planted.py | 385 | contains "outcome = 'complete' if d['rc'] == 0 else 'fit_incomplete'"
C13 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\fetch_final2\faults.log | 3fa746d41cdf5dcf29110974ed6c1dce334e81fc68992adee5b0e07f61128418
C14 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\FREEZE_RECORD_v1_3_r3.md | 260 | contains "就记 complete"
C15 | sha | T5\cl790_cl739_prelaunch_r4\WALK_ADDENDUM07_DELTA_20261130_r4.md | 8c5af594741cf7d101278a628c0b19667f7a3e924fd1cc89815b417504cafe6c
C16 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 442 | contains "rc = 1 if failures else 0"
C17 | line | T5\cl790_cl739_prelaunch_r4\ANNEX_FREEZE_RECORD_v1_3_REVIEWER_r2b.md | 23 | contains "final2 就不再只差两个文件"
```
