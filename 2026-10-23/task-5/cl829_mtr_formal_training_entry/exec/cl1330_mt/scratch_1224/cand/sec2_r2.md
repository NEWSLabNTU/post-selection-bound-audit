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

**每颗，`F_product` 封存 {{L staged_r11.py | keep(out,private,'F_product',lambda:product_record(out,draws))}} 以前。** 主结果用不着、却能停下整颗的有 @@NB@@ 行（附表里粗体的“不依赖”；其中 B-07、B-12、B-15、B-26 四行只有一半是）。另有 C-14、C-20 两行只该停 W3，却停整颗。

|哪一类|附表里的号|会不会真的触发|
|---|---|---|
|标注文件|B-08、A-02、C-09，B-07 和 B-12 里标注那一半|这几类里**惟一没法先看内容的**，见下面第 1 条建议|
|顺序对照账本|B-20、B-24、C-07，B-12、B-15、B-26 里顺序对照那一半|不含标签。三颗都读完过，没停；正式读取开标签前还会再读一遍|
|两种算法互相核对|C-01、C-02|两边是同一串运算。@@RAN@@|
|条件里没有标签的|C-03、C-04、C-06、C-08、G-03、G-05|同上|
|第 12a 项的分母|D-16|分母是不为负的最大收益，供体只取误差大于零的，所以都有限。@@RAN@@|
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

**没有一条规则因为预测相同或收益并列而停。** 停下 NDPNet 的那一条（正的最大值由两个位置同时取到就停 {{S cl1329_keyan11/REPORT_T1_FAULT_CL176_20261225.md}}）在 MTR 的 80 个文件里没有。带“并列、重复、相同”字眼的 @@TIELINES@@ 行我逐行看过 {{S first_read_s_donor/records/stops47/TIE_WORDS.txt}}：会停的三处，查的都是同一窗或同一编号出现两次；其余是写明并列时取哪一个，或与并列无关。

**在正式账本上数的**，不碰标签，比存下的最高概率那一条，三十帧逐位：

@@TIES@@

**所以并列改不了结果。** 逐位相同的两个替换，得分、收益、误差也逐位相同，主表本来就不受影响。会受影响的只有存下的编号、标注行里的端点命中、S 在 C 账本上的损失三样，它们都按账本次序取第一个；没有相同的预测，这三样也用不上。删除动作之间有没有相同的，我没有数，放到响应表里一起出。

**首读以外的一件事。** 附录 W 登记了配对和转移的读数 {{E cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | Carry matched-search, retest and option C}}，首读程序不算它们。以后若用停下 NDPNet 的那个程序算，会遇到同一条规则；照上面的数，它不会因为预测相同而停。

### 4. 投影记录的三条（主线第 3 处）

三条停下的都是这一项投影。那时主结果已封存，走丁：交接要等两次 `accept`，合并时主表照写，合并验收拒。

|哪一条|走过的范围|
|---|---|
|{{L projection39.py | raise ArithmeticError('remainder bound failure')}}，g−B ≤ D ≤ g，只许差舍入|@@PROJ@@|
|{{L projection39.py | raise ArithmeticError('gain-side 1 mm check failed')}}，误差降低超过 1 毫米时 g 大于 0|上一条成立它就成立，而且上一条先查，所以它不会单独停|
|{{L projection39.py | raise C.Stop('donor_sequence_mismatch', 'item 12a and this analysis')}}，供体次序与第 12a 项的一致|比的是同一次抽取的两份摘要，按写法不会不同|

造数上另量过第一条离容差多远：384,000 个动作里，最多用到容差的 3.3% {{S first_read_s_donor/records/stops47/BOUND_SYNTHETIC.txt}}。

### 5. 两套拟合逐位比的那几样（主线第 4 处）

- **比什么** {{L fit29/independent.py | check(np.array_equal(observed.acted[key],reference['acted'][arm]))}}：N6 和 S 两个臂每窗出不出手，每折选中的参数和门槛格，S 选中的替换。别的臂只算一遍，不比；存下的 S_donor 编号也只算一遍。
- **不相等时**：主结果没有封存，走乙，07、08 和合并都等着。主结果依赖它：第二套拟合就是用来核对主结果的，这里是逐位的一半，另一半是八列按 1e-7 毫米比 {{L fit29/dual.py | same(main,independent,eps)}}。
- **什么情形会不相等**：某窗的得分离门槛只差末位；两组参数的效用差正好在并列容许的 1e-6 毫米边上；两个**不同**的替换得分只差末位。
- **能先看的**：@@BIT@@
- **不能排除**。真标签下离这些边有多远，读以前量不到。解锁文件写明了这一条 {{E cl_mainline_mtr_first_read_20261224/SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md | 两套拟合之间是逐位比的，不走容差}}。

### 6. 另外四条要你们知道

1. **一窗不满三十帧，程序停整颗，登记写的是筛窗。** 合同说之后按三十帧的规则筛 {{E cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | later apply the registered 30-valid-frame rule}}，附录 W 说最后的窗数是读后才定的量 {{E cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | the final eligible scene count is a later authorized output}}。真值不分颗，三颗是同一批窗、同一批场景文件。Wayformer 的程序对每一窗都要求三十帧全有效，有一窗不满就停 {{E cl1315_wf_first/native_provider.py | need(valid.all())}}；它只要有一颗扫完了，这一条对 MTR 三颗就都成立。已经看到的：它 06 的资格回执在，窗数 5,858 {{E first_read_final/DELIVERY_FINAL_FORM_MTR_WOMD_20261224.md | 看过了，在，窗数相符}}。
2. **第 12a 项分母为零时会误拒。** 合同写的是记空，两处验收 {{L check_records42.py | if set(h['item_12a']) != RATIOS or not all(}} {{L check_extra42.py | bad += ['item 12a, %s of %s: %d windows and no value'}}却要它有值。要 5,858 窗每窗最大收益都正好是 0 才会发生，我不建议为它改程序。
3. **旁支失败和合并验收。** 登记页说投影、终点误差算不成不影响别的产物 {{E cl1335_mtr_womd_s7_registration/REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | A failure of this computation changes no other product}}。主表确实照写，但合并验收会拒，程序也没有让人放行的词。真遇到时要负责人另写一句收下。
4. **没列进附表的两类。** 程序自己查自己的（同一个数写在两处要一致、名字和长度要对），和磁盘、内存、进程一类；都在机器清单里。
