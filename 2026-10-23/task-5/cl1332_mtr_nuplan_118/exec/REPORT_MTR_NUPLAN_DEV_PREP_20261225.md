# MTR nuPlan：更正件三问，和统筹五条的交付

Tier 3 - 这些件用来决定开发集标签能不能开；读法或演练若写错，标签会白读一次，补不回；恢复途径：本件不开标签，不评分，四次读取另签 [N01]。
Action: none

写于 2026-12-26 09:37，MTR nuPlan 会话（Claude Code）。答统筹 12 月 25 日两条派发和更正件 [C01]，以及 26 日加的一问 [C71]。全程没有读标签，没有进、没有列留出目录（有一处要说明，见第八节）[N05]。

## 先看结论

1. **最大差落在没用的候选上。** 06 的 1,157.3 毫米和 07 的 629.7 毫米，都出在概率接近零、64 条里排最后的那一条，第 3 秒那一帧。那两次换法，首选都没换 [C02][C03]。
2. **首选切换的位移大得多。** 06 的 14 次，新旧首选 30 帧平均相差 65 到 259 毫米；07 的 13 次，22 到 394 毫米 [C04][C05]。首选没换时最大约 20 毫米 [C06]。
3. **地图并列数全了。** 2,915 窗里 2,496 窗有“换了次序输入就会变”的并列 [C07]。这是常态，不是个别窗。
4. **评分包可以用了。** 06、07 全量合成标签演练都全过；真读标签仍等四次签字 [C53][C55]。
5. **我上次说“还缺一个留出程序”，说错了。** 那个程序 12 月 12 日就交了 [C08]。这次把留出整段在开发集上跑通，另补写了当时真没有的键比较器。整程跑到底了，34 项核对过了 33 项。没过的 1 项是我的一处自测；补核里又有 1 项没过，是我的一条检查写错了。两处原因都查明了，改对以后都过 [C47][C48][C78]，见第五节。
6. **08：** 生产前核对做完。三处超过 1 毫米的，原因都是单精度舍入 [C61][C65]；单独跑那一处，实现差异没有排除 [C66]。放行件 12 月 25 日 21:40 出；正式账当晚 21:50:56 起跑 [C67]，26 日 01:20:54 跑完，2,563,170 个动作一个不缺 [C68][C69]。证书账接着用两张卡在跑 [C70]。09:34 看时已算 1,640,120 个动作，占 63%，没有报错 [C84]。照这个速度，26 日 14:00 前后跑完 [N03]；随后自动接回读、全量比较和查因。

## 一　更正件三问

**问 1：最大差出在哪。**

|颗|最大差|哪一条、哪一帧|概率、排名|那次首选换没换|首选自己动了多少（30 帧平均）|
|---|---|---|---|---|---|
|06|1,157.3 毫米|第 56 条，第 30 帧，窗 `aee6a20420` 删第 9 号车 [C02]|约 0，第 64 名|没换|0.12 毫米|
|07|629.7 毫米|第 58 条，第 30 帧，窗 `6a728857cb` 删第 16 号车 [C03]|约 0，第 64 名|没换|0.30 毫米|

这两条都不在保留的六条里 [C02][C03]，所以不进任何打分指标。

**问 2：切换逐次列出。** 位移照更正件第三节：换前被打分的首选，对换后被打分的首选，30 帧平均。单位毫米。凭据是逐次明细 [C04][C05]。

|颗|窗，删几号车|首选从哪条到哪条|各次换法的位移|
|---|---|---|---|
|06|`0063ba14e0` 删 3|22 到 51|229.2、224.7|
|06|`0063ba14e0` 删 10|51 到 22|231.0、231.0|
|06|`96da68b072` 删 10|5 到 50|249.5、249.1、249.6|
|06|`96da68b072` 删 16|5 到 50|250.1、249.7|
|06|`96da68b072` 删 21|5 到 50|250.2、250.3|
|06|`96da68b072` 删 26|5 到 50|258.9|
|06|`aee6a20420` 删 27|10 到 1|65.0、65.0|
|07|`0063ba14e0` 删 5|22 到 51|393.3、394.5、394.5、393.2|
|07|`0063ba14e0` 删 9|51 到 10|135.7、135.7|
|07|`0063ba14e0` 删 20|51 到 10|131.6、131.6|
|07|`181183e5e0` 删 19|10 到 50|22.4、22.4、22.4|
|07|`442908ce01` 删 10|27 到 17|123.6|
|07|`aee6a20420` 删 16|50 到 1|26.6|

- 06 的 14 次来自 7 个动作、3 个窗；07 的 13 次来自 6 个动作、4 个窗 [N05]。
- 每次切换之前，前两名的概率本来就只差 0.0003 到 0.017 [N05]。这是势均力敌的两条互换名次。
- **这份抽查里没有替换动作。** 登记名单每窗 32 个动作，是原生输入加 31 个删除 [C09]。所以替换动作会怎样，要看 07 的写回对照（第六节）[N05]。

**问 3：`windows_over` 为 4 数的是什么。** 它不是超线的窗数，是我的读数写错了意思 [N05]。程序只留前 200 条超线记录 [C10]，读数脚本数的是这 200 条里有几个窗 [C11]。真实分布如下，每窗 128 次换法：

|颗|超过 1 毫米的换法|分布在几窗|每窗 1–16 次|17–64 次|65–111 次|112 次以上|最多的十窗占|
|---|---|---|---|---|---|---|---|
|06 [C12]|3,850|53 窗，另 47 窗一次没有|8 窗|14 窗|21 窗|10 窗|32.2%|
|07 [C13]|3,781|50 窗，另 50 窗一次没有|6 窗|15 窗|17 窗|12 窗|32.7%|

首选自己动超过 1 毫米、或首选换了的窗，06 有 15 个，07 有 12 个 [C12][C13]。上次申请里没有引用 4 这个数 [N05]。

## 二　地图并列，全部 2,915 窗

|数的是什么|完全相等|差在千分之一毫米以内|
|---|---|---|
|A 排序用的距离相等，换次序会改变输入 [C07]|12,756 组，2,496 窗|18,028 组，2,769 窗|
|B 第 7 近与第 8 近的邻居一样远 [C14]|2,530 窗，2,046,010 个动作|2,909 窗，2,557,474 个动作|
|C 第 256 与第 257 条折线一样远，会改变选进来的地图 [C15]|28 窗|31 窗|

- 总数是 2,563,170 个动作、2,238,720 条折线 [C16]。B 的计数在 3,200 个动作上和显卡算子的实际选择逐个对过，一致 [C16]。
- **这一项我做错过一次。** 第一次用了 Wayformer 的排序距离，自带的核对查出不符，那次的 A 作废；换成 MTR 自己的距离重数，五项核对全过 [C16]。B、C 两次结果相同 [N05]。
- 可以写的话：MTR 的地图输入里，等距并列很常见，它的输出随存放次序而变 [N04]。两份账里次序是固定的，所以账本身可以重复 [N05]。

## 三　241 上做了什么

|件|结果|
|---|---|
|用核|只用 0 到 7 号核，避开那十六个；没有用显卡 [N05]|
|拷账|06、07 的正式账和证书账，共四套，每套 2,915 片，逐片核过摘要 [C17]|
|索引|四套在 241 重建，摘要和 118 上的逐一相同 [C18]|
|部署|评分包第三版，06、07 各一份，逐文件核过 [C19]|
|小演练，06 的 32 窗|60 项全过 [C20]。其中 36 种错误绑定都在开标签之前被拒 [C21]|
|全量演练，06|51 项全过 [C53]。用时 5.2 小时，单个进程最多用 7.7 GiB 内存 [N05]。装批比对的回执和 118 上那份逐字节相同 [C54]|
|全量演练，07|51 项全过 [C55]。用时 6.6 小时，单个进程最多用 7.6 GiB 内存 [N05]。装批比对的回执和 118 上那份逐字节相同 [C56]|

全量比小演练少 9 项：读证书账失败、证书判定失败、写盘失败、两种残差超限、三种坏标签窗、标签文件摘要不对。这 9 种故障程序里就定为只在小规模造 [C76]，而且**只用 06 的包做过** [N05]。07 的包没有单独造过这些故障，两份包的程序逐字节相同，只有绑定那个文件差 4 行（种子、检查点、账本、目录）[C77]。

演练用的是真账本和造的标签，写在单独的目录里，访问日志一行没动 [N05]。用时偏长，因为两颗的演练和留出整程同时读一块机械硬盘 [N05]；正式评分一颗一颗做，会短一些 [N03]。

**评分包第三版改了什么：** 每个动作多存一个数，首选轨迹第 3 秒的误差，标“描述用”。它不进收益，不进任何判定。其余字段逐字节不变，两颗各试 200 次 [C22][C23]。打开标签的那段程序一个字没改 [N05]。改动全文在 `r3\bundle_s06\DIFF_vs_bound.diff` [C24]。

## 四　两种处置件，该过和该拒

已按真回执备好，**签字栏空着** [N05]。用 06、07 的真回执各试 16 种情形，32 种全对 [C25][C26]：

|情形|打乱次序超线|装批差异|
|---|---|---|
|没有处置件|拒|拒|
|处置件齐，但没签字（现在的状态）|拒|拒|
|签字栏填上（造的，只在试验目录里）|过|过|
|用在另一颗上|拒|拒|
|查因没写完、原因没查明、规则有一条不过、摘要对不上|拒|拒|

同一组情形在 241 上、用评分入口自己的装批回执又跑了一遍，06 是 16/16，07 是 16/16，全对 [C57][C58]。

- 1 毫米线没有动。结果照“超线”登记 [N05]。
- 主线总表（二）拟的两句签字稿 [C27]，我读了，和这两种处置件的内容对得上 [N04]。句一里“在事后上界旁报次序对照的量级”，07 的量级已经有了，见第六节 [N05]。

## 五　留出那一段，在开发集上整程跑一遍

**更正：** 我 12 月 25 日 16:33 的走查写“还缺一个程序……没有写”，错了。施加程序 12 月 12 日 15:56 就交付过 [C08]。更正版走查随本件交，代替那一份 [N01]。

这次跑的整程：三颗盲拟合，施加，另写一遍逐窗重算，接标签 [N05]。

|哪些是真的|哪些是替身|
|---|---|
|开发集 2,915 窗的输入；06、07 的正式账；特征表和折表|标签全是造的；08 的账用 06 的分片换了身份；第一轮策略用 12 月彩排的定稿|

|步骤|结果|
|---|---|
|三颗盲拟合|三颗都成功，各 22 到 30 分钟 [C51]|
|施加，对照另写的逐窗重算|两套阈值下，每个臂、名单、菜单都一致；故意改错的 6 种里，5 种被查出 [C48]，另 1 种见表下|
|该拒的情形|5 种都停下，没留下包 [C49]|
|接标签第 2 版|登记结果和第 1 版逐字节相同；只多存三秒终点误差，标“描述用”，不进统计 [C50][C87]|
|两种误差，对照另算的|逐动作和逐臂相差都小于一亿分之一毫米，补核里做的 [C50]|
|用时|施加约 38 分钟，接标签约 25 分钟 [C52]|

**没过的那一项。** 核对程序里有六处故意写错的自测，看它查不查得出。其中一处是“首选改用保留六条里的第一条”，在真账本上没被查出 [C79]。

- **原因：** 真账本里，保留的六条按概率从高到低排，第一条就是首选。06、07 全部 5,126,340 个动作，没有一个例外 [C80]。所以这处“错”等于没改 [C81]。12 月的合成账本把次序打乱过，那时能查出 [C83]。
- **后果：** 它一不过，程序就跳过了接标签后的五项比较 [N05]。
- **补核：** 原记录照旧写“不过”，没有改。另换两处真会改变结果的错，核对程序都查出来了，一处改动 2,915 窗，一处改动 2,425 窗，与另数的窗数相同 [C82]。跳过的五项用原来的代码补做，前四项过 [C50]，第五项没过 [C85]。

**第五项没过，也是我的检查写错了。** 要核的是：三秒终点误差标明“描述用”，不进统计。我的写法是在统计结果里找“endpoint”这个词。可统计结果里本来就有一栏叫 `endpoints`，说的是主要、次要统计终点，和三秒误差无关 [C86]。所以这条检查每次都会不过。以前没有发现，是因为从来没有跑到过这一步 [N05]。

- 原记录照旧写“不过”，没有改。
- 改成按字段名逐个查，五条全过 [C87]；造的五种错全被拒 [C88]。
- 最硬的凭据是这两条：第一版里没有三秒误差；两版的统计结果逐字节相同 [C89][C90]。

**键比较器（新写）：** 自己逐窗读 MTR 建好的输入，和场景清单、AutoBot 键清单、Wayformer 窗口表两个方向比；只向外出个数；有一处不同就停，不取交集 [C28]。开发集 2,915 窗一次跑通，和四份清单比，多、少、重复、不合格全是 0；造了 15 种坏例和 3 种该拒的配置，都被查出或拒绝 [C44][C45]。

**加答一问：接标签时多留 N6 起点上的逐替换增益** [C71]。能做，试验版在开发集上用造的标签跑过整套 [C72]。留出规模推算，每种装批（三颗）约 0.8 分钟，两种共约 1.6 分钟 [C73][N03]；硬盘 239 MB，内存 7.2 GB [C74]。它坏了只记缺，不连累主件 [C75]。算法和口径页要写明的三处，在更正版走查第四节末尾。

- 正式留出模式现在一律拒绝，要放行件点名清单摘要才开 [N05]。
- 留出账本的严格数值界、供体重选还没写进接标签程序；要等口径页定稿 [N06]。

## 六　07 的两种写回对照

**跑完了。** 100 窗，143,158 个替换动作；两遍跑出的数逐项相同 [C36]。

|更正件第三节要的量|07|
|---|---|
|首选换成另一条的动作|**22 个**，占 0.015% [C37]|
|有这种动作的窗|8 窗，占 8% [C38]|
|没换时，首选的 30 帧平均位移|中位 0.0002 毫米，第 99 百分位 0.3，最大 4.6；超过 1 毫米的 909 个 [C39]|
|换了时，新旧首选的 30 帧平均位移|中位 174 毫米，最大 394；全部超过 10 毫米 [C40]|
|每窗最大位移，算全部动作|中位 0.016 毫米，最大 394；超过 1 毫米的 15 窗 [C41]|
|每窗最大位移，去掉换了首选的动作|中位 0.016 毫米，最大 4.6；超过 1 毫米的 10 窗 [C42]|

- **怎么读：** 在替换动作里，次序带来的底噪几乎全在那 22 个换了首选的动作上。去掉它们，每窗事后上界因次序而变的量不超过 4.7 毫米 [N04]。这是 07 一颗、登记的 100 窗，不外推到另两颗 [N04]。
- 输入本来就一样的 7,818 个动作，两种写回的输出一点不差 [C43]。所以上表的差不是重跑噪声 [N04]。
- 若看全部 64 条候选里动得最多的那一条，超过 1 毫米的有 7,671 个动作 [C43]。最大的一个动了 914 毫米，而那次首选只动了 0.33 毫米 [C46]。

更正件第三节的四项汇总已写进程序：切换的动作占多少，有切换的窗占多少，切换与没切换分开报位移，每窗最大位移一次算全部、一次去掉切换 [C29]。第五项要等评分以后，用已存的私有记录算 [N05]。原位写回那份账不拿去打分 [N05]。

## 七　08

|核对|结果|
|---|---|
|作业齐全、批内位置和组成、造的未来字段不改输出|过 [C59]|
|两张卡对照|正式账和证书账各 18,832 个动作，逐字节相同 [C60]|
|换批大小，两种比法|各有 15 个动作超过 1 毫米，最大 23.5 毫米；首选和保留的六条都没变 [C62]。**超线**，查因五条全过，原因是单精度舍入，被选折线那一步放大 [C61]|
|2,915 窗原生输入，单独跑和同批跑|2 窗超过 1 毫米，最大 19.7 毫米；首选没变 [C63]。**超线**，查因五条全过，原因相同 [C64][C65]|

单独跑那一处要两句一起读：**原因查明，是单精度舍入** [C65]；**实现差异没有排除**，原因只是舍入时，也有可能出现这种读数 [C66]。只换注意力函数、仍用单精度时，9 个超过 0.1 毫米的窗里有 5 个再次超过，4 个窗的折线选择变了 [C66]。这个写法和 07 那次相同 [N05]。

1 毫米线没有动，照“超线”登记 [N05]。照你给 06、07 的处置办法进生产 [N04]。

**检查点取哪一个，早就写定了。** 三颗都用第 40 轮跑完时的检查点，不按损失挑，也不按早期评估挑 [C30]。08 这一份的摘要是 `1a24fe93…e3db`，全文在 `kit08\CHECKPOINT_08.json` [C31]。这就满足了主线总表（二）给“06、07 先评”加的第二个条件 [N04]。

**放行件写明了这两份作业摘要，** 生产程序逐字核对，少一个就不起 [C32]。启动只发了一次：

- 正式账 `prod_formal_s08.json`：`2bb62b00d0cd53021110247e7554a3783c9fe3473757f1905b50265e4eef7a8f` [C33]
- 证书账 `prod_certificate_s08.json`：`511899aa3164664e77698a056febb56126230a7692dc47e0e2c4779e346dfa7c` [C34]

## 八　我这边的错，照实报

1. **118 上有一条搜索跑出了范围。** 12 月 25 日 18:26，我的一个脚本路径变量是空的，于是从我的主目录往下找，连 Lab Drive 挂载一起走了约 4 分钟 [N05]。它会列出目录名，只打开 `.py` 文件；没有写，没有改，没有删 [N05]。18:34 我去看时它已经不在了 [C35]。**因此我不能保证它没有列到留出目录的名字。** 输出里“heldout”“7b”“dev_labels”“autobot”一个也没有 [N05]。以后脚本里的路径变量先判空 [N02]。
2. **上次走查里“还缺一个程序”写错了**，见第五节。
3. **`windows_over` 这个读数名不副实**，见第一节问 3。
4. **07 写回对照开跑时有一行摘要报不符。** 查过：是同一份名单，两边只差排版，内容逐项相同 [N05]。我的启动脚本没有因此停下，这是脚本的毛病 [N05]。
5. **08 单独跑那项查因发了三次才成。** 第一次文件夹名写错，没有启动；第二次两遍前向跑完，汇总步停下，因为脚本里留着 07 的窗数；第三次才出结果 [N05]。第二次的文件夹留着没动；三遍前向的结果文件，两回的摘要都相同 [N05]。
6. **241 的 `/tmp` 里多了我的两个小文件。** 12 月 25 日 21:36 量硬盘时落的，各 1,109 字节，只有进程号和读写字节数；按规矩该放在我自己的目录里 [N05]。文件名是 `cl829_s1_3123731` 和 `cl829_s2_3123731`，没有删，等你点头。
7. **处置件在 241 上的试跑，第一次没跑起来。** 启动脚本漏了一条程序路径，一开始就停，没有产生结果；补上后另开文件夹重跑，两颗都过 [N05]。
8. **我把自己定的一条空间线放宽过一次。** 我的部署工具在 `/home` 剩余不到 250 GiB 时拒绝写。N6 试跑部署时只剩约 246 GiB，我改成 230 GiB 才放上去，写进去的只有程序文件 [N05]。230 是全量演练一直用的那条线 [N05]。
9. **整程核对里我写错了两处**：一处自测不适合真账本，一条检查找错了词。见第五节。

## 九　要谁做什么

|件|谁|
|---|---|
|签两句：打乱次序超线、装批差异（06、07）|主线总表（二）答读法后，负责人签|
|留出条件第 2 条的新写法|负责人点头|
|四次读取，逐次签|负责人。上面都齐了再请|
|删 241 `/tmp` 里我的那两个小文件|负责人点头|

本件不请求开标签 [N01]。

```claims
C01 | sha | T5\cl_mainline_mtr_nuplan_dev_20261225\CORRECTION_01_ORDER_READING_20261225.md | 8d638fd8caa3b9e0d82a22c4df07c8d2c14e9381752f48ad2e568aeca5354bce
C02 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_ordercases_read2.txt | regex ^CASE06 aee6a20420 D slot 9 .* max 1157\.3092 at cand 56 frame 30 p 0\.000000 rank 64 kept 0 .* first 1->1 .* scored mean 0\.1227 .*LARGEST$ | exactly 1
C03 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_ordercases_read2.txt | regex ^CASE07 6a728857cb D slot 16 .* max 629\.6777 at cand 58 frame 30 p 0\.000000 rank 64 kept 0 .* first 38->38 .* scored mean 0\.3015 .*LARGEST$ | exactly 1
C04 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_ordercases_read2.txt | regex ^CASE06 (?!.*LARGEST) | exactly 14
C05 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_ordercases_read2.txt | regex ^CASE07 (?!.*LARGEST) | exactly 13
C06 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_near_extra.txt | regex ^TOP1 0[67] .*"worst_order_mean_shift_mm" | exactly 2
C07 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_listdig_02.txt | regex ^MAP_TIES .*"A": ."exact": ."groups": 13661, "groups_that_change_input": 12756, .*"windows_that_change_input": 2496.*"groups_that_change_input": 18028, .*"windows_that_change_input": 2769 | exactly 1
C08 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_apply_20261212\DELIVERY_CL1017_20_PREP_ITEMS_20261212.md | 28 | contains "## 3 另外补的一样：留出施加"
C09 | output | T5\cl1332_mtr_nuplan_118\exec\score_gates\ORDER_LIST_KINDS.txt | regex ^ORDER_LIST f2450491.* windows 100 actions 3200 largest action number 31 same list in every window True native 100$ | exactly 1
C10 | line | T5\cl1332_mtr_nuplan_118\exec\score_gates\gate_evidence_mtr.py | 278 | contains "over=over[:200]"
C11 | line | T5\cl1332_mtr_nuplan_118\exec\score_gates\remote\read_facts.sh | 15 | contains "windows_over=len({r['window'] for r in d['over']})"
C12 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_spread_01.txt | regex ^SPREAD 06 ."by_count": ."0": 47, "1-16": 8, "112-128": 10, "17-64": 14, "65-111": 21.*"over": 3850, "share_in_top10": 0\.3223.*"windows_first_choice_over_1mm_or_switched": 15,.*"windows_with_over": 53 | exactly 1
C13 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_spread_01.txt | regex ^SPREAD 07 ."by_count": ."0": 50, "1-16": 6, "112-128": 12, "17-64": 15, "65-111": 17.*"over": 3781, "share_in_top10": 0\.3268.*"windows_first_choice_over_1mm_or_switched": 12,.*"windows_with_over": 50 | exactly 1
C14 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_listdig_02.txt | regex ^MAP_TIES .*"actions_exact": 2046010, .*"actions_near": 2557474, .*"windows_exact_any": 2530, .*"windows_near_any": 2909 | exactly 1
C15 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_listdig_02.txt | regex ^MAP_TIES .*"C": ."windows_exact": 28, "windows_near": 31 | exactly 1
C16 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_listdig_02.txt | regex ^MAP_TIES .*"actions": 2563170, .*"polylines": 2238720, .*"listed_actions": 3200, .*"M1": true, "M2": true, "M3": true, "M4": true, "M5": true.*"status": "pass" | exactly 1
C17 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\copy.log | regex ^COPIED prod_[a-z]+_s0[67] shards 2915  | exactly 4
C18 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\index_all.log | regex  INDEX_SAME [a-z]+_s0[67] [0-9a-f]{64}$ | exactly 4
C19 | output | T5\cl1332_mtr_nuplan_118\exec\site241\out\d03_scoring_r3_01.txt | regex ^FILES_OK 52$ | exactly 1
C20 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\small_s06_b.log | regex ^REHEARSAL PASS 60/60 \[\]$ | exactly 1
C21 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\small_s06_b.log | regex ^PASS R03 refused before the label file:  | exactly 36
C22 | output | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\test_desc_s06.txt | regex ^DESCRIPTIVE PASS 6/6$ | exactly 1
C23 | output | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\test_desc_s07.txt | regex ^DESCRIPTIVE PASS 6/6$ | exactly 1
C24 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\DIFF_vs_bound.diff | 90d8f1a280cf15a64217e9c6133ec4a4338c536a138d3bcefe7db98ff0d5e1a4
C25 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_dispositions_02.txt | regex ^DISPOSITIONS 20261006 PASS 16/16$ | exactly 1
C26 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_dispositions_02.txt | regex ^DISPOSITIONS 20261007 PASS 16/16$ | exactly 1
C27 | line | T5\cl_mainline_mtr_nuplan_dev_20261225\JUDGEMENT_MTR_NUPLAN_FOUR_ITEMS_20261225.md | 30 | contains "## 四　负责人签字的两句（定稿建议）"
C28 | sha | T5\cl1332_mtr_nuplan_118\exec\heldout_keys\pkg\compare_keys_mtr.py | 4b8aac598477169b9546aaaab83192b029a3e04e72a8d7e02720978df14e3de6
C29 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\writeback_mtr_r2.py | 851afc9fa19e50cdafa9bdd4e1173a4aa20028276df99fb641c2702c9ca2de32
C30 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 75 | contains "use the checkpoint at completion of epoch 40 of its predesignated run"
C31 | line | T5\cl1332_mtr_nuplan_118\exec\kit08\CHECKPOINT_08.json | 4 | contains "1a24fe936189e2e01b9f65b0784ec25d833649b3519f7b0ba3d1d0411840e3db"
C32 | line | T5\cl1332_mtr_nuplan_118\exec\kit08\make_set_r3.py | 307 | contains "sys.exit('REFUSED: the release does not name ' + k)"
C33 | sha | T5\cl1332_mtr_nuplan_118\exec\s08_seed\jobs\prod_formal_s08.json | 2bb62b00d0cd53021110247e7554a3783c9fe3473757f1905b50265e4eef7a8f
C34 | sha | T5\cl1332_mtr_nuplan_118\exec\s08_seed\jobs\prod_certificate_s08.json | 511899aa3164664e77698a056febb56126230a7692dc47e0e2c4779e346dfa7c
C35 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_wheregrep_02.txt | regex ^WHERE_END$ | exactly 1
C36 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_readwb_01.txt | regex ^WB07 same numbers in both runs True$ | exactly 1
C37 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_readwb_01.txt | regex ^READING switched 22$ | exactly 1
C38 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_readwb_01.txt | regex ^READING windows_with_switch 8$ | exactly 1
C39 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_readwb_01.txt | regex ^READING not_switched_mm ."max": 4\.6059.*"n": 143136, .*"over_1mm": 909 | exactly 1
C40 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_readwb_01.txt | regex ^READING switched_mm ."max": 394\.39.*"over_10mm": 22 | exactly 1
C41 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_readwb_01.txt | regex ^READING window_max_all_mm .*"over_1mm": 15 | exactly 1
C42 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_readwb_01.txt | regex ^READING window_max_without_switched_mm ."max": 4\.6059.*"over_1mm": 10 | exactly 1
C43 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_readwb_01.txt | regex ^WB07 r2 .*"over_1mm": 7671, .*"replacements": 143158, .*"unchanged_inputs": 7818, "unchanged_inputs_max_mm": 0\.0 | exactly 1
C44 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\keys.log | regex ^KEYS_TEST PASS  | exactly 1
C45 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\keys.log | regex ^PASS Q | exactly 20
C46 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_readwb_01.txt | regex ^WORST .*"max_xy_m": 0\.9136.*"scored_mean_mm": 0\.3286.*"top1_same": true | exactly 1
C47 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\chain.log | regex ^RESULT: FAIL SELFTEST top1 = kept position 0 is seen$ | exactly 1
C48 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\chain.log | regex ^ *\d+ PASS  | exactly 33
C49 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\chain.log | regex ^ *\d+ PASS A9 refuses  | exactly 5
C50 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\sup.log | regex ^ *\d+ PASS J[1-4]  | exactly 4
C51 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\chain.log | regex ^ *\d+ FIT_RECEIPT \d+ SUCCESS 0 seconds  | exactly 3
C52 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\chain.log | regex ^ *\d+ COST [a-z]+ [a-z0-9_]*good rc 0 seconds  | exactly 3
C53 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\full_s06.log | regex ^REHEARSAL PASS 51/51 \[\]$ | exactly 1
C54 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\full_s06.log | regex ^PACKING_RECEIPT 55270a18e161d05f983f783f0fb9f826156647523d161fa15573b23c7dc2a505$ | exactly 1
C55 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\full_s07.log | regex ^REHEARSAL PASS 51/51 \[\]$ | exactly 1
C56 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\full_s07.log | regex ^PACKING_RECEIPT 94593ef5a523dd70ba0dfb484a8fd61850a28f092e66b9d811848cd41f3bf711$ | exactly 1
C57 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\disp_s06.log | regex ^DISPOSITIONS 20261006 PASS 16/16$ | exactly 1
C58 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\disp_s07.log | regex ^DISPOSITIONS 20261007 PASS 16/16$ | exactly 1
C59 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s08_judge_read13.txt | regex ^PASS K[158]  | exactly 3
C60 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s08_checks_read_13.txt | regex ^PASS K4[fc] equal 18832 of 18832$ | exactly 2
C61 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s08_checks_read_13.txt | regex ^VERDICT cause established: single-precision rounding, amplified by map selection$ | exactly 2
C62 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s08_judge_read13.txt | regex ^PAIR K6[ab] .* top1 0 keptset 0 .* >1mm 15$ | exactly 2
C63 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s08_judge_read13.txt | regex ^PAIR K7 alone_vs_[fl][a-z_]*_batch .*top1 0 keptset 0 >0\.1mm 9 >1mm 2$ | exactly 2
C64 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_k7read_a02_01.txt | regex ^PASS F[1-5]$ | exactly 5
C65 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_k7read_a02_01.txt | regex ^VERDICT cause established: single-precision rounding, amplified by map selection$ | exactly 1
C66 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_k7read_a02_01.txt | regex ^FACT control: 5 of 9 listed windows above 0\.1 mm again, 0 other windows above 0\.1 mm, map selection changed by the functions alone in 4 windows$ | exactly 1
C67 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s08_start_prod_01.txt | regex ^2026-12-25T21:50:56\+08:00 start prod_formal_s08 waits 0 failures 0 second_card_mib 0$ | exactly 1
C68 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_prod08_formal_end_01.txt | regex ^2026-12-26T01:20:54\+08:00 end prod_formal_s08 rc 0$ | exactly 1
C69 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_prod08_formal_end_01.txt | regex ^RESULT ."actions": 2563170, .*"complete": true, .*"job": "prod_formal_s08", .*"labels_read": false, .*"missing": 0, .*"seconds": 12594\.9,  | exactly 1
C70 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_prod08_formal_end_01.txt | regex ^."event": "second_card", "free": true,  | exactly 1
C71 | sha | T5\cl_mainline_round_20261225_night\NOTE_TO_COORDINATOR_NUPLAN_THIRD_ORIGIN_20261225.md | e1c046e186748835f67f2524fb229daffe5dc6006fc87f7632cfa1a06216b707
C72 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\n6.log | regex ^RESULT PASS$ | exactly 1
C73 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\n6.log | regex ^ *[0-9]+ FACT item seconds, 4 workers:  | exactly 1
C74 | output | T5\cl1332_mtr_nuplan_118\exec\heldout_n6\CHECK_PC_03.txt | regex ^FACT gains 40 MB per ledger, 239 MB for six; Top-1 kept in memory 1\.19 GB per ledger, 7\.2 GB for six$ | exactly 1
C75 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\n6.log | regex ^ *[0-9]+ PASS S9 [a-z_]+: recorded as missing, the join ends, registered files unchanged  | exactly 2
C76 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\small_s06_b.log | regex ^PASS R1[3-6]  | exactly 9
C77 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\bundle_same.txt | regex ^DIFFERENT  | exactly 1
C78 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\sup2.log | regex ^RESULT: PASS$ | exactly 1
C79 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\chain.log | regex ^ *\d+ FAIL  | exactly 1
C80 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\kept.log | regex ^COUNT prod_formal_s0[67] windows 2915 actions 2563170 . kept position 0 is not the top-1 0  | exactly 2
C81 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\sup.log | regex ^ *\d+ PASS S1 the fault as first written changes nothing on this ledger  | exactly 1
C82 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\sup.log | regex ^ *\d+ PASS S[23] SELFTEST  | exactly 2
C83 | output | T5\cl1332_mtr_nuplan_118\exec\site241\out\c42_kept_01.txt | regex ^/home/thsxw/cl829_mtr_apply/run_04/WORLD\.log:53:PASS SELFTEST top1 = kept position 0 is seen . | exactly 1
C84 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_prod08_cert_0940.txt | regex ^."event": "progress", .*"actions": 1640120,  | exactly 1
C85 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\sup.log | regex ^ *\d+ FAIL J5 the endpoint numbers are marked descriptive and stay out of the statistics | exactly 1
C86 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\sup2.log | regex ^PASS T5 the word endpoint is a column name at one place only .*"join_r1_good": ..\.sentences\.endpoints | exactly 1
C87 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\sup2.log | regex ^PASS T[1-5]  | exactly 5
C88 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\sup2.log | regex ^PASS SELFTEST .* is refused  | exactly 5
C89 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\sup2.log | regex ^PASS T1 the first revision holds no endpoint error  | exactly 1
C90 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\sup2.log | regex ^PASS T2 the statistics of both revisions are the same bytes  | exactly 1
N01 | nocode | 分级、范围和文件关系
N02 | nocode | 我的安排或承诺
N03 | nocode | 还没有结果的事项；估算的依据写在同一行
N04 | nocode | 我的读法或判断
N05 | nocode | 由代码、明细和回执直接读出的事实
N06 | nocode | 等别人定的事项
```
