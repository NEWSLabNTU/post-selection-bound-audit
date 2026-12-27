# 科研（11）总报（二）第 4 版｜12 月 22 日 17 时接续以来的全部任务，合成这一份
Tier 1 - 本件报告已经做完的事；写错会让负责人、主线和统筹按错的状态安排下一步，恢复途径是照所附记录更正重发。本件不发令，不开新的运行，不读受限读数。
Action: none

科研（11），Claude Code。2026-12-22 22:43，台北时间。给负责人，由负责人转主线总表和统筹。范围是 12 月 22 日约 17 时接续科研（10）以来的全部事情：08 C 看守、NDPNet S5 提速移植与起跑、DenseTNT T1 两次只读导出、首读字段补充件，以及负责人看过第 3 版后那条消息的各项 [C166]。12 月 21 日那份总报不动。

**本版取代 21:26 那一版**（REPORT_TOTAL_KEYAN11_20261222_r3.md，dc95bb6d…）[C167]。旧版文件不动；今天的事只看这一份。本版新增：S5 首组判定；负责人第二项的两处修改及反例；T1 换用提速文件；自造数据走查；发令前检查；08 C 22:02 的读数。

## 一、新的正式结果

本件没有写入新的正式数字。

**NDPNet S5 新号 E9-S5-125705-p01：三路首组都判 continue，22:25:05 到 22:25:07。** 这是用时判定，不是读数；S5 还没有任何组的结果 [C236][C238]。

|路|首组秒数|首组上限|代码估计总时长|峰值内存|
|---|---|---|---|---|
|A（36 组）|3,852.4 [C225]|4,976.2 [C225]|180,108 秒，约 50.0 小时 [C224]|10,791,018,496 字节，约 10.05 GiB [C226]|
|B（36 组）|3,850.8 [C228]|4,976.2 [C228]|180,036 秒，约 50.0 小时 [C227]|10,794,360,832 字节，约 10.05 GiB [C229]|
|C（35 组）|3,851.3 [C231]|5,119.2 [C231]|175,245 秒，约 48.7 小时 [C230]|10,827,993,088 字节，约 10.08 GiB [C232]|

- 三路的估计都在 64 小时（230,400 秒）以内 [C233]，峰值内存都在每进程 20 GiB 的检查线以下。
- 估计式是代码自己的：初始化 + 首组 + 1.25 × 首组 × 余下组数 + 7,200 秒尾段。

## 二、实际开始或结束的

按时间倒序。

1. **S5 首组判定，22:25。** 22:35 只读查看所见（ssh_log #10661）[C236][C235]。
   - 三路都已进入第 2 组 [C237]。
   - 看守 bafss1ydy 照约定停下。另起只读看守 b4f2nzfk6（wait241_s5_02.py）[C239]，每小时看一次。某路退出、出错、判停，或连续两次读不到，它就停下叫我。
2. **T1 发令前检查第 2 版，22:25。** precheck_t1_r2.py（be0df916…）[C201]。
   - p01 包和本机测试包都通过 [C203][C202]。
   - 盘上拿掉增补的树停 4 项 [C204]。盘上和清单里都拿掉增补（即 DenseTNT T1 的情形），停 3 项 [C205]。
   - 第 1 版在好树上也停了 3 项 [C206]，过严。原因见第三节第 2 条。
3. **T1 自造数据走查（快版），22:23 到 22:25。** walk_t1_r5q.py（a58e298d…）[C193]，经正式入口走到三颗合并结束。
   - 好树：合并投影 complete，三颗都过；披露文字、等级、读数文字和 B 句子句都在；判 PASS [C194][C195][C197]。
   - 合并时打开 5 个文件，都在包清单里，摘要都相符 [C196]。
   - 拿掉增补的树：入口照常走完 [C199]。合并投影 failed，阶段 reading，类别 unexpected_FileNotFoundError，判 FAIL，并单独报出 [C198][C200]。这与 DenseTNT T1 在 241 上的记录相同 [C64]。
   - 快版把策略训练的步数换成该模块自带的冒烟步数 1、2、3。它不算正式走查。
4. **T1 自造数据走查（全步数），22:13:46 起，仍在跑。** walk_t1_r5.py（830273ba…）[C209][C223]。见第四节。
5. **T1 入口第 2 版，21:58。** 原因见第三节第 1 条。
   - bind_pc.py r2（656282b4…）[C176]，MATCH 已换成 p01 [C183]。
   - 核对 check_delta.py r2：收 2 例，拒 23 例，其中含旧号 a01-r3 的身份 [C178][C179][C181]。
   - 读本差异：对第一棵 T1 树，6 个改，3 个加，56 个相同 [C180]。
   - 入口件 r2：training30、env_link_pc、entry30 三个重算，accept30 不变 [C187][C188][C189][C190][C191]。
6. **内容核收改为 p01，21:47。** receipt_p01.py（943b62d9…）[C168]。
   - 测试 check_receipt_p01_r2.py：收 3 例，拒 62 例，全部符合预期 [C169][C170][C171]。
   - 旧包身份放进去拒收 [C173]；旧的 20 个退出码收尾形式也拒收 [C174]。
   - receive5.py 按摘要 b11cd40f… 核，身份相符 [C172]。
7. **08 C 仍在跑，没有退出。** 22:02 读数 4,555/5,858 窗，父进程和 certificate_produce 都在 [C215][C216]。我没有签，也没有收。
8. **以下是第 3 版已报的，照旧。** S5 起跑于 21:12:19 [C81]；p00 探路；两次 DenseTNT 只读导出；S5 本机验收。详见附录。

## 三、真实卡点

- **S5：** 没有卡点，三路在跑。
- **T1：** 我这一侧的准备都已做完；T1 正式首读仍等负责人批 [C80]。

以下两条是本段查出的事实，都已在我的副本里处理，请统筹核收时知悉。

1. **p01 包的 code.json 末尾没有换行。** 诊断脚本断言紧凑形式等于文件字节加一个换行，运行通过 [C265][C186]。
   - 文件摘要是 a7f7d951… [C186]。T1 入口的 entry30.version() 和 training30.bind 算的是紧凑 JSON 加换行，得 bda06337… [C185]。两者内容相同。
   - 旧包的 code.json 是紧凑形式，两种算法得数相同，所以以前没暴露。
   - 我第一版的 bind_pc（269ec51e…）[C219] 把读本身份写成了文件摘要。自造数据走查在入口被拒，报 "NDPNet T1 receipt mismatch" [C192]。
   - 改法只在我的 T1 副本里。四个模块的读本身份都钉紧凑形式 bda06337… [C184]；bind_pc 另钉文件摘要 a7f7d951…，先核文件字节，再要求它的紧凑形式等于读本身份。
   - S5 不受影响：S5 入口比的是解析后的内容。241 上的 p01 包没有动。
2. **增补在包清单里，但不在读本清单 code.json 里。**
   - 所以 T1 入口本身查不出增补缺失。快版走查已证实：拿掉增补，入口照常走完，只有合并投影失败 [C199][C198]。
   - 防线有两道：发令前检查 precheck_t1_r2 [C204][C205]，以及入口之后的判定 t1_judge [C200]。
   - 投影绑定登记了四份文件。其中冻结记录、实现说明、读本修订三份只按摘要登记，代码不打开 [C207][C208][N03]；p01 包也只带增补。
   - 第 1 版检查要求四份都在，所以在好树上也停。第 2 版把这三份列为提示，改为核合并时实际打开的 5 个文件 [C196]。

## 四、剩余时间及依据

- **S5（首组实测，其余为外推）。**
  - 实测：三路首组都约 3,851 秒 [C225][C228][C231]，初始化约 514 秒 [C233]。
  - 代码的估计：A、B 约 50.0 小时，C 约 48.7 小时 [C224][C227][C230]。从 21:12:19 起算 [C81]，约在 12 月 24 日 23 时 15 分以前跑完。
  - 按首组线性外推（不乘 1.25，不加尾段）：A、B 约 12 月 24 日 11 时 53 分，C 约 10 时 48 分。各组用时不等，这只是外推。
  - 硬上限止于 12 月 25 日 13:08:35 [C101]。
  - 第 3 版照主线推断写的每组 2,000 到 3,300 秒偏快了 [C02]；实测约 3,851 秒，首组判定也比推断的晚。
- **08 C（外推）。** 21:02 读到 4,446 窗，22:02 读到 4,555 窗，这一小时走了 109 窗 [C113][C215]。
  - 还剩 1,303 窗。按每小时 91 到 129 窗算，约在 12 月 23 日 8 时到 13 时之间做完窗。
  - 各窗难度不均，这只是外推。
- **T1 全步数走查（推断）。** 22:13:46 起跑。栈记录显示时间都花在策略训练 [C210]：每颗 3 种策略，各 5 个外折，每折 5 次拟合，每次最多 10,000 步，批量 8,192 [C211][C212]。
  - 前 7 分钟做完一个外折的 5 次拟合 [C260]，约 80 秒一次。照此每颗约 1.7 小时以上，三颗约 5 小时以上，约 23 日 3 时以后才完。
  - 它只在本机跑，不影响 S5 和首读的安排。

## 五、下一步

- **S5：** 看守 b4f2nzfk6 每小时只读看一次。三路都正常结束后，照负责人的话用 receive5.py 收，不再等负责人 [C261]；再用 receipt_p01.py 核内容。出错就留全部记录，不重试，报告。
- **08 C：** 看守 bubvn6uh9 继续每小时只读看一次，下一次约 23:02。看到退出就报，不签也不收。
- **T1 全步数走查：** 跑完后把结果写进下一版总报；与快版不同就报。
- **T1 首读：** 字段沿用分出会话的那份清单，不另写 [C263]。负责人批首读后，照发令前检查、正式入口、t1_judge 的顺序执行。我这一侧不再有待改的文件。
- **DenseTNT：** 归分出来的会话，我不碰 [C262]。

## 六、真正需要裁定的

**负责人：没有。**

**「主线总表（二）」：** 下面两条照第 3 版，仍请回复。

1. 逐窗出手标志怎么写 [C114]。
2. B 令“两份先验的 C_eval 彼此全精度相等”的理解，见第 3 版第六节 [C50]。

**统筹，核收时知悉：**

1. T1 读本身份钉的是紧凑形式 bda06337…，不是 p01 包里 code.json 的文件摘要 a7f7d951…。理由见第三节第 1 条。
2. 增补不在读本清单里，T1 入口本身查不出它缺失。发令前检查和入口后的判定都要用上。
3. 负责人要的两个反例（旧包身份放进去必须拒收）都在测试里，都拒收了 [C264][C173][C181]。
4. 我的走查和检查程序都在 T5\cl1329_keyan11\ndp_t1\ 下，清单见附录壬。

**我自己的一处违规，报备。** 本段之前我用过一次 `python -c` 做只读检查，内容是列出一份 FILES.json 的键名，没有读数据 [N04]。之后都写成脚本。

---

## 附录甲　S5 差异清单（原 S5 代码 old01 → 241 候选包 nl04）

旧包 FILES.json 为 b6dfe63e…，99 个文件；新包为 4ec1182a…，103 个文件；88 个文件未变。[C16][C17]

|类别|文件|旧 → 新|
|---|---|---|
|提速，四处|cl240_core.py|00ddbf73 → beca066f|
||menu28.c / menu28.so|无 → 395f4d80 / ac6ce012|
||draws.py|526e1b3d → edc4aee1|
||reader_r2.py|1201d3d0 → 520f92d4（DenseTNT 正式 T1 那一版）|
|随提速必须改的绑定|womdr/projection_bindings.py|411072d5 → 385440dc（第 19 行 cl240_core 摘要）[C51]|
||cl1257_main/main.py|1a9be9f7 → 267040b9（code() 文件清单加 menu28.c/.so）|
||dev35.tar.sha256|09dfa22b → 9b72cc4d|
||code.json、FILES.json|随之重算|
|调度，按“做法从简”|删 parent.py、lane.py、admission.py|入口拒绝它们出现|
||加 lanes5.py、rec5.py、bridge5.py、entry5.py、outer5.py|146a4f23 / d1514b9d / e56636a7 / 569874b5 / 3f9f711c|

科学部分保持不变：107 组及其顺序、随机流 125705、三颗、两视图、每次干预重拟合、固定策略换目标、七项对照、1e-6 容差。独立复算模块原字节不动。解释器、NumPy、Torch 版本不动，每进程 20 GiB 检查线也不动。三路分桶是事先固定的，桶内顺序不变，没有动态放行，也没有续跑和重试。

## 附录乙　验收表（本机，自造数据，pcl04 包）

全套由 check/collect5b.py（3f185d1d…）一次跑完，回执是 runs/RECEIPT_PC_BATTERY_f4.txt。[C12][C38]

|性质|检查脚本|必过情形|必败情形|结果|
|---|---|---|---|---|
|1 移植前后结果相同|compare5.py 7b4461fc…|旧码串行对新码串行：107/107 组逐行、七项对照相等，归约摘要两边都是 7a5a473b…；旧码串行对新码三路：归约相同|A 路第 1 桶第 2 组换用第 3 组的目标：独立复算在 reference 阶段拒收，不写结果|符合 [C14][C15]|
|2 独立复算不用编译函数|p2_compiled5.py 48560931…|第 0 桶 7 组：编译函数被调 14,175 次，其中来自独立复算 0 次；独立复算字节与旧码相同，只引入 hashlib、math、numpy|第 4 桶把编译函数强行接入独立复算：705,036 次中有 696,648 次来自独立复算，判 FAIL|符合 [C31][C48]|
|3 20 个桶各跑一次|p3_buckets5b.py 2ee3ad0e…|三路计划与串行计划通过，19 个真实包全收|计划缺桶 7、重复桶 7、桶 0 不在最后、桶 0 进两路，都拒收；包缺一个、重一个、多一个、改一字节、标错、来自别的运行，都拒收；已跑完的根目录再领号，也拒收|符合 [C52]|
|4 首次异常留得下|p4_fault5.py 254dd1f8…|B 路在 bind、series、reference、seed、fit_F0-29、fit_F0-36-weight6、policies、joint、group_end、packet 十处人为抛错；C 路在 wait_peers、verify_peers、reduce、sink 四处抛错；B 路从外部杀掉；首组超预算|无。每个例子都核：只有一条异常记录，阶段、类型、时刻都在，且不写归约|符合 [C53][C56]|
|静态|static5.py 40eb760b…|nl04、pcl04 两包的 241 侧文件静态与局部检查|—|符合|

## 附录丙　比对回执

- 旧码串行参考 REF_old01_serial_b.json（e1db2fd5…，2,379.1 秒）与新码串行参考 REF_pc02_serial_b.json（52c507b8…，2,020.0 秒）逐组比较：107/107 组相等，归约摘要两边都是 7a5a473b…（全文见 [C15]）。[C14][C15][C36][C37]
- 新码三路全程：A、B、C 三路都退出 0，共 107 组，归约与上面相同。[C15]
- 这些秒数是本机自造数据上的用时，不能拿来推 241 的真实用时。

## 附录丁　工程事项、事故与限度

1. **第五处文件。** projection_bindings.py 第 19 行写死了 cl240_core 的摘要，main.py 的 code() 清单要列入 menu28.c 和 menu28.so，dev35.tar.sha256 和 code.json 也要随之改 [C16][C51]。没有这些改动，入口会拒收。负责人授权的“四处文件”要靠这几处绑定才能生效。
2. **PC 内存事故，18:41。** 我同时开了约 26 个测试进程，把本机提交内存用尽了。
   - 后果一：一条 P2 检查死于 MemoryError。[C33]
   - 后果二：faultC_wait_peers 例子的 B 路在投影阶段出了一次非注入异常，位置在 s5_timing.require。[C32]
   - 这是环境原因。我加记录钩子重跑了该例（faultC_wait_peers_r2），没有再现投影失败；P2 重跑也通过了。[C31]
   - 原记录都保留，汇总回执里也列为事故。
3. **汇总脚本自身的错。** collect5.py 读到空的 P2 文件就崩了。我复制出 collect5b.py，只改输出目录和 P2 文件路径，全套重跑一次。原文件不动。
4. **验收计划的摘要没有在第一次运行前单独登记。** 各检查脚本的摘要以回执所列为准。
5. **限度。** 本机是 Windows，Python 3.9.13、NumPy 2.0.2，数据是自造的。241 那一侧只做了静态检查，没有在 241 实跑，包括 Linux 隔离、平台守卫、真实输入、.so 在 Linux 下加载。启动前的三路空跑会是这些路径在 241 上第一次走通。

## 附录戊　S5 起跑实况（照放行件执行）

每一步都经 ssh_log.py 留记录 [C146][C147][C148][C149][C150][C151][C152]。脚本都在 T5\cl1329_keyan11\ndp_s5_port\l241\ 下。

|步|记录|时刻|结果|
|---|---|---|---|
|只读预检|#10539|21:00|a02 在 cpu23；p00、p01 都不存在 [C111][C112]|
|p00 探路|#10561|21:07:52|三路退出码 7，14 项都符合预期；再起一次因占名被拒 [C107][C108][C109]|
|p01 建根、写授权件、空跑|#10562|21:08|授权件 8e4d6043…；三路空跑都没输出，停在 STOP dry，没有起跑 [C92][C93]|
|空跑诊断|#10563|21:10|不带单线程变量：24 个线程，入口拒收；带外层环境：退出 0，dry=ok [C95][C96][C97]|
|续空跑并起跑|#10564|21:12:19|三路空跑退出 0，起三路 [C81][C88][C89][C90]|
|状态|#10565、#10566|21:14、21:16|bind 到 plants；两条 `test -e` [C98][C99][C102]|

起跑参数（授权件 grant5.json）[C101]：

- attempt：E9-S5-125705-p01
- 根目录：/home/thsxw/cl1330_ndp_s5_E9-S5-125705-p01
- 包摘要：4ec1182a…
- 三路分桶：A=[1,4,5,6,7,8,9]，B=[2,10,11,12,13,14,15]，C=[3,16,17,18,19,0]
- 核：A=0，B=1，C=3
- 上限 230,400 秒，尾段 7,200 秒，系数 1.25；每进程 20 GiB
- 止于 12 月 25 日 13:08:35

**两处我自己的错。**

1. **空跑行漏了变量。** run_p01.sh 的空跑行只设了 CUDA_VISIBLE_DEVICES，漏了我在第 2 版附录戊写明的单线程变量 [C104]。
   - 入口要求本进程只有一个线程 [C117]，外层给子进程的环境里有这些变量 [C118]。所以正式起跑不受影响，只有空跑被拒。
   - run_p01b.sh 空跑时改用 env -i，加上外层同样的变量 [C105]。
2. **读回误记退出。** run_p01b.sh 读回时把三路都记成 EXITED [C132]。
   - 原因：它只查 exit.json 在不在 [C119]，而外层一起来就以占名方式建了这个空文件 [C120]。
   - 当时三个文件都是 0 字节，进程都在 [C121][C82]。
   - 之后的查看脚本只认非空的退出记录 [C133]。

## 附录己　T1 入口还缺的绑定与 NDPNet T1 估时

**第 4 版注：** 下面列的绑定，本段已在我的 T1 副本里做完，见附录辛。本附录以下是第 3 版原文。

**缺的绑定。** T1 入口若也换用这批提速文件，要按这次 S5 的差异同样改这些地方：

- 包清单加入五个文件：cl240_core、menu28.c、menu28.so、draws、reader_r2。menu28.so 用 241 本机所建的那份，按摘要绑定。
- projection_bindings.py 第 19 行 [C51]。
- dev35.tar.sha256 的对应行。
- main.py 的 code() 清单。
- code.json 和授权件里的身份。
- T1 入口自己的固定摘要。
- 另外，s5_source_pins.json 第 45 行仍固定 T1 的 reader_r2 为旧的 1201d3d0；T1 改用 520f92d4 时，这一行也要改。[C49]
- **增补：** 包里必须有 dev35/governing/projection_sign/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md（3c21d155…）。合并的投影读取要用它；DenseTNT T1 就是缺了它才失败的，241 上已证实 [C66][C69][C98]。
- **首读字段：** 在 sumx2.py 清单和逐窗出手标志之外，加丙节 19 个字段 [C122]。

**估时（推断）。** 依据是 DenseTNT T1 的实测 [C25][C26][C27]：历时 14.21 小时，CPU 合计 62.66 核时，平均 4.41 核，峰值内存 21.3 GiB。NDPNet 的 a02 到 19:08 已单核跑了 33.3 小时，还没完 [C24]，所以只有下限：

- 单算策略训练这一段，照 4.41 核计算，至少约 7.5 小时。
- 如果 T1 其余部分按 DenseTNT 整个 T1 的 62.66 核时保守计入，总历时至少约 21.7 小时。
- 准确数字要等 a02 结束才有。

## 附录庚　DenseTNT 汇总导出细节

- **办法。** 沿用 12 月 22 日四组导出那支程序：服务器端 four.py（024a49ef…），收件端 receive.py（32154fe8…）。只换字段清单，成为 sumx2.py（85056621…）和 receive_sum2.py（97ad3e84…），格式另由 validate_sum2.py（bce15945…）核。[C09][C10][C11][C39][C40]
- **读的文件。** 只读 restricted_summary.json、joint.json 和三份 seed.json，共五份。不打开 actions.jsonl、components.npz、私表和标签。服务器端只用标准库，不做前向。
- **取的字段。** 正好是 B 令四条：
  - gates
  - F0-36-weight6 的逐颗与合并各行、delta_mm
  - 三份 seed.json 的 summary 各项和 top_5pct_H_share
  - controls 的 first、K2、K7
  - joint.json 的投影 site；状态不完整时只报状态
- **小格。** 小格抑制原样保留，缺项留空。
- **核对。**
  - F0-29 的 C_eval、N6、S、W1、W2、W4，按三颗加合并共 24 个指纹，对已收主表的 DENSE_FOUR_POINTS24_01.json（2b6e2977…）全精度核对。restricted_summary.json 和 joint.json 各核一遍。[C41]
  - 两视图的 C_eval 逐组比 float.hex。
  - 两份文件里 weight6 各行、gates、delta_mm 要一致。
  - 每颗的身份和回执也要对上。
  - 任何一项不符就只回报字段名，不出数。
- **本机走通。**
  - 自造数据：171 个反例全部拦下，涉及 80 种停止字段。actions.jsonl 放在那里，从未被打开。哨兵值没有漏进任何输出。[C08]
  - 实际调用链：调真实的 receive_once，真实的专属权限，真实落盘，重复调用被锁挡住；只有传输一段在内存里跑。[C07]
- **第一版的错。** 第一版 sumx.py 的行键判断有错，在自造数据的基本例子上就被拦下了。第一版保留不动，换成第二版。
- **资源。** 只用 CPU，单进程，用时 1 秒，没有占用 MTR 和 NDPNet 正在用的卡和进程名额。

**状态导出（20:41）。** 负责人令见 [C61]。

- **程序。** 由 19:06 那支派生：服务器端 statx.py（373f438c…），收件端 receive_stat.py（ede16d0c…），格式核对 validate_stat.py（9562cd64…）。
- **保留的核对。** 主机、目录和文件检查，joint.json 的 24 个 F0-29 指纹，三颗的回执摘要、身份和门，都与 19:06 相同；这些只用来认证文件，不输出。
- **读的文件。** 只读 joint.json 和三份 seed.json，共四份。restricted_summary.json 这次也不读。
- **取的字段。** 只取负责人列的两条：
  - joint 的 status、analysis_status 下三颗的 status 和 category，以及 failure 的 stage 和 category
  - 三颗 projection 的 status、failure 的 stage 和 category，以及 donor_sequence 的 equal 和 draws
- **只放有界的值。** 状态只认 complete、failed；类别和阶段只认产出程序自己的有界标签格式；抽数只认非负整数。其余任何文字或数字都按字段名停下。
- **本机走通。**
  - 自造数据：131 个反例全部拦下，涉及 60 种停止字段。restricted_summary.json、actions.jsonl、components.npz 放在那里，从未被打开。哨兵值没有漏出。[C75]
  - 实际调用链：真实专属权限，真实落盘，重复调用被锁挡住。[C76]
- **实发时机。** 实发前，另一会话正在每隔十几秒用同一套记录编号连发请求，最后一条在 20:38:52。我等它停了两分多钟才发，避免编号相撞。

## 附录辛　本段的两处修改、T1 换用与走查（12 月 22 日 21:30 以后）

负责人的话见原文记录 [C166]。

**1. 内容核收：receipt_p01.py（943b62d9…）** [C168]

- 取代旧的 receipt_pc.py。旧的绑旧包 b6dfe63e…，要 20 个退出码。
- 现在绑 p01 的包 4ec1182a…、授权件 8e4d6043… 和号 E9-S5-125705-p01。
- 收尾结果改认 receive5.py 的三路结果：
  - 每路退出码 0，组数分别为 36、36、35，CPU 秒大于 0；
  - 合计 107 组；
  - E9 的字节数和摘要与收到的文件一致。
- receive5.py 本身按摘要 b11cd40f… 核 [C172]。
- 内容核法照旧：107 行按登记顺序，5,858 和 3,247 窗，24 个故障事件，有向端点，各项诊断。
- 测试 check_receipt_p01_r2.py（d62aa82c…）[C169]：
  - 收 3 例：自造稳定、自造不稳、S5 真实代码在本机自造数据上的输出 [C240]。
  - 拒 62 例 [C171]。负责人要的反例在内：旧包身份放进去，按包、号、授权件摘要逐项换入和整体换入都拒收 [C173]；旧的 20 个退出码收尾形式也拒收 [C174]。
- 第一次测试停下 [C175]。我把本机自造数据（每颗 25 窗）当成了必收例，被登记的 5,858 窗核法拒收。核收程序没错，是我的预期写错。第 2 版把这一例改为必拒，另造窗数正确的必收例。

**2. T1 入口：bind_pc.py r2（656282b4…）** [C176]

- MATCH 换成 p01 的号、授权件摘要和包摘要 [C183]。核收程序改绑 receipt_p01.py。
- 读本身份钉紧凑形式 bda06337… [C184]，另核 code.json 文件摘要 a7f7d951…。见第三节第 1 条。
- 核对 check_delta.py r2（fa384454…）[C177]：
  - 收 2 例：假结构的投影，receipt_p01 的真实投影。
  - 拒 23 例 [C179]，含旧号 a01-r3 的身份逐项和整体换入 [C181]。
- 对第一棵 T1 树的读本差异：6 个改，3 个加，56 个相同 [C180]。main.py 只改了 code() 和 bind() 两处。
- 第 1 版 bind_pc（269ec51e…）[C219] 的核对也通过了。但它的读本身份写的是文件摘要，走查在入口被拒 [C192]，所以作废。

**3. T1 入口件 r2。** make_t1_entry_r2.py 照原件逐处单点替换，生成以下四件 [C187]：

- training30.py c8bd921f… [C188]
- env_link_pc.py e281b54a… [C189]
- entry30/entry30.py f83de258… [C190]
- entry30/accept30.py dceb6085…，未改 [C191]

**4. 自造数据走查**

- 替换只有四类：数据窗与账本、主机应答、训练表解码、本机构建（menu28.so 在本机重建）。其余都是正式代码。快版另多一类：策略训练步数 [C193][C209]。
- 一个审计钩子记下合并时打开的每个文件，逐个对包清单核摘要。
- 版本经过：
  - r1：本机构建的键名写错，是我工具的错。
  - r2：停在入口，即第三节第 1 条 [C192]。
  - r3：换用 r2 入口件，过了入口，进入第一颗打分；10 分钟未完，我停下。
  - r4：加栈记录，查明时间花在策略训练 [C210]。r2 到 r4 都把训练线程强制为 1，这是我从 K6 测试件抄来的；正式缺省是 8 线程 [C213]。
  - r5：去掉这个强制，全步数，22:13:46 起跑，仍在跑 [C223]。
  - r5q：快版，用策略模块自带的冒烟步数。好树 PASS，无增补的树 FAIL [C197][C200]。
- 正式入口不收冒烟步数 [C214]，所以快版只能当替身，正式走查以 r5 为准。
- 合并时打开的 5 个文件：projected.py [C241]、增补、cl485_core.py、cl474_core.py、cl240_core.py [C243]。

**5. 发令前检查：precheck_t1_r2.py（be0df916…）** [C201]

- 只用标准库，只读，只打印名字和摘要。
- 核五件事：
  - FILES.json 的摘要；
  - 清单里每个文件都在、不是链接、摘要相符，并列出清单外的文件；
  - 投影绑定里的代码文件和增补；
  - 增补单列一行；
  - 合并时实际打开的 5 个文件。
- 四棵树的结果：
  - p01 包 nl04：PASS [C203]
  - 本机测试包 pcl04：PASS [C202]
  - 盘上拿掉增补：STOP 4 [C204]
  - 盘上和清单里都拿掉增补（DenseTNT T1 的情形）：STOP 3 [C205][C218]
- 第 1 版（52fcaafd…）在 pcl04 上停 3 项 [C206]，原因见第三节第 2 条。

**6. 判定：t1_judge.py（13e15127…）** [C242]

- 判过的条件：合并投影状态为 complete，披露文字非空；过关颗数不少于 2 且有等级时，读数文字和 B 句子句也都非空。
- 否则单列一行 “JOINT PROJECTION: 状态 (阶段, 类别)”。
- 只读行政字段。

## 附录壬　文件清单（本机完整路径，SHA-256）

受限的 sumx.json 不列在表里，它的完整摘要见行政核对记录第 4 行 [C54]。

|文件|SHA-256|
|---|---|
|T5\cl1329_keyan11\ndp_s5_port\ORDER_OWNER_NDP_S5_241_20261222.md|b821197412cfd26830277e8df5607dd09b2edb1352ad356f034b5a7db3bba6f5|
|T5\cl1329_keyan11\ndp_s5_port\runs\RECEIPT_PC_BATTERY_f4.txt|07496e54653a67adb1854baf68d5dcf2a0e8a25d1b31f2fa25a2d473561ad4ee|
|T5\cl1329_keyan11\ndp_s5_port\runs\diff\DIFF_old01_nl04.txt|192582950cfee7b13ce277977b53c5b278b05e262197223e4480bfe95d778c1d|
|T5\cl1329_keyan11\ndp_s5_port\nl04\code\FILES.json（241 包）[C17]|4ec1182aa3009f6aee162391c804f0f5c7c59d11e0f0212b30ba04160c21a952|
|T5\cl1329_keyan11\ndp_s5_port\pcl04\code\FILES.json（本机测试包）[C57]|ec44d0a7e04bd11dbd2b3635437051a77244b4ba495fa89714c7be4326669048|
|T5\cl1329_keyan11\ndp_s5_port\check\collect5b.py|3f185d1d9755721d819bc89f0a5f0d2cbb67d7fdf74d0e13f6464b0546fb062d|
|T5\cl1329_keyan11\dense_t1_sum\ORDER_OWNER_DENSE_T1_SUM_20261222.md|380f5b6f84e5b4886ea01fe80a52be17ef53c47c573f56801cf138b7fd0ad12e|
|T5\cl1329_keyan11\dense_t1_sum\sumx2.py|850566214bef066563ac633e4ca6b9b74cc87d4a2dd4516e885e2aec5d7c9731|
|T5\cl1329_keyan11\dense_t1_sum\receive_sum2.py|97ad3e84ad7fdffd5cb7d2e27ec45872d9101dd6e427a189473c0153e1579d1d|
|T5\cl1329_keyan11\dense_t1_sum\validate_sum2.py|bce1594538ff16450c22d74a1874e09fcb4071dd7dafbc76b8c556c4054e45d4|
|T5\cl1329_keyan11\dense_t1_sum\go_sum2.py|c726dc0bb6811fbef82d2bc6e7947e6cdd3ab6a4dc0bd0e601130b122d05d3a9|
|T5\cl1329_keyan11\dense_t1_sum\admin_sum2_10485.txt|972aab5cdfdfc2f0964024bbcd3a4dc5312dc2ca06901f60273311a6b380a90f|
|T5\cl131_post_seed2_tools\phase_b\ssh_log\10485_10.4.42.241\meta.json|f5d0d24b631219d2628278b5121805d8e7b8decba593b03884d3b331ad43058a|
|T5\cl131_post_seed2_tools\phase_b\ssh_log\10486_10.4.42.241\stdout.txt|71fbe949ce4495576e0931dc83db4e6de206fea6f06d4079b6051f6d51466877|
|T5\cl1329_keyan11\status\MTR08C_LOOKS_COPY_20261222_1915.txt|b05eac1733dc5d8cb903788e1f8f701bc4e803cc72c9916bce456b164d44b2c3|
|T5\cl1329_keyan11\dense_t1_sum\ORDER_OWNER_DENSE_T1_STAT_20261222.md|7926a3886a61504f557e5be0b98f35d04b56352253185200b3ec390164ca9135|
|T5\cl1329_keyan11\dense_t1_sum\statx.py|373f438cf35f640dd46a4c0725d291cfa9ac10968ef72ddfb7d99ed619743062|
|T5\cl1329_keyan11\dense_t1_sum\receive_stat.py|ede16d0c6d3ce1dbea09635fd40f1a502705f7871fec61e4cde9157783ab31c4|
|T5\cl1329_keyan11\dense_t1_sum\validate_stat.py|9562cd64effad7e42a24960694376859485be09c54c99e46387a55f9200accbc|
|T5\cl1329_keyan11\dense_t1_sum\go_stat.py|fd596f5093e24267229bc0ec2553e762df4a30392f1dde90add184726fd14798|
|T5\cl1329_keyan11\dense_t1_sum\admin_stat_10505.txt|739a324226a29d2d4957bc012cfb6c0f6d9efc7009529a933ed53012c509ac51|
|T5\cl131_post_seed2_tools\phase_b\ssh_log\10505_10.4.42.241\meta.json|0ef75e7d598b1e58bdb72af9364c79ff544a44d62234c58aa5a914c3635887c8|
|T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-statx-r1\statx.json（只有状态）[C63]|2bfef042020f1ab7395995f6c193331943f0f5e0e6ab35ba601021929e7a2274|
|T5\cl1333_ndp_s5_release\RELEASE_NDP_S5_P01_20261222.md（统筹放行件）[C79]|3b9c7a551a009b82ece95b23027cdcdaef1802bf9a917d7f4ac2d48bcab12058|
|T5\cl1334_first_read_fields\SUPP_FIRST_READ_FIELDS_WOMD_20261222.md（统筹补充件）[C80]|fe12932dfbcbf85d7dd1c8c685c4baa8836d54d8b7e610845542b27593e522ac|
|T5\cl1329_keyan11\ndp_s5_port\l241\probe\outer_probe.py（p00 用）[C135]|0fff0d26098c8d98fe936881c281f5a52d6dee17c860d94d0830eaaaf29cadf0|
|T5\cl1329_keyan11\ndp_s5_port\l241\probe\child5.py（p00 用）[C136]|8d777741ce9f24726581aa0d4b97c8c7b626eabd24a98a9eaabc99aff3f93c06|
|T5\cl1329_keyan11\ndp_s5_port\l241\run_p00.sh [C137]|9acb10357c110ae20f0e0b6eee9665589a01c40291614f04f4b1c73bf1de1676|
|T5\cl1329_keyan11\ndp_s5_port\l241\run_p01.sh [C138]|f909a64a1ae0b901e0c493c692ef4e570dee0bb4e34c8c0b4da107f56503e627|
|T5\cl1329_keyan11\ndp_s5_port\l241\run_p01b.sh [C139]|4e86e2ff17cf38f997b8ce7889876a4b8c349145005a1c8c3ad0e6eda4aead02|
|T5\cl1329_keyan11\ndp_s5_port\l241\diag\dryx.py [C140]|291fbacc451b6896673e4fb8a1ea7bf6595b1d75bed616a068b28aa3c7b88eb8|
|T5\cl1329_keyan11\ndp_s5_port\l241\s5_look.sh [C141]|113b28c1a924df2367a6e2de77cf54203d5ef933ee01f98bc95146229c81b816|
|T5\cl1329_keyan11\ndp_s5_port\l241\look_check_01.sh（含两条 test -e）[C142]|db539aa08487f795d55a12f1323e5ca64bbcf40249ccb2d8a712346002a36a9f|
|T5\cl1329_keyan11\ndp_s5_port\l241\wait241_s5_01.py（S5 看守）[C143]|3b3d1f394b223f9bbc4112d76b8252dca8ff5fb2035e37cf2b536ae36381a4d7|
|T5\cl1329_keyan11\ndp_s5_port\l241\build241.py [C144]|b2b4948338e0e07d5a076a8097fe338601b7c4dcf6a8a2c71f8e3e561e931272|
|T5\cl1329_keyan11\ndp_s5_port\l241\check\standin_run01.txt（本机替身五项）[C145]|aa985816b3c69277023afed8e05adf7336b965290dcd446b206aac7dee1e14c0|
|T5\cl131_post_seed2_tools\phase_b\ssh_log\10539_10.4.42.241\meta.json [C146]|c078f361a0843e98f117b376329d5a157a95052f7afb9f80a5e4bb89742bbb6f|
|T5\cl131_post_seed2_tools\phase_b\ssh_log\10561_10.4.42.241\meta.json [C147]|e2d3fc51f1253a49810732fb0a72ec8e5f90918ba007a930460fee969af69e30|
|T5\cl131_post_seed2_tools\phase_b\ssh_log\10562_10.4.42.241\meta.json [C148]|bc08767380ae6b1a006c106c4c31d7eb8aea0f22f7bb97f4133d4dec70940753|
|T5\cl131_post_seed2_tools\phase_b\ssh_log\10563_10.4.42.241\meta.json [C149]|080ce74db7738d3c8a9bd37ebf9e2882e8c78e600f063ce1eab6b63112a8938c|
|T5\cl131_post_seed2_tools\phase_b\ssh_log\10564_10.4.42.241\meta.json [C150]|704e620f9a720a8a58b0e6c7828c9a883d63053e73d83c9021fe4f589fee61f9|
|T5\cl131_post_seed2_tools\phase_b\ssh_log\10565_10.4.42.241\meta.json [C151]|a9ae8449f6f682058c454ea79ac603c50dfd1cece8731db4c7fb9fd2b3828d7e|
|T5\cl131_post_seed2_tools\phase_b\ssh_log\10566_10.4.42.241\meta.json [C152]|b8bad296bea27b4c20f73b2547ad8872c24026374f6b5c99c11527db8f4352bf|
|T5\cl131_post_seed2_tools\phase_b\ssh_log\10561_10.4.42.241\stdout.txt [C155]|64cc7fd5602e052ce3e295298569899f9d39189674e6c4ed8577004c5aa9c55e|
|T5\cl131_post_seed2_tools\phase_b\ssh_log\10564_10.4.42.241\stdout.txt [C153]|0507206d9a7f9bfa9f7755003b7bb1d510057e2cf47bbd64d6ae0d53c525d976|
|T5\cl131_post_seed2_tools\phase_b\ssh_log\10566_10.4.42.241\stdout.txt [C154]|d58795cf38de6e9dabfe872f9f3261eaf61950d642f5323013462fc9b99a0b83|
|T5\cl1329_keyan11\status\link139\k11w1222210203_139.out（08 C 21:02）[C165]|03ee4646138c55e2348488f26a2e72d3689f2fd0898dbf5fe421e3584fbdf184|
|T5\cl1329_keyan11\ORDER_OWNER_RECEIPT_T1_20261222_r2.md（负责人消息原文）[C166]|131fd28a4f73267a8f0aaf41f82f8e51bc3a5a39aaa6e573b85c5dac555628e2|
|T5\cl1329_keyan11\ndp_s5_port\l241\receipt_p01.py [C168]|943b62d99f20db8627422a132595fd0c9908701560bb26cded5ced88278cb2fa|
|T5\cl1329_keyan11\ndp_s5_port\check\check_receipt_p01_r2.py [C169]|d62aa82c87960af39acf1adf04bd17b79df65606e2b6f82ae964ca4c16bc158a|
|T5\cl1329_keyan11\ndp_s5_port\check\check_receipt_p01_r2_run01.txt [C244]|30073ffcfcba1bccddd21714a8e8fbcf862dff88487d810c6a2b321a48512f27|
|T5\cl1329_keyan11\ndp_s5_port\check\check_receipt_p01_run01.txt（第一次测试，停下）[C245]|26fb0d040053ade7e02e4dfb62dd63fd710f949bf1b3d53b3c91e85799ba20e7|
|T5\cl1329_keyan11\ndp_t1\r2\bind_pc.py [C176]|656282b4a54898755ad4ae7669e6a9fb31a3d1be3ce5f31c4158809db735e834|
|T5\cl1329_keyan11\ndp_t1\r2\check_delta.py [C177]|fa38445473c4ca9cf29d0e8399c629c7f84d2397da961734b1922b5dc2623352|
|T5\cl1329_keyan11\ndp_t1\r2\check_delta_run01.txt [C246]|cb35a487c625521783d7cce59ba76bc7406eb14f3faba728fbc365c91a94cdb4|
|T5\cl1329_keyan11\ndp_t1\r2\reader_link.json [C182]|045b3a65a288562fc4e8fb20130ddc14d3462901c7b15b214b302ab1ec616fdc|
|T5\cl1329_keyan11\ndp_t1\r2\make_t1_entry_r2.py [C247]|f2fe437e59167517fc4b4179f8c8c8cc501d119e35eec4eacb7137ad7ffc1c96|
|T5\cl1329_keyan11\ndp_t1\r2\make_t1_entry_r2_run01.txt [C187]|27da57105b7c95f7699ef5ce814e86adcfa8080a36a5a40220d30e20cd9a323b|
|T5\cl1329_keyan11\ndp_t1\r2\training30.py [C188]|c8bd921fec4c374d0ce12a3019c1da5c66935c882c5774a6e092f784c522c166|
|T5\cl1329_keyan11\ndp_t1\r2\env_link_pc.py [C189]|e281b54a525a8661be2e8cc873efb107e27e4ec65f0be8f3736cfc14ac0e8b04|
|T5\cl1329_keyan11\ndp_t1\r2\entry30\entry30.py [C190]|f83de2581785f7c74f5a17fc46a15eff665c38da8de115a6e946bd7c43909fab|
|T5\cl1329_keyan11\ndp_t1\r2\entry30\accept30.py [C191]|dceb60852eff04090313f82cbc21ce4b03e1e8c0246a77d2e8f2f115f630f65d|
|T5\cl1329_keyan11\ndp_t1\bind_pc.py（第 1 版，作废）[C219]|269ec51e409d642d656afd886273b8fccfaf8c3c1ed4be201be44a0dc75666ff|
|T5\cl1329_keyan11\ndp_t1\walk\diag_code_04.py [C248]|6ddc15d169966ceb3d4ff2ce2c91da70d2e567de957851928f70b22b83f7d76c|
|T5\cl1329_keyan11\ndp_t1\walk\diag_code_04_run01.txt [C249]|ed7995599cfce19e6a8105313a0a6d6e44288e4c86050556001414b3cb3f8463|
|T5\cl1329_keyan11\ndp_t1\walk\walk_t1_r5.py（全步数，在跑）[C209]|830273bafd3a4b6306f7242660c19f0749c34d08321d03f0292ae7b083bed387|
|T5\cl1329_keyan11\ndp_t1\walk\walk_t1_r5q.py（快版）[C193]|a58e298dbe59a73049229d5905f3fef534d1f35b89e99ad2fa57a59a8c151b7d|
|T5\cl1329_keyan11\ndp_t1\walk\walk_r5q_good01.txt [C250]|2983777da3c785bbf4665d5b9179172a7654fda690c9adb42c689e4b1ab1cbcd|
|T5\cl1329_keyan11\ndp_t1\walk\walk_r5q_good01.json [C251]|9d6284899a3d7195014db3799ae58d44b03a91b092bb2f35ed4c44c5377c33c7|
|T5\cl1329_keyan11\ndp_t1\walk\walk_r5q_noadd01.txt [C252]|3e4c77e511a9737fabd39310ad633ea5a690d6e08a8da955dd552286648a574e|
|T5\cl1329_keyan11\ndp_t1\walk\walk_r5q_noadd01.json [C253]|974a96888bea5d8e4303d18fbd63972c06a0a16acd624433d0896be69228df84|
|T5\cl1329_keyan11\ndp_t1\walk\walk_r4_01.json.stacks.txt [C210]|850794a847788a54e9cea043be9cd72b7077d4ab8703e029b1b510fe3b6ac130|
|T5\cl1329_keyan11\ndp_t1\walk\make_noadd2.py [C259]|9ff957fef61b76e4465aaf70b7f1d39cd7d51cbc1766f7f32a9135fc8271d663|
|T5\cl1329_keyan11\ndp_t1\precheck_t1_r2.py [C201]|be0df916fc65b92c881b56f22fe57f08c292a82f6d27093fb5d2622d0e01155a|
|T5\cl1329_keyan11\ndp_t1\precheck_r2_good01.txt（pcl04；nl04 那份字节相同）[C254]|a9cb7b9184dd5b59514011a4c39a32440439b9758ee8102d9846d8e9fd7cde6d|
|T5\cl1329_keyan11\ndp_t1\precheck_r2_noadd01.txt [C255]|eb8c750e9858df5264f70bbf157eb222cff91ff74b7a99661371d3f43e6da344|
|T5\cl1329_keyan11\ndp_t1\precheck_r2_noadd2_01.txt [C256]|af706749145551f7f7a73e68f1c5ced09df12c16355c7034df6f83c927e6067a|
|T5\cl1329_keyan11\ndp_t1\precheck_t1.py（第 1 版）[C257]|52fcaafdd97da88240f932f68a48c9ff5226f73c7b59c5733d33daa649a53b6a|
|T5\cl1329_keyan11\ndp_t1\precheck_good_01.txt（第 1 版在 pcl04 上）[C258]|46b3e5be065f0fc160dc7ebfc5dadae942eb5b6b4d284bf189eed30e49e3f0b7|
|T5\cl1329_keyan11\ndp_t1\t1_judge.py [C242]|13e1512714575c936e41b7e9677856a27a6447d88da46be1795386afd4d1a816|
|T5\cl1329_keyan11\ndp_s5_port\l241\wait241_s5_02.py（S5 看守）[C239]|b51b339b612567d4c841d0962171920cd23d24a3e63f3ddd97cacbdf81b8c672|
|T5\cl1329_keyan11\ndp_s5_port\l241\look_w1222223511.txt（22:35 查看）[C234]|5f573a1a6301291381a7f455e5c2eee3709c9af590aa8bce845a45843ac6565b|
|T5\cl131_post_seed2_tools\phase_b\ssh_log\10661_10.4.42.241\meta.json [C235]|f2e819e5350f4b7869ee7ba9bc21191707cec2fc84cb5d4e5e31dd0fb1fec5e3|
|T5\cl1329_keyan11\status\link139\k11w1222220205_139.out（08 C 22:02）[C216]|f60e6f6be5fdd068c53f8ab8a4e37c0692777e4c5235787612987ee1f981d376|

SUPERSEDED-OK REPORT_TOTAL_KEYAN11_20261222_r3.md 本件就是它的第 4 版，引用它只为写明被取代 [C167]

SUPERSEDED-OK REPORT_TOTAL_KEYAN11_20261222_r2.md 第 3 版取代的第 2 版，引用它只为写明取代链 [C78]

SUPERSEDED-OK REPORT_TOTAL_KEYAN11_20261222.md 第 2 版取代的第 1 版，引用它只为写明取代链 [C60]

SUPERSEDED-OK run_p01.sh 21:08 那次起跑脚本，空跑停下、没有起跑；此处作为原记录引用，续跑用的是 run_p01b.sh [C138]

SUPERSEDED-OK P2_pass_b0.log 第一次 P2 运行 18:41 因本机内存耗尽死于 MemoryError，此处作为事故原记录引用；重跑结果见 P2_pass_b0_r2.json [C31]

SUPERSEDED-OK precheck_t1.py 第 1 版发令前检查，过严，此处作为原记录引用；用的是 precheck_t1_r2.py [C257]

SUPERSEDED-OK ORDER_OWNER_RECEIPT_T1_20261222.md 负责人消息原文第 1 份，标题时刻误写，本件只引用第 2 份 [C166]

SUPERSEDED-OK walk_t1_r5.py 全步数走查，是正式走查；walk_t1_r5q.py 是同时另跑的快版替身，不取代它 [C209]

```claims
C01 | sha | T5\cl1329_keyan11\ndp_s5_port\ORDER_OWNER_NDP_S5_241_20261222.md | b821197412cfd26830277e8df5607dd09b2edb1352ad356f034b5a7db3bba6f5
C02 | sha | T5\cl_mainline_claude_takeover_20261222\NDP_S5_FASTER_PATH_20261222.md | cb3f8133f75ead9cd1cef49862cd018eda27331c5fb5636138d743d0a4a2c68f
C03 | sha | T5\cl1329_keyan11\dense_t1_sum\ORDER_OWNER_DENSE_T1_SUM_20261222.md | 380f5b6f84e5b4886ea01fe80a52be17ef53c47c573f56801cf138b7fd0ad12e
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10485_10.4.42.241\meta.json | f5d0d24b631219d2628278b5121805d8e7b8decba593b03884d3b331ad43058a
C05 | line | T5\cl1329_keyan11\dense_t1_sum\admin_sum2_10485.txt | 14 | contains "RESULT: PASS"
C06 | sha | T5\cl1329_keyan11\dense_t1_sum\admin_sum2_10485.txt | 972aab5cdfdfc2f0964024bbcd3a4dc5312dc2ca06901f60273311a6b380a90f
C07 | line | T5\cl1329_keyan11\dense_t1_sum\chain_sum2_run01.txt | 7 | contains "RESULT: PASS"
C08 | line | T5\cl1329_keyan11\dense_t1_sum\synthetic_sum2_run01.txt | 2 | contains "rejected=171 distinct hold fields=80"
C09 | sha | T5\cl1329_keyan11\dense_t1_sum\sumx2.py | 850566214bef066563ac633e4ca6b9b74cc87d4a2dd4516e885e2aec5d7c9731
C10 | sha | T5\cl1329_keyan11\dense_t1_sum\receive_sum2.py | 97ad3e84ad7fdffd5cb7d2e27ec45872d9101dd6e427a189473c0153e1579d1d
C11 | sha | T5\cl1329_keyan11\dense_t1_sum\validate_sum2.py | bce1594538ff16450c22d74a1874e09fcb4071dd7dafbc76b8c556c4054e45d4
C12 | sha | T5\cl1329_keyan11\ndp_s5_port\runs\RECEIPT_PC_BATTERY_f4.txt | 07496e54653a67adb1854baf68d5dcf2a0e8a25d1b31f2fa25a2d473561ad4ee
C13 | line | T5\cl1329_keyan11\ndp_s5_port\runs\RECEIPT_PC_BATTERY_f4.txt | 26 | contains "checks: 24, as expected: 24"
C14 | line | T5\cl1329_keyan11\ndp_s5_port\runs\f4\checks_r2\P1_ref_old_vs_ref_new.txt | 3 | contains "equal rows: 107"
C15 | line | T5\cl1329_keyan11\ndp_s5_port\runs\f4\checks_r2\P1_ref_old_vs_L3.txt | 4 | contains "7a5a473bfb14ae3379a167cc461226db226c514f41f576c1fea440244ed47294"
C16 | sha | T5\cl1329_keyan11\ndp_s5_port\runs\diff\DIFF_old01_nl04.txt | 192582950cfee7b13ce277977b53c5b278b05e262197223e4480bfe95d778c1d
C17 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\FILES.json | 4ec1182aa3009f6aee162391c804f0f5c7c59d11e0f0212b30ba04160c21a952
C18 | line | T5\cl1329_keyan11\ndp_s5_port\runs\f4\L3\admin\A.log.jsonl | 24 | contains "4987.709162011"
C19 | line | T5\cl1329_keyan11\ndp_s5_port\runs\f4\L3\admin\C.log.jsonl | 24 | contains "5131.034137931"
C20 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10486_10.4.42.241\stdout.txt | 8 | contains "ROOT ABSENT"
C21 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10486_10.4.42.241\stdout.txt | 5 | contains "107"
C22 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10486_10.4.42.241\stdout.txt | 2 | contains "NPROC 24"
C23 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10486_10.4.42.241\stdout.txt | 6 | contains "919G"
C24 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10486_10.4.42.241\stdout.txt | 21 | contains "1-09:18:16"
C25 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10457_10.4.42.241\stdout.txt | 1 | contains "51143879438474"
C26 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10457_10.4.42.241\stdout.txt | 1 | contains "197282.799292"
C27 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10457_10.4.42.241\stdout.txt | 1 | contains "28296.332931"
C28 | line | T5\cl1329_keyan11\status\link139\k11w1222190159_139.out | 4 | contains "COUNT certificate 4213"
C29 | line | T5\cl1329_keyan11\status\link139\k11d002_139.out | 4 | contains "COUNT certificate 4029"
C30 | line | T5\cl1329_keyan11\status\link139\k11w1222190159_139.out | 2 | contains "PARENT 4021607 True"
C31 | sha | T5\cl1329_keyan11\ndp_s5_port\runs\f4\P2_pass_b0_r2.json | 7aa413fff8b56466ac3c0a2aa9bd8bfa866fe4bbb68fb4f67a1bd81ed899a5e7
C32 | sha | T5\cl1329_keyan11\ndp_s5_port\runs\f4\faultC_wait_peers\admin\B.log.jsonl | 8a7383c9e38c588b22f9cf87f0d56850127069b60df1155166b2dedf005bfc40
C33 | sha | T5\cl1329_keyan11\ndp_s5_port\runs\f4\P2_pass_b0.log | 429b91543042bdc2d7c4b96ef1df35590c888514495b8b0129e8798c4115c869
C36 | sha | T5\cl1329_keyan11\ndp_s5_port\runs\REF_old01_serial_b.json | e1db2fd50eab5a179e96427554e26f3b0b401c5370ea5276b0fd449278e0f958
C37 | sha | T5\cl1329_keyan11\ndp_s5_port\runs\REF_pc02_serial_b.json | 52c507b84b1883f7141a976c262b6af18ce7f494a244b954166abe7b6626da2d
C38 | sha | T5\cl1329_keyan11\ndp_s5_port\check\collect5b.py | 3f185d1d9755721d819bc89f0a5f0d2cbb67d7fdf74d0e13f6464b0546fb062d
C39 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\four_pc01\four.py | 024a49efdc6b4673e15ff848066dfedeebc652692f4727950be290efdeec751a
C40 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\four_pc01\receive.py | 32154fe88653e3ad968acad03aaafba6ca7b9ff8008a9e57dbf70f5ff91305d5
C41 | sha | T5\cl_mainline_operations_20261222\records\DENSE_FOUR_POINTS24_01.json | 2b6e2977d6e643e00db2a450920e2a8f3d61c82bb186ba15b28ba32c52871489
C43 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10486_10.4.42.241\stdout.txt | 1 | contains "1363 MiB"
C44 | sha | T5\cl1329_keyan11\ndp_s5_port\pre241_s5_01.sh | 34be63af3c08068ee61c45f1195e95d3d4e7805948d2724d26132fbfc97a4a31
C45 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10486_10.4.42.241\stdout.txt | 71fbe949ce4495576e0931dc83db4e6de206fea6f06d4079b6051f6d51466877
C47 | line | T5\cl1329_keyan11\status\link139\k11m1222184755_139.out | 4 | contains "COUNT certificate 4176"
C48 | line | T5\cl1329_keyan11\ndp_s5_port\runs\f4\P2_force_b4.json | 5 | contains "696648"
C49 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\s5_source_pins.json | 45 | contains "1201d3d09145ccc3246f1a40233f230f4171d30547502c36fcfb7"
C50 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | 175 | contains "Gc = Q.corr_gain(E, Etil)"
C51 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\projection_bindings.py | 19 | contains "beca066fc2fb5d3f193d3e5d080d1c359fffa7c20d23f235f4ab51027a5ad138"
C52 | line | T5\cl1329_keyan11\ndp_s5_port\runs\f4\checks_r2\P3_L3.json | 21 | contains "bucket 7 missing"
C53 | line | T5\cl1329_keyan11\ndp_s5_port\runs\RECEIPT_PC_BATTERY_f4.txt | 11 | contains "error injected at seed in lane B"
C54 | line | T5\cl1329_keyan11\dense_t1_sum\admin_sum2_10485.txt | 4 | contains "544b6fcdca9b795c55a4774957fe2a7fb38463d6dcbfefe7ab44a3579a2f7a67"
C55 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\site_entry.py | 9 | contains "unitraj_cu128/bin/python"
C56 | line | T5\cl1329_keyan11\ndp_s5_port\runs\RECEIPT_PC_BATTERY_f4.txt | 22 | contains "lane B killed from outside"
C57 | sha | T5\cl1329_keyan11\ndp_s5_port\pcl04\code\FILES.json | ec44d0a7e04bd11dbd2b3635437051a77244b4ba495fa89714c7be4326669048
C60 | sha | T5\cl1329_keyan11\REPORT_TOTAL_KEYAN11_20261222.md | dda2505da2df47ad67c4aaf5ecdd84df86e2d210bc6dce2ee0d219f77450107b
C61 | sha | T5\cl1329_keyan11\dense_t1_sum\ORDER_OWNER_DENSE_T1_STAT_20261222.md | 7926a3886a61504f557e5be0b98f35d04b56352253185200b3ec390164ca9135
C62 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10505_10.4.42.241\meta.json | 0ef75e7d598b1e58bdb72af9364c79ff544a44d62234c58aa5a914c3635887c8
C63 | sha | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-statx-r1\statx.json | 2bfef042020f1ab7395995f6c193331943f0f5e0e6ab35ba601021929e7a2274
C64 | line | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-statx-r1\statx.json | 1 | contains "unexpected_FileNotFoundError"
C77 | line | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-statx-r1\statx.json | 1 | contains "117160"
C65 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\projection\projected.py | 150 | contains "category=PS.category_of(exc)))"
C66 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\projection_bindings.py | 9 | contains "governing/projection_sign/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md"
C67 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\projection_sign_joint.py | 35 | contains "check_sha(path, PB.DOCS['addendum'][1], 'projection-sign addendum')"
C68 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\projection\projected.py | 138 | contains "words = PJ.wording()"
C69 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\FILES.json | c1a7f7cf6b420a92119493af257aa0a949d09959864068a48f62873d5f859fd5
C70 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\event30\permit.json | 1 | contains "c1a7f7cf6b420a92119493af257aa0a949d09959864068a48f62873d5f859fd5"
C71 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b
C72 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\FILES.json | 1 | contains "dev35/governing/projection_sign/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md"
C73 | line | T5\cl1329_keyan11\dense_t1_sum\admin_stat_10505.txt | 14 | contains "RESULT: PASS"
C74 | line | T5\cl1329_keyan11\status\link139\k11w1222200201_139.out | 4 | contains "COUNT certificate 4342"
C75 | line | T5\cl1329_keyan11\dense_t1_sum\synthetic_stat_run01.txt | 2 | contains "rejected=131 distinct hold fields=60"
C76 | line | T5\cl1329_keyan11\dense_t1_sum\chain_stat_run01.txt | 7 | contains "RESULT: PASS"
N01 | nocode | 两条 test -e 只回报在或不在；本句描述执行范围，不断言任何代码行为
C78 | sha | T5\cl1329_keyan11\REPORT_TOTAL_KEYAN11_20261222_r2.md | 62310afa211a92a1a47aa60df84f788db06fb7ee20b99ce2650dcfb4da5956d9
C79 | sha | T5\cl1333_ndp_s5_release\RELEASE_NDP_S5_P01_20261222.md | 3b9c7a551a009b82ece95b23027cdcdaef1802bf9a917d7f4ac2d48bcab12058
C80 | sha | T5\cl1334_first_read_fields\SUPP_FIRST_READ_FIELDS_WOMD_20261222.md | fe12932dfbcbf85d7dd1c8c685c4baa8836d54d8b7e610845542b27593e522ac
C81 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10564_10.4.42.241\stdout.txt | 35 | contains "STEP launch 2026-12-22 21:12:19 1797945139705487723"
C82 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10564_10.4.42.241\stdout.txt | 43 | contains "CHILD 2099191 allowed=0 nice=19 threads=1"
C83 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10564_10.4.42.241\stdout.txt | 44 | contains "CHILD 2099192 allowed=3 nice=19 threads=1"
C84 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10564_10.4.42.241\stdout.txt | 45 | contains "CHILD 2099193 allowed=1 nice=19 threads=1"
C85 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10564_10.4.42.241\stdout.txt | 37 | contains "2099187 2097485"
C86 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10564_10.4.42.241\stdout.txt | 38 | contains "2099188 2097485"
C87 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10564_10.4.42.241\stdout.txt | 39 | contains "2099189 2097485"
C88 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10564_10.4.42.241\stdout.txt | 22 | contains "-- dry A rc 0"
C89 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10564_10.4.42.241\stdout.txt | 24 | contains "-- dry B rc 0"
C90 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10564_10.4.42.241\stdout.txt | 26 | contains "-- dry C rc 0"
C91 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10564_10.4.42.241\stdout.txt | 27 | contains ""configs": 35"
C156 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10564_10.4.42.241\stdout.txt | 23 | contains ""compiled": true, "configs": 36"
C92 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10562_10.4.42.241\stdout.txt | 78 | contains "STOP dry"
C93 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10562_10.4.42.241\stdout.txt | 45 | contains "GRANT 8e4d6043b68000b2d742c8055b9a6189373711e3fe3fd0a5a4c1b6239075a9ac"
C94 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10562_10.4.42.241\stdout.txt | 42 | contains "CPUS A=0 B=1 C=3"
C161 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10562_10.4.42.241\stdout.txt | 19 | contains "IDLE 1 1.000"
C101 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10562_10.4.42.241\stdout.txt | 44 | contains ""end_ns": 1798175315022453417"
C95 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10563_10.4.42.241\stdout.txt | 24 | contains "THREADS 24"
C96 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10563_10.4.42.241\stdout.txt | 22 | contains "ValueError: S5 sealed domain"
C97 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10563_10.4.42.241\stdout.txt | 36 | contains "OUTERENV_RC 0"
C134 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10563_10.4.42.241\stdout.txt | 37 | contains ""dry": "ok""
C98 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10566_10.4.42.241\stdout.txt | 33 | contains "TEST_E absent governing/projection_sign/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md"
C99 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10566_10.4.42.241\stdout.txt | 34 | contains "TEST_E present womdr/projection_sign_joint.py"
C102 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10566_10.4.42.241\stdout.txt | 6 | contains ""stage":"plants""
C103 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10566_10.4.42.241\stdout.txt | 6 | contains ""mono_ns":220160551339"
C129 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10566_10.4.42.241\stdout.txt | 6 | contains ""peak_bytes":2634547200"
C130 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10566_10.4.42.241\stdout.txt | 7 | contains "EXIT none"
C127 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10566_10.4.42.241\stdout.txt | 19 | contains "BUSY cpu1 0.782"
C128 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10566_10.4.42.241\stdout.txt | 22 | contains "103"
C116 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10564_10.4.42.241\stdout.txt | 18 | contains "IDLE cpu1 0.000"
C125 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10564_10.4.42.241\stdout.txt | 19 | contains "IDLE cpu3 0.590"
C132 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10564_10.4.42.241\stdout.txt | 49 | contains "EXITED A"
C121 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10564_10.4.42.241\stdout.txt | 66 | contains "0 Dec 22 21:12 A.exit.json"
C106 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10561_10.4.42.241\stdout.txt | 12 | contains "CODE_FILES 103 LINKS 0"
C107 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10561_10.4.42.241\stdout.txt | 49 | contains "exits=3"
C108 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10561_10.4.42.241\stdout.txt | 53 | contains ""maxrss_kib": 626440, "pid": 2038625, "rc": 7"
C157 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10561_10.4.42.241\stdout.txt | 66 | contains ""rc": 7"
C158 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10561_10.4.42.241\stdout.txt | 79 | contains ""rc": 7"
C162 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10561_10.4.42.241\stdout.txt | 61 | contains ""lane":"A","ok":true"
C109 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10561_10.4.42.241\stdout.txt | 192 | contains "RERUN_RC 1"
C159 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10561_10.4.42.241\stdout.txt | 196 | contains "FileExistsError"
C110 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10561_10.4.42.241\stdout.txt | 198 | contains "RERUN_UNCHANGED yes"
C111 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10539_10.4.42.241\stdout.txt | 10 | contains "A02 457032"
C112 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10539_10.4.42.241\stdout.txt | 9 | contains "ROOT ABSENT /home/thsxw/cl1330_ndp_s5_E9-S5-125705-p01"
C131 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10539_10.4.42.241\stdout.txt | 5 | contains "106"
C160 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10539_10.4.42.241\stdout.txt | 6 | contains "918G"
C113 | line | T5\cl1329_keyan11\status\link139\k11w1222210203_139.out | 4 | contains "COUNT certificate 4446"
C165 | sha | T5\cl1329_keyan11\status\link139\k11w1222210203_139.out | 03ee4646138c55e2348488f26a2e72d3689f2fd0898dbf5fe421e3584fbdf184
C100 | line | T5\cl1334_first_read_fields\SUPP_FIRST_READ_FIELDS_WOMD_20261222.md | 33 | contains "与 241 上记录的类别相同"
C115 | line | T5\cl1334_first_read_fields\SUPP_FIRST_READ_FIELDS_WOMD_20261222.md | 34 | contains "走不到合并投影这一步"
C122 | line | T5\cl1334_first_read_fields\SUPP_FIRST_READ_FIELDS_WOMD_20261222.md | 27 | contains "再取丙节的 19 个字段"
C114 | line | T5\cl1333_ndp_s5_release\RELEASE_NDP_S5_P01_20261222.md | 60 | contains "出手标志的写法问「主线总表（二）」"
C123 | line | T5\cl1333_ndp_s5_release\RELEASE_NDP_S5_P01_20261222.md | 51 | contains "任何一路判超过 64 小时，三路停"
C104 | line | T5\cl1329_keyan11\ndp_s5_port\l241\run_p01.sh | 75 | contains "env CUDA_VISIBLE_DEVICES= nice -n 19 ionice -c3"
C105 | line | T5\cl1329_keyan11\ndp_s5_port\l241\run_p01b.sh | 45 | contains "OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1"
C119 | line | T5\cl1329_keyan11\ndp_s5_port\l241\run_p01b.sh | 76 | contains "exit.json" ]; then echo "EXITED $L""
C133 | line | T5\cl1329_keyan11\ndp_s5_port\l241\s5_look.sh | 13 | contains "if [ -s "$R/admin/$L.exit.json" ]"
C117 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\entry5.py | 155 | contains "len(os.listdir('/proc/self/task')) == 1"
C118 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\outer5.py | 14 | contains "OMP_NUM_THREADS='1'"
C120 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\outer5.py | 12 | contains "os.O_EXCL"
C135 | sha | T5\cl1329_keyan11\ndp_s5_port\l241\probe\outer_probe.py | 0fff0d26098c8d98fe936881c281f5a52d6dee17c860d94d0830eaaaf29cadf0
C136 | sha | T5\cl1329_keyan11\ndp_s5_port\l241\probe\child5.py | 8d777741ce9f24726581aa0d4b97c8c7b626eabd24a98a9eaabc99aff3f93c06
C137 | sha | T5\cl1329_keyan11\ndp_s5_port\l241\run_p00.sh | 9acb10357c110ae20f0e0b6eee9665589a01c40291614f04f4b1c73bf1de1676
C138 | sha | T5\cl1329_keyan11\ndp_s5_port\l241\run_p01.sh | f909a64a1ae0b901e0c493c692ef4e570dee0bb4e34c8c0b4da107f56503e627
C139 | sha | T5\cl1329_keyan11\ndp_s5_port\l241\run_p01b.sh | 4e86e2ff17cf38f997b8ce7889876a4b8c349145005a1c8c3ad0e6eda4aead02
C140 | sha | T5\cl1329_keyan11\ndp_s5_port\l241\diag\dryx.py | 291fbacc451b6896673e4fb8a1ea7bf6595b1d75bed616a068b28aa3c7b88eb8
C141 | sha | T5\cl1329_keyan11\ndp_s5_port\l241\s5_look.sh | 113b28c1a924df2367a6e2de77cf54203d5ef933ee01f98bc95146229c81b816
C142 | sha | T5\cl1329_keyan11\ndp_s5_port\l241\look_check_01.sh | db539aa08487f795d55a12f1323e5ca64bbcf40249ccb2d8a712346002a36a9f
C143 | sha | T5\cl1329_keyan11\ndp_s5_port\l241\wait241_s5_01.py | 3b3d1f394b223f9bbc4112d76b8252dca8ff5fb2035e37cf2b536ae36381a4d7
C144 | sha | T5\cl1329_keyan11\ndp_s5_port\l241\build241.py | b2b4948338e0e07d5a076a8097fe338601b7c4dcf6a8a2c71f8e3e561e931272
C145 | sha | T5\cl1329_keyan11\ndp_s5_port\l241\check\standin_run01.txt | aa985816b3c69277023afed8e05adf7336b965290dcd446b206aac7dee1e14c0
C146 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10539_10.4.42.241\meta.json | c078f361a0843e98f117b376329d5a157a95052f7afb9f80a5e4bb89742bbb6f
C147 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10561_10.4.42.241\meta.json | e2d3fc51f1253a49810732fb0a72ec8e5f90918ba007a930460fee969af69e30
C148 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10562_10.4.42.241\meta.json | bc08767380ae6b1a006c106c4c31d7eb8aea0f22f7bb97f4133d4dec70940753
C149 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10563_10.4.42.241\meta.json | 080ce74db7738d3c8a9bd37ebf9e2882e8c78e600f063ce1eab6b63112a8938c
C150 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10564_10.4.42.241\meta.json | 704e620f9a720a8a58b0e6c7828c9a883d63053e73d83c9021fe4f589fee61f9
C151 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10565_10.4.42.241\meta.json | a9ae8449f6f682058c454ea79ac603c50dfd1cece8731db4c7fb9fd2b3828d7e
C152 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10566_10.4.42.241\meta.json | b8bad296bea27b4c20f73b2547ad8872c24026374f6b5c99c11527db8f4352bf
C153 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10564_10.4.42.241\stdout.txt | 0507206d9a7f9bfa9f7755003b7bb1d510057e2cf47bbd64d6ae0d53c525d976
C154 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10566_10.4.42.241\stdout.txt | d58795cf38de6e9dabfe872f9f3261eaf61950d642f5323013462fc9b99a0b83
C155 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10561_10.4.42.241\stdout.txt | 64cc7fd5602e052ce3e295298569899f9d39189674e6c4ed8577004c5aa9c55e
C166 | sha | T5\cl1329_keyan11\ORDER_OWNER_RECEIPT_T1_20261222_r2.md | 131fd28a4f73267a8f0aaf41f82f8e51bc3a5a39aaa6e573b85c5dac555628e2
C167 | sha | T5\cl1329_keyan11\REPORT_TOTAL_KEYAN11_20261222_r3.md | dc95bb6d766498343c29ddfc97f4461d855ea4c0bef5bfab86d4b60a5ea7aa43
C168 | sha | T5\cl1329_keyan11\ndp_s5_port\l241\receipt_p01.py | 943b62d99f20db8627422a132595fd0c9908701560bb26cded5ced88278cb2fa
C169 | sha | T5\cl1329_keyan11\ndp_s5_port\check\check_receipt_p01_r2.py | d62aa82c87960af39acf1adf04bd17b79df65606e2b6f82ae964ca4c16bc158a
C170 | line | T5\cl1329_keyan11\ndp_s5_port\check\check_receipt_p01_r2_run01.txt | 68 | contains "RESULT: PASS"
C171 | line | T5\cl1329_keyan11\ndp_s5_port\check\check_receipt_p01_r2_run01.txt | 5 | contains "REFUSED 62 of 62 violations"
C172 | line | T5\cl1329_keyan11\ndp_s5_port\check\check_receipt_p01_r2_run01.txt | 4 | contains "receive5.py pin b11cd40f and identity match"
C173 | line | T5\cl1329_keyan11\ndp_s5_port\check\check_receipt_p01_r2_run01.txt | 10 | contains "G1 old identity complete (head + matching end)"
C174 | line | T5\cl1329_keyan11\ndp_s5_port\check\check_receipt_p01_r2_run01.txt | 11 | contains "G1 old end form (20 exit codes)"
C175 | line | T5\cl1329_keyan11\ndp_s5_port\check\check_receipt_p01_run01.txt | 12 | contains "S5 sealed domain"
C176 | sha | T5\cl1329_keyan11\ndp_t1\r2\bind_pc.py | 656282b4a54898755ad4ae7669e6a9fb31a3d1be3ce5f31c4158809db735e834
C177 | sha | T5\cl1329_keyan11\ndp_t1\r2\check_delta.py | fa38445473c4ca9cf29d0e8399c629c7f84d2397da961734b1922b5dc2623352
C178 | line | T5\cl1329_keyan11\ndp_t1\r2\check_delta_run01.txt | 30 | contains "RESULT: PASS"
C179 | line | T5\cl1329_keyan11\ndp_t1\r2\check_delta_run01.txt | 5 | contains "Refused 23 of 23 mutations"
C180 | line | T5\cl1329_keyan11\ndp_t1\r2\check_delta_run01.txt | 2 | contains "6 changed, 3 added, 56 identical"
C181 | line | T5\cl1329_keyan11\ndp_t1\r2\check_delta_run01.txt | 28 | contains "real old identity complete"
C182 | sha | T5\cl1329_keyan11\ndp_t1\r2\reader_link.json | 045b3a65a288562fc4e8fb20130ddc14d3462901c7b15b214b302ab1ec616fdc
C183 | line | T5\cl1329_keyan11\ndp_t1\r2\bind_pc.py | 38 | contains "MATCH = dict(attempt='E9-S5-125705-p01',"
C184 | line | T5\cl1329_keyan11\ndp_t1\r2\bind_pc.py | 34 | contains "READER = 'bda06337ac494eb15a91ac16c0151ddd5f5974cc058bdc8e159d6d2bc6ef1dd2'"
C185 | line | T5\cl1329_keyan11\ndp_t1\walk\diag_code_04_run01.txt | 1 | contains "compact bda06337ac494eb15a91ac16c0151ddd5f5974cc058bdc8e159d6d2bc6ef1dd2"
C186 | line | T5\cl1329_keyan11\ndp_t1\walk\diag_code_04_run01.txt | 1 | contains "nl04 file a7f7d9516b62c278edbd3c3bbadf3d8f9e245c10b950d9508fb8e43a234715f1"
C187 | sha | T5\cl1329_keyan11\ndp_t1\r2\make_t1_entry_r2_run01.txt | 27da57105b7c95f7699ef5ce814e86adcfa8080a36a5a40220d30e20cd9a323b
C188 | sha | T5\cl1329_keyan11\ndp_t1\r2\training30.py | c8bd921fec4c374d0ce12a3019c1da5c66935c882c5774a6e092f784c522c166
C189 | sha | T5\cl1329_keyan11\ndp_t1\r2\env_link_pc.py | e281b54a525a8661be2e8cc873efb107e27e4ec65f0be8f3736cfc14ac0e8b04
C190 | sha | T5\cl1329_keyan11\ndp_t1\r2\entry30\entry30.py | f83de2581785f7c74f5a17fc46a15eff665c38da8de115a6e946bd7c43909fab
C191 | sha | T5\cl1329_keyan11\ndp_t1\r2\entry30\accept30.py | dceb60852eff04090313f82cbc21ce4b03e1e8c0246a77d2e8f2f115f630f65d
C192 | line | T5\cl1329_keyan11\ndp_t1\walk\walk_r2_01.txt | 8 | contains "NDPNet T1 receipt mismatch"
C193 | sha | T5\cl1329_keyan11\ndp_t1\walk\walk_t1_r5q.py | a58e298dbe59a73049229d5905f3fef534d1f35b89e99ad2fa57a59a8c151b7d
C194 | line | T5\cl1329_keyan11\ndp_t1\walk\walk_r5q_good01.txt | 9 | contains "JOINT PROJECTION: complete; passing 3; disclosure text present"
C195 | line | T5\cl1329_keyan11\ndp_t1\walk\walk_r5q_good01.txt | 10 | contains "reading text and sentence-B clause present"
C196 | line | T5\cl1329_keyan11\ndp_t1\walk\walk_r5q_good01.txt | 11 | contains "5 inside the code root (5 in FILES.json with matching digest)"
C197 | line | T5\cl1329_keyan11\ndp_t1\walk\walk_r5q_good01.txt | 12 | contains "RESULT: PASS"
C198 | line | T5\cl1329_keyan11\ndp_t1\walk\walk_r5q_noadd01.txt | 9 | contains "failed (stage reading, category unexpected_FileNotFoundError)"
C199 | line | T5\cl1329_keyan11\ndp_t1\walk\walk_r5q_noadd01.txt | 7 | contains "stage ended"
C200 | line | T5\cl1329_keyan11\ndp_t1\walk\walk_r5q_noadd01.txt | 11 | contains "RESULT: FAIL"
C201 | sha | T5\cl1329_keyan11\ndp_t1\precheck_t1_r2.py | be0df916fc65b92c881b56f22fe57f08c292a82f6d27093fb5d2622d0e01155a
C202 | line | T5\cl1329_keyan11\ndp_t1\precheck_r2_good01.txt | 19 | contains "RESULT: PASS"
C203 | line | T5\cl1329_keyan11\ndp_t1\precheck_r2_nl04_01.txt | 19 | contains "RESULT: PASS"
C204 | line | T5\cl1329_keyan11\ndp_t1\precheck_r2_noadd01.txt | 20 | contains "RESULT: STOP 4"
C205 | line | T5\cl1329_keyan11\ndp_t1\precheck_r2_noadd2_01.txt | 19 | contains "RESULT: STOP 3"
C206 | line | T5\cl1329_keyan11\ndp_t1\precheck_good_01.txt | 14 | contains "RESULT: STOP 3"
C207 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\projection_bindings.py | 2 | contains "Constants only."
C208 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\projection_sign_joint.py | 35 | contains "projection-sign addendum"
C209 | sha | T5\cl1329_keyan11\ndp_t1\walk\walk_t1_r5.py | 830273bafd3a4b6306f7242660c19f0749c34d08321d03f0292ae7b083bed387
C210 | sha | T5\cl1329_keyan11\ndp_t1\walk\walk_r4_01.json.stacks.txt | 850794a847788a54e9cea043be9cd72b7077d4ab8703e029b1b510fe3b6ac130
C211 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl829_mtr_formal_training_entry\exec\mtr_apply_20261212\r3\code\cl162\core.py | 19 | contains "BUDGETS = (1000, 3000, 10000)"
C212 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl829_mtr_formal_training_entry\exec\mtr_apply_20261212\r3\code\cl162\core.py | 23 | contains "BATCH = 8192"
C213 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl829_mtr_formal_training_entry\exec\mtr_apply_20261212\r3\code\cl162\core.py | 336 | contains "threads=8"
C214 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 365 | contains "need(not short,"full budget only")"
C215 | line | T5\cl1329_keyan11\status\link139\k11w1222220205_139.out | 4 | contains "COUNT certificate 4555"
C216 | sha | T5\cl1329_keyan11\status\link139\k11w1222220205_139.out | f60e6f6be5fdd068c53f8ab8a4e37c0692777e4c5235787612987ee1f981d376
C218 | line | T5\cl1329_keyan11\ndp_t1\walk\make_noadd2_run01.txt | 1 | contains "entries 101"
C219 | sha | T5\cl1329_keyan11\ndp_t1\bind_pc.py | 269ec51e409d642d656afd886273b8fccfaf8c3c1ed4be201be44a0dc75666ff
C223 | line | T5\cl1329_keyan11\ndp_t1\walk\walk_r5_01.txt | 1 | contains "scoring start seed 20261006"
C224 | line | T5\cl1329_keyan11\ndp_s5_port\l241\look_w1222223511.txt | 7 | contains ""choice":"continue","estimate_s":180108.361634681"
C225 | line | T5\cl1329_keyan11\ndp_s5_port\l241\look_w1222223511.txt | 7 | contains ""first_group_cap_s":4976.240915881,"first_group_s":3852.405421684"
C226 | line | T5\cl1329_keyan11\ndp_s5_port\l241\look_w1222223511.txt | 7 | contains ""peak_bytes":10791018496,"t":"decision""
C227 | line | T5\cl1329_keyan11\ndp_s5_port\l241\look_w1222223511.txt | 13 | contains ""choice":"continue","estimate_s":180035.658249432"
C228 | line | T5\cl1329_keyan11\ndp_s5_port\l241\look_w1222223511.txt | 13 | contains ""first_group_cap_s":4976.240309581,"first_group_s":3850.78015873"
C229 | line | T5\cl1329_keyan11\ndp_s5_port\l241\look_w1222223511.txt | 13 | contains ""peak_bytes":10794360832,"t":"decision""
C230 | line | T5\cl1329_keyan11\ndp_s5_port\l241\look_w1222223511.txt | 19 | contains ""choice":"continue","estimate_s":175244.726388955"
C231 | line | T5\cl1329_keyan11\ndp_s5_port\l241\look_w1222223511.txt | 19 | contains ""first_group_cap_s":5119.207997557,"first_group_s":3851.270673165"
C232 | line | T5\cl1329_keyan11\ndp_s5_port\l241\look_w1222223511.txt | 19 | contains ""peak_bytes":10827993088,"t":"decision""
C233 | line | T5\cl1329_keyan11\ndp_s5_port\l241\look_w1222223511.txt | 7 | contains ""init_s":513.219014322,"lane":"A","limit_s":230400"
C234 | sha | T5\cl1329_keyan11\ndp_s5_port\l241\look_w1222223511.txt | 5f573a1a6301291381a7f455e5c2eee3709c9af590aa8bce845a45843ac6565b
C235 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10661_10.4.42.241\meta.json | f2e819e5350f4b7869ee7ba9bc21191707cec2fc84cb5d4e5e31dd0fb1fec5e3
C236 | line | T5\cl1329_keyan11\ndp_s5_port\l241\look_w1222223511.txt | 1 | contains "LOOK 2026-12-22 22:35:12 +0800"
C237 | line | T5\cl1329_keyan11\ndp_s5_port\l241\look_w1222223511.txt | 5 | contains "== LANE A lines=26 stage=21 group=1"
C238 | line | T5\cl1329_keyan11\ndp_s5_port\l241\look_w1222223511.txt | 13 | contains ""at_ns":1797949505992201820"
C239 | sha | T5\cl1329_keyan11\ndp_s5_port\l241\wait241_s5_02.py | b51b339b612567d4c841d0962171920cd23d24a3e63f3ddd97cacbdf81b8c672
C240 | line | T5\cl1329_keyan11\ndp_s5_port\check\check_receipt_p01_r2_run01.txt | 3 | contains "ACCEPTED G3 real S5 code output"
C241 | line | T5\cl1329_keyan11\ndp_t1\walk\walk_r5q_good01.json | 21 | contains "projection/projected.py"
C242 | sha | T5\cl1329_keyan11\ndp_t1\t1_judge.py | 13e1512714575c936e41b7e9677856a27a6447d88da46be1795386afd4d1a816
C243 | line | T5\cl1329_keyan11\ndp_t1\walk\walk_r5q_good01.json | 49 | contains "cl298/cl240_core.py"
C244 | sha | T5\cl1329_keyan11\ndp_s5_port\check\check_receipt_p01_r2_run01.txt | 30073ffcfcba1bccddd21714a8e8fbcf862dff88487d810c6a2b321a48512f27
C245 | sha | T5\cl1329_keyan11\ndp_s5_port\check\check_receipt_p01_run01.txt | 26fb0d040053ade7e02e4dfb62dd63fd710f949bf1b3d53b3c91e85799ba20e7
C246 | sha | T5\cl1329_keyan11\ndp_t1\r2\check_delta_run01.txt | cb35a487c625521783d7cce59ba76bc7406eb14f3faba728fbc365c91a94cdb4
C247 | sha | T5\cl1329_keyan11\ndp_t1\r2\make_t1_entry_r2.py | f2fe437e59167517fc4b4179f8c8c8cc501d119e35eec4eacb7137ad7ffc1c96
C248 | sha | T5\cl1329_keyan11\ndp_t1\walk\diag_code_04.py | 6ddc15d169966ceb3d4ff2ce2c91da70d2e567de957851928f70b22b83f7d76c
C249 | sha | T5\cl1329_keyan11\ndp_t1\walk\diag_code_04_run01.txt | ed7995599cfce19e6a8105313a0a6d6e44288e4c86050556001414b3cb3f8463
C250 | sha | T5\cl1329_keyan11\ndp_t1\walk\walk_r5q_good01.txt | 2983777da3c785bbf4665d5b9179172a7654fda690c9adb42c689e4b1ab1cbcd
C251 | sha | T5\cl1329_keyan11\ndp_t1\walk\walk_r5q_good01.json | 9d6284899a3d7195014db3799ae58d44b03a91b092bb2f35ed4c44c5377c33c7
C252 | sha | T5\cl1329_keyan11\ndp_t1\walk\walk_r5q_noadd01.txt | 3e4c77e511a9737fabd39310ad633ea5a690d6e08a8da955dd552286648a574e
C253 | sha | T5\cl1329_keyan11\ndp_t1\walk\walk_r5q_noadd01.json | 974a96888bea5d8e4303d18fbd63972c06a0a16acd624433d0896be69228df84
C254 | sha | T5\cl1329_keyan11\ndp_t1\precheck_r2_good01.txt | a9cb7b9184dd5b59514011a4c39a32440439b9758ee8102d9846d8e9fd7cde6d
C255 | sha | T5\cl1329_keyan11\ndp_t1\precheck_r2_noadd01.txt | eb8c750e9858df5264f70bbf157eb222cff91ff74b7a99661371d3f43e6da344
C256 | sha | T5\cl1329_keyan11\ndp_t1\precheck_r2_noadd2_01.txt | af706749145551f7f7a73e68f1c5ced09df12c16355c7034df6f83c927e6067a
C257 | sha | T5\cl1329_keyan11\ndp_t1\precheck_t1.py | 52fcaafdd97da88240f932f68a48c9ff5226f73c7b59c5733d33daa649a53b6a
C258 | sha | T5\cl1329_keyan11\ndp_t1\precheck_good_01.txt | 46b3e5be065f0fc160dc7ebfc5dadae942eb5b6b4d284bf189eed30e49e3f0b7
C259 | sha | T5\cl1329_keyan11\ndp_t1\walk\make_noadd2.py | 9ff957fef61b76e4465aaf70b7f1d39cd7d51cbc1766f7f32a9135fc8271d663
C260 | line | T5\cl1329_keyan11\ndp_t1\walk\walk_r5_01.json.stacks.txt | 130 | contains "line 698 in nested"
C261 | line | T5\cl1329_keyan11\ORDER_OWNER_RECEIPT_T1_20261222_r2.md | 7 | contains "S5 一结束就用它收，不用再等我"
C262 | line | T5\cl1329_keyan11\ORDER_OWNER_RECEIPT_T1_20261222_r2.md | 17 | contains "DenseTNT 那条线归分出来的会话，你不碰"
C263 | line | T5\cl1329_keyan11\ORDER_OWNER_RECEIPT_T1_20261222_r2.md | 17 | contains "NDPNet 首读用同一份字段清单，不另写"
C264 | line | T5\cl1329_keyan11\ORDER_OWNER_RECEIPT_T1_20261222_r2.md | 16 | contains "两处各配一个反例：把旧包的身份放进去，必须拒收"
C265 | line | T5\cl1329_keyan11\ndp_t1\walk\diag_code_04.py | 10 | contains "assert compact == raw + b"
N03 | nocode | 本机对 p01 包副本 nl04 的代码树检索 evidence_files 和 package_files，只找到 projection_bindings.py 里的定义，没有调用处；此句描述检索范围
N04 | nocode | 报备一次违规操作，本句描述我做过的事，不断言任何代码行为
```
