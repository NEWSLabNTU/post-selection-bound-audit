@@CONCLUSION
**要你们定的两件：**
1. **合并那一处改不改（主线总表）。** 现在补充表算不出时，主表也写不成。我建议改 `staged_r11.py` 两行 {{L staged_r11.py | report['gain24']=fitted24.after_joint(products,report,ids)}}，让主表照写；代价是程序清单再换一次摘要，重测约三小时。见第二节第 2 条。
2. **请统筹核一句：** Wayformer 首读有没有一颗把场景文件和标注都读完、没有停。有的话，三十帧全有效和标注读得通，就等于在真文件上验过了。

**有了的结果：**
- **S_donor 已经存下，只多这一列。** 改三个文件，本机和 241 的 60 窗测试都过；有它没它，其余各份记录逐字节相同。若第 1 件不改，程序清单就定在 `33a89aafad01e8435ae91177e37cb0511d766ed9995edfe2e9c5d9697ed2f497` {{S first_read_s_donor/PROGRAMS_MTR_WOMD_20261225.json}}。
- **停止清单 94 行**，在附表。每颗主结果封存以前，有 @@NB@@ 行是主结果用不着、却能停下整颗的；合并写主表以前有 3 行。这 23 行里，除标注那一类以外，都在真账本上看过、走过，或者读代码可知不会先在那里停。
- **没有“并列须为零”这类规则。** @@TIESHORT@@
- **投影那三条只停投影**，那时主结果已封存。@@PROJSHORT@@
- **两套拟合逐位比，不相等时主结果没有封存。** @@BITSHORT@@真标签下会不会不等，读以前不能排除。

**还在跑的：** @@RUNNING@@
@@RAN
真账本配替身真值、造数都走过，没停
@@TIES
|颗|窗|有可换对象的窗|有逐位相同替换预测的窗|有替换与 S0 逐位相同的窗|留下的六条里有相同轨迹的输入|最高概率有并列的输入|
|---|---|---|---|---|---|---|
|06|5,858|3,247|**0**|0|0|0 {{E first_read_s_donor/records/stops47/TIES_241.txt | ledger 20261006 windows}}|
|07|5,858|3,247|**0**|0|0|0 {{E first_read_s_donor/records/stops47/TIES_241.txt | ledger 20261007 windows}}|
|08|5,858|3,247|**0**|0|0|1 {{E first_read_s_donor/records/stops47/TIES_241.txt | ledger 20261008 windows}}|

每颗把 3,150,786 次输入的预测全部读过。08 那一次概率并列，照登记取编号最小的，不停；它也不是两条预测相同。
@@PROJ
三颗真账本各配 15 种造数真值，每窗每个删除都成立，没有一次超出 {{E first_read_s_donor/records/stops47/TIES_241.txt | projection 20261006 held for 15}}；造数整读也走过
@@BIT
真账本配 15 种造数真值，三颗共 45 次，每次 5,858 窗；已走完 34 次，没有一样不等 {{E first_read_s_donor/records/stops47/TIES_241.txt | truths 34}}。两套的门槛最多差 3.9e-11。离边最近的几处：测试窗的得分离门槛 2.0e-6；菜单里最好与次好的替换差 5.5e-9 毫米；参数格的效用离并列容许的边 1.4e-5 毫米；训练窗的得分离门槛 3.2e-10（N6 按米，S 按毫米）{{E first_read_s_donor/records/stops47/TIES_241.txt | nearest to deciding otherwise}}。最近的一处也有两套之差的 8 倍。
@@ACCEPT
每份计划的摘要都在第一次运行以前记下 {{S first_read_s_donor/records/PLAN_DIGEST_r7.txt}}。

|查什么|本机|241，60 窗|
|---|---|---|
|存下的是对的那个替换：按定义另算一遍，每窗都比|64 项全过 {{S first_read_s_donor/records/final34/donor_try45.txt}}|64 项全过 {{S first_read_s_donor/records/site241/x12_with46.txt}}|
|有它没它，别的记录逐字节相同|33 份记录里只有 `F_statistics` 不同，差在多这一列和记录头里说它的两处；合并的 8 件相同 {{E first_read_s_donor/records/final34/with_without46.txt | the same names True}}|十种跑法加两套造数，结果相同 {{E first_read_s_donor/records/site241/x12_with46.txt | the same names True ## 1}}|
|这一列写不成，验收点名|九种坏法都被拒，也都点了名：没有这一列、有一个不是数、短一窗、换成 S 的编号、全写成没选、一窗起作用写成没有、编号超界、编号不是整数、列名写错；原样的收下|同左|
|整套老测试|38 条流、77 份结果，没有一份与该有的不符 {{S first_read_s_donor/records/ROUND_sd2_all.txt}}|36 项；头一遍三项报不过，都是我的比对脚本写错，程序没动，改脚本后重跑全过|
|只有一颗过可用性检查|过|过：三颗都收下，主表里只有过的那一颗 {{E first_read_s_donor/records/site241/x04_look_b14_1.txt | seeds the main table names | observed ['20261006']}}|

- **验收看不见的一种**：编号指错了替换，但没有超过全部窗里最长的菜单，`check_records42.py` 照收 {{L check_records42.py | j, most = t['Sdonor_choice'], max(}}。护住这一点的是上表第一行。
- 全规模造数走查还没有开始，排在 241 的走查后面，推算 16:00 前后有结果。
@@CORRECTION
7. **草稿第五节第 2 条第（2）点可以改轻。** 那里写真账本上不能落盘、验收、合并，要这么走就得改程序 {{S cl_mainline_mtr_correction_20261225/CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261225_DRAFT01.md}}。其实不用改：正式入口认造数模式，演练目录写成根目录，给它真账本和自造的标签文件，就能从头走到合并验收。这样的一遍正在 241 上跑，最早今晚有结果。
8. **草稿第五节第 1 条的“三类”写宽一点。** 那里举了三种：两套拟合对不上、标注格式读不通、主结果算不出来。附表里走乙、丙的每一条都是同一处境，建议写成“场景文件已经扫完、主结果还没有封存时停下的，不论哪一条，也不论标注读没读完”。
9. **首读批示里加一句，管旁支。** 投影、12b、终点误差里有一项算不成，或第 12a 项因分母为零没有值，主结果照样封存、主表照样写出，但合并验收会拒，程序没有放行的词。建议写：“这种情形主表有效，缺的那一项另记，由我写一句收下。”
10. **三十帧不满。** 登记写的是筛窗，程序是停整颗。照现在的程序读，等于认定 5,858 窗每窗都满；建议更正件写明这一点和它的旁证。
@@OTHER
- 241 上只用 9、10、12、13、14、19、20、23 号核，没有碰 NDPNet 的核和目录，没有删任何东西。登记页、签字件、解锁文件、已交付的程序都没有动。
- 24 日问的 cgroup：我的进程归在自己的登录会话那一层（`session-521.scope`，上面是我这个用户的一层），三层都没有另设内存上限 {{E first_read_s_donor/records/site241/x07_look_b13_1.txt | session-521.scope | memory.max max}}。
@@LEGEND
**“停下以后”一栏**：甲到壬见第二节第 1 条，合起来是：

|代号|停下的是什么|标签|
|---|---|---|
|甲|这一颗的主结果和交接，连同后面的颗和合并|这一颗花掉|
|乙、丙|同甲，但进程留着等人，没有回 `end` 以前还没有花掉 {{N 出处在第二节第 1 条}}|回 `end` 才花掉|
|丁|这一颗的交接，等负责人写两次 `accept`；合并验收也会拒|不多花|
|戊|C 这一项分析|不多花|
|己|这一颗的交接，等负责人写一次 `accept`|不多花|
|庚|主表的写出|不多花|
|辛|合并验收；主表在|不多花|
|壬|只是那几格|不多花|

**最后一栏的字**：能，指已经在真账本上查过；真，指真账本配替身真值走过，没停；造，指本机用 15 种造数真值整读走过 {{S first_read_s_donor/records/stops47/hostile_1.txt}} {{S first_read_s_donor/records/stops47/hostile_2.txt}} {{S first_read_s_donor/records/stops47/hostile_4.txt}} {{S first_read_s_donor/records/stops47/hostile48_5.txt}} {{S first_read_s_donor/records/stops47/hostile48_6.txt}}，除了 F-27 那一种都没停；构，指读代码可知不会先在这里停。

**出处**：合同，是冻结的 WOMD 分析合同 R3，写的是 NDPNet 和 DenseTNT；附录 W，是 MTR 自己登记的分析附录；登记页、解锁文件，是 12-22 和 12-24 的两份签字件。“自设；量见……”指停是程序自己加的，那个量本身有登记。
@@TIESHORT
三颗正式账本各 5,858 窗全部数过，有逐位相同替换预测的窗，三颗都是 **0** {{S first_read_s_donor/records/stops47/TIES_241.txt}}。
@@PROJSHORT
三颗真账本各配 15 种造数真值，每窗都成立，没有一次超出。
@@BITSHORT
真账本上已走完 34 次（共 45 次），没有一样不等。
@@RUNNING
都在 241 上，出来以后另报一句，这份文件不动。
- **15 种造数真值配三颗真账本。** 45 次里走完 34 次，合并 15 次里走完 9 次，全过 {{S first_read_s_donor/records/stops47/y05_1.txt}}。其余推算 14:15 前后走完。
- **全规模造数走查（最终程序）。** 排在它后面，推算 16:00 前后有结果。登记要的那一次以它为准。第 1 件若定了改，它要用改后的程序重跑。
- **真账本配造数真值，从正式入口走到合并验收。** 11:11 开始，正在免标签那一遍；同一遍 24 日用了 9.3 小时，所以最早今晚有结果。
