# MTR WOMD：首读收尾准备（合并交付）

Tier 1 - 若有错，首读会停在半路，或者把某一颗的一次读取白白花掉；首读之前都能改正 [N01]。
Action: none

写于 2026-12-24 12:41，MTR WOMD（241）。答的是 12-23 的派发和补充一 [C01][C02]。没有接真标签，没有打开真标签和标注。**首读没有批**，登记页、签字件和科学锁都没有动 [N01]。

## 一、结论

- **派发和补充一要的都做了，只差给主线总表的那一页**，等这份核对通过、有了摘要就写。程序是第二版，放在新文件夹里；第一版原样留着。
- **真账本上的免标签预跑：** 三颗都通过，退出码都是 0 [C81]，用了 9.28 小时 [C75]，单个进程内存最高 5.8 GB [C87]。
- **两套拟合和两份特征的最大差：** 以毫米计的几项最大 1.5e-11 毫米 [C58]，特征 2.8e-14 [C82]，都不到容差的百分之一。**只有 N6 门槛这一项按字面不过：** 它的单位是米，最大差 7.3e-12 米，合 7.3e-9 毫米，不小于 1e-9 毫米 [C86]。照补充一，放行草稿里容差那两格空着，请主线总表在签字前定。我建议仍用派发的数，**不宜更紧**：真读时超过容差，那一颗的读取多半就丢了，见第二节。
- **两条匀速规则结果不同的窗：0 个**，5,858 窗都相同 [C03]，可替换的 3,247 窗也都相同 [C95]。对谁都没有影响。
- **离首读还差：** 解除科学锁的文件、您的首读批示、放行期，和容差那两格。放行草稿里只剩这八个空格 [C04]。和预跑用的那份逐栏比过：程序、账本、输入、表和条件都相同；不同的是这八个空格、运行名、目录，以及正式读取才有的标签源、登记和访问日志几栏，这几栏预跑没有走过 [C79]。签过的登记页、签字件、解除科学锁的文件、首读批示、放行件和两个看守脚本，由我的会话在起跑前放到 241，次序写在看守说明里 [C20]。

文中的几个词：

- **F** 是正式账本那一支，主结果出自它；**C** 是单动作证书账本那一支，做敏感性。
- **N6、S** 是两种决定换不换输入的规则。**可替换的窗**，是有别的输入可换的窗，3,247 个。
- 停下来等人时回的词：**`stage`**，用内存里的标签把这一颗整段重算；**`finish`**，把缺的记录补上；**`check`**，再验收一次；**`accept`**，由您放行；**`end`**，结束这一颗的进程，还缺的就没有了 [C19]。

## 二、真账本上的免标签预跑

**三颗都通过，退出码都是 0** [C81]。12-24 02:23 到 11:39，241，只用 CPU，三颗同时跑，读的是真的十二本账本。标签源是关着的，哪一步去要标签都会当场停，没有停过。

|颗|窗数|用时|内存峰值|读了多少|读盘时的速度|
|---|---|---|---|---|---|
|06|5,858|9.28 小时|5433 MiB|297.3 GB|每秒 44 MB|
|07|5,858|9.26 小时|5323 MiB|297.3 GB|每秒 43 MB|
|08|5,858|9.25 小时|5541 MiB|297.3 GB|每秒 42 MB|

- 三颗同时跑，一共 9.28 小时 [C75]，内存合计最多 17.1 GB [C87]，一共读了 892 GB。
- “读盘时的速度”是单个进程只算读取那一刻的速度，当时三个进程同时在读。连停顿一起算，三颗合计每秒 27 MB。
- **用时长，是因为我让着 S5。** 小程序有 3.86 小时把我压在每秒 3 MB [C83]。
- 回执里还有几个计数。照派发，读数一个也不写在这里。

**两套拟合的最大差，和两份特征的最大差：**

|颗|N6 门槛（米）|S 门槛（毫米）|C 项（毫米）|W1（毫米）|W2（毫米）|W4（毫米）|特征|
|---|---|---|---|---|---|---|---|
|06|7.3e-12|1.5e-11|3.4e-12|1.8e-12|2.4e-12|1.7e-12|2.8e-14|
|07|4.7e-12|1.2e-11|1.1e-12|1.8e-12|1.8e-12|1.0e-12|2.8e-14|
|08|3.8e-12|0|2.3e-12|1.9e-12|2.0e-12|8.0e-13|2.8e-14|

- 以毫米计的几项最大 1.5e-11 毫米，特征最大 2.8e-14，都小于容差的百分之一（1e-9 毫米、1e-12）[C58][C82]。
- **N6 门槛按字面不小于。** 它是三十帧相加的米数。三颗的差合 7.3e-9、4.7e-9、3.8e-9 毫米，都大于 1e-9 毫米；摊到每帧，最多 2.4e-10 毫米 [C86]。补充一写明有一项不小于就空着，所以草稿里容差那两格空着，请主线总表定。
- **我建议仍用派发的 1e-7 和 1e-10。** 程序不换单位，直接拿 7.3e-12 和 1e-7 比，也就是这一项的容差其实是 1e-7 米；量到的差离它还有一万三千多倍 [C88]。`independent.py` 和 Wayformer 首读的那份逐字节相同，那边也是这样比的 [C22]。
- **这是用替身目标量的，不是真标签。** 真标签没有打开，拟合的目标由预测的路径造出来 [C78]。
- **真标签下若差得超过容差，那一颗的读取多半就丢了。** 比的时候标签已经打开，F 还没有封存 [C98]；只能回 `stage` 或 `end` [C19]，`stage` 用同一份标签、同一个容差重算，多半还是同一个差。所以这两格不宜定得比派发的更紧。
- 预跑里两套拟合按容差的十分之一试，通过：以毫米计的几项是 1e-8 毫米，N6 门槛是 1e-8 米。两份特征是按 1e-10 试的，没有收到十分之一；量到的 2.8e-14 比十分之一也小得多。
- 表里的“C 项”是只做固定校正、不换输入的那一项收益，和账本 C 只是同名。

**F 和 C 两本账本里，不换输入（S0）的预测差多远：** 每窗三十帧平均距离，毫米，各 5,858 窗 [C76]。

|颗|平均|中位|最大|
|---|---|---|---|
|06|0.0015|0.0008|0.0116|
|07|0.0016|0.0009|0.0109|
|08|0.0015|0.0008|0.0111|

**首读要多久：六个多小时，这是推算，没有试过** [C59]。

- 免标签那一遍约 3 小时，06、07、08 各约 1 小时，合并不到 1 分钟。06 的结果大约在起跑后 4 小时出来。
- 依据：每颗正式读取要读约 182 GB，其中账本约 170 GB，其余是各窗的输入 [C89]，这是预跑实际读的量减去第一遍；读盘按每秒 94 MB 算，这是一个进程单独读、连核摘要在内量到的，当时 S5 也在读，见第三节；计算用时取 12-23 第一版程序整套规模的试跑，免标签那一遍 41 分钟 [C94]，每颗约 26 分钟 [C77]。
- 没有算进去的：读标签文件的时间，没有量过；06 看完到起 07 之间的等待。盘上有别人时会长得多，这次就是例子。

## 三、账本搬运

**八本都到了，都收下** [C74]。07、08 各四本，每本 5,858 窗，一共 46,966 个文件、230.6 GB。最后一本 12-24 02:22:58 收下。139 上的原件没有删，也没有动。

- 清单里有摘要的 46,899 个文件，搬到以后从 241 的盘上重读一遍，摘要都对。
- 其余 67 个是日志、状态标记、核对回执和摘要表，账本自己的清单里没有它们的摘要。只核了大小，以及落盘的字节和收到的一样，**没有和 139 的原件比过摘要**。读取程序用的文件都在前一类里。
- **241 那块盘的读取速度：平均每秒 94 MB。** 大账本 94 到 108，小账本 29 到 51；小账本文件数一样多，每个文件小得多，所以慢。量的时候 S5 也在读这块盘。

## 四、程序改了什么

|派发要的|做成了什么|自造数据里走过的|
|---|---|---|
|C 出错停下等人|停住，给 `stage` 和 `accept`。`stage` 用内存里的标签整段重算；重算出的 F 必须与已封存的逐字节相同，不同就停，只有您能回话|C 坏一字节 [C09]、C 写不进去、重算成功、重算时改一个数、重算时标签源再被叫到（拒绝）[C10][C11][C12]|
|每颗多存三个逐窗的量|一份新的私有记录 `F_decision`：N6 带符号的投影（过门槛之前）和该折的门槛，N6 和 S 各自所选拟合的残差|有它没有它，其余十份记录逐字节相同，合并的文件也相同，只有 `MTR_F_EXIT.json` 差在写进去的时间；换成由收益反推的数，验收不过；写不成只记缺 [C13]|
|没有标注的窗|`no_label_rows`。来源说“有标注”和手里有集合，不一致就拒|两个方向各拒一次 [C13]|
|接标签源|照 Wayformer 首读的读法写的来源类，进了放行检查，只认那次用的四个位置和三个摘要|见第五节|

另外按复核改了几处，见第七节。

**这三个逐窗的量，有两件要您知道：**

- N6 的投影和它的门槛，在程序里是三十帧相加、以米为单位的量；残差和 S 的门槛才是毫米。`independent.py` 用同一个容差比这两种数，我没有改它。回执里两种门槛的差分开报 [C17]。
- 投影的正负号和没有跨过门槛的大小，靠本机的一份专门测试把关 [C13]；正式读取时的验收只核它与出手标志、门槛一致。

## 五、标签源

- 同一份自造场景走两条路，MTR 输入的构建程序和我的标签源，**历史坐标逐位相同，差 0** [C14]。
- 朝向转 1 度、时间错一帧、换两行次序、改本车编号、少一个有效位、编号写成数字，都被拒 [C14]。
- 用 Wayformer 首读的两个原件（`native_provider.py`、`bound.py`）对同一批自造文件，5,867 个场景的真值、标注集合和计数都逐位相同。这是复核者做的，先用的是定稿之前的一版标签源；今早反驳的会话用定稿又跑了一遍，结果一样 [N02]。
- **“三十个未来时刻都有效”的资格回执：没找到。** 本机点名的目录里没有。按程序的写法，它在 241 的 `/home/thsxw/WF-MAIN-CL1313-a01/WF-MAIN-CL1313-06-a01/qualification.json`（07、08 同样）。那个目录不在这次的读取范围里，我没有打开。文件在，就说明 5,867 窗都有效：那边有一窗无效，就写不出这份文件 [C18]。要核得更实，`counts` 应是 5867、9、5858，`validity` 应是 `71b0dcbc…`，全值写在 [C08]，字段的算法见 [C39]。程序自己也会逐窗核，**但那时标签已经打开，有一窗不过，那一颗就花掉。**
- **真绑定文件先核过一遍：** 5,858 窗的绑定和模型吃进去的历史全部通过 [C37]。没有打开场景文件，也没有打开标注。场景文件和标注文件在不在、解码程序的摘要对不对，要到正式放行件起跑时才第一次问到；那时不过，不花标签。
- **场景文件里有一个摘要不对，连读十次都读不出，或者有一窗的时间、坐标、有效位对不上，那一颗就花掉了。** 标签没有读全，程序只给 `end`，谁也不能回 `stage`。那五千多个场景文件的摘要在放行之前没有核过，因为它们里面就有标签 [C19]。

**时间戳不在 0.1 秒格子上的窗：只计数，不拒绝。** 您 12-24 01:08 已准 [C41]。Wayformer 首读也只核第 20 帧的时间 [C35]，这种窗照样给分。

锚点以前的各档，在真绑定文件上逐窗数过，没有打开场景文件和标注：

|偏离超过|5,858 窗：以前任一帧的时间|5,858 窗：最后一步的步长|可替换的 3,247 窗：以前任一帧的时间|可替换的 3,247 窗：最后一步的步长|
|---|---|---|---|---|
|1 毫秒|864|6|450|2|
|10 毫秒|226|2|104|0|
|50 毫秒|24|2|11|0|

- 最大偏离：任一帧的时间 289.7 毫秒 [C34]，最后一步的步长 100.0 毫秒 [C38]。程序自己数的是 50 毫秒那一档，也是 24 窗 [C93]。1 毫秒那一档，我更早用另一种读法数得 865 窗，差一窗；其余两档相同 [C34]。
- **对匀速规则的影响：** 它只用最后一步，除以固定的 0.1 秒。能替换的窗里有 2 个，这一步偏了 1 到 10 毫秒，这两窗的匀速速度会差 1% 到 10%。可用性检查用全部 5,858 窗，其中 2 窗偏了 50 毫秒以上。放到均值里应当很小，但我没有量。
- 锚点以后有没有这种窗，不开标签不会知道。读的时候程序会数出来，查看脚本会印出来，由我写进共用访问日志和首读交付。
- 前 21 帧的时间和坐标仍须与模型吃进去的逐位相同，文件里错一帧照样抓得住 [C14]。

**偶然读不出时重试：算同一次访问。** 您 12-24 01:08 已准 [C41]。

- 隔 3 秒再试，每窗连第一次在内最多读 10 次，每颗最多重试 60 次。摘要不对立即拒绝，不重试。
- **按您的话去查次数，查出的缺口都已补。** 现在同一份标签文件每再要一次，程序当场在私有访问日志 `ACCESS_<颗>.jsonl` 里记一行，读完再记一行总数。原来漏记的有四种：
  - 读完场景以后，标注文件的重试；
  - 停下后回 `stage` 引起的重读；
  - 进程中途没了；
  - 盘满时写断了一行，把下一行也带坏。
- 改之前的程序在这些新用例上不过，现在的都过 [C15][C14]。
- **标注文件的摘要被拒以后，只有您能回 `stage`**（这一条是我加的）。回了等于把那个文件再读一遍，所以我的会话不回，回话脚本也不让 [C21]。场景文件的摘要被拒，程序只给 `end`，见上。
- 免标签预跑不读标签，没有重试次数。真读之后，这个数由我写进共用访问日志的结果行和首读交付。

## 六、241 上的 60 窗

**定稿走完一遍，都通过** [C40]。31 项，12-24 01:52 到 02:02，241，只用 CPU，全是自造数据。

查看脚本和回话脚本今早又改过，看守说明重写过，所以早上另走了一趟：用看守说明里那条命令起父进程，照它说的看、回话、补交接，从 06 一直走到合并，25 项都对 [C47]。其中有两份记录是故意补不成、由 `accept` 放行的，所以合并那一步按预期以 1 结束：表照样写出，验收点名那两份。真读时放行过缺项，也会这样。这两个脚本不在程序文件夹里，不影响预跑。

**中午用说明的第一版又走了一趟**，因为早上那一趟以后加了绑核、改了首读的目录名、补了几句：起父进程用的是说明里命令块的头两行，绑核那一句确实管住了父进程和它起的那一颗，26 项都对 [C80]。这是第二趟：头一趟 25 项对，新加的绑核那一项没过，量到的就是那八个核，是我的预期写错了写法（系统把 9、10 写成“9-10”）[C92]。改成按核号逐个比以后，用当时过了闸的说明原件重走。走完以后，复核又给说明补了三处（期限、连看、免标签那一遍丢了窗口怎么办），出了第二版：命令块逐字没有变 [C96]，在本机用第二版再走一遍，25 项都对 [C97]；241 上没有用第二版再走。首读的目录现在叫 `mtr_womd_first_read_run1`。原来定的 `mtr_womd_first_read_1`，在 241 上已经放着第二版较早、已作废的一稿，撞名容易起错。新目录要到真读前才建，所以这个名字本身没有真跑过。

241 上的定稿程序在 `/home/thsxw/mtr_womd_first_read_4/code`，就是放行草稿里的 `code_root`；`_1`、`_2`、`_3` 是较早的稿，不用。

定稿那一遍分两趟，因为第一趟的包里漏放了一个查看脚本，有六项起不来，补上后单独走了这六项。两趟的程序逐文件相同，和预跑用的那份也相同；预跑的启动脚本起跑前核过这一点，相同才起的。

走过的有：

- 正式标签源的整条入口：60 个自造场景文件，从放行检查到合并；
- 标签源和旧的表格来源，两种走法各 38 份文件，37 份逐字节相同，只有合并的 `MTR_F_EXIT.json` 差在写进去的时间 [C49][C85]；
- C 停下后重算、放行，F 重算出不同，缺项放行，等人时进程死掉再补交接，备用目录；
- 免标签放行件：通过一次，来要标签时停住一次。

更早的几趟，程序后来都改过，不算数，输出留着。

## 七、复核

请了没有参与编写的会话看第二版，分四块，每块的发现再由另一个会话逐条反驳 [N02]。一共 29 条，3 条不成立，26 条成立。

**会白白丢掉或弄错一次读取的有三件，都已改：**

- 锚点以后的时间戳不在格子上就拒绝，那一颗作废。改成只数个数，见第五节。
- 五千多个场景文件里有一个偶然读错一次，那一颗作废，07、08 也起不来。改成同一次访问里再试，见第五节。
- F 已经封存、后面某一步报错，回 `stage` 重算出另一份 F 时，程序不比较就采用，四处检查全都好看。现在每次重算都和先前封存的比，不同就停，只有您能回话 [C12]。

其余的，能改的都改了：进程死后补交接会说明 F 前后不同；重算那一遍里偶然缺一份记录，先自己补；放行过的缺项不再问第二遍；`HOLD` 里写明 C 断在哪里；放行检查不再按 Linux 的规矩去认共用访问日志在本机的路径（原来会误拒正式放行件）；真绑定文件的条件可以在签字前先核。

没有改、只写明的：投影的正负号由本机测试把关（第四节）；07、08 等 06 看过再起，靠看守说明，不靠程序。

**最后一批改动又请两个会话复核了一遍。** 12 条发现，另一个会话逐条反驳，全部成立，都已改 [N02]。要紧的两类：

- 回 `stage` 以后的比较，只看得到 F 本身，其余几份记录不同时不作声。现在逐份比，并补了一条专门的测试；改之前的程序在这条测试上不过 [C16]。
- 查看脚本有几种少见情形会说“没事”，或者一直报同一句：第一次起跑被拒以后的第一个停点；盘满时停点写不出来；父进程没了；给错文件夹。都已改 [C21]。

其余的：等人之前先把 `F_product` 封好；放行过的缺项不再问第二遍；`HOLD` 写明 `accept` 放行的是哪一份 F；内存不足也按偶然错误再试；未来那一段有无效帧的窗，和别的问题一样数完再停。

**重试次数那一处改过以后，又请会话单独看了一遍**，3 条发现，反驳后都成立，就是第五节说的后三种漏记 [N02]。都已改，本机全套测试和 241 的 60 窗用改后的程序重走。改完以后没有再请人看这一处。预跑那时还没有开始，没有白跑。

**看守说明和这份交付的文字也请人看过。** 39 条发现，反驳后 37 条成立，都已改 [N02]。最要紧的三类：说明里没有写进程死后怎么收尾；07 没过而 08 已经自己起来时，查看脚本每次都立刻报同一件事，08 没法连着看；这份交付把几处没有量过的话写成了结论。

**改过的两个脚本和两份文字，今早又请人看了一遍。** 43 条发现，反驳后 39 条成立 [N02]。没有一条会丢掉读取。要紧的是脚本在几种少见情形里报得不对：前一次起跑被拒、后一次走完时，会短暂地误报没过；合并被拒而父进程又没了时，会说没事；那块备用盘读不出时，它自己先断掉。都已改，加了 17 条用例，改之前的脚本在其中 8 条上不过，到“盘读不出”那一条自己断掉 [C05]。说明里补了合并那一步、父进程没了怎么办、同一件事不重复报。

**中午填进去的几处，又请人单独核了一遍：** 第二、三节，S5 的几个数，绑核和改目录名，还有放行草稿。29 条发现，反驳后 27 条成立，都已改 [N02]。用原始回执重算：内存换算错了，原来写成 5.5 和 16.3 GB，应为 5.8 和 17.1 GB；原来写的“182 GB 账本”，有约 12 GB 其实是输入。都已改，其余的数都对。最要紧的是 N6 门槛的单位：我原来按不换单位的数比，写成了“都不到百分之一”，容差也填上了；现在改成空着。放行草稿的八个空格填上假值以后，正式的放行检查在本机能走通 [C91]；服务器上的文件在不在、摘要对不对，本机核不了。

**改完以后，又请两个没参与的会话对了一遍：** 该改的都改到了；另外指出 9 处，我核过都成立，都已改 [N02]。最要紧的一处：我原来只写“超过容差，程序会停下”，没有写那一颗会丢。

删除脚本和搬到 D 盘的证据另有复核，见第十节。

## 八、补充一的几条

|条|结果|
|---|---|
|一　先单独读 06|写进了看守说明，查看脚本会把四处逐条印出来 [C20]|
|二　谁回话|写进了看守说明。回话用脚本放，没有您原话的 `accept`、`end` 会被拒 [C20][C21]。您的回话要写完整种子号加英文词，例如“20261006 accept”；要回的那句我报停时会写好，请照发。每停一次要另说一句。**比您定的分工多三处限制，都是我加的，请您定：** 标签文件的摘要被拒时，我的会话不回 `stage`；`finish` 同一处回过两次还缺，就先报您；剩余空间不到 5 GB 时哪个词都不回，先报您|
|三　多报两个数|见第二节。`independent.py` 一个字节没有改 [C22]|
|四　免做那三份的条件|定稿后用脚本重核，两条都成立：`independent.py` 只引入四个外部模块；它与 Wayformer 首读的那份逐字节相同 [C22]。所以空白、打乱、植入那三份免做|
|五　给主线总表的一页|这份核对通过以后就写|
|六　读后按速度、按投影分档的表|**够** [C23]。窗次序、逐窗 W4 和 W2、出手标志在 `F_product` 和 `F_acted` 里，投影在 `F_decision` 里，自车在第 20 帧的速度从无标签输入里取。有两点先说明：没过可用性检查的那一颗没有这些量；出手本来就要投影够大，所以按投影分档的出手率会随档位上升，这是定义带来的|

**派发第六节里还没有说到的：**

|件|结果|
|---|---|
|三个核对摘要|都取到了，填进了放行草稿。06 的 F 和 C 在 241 的验收回执里 [C42][C43]，07 的 C 在 139 的验收回执里 [C44]|
|阳性对照|不进放行件，也没有重跑，引用 Wayformer 那一次的：空白和打乱的 W4、W2 为零，植入的认得出来 [C45]。拟合和评分的 23 个程序文件与那边逐字节相同 [C46]|
|放行期|照您同意的做了：只管到 06 开标签。`check`、免标签那一遍和 06 开标签都要在期内；06 开过以后，07、08 不受它限制 [C07]。过期还没有开，程序拒绝，不花标签，但要重签放行件、换运行目录、把免标签那一遍重跑。**定期限时请留宽**，那一遍这次用了 9.28 小时；预跑那份给的是 72 小时|
|误差半径|不进放行件，没有算。三颗的 C 都在，两种分批直接比。哪一颗丢了 C，首读交付里会写明没有算和原因|
|共用访问日志|这一轮没有写，因为没有开标签。真读时由我的会话写：开始前一条，每颗结束后一条|

## 九、其余要交代的

- **S5 有几段慢了，一部分是我造成的。** 那时在 241 上跑的 S5 是别的任务。分开说：
  - **我读盘会拖慢它。** 它自己也要读 `/home` 那块盘。12-24 00:42 起交替量了五对：不读时三个进程平均有 85.5% 的时间没有在等，我全速读时降到 66.0% [C33]；用的已经是磁盘的最低优先级。
  - 更早的 00:28 量过三对，结果不齐（这一条和下一条量的是处理器占用，和“没有在等”不是同一个量，核被别人占满时它也会掉）：第一对从 89% 掉到 9%，后两对我每秒读 92 和 102 MB，它一直是 100% [C36]。为什么不齐，我没有查清。
  - 12-23 22:01 那一眼，那块盘的读取几乎全是我的，每秒 98.6 MB，盘有 88% 的时间在忙，S5 只有 28% [C48]。当时别的用户的编译也占着核，所以不全是读盘造成的。
  - **我的程序有时落在它的核上。** S5 固定在 0、1、3 号核。00:26 起，我做计算和读盘的程序都挪到 8 到 23 号核；预跑的三个外壳进程漏了，它们几乎不占处理器，10:51 才一并绑上。12-24 10:51 按您的话再改绑到 9、10、12、13、14、19、20、23 号核，把其余八个让给 NDPNet 首读；13 个进程逐个读回都对，没有重启 [C57]。
  - **另有一部分多半不是我。** 241 上有别的用户在跑编译，常把 24 个核占满。12-24 01:04 到 01:34，S5 几乎没有拿到盘 [C24]；01:04:43 到 01:14:45 平均只有 5%。01:04 到 01:16 谁在用那块盘，没有当场看；01:19 看到别的用户在往 `/home` 打包、编译 [C25]。**这段时间里我的搬运也在写那块盘，01:16 到 01:37 还有我自己的一趟 60 窗测试**，所以不能说与我无关。之后的测试都挪到了另一块盘。
  - 后来的做法：一个小程序每 5 秒看一次 S5 是不是在等，等得多就把我的读盘压到每秒 3 MB，恢复了再加上去。S5 的进程、核、目录都没有动。预跑那 9.24 小时里，它的三个进程平均有 84.4% 的时间没有在等 [C84]；我压在每秒 3 MB 的那 3.86 小时里是 69.6% [C83]。**其中最后一小时（10:38 到 11:37），三个进程里有一个一直没有用处理器**，小程序把它当成在等，就一直压着我。去掉这一小时，两个数是 87.4% 和 73.0% [C90]。我放开读的时候它是 98.7%，但这不能说明我不影响它，因为小程序正是看它不等才放开的。11:37:40 起，它的三个进程都不在了。是跑完还是中断，那一个进程是做完了还是卡住了，我都没有查。12:08 看过一次：我的搬运、预跑和刹车都已结束。
- 搬运多用了一台机器：241 到 139 直接连不上，由 133 从 139 拉到 Lab Drive，241 再从 Lab Drive 收。用的都是现有登录方式，没有新建钥匙，没有问密码。
- 241 上另外打开过一个程序文件 `causal_labels_pb2.py`。它是解码标注用的消息定义，不含标签 [C26]。
- 放行件的五条条件里，第 3、4 条的程序名从 `check_records40.py`、`check_extra40.py` 换成了 `42`。这两条说的是验收和合并的验收由哪个程序做。新的两份取代旧的两份，旧的检查都原样留在里面 [C06]；`check_records42.py` 多核一份 `F_decision`，`check_extra42.py` 只换了引用的文件名。没有标注的窗怎么取，不在验收里，由读取程序当场核。
- 验收计划第二版 `ACCEPTANCE_PLAN_r2.md` 的摘要在第一次运行之前记下 [C31][C32]。其中 C1 那一行（C 算错时停下等人）写错了停住时的名字和给的词；程序按补充一第二节做，名字是 `C_failed`，只给 `stage` 和 `accept`。有两行是我加的：C4（等人时进程死掉怎么收尾），D3（`F_decision` 写不出时只记一笔）。
- 旧测试的预期跟着程序改过的有这些 [C27][C28][C29]：验收没跑出结论时的那个词；锚点后一步 0.2 秒，从“拒绝”改成“收下并计数”；进程死后那一份回话，从反复核对改成交给负责人；重算以后缺的记录先自己补，所以状态文件少写一份，同一件事也只问一次；C 自己停下、进程又死在第一份状态之前，原来不用回话就收尾，现在要您放行；共用访问日志写相对路径不再拒；匀速规则和“没有标注的窗”只认您定的那个值；两个程序名和 `F_decision` 这个名字。
- 昨晚新加的检查里，我自己的预期写错的有：“重算 C 时改一个数”和“复核”那两项的日志行数，今早查看脚本测试里的一处 [C30]，中午绑核那一项的写法一处（见第六节）；查看脚本的测试挑错过一次目录。都按确切的值改对，没有放宽。改动脚本和改之前的输出都留着。
- 没有验证的：真标签文件里的未来那一半若本身有错，任何检查都看不出来；真标签源只用自造文件走过。
- 我自己的失误 [N01]：按会话记录数，昨晚起在本机敲过三次没有实际内容的 `python -c`、一次 `python -m json.tool`、四次空的 `python -`，都没有碰数据；两条写在不存在的路径上的删除命令被拦下，什么也没有删；C 盘清单第一版有一句写错，见第十节。今早往 241 发 60 窗测试时路径写错一次（本机的 Git Bash 把 Linux 路径改写成了 Windows 的），建目录之前就停了，什么也没有建。中午出放行草稿时，同样的原因又把 `code_root` 写错一次，对照时发现，已重出；脚本现在会拒绝。复核的会话有几次多列了点名目录旁边的文件名，没有打开；有一个在 `/tmp` 写过一个小文件。

## 十、C 盘

**到现在没有删任何东西。** 等这份脚本有人读过、您回“删”，才运行，只运行一次。

|件|位置|SHA-256|
|---|---|---|
|删除脚本|`exec\cl1330_mt\c_drive\delete_c_1224.py`|`6613d8080ec5b168cf9b85710c93891e2a66a7fc440ccb2c93cce980e2d6eb91` [C50]|
|清单第二版|`T5\cl1343_c_drive_20261224\LEFT_MTR-WOMD-241_20261224_r2.md`，逐条路径在同名的 `_DELETE.tsv`|`5c570b6f8d796deed60e8656cfbd2725e0dce0961f722e69b3071f3b5a88cce7` [C51]|

- **要删的是 154 条，30.68 GB**，都在 10 MB 以上，含这一轮测试的 4.4 GB [C52]。其余 370 条不到 0.1 GB，留着。
- **证据已搬到 D 盘，逐份核过 SHA-256。** 共 58,639 份、577 MB，在 `exec\cl1330_mt` 的 `from_c_1224` 和 `from_c_1224_b`，各有一份 `MANIFEST.tsv` [C53][C54]。您点名的四份在第一个文件夹的 `scratch\w\review26`。清单第一版那句错话已在第二版里改正。
- **脚本没有对真清单运行过**，连它只看不删的那一档也没有。条数和字节数是我另用只看不改的小程序数的；另有一个小程序借它的函数看过一遍真文件夹里的链接，也只看：清单以外留下的 10 个链接，没有一个指进要删的条目；当时的输出没有存，脚本起跑时会自己再核这一条，不合就停。

|您要的|脚本怎么做|
|---|---|
|路径逐条写死，不用通配符；解析后不在草稿文件夹里就整个停下|154 条全写在脚本里。每条解析后必须和写的一样，本身和上级都不能是链接。有一条不合，什么都不删。看过第一遍以后才变的那一条，整条留下并点名|
|链接只删本身；指向外面就停|要删的条目里有 103 个链接，都指向草稿文件夹内部。删之前全部看一遍；跑到一半才冒出来的也会让它停|
|先在 D 盘自造的小目录上试|77 个用例全过，外面的文件都在 [C55]。另在四万余项的自造目录上走了一遍，用另写的程序逐项数，全部对上 [C56]|
|删前删后各记条数和剩余空间|写进 D 盘的回执 `DELETE_RECEIPT.jsonl`，屏幕上也印|

我另外加了三条：

- 删之前先把 D 盘的两批证据重读一遍，有一份对不上就不删。
- 每条的文件数和字节数必须和写清单时一样。起跑时已经变了的，什么都不删；跑到它才变的，那一条整条留下并点名。
- 回执已经在，就拒绝第二次运行。

**复核：** 不参与编写的会话把脚本和搬过去的证据看了三轮，38 条发现，反驳后 37 条成立，都已改 [N02]。最要紧的一条是：文件被占用、脚本等着重试时，如果恰好有程序把那个文件夹换成指向外面的链接，会删到外面。现在每次重试都重新核，测试里专门造了这种情形 [C55]。

**怎么跑：** 您回“删”以后，我在后台运行一次，估计约五分钟（没有在 C 盘上量过），输出和回执都留在 D 盘。那几分钟里我不在草稿文件夹里做别的事。

```
<python> -B -X utf8 delete_c_1224.py delete <上表里脚本的 SHA-256> <只写着“删”一个字的文件>
```

## 十一、文件

|文件|SHA-256|
|---|---|
|`code\parent41.py` 入口|`95356fcb8fbe3397730eed710829b9d09b74dc39af7e775e68992b959274ccc1` [C60]|
|`code\seed41.py` 一颗的读取|`49a051e23cbb46e9e275f2202c0893b5720910b1cb1568ab3b29f54c12cc203a` [C61]|
|`code\labels41.py` 标签源|`6e7cea0feade8c2a11d8e4adf8f4f11e5c01b3ff9b39df105972c41e376bfbb5` [C62]|
|`code\release41.py` 放行检查|`a96a48572ff818ffbcdb1c61b65ebc0faa6ba147412514777fa5982dd9a09787` [C63]|
|`code\prelabel41.py` 免标签那一遍|`b1aab53ca9d5c12e1512463212bf65e781c3bc1149f0281795a6ae643ef8f096` [C64]|
|`code\check_records42.py` 验收|`1dd0ed89ffe8ac47e575a64b8d4f23270fcdfbc1423c037951784e11bfb98b42` [C65]|
|`code\check_extra42.py` 验收，另一份|`9bbc897a9018207391198bcdcc905bc16d48f96cb6edf85bc091515c2427dbe0` [C66]|
|`watch\look41.py` 查看脚本|`a81037e9ce6f91952b101ae25e71fba81d441cec3121be11e2153077b2113492` [C67]|
|`watch\answer41.py` 回话脚本|`c64d02a4929464b79d094e636ee1d9d5628f8527c9aaca35a7e92687d6796ce6` [C68]|
|`RELEASE_DRAFT_MTR_WOMD_20261224.json` 放行草稿第二版，不能用来起跑|`c652e29d1f930978fa3707bd6bc223b9c3be71cf438b1e2d37ae28866623b208` [C69]|
|`RELEASE_DRAFT_OPEN_FIELDS_20261224.txt` 草稿里还空着的格子|`b6539d14c4cc3b1bc7a330cdcb2bc28884036a7c6cbc03d172fcc2c877a3b91e` [C70]|
|`WATCH_MTR_WOMD_FIRST_READ_20261224_r2.md` 看守说明第二版|`64a58789ad535e5573aa91eb15a6c00dd688739442e7c8fea6df9a33d99a3f94` [C71]|
|`INTERFACE_r2.md` 接口说明|`e34d0128acca79840bc8f5f7ee2c5d2dd612a739f84fefd5f85780fbba9190ae` [C72]|
|`ACCEPTANCE_PLAN_r2.md` 验收计划第二版|`fd82eaa15a3383a01e7777d969f823b70de87acc22f5c79755d4e71ea21d95e6` [C73]|

```claims
C01 | sha | T5\cl1341_mtr_first_read_prep\DISPATCH_MTR_FIRST_READ_PREP_20261223.md | 8326dc288b175cd50c537676748637dddf7e7d9ce2b2678bb3fa7e0432c9a3ff
C02 | sha | T5\cl1341_mtr_first_read_prep\SUPP01_MTR_FIRST_READ_PREP_20261223.md | 49d8f150877d61a1c0415801ab58e069373f6b827f722f9c187c221a0f147c43
C03 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\site241\b05_b06.txt | 182 | contains "all: windows 5858 \| same 5858 different 0"
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\RELEASE_DRAFT_OPEN_FIELDS_20261224.txt | b6539d14c4cc3b1bc7a330cdcb2bc28884036a7c6cbc03d172fcc2c877a3b91e
C05 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\watch42\old_tools_new_cases.txt | 373 | contains "made up: the disk does not answer"
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\check_records42.py | 1dd0ed89ffe8ac47e575a64b8d4f23270fcdfbc1423c037951784e11bfb98b42
C07 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 63 | contains "expires_ns"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\VALIDITY_DIGEST.txt | 1 | contains "71b0dcbc"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final32\run41_no_C.txt | 97 | contains "the damaged shard was refused by its digest"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final32\run41_C_again.txt | 111 | contains "checks=26 failed=0"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final32\run41_C_moved.txt | 107 | contains "checks=24 failed=0"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final32\run41_F_again.txt | 107 | contains "checks=24 failed=0"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final32\decision_try42.txt | 191 | contains "checks=50 failed=0"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final32\labels_try42.txt | 194 | contains "wrong: 0"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\edits\labels_try42_e36_old_program.txt | 225 | contains "wrong: 7"
C16 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\edits\old_program_on_F_again.txt | 63 | contains "KeyError: ('unexpected', None)"
C17 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\measure41.py | 77 | contains "self.mm['threshold_' + arm]"
C18 | line | T5\cl1316_wf_main\operator_main.py | 202 | contains "record(self.root,'qualification.json',p)"
C19 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 266 | contains "('stage', 'end') if self.truth.scanned is not None else ('end',)"
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\WATCH_MTR_WOMD_FIRST_READ_20261224_r2.md | 64a58789ad535e5573aa91eb15a6c00dd688739442e7c8fea6df9a33d99a3f94
C21 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\watch42\test_watch41.txt | 376 | contains "failed=0"
C22 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final32\second_fit_check41.txt | 41 | contains "ALL HOLDS"
C23 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\store41.py | 26 | contains "ARMS = ('F', 'C', 'F_product'"
C24 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\site241\s5_0120.txt | 24 | contains "S5 since the last line: ran or ready 5, ran 1"
C25 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\site241\disk_0121.txt | 3 | contains "evan gzip x1; root jbd2/sdb1-8 x1; evan cc1plus x12"
C26 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 240 | contains "name, p = 'causal_labels_pb2'"
C27 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\edits\e15_tests.py | e023df164fd1bc15408a3036deefcc4de318ea923da160012ab4ca6a6069262c
C28 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\edits\e16_state25.py | 9fb64d9dc9bb741256d7a7be42c4a64542fd26ef34b2d4bf1a7a82e648cf7bc9
C29 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\edits\e20_tests.py | 78c5221be86e9a418d6a3ef1cd4662623a5b60ab18a36bb334d5cbc0a94392c7
C30 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\edits\e40_test_watch.py | e4c718c14ac4bc08ee6008ab01f67bef7f9ed62241a066bc0eb2d1880e5feda6
C31 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\ACCEPTANCE_PLAN_r2.md | fd82eaa15a3383a01e7777d969f823b70de87acc22f5c79755d4e71ea21d95e6
C32 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\PLAN_DIGEST_r2.txt | 1 | contains "before the first run of the second version"
C33 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\site241\reading_idle_0042.txt | 15 | contains "mean without 85.5, reading 66.0"
C34 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\site241\past_times_0017.txt | 35 | contains "largest 289.720"
C35 | line | T5\cl1315_wf_first\native_provider.py | 34 | contains "need(int(round(float(scene['metadata']['ts'][20])*1e6))==row['anchor_us'])"
C36 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\site241\reading_0028.txt | 12 | contains "disk read MB/s 102"
C37 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\site241\b04.txt | 52 | contains "bindings and past accepted for windows 5858 of 5858"
C38 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\site241\b04.txt | 46 | contains "its last step from 0.1 s, ms: largest 100.0"
C39 | line | T5\cl1315_wf_first\adapter.py | 172 | contains "validity=sha(b''.join(v.tobytes() for v in masks))"
C40 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\site241\w19.txt | 18 | contains "60 windows: 31 cases with rc 0, none without"
C41 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\RULING_20261224_0108.txt | 16 | contains "算同一次访问"
C42 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\transfer\t01_241.view | 103 | contains "PINS 06 F"
C43 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\transfer\t01_241.view | 105 | contains "PINS 06 C"
C44 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\transfer\records\t01_139.out | 205 | contains "PINS 07 C"
C45 | line | T5\cl1314_keyan10\SUMMARY_CL1314.md | 11 | contains "空白与打乱的 W4、W2 均为零"
C46 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final32\second_fit_check41.txt | 10 | contains "same 23:"
C47 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\site241\b10_watch.txt | 106 | contains "checks=25 failed=0"
C48 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\dress\d03_241.out | 27 | contains "sdb read MB/s 98.7505"
C49 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final32\dress42_same.txt | 20 | contains "files=38"
C50 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\c_drive\delete_c_1224.py | 6613d8080ec5b168cf9b85710c93891e2a66a7fc440ccb2c93cce980e2d6eb91
C51 | sha | T5\cl1343_c_drive_20261224\LEFT_MTR-WOMD-241_20261224_r2.md | 5c570b6f8d796deed60e8656cfbd2725e0dce0961f722e69b3071f3b5a88cce7
C52 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\c_drive\MADE_delete_c_1224.txt | 1 | contains "entries 154 files 365840"
C53 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\from_c_1224\MANIFEST.tsv | 3335e8d389c225f60b6791860e11615608a511443b93dd967088961fe20f4916
C54 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\from_c_1224_b\MANIFEST.tsv | babbc77a4c0551aadb1e713b0e5a19e3583301179083624c6ad49550ec7febe9
C55 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\c_drive\TRY_delete_c_1224.txt | 87 | contains "cases wrong 0"
C56 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\size4_verify.txt | 14 | contains "wrong 0"
C57 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\dress\c03_cores_look241.txt | 10 | contains "344611's current affinity list: 9,10,12-14,19,20,23"
C58 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final_numbers\unit_numbers.txt | 4 | contains "largest of what is in mm: 1.5e-11, below 1e-9 mm: True"
C59 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final_numbers\time_numbers.txt | 17 | contains "EXTRAPOLATED at 94 MB/s"
C60 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\parent41.py | 95356fcb8fbe3397730eed710829b9d09b74dc39af7e775e68992b959274ccc1
C61 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 49a051e23cbb46e9e275f2202c0893b5720910b1cb1568ab3b29f54c12cc203a
C62 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 6e7cea0feade8c2a11d8e4adf8f4f11e5c01b3ff9b39df105972c41e376bfbb5
C63 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\release41.py | a96a48572ff818ffbcdb1c61b65ebc0faa6ba147412514777fa5982dd9a09787
C64 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\prelabel41.py | b1aab53ca9d5c12e1512463212bf65e781c3bc1149f0281795a6ae643ef8f096
C65 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\check_records42.py | 1dd0ed89ffe8ac47e575a64b8d4f23270fcdfbc1423c037951784e11bfb98b42
C66 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\check_extra42.py | 9bbc897a9018207391198bcdcc905bc16d48f96cb6edf85bc091515c2427dbe0
C67 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\watch\look41.py | a81037e9ce6f91952b101ae25e71fba81d441cec3121be11e2153077b2113492
C68 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\watch\answer41.py | c64d02a4929464b79d094e636ee1d9d5628f8527c9aaca35a7e92687d6796ce6
C69 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\RELEASE_DRAFT_MTR_WOMD_20261224.json | c652e29d1f930978fa3707bd6bc223b9c3be71cf438b1e2d37ae28866623b208
C70 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\RELEASE_DRAFT_OPEN_FIELDS_20261224.txt | b6539d14c4cc3b1bc7a330cdcb2bc28884036a7c6cbc03d172fcc2c877a3b91e
C71 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\WATCH_MTR_WOMD_FIRST_READ_20261224_r2.md | 64a58789ad535e5573aa91eb15a6c00dd688739442e7c8fea6df9a33d99a3f94
C72 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\INTERFACE_r2.md | e34d0128acca79840bc8f5f7ee2c5d2dd612a739f84fefd5f85780fbba9190ae
C73 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\ACCEPTANCE_PLAN_r2.md | fd82eaa15a3383a01e7777d969f823b70de87acc22f5c79755d4e71ea21d95e6
C74 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final_numbers\transfer_numbers.txt | 10 | contains "all together 94 MB/s"
C75 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final_numbers\dress_numbers.txt | 24 | contains "all three side by side"
C76 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final_numbers\time_numbers.txt | 3 | contains "20261008 S0 of F to S0 of C, mm, four places"
C77 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\trial_numbers41.txt | 3 | contains "20261006_01 seconds 1550"
C78 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\prelabel41.py | 49 | contains "from the forecasts and the names of the objects alone"
C79 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final_numbers\draft_against_pass.txt | 15 | contains "/science_lock"
C80 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\site241\b12_watch.txt | 109 | contains "checks=26 failed=0"
C81 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final_numbers\dress_numbers.txt | 27 | contains "prelabel rc 0"
C82 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final_numbers\unit_numbers.txt | 5 | contains "largest of the features: 2.8e-14, below 1e-12: True"
C83 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final_numbers\time_numbers.txt | 6 | contains "at 3 MB/s: 3.86 h"
C84 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final_numbers\time_numbers.txt | 4 | contains "S5 ran or ready 84.4 %"
C85 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\site241\b07_b08_look1.txt | 38 | contains "same rc 0"
C86 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final_numbers\unit_numbers.txt | 1 | contains "20261006 threshold N6: 7.3e-12 m"
C87 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final_numbers\unit_numbers.txt | 7 | contains "peak of one process 5.8 GB"
C88 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final_numbers\unit_numbers.txt | 6 | contains "13634"
C89 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final_numbers\unit_numbers.txt | 8 | contains "170.3 GB are ledgers"
C90 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final_numbers\unit_numbers.txt | 10 | contains "without the time from 10:37:48 on"
C91 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final_numbers\draft_check42.txt | 5 | contains "filled with dummies -> ACCEPTED"
C92 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\site241\b11_watch.txt | 28 | contains "observed ('9-10,12-14,19-20,23'"
C93 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\site241\b04.txt | 44 | contains "off the 0.1 s grid 24"
C94 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\trial_numbers41.txt | 7 | contains "prelabel_20261006_01 seconds 2439"
C95 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\site241\b05_b06.txt | 184 | contains "replaceable: windows 3247 \| same 3247 different 0"
C96 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\watch42\watch_r1_r2.txt | 2 | contains "the commands are the same, character by character: True"
C97 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\watch42\walk_pc_r2.txt | 88 | contains "checks=25 failed=0"
C98 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 441 | contains "keep(out,private,'F_product'"
N01 | nocode | 分级与范围说明
N02 | nocode | 本会话内另开的会话做的核对，回报在 records/reviews_1224、from_c_1224 和 from_c_1224_b
```
