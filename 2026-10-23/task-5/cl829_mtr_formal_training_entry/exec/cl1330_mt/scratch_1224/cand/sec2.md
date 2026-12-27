### 1. 停在哪一步，后果是什么

|步|做什么|那时主结果|停在这里|
|---|---|---|---|
|1|写 `ACCESS`，扫 5,858 个场景文件|没有|甲|
|2|读标注文件|没有|乙|
|3|读 F 账本和顺序对照，逐窗算误差和第 1 至 8 项存档，封存 F 日志|没有|乙|
|4|两套拟合，第 12a 项的供体，逐项比对|没有|乙|
|5|封存 `F_product`，就是这一颗的主结果|封存|丙|
|6|其余记录：统计表、出手标志、投影、12b、终点|已封存|丁|
|7|C 账本那一段|已封存|戊|
|8|这一颗的验收，交接|已封存|己|
|9|合并：读三颗的记录，算主表、补充表和 C 对 F 的数|三颗都封存，主表没写|庚|
|10|写主表，再写补充表和另外六件|主表已写|辛或壬|
|11|合并验收|主表已写|辛|

- **甲**：只能回 `end` {{L seed41.py | x = self.wait('stage_failed', ('stage', 'end') if self.truth.scanned is not None else ('end',)}}。这一颗花掉，没有交接；后面的颗起不来 {{L seed41.py | need(read_json(r.path('HANDED', s))['release'] == rel.sha, 'order_of_seeds')}}，合并也起不来。
- **乙**：可以回一次 `stage`，用内存里的标签重算。由数据引起的会在原处再停，然后只剩 `end`，后果同甲。
- **丙**：程序自己再试几次；仍不成，只给 `finish` 和 `end` {{L seed41.py | x = self.wait('records_open', ('finish', 'accept', 'end') if staged.kept(out.receipts, 'F_product')}}，后果同甲。
- **丁**：主结果照样封存。负责人要写两次 `accept`（记录没齐一次，验收拒一次）才交接，后面的颗照跑。合并时主表照写，但合并验收一定会拒。
- **戊**：问一次，`accept` 以后不带 C 往下走 {{L seed41.py | state, words, why = self.folders, 'C_failed', ('stage', 'accept')}}。
- **己**：主结果已封存，负责人写一次 `accept` 就交接。
- **庚**：合并退出，主表不写。不花标签，三颗封存的记录都在；由数据引起的会在原处再停，要改程序才过得去。
- **辛**：主表已经在盘上。合并验收拒，那里没有 `accept` {{L joint41.py | return 0 if p.returncode in (0, 2, 3) else 1}}，再起一次还是拒；由负责人另写一句收下。
- **壬**：程序自己接住，只空那几格，别的照走。

### 2. 主结果会不会被不相干的规则挡住（主线第 1 处）

**每颗，`F_product` 封存以前。** 主结果用不着、却能停下整颗的有 @@NB@@ 行（附表里粗体的“不依赖”），另有两行只该停 W3、却停整颗。分四类：

|哪一类|附表里的号|会不会真的触发|
|---|---|---|
|标注文件|B-08、A-02、C-09|内容要开了才知道，是这几类里**惟一没法先看的**。拆文件、认编号、去重的规则与 Wayformer 首读那份程序逐条相同 {{E cl1315_wf_first/native_provider.py | if re.fullmatch('[0-9]+',raw.strip()):parseable.add(str(int(raw.strip())))}}，文件和摘要也是同一份|
|顺序对照账本|B-20 至 B-25、C-07|不含标签。三颗都读完过，没停；正式读取开标签前还会再读一遍|
|第 1 至 8 项存档，第 12a 项，N 系列、N6-1se、S_donor 的核对|C-01 至 C-08、D-16、G-03、G-05|按写法不会：两边是同一串运算，或条件里没有标签。@@RAN@@|
|W3|C-14、C-20|同上。附录 W 要的只是 W3 不拿零顶替|

**合并，主表写出以前。** 主表用不着的有两行：
- B-29 查名册，每颗开标签以前已经查过同一条。
- D-11、D-12、D-15 算补充表。程序原来的设计是主表先交，补充表出错不影响它 {{L mtr_parent29.py | ok, note = False, 'supplement absent: '}}；但现在补充表的数和主表的数在同一个函数里先算好 {{L staged_r11.py | report['gain24']=fitted24.after_joint(products,report,ids)}}，那里一出错，合并就退出，主表不写。这几条都是同一批数的加减关系，只有末位差，实际不会触发。

**我的建议，请主线总表定：**
1. **每颗那一段不改。** 要隔离就得动 `fit29` 和 `seed41.py`，这些是已签文件钉住、你们点名不动的。能先看的都看过了，没有一条停。标注那一类只差一句：Wayformer 首读是不是已经读完过标注；读完过，就等于在真文件上走通了同一套规则。
2. **合并那一处可以改，我倾向改。** 只动 `staged_r11.py` 两行（变成五行）：补充表算不出时主表照写，补充表空着。这个文件本来就在换版。我在草稿副本里试过，正式程序没有动 {{S first_read_s_donor/records/stops47/ISOLATION_TRY.txt}}：
   - 故意让补充表出错：现在的程序主表不写；改过的主表照写，与没出错时逐字节相同，合并验收点名补充表空着。
   - 不出错：八件里七件逐字节相同，第八件是带时刻的退出记录。
   - 代价：程序清单再换一次摘要，重跑本机测试、241 的 60 窗和全规模造数走查，约三小时。
   - 不改也不会丢标签；只是万一停下，要在读过标签以后改程序。

### 3. 并列（主线第 2 处）

**没有“并列须为零”，也没有“不许重复”的规则。** 停下 NDPNet 的那一条（正的最大值由两个位置同时取到就停 {{S cl1329_keyan11/REPORT_T1_FAULT_CL176_20261225.md}}）在 MTR 的 80 个文件里没有；讲到并列的 @@TIELINES@@ 行我逐行看过，都是“并列取哪一个” {{S first_read_s_donor/records/stops47/TIE_WORDS.txt}}。惟一叫“重复”的停，是同一窗在名单里出现两次。

**三颗正式账本上数的**，不碰标签，比的是存下的最高概率那一条，三十帧逐位：

@@TIES@@

**并列会不会改结果。**
- 主表：不会。逐位相同的两个替换，得分、收益、误差都逐位相同，取哪一个都一样。
- 存下的编号 `S_choice`、`Sdonor_choice`：取菜单里最前的一个，两套拟合一致。
- 主表以外，取哪一个会改到数值的有四处：标注那几行的端点命中（`items18_k31.py:81、146、65`、`statistics_core.py:16`）{{E first_read_s_donor/code/fit29/items18_k31.py | ib = min(i for i, d in valid if d == dmin)}}，投影的同伴表（`cl474_core.py:104`），S 在 C 账本上的损失（`staged_r11.py:70` 起，F 上并列的两个替换在 C 上不一定并列）{{E first_read_s_donor/code/staged_r11.py | Compute private losses, never a second selection or fit.}}。都按固定次序取第一个，重算得到同一个数。

**首读以外的一件事。** 附录 W 登记了配对和转移的读数 {{E cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | Carry matched-search, retest and option C}}，首读程序不算它们。以后若用停下 NDPNet 的那个程序算，会遇到同一条规则。上面的数可以拿来现在就定，不必等读过标签。

### 4. 投影记录的三条（主线第 3 处）

|哪一条|停下什么|走过的范围|
|---|---|---|
|`projection39.py:147`，g−B ≤ D ≤ g，只许差舍入|只这一项投影。主结果已封存，走丁|@@PROJ@@|
|`projection39.py:149`，误差降低超过 1 毫米时 g 大于 0|同上|上一条成立它就成立，而且上一条先查，所以它不会单独停|
|`projection39.py:204`，供体次序与第 12a 项的一致|同上|比的是同一次抽取的两份摘要，按写法不会不同|

造数上量过第一条离容差多远：384,000 个动作里，最多用到容差的 3.3% {{S first_read_s_donor/records/stops47/BOUND_SYNTHETIC.txt}}。

### 5. 两套拟合逐位比的那几样（主线第 4 处）

- **比什么** {{L fit29/independent.py | check(np.array_equal(observed.acted[key],reference['acted'][arm]))}}：N6 和 S 两个臂每窗出不出手，每折选中的参数和门槛格，S 选中的替换。别的臂不比。
- **不相等时**：主结果还没有封存，走乙。这一颗花掉，07、08 和合并都起不来。主结果依赖它：它是主结果惟一的第二遍核对。
- **什么情形会不相等**：某窗的得分离门槛只差末位；两组参数的效用差正好在并列容许的 1e-6 毫米边上；两个**不同**的替换得分只差末位。逐位相同的替换不会引起不相等。
- **能先看的**：@@BIT@@
- **不能排除**。真标签下离这些边有多远，读以前量不到。负责人签解锁文件时知道这一条 {{E cl_mainline_mtr_first_read_20261224/SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md | 两套拟合之间是逐位比的，不走容差}}。

### 6. 另外四条要你们知道

1. **一窗不满三十帧，程序停整颗，登记写的是筛窗。** 合同说之后按三十帧的规则筛 {{E cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | later apply the registered 30-valid-frame rule}}，附录 W 说最后的窗数是读后才定的量 {{E cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | the final eligible scene count is a later authorized output}}。旁证是有的：Wayformer 首读 06 的资格回执在，窗数 5,858 {{E first_read_final/DELIVERY_FINAL_FORM_MTR_WOMD_20261224.md | 看过了，在，窗数相符}}。07、08 两份我没有看。
2. **第 12a 项分母为零时会误拒。** 合同写的是记空，两处验收（`check_records42.py:441`、`check_extra42.py:138`）却要它有值。要 5,858 窗每窗最大收益都正好是 0 才会发生，我不建议为它改程序。
3. **旁支失败和合并验收。** 登记页说投影、终点误差算不成不影响别的产物 {{E cl1335_mtr_womd_s7_registration/REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | A failure of this computation changes no other product}}。主表确实照写，但合并验收会拒，程序也没有让人放行的词。真遇到时要负责人另写一句收下。
4. **没列进附表的两类。** 程序自己查自己的（同一个数写在两处要一致、名字和长度要对），和磁盘、内存、进程一类；都在机器清单里。
