# MTR WOMD：首读父进程、私有存储、放行检查，附 08B 与两份 O_CERT 收货（合并交付）

Tier 1 - 若有错，首读会停在半路，或者把某一颗的一次读取白白花掉；首读之前都能改正 [N01]。
Action: none

写于 2026-12-23 19:21，MTR WOMD（241）。首读程序只用自造数据，没有接标签，没有打开任何一本正式账本。不申请首读，科学锁不动 [N01]。

## 一、结论

- **首读程序写完了，能用一条命令走完三颗和合并。** 五条放行条件都落进了程序。大多数停法都有接着走的办法，只有三种没有，那一颗就花掉：标签读到一半断了；开了标签、`F_product` 还没封存，进程就没了；开了标签以后，每次重算都出同一个错误，例如标签格式不对、两套拟合超出容差 [C36][C43]。
- **241 上整套规模走通一次，自造数据，用时 1 小时 58 分钟，单个进程内存峰值 5.6 GB** [C21][C22]。读硬盘的时间不在里面。S5 占 CPU 的比例没有下降 [C23]，它自己的进度我没有量。试跑之后，程序又改了一处“进程死后怎么接手”，见第七节。
- **两份 O_CERT 都收齐了**，32 个核对窗逐位相同 [C24][C25]。原来的 08 C 是退出码 1，由 08B 补验收，标记照留，见第十节。
- **离首读还差：** 真标签源、07 和 08 账本搬到 241、几个登记里没有定死的取值，还有您和统筹要签的文件。请看第五节的表和第六节。

## 二、241 上的试跑

5,858 窗、3,150,786 个动作，三颗都过了可用性检查，C 也都算了。全程只用 CPU，优先级调到最低。试跑用的是改动之前的一版，和交付版的差别只在进程死后接手的那一段 [C15]。整套规模的这一遍没有用到那一段；下面说的 60 窗十二种情形里有三种用到了，用的是旧写法。新写法在 241 上还没有走过。

|步骤|用时|内存峰值|
|---|---|---|
|免标签那一遍，三颗同时跑|2,451 秒（41 分钟）|每颗 5.4 到 5.6 GB，三颗同时约 16.6 GB [C26]|
|06 正式读取|1,550 秒（26 分钟）|5.6 GB|
|07 正式读取|1,533 秒（26 分钟）|5.5 GB|
|08 正式读取|1,494 秒（25 分钟）|5.4 GB|
|合并和验收|32 秒|1.1 GB|
|**合计**|**7,061 秒（1 小时 58 分钟）** [C21]|**单个进程最高 5.6 GB** [C22]|

- 三颗的记录和合并结果全部验收通过，没有一处要人回话。
- 每颗内存低于读取程序自己的 12 GB 停线。241 当时空着 70 GB 以上。
- 各种停法、改错的放行件和坏数据另用 60 窗在 241 上走了十二种情形，全部符合预期；与另一条路逐字节对照也一致 [C27][C28]。
- S5 的进程占一颗 CPU 的比例：试跑前 92%，试跑中 94%，试跑后 96% [C23]。
- 更早一版也整套跑过一遍，用时接近（1 小时 59 分钟），不作依据。两遍有约 75 分钟是同时跑的（12:34 到 13:49），所以上表是机器较忙时量的，单独跑可能更短。

## 三、怎么跑，停了怎么办

放行件写好以后，在 241 的 tmux 里起一条命令，摘要写在命令行上，不在程序里：

```
<放行件写明的 python> -B -s parent41.py <放行件> <放行件的 SHA-256> all
```

先跑 `check`，它只核放行件，什么都不写 [C84]。再跑 `all`。停过之后还是给同一条命令，做完的会跳过。

**还没开标签时停下，都不花读取：**

|停在哪里|接下来|自造数据里走过没有|
|---|---|---|
|放行检查没过|改好再起。这时运行目录还没建|拒绝走过 [C31]|
|免标签那一遍没过，是输入坏了|改好后给同一条命令，只补没过的那几颗|拒绝走过 [C31]；改好再走，复核时试过一次 [N02]|
|免标签那一遍起过以后，放行件本身要改|命令行上的摘要跟着换，还要换新的运行目录，三颗重跑。**只限还没有任何一颗开过标签的时候**|同上|
|标签文件不在，磁盘或内存不够|补好后给同一条命令|标签文件不在走过 [C35]；磁盘、内存只按代码看过|
|06 开标签之前放行期就过了|同一条命令会一直被拒。要另写放行件，照上面第三行办。放行期要写得比免标签那一遍长|只走过拒绝 [C31]|

**开了标签以后停下：**

|停在哪里|花掉读取没有|接下来|自造数据里走过没有|
|---|---|---|---|
|标签读到一半断了|这一颗花掉|只能结束这一颗，不重读，后两颗不起。真出了这种事再请您裁定，现在不用定|走过 [C36]|
|标签读完，标注没读到|没有另花|程序停住等回话：`stage` 再取一次标注，接着算|走过 [C34]|
|F 主记录没写进去，或拟合、统计那一段报错|偶然的错误没有另花；每次都出的错误，这一颗花掉|程序停住，标签还在内存里：`stage` 整段重算。重算后还停在同一处就没有别的出路，容差写在放行件里，改不了|偶然的错误走过 [C32]|
|C 那一支读断了，或 C 主记录没写进去|F 不受影响，这一颗的 C 没了|程序不停、不补、不问人，验收记 3，接着做下一颗。见第六节第 5 件|走过 [C40]|
|其余某份记录没写进去|没有另花|程序自己在新文件夹里补两次；还不行就停住：`finish` 再补|走过 [C32][C33]|
|某一项分析怎么也算不出来|没有另花|停住：`accept` 放行其余的，缺的那项写明。要回话两次|走过 [C37]|
|验收说有东西不对|没有另花|停住：`check` 重验，或由人看过后 `accept`。验收自己没跑出结论时，只给 `check`|走过 [C32][C35]|
|`F_product` 已经封存，进程没了，包括正在算 C 的时候|主结果保住了。当时还没封存的（C，或别的分析记录），这一颗就再也没有了|给同一条命令。程序从已封存的文件补交接，不碰标签，也不重算。都齐、验收也过，就自己接下去；有缺项、有记录损坏或验收不过，要人放一份补交接的回话。验收没跑出结论时，放回话也没有用，再给一次同一条命令|走过 [C17][C18][C34][C38]|
|补交接时发现某份已封存的记录坏了或不见了|`F_product` 坏了，这一颗接不上；别的记录坏了，只少那一份|程序写明是哪一份（`STATE` 的 `changed` 一栏），要人放回话。坏的是状态文件，就跳过它、用前一份，也写明。备用盘没有挂上时，程序会先说：把盘挂好再给一次同一条命令，不要急着放行。盘真的没了，要在原路径建一个空的私有文件夹（0700），再给一次；盘上那份就没有了|走过 [C46][C47][C48][C66][C70][C91]|
|开了标签，`F_product` 还没封存，进程被杀、机器断电或重启|这一颗花掉|停下，后两颗不起。真出了这种事再请您裁定，现在不用定|只走过“不再启动” [C36]|
|父进程没了，但这一颗还在算|没有|**不要去动那个进程。** 这时给同一条命令，会报 `seed_is_running`。等 `admin\HANDED_<种子>.json` 出现，再给同一条命令。它若停住等人，屏幕上没有提示，要自己看 `admin` 里有没有 HOLD|走过 [C44]|
|06 开标签以后放行期才过|没有|不影响 07、08 和合并。期限只管到第一次开标签|走过 [C35]|
|合并没过验收|没有另花|给同一条命令，在新文件夹里单独重做合并；不开账本、不碰标签|走过 [C37]|

怎么回话：

- 程序停住时，在运行目录的 `admin` 里写一份 `HOLD_<种子>_<序号>.json`，写明停在哪里、可以回哪几个词。
- 回话放在 `orders` 里，文件名是 `ORDER_<种子>_<序号>.json`，四栏：`seed`（数字）、`hold`（HOLD 文件的 SHA-256）、`action`（那个词）、`by`（谁回的）。摘要不对、词不认识，程序都不动 [C32]。
- 补交接的回话是 `ORDER_<种子>_close.json`，`hold` 填最后一份 `STATE_<种子>_<序号>.json` 的 SHA-256，`action` 只能是 `accept`。先给一次同一条命令，程序会拒绝，并在 `admin\<种子>_<次数>.out` 里写出该填的摘要；放好回话再给一次 [C17]。
- 几乎每次停住都还给一个词 `end`，意思是结束这一颗。**标签读过、结果还没算完时回 `end`，这一颗就花掉了，不要拿它来“先停一停”。** `F_product` 没写进去时只有 `finish` 和 `end`，没有 `accept` [C88]。
- 只有一种停法该回 `end`：HOLD 里写着 `unexpected`，词也只给 `end`，意思是出了没料到的错，例如内存不够。先看 `records_<种子>` 和备用目录里有没有以 `F_product` 开头的文件。有，就回 `end`，再给同一条命令，程序会补交接，不花读取 [C39]；没有，这一颗就花掉了。
- 放行过缺项的，合并验收一般不过，文件照样写出。例外有两个：缺 C 的，合并验收记 3，照样算完成 [C17]；缺 `F_acted` 的会全部通过，合并文件里看不出来 [N02]。由人放行而缺的，看 `HANDED_<种子>.json` 的 `open` 一栏。C 自己读断而没有的，不在这一栏里，要看同一个文件的 `acceptance`（是 3）和 `handed` 里的 `failure`。

## 四、五条各在哪里

|条件|落在哪里|
|---|---|
|1. `unfinished()` 不空，不结束这一颗|`seed41.py` 198 [C85]。只有人的回话能让它往下走|
|2. 在新的私有文件夹上补；要重开的 F、C 必须是原来那一份|`seed41.py` 137、`common41.py` 143|
|3. 结束之前先跑 `check_records40.py`|`seed41.py` 90|
|4. 合并后 `beside()`、`offered`，再跑 `check_extra40.py`|`joint41.py` 36、`joint41.py` 41|
|5. 同一个读取函数，抽样矩阵按行连续，同一个解释器|`common41.py` 108；合并和验收都用 `sys.executable`|

三个新成员、五份新记录和 `_2`、`_3` 这样的补写名都认得，别的名字一概不收：`store41.py` 26、`store41.py` 28。

## 五、放行件

放行件由您那边写，程序只认它里面的摘要。程序里没有登记页或签字件的摘要 [C41]。我先出了一份草稿，已知的都填上了，其余留着 `TO_BE_FILLED`；草稿原样交给程序会被拒 [C42]。

已填：

- 登记页 `6d87b6c7…` [C02] 和签字记录 `082df4f1…` [C03]。登记页里绑的正是包里的 `projection39.py` 和 `endpoint40.py`，核过 [C04]。
- 全部程序文件的摘要，解释器，三颗的检查点摘要，输入和窗口清单的摘要。
- 账本的核对摘要和验收回执：06 的 O、O_CERT，07 的 F、O、O_CERT，08 的四本都全了。07、08 的 O_CERT 是今天下午收的。
- 五条、顺序对照那段、07B 和 08B 的披露（08 写明原退出码 1 和失败标记）。

还缺，按谁给分：

|缺什么|谁给|
|---|---|
|06 的 F、C 和 07 的 C 的核对摘要|在 241、139 的验收回执里，我取。见第六节第 4 件|
|场景清单（写着物体编号、类别、远近的那一份）在哪台机器、哪个文件|请统筹告诉我|
|标签源：读取程序、文件位置和摘要、标注文件|没有接。要另批|
|解除科学锁的文件、负责人的首读批示|负责人和统筹|
|共用访问日志由谁写、写什么格式|请统筹定。程序只写自己的访问记录，不碰共用日志|
|误差半径、阳性对照这两项 MTR 要不要说明|请统筹定。放行件现在没有这两栏，多写一栏就会被拒 [C12]；要写的话，我先改 `release41.py`，再重出草稿|
|放行期、运行目录、备用目录、三个科学取值|写放行件的人填；三个取值见下一节|
|运行名、轮询秒数、程序目录、各文件在 241 上的位置|部署时我填|

放行件放到 241 时要设成 0600、属于运行的用户；运行目录的上级和备用目录要先建好，设成 0700。不合会在检查处停下，不花读取。

写放行件时请人工对一遍：每本账本的验收回执是不是它自己的那一份。程序会把它写进记录头，但没有东西可以核 [C05]。

## 六、请裁定

放行件里有三个科学取值，程序不替您选，只给建议。前两项依据在收过的文件里，第三项没有登记过。

|要定的|建议|依据|
|---|---|---|
|可用性检查里的匀速预测用哪条规则|`latest_consecutive_pair`，最近一对相邻的有效帧|登记的读取程序就是这条 [C51]，已收的 `profile39.py` 也写明检查用的是这条 [C52]。两条规则在第 19 帧缺失时才不同；有几个窗不同，免标签那一遍会数出来。第 12b 项另用自己登记的规则，不受影响|
|没有标注的窗怎么算|`no_label_rows`，不出标签行|登记的读取程序对这种窗给的是“没有”，不是空集合 [C53]。给空集合的话，每个没有标注、又有候选物体的窗会多写出最多 12 个数，例如“选中率 0”，混进平均里 [C54]。选这一项要改已收文件 `fit29/main.py` 的一行。这一行现在没有装，不装的话，免标签那一遍会直接拒绝。您选定以后我来装上、重跑一遍、重出草稿，程序摘要会和这次交付的不同。自造数据里两种写法都走通了 [C30][C57]|
|两套独立拟合最多允许差多少毫米|0.000001 毫米|没有登记过数值。整套规模的自造数据里，两套拟合的数值最多差 2.7e-12 毫米，分界值最多差 4.6e-11 毫米 [C29]；真分开的那一次，分界值差了 47 毫米 [C56]。取 0.000001 毫米，两边都离得很远。取得太严，会在标签读完之后才拒绝，那一颗就作废。免标签那一遍会先按十分之一的容差，在真的特征上试一次。另一个取值管两份特征的差，建议 1e-9，开标签之前就用真数据核完，不会花掉读取|

第一项请转告 Wayformer 那条线：它的读取程序给检查传的是另一条规则，对它的数有没有影响我没有核。

还要您定的五件：

1. **`accept` 这个出口留不留。** 它有两种用法。一是某项分析怎么也算不出来，或进程死后缺了几份，由人放行其余的，缺的写明；不留的话，那一颗只能停在那里，后两颗也不起。二是验收说某份记录不对，由人看过后仍放行，合并会照用这份记录。我建议两种都留，凡是停在“验收说不对”的，都由您本人回话。第一种用法要回话两次，第二次也停在这里，所以也要您回。程序不核 `by` 写的是谁，这一条靠约定。
2. **06 开过标签以后，放行期不再管 07、08，要不要就这样。** 我建议就这样，不然 06 停着等人时过了期，07、08 就读不成了。代价是 06 开了标签以后，07、08 会自己接着起，什么时候读都不再受期限约束。您若要另设一个期限，我得改程序再重测。
3. **07、08 的账本从 139 搬到 241。** 见第八节。搬不搬、什么时候搬，请您定；搬完以前首读起不来。
4. **到 241 和 139 只读看一次验收回执**，取 06 的 F、C 和 07 的 C 的核对摘要，好把放行件补全。不开账本，不动任何文件。
5. **C 只试一次，要不要改成停下来等人。** 现在 C 读盘或写盘偶然出一次错，这一颗就没有 C，标签还在内存里也不重试 [C40]。这是照已收的写法“C 不影响 F”做的。我建议改：停住，给 `stage`（整段重算，约 26 分钟，另加重读约 170 GB 账本的时间）和 `accept`（不要这颗的 C）两个词。改动很小，您同意我就改，改完重测。

## 七、复核

请了没有参与编写的会话，分七轮看。回报留在会话记录里 [N02]。

前三轮八个会话看程序，一共 42 条，互相有重复：

- **19 条会白白丢掉或弄坏一次读取。** 全部已改。最要紧的几类：放行期在 06 读完后才到，07、08 就再也起不来；标注没读到，整颗作废；两套拟合对不上时，要到标签读完才发现；进程在交接前死掉，已写好的记录接不上。
- 3 条会在开标签之前误拒，已改。
- 8 条说测试或核对抓不住错误，补了 7 条。补完以后，拿复核者做的五个改错版本再跑，五个都被抓住 [C45]。
- 12 条小处，改了 9 条。

没有改程序的共 4 条：验收回执没有东西可核（第五节末尾）；手工重跑会留下缓存文件、自造数据看不出分界取错（都在第八节）；自造的放行件可以把整个盘写成自造目录，只影响排练。

第四轮起，今天傍晚到晚上，专看一段：进程死了以后，怎么从已封存的记录接手。每轮换一个会话，看上一轮的改动。

- **第四轮 5 条，都已改。** 最要紧的一条：F 的记录都已封存，进程却死在算 C 的时候，这一颗原来接不回来。现在 F 能接回来；C 就没有了，要人放行才交接 [C17][C18][C19][C20][C39]。
- **第五轮 5 条，都已改。** 旁边某份记录坏了一个字节，这一颗就再也接不上；备用盘没有挂上时，程序不说就让人放行；第二次补交接时，漏报 C 没有了；一种交接文件会让合并永远起不来；没有记下来的失败次数，没有写明 [C46][C47][C48][C49][C50]。
- **第六轮 5 条，都已改。** 多数是进程死了、同时又坏了或少了一个文件：F 或 C 的主记录不见了，状态文件或日志坏了一个字母，备用盘整个没挂，第二次重算死在半路（这一种的文件是照样子摆出来的，没有真跑） [C65][C66][C67][C68][C69][C70]。
- **第七轮（收尾）没有找到会丢读取、交错记录或漏报缺项的问题。** 它把六次完整运行在每一处封存之后都截断一次，拿补出来的交接和原进程写的逐栏比：封存的记录、摘要、缺项全都一致。只有两处小差别，都只关系到“哪几次失败的尝试记了名”，不影响任何数。我没有改，写进了接口说明 [N02]。

另有两个会话核这份正文，20 条和 16 条，都照改了。

**第四轮起的改动都在 241 试跑之后。** 改的只是进程死后接手的那一段，和父进程怎么判断能不能接手。拿着标签读取、合并、验收的部分一字没动 [C15]，所以第二节的时长和内存仍然作数。新改的这一段只在本机走过；放行前把程序放上 241 时，我会用 60 窗自造数据再走一遍，连同新加的情形，估计 20 分钟以内；上次十二种情形用了约 11 分钟。

用收过的程序有没有走样，另外核过：`code` 里 68 个沿用的文件都与原件逐字节相同；另有一个只含一行说明的包标记文件是我加的 [C08]。

## 八、没有验证的，和用之前要知道的

- **真标签源没有接。** 程序要到开了标签以后才查得到这几件事：标签里的窗与评测窗名单一致、顺序一致、一个不少；每个窗三十个未来时刻都有效，坐标都是有限数；标注里没有名单之外的窗，物体编号是文字。哪一件不对，这一颗就花掉，`stage` 也救不回来 [C43]。接标签源的人要拿标签生产时的验收记录逐件证明，写进交付，不能为此打开标签。接好以后，先用同样格式的自造文件走一遍，再写放行件。
- **正式账本这次一本都没有打开。** “不碰标签再打开一遍”只在自造数据上做过，用的是同一个读取函数。
- **硬盘读取的时间没有量。** 整套规模的自造账本是在内存里现做的，没有从硬盘读。按程序打开的次数和正式账本的大小算，一颗的免标签那一遍要读约 285 GB，正式读取约 170 GB，三颗合计约 1,365 GB [C55]。这一段时间要另加，241 那块盘多快我没有量过。
- **正式读取的前一段最怕出事。** 标签一开始就读进内存，随后才从硬盘读账本、再计算。从开标签到 `F_product` 封存，断电、重启或进程被系统结束，这一颗都救不回来 [C36]。合并要三颗都在，少一颗就没有合并结果。硬盘越慢，这段越长，所以要先量盘速。
- **07、08 的账本在 139，修正表在 241。** 修正表按规定不外发，首读只能在 241 上跑。07、08 每颗四本、一共八本账本要先搬过来，约 230 GB。这一步没有派过，也没有估过时间。
- **程序只防同一份放行件重复读。** 换一份放行件、换一个运行目录，它不知道标签已经读过，会再读一遍；复核时在自造数据上试出来了 [N02]。所以 06 开过标签之后，不能再发第二份放行件，除非您另有裁定。
- **整个运行目录和备用目录都是私密的，当标签看待。** 里面有三颗逐窗的记录（带窗名）和合并的读数表。只有 `admin` 这一层没有窗名和带小数的读数，但看得出过没过可用性检查、哪几格按规定不印，验收输出里还可能有某一支在几个窗动作这样的个数 [C30]。
- 有人要手工重跑两份验收程序时，要设单线程并加 `-B`。不加 `-B` 会在程序目录里留下缓存文件，后面的步骤就会拒绝启动 [C86]。建议把程序目录设成只读。
- 自造数据里，三颗用的是同样内容的窗口清单，历史长度的分界按评测窗和按全部窗算出来一样。这一处取错了，自造数据看不出来；程序按读取地图的写法取评测窗。

## 九、验收计划

计划是 `ACCEPTANCE_PLAN_r1.md`，摘要在第一次运行之前记下 [C06][C07]。

下面除 P14 外，都用交付的这一版程序在本机重跑过，输出在 `records\final`。

|条目|结果|
|---|---|
|P1 一条命令走完三颗和合并|通过 [C30]；标签中途断掉时停在 06 [C36]|
|P2 标签每颗只开一次，且先有访问记录|通过 [C30]。逐次核对开文件那一刻记录在不在|
|P3 没写全不结束|通过 [C33][C32]；回话摘要不对或词不认识，程序不动 [C32]|
|P4 重开的 F 变了就拒绝|通过 [C32]，由文件摘要拦下。C 走同一个读取函数，没有单独试|
|P5 两份验收在收尾前跑|通过 [C32][C37]|
|P6 C 没到不影响 F|通过 [C40]|
|P7 认名字|通过 [C11]|
|P8 与不经过父进程的另一条路逐字节相同|三颗各十份记录全同；合并的八个文件里七个全同，退出记录只差时钟。把一个窗一个时刻的一个坐标挪 1 毫米，三十份记录全变 [C10]|
|P9 放行件错一处就不起|通过 [C12][C31]|
|P10 真实模式不起|通过 [C12][C31]|
|P11 后面几颗的输入坏一字节，三颗都不起|通过 [C31]；读取程序自己的核对 [C13]|
|P12 不会有两个父进程|通过 [C44]|
|P13 管理文件里没有窗名和读数|通过 [C30][C32]。查的是窗名和带小数的数，整数个数没有查|
|P14 整套规模|见第二节。用的是改动之前的一版|

计划之外另加两样：两套拟合真会分开的那套数据，在开标签之前就被拒 [C14]；进程在各处死掉之后能不能接上 [C16][C17][C18][C19][C20][C34][C38][C39]。其中一份小检查原来用的自造记录只有摘要、没有文件，新程序会逐份打开，所以旧的那份不再通过；我改成带文件的 `unit25.py` 重跑。没有 `F_product` 时补交接，仍然是拒绝，只是拒绝的词从 `acceptance_refused` 变成 `nothing_to_close`。

## 十、08B 与两份 O_CERT 收货

|件|结果|
|---|---|
|08 C（原运行）|**退出码 1，失败标记永久保留。** 停在最后一次资源检查，两本账本此前都已写完并回读 [C61]|
|08B|只跑一次，补验收通过，已封存 [C62]。您今天上午已收下|
|O_CERT 07|10:20 起，13:16 完。5,858 窗、148,468 个动作，生成和核对两步退出码都是 0 [C24]|
|O_CERT 08|10:37 起，13:22 完。5,858 窗、148,468 个动作，生成和核对两步退出码都是 0 [C25]|

- 两份各跑一次，同卡并行，权重、输入和精度照旧。末槽核对在核对那一步里，逐窗做过 [C63]。32 个核对窗里 64 条路和前六条全部逐位相同，没有一次换序或换首选 [C24][C25]。
- 07 的回执比 08 多一项 [C64]：139 上有一个系统库 `libnss_sss.so.2`，文件与 07 主账那时不同。它只用来查系统用户名，不参与计算。程序核对过现在的摘要和属主，记进了回执。
- 时间都是 139 的钟，比本机慢约 4 分钟。
- 08B 和两份 O_CERT 只算生产验收，不解除科学锁，没有读真值，没有评分 [N01]。
- 139 上的文件都留在原处，没有删，也没有搬。

## 十一、文件

都在 `D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent`。

|文件|SHA-256|
|---|---|
|`code\parent41.py` 入口|`09ced09b239b0a464e6a226449bdee326e7590f641ce08b722982e30e4db5f7e` [C71]|
|`code\seed41.py` 一颗的读取|`9649eb5cda6806fdbe3a7a9a538e911cccd5c731951f31add7110be609176e8c` [C72]|
|`code\prelabel41.py` 免标签那一遍|`abbeb59e3d59860f9faf9cd513f12c737f5afda98073b1b2c52d05e422d419c9` [C73]|
|`code\joint41.py` 合并|`80dd27252220576426eb31b767907fd1fb6050cff8eb657366d43b8d68b8192c` [C74]|
|`code\common41.py` 共用部分|`5bd2c3bc413a51da8d5fb96fa5bb621d9e87e1b185c6fc8b48704a38218dd42e` [C75]|
|`code\ledger41.py` 账本读取|`4c2e7578f2a4da7a0405cfb2eea3c8e0ba38b5297cc8983454ba75c008f396a9` [C76]|
|`code\store41.py` 私有存储|`7de91689be31c4afd9cfca645a28a40770e9b1652b6fe871024eba7cdc067ec2` [C77]|
|`code\release41.py` 放行检查|`2ec74a14cc2b7d4be5d584d5f070c2fd0a150b53590473082c2613cfa20b71aa` [C78]|
|`code\labels41.py` 标签源的接口，只有自造的一种 [C87]|`5cc68dccb9a74b8bc2195976ef3bf0eabef4e91efce6638cbdead07a83800a76` [C79]|
|`RELEASE_DRAFT_MTR_WOMD_20261223.json` 放行件草稿，不能用来起跑|`70be379a94fafad4cb22dc48ad81be5a91243f8d91c13ddfd72e92fa7640f06a` [C80]|
|`RELEASE_DRAFT_OPEN_FIELDS_20261223.txt` 草稿里还空着的格子|`8c057098ab9b0dd489e53704619633bf52ae796c2fb9c968a3ff78a4571c20cc` [C81]|
|`proposal\main_no_label_rows.diff` 第六节第二项要的一行改动，未装|`cece67922e57179629ec89a5d17d01104ba070a82b85eed27038377ca71e8947` [C82]|
|`INTERFACE.md` 接口说明|`c9b75814db804ed6e19cc7fa33f468ed6e6b4c4a03a3a391797f7aa176e80d3f` [C83]|

`code` 全部 78 个文件的摘要在草稿的 `code` 一栏里。草稿里登记的就是这一版 [C42]。

```claims
C02 | sha | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 6d87b6c79d0abfd6946aeecab82b5e5f86642babc92edeec12beca97ce697c95
C03 | sha | T5\cl1340_signatures_womd_pages\SIGNATURE_RECORD_MTR_NDPNET_WOMD_20261223.md | 082df4f1d2ed953b91dde31d87a3d3c74a3e02881118ac74601e908eedbfca8b
C04 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\page01.txt | 3 | contains "page names projection39.py \| observed True"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\code\release41.py | 18 | contains "its acceptance and not another one: no step compares them with anything"
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\ACCEPTANCE_PLAN_r1.md | 4563509e829ff5680befecf84672d8b288f793bb790190143b11b23c7dcc029e
C07 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\PLAN_DIGEST_r1.txt | 2 | contains "recorded 2026-12-23 10:59:37"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\origin41.txt | 8 | contains "found nowhere: [('primary_local/__init__.py'"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\final\direct41.txt | 47 | contains "failed=0"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\final\test_store.txt | 224 | contains "checks=74 failed=0"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\final\test_release.txt | 2534 | contains "checks=297 failed=0"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\final\test_ledger.txt | 220 | contains "lines that do not agree 0"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\final\split21.txt | 4 | contains "ok   at least one seed is refused in compare_fold"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\same23.txt | 5 | contains "all the same: True"
C16 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\final\unit25.txt | 28 | contains "failed=0"
C17 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\final\state25_c_pass.txt | 19 | contains "failed=0"
C18 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\final\state25_product.txt | 19 | contains "failed=0"
C19 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\final\state25_changed.txt | 25 | contains "failed=0"
C20 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\final\state25_spare.txt | 16 | contains "failed=0"
C21 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\trial_numbers41.txt | 1 | contains "total 7061 s = 1 h 58 min"
C22 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\trial_numbers41.txt | 10 | contains "a03 largest peak of one process 5619 MB"
C23 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\trial_numbers41.txt | 15 | contains "before my trials 92%, during a03 94%, after it 96%"
C24 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\trial_numbers41.txt | 16 | contains "O_CERT 07 state CLOSED exit 0 windows 5858 actions 148468"
C25 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\trial_numbers41.txt | 17 | contains "O_CERT 08 state CLOSED exit 0 windows 5858 actions 148468"
C26 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\trial_numbers41.txt | 10 | contains "three label-free passes at once 16585 MB"
C27 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\trial_numbers41.txt | 12 | contains "a03 on 60 windows: situations 12 with a failure 0"
C28 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\trial_numbers41.txt | 13 | contains "a03 on 60 windows: comparison with the other way, exit 0 failed 0"
C29 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\trial_numbers41.txt | 11 | contains "largest distance of the two fits: values 2.7e-12 mm, thresholds 4.6e-11 mm"
C30 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\final\run41_plain.txt | 78 | contains "checks=17 failed=0"
C31 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\final\run41_refuse.txt | 85 | contains "checks=21 failed=0"
C32 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\final\run41_person.txt | 91 | contains "checks=20 failed=0"
C33 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\final\run41_by_itself.txt | 78 | contains "checks=17 failed=0"
C34 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\final\run41_review.txt | 88 | contains "checks=20 failed=0"
C35 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\final\run41_expires.txt | 89 | contains "checks=20 failed=0"
C36 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\final\run41_spent.txt | 49 | contains "checks=8 failed=0"
C37 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\final\run41_lasting.txt | 83 | contains "checks=18 failed=0"
C38 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\final\run41_judged.txt | 94 | contains "checks=22 failed=0"
C39 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\final\state25_memory.txt | 16 | contains "failed=0"
C40 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\final\run41_no_C.txt | 81 | contains "checks=18 failed=0"
C41 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\check_draft41.txt | 1 | contains "programs that hold a digest of the page or of the signature, whole or its first 8 \| observed []"
C42 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\check_draft41.txt | 4 | contains "the entry refuses the draft \| observed (10, 'open_field')"
C43 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\final\run41_numbers.txt | 50 | contains "checks=8 failed=0"
C44 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\final\run41_gen60_parents.txt | 31 | contains "checks=3 failed=0"
C45 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\mut21\SUMMARY.txt | c0f120b7ef70664f74155c52f4e53b6a5d79fa7ebc2fb82017b2d55444c45f9f
C46 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\final\state25_damaged.txt | 25 | contains "failed=0"
C47 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\final\state25_gone.txt | 19 | contains "failed=0"
C48 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\final\state25_noroot.txt | 19 | contains "failed=0"
C49 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\final\state25_back.txt | 22 | contains "failed=0"
C50 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\final\state25_noC.txt | 19 | contains "failed=0"
C51 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\scorer\reference_predictors.py | 23 | contains "Latest consecutive valid velocity pair"
C52 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\profile39.py | 8 | contains "uses another program (the latest consecutive pair)"
C53 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\seed_main.py | 258 | contains "sel = None"
C54 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\unannotated01.txt | 1 | contains "empty set: 38 cells, 12 with a value"
C55 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\passes41.txt | 7 | contains "seed_20261008 times each window is opened {'C': 1.0, 'F': 2.0, 'O': 1.0, 'O_CERT': 1.0} \| real ledgers GB 170"
C56 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\makeup41\before_ONE\tau1.txt | 14 | contains "largest tau difference 46.7 mm"
C57 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\final\run41_no_label_rows.txt | 78 | contains "checks=17 failed=0"
C61 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\tail08b_classify_c1.out | 2 | contains "RESOURCE_MARGIN"
C62 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\tail08b_collect_c1.out | 2 | contains "SEALED"
C63 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\tail08\ocert07_r4\verify_order.py | 6 | contains "O-1  that permutation moves object o to the last occupied slot"
C64 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\receive_cert07_c3.txt | 28 | contains ""nss": "mapped_validated""
C65 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\final\state25_noF.txt | 19 | contains "failed=0"
C66 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\final\state25_statekey.txt | 25 | contains "failed=0"
C67 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\final\state25_digit.txt | 25 | contains "failed=0"
C68 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\final\state25_logline.txt | 19 | contains "failed=0"
C69 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\final\state25_stages.txt | 19 | contains "failed=0"
C70 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\final\state25_mount.txt | 19 | contains "failed=0"
C71 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\code\parent41.py | 09ced09b239b0a464e6a226449bdee326e7590f641ce08b722982e30e4db5f7e
C72 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\code\seed41.py | 9649eb5cda6806fdbe3a7a9a538e911cccd5c731951f31add7110be609176e8c
C73 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\code\prelabel41.py | abbeb59e3d59860f9faf9cd513f12c737f5afda98073b1b2c52d05e422d419c9
C74 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\code\joint41.py | 80dd27252220576426eb31b767907fd1fb6050cff8eb657366d43b8d68b8192c
C75 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\code\common41.py | 5bd2c3bc413a51da8d5fb96fa5bb621d9e87e1b185c6fc8b48704a38218dd42e
C76 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\code\ledger41.py | 4c2e7578f2a4da7a0405cfb2eea3c8e0ba38b5297cc8983454ba75c008f396a9
C77 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\code\store41.py | 7de91689be31c4afd9cfca645a28a40770e9b1652b6fe871024eba7cdc067ec2
C78 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\code\release41.py | 2ec74a14cc2b7d4be5d584d5f070c2fd0a150b53590473082c2613cfa20b71aa
C79 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\code\labels41.py | 5cc68dccb9a74b8bc2195976ef3bf0eabef4e91efce6638cbdead07a83800a76
C80 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\RELEASE_DRAFT_MTR_WOMD_20261223.json | 70be379a94fafad4cb22dc48ad81be5a91243f8d91c13ddfd72e92fa7640f06a
C81 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\RELEASE_DRAFT_OPEN_FIELDS_20261223.txt | 8c057098ab9b0dd489e53704619633bf52ae796c2fb9c968a3ff78a4571c20cc
C82 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\proposal\main_no_label_rows.diff | cece67922e57179629ec89a5d17d01104ba070a82b85eed27038377ca71e8947
C83 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\INTERFACE.md | c9b75814db804ed6e19cc7fa33f468ed6e6b4c4a03a3a391797f7aa176e80d3f
C84 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\code\parent41.py | 3 | contains "the release alone; nothing is written"
C85 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\code\seed41.py | 198 | contains "while staged.unfinished(out):"
C86 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\code\release41.py | 9 | contains "a __pycache__ or an empty folder too many refuses"
C87 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\code\labels41.py | 59 | contains "label_source_not_attached"
C88 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\code\seed41.py | 207 | contains "('finish', 'accept', 'end') if staged.kept(out.receipts, 'F_product') else ('finish', 'end')"
C91 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\final\state25_lost.txt | 22 | contains "failed=0"
N01 | nocode | 分级与范围说明
N02 | nocode | 本会话内的独立核对，回报留在会话记录里
```
