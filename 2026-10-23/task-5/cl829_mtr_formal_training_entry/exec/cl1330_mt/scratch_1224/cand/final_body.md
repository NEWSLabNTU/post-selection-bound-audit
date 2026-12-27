# MTR WOMD：存 S_donor 一列的新程序，和开标签以后会停的检查

Tier 1 - 若有错，更正件会钉住错的程序，或首读读过标签后停在一条没列出来的检查上；首读批示以前都能改正 {{N 分级与范围说明}}。
Action: none

写于 {{NOW}}，MTR WOMD（241）。答的是三件：12-24 22:43 转来的六点 {{E first_read_s_donor/records/RULING_20261224_2243.txt | S_donor 那一列，存}}；统筹 12-25 早上要加的一节 {{E first_read_s_donor/records/RULING_20261225_TIES.txt | 开标签以后，程序里每一处会停下一颗}}；主线总表的两份说明 {{S cl_mainline_mtr_correction_20261225/NOTE_TO_MTR_SESSION_POSTLABEL_STOPS_20261225.md}}{{S cl_mainline_mtr_correction_20261225/NOTE_TO_MTR_SESSION_S_DONOR_AND_MEMBERSHIP_20261225.md}}。**这份不是放行，首读没有批。** 没有打开标签和标注，除了主线要的相同预测的个数，没有报账本里的任何读数。

## 一、结论

**要你们定的两件：**
1. **合并那一处改不改（主线总表）。** 现在补充表算不出时，主表也写不成。我建议改 `staged_r11.py` 两行 {{L staged_r11.py | report['gain24']=fitted24.after_joint(products,report,ids)}}，让主表照写；代价是程序清单再换一次摘要，重测约三小时。见第二节第 2 条。
2. **请统筹核一句：** Wayformer 首读有没有一颗把场景文件和标注都读完、没有停。有的话，三十帧全有效和标注读得通，就等于在真文件上验过了。

**有了的结果：**
- **S_donor 已经存下，只多这一列。** 改三个文件，本机和 241 的 60 窗测试都过；有它没它，其余各份记录逐字节相同。若第 1 件不改，程序清单就定在 `33a89aafad01e8435ae91177e37cb0511d766ed9995edfe2e9c5d9697ed2f497` {{S first_read_s_donor/PROGRAMS_MTR_WOMD_20261225.json}}。
- **停止清单 94 行**，在附表。每颗主结果封存以前，有 20 行是主结果用不着、却能停下整颗的；合并写主表以前有 3 行。这 23 行里，除标注那一类以外，都在真账本上看过、走过，或者读代码可知不会先在那里停。
- **没有“并列须为零”这类规则。** 三颗正式账本各 5,858 窗全部数过，有逐位相同替换预测的窗，三颗都是 **0** {{S first_read_s_donor/records/stops47/TIES_241.txt}}。
- **投影那三条只停投影**，那时主结果已封存。三颗真账本各配 15 种造数真值，每窗都成立，没有一次超出。
- **两套拟合逐位比，不相等时主结果没有封存。** 真账本上已走完 34 次（共 45 次），没有一样不等。真标签下会不会不等，读以前不能排除。

**还在跑的：** 都在 241 上，出来以后另报一句，这份文件不动。
- **15 种造数真值配三颗真账本。** 45 次里走完 34 次，合并 15 次里走完 9 次，全过 {{S first_read_s_donor/records/stops47/y05_1.txt}}。其余推算 14:15 前后走完。
- **全规模造数走查（最终程序）。** 排在它后面，推算 16:00 前后有结果。登记要的那一次以它为准。第 1 件若定了改，它要用改后的程序重跑。
- **真账本配造数真值，从正式入口走到合并验收。** 11:11 开始，正在免标签那一遍；同一遍 24 日用了 9.3 小时，所以最早今晚有结果。

## 二、开标签以后会停的检查

### 1. 停在哪一步，后果是什么

|步|做什么|停在这里时，主结果|后果|
|---|---|---|---|
|1|写 `ACCESS` {{L seed41.py | put(r.path('ACCESS', self.seed), wire(dict(}}，扫 5,858 个场景文件|没有|甲|
|2|读标注文件|没有|乙|
|3|读 F 账本和顺序对照，逐窗算误差和第 1 至 8 项存档，封存 F 日志|没有|乙|
|4|两套拟合，第 12a 项的供体，逐项比对|没有|乙（出手窗份额那几列：壬）|
|5|封存 `F_product` {{L staged_r11.py | keep(out,private,'F_product',lambda:product_record(out,draws))}}，就是这一颗的主结果|没有|丙|
|6|其余记录：统计表、出手标志、投影、12b、终点|已封存|丁|
|7|C 账本那一段|已封存|C 日志封存以前：戊；以后：丁|
|8|这一颗的验收，交接|已封存|己|
|9|合并：读三颗的记录，算主表、补充表和 C 对 F 的数|三颗都封存，主表没写|庚|
|10|写主表，再写补充表和另外六件|主表多半已写|辛|
|11|合并验收|主表多半已写|辛|

- **甲**：程序停住，只给 `end` {{L seed41.py | x = self.wait('stage_failed', ('stage', 'end') if self.truth.scanned is not None else ('end',)}}。回了，这一颗就花掉，没有交接；后面的颗起不来 {{L seed41.py | need(read_json(r.path('HANDED', s))['release'] == rel.sha, 'order_of_seeds')}}，合并也起不来。
- **乙**：程序停住，给 `stage` 和 `end` {{L seed41.py | x = self.wait('stage_failed', ('stage', 'end') if self.truth.scanned is not None}}。第 3、4 步停的，`stage` 用内存里的标签重算，由数据引起的会在原处再停。第 2 步停的，`stage` 会把标注文件再开一遍；标注的摘要被拒时，照解锁文件，执行会话不回 `stage`。**这时还没有花掉**：没有人回 `end`，进程就留着等负责人。要接着算，只能从封存的 F 日志另写程序、另批，等于第二次用标签；第 2、3 步停的还没有这份日志。
- **丙**：程序自己再试几次；仍不成，给 `finish` 和 `end` {{L seed41.py | x = self.wait('records_open', ('finish', 'accept', 'end') if staged.kept(out.receipts, 'F_product')}}。处境同乙。
- **丁**：主结果照样封存。负责人写两次 `accept`（记录没齐一次，验收拒一次 {{L seed41.py | x = self.wait('acceptance_refused',}}）才交接。合并时主表照写，合并验收会拒；只有出手标志那一件，合并验收不看。
- **戊**：给 `stage` 和 `accept`。回 `stage` 整段重算，补成了就带着 C 走；`accept` 以后不带 C 往下走 {{L seed41.py | state, words, why = self.folders, 'C_failed', ('stage', 'accept')}}。
- **己**：负责人写一次 `accept` 就交接。验收没给出判定时不能写，要先回 `check` 再验一遍。
- **庚**：合并退出，退出码 10，主表不写。（主表写完、留回执时出错也是 10，要看 `joint/aNN` 里有没有主表 {{L joint41.py | rc = 10}}。）标签不再花，三颗封存的记录都在；由数据引起的会在原处再停。改了程序，放行件就换了摘要，三颗的交接回执认的却是旧的那一份 {{L joint41.py | need(all(x['release'] == rel.sha}}，所以要另写一个只做合并的程序，另批一次。
- **辛**：合并验收拒，退出码 1，没有 `accept` {{L joint41.py | return 0 if p.returncode in (0, 2, 3) else 1}}。由数据引起的，再起还是拒；主表在，由负责人另写一句收下。退出记录里的状态号是 4 或 6 时主表没写成：先用同一份放行件把合并再起一次，写盘一类的毛病可能就过去；还不成，处境同庚。
- **壬**：程序自己接住，只空那几格，别的照走。

**程序让走，不等于规矩让走。** 解锁文件写明 06 的可用性检查和验收都过了才起 07、08 {{E cl_mainline_mtr_first_read_20261224/SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md | 06 的可用性检查和验收都过了，才起 07、08}}。所以 06 走丁或己时，写了 `accept` 也只是交接，07、08 仍要等负责人另说。**程序自己不拦**：用 `all` 起，06 一交接就接着开 07，06 没过可用性检查也一样 {{L parent41.py | for name in STEPS if what == 'all' else (what,):}}。所以 06 一定单独起，不用 `all`；已交付的走查第 14、43 步就是这么走的 {{E first_read_final/WALK_MTR_WOMD_FIRST_READ_20261224.md | 程序不管这一步：直接给}}。

### 2. 主结果会不会被不相干的规则挡住（主线第 1 处）

**每颗，`F_product` 封存 {{L staged_r11.py | keep(out,private,'F_product',lambda:product_record(out,draws))}} 以前。** 主结果用不着、却能停下整颗的有 20 行（附表里粗体的“不依赖”；其中 B-07、B-12、B-15、B-26 四行只有一半是）。另有 C-14、C-20 两行只该停 W3，却停整颗。

|哪一类|附表里的号|会不会真的触发|
|---|---|---|
|标注文件|B-08、A-02、C-09，B-07 和 B-12 里标注那一半|这几类里**惟一没法先看内容的**，见下面第 1 条建议|
|顺序对照账本|B-20、B-24、C-07，B-12、B-15、B-26 里顺序对照那一半|不含标签。三颗都读完过，没停；正式读取开标签前还会再读一遍|
|两种算法互相核对|C-01、C-02|两边是同一串运算。真账本配替身真值、造数都走过，没停|
|条件里没有标签的|C-03、C-04、C-06、C-08、G-03、G-05|同上|
|第 12a 项的分母|D-16|分母是不为负的最大收益，供体只取误差大于零的，所以都有限。真账本配替身真值、造数都走过，没停|
|只写日志的一个整数|G-07|前面已先查过；真停了，回一次 `stage` 就过去|

**合并，主表写出以前。** 主表用不着的有三行：
- B-29 查名册。每颗开标签以前已经查过同一条。
- E-33 比 C 和 F 以前的两条自查。几行以前刚用同样的办法查过。
- D-11 算补充表。程序原来的设计是主表先交，补充表出错不影响它 {{L mtr_parent29.py | ok, note = False, 'supplement absent: '}}；现在两张表的数在同一个函数里先算好 {{L staged_r11.py | report['gain24']=fitted24.after_joint(products,report,ids)}}，那里一出错，合并就退出。这几条都是同一批数的加减关系，只有末位差，实际不会触发；真账本配造数真值合并过 9 次，也没停 {{S first_read_s_donor/records/stops47/y05_1.txt}}。

**我的建议，请主线总表定：**

1. **每颗那一段：不改。**
   - 代价先说清：这些行里有一行真的触发，这一颗就停在主结果封存以前，07、08 和合并都等着。
   - 不改的理由有两条。一是不会触发：除标注那一类和 G-07 以外，每一行都在真账本上看过或走过。二是要隔开就得动 `seed41.py` 和 `fit29`，两套拟合要整个重验。D-16 是例外，它在 `staged_r11.py` 里 {{L staged_r11.py | item_12a={'|'.join(k):fields31.ratio(}}，但要连带改两处验收，条件又不会成立，不值得。
   - 标注那一类靠旁证：主线总表 25 日的说明写着 Wayformer 首读已完成 {{E cl_mainline_response_table_20261225/NOTE_TO_COORDINATOR_MODEL_RESPONSE_TABLE_20261225.md | 首读已完成，无特别限制}}，它的程序读同一份标注，拆文件、认编号、去重的规则与我们逐条相同 {{E cl1315_wf_first/native_provider.py | if re.fullmatch('[0-9]+',raw.strip()):parseable.add(str(int(raw.strip())))}}。它把标注读完了的话，就等于同一套规则在真文件上走通过。
   - **请统筹核一句：Wayformer 首读有没有一颗把场景文件和标注都读完、没有停。** 场景文件那一半管的是下面第 6 条第 1 点。标注没有读完的话，我改为建议隔开标注：读不通时按没有标注往下走、记一笔。只改 `seed41.py`，主结果就能封存；但全表会缺 38 个标注的名字，验收会拒，每颗要负责人写一次 `accept`，不想这样就要连验收一起改。这个改法还没有试过 {{N 打算，没有写代码}}。
2. **合并那一处：改。** 动 `staged_r11.py` 两行（变成五行），补充表算不出时主表照写。
   - 理由：它一旦停下，要另写程序、另批一次（上面庚）；而这个文件本来就在换版，现在改最省事。
   - 我在草稿副本里试过，正式程序没有动 {{S first_read_s_donor/records/stops47/ISOLATION_TRY.txt}}。用的是一种造数真值、25 窗，故意让补充表一开头就报错：现在的程序主表不写；改过的主表照写，与没出错时逐字节相同。不出错时，八件里七件逐字节相同，第八件是带时刻的退出记录。
   - 改了以后，那种情形仍走辛：合并验收点名补充表空着并拒，主表由负责人写一句收下。
   - 代价：程序清单再换一次摘要，重跑本机测试、241 的 60 窗和全规模造数走查，约三小时；第六节的放行件候选也要重出。免标签那一遍要用最后的放行件跑，所以要改就在它之前改。

### 3. 并列（主线第 2 处）

**没有一条规则因为预测相同或收益并列而停。** 停下 NDPNet 的那一条（正的最大值由两个位置同时取到就停 {{S cl1329_keyan11/REPORT_T1_FAULT_CL176_20261225.md}}）在 MTR 的 80 个文件里没有。带“并列、重复、相同”字眼的 39 行我逐行看过 {{S first_read_s_donor/records/stops47/TIE_WORDS.txt}}：会停的三处，查的都是同一窗或同一编号出现两次；其余是写明并列时取哪一个，或与并列无关。

**在正式账本上数的**，不碰标签，比存下的最高概率那一条，三十帧逐位：

|颗|窗|有可换对象的窗|有逐位相同替换预测的窗|有替换与 S0 逐位相同的窗|留下的六条里有相同轨迹的输入|最高概率有并列的输入|
|---|---|---|---|---|---|---|
|06|5,858|3,247|**0**|0|0|0 {{E first_read_s_donor/records/stops47/TIES_241.txt | ledger 20261006 windows}}|
|07|5,858|3,247|**0**|0|0|0 {{E first_read_s_donor/records/stops47/TIES_241.txt | ledger 20261007 windows}}|
|08|5,858|3,247|**0**|0|0|1 {{E first_read_s_donor/records/stops47/TIES_241.txt | ledger 20261008 windows}}|

每颗把 3,150,786 次输入的预测全部读过。08 那一次概率并列，照登记取编号最小的，不停；它也不是两条预测相同。

**所以并列改不了结果。** 逐位相同的两个替换，得分、收益、误差也逐位相同，主表本来就不受影响。会受影响的只有存下的编号、标注行里的端点命中、S 在 C 账本上的损失三样，它们都按账本次序取第一个；没有相同的预测，这三样也用不上。删除动作之间有没有相同的，我没有数，放到响应表里一起出。

**首读以外的一件事。** 附录 W 登记了配对和转移的读数 {{E cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | Carry matched-search, retest and option C}}，首读程序不算它们。以后若用停下 NDPNet 的那个程序算，会遇到同一条规则；照上面的数，它不会因为预测相同而停。

### 4. 投影记录的三条（主线第 3 处）

三条停下的都是这一项投影。那时主结果已封存，走丁：交接要等两次 `accept`，合并时主表照写，合并验收拒。

|哪一条|走过的范围|
|---|---|
|{{L projection39.py | raise ArithmeticError('remainder bound failure')}}，g−B ≤ D ≤ g，只许差舍入|三颗真账本各配 15 种造数真值，每窗每个删除都成立，没有一次超出 {{E first_read_s_donor/records/stops47/TIES_241.txt | projection 20261006 held for 15}}；造数整读也走过|
|{{L projection39.py | raise ArithmeticError('gain-side 1 mm check failed')}}，误差降低超过 1 毫米时 g 大于 0|上一条成立它就成立，而且上一条先查，所以它不会单独停|
|{{L projection39.py | raise C.Stop('donor_sequence_mismatch', 'item 12a and this analysis')}}，供体次序与第 12a 项的一致|比的是同一次抽取的两份摘要，按写法不会不同|

造数上另量过第一条离容差多远：384,000 个动作里，最多用到容差的 3.3% {{S first_read_s_donor/records/stops47/BOUND_SYNTHETIC.txt}}。

### 5. 两套拟合逐位比的那几样（主线第 4 处）

- **比什么** {{L fit29/independent.py | check(np.array_equal(observed.acted[key],reference['acted'][arm]))}}：N6 和 S 两个臂每窗出不出手，每折选中的参数和门槛格，S 选中的替换。别的臂只算一遍，不比；存下的 S_donor 编号也只算一遍。
- **不相等时**：主结果没有封存，走乙，07、08 和合并都等着。主结果依赖它：第二套拟合就是用来核对主结果的，这里是逐位的一半，另一半是八列按 1e-7 毫米比 {{L fit29/dual.py | same(main,independent,eps)}}。
- **什么情形会不相等**：某窗的得分离门槛只差末位；两组参数的效用差正好在并列容许的 1e-6 毫米边上；两个**不同**的替换得分只差末位。
- **能先看的**：真账本配 15 种造数真值，三颗共 45 次，每次 5,858 窗；已走完 34 次，没有一样不等 {{E first_read_s_donor/records/stops47/TIES_241.txt | truths 34}}。两套的门槛最多差 3.9e-11。离边最近的几处：测试窗的得分离门槛 2.0e-6；菜单里最好与次好的替换差 5.5e-9 毫米；参数格的效用离并列容许的边 1.4e-5 毫米；训练窗的得分离门槛 3.2e-10（N6 按米，S 按毫米）{{E first_read_s_donor/records/stops47/TIES_241.txt | nearest to deciding otherwise}}。最近的一处也有两套之差的 8 倍。
- **不能排除**。真标签下离这些边有多远，读以前量不到。解锁文件写明了这一条 {{E cl_mainline_mtr_first_read_20261224/SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md | 两套拟合之间是逐位比的，不走容差}}。

### 6. 另外四条要你们知道

1. **一窗不满三十帧，程序停整颗，登记写的是筛窗。** 合同说之后按三十帧的规则筛 {{E cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | later apply the registered 30-valid-frame rule}}，附录 W 说最后的窗数是读后才定的量 {{E cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | the final eligible scene count is a later authorized output}}。真值不分颗，三颗是同一批窗、同一批场景文件。Wayformer 的程序对每一窗都要求三十帧全有效，有一窗不满就停 {{E cl1315_wf_first/native_provider.py | need(valid.all())}}；它只要有一颗扫完了，这一条对 MTR 三颗就都成立。已经看到的：它 06 的资格回执在，窗数 5,858 {{E first_read_final/DELIVERY_FINAL_FORM_MTR_WOMD_20261224.md | 看过了，在，窗数相符}}。
2. **第 12a 项分母为零时会误拒。** 合同写的是记空，两处验收 {{L check_records42.py | if set(h['item_12a']) != RATIOS or not all(}} {{L check_extra42.py | bad += ['item 12a, %s of %s: %d windows and no value'}}却要它有值。要 5,858 窗每窗最大收益都正好是 0 才会发生，我不建议为它改程序。
3. **旁支失败和合并验收。** 登记页说投影、终点误差算不成不影响别的产物 {{E cl1335_mtr_womd_s7_registration/REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | A failure of this computation changes no other product}}。主表确实照写，但合并验收会拒，程序也没有让人放行的词。真遇到时要负责人另写一句收下。
4. **没列进附表的两类。** 程序自己查自己的（同一个数写在两处要一致、名字和长度要对），和磁盘、内存、进程一类；都在机器清单里。

### 7. 这张表怎么来的

- 脚本先把程序里每一处 `need`、`check`、`raise`、`assert`、`sys.exit` 都抽出来，1,005 个位置，每个位置归一条 {{S first_read_s_donor/records/stops47/STOPS_FINAL.tsv}}。
- 六路分头写每条的后果和出处，再由一路逐条反驳、一路查漏。反驳出 33 处不对，已改；漏的是一般报错那一类（分解不收敛、缺栏目），补了 8 条，附表里是 G 开头的。成文以后又先后派六个没有参与的子代理对着代码重看，再改了附表 30 来处和本节几句说重了的话。
- 附表是短表。条件原文和更长的说明在长表里，编号相同 {{S first_read_s_donor/records/stops47/STOPS_LONG.md}}。

## 三、新程序：只多存 S_donor 一列

|文件|旧摘要|新摘要|改了什么|
|---|---|---|---|
|`staged_r11.py`|`cc565c1d65795e313efe926a16b14adbcffbb9172596e04df4f0a099497de91a` {{S first_read_final/code/staged_r11.py}}|`0a7ecab1618e7b017d1f814fea1f64c58bee26e82f423bd06a356c0141391e8d` {{S first_read_s_donor/code/staged_r11.py}}|把这一列放进 `F_statistics`；记录头加一句说明它怎么数|
|`check_records42.py`|`1dd0ed89ffe8ac47e575a64b8d4f23270fcdfbc1423c037951784e11bfb98b42` {{S first_read_final/code/check_records42.py}}|`bbe763b2b3e78703be8d484e1c97cb232786da7fc78d459c158c6533bec4270c` {{S first_read_s_donor/code/check_records42.py}}|验收多认这一列：在不在、长度、数值、和 S_donor 的作用标记一不一致；缺了或坏了点名。原有的检查动了两处：S_donor 从“收益与 C-eval 逐位相同却说出了手”那一条里拿出来，新的逐窗比对已经盖住它；数组不合时，拒绝的话里多写出是哪几个|
|`SHAPES42.txt`|`c361bd2b30109801dfc10762d4029066a7fa60e9eb84dc13c4a74721678315c6` {{S first_read_final/code/SHAPES42.txt}}|`8b265b142fc7d24188da385fce753c22ccbdec0995677569129b21dcea113737` {{S first_read_s_donor/code/SHAPES42.txt}}|登记的形状里，`F_statistics` 的数组从 15 个变 16 个，说明文字同上|

- 程序清单 80 个文件，摘要 `33a89aafad01e8435ae91177e37cb0511d766ed9995edfe2e9c5d9697ed2f497` {{S first_read_s_donor/PROGRAMS_MTR_WOMD_20261225.json}}，原来是 `6915eaf0dbde1425261c97088cd8d5d223a0cddd4215029c8c5492889184ce76` {{S first_read_final/PROGRAM_LIST_MTR_WOMD_FIRST_READ_20261224.json}}。逐个文件对照由脚本生成 {{S first_read_s_donor/records/PROGRAMS_OLD_NEW_20261225.txt}}：别的 77 份一个字节没动，主线总表点名的 `fit29` 整夹、`seed41.py`、`labels41.py`、`prelabel41.py`、`projection39.py`、`endpoint40.py` 都在里面 {{E first_read_s_donor/records/PROGRAMS_OLD_NEW_20261225.txt | changed among them []}}。
- “进出六个”照主线总表的答复：只要个数，不改程序。
- **这一列是什么。** 名字 `Sdonor_choice`，在 `F_statistics` 里，每窗一个双精度数。供体窗（`cl259_core.first_donor`）的菜单里第几个替换，按那张菜单的顺序从 0 数，-1 是没有起作用；编号和“没有”的写法与 `S_choice` 相同，但数的是供体窗的菜单 {{E first_read_s_donor/code/staged_r11.py | Sdonor_choice = index among the replacements of the donor window}}。登记页 C3 那条界要的是“供体场景里被选中的那个替换”，存的就是它 {{E cl1335_mtr_womd_s7_registration/REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | the donor scene's S0 and the donor scene's chosen replacement}}。
- 三颗里过了可用性检查的，每窗都有一个数；没过的那一颗没有这一列，`F_statistics` 里也没有别的数组 {{E first_read_s_donor/code/staged_r11.py | return head,{ ## 1}}。
- 它原样抄自拟合结果 {{L staged_r11.py | Sdonor_choice=z.fit.donor_choice}}。拟合、修正、选择和已有的各列都没有动；合并不读它，主表里没有它。

## 四、验收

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

## 五、给更正件的话

1. **C3 里“donor scene's chosen replacement”指哪一个。** 照字面可以读成“S 给供体窗选中的那一个”，那是另一个东西。应写明：S_donor 给**本窗**选中的、供体菜单里的那个替换，也就是存下的这一列。
2. **没有起作用的窗怎么算。** 登记页没有写。这种窗 S_donor 的轨迹就是修正后的 S0，所以损失的界是本窗 S0 的位移一项，相对 C-eval 的增量是 0 {{L fit29/cl298_core.py | INC['Sdonor|F0'] = np.where(actD, incD}}。每窗都照三项之和加，界会大出很多。
3. **算这个界要什么。** 登记页说只从两份存下的预测账本算 {{E cl1335_mtr_womd_s7_registration/REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | bounds on the difference between the two ledgers are computed from the two stored prediction ledgers}}。实际还要这一列（正式读取的私有记录），和不带标签的历史文件（用速度找出供体窗）。预测残差不用存。
4. **12-24 的真账本预跑和两个容差是用上一版程序做的。** 不用重做：正式读取在开标签以前自己会再跑一遍免标签的检查。
5. **草稿第三节第 11 条要改。** 那里写存下以后登记页这一句照原文有效 {{E cl_mainline_mtr_correction_20261225/CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261225_DRAFT01.md | 登记页这一句照原文有效}}。照上面三条，这一句要补三处才算得出来。第一节的“三个文件各一行”也请改：`check_records42.py` 动了八处，说明文字和检查各四处，逐处见对照记录 {{S first_read_s_donor/records/THREE_FILES_OLD_NEW_20261225.txt}}。登记页其余各条照旧有效；`staged_r11.py` 里 195 行以后的行号比先前几份交付里写的多 1。
6. 值守页禁挪清单加上新的程序文件夹 `/home/thsxw/mtr_womd_first_read_5/code`。值守页的 12 处更正和措辞更正，上一份交付第六节已经列过 {{E first_read_final/DELIVERY_FINAL_FORM_MTR_WOMD_20261224.md | ## 六、更正}}。
7. **草稿第五节第 2 条第（2）点可以改轻。** 那里写真账本上不能落盘、验收、合并，要这么走就得改程序 {{S cl_mainline_mtr_correction_20261225/CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261225_DRAFT01.md}}。其实不用改：正式入口认造数模式，演练目录写成根目录，给它真账本和自造的标签文件，就能从头走到合并验收。这样的一遍正在 241 上跑，最早今晚有结果。
8. **草稿第五节第 1 条的“三类”写宽一点。** 那里举了三种：两套拟合对不上、标注格式读不通、主结果算不出来。附表里走乙、丙的每一条都是同一处境，建议写成“场景文件已经扫完、主结果还没有封存时停下的，不论哪一条，也不论标注读没读完”。
9. **首读批示里加一句，管旁支。** 投影、12b、终点误差里有一项算不成，或第 12a 项因分母为零没有值，主结果照样封存、主表照样写出，但合并验收会拒，程序没有放行的词。建议写：“这种情形主表有效，缺的那一项另记，由我写一句收下。”
10. **三十帧不满。** 登记写的是筛窗，程序是停整颗。照现在的程序读，等于认定 5,858 窗每窗都满；建议更正件写明这一点和它的旁证。

## 六、放行件候选

- 新候选 `RELEASE_CANDIDATE_MTR_WOMD_20261225.json`，摘要 `a80f772e722b10e925a0d44d22be185fa46bca3e48afd363bc50449d4dcf6230` {{S first_read_s_donor/RELEASE_CANDIDATE_MTR_WOMD_20261225.json}}。更正件第一节“放行草稿”那一格填它：没有另出草稿，它就是从 12-24 的候选改来的。它代替 12-24 的那一份 {{S first_read_final/RELEASE_CANDIDATE_MTR_WOMD_20261224.json}}。
- 235 栏里改了 6 栏：三个文件的摘要、程序文件夹、解锁文件的路径和摘要（要等更正件签了再填）。
- 还空着 6 栏：起止时间、首读批示的路径和摘要、解锁文件的路径和摘要 {{S first_read_s_donor/OPEN_FIELDS_20261225.txt}}。有一栏空着，放行检查就不认它。
- 新放行件下免标签那一遍跑完，两套拟合和两份特征在三份回执里的最大差，我各报一次，照主线总表那份 S_donor 说明的第 5 条。

## 七、另外几句

- 模型响应表 MTR 这一格我接了，排在这份交付之后；等共用代码放到本机。{{S cl_mainline_response_table_20261225/NOTE_TO_COORDINATOR_MODEL_RESPONSE_TABLE_20261225.md}}
- 241 上只用 9、10、12、13、14、19、20、23 号核，没有碰 NDPNet 的核和目录，没有删任何东西。登记页、签字件、解锁文件、已交付的程序都没有动。
- 24 日问的 cgroup：我的进程归在自己的登录会话那一层（`session-521.scope`，上面是我这个用户的一层），三层都没有另设内存上限 {{E first_read_s_donor/records/site241/x07_look_b13_1.txt | session-521.scope | memory.max max}}。

## 附表：开标签以后会停的检查，逐条

读法：每条先写在哪一行和条件；“自设”是程序自己加的，登记页没有要求。“取决于”一栏：标签，指只有读了标签才知道；账本，指存下的预测、名单和输入。磁盘、内存、进程一类不在这张表里，在走查表里。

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

**一、扫标签和标注（每颗开标签后的第一段）**

|号|在哪一行；要的是什么|登记出处|停下以后|那时主结果|取决于|不碰标签能不能先查；结果|
|---|---|---|---|---|---|---|
|B-03|`labels41.py:274、277、284` {{E first_read_s_donor/code/labels41.py | need(np.array_equal(c[0].astype(np.float32), r['center']), '}}：自车第 20 帧的状态、各槽位对象过去 21 帧的有效位，要与模型吃进去的逐位相同；过去的位置和朝向相差不超过 1e-4|合同 {{E cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | Bind model, seed, window, SDC, raw20 pose and ordered physical action}}；自设|甲|没封存；依赖|两样|部分。真文件的内容没有看；同一段程序在自造的场景文件上走过。12-24 只读看过转换程序，没有发现会触发它的 {{E first_read_final/LOOKS_MTR_WOMD_20261224.md | 没有发现要改程序的事 ## 1}}|
|B-04|`labels41.py:275` {{E first_read_s_donor/code/labels41.py | need(ts.shape == (51,) and np.array_equal(ts[:21][seen[0]],}}：场景至少 51 个时刻；过去自车有效的各帧，时刻与模型吃进去的逐位相同|自设|甲|没封存；依赖|两样|同上|
|B-05|`labels41.py:145` {{E first_read_s_donor/code/labels41.py | need(len(a) >= STEPS, 'label_time')              # a shorter}}：场景里**每一条**轨迹都至少 81 帧，用不到的轨迹短了也拒|自设|甲|没封存；依赖|两样|部分。转换程序逐个物体核过，步数与场景一样长 {{E first_read_final/LOOKS_MTR_WOMD_20261224.md | 步数都和整个场景一样长}}，所以整个场景不到 81 步才会停；公开的格式是 91 步，没有从文件核|
|B-06|`labels41.py:269、285` {{E first_read_s_donor/code/labels41.py | need(scene['id'] == meta['scenario_id'] == sid and str(meta[}}：场景名、自车名与名册一致；未来三十帧的有效标志只能是 0 或 1|合同 {{E cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | Bind model, seed, window, SDC, raw20 pose and ordered physical action}}；自设|甲|没封存；依赖|两样|名字与绑定表的一半开标签前已核；其余同上|
|B-01|`labels41.py:286` {{E first_read_s_donor/code/labels41.py | need(future[:, 9].all() and np.isfinite(future[:, 0:2]).all(}}：自车未来三十帧全部有效，坐标是有限数|自设；量见合同（筛窗，不是停） {{E cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | later apply the registered 30-valid-frame rule}}；附录 W（人数是读后才定的量） {{E cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | the final eligible scene count is a later authorized output}}；解锁文件 {{E cl_mainline_mtr_first_read_20261224/SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md | “未来三十帧都有效”的回执}}|甲|没封存；依赖|标签|不能。旁证：真值不分颗；Wayformer 的程序对每一窗也要求三十帧全有效，它有一颗扫完就够，见第二节第 6 条|
|B-07|`labels41.py:78、80` {{E first_read_s_donor/code/labels41.py | raise ## 5}}：场景文件、标注文件解不开，缺栏，形状不合，都算拒绝|自设|场景：甲；标注：乙|没封存；场景依赖，标注**不依赖**|标签|部分。DenseTNT 首读读通过同一批场景文件 {{E first_read_final/LOOKS_MTR_WOMD_20261224.md | 读通过同一批文件}}；标注见 B-08|
|B-12|`ledger41.py:86` {{E first_read_s_donor/code/ledger41.py | need(sha(data) == pin, 'file_digest')}}：每个文件的摘要等于钉住的摘要|自设；量见解锁文件 {{E cl_mainline_mtr_first_read_20261224/SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md | 或有一窗对不上，程序只给 end}}|场景：甲；F、O 账本和标注：乙；C 账本：戊；合并时再读名单：庚|没封存；场景、F 依赖，标注、O **不依赖**。C 那一段已封存|两样|账本、名册能，三颗全部算过，一致。场景和标注文件都在，登记摘要以后没有变过 {{E first_read_final/LOOKS_MTR_WOMD_20261224.md | 登记摘要以后，内容和属性都没有变过}}；摘要本身等读的时候才核|
|B-02|`labels41.py:262` {{E first_read_s_donor/code/labels41.py | need(not first, first)}}：5,858 窗要一窗不拒；有一窗被上面各条拒了，扫完以后整颗停|自设；解锁文件 {{E cl_mainline_mtr_first_read_20261224/SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md | 或有一窗对不上，程序只给 end}}|甲|没封存；依赖|两样|不能，它只汇总上面各条|
|A-01|`seed41.py:77、79、81` {{E first_read_s_donor/code/seed41.py | need(i < len(src.ids) and sid == src.ids[i] and np.shape(val}}：标签源按名单次序交出每一窗，不多不少，三十帧有限|解锁文件 {{E cl_mainline_mtr_first_read_20261224/SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md | “未来三十帧都有效”的回执}}|甲|没封存；依赖|标签|构：标签源自己先查过同一条|
|G-07|`seed41.py:84` {{E first_read_s_donor/code/seed41.py | c.say(step='seed', seed=self.seed, state='labels scanned', *}}：扫完以后往日志里写“最大差”的整数，差不是有限数就出错|自设|乙；回一次 `stage` 就过去|没封存；**不依赖**|场景文件里过去那一段|构：有一窗不是有限数，扫描已先拒|

**二、读标注（主结果用不着，却排在它前面）**

|号|在哪一行；要的是什么|登记出处|停下以后|那时主结果|取决于|不碰标签能不能先查；结果|
|---|---|---|---|---|---|---|
|B-08|`labels41.py:167、169、299` {{E first_read_s_donor/code/labels41.py | need(i + 12 <= len(data), 'annotation_record')}}：标注文件要能一条条拆开，没有残尾，每条带场景名|自设；解锁文件 {{E cl_mainline_mtr_first_read_20261224/SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md | 匀速对照取最近一对相邻有效帧；没有标注的窗不出标签行}}|乙|没封存；**不依赖**|标签|部分。文件摘要由放行件钉住，与 Wayformer 首读用的是同一份；内容只能开了才知道|
|A-02 G-08|`seed41.py:99、100、102` {{E first_read_s_donor/code/seed41.py | need(set(found) <= set(ids) and all(isinstance(a['selected']}}：标注交回的只能是名单里的窗，选中的对象是文字编号|自设|乙|没封存；**不依赖**|标签|构：同一个程序交出时已转成这个样子。造|
|C-09|`fit29/main.py:44` {{E first_read_s_donor/code/fit29/main.py | need(m.has_annotation is (m.selected_ids is not None))}}：一窗有没有标注，标签源说的与手里拿到的一致|自设|乙|没封存；**不依赖**|标签|构：两个量由同一个字典造出。真、造|

**三、读 F 账本、名册和历史（读 C 账本时同一批检查也会停，那时走戊，主结果已封存）**

|号|在哪一行；要的是什么|登记出处|停下以后|那时主结果|取决于|不碰标签能不能先查；结果|
|---|---|---|---|---|---|---|
|B-15 B-16|`ledger41.py:39、41、43` {{E first_read_s_donor/code/ledger41.py | raise ## 1}}，`downstream.py:12、54、58、62、66、70` {{E first_read_s_donor/code/downstream.py | raise Reject(reason)}}：分片解得开；是这一窗、这一颗、这个检查点、这种打包方式的那一片|自设；量见合同 {{E cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | Bind model, seed, window, SDC, raw20 pose and ordered physical action}}|乙|没封存；F 依赖，O **不依赖**|账本|能。三颗 F、C、O、O_CERT 全部走过，没停|
|B-17|`downstream.py:24、34、35、41` {{E first_read_s_donor/code/downstream.py | need(len(slots)==32 and nv>=1 and slots[0]==meta['target_id'}}：动作单和换完后的对象名单，按槽位和候选的次序一条不差；对象不重名|合同 {{E cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | use the accepted K31 roster and ruled outside ties}}|乙|没封存；依赖|账本|同上|
|B-18|`downstream.py:43、45、48` {{E first_read_s_donor/code/downstream.py | need(p.shape==(n,64) and q.shape==(n,64,30,2) and r.shape==(}}：64 条预测有限，概率和为 1，留下的六条编号不重、与存的轨迹逐位相同|自设；量见附录 W {{E cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | full-64 probability Top-1 uses the signed lowest-raw-ID tie rule}}|乙|没封存；依赖|账本|同上。六条里有两条轨迹相同不拒，只要编号不同|
|B-19|`downstream.py:51` {{E first_read_s_donor/code/downstream.py | need(x['top1'].dtype=='int16' and np.array_equal(x['top1'],p}}：存下的最高概率那一条，是 64 条里概率最大的第一条|附录 W {{E cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | full-64 probability Top-1 uses the signed lowest-raw-ID tie rule}}|乙|没封存；依赖|账本|同上。概率并列取编号最小，与登记一致|
|B-26 E-10|`paired_feed.py:35、36、42` {{E first_read_s_donor/code/primary_local/paired_feed.py | require(n < self.binding.counts[0] and len(m.physical) == na}}，`staged_r11.py:129` {{E first_read_s_donor/code/staged_r11.py | need(not self.sealed and (self.n,self.actions,self.orders)==}}：窗数、动作数、顺序条数正好等于放行件里的数；顺序对照出自同一个检查点|自设|乙|没封存；窗数和动作数依赖，顺序对照那两样**不依赖**|账本|同上|
|C-23 E-11|`fit29/main.py:42、43、46、49` {{E first_read_s_donor/code/fit29/main.py | need(m.sid==ordered[i] and m.superset_index==superset[i])}}，`staged_r11.py:414` {{E first_read_s_donor/code/staged_r11.py | need(i<n and (m.sid,m.superset_index)==(ids[i],origin[i])) ## 1}}：第几窗就是名单的第几窗；自车位置、替换个数、总窗数对得上|自设|乙|没封存；依赖|账本|真、造|
|C-24 C-25|`fit29/native.py:31、33、34、40、49、51、52、53、55、56、58` {{E first_read_s_donor/code/fit29/native.py | need(len(slots)==32 and slots[0] is not None)}}：拟合前把账本各项再核一遍；32 个位置自车在前、连续、编号不重|附录 W {{E cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | full-64 probability Top-1 uses the signed lowest-raw-ID tie rule}}；自设|乙|没封存；依赖|账本|真、造|
|C-26|`fit29/features.py:32` {{E first_read_s_donor/code/fit29/features.py | valid = features_v1.valid_frames(masks[0])}}，`fit29/features_v1.py:89、108、195、200、202` {{E first_read_s_donor/code/fit29/features_v1.py | raise FeatureError('object without a valid history frame')}}，`fit29/native.py:78` {{E first_read_s_donor/code/fit29/native.py | feature=finite(np.r_[ctx if L else np.zeros(18),common[2:],s}}：有外侧对象的窗，31 个在内对象各至少一帧有效历史；36 个特征都有限|自设|乙|没封存；依赖|账本|真、造|
|C-27 E-05|`fit29/native.py:82` {{E first_read_s_donor/code/fit29/native.py | cv_mm=None if cv is None else 1000*np.linalg.norm(finite(cv,}}，`staged_r11.py:68` {{E first_read_s_donor/code/staged_r11.py | return 1000*np.linalg.norm(finite(x,(30,2))-y,axis=1).mean()}}：匀速对照的轨迹有限；没有就记空，不停|自设；量见附录 W {{E cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | inherited 95% upper bound strictly below zero required for usability}}|乙|没封存；依赖（可用性检查用它）|账本|真、造。`staged_r11.py:68` 在 C 段也用，那里只停 C|
|E-12 E-09 C-28 C-29|`staged_r11.py:122、416` {{E first_read_s_donor/code/staged_r11.py | need(np.isfinite(v).all())}}，`fit29/native.py:9、12、62、89、123` {{E first_read_s_donor/code/fit29/native.py | if not flag: raise ValueError("incompatible native record")}}，`fit29/three_r3.py:14、36、37、41` {{E first_read_s_donor/code/fit29/three_r3.py | raise ValueError("inconsistent private reader binding")}}，`fit29/cl298_core.py:164` {{E first_read_s_donor/code/fit29/cl298_core.py | raise ValueError('error / S0 arrays')}}，`fit29/independent.py:10、13、31、86、96、110` {{E first_read_s_donor/code/fit29/independent.py | if not x:raise ValueError('incomplete or inconsistent indepe}}：真值、误差、逐动作收益、平均收益都有限|自设|乙|没封存；依赖|两样|构：预测和真值都先查过有限。真、造|

**四、读顺序对照，做第 1 至 8 项存档（主结果用不着，却在它封存以前；读 C 的顺序对照时走戊）**

|号|在哪一行；要的是什么|登记出处|停下以后|那时主结果|取决于|不碰标签能不能先查；结果|
|---|---|---|---|---|---|---|
|B-20 B-23|`ledger41.py:122、123` {{E first_read_s_donor/code/ledger41.py | need(side['packing'] == role and side['window_id'] == row['w}}，`order_view.py:12、20、23、24、25、26、27、29、30、31、32、33、34、35、36` {{E first_read_s_donor/code/primary_local/order_view.py | raise ValueError("order window mismatch")}}：顺序对照的分片与同一窗的 F 配对，每个邻居正好一条|自设；量见附录 W {{E cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | WOMD order comparison:** incorporate}}|乙|没封存；**不依赖**|账本|能。三颗的 O、O_CERT 全部走过，没停|
|B-24 B-25|`order_view.py:38、39、40、41、44` {{E first_read_s_donor/code/primary_local/order_view.py | require(prob.shape == (n, 64) and traj.shape == (n, 64, 30,}}：顺序对照的预测有限，概率和为 1，最高概率取第一条|自设；量见附录 W {{E cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | WOMD order comparison:** incorporate}}|乙|没封存；**不依赖**|账本|同上|
|C-07 E-08|`fit29/native.py:83` {{E first_read_s_donor/code/fit29/native.py | order=finite(orders,(m,30,2))}}，`staged_r11.py:117` {{E first_read_s_donor/code/staged_r11.py | o=1000*np.linalg.norm(finite(order,(n,30,2))-y,axis=2).mean(}}：每个邻居有一条三十帧有限的顺序对照|自设；量见附录 W {{E cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | WOMD order comparison:** incorporate}}|乙|没封存；**不依赖**|账本|真、造|
|C-08|`fit29/items18_k31.py:70` {{E first_read_s_donor/code/fit29/items18_k31.py | raise Stop('boundary_identity', 'boundary swap not unique')}}：边界替换在菜单里正好对应一个动作|自设；量见附录 W {{E cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | Carry input/identity checks, native-versus-constant-velocity usability}}|乙|没封存；**不依赖**|账本|真、造。几个外侧对象等距时取账本里最前的一个，不影响停不停|
|C-02|`fit29/statistics_core.py:54` {{E first_read_s_donor/code/fit29/statistics_core.py | if clamp:assert abs(vals[2]-float(np.maximum(maxima,0).mean(}}：外侧对象满 32 个的窗，“随机抽 32 个的最好收益”两种写法相差不超过 1e-9 毫米（裸 `assert`）|自设|乙|没封存；**不依赖**|标签|构：两边是同一串随机数、同一百次平均。真、造|
|G-05 G-06|`fit29/items18_k31.py:60、62、80、108、109、110、132、147` {{E first_read_s_donor/code/fit29/items18_k31.py | if not ctx[ob - 1]['current_valid']:}}：名册缺栏、菜单长度不合，存档这一步会出错|自设|乙|没封存；**不依赖**|账本|能。名册的栏目和取值开标签前逐窗查过；标注那几行只在有标注的窗才走到，读的是同一份名册。造|

**五、拟合和两套比对（F_product 封存以前）**

|号|在哪一行；要的是什么|登记出处|停下以后|那时主结果|取决于|不碰标签能不能先查；结果|
|---|---|---|---|---|---|---|
|C-21|`fit29/native.py:128、130` {{E first_read_s_donor/code/fit29/native.py | need(n==len(set(keys))==len(set(r.lex for r in rows)))}}，`fit29/independent.py:23、25` {{E first_read_s_donor/code/fit29/independent.py | check(n==len(set(keys)) and n>4)}}：场景不重复，五折都有窗，抽样表大小对得上|附录 W {{E cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | empty P10 and P3 is failure, not zero correction}}|乙|没封存；依赖|账本|真、造|
|C-22|`fit29/independent.py:147、152、271` {{E first_read_s_donor/code/fit29/independent.py | check(rows.shape==(20000,n))}}，`fit29/items18_k31.py:174` {{E first_read_s_donor/code/fit29/items18_k31.py | raise ValueError('frozen reducer needs the (2000, n) prefix'}}：两万次场景重抽正好是登记的随机流|合同 {{E cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | PCG64 seed 20261115}}|乙|没封存；依赖|账本|真、造|
|C-19 G-04|`fit29/analysis_core.py:64` {{E first_read_s_donor/code/fit29/analysis_core.py | raise ValueError(f"C-eval NaN for exclus}}，`fit29/independent.py:37、41、42` {{E first_read_s_donor/code/fit29/independent.py | check(keep.any())}}：每种折外组合下，每窗都查得到 C-eval 校正；十分位层空了用三档，两层都空就停|附录 W {{E cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | empty P10 and P3 is failure, not zero correction}}|乙|没封存；依赖|账本|真、造|
|C-17|`fit29/independent.py:27、28、30、80、220、222、225、228、231、233、235、236、237、244、245、260、263、265、267` {{E first_read_s_donor/code/fit29/independent.py | check(x.ndim==2 and x.shape[0]==n and x.shape[1] in (29,36)}}：第二套把 F 账本再打开一遍，次序、菜单、最高概率路径、速度与第一遍一致|自设|乙|没封存；依赖|账本|真、造|
|B-21|`ledger41.py:283、285、289、304` {{E first_read_s_donor/code/ledger41.py | need(a.shape[:2] == mask.shape and mask.shape == (32, 21) an}}：第二套特征算得出来，18 个数都有限|自设|乙|没封存；依赖|账本|真、造|
|C-16|`fit29/independent.py:268` {{E first_read_s_donor/code/fit29/independent.py | check(np.max(abs(r.X-x))<=tol_feature and np.array_equal(y,r}}：两套特征相差不超过 1e-10，用的真值逐位相同|解锁文件 {{E cl_mainline_mtr_first_read_20261224/SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md | 第二格 1e-10 管特征}}|乙|没封存；依赖|账本|真（三颗最大差 2.8e-14）、造|
|G-01|`fit29/cl259_core.py:94` {{E first_read_s_donor/code/fit29/cl259_core.py | v = np.linalg.svd(rows.reshape(len(rows), 60), full_matrices}}，`fit29/independent.py:60` {{E first_read_s_donor/code/fit29/independent.py | axis=np.linalg.svd(rt.reshape(len(rt),60),full_matrices=Fals}}：求残差主方向的奇异值分解不收敛，两套各一处|自设|乙|没封存；依赖|标签|构：输入有限、不空，实际不会遇到。真、造|
|G-02|`fit29/cl244_core.py:73` {{E first_read_s_donor/code/fit29/cl244_core.py | self.beta = np.linalg.solve(A, Xs.T @ (Y - self.ybar))}}，`fit29/independent.py:56` {{E first_read_s_donor/code/fit29/independent.py | hats={a:(center+z[where]@np.linalg.solve(L+a*np.eye(len(L)),}}：岭回归的方程解不出，两套各一处|自设|乙|没封存；依赖|账本|构：矩阵加了至少 0.1 的对角项，正定；矩阵只由特征定。真、造|
|**C-12**|`fit29/independent.py:203、206、209、211` {{E first_read_s_donor/code/fit29/independent.py | check(np.array_equal(observed.acted[key],reference['acted'][}}：**两套拟合的出手标志、选中的参数和门槛格、S 选中的替换，逐位相同**|解锁文件 {{E cl_mainline_mtr_first_read_20261224/SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md | 两套拟合之间是逐位比的，不走容差}}|乙|没封存；依赖|标签|**不能排除**，见第二节第 5 条。真、造都没有不等|
|C-13|`fit29/independent.py:201、210、216` {{E first_read_s_donor/code/fit29/independent.py | check(math.isfinite(eps) and eps>=0)}}：两套的门槛、逐窗 C、W4、W1、W2，相差不超过 1e-7|解锁文件 {{E cl_mainline_mtr_first_read_20261224/SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md | 第一格对每个量按它存的单位生效}}；解锁文件 {{E cl_mainline_mtr_first_read_20261224/SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md | 超了容差，那一颗的读取多半就丢了}}|乙|没封存；依赖|标签|部分。真（三颗最大差 1.5e-11）、造|
|D-03|`fit29/dual.py:31` {{E first_read_s_donor/code/fit29/dual.py | same(main,independent,eps)}}：两套的八列逐窗相差不超过 1e-7，其中三列比的是两项之和或差|解锁文件 {{E cl_mainline_mtr_first_read_20261224/SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md | 超了容差，那一颗的读取多半就丢了}}|乙|没封存；依赖|标签|同上|
|C-15 D-02|`fit29/main.py:54` {{E first_read_s_donor/code/fit29/main.py | need(np.allclose(b,c,rtol=0.,atol=tolerances[0]))}}，`fit29/dual.py:16、26` {{E first_read_s_donor/code/fit29/dual.py | need(math.isfinite(eps) and eps>=0 and x.shape==y.shape and}}：八列之间的加减关系逐窗成立，相差不超过 1e-7|自设；量见合同 {{E cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | W1=W4+W2 for paired point estimates}}|乙|没封存；依赖|标签|构：同一批数相减，只有末位差。真、造|
|D-01|`fit29/dual.py:10、13、22、23、29` {{E first_read_s_donor/code/fit29/dual.py | if not yes: raise ValueError('paired decomposition mismatch'}}：八列用到的向量窗数齐、都有限|自设|乙|没封存；依赖|标签|构：前面查过。真、造|
|E-14|`staged_r11.py:434` {{E first_read_s_donor/code/staged_r11.py | need('F' in receipts and np.array_equal(np.asarray(fbase)[:,}}：日志里 S0 的误差与另一处单算的逐位相同|自设|乙|没封存；依赖|标签|构：同一串运算。真、造|
|E-13|`staged_r11.py:433` {{E first_read_s_donor/code/staged_r11.py | raise ## 1}}：这一整段里任何一处出错，原样往上抛（出口，自己不是规则）|自设|乙|没封存；依赖|两样|见各条|

**六、同一段里主结果用不着的**

|号|在哪一行；要的是什么|登记出处|停下以后|那时主结果|取决于|不碰标签能不能先查；结果|
|---|---|---|---|---|---|---|
|**C-01**|`fit29/independent.py:175、177、277` {{E first_read_s_donor/code/fit29/independent.py | check(count==len(j0)==len(speed)==len(set(lexical))==len(lex}}：**第 12a 项的供体，第二套按真误差排名重抽，每窗每次都要一样**|自设；量见附录 W {{E cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | Carry donor/sign/rotation placebo constructions}}|乙|没封存；**不依赖**|标签|构：两套的误差是同一串运算，并列都按编号排。真、造|
|**D-16**|`fit29/joint.py:16` {{E first_read_s_donor/code/fit29/joint.py | n=len(b);need(len(a)==n and np.isfinite(b).all() and not np.}}：**第 12a 项的分母每窗有限，分子不是无穷**|自设；量见附录 W {{E cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | Carry donor/sign/rotation placebo constructions}}|丙|没封存；**不依赖**|标签|构：分母是不为负的最大收益，供体只取误差大于零的。真、造|
|C-06|`fit29/independent.py:286` {{E first_read_s_donor/code/fit29/independent.py | check(ans==result.donor[i])}}：S_donor 的供体窗，第二套按速度重找，要一样|自设；量见附录 W {{E cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | Carry N6/S(F0), CG/C, N1–N5, S_donor, M1/M2/N6-1se}}|乙|没封存；**不依赖**|账本|真、造。速度相同按编号排，两套一致|
|C-03|`fit29/native.py:142` {{E first_read_s_donor/code/fit29/native.py | raise ValueError("N4 basis outside offered set: hold affecte}}：每个可换的窗，S0 最高概率那条要在它自己的六条里，否则 N4 没有基底|自设；量见附录 W {{E cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | Carry N6/S(F0), CG/C, N1–N5, S_donor, M1/M2/N6-1se}}|乙|没封存；**不依赖**|账本|能。开标签前的那一遍已先问同一条，会在那里停。真|
|G-03|`fit29/cl259_core.py:39、50` {{E first_read_s_donor/code/fit29/cl259_core.py | coef = np.linalg.lstsq(T_BASIS, rhs, rcond=None)[0]}}，`fit29/cl172_analysis.py:55` {{E first_read_s_donor/code/fit29/cl172_analysis.py | coef = np.linalg.lstsq(X, y, rcond=None)[0]}}：N3、N4 和可加性检验的最小二乘不收敛|自设；量见附录 W {{E cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | Carry N6/S(F0), CG/C, N1–N5, S_donor, M1/M2/N6-1se}}|乙|没封存；**不依赖**|账本|构：要分解的矩阵不含标签，真账本上同样的分解都做过。真、造|
|C-04|`fit29/cl298_core.py:394` {{E first_read_s_donor/code/fit29/cl298_core.py | raise N6SEStop('N6-1se: outer fold %d has D = %d units (< 2)}}：N6-1se 算标准误，折外至少两个场景|自设；量见合同（写了少于两个就停，没写停到哪一层） {{E cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | n<2 stops}}|乙|没封存；**不依赖**|账本|能，每折的折外有四千多窗。真、造|
|C-14|`fit29/independent.py:256` {{E first_read_s_donor/code/fit29/independent.py | check(np.all(abs(number(observed,(len(v),))-est)<=eps))}}：W3 两种写法逐窗相差不超过 1e-7 毫米|解锁文件 {{E cl_mainline_mtr_first_read_20261224/SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md | 第一格对每个量按它存的单位生效}}；附录 W {{E cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | A required training bin with fewer than five records or nonfinite values}}|乙|没封存；只有 W3 和 B_minus_W3 两列靠它|标签|构：表已定，没有拟合。真、造|
|C-20|`fit29/analysis_core.py:34` {{E first_read_s_donor/code/fit29/analysis_core.py | raise ValueError("Invalid external correction table")}}，`fit29/independent.py:249、250、251` {{E first_read_s_donor/code/fit29/independent.py | cut=number(z[0],(9,));med=number(z[1],(10,30,2))}}：训练侧校正表要有九个递增的切点、十层，都有限|附录 W {{E cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | A required training bin with fewer than five records or nonfinite values}}|乙|没封存；只有 W3 和 B_minus_W3 两列靠它|账本|能，表不含评测标签。真、造|
|D-19 D-20 D-21|`fit29/executed29.py:74、80、83、85、90、103、105、106、108、112、117、121、195` {{E first_read_s_donor/code/fit29/executed29.py | need(a == act, 'flag and action disagree')}}：出手窗份额的标志、个数、加减关系要吻合|自设|壬|没封存；不依赖|标签|构。真、造|

**七、F_product 封存以后，同一颗的其余记录**

|号|在哪一行；要的是什么|登记出处|停下以后|那时主结果|取决于|不碰标签能不能先查；结果|
|---|---|---|---|---|---|---|
|E-15|`staged_r11.py:206、207` {{E first_read_s_donor/code/staged_r11.py | F0']))}}：各臂的出手标志齐；没有替换的窗不出手|自设|丁的前一半：两次 `accept` 就交接，合并验收不看它，不拒|已封存；不依赖|两样|构。真、造|
|E-16|`decision42.py:36、37` {{E first_read_s_donor/code/decision42.py | need(x['ch']['tau'] == six['tau'] and np.array_equal(where,}}：抄给 F_decision 的投影，取绝对值要逐位等于 N6 比门槛的那个数|自设|不停。只缺 `F_decision` 这一件，验收记一句|没封存；不依赖|两样|构：两边取自同一份缓存。造|
|E-37 E-38 E-40 E-41|`projection39.py:57、85、133、134、196` {{E first_read_s_donor/code/projection39.py | raise ValueError(why)}}：投影：动作次序、供体个数（0 或 20）、各量有限|自设；量见投影规格 {{E first_read_s_donor/code/projection_sign/governing/projection_sign/IMPLEMENTATION_SPEC_v1.md | 128 × float64}}；登记页（写明不停别的量） {{E cl1335_mtr_womd_s7_registration/REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | A failure of this computation does not stop the host's registered endpoints}}|丁|没封存或已封存；不依赖|两样|构。真、造|
|**E-42**|`projection39.py:147` {{E first_read_s_donor/code/projection39.py | raise ArithmeticError('remainder bound failure')}}：**投影：每个删除都有 g−B ≤ D ≤ g，只许差舍入**|登记页 {{E cl1335_mtr_womd_s7_registration/REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | g − B ≤ D ≤ g}}；投影规格 {{E first_read_s_donor/code/projection_sign/governing/projection_sign/IMPLEMENTATION_SPEC_v1.md | 128 × float64}}|丁|已封存；不依赖|标签|构：对任何真值都成立，只看舍入。真、造|
|**E-43**|`projection39.py:149` {{E first_read_s_donor/code/projection39.py | raise ArithmeticError('gain-side 1 mm check failed')}}：**投影：误差降低超过 1 毫米的删除，g 必须大于 0**|投影规格 {{E first_read_s_donor/code/projection_sign/governing/projection_sign/IMPLEMENTATION_SPEC_v1.md | 都必须严格满足}}|丁|已封存；不依赖|标签|构：上一条成立它就成立，而且上一条先查|
|E-46|`profile39.py:34` {{E first_read_s_donor/code/profile39.py | need(np.isfinite(x).all(), 'non-finite coordinate')}}：12b：两种预测在 1、2、3 秒的纵向误差有限|自设；量见附录 W {{E cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | Item 12b: full-distribution longitudinal bias}}|丁|没封存；不依赖|两样|构。真、造|
|E-49 E-50 E-52|`endpoint40.py:47、58、76` {{E first_read_s_donor/code/endpoint40.py | need(kind[0] == 0 and len(kind) == len(end) and np.isfinite(}}，`endpoints.py:19` {{E first_read_s_donor/code/projection_sign/womdr/endpoints.py | raise Stop('fde_support', 'endpoint observations differ from}}：终点误差：第一行是 S0，都有限；S 出了手，号就在替换之内|自设；量见登记页 {{E cl1335_mtr_womd_s7_registration/REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | with the S(F0) already selected on ADE}}；登记页（写明不改别的产物） {{E cl1335_mtr_womd_s7_registration/REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | A failure of this computation changes no other product}}|丁|没封存或已封存；不依赖|两样|构。真、造|
|E-19|`staged_r11.py:287、290、293` {{E first_read_s_donor/code/staged_r11.py | need((m.sid,m.superset_index)==(h.ids[i],h.origin[i]))}}：补算一项旁支时重读 F 账本，每窗要与第一遍逐位相同|自设|丁|已封存；若 F_product 也还没写成，它会一起被挡|账本|能，读的是同一份账本。这几行从没有走到过|

**八、C 账本那一段**

|号|在哪一行；要的是什么|登记出处|停下以后|那时主结果|取决于|不碰标签能不能先查；结果|
|---|---|---|---|---|---|---|
|E-25 E-27|`staged_r11.py:75、454、461、463、465、474` {{E first_read_s_donor/code/staged_r11.py | need((act and 0<=k<len(swaps)) or (not act and k==-1))}}：C 账本逐窗与 F 同窗、同菜单；S 选的号在 C 的菜单里|自设|戊|已封存；不依赖|账本|真、造|
|E-26 E-28 E-29|`staged_r11.py:77、78、457、475、476、477` {{E first_read_s_donor/code/staged_r11.py | c=finite(z.fit.calibration[i],(30,2))}}：C 上用到的速度、修正、误差都有限|自设|戊|已封存；不依赖|两样|构。真、造|

**九、这一颗的验收（check_records42.py，记录都已封存）**

|号|在哪一行；要的是什么|登记出处|停下以后|那时主结果|取决于|不碰标签能不能先查；结果|
|---|---|---|---|---|---|---|
|F-07 F-20|`check_records42.py:211、385` {{E first_read_s_donor/code/check_records42.py | bad.append(name + ': a window twice')}}：同一窗不出现两次；12b 各层的窗数加起来等于全部窗|自设|己|已封存；不依赖|账本|能，分层只看历史。造|
|F-12|`check_records42.py:296、330` {{E first_read_s_donor/code/check_records42.py | bad.append(who + 'the windows behind the losses, actions or}}：1 毫米以上的删除个数，投影记录与 F 日志数出来的一样|自设|己|已封存；不依赖|标签|两处的平均误差末位可差。造的 60 万个收益里没有数错边的；专门造在纸上正好 1 毫米的 2 万个里，2,438 个只被一边计数。造|
|F-13|`check_records42.py:306、307` {{E first_read_s_donor/code/check_records42.py | elif not (number(v) or (isinstance(v, list) and len(v) == 3}}：投影里没盖住的格子是有限数|自设|己|已封存；不依赖|标签|构。造|
|F-15|`check_records42.py:326` {{E first_read_s_donor/code/check_records42.py | bad.append(who + k + ' and its replicates do not belong toge ## 1}}：L、K、p 离一千次重抽的均值不超过一个标准差|自设|己|已封存；不依赖|标签|统计上的粗界，不是登记的规则。造的重尾数据最多到 0.82 个；造|
|F-25|`check_records42.py:425` {{E first_read_s_donor/code/check_records42.py | bad.append(who + k + ' and its replicates do not belong toge ## 2}}：终点各项的重抽均值离点值不超过 0.2 个标准误，标准差在 0.8 到 1.2 倍之间|自设|己|已封存；不依赖|标签|同上。造的数据最多 0.087；0.94 到 1.07 倍；造|
|**F-27**|`check_records42.py:443` {{E first_read_s_donor/code/check_records42.py | bad.append(who + 'item 12a')}}：**第 12a 项的六个比值，用到的窗多于四个就必须有值**|自设；量见合同（写明记空，不是停） {{E cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | zero denominator NA}}|己；合并时再到辛（F-56）|已封存；不依赖|标签|**会误拒**：真收益的均值正好为 0 时程序不给值。25 窗的一种造数真值上遇到；要 5,858 窗每窗最大收益都正好是 0 才会发生|
|F-28|`check_records42.py:472` {{E first_read_s_donor/code/check_records42.py | bad += [who + str(x[1]) for x in absent if x[0] == seed]}}：全表 79 个名字都在；其中 19 个共用项，窗数多于四的，各数有限|自设|己|已封存；不依赖|两样|构：只有某一类窗一个都没有才缺名字。造|
|F-39 F-40|`check_records42.py:567、572` {{E first_read_s_donor/code/check_records42.py | bad.append(who + 'a predicted residual without a length')}}：有可换对象的窗，预测残差长度大于 0，N6 的投影不正好是 0|自设|己|已封存；不依赖|标签|真值是连续量，实际不会正好是 0。造|
|F-45|`check_records42.py:650` {{E first_read_s_donor/code/check_records42.py | bad += wrong}}：每一处的写法、种类、长度是 SHAPES42.txt 认得的；存成“失败”的分析也在这里拒|自设|己|已封存；不依赖|标签|部分。随标签变的几种写法都在表里，是读代码核的。造|

**十、合并，主表写出以前**

|号|在哪一行；要的是什么|登记出处|停下以后|那时主结果|取决于|不碰标签能不能先查；结果|
|---|---|---|---|---|---|---|
|B-28|`ledger41.py:154、156、158、159、165、166、167、170` {{E first_read_s_donor/code/ledger41.py | need(len(by) == len(stage) and [r['superset_index'] for r in}}：三份清单同一批窗、同一次序，总数等于登记的数|自设；量见登记页 {{E cl1335_mtr_womd_s7_registration/REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | One ordered roster is required}}|庚|主表没写；依赖|账本|能，每颗开标签前都读过。造|
|B-29|`ledger41.py:109、111、113、172、175` {{E first_read_s_donor/code/ledger41.py | need(len(by) == len(items) == row['N'] == len(ids) + len(out}}：名册里对象的类型、有效帧数、距离填得合规|自设|庚|主表没写；**不依赖**|账本|同上|
|D-07 D-08|`fit29/joint.py:8、37` {{E first_read_s_donor/code/fit29/joint.py | need(x.shape==(M.shape[1],) and np.isfinite(x).all())}}：各颗的误差和各列的窗数齐、都有限|附录 W {{E cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | Define Delta_MTR_W = 0.01 times}}|庚|主表没写；依赖|标签|构：每颗封存前查过。造|
|D-09|`fit29/joint.py:12` {{E first_read_s_donor/code/fit29/joint.py | need(all(map(isfinite,(g,l,u,d))) and u>=l and d>0)}}：定 A 到 E 时，点值、上下界、Delta 有限，Delta 大于 0|附录 W {{E cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | Define Delta_MTR_W = 0.01 times}}|庚|主表没写；依赖|标签|构。造|
|E-32|`staged_r11.py:517` {{E first_read_s_donor/code/staged_r11.py | need(report['passers']==ok and report['Delta']==d and report}}：两处算的过门槛种子、Delta、m 逐位相同|自设|庚|主表没写；依赖|标签|构：同一串运算。造|
|D-05|`fit29/dual.py:72、73` {{E first_read_s_donor/code/fit29/dual.py | arr=vector(r,3)}}：八列的点值和上下界，用第二套拟合、另一种写法重算，相差不超过 1e-7|自设|庚|主表没写；依赖|标签|构：逐窗已查过不超过 1e-7。造|
|**D-11 D-12 D-15**|`fit29/gain20.py:17、20、24、40、50` {{E first_read_s_donor/code/fit29/gain20.py | raise Conflict("original identity, support or score conflict}}，`fit29/fitted24.py:34` {{E first_read_s_donor/code/fit29/fitted24.py | g.same(d,fsum(points.values())/len(passed),max(products[s].d}}，`fit29/tables21.py:26` {{E first_read_s_donor/code/fit29/tables21.py | require(all(v>=0 for v in clean[str(s)].values()))}}：**补充表的四个非负总量：逐窗 W1 减 W4 等于 W2，各均值等于主表的点值，四个量不为负**|自设|庚|主表没写；**不依赖**|标签|构：都是同一批数的加减关系，只有末位差。造|
|E-33 E-34|`staged_r11.py:555、556` {{E first_read_s_donor/code/staged_r11.py | need(not result.frozen_C and tuple(result.internal['passers'}}：C 对 F 比较开头两条：过门槛的种子、抽样表与前面的一致|自设|庚|主表没写；**不依赖**|标签（抽样表：账本）|构：几行以前刚用同样的办法查过。造|
|D-22|`fit29/executed29.py:132、133、134、137、138、140、142、143` {{E first_read_s_donor/code/fit29/executed29.py | tol = max(number(eps), 1e-9) ## 2}}：各颗的 D_A、T_off 与主表点值、补充表总量相容|自设|程序接住，主表照写；合并验收拒，走辛|主表没写；**接住了**，不依赖|标签|构。造|
|E-36|`staged_r11.py:566` {{E first_read_s_donor/code/staged_r11.py | need(np.allclose(c['W1'],c['W4']+c['W2'],rtol=0,atol=p.produ}}：C 上 W1 等于 W4 加 W2，相差不超过 1e-7|自设；量见合同 {{E cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | W1=W4+W2 for paired point estimates}}|程序接住，主表照写；合并验收拒，走辛|主表没写；**接住了**，不依赖|标签|构。造|

**十一、合并，主表写出以后**

|号|在哪一行；要的是什么|登记出处|停下以后|那时主结果|取决于|不碰标签能不能先查；结果|
|---|---|---|---|---|---|---|
|D-30|`paper23.py:14、16、43、45、52` {{E first_read_s_donor/code/paper23.py | if not ok:raise ValueError('aggregate mismatch')}}，`paper24.py:21、28` {{E first_read_s_donor/code/paper24.py | p.require(min(hs,hn,x,y)>=0 and all(isfinite(v) for v in (hs}}：补充表各列的加减关系成立到 1e-9 毫米，该非负的不为负|自设|辛（补充表整张没有）|主表已写；不依赖|标签|构：收益到 100 米量级也不停。造|
|D-32|`paper29.py:31、32、33、38、40、45、47、50、63、76` {{E first_read_s_donor/code/paper29.py | p.require(type(acted) is int and type(windows) is int and 0}}：附加列与原有各列相容，相差不超过 1e-6 毫米|自设|辛（附加列空着）|主表已写；不依赖|标签|构。造|
|F-54 F-57|`check_extra42.py:102、149、246、269` {{E first_read_s_donor/code/check_extra42.py | bad += ['%s: not bound' % N[k] for k in ('primary', 'supplem}}：四份私有件要写成；有一颗过了，主表、补充表也要写成，补充表不许有没说明的空格|自设|状态 0、5：辛。状态 4、6 是主表没写成：同庚|看状态号；不依赖|标签|造|
|**F-56**|`check_extra42.py:138` {{E first_read_s_donor/code/check_extra42.py | bad += ['item 12a, %s of %s: %d windows and no value' % (k,}}：**合并统计件里 12a 的每个比值，用到的窗多于四个就必须有值**|自设；量见合同（写明记空，不是停） {{E cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | zero denominator NA}}|辛|主表已写；不依赖|标签|**会误拒**，与 F-27 同一个原因，这里没有 `accept`|
|F-59|`check_extra42.py:177、179、181` {{E first_read_s_donor/code/check_extra42.py | bad.append('C of %s: its journal is sealed, but it was not r}}：C 的日志封了的颗，C 的产品要收到，并有 C 对 F 的表|自设|辛|主表已写；不依赖|两样|造|
|F-60|`check_extra42.py:194、195` {{E first_read_s_donor/code/check_extra42.py | bad.append('projection, joint step' + (': %s %s' % (f['stage}}：投影：合并一级和每个过了的颗都要算成|自设；量见登记页（写明不停别的量） {{E cl1335_mtr_womd_s7_registration/REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | A failure of this computation does not stop the host's registered endpoints}}|辛|主表已写；不依赖|标签|见 E-42、E-43|
|F-61|`check_extra42.py:212` {{E first_read_s_donor/code/check_extra42.py | bad.append('item 12b, arm %s, %s: %s' % (arm, s, x['failure'}}：12b：每颗都要算成|自设|辛|主表已写；不依赖|标签|见 E-46|
|F-62|`check_extra42.py:219、220` {{E first_read_s_donor/code/check_extra42.py | bad.append('endpoint aggregates, joint step: %s %s' % (f.get}}：终点误差：合并一级和每颗都要算成|自设；量见登记页（写明不改别的产物） {{E cl1335_mtr_womd_s7_registration/REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | A failure of this computation changes no other product}}|辛|主表已写；不依赖|标签|见 E-49|

**十二、停住以后的几个出口（自己不是规则）**

|号|在哪一行；要的是什么|登记出处|停下以后|那时主结果|取决于|不碰标签能不能先查；结果|
|---|---|---|---|---|---|---|
|A-03 A-06|`seed41.py:571` {{E first_read_s_donor/code/seed41.py | sys.exit(rc)}}，`parent41.py:167` {{E first_read_s_donor/code/parent41.py | sys.exit(rc)}}：种子进程只有两种正常结束：交接写好，或有人回了 `end`；哪一步不是 0，父进程就停|解锁文件 {{E cl_mainline_mtr_first_read_20261224/SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md | accept 和 end 只由负责人回}}；解锁文件 {{E cl_mainline_mtr_first_read_20261224/SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md | 有一项不过就停下报负责人}}|—|看停在哪|两样|造|
|A-05 A-08|`parent41.py:133` {{E first_read_s_donor/code/parent41.py | need(not begun or any(r.admin.glob('STATE_%s_*.json' % name)}}，`seed41.py:441` {{E first_read_s_donor/code/seed41.py | need(found, 'spare_disk_absent' if away else 'nothing_to_clo}}：标签开过、进程不在了，要有封存的 F_product 才能补交接，否则这一颗不再读|自设；量见解锁文件 {{E cl_mainline_mtr_first_read_20261224/SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md | 每颗读一次评测标签}}|同甲|没封存；依赖|两样|前面各条的后果|
|A-12|`seed41.py:540` {{E first_read_s_donor/code/seed41.py | need(right, 'acceptance_refused')}}：补交接时验收拒了，或验收过了却还有没存好、对不上的记录，要负责人写下 `accept`；验收没给出判定时不能写，要重起|解锁文件 {{E cl_mainline_mtr_first_read_20261224/SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md | accept 和 end 只由负责人回}}|己|已封存；不依赖|两样|同上|
|A-30|`joint41.py:59` {{E first_read_s_donor/code/joint41.py | sys.exit(rc)}}：合并步的退出码：0 收；1 验收拒了；10 停在写盘以前，或写完以后留回执时出错|自设|庚或辛|主表写没写，看 joint/aNN 里有没有|两样|造|
