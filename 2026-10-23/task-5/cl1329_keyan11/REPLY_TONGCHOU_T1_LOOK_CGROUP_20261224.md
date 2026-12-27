# 给统筹：T1 看一次、每小时查看已设、T1 的 cgroup

Tier 1 - 若有错，会误判 T1 的进度或误以为它不受内存紧张时结束进程的服务影响；都是只读，看错可以再看 [N01]。
Action: none

科研（11），Claude Code，写于 2026-12-24 19:52，台北时间。回您 12-24 的三件 [C01][C02][C03]。三件都只读，没有动任何进程。这一轮没有用 workflow，也没有用多代理。

## 一、新的正式结果

没有。T1 还在第一颗。

## 二、T1 现在（第 1 件；2026-12-24 19:46:53 只读看一次，241 记录 #11475）

1. **进程在**：外层链、外层记录、读本三个进程都在，已跑 3 小时 17 分 [C04]；读本只许用 8、11、15–18、21–22 号核，9 个线程 [C05]。
2. **走到第一颗 20261006 的 G_rank 第 13 次拟合**：
   - 主表 3 次拟合 16:47–16:52 跑完，每次约 73 秒 [C06][C07]。
   - 策略：H_cv 0.6 秒 [C08]；G_direct 25 次全完，17:28:21 结束，共 2,152.8 秒 [C09][C10]；P_del 25 次全完，17:54:09 结束，共 1,547.9 秒 [C11][C12]。
   - G_rank 17:54:09 开始 [C13]，到 19:40:05 已完成 12 次，合计 6,340.0 秒，平均每次约 528 秒 [C14]。
3. **内存**：读本常驻 13,847,196 KiB（约 13.2 GiB）；第一颗到现在的峰值 16,523,268 KiB（约 15.76 GiB）[C05]。这个峰值在每颗开始时清零重算，所以只代表第一颗。它低于起跑前推的上界 19,129,852 KiB [C15]，也低于 32 GiB 上限。整机 MemAvailable 108,173,972 KiB，总 131,258,000 KiB，**241 没有交换区** [C16]。
4. **负载**：这 8 个核 5 秒内忙 0.98–1.00 [C17]；loadavg 9.55 / 9.39 / 9.58 [C18]。最近在这 8 个核上、累计占用超过 5% 的别的进程：没有 [C19]。这个查法粗，只看进程最后落在哪个核。
5. **没有停报或出错记录**：日志 211 行，阶段名都在程序自己的名单里，没有 result 行 [C20]；journal 只有 begin、reserve-20261006 两条，各有 .done [C21]；exit.json 不在 [C22]；child.txt 5,169 字节 [C23]，与 r08 演练结束时一样 [C24]。
6. **外推（不是实测）**：G_rank 还剩 13 次，按前 12 次平均每次 528 秒，约 1.9 小时，**第一颗的拟合约 21:35 前后跑完**。第一颗目前比 r08 计时推的“每颗策略 22.63 小时”快得多 [C25]：例如 G_direct 实际 2,152.8 秒，那份推算是 25,843 秒 [C26]。原因我没查。正式的总时长等第一颗拟合跑完再报。

## 三、每小时查看（第 2 件）

- 照 S5 的样子在本机后台设了一个只读查看（任务 bmxgulhrk），19:49 起：第一次约 20:47，以后每 60 分钟一次，最多 48 次 [C27]。
- 每次在 241 上跑 formal_look_03.sh [C28]。只取阶段行的时间、阶段名、颗、拟合序号、秒数、策略名，以及 result 行的 status，不取其他字段；另看进程、内存、负载、journal 名、exit.json、child.txt 的大小（不看内容）。什么也不写，什么也不停。每次的输出都存在本机 t1w 目录。
- 下面任何一种就停下报您 [C29]：
  1. 读本进程不在了；
  2. 停报或出错记录：result 行、threads reset failed、不认识的阶段名、exit.json 出现、不认识的 journal 名、child.txt 不再是 5,169 字节；
  3. 第一颗 seed scored 出现：附总时长推算，口径是第一颗从开始到写完 × 再两颗，加 r08 实测的收尾 113.7 秒，标为外推；
  4. 另外，连看两次都看不到（隔 10 分钟重试一次）也停下报，那多半是网络断了。
- 本机用 19:46 的真实输出和 12 个单项改动测过，13 例全过 [C30][C31]。

## 四、T1 的 cgroup 与那个服务（第 3 件；#11476、#11477；查看程序 [C53]）

1. **T1 归哪**：三个进程都在 `/user.slice/user-1000090.slice/session-3718.scope`，就是起跑那次 ssh 登录的会话 scope [C32][C33]。
2. **那个服务**：是 systemd-oomd，在跑，开机启用 [C34][C35]；没有 earlyoom、nohang。
3. **它盯谁**：
   - 内存压力：只盯 6 个 cgroup，全是 `/user.slice/user-N.slice/user@N.service`，即各用户的 systemd 用户管理器 [C36]。设置来自 user@.service 的默认配置：压力超过 50% 就结束 [C37][C38]。
   - 交换用量：一个也不盯 [C39]。根 slice 是 ManagedOOMSwap=auto [C40]，241 也没有交换区 [C41]。
4. **结论：按现在的配置它管不到 T1。** T1 的 cgroup 和它的三级上层（user-1000090.slice、user.slice、根）都不在它盯的名单里 [C42]。按 systemd 的文档，systemd-oomd 只在它盯的 cgroup 底下挑要结束的；这一条我没在 241 上找文档核。
5. **现状**：T1 这个 cgroup 用了 20,030,070,784 字节，没有上限 [C43][C44]；内存压力 0.00，没有 oom 事件 [C45][C46]。
6. **看不到的**：本账号不在 adm、systemd-journal 组，读不到 systemd-oomd 的日志，所以它以前结束过谁、什么时候，这里看不到 [C47][C48][C49]。
7. **另一种风险**：内核自己的 OOM 开机以来 0 次 [C50]。它只在整机内存真用尽时才动手；T1 读本的 oom_score 是 736，同一 scope 里几乎不占内存的 bash 是 666 [C51][C52]。
8. 若管理员改了配置（例如给 user.slice 或会话加上 ManagedOOM），这个结论就要重看。
9. 这件为查 cgroup 和配置，读了 241 上任务目录以外的几处：T1 进程的 /proc、cgroup 文件、systemd 几个配置目录里的 .conf（不递归）、oomctl 的输出。都是这件点名要查的，只读。

## 五、实际卡点

没有。

## 六、时长

- 实测：起跑到现在约 3 小时 17 分，第一颗 3 个策略中做完 2 个半。
- 外推：第一颗的拟合约 21:35 前后跑完（见第二节第 6 条）。
- 不知道：第二、三颗会不会和第一颗一样快，以及别的用户的负载。正式推算等每小时查看在第一颗 seed scored 时报。

## 七、下一步

等每小时查看；出现上面任何一种就立刻报。

## 八、要您定的

没有。

```claims
C01 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_T1_HOURLY_CGROUP_20261224.md | 2 | contains "现在只读看一次 T1，报：进程在不在、走到第几颗第几次拟合、内存和负载。"
C02 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_T1_HOURLY_CGROUP_20261224.md | 3 | contains "像 S5 那样设一个每小时一次的只读查看，只取阶段行。"
C03 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_T1_HOURLY_CGROUP_20261224.md | 4 | contains "只报结果，不动进程。"
C04 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_look3_w1224_01.txt | 4 | contains "03:17:10 13760884"
C05 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_look3_w1224_01.txt | 5 | contains "CHILD 3933856 allowed=8,11,15-18,21-22 threads=9 rss_kib=13847196 vmhwm_kib=16523268"
C06 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_look3_w1224_01.txt | 19 | contains "16:47:44 fit_start seed=20261006 fit=1"
C07 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_look3_w1224_01.txt | 25 | contains "16:52:27 fit_end seed=20261006 fit=3 seconds=73.0"
C08 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_look3_w1224_01.txt | 27 | contains "policy_end seed=20261006 fit=- seconds=0.6 policy=H_cv"
C09 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_look3_w1224_01.txt | 29 | contains "17:28:21 policy_end seed=20261006 fit=- seconds=2152.8 policy=G_direct"
C10 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_look3_w1224_01.txt | 35 | contains "COUNT policy_fit seed=20261006 policy=G_direct lines=25 sum_s=2117.3"
C11 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_look3_w1224_01.txt | 31 | contains "17:54:09 policy_end seed=20261006 fit=- seconds=1547.9 policy=P_del"
C12 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_look3_w1224_01.txt | 36 | contains "COUNT policy_fit seed=20261006 policy=P_del lines=25 sum_s=1544.1"
C13 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_look3_w1224_01.txt | 32 | contains "17:54:09 policy_start seed=20261006 fit=- seconds=- policy=G_rank"
C14 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_look3_w1224_01.txt | 33 | contains "19:40:05 COUNT policy_fit seed=20261006 policy=G_rank lines=12 sum_s=6340.0"
C15 | line | T5\cl1329_keyan11\REPORT_GRANK_BOUND_20261224.md | 13 | contains "不超过 19,129,852 KiB（约 18.24 GiB）"
C16 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_look3_w1224_01.txt | 43 | contains "MEM avail_kib=108173972 total_kib=131258000 swap_total_kib=0 swap_free_kib=0"
C17 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_look3_w1224_01.txt | 44 | contains "BUSY_8_5S cpu8=0.98 cpu11=0.98 cpu15=1.00 cpu16=0.98 cpu17=0.98 cpu18=0.98 cpu21=0.98 cpu22=0.98"
C18 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_look3_w1224_01.txt | 45 | contains "LOAD 9.55 9.39 9.58"
C19 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_look3_w1224_01.txt | 46 | contains "OTHERS_ON_8 (pid user psr pcpu comm; last cpu seen, lifetime cpu share > 5)"
C20 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_look3_w1224_01.txt | 6 | contains "LOG lines=211"
C21 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_look3_w1224_01.txt | 40 | contains "JOURNAL 2026-12-24 16:34:31 reserve-20261006.done"
C22 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_look3_w1224_01.txt | 41 | contains "EXIT none"
C23 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_look3_w1224_01.txt | 42 | contains "CHILD_TXT_BYTES 5169"
C24 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s8_admin_01_call01.txt | 4 | contains "ADMIN 5169 child.txt"
C25 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_estimate_02_run02_r08.txt | 4 | contains "POLICIES_PER_SEED_S 81482 hours 22.63"
C26 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_estimate_02_run02_r08.txt | 1 | contains "POLICY G_direct seconds_1 5.015"
C27 | sha | T5\cl1329_keyan11\ndp_t1\r5\l241\wait241_t1_01.py | 3f6d8165ee349d1df23eb81ce1e974fd5f354ff199803c65e4bdf9f2e4b7855b
C28 | sha | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_look_03.sh | bba1494f1ab1c742f84dcbdceec20588a44955f2b4b4597d66010dea404b06e6
C29 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\wait241_t1_01.py | 4 | contains "Returns (prints one WAIT_RESULT line and exits) when:"
C30 | sha | T5\cl1329_keyan11\ndp_t1\r5\l241\test_wait241_t1_01.py | a6a3ccc6579c3e7df8060c97df5b8fdff2297d9d712195944407fb86cd3a774d
C31 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\test_wait241_t1_01_run01.txt | 48 | contains "RESULT PASS cases 13 mismatches 0"
C32 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_cgroup_look_01_call01.txt | 5 | contains "PROC 3933856 comm=python cgroup=0::/user.slice/user-1000090.slice/session-3718.scope"
C33 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_cgroup_look_01_call01.txt | 3 | contains "PROC 3933851 comm=bash cgroup=0::/user.slice/user-1000090.slice/session-3718.scope"
C34 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_cgroup_look_01_call01.txt | 37 | contains "/lib/systemd/systemd-oomd"
C35 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_cgroup_look_01_call01.txt | 41 | contains "enabled-link /etc/systemd/system/multi-user.target.wants/systemd-oomd.service"
C36 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_cgroup_look_02_call01.txt | 10 | contains "6 /user.slice/user-N.slice/user@N.service"
C37 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_cgroup_look_01_call01.txt | 67 | contains "ManagedOOMMemoryPressure=kill"
C38 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_cgroup_look_01_call01.txt | 68 | contains "ManagedOOMMemoryPressureLimit=50%"
C39 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_cgroup_look_01_call01.txt | 94 | contains "Swap Monitored CGroups:"
C40 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_cgroup_look_01_call01.txt | 45 | contains "ManagedOOMSwap=auto"
C41 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_cgroup_look_01_call01.txt | 93 | contains "Swap: Used: 0B Total: 0B"
C42 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_cgroup_look_01_call01.txt | 96 | contains "OTHER_PATHS Memory Pressure Monitored CGroups: 6"
C43 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_cgroup_look_01_call01.txt | 8 | contains "memory.current 20030070784"
C44 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_cgroup_look_01_call01.txt | 9 | contains "memory.max max"
C45 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_cgroup_look_01_call01.txt | 15 | contains "memory.pressure some avg10=0.00 avg60=0.00 avg300=0.00"
C46 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_cgroup_look_01_call01.txt | 14 | contains "oom 0 oom_kill 0 oom_group_kill 0"
C47 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_cgroup_look_02_call01.txt | 2 | contains "GROUPS users wayside undergraduate"
C48 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_cgroup_look_02_call01.txt | 4 | contains "Hint: You are currently not seeing messages from other users and the system."
C49 | sha | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_cgroup_look_02.sh | 14e7a1a53d066be8483d52c32f031e02f3701279ff33ce48dc012ba0a4370bb6
C50 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_cgroup_look_01_call01.txt | 101 | contains "VMSTAT oom_kill 0"
C51 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_cgroup_look_01_call01.txt | 5 | contains "oom_score=736 oom_score_adj=0"
C52 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_cgroup_look_01_call01.txt | 3 | contains "oom_score=666 oom_score_adj=0"
C53 | sha | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_cgroup_look_01.sh | f5a1729517b9c3202f3323de16b0b6059b22d7ecacd2288ddd2acf5dde211210
N01 | nocode | 分级说明，不断言代码
```
