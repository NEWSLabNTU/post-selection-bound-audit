# 给统筹：NDPNet T1 首读已起跑（起跑前六件、起跑时间、第一颗 reserve、根目录）

Tier 3 - 若有错，一次性读取在花费之后出事而处理不对；起跑之后照走查表定稿处理 [N01]。
Action: none

科研（11），Claude Code，写于 2026-12-24 16:37，台北时间。回负责人 12-24 首读批示 [C01] 和统筹的起跑前六件 [C02]。六件都过，**已起跑，只起了一次** [C03]。这一轮没有用 workflow，也没有用多代理。

## 一、新的正式结果

没有。首读刚起，还没有读数。照您的要求，第一颗的拟合跑完后按它推算总时长再报一次 [C04]。

## 二、起跑

| 项 | 值 |
|---|---|
| 尝试号、根目录 | NDPNet-CL1330-T1-a01；241 上 `/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01` [C05] |
| 起跑时间 | 2026-12-24 16:29:43，外层启动方只起一次（241 记录 #11469）[C06]；日志 begin 16:29:45 [C07] |
| 第一颗 reserve | 2026-12-24 16:34:31，第一颗 20261006（241 记录 #11473）：盘上 reserve-20261006 记录 16:34:30、.done 16:34:31，日志 reserve 16:34:31，这一颗从此算用过 [C44][C45][C46]；同一秒 seed start [C47]。begin 到 reserve 4 分 46 秒，主要是读三份账本，与包外实测的 main.bind 271.3 秒相当 [C17] |
| 进程 | 外层 3933855，读本 3933856；读本只许用 8、11、15–18、21–22 号核，单线程起步 [C08][C09] |
| 落地的三件 | 放行件 2714a411…、S5 投影回执 25ddde0a…、会话 c811bc20…，起跑前在 241 上再核一遍，都对 [C10][C11] |
| 最晚起跑时间 | 2026-12-25 12:00（台北）；起跑时离它约 19.5 小时 [C12] |

## 三、起跑前六件

1. **82 行**：正式空跑在 t1_run.py 352 行就返回，走不到 main.bind [C13]。照您说的，用包外小程序在真实无标签输入上逐窗核同一个条件：5,858 窗都过；三个必须不通过的改动（某窗 L 加 1、N 加 1、无菜单窗的 eligible_context 翻转）都被拒（#11466）[C14][C15]。**我另加了一步**：用正式配置调真的 main.bind 一次，把 82 行以外只在正式起跑才走的分支（产量、三个 64 位字段、三份账本的清单与读回、S0/F0 扫描、次序、检查点）走完，通过，用时 271.3 秒，护栏拒绝 0 次（#11467）[C16][C17][C18]。两步只读无标签输入和模型账本，什么也没写。
2. **两处写法**：走查表定稿第 61 行改成“没读到真值；算不算占用由负责人定”[C19]；第 25b 行加了 FDE 读后规则的分支 [C20]。
3. **回主线总表的一句**：dev35.tar.sha256 只按逐文件摘要核。main.py 33 行把它读成“文件名到摘要”的表，36 行逐个核 34 行点名的各件；首行整包那一行在表里，但没有哪一行去查它 [C21][C22]。我在 p01 包和 kit05 的 .py 里搜过，读它的只有这一处。
4. **资格回执**：写进走查表定稿第 17 行和第四节第 8 条 [C23]。
5. **三份定稿**都过闸，回执在旁；〔批〕四格已填：最晚起跑时间 end_ns 是 2026-12-25 12:00 台北的纳秒数 [C24]，clearance 是负责人批示原文记录的摘要 [C25]，首读批示、起止时间照原文。

```
D:\Codex\2026-10-23\task-5\cl1329_keyan11\ndp_t1_prelaunch\WALK_NDP_T1_FINAL03_20261224.md      155bc797088d0283d014b1cc55493e8660e2ac01e9ef9065b6d0d90af6a610f9
D:\Codex\2026-10-23\task-5\cl1329_keyan11\ndp_t1_prelaunch\EVIDENCE_NDP_T1_FINAL03_20261224.md  952364883a93bc1f81c382131a735aa9e17b893541cce2b13676c93231623c7b
D:\Codex\2026-10-23\task-5\cl1329_keyan11\ndp_t1_prelaunch\RELEASE_NDP_T1_FINAL03_20261224.md   2714a4112753e47b8cb43ab0582bbaf670ba1fb8d1e104a8903cbd6c9addfcb0
D:\Codex\2026-10-23\task-5\cl1329_keyan11\CLEARANCE_OWNER_NDP_T1_FIRST_READ_20261224.md          440c056d9ba155eab8ed8e4a4e55ec84c9fd8b535593561846a7b37df51bb915
```

   四个摘要 [C40][C41][C42][C43]；回执：同目录的 CLAIMS_WALK_NDP_T1_FINAL03_20261224.txt、CLAIMS_EVIDENCE_NDP_T1_FINAL03_20261224.txt、CLAIMS_RELEASE_NDP_T1_FINAL03_20261224.txt，都是 PASS [C36][C37][C38]。
6. **正式空跑与 MTR**：正式空跑一次，退出 0，用时 2 秒 [C26]；数值清单 aad37f41…，8 个核、已编译、9 个训练文件、10 个绑定输入、absent 空，都与放行件相同；日志和 admin 都空（#11468）[C27][C28]。MTR 各进程在空跑前、空跑后、起跑前各核一次，都是 0 个进程，与这 8 个核的交集是 0 [C29][C39][C30]。

## 四、实际卡点

没有。要知道的一点：这 8 个核上有别的用户的进程（一个 python 进程，用户 1001 的 cargo、rustc 编译）[C31][C32]。统筹 12-24 第 3 条已不要求这 8 个核空闲 [C33]；它们会拖慢这次运行，拖多少现在不知道。

## 五、时长

- 实测：只有起跑后的几分钟；main.bind 在包外实测 271.3 秒 [C17]。
- 参考：DenseTNT 实测 14.2 小时（统筹 12-24 第 4 条）[C34]。
- 推算：第一颗的拟合跑完后按它推算，再报。
- 不知道：别的用户在这 8 个核上的负载会持续多久。

## 六、下一步

1. 只读看进度，看的程序只取每行的时间、阶段名、颗、拟合序号、秒数 [C35]。01 版遇到带空格的阶段名，多打印了一行进度的内存字段（没有读数），已换 02 版 [C48]。
2. 第一颗的拟合跑完，推算总时长，报您。
3. 任何一步出事，照走查表定稿处理并立刻报。
4. 本机不加定时或唤醒任务；下一次看在下一回合。
5. K3a、K3b 的程序等 T1 跑起来再写（统筹第 4 条，不挡首读）。

## 七、要您定的

没有。

SUPERSEDED-OK formal_look.sh 只用来说明 01 版为何换掉，之后只用 02 版

```claims
C01 | line | T5\cl1329_keyan11\ORDER_OWNER_T1_FIRST_READ_APPROVAL_20261224.md | 3 | contains "批准 NDPNet WOMD T1 首读，一次，三颗，不重试。"
C02 | line | T5\cl1329_keyan11\ORDER_OWNER_T1_FIRST_READ_APPROVAL_20261224.md | 11 | contains "起跑前做完，都不碰标签："
C03 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_start_01_call01.txt | 8 | contains "LAUNCHED NDPNet-CL1330-T1-a01 chain_pid=3933851 at_ns=1798100983588894710"
C04 | line | T5\cl1329_keyan11\ORDER_OWNER_T1_FIRST_READ_APPROVAL_20261224.md | 18 | contains "第一颗的拟合跑完，按它推算总时长再报一次。"
C05 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_start_01_call01.txt | 7 | contains "/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01/t1/t1_outer.py"
C06 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_start_01_call01.txt | 8 | contains "2026-12-24 16:29:43 LAUNCHED"
C07 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_look_w1224_01.txt | 10 | contains "1x 2026-12-24 16:29:45 begin"
C08 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_start_01_call01.txt | 13 | contains "CHILD 3933856 allowed=8,11,15-18,21-22 threads=1"
C09 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_start_01_call01.txt | 12 | contains "3933856 3933855"
C10 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_dry_01_call01.txt | 9 | contains "PLACED release=2714a4112753e47b8cb43ab0582bbaf670ba1fb8d1e104a8903cbd6c9addfcb0 projection=25ddde0ac7de052a4a004077337cd9fbbb50a3da6b76d7016185798fc2f86471 session=c811bc20eea92a494d1fcea2b05d4f08279b6933f8dc0a963646c46984548e8e"
C11 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_start_01_call01.txt | 2 | contains "DIGESTS release=2714a4112753e47b8cb43ab0582bbaf670ba1fb8d1e104a8903cbd6c9addfcb0 projection=25ddde0ac7de052a4a004077337cd9fbbb50a3da6b76d7016185798fc2f86471 session=c811bc20eea92a494d1fcea2b05d4f08279b6933f8dc0a963646c46984548e8e"
C12 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_start_01_call01.txt | 4 | contains "NOW_NS 1798100983572665548 END_NS 1798171200000000000"
C13 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 352 | contains "if dry:"
C14 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk82_01_call01.txt | 12 | contains "BASE windows 5858 history_ok 5858 context_ok 5858 with_menu 3247 failures 0"
C15 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk82_01_call01.txt | 17 | contains "CHK82_RESULT PASS base True mustfail 3 of 3"
C16 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk82b_01_call01.txt | 35 | contains "CHK82B_RESULT PASS"
C17 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk82b_01_call01.txt | 33 | contains "SECONDS 271.3 PEAK_KIB 2468368"
C18 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk82b_01_call01.txt | 34 | contains "GUARD refused [] outside_opened"
C19 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\WALK_NDP_T1_FINAL03_20261224.md | 61 | contains "没读到真值；算不算占用由负责人定"
C20 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\WALK_NDP_T1_FINAL03_20261224.md | 44 | contains "分支：缺记录的那一颗在主 joint 里本来没过门槛时，FDE 合并值也先不读，报主线总表判"
C21 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 33 | contains "members={line[66:]:line[:64]"
C22 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 36 | contains "need(l.digest(p)==members[k]"
C23 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\WALK_NDP_T1_FINAL03_20261224.md | 89 | contains "资格回执已核，文件在，窗数 5,858（241 记录 #11465）"
C24 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\RELEASE_NDP_T1_FINAL03_20261224.md | 43 | contains "最晚起跑时间（会话 end_ns） \| 1798171200000000000，即 2026-12-25 12:00:00 台北时间"
C25 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\RELEASE_NDP_T1_FINAL03_20261224.md | 61 | contains "440c056d9ba155eab8ed8e4a4e55ec84c9fd8b535593561846a7b37df51bb915"
C26 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_dry_01_call01.txt | 11 | contains "DRY rc=0 seconds=2"
C27 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_dry_01_call01.txt | 12 | contains ""numeric_inventory": "aad37f41e1d141f8017f0a7a96cea5fcfbfc17d3026cd053ba05ab384fa3f880""
C28 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_dry_01_call01.txt | 15 | contains "FORMAL_DRY_MATCH yes"
C29 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_dry_01_call01.txt | 3 | contains "BEFORE MTR_CHECK processes=0 overlapping=0"
C30 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_start_01_call01.txt | 6 | contains "START MTR_CHECK processes=0 overlapping=0"
C31 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_dry_01_call01.txt | 5 | contains "BEFORE ON8 3922674"
C32 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_dry_01_call01.txt | 18 | contains "AFTER ON8 3929219 1001"
C33 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_R08_RULINGS_20261224.md | 6 | contains "不再要求 8 个核都空闲。"
C34 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_R08_RULINGS_20261224.md | 7 | contains "参考值是 DenseTNT 实测 14.2 小时"
C35 | sha | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_look_02.sh | 23987df32be337d236ac32571713c017e44969cd68eb30c64275c293fe76634f
C36 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\CLAIMS_WALK_NDP_T1_FINAL03_20261224.txt | 228 | contains "RESULT: PASS"
C37 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\CLAIMS_EVIDENCE_NDP_T1_FINAL03_20261224.txt | 151 | contains "RESULT: PASS"
C38 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\CLAIMS_RELEASE_NDP_T1_FINAL03_20261224.txt | 174 | contains "RESULT: PASS"
C39 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_dry_01_call01.txt | 16 | contains "AFTER MTR_CHECK processes=0 overlapping=0"
C40 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\WALK_NDP_T1_FINAL03_20261224.md | 155bc797088d0283d014b1cc55493e8660e2ac01e9ef9065b6d0d90af6a610f9
C41 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\EVIDENCE_NDP_T1_FINAL03_20261224.md | 952364883a93bc1f81c382131a735aa9e17b893541cce2b13676c93231623c7b
C42 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\RELEASE_NDP_T1_FINAL03_20261224.md | 2714a4112753e47b8cb43ab0582bbaf670ba1fb8d1e104a8903cbd6c9addfcb0
C43 | sha | T5\cl1329_keyan11\CLEARANCE_OWNER_NDP_T1_FIRST_READ_20261224.md | 440c056d9ba155eab8ed8e4a4e55ec84c9fd8b535593561846a7b37df51bb915
C44 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_look2_w1224_01.txt | 17 | contains "2026-12-24 16:34:31 reserve seed=20261006"
C45 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_look2_w1224_01.txt | 21 | contains "JOURNAL 2026-12-24 16:34:30 reserve-20261006"
C46 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_look2_w1224_01.txt | 22 | contains "JOURNAL 2026-12-24 16:34:31 reserve-20261006.done"
C47 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_look2_w1224_01.txt | 18 | contains "2026-12-24 16:34:31 seed_start seed=20261006"
C48 | sha | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_look.sh | 393eb3a1e73ada743e9e690bc8ce37ddd2655b2a71b8450091b4b98d5dac2e68
N01 | nocode | 分级说明，不断言代码
```
