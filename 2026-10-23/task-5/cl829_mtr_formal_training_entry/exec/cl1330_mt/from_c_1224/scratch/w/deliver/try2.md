# MTR WOMD：首读父进程、私有存储、放行检查，附 08B 与两份 O_CERT 收货（合并交付）

Tier 1 - 若有错，首读会停在半路，或者把某一颗的一次读取白白花掉；首读之前都能改正 [N01]。
Action: none

写于 2026-12-23 18:17，MTR WOMD（241）。首读程序只用自造数据，没有接标签，没有打开任何一本正式账本。不申请首读，科学锁不动 [N01]。

## 一、结论

- **首读程序写完了，能用一条命令走完三颗和合并。** 五条放行条件都落进了程序，每一种停法都有接着走的办法。
- **241 上整套规模走通一次，自造数据，用时 1 小时 58 分钟，单个进程内存峰值 5.6 GB** [C21][C22]。读硬盘的时间不在里面。S5 没有变慢 [C23]。
- **两份 O_CERT 都收齐了**，32 个核对窗逐位相同 [C24][C25]。原来的 08 C 是退出码 1，由 08B 补验收，标记照留，见第十节。
- **离首读还差：** 真标签源、07 和 08 账本搬到 241、几个登记里没有定死的取值，还有您和统筹要签的文件。请看第五节的表和第六节。

## 二、241 上的试跑

用交付的这一版程序，5,858 窗、3,150,786 个动作，三颗都过了可用性检查，C 也都算了。全程只用 CPU，优先级调到最低。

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
- 较早一版也整套跑过一遍，用时接近（1 小时 59 分钟），不作依据。

## 三、怎么跑，停了怎么办

放行件写好以后，在 241 的 tmux 里起一条命令，摘要写在命令行上，不在程序里：

```
<放行件写明的 python> -B -s parent41.py <放行件> <放行件的 SHA-256> all
```

先跑 `check`，它只核放行件，什么都不写 [C84]。再跑 `all`。停过之后还是给同一条命令，做完的会跳过。

|停在哪里|花掉读取没有|接下来|自造数据里走过没有|
|---|---|---|---|
|放行检查、免标签那一遍|没有|改好输入，给同一条命令。放行件的摘要变了要换新的运行目录，三颗的免标签那一遍也要重跑|走过 [C31]|
|开标签之前：标签文件不在、磁盘或内存不够、放行期已过|没有|补好后给同一条命令|走过 [C35]。磁盘、内存两样只按代码看过|
|标签读到一半断了|这一颗花掉|停下，不重读，后两颗不起。这一条要您裁定|走过 [C36]|
|标签读完，标注没读到|没有另花|程序停住等回话：`stage` 再取一次标注，接着算|走过 [C34]|
|拟合或统计那一段报错|没有另花|程序停住，标签还在内存里：`stage` 整段重算|走过 [C32]|
|某份记录没写进去|没有另花|程序自己在新文件夹里补两次；还不行就停住：`finish` 再补|走过 [C32][C33]|
|某一项分析怎么也算不出来|没有另花|停住：`accept` 放行其余的，缺的那项写明。要回话两次|走过 [C37]|
|验收说有东西不对|没有另花|停住：`check` 重验，或由人看过后 `accept`。验收自己没跑出结论时，只给 `check`|走过 [C32][C35]|
|这一颗算完以后，进程没了|没有另花|给同一条命令，程序只补交接，不碰标签，也不重算。若有缺项，要再放一份 `ORDER_<种子>_close.json`，由人放行|走过 [C34][C38][C39]|
|开了标签、还没算完，机器断电|这一颗花掉|停下，后两颗不起。这一条要您裁定|只走过“不再启动” [C36]|
|放行期在 06 开标签之后才到|没有|不影响 07、08 和合并。期限只管到第一次开标签|走过 [C35]|
|合并没过验收|没有另花|给同一条命令，在新文件夹里单独重做合并；不开账本、不碰标签|走过 [C37]。放行过缺项的，合并验收必然不过，会点名缺哪一项，文件照样写出|

程序停住时，会在运行目录的 `admin` 里写一份 `HOLD_<种子>_<序号>.json`，写明停在哪里、可以回哪几个词。回话是 `orders` 里的一份小文件，要带上 HOLD 的摘要；摘要不对、词不认识，程序都不动 [C32]。

## 四、五条各在哪里

|条件|落在哪里|
|---|---|
|1. `unfinished()` 不空，不结束这一颗|`seed41.py` 195 [C85]。只有人的回话能让它往下走|
|2. 在新的私有文件夹上补；要重开的 F、C 必须是原来那一份|`seed41.py` 134、`common41.py` 143|
|3. 结束之前先跑 `check_records40.py`|`seed41.py` 87|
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
|误差半径、阳性对照这两项 MTR 要不要在放行件里说明|请统筹定|
|放行期、运行目录、备用目录、各文件在 241 上的位置、三个科学取值|写放行件的人填；三个取值见下一节|

写放行件时请人工对一遍：每本账本的验收回执是不是它自己的那一份。程序会把它写进记录头，但没有东西可以核 [C05]。

## 六、请裁定

放行件里有三个科学取值，程序不替您选，只给建议。前两项依据在收过的文件里，第三项没有登记过。

|要定的|建议|依据|
|---|---|---|
|可用性检查里的匀速预测用哪条规则|`latest_consecutive_pair`，最近一对相邻的有效帧|登记的读取程序就是这条 [C51]，已收的 `profile39.py` 也写明检查用的是这条 [C52]。两条规则在第 19 帧缺失时才不同；有几个窗不同，免标签那一遍会数出来。第 12b 项另用自己登记的规则，不受影响|
|没有标注的窗怎么算|`no_label_rows`，不出标签行|登记的读取程序对这种窗给的是“没有”，不是空集合 [C53]。给空集合会多写出 12 个有数的格子，例如“选中率 0” [C54]。选这一项要改已收文件 `fit29/main.py` 的一行，自造数据里两种写法结果都跑通|
|两套独立拟合最多允许差多少毫米|0.000001 毫米|没有登记过数值。整套规模的自造数据里，两套拟合的数值最多差 2.7e-12 毫米，分界值最多差 4.6e-11 毫米 [C29]；真分开的那一次，分界值差了 47 毫米 [C56]。取 0.000001 毫米，两边都离得很远。取得太严，会在标签读完之后才拒绝，那一颗就作废。免标签那一遍会先按十分之一的容差，在真的特征上试一次。另一个取值管两份特征的差，建议 1e-9，开标签之前就用真数据核完，不会花掉读取|

第一项请转告 Wayformer 那条线：它的读取程序给检查传的是另一条规则，对它的数有没有影响我没有核。

还要您点头的四件：

1. **`accept` 这个出口留不留。** 某一项分析怎么也算不出来时，由人回话放行这一颗的其余记录，缺的写明。不留的话，那一颗只能停在那里，后两颗也不起。我建议留。
2. **没有放行期限管住 07、08。** 期限只管到 06 第一次开标签之前。不这样做，06 停着等人时过了期，07、08 就读不成了。
3. **07、08 的账本从 139 搬到 241。** 见第八节。搬不搬、什么时候搬，请您定；搬完以前首读起不来。
4. **到 241 和 139 只读看一次验收回执**，取 06 的 F、C 和 07 的 C 的核对摘要，好把放行件补全。不开账本，不动任何文件。

## 七、复核

请了八个没有参与编写的会话，分三轮看：第一轮五个看初稿，第二轮两个看改动，第三轮一个看再改的地方。回报留在会话记录里 [N02]。一共 42 条，互相有重复：

- **19 条会白白丢掉或弄坏一次读取。** 全部已改。最要紧的几类：放行期在 06 读完后才到，07、08 就再也起不来；标注没读到，整颗作废；两套拟合对不上时，要到标签读完才发现；进程在交接前死掉，已写好的记录接不上。
- 3 条会在开标签之前误拒，已改。
- 8 条说测试或核对抓不住错误，补了 7 条。补完以后，拿复核者做的五个改错版本再跑，五个都被抓住 [C45]。
- 12 条小处，改了 9 条。

没有改程序的共 4 条：验收回执没有东西可核（第五节末尾）；手工重跑会留下缓存文件、自造数据看不出分界取错（都在第八节）；自造的放行件可以把整个盘写成自造目录，只影响排练。

最后一轮之后只改了程序的三处小地方，都照复核者试过的改法做，并补了测试 [C16][C39]。这三处没有再请人看。

用收过的程序有没有走样，另外核过：`code` 里 68 个沿用的文件都与原件逐字节相同；另有一个只含一行说明的包标记文件是我加的 [C08]。

## 八、没有验证的

- **真标签源没有接。** 谁接，谁就要让它在开标签之前把格式查全：每个窗三十个未来时刻都有效，标注里的物体编号是文字。接好以后先用同样格式的自造文件走一遍，再写放行件。
- **正式账本这次一本都没有打开。** “不碰标签再打开一遍”只在自造数据上做过，用的是同一个读取函数。
- **硬盘读取的时间没有量。** 整套规模的自造账本是在内存里现做的，没有从硬盘读。按程序打开的次数和正式账本的大小算，一颗的免标签那一遍要读约 285 GB，正式读取约 170 GB，三颗合计约 1,365 GB [C55]。这一段时间要另加，241 那块盘多快我没有量过。
- **07、08 的账本在 139，修正表在 241。** 修正表按规定不外发，首读只能在 241 上跑，07、08 的四本账本要先搬过来，约 230 GB。这一步没有派过，也没有估过时间。
- **断电发生在“开标签”和“这一颗算完”之间时，这一颗救不回来。** 合并要三颗都在，少一颗就没有合并结果。
- **运行目录当作私密目录看待。** 里面没有窗名和读数，但看得出过没过可用性检查、哪几格按规定不印。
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
|P4 重开的 F、C 变了就拒绝|通过 [C32]|
|P5 两份验收在收尾前跑|通过 [C32][C37]|
|P6 C 没到不影响 F|通过 [C40]|
|P7 认名字|通过 [C11]|
|P8 与不经过父进程的另一条路逐字节相同|三颗各十份记录、合并八个文件全同；退出记录只差时钟。真值挪动 1 毫米后，三十份记录全变 [C10]|
|P9 放行件错一处就不起|通过 [C12][C31]|
|P10 真实模式不起|通过 [C12][C31]|
|P11 后面几颗的输入坏一字节，三颗都不起|通过 [C31]；读取程序自己的核对 [C13]|
|P12 不会有两个父进程|通过 [C44]|
|P13 管理文件里没有窗名和读数|通过 [C30][C32]|
|P14 整套规模|见第二节|

计划之外另加两样：两套拟合真会分开的那套数据，在开标签之前就被拒 [C14]；进程在各处死掉之后能不能接上 [C16][C34][C38][C39]。

## 十、08B 与两份 O_CERT 收货

|件|结果|
|---|---|
|08 C（原运行）|**退出码 1，失败标记永久保留。** 停在最后一次资源检查，两本账本此前都已写完并回读 [C61]|
|08B|只跑一次，补验收通过，已封存 [C62]。您今天上午已收下|
|O_CERT 07|10:20 起，13:16 完。5,858 窗、148,468 个动作，生成和核对两步退出码都是 0 [C24]|
|O_CERT 08|10:37 起，13:22 完。5,858 窗、148,468 个动作，生成和核对两步退出码都是 0 [C25]|

- 两份各跑一次，同卡并行，权重、输入和精度照旧。末槽核对在核对那一步里，逐窗做过。32 个核对窗里 64 条路和前六条全部逐位相同，没有一次换序或换首选 [C24][C25]。
- 时间都是 139 的钟，比本机慢约 4 分钟。
- 08B 和两份 O_CERT 只算生产验收，不解除科学锁，没有读真值，没有评分 [N01]。
- 139 上的文件都留在原处，没有删，也没有搬。

## 十一、文件

都在 `D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent`。

|文件|SHA-256|
|---|---|
|`code\parent41.py` 入口|`030f47146be0d7219ccdd9c7515c629ae3612bf6dbf8f2602ecdd6d6972f44f8` [C71]|
|`code\seed41.py` 一颗的读取|`061afb43962fb33e0cc044bc8a7a379077af29e513e0696a37b1fb4b38deb27d` [C72]|
|`code\prelabel41.py` 免标签那一遍|`abbeb59e3d59860f9faf9cd513f12c737f5afda98073b1b2c52d05e422d419c9` [C73]|
|`code\joint41.py` 合并|`80dd27252220576426eb31b767907fd1fb6050cff8eb657366d43b8d68b8192c` [C74]|
|`code\common41.py` 共用部分|`5bd2c3bc413a51da8d5fb96fa5bb621d9e87e1b185c6fc8b48704a38218dd42e` [C75]|
|`code\ledger41.py` 账本读取|`4c2e7578f2a4da7a0405cfb2eea3c8e0ba38b5297cc8983454ba75c008f396a9` [C76]|
|`code\store41.py` 私有存储|`7de91689be31c4afd9cfca645a28a40770e9b1652b6fe871024eba7cdc067ec2` [C77]|
|`code\release41.py` 放行检查|`2ec74a14cc2b7d4be5d584d5f070c2fd0a150b53590473082c2613cfa20b71aa` [C78]|
|`code\labels41.py` 标签源的接口，只有自造的一种 [C87]|`5cc68dccb9a74b8bc2195976ef3bf0eabef4e91efce6638cbdead07a83800a76` [C79]|
|`RELEASE_DRAFT_MTR_WOMD_20261223.json` 放行件草稿，不能用来起跑|`51ae9d427892f1c3b10af0c8469a402e7ebf664dc84b59e20aa75a474c408e02` [C80]|
|`RELEASE_DRAFT_OPEN_FIELDS_20261223.txt` 草稿里还空着的格子|`8c057098ab9b0dd489e53704619633bf52ae796c2fb9c968a3ff78a4571c20cc` [C81]|
|`proposal\main_no_label_rows.diff` 第六节第二项要的一行改动，未装|`cece67922e57179629ec89a5d17d01104ba070a82b85eed27038377ca71e8947` [C82]|
|`INTERFACE.md` 接口说明|`1395a5757f0cae90860da473178aff7d9191980253089f67949c0c6209284518` [C83]|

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
C16 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\final\unit20.txt | 28 | contains "failed=0"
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
C39 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\final\state18_gap.txt | 13 | contains "failed=0"
C40 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\final\run41_no_C.txt | 81 | contains "checks=18 failed=0"
C41 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\check_draft41.txt | 1 | contains "programs that hold a digest of the page or of the signature, whole or its first 8 \| observed []"
C42 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\check_draft41.txt | 4 | contains "the entry refuses the draft \| observed (10, 'open_field')"
C44 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\final\run41_gen60_parents.txt | 31 | contains "checks=3 failed=0"
C45 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\mut21\SUMMARY.txt | c0f120b7ef70664f74155c52f4e53b6a5d79fa7ebc2fb82017b2d55444c45f9f
C51 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\scorer\reference_predictors.py | 23 | contains "Latest consecutive valid velocity pair"
C52 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\profile39.py | 8 | contains "uses another program (the latest consecutive pair)"
C53 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\seed_main.py | 258 | contains "sel = None"
C54 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\unannotated01.txt | 1 | contains "empty set: 38 cells, 12 with a value"
C55 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\passes41.txt | 7 | contains "seed_20261008 times each window is opened {'C': 1.0, 'F': 2.0, 'O': 1.0, 'O_CERT': 1.0} \| real ledgers GB 170"
C56 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\makeup41\before_ONE\tau1.txt | 14 | contains "largest tau difference 46.7 mm"
C61 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\tail08b_classify_c1.out | 2 | contains "RESOURCE_MARGIN"
C62 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\tail08b_collect_c1.out | 2 | contains "SEALED"
C71 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\code\parent41.py | 030f47146be0d7219ccdd9c7515c629ae3612bf6dbf8f2602ecdd6d6972f44f8
C72 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\code\seed41.py | 061afb43962fb33e0cc044bc8a7a379077af29e513e0696a37b1fb4b38deb27d
C73 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\code\prelabel41.py | abbeb59e3d59860f9faf9cd513f12c737f5afda98073b1b2c52d05e422d419c9
C74 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\code\joint41.py | 80dd27252220576426eb31b767907fd1fb6050cff8eb657366d43b8d68b8192c
C75 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\code\common41.py | 5bd2c3bc413a51da8d5fb96fa5bb621d9e87e1b185c6fc8b48704a38218dd42e
C76 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\code\ledger41.py | 4c2e7578f2a4da7a0405cfb2eea3c8e0ba38b5297cc8983454ba75c008f396a9
C77 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\code\store41.py | 7de91689be31c4afd9cfca645a28a40770e9b1652b6fe871024eba7cdc067ec2
C78 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\code\release41.py | 2ec74a14cc2b7d4be5d584d5f070c2fd0a150b53590473082c2613cfa20b71aa
C79 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\code\labels41.py | 5cc68dccb9a74b8bc2195976ef3bf0eabef4e91efce6638cbdead07a83800a76
C80 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\RELEASE_DRAFT_MTR_WOMD_20261223.json | 51ae9d427892f1c3b10af0c8469a402e7ebf664dc84b59e20aa75a474c408e02
C81 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\RELEASE_DRAFT_OPEN_FIELDS_20261223.txt | 8c057098ab9b0dd489e53704619633bf52ae796c2fb9c968a3ff78a4571c20cc
C82 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\proposal\main_no_label_rows.diff | cece67922e57179629ec89a5d17d01104ba070a82b85eed27038377ca71e8947
C83 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\INTERFACE.md | 1395a5757f0cae90860da473178aff7d9191980253089f67949c0c6209284518
C84 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\code\parent41.py | 3 | contains "the release alone; nothing is written"
C85 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\code\seed41.py | 195 | contains "while staged.unfinished(out):"
C86 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\code\release41.py | 9 | contains "a __pycache__ or an empty folder too many refuses"
C87 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\code\labels41.py | 59 | contains "label_source_not_attached"
N01 | nocode | 分级与范围说明
N02 | nocode | 本会话内的独立核对，回报留在会话记录里
```
