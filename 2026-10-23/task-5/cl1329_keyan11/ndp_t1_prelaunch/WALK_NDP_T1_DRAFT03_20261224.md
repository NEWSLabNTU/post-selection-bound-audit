# NDPNet T1 首读走查表（草稿 03）

Tier 3 - 若有错，T1 的一次性真值读取可能在花掉之后失败，或读完才发现缺一项；首读批准之前都能改正 [N01]。
Action: none

科研（11），Claude Code。2026-12-24 起稿，台北时间。照补充三第三节第一条：换成新入口、32 GiB 和新工具包，标明哪一步由这一次走过 [C01]。**这是草稿，不是放行，也不是首读批准。** 没有读真数据；241 上只跑了演练，用自造真值，读数不看。

**本稿取代草稿 02（WALK_NDP_T1_DRAFT02_20261223.md，见 [C02]）里下面列出的各行和第三、五节。没有列出的行照草稿 02；草稿 02 没有列出的照草稿 01。**

**本表新增的简称。**
- kit05：现在的 T1 工具包，清单 ad788ba1… [C03]。与 r03、r04 用的 kit03 相比，入口 entry35 换成 entry37（并多一件 seal37），原端 t1_run 从 r5b 换成 r7 [C04][C05]；其余各件逐字节相同 [C06]。与 r07 用的 kit04 相比，只差 entry37、seal37、t1_run r7 三件。
- kit04：r07 用的工具包，入口 entry36、先封 seal36、t1_run r6 [C38]。
- r03、r04：12-23 晚上 241 上的两份短步数整链（策略步数 1、2、3），r03 带增补，r04 拿掉增补，都用 kit03 [C07][C08]。
- r07：12-24 在 241 上的带先封整链，kit04、32 GiB、带增补、短步数、照留计时 [C09]。跑完，rc 0；三颗的先封都被 seal36 拒掉 [C39][C40]。
- r08：同 r07，换 kit05 [C41]。跑完，rc 0；三颗都在策略训练之前封上，比对都相同，验收七行全过 [C52][C53]。统筹 12-24 批准用 entry37 代替补充三点名的 entry36 [C67]。

## 一　改动的行

E 指 entry37.py；R 指 t1_run.py（r7）；P 指 seal37.py。其余简称同草稿 02。

| 步 | 做什么（进程，文件:行） | 读什么 | 留给下一步 | 会在哪里失败；花费前还是后 | 失败丢什么 | 哪次跑过 |
|---|---|---|---|---|---|---|
| 1 | R 的会话检查：正式号的格式、8 个核且不含 0、1、3、策略训练 8 个线程、正式内存上限 32 GiB、正式时策略步数 null 和计时步数 0 [C10][C11][C12][C13]；正式时再核放行件摘要 [C14] | 会话文件、放行件 | 同草稿 02 | 任一不过退出 2，日志什么也不写；花费前 | 无 | 演练模式的各项：r03、r04、r07、r08 [C54]。**正式模式那几项（放行件摘要、正式外部字段、32 GiB 写死、步数 null）没有跑过**，都在 begin 之前，不过只是退出 2 |
| 2 | R 绑 8 个核，torch 线程 1，再调 E 的 version() 并导入 P 等各模块，核各模块都在工具包目录 [C15][C16][C17] | 部署树里的代码 | 读本各模块和 P 已载入 | 摘要或位置不符；花费前 | 无 | 这条路 r07 用 entry36 在 241 上走过；entry37 本机走查 r13q 走过 [C42]，241 上 r08 走过 [C54]；其余各件 r03、r04、r07 |
| 3 | 同草稿 02；另：数值清单的摘要随 8 个核的编号而变（环境记录写着核号）[C18][C19] | 同草稿 02 | 同草稿 02 | 同草稿 02 | 无 | r03、r04、r07、r08（r07 的核与摘要见放行件草稿第三节；r08 换了一组核，算出的摘要与 r07 的不同 [C68]）；正式比对的三处同草稿 02，未跑 |
| 12a（新） | **先封。** 每颗主表评完、策略训练开始之前，P 在 policies.run 的入口把本颗的三件写到 `restricted/early_seal/<颗>/`，再写 SEAL.json；正式写完后比对，写 compare.json [C20][C21]。写之前查每一件不含坐标和逐帧误差；每行的物体编号列表 `slots`、`outside` 全是整数时放过 [C43] | 内存里本颗的行和主表 | 每颗五个文件 | 每一步都接住异常，只记在日志里，不往外抛；策略训练和之后各步照常 [C22] | 只丢先封件；正式结果不受影响 | 失败这一支：241 上 r07 三颗都在写之前被 seal36 拒掉，只记了缺口，后面照常跑完，正式写出与 r03 逐字节相同 [C39][C44]。成功这一支：本机 seal37 测试好、坏各一次，都过 [C23][C24]；241 上 r08 三颗都封上，比对都相同，都在第一次策略训练之前 [C52][C55]；先封件里查不到坐标和逐帧误差 [C56] |
| 17 | 每颗写完后的峰值：先封把本颗逐窗内容在内存里复制一份，峰值要重报 [C25] | — | — | 超过 32 GiB 时，读本自己的内存检查会让该颗失败；花费后 | 该颗 | r03、r04 的峰值 15,988,109,312 字节、15,972,302,848 字节 [C26][C27]；r07 16,984,809,472 字节，但先封没写出 [C45]；r08 16,974,884,864 字节，先封写了盘，仍在 22,372,084 KiB 之下 [C57] |
| 24 | 收货：同草稿 02；导出 ndpx3 只读它点名的文件，不读 early_seal [C28] | joint.json 等 | — | 只读 | 无 | 本机自造数据；241 r07 上用真导出程序跑过一次，只开了它点名的输入，没有一件在 early_seal 下，但那次没有先封件，塞进取回件的检查没法做 [C46]；r08 上导出程序只开了它点名的 10 件输入，没有一件在 early_seal 下，四种塞入都被拒 [C58][C59] |

## 三　241 整链演练

- **r03、r04（12-23 晚上，kit03）**：两份都跑完，三颗都 reserve、accepted、closed，主表、补充表、complete 都在 [C29][C30]。r03 的合并判读通过，两行；r04 拿掉增补，合并投影单独报失败（reading 阶段，文件不存在），照设计 [C31][C32][C33]。
- **r05、r06（12-24 凌晨）**：r05 没有起跑：我的起跑脚本把 MTR 的 tee 也算成 MTR 进程，凑不出 8 个空闲核，按设计退出 6 [C37]；r06 起跑后按 S5 变慢的规定停下，已报 [C34]。两个目录照原样留着。
- **r07（12-24，kit04）**：负责人 07:04 裁定现在就续跑，不等 S5 [C35]。起跑前量 S5 三路 10 分钟作底，起跑后每 20 分钟量一次 10 分钟平均，连续两次低于底的 0.70 倍就停我自己这一份 [C35]。07:21:43 起跑 [C47]，四次量的都在底之上 [C48]，08:51:05 跑完 [C49]，退出码 0 [C50]。三颗的先封都被我自己的 seal36 拒掉：它把每行恰好 30 个元素的物体编号列表 `slots`、`outside` 当成了坐标 [C39][C40]。改成 seal37，换新号 r08。
- **r08（12-24，kit05）**：09:09:49 送出，守候脚本照 r07 的规矩；送出时只有 1 个可用的空闲核，就在 241 上每 10 分钟再试 [C51]。09:30 凑齐 8 个核（2、4、5、6、7、11、14、16）、量完底 0.936 [C60]，09:33:42 起跑 [C61]；三次检查有一次低于底的 0.70 倍，没有连续两次，没停 [C62]；10:53:44 整链结束，rc 0 [C63][C64]。验收七行全过 [C53]。

## 五　放行前仍开着的

- 第 10a 步（正式真值来源）：同草稿 02，没有在任何演练里跑过。
- 第 1、3 步的正式比对：同草稿 02，在花费前，失败只是退出 2。
- 核清单与数值清单摘要：统筹 12-24 批定写死 r07 的 8 个核和摘要 aad37f41…，正式 --dry 算出的不同就停 [C65]。kit05 下这组核的摘要还没在 241 上算过，正式 --dry 是第一次实测；放行件草稿第三、五节已照写 [C36]。
- 起跑条件：统筹 12-24 改成 S5 已收货并经统筹验收、MTR 已让出这 8 个核、内存和磁盘够，不再要求 8 个核都空闲 [C66]。
- 登记里的 K3a、K3b 跨颗转移：同草稿 02，程序还没写。

```claims
C01 | line | T5\cl1338_ndp_t1_prep\SUPP03_NDP_T1_WALK36_AND_C_DRIVE_20261224.md | 37 | contains "走查表和证据清单出第三稿：换成 entry36、32 GiB 和新工具包"
C02 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\WALK_NDP_T1_DRAFT02_20261223.md | 365fbc60c4ad59f18e19328dd8e35dcc4d08a09d5a186a8186aab29d67899280
C03 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\FILES.json | ad788ba155265eb8c74ba2f0284a59800352fbb469db9f550aaabdaa18576af6
C04 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit03\t1\entry35.py | 3c9bb7a2a511ee4e0931fc2e03024625081d38f72c05fb95fd16082d593deb84
C05 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | f7dc4997500222aeab05f7dd12fa00f9a0d4e3e4b4fac815f02d54ae7e462806
C06 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit03\t1\t1_site.py | 5e1ee5e0fc25201fdeb60917b8c156e11014ab1186b57c624ff1f51522390b0b
C07 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s_admin_01_call01.txt | 3 | contains "F attempt "NDPNet-T1-REHEARSAL-r03""
C08 | line | T5\cl1338_ndp_t1_prep\SUPP01_NDP_T1_RUNTIME_20261223.md | 24 | contains "只把策略训练的步数换成本机快版用过的 1、2、3"
C09 | sha | T5\cl1329_keyan11\ndp_t1\r5\l241\run_t1s7_01.sh | b805920cded3fc2f8a7a64d5a45c8d5ac276a524aed9c7f35adca47db477750c
C10 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 166 | contains "and c == sorted(set(c)) and not set(c) & set(S5_CPUS), 'cpus')"
C11 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 167 | contains "need(s['policy_threads'] == POLICY_THREADS, 'policy threads')"
C12 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 66 | contains "FORMAL_BYTES = 34359738368"
C13 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 170 | contains "need(s['worker_bytes'] == FORMAL_BYTES and s['policy_steps'] is None and s['timing_steps'] == 0,"
C14 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 233 | contains "need(sha((root / 'launch/RELEASE.md').read_bytes()) == s['release_sha256'], 'release file')"
C15 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 259 | contains "os.sched_setaffinity(0, set(s['cpus']))"
C16 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 265 | contains "code_map, header = t.version()"
C17 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 271 | contains "need(Path(mod.__file__).resolve().parent == t1, 'module place ' + mod.__name__)"
C18 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 305 | contains "cpus=s['cpus'], kernel_memory_bytes=s['worker_bytes'], device='cpu')"
C19 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 311 | contains "record_sha256=sha(envbytes)"
C20 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\seal37.py | 11 | contains "when main.scoring calls policies.run (before the policy training starts)"
C21 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\seal37.py | 20 | contains "writes <out>/early_seal/<seed>/compare.json"
C22 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\seal37.py | 25 | contains "Every step is in try/except: a failure is logged in LOG"
C23 | line | T5\cl1329_keyan11\ndp_t1\r5\test_seal37_good01.txt | 21 | contains "RESULT: PASS"
C24 | line | T5\cl1329_keyan11\ndp_t1\r5\test_seal37_fault01.txt | 5 | contains "RESULT: PASS"
C25 | line | T5\cl1338_ndp_t1_prep\SUPP03_NDP_T1_WALK36_AND_C_DRIVE_20261224.md | 31 | contains "先封那一步会把整份逐窗内容在内存里复制一遍"
C26 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s_admin_01_call01.txt | 13 | contains "F peak_bytes 15988109312"
C27 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s_admin_01_call01.txt | 46 | contains "F peak_bytes 15972302848"
C28 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\seal37.py | 27 | contains "The seal never enters joint.json, restricted_summary.json, the endpoint aggregates or the export"
C29 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s_admin_01_call01.txt | 7 | contains ""closed-20261008", "primary", "supplement", "complete"]"
C30 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s_admin_01_call01.txt | 40 | contains ""closed-20261008", "primary", "supplement", "complete"]"
C31 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s_admin_02_call01.txt | 2 | contains "OK True"
C32 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s_admin_02_call01.txt | 6 | contains "OK False"
C33 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s_admin_02_call01.txt | 7 | contains "failed (stage reading, category unexpected_FileNotFoundError)"
C34 | sha | T5\cl1329_keyan11\STOP_T1_WALK36_R06_20261224.md | 7aa33f0de92eb7a26da1aceb4946dd0ab40bbe935bdbf8fd9472a5c34c7a7218
C35 | line | T5\cl1329_keyan11\ORDER_OWNER_R07_NOW_20261224.md | 5 | contains "连续两次低于底的 0.70 倍就停你自己这一份"
C36 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\RELEASE_NDP_T1_DRAFT01_20261224.md | 59c5b9f7dd3e3772f65c7eebf2a824676bde91d59b26816de0520fa35f01635e
C37 | line | T5\cl1329_keyan11\STOP_T1_WALK36_R06_20261224.md | 38 | contains "01:02 因为凑不出 8 个空闲核，按设计退出 6"
C38 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit04\t1\FILES.json | 446804d2f8cb73f9da66321d80d75fa5e61865e2347206987eb5ccc083a9742d
C39 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\seal_why_01_call01.txt | 2 | contains "SEAL 20261006 seal ValueError \| truth coordinates or per-frame errors in an item"
C40 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\seal_diag_01_call01.txt | 4 | contains "HIT 20261006 row.slots \| list of 30 numbers \|  \| count 105"
C41 | sha | T5\cl1329_keyan11\ndp_t1\r5\l241\run_t1s8_01.sh | b1ce980ba9648027c59db65df95763296f87f59b6c1e15f7262f31d30545972e
C42 | line | T5\cl1329_keyan11\ndp_t1\r5\walk_r13q_good01.txt | 12 | contains "RESULT: PASS"
C43 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\seal37.py | 123 | contains "if not (all(clean_row(s) for s in scenes) and clean(rest)"
C44 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s7_01_call01.txt | 19 | contains "ROW E2 PASS"
C45 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s7_admin_01_call01.txt | 20 | contains "F peak_bytes 16984809472"
C46 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s7_01_call01.txt | 24 | contains "E4 rc 0 opened_files 10 names ['journal/primary', 'restricted/20261006/seed.json'"
C47 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s7_look_w1224085219.txt | 6 | contains "07:21:43 LAUNCHED NDPNet-T1-REHEARSAL-r07"
C48 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s7_look_w1224085219.txt | 15 | contains "08:41:45 CHECK ok: mean=0.969 base=0.771"
C49 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s7_look_w1224085219.txt | 16 | contains "08:51:05 CHAIN_END NDPNet-T1-REHEARSAL-r07"
C50 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s7_admin_01_call01.txt | 63 | contains ""rc": 0"
C51 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_t1s8_01_call01.txt | 27 | contains "WAIT_CORES usable=1, again in 600 s"
C52 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 7 | contains "E1 20261006 files 5 compare_ok True digests_ok True bytes_ok True dict_ok True"
C53 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 52 | contains "ACC_RESULT PASS {'E1': 'PASS', 'E2': 'PASS', 'E3': 'PASS', 'E4': 'PASS', 'E5': 'PASS', 'E6': 'PASS', 'E7': 'PASS'}"
C54 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s8_look_w1224105329.txt | 9 | contains "09:33:39 DRY rc=0"
C55 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 9 | contains "s_before_first_policy_start 65.3"
C56 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 51 | contains "ROW E7 PASS"
C57 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 33 | contains "E5 exit_rc 0 maxrss_kib 16577036 limit_kib 22372084 result_peak_bytes 16974884864"
C58 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 27 | contains "E4 rc 0 opened_files 10 names ['journal/primary', 'restricted/20261006/seed.json'"
C59 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 32 | contains "ROW E4 PASS"
C60 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s8_look_w1224093131.txt | 10 | contains "CPUS NDPNet-T1-REHEARSAL-r08 [2, 4, 5, 6, 7, 11, 14, 16] base_mean=0.936"
C61 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s8_look_w1224105329.txt | 11 | contains "09:33:42 LAUNCHED NDPNet-T1-REHEARSAL-r08"
C62 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s8_look_w1224105329.txt | 16 | contains "10:13:43 CHECK below 0.70 of the base: mean=0.394 base=0.936 in_a_row=1"
C63 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s8_look_w1224110343.txt | 16 | contains "10:53:44 CHAIN_END NDPNet-T1-REHEARSAL-r08"
C64 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s8_look_w1224105329.txt | 54 | contains ""elapsed_ns": 4610618529887, "end_ns": 1798080633312483819, "maxrss_kib": 16577036, "pid": 93441, "rc": 0"
C65 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_R08_RULINGS_20261224.md | 5 | contains "放行件写死 r07 的 8 个核（8、11、15、16、17、18、21、22）和清单摘要 aad37f41…。正式起跑前的 --dry 必须算出同一个摘要，不同就停。"
C66 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_R08_RULINGS_20261224.md | 6 | contains "起跑条件改成：S5 已收货并经我验收，MTR 已让出这 8 个核，内存和磁盘够。不再要求 8 个核都空闲。"
C67 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_R08_RULINGS_20261224.md | 4 | contains "seal36/entry36 换成 seal37/entry37、kit05，批准，写进报告的偏离一节。"
C68 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s8_admin_01_call01.txt | 59 | contains "65b0a6fe3b4d2c036621dbe70ea3d89c3e01f3ce3835bdf40beaa2f992e8e169"
N01 | nocode | 分级说明，不断言代码
```
