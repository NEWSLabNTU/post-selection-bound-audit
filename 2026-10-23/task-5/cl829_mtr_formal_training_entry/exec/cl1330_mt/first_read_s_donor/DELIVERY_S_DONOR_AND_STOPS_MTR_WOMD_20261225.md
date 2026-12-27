# MTR WOMD：存 S_donor 一列的新程序，和开标签以后会停的检查

Tier 1 - 若有错，更正件会钉住错的程序，或首读读过标签后停在一条没列出来的检查上；首读批示以前都能改正 [N01]。
Action: none

写于 2026-12-25 13:24，MTR WOMD（241）。答的是三件：12-24 22:43 转来的六点 [C01]；统筹 12-25 早上要加的一节 [C02]；主线总表的两份说明 [C03][C04]。**这份不是放行，首读没有批。** 没有打开标签和标注，除了主线要的相同预测的个数，没有报账本里的任何读数。

## 一、结论

**要你们定的两件：**
1. **合并那一处改不改（主线总表）。** 现在补充表算不出时，主表也写不成。我建议改 `staged_r11.py` 两行 staged_r11.py:522 [C05]，让主表照写；代价是程序清单再换一次摘要，重测约三小时。见第二节第 2 条。
2. **请统筹核一句：** Wayformer 首读有没有一颗把场景文件和标注都读完、没有停。有的话，三十帧全有效和标注读得通，就等于在真文件上验过了。

**有了的结果：**
- **S_donor 已经存下，只多这一列。** 改三个文件，本机和 241 的 60 窗测试都过；有它没它，其余各份记录逐字节相同。若第 1 件不改，程序清单就定在 `33a89aafad01e8435ae91177e37cb0511d766ed9995edfe2e9c5d9697ed2f497` [C06]。
- **停止清单 94 行**，在附表。每颗主结果封存以前，有 20 行是主结果用不着、却能停下整颗的；合并写主表以前有 3 行。这 23 行里，除标注那一类以外，都在真账本上看过、走过，或者读代码可知不会先在那里停。
- **没有“并列须为零”这类规则。** 三颗正式账本各 5,858 窗全部数过，有逐位相同替换预测的窗，三颗都是 **0** [C07]。
- **投影那三条只停投影**，那时主结果已封存。三颗真账本各配 15 种造数真值，每窗都成立，没有一次超出。
- **两套拟合逐位比，不相等时主结果没有封存。** 真账本上已走完 34 次（共 45 次），没有一样不等。真标签下会不会不等，读以前不能排除。

**还在跑的：** 都在 241 上，出来以后另报一句，这份文件不动。
- **15 种造数真值配三颗真账本。** 45 次里走完 34 次，合并 15 次里走完 9 次，全过 [C08]。其余推算 14:15 前后走完。
- **全规模造数走查（最终程序）。** 排在它后面，推算 16:00 前后有结果。登记要的那一次以它为准。第 1 件若定了改，它要用改后的程序重跑。
- **真账本配造数真值，从正式入口走到合并验收。** 11:11 开始，正在免标签那一遍；同一遍 24 日用了 9.3 小时，所以最早今晚有结果。

## 二、开标签以后会停的检查

### 1. 停在哪一步，后果是什么

|步|做什么|停在这里时，主结果|后果|
|---|---|---|---|
|1|写 `ACCESS` seed41.py:68 [C09]，扫 5,858 个场景文件|没有|甲|
|2|读标注文件|没有|乙|
|3|读 F 账本和顺序对照，逐窗算误差和第 1 至 8 项存档，封存 F 日志|没有|乙|
|4|两套拟合，第 12a 项的供体，逐项比对|没有|乙（出手窗份额那几列：壬）|
|5|封存 `F_product` staged_r11.py:442 [C10]，就是这一颗的主结果|没有|丙|
|6|其余记录：统计表、出手标志、投影、12b、终点|已封存|丁|
|7|C 账本那一段|已封存|C 日志封存以前：戊；以后：丁|
|8|这一颗的验收，交接|已封存|己|
|9|合并：读三颗的记录，算主表、补充表和 C 对 F 的数|三颗都封存，主表没写|庚|
|10|写主表，再写补充表和另外六件|主表多半已写|辛|
|11|合并验收|主表多半已写|辛|

- **甲**：程序停住，只给 `end` seed41.py:266 [C11]。回了，这一颗就花掉，没有交接；后面的颗起不来 seed41.py:145 [C12]，合并也起不来。
- **乙**：程序停住，给 `stage` 和 `end` seed41.py:266 [C13]。第 3、4 步停的，`stage` 用内存里的标签重算，由数据引起的会在原处再停。第 2 步停的，`stage` 会把标注文件再开一遍；标注的摘要被拒时，照解锁文件，执行会话不回 `stage`。**这时还没有花掉**：没有人回 `end`，进程就留着等负责人。要接着算，只能从封存的 F 日志另写程序、另批，等于第二次用标签；第 2、3 步停的还没有这份日志。
- **丙**：程序自己再试几次；仍不成，给 `finish` 和 `end` seed41.py:293 [C14]。处境同乙。
- **丁**：主结果照样封存。负责人写两次 `accept`（记录没齐一次，验收拒一次 seed41.py:321 [C15]）才交接。合并时主表照写，合并验收会拒；只有出手标志那一件，合并验收不看。
- **戊**：给 `stage` 和 `accept`。回 `stage` 整段重算，补成了就带着 C 走；`accept` 以后不带 C 往下走 seed41.py:228 [C16]。
- **己**：负责人写一次 `accept` 就交接。验收没给出判定时不能写，要先回 `check` 再验一遍。
- **庚**：合并退出，退出码 10，主表不写。（主表写完、留回执时出错也是 10，要看 `joint/aNN` 里有没有主表 joint41.py:58 [C17]。）标签不再花，三颗封存的记录都在；由数据引起的会在原处再停。改了程序，放行件就换了摘要，三颗的交接回执认的却是旧的那一份 joint41.py:24 [C18]，所以要另写一个只做合并的程序，另批一次。
- **辛**：合并验收拒，退出码 1，没有 `accept` joint41.py:50 [C19]。由数据引起的，再起还是拒；主表在，由负责人另写一句收下。退出记录里的状态号是 4 或 6 时主表没写成：先用同一份放行件把合并再起一次，写盘一类的毛病可能就过去；还不成，处境同庚。
- **壬**：程序自己接住，只空那几格，别的照走。

**程序让走，不等于规矩让走。** 解锁文件写明 06 的可用性检查和验收都过了才起 07、08 [C20]。所以 06 走丁或己时，写了 `accept` 也只是交接，07、08 仍要等负责人另说。**程序自己不拦**：用 `all` 起，06 一交接就接着开 07，06 没过可用性检查也一样 parent41.py:148 [C21]。所以 06 一定单独起，不用 `all`；已交付的走查第 14、43 步就是这么走的 [C22]。

### 2. 主结果会不会被不相干的规则挡住（主线第 1 处）

**每颗，`F_product` 封存 staged_r11.py:442 [C10] 以前。** 主结果用不着、却能停下整颗的有 20 行（附表里粗体的“不依赖”；其中 B-07、B-12、B-15、B-26 四行只有一半是）。另有 C-14、C-20 两行只该停 W3，却停整颗。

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
- D-11 算补充表。程序原来的设计是主表先交，补充表出错不影响它 mtr_parent29.py:89 [C23]；现在两张表的数在同一个函数里先算好 staged_r11.py:522 [C05]，那里一出错，合并就退出。这几条都是同一批数的加减关系，只有末位差，实际不会触发；真账本配造数真值合并过 9 次，也没停 [C08]。

**我的建议，请主线总表定：**

1. **每颗那一段：不改。**
   - 代价先说清：这些行里有一行真的触发，这一颗就停在主结果封存以前，07、08 和合并都等着。
   - 不改的理由有两条。一是不会触发：除标注那一类和 G-07 以外，每一行都在真账本上看过或走过。二是要隔开就得动 `seed41.py` 和 `fit29`，两套拟合要整个重验。D-16 是例外，它在 `staged_r11.py` 里 staged_r11.py:184 [C24]，但要连带改两处验收，条件又不会成立，不值得。
   - 标注那一类靠旁证：主线总表 25 日的说明写着 Wayformer 首读已完成 [C25]，它的程序读同一份标注，拆文件、认编号、去重的规则与我们逐条相同 [C26]。它把标注读完了的话，就等于同一套规则在真文件上走通过。
   - **请统筹核一句：Wayformer 首读有没有一颗把场景文件和标注都读完、没有停。** 场景文件那一半管的是下面第 6 条第 1 点。标注没有读完的话，我改为建议隔开标注：读不通时按没有标注往下走、记一笔。只改 `seed41.py`，主结果就能封存；但全表会缺 38 个标注的名字，验收会拒，每颗要负责人写一次 `accept`，不想这样就要连验收一起改。这个改法还没有试过 [N02]。
2. **合并那一处：改。** 动 `staged_r11.py` 两行（变成五行），补充表算不出时主表照写。
   - 理由：它一旦停下，要另写程序、另批一次（上面庚）；而这个文件本来就在换版，现在改最省事。
   - 我在草稿副本里试过，正式程序没有动 [C27]。用的是一种造数真值、25 窗，故意让补充表一开头就报错：现在的程序主表不写；改过的主表照写，与没出错时逐字节相同。不出错时，八件里七件逐字节相同，第八件是带时刻的退出记录。
   - 改了以后，那种情形仍走辛：合并验收点名补充表空着并拒，主表由负责人写一句收下。
   - 代价：程序清单再换一次摘要，重跑本机测试、241 的 60 窗和全规模造数走查，约三小时；第六节的放行件候选也要重出。免标签那一遍要用最后的放行件跑，所以要改就在它之前改。

### 3. 并列（主线第 2 处）

**没有一条规则因为预测相同或收益并列而停。** 停下 NDPNet 的那一条（正的最大值由两个位置同时取到就停 [C28]）在 MTR 的 80 个文件里没有。带“并列、重复、相同”字眼的 39 行我逐行看过 [C29]：会停的三处，查的都是同一窗或同一编号出现两次；其余是写明并列时取哪一个，或与并列无关。

**在正式账本上数的**，不碰标签，比存下的最高概率那一条，三十帧逐位：

|颗|窗|有可换对象的窗|有逐位相同替换预测的窗|有替换与 S0 逐位相同的窗|留下的六条里有相同轨迹的输入|最高概率有并列的输入|
|---|---|---|---|---|---|---|
|06|5,858|3,247|**0**|0|0|0 [C30]|
|07|5,858|3,247|**0**|0|0|0 [C31]|
|08|5,858|3,247|**0**|0|0|1 [C32]|

每颗把 3,150,786 次输入的预测全部读过。08 那一次概率并列，照登记取编号最小的，不停；它也不是两条预测相同。

**所以并列改不了结果。** 逐位相同的两个替换，得分、收益、误差也逐位相同，主表本来就不受影响。会受影响的只有存下的编号、标注行里的端点命中、S 在 C 账本上的损失三样，它们都按账本次序取第一个；没有相同的预测，这三样也用不上。删除动作之间有没有相同的，我没有数，放到响应表里一起出。

**首读以外的一件事。** 附录 W 登记了配对和转移的读数 [C33]，首读程序不算它们。以后若用停下 NDPNet 的那个程序算，会遇到同一条规则；照上面的数，它不会因为预测相同而停。

### 4. 投影记录的三条（主线第 3 处）

三条停下的都是这一项投影。那时主结果已封存，走丁：交接要等两次 `accept`，合并时主表照写，合并验收拒。

|哪一条|走过的范围|
|---|---|
|projection39.py:147 [C34]，g−B ≤ D ≤ g，只许差舍入|三颗真账本各配 15 种造数真值，每窗每个删除都成立，没有一次超出 [C35]；造数整读也走过|
|projection39.py:149 [C36]，误差降低超过 1 毫米时 g 大于 0|上一条成立它就成立，而且上一条先查，所以它不会单独停|
|projection39.py:204 [C37]，供体次序与第 12a 项的一致|比的是同一次抽取的两份摘要，按写法不会不同|

造数上另量过第一条离容差多远：384,000 个动作里，最多用到容差的 3.3% [C38]。

### 5. 两套拟合逐位比的那几样（主线第 4 处）

- **比什么** independent.py:203 [C39]：N6 和 S 两个臂每窗出不出手，每折选中的参数和门槛格，S 选中的替换。别的臂只算一遍，不比；存下的 S_donor 编号也只算一遍。
- **不相等时**：主结果没有封存，走乙，07、08 和合并都等着。主结果依赖它：第二套拟合就是用来核对主结果的，这里是逐位的一半，另一半是八列按 1e-7 毫米比 dual.py:31 [C40]。
- **什么情形会不相等**：某窗的得分离门槛只差末位；两组参数的效用差正好在并列容许的 1e-6 毫米边上；两个**不同**的替换得分只差末位。
- **能先看的**：真账本配 15 种造数真值，三颗共 45 次，每次 5,858 窗；已走完 34 次，没有一样不等 [C41]。两套的门槛最多差 3.9e-11。离边最近的几处：测试窗的得分离门槛 2.0e-6；菜单里最好与次好的替换差 5.5e-9 毫米；参数格的效用离并列容许的边 1.4e-5 毫米；训练窗的得分离门槛 3.2e-10（N6 按米，S 按毫米）[C42]。最近的一处也有两套之差的 8 倍。
- **不能排除**。真标签下离这些边有多远，读以前量不到。解锁文件写明了这一条 [C43]。

### 6. 另外四条要你们知道

1. **一窗不满三十帧，程序停整颗，登记写的是筛窗。** 合同说之后按三十帧的规则筛 [C44]，附录 W 说最后的窗数是读后才定的量 [C45]。真值不分颗，三颗是同一批窗、同一批场景文件。Wayformer 的程序对每一窗都要求三十帧全有效，有一窗不满就停 [C46]；它只要有一颗扫完了，这一条对 MTR 三颗就都成立。已经看到的：它 06 的资格回执在，窗数 5,858 [C47]。
2. **第 12a 项分母为零时会误拒。** 合同写的是记空，两处验收 check_records42.py:441 [C48] check_extra42.py:138 [C49]却要它有值。要 5,858 窗每窗最大收益都正好是 0 才会发生，我不建议为它改程序。
3. **旁支失败和合并验收。** 登记页说投影、终点误差算不成不影响别的产物 [C50]。主表确实照写，但合并验收会拒，程序也没有让人放行的词。真遇到时要负责人另写一句收下。
4. **没列进附表的两类。** 程序自己查自己的（同一个数写在两处要一致、名字和长度要对），和磁盘、内存、进程一类；都在机器清单里。

### 7. 这张表怎么来的

- 脚本先把程序里每一处 `need`、`check`、`raise`、`assert`、`sys.exit` 都抽出来，1,005 个位置，每个位置归一条 [C51]。
- 六路分头写每条的后果和出处，再由一路逐条反驳、一路查漏。反驳出 33 处不对，已改；漏的是一般报错那一类（分解不收敛、缺栏目），补了 8 条，附表里是 G 开头的。成文以后又先后派六个没有参与的子代理对着代码重看，再改了附表 30 来处和本节几句说重了的话。
- 附表是短表。条件原文和更长的说明在长表里，编号相同 [C52]。

## 三、新程序：只多存 S_donor 一列

|文件|旧摘要|新摘要|改了什么|
|---|---|---|---|
|`staged_r11.py`|`cc565c1d65795e313efe926a16b14adbcffbb9172596e04df4f0a099497de91a` [C53]|`0a7ecab1618e7b017d1f814fea1f64c58bee26e82f423bd06a356c0141391e8d` [C54]|把这一列放进 `F_statistics`；记录头加一句说明它怎么数|
|`check_records42.py`|`1dd0ed89ffe8ac47e575a64b8d4f23270fcdfbc1423c037951784e11bfb98b42` [C55]|`bbe763b2b3e78703be8d484e1c97cb232786da7fc78d459c158c6533bec4270c` [C56]|验收多认这一列：在不在、长度、数值、和 S_donor 的作用标记一不一致；缺了或坏了点名。原有的检查动了两处：S_donor 从“收益与 C-eval 逐位相同却说出了手”那一条里拿出来，新的逐窗比对已经盖住它；数组不合时，拒绝的话里多写出是哪几个|
|`SHAPES42.txt`|`c361bd2b30109801dfc10762d4029066a7fa60e9eb84dc13c4a74721678315c6` [C57]|`8b265b142fc7d24188da385fce753c22ccbdec0995677569129b21dcea113737` [C58]|登记的形状里，`F_statistics` 的数组从 15 个变 16 个，说明文字同上|

- 程序清单 80 个文件，摘要 `33a89aafad01e8435ae91177e37cb0511d766ed9995edfe2e9c5d9697ed2f497` [C06]，原来是 `6915eaf0dbde1425261c97088cd8d5d223a0cddd4215029c8c5492889184ce76` [C59]。逐个文件对照由脚本生成 [C60]：别的 77 份一个字节没动，主线总表点名的 `fit29` 整夹、`seed41.py`、`labels41.py`、`prelabel41.py`、`projection39.py`、`endpoint40.py` 都在里面 [C61]。
- “进出六个”照主线总表的答复：只要个数，不改程序。
- **这一列是什么。** 名字 `Sdonor_choice`，在 `F_statistics` 里，每窗一个双精度数。供体窗（`cl259_core.first_donor`）的菜单里第几个替换，按那张菜单的顺序从 0 数，-1 是没有起作用；编号和“没有”的写法与 `S_choice` 相同，但数的是供体窗的菜单 [C62]。登记页 C3 那条界要的是“供体场景里被选中的那个替换”，存的就是它 [C63]。
- 三颗里过了可用性检查的，每窗都有一个数；没过的那一颗没有这一列，`F_statistics` 里也没有别的数组 [C64]。
- 它原样抄自拟合结果 staged_r11.py:196 [C65]。拟合、修正、选择和已有的各列都没有动；合并不读它，主表里没有它。

## 四、验收

每份计划的摘要都在第一次运行以前记下 [C66]。

|查什么|本机|241，60 窗|
|---|---|---|
|存下的是对的那个替换：按定义另算一遍，每窗都比|64 项全过 [C67]|64 项全过 [C68]|
|有它没它，别的记录逐字节相同|33 份记录里只有 `F_statistics` 不同，差在多这一列和记录头里说它的两处；合并的 8 件相同 [C69]|十种跑法加两套造数，结果相同 [C70]|
|这一列写不成，验收点名|九种坏法都被拒，也都点了名：没有这一列、有一个不是数、短一窗、换成 S 的编号、全写成没选、一窗起作用写成没有、编号超界、编号不是整数、列名写错；原样的收下|同左|
|整套老测试|38 条流、77 份结果，没有一份与该有的不符 [C71]|36 项；头一遍三项报不过，都是我的比对脚本写错，程序没动，改脚本后重跑全过|
|只有一颗过可用性检查|过|过：三颗都收下，主表里只有过的那一颗 [C72]|

- **验收看不见的一种**：编号指错了替换，但没有超过全部窗里最长的菜单，`check_records42.py` 照收 check_records42.py:529 [C73]。护住这一点的是上表第一行。
- 全规模造数走查还没有开始，排在 241 的走查后面，推算 16:00 前后有结果。

## 五、给更正件的话

1. **C3 里“donor scene's chosen replacement”指哪一个。** 照字面可以读成“S 给供体窗选中的那一个”，那是另一个东西。应写明：S_donor 给**本窗**选中的、供体菜单里的那个替换，也就是存下的这一列。
2. **没有起作用的窗怎么算。** 登记页没有写。这种窗 S_donor 的轨迹就是修正后的 S0，所以损失的界是本窗 S0 的位移一项，相对 C-eval 的增量是 0 cl298_core.py:301 [C74]。每窗都照三项之和加，界会大出很多。
3. **算这个界要什么。** 登记页说只从两份存下的预测账本算 [C75]。实际还要这一列（正式读取的私有记录），和不带标签的历史文件（用速度找出供体窗）。预测残差不用存。
4. **12-24 的真账本预跑和两个容差是用上一版程序做的。** 不用重做：正式读取在开标签以前自己会再跑一遍免标签的检查。
5. **草稿第三节第 11 条要改。** 那里写存下以后登记页这一句照原文有效 [C76]。照上面三条，这一句要补三处才算得出来。第一节的“三个文件各一行”也请改：`check_records42.py` 动了八处，说明文字和检查各四处，逐处见对照记录 [C77]。登记页其余各条照旧有效；`staged_r11.py` 里 195 行以后的行号比先前几份交付里写的多 1。
6. 值守页禁挪清单加上新的程序文件夹 `/home/thsxw/mtr_womd_first_read_5/code`。值守页的 12 处更正和措辞更正，上一份交付第六节已经列过 [C78]。
7. **草稿第五节第 2 条第（2）点可以改轻。** 那里写真账本上不能落盘、验收、合并，要这么走就得改程序 [C79]。其实不用改：正式入口认造数模式，演练目录写成根目录，给它真账本和自造的标签文件，就能从头走到合并验收。这样的一遍正在 241 上跑，最早今晚有结果。
8. **草稿第五节第 1 条的“三类”写宽一点。** 那里举了三种：两套拟合对不上、标注格式读不通、主结果算不出来。附表里走乙、丙的每一条都是同一处境，建议写成“场景文件已经扫完、主结果还没有封存时停下的，不论哪一条，也不论标注读没读完”。
9. **首读批示里加一句，管旁支。** 投影、12b、终点误差里有一项算不成，或第 12a 项因分母为零没有值，主结果照样封存、主表照样写出，但合并验收会拒，程序没有放行的词。建议写：“这种情形主表有效，缺的那一项另记，由我写一句收下。”
10. **三十帧不满。** 登记写的是筛窗，程序是停整颗。照现在的程序读，等于认定 5,858 窗每窗都满；建议更正件写明这一点和它的旁证。

## 六、放行件候选

- 新候选 `RELEASE_CANDIDATE_MTR_WOMD_20261225.json`，摘要 `a80f772e722b10e925a0d44d22be185fa46bca3e48afd363bc50449d4dcf6230` [C80]。更正件第一节“放行草稿”那一格填它：没有另出草稿，它就是从 12-24 的候选改来的。它代替 12-24 的那一份 [C81]。
- 235 栏里改了 6 栏：三个文件的摘要、程序文件夹、解锁文件的路径和摘要（要等更正件签了再填）。
- 还空着 6 栏：起止时间、首读批示的路径和摘要、解锁文件的路径和摘要 [C82]。有一栏空着，放行检查就不认它。
- 新放行件下免标签那一遍跑完，两套拟合和两份特征在三份回执里的最大差，我各报一次，照主线总表那份 S_donor 说明的第 5 条。

## 七、另外几句

- 模型响应表 MTR 这一格我接了，排在这份交付之后；等共用代码放到本机。[C83]
- 241 上只用 9、10、12、13、14、19、20、23 号核，没有碰 NDPNet 的核和目录，没有删任何东西。登记页、签字件、解锁文件、已交付的程序都没有动。
- 24 日问的 cgroup：我的进程归在自己的登录会话那一层（`session-521.scope`，上面是我这个用户的一层），三层都没有另设内存上限 [C84]。

## 附表：开标签以后会停的检查，逐条

读法：每条先写在哪一行和条件；“自设”是程序自己加的，登记页没有要求。“取决于”一栏：标签，指只有读了标签才知道；账本，指存下的预测、名单和输入。磁盘、内存、进程一类不在这张表里，在走查表里。

**“停下以后”一栏**：甲到壬见第二节第 1 条，合起来是：

|代号|停下的是什么|标签|
|---|---|---|
|甲|这一颗的主结果和交接，连同后面的颗和合并|这一颗花掉|
|乙、丙|同甲，但进程留着等人，没有回 `end` 以前还没有花掉 [N03]|回 `end` 才花掉|
|丁|这一颗的交接，等负责人写两次 `accept`；合并验收也会拒|不多花|
|戊|C 这一项分析|不多花|
|己|这一颗的交接，等负责人写一次 `accept`|不多花|
|庚|主表的写出|不多花|
|辛|合并验收；主表在|不多花|
|壬|只是那几格|不多花|

**最后一栏的字**：能，指已经在真账本上查过；真，指真账本配替身真值走过，没停；造，指本机用 15 种造数真值整读走过 [C85] [C86] [C87] [C88] [C89]，除了 F-27 那一种都没停；构，指读代码可知不会先在这里停。

**出处**：合同，是冻结的 WOMD 分析合同 R3，写的是 NDPNet 和 DenseTNT；附录 W，是 MTR 自己登记的分析附录；登记页、解锁文件，是 12-22 和 12-24 的两份签字件。“自设；量见……”指停是程序自己加的，那个量本身有登记。

**一、扫标签和标注（每颗开标签后的第一段）**

|号|在哪一行；要的是什么|登记出处|停下以后|那时主结果|取决于|不碰标签能不能先查；结果|
|---|---|---|---|---|---|---|
|B-03|`labels41.py:274、277、284` [C90]：自车第 20 帧的状态、各槽位对象过去 21 帧的有效位，要与模型吃进去的逐位相同；过去的位置和朝向相差不超过 1e-4|合同 [C91]；自设|甲|没封存；依赖|两样|部分。真文件的内容没有看；同一段程序在自造的场景文件上走过。12-24 只读看过转换程序，没有发现会触发它的 [C92]|
|B-04|`labels41.py:275` [C93]：场景至少 51 个时刻；过去自车有效的各帧，时刻与模型吃进去的逐位相同|自设|甲|没封存；依赖|两样|同上|
|B-05|`labels41.py:145` [C94]：场景里**每一条**轨迹都至少 81 帧，用不到的轨迹短了也拒|自设|甲|没封存；依赖|两样|部分。转换程序逐个物体核过，步数与场景一样长 [C95]，所以整个场景不到 81 步才会停；公开的格式是 91 步，没有从文件核|
|B-06|`labels41.py:269、285` [C96]：场景名、自车名与名册一致；未来三十帧的有效标志只能是 0 或 1|合同 [C91]；自设|甲|没封存；依赖|两样|名字与绑定表的一半开标签前已核；其余同上|
|B-01|`labels41.py:286` [C97]：自车未来三十帧全部有效，坐标是有限数|自设；量见合同（筛窗，不是停） [C44]；附录 W（人数是读后才定的量） [C45]；解锁文件 [C98]|甲|没封存；依赖|标签|不能。旁证：真值不分颗；Wayformer 的程序对每一窗也要求三十帧全有效，它有一颗扫完就够，见第二节第 6 条|
|B-07|`labels41.py:78、80` [C99]：场景文件、标注文件解不开，缺栏，形状不合，都算拒绝|自设|场景：甲；标注：乙|没封存；场景依赖，标注**不依赖**|标签|部分。DenseTNT 首读读通过同一批场景文件 [C100]；标注见 B-08|
|B-12|`ledger41.py:86` [C101]：每个文件的摘要等于钉住的摘要|自设；量见解锁文件 [C102]|场景：甲；F、O 账本和标注：乙；C 账本：戊；合并时再读名单：庚|没封存；场景、F 依赖，标注、O **不依赖**。C 那一段已封存|两样|账本、名册能，三颗全部算过，一致。场景和标注文件都在，登记摘要以后没有变过 [C103]；摘要本身等读的时候才核|
|B-02|`labels41.py:262` [C104]：5,858 窗要一窗不拒；有一窗被上面各条拒了，扫完以后整颗停|自设；解锁文件 [C102]|甲|没封存；依赖|两样|不能，它只汇总上面各条|
|A-01|`seed41.py:77、79、81` [C105]：标签源按名单次序交出每一窗，不多不少，三十帧有限|解锁文件 [C98]|甲|没封存；依赖|标签|构：标签源自己先查过同一条|
|G-07|`seed41.py:84` [C106]：扫完以后往日志里写“最大差”的整数，差不是有限数就出错|自设|乙；回一次 `stage` 就过去|没封存；**不依赖**|场景文件里过去那一段|构：有一窗不是有限数，扫描已先拒|

**二、读标注（主结果用不着，却排在它前面）**

|号|在哪一行；要的是什么|登记出处|停下以后|那时主结果|取决于|不碰标签能不能先查；结果|
|---|---|---|---|---|---|---|
|B-08|`labels41.py:167、169、299` [C107]：标注文件要能一条条拆开，没有残尾，每条带场景名|自设；解锁文件 [C108]|乙|没封存；**不依赖**|标签|部分。文件摘要由放行件钉住，与 Wayformer 首读用的是同一份；内容只能开了才知道|
|A-02 G-08|`seed41.py:99、100、102` [C109]：标注交回的只能是名单里的窗，选中的对象是文字编号|自设|乙|没封存；**不依赖**|标签|构：同一个程序交出时已转成这个样子。造|
|C-09|`fit29/main.py:44` [C110]：一窗有没有标注，标签源说的与手里拿到的一致|自设|乙|没封存；**不依赖**|标签|构：两个量由同一个字典造出。真、造|

**三、读 F 账本、名册和历史（读 C 账本时同一批检查也会停，那时走戊，主结果已封存）**

|号|在哪一行；要的是什么|登记出处|停下以后|那时主结果|取决于|不碰标签能不能先查；结果|
|---|---|---|---|---|---|---|
|B-15 B-16|`ledger41.py:39、41、43` [C111]，`downstream.py:12、54、58、62、66、70` [C112]：分片解得开；是这一窗、这一颗、这个检查点、这种打包方式的那一片|自设；量见合同 [C91]|乙|没封存；F 依赖，O **不依赖**|账本|能。三颗 F、C、O、O_CERT 全部走过，没停|
|B-17|`downstream.py:24、34、35、41` [C113]：动作单和换完后的对象名单，按槽位和候选的次序一条不差；对象不重名|合同 [C114]|乙|没封存；依赖|账本|同上|
|B-18|`downstream.py:43、45、48` [C115]：64 条预测有限，概率和为 1，留下的六条编号不重、与存的轨迹逐位相同|自设；量见附录 W [C116]|乙|没封存；依赖|账本|同上。六条里有两条轨迹相同不拒，只要编号不同|
|B-19|`downstream.py:51` [C117]：存下的最高概率那一条，是 64 条里概率最大的第一条|附录 W [C116]|乙|没封存；依赖|账本|同上。概率并列取编号最小，与登记一致|
|B-26 E-10|`paired_feed.py:35、36、42` [C118]，`staged_r11.py:129` [C119]：窗数、动作数、顺序条数正好等于放行件里的数；顺序对照出自同一个检查点|自设|乙|没封存；窗数和动作数依赖，顺序对照那两样**不依赖**|账本|同上|
|C-23 E-11|`fit29/main.py:42、43、46、49` [C120]，`staged_r11.py:414` [C121]：第几窗就是名单的第几窗；自车位置、替换个数、总窗数对得上|自设|乙|没封存；依赖|账本|真、造|
|C-24 C-25|`fit29/native.py:31、33、34、40、49、51、52、53、55、56、58` [C122]：拟合前把账本各项再核一遍；32 个位置自车在前、连续、编号不重|附录 W [C116]；自设|乙|没封存；依赖|账本|真、造|
|C-26|`fit29/features.py:32` [C123]，`fit29/features_v1.py:89、108、195、200、202` [C124]，`fit29/native.py:78` [C125]：有外侧对象的窗，31 个在内对象各至少一帧有效历史；36 个特征都有限|自设|乙|没封存；依赖|账本|真、造|
|C-27 E-05|`fit29/native.py:82` [C126]，`staged_r11.py:68` [C127]：匀速对照的轨迹有限；没有就记空，不停|自设；量见附录 W [C128]|乙|没封存；依赖（可用性检查用它）|账本|真、造。`staged_r11.py:68` 在 C 段也用，那里只停 C|
|E-12 E-09 C-28 C-29|`staged_r11.py:122、416` [C129]，`fit29/native.py:9、12、62、89、123` [C130]，`fit29/three_r3.py:14、36、37、41` [C131]，`fit29/cl298_core.py:164` [C132]，`fit29/independent.py:10、13、31、86、96、110` [C133]：真值、误差、逐动作收益、平均收益都有限|自设|乙|没封存；依赖|两样|构：预测和真值都先查过有限。真、造|

**四、读顺序对照，做第 1 至 8 项存档（主结果用不着，却在它封存以前；读 C 的顺序对照时走戊）**

|号|在哪一行；要的是什么|登记出处|停下以后|那时主结果|取决于|不碰标签能不能先查；结果|
|---|---|---|---|---|---|---|
|B-20 B-23|`ledger41.py:122、123` [C134]，`order_view.py:12、20、23、24、25、26、27、29、30、31、32、33、34、35、36` [C135]：顺序对照的分片与同一窗的 F 配对，每个邻居正好一条|自设；量见附录 W [C136]|乙|没封存；**不依赖**|账本|能。三颗的 O、O_CERT 全部走过，没停|
|B-24 B-25|`order_view.py:38、39、40、41、44` [C137]：顺序对照的预测有限，概率和为 1，最高概率取第一条|自设；量见附录 W [C136]|乙|没封存；**不依赖**|账本|同上|
|C-07 E-08|`fit29/native.py:83` [C138]，`staged_r11.py:117` [C139]：每个邻居有一条三十帧有限的顺序对照|自设；量见附录 W [C136]|乙|没封存；**不依赖**|账本|真、造|
|C-08|`fit29/items18_k31.py:70` [C140]：边界替换在菜单里正好对应一个动作|自设；量见附录 W [C141]|乙|没封存；**不依赖**|账本|真、造。几个外侧对象等距时取账本里最前的一个，不影响停不停|
|C-02|`fit29/statistics_core.py:54` [C142]：外侧对象满 32 个的窗，“随机抽 32 个的最好收益”两种写法相差不超过 1e-9 毫米（裸 `assert`）|自设|乙|没封存；**不依赖**|标签|构：两边是同一串随机数、同一百次平均。真、造|
|G-05 G-06|`fit29/items18_k31.py:60、62、80、108、109、110、132、147` [C143]：名册缺栏、菜单长度不合，存档这一步会出错|自设|乙|没封存；**不依赖**|账本|能。名册的栏目和取值开标签前逐窗查过；标注那几行只在有标注的窗才走到，读的是同一份名册。造|

**五、拟合和两套比对（F_product 封存以前）**

|号|在哪一行；要的是什么|登记出处|停下以后|那时主结果|取决于|不碰标签能不能先查；结果|
|---|---|---|---|---|---|---|
|C-21|`fit29/native.py:128、130` [C144]，`fit29/independent.py:23、25` [C145]：场景不重复，五折都有窗，抽样表大小对得上|附录 W [C146]|乙|没封存；依赖|账本|真、造|
|C-22|`fit29/independent.py:147、152、271` [C147]，`fit29/items18_k31.py:174` [C148]：两万次场景重抽正好是登记的随机流|合同 [C149]|乙|没封存；依赖|账本|真、造|
|C-19 G-04|`fit29/analysis_core.py:64` [C150]，`fit29/independent.py:37、41、42` [C151]：每种折外组合下，每窗都查得到 C-eval 校正；十分位层空了用三档，两层都空就停|附录 W [C146]|乙|没封存；依赖|账本|真、造|
|C-17|`fit29/independent.py:27、28、30、80、220、222、225、228、231、233、235、236、237、244、245、260、263、265、267` [C152]：第二套把 F 账本再打开一遍，次序、菜单、最高概率路径、速度与第一遍一致|自设|乙|没封存；依赖|账本|真、造|
|B-21|`ledger41.py:283、285、289、304` [C153]：第二套特征算得出来，18 个数都有限|自设|乙|没封存；依赖|账本|真、造|
|C-16|`fit29/independent.py:268` [C154]：两套特征相差不超过 1e-10，用的真值逐位相同|解锁文件 [C155]|乙|没封存；依赖|账本|真（三颗最大差 2.8e-14）、造|
|G-01|`fit29/cl259_core.py:94` [C156]，`fit29/independent.py:60` [C157]：求残差主方向的奇异值分解不收敛，两套各一处|自设|乙|没封存；依赖|标签|构：输入有限、不空，实际不会遇到。真、造|
|G-02|`fit29/cl244_core.py:73` [C158]，`fit29/independent.py:56` [C159]：岭回归的方程解不出，两套各一处|自设|乙|没封存；依赖|账本|构：矩阵加了至少 0.1 的对角项，正定；矩阵只由特征定。真、造|
|**C-12**|`fit29/independent.py:203、206、209、211` [C160]：**两套拟合的出手标志、选中的参数和门槛格、S 选中的替换，逐位相同**|解锁文件 [C43]|乙|没封存；依赖|标签|**不能排除**，见第二节第 5 条。真、造都没有不等|
|C-13|`fit29/independent.py:201、210、216` [C161]：两套的门槛、逐窗 C、W4、W1、W2，相差不超过 1e-7|解锁文件 [C162]；解锁文件 [C163]|乙|没封存；依赖|标签|部分。真（三颗最大差 1.5e-11）、造|
|D-03|`fit29/dual.py:31` [C40]：两套的八列逐窗相差不超过 1e-7，其中三列比的是两项之和或差|解锁文件 [C163]|乙|没封存；依赖|标签|同上|
|C-15 D-02|`fit29/main.py:54` [C164]，`fit29/dual.py:16、26` [C165]：八列之间的加减关系逐窗成立，相差不超过 1e-7|自设；量见合同 [C166]|乙|没封存；依赖|标签|构：同一批数相减，只有末位差。真、造|
|D-01|`fit29/dual.py:10、13、22、23、29` [C167]：八列用到的向量窗数齐、都有限|自设|乙|没封存；依赖|标签|构：前面查过。真、造|
|E-14|`staged_r11.py:434` [C168]：日志里 S0 的误差与另一处单算的逐位相同|自设|乙|没封存；依赖|标签|构：同一串运算。真、造|
|E-13|`staged_r11.py:433` [C169]：这一整段里任何一处出错，原样往上抛（出口，自己不是规则）|自设|乙|没封存；依赖|两样|见各条|

**六、同一段里主结果用不着的**

|号|在哪一行；要的是什么|登记出处|停下以后|那时主结果|取决于|不碰标签能不能先查；结果|
|---|---|---|---|---|---|---|
|**C-01**|`fit29/independent.py:175、177、277` [C170]：**第 12a 项的供体，第二套按真误差排名重抽，每窗每次都要一样**|自设；量见附录 W [C171]|乙|没封存；**不依赖**|标签|构：两套的误差是同一串运算，并列都按编号排。真、造|
|**D-16**|`fit29/joint.py:16` [C172]：**第 12a 项的分母每窗有限，分子不是无穷**|自设；量见附录 W [C171]|丙|没封存；**不依赖**|标签|构：分母是不为负的最大收益，供体只取误差大于零的。真、造|
|C-06|`fit29/independent.py:286` [C173]：S_donor 的供体窗，第二套按速度重找，要一样|自设；量见附录 W [C174]|乙|没封存；**不依赖**|账本|真、造。速度相同按编号排，两套一致|
|C-03|`fit29/native.py:142` [C175]：每个可换的窗，S0 最高概率那条要在它自己的六条里，否则 N4 没有基底|自设；量见附录 W [C174]|乙|没封存；**不依赖**|账本|能。开标签前的那一遍已先问同一条，会在那里停。真|
|G-03|`fit29/cl259_core.py:39、50` [C176]，`fit29/cl172_analysis.py:55` [C177]：N3、N4 和可加性检验的最小二乘不收敛|自设；量见附录 W [C174]|乙|没封存；**不依赖**|账本|构：要分解的矩阵不含标签，真账本上同样的分解都做过。真、造|
|C-04|`fit29/cl298_core.py:394` [C178]：N6-1se 算标准误，折外至少两个场景|自设；量见合同（写了少于两个就停，没写停到哪一层） [C179]|乙|没封存；**不依赖**|账本|能，每折的折外有四千多窗。真、造|
|C-14|`fit29/independent.py:256` [C180]：W3 两种写法逐窗相差不超过 1e-7 毫米|解锁文件 [C162]；附录 W [C181]|乙|没封存；只有 W3 和 B_minus_W3 两列靠它|标签|构：表已定，没有拟合。真、造|
|C-20|`fit29/analysis_core.py:34` [C182]，`fit29/independent.py:249、250、251` [C183]：训练侧校正表要有九个递增的切点、十层，都有限|附录 W [C181]|乙|没封存；只有 W3 和 B_minus_W3 两列靠它|账本|能，表不含评测标签。真、造|
|D-19 D-20 D-21|`fit29/executed29.py:74、80、83、85、90、103、105、106、108、112、117、121、195` [C184]：出手窗份额的标志、个数、加减关系要吻合|自设|壬|没封存；不依赖|标签|构。真、造|

**七、F_product 封存以后，同一颗的其余记录**

|号|在哪一行；要的是什么|登记出处|停下以后|那时主结果|取决于|不碰标签能不能先查；结果|
|---|---|---|---|---|---|---|
|E-15|`staged_r11.py:206、207` [C185]：各臂的出手标志齐；没有替换的窗不出手|自设|丁的前一半：两次 `accept` 就交接，合并验收不看它，不拒|已封存；不依赖|两样|构。真、造|
|E-16|`decision42.py:36、37` [C186]：抄给 F_decision 的投影，取绝对值要逐位等于 N6 比门槛的那个数|自设|不停。只缺 `F_decision` 这一件，验收记一句|没封存；不依赖|两样|构：两边取自同一份缓存。造|
|E-37 E-38 E-40 E-41|`projection39.py:57、85、133、134、196` [C187]：投影：动作次序、供体个数（0 或 20）、各量有限|自设；量见投影规格 [C188]；登记页（写明不停别的量） [C189]|丁|没封存或已封存；不依赖|两样|构。真、造|
|**E-42**|`projection39.py:147` [C34]：**投影：每个删除都有 g−B ≤ D ≤ g，只许差舍入**|登记页 [C190]；投影规格 [C188]|丁|已封存；不依赖|标签|构：对任何真值都成立，只看舍入。真、造|
|**E-43**|`projection39.py:149` [C36]：**投影：误差降低超过 1 毫米的删除，g 必须大于 0**|投影规格 [C191]|丁|已封存；不依赖|标签|构：上一条成立它就成立，而且上一条先查|
|E-46|`profile39.py:34` [C192]：12b：两种预测在 1、2、3 秒的纵向误差有限|自设；量见附录 W [C193]|丁|没封存；不依赖|两样|构。真、造|
|E-49 E-50 E-52|`endpoint40.py:47、58、76` [C194]，`endpoints.py:19` [C195]：终点误差：第一行是 S0，都有限；S 出了手，号就在替换之内|自设；量见登记页 [C196]；登记页（写明不改别的产物） [C50]|丁|没封存或已封存；不依赖|两样|构。真、造|
|E-19|`staged_r11.py:287、290、293` [C197]：补算一项旁支时重读 F 账本，每窗要与第一遍逐位相同|自设|丁|已封存；若 F_product 也还没写成，它会一起被挡|账本|能，读的是同一份账本。这几行从没有走到过|

**八、C 账本那一段**

|号|在哪一行；要的是什么|登记出处|停下以后|那时主结果|取决于|不碰标签能不能先查；结果|
|---|---|---|---|---|---|---|
|E-25 E-27|`staged_r11.py:75、454、461、463、465、474` [C198]：C 账本逐窗与 F 同窗、同菜单；S 选的号在 C 的菜单里|自设|戊|已封存；不依赖|账本|真、造|
|E-26 E-28 E-29|`staged_r11.py:77、78、457、475、476、477` [C199]：C 上用到的速度、修正、误差都有限|自设|戊|已封存；不依赖|两样|构。真、造|

**九、这一颗的验收（check_records42.py，记录都已封存）**

|号|在哪一行；要的是什么|登记出处|停下以后|那时主结果|取决于|不碰标签能不能先查；结果|
|---|---|---|---|---|---|---|
|F-07 F-20|`check_records42.py:211、385` [C200]：同一窗不出现两次；12b 各层的窗数加起来等于全部窗|自设|己|已封存；不依赖|账本|能，分层只看历史。造|
|F-12|`check_records42.py:296、330` [C201]：1 毫米以上的删除个数，投影记录与 F 日志数出来的一样|自设|己|已封存；不依赖|标签|两处的平均误差末位可差。造的 60 万个收益里没有数错边的；专门造在纸上正好 1 毫米的 2 万个里，2,438 个只被一边计数。造|
|F-13|`check_records42.py:306、307` [C202]：投影里没盖住的格子是有限数|自设|己|已封存；不依赖|标签|构。造|
|F-15|`check_records42.py:326` [C203]：L、K、p 离一千次重抽的均值不超过一个标准差|自设|己|已封存；不依赖|标签|统计上的粗界，不是登记的规则。造的重尾数据最多到 0.82 个；造|
|F-25|`check_records42.py:425` [C204]：终点各项的重抽均值离点值不超过 0.2 个标准误，标准差在 0.8 到 1.2 倍之间|自设|己|已封存；不依赖|标签|同上。造的数据最多 0.087；0.94 到 1.07 倍；造|
|**F-27**|`check_records42.py:443` [C205]：**第 12a 项的六个比值，用到的窗多于四个就必须有值**|自设；量见合同（写明记空，不是停） [C206]|己；合并时再到辛（F-56）|已封存；不依赖|标签|**会误拒**：真收益的均值正好为 0 时程序不给值。25 窗的一种造数真值上遇到；要 5,858 窗每窗最大收益都正好是 0 才会发生|
|F-28|`check_records42.py:472` [C207]：全表 79 个名字都在；其中 19 个共用项，窗数多于四的，各数有限|自设|己|已封存；不依赖|两样|构：只有某一类窗一个都没有才缺名字。造|
|F-39 F-40|`check_records42.py:567、572` [C208]：有可换对象的窗，预测残差长度大于 0，N6 的投影不正好是 0|自设|己|已封存；不依赖|标签|真值是连续量，实际不会正好是 0。造|
|F-45|`check_records42.py:650` [C209]：每一处的写法、种类、长度是 SHAPES42.txt 认得的；存成“失败”的分析也在这里拒|自设|己|已封存；不依赖|标签|部分。随标签变的几种写法都在表里，是读代码核的。造|

**十、合并，主表写出以前**

|号|在哪一行；要的是什么|登记出处|停下以后|那时主结果|取决于|不碰标签能不能先查；结果|
|---|---|---|---|---|---|---|
|B-28|`ledger41.py:154、156、158、159、165、166、167、170` [C210]：三份清单同一批窗、同一次序，总数等于登记的数|自设；量见登记页 [C211]|庚|主表没写；依赖|账本|能，每颗开标签前都读过。造|
|B-29|`ledger41.py:109、111、113、172、175` [C212]：名册里对象的类型、有效帧数、距离填得合规|自设|庚|主表没写；**不依赖**|账本|同上|
|D-07 D-08|`fit29/joint.py:8、37` [C213]：各颗的误差和各列的窗数齐、都有限|附录 W [C214]|庚|主表没写；依赖|标签|构：每颗封存前查过。造|
|D-09|`fit29/joint.py:12` [C215]：定 A 到 E 时，点值、上下界、Delta 有限，Delta 大于 0|附录 W [C214]|庚|主表没写；依赖|标签|构。造|
|E-32|`staged_r11.py:517` [C216]：两处算的过门槛种子、Delta、m 逐位相同|自设|庚|主表没写；依赖|标签|构：同一串运算。造|
|D-05|`fit29/dual.py:72、73` [C217]：八列的点值和上下界，用第二套拟合、另一种写法重算，相差不超过 1e-7|自设|庚|主表没写；依赖|标签|构：逐窗已查过不超过 1e-7。造|
|**D-11 D-12 D-15**|`fit29/gain20.py:17、20、24、40、50` [C218]，`fit29/fitted24.py:34` [C219]，`fit29/tables21.py:26` [C220]：**补充表的四个非负总量：逐窗 W1 减 W4 等于 W2，各均值等于主表的点值，四个量不为负**|自设|庚|主表没写；**不依赖**|标签|构：都是同一批数的加减关系，只有末位差。造|
|E-33 E-34|`staged_r11.py:555、556` [C221]：C 对 F 比较开头两条：过门槛的种子、抽样表与前面的一致|自设|庚|主表没写；**不依赖**|标签（抽样表：账本）|构：几行以前刚用同样的办法查过。造|
|D-22|`fit29/executed29.py:132、133、134、137、138、140、142、143` [C222]：各颗的 D_A、T_off 与主表点值、补充表总量相容|自设|程序接住，主表照写；合并验收拒，走辛|主表没写；**接住了**，不依赖|标签|构。造|
|E-36|`staged_r11.py:566` [C223]：C 上 W1 等于 W4 加 W2，相差不超过 1e-7|自设；量见合同 [C166]|程序接住，主表照写；合并验收拒，走辛|主表没写；**接住了**，不依赖|标签|构。造|

**十一、合并，主表写出以后**

|号|在哪一行；要的是什么|登记出处|停下以后|那时主结果|取决于|不碰标签能不能先查；结果|
|---|---|---|---|---|---|---|
|D-30|`paper23.py:14、16、43、45、52` [C224]，`paper24.py:21、28` [C225]：补充表各列的加减关系成立到 1e-9 毫米，该非负的不为负|自设|辛（补充表整张没有）|主表已写；不依赖|标签|构：收益到 100 米量级也不停。造|
|D-32|`paper29.py:31、32、33、38、40、45、47、50、63、76` [C226]：附加列与原有各列相容，相差不超过 1e-6 毫米|自设|辛（附加列空着）|主表已写；不依赖|标签|构。造|
|F-54 F-57|`check_extra42.py:102、149、246、269` [C227]：四份私有件要写成；有一颗过了，主表、补充表也要写成，补充表不许有没说明的空格|自设|状态 0、5：辛。状态 4、6 是主表没写成：同庚|看状态号；不依赖|标签|造|
|**F-56**|`check_extra42.py:138` [C228]：**合并统计件里 12a 的每个比值，用到的窗多于四个就必须有值**|自设；量见合同（写明记空，不是停） [C206]|辛|主表已写；不依赖|标签|**会误拒**，与 F-27 同一个原因，这里没有 `accept`|
|F-59|`check_extra42.py:177、179、181` [C229]：C 的日志封了的颗，C 的产品要收到，并有 C 对 F 的表|自设|辛|主表已写；不依赖|两样|造|
|F-60|`check_extra42.py:194、195` [C230]：投影：合并一级和每个过了的颗都要算成|自设；量见登记页（写明不停别的量） [C189]|辛|主表已写；不依赖|标签|见 E-42、E-43|
|F-61|`check_extra42.py:212` [C231]：12b：每颗都要算成|自设|辛|主表已写；不依赖|标签|见 E-46|
|F-62|`check_extra42.py:219、220` [C232]：终点误差：合并一级和每颗都要算成|自设；量见登记页（写明不改别的产物） [C50]|辛|主表已写；不依赖|标签|见 E-49|

**十二、停住以后的几个出口（自己不是规则）**

|号|在哪一行；要的是什么|登记出处|停下以后|那时主结果|取决于|不碰标签能不能先查；结果|
|---|---|---|---|---|---|---|
|A-03 A-06|`seed41.py:571` [C233]，`parent41.py:167` [C234]：种子进程只有两种正常结束：交接写好，或有人回了 `end`；哪一步不是 0，父进程就停|解锁文件 [C235]；解锁文件 [C236]|—|看停在哪|两样|造|
|A-05 A-08|`parent41.py:133` [C237]，`seed41.py:441` [C238]：标签开过、进程不在了，要有封存的 F_product 才能补交接，否则这一颗不再读|自设；量见解锁文件 [C239]|同甲|没封存；依赖|两样|前面各条的后果|
|A-12|`seed41.py:540` [C240]：补交接时验收拒了，或验收过了却还有没存好、对不上的记录，要负责人写下 `accept`；验收没给出判定时不能写，要重起|解锁文件 [C235]|己|已封存；不依赖|两样|同上|
|A-30|`joint41.py:59` [C241]：合并步的退出码：0 收；1 验收拒了；10 停在写盘以前，或写完以后留回执时出错|自设|庚或辛|主表写没写，看 joint/aNN 里有没有|两样|造|

```claims
C01 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\records\RULING_20261224_2243.txt | 1 | contains "S_donor 那一列，存"
C02 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\records\RULING_20261225_TIES.txt | 2 | contains "开标签以后，程序里每一处会停下一颗"
C03 | sha | T5\cl_mainline_mtr_correction_20261225\NOTE_TO_MTR_SESSION_POSTLABEL_STOPS_20261225.md | 5b3f3545307e26e86b76afd4e3f72bcbc0bec49c4a6f3d7933e4a9cec468ddaa
C04 | sha | T5\cl_mainline_mtr_correction_20261225\NOTE_TO_MTR_SESSION_S_DONOR_AND_MEMBERSHIP_20261225.md | 2ad7e122b93b70345d187bfa88bfbd2e0c62406701242ffc0667c4359cf77e08
C05 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\staged_r11.py | 522 | contains "report['gain24']=fitted24.after_joint(products,report,ids)"
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\PROGRAMS_MTR_WOMD_20261225.json | 33a89aafad01e8435ae91177e37cb0511d766ed9995edfe2e9c5d9697ed2f497
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\records\stops47\TIES_241.txt | db2c60afe357d40cf959cf1dfbc567cb14f6a3dada64a6af93fe5b386289f406
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\records\stops47\y05_1.txt | 63eae99a04ed069ed3d8cc84affe5d5a5059ed1b39d6782202961e43c360b842
C09 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\seed41.py | 68 | contains "put(r.path('ACCESS', self.seed), wire(dict("
C10 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\staged_r11.py | 442 | contains "keep(out,private,'F_product',lambda:product_record(out,draws))"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\seed41.py | 266 | contains "x = self.wait('stage_failed', ('stage', 'end') if self.truth.scanned is not None else ('end',)"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\seed41.py | 145 | contains "need(read_json(r.path('HANDED', s))['release'] == rel.sha, 'order_of_seeds')"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\seed41.py | 266 | contains "x = self.wait('stage_failed', ('stage', 'end') if self.truth.scanned is not None"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\seed41.py | 293 | contains "x = self.wait('records_open', ('finish', 'accept', 'end') if staged.kept(out.receipts, 'F_product')"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\seed41.py | 321 | contains "x = self.wait('acceptance_refused',"
C16 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\seed41.py | 228 | contains "state, words, why = self.folders, 'C_failed', ('stage', 'accept')"
C17 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\joint41.py | 58 | contains "rc = 10"
C18 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\joint41.py | 24 | contains "need(all(x['release'] == rel.sha"
C19 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\joint41.py | 50 | contains "return 0 if p.returncode in (0, 2, 3) else 1"
C20 | line | T5\cl_mainline_mtr_first_read_20261224\SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md | 11 | contains "06 的可用性检查和验收都过了，才起 07、08"
C21 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\parent41.py | 148 | contains "for name in STEPS if what == 'all' else (what,):"
C22 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\WALK_MTR_WOMD_FIRST_READ_20261224.md | 93 | contains "程序不管这一步：直接给"
C23 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\mtr_parent29.py | 89 | contains "ok, note = False, 'supplement absent: '"
C24 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\staged_r11.py | 184 | contains "item_12a={'\|'.join(k):fields31.ratio("
C25 | line | T5\cl_mainline_response_table_20261225\NOTE_TO_COORDINATOR_MODEL_RESPONSE_TABLE_20261225.md | 62 | contains "首读已完成，无特别限制"
C26 | line | T5\cl1315_wf_first\native_provider.py | 78 | contains "if re.fullmatch('[0-9]+',raw.strip()):parseable.add(str(int(raw.strip())))"
C27 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\records\stops47\ISOLATION_TRY.txt | db46be15f99ec70a359a1011885c25f4e86ded100c508d7e8526b7ffe84055c7
C28 | sha | T5\cl1329_keyan11\REPORT_T1_FAULT_CL176_20261225.md | 8d507fbde6939c3b3bf3d4ac0cdeb9adebafa359b597db01063c54aead878f5a
C29 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\records\stops47\TIE_WORDS.txt | b64ee2c2a9baaf379a3bb089f5a0e5b50b0fdf671e5872512b30b469e3b84f8b
C30 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\records\stops47\TIES_241.txt | 2 | contains "ledger 20261006 windows"
C31 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\records\stops47\TIES_241.txt | 4 | contains "ledger 20261007 windows"
C32 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\records\stops47\TIES_241.txt | 6 | contains "ledger 20261008 windows"
C33 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 283 | contains "Carry matched-search, retest and option C"
C34 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\projection39.py | 147 | contains "raise ArithmeticError('remainder bound failure')"
C35 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\records\stops47\TIES_241.txt | 3 | contains "projection 20261006 held for 15"
C36 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\projection39.py | 149 | contains "raise ArithmeticError('gain-side 1 mm check failed')"
C37 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\projection39.py | 204 | contains "raise C.Stop('donor_sequence_mismatch', 'item 12a and this analysis')"
C38 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\records\stops47\BOUND_SYNTHETIC.txt | 9b13783b969d0583eba95b0a45ea17ba0f7ef4fc5a746b165ed2604ebaf88b09
C39 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\independent.py | 203 | contains "check(np.array_equal(observed.acted[key],reference['acted'][arm]))"
C40 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\dual.py | 31 | contains "same(main,independent,eps)"
C41 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\records\stops47\TIES_241.txt | 42 | contains "truths 34"
C42 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\records\stops47\TIES_241.txt | 44 | contains "nearest to deciding otherwise"
C43 | line | T5\cl_mainline_mtr_first_read_20261224\SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md | 54 | contains "两套拟合之间是逐位比的，不走容差"
C44 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 25 | contains "later apply the registered 30-valid-frame rule"
C45 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 273 | contains "the final eligible scene count is a later authorized output"
C46 | line | T5\cl1315_wf_first\native_provider.py | 44 | contains "need(valid.all())"
C47 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FINAL_FORM_MTR_WOMD_20261224.md | 59 | contains "看过了，在，窗数相符"
C48 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\check_records42.py | 441 | contains "if set(h['item_12a']) != RATIOS or not all("
C49 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\check_extra42.py | 138 | contains "bad += ['item 12a, %s of %s: %d windows and no value'"
C50 | line | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 131 | contains "A failure of this computation changes no other product"
C51 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\records\stops47\STOPS_FINAL.tsv | 518ceeafd663ce49168d545ac7b5d5526fa81178f11aa50b1e07a7bbadd5595c
C52 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\records\stops47\STOPS_LONG.md | 4c4a9ce4bc54cf24c588841aaa7c1fc85c3a917eb2731610e884c08e503fc07d
C53 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | cc565c1d65795e313efe926a16b14adbcffbb9172596e04df4f0a099497de91a
C54 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\staged_r11.py | 0a7ecab1618e7b017d1f814fea1f64c58bee26e82f423bd06a356c0141391e8d
C55 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\check_records42.py | 1dd0ed89ffe8ac47e575a64b8d4f23270fcdfbc1423c037951784e11bfb98b42
C56 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\check_records42.py | bbe763b2b3e78703be8d484e1c97cb232786da7fc78d459c158c6533bec4270c
C57 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\SHAPES42.txt | c361bd2b30109801dfc10762d4029066a7fa60e9eb84dc13c4a74721678315c6
C58 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\SHAPES42.txt | 8b265b142fc7d24188da385fce753c22ccbdec0995677569129b21dcea113737
C59 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\PROGRAM_LIST_MTR_WOMD_FIRST_READ_20261224.json | 6915eaf0dbde1425261c97088cd8d5d223a0cddd4215029c8c5492889184ce76
C60 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\records\PROGRAMS_OLD_NEW_20261225.txt | 38afde5af383c8a5ad2159117e6e4cb67bab32ad9874eeadab4b3c3520ca025e
C61 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\records\PROGRAMS_OLD_NEW_20261225.txt | 5 | contains "changed among them []"
C62 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\staged_r11.py | 195 | contains "Sdonor_choice = index among the replacements of the donor window"
C63 | line | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 166 | contains "the donor scene's S0 and the donor scene's chosen replacement"
C64 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\staged_r11.py | 191 | contains "return head,{"
C65 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\staged_r11.py | 196 | contains "Sdonor_choice=z.fit.donor_choice"
C66 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\records\PLAN_DIGEST_r7.txt | 34bfe3bab716eec416718ac68b1946f783dce0ae36823a3fd3fda447b6f3a839
C67 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\records\final34\donor_try45.txt | 754d7e7daad42692d92d1f0f7ecf2f230927ba87189413bc9a92a89559f6df3d
C68 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\records\site241\x12_with46.txt | e0262a2ab186b9c76ef0fb8360198ebd605d387c9956a7cb1b1d3c92e662ffba
C69 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\records\final34\with_without46.txt | 1 | contains "the same names True"
C70 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\records\site241\x12_with46.txt | 6 | contains "the same names True"
C71 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\records\ROUND_sd2_all.txt | 54187d05e051571136e048923f7954f5b80974a2f3e0bc793c6d08f92a0672f2
C72 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\records\site241\x04_look_b14_1.txt | 141 | contains "seeds the main table names \| observed ['20261006']"
C73 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\check_records42.py | 529 | contains "j, most = t['Sdonor_choice'], max("
C74 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\cl298_core.py | 301 | contains "INC['Sdonor\|F0'] = np.where(actD, incD"
C75 | line | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 163 | contains "bounds on the difference between the two ledgers are computed from the two stored prediction ledgers"
C76 | line | T5\cl_mainline_mtr_correction_20261225\CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261225_DRAFT01.md | 62 | contains "登记页这一句照原文有效"
C77 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\records\THREE_FILES_OLD_NEW_20261225.txt | 024f6f7c9f15f9b4dc9e2232d5e4fc408c95891faed89d1c512c005255a0cd89
C78 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FINAL_FORM_MTR_WOMD_20261224.md | 95 | contains "## 六、更正"
C79 | sha | T5\cl_mainline_mtr_correction_20261225\CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261225_DRAFT01.md | c498142ffab64fcf3bf1ee66b315ff4a4c5eb4eb1c381e131caf5a9983401fbd
C80 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\RELEASE_CANDIDATE_MTR_WOMD_20261225.json | a80f772e722b10e925a0d44d22be185fa46bca3e48afd363bc50449d4dcf6230
C81 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\RELEASE_CANDIDATE_MTR_WOMD_20261224.json | e48c8e657875786fce57af34934bfaa6a355b3fb7a4cee74a825c8c1a4c3fc7f
C82 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\OPEN_FIELDS_20261225.txt | f17de3dc8be8d8584a6c15527cfb1085e10276e57ec4a83774b7019ff877a242
C83 | sha | T5\cl_mainline_response_table_20261225\NOTE_TO_COORDINATOR_MODEL_RESPONSE_TABLE_20261225.md | c1c9e9c733d585011110f506721ad67350cdfa693b225a75a1bac9c827d2917c
C84 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\records\site241\x07_look_b13_1.txt | 84 | contains "session-521.scope \| memory.max max"
C85 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\records\stops47\hostile_1.txt | d9412813c957846de1f3579293224a5bd570efe050c59ddb3ff0fa2d29527bcc
C86 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\records\stops47\hostile_2.txt | 7f3c5aaa1af3af4360e983d2acae9dd509213e09dcb8168ab49d6b16117ad76c
C87 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\records\stops47\hostile_4.txt | fd8c3f6e25eb35d2bc85a33ad6ae49ad08a9532ad1cf80153d646bc5813873ca
C88 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\records\stops47\hostile48_5.txt | 6f25b0bf5b72e982ac56a0db7141eb3e9cb17e15c4be8bb3ef11cf0878459182
C89 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\records\stops47\hostile48_6.txt | dd4d65dc5cae80c044552562a3d75449964b927c8c4610fa8cbe16d5ed478d4c
C90 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\labels41.py | 274 | contains "need(np.array_equal(c[0].astype(np.float32), r['center']), '"
C91 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 25 | contains "Bind model, seed, window, SDC, raw20 pose and ordered physical action"
C92 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\LOOKS_MTR_WOMD_20261224.md | 10 | contains "没有发现要改程序的事"
C93 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\labels41.py | 275 | contains "need(ts.shape == (51,) and np.array_equal(ts[:21][seen[0]],"
C94 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\labels41.py | 145 | contains "need(len(a) >= STEPS, 'label_time')              # a shorter"
C95 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\LOOKS_MTR_WOMD_20261224.md | 15 | contains "步数都和整个场景一样长"
C96 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\labels41.py | 269 | contains "need(scene['id'] == meta['scenario_id'] == sid and str(meta["
C97 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\labels41.py | 286 | contains "need(future[:, 9].all() and np.isfinite(future[:, 0:2]).all("
C98 | line | T5\cl_mainline_mtr_first_read_20261224\SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md | 64 | contains "“未来三十帧都有效”的回执"
C99 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\labels41.py | 78 | contains "raise"
C100 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\LOOKS_MTR_WOMD_20261224.md | 25 | contains "读通过同一批文件"
C101 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\ledger41.py | 86 | contains "need(sha(data) == pin, 'file_digest')"
C102 | line | T5\cl_mainline_mtr_first_read_20261224\SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md | 72 | contains "或有一窗对不上，程序只给 end"
C103 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\LOOKS_MTR_WOMD_20261224.md | 16 | contains "登记摘要以后，内容和属性都没有变过"
C104 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\labels41.py | 262 | contains "need(not first, first)"
C105 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\seed41.py | 77 | contains "need(i < len(src.ids) and sid == src.ids[i] and np.shape(val"
C106 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\seed41.py | 84 | contains "c.say(step='seed', seed=self.seed, state='labels scanned', *"
C107 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\labels41.py | 167 | contains "need(i + 12 <= len(data), 'annotation_record')"
C108 | line | T5\cl_mainline_mtr_first_read_20261224\SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md | 32 | contains "匀速对照取最近一对相邻有效帧；没有标注的窗不出标签行"
C109 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\seed41.py | 99 | contains "need(set(found) <= set(ids) and all(isinstance(a['selected']"
C110 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\main.py | 44 | contains "need(m.has_annotation is (m.selected_ids is not None))"
C111 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\ledger41.py | 39 | contains "raise"
C112 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\downstream.py | 12 | contains "raise Reject(reason)"
C113 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\downstream.py | 24 | contains "need(len(slots)==32 and nv>=1 and slots[0]==meta['target_id'"
C114 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 25 | contains "use the accepted K31 roster and ruled outside ties"
C115 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\downstream.py | 43 | contains "need(p.shape==(n,64) and q.shape==(n,64,30,2) and r.shape==("
C116 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 263 | contains "full-64 probability Top-1 uses the signed lowest-raw-ID tie rule"
C117 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\downstream.py | 51 | contains "need(x['top1'].dtype=='int16' and np.array_equal(x['top1'],p"
C118 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\primary_local\paired_feed.py | 35 | contains "require(n < self.binding.counts[0] and len(m.physical) == na"
C119 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\staged_r11.py | 129 | contains "need(not self.sealed and (self.n,self.actions,self.orders)=="
C120 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\main.py | 42 | contains "need(m.sid==ordered[i] and m.superset_index==superset[i])"
C121 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\staged_r11.py | 414 | contains "need(i<n and (m.sid,m.superset_index)==(ids[i],origin[i]))"
C122 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\native.py | 31 | contains "need(len(slots)==32 and slots[0] is not None)"
C123 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\features.py | 32 | contains "valid = features_v1.valid_frames(masks[0])"
C124 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\features_v1.py | 89 | contains "raise FeatureError('object without a valid history frame')"
C125 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\native.py | 78 | contains "feature=finite(np.r_[ctx if L else np.zeros(18),common[2:],s"
C126 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\native.py | 82 | contains "cv_mm=None if cv is None else 1000*np.linalg.norm(finite(cv,"
C127 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\staged_r11.py | 68 | contains "return 1000*np.linalg.norm(finite(x,(30,2))-y,axis=1).mean()"
C128 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 299 | contains "inherited 95% upper bound strictly below zero required for usability"
C129 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\staged_r11.py | 122 | contains "need(np.isfinite(v).all())"
C130 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\native.py | 9 | contains "if not flag: raise ValueError("incompatible native record")"
C131 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\three_r3.py | 14 | contains "raise ValueError("inconsistent private reader binding")"
C132 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\cl298_core.py | 164 | contains "raise ValueError('error / S0 arrays')"
C133 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\independent.py | 10 | contains "if not x:raise ValueError('incomplete or inconsistent indepe"
C134 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\ledger41.py | 122 | contains "need(side['packing'] == role and side['window_id'] == row['w"
C135 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\primary_local\order_view.py | 12 | contains "raise ValueError("order window mismatch")"
C136 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 265 | contains "WOMD order comparison:** incorporate"
C137 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\primary_local\order_view.py | 38 | contains "require(prob.shape == (n, 64) and traj.shape == (n, 64, 30,"
C138 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\native.py | 83 | contains "order=finite(orders,(m,30,2))"
C139 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\staged_r11.py | 117 | contains "o=1000*np.linalg.norm(finite(order,(n,30,2))-y,axis=2).mean("
C140 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\items18_k31.py | 70 | contains "raise Stop('boundary_identity', 'boundary swap not unique')"
C141 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 279 | contains "Carry input/identity checks, native-versus-constant-velocity usability"
C142 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\statistics_core.py | 54 | contains "if clamp:assert abs(vals[2]-float(np.maximum(maxima,0).mean("
C143 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\items18_k31.py | 60 | contains "if not ctx[ob - 1]['current_valid']:"
C144 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\native.py | 128 | contains "need(n==len(set(keys))==len(set(r.lex for r in rows)))"
C145 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\independent.py | 23 | contains "check(n==len(set(keys)) and n>4)"
C146 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 301 | contains "empty P10 and P3 is failure, not zero correction"
C147 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\independent.py | 147 | contains "check(rows.shape==(20000,n))"
C148 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\items18_k31.py | 174 | contains "raise ValueError('frozen reducer needs the (2000, n) prefix'"
C149 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 60 | contains "PCG64 seed 20261115"
C150 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\analysis_core.py | 64 | contains "raise ValueError(f"C-eval NaN for exclus"
C151 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\independent.py | 37 | contains "check(keep.any())"
C152 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\independent.py | 27 | contains "check(x.ndim==2 and x.shape[0]==n and x.shape[1] in (29,36)"
C153 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\ledger41.py | 283 | contains "need(a.shape[:2] == mask.shape and mask.shape == (32, 21) an"
C154 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\independent.py | 268 | contains "check(np.max(abs(r.X-x))<=tol_feature and np.array_equal(y,r"
C155 | line | T5\cl_mainline_mtr_first_read_20261224\SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md | 50 | contains "第二格 1e-10 管特征"
C156 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\cl259_core.py | 94 | contains "v = np.linalg.svd(rows.reshape(len(rows), 60), full_matrices"
C157 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\independent.py | 60 | contains "axis=np.linalg.svd(rt.reshape(len(rt),60),full_matrices=Fals"
C158 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\cl244_core.py | 73 | contains "self.beta = np.linalg.solve(A, Xs.T @ (Y - self.ybar))"
C159 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\independent.py | 56 | contains "hats={a:(center+z[where]@np.linalg.solve(L+a*np.eye(len(L)),"
C160 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\independent.py | 203 | contains "check(np.array_equal(observed.acted[key],reference['acted']["
C161 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\independent.py | 201 | contains "check(math.isfinite(eps) and eps>=0)"
C162 | line | T5\cl_mainline_mtr_first_read_20261224\SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md | 49 | contains "第一格对每个量按它存的单位生效"
C163 | line | T5\cl_mainline_mtr_first_read_20261224\SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md | 56 | contains "超了容差，那一颗的读取多半就丢了"
C164 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\main.py | 54 | contains "need(np.allclose(b,c,rtol=0.,atol=tolerances[0]))"
C165 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\dual.py | 16 | contains "need(math.isfinite(eps) and eps>=0 and x.shape==y.shape and"
C166 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 58 | contains "W1=W4+W2 for paired point estimates"
C167 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\dual.py | 10 | contains "if not yes: raise ValueError('paired decomposition mismatch'"
C168 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\staged_r11.py | 434 | contains "need('F' in receipts and np.array_equal(np.asarray(fbase)[:,"
C169 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\staged_r11.py | 433 | contains "raise"
C170 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\independent.py | 175 | contains "check(count==len(j0)==len(speed)==len(set(lexical))==len(lex"
C171 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 285 | contains "Carry donor/sign/rotation placebo constructions"
C172 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\joint.py | 16 | contains "n=len(b);need(len(a)==n and np.isfinite(b).all() and not np."
C173 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\independent.py | 286 | contains "check(ans==result.donor[i])"
C174 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 288 | contains "Carry N6/S(F0), CG/C, N1–N5, S_donor, M1/M2/N6-1se"
C175 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\native.py | 142 | contains "raise ValueError("N4 basis outside offered set: hold affecte"
C176 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\cl259_core.py | 39 | contains "coef = np.linalg.lstsq(T_BASIS, rhs, rcond=None)[0]"
C177 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\cl172_analysis.py | 55 | contains "coef = np.linalg.lstsq(X, y, rcond=None)[0]"
C178 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\cl298_core.py | 394 | contains "raise N6SEStop('N6-1se: outer fold %d has D = %d units (< 2)"
C179 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 49 | contains "n<2 stops"
C180 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\independent.py | 256 | contains "check(np.all(abs(number(observed,(len(v),))-est)<=eps))"
C181 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 303 | contains "A required training bin with fewer than five records or nonfinite values"
C182 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\analysis_core.py | 34 | contains "raise ValueError("Invalid external correction table")"
C183 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\independent.py | 249 | contains "cut=number(z[0],(9,));med=number(z[1],(10,30,2))"
C184 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\executed29.py | 74 | contains "need(a == act, 'flag and action disagree')"
C185 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\staged_r11.py | 206 | contains "F0']))"
C186 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\decision42.py | 36 | contains "need(x['ch']['tau'] == six['tau'] and np.array_equal(where,"
C187 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\projection39.py | 57 | contains "raise ValueError(why)"
C188 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\projection_sign\governing\projection_sign\IMPLEMENTATION_SPEC_v1.md | 13 | contains "128 × float64"
C189 | line | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 60 | contains "A failure of this computation does not stop the host's registered endpoints"
C190 | line | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 27 | contains "g − B ≤ D ≤ g"
C191 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\projection_sign\governing\projection_sign\IMPLEMENTATION_SPEC_v1.md | 15 | contains "都必须严格满足"
C192 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\profile39.py | 34 | contains "need(np.isfinite(x).all(), 'non-finite coordinate')"
C193 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 293 | contains "Item 12b: full-distribution longitudinal bias"
C194 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\endpoint40.py | 47 | contains "need(kind[0] == 0 and len(kind) == len(end) and np.isfinite("
C195 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\projection_sign\womdr\endpoints.py | 19 | contains "raise Stop('fde_support', 'endpoint observations differ from"
C196 | line | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 91 | contains "with the S(F0) already selected on ADE"
C197 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\staged_r11.py | 287 | contains "need((m.sid,m.superset_index)==(h.ids[i],h.origin[i]))"
C198 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\staged_r11.py | 75 | contains "need((act and 0<=k<len(swaps)) or (not act and k==-1))"
C199 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\staged_r11.py | 77 | contains "c=finite(z.fit.calibration[i],(30,2))"
C200 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\check_records42.py | 211 | contains "bad.append(name + ': a window twice')"
C201 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\check_records42.py | 296 | contains "bad.append(who + 'the windows behind the losses, actions or"
C202 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\check_records42.py | 306 | contains "elif not (number(v) or (isinstance(v, list) and len(v) == 3"
C203 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\check_records42.py | 326 | contains "bad.append(who + k + ' and its replicates do not belong toge"
C204 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\check_records42.py | 425 | contains "bad.append(who + k + ' and its replicates do not belong toge"
C205 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\check_records42.py | 443 | contains "bad.append(who + 'item 12a')"
C206 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 63 | contains "zero denominator NA"
C207 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\check_records42.py | 472 | contains "bad += [who + str(x[1]) for x in absent if x[0] == seed]"
C208 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\check_records42.py | 567 | contains "bad.append(who + 'a predicted residual without a length')"
C209 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\check_records42.py | 650 | contains "bad += wrong"
C210 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\ledger41.py | 154 | contains "need(len(by) == len(stage) and [r['superset_index'] for r in"
C211 | line | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 108 | contains "One ordered roster is required"
C212 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\ledger41.py | 109 | contains "need(len(by) == len(items) == row['N'] == len(ids) + len(out"
C213 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\joint.py | 8 | contains "need(x.shape==(M.shape[1],) and np.isfinite(x).all())"
C214 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 305 | contains "Define Delta_MTR_W = 0.01 times"
C215 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\joint.py | 12 | contains "need(all(map(isfinite,(g,l,u,d))) and u>=l and d>0)"
C216 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\staged_r11.py | 517 | contains "need(report['passers']==ok and report['Delta']==d and report"
C217 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\dual.py | 72 | contains "arr=vector(r,3)"
C218 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\gain20.py | 17 | contains "raise Conflict("original identity, support or score conflict"
C219 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\fitted24.py | 34 | contains "g.same(d,fsum(points.values())/len(passed),max(products[s].d"
C220 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\tables21.py | 26 | contains "require(all(v>=0 for v in clean[str(s)].values()))"
C221 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\staged_r11.py | 555 | contains "need(not result.frozen_C and tuple(result.internal['passers'"
C222 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\executed29.py | 132 | contains "tol = max(number(eps), 1e-9)"
C223 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\staged_r11.py | 566 | contains "need(np.allclose(c['W1'],c['W4']+c['W2'],rtol=0,atol=p.produ"
C224 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\paper23.py | 14 | contains "if not ok:raise ValueError('aggregate mismatch')"
C225 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\paper24.py | 21 | contains "p.require(min(hs,hn,x,y)>=0 and all(isfinite(v) for v in (hs"
C226 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\paper29.py | 31 | contains "p.require(type(acted) is int and type(windows) is int and 0"
C227 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\check_extra42.py | 102 | contains "bad += ['%s: not bound' % N[k] for k in ('primary', 'supplem"
C228 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\check_extra42.py | 138 | contains "bad += ['item 12a, %s of %s: %d windows and no value' % (k,"
C229 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\check_extra42.py | 177 | contains "bad.append('C of %s: its journal is sealed, but it was not r"
C230 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\check_extra42.py | 194 | contains "bad.append('projection, joint step' + (': %s %s' % (f['stage"
C231 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\check_extra42.py | 212 | contains "bad.append('item 12b, arm %s, %s: %s' % (arm, s, x['failure'"
C232 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\check_extra42.py | 219 | contains "bad.append('endpoint aggregates, joint step: %s %s' % (f.get"
C233 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\seed41.py | 571 | contains "sys.exit(rc)"
C234 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\parent41.py | 167 | contains "sys.exit(rc)"
C235 | line | T5\cl_mainline_mtr_first_read_20261224\SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md | 66 | contains "accept 和 end 只由负责人回"
C236 | line | T5\cl_mainline_mtr_first_read_20261224\SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md | 11 | contains "有一项不过就停下报负责人"
C237 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\parent41.py | 133 | contains "need(not begun or any(r.admin.glob('STATE_%s_*.json' % name)"
C238 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\seed41.py | 441 | contains "need(found, 'spare_disk_absent' if away else 'nothing_to_clo"
C239 | line | T5\cl_mainline_mtr_first_read_20261224\SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md | 10 | contains "每颗读一次评测标签"
C240 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\seed41.py | 540 | contains "need(right, 'acceptance_refused')"
C241 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\joint41.py | 59 | contains "sys.exit(rc)"
N01 | nocode | 分级与范围说明
N02 | nocode | 打算，没有写代码
N03 | nocode | 出处在第二节第 1 条
```
