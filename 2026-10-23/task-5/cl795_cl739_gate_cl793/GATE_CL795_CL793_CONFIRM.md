# CL795 把关：Codex 的 CL793 第二轮确认（REVISE）

级别 3 - 写错的代价是签字冻结的监视规则在看门狗失效时丢掉本可按时得到的读数，或在时限前误报；恢复途径是签字之前，只改审查方文件，包与冻结记录 r3 不动。
Action: none
写于 2026-11-30 10:39，审查方。skills 发布 `T5\cl635_skills_release_active`。对象：确认 [C01]；附页 r4b [C02]。

## 1 结论

Codex 三项都成立，且都有价值：前两项直接关系到第 3 节读数能不能按时得到，第三项是我漏改的一句措辞。没有可以不理的项。产出附页 r5b、走查 r7、证据 r7、反驳 r4、派发 CL796。

## 2 核对表

| # | Codex 的项 | 来源 | 我的核对 | 判断与处置 |
|---|---|---|---|---|
| 1 | 条件 (b) 在看门狗消失 60 s 后就让负责人结束组进程，而组进程可能在正常计算，G_direct 实测要 178.2–214.5 s | 附页 r4b [C02]；时长 [C03] | 成立。看门狗启动时就失败的两种情形里，组进程照常计算；60 s 时结束会丢读数，“结果同正常超时”一句在这种情形下不成立。这是我加的 60 s 门槛与负责人的“停下报告、手动结束”合在一起产生的 | 有价值。改为：看门狗不在满 60 s 时只报告，不结束；到登记的时限 3600 s [C04] 仍未收尾才结束。第 3 节因此在看门狗失效时也有完整的 3600 s |
| 2 | 条件 (a) 混用两个计时起点：进程已运行秒数从进程启动算，标记秒数从参数解析之后算 [C05][C06] | 同上 | 成立，是我加的算法。启动与导入若花 120 s，会在第 3 节 3585 s 时触发，早于看门狗的时限 | 有价值。改为从执行方第一次看到 `section 3 start` 时的服务器时间 S 起算：now − S 不大于真实时间，只会晚、不会早，晚不超过一个轮询间隔 |
| 3 | 看门狗 `Popen` 本身报错不是“看门狗起不来”那一类 | `run_planted.py` [C07] | 成立：`Popen` 在第 3 节的异常处理之内，记为第 3 节失败 | 附页与反驳改写第三种情形为“子进程启动后立即退出” |
| 4 | 走查 7′ 行仍写清单发布中断后“驱动判完成” | 走查 r6 [C08] | 成立，r5 改了前半句、漏了这一句 | 走查 r7 改为按 rc 记 complete 或 fit_incomplete |
| 5 | 附页理由 RESOLVED | — | 同意 | — |

## 3 我的错

- 附页 r4b 的两处算法（60 s 门槛下就结束、进程秒数减标记秒数）是我加的，没有对照“第 3 节应得的时间”与两个计时起点去推。
- 走查 r5 改 7′ 行时只改了前半句。
- 附页 r5 一条引证行号写 288，实为 290，提交检查拒收，另出 r5b。

```claims
C01 | sha | T5\cl794_cl739_monitor_rule\CONFIRM2_CL793_CODEX.md | 05f9740c0291fa4c76d4db9b987b881c10929f8eee0932e54bee07bef23fe721
C02 | sha | T5\cl794_cl739_monitor_rule\ANNEX_FREEZE_RECORD_v1_3_REVIEWER_r4b.md | 3e0ca246258b761e393fe4d5e83d78597f363d275270a041afda31b4db94c47f
C03 | sha | T5\cl739_v1_3_and_stage0_dispatch\records\s3_durations_run1.out | 9837efdf4698155133b76ab6154a5aa024e6fdf0d1b6c35338483bcf904dbe94
C04 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 49 | contains "S07_TIMEOUT_S = 3600"
C05 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 290 | contains "t0 = time.time()"
C06 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 294 | contains "'elapsed_s': round(time.time() - t0, 3)"
C07 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 474 | contains "wd = subprocess.Popen("
C08 | sha | T5\cl794_cl739_monitor_rule\WALK_ADDENDUM07_DELTA_20261130_r6.md | 98f3e59dd59761e58f5909e810676f0f0abcda59dd0139d6eea7c6b4735ba24e
```
