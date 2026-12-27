# MTR nuPlan 留出：走查答复（第 2 版）

Tier 3 - 这里若答错，留出那一次读取会漏存或中途停下，读完补不回；恢复途径：留出放行、构建、接标签都还没有批，本页只答问 [N01]。
Action: none

写于 2026-12-26 09:37，MTR nuPlan 会话（Claude Code）。答主线总表（二）的来件 [C01]，经统筹转交。负责人让我把没查到的几件查清 [C02]。没有进、没有列留出目录 [N02]。

**本件代替 `WALK_MTR_NUPLAN_HELDOUT_20261225.md`** [C80]。改了五处：

- **更正一处错误。** 上一版说施加程序“没有写”，错了。它 12 月 12 日就交付过 [C61]，这次在开发集上整程跑到底，结果核对过 [C81]；我自己的核对里有两处写错，见第五节。
- 当时真没有的 MTR 版键比较器，12 月 25 日写好并在开发集上试过 [C82]。
- 接标签程序第 2 版多存三秒终点误差 [C83]，其余字段逐字节不变 [C84]。
- 写进了主线总表（二）对第八节四问的答复 [C85]。
- **加答一问：** N6 起点上的逐替换增益，能做 [C94]。见第四节末尾。

## 先看四条

1. **两次留出构建绑的是同一份场景清单**，摘要 `f0e4b74d…` [C07][C09][C10]。总体是 243 段录制、243 个车日、4,817 窗 [C19][C20][C21]。
2. **证书做全量会决定留出的日期。** 只用 118 的 GPU1，从 08 的开发集核对到留出证书账跑完，要 93 到 192 小时，合 3.9 到 8.0 天 [C44]。这是按开发集实测外推的，不含签字、评分和拟合 [N03]。
3. **接标签程序还要再改一次。** 每个动作在校准起点上的误差、三秒终点误差已经会存 [C23][C29]。各臂的加权和六条最小两个指标、供体重选还没有 [N06]；N6 起点那一项有了试验版 [C95]。补算加起来每套账约 7 分钟 [C34]，不是时间问题 [N03]。
4. **程序都有了，整程在开发集上跑到底，结果核对过。** 盲拟合、施加、逐窗重算、接标签，三颗一起 [C81]。输入是真的，标签是造的；06、07 用真账本，08 的账当时还没有，用 06 的分片换身份代替 [N05]。还差的是：用真实留出账本、合成标签，由正式启动器跑一遍全量 [N06]。那要等留出账出来。

## 一　没查到的三件

|问|答|
|---|---|
|开发集全量输入是哪份程序|`build_dev_inputs.py`，摘要 `5287d048b3225b1b8057ac62f489ffeacab11444411948754f13a48fcac03599` [C03][C73]。它调用已验收的单窗程序 `run_raw_window.py` [C68]|
|在哪台机器建|241，6 个进程，526 秒，不用显卡 [C04][C17]|
|放在哪里|`/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/` [C05]。每窗清单摘要 `9f42cd58…` [C06]|
|留出场景清单摘要|`f0e4b74d…`，完整值在 C07 那一行 [C07]|
|两次构建绑的是不是同一份|是。Wayformer 的构建把 AutoBot 的构建回执 `332ce77c…` 写死在程序里 [C08][C09]，再从回执里取清单摘要核对 [C10]。Wayformer 自己的回执没有重抄这个摘要 [N05]|
|现在是否仍在 241|没有查，留到放行材料里核 [N06]|
|AutoBot 留出构建用时|243 上转换 2 小时 59 分 [C11]；241 上建 H5 和核对 6 小时 56 分，内含两遍 [C12]；建缓存 1 小时 33 分 [C13]|
|Wayformer 留出构建用时|12 月 22 日 12:47 到 14:17，约 1.5 小时 [C14]；比对到 14:44 结束，144,510 个掩码位全部相符 [C15][C16]|
|MTR 开发集建输入实测|526 秒 [C17]；拆开的留出版程序在开发集上重建一遍 428 秒 [C18]|

MTR 留出建输入推算 12 到 14 分钟 [N03]。所以建议件里“构建要按天计就改主意”的情形不会出现 [C63]。

## 二　候选稿的六问

**1. 窗口是否相同。** 构建程序逐键做两个方向的比对，对象是 AutoBot 留出缓存的键 [C22]。现在只能说两边用的是同一份清单；逐键的结果要等放行后建出来才有 [N06]。

**2. 每一步在哪、多久。** 见第六节的表。

**3. 接标签程序存什么、要改哪几行。** 见第四节的表。

**4. 开标签后会停的规则。** 见第五节的表。

**5. 盲终拟合用哪台、哪个设备。** AutoBot 和 Wayformer 都用 241 的 GPU0 [C48][C50]。MTR 的包是同一套监督程序，设备由绑定文件指定，还没有填 [C51]。我建议也填 241 GPU0，三个模型就一致 [N04]。

**6. 证书卡时。** 全量三颗 60.6 到 135.2 小时 [C43]。备选（只做原生输入和 S 选中的动作）三颗只要 7 到 16 分钟前向 [C45]。负责人已定做全量 [C66]，下文按全量排。

## 三　建议件的三问

- **程序和主机**：见第一节。
- **清单摘要**：见第一节。
- **资格掩码由谁算。** MTR 的构建进程不算 30 位掩码，因为未来帧在内存里就丢掉了 [N05]。掩码已经由两条独立的路算过，AutoBot 构建一次，Wayformer 比对一次，差 0 位 [C16]。我建议 MTR 只拿自己的键与无标签的资格键清单 `a81ef6cd…` 做两个方向的比对 [C60][N04]。这份清单要在放行件里点名 [N04]。
- **接标签时真值从哪来。** 现在的程序写死为 AutoBot 留出 H5，摘要 `41f9583d…` [C64]。请在口径页里写明这一份 [N04]。

**有一处请定。** 条件第 2 条要“同一份生成程序（按摘要）”。留出版程序的摘要必然不同：开发集那份要读开发集缓存，留出版还多了丢未来帧和查放行件两步 [N05]。相同的是里面的单窗程序和绑定的包；开发集 2,915 窗重建，逐窗相同 [C18]。主线总表（二）同意改写，新写法是“同一份单窗程序和绑定包（按摘要）；留出版外壳先在开发集 2,915 窗上全量重建，逐窗逐字节相同才用” [C85]。**这改的是负责人已同意的一条，等负责人点头** [N06]。

## 四　留什么、同次算什么

“行”指第 2 版 `join_mtr.py` 的行号，取自凭据 [N05]。

|项|现在|要改哪里|多用时间|
|---|---|---|---|
|逐动作 Top-1、六条最小、加权三种误差；换赢家时原生赢家的误差|已存，两种装批都有 [C23]|不改|0|
|每个替换动作在校准起点上的误差|已存，删除动作也有 [C23][C29]|不改。运算次序见表下|0|
|逐动作三秒终点误差，标“描述用”|已存，删除动作也有 [C23][C83]|不改|不到 0.1 分钟 [C34]|
|S0 平方误差和|没有|第 39 行加一列，第 243 行旁加一句，每窗一个数 [C23][C83]|可忽略 [N03]|
|各臂的 Top-1 ADE、三秒终点误差|已存，只有正式账 [C24][C25][C86]|第 245 行起改成两种装批都算|约 0.1 分钟 [N03]|
|各臂的加权、六条最小误差|没有 [N06]|第 249 行起 [C24]|同上|
|两个终点在另三个指标下的值与带|没有|第 344 行起的统计段按指标循环 [C40]|标签合上后能重跑 [C40]|
|留出集跨种子照搬（六个有向对）|没有，但所需逐动作误差已存|另写读数，读后可算 [N05]|0|
|E[H_C]、E[AM]、三项拆分|没有，所需标量已存 [C23][C26]|另写读数，读后可算 [N05]|0|
|供体重选，含每窗每抽赢家的动作键。校准尺度一遍，原生尺度一遍|没有。标签合上后补不了|第 454 行清内存之前加一段 [C27]|每种装批（三颗）3.4 加 3.3 分钟 [C33][C74]|
|AM′ 强制替换供体对照|没有。同上|与上一行同一段|已含在 3.4 分钟里 [C33]|
|双向照搬损失拆分 D_e、D_δ|没有。同上|同一段。三颗的账本随时可读，标签还在内存|不到 0.1 分钟 [C34]|
|N6 起点上的逐替换增益（新加）[C94]|试验版写好了 [C95]|封存之后、清内存之前加一段|每种装批（三颗）约 0.8 分钟，见节末|
|S 的出手标志与所选键|已存 [C26]|不改|0|
|N6 出手标志、三个决策量、F0、难度分数|除 F0 外都在动作包里，直接读，或由存下的轨迹算 [C93]|F0 在施加程序里加一个数组，不碰标签 [N04]|0|
|证书全量|已支持 [C25]|各臂要补，见上|第六节|
|严格数值界|没有。主线总表（二）答：做 [C87]|加一段|六套账约 66 分钟 [C46]|

- **时间的来历：** 用留出的窗数和动作数在本机单进程计时，N6 那一项以外的补算，每种装批（三颗）6.8 分钟，两种共 13.5 分钟 [C34]。用合成数字计时，不是在 241 上跑的 [N02]。
- **失败隔离：** 主件先封存 [C28]，补项放在它后面，每项各自捕错，只记缺，不二读。第 454 行清内存要移到补项之后 [C27]。
- **三秒终点误差照留：** 负责人 13:43 已同意留四个指标的逐动作误差 [C78][C79]，候选稿第三节列的第四个就是它 [C32]。Wayformer 补充计划里“无逐动作 FDE 长期副本”那一句 [C31] 对 MTR 不套用，口径页里要写明 [N04]。
- **运算次序：** Wayformer 写明保持 C + (V − P) [C30]。MTR 现在算的是 V − (P − C) [C29]，冻结的 S 也这样定义，程序逐位核对 [C71]。两者只差舍入 [N03]。主线总表（二）同意 MTR 保持现状，在口径页写一句 [C88]。
- **严格数值界：** 标签合上后补不了 [C62]，已定要做 [C87]，代价约一小时；失败只记缺 [N03]。
- **补项不重读账本。** 首选轨迹在开标签之前、核对账本那一遍就存进内存，补项从那里取。六套账共 7.2 GB 内存，不落盘 [C96]。
- 以上各项都标“补充分析，非登记终点”。

**新加的一项：N6 起点上的逐替换增益** [C94]

能做。试验版接在接标签第 2 版后面，已在开发集上用造的标签跑过整套 [C95][C97]。

|问|答|
|---|---|
|怎么算|起点取 N6 冻结的实际输出：出手的窗是校准输出减去 N6 的步，不出手的窗就是校准输出。每个合法替换一个数：起点误差，减去“起点加上（替换后首选减原生首选）”的误差 [C95]|
|两个汇总|每窗最好的一个，不低于零；S 选中的那个，带符号，S 不出手记零。照登记的窗、录制、车日三层等权，逐颗和三颗平均都报，两种带都算 [C98]|
|多用多少时间|每种装批（三颗）约 0.8 分钟，两种共约 1.6 分钟。241 上 324 窗、4 个进程实测，按动作数推算到留出规模 [C99][N03]|
|多用多少空间|硬盘 239 MB（六套）[C96]；内存 7.2 GB，就是上面那份首选轨迹，和别的补项共用 [C96]|
|不出手的窗，是不是逐个等于校准起点那一组|是，逐位相同：1130 个“N6 不出手、又有合法替换”的窗次全部相同 [C100]|
|该失败的例子|把位移取成相对校准输出的差，同样这 1130 个窗全部查出 [C101]|
|它坏了会不会连累主件|不会。造了两种故障：中途报错、进程死掉。两次都只记缺，登记文件逐字节不变 [C102][C103]|

口径页里有三处要写明 [N04]：

1. **没有合法替换的窗记零，留在分母里。** 校准菜单计划 v1 就是这样定的 [C104]；来件没有写这一句。
2. **运算次序用 V − (P − 起点)。** 这和现存校准起点那一列一致 [C29]，“逐个相等”才能做到逐位相等。换成 C + (V − P)，只能在舍入以内相等 [N03]。
3. **两种装批都算。** 证书那套也从正式账冻结的 N6 输出出发，原生首选也取正式账的，与现存校准起点那一列同一做法 [N05]。

试验版只为答这一问。正式的第 3 版等口径页定稿，和其他补项一起写 [N07]。

## 五　开标签之后会停下的

|会停的情形|停了会怎样|不碰标签能不能先查|
|---|---|---|
|标签文件摘要不对|在打开之前就查，拒绝，不读标签 [C38]|放行当天查|
|某窗的标签数组形状不对 [C36]|整次失败，读取已用掉|只看形状要打开标签文件，放行前不做；AutoBot 和 Wayformer 的比对已逐窗读过同一批窗的掩码 [C16]|
|读到的窗数与动作包不符 [C37]|整次失败|能。键表在开标签前两边对过 [C22]|
|30 帧不全有效|不停。该窗记缺，相关对比写成不可用|已查：4,817 窗全部合格，部分排除 0，两条路的掩码逐位相同 [C16][C20][C75]|
|录制与车日分组不一致 [C39]|该对比写成不可用|能。用真实动作包配合成标签先跑一遍 [N07]|
|进程被终止、写盘失败|封存之前发生，标签白读|能。先在 241 上用合成标签跑满 4,817 窗，量内存和空间 [N07]|
|读账本时 Lab Drive 断线|同上|能避免。接标签前把六套账拷到 241 本机盘；按 118 在 12 月 25 日的读速推算 7.8 小时 [C47]|
|统计段出错|不要紧。标量已封存，可不碰标签重跑 [C40]|—|
|“正向并列须为零”这一类规则 [C41]|主程序里没有这条规则 [N05]。后加的读数若用到，只记缺，不让整次停|能。数出首选轨迹完全相同的替换动作。开发集上 06、07 都数过，是 0 [C76][C77]；留出账出来后照数 [N07]|

接标签程序第 1 版用合成数据演练过，55 项全过 [C67]；第 2 版这次在开发集全部窗上跑过（06、07 真账本，08 替身），结果和另算的一致 [C81]。正式模式现在一律拒绝 [C35]。**还没有做过的：** 用真实留出账本、真实动作包、合成标签，由正式启动器跑一遍全量。这一行不补，不能批接标签 [N06]。

**整程里有一处自测没过，查明了** [C105]。它故意把首选改用“保留六条里的第一条”，看核对程序查不查得出。真账本里那一条本来就是首选，06、07 全部动作无一例外 [C106]，所以等于没改。另换两处真的错，都查出来了 [C107]；因它停下而跳过的五项比较也补做了，前四项过 [C108]，第五项没过 [C110]。

**第五项没过，是我的检查找错了词** [C110]。它在统计结果里找“endpoint”，而那里本来就有一栏叫 `endpoints`，说的是主要、次要统计终点。改成按字段名查以后，五条全过，造的五种错全被拒 [C111][C112]。

留出那次的核对，要用改对后的这两处，不再用原来的写法 [N04]。

## 六　从 08 检查点到接标签

|步|主机|用时|依据|
|---|---|---|---|
|08 开发集：核对、两套账、比较、查因|118 GPU1|19.5 到 36.0 小时|按 06、07 实测 [C42]|
|三颗评分、Δ_MTR 锁定|241 CPU|见评分申请|另件|
|第一轮策略|241 GPU1|约 13.8 小时|Wayformer 实测 [C52][C72]|
|三颗盲终拟合|241 GPU0|每颗约 15 分钟|Wayformer 实测 [C49]|
|留出放行、口径页签字|—|没有估|[N06]|
|留出建输入、键比对|241 CPU|约 15 分钟|推算 [N03]|
|留出正式账三颗|118 GPU1|12.6 到 20.4 小时|外推 [C43]|
|施加，得到动作包|241 CPU|约 75 分钟|开发集实测，按动作数推算 [C109][N03]|
|留出证书账三颗|118 GPU1|60.6 到 135.2 小时|外推 [C43]|
|两种装批超过 1 mm 的查因|118|29.3 到 43.1 小时|外推 [C43]。解释之前要做，不挡接标签 [N05]|
|六套账拷到 241|241|约 7.8 小时|按 118 在 12 月 25 日的读速推算 [C47]|
|接标签和同次计算|241 CPU|约 50 分钟|开发集实测，按动作数推算 [C113][N03]。供体重选、严格数值界和 N6 那一项另加|

外推的下限取 06（独占一张卡），上限取 07（与别人共用）。118 的两张卡现在都有别人的进程，请按上限排 [N03]。

## 七　放行前要绑定的四项

登记要求四项的版本和摘要在放行前绑定 [C53]，重建对照用的开发集子集和不一致时的处置也要预先写定 [C69]。

|项|现有的|状态|
|---|---|---|
|录制到锚点的枚举器|沿用 AutoBot 和 Wayformer 的冻结枚举证据，身份摘要 `5446e179…` [C54]|有|
|时间网格与场景配置|`config/anchor_grid_v1.json`，摘要 `abf3d93a…` [C55]；场景配置在事实文件 `4d318e7a…` 里 [C56]|有|
|键的序列化|在留出构建程序 `a31b3664…` 里 [C57]；第 2 版 `e80b51ee…` 多一个逐窗相同的总判断，只做过接口测试 [C59]|第 2 版要先在开发集上全量重建，等条件第 2 条的新写法点头|
|独立覆盖比较器|MTR 版 `compare_keys_mtr.py`，`4b8aac59…` [C89]。Wayformer 用的是 `b8e96f57…` [C58]|有。它自己逐窗读 MTR 的输入，不引用构建程序；开发集上试过 [C82]|

开发集子集我建议就用全部 2,915 窗：只要约 7 分钟 [C18]，不用另选子集。有一窗不同就停下报负责人 [N04]。没有放行件时，构建程序拒绝运行 [C65]。

## 八　上次的四问，现在到哪一步

|问|主线总表（二）的答复 [C85][C87][C90][C91]|现在|
|---|---|---|
|条件第 2 条的写法|同意改|等负责人点头 [N06]|
|严格数值界|做|程序还没加，等口径页定稿一起改 [N06]|
|证书账用 118 两张卡|科学上可以。每颗先在固定样本上证明两张卡逐位相同；按整窗分卡并记下是哪张卡；正式账仍在一张卡|06 有 [C70]。08 在 12 月 25 日补上了，18,832 个动作两张卡全同 [C92]。**07 还没有**，要用一次 GPU0 [N06]|
|登录 241 做这些准备|无异议|统筹已批，已做，只碰开发集 [N05]|

## 九　还差什么才能请留出放行

1. 负责人对条件第 2 条新写法点头。
2. 第 2 版构建程序在开发集 2,915 窗上全量重建，逐窗相同。点头之后就跑，约 7 分钟 [C18]。
3. 07 的两张卡对照。
4. 口径页定稿；然后接标签程序出第 3 版，把供体重选、各臂另两个指标、严格数值界、N6 起点这一项一次加齐 [N07]。
5. 三颗开发集评分齐，Δ_MTR 锁定，三个策略在全部开发集上终拟合并冻结 [N05]。

SUPERSEDED-OK WALK_MTR_NUPLAN_HELDOUT_20261225.md 绑它的摘要，只为说明本件代替的是哪一份；内容以本件为准 [N01]

```claims
C01 | sha | T5\cl_mainline_round_20261225_pm\NOTE_TO_MTR_NUPLAN_SESSION_HELDOUT_20261225.md | 3265a49482515c1f6906cac9e2dd10a35014599c69cdc40c336842b7549d1428
C02 | line | T5\cl_mainline_owner_20261225\OWNER_ROUND_APPROVALS_1423_20261225.txt | 8 | contains "同意，未查到的就让MTR nuPlan会话查一下"
C03 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\DELIVERY_CL1017_20_DEV_INPUT_20261212.md | 36 | contains "5287d048b3225b1b8057ac62f489ffeacab11444411948754f13a48fcac03599"
C04 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\DELIVERY_CL1017_20_DEV_INPUT_20261212.md | 38 | contains "241 上用 6 个进程"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\DELIVERY_CL1017_20_DEV_INPUT_20261212.md | 29 | contains "位置：`/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/`"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\DELIVERY_CL1017_20_DEV_INPUT_20261212.md | 33 | contains "9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931 [C11]"
C07 | line | T5\cl1330_keyan10\wf\approval22\issue13_r3\INDEX13.json | 832 | contains ""manifest_sha256": "f0e4b74dc1b6413456e050477a3d4462c5fa4ee5739e1c14b5b1ebe1ef35d0c8""
C08 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 60 | contains "332ce77cf38500845624132fe1251fbfdbc921e83f6e0c2a20249b54abcd0721"
C09 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\reference241.py | 12 | contains "CL999C=('332ce77cf38500845624132fe1251fbfdbc921e83f6e0c2a20249b54abcd0721'"
C10 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\reference241.py | 32 | contains "manifest=parse(files['manifest'],r['input_manifest_sha256'])['scenes']"
C11 | line | T5\cl999_heldout_protected_build_prep\exec_build\REPORT_CL999C.md | 43 | contains "共 2 小时 59 分 12 秒"
C12 | line | T5\cl999_heldout_protected_build_prep\exec_build\REPORT_CL999C.md | 69 | contains "共 6 小时 55 分 39 秒"
C13 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\REPORT_CL999D.md | 51 | contains "01:11:03 开始，02:43:52 结束"
C14 | line | T5\cl_mainline_operations_20261222\WF7B241_BUILD_RECEIPT_20261222.md | 11 | contains "原结束时标对应 14:17:18"
C15 | line | T5\cl_mainline_operations_20261222\WF7B241_COMPARE_RECEIPT_20261222_r3.md | 9 | contains "原站比对结束于 14:44:45"
C16 | line | T5\cl_mainline_operations_20261222\WF7B241_COMPARE_RECEIPT_20261222_r3.md | 11 | contains "144510 位实比通过"
C17 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\runs\from_241_all_01\all_01\RESULT.json | regex "seconds": 526\.4, | exactly 1
C18 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_heldout_prep_20261212\records\check_split_241_out.txt | regex ^.*"seconds": 428\.3, "windows": 2915, .*$ | exactly 1
C19 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 36 | contains ""input_manifest_recordings": 243"
C20 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 48 | contains ""qualified": 4817"
C21 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\reference241.py | 97 | contains "len(roster)==243 and"
C22 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_heldout_prep_20261212\tools\build_inputs_split.py | 188 | contains "ours[:14] == theirs[:14] and sorted(ours) == sorted(theirs)"
C23 | line | T5\cl1332_mtr_nuplan_118\exec\heldout_chain\join_r2\code\join_mtr.py | 39 | contains "SCALARS = ('top1_ade_mm', 'minade_mm', 'weighted_ade_mm', 'native_winner_ade_mm', 'calibrated_top1_ade_mm', 'top1_endpoint_3s_mm')"
C24 | line | T5\cl1332_mtr_nuplan_118\exec\heldout_chain\join_r2\code\join_mtr.py | 249 | contains "arms = {name: ade(value, y) if np.isfinite(value).all() else math.nan"
C25 | line | T5\cl1332_mtr_nuplan_118\exec\heldout_chain\join_r2\code\join_mtr.py | 245 | contains "if packing == 'formal':"
C26 | line | T5\cl1332_mtr_nuplan_118\exec\heldout_chain\join_r2\code\join_mtr.py | 195 | contains "s_acted=bool(a['S_acted'][e]), arms=arms"
C27 | line | T5\cl1332_mtr_nuplan_118\exec\heldout_chain\join_r2\code\join_mtr.py | 454 | contains "_JOB.clear()"
C28 | line | T5\cl1332_mtr_nuplan_118\exec\heldout_chain\join_r2\code\join_mtr.py | 452 | contains "state['scores'] = priv.write('SCORES.json'"
C29 | line | T5\cl1332_mtr_nuplan_118\exec\heldout_chain\join_r2\code\join_mtr.py | 242 | contains "out[4, i] = ade(Y - corr, y)"
C30 | line | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_SUPPLEMENT_v2.md | 18 | contains "保持 C + (V − P) 的运算顺序"
C31 | line | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_SUPPLEMENT_v2.md | 22 | contains "无逐动作 FDE 长期副本"
C32 | line | T5\cl_mainline_mtr_nuplan_heldout_20261225\SCOPE_PAGE_MTR_NUPLAN_HELDOUT_20261225_DRAFT01.md | 41 | contains "三秒终点误差 [N03]；"
C33 | output | T5\cl1332_mtr_nuplan_118\exec\heldout_prep\TIME_SAME_PASS_PC.txt | regex ^donor redraw at the calibrated start, forced swap and winner keys: 3\.4 min$ | exactly 1
C34 | output | T5\cl1332_mtr_nuplan_118\exec\heldout_prep\TIME_SAME_PASS_PC.txt | regex ^replacements per window 1184; one ledger set, one process: 6\.8 min; both packings 13\.5 min$ | exactly 1
C35 | line | T5\cl1332_mtr_nuplan_118\exec\heldout_chain\join_r2\code\join_mtr.py | 38 | contains "REAL = None "
C36 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_label_join_20261212\r1\code\ho7b_join_reader.py | 286 | contains "raise Refused('future field shape')"
C37 | line | T5\cl1332_mtr_nuplan_118\exec\heldout_chain\join_r2\code\join_mtr.py | 431 | contains "raise RuntimeError('read count differs from the package')"
C38 | line | T5\cl1332_mtr_nuplan_118\exec\heldout_chain\join_r2\code\join_mtr.py | 472 | contains "code = 3 if state['opened'] else 2"
C39 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_label_join_20261212\r1\code\postlabel_analysis_mtr.py | 85 | contains "raise day.IntegrityError('duplicate window or inconsistent recording/day grouping')"
C40 | line | T5\cl1332_mtr_nuplan_118\exec\heldout_chain\join_r2\code\join_mtr.py | 345 | contains """"Everything that needs no label any more: from rows, scalars and the locked Delta.""""
C41 | line | T5\cl1329_keyan11\REPORT_T1_FAULT_CL176_20261225.md | 29 | contains "规则**：某窗的交换增益矩阵里"
C42 | output | T5\cl1332_mtr_nuplan_118\exec\heldout_prep\TIMELINE_01.txt | regex ^08 development on GPU1: checks 1\.8 h, formal 2\.2 to 3\.5 h, certificate 10\.4 to 23\.2 h, cause 5\.0 to 7\.4 h, together 19\.5 to 36\.0 h$ | exactly 1
C43 | output | T5\cl1332_mtr_nuplan_118\exec\heldout_prep\TIMELINE_01.txt | regex ^held-out, three seeds: formal 12\.6 to 20\.4 h, certificate 60\.6 to 135\.2 h, cause 29\.3 to 43\.1 h$ | exactly 1
C44 | output | T5\cl1332_mtr_nuplan_118\exec\heldout_prep\TIMELINE_01.txt | regex GPU1 only: 93 to 192 h, 3\.9 to 8\.0 days$ | exactly 1
C45 | output | T5\cl1332_mtr_nuplan_118\exec\heldout_prep\TIMELINE_01.txt | regex ^certificate for the native input .* three seeds 7 to 16 min$ | exactly 1
C46 | output | T5\cl1332_mtr_nuplan_118\exec\heldout_prep\TIMELINE_01.txt | regex six ledgers 66 min$ | exactly 1
C47 | output | T5\cl1332_mtr_nuplan_118\exec\heldout_prep\TIMELINE_01.txt | regex six held-out ledgers 533 GB 7\.8 h$ | exactly 1
C48 | line | T5\cl1330_keyan10\wf\WF241_RECEIPT_r2.md | 7 | contains "三颗均在 241 GPU0 完成盲拟合"
C49 | line | T5\cl1330_keyan10\wf\WF241_RECEIPT_r2.md | 13 | contains "\| wf20261006_a01 \| 20:36:06 \| 20:51:07 \| 901 秒 \|"
C50 | line | T5\cl984_heldout7b_blindfit_real_run\exec\REPORT_CL984.md | 31 | contains "\| 系统 \| GPU 0 总量 MiB \|"
C51 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_blindfit_20261212\r3\code\cl449\supervisor.py | 182 | contains "'CUDA_VISIBLE_DEVICES': str(rt['cuda_visible_devices'])"
C52 | output | T5\wayformer_posttraining_ports\policy31\cl1019_fit\records\EXIT.json | regex "ended_at": "2026-12-13T03:20:13\.187\+08:00", .*"started_at": "2026-12-12T13:33:33\.752\+08:00" | exactly 1
C53 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 339 | contains "7b 前须绑定录制到锚点的枚举器"
C54 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 16 | contains ""coverage_identity_sha256": "5446e1797a46957934186659670aeba45cef8e6c184bb8a1b9d6d3c8c8fc7346""
C55 | line | T5\cl1330_keyan10\wf\approval22\issue13_r3\SCOPE13.md | 62 | contains "config/anchor_grid_v1.json 的原摘要（abf3d93a…）"
C56 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_heldout_prep_20261212\pkg\FACTS_heldout.json | 4d318e7ac62db37970e9cabf087a9cdf6ec5879aa8067dcf0621caf37f9be226
C57 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_heldout_prep_20261212\tools\build_inputs_split.py | a31b3664a37cfeb5489d67a877f0cc149584e36cd0a20f0757deec2687993dac
C58 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\reference241.py | b8e96f57db5dd40f6acb5bb91b0cf5bea4da774eb887ae2eacc7b35c53c70b98
C59 | sha | T5\cl1332_mtr_nuplan_118\exec\heldout_prep\builder_r2\build_inputs_split_r2.py | e80b51eecb6f267ada9f88d561a78478f384aeaa9bb689899a476a59ae630b11
C60 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 53 | contains ""safe_keys_sha256": "a81ef6cd1d039a3226ae01876f9b23e7370a0bc590e738239a1a39328062226c""
C61 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_apply_20261212\DELIVERY_CL1017_20_PREP_ITEMS_20261212.md | 28 | contains "## 3 另外补的一样：留出施加"
C62 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\DELIVERY_CL1017_21_S06_LEDGER_RELEASE_REQUEST_20261212.md | 93 | contains "留出账本是否也算严格数值界"
C63 | line | T5\cl_mainline_mtr_nuplan_heldout_20261225\RECOMMENDATION_MTR_NUPLAN_HELDOUT_INPUT_SOURCE_20261225.md | 37 | contains "走查的实测显示构建要按天计"
C64 | line | T5\cl1332_mtr_nuplan_118\exec\heldout_chain\join_r2\code\join_mtr.py | 37 | contains "HELDOUT_H5 = '41f9583d19493dbbbab084498001226ce43f0ee478759ecd2e585dc792653c3c'"
C65 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_heldout_prep_20261212\tools\build_inputs_split.py | 238 | contains "REFUSED: no held-out release"
C66 | line | T5\cl_mainline_owner_20261225\OWNER_MTR_NUPLAN_HELDOUT_DECISIONS_20261225.txt | 5 | contains "做"
C67 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_label_join_20261212\records\rehearse_run_01_out.txt | regex ^SUMMARY 55/55$ | exactly 1
C68 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\tools\build_dev_inputs.py | 69 | contains "import run_raw_window as R"
C69 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 339 | contains "所用 dev 子集的范围／摘要、字节不一致时如何处置均须在 7b 前预定"
C70 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\REPORT_CL1017_27_K4_CERT_ZERO_GATES_S06_20261213.md | 19 | contains "正式装批和证书装批都逐位相同"
C71 | line | T5\cl1332_mtr_nuplan_118\exec\heldout_chain\join_r2\code\join_mtr.py | 181 | contains "'S is not C-med plus the swap minus S0'"
C72 | line | T5\wayformer_posttraining_ports\policy31\cl1019_fit\REPORT_CL1019_WF31_FIT_r2.md | 6 | contains "241 GPU1 completed the registered own, additive and loso_mean fits serially"
C73 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\tools\build_dev_inputs.py | 5287d048b3225b1b8057ac62f489ffeacab11444411948754f13a48fcac03599
C74 | output | T5\cl1332_mtr_nuplan_118\exec\heldout_prep\TIME_SAME_PASS_PC.txt | regex ^same at the native start, winner keys: 3\.3 min$ | exactly 1
C75 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 45 | contains ""partial_excluded": 0"
C76 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_facts_08.txt | regex ^TIES 06 .*"tied_actions": 0 | exactly 1
C77 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_facts_08.txt | regex ^TIES 07 .*"tied_actions": 0 | exactly 1
C78 | line | T5\cl_mainline_owner_20261225\OWNER_MTR_NUPLAN_HELDOUT_DECISIONS_20261225.txt | 6 | contains "我建议留逐窗逐动作的标量误差（四个指标）"
C79 | line | T5\cl_mainline_owner_20261225\OWNER_MTR_NUPLAN_HELDOUT_DECISIONS_20261225.txt | 8 | contains "同意，我们要出更多对论文和实验有价值的正式出数"
C80 | sha | T5\cl1332_mtr_nuplan_118\exec\WALK_MTR_NUPLAN_HELDOUT_20261225.md | d39c6ebde13d6092a3431c0362ac70b4756a6c6fa295fb70ae2d133a3767768c
C81 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\sup.log | regex ^ *[0-9]+ PASS J[34] [a-z]* losses equal the second computation  | exactly 2
C82 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\keys.log | regex ^KEYS_TEST PASS | exactly 1
C83 | line | T5\cl1332_mtr_nuplan_118\exec\heldout_chain\join_r2\code\join_mtr.py | 243 | contains "out[5, i] = endpoint(Y, y)"
C84 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\sup.log | regex ^ *[0-9]+ PASS J1  | exactly 1
C85 | line | T5\cl_mainline_mtr_nuplan_dev_20261225\JUDGEMENT_MTR_NUPLAN_FOUR_ITEMS_20261225.md | 23 | contains "改为：同一份单窗程序和绑定包（按摘要）"
C86 | line | T5\cl1332_mtr_nuplan_118\exec\heldout_chain\join_r2\code\join_mtr.py | 250 | contains "ends = {name: endpoint(value, y)"
C87 | line | T5\cl_mainline_mtr_nuplan_dev_20261225\JUDGEMENT_MTR_NUPLAN_FOUR_ITEMS_20261225.md | 24 | contains "**留出账本的严格数值界：做。**"
C88 | line | T5\cl_mainline_mtr_nuplan_dev_20261225\JUDGEMENT_MTR_NUPLAN_FOUR_ITEMS_20261225.md | 28 | contains "MTR 保持现有运算次序并写明与 Wayformer 的差只在舍入"
C89 | sha | T5\cl1332_mtr_nuplan_118\exec\heldout_keys\pkg\compare_keys_mtr.py | 4b8aac598477169b9546aaaab83192b029a3e04e72a8d7e02720978df14e3de6
C90 | line | T5\cl_mainline_mtr_nuplan_dev_20261225\JUDGEMENT_MTR_NUPLAN_FOUR_ITEMS_20261225.md | 25 | contains "**留出证书账用 118 两张卡：科学上可以，三个条件。**"
C91 | line | T5\cl_mainline_mtr_nuplan_dev_20261225\JUDGEMENT_MTR_NUPLAN_FOUR_ITEMS_20261225.md | 26 | contains "**登录 241 重跑第 2 版构建程序、写施加程序和比较器：科学上无异议。**"
C92 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s08_checks_read_05.txt | regex ^PASS K4[fc] equal 18832 of 18832$ | exactly 2
C93 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_apply_20261212\r3\code\mtr_apply.py | 200 | contains "a.update(x_P_diff=act['P_diff']"
C94 | line | T5\cl_mainline_round_20261225_night\NOTE_TO_COORDINATOR_NUPLAN_THIRD_ORIGIN_20261225.md | 10 | contains "**留什么**：每个可替换窗、每个合法替换，一个标量"
C95 | sha | T5\cl1332_mtr_nuplan_118\exec\heldout_n6\supplement_n6.py | 8fda71c3573a1be0ba5393f33392ccfe891857d11ece057282f6d455d21b3dd7
C96 | output | T5\cl1332_mtr_nuplan_118\exec\heldout_n6\CHECK_PC_03.txt | regex ^FACT gains 40 MB per ledger, 239 MB for six; Top-1 kept in memory 1\.19 GB per ledger, 7\.2 GB for six$ | exactly 1
C97 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\n6.log | regex ^RESULT PASS$ | exactly 1
C98 | output | T5\cl1332_mtr_nuplan_118\exec\heldout_n6\CHECK_PC_03.txt | regex ^PASS N9 weights and both bands equal the registered analysis on N6 minus C-med  | exactly 1
C99 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\n6.log | regex ^ *[0-9]+ FACT item seconds, 4 workers:  | exactly 1
C100 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\n6.log | regex ^ *[0-9]+ PASS S6 without an N6 step the group is the calibrated-start group, bit for bit  | exactly 1
C101 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\n6.log | regex ^ *[0-9]+ PASS S6 must fail: displacement from the calibrated output  | exactly 1
C102 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\n6.log | regex ^ *[0-9]+ PASS S9 fault: recorded as missing, the join ends, registered files unchanged  | exactly 1
C103 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\n6.log | regex ^ *[0-9]+ PASS S9 dead_worker: recorded as missing, the join ends, registered files unchanged  | exactly 1
C104 | line | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_CALIBRATION_COSINE_v1.md | 22 | contains "合法空菜单只有不动，$H_C=0$"
C105 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\chain.log | regex ^RESULT: FAIL SELFTEST top1 = kept position 0 is seen$ | exactly 1
C106 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\kept.log | regex ^COUNT prod_formal_s0[67] windows 2915 actions 2563170 . kept position 0 is not the top-1 0  | exactly 2
C107 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\sup.log | regex ^ *[0-9]+ PASS S[23] SELFTEST  | exactly 2
C108 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\sup.log | regex ^ *[0-9]+ PASS J[1-4]  | exactly 4
C109 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\chain.log | regex ^ *[0-9]+ COST apply good rc 0 seconds  | exactly 1
C110 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\sup.log | regex ^ *[0-9]+ FAIL J5 the endpoint numbers are marked descriptive and stay out of the statistics | exactly 1
C111 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\sup2.log | regex ^PASS T[1-5]  | exactly 5
C112 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\sup2.log | regex ^PASS SELFTEST .* is refused  | exactly 5
C113 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\chain.log | regex ^ *[0-9]+ COST join join_r2_good rc 0 seconds  | exactly 1
N01 | nocode | 分级说明；本页答问范围
N02 | nocode | 没有进、没有列、没有数留出目录；241 上只碰开发集的文件和造的标签；数字取自已有回执、118 与 241 的运行记录和本机计时
N03 | nocode | 推断或估计，依据写在同一行
N04 | nocode | 我的建议，等统筹和负责人定
N05 | nocode | 由程序逐行读出的结论，行号在同一行的凭据里
N06 | nocode | 没有做过、没有查到或没有程序的事项
N07 | nocode | 执行安排
```
