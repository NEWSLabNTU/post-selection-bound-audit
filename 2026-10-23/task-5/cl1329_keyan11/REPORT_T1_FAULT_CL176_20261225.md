# 给统筹：NDPNet T1 首读在 joint 一步被 CL176 的“正向并列须为零”停下

Tier 3 - 三颗真值都已读过，若处理不当会白费这一次读取或在看过之后改登记规则；原目录不动、只读，处理方式待您和主线总表定 [N01]。
Action: none

科研（11），Claude Code，写于 2026-12-25 08:52，台北时间。照您“花费之后的照走查表处理并立刻报”[C01]：走查表没有这一种情况的行，所以只报，不做任何补救。这一轮没有用 workflow，也没有用多代理。

## 一、新的正式结果

没有。三颗都读了、都打了分、私表都写了，但跨颗的 joint 没算完，主表 joint.json 没写出；判读程序只出一行“no joint.json”[C02]，primary、supplement 都没交。restricted 里的文件我一个也没打开，下面只用名字和大小。

## 二、起止（实测）

- **起跑**：2026-12-24 16:29:43。
- **结束**：2026-12-25 08:32:39，result 记 fault [C03]。外层退出码 1，历时 57,777 秒，约 16.05 小时；最大常驻 16,585,956 KiB [C04]。
- **三颗**：
  - 20261006：16:34:31 到 21:26:00。
  - 20261007：21:26:02 到 04:42:01。
  - 20261008：04:42:11 到 08:31:12 [C05]；08:31:22 登记 [C06]。
  - 三颗的 reserve、accepted、closed 都有 .done [C07][C08]；程序记的已用是三颗 [C09]。
- **各颗峰值**：16,952,528,896、16,984,018,944、16,984,018,944 字节（≤ 15.82 GiB）[C10]，都低于起跑前推的上界和 32 GiB。
- **joint**：08:31:54 开始 [C11]，45 秒后停下。
- **FDE 的 joint**：照走查表第 25b 行在收尾时写出，08:32:38，3,599 字节 [C12]；没读。

## 三、实际卡点

1. **停在哪**：`womdr.common.Stop`，代号 cl176_positive_tie [C13][C14]，抛出处是 wrappers.py 422 行的 cl176_run [C15][C16]。文字是代码里写死的：“positive tied swap maximum (CL176 requires zero, even at L=1)”[C16]。
2. **调用链**：main.py 410 行 joint() [C17] → 309 行 `out["extension"]=projected.joint(...)` [C18] → projected.py 226 行 pair 里调 cl176_run [C19]。
3. **规则**：某窗的交换增益矩阵里，正的最大值若由不止一个位置同时取到，就记一个正向并列（wrappers.py 360–362 行）[C20]；只要有一个，就整步停下 [C16]。这个矩阵要用真值才算得出来。
4. **为什么主表也没写出**：主表在 joint() 返回之后才写盘（main.py 416–417 行）[C21]。扩展部分在 joint() 里面就停了，所以 joint.json 和 restricted_summary.json 都没写出。
5. **走查表没有这一行，这是我起跑前的漏项**：三份定稿里都没有 CL176、并列这一条 [C22][C23][C24]。起跑前本该把“会结束整次运行的登记停止”逐条列出，并在读之前做它的无标签暴露检查。例如同一窗里候选的存储预测完全相同时，不论真值都会并列。这一条我没有列，也没有查。
6. **出错位置本身带有部分结果信息**：这一步走不走得到与各颗门槛结果有关。我没有往下推，也没写进任何记录。请主线总表判读时知悉。

## 四、剩余时间

运行已结束，241 上没有在跑的 T1 进程 [C25]；每小时查看也已停 [C26]。

## 五、下一步

- **已做**：只读看了 result.json 的状态、阶段、异常类型和回溯位置（数字全遮），以及 restricted 的文件名和大小 [C27]。
- **没做**：
  - 没补做 joint：t1_rejoin2 是给主表写出之后补充表出错用的 [C28]，这里照原代码再算一次会在同一处停下；
  - 没导出，没补访问日志，没删任何东西；
  - 原目录保持原样。
- **建议先做一件不碰真值的事**：在 NDPNet 这次用的无标签候选输入里，数同一窗内存储预测完全相同的候选有多少窗。它能分开两种情况：
  - 并列是候选构造本身带来的，不论真值都会出现；
  - 并列只在看了真值之后才碰巧出现。
  
  只读输入，不开 restricted。您点头就做。

## 六、要您定的

1. **这个停止怎么处理**（主线总表判）。我的意见分四点：
   - **决定与方法**：先做上面那件无标签检查；再由主线总表定 CL176 这条规则在 T1 扩展部分怎么处置。若定为可以补算，就在新的旁目录从盘上三颗私表重算 joint，原目录只读，不再读真值。
   - **理由**：三颗的读取已经花掉，结果都在盘上；joint 是确定的计算，重算不花新的读取；停下的是扩展部分，不是主表本身。
   - **风险**：这是在规则触发之后才改规则，属于事后改动，必须披露。若无标签检查显示没有重复候选，并列就更像真值带来的结果，那就更不该改规则。
   - **另一种做法**：照原规则把 T1 记为“三颗已读、joint 未出”，到此为止。
2. **访问日志怎么写**：三颗都读了，joint 没出。等您定措辞后再补。

```claims
C01 | line | T5\cl1329_keyan11\ORDER_OWNER_T1_FIRST_READ_APPROVAL_20261224.md | 19 | contains "任何一步不符：没花费的停下报我；花费之后的照走查表处理并立刻报。"
C02 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_fault_look_01_call01.txt | 77 | contains "judge ok False lines 1 ['no joint.json']"
C03 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\look_t1_1225084605.txt | 81 | contains "2026-12-25 08:32:39 result seed=- fit=- seconds=- policy=- steps=- status=fault"
C04 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\look_t1_1225084605.txt | 114 | contains ""elapsed_ns": 57777145608163, "end_ns": 1798158760765889386, "maxrss_kib": 16585956, "pid": 3933856, "rc": 1"
C05 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\look_t1_1225084605.txt | 78 | contains "2026-12-25 08:31:12 seed_written seed=20261008"
C06 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\look_t1_1225084605.txt | 79 | contains "2026-12-25 08:31:22 accepted seed=20261008"
C07 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\look_t1_1225084605.txt | 113 | contains "JOURNAL 2026-12-25 08:31:22 closed-20261008.done"
C08 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_fault_look_01_call01.txt | 55 | contains "journal ['begin', 'reserve-20261006', 'accepted-20261006', 'closed-20261006', 'reserve-20261007', 'accepted-20261007', 'closed-20261007', 'reserve-20261008', 'accepted-20261008', 'closed-20261008']"
C09 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_fault_look_01_call01.txt | 56 | contains "spent [20261006, 20261007, 20261008]"
C10 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_fault_look_01_call01.txt | 59 | contains "seed_peaks {'20261006': 16952528896, '20261007': 16984018944, '20261008': 16984018944}"
C11 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\look_t1_1225084605.txt | 80 | contains "2026-12-25 08:31:54 joint_start"
C12 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_fault_look_01_call01.txt | 35 | contains "f 3599 2026-12-25_08:32:38 endpoint_aggregates/joint.json"
C13 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_fault_look_01_call01.txt | 49 | contains "error Stop"
C14 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_fault_look_01_call01.txt | 54 | contains "womdr.common.Stop: cl###_positive_tie: positive tied swap maximum"
C15 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_fault_look_01_call01.txt | 52 | contains "womdr/wrappers.py", line 422, in cl176_run"
C16 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\wrappers.py | 422 | contains "raise Stop('cl176_positive_tie', 'positive tied swap maximum (CL176 requires zero, even at L=1)')"
C17 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 410 | contains "j=joint(cfg["model"],products,parts)"
C18 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 309 | contains "out["extension"]=projected.joint(name,products,matrix=M)"
C19 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\projection\projected.py | 226 | contains "r176 = WR.cl176_run(A172,a,b,"
C20 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\wrappers.py | 362 | contains "chk['positive_ties'] += 1"
C21 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 416 | contains "(out/"joint.json").write_bytes(encode(j))"
C22 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\WALK_NDP_T1_FINAL03_20261224.md | 155bc797088d0283d014b1cc55493e8660e2ac01e9ef9065b6d0d90af6a610f9
C23 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\EVIDENCE_NDP_T1_FINAL03_20261224.md | 952364883a93bc1f81c382131a735aa9e17b893541cce2b13676c93231623c7b
C24 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\RELEASE_NDP_T1_FINAL03_20261224.md | 2714a4112753e47b8cb43ab0582bbaf670ba1fb8d1e104a8903cbd6c9addfcb0
C25 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\look_t1_1225084605.txt | 2 | contains "CHILD none"
C26 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\wait241_t1_02_task_b1vvds1dp.txt | 2 | contains "WAIT_RESULT STOP_OR_ERROR look_t1_1225084605"
C27 | sha | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_fault_look_01.sh | 1f6e74af47ea9cc4bfc922f6c403ddd10ad6713120f8ca2026ebacdb8cf5684d
C28 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\WALK_NDP_T1_FINAL03_20261224.md | 42 | contains "t1_rejoin2 可在新的旁目录补做"
N01 | nocode | 分级说明，不断言代码
```
