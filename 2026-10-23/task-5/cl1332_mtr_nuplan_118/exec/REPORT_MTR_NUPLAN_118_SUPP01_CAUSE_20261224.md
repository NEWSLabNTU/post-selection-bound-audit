# MTR nuPlan 07、06：超过 1 mm 的动作全部查过，原因查明

Tier 2 - 错了会让一项装批比较带着没查明的差异进评分申请；不读标签，重算即可恢复 [N01]。
Action: none

写于 2026-12-24 14:50。执行会话：Claude Code。依据补充 01 [C02] 和负责人授权原话存档 [C03]。服务器命令都经 `run118.py` 发出 [C01]。

## 结论

1. 两份生产账之间差超过 1 mm 的动作，07 的 2,475 个、06 的 2,127 个，全部重算过；两颗五条判据都全过 [C10][C11][C12]。**原因查明：单精度舍入，经地图折线选取放大。** 按补充 01，这项比较可以进评分申请 [C02]。
2. 换成双精度后，受检动作的最大差从 181.4566 mm 降到 2.1e-10 mm（07）[C13]，从 355.1496 mm 降到 2.02e-10 mm（06）[C14]。折线选择变了的动作从 2,572 个和 2,218 个都降到 0 [C15][C16]。
3. 07 那个真的换了首选的动作（窗 `878e6a20`）也查明了：单精度下两种装批差 77.1 mm，双精度下差 5.4e-11 mm，首选相同 [C18]。它的折线选择在单精度下变了，在双精度下没变 [C18]。
4. 08 的脚本备好了：两卡对照、证书账用两张卡、两份账跑完后自动接全量比较和查因。都在本机测过，没有为 08 上服务器 [C40][N02]。
5. 上一份报告有一句的凭据要更正，结论不变，见“更正”一节 [C50]。

没有读标签，没有评分：查因程序只打开模型输入、两份账和检查点 [C17][C78]。08 还差两样：第 40 轮检查点，和写着两份生产作业摘要的放行件 [C40]。

## 第 0 步

摘要与给定值一致 [C02]，旁边的 CLAIMS 文件最后一行是 `RESULT: PASS` [C04]。有一处和补充 01 的说法不同，不影响做法：

- 补充 01 说 06 的证书账“当时用两张卡跑” [C05]。报告里写的是一张 4090，10 小时 25 分 [C06]；用两张卡的是噪声账，每张卡一份 [C07]。两卡对照逐位相同这一点属实 [C07]。所以“一份证书账由两张卡一起算”是 08 第一次用，账本程序要改，改法见“08 的准备”。

## 选了哪些动作

规则和总数在运行前写定 [C20][C21]。

|　|07|06|
|---|---:|---:|
|被查：64 条轨迹最大差超过 1 mm 的全部动作 [C22]|2,475|2,127|
|和全量比较的个数|相等|相等|
|陪测 [C23][C24]|4,954|4,263|
|涉及的窗 / 正式账里的批|900 / 2,052|870 / 1,926|

陪测里有换了首选但没超过 1 mm 的 5 个动作，其余从同一批里按固定间隔取 [C20]。差在 0.1 到 1 mm 之间的动作（07 有 11,193 个，06 有 7,953 个 [C22]）不在这次的范围里，只有选作陪测的那些查过。每个动作都放回它原来那一批里重算，次序和批长不变 [C25]。

## 五条判据

判定程序一字未改 [C26]。判据自带的五个反例，两颗都 5 / 5 被拒 [C12]。

|条|07|06|
|---|---|---|
|F1 单精度重算与两份存档逐位相同|过，7,429 个动作|过，6,390 个动作|
|F2 被查动作的差重现（都超过 0.1 mm）|过|过|
|F3 双精度下两种装批的差不超过 0.001 mm|过，最大 2.1e-10 mm|过，最大 2.02e-10 mm|
|F4 双精度下折线选择不变|过，变 0 个|过，变 0 个|
|F5 双精度模型算的是同一个函数（中位差不超过 0.1 mm）|过，0.0341 和 0.0218 mm|过，0.0415 和 0.0284 mm|

- 单精度下超过 1 mm 的动作里，折线选择变了的：07 有 2,475 / 2,475 个，06 有 2,127 / 2,127 个 [C19][C28]。
- 折线选择没变、但差超过 0.1 mm 的：07 有 21 个，最大 0.2285 mm；06 有 7 个，最大 0.1322 mm [C29][C35]。
- 陪测动作里超过 0.1 mm 的：07 有 30 个，最大 0.9575 mm；06 有 10 个，最大 0.6471 mm [C36][C37]。陪测同样五条全过。

## 换了首选的 6 个动作

派发要求：正式账里前两名的概率差，不超过这个动作最大概率变化的 2 倍。6 个都满足 [C30][C31]。

|种子|窗号前 8 位 / 动作行号|被查还是陪测|前两名概率差|最大概率变化|64 条最大差（mm）：单精度 → 双精度|双精度下两种装批首选|
|---|---|---|---:|---:|---|---|
|07|`eb92779e` / 763|陪测|3e-08|2.4e-07|0.03433 → 1.8e-11|相同|
|07|`ff32d9b4` / 867|陪测|1.7e-06|1.6e-06|0.02103 → 3.7e-11|相同|
|07|`878e6a20` / 2917|被查|0.058|0.123|77.11 → 5.4e-11|相同|
|06|`41030099` / 955|陪测|1.5e-07|4.5e-07|0.03253 → 2.3e-11|相同|
|06|`ca4ccac6` / 205|陪测|7.2e-07|3.6e-06|0.02289 → 2.5e-11|相同|
|06|`0759e6e3` / 10|陪测|3.4e-06|1.8e-06|0.01908 → 1.4e-11|相同|

## 运行

|　|07（GPU1）|06（GPU0）|
|---|---|---|
|起止（服务器时间）[C32][C33]|12-24 07:23:32 → 12:25:45|12-24 07:23:32 → 14:47:51|
|分几部分|11|10|
|预计 / 实际前向用时|3 小时 58 分 / 4 小时 26 分|3 小时 34 分 / 3 小时 10 分|
|出错重跑 / 等显存|0 次 / 0 次|2 次 / 0 次|

选动作这一步只用 CPU，两颗各用了 36 分钟 [C34]。

## 06 的 PART_01 为什么被终止

|第几次|起|止|结果|
|---|---|---|---|
|1|08:00:18|08:40:29|退出码 137 [C80]|
|2|08:41:29|09:23:45|退出码 137 [C81]|
|3|09:24:45|10:12:57|算完 [C96]|

**偏离：第三次照原样跑了，和负责人的要求不符 [C71]。** 旧脚本遇到出错最多自动重跑三次，09:24:45 自己起了第三次 [C82]。负责人的要求到时，它已经在跑。规定的发送工具不发终止命令，我没有绕过，写了停止脚本并请示，没等到答复它就算完了；停止脚本没有发 [N07]。它没有被终止，10:12:57 算完；我事先放的暂停标记让它停在 PART_02 之前，没有第四次 [C96][C97]。

**原因判断：主机内存不够。** 依据：

- 118 主机内存 125 GiB，2 GiB 交换空间只剩 64 kB [C83][C84]。
- 一部分跑到最后，07 一个进程占到 64 GiB [C85]，06 占到 62.8 GiB [C98]。两个都到尾段就放不下。
- 我这个账号的内存用量峰值到过 108.5 GiB，内核记着账号下因内存不足终止了 2 个进程 [C86][C87]。账号没有设内存上限 [C88]。
- 第三次每 5 秒记了一次内存 [C95]：两颗合计最多 102.1 GiB [C98]，主机可用内存最低只剩 7.5 GiB [C99]，也差一点用完。

没能查到的：系统日志要管理员权限，`dmesg` 和 `journalctl` 都读不了 [C89]，所以没有 08:40:29 那一条的原文；前两次被终止时的主机内存也没有记录。内核那 2 个计数是累计值，起跑前没有记底数。第二次被终止时，按同样的进度推，两颗占的内存和第三次相近 [N06]，所以第二次为什么没撑住、第三次撑住了，没有查清。

占这么多，是因为查因程序每个动作只用一行折线选择，却让整批 128 行都留在内存里。这是从代码看出来的 [C90]，没有在 118 上直接量过。用一个 128×64×256 的假张量试过：原写法留着整批，复制一行再存就只留一行 [C91]。

**改成 07 跑完再跑 06。** 新的运行脚本只改了排队方式：等 07 五条全过；主机可用内存满 80 GiB 才开始一部分；被终止就停，不再跑 [C92]。判据、清单、装批、查因程序都没有动。发出前本机测试 6 / 6 [C93]，09:54:55 布置到 118 [C94]。这个安排、80 GiB 这条线、被终止就停，统筹都已批准 [C72]。PART_00 和 PART_01 的结果保留，不重算 [C73]；PART_01 用的是同一份程序和清单，和其余部分一起过了同样的五条 [C10]。

错开之后快了：07 的 PART_04 单独跑，21 分钟算完 [C74]；和 06 同时跑的 PART_01，差不多大小，用了 54 分钟 [C75]。

08 的查因程序已改成只留那一行，在替身模型上和原程序逐动作全等 [C91]；等内存、被终止就停这两条也加上了 [C46]。

## 08 的准备

步骤写在 `STEPS_SEED08_r2.md` [C40]。和 07 相比有五处新东西，**请过目**：

- **两卡对照。** 核对时 GPU0 上多跑两份账：正式装批、证书装批各一份，和 GPU1 的同名账逐位比 18,832 个动作 [C41]。规则照 06 的 K4。两份都逐位相同，才写下通过文件。
- **证书账用两张卡。** 账本程序加了一个可选的“第二张卡” [C42]：GPU1 上 8 个进程照旧；有通过文件、而且那一刻 GPU0 空余不少于 8,192 MiB，再在 GPU0 上加 8 个。仍是一份作业、一份账、一个摘要，读回和评分不变。有进程出错，就退回一张卡续跑。
- **给 08 让位。** 统筹定了 08 的检查点一到就优先 [C76]。让 06 在两部分之间停下、之后接着跑的两份脚本已备好，本机测试 8 / 8 [C77]，没有发过 [N02]。06 已在 14:47:51 跑完 [C33]，现在用不上。
- **查因程序改一行。** 每个动作只留自己那一行折线选择，不再留整批；判据和算法不变，在替身模型上逐动作全等 [C91]。
- **自动串接。** 两份账读回都通过，就跑全量比较，再按比较得到的个数跑这一套查因 [C43]。哪一步不过，就停在哪一步。

07 的证书账一张共用卡跑了 23 小时多 [C05]。08 用两张卡，按进程数加倍粗算，约减一半；没有实测 [N03]。

|本机测试（替身模型，占位检查点）|结果|
|---|---|
|两卡账本程序：两张卡和一张卡写出的账逐字节相同；坏一个进程后一张卡续完 [C44]|18 / 18|
|成套脚本：等显存、续跑、停在该停的地方 [C45]|37 / 37|
|两份启动脚本从头到尾预演 [C46]|19 / 19|
|两卡对照作业和 06 实际跑过的那一对比字段 [C47]|11 / 11|

占位检查点和测试用的放行件是我造的，不交付、不会发出 [N03]。替身不能说明真实模型的数值，真机上的两卡对照要等 08 核对那一次 [N03]。

## 更正

上一份报告 [C50] 写“两份全量比较的退出码都是 0”，引用的是日志里的 `FULL_EXIT 0` 两行。脚本那一行先取时间、再取退出码，退出码会被冲成 0，所以那两行不管成败都写 0 [C51]。07 两份账的 `READBACK_EXIT 0` 也是这样。

结论不变，凭据换成程序自己打印的：全量比较是 `NAMED_VALUES 3 of 3 hold`、`4 of 4 hold` [C52][C53]，读回是 `READBACK PASS`、问题 0 [C54]。那份报告本来就用后者证明读回通过。08 的脚本已改，并加了“读回失败必须记成失败”的用例 [C45]。已交付的那份不改。

## 自己处理的工程问题

- **启动脚本第一版没起来。** 一个相对路径把 06 的文件夹建到了 07 的文件夹里，脚本自己停住，什么都没有启动 [C60]。原因是我没有先整体预演。改成绝对路径、在本机预演 6 / 6 之后重发，两颗 07:23 起跑 [C61][C62]。
- 118 上因此多了一个空文件夹 `cause_full_s07/cause_full_s06`，没有删 [C60]。
- 两卡对照作业那项核对，第一次有一条没过：我拿 06 的进程数作参照，而 07 起正式核对已改成两进程。参照改对后重跑，第一次的输出留着 [C48]。
- 08 的查因脚本本来也有占内存、被终止还照原样重跑这两处弱点，已改掉，改后整套测试重跑全过 [C45][C46]。
- 最后读回的脚本，第一版会让一行报错插进种子标题，报告程序认不出。改了一行，只影响读回，不影响结果。
- 06 的文件夹里留着我的暂停标记 `STOP_AFTER_PART`，没有删；它对改排队后的脚本不起作用 [C92]。

## 验收

|条|结果|必须不过的例|
|---|---|---|
|a 单精度重算逐位等于两份存档 [C10]|过|自带造假 F1；替身换权重，被拒 [C63]|
|b 被查个数与全量比较一致 [C22]|过|写定的数少 1，前向之前就停；结果少一个动作，合并拒绝 [C63]|
|c 双精度差不超过 0.001 mm，地图选择不变 [C10]|过|自带造假 F2 到 F5，被拒 [C12]|
|d 换首选动作的概率差不超过 2 倍 [C30][C31]|过，6 / 6|自检里把概率变化改小，被拒 [C63]|
|e 在原来的批里重算 [C25]|过|由 a 的反例覆盖|

验收计划和程序摘要在第一次运行之前记下 [C20][C64]。

## 前提文件节

底单由共用扫描脚本从本会话记录生成 [C70]。下面是前提行，其余是背景或工具 [N04]。

|前提文件|如果它不同，哪条不成立|
|---|---|
|`supp01_final_03.txt` [C10]|结论 1、2、3|
|`supp01_wait_plan_01.txt` [C22][C23][C24]|被查个数、陪测、概率差那一条|
|`diag_full_s07.py`、`diag_full_s06.py` 和差异文件 [C25]|重算用的是原来的批|
|`judge_float64_r2.py` [C26]|判据一字未改|
|`s07_all_watch_09.txt` [C52]|“更正”一节|
|`supp01_exit137_probe_01.txt`、`supp01_watch_01.txt`、`supp01_mem_02.txt` [C80][C85][C95]|“06 的 PART_01 为什么被终止”一节|

应有却不存在的文件：无 [N04]。

## 破坏性命令扫描

扫描输出在 `SCAN_SUPP01.txt` [C70]。没有删服务器上和交付里的任何东西，没有终止进程。本机测试脚本删过自己测试目录里的三种临时文件（两个标记文件，一份用来造坏例的合并结果）。改名有一次：把本机上我自己的一份测试输出改了名（`CHECK_GPU0_JOBS` 第一次的结果）。标出的 `kill`，是查规则用的搜索词，以及停止脚本 `stop_own_s06.py` 的正文；这个脚本没有发出。其余是写自己的新文件、就地改自己的草稿、丢弃错误输出和比较符号。 [N05]

## 文件

```
T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_final_03.txt  6c1690381527fdf3d9f3ac29284f3ae8992b6e6b914b9724dc0fd4bc7089fc47
T5\cl1332_mtr_nuplan_118\exec\supp01\remote_r2\wait_final.sh  a82da50c175b8665624c52963c0c1b5302c59765eb65bc45d4b6ab3af0c59b86
T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_wait_plan_01.txt  a4b790790abeb7e65279e58f4b5d6d79da0c38ad25d29b4f8c785531f18dfd39
T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_exit137_probe_01.txt  0c8eca10c916c811ae5aebbbe3984894b3ec2a247c97448cf6cc3595e0385364
T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_watch_01.txt  a8d615e349aab9844770427c385feaf48bc7328512f42feca009ea26d4ff4dfe
T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_mem_02.txt  c042348a4eea5c6d266a36bc96167f78159210a2abb4921f48a4c037de030477
T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_start_s06_after_07_01.txt  c2a2d613714bca71a5796878e757da7ed7570f4134aac54ce43a182ea611458b
T5\cl1332_mtr_nuplan_118\exec\supp01\serial\run_r2.sh  c346442a162c0fa1d7b83f736b161b25b12e0c5be8bf4bd1a7338c030fb26ad3
T5\cl1332_mtr_nuplan_118\exec\supp01\serial\after07.sh  00da7ddf227cd1e818085e54cd56576695145ccc109558b307bc9194a41399a3
T5\cl1332_mtr_nuplan_118\exec\supp01\serial\START_S06_AFTER_07.sh  4d8a68c43950cf2fa22fab0f23f8adeaf25c412be1e0b1843957c656bf5a0114
T5\cl1332_mtr_nuplan_118\exec\supp01\serial\DIFF_run_r2.txt  e99b6a174b6938f94726ff8b2d5b1de80b312ce61d9e5c7523b7a2ab8f68d443
T5\cl1332_mtr_nuplan_118\exec\supp01\serial\SUMS_BEFORE_START_serial.txt  4b7fc4029037e1a3c1b7d3d06cd64074ad58d564d12da47a7e39c62b58626eb1
T5\cl1332_mtr_nuplan_118\exec\supp01\serial\TEST_SERIAL.txt  ec465735c61c6e237c83062284a5355caf922f8c2903606c2d58b1e0a7e1fcb9
T5\cl1332_mtr_nuplan_118\exec\supp01\serial\PAUSE_S06_FOR_08.sh  90cced70717e1ff8c7600beab31e179382b442d1ac2ebea3cf1c13ceb24efe69
T5\cl1332_mtr_nuplan_118\exec\supp01\serial\RESUME_S06_AFTER_08.sh  d845ad6b8d2e01a2807b2b3636fff94dfbac51a0504c24925d2587d6b696fa73
T5\cl1332_mtr_nuplan_118\exec\supp01\serial\DIFF_run_r3.txt  ab6dde1cc8ef103ab65d405c0d08e0f9ce408592b0dc616c4c7d7981ae9eee9f
T5\cl1332_mtr_nuplan_118\exec\supp01\serial\TEST_PAUSE.txt  efb1cbc086e446cc3c883bd3704df543c7cd599aa69210b27e199527773a08ea
T5\cl1332_mtr_nuplan_118\exec\OWNER_MT118_02.txt  9fe8af1cb233043430e6f2d1557e087598f5959c35833ab5934eda4d6e185506
T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_start_cause_full_01.txt  315a39aebad7500ce6e78798b1280179b43ac0ead19dfa8ff11f28c57845f970
T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_start_cause_full_03.txt  504295c5db0b1c16fe707f6785b40bfc0f0d816be22af49be299978dbabfcfc8
T5\cl1332_mtr_nuplan_118\exec\supp01\ACCEPTANCE_PLAN_SUPP01.md  1db6d0d78841b96a5c4ccc54b2ca5c6421f0d2c3ffcd17c6e4a1ccdb23dfa06a
T5\cl1332_mtr_nuplan_118\exec\supp01\SUMS_BEFORE_START.txt  0ad52664635a7a655be0cf2ab6fd8a56d2c32bb7d04984982ba7017561426f1c
T5\cl1332_mtr_nuplan_118\exec\supp01\SUMS_BEFORE_START_r3.txt  09836405e7b827c01a7b579620a9b27655a78d7f3b68a53136dd07325c730776
T5\cl1332_mtr_nuplan_118\exec\supp01\start_r3\START_CAUSE_FULL_r3.sh  189640e7287091abe67530c44ff1a8dc7e20e0c7ac22c52091f9689cb0890a7c
T5\cl1332_mtr_nuplan_118\exec\supp01\tools\plan_cause.py  ee5251cdde6873d5246fc40cc1a2bac869233a11f3bf5ea00a2c912da642fb5b
T5\cl1332_mtr_nuplan_118\exec\supp01\tools\diag_full_s07.py  1cbd67c92aee1a6cc3586cac2dba30be4cb47abd196cfa6d2e1abda0f2ebb359
T5\cl1332_mtr_nuplan_118\exec\supp01\tools\diag_full_s06.py  d7c1c320317c8ae6bad11ef9610758fc715e31ca844041e265397c57ae73ba82
T5\cl1332_mtr_nuplan_118\exec\supp01\tools\DIFF_diag_full_s07.txt  138be22bd348e2e75b3dd5c93600f041ffc473fef567ad5525a2602f89d6073d
T5\cl1332_mtr_nuplan_118\exec\supp01\tools\DIFF_diag_full_s06.txt  0c229e2efaa063a52318d0d354e87b03be2eb54378064b174b074eaac24e7852
T5\cl1332_mtr_nuplan_118\exec\supp01\tools\merge_cause.py  7da3366842fb9ffdd4f95ff3290b13cc78ac9a28a414628e33d1885d47cb9a15
T5\cl1332_mtr_nuplan_118\exec\supp01\TEST_CAUSE_t6.txt  889f8f241dffaf3ea97f2e10b6db95bca442684fa7c903f08976c9535ee15861
T5\cl1332_mtr_nuplan_118\exec\supp01\TEST_START.txt  bc8b67cbf349dcf6e17aedb2b1794ca9cfdc1c11ff49c98fb7597aa9c2737e5e
T5\cl1332_mtr_nuplan_118\exec\kit08\STEPS_SEED08_r2.md  2b127a9956c2bf25b429c5d0604917a5dcedaa9de3d5715de76937603abf60f0
T5\cl1332_mtr_nuplan_118\exec\kit08\two_card_ledger.py  5ab4aabf0a7fba0fdd3762b531ccdeab9ee36beef5d5004525883a69f58f0285
T5\cl1332_mtr_nuplan_118\exec\kit08\judge_k4.py  87bacccb81a75feab38d727ad2a9dc3960564b38c62d6b086296f3d9c30ba7d0
T5\cl1332_mtr_nuplan_118\exec\kit08\make_seed_r4.py  e721923e42882762814417972d92e4dff13ba26d6d1554a6ddc9705a072c7b58
T5\cl1332_mtr_nuplan_118\exec\kit08\make_set_r3.py  1801bcb95adf25ade28d2756b000ec057c96f6a97bf4fbe46c1e2dc1b0273f27
T5\cl1332_mtr_nuplan_118\exec\kit08\DIFF_make_seed_r4.py.txt  d8d101e6a00ccb1124f493460d872aa96f788dec9ce81b36ca37aca010b7b0d4
T5\cl1332_mtr_nuplan_118\exec\kit08\DIFF_make_set_r3.py.txt  e4687474e6701c0cb4719a730c789a66bc30aac3af3d434022e0fc762a42c39d
T5\cl1332_mtr_nuplan_118\exec\kit08\check_gpu0_jobs.py  a76b9bbcc36e9b9bbbe667a226548b8ba9ab4ce148542793447fd30ed32134e8
T5\cl1332_mtr_nuplan_118\exec\kit08\test_two_cards.py  d172f2ea69454af70f18092da758ece781a02bfbdd82a6193cda8ba356660ad9
T5\cl1332_mtr_nuplan_118\exec\kit08\test_set_r5.py  190e8bccec55b758161786ac0e424883ee0b24bafc119f374feb505ba316f8ce
T5\cl1332_mtr_nuplan_118\exec\kit08\test_start_s08.py  212d0a0a38770c9ae9a56f4c638ef0d3a482fc20c1e4f39461e233ef20ff1e4c
T5\cl1332_mtr_nuplan_118\exec\kit08\records\TEST_TWO_CARDS.txt  02919727a9b9cba2045228b6d9eefba074f9aa8b19c4490e0778319f9e339c23
T5\cl1332_mtr_nuplan_118\exec\kit08\records\TEST_SET_r5_02.txt  d88a7dad550b651fa27022cf3d6e7d0a812931d701272a1544a6b285589520da
T5\cl1332_mtr_nuplan_118\exec\kit08\records\TEST_START_S08_02.txt  c03bc47e718d328f95fda677f534e105258419bae87084bf6ac039b771bd1138
T5\cl1332_mtr_nuplan_118\exec\kit08\records\CHECK_GPU0_JOBS_r3.txt  0984a0b3d051cfa14a1cad6482d7538897a9e79686f35798551c5a4155e1a107
T5\cl1332_mtr_nuplan_118\exec\kit08\test_memory_fix.py  6de2f4637c26ed81953acb7bc3a3ebf7fe8bdccb363c0307872daec413865633
T5\cl1332_mtr_nuplan_118\exec\kit08\records\TEST_MEMORY_FIX.txt  f3aef97e9e81a31dafc3a45ebd448b32199453c00820293ea3a269edee0a6596
T5\cl1332_mtr_nuplan_118\exec\supp01\report\SCAN_SUPP01.txt  b008caeae1d0e57ec0cb54b9d0df1ecc14bf3ee2f0115a6e49d8be316dbf857a
```

```claims
C01 | exec | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py | 93539e52c6ca30c27ad929c420a6a795622567e7ae5ccc0c633a513a4d710bf6
C02 | sha | T5\cl1332_mtr_nuplan_118\SUPP01_MTR_NUPLAN_118_FULL_COMPARE_CAUSE_20261224.md | 8fcfe8abdbaf81bafed7c4eed45a545556d17c9d3b419f994102b576bf08bc65
C03 | ruling | T5\cl1332_mtr_nuplan_118\exec\OWNER_MT118_01.txt | 8 | contains "不读标签，不评分"
C04 | output | T5\cl1332_mtr_nuplan_118\CLAIMS_SUPP01_MTR_NUPLAN_118_FULL_COMPARE_CAUSE_20261224.txt | regex ^RESULT: PASS$ | exactly 1
C05 | line | T5\cl1332_mtr_nuplan_118\SUPP01_MTR_NUPLAN_118_FULL_COMPARE_CAUSE_20261224.md | 53 | contains "06 当时用两张卡跑，两卡对照逐位相同"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\REPORT_CL1017_27_K4_CERT_ZERO_GATES_S06_20261213.md | 63 | contains "一颗种子、2,915 个窗口、一张 4090"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\REPORT_CL1017_27_K4_CERT_ZERO_GATES_S06_20261213.md | 19 | contains "所以噪声按放行件用两张卡跑"
C10 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_final_03.txt | regex ^PASS F[1-5]  | exactly 10
C11 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_final_03.txt | regex ^VERDICT cause established: single-precision rounding, amplified by map selection$ | exactly 2
C12 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_final_03.txt | regex ^SELFTEST 5/5$ | exactly 2
C13 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_final_03.txt | 53 | contains "FACT largest gap between the packings, mm: single 181.4566 double 2.1e-10"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_final_03.txt | 180 | contains "FACT largest gap between the packings, mm: single 355.1496 double 2.02e-10"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_final_03.txt | 54 | contains "FACT changed selections: single 2572 actions, double 0 actions"
C16 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_final_03.txt | 181 | contains "FACT changed selections: single 2218 actions, double 0 actions"
C17 | line | T5\cl1332_mtr_nuplan_118\exec\supp01\tools\diag_full_s07.py | 106 | contains "E.load_input(Path(job['inputs_root']) / r['window_id'] / 'INPUT.json', r['input_sha256'])"
C78 | line | T5\cl1332_mtr_nuplan_118\exec\supp01\tools\diag_full_s06.py | 115 | contains "E.load_input(Path(job['inputs_root']) / r['window_id'] / 'INPUT.json', r['input_sha256'])"
C18 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_final_03.txt | regex ^CHANGED_TOP1 .*"window": "878e6a207fb5cddfcbf35a1a89c0565abb63c8f3bc1250200c9f6be06fa6f383" | exactly 1
C19 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_final_03.txt | 55 | contains "FACT above 1 mm in single: 2475, of these with a changed selection 2475"
C28 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_final_03.txt | 182 | contains "FACT above 1 mm in single: 2127, of these with a changed selection 2127"
C29 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_final_03.txt | 56 | contains "FACT above 0.1 mm in single without changed selection: 21, largest 0.2285 mm"
C35 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_final_03.txt | 183 | contains "FACT above 0.1 mm in single without changed selection: 7, largest 0.1322 mm"
C36 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_final_03.txt | 42 | contains "FACT companions: 30 above 0.1 mm, largest 0.9575 mm"
C37 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_final_03.txt | 169 | contains "FACT companions: 10 above 0.1 mm, largest 0.6471 mm"
C20 | sha | T5\cl1332_mtr_nuplan_118\exec\supp01\ACCEPTANCE_PLAN_SUPP01.md | 1db6d0d78841b96a5c4ccc54b2ca5c6421f0d2c3ffcd17c6e4a1ccdb23dfa06a
C21 | exec | T5\cl1332_mtr_nuplan_118\exec\supp01\tools\plan_cause.py | ee5251cdde6873d5246fc40cc1a2bac869233a11f3bf5ea00a2c912da642fb5b
C22 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_wait_plan_01.txt | regex ^COUNT EQUAL  | exactly 2
C23 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_wait_plan_01.txt | 19 | contains "PLAN {"batches_of_the_formal_ledger": 2052, "companions": 4954"
C24 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_wait_plan_01.txt | 51 | contains "PLAN {"batches_of_the_formal_ledger": 1926, "companions": 4263"
C25 | sha | T5\cl1332_mtr_nuplan_118\exec\supp01\tools\DIFF_diag_full_s07.txt | 138be22bd348e2e75b3dd5c93600f041ffc473fef567ad5525a2602f89d6073d
C26 | exec | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\judge_float64_r2.py | 85876d5573cf3e6c072c2eaa2804c71422ad450a34b1bbe7be461b380e02302f
C30 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_wait_plan_01.txt | 18 | contains "MARGIN_RULE 3 of 3 changed actions hold"
C31 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_wait_plan_01.txt | 50 | contains "MARGIN_RULE 3 of 3 changed actions hold"
C32 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_final_03.txt | 40 | contains "CAUSE_END s07 JUDGE_EXIT 0"
C33 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_final_03.txt | 167 | contains "CAUSE_END s06 JUDGE_EXIT 0"
C34 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_wait_plan_01.txt | regex ^2026-12-24T07:59:3[59]\+08:00 plan exit 0$ | exactly 2
C40 | sha | T5\cl1332_mtr_nuplan_118\exec\kit08\STEPS_SEED08_r2.md | 2b127a9956c2bf25b429c5d0604917a5dcedaa9de3d5715de76937603abf60f0
C41 | sha | T5\cl1332_mtr_nuplan_118\exec\kit08\judge_k4.py | 87bacccb81a75feab38d727ad2a9dc3960564b38c62d6b086296f3d9c30ba7d0
C42 | sha | T5\cl1332_mtr_nuplan_118\exec\kit08\two_card_ledger.py | 5ab4aabf0a7fba0fdd3762b531ccdeab9ee36beef5d5004525883a69f58f0285
C43 | sha | T5\cl1332_mtr_nuplan_118\exec\kit08\make_set_r3.py | 1801bcb95adf25ade28d2756b000ec057c96f6a97bf4fbe46c1e2dc1b0273f27
C44 | output | T5\cl1332_mtr_nuplan_118\exec\kit08\records\TEST_TWO_CARDS.txt | regex ^ALL_HOLD 18 of 18 | exactly 1
C45 | output | T5\cl1332_mtr_nuplan_118\exec\kit08\records\TEST_SET_r5_02.txt | regex ^SUMMARY 37/37 | exactly 1
C46 | output | T5\cl1332_mtr_nuplan_118\exec\kit08\records\TEST_START_S08_02.txt | regex ^ALL_HOLD 19 of 19 | exactly 1
C47 | output | T5\cl1332_mtr_nuplan_118\exec\kit08\records\CHECK_GPU0_JOBS_r3.txt | regex ^ALL_HOLD 11 of 11 | exactly 1
C48 | output | T5\cl1332_mtr_nuplan_118\exec\kit08\records\CHECK_GPU0_JOBS_first_reference_wrong.txt | regex ^NOT_ALL 8 of 9 | exactly 1
C50 | sha | T5\cl1332_mtr_nuplan_118\exec\REPORT_MTR_NUPLAN07_LEDGERS_118_20261224_r2.md | 5072027865c0d9db633a54d9e28a41c7666e60ac113148dc33ebc798af8cbd14
C51 | line | T5\cl1332_mtr_nuplan_118\exec\compare_s07\START_FULL_COMPARE_S07_r2.sh | 422 | contains "echo "$(date -Is) FULL_EXIT $?""
C52 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_all_watch_09.txt | 48 | contains "NAMED_VALUES 3 of 3 hold"
C53 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_all_watch_09.txt | 62 | contains "NAMED_VALUES 4 of 4 hold"
C54 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_all_watch_09.txt | regex ^READBACK PASS .*"n_problems": 0 | exactly 2
C60 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_start_cause_full_01.txt | 315a39aebad7500ce6e78798b1280179b43ac0ead19dfa8ff11f28c57845f970
C61 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_start_cause_full_03.txt | 53 | contains "START_DONE"
C62 | output | T5\cl1332_mtr_nuplan_118\exec\supp01\TEST_START.txt | regex ^ALL_HOLD 6 of 6 | exactly 1
C63 | output | T5\cl1332_mtr_nuplan_118\exec\supp01\TEST_CAUSE_t6.txt | regex ^ALL_HOLD 14 of 14 | exactly 1
C64 | sha | T5\cl1332_mtr_nuplan_118\exec\supp01\SUMS_BEFORE_START_r3.txt | 09836405e7b827c01a7b579620a9b27655a78d7f3b68a53136dd07325c730776
C70 | sha | T5\cl1332_mtr_nuplan_118\exec\supp01\report\SCAN_SUPP01.txt | b008caeae1d0e57ec0cb54b9d0df1ecc14bf3ee2f0115a6e49d8be316dbf857a
C80 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_exit137_probe_01.txt | 64 | contains "2026-12-24T08:40:29+08:00 PART_01 exit 137"
C81 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_exit137_probe_01.txt | 67 | contains "2026-12-24T09:23:45+08:00 PART_01 exit 137"
C82 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_exit137_probe_01.txt | 68 | contains "2026-12-24T09:24:45+08:00 PART_01 try 2"
C83 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_exit137_probe_01.txt | 154 | contains "MemTotal:       131385724 kB"
C84 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_exit137_probe_01.txt | 169 | contains "SwapFree:             64 kB"
C85 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_watch_01.txt | 9 | contains "3264691       51:57 67233088 "
C86 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_exit137_probe_01.txt | 207 | contains "memory.peak 116528832512"
C87 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_exit137_probe_01.txt | 203 | contains "oom 0 oom_kill 2 oom_group_kill 0"
C88 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_exit137_probe_01.txt | regex ^  memory\.max max | exactly 3
C89 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_exit137_probe_01.txt | 217 | contains "dmesg: read kernel buffer failed: Operation not permitted"
C90 | line | T5\cl1332_mtr_nuplan_118\exec\supp01\tools\diag_full_s06.py | 137 | contains "chosen[t_] = [x[m] for x in sel.layers]"
C91 | output | T5\cl1332_mtr_nuplan_118\exec\kit08\records\TEST_MEMORY_FIX.txt | regex ^ALL_HOLD 4 of 4 | exactly 1
C92 | sha | T5\cl1332_mtr_nuplan_118\exec\supp01\serial\DIFF_run_r2.txt | e99b6a174b6938f94726ff8b2d5b1de80b312ce61d9e5c7523b7a2ab8f68d443
C93 | output | T5\cl1332_mtr_nuplan_118\exec\supp01\serial\TEST_SERIAL.txt | regex ^ALL_HOLD 6 of 6 | exactly 1
C94 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_start_s06_after_07_01.txt | 9 | contains "2026-12-24T09:54:55+08:00 waiting for seed 07"
C95 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_mem_02.txt | c042348a4eea5c6d266a36bc96167f78159210a2abb4921f48a4c037de030477
C71 | ruling | T5\cl1332_mtr_nuplan_118\exec\OWNER_MT118_02.txt | 4 | contains "重跑如果再被终止，不要第三次照原样跑"
C72 | ruling | T5\cl1332_mtr_nuplan_118\exec\OWNER_MT118_02.txt | 9 | contains "07 跑完再接 06，以及 80 GiB 内存线、被终止就停，都批准"
C73 | ruling | T5\cl1332_mtr_nuplan_118\exec\OWNER_MT118_02.txt | 8 | contains "06 PART_01 第三次的结果保留，照原判据核对，偏离写进报告"
C74 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_state_02.txt | 15 | contains "2026-12-24T10:37:12+08:00 PART_04 exit 0 waits 0 failures 0"
C75 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_exit137_probe_01.txt | 17 | contains "2026-12-24T08:54:30+08:00 PART_01 exit 0 waits 0 failures 0"
C76 | ruling | T5\cl1332_mtr_nuplan_118\exec\OWNER_MT118_02.txt | 10 | contains "08 的检查点一到，08 优先"
C77 | output | T5\cl1332_mtr_nuplan_118\exec\supp01\serial\TEST_PAUSE.txt | regex ^ALL_HOLD 8 of 8 | exactly 1
C96 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_mem_02.txt | 236 | contains "2026-12-24T10:12:57+08:00 PART_01 exit 0 waits 0 failures 2"
C97 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_mem_02.txt | 237 | contains "CAUSE_END s06 PAUSED before PART_02"
C98 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_mem_02.txt | 208 | contains "10:10:48 s07_GiB 39.3 s06_GiB 62.8 "
C99 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\supp01_mem_02.txt | 226 | contains "10:12:19 s07_GiB 39.2 s06_GiB 62.7 MemFree: 0.8 MemAvailable: 7.5 "
N01 | nocode | 分级说明
N02 | nocode | 本次没有做的事，由我逐条核过派发后写下
N03 | nocode | 占位输入和替身的性质，由我说明
N04 | nocode | 底单各行的分类由我判断
N05 | nocode | 对扫描输出的归类说明
N06 | nocode | 由第三次的内存记录和 07 各部分的起止时间推出，不是当时的读数
N07 | nocode | 本会话里发生的先后次序，由我说明
```
