# MTR WOMD：首读收尾准备（合并交付）

Tier 1 - 若有错，首读会停在半路，或者把某一颗的一次读取白白花掉；首读之前都能改正 [N01]。
Action: none

写于 {{NOW}}，MTR WOMD（241）。答的是 12-23 的派发和补充一 [C01][C02]。没有接真标签，没有打开真标签和标注。**首读没有批**，登记页、签字件和科学锁都没有动 [N01]。

## 一、结论

- **派发和补充一要的都做了，只差给主线总表的那一页**，等这份过闸、有了摘要就写。程序是第二版，放在新文件夹里；第一版原样留着。
- **真账本上的免标签预跑：** {{DRESS_LINE}}
- **两套拟合和两份特征的最大差：** {{APART_LINE}}
- **两条匀速规则结果不同的窗：0 个**，5,858 窗都相同，可替换的 3,247 窗也都相同 [C03]。对谁都没有影响。
- **离首读还差：** 解除科学锁的文件、您的首读批示和放行期。放行草稿里只剩这些空格 [C04]。签过的登记页、签字件和放行件由我的会话在起跑前放到 241，次序写在看守说明里 [C20]。

## 二、真账本上的免标签预跑

{{DRESS}}

## 三、账本搬运

{{TRANSFER}}

## 四、程序改了什么

|派发要的|做成了什么|自造数据里走过的|
|---|---|---|
|C 出错停下等人|停住，给 `stage` 和 `accept`。`stage` 用内存里的标签整段重算；重算出的 F 必须与已封存的逐字节相同，不同就停，只有您能回话|C 坏一字节、C 写不进去、重算成功、重算时改一个数、重算时标签源再被叫到（拒绝）[C10][C11][C12]|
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
- **“三十个未来时刻都有效”的资格回执：没找到。** 本机点名的目录里没有。按程序的写法，它在 241 的 `/home/thsxw/WF-MAIN-CL1313-a01/WF-MAIN-CL1313-06-a01/qualification.json`（07、08 同样）。那个目录不在这次的读取范围里，我没有打开。要的话，只需看一眼里面 `counts` 和 `validity` 两栏；程序自己也会逐窗核，不对就拒 [C18]。
- **真绑定文件先核过一遍：** 5,858 窗的绑定和模型吃进去的历史全部通过 [C37]。没有打开场景文件，也没有打开标注。场景文件和标注文件在不在、解码程序的摘要对不对，要到正式放行件起跑时才第一次问到；那时不过，不花标签。
- **场景文件里有一个摘要不对，或者连读十次都读不出，那一颗就花掉了。** 标签没有读全，程序只给 `end`，谁也不能回 `stage`。那五千多个场景文件的摘要在放行之前没有核过，因为它们里面就有标签 [C19]。

**时间戳不在 0.1 秒格子上的窗：只计数，不拒绝。** 您 12-24 01:08 已准 [C41]。Wayformer 首读也只核第 20 帧的时间 [C35]，这种窗照样给分。

锚点以前的各档，在真绑定文件上逐窗数过，没有打开场景文件和标注：

|偏离超过|5,858 窗：以前任一帧的时间|5,858 窗：最后一步的步长|可替换的 3,247 窗：以前任一帧的时间|可替换的 3,247 窗：最后一步的步长|
|---|---|---|---|---|
|1 毫秒|864|6|450|2|
|10 毫秒|226|2|104|0|
|50 毫秒|24|2|11|0|

- 最大偏离：任一帧的时间 289.7 毫秒 [C34]，最后一步的步长 100.0 毫秒 [C38]。程序自己数的是 50 毫秒那一档，也是 24 窗 [C37]。1 毫秒那一档，我更早用另一种读法数得 865 窗，差一窗；其余两档相同 [C34]。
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
- **摘要被拒以后，只有您能回 `stage`。** 回了等于把那个文件再读一遍，所以我的会话不回，回话脚本也不让 [C21]。
- 免标签预跑不读标签，没有重试次数。真读之后，这个数由我写进共用访问日志的结果行和首读交付。

## 六、241 上的 60 窗

**定稿走完一遍，都通过** [C40]。31 项，12-24 01:52 到 02:02，241，只用 CPU，全是自造数据。

查看脚本和回话脚本今早又改过，看守说明重写过，所以另走了一趟：用看守说明里那条命令起父进程，照它说的看、回话、补交接，从 06 一直走到合并，25 项都对 [C47]。这两个脚本不在程序文件夹里，不影响预跑。

定稿那一遍分两趟，因为第一趟的包里漏放了一个查看脚本，有六项起不来，补上后单独走了这六项。两趟的程序逐文件相同，和预跑用的那份也相同；预跑的启动脚本会先核这一点，不同就不起。

走过的有：

- 正式标签源的整条入口：60 个自造场景文件，从放行检查到合并；
- 标签源和旧的表格来源，两种走法的 38 份记录逐字节相同；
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

{{REVIEW3}}

删除脚本和搬到 D 盘的证据另有复核，见第十节。

## 八、补充一的几条

|条|结果|
|---|---|
|一　先单独读 06|写进了看守说明，查看脚本会把四处逐条印出来 [C20]|
|二　谁回话|写进了看守说明。回话用脚本放，没有您原话的 `accept`、`end` 会被拒 [C20][C21]|
|三　多报两个数|见第二节。`independent.py` 一个字节没有改 [C22]|
|四　免做那三份的条件|定稿后用脚本重核，两条都成立 [C22]|
|六　读后按速度、按投影分档的表|**够** [C23]。窗次序、逐窗 W4 和 W2、出手标志在 `F_product` 和 `F_acted` 里，投影在 `F_decision` 里，自车在第 20 帧的速度从无标签输入里取。有两点先说明：没过可用性检查的那一颗没有这些量；出手本来就要投影够大，所以按投影分档的出手率会随档位上升，这是定义带来的|

**派发第六节里还没有说到的：**

|件|结果|
|---|---|
|三个核对摘要|都取到了，填进了放行草稿。06 的 F 和 C 在 241 的验收回执里 [C42][C43]，07 的 C 在 139 的验收回执里 [C44]|
|阳性对照|不进放行件，也没有重跑，引用 Wayformer 那一次的：空白和打乱的 W4、W2 为零，植入的认得出来 [C45]。拟合和评分的 23 个程序文件与那边逐字节相同 [C46]|
|误差半径|不进放行件，没有算。三颗的 C 都在，两种分批直接比。哪一颗丢了 C，首读交付里会写明没有算和原因|
|共用访问日志|这一轮没有写，因为没有开标签。真读时由我的会话写：开始前一条，每颗结束后一条|

## 九、其余要交代的

- **S5 有几段慢了，一部分是我造成的。** 241 上在跑的 S5 是别的任务。分开说：
  - **我读盘会拖慢它。** 它自己也要读 `/home` 那块盘。12-24 00:42 起交替量了五对：不读时三个进程平均有 85.5% 的时间没有在等，我全速读时降到 66.0% [C33]；用的已经是磁盘的最低优先级。
  - 更早的 00:28 量过三对，结果不齐：第一对从 89% 掉到 9%，后两对我每秒读 92 和 102 MB，它一直是 100% [C36]。为什么不齐，我没有查清。
  - 12-23 22:01 那一眼，那块盘的读取几乎全是我的，每秒 98.6 MB，盘有 88% 的时间在忙，S5 只有 28% [C48]。
  - **我的程序有时落在它的核上。** S5 固定在 0、1、3 号核。00:26 起，我的程序都挪到 8 到 23 号核。
  - **另有一部分不是我。** 241 上有别的用户在跑编译，常把 24 个核占满。12-24 01:04 到 01:34，S5 几乎没有拿到盘 [C24]；它在 01:04 就掉到 5%，01:19 看到别的用户在往 `/home` 打包、编译 [C25]。**但 01:16 到 01:37 我自己的一趟 60 窗测试也在那块盘上写东西**，不能说后半段与我无关。之后的测试都挪到了另一块盘。
  - 现在的做法：一个小程序每 5 秒看一次 S5 是不是在等，等得多就把我的读盘压到每秒 3 MB，恢复了再加上去。S5 的进程、核、目录都没有动。{{S5}}
- 搬运多用了一台机器：241 到 139 直接连不上，由 133 从 139 拉到 Lab Drive，241 再从 Lab Drive 收。用的都是现有登录方式，没有新建钥匙，没有问密码。
- 241 上另外打开过一个程序文件 `causal_labels_pb2.py`。它是解码标注用的消息定义，不含标签 [C26]。
- 放行件的五条条件里，第 3、4 条的程序名从 `check_records40.py`、`check_extra40.py` 换成了 `42`。新的两份调用旧的两份，再多核 `F_decision` 和标注的取法。
- 验收计划第二版 `ACCEPTANCE_PLAN_r2.md` 的摘要在第一次运行之前记下 [C31][C32]。其中 C1 那一行写错了停住时的名字和给的词；程序按补充一第二节做，名字是 `C_failed`，只给 `stage` 和 `accept`。C4、D3 两行是我加的。
- 旧测试的预期跟着程序改过的有这些 [C27][C28][C29]：验收没跑出结论时的那个词；锚点后一步 0.2 秒，从“拒绝”改成“收下并计数”；进程死后那一份回话，从反复核对改成交给负责人；重算以后缺的记录先自己补，所以状态文件少写一份，同一件事也只问一次；C 自己停下、进程又死在第一份状态之前，原来不用回话就收尾，现在要您放行；共用访问日志写相对路径不再拒；匀速规则和“没有标注的窗”只认您定的那个值；两个程序名和 `F_decision` 这个名字。
- 今晚新加的检查里，我自己的预期写错三处：“重算 C 时改一个数”和“复核”那两项的日志行数，还有今早查看脚本测试里的一处 [C30]；查看脚本的测试挑错过一次目录。都按确切的值改对，没有放宽。改动脚本和改之前的输出都留着。
- 没有验证的：真标签文件里的未来那一半若本身有错，任何检查都看不出来；真标签源只用自造文件走过。
- 我自己的失误 [N01]：按会话记录数，昨晚起在本机敲过三次没有实际内容的 `python -c`、一次 `python -m json.tool`、三次空的 `python -`，都没有碰数据；两条写在不存在的路径上的删除命令被拦下，什么也没有删；C 盘清单第一版有一句写错，见第十节。今早往 241 发 60 窗测试时路径写错一次，建目录之前就停了，什么也没有建。复核的会话有几次多列了点名目录旁边的文件名，没有打开；有一个在 `/tmp` 写过一个小文件。

## 十、C 盘

**到现在没有删任何东西。** 等这份脚本有人读过、您回“删”，才运行，只运行一次。

|件|位置|SHA-256|
|---|---|---|
|删除脚本|`exec\cl1330_mt\c_drive\delete_c_1224.py`|`6613d8080ec5b168cf9b85710c93891e2a66a7fc440ccb2c93cce980e2d6eb91` [C50]|
|清单第二版|`T5\cl1343_c_drive_20261224\LEFT_MTR-WOMD-241_20261224_r2.md`，逐条路径在同名的 `_DELETE.tsv`|`5c570b6f8d796deed60e8656cfbd2725e0dce0961f722e69b3071f3b5a88cce7` [C51]|

- **要删的是 154 条，30.68 GB**，都在 10 MB 以上，含这一轮测试的 4.4 GB [C52]。其余 370 条不到 0.1 GB，留着。
- **证据已搬到 D 盘，逐份核过 SHA-256。** 共 58,639 份、577 MB，在 `exec\cl1330_mt` 的 `from_c_1224` 和 `from_c_1224_b`，各有一份 `MANIFEST.tsv` [C53][C54]。您点名的四份在第一个文件夹的 `scratch\w\review26`。清单第一版那句错话已在第二版里改正。
- **脚本没有对真清单运行过**，连它只看不删的那一档也没有。条数和字节数是我另用只看不改的小程序数的；另有一个小程序借它的函数看过一遍真文件夹里的链接，也只看：清单以外留下的 10 个链接，没有一个指进要删的条目。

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

**怎么跑：** 您回“删”以后，我在后台运行一次，约五分钟，输出和回执都留在 D 盘。那几分钟里我不在草稿文件夹里做别的事。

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
|`watch\look41.py` 查看脚本|`c388eda0fe5445223b7d0f0094d4481795d724d742d2f476fb8af96035c582d4` [C67]|
|`watch\answer41.py` 回话脚本|`9ccdc65e23521bbefcbd8219724b986bdd24d64fab64bf667dec3d9f824b5ff3` [C68]|
|`WATCH_MTR_WOMD_FIRST_READ_20261224.md` 看守说明|`dd62b7fc3e2b867dcaede2ab9a53d2cd59e983fc9d514052a92119665479f3f9` [C71]|
|`INTERFACE_r2.md` 接口说明|`d24bd7cbc27d7c83deb76c85bf6a3529f05f3f61bfe0af0825fc986b8d1f9ecd` [C72]|
|`ACCEPTANCE_PLAN_r2.md` 验收计划第二版|`fd82eaa15a3383a01e7777d969f823b70de87acc22f5c79755d4e71ea21d95e6` [C73]|

```claims
C01 | sha | T5\cl1341_mtr_first_read_prep\DISPATCH_MTR_FIRST_READ_PREP_20261223.md | 8326dc288b175cd50c537676748637dddf7e7d9ce2b2678bb3fa7e0432c9a3ff
C02 | sha | T5\cl1341_mtr_first_read_prep\SUPP01_MTR_FIRST_READ_PREP_20261223.md | 49d8f150877d61a1c0415801ab58e069373f6b827f722f9c187c221a0f147c43
C03 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\site241\b05_b06.txt | 182 | contains "all: windows 5858 \| same 5858 different 0"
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
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\WATCH_MTR_WOMD_FIRST_READ_20261224.md | dd62b7fc3e2b867dcaede2ab9a53d2cd59e983fc9d514052a92119665479f3f9
C21 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\watch33\test_watch41.txt | 315 | contains "failed=0"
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
C40 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\site241\w19.txt | 18 | contains "60 windows: 31 cases with rc 0, none without"
C41 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\RULING_20261224_0108.txt | 16 | contains "算同一次访问"
C42 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\transfer\t01_241.view | 103 | contains "PINS 06 F"
C43 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\transfer\t01_241.view | 105 | contains "PINS 06 C"
C44 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\transfer\records\t01_139.out | 205 | contains "PINS 07 C"
C45 | line | T5\cl1314_keyan10\SUMMARY_CL1314.md | 11 | contains "空白与打乱的 W4、W2 均为零"
C46 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final32\second_fit_check41.txt | 10 | contains "same 23:"
C47 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\site241\b09_watch.txt | 106 | contains "checks=25 failed=0"
C48 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\dress\d03_241.out | 27 | contains "sdb read MB/s 98.7505"
C50 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\c_drive\delete_c_1224.py | 6613d8080ec5b168cf9b85710c93891e2a66a7fc440ccb2c93cce980e2d6eb91
C51 | sha | T5\cl1343_c_drive_20261224\LEFT_MTR-WOMD-241_20261224_r2.md | 5c570b6f8d796deed60e8656cfbd2725e0dce0961f722e69b3071f3b5a88cce7
C52 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\c_drive\MADE_delete_c_1224.txt | 1 | contains "entries 154 files 365840"
C53 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\from_c_1224\MANIFEST.tsv | 3335e8d389c225f60b6791860e11615608a511443b93dd967088961fe20f4916
C54 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\from_c_1224_b\MANIFEST.tsv | babbc77a4c0551aadb1e713b0e5a19e3583301179083624c6ad49550ec7febe9
C55 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\c_drive\TRY_delete_c_1224.txt | 87 | contains "cases wrong 0"
C56 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\size4_verify.txt | 14 | contains "wrong 0"
C60 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\parent41.py | 95356fcb8fbe3397730eed710829b9d09b74dc39af7e775e68992b959274ccc1
C61 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 49a051e23cbb46e9e275f2202c0893b5720910b1cb1568ab3b29f54c12cc203a
C62 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 6e7cea0feade8c2a11d8e4adf8f4f11e5c01b3ff9b39df105972c41e376bfbb5
C63 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\release41.py | a96a48572ff818ffbcdb1c61b65ebc0faa6ba147412514777fa5982dd9a09787
C64 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\prelabel41.py | b1aab53ca9d5c12e1512463212bf65e781c3bc1149f0281795a6ae643ef8f096
C65 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\check_records42.py | 1dd0ed89ffe8ac47e575a64b8d4f23270fcdfbc1423c037951784e11bfb98b42
C66 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\check_extra42.py | 9bbc897a9018207391198bcdcc905bc16d48f96cb6edf85bc091515c2427dbe0
C67 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\watch\look41.py | c388eda0fe5445223b7d0f0094d4481795d724d742d2f476fb8af96035c582d4
C68 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\watch\answer41.py | 9ccdc65e23521bbefcbd8219724b986bdd24d64fab64bf667dec3d9f824b5ff3
C71 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\WATCH_MTR_WOMD_FIRST_READ_20261224.md | dd62b7fc3e2b867dcaede2ab9a53d2cd59e983fc9d514052a92119665479f3f9
C72 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\INTERFACE_r2.md | d24bd7cbc27d7c83deb76c85bf6a3529f05f3f61bfe0af0825fc986b8d1f9ecd
C73 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\ACCEPTANCE_PLAN_r2.md | fd82eaa15a3383a01e7777d969f823b70de87acc22f5c79755d4e71ea21d95e6
N01 | nocode | 分级与范围说明
N02 | nocode | 本会话内另开的会话做的核对，回报在 records/reviews_1224 和 from_c_1224
```
