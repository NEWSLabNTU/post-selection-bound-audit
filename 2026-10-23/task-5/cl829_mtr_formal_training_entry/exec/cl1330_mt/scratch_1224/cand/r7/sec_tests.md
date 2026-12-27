都用造的真值，不碰标签。整条走的场景都从正式入口起，另有单件测试直接调用函数。验收计划和它的摘要在正式这一轮以前记下 {{E first_read_two_kept/records/PLAN_DIGEST_r11.txt | ACCEPTANCE_PLAN_r11.md}}；写计划以前在副本上试跑过几样，计划里写明了。

**本机全套**：@MIN@，{{E first_read_two_kept/records/ROUND_tk4.txt | NOT AS ASKED []}} @NOUT@ 份结果全部与该有的相符。

|你们要的性质|怎么查的|结果|
|---|---|---|
|补充表算不出，主表照写；与不出错时逐字节相同；验收点名|让补充表一开头就报错，和 13:24 那一版没出错的那次逐份比；另一例只让后一半报错|两版共有的记录和主表逐字节相同，不同的只有补充表和退出记录；合并验收点名补充表，退出码 1。只空后一半时，主表照写，前一半照留|
|`F_gain` 在 S 选中处与 W1 相符|验收逐窗比，相差不超过 1e-7 毫米|三颗都符|
|`F_gain` 的菜单顺序错开一位要报错|把存下的顺序挪一位再验|点名“在 S 选中处不是 W1”，写着不能用；退出码不变，这一颗照样收|
|`F_gain` 写不成，主结果照样封存，不二读|让它写不成；让 C 断、重算后它不同、进程又死掉；封存以后改坏它一个字节、进程死掉；重算的那一段算不出它|主结果都封存，标签没有再开，不停、不等人 {{E first_read_two_kept/records/final36_tk4/run41_beside_dies.txt | checks=24 failed=0}}{{E first_read_two_kept/records/final36_tk4/run41_beside_gone.txt | failed=0}}{{E first_read_two_kept/records/final36_tk4/run41_beside_again.txt | failed=0}}|
|有它们没它们，其余逐字节相同|和 13:24 交付的那一版逐份比（合并的退出记录去掉时刻以后比）|本机 46 对、241 上 12 对，全同；多出来的只有这两份|
|`F_pick` 的编号在菜单长度之内或 −1；按定义另算一遍全同|测试里另写一份按定义算的，逐窗逐抽比|全同|
|`F_pick` 的编号加一要点名|把一抽的编号加一，和另算的比|点名|

- **正式运行时验收看不出的两样**，要先说清：
  - `F_pick` 某一抽的编号加了一、仍在菜单之内，看不出。它能查的是范围、抽数，和写的时候记下的那句“由这些编号算回的平均收益与第 12a 项那一格逐位相同”。要逐抽另算，得把每窗的收益矩阵也存下来，我没有加 {{S check_records42.py}}。
  - `F_gain` 只有 S 出手的窗、S 选中的那一个和 W1 精确比；其余的只查误差不为负、与 F 日志相差不超过最大平移。S 一窗都没出手时没有可比的，验收会写一行。全部增量逐个另算过的，是造数 {{S check_records42.py}}。
- **拆条件**：在验收、收尾（进程死了以后，不开标签，只补交接）和记赢家的地方挑了 @NMUT@ 处，逐一拆掉或改回，每一处都有测试报错 {{E first_read_two_kept/records/MUTANTS_tk4.txt | failed to notice 0}}。不是每一条都拆过。
- **独立复核做了四轮**，找到的大多改了，最后一轮看的就是现在这一版：
  - **读程序的一位**：改过的条件逐条和 13:24 那一版对，除这两份新记录以外没有找到不同 {{E first_read_two_kept/records/review4/reading.txt | No difference found}}。他列为必须改的有一条：整段重算过两次时，问句里的 `given again` 分不出是哪一次。我改在查看脚本里，它现在把文件夹名一起印出来 {{L watch/look41.py | accept hands over what lies in}}；**程序没有动**。他关于措辞的几条，也改在查看脚本和看守说明里。
  - **比状态的一位**：测试程序是他写的，大的几组由他和我分份跑，结果由我归类。他自己的报告还没有交，交来若有新东西，我另报。进程活着的那一半，他写好还没跑过，我改了测试程序里一处读法才跑起来。
    - 新旧两版比：进程死了以后补交接，15,816 种状态答得全同 {{E first_read_two_kept/records/review4/closing_two_versions.txt | A compared 15816, the same decision 15816, different 0}}；活着的时候，2,400 种也全同 {{E first_read_two_kept/records/review4/live_two_versions.txt | A compared 2400, the same 2400, different 0}}。拿第三轮复核以前那一版来比，1,977 种里有 330 种不同，说明这样比得出差别 {{E first_read_two_kept/records/review4/negative_control.txt | A compared 1977, the same decision 1647, different 330}}。
    - 给两份新记录加上各种毛病：活着 4,800 种，问什么、放行哪一段都不变。补交接 32,653 种，放行哪一段、收哪些记录都不变 {{E first_read_two_kept/records/review4/beside_lists_closing.txt | bad 0 []}}；其中 5 种多问了负责人一句，出自同一个底子，见下面第一处 {{E first_read_two_kept/records/review4/closing_with_the_two_sorted.txt | 5  natural | answer, second, judged, names in unlogged}}。附带的文件夹名单、失败过的尝试的名单有时不同，不影响收什么。
    - 会改变结果的，只有人手把别处的同名文件拷进来：3,347 种里 1,695 种 {{E first_read_two_kept/records/review4/closing_with_the_two_sorted.txt | copied by hand: compared 3347, the same 1652, different 1695}}。看守说明里写了不许拷。
    - 这些用的是造的小记录，验收由替身回答。@REAL@
- 没有改、照实写在这里的第一处：进程死了以后补交接时，`F_gain` 或 `F_pick` 的文件要是和 `STATE` 里记的不同，程序会另写一份 `STATE` {{S seed41.py}}。负责人先前说过话的，那句话就作废，要再说一句；两块盘的日志里要是还都缺了别的记录那一行，本来不问的也会问一句。都不丢记录，不重读。
- 第二处：两处独立的毛病凑在一起时（某份登记要的记录先前写不成，重算后又恰好不同），补写的那一份不会再和先前的比。13:24 那一版也这样 {{S seed41.py}}。

**241 上**，八个指定的核：

- **60 窗**：18 分钟。该过的都过，该拒的都拒，只有一个新场景先没过，@SITE60@造的数据和上一版逐字节相同。
- **全规模造数走查（5,858 窗，落盘并验收一颗，三颗只过一颗的合并）**：定版的程序 16:58 起，18:30 完，92 分钟，检查全过 {{E first_read_two_kept/records/site/z10_1.txt | run rc 0 checks failed=0 []}}。和 13:24 那一版的同一次走查逐份比：共有的 27 份记录、合并的 8 个文件字节全同，多出来的 6 份就是三颗各两份新记录 {{E first_read_two_kept/records/site/z10_1.txt | only here ['F_gain', 'F_pick'] | gone [] | other bytes [] | joint files 8 other []}}。登记要的那一次干跑，以这次定版的程序为准。

**上一份交付里还没跑完的两件，用的都是 13:24 那一版程序**：

- 真账本配 15 组造的真值：45 次单颗、15 次合并都在内存里走通（拟合和合并表，不落盘、不验收），没有一处停下 {{E first_read_two_kept/records/stops47/ties_2.txt | truths 45 | through 45}}{{E first_read_s_donor/records/stops47/y05_2.txt | seeds through 45 of 45, joint through 15 of 15 ## 1}}。
- 真账本从正式入口走到合并验收：@CHAIN2@
- 两版之间，`fit29`、读账本和读标签的文件相同；`staged_r11.py` 动了，封存主结果以前只多了包在拟合外面的那一层。**定版的程序还没有在真账本上走过**；签字以后免标签那一遍就用它走真账本，那时不碰标签 {{S first_read_two_kept/records/PROGRAMS_OLD_NEW_20261225_r3.txt}}。
