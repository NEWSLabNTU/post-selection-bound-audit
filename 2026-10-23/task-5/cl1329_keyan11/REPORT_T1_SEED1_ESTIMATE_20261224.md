# 给统筹：T1 第一颗拟合跑完，总时长推算

Tier 1 - 若推算错，只是跑完时间估得不准；推算是外推，跑完以实测为准 [N01]。
Action: none

科研（11），Claude Code，写于 2026-12-24 21:51，台北时间。照您 12-24 第 2 件，第一颗的拟合跑完，附总时长推算报您 [C01]。每小时查看在 21:46 看到这一条后停下 [C02]，全程只读。这一轮没有用 workflow，也没有用多代理。

## 一、新的正式结果

没有可报的读数。第一颗已打分，私表已写，已登记；数值照规定不看、不报 [C03][C04][C05]。

## 二、第一颗 20261006（实测，日志阶段行；241 记录 #11479）

| 段 | 时间 | 用时 |
|---|---|---|
| reserve 与开始 | 16:34:31 [C06][C07] | |
| 主表 3 次拟合 | 16:47–16:52 | 72.5、74.0、73.0 秒 [C08][C09][C10] |
| 策略 H_cv | 16:52 | 0.6 秒 [C11] |
| 策略 G_direct，25 次 | 16:52–17:28 | 2,152.8 秒 [C12][C13] |
| 策略 P_del，25 次 | 17:28–17:54 | 1,547.9 秒 [C14][C15] |
| 策略 G_rank，25 次 | 17:54–21:25 | 12,695.4 秒 [C16][C17] |
| 策略合计 | 到 21:25:44 | 16,494.4 秒 [C18] |
| seed scored | 21:25:45 | 开始后 17,474.3 秒 [C19] |
| 私表、写完 | 21:25:51、21:26:00 [C20][C21] | |
| 第一颗合计（开始到写完） | | 17,489 秒，约 4.86 小时 [C22] |

**第二颗 20261007** 在 21:26:02 reserve 并开始 [C23][C24]。它的主表 3 次拟合 72.4、73.8、73.0 秒，与第一颗几乎一样 [C25][C26][C27]；21:46:07 进入 G_direct [C28]。开始到第一次拟合，第一颗用了 13 分 13 秒，第二颗 15 分 26 秒 [C07][C29]。

## 三、总时长推算（外推，不是实测）

- **口径**：第一颗开始到写完的 17,489 秒，再乘两颗，加 r08 演练实测的收尾 113.7 秒 [C22][C30]。
- **结果：约 2026-12-25 07:10 跑完，从 16:29:43 起算共约 14.69 小时** [C31][C32]。
- **敏感度**：第二、三颗若各慢或快 10%，跑完时间前后挪约 1 小时（0.1 × 2 × 4.86 小时）。
- **参考**：DenseTNT 实测 14.2 小时 [C33]。
- **原推算偏大约 4.7 倍**：起跑前按 r08 计时推的是 68.53–69.07 小时 [C34]，您按同一算法得 68.7–69.2 小时 [C35]。拆开看，那份推算给 G_rank 每颗 53,808 秒、G_direct 25,843 秒 [C36][C37]，实际是 12,695.4 秒和 2,152.8 秒。原因没查。

## 四、现在（21:46:49）

- 进程在，已跑 5 小时 17 分；读本常驻 13,769,332 KiB [C38][C39]。
- 第二颗到现在的峰值 16,555,204 KiB（约 15.79 GiB），低于起跑前推的上界 19,129,852 KiB [C39][C40]。峰值每颗开始时清零；第一颗的最终峰值等跑完从 result.json 读。19:46 时第一颗的峰值是 16,523,268 KiB [C41]。
- 整机 MemAvailable 103,549,760 KiB，没有交换区 [C42]。8 个核 5 秒内全忙（1.00）[C43]，loadavg 8.53 / 6.52 / 7.34 [C44]。
- 没有停报或出错记录：没有 result 行，exit.json 不在 [C45]；child.txt 仍是 5,169 字节 [C46]；journal 只有 begin，第一颗的 reserve、accepted、closed，以及第二颗的 reserve，各有 .done [C47][C48][C49]。

## 五、每小时查看

- 第 1 版查看在 20:46 和 21:46 各看一次（#11478、#11479），在第一颗 seed scored 时停下 [C02][C50]。
- 您的另外两种情况（进程不在了、出现停报或出错记录）要一直看到跑完，所以我换成第 2 版，21:48 起在本机后台接着看（任务 bm9dl02tb）[C51]：第一次约 22:47，以后每 60 分钟一次，最多 24 次。
- 第 2 版在下面任何一种时停下报您：
  - result 行写 complete，即正常跑完；
  - 其他 status 的 result 行，或停报、出错记录（和第 1 版同一套）；
  - 进程不在了，又没有 result 行；
  - 连看两次都看不到。
- 第 2 版不再因为某一颗 seed scored 停下，每次看时记下各颗的进度。本机用 20:46、21:46 两次真实输出和 14 个单项改动测过，16 例全过 [C52][C53]。

## 六、实际卡点

没有。

## 七、下一步

1. 等第 2 版查看；按推算约 12-25 07:10 跑完。
2. 跑完后先报您：起止、实际总时长、各颗峰值、退出码。读后各步照走查表定稿做。
3. 中途出现上面任何一种，立刻报。

## 八、要您定的

没有。

```claims
C01 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_T1_HOURLY_CGROUP_20261224.md | 3 | contains "第一颗的拟合跑完（附总时长推算）。"
C02 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\wait241_t1_01_task_bmxgulhrk.txt | 3 | contains "WAIT_RESULT SEED1_DONE look_t1_1224214645"
C03 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\look_t1_1224214645.txt | 35 | contains "seed_scored seed=20261006"
C04 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\look_t1_1224214645.txt | 37 | contains "seed_written seed=20261006"
C05 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\look_t1_1224214645.txt | 61 | contains "JOURNAL 2026-12-24 21:26:02 accepted-20261006.done"
C06 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\look_t1_1224214645.txt | 17 | contains "16:34:31 reserve seed=20261006"
C07 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\look_t1_1224214645.txt | 18 | contains "16:34:31 seed_start seed=20261006"
C08 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\look_t1_1224214645.txt | 20 | contains "16:48:57 fit_end seed=20261006 fit=1 seconds=72.5"
C09 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\look_t1_1224214645.txt | 22 | contains "fit_end seed=20261006 fit=2 seconds=74.0"
C10 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\look_t1_1224214645.txt | 25 | contains "16:52:27 fit_end seed=20261006 fit=3 seconds=73.0"
C11 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\look_t1_1224214645.txt | 27 | contains "policy_end seed=20261006 fit=- seconds=0.6 policy=H_cv"
C12 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\look_t1_1224214645.txt | 29 | contains "17:28:21 policy_end seed=20261006 fit=- seconds=2152.8 policy=G_direct"
C13 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\look_t1_1224214645.txt | 54 | contains "COUNT policy_fit seed=20261006 policy=G_direct lines=25"
C14 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\look_t1_1224214645.txt | 31 | contains "17:54:09 policy_end seed=20261006 fit=- seconds=1547.9 policy=P_del"
C15 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\look_t1_1224214645.txt | 55 | contains "COUNT policy_fit seed=20261006 policy=P_del lines=25"
C16 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\look_t1_1224214645.txt | 33 | contains "21:25:44 policy_end seed=20261006 fit=- seconds=12695.4 policy=G_rank"
C17 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\look_t1_1224214645.txt | 51 | contains "COUNT policy_fit seed=20261006 policy=G_rank lines=25 sum_s=12662.8"
C18 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\look_t1_1224214645.txt | 34 | contains "21:25:44 policies_end seed=20261006 fit=- seconds=16494.4"
C19 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\look_t1_1224214645.txt | 35 | contains "21:25:45 seed_scored seed=20261006 fit=- seconds=17474.3"
C20 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\look_t1_1224214645.txt | 36 | contains "21:25:51 seed_private seed=20261006"
C21 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\look_t1_1224214645.txt | 37 | contains "21:26:00 seed_written seed=20261006"
C22 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\wait241_t1_01_task_bmxgulhrk.txt | 2 | contains "per_seed_s 17489 (4.86 h)"
C23 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\look_t1_1224214645.txt | 39 | contains "21:26:02 reserve seed=20261007"
C24 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\look_t1_1224214645.txt | 40 | contains "21:26:02 seed_start seed=20261007"
C25 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\look_t1_1224214645.txt | 42 | contains "fit_end seed=20261007 fit=1 seconds=72.4"
C26 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\look_t1_1224214645.txt | 44 | contains "fit_end seed=20261007 fit=2 seconds=73.8"
C27 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\look_t1_1224214645.txt | 47 | contains "fit_end seed=20261007 fit=3 seconds=73.0"
C28 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\look_t1_1224214645.txt | 50 | contains "21:46:07 policy_start seed=20261007 fit=- seconds=- policy=G_direct"
C29 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\look_t1_1224214645.txt | 41 | contains "21:41:28 fit_start seed=20261007 fit=1"
C30 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_estimate_02_run02_r08.txt | 8 | contains "JOINT+RESULT seconds 113.7"
C31 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\wait241_t1_01_task_bmxgulhrk.txt | 2 | contains "extrapolated end 2026-12-25 07:10"
C32 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\wait241_t1_01_task_bmxgulhrk.txt | 2 | contains "total from accepted 2026-12-24 16:29:43: 14.69 h (extrapolated, not measured)"
C33 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_R08_RULINGS_20261224.md | 7 | contains "参考值是 DenseTNT 实测 14.2 小时"
C34 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_estimate_02_run02_r08.txt | 9 | contains "hours 68.53 69.07"
C35 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_R08_RULINGS_20261224.md | 7 | contains "同一算法用 r08 的计时得 68.7 到 69.2 小时"
C36 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_estimate_02_run02_r08.txt | 2 | contains "formal_seconds_per_seed 53808"
C37 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_estimate_02_run02_r08.txt | 1 | contains "formal_seconds_per_seed 25843"
C38 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\look_t1_1224214645.txt | 4 | contains "05:17:06 13769332"
C39 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\look_t1_1224214645.txt | 5 | contains "CHILD 3933856 allowed=8,11,15-18,21-22 threads=9 rss_kib=13769332 vmhwm_kib=16555204"
C40 | line | T5\cl1329_keyan11\REPORT_GRANK_BOUND_20261224.md | 13 | contains "不超过 19,129,852 KiB（约 18.24 GiB）"
C41 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_look3_w1224_01.txt | 5 | contains "vmhwm_kib=16523268"
C42 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\look_t1_1224214645.txt | 68 | contains "MEM avail_kib=103549760 total_kib=131258000 swap_total_kib=0 swap_free_kib=0"
C43 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\look_t1_1224214645.txt | 69 | contains "BUSY_8_5S cpu8=1.00 cpu11=1.00 cpu15=1.00 cpu16=1.00 cpu17=1.00 cpu18=1.00 cpu21=1.00 cpu22=1.00"
C44 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\look_t1_1224214645.txt | 70 | contains "LOAD 8.53 6.52 7.34"
C45 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\look_t1_1224214645.txt | 66 | contains "EXIT none"
C46 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\look_t1_1224214645.txt | 67 | contains "CHILD_TXT_BYTES 5169"
C47 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\look_t1_1224214645.txt | 59 | contains "JOURNAL 2026-12-24 16:34:31 reserve-20261006.done"
C48 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\look_t1_1224214645.txt | 63 | contains "JOURNAL 2026-12-24 21:26:02 closed-20261006.done"
C49 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\look_t1_1224214645.txt | 65 | contains "JOURNAL 2026-12-24 21:26:02 reserve-20261007.done"
C50 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\look_t1_1224204637.txt | 50 | contains "[ssh_log] #11478 host=10.4.42.241 rc=0"
C51 | sha | T5\cl1329_keyan11\ndp_t1\r5\l241\wait241_t1_02.py | 85469083e156904c01d861cfa5820b7a29de933ab15027f008081bb81052d132
C52 | sha | T5\cl1329_keyan11\ndp_t1\r5\l241\test_wait241_t1_02.py | 90fb28531614bc40283c1a365dfc79fa610879ce46f7f6d052e4bf0b5811410a
C53 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\test_wait241_t1_02_run01.txt | 73 | contains "RESULT PASS cases 16 mismatches 0"
N01 | nocode | 分级说明，不断言代码
```
