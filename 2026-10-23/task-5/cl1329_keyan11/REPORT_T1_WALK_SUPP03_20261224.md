# 补充三第二、三节合并回报：241 先封整链 r07、r08，三份稿

Tier 1 - 若有错，先封或导出的边界要到正式首读才露出问题，或放行件里填错一项；首读之前都能改正 [N01]。
Action: none

科研（11），写于 2026-12-24 11:11，台北时间。答补充三 [C01] 第二、三节、负责人 12-24 07:04 的裁定 [C02] 和统筹 12-24 的批复 [C52]。**首读没有批，本件不起首读。** 第二、三节合为这一份；S5 的收件另报 [C03][C58]。

## 一　结果

- **没有新的正式结果。**
- **r07（kit04，entry36）跑完了，但先封没成。** 07:21:43 起跑 [C04]，08:51:05 跑完，退出码 0，用时 5,356.4 秒 [C05]。三颗的先封都被我自己写的 seal36 在写出之前拒掉 [C06]：它把每行恰好 30 个元素的物体编号列表 `slots`、`outside` 当成了坐标。每颗都是 105 个窗口的 `slots`、33 个窗口的 `outside` [C07][C08]。这两个是不带标签的名册给出的物体编号，读本要求每个都是 int [C09]，不是坐标，也不是误差。
- **r07 的正式写出没受影响。** 三颗的 `actions.jsonl`、`components.npz` 共六个文件，都与 r03 逐字节相同 [C10]；合并判读通过 [C11]；峰值在底之下 [C12]。这正是补充二第二节第二条（先封出错只记缺口，不影响后面）在 241 上的实证。
- **修法（我自己的模块，照补充三“自己修、换新编号再起”[C13]）：** seal37 只改一处：`slots`、`outside` 两个字段的每个元素都是整数时放过 [C14][C15]，字段里出现别的东西仍照原规则查，其余检查一字不改。读本一个字节也没改。入口随之换成 entry37，原端 t1_run 换成 r7，工具包换成 kit05 [C16]。这是对派发的偏离，统筹 12-24 已批准，见第六节 [C54]。
- **r08（kit05）跑完，先封成了，验收七行全过。** 09:33:42 起跑 [C60]，10:53:44 整链结束 [C61]，退出码 0，用时 4,610.6 秒 [C62]。三颗都在策略训练之前封上（比第一次策略训练早 167.1、51.4、65.3 秒），比对都相同 [C63][C64][C65]；先封件里查不到坐标和逐帧误差 [C66]；验收结果 [C67]。

## 二　验收表

验收计划补充三 [C18] 在 r08 送出之前写定：文件时间 09:09:04，摘要 09:09:10 记下；r08 09:09:51 起送 [C19]。E1–E6 与 r07 用的补充二相同，新加 E7：在 241 的真实先封件上，不导入 seal37，另写一遍查坐标和逐帧误差，只打印行数、命中数和键路径。

| 行 | 要成立的（补充三） | r07 | r08 |
|---|---|---|---|
| E1 | 三颗都在策略训练之前封上，比对都相同 | 不过：没有先封件 [C20] | 过：三颗各 5 个文件，比对、摘要、字节都相同，都在策略训练之前 [C63][C68] |
| E2 | 每颗两件与 r03 逐字节相同 | 过，六个文件都相同 [C10] | 过，六个文件都与 r03 相同 [C69] |
| E3 | 合并判读照样通过 | 过 [C11] | 过 [C70] |
| E4 | 真导出程序的取回件里没有先封件；塞进一件必须被拒 | 不过：导出程序 rc 0，只开了它点名的 10 件输入，没有一件在 early_seal 下 [C21]；但没有先封件，四种塞入都做不成，按计划判不过 [C22] | 过：导出程序 rc 0，只开了它点名的 10 件输入，没有一件在 early_seal 下 [C71]；四种塞入都被拒 [C72][C73] |
| E5 | 总峰值不超过 22,372,084 KiB | 过：16,586,728 KiB [C12] | 过：16,577,036 KiB [C74] |
| E6（我加的） | 真号目录不存在，计时在 | 过 [C23] | 过 [C75] |
| E7（我加的） | 先封件里没有坐标和逐帧误差 | — | 过：三颗的先封件各 5,858 行、8 个数组，命中 0 [C66][C76] |

r07 上 E4 的四种塞入做不成 [C22]；r08 上各行的必须不通过的情形都做了，都被拦下 [C72][C73][C76][C77]。

## 三　S5 三路起跑前后的 CPU 占用

照负责人的判读办法 [C02]：

- **r07：**起跑前 10 分钟的底 0.771 [C24]；起跑后四次 10 分钟平均 0.847、0.954、0.871、0.969 [C25][C26][C27][C28]，都在底之上，没有停。
- **r08：**起跑前 10 分钟的底 0.936 [C78]；起跑后三次 10 分钟平均 0.891、0.394、0.671 [C79][C80][C81]。10:13 那一次低于底的 0.70 倍，但没有连续两次，照规不停；第四个窗口碰到整链结束，不算 [C82]。10:12 那次看的时候，S5 的 0、1 号核上有别的用户（aeon）的一批进程，机器负载 101.56 [C83][C84]；10:22 负载回到 15.37 [C85]。这次低落是不是因为它，我没有查实，只是时间对得上；别人的进程我没碰。
- 起跑用的核：r07 是 8、11、15、16、17、18、21、22 [C29]；r08 是 2、4、5、6、7、11、14、16 [C86]。都避开 0、1、3 和当时 MTR 正在用的核。r08 送出时只有 1 个可用的空闲核，就在 241 上每 10 分钟再试 [C30]，09:20 凑齐后开始量底 [C50]。
- 起跑前的两次拒跑（真号、真目录）都退出 2、什么也没写，空跑退出 0：r07 [C31][C32][C33]；r08 [C87][C88][C89]。

## 四　峰值

- r07 外层峰值 16,586,728 KiB，结果里的峰值 16,984,809,472 字节 [C12]，比 r03 的 15,988,109,312 字节高约 1.0 GB [C34]。第一颗的峰值是在策略训练这一段里从 15,699,738,624 字节涨到 16,984,809,472 字节的 [C35][C36]；seal36 在查之前已经把整颗的行复制了一份，所以这一段里先封的复制已经算进去了，只有写盘那一步没有。
- r08 外层峰值 16,577,036 KiB，结果里的峰值 16,974,884,864 字节 [C74]，与 r07 相近。第一颗在计时那一刻是 15,699,263,488 字节，到策略训练结束是 16,974,884,864 字节 [C90][C91]。这一次先封写了盘，峰值仍在 22,372,084 KiB 之下 [C74]，32 GiB 的上限照旧成立。

## 五　总时长

- **照统筹 12-24 批复第 4 条：**演练里计时项外推的算法受负载影响太大，不作依据；参考值是 DenseTNT 实测 14.2 小时；不再加测；正式跑起来后，按第一颗已完成的拟合推算 [C53]。放行件第五节第 5 条已照写。
- **受负载影响的依据：**算法是每颗 = 正式的策略训练秒数（每个策略 25 次拟合，每次 10,000 步，按计时项的每步秒数外推）+ 本颗实测的非策略秒数，三颗相加再加合并和收尾 [C37]。计时项只量 1 步和 200 步各一次拟合，每步秒数是两者之差除以 199；两次运行之间，单次拟合的固定开销就差了好几秒（G_direct 6.4 对 8.5 秒，G_rank 5.0 对 3.7 秒）[C40][C41]，与 200 步本身的耗时同一个量级。同一算法，r03、r04 的计时外推出来约 19 小时 [C39]；统筹用 r08 的计时算得 68.7–69.2 小时 [C57]，我用同一脚本算得 68.53–69.07 小时 [C92]，与统筹的数差约 0.15 小时，差在哪里我没有查。

## 六　偏离

1. **入口和工具包。**补充三点名的入口是 entry36（785a348c…）[C17]。我换成了 entry37，并随之换成 seal37、原端 t1_run r7、工具包 kit05 [C16]。理由：仍用 entry36 的字节，先封在 241 上成不了（r07 已证，第一节）。统筹 12-24 批准 [C54]。读本没改。
2. **数值清单摘要沿用 r07 的，kit05 下同一组核还没在 241 上算过。**kit05 与 kit04 只差 entry、seal、t1_run 三件；数值清单由读本代码表、数值来源记录和环境记录算出，环境记录里没有工具包的摘要 [C49][C48]，所以读代码得出摘要不变。按统筹 12-24 第 2 条，正式起跑前的 --dry 就是实测：正式模式下算出的与会话里的不同，t1_run 当场停 [C55][C59]。

## 七　自己的脚本出的错（照补充三第二节列出）

1. r05 的起跑脚本把 MTR 的 tee 也算成 MTR 进程，又在挑核之前建了目录；按设计退出 6 [C42]。
2. r05 的第一次渲染被包装器的拒绝词挡下，那一次的渲染记录我误删了。
3. 访问日志补记的追加脚本第一次没解析 CRLF 结尾，退出 1，什么也没写；改后追加成功。
4. 判 S5 变慢的 20 秒窗口太短（r06 的停报）；负责人已改成 10 分钟平均。
5. **seal36 的误拒（本次主因）。**模块说明里写着“每个按动作排的列表至少 32 项，所以拦不到正当字段”[C43]，我没有想到每个物体一项的编号列表。本机自造数据里这两个列表都不到 30 项，所以本机测试没有拦到；r07 在 241 上第一次碰到真的名册才露出来。修成 seal37，换新号 r08；另加 E7 在 241 上独立再查一遍。
6. 三份稿在定稿之前，有两条引用 seal36 的行号错了一行（说明文字的 25、27 两行写成了 26、28），claims 里的引号和竖线也照闸的读法改了写法；都在过闸之前改在原稿里，这几份稿之前没有算过摘要，也没有别的文件引用过。

**网络：**12-24 02:17 到 06:53 断过一次，照规定只重连一次，没连上，负责人自己恢复后才续上；这期间 241 上 S5 和我的东西都没受影响 [C51]。

## 八　三份稿（第三节第一、二条）

| 稿 | 路径 | SHA-256 | 回执 |
|---|---|---|---|
| 走查表草稿 03 | `D:\Codex\2026-10-23\task-5\cl1329_keyan11\ndp_t1_prelaunch\WALK_NDP_T1_DRAFT03_20261224.md` | deb4db1b75b1132e893d2243231ab2f834e8068ff666611203dd59cd7ba377d8 | `CLAIMS_WALK_NDP_T1_DRAFT03_20261224.txt`，同目录，PASS |
| 证据清单草稿 03 | `D:\Codex\2026-10-23\task-5\cl1329_keyan11\ndp_t1_prelaunch\EVIDENCE_NDP_T1_DRAFT03_20261224.md` | 833b0115cb9cc50d53873c051c54b9422f1ff229e70bca75bb0c96db9fb81473 | `CLAIMS_EVIDENCE_NDP_T1_DRAFT03_20261224.txt`，同目录，PASS |
| 放行件草稿 01 | `D:\Codex\2026-10-23\task-5\cl1329_keyan11\ndp_t1_prelaunch\RELEASE_NDP_T1_DRAFT01_20261224.md` | 59c5b9f7dd3e3772f65c7eebf2a824676bde91d59b26816de0520fa35f01635e | `CLAIMS_RELEASE_NDP_T1_DRAFT01_20261224.txt`，同目录，PASS |

- 三份都换成了 kit05、entry37、seal37、32 GiB，并标明每一步由哪一次走过。
- 放行件只剩三类空格：〔S5〕、〔锁〕、〔批〕。照统筹 12-24 的批复：第三节写死 r07 的 8 个核和数值清单摘要 aad37f41… [C29][C47]；第五节起跑条件改成 S5 已收货并经统筹验收、MTR 已让出这 8 个核、内存和磁盘够，不再要求 8 个核都空闲 [C56]；--dry 算出的摘要不同就停 [C55]；时长照第五节写。
- 第三节第三条（访问日志补记二）02:00 已做，见 r06 的停报 [C44]。第四条（S5 收件）S5 还没结束，结束后另报。

## 九　还要多久，依据是什么；下一步

- **S5：**10:17 三路都到第 34 组 [C93][C94]，A、B 要 36 组，C 要 35 组 [C46]；08:17 是第 32 组 [C45]，近两小时每小时一组。照这个速度外推，C 约 11:20–12:20 结束，A、B 约 12:20–13:20。**这是推算。**S5 一结束就收，另报 [C58]。
- **r08：**已跑完、已验收，没有剩下的；r08 没有按规停下，所以 r09 不起 [C61][C58]。
- **下一步：**S5 一结束就用 receive5.py 收，收完立刻另报 [C03][C58]。放行件之后要等的是 S5 收货并经统筹验收、科学锁、负责人的首读批示 [C56]；241 上我不再起别的东西。

## 十　要裁定的

- 核清单、起跑条件、时长三件，统筹 12-24 已裁定，已照办（第五、六、八节）[C55][C56][C53]。
- **没有新的要裁定的。**首读仍要负责人批 [C56]。
- 只有一处是我提的做法，统筹可改：放行件第五节“MTR 已让出这 8 个核”，我起跑前只读核一次 MTR 各进程允许用的核与这 8 个核没有交集。今天上午 MTR 用过其中的 18、22 [C30]。

```claims
C01 | sha | T5\cl1338_ndp_t1_prep\SUPP03_NDP_T1_WALK36_AND_C_DRIVE_20261224.md | 43ab8a2106f828dadf7733f2f73371e5fbb983df1113f9a01ea4834ae63fb3d0
C02 | line | T5\cl1329_keyan11\ORDER_OWNER_R07_NOW_20261224.md | 5 | contains "起跑前量 10 分钟作底，起跑后第 10 分钟起每 20 分钟量一次 10 分钟平均"
C03 | line | T5\cl1329_keyan11\ORDER_OWNER_R07_NOW_20261224.md | 9 | contains "S5 一结束先收，收完立刻回报。"
C04 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s7_look_w1224085219.txt | 6 | contains "07:21:43 LAUNCHED NDPNet-T1-REHEARSAL-r07"
C05 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s7_look_w1224085219.txt | 17 | contains ""elapsed_ns": 5356402176743, "end_ns": 1798073460338546441, "maxrss_kib": 16586728, "pid": 2048057, "rc": 0"
C06 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\seal_why_01_call01.txt | 2 | contains "SEAL 20261006 seal ValueError \| truth coordinates or per-frame errors in an item"
C07 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\seal_diag_01_call01.txt | 4 | contains "HIT 20261006 row.slots \| list of 30 numbers \|  \| count 105"
C08 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\seal_diag_01_call01.txt | 3 | contains "HIT 20261006 row.outside \| list of 30 numbers \|  \| count 33"
C09 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\primitives.py | 38 | contains "and all(type(i) is int for i in slots+outside), "physical identity")"
C10 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s7_01_call01.txt | 19 | contains "ROW E2 PASS"
C11 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s7_01_call01.txt | 22 | contains "ROW E3 PASS"
C12 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s7_01_call01.txt | 27 | contains "E5 exit_rc 0 maxrss_kib 16586728 limit_kib 22372084 result_peak_bytes 16984809472"
C13 | line | T5\cl1338_ndp_t1_prep\SUPP03_NDP_T1_WALK36_AND_C_DRIVE_20261224.md | 33 | contains "自己的打包、部署、判读脚本出错，照旧自己修、换新编号再起，回报时列出来。"
C14 | line | T5\cl1329_keyan11\ndp_t1\r5\entry37\seal37.py | 46 | contains "ID_FIELDS = ('slots', 'outside')"
C15 | line | T5\cl1329_keyan11\ndp_t1\r5\entry37\seal37.py | 123 | contains "if not (all(clean_row(s) for s in scenes) and clean(rest)"
C16 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\FILES.json | ad788ba155265eb8c74ba2f0284a59800352fbb469db9f550aaabdaa18576af6
C17 | line | T5\cl1338_ndp_t1_prep\SUPP03_NDP_T1_WALK36_AND_C_DRIVE_20261224.md | 20 | contains "入口换成 entry36 [C08]"
C18 | sha | T5\cl1329_keyan11\ndp_t1\r5\ACCEPTANCE_PLAN_T1_R5_20261224_supp03.md | 5fd547c2516c86cbca71fe6e0cea2a89c695e8413a91806a99b9df777ba6737e
C19 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_t1s8_01_call01.txt | 1 | contains "STEP host 2026-12-24 09:09:51"
C20 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s7_01_call01.txt | 11 | contains "ROW E1 FAIL 20261006 seal_log; 20261006 no early_seal folder"
C21 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s7_01_call01.txt | 24 | contains "E4 rc 0 opened_files 10 names ['journal/primary', 'restricted/20261006/seed.json'"
C22 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s7_01_call01.txt | 25 | contains "MUSTFAIL E4 injections_not_built ACCEPTED"
C23 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s7_01_call01.txt | 34 | contains "ROW E6 PASS"
C24 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s7_look_w1224072325.txt | 8 | contains "07:21:34 LANEMEAN base n=3 mean=0.771"
C25 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s7_look_w1224085219.txt | 9 | contains "07:41:44 CHECK ok: mean=0.847 base=0.771"
C26 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s7_look_w1224085219.txt | 11 | contains "08:01:44 CHECK ok: mean=0.954 base=0.771"
C27 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s7_look_w1224085219.txt | 13 | contains "08:21:44 CHECK ok: mean=0.871 base=0.771"
C28 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s7_look_w1224085219.txt | 15 | contains "08:41:45 CHECK ok: mean=0.969 base=0.771"
C29 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s7_look_w1224072325.txt | 9 | contains "CPUS NDPNet-T1-REHEARSAL-r07 [8, 11, 15, 16, 17, 18, 21, 22] base_mean=0.771"
C30 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_t1s8_01_call01.txt | 25 | contains "mtr_now=[9 18 19 22 23]"
C31 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s7_look_w1224072325.txt | 11 | contains "REFUSAL refuse_attempt rc=2"
C32 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s7_look_w1224072325.txt | 12 | contains "REFUSAL refuse_root rc=2"
C33 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s7_look_w1224072325.txt | 14 | contains "DRY rc=0"
C34 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s_admin_01_call01.txt | 13 | contains "F peak_bytes 15988109312"
C35 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s7_look_w1224085219.txt | 24 | contains ""VmHWM": 15699738624"
C36 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s7_look_w1224085219.txt | 25 | contains ""peak_bytes": 16984809472, "pid": 2048057, "seconds": 322.8, "seed": 20261006, "t": "policies end""
C37 | sha | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_estimate_02.py | bf40a849dec510513a1f793a374a338999c093116eb5fef948bb3391c82df9d4
C38 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_estimate_02_run01.txt | 9 | contains "formal_three_seeds_plus_joint_s 101483 103453 hours 28.19 28.74"
C39 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_estimate_01_run01.txt | 9 | contains "formal_three_seeds_plus_joint_s 66685 69407 hours 18.52 19.28"
C40 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_estimate_02_run01.txt | 1 | contains "POLICY G_direct seconds_1 8.473 seconds_n 26.283 steps 200 per_step 0.0895"
C41 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s_durations_01_run01.txt | 12 | contains "POLICY G_direct seconds_1 6.413 seconds_200 6.12 per_step -0.00147"
C42 | line | T5\cl1329_keyan11\STOP_T1_WALK36_R06_20261224.md | 38 | contains "01:02 因为凑不出 8 个空闲核，按设计退出 6"
C43 | line | T5\cl1329_keyan11\ndp_t1\r5\kit04\t1\seal36.py | 24 | contains "per-action list of NDPNet K31 has at least 32 items, so this cannot catch a legitimate field"
C44 | sha | T5\cl1329_keyan11\STOP_T1_WALK36_R06_20261224.md | 7aa33f0de92eb7a26da1aceb4946dd0ab40bbe935bdbf8fd9472a5c34c7a7218
C45 | line | T5\cl1329_keyan11\ndp_s5_port\l241\look_v1224081714.txt | 5 | contains "== LANE A lines=619 stage=571 group=32"
C46 | line | T5\cl1329_keyan11\ndp_s5_port\l241\look_v1224081714.txt | 19 | contains ""groups":35"
C47 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s7_admin_01_call01.txt | 44 | contains "aad37f41e1d141f8017f0a7a96cea5fcfbfc17d3026cd053ba05ab384fa3f880"
C48 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 305 | contains "cpus=s['cpus'], kernel_memory_bytes=s['worker_bytes'], device='cpu')"
C49 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 303 | contains "interpreter=PY, interpreter_sha256=PY_SHA, package=s['package_sha256'], reader=t.READER,"
C50 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s8_look_w1224092116.txt | 8 | contains "09:20:01 S5_BASE 600 s"
C51 | line | T5\net_tools\records\reconnect_20261224_065328_owner_restored.txt | 1 | contains "stopped at 04:27:30 "wifi did not come back within 60 s""
C52 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_R08_RULINGS_20261224.md | 3 | contains "给科研（11），统筹批复："
C53 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_R08_RULINGS_20261224.md | 7 | contains "写明这个算法受负载影响太大，参考值是 DenseTNT 实测 14.2 小时。不用再加测；正式跑起来后，按第一颗已完成的拟合推算。"
C54 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_R08_RULINGS_20261224.md | 4 | contains "seal36/entry36 换成 seal37/entry37、kit05，批准，写进报告的偏离一节。"
C55 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_R08_RULINGS_20261224.md | 5 | contains "正式起跑前的 --dry 必须算出同一个摘要，不同就停。"
C56 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_R08_RULINGS_20261224.md | 6 | contains "起跑条件改成：S5 已收货并经我验收，MTR 已让出这 8 个核，内存和磁盘够。不再要求 8 个核都空闲。首读仍要负责人批。"
C57 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_R08_RULINGS_20261224.md | 7 | contains "同一算法用 r08 的计时得 68.7 到 69.2 小时，所以报告不要写 18.5 到 28.7 小时这个区间。"
C58 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_R08_RULINGS_20261224.md | 8 | contains "r08、r09 照原规则。S5 跑完立刻收货，单独报。"
C59 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 314 | contains "need(sha(inv) == s['numeric_inventory_sha256'], 'numeric inventory')"
C60 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s8_look_w1224105329.txt | 11 | contains "09:33:42 LAUNCHED NDPNet-T1-REHEARSAL-r08"
C61 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s8_look_w1224110343.txt | 16 | contains "10:53:44 CHAIN_END NDPNet-T1-REHEARSAL-r08"
C62 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s8_look_w1224105329.txt | 54 | contains ""elapsed_ns": 4610618529887, "end_ns": 1798080633312483819, "maxrss_kib": 16577036, "pid": 93441, "rc": 0"
C63 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 7 | contains "E1 20261006 files 5 compare_ok True digests_ok True bytes_ok True dict_ok True sealed_s_after_seed_start 1240.1 s_before_first_policy_start 167.1"
C64 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 8 | contains "s_before_first_policy_start 51.4"
C65 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 9 | contains "s_before_first_policy_start 65.3"
C66 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 41 | contains "E7 20261006 rows 5858 arrays 8 hits 0 paths []"
C67 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 52 | contains "ACC_RESULT PASS {'E1': 'PASS', 'E2': 'PASS', 'E3': 'PASS', 'E4': 'PASS', 'E5': 'PASS', 'E6': 'PASS', 'E7': 'PASS'}"
C68 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 14 | contains "ROW E1 PASS"
C69 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 22 | contains "ROW E2 PASS"
C70 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 25 | contains "ROW E3 PASS"
C71 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 27 | contains "E4 rc 0 opened_files 10 names ['journal/primary', 'restricted/20261006/seed.json'"
C72 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 28 | contains "MUSTFAIL E4 a_seal_in_opened_set REFUSED"
C73 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 31 | contains "MUSTFAIL E4 d_seal_digest_in_binding REFUSED"
C74 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 33 | contains "E5 exit_rc 0 maxrss_kib 16577036 limit_kib 22372084 result_peak_bytes 16974884864"
C75 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 40 | contains "ROW E6 PASS"
C76 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 51 | contains "ROW E7 PASS"
C77 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 34 | contains "MUSTFAIL E5 limit_plus_1 REFUSED"
C78 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s8_look_w1224093131.txt | 9 | contains "09:30:01 LANEMEAN base n=3 mean=0.936"
C79 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s8_look_w1224105329.txt | 14 | contains "09:53:42 CHECK ok: mean=0.891 base=0.936"
C80 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s8_look_w1224105329.txt | 16 | contains "10:13:43 CHECK below 0.70 of the base: mean=0.394 base=0.936 in_a_row=1"
C81 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s8_look_w1224105329.txt | 18 | contains "10:33:43 CHECK ok: mean=0.671 base=0.936"
C82 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s8_look_w1224110343.txt | 15 | contains "10:53:44 CHECK window reached the chain end: not counted"
C83 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s8_look_w1224101229.txt | 44 | contains "356474 aeon"
C84 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s8_look_w1224101229.txt | 53 | contains "LOAD 101.56 31.05 23.78"
C85 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s8_look_w1224102244.txt | 55 | contains "LOAD 15.37 17.19 19.81"
C86 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s8_look_w1224093131.txt | 10 | contains "CPUS NDPNet-T1-REHEARSAL-r08 [2, 4, 5, 6, 7, 11, 14, 16] base_mean=0.936"
C87 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s8_look_w1224093131.txt | 12 | contains "REFUSAL refuse_attempt rc=2"
C88 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s8_look_w1224093131.txt | 13 | contains "REFUSAL refuse_root rc=2"
C89 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s8_look_w1224105329.txt | 9 | contains "09:33:39 DRY rc=0"
C90 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s8_look_w1224105329.txt | 23 | contains ""VmHWM": 15699263488"
C91 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s8_look_w1224105329.txt | 25 | contains ""peak_bytes": 16974884864, "pid": 93441, "seconds": 393.0, "seed": 20261006, "t": "policies end""
C92 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_estimate_02_run02_r08.txt | 9 | contains "formal_three_seeds_plus_joint_s 246720 248652 hours 68.53 69.07"
C93 | line | T5\cl1329_keyan11\ndp_s5_port\l241\look_v1224101728.txt | 5 | contains "== LANE A lines=651 stage=601 group=34"
C94 | line | T5\cl1329_keyan11\ndp_s5_port\l241\look_v1224101728.txt | 17 | contains "== LANE C lines=647 stage=599 group=34"
N01 | nocode | 分级说明，不断言代码
```
