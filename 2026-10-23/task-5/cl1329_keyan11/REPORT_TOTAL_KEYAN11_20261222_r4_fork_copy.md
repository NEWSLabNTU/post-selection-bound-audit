# 科研（11）总报（二）第 4 版｜12 月 22 日 17 时接续以来的全部任务，合成这一份
Tier 1 - 本件报告已经做完的事；写错会让负责人、主线和统筹按错的状态安排下一步，恢复途径是照所附记录更正重发。本件不发令，不开新的运行，不读受限读数；合并读取的结果只在受限文件里，本件只用行政核对输出的状态、有无和摘要。
Action: none

科研（11），Claude Code。2026-12-22 21:50，台北时间。给负责人，由负责人转主线总表和统筹。范围是 12 月 22 日约 17 时接续科研（10）以来的全部事情：08 C 看守、NDPNet S5 提速移植与起跑、DenseTNT T1 两次只读导出、首读字段补充件、DenseTNT T1 投影与符号合并读取补做。12 月 21 日那份总报不动。

**本版取代 21:26 那一版**（REPORT_TOTAL_KEYAN11_20261222_r3.md）[C166]；第 3 版取代了 20:47 那一版 [C78]，第 2 版又取代了 19:17 那一版 [C60]。本版只新增一件：DenseTNT T1 投影与符号的合并读取补做，第一次停下，第二次完成。其余照第 3 版，S5 和 08 C 的读数仍是第 3 版的 21:16 和 21:02，之后的由原会话的看守接着报。旧版文件不动；今天的事只看这一份。

## 一、新的正式结果

- **DenseTNT-CL1330-T1-a01 投影与符号的合并读取，补做后状态为 complete。** 这是首读之后补做的一步，编号 joinx-r2，ssh_log #10587，21:38:51 开始，21:38:56 结束，退出 0 [C171][C194][C196]。原 joint.json 没有改，结果另存在新目录 [C197]。
  - 交回的字段照 19:06 那次清单第 4 条：状态，L 与 K 的点值和带，三颗的支持数，原登记句子。L、K 两项的点值和带都有，三颗都有支持数，登记句子也有 [C174]。
  - 汇总字段同时取回：每颗 alignment_raw_ 开头 7 项、alignment_abstain_ 开头 7 项，以及 R2、R2_above_09、holdout_R2、interaction_rms、W；每项有窗数、均值、95% 带、中位数和四分位数。三颗都没有被抑制成只剩窗数的小格，也没有缺项 [C177]。
  - 收下的文件是 `T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json`，c5ae8315…，11,433 字节，只有原受限账户能读，已按 validate_join_r2.py 核过格式 [C173][C199][C172]。数值只在这份文件里，本件不引用，我也没有打开。请负责人转主线总表。
- **NDPNet S5 新号 E9-S5-125705-p01 已在 241 起跑。** 起跑时刻 21:12:19 [C81]。21:16 三路都还在初始化，一组也没跑完，所以还没有首组判定，也没有读数 [C102][C130]。
- DenseTNT-CL1330-T1-a01 的只读汇总 19:06 已导出一次，收进原受限账户。数值只在那份受限文件里，本件不引用，我也没有打开。[C03][C04][C05]

## 一之续、投影与符号一项失败的原因：已在 241 上直接证实

照补充件甲三 [C80]，21:16 随一次 S5 状态查看，在 DenseTNT T1 部署树的 dev35 下做了两条 `test -e`：

- 增补 governing/projection_sign/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md：**不在** [C98]
- 对照 womdr/projection_sign_joint.py：在，说明路径没有写错 [C99]

两条都只回报在或不在，没有列目录，没有读内容，没有写，也没有碰 restricted。[N01]

原因链如下。

- **三颗各自的投影都完成了。** 状态 complete，供体序列一致，抽数各 117,160，即 5,858 窗 × 20。[C63][C77]
- **失败在三颗合并那一步。** joint.json 的投影状态 failed，阶段 reading，类别 unexpected_FileNotFoundError。[C64]
- **记录出处。** 这条记录出自 projected.site() 的兜底分支 [C65]。合并读取比各颗多读这份增补，并核它的摘要 3c21d155… [C66][C67][C68]。
- **文件确实缺。** 部署的 T1 树清单 c1a7f7cf… 里没有这份增补 [C69][C70]，241 上也确实不在 [C98]。原 cl436 树里有，摘要相符 [C71]。
- **统筹的本机复现。** 统筹用 S5 包里的同一段程序试过：拿掉增补，报的类别与 241 上记录的相同 [C100]。
- **21:28 补做前的只读预检又看了一次。** 241 部署目录 code/ 的清单 FILES.json 是 6ebf28f6…，101 个成员逐一相符，增补不在 [C190][C202][C193]。
- **补上增补后走通。** 原登记的合并读取函数照原产物执行一次，状态 complete，见第一节 [C174]。

结论：合并读取找不到这份增补，抛出 FileNotFoundError，投影与符号一项因此判为失败。各颗的计算本身没有问题；补上这份文件后，同一批产物合并成功。

对其他线的影响：

- **NDPNet S5：** 不受影响。S5 包 nl04 的清单里有这份增补 [C72]。
- **NDPNet T1：** 包里必须带上这份增补，否则合并的投影会同样失败。做法见第五节和附录己。

## 二、实际开始或结束的

按时间倒序。

**本版新增：DenseTNT 投影与符号合并读取补做，已结束。** 一共发了两次，都按令只读，结果另存，原 joint.json 不改。细节见附录辛。

- **r2，完成，21:38:51 到 21:38:56（#10587）。** 负责人另批再发一次 [C168]。程序只改三处：窗名单改从三份 seed.json 的 census 取，并核 ordered_ids_sha256；新目录名；报错时带出所在步骤名 [C185]。
  - 结果见第一节。241 上的新目录是 /home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1_joinx_r2，结果文件摘要 e5cd5ae9…，记录 RECORD.json 摘要 3c3ab0a9… [C197][C175][C176]。
  - 记录里写明：这是首读之后补做的一步，原因是什么，r1 停在哪里。
- **r2 发出前的只读预检，21:38（#10586）。** 与 r1 前那次相同的各项都通过；另按名字和大小列了 r1 目录，没有打开其中任何文件 [C179][C180]。
- **r1，停在 schema，没有重试，21:28:43 到 21:28:48（#10572）。** [C169][C198][C200][C195][C170]
  - 停的原因是我程序的错：窗名单从 seed.json 的 scenes 取，而登记的写盘函数 private() 已把 scenes 移进 actions.jsonl [C186][C187]。
  - 原登记的合并读取函数没有执行。241 上留下的新目录只有代码副本、增补和 NOTE.json（状态 started），照令不动 [C180]。
- **r1 发出前的只读预检，21:28（#10571）。** 主机、解释器和 NumPy、部署树清单、目录与文件属性、磁盘余量都通过；增补不在部署树里 [C178][C193]。

**以下是第 3 版已报的，照旧。**

1. **NDPNet S5 正式起跑，21:12:19，ssh_log #10564。** [C81]
   - 三个外层：A 2099187，B 2099188，C 2099189。[C85][C86][C87]
   - 三个计算进程：A 2099191 在 cpu0，B 2099193 在 cpu1，C 2099192 在 cpu3。都是 nice 19、单线程。[C82][C83][C84]
   - 起跑前三路空跑都退出 0，dry=ok，compiled=true，组数依次为 36、36、35。[C88][C89][C90][C91][C156]
   - 授权件摘要 8e4d6043…，owner_sha256 填的是放行件的摘要 3b9c7a55… [C93][C101][C79]。64 小时上限止于 12 月 25 日 13:08:35 [C101]。
2. **起跑后两次状态查看，21:14 和 21:16（#10565、#10566）。** 21:16 时三路都在 plants 阶段。[C102][C103][C129][C130]
   - 自起跑已过约 220 秒，CPU 约 118 秒，峰值内存约 2.63 GB。
   - 退出记录、状态文件都是空的，还没有组记录。
   - 241 内存可用 103 GiB。三个核各忙约 0.78。[C128][C127]
3. **第一次空跑没过，21:08（#10562）。** 三路空跑都没有输出，脚本停在 STOP dry，没有起跑。[C92]
   - 原因在我的起跑脚本：run_p01.sh 空跑那一行没带单线程变量 [C104]。进程起了 24 个线程，入口的单线程检查拒收 [C95][C96][C117]。
   - 包没有问题，也没有改。外层给子进程的环境里本来就有这些变量 [C118]，所以正式起跑不受这个错的影响。
   - 诊断（#10563，21:10）：照外层给子进程的环境空跑 A 一次，退出 0，dry=ok [C97][C134]。
   - 随后续用同一根目录和授权件，改用 run_p01b.sh。它在空跑时带上与外层相同的环境 [C105]，三路通过后起跑，即第 1 条。
4. **p00 探路，21:07:52，通过（#10561）。**
   - 包与正式号相同：FILES.json 4ec1182a…，103 个文件，没有链接，逐个摘要相符。[C106][C17]
   - 三路都走外层启动，走到隔离完成就停。叫停用的是包外的两个小程序 outer_probe.py 和 child5.py，包里一个字节没改。[C135][C136]
   - 三路退出码都是 7，即 14 项检查都符合预期。[C107][C108][C157][C158][C162]
     - 隔离后能读：本包文件、另两路的状态和结果包目录。
     - 隔离后被拒：读包外文件、新建文件、写别路状态、开网络连接、起子进程。
   - 外层写下了退出码、用时（约 2.5 秒）和峰值内存（约 626 MB）。[C108]
   - 同一路用真实外层再起一次，因占名被拒（FileExistsError）。记录原样未动，也没有残留进程。[C109][C159][C110]
   - 没有读十件输入的内容，没有起任何一组。p00 目录留着，不删。
5. **241 只读预检，21:00（#10539）。** a02（457032）钉在 cpu23；p00、p01 两个根目录都不存在；/home 余 918 G，内存可用 106 GiB。[C111][C112][C131][C160]
6. **08 C 仍在跑，没有退出。** 21:02 读数 4,446/5,858 窗，父进程和 certificate_produce 都在。我没有签，也没有收。[C113]
7. **以下是第 2 版已报的，照旧。**
   - DenseTNT 状态导出，20:41，#10505，退出 0。只读 joint.json 和三份 seed.json，只取状态。[C62][C73]
   - DenseTNT 汇总导出，19:06，#10485，退出 0。行政核对 12 项全部相符。[C04][C05][C06]
   - S5 提速移植本机验收，24 项全部符合预期。[C12][C13]
   - 241 只读预检，19:08，#10486。[C20][C44][C45]

## 三、真实卡点

- **NDPNet S5：** 没有卡点，三路在跑。
- **NDPNet T1 正式首读：** 原因已经查明。放行条件照补充件甲二改为两条，由统筹核收；核收之后，首读本身仍要负责人批 [C80]。两条的材料我正在本机准备，见第五节。
- **逐窗出手标志：** 写法要问「主线总表（二）」，放行件第五节这样定的 [C114]。

## 四、剩余时间及依据

- **S5（推断，首组之后才有实测）。** 21:12:19 起跑 [C81]。
  - 21:16 时初始化已过约 220 秒，还没完；初始化全长未知 [C103]。
  - 主线推断换代码后每组约 2,000 到 3,300 秒 [C02]。照此，三路首组判定约在 21:50 到 22:20 之间。三路同时跑会争内存带宽，可能更晚。
  - 代码里的估时式是 I + G + 1.25·G·(n−1) + 7,200 秒，单路最多 36 组；照上面的区间算得 26.9 到 43.0 小时，在 64 小时以内。
  - 首组上限：A、B 两路约 4,987.7 秒，C 路约 5,131.0 秒，再各减去本路初始化时间的一小份（A、B 为 I/44.75，C 为 I/43.5）。[C18][C19] 原 S5 的首组是 6,833 秒，超过这个上限，所以提速是能跑完的前提 [C02]。
  - 授权件的硬上限止于 12 月 25 日 13:08:35 [C101]。
- **08 C（外推）。** 20:02 读到 4,342 窗，21:02 读到 4,446 窗，这一小时走了 104 窗。[C74][C113]
  - 还剩 1,412 窗。按每小时 91 到 129 窗算，约在 12 月 23 日 8 时到 13 时之间做完窗。
  - 各窗难度不均，这只是外推。
- **DenseTNT 合并读取：** 已完成，没有剩余。

## 五、下一步

- **S5：**
  - 看守 bafss1ydy 每 20 分钟只读看一次。三路都有首组判定、任一路退出或出错时，它就停下来叫我。
  - 三路首组都跑完后，报首组秒数、预计总时长和峰值内存，作为下一版总报 [C123]。
  - 任何一路判超过 64 小时，三路都停，我报告。
  - 中断或报错：留全部记录，不重试，报告。
- **08 C：** 看守 bubvn6uh9 继续每小时只读看一次，下一次约 22:02。看到退出就报，不签也不收。
- **T1 入口：** 照放行件第五节和补充件甲一、甲二办。只在本机，只用自造数据，不接标签。
  1. T1 换用同一批提速文件，按附录己的绑定改，并带上这份增补。
  2. 发令前的检查：把合并一步会打开的文件逐个列出，逐个核摘要。拿掉增补时，检查必须停下。
  3. 自造数据经正式入口走到三颗合并结束：投影状态须为 complete，登记措辞须非空。合并失败时验收必须不过，并单独报出来。现有的本机入口检查用的是替身，走不到这一步 [C115]。
  4. 首读导出清单：sumx2.py 加逐窗出手标志，再从三份 seed.json 的 summary 取丙节 19 个字段，三颗分开 [C122]。负责人在合并读取令里也写明 NDPNet 的 T1 首读用同一份清单 [C167]；丙节这 19 个字段与这次 DenseTNT 取回的汇总字段同名，即 alignment 两组各 7 项，加 5 项统计 [C219][C177]。
  5. 核收程序改成认三路退出码加 20 份桶登记。
  6. 自造的 seed.json 必须由登记的写盘函数 private() 写出，不能手工拼。这是 DenseTNT 合并读取 r1 停下的教训，见附录辛。
  做完一次交统筹看。
- **DenseTNT 合并读取：** 已完成，不再发。r1、r2 的目录和记录都留在 241 原处，不删不改。

## 六、真正需要裁定的

**负责人：没有。**

**「主线总表（二）」：**

1. 逐窗出手标志怎么写 [C114]。
2. 第 2 版的一处理解，仍请确认。B 令写“两份先验的 C_eval 彼此全精度相等”。我理解为 F0-29 与 F0-36-weight6 两个视图的 C_eval 逐组全精度相等，因为 C_eval 只取决于基线，与设计矩阵无关 [C50]。导出按这个理解逐组比了 float.hex，通过了。若原意不同，请指出。改这一项再导一次需要另批。

**统筹，知悉即可：**

1. 空跑没过出在我的起跑脚本。包没有改，起跑用的包摘要仍是 4ec1182a… [C17]。
2. CPU：
   - 21:08 选核时，cpu0、1、3 都空闲 [C94][C161]。
   - 21:12 起跑前的采样里，cpu1 闲 0.000，cpu3 闲 0.590，当时有别的进程短暂占用 [C116][C125]。
   - 若首组偏慢，这是可能的原因之一，以首组实测为准。
3. p01 根目录下多了一个 launch/ 目录，放空跑和外层的标准输出，在放行件的写权限之内。

**主线总表：** 请收入 joinx.json（第一节）。它在原受限账户内，由负责人转交，我不外发。DenseTNT 投影与符号一项已按负责人令补做完成 [C167][C168]，不再需要另批。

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

**缺的绑定。** T1 入口若也换用这批提速文件，要按这次 S5 的差异同样改这些地方：

- 包清单加入五个文件：cl240_core、menu28.c、menu28.so、draws、reader_r2。menu28.so 用 241 本机所建的那份，按摘要绑定。
- projection_bindings.py 第 19 行 [C51]。
- dev35.tar.sha256 的对应行。
- main.py 的 code() 清单。
- code.json 和授权件里的身份。
- T1 入口自己的固定摘要。
- 另外，s5_source_pins.json 第 45 行仍固定 T1 的 reader_r2 为旧的 1201d3d0；T1 改用 520f92d4 时，这一行也要改。[C49]
- **增补：** 包里必须有 dev35/governing/projection_sign/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md（3c21d155…）。合并的投影读取要用它；DenseTNT T1 就是缺了它才失败的，241 上已证实 [C66][C69][C98]；补上后合并读取已走到 complete [C174]。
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

## 附录辛　DenseTNT 投影与符号合并读取补做细节（joinx-r1、joinx-r2）

**令。** 原令 [C167]，再发令 [C168]。

**为什么另建目录，不往部署树里加文件。** T1 的工作进程按 worker24.verify_tree 核部署树：FILES.json 的摘要、文件集合必须正好等于清单、每个文件的摘要 [C191]。往部署树里加一个文件，这个核对就再也过不去，原部署也就被改了。所以在部署树旁边另建一个目录，把部署树逐字节复制过去，只多放这一份增补，放在 wording() 要找的位置，复制后逐文件再核摘要。原部署树和 joint.json 都没有动。

**r2 程序做的事（joinx_r2.py，a143fe75…）。** [C185]

1. 只读 joint.json 和三份 seed.json，各一次。身份核对沿用状态导出那一套：24 个 F0-29 指纹、三颗回执、模型、范围、种子、绑定、门。
2. 核 joint.json 的首读记录，必须正是 20:41 读到的那条失败记录。
3. 按 worker24.verify_tree 的办法核部署树，然后复制，加入增补 [C204]。
4. 从副本载入原登记的 projected.site()，照 projected.joint() 调它的方式执行一次。
   - 输入只用三份 seed.json 里存的投影产物（seed、donor_sha、projection）、过门情况（gate.pass）和窗名单。
   - 窗名单从 census 取 ok 为真的窗，按原顺序。三颗的 census 必须相同，这也是登记的 align() 原本要求的 [C188]；并核 ordered_ids_sha256。
   - 不重建抽样矩阵，不抽样、不拟合、不调参；只核三颗存的 bootstrap 记录彼此相同。
5. 结果另存为 joint_projection_supp.json，记录写进 NOTE.json（开始时）和 RECORD.json（结束时）。

**r1 为什么停。** 第一版程序 joinx.py（2cbc8fd3…）照 projected.joint() 的写法，从 seed.json 的 scenes 取窗名单 [C192]。但登记的写盘函数 private() 在写 seed.json 之前，已把 scenes 移进 actions.jsonl [C187]。seed.json 里没有 scenes，程序抛了 KeyError，按兜底报 schema [C186][C170]。

- 停在原登记函数执行之前。241 上 r1 目录只有 103 个代码文件（101 个成员加 FILES.json，再加增补）和 NOTE.json，没有结果，也没有 RECORD [C180]。
- 我的自造数据也犯了同样的错：第一版生成脚本 syn_join_gen.py 手工拼 seed.json，带了 scenes [C224]，所以本机走通时没有发现。

**r2 发出前的本机验证（照再发令第 2 条）。**

- 自造的三份 seed.json 由登记的写盘函数 private() 本身写出（syn_join_gen_r4.py），joint.json 用登记的 encode 写出。数据里没有 scenes；census 共 46 条，其中 6 条 ok 为假 [C189][C218]。
- 第一版程序在这份数据上停在 schema，新目录里只有代码副本、增补和 NOTE.json，与 241 上 r1 的样子完全一样 [C181]。
- 第二版程序在同一份数据上走到 complete [C215]。副本为 102 个部署文件加增补，部署树和 joint.json 不变 [C201]。
- 另有 23 个反例都停在应停的字段上，包括 census 被调序、ok 标志不是真假值、被排除的窗名不同、少 donor_sha。还有两个例子收下失败状态 [C182]。
- 收件端对 13 种畸形返回全部拒收 [C183]。
- 实际调用链：真实的 receive_once、专属权限、落盘和锁，重复调用被挡住 [C184]。

**结果文件。**

- 241：/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1_joinx_r2/restricted/ 下有 NOTE.json、joint_projection_supp.json（e5cd5ae9…）、RECORD.json（3c3ab0a9…）[C175][C176]。
- 本机受限：joinx.json（c5ae8315…）。行政核对 25 行全部相符，只看摘要、文件名、状态和有无 [C172][C210]。
- 读入的 joint.json 摘要为 3eef44c3… [C203]。我手头的早先记录里没有这一摘要可以对照；它的身份由 24 个 F0-29 指纹对已收主表核定。

**资源。** 只用 CPU，单线程，nice 19，没有 GPU；r2 从开始到结束 5 秒。没有占用 MTR 和 NDPNet 正在用的卡和进程名额。

**工程上的小错（都是我自己的工具，原文件都保留，改用新版本名）。**

- 本机用例脚本 synthetic_join：第 1 版停在收件端目录替身不符 [C226]，第 2 版有一处复制后的预期写错 [C225]，第 3 版改正；第 4 版是为手工拼的数据写的，没有运行；实用的是第 5 版。
- 合成数据生成脚本第 3 版，因为与 private() 写的文件重名而停下，改为第 4 版。
- 第 5 版用例输出里有两处标签是旧名，实际载入的是第二版。一处写着 validate_join，实为 validate_join_r2 [C220]；另一处抬头的 receive 摘要是旧收件端的，请求由 receive_join_r2 生成 [C216]。

## 附录壬　文件清单（本机完整路径，SHA-256）

受限的 sumx.json 和 joinx.json 不列在表里。sumx.json 的完整摘要见行政核对记录第 4 行 [C54]，joinx.json 的见合并读取行政核对第 7 行 [C173]。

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
|T5\cl1329_keyan11\dense_t1_sum\ORDER_OWNER_DENSE_T1_JOIN_20261222.md（合并读取原令）[C167]|57a606496ed0b7d2bcd51d81115d33db7ee72095dd076deb234a88a62bb00a5c|
|T5\cl1329_keyan11\dense_t1_sum\ORDER_OWNER_DENSE_T1_JOIN_R2_20261222.md（再发令）[C168]|5f758935a24dc1755a4b4740fba98bb044035d7f5828ea9af815e0e59b89afc9|
|T5\cl1329_keyan11\dense_t1_sum\join_supp\joinx.py（r1，停在 schema）[C186]|2cbc8fd3c73cc8816e87ecdb826becee0b2785ae429520e936b3473ecbe58c9c|
|T5\cl1329_keyan11\dense_t1_sum\join_supp\joinx_r2.py [C185]|a143fe758adcab42e20f2574999fc4c3e31d49136ed17f60b20737c1bac78b23|
|T5\cl1329_keyan11\dense_t1_sum\join_supp\make_joinx_r2.py（由 r1 逐处替换生成 r2）[C211]|928a618f4fc53694086f731da6097fe093ed403ffe17c60d589c2f0f765e50a2|
|T5\cl1329_keyan11\dense_t1_sum\join_supp\validate_join_r2.py [C205]|c4f87bbfccd20165e5850c095376c7d5a8e9a5e512fb5750c2250448b3e0edd6|
|T5\cl1329_keyan11\dense_t1_sum\join_supp\receive_join_r2.py [C206]|b5adf815352badf38a65d2f87471bdd768084049492d9d03c334e471ab4f4e2f|
|T5\cl1329_keyan11\dense_t1_sum\join_supp\go_join_r2.py [C212]|76cbb7fbd429503c69b8a1b01d563893814d1ae80f20c83e080869c87cd442c4|
|T5\cl1329_keyan11\dense_t1_sum\join_supp\precheck_join_r2.py [C213]|9f825805d5ba631ce71b1e6fb51b1b81e0ffd222c7637818ad8879102a354cd6|
|T5\cl1329_keyan11\dense_t1_sum\join_supp\syn_join_gen_r4.py [C207]|4d02cce329fbc6b9e889327c36dac6257352b24b0fda05a9e546b192dea470a2|
|T5\cl1329_keyan11\dense_t1_sum\join_supp\syn_join_gen_r4_run01.txt [C221]|3c56f974a6d31900959879bc94f2d6403d7ed2cbfdab0d0a55dd7381599a0aea|
|T5\cl1329_keyan11\dense_t1_sum\join_supp\synthetic_join_r5.py [C222]|d7589560b9145bf481a806dbfd2e9366c3ca2adb5dbe34020c97b1dd90d126c1|
|T5\cl1329_keyan11\dense_t1_sum\join_supp\synthetic_join_r5_run01.txt [C208]|938ed921b5cac0777f86d20a48e4657fb72db12870cba7438b104118354f8405|
|T5\cl1329_keyan11\dense_t1_sum\join_supp\chain_join_r2.py [C223]|31d5107158d62806d048c7f10e9f650a26578f37a781a70ec33adede110cc4b4|
|T5\cl1329_keyan11\dense_t1_sum\join_supp\chain_join_r2_run01.txt [C209]|b6d3ce6ca76b9b75c0460eaa203d5e89c86cb40dc91618a0b8c7536eda26d1d2|
|T5\cl1329_keyan11\dense_t1_sum\join_supp\admin_join.py [C214]|f1df34131284b78ded7b1172d4377c72e6b123069f9fb21c015f19bf57ff27e1|
|T5\cl1329_keyan11\dense_t1_sum\join_supp\admin_join_10587.txt [C210]|33ee69cbfdfd444d3e0e4e07b1bb0c6f94c1d08a4bceaa181455bfa2eb2a99b3|
|T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\FILES.json（241 部署 code/ 清单的本机副本）[C190]|6ebf28f63d4a0e39feee51aa4b9a6c37669e80647fda60bff4c185432ffb3aa2|
|T5\cl131_post_seed2_tools\phase_b\ssh_log\10571_10.4.42.241\stdout.txt [C178]|c9f0078ec6d6750e15c23ba27fd6f53f75ba32e1e48b9946d3bd094081dcdee2|
|T5\cl131_post_seed2_tools\phase_b\ssh_log\10572_10.4.42.241\meta.json [C169]|24f18b9112efaa3a9ff09d11a0a605e1ea485a5253b9cd8c86c7e4916942898f|
|T5\cl131_post_seed2_tools\phase_b\ssh_log\10586_10.4.42.241\stdout.txt [C179]|ac54810fd20c014805fc37a79a8a361ce2420bd8b37b7c141e5ceda81563a566|
|T5\cl131_post_seed2_tools\phase_b\ssh_log\10587_10.4.42.241\meta.json [C171]|da1b9004a1d2a4422d10501391e3f74c31e7a0943d561ed1fdcb1f95fd886181|

SUPERSEDED-OK REPORT_TOTAL_KEYAN11_20261222_r3.md 本件就是它的第 4 版，引用它只为写明被取代 [C166]

SUPERSEDED-OK joinx.py r1 程序，停在 schema，作为原记录引用；实发的第二版是 joinx_r2.py [C186]

SUPERSEDED-OK syn_join_gen.py 第一版生成脚本，手工拼 seed.json，作为犯错的原记录引用；实用第 4 版 syn_join_gen_r4.py [C224]

SUPERSEDED-OK synthetic_join_run01.txt 第 1 版用例的运行记录，作为原记录引用；实用第 5 版 [C226]

SUPERSEDED-OK synthetic_join_r2_run01.txt 第 2 版用例的运行记录，作为原记录引用；实用第 5 版 [C225]

SUPERSEDED-OK REPORT_TOTAL_KEYAN11_20261222_r2.md 第 3 版取代的第 2 版，引用它只为写明取代链 [C78]

SUPERSEDED-OK REPORT_TOTAL_KEYAN11_20261222.md 第 2 版取代的第 1 版，引用它只为写明取代链 [C60]

SUPERSEDED-OK run_p01.sh 21:08 那次起跑脚本，空跑停下、没有起跑；此处作为原记录引用，续跑用的是 run_p01b.sh [C138]

SUPERSEDED-OK P2_pass_b0.log 第一次 P2 运行 18:41 因本机内存耗尽死于 MemoryError，此处作为事故原记录引用；重跑结果见 P2_pass_b0_r2.json [C31]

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
C166 | sha | T5\cl1329_keyan11\REPORT_TOTAL_KEYAN11_20261222_r3.md | dc95bb6d766498343c29ddfc97f4461d855ea4c0bef5bfab86d4b60a5ea7aa43
C167 | sha | T5\cl1329_keyan11\dense_t1_sum\ORDER_OWNER_DENSE_T1_JOIN_20261222.md | 57a606496ed0b7d2bcd51d81115d33db7ee72095dd076deb234a88a62bb00a5c
C168 | sha | T5\cl1329_keyan11\dense_t1_sum\ORDER_OWNER_DENSE_T1_JOIN_R2_20261222.md | 5f758935a24dc1755a4b4740fba98bb044035d7f5828ea9af815e0e59b89afc9
C169 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10572_10.4.42.241\meta.json | 24f18b9112efaa3a9ff09d11a0a605e1ea485a5253b9cd8c86c7e4916942898f
C170 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\admin_join_10587.txt | 2 | contains "HOLD schema"
C171 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10587_10.4.42.241\meta.json | da1b9004a1d2a4422d10501391e3f74c31e7a0943d561ed1fdcb1f95fd886181
C172 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\admin_join_10587.txt | 25 | contains "RESULT: PASS"
C173 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\admin_join_10587.txt | 7 | contains "c5ae8315cd71ee46f5eb8361aea72a979803add555c261ed44beabbddbc7945e"
C174 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\admin_join_10587.txt | 21 | contains ""status": "complete""
C175 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\admin_join_10587.txt | 20 | contains "e5cd5ae92ecb9efc65855e94da801af3f25a620735b3b7486556840a9e6638f9"
C176 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\admin_join_10587.txt | 20 | contains "3c3ab0a981ffd8bc2f937ac4f6f71899dbf1eed236c8f6e96db2575cca8d7294"
C177 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\admin_join_10587.txt | 22 | contains "alignment items 14 (raw 7, abstain 7)"
C178 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10571_10.4.42.241\stdout.txt | c9f0078ec6d6750e15c23ba27fd6f53f75ba32e1e48b9946d3bd094081dcdee2
C179 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10586_10.4.42.241\stdout.txt | ac54810fd20c014805fc37a79a8a361ce2420bd8b37b7c141e5ceda81563a566
C180 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10586_10.4.42.241\stdout.txt | 1 | contains ""previous_other":[["restricted/NOTE.json",2716]]"
C181 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\synthetic_join_r5_run01.txt | 5 | contains "r1 program (joinx.py 2cbc8fd3) on the same data -> HOLD schema"
C182 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\synthetic_join_r5_run01.txt | 33 | contains "RESULT: PASS"
C183 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\synthetic_join_r5_run01.txt | 31 | contains "13 of 13 malformed returns refused"
C184 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\chain_join_r2_run01.txt | 7 | contains "RESULT: PASS"
C185 | sha | T5\cl1329_keyan11\dense_t1_sum\join_supp\joinx_r2.py | a143fe758adcab42e20f2574999fc4c3e31d49136ed17f60b20737c1bac78b23
C186 | sha | T5\cl1329_keyan11\dense_t1_sum\join_supp\joinx.py | 2cbc8fd3c73cc8816e87ecdb826becee0b2785ae429520e936b3473ecbe58c9c
C187 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main_candidate_CL1318.py | 308 | contains "for s in p.pop("
C188 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main_candidate_CL1318.py | 226 | contains "joint windows"
C189 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\syn_join_gen_r4_run01.txt | 2 | contains "seed.json by registered private()"
C190 | sha | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\FILES.json | 6ebf28f63d4a0e39feee51aa4b9a6c37669e80647fda60bff4c185432ffb3aa2
C191 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\worker24.py | 24 | contains "def verify_tree(root,pin):"
C192 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\projection\projected.py | 244 | contains "for row in products[0]"
C193 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10571_10.4.42.241\stdout.txt | 1 | contains ""addendum_absent":true"
C194 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10587_10.4.42.241\meta.json | 7 | contains ""rc": 0"
C195 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10572_10.4.42.241\meta.json | 7 | contains ""rc": 1"
C196 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\admin_join_10587.txt | 19 | contains "2026-12-22T21:38:51+08:00 2026-12-22T21:38:56+08:00"
C197 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\admin_join_10587.txt | 17 | contains "/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1_joinx_r2"
C198 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10572_10.4.42.241\meta.json | 4 | contains "2026-12-22T21:28:43+08:00"
C199 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\admin_join_10587.txt | 19 | contains "bytes 11433"
C200 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10572_10.4.42.241\meta.json | 6 | contains "2026-12-22T21:28:48+08:00"
C201 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\synthetic_join_r5_run01.txt | 4 | contains "copy = 102 deployed files + the addendum"
C202 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10571_10.4.42.241\stdout.txt | 1 | contains ""code_files":101"
C203 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\admin_join_10587.txt | 20 | contains "3eef44c398b76c9c85f14d1d11a324d112554ff0f3e9b2185a1045398d46e1b4"
C204 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\admin_join_10587.txt | 18 | contains "3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b"
C205 | sha | T5\cl1329_keyan11\dense_t1_sum\join_supp\validate_join_r2.py | c4f87bbfccd20165e5850c095376c7d5a8e9a5e512fb5750c2250448b3e0edd6
C206 | sha | T5\cl1329_keyan11\dense_t1_sum\join_supp\receive_join_r2.py | b5adf815352badf38a65d2f87471bdd768084049492d9d03c334e471ab4f4e2f
C207 | sha | T5\cl1329_keyan11\dense_t1_sum\join_supp\syn_join_gen_r4.py | 4d02cce329fbc6b9e889327c36dac6257352b24b0fda05a9e546b192dea470a2
C208 | sha | T5\cl1329_keyan11\dense_t1_sum\join_supp\synthetic_join_r5_run01.txt | 938ed921b5cac0777f86d20a48e4657fb72db12870cba7438b104118354f8405
C209 | sha | T5\cl1329_keyan11\dense_t1_sum\join_supp\chain_join_r2_run01.txt | b6d3ce6ca76b9b75c0460eaa203d5e89c86cb40dc91618a0b8c7536eda26d1d2
C210 | sha | T5\cl1329_keyan11\dense_t1_sum\join_supp\admin_join_10587.txt | 33ee69cbfdfd444d3e0e4e07b1bb0c6f94c1d08a4bceaa181455bfa2eb2a99b3
C211 | sha | T5\cl1329_keyan11\dense_t1_sum\join_supp\make_joinx_r2.py | 928a618f4fc53694086f731da6097fe093ed403ffe17c60d589c2f0f765e50a2
C212 | sha | T5\cl1329_keyan11\dense_t1_sum\join_supp\go_join_r2.py | 76cbb7fbd429503c69b8a1b01d563893814d1ae80f20c83e080869c87cd442c4
C213 | sha | T5\cl1329_keyan11\dense_t1_sum\join_supp\precheck_join_r2.py | 9f825805d5ba631ce71b1e6fb51b1b81e0ffd222c7637818ad8879102a354cd6
C214 | sha | T5\cl1329_keyan11\dense_t1_sum\join_supp\admin_join.py | f1df34131284b78ded7b1172d4377c72e6b123069f9fb21c015f19bf57ff27e1
C215 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\synthetic_join_r5_run01.txt | 2 | contains "status complete"
C216 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\synthetic_join_r5_run01.txt | 1 | contains "receive 2de414bc"
C218 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\syn_join_gen_r4_run01.txt | 2 | contains "census entries 46"
C219 | line | T5\cl1334_first_read_fields\SUPP_FIRST_READ_FIELDS_WOMD_20261222.md | 82 | contains "`R2`、`R2_above_09`、`holdout_R2`、`interaction_rms`、`W`"
C220 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\synthetic_join_r5_run01.txt | 2 | contains "JOIN accepted by validate_join"
C221 | sha | T5\cl1329_keyan11\dense_t1_sum\join_supp\syn_join_gen_r4_run01.txt | 3c56f974a6d31900959879bc94f2d6403d7ed2cbfdab0d0a55dd7381599a0aea
C222 | sha | T5\cl1329_keyan11\dense_t1_sum\join_supp\synthetic_join_r5.py | d7589560b9145bf481a806dbfd2e9366c3ca2adb5dbe34020c97b1dd90d126c1
C223 | sha | T5\cl1329_keyan11\dense_t1_sum\join_supp\chain_join_r2.py | 31d5107158d62806d048c7f10e9f650a26578f37a781a70ec33adede110cc4b4
C224 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\syn_join_gen.py | 115 | contains "doc.update(scenes=rows"
C225 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\synthetic_join_r2_run01.txt | 29 | contains "RESULT: FAIL"
C226 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\synthetic_join_run01.txt | 10 | contains "RuntimeError: HOLD"
```
