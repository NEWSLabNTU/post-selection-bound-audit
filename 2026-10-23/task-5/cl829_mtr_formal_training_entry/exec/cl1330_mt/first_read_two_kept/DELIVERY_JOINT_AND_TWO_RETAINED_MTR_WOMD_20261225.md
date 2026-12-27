# MTR WOMD：合并那一处改好，多留两份记录；新程序清单和首读最早时间

Tier 1 - 若有错，更正件会钉住错的程序，或两份补充记录存成别的量；首读批示以前都能改正 [N01]。
Action: none

写于 2026-12-25 18:58，MTR WOMD（241）。答的是主线总表（二）12-25 14:42 的说明 [C01]，负责人已同意 [C02]；和统筹 14:57 转来的话 [C03]。**这份不是放行，首读没有批。** 没有打开标签和标注，不报账本里的任何读数。

## 一、结论

- **合并那一处改好了。** 补充表算不出，主表照写，字节与不出错时相同；合并验收点名补充表。
- **两份新记录都留下了**，没有动 `fit29`：`F_gain`（件里的第 1 样，每个合法替换相对 C-eval 的增量）和 `F_pick`（第 2 样，第 12a 项供体那一格的赢家编号）。有它们没它们，其余记录逐字节相同 [C04]。
- **新程序清单摘要**：`43617e0aa5526aa4e2aac70c4983e4dda2680128eb083edad3904737a9491533` [C05]，81 个文件 [C06]。
- **首读最早**：更正件和首读批示两份都签好以后，约四个半小时起 06（第七节）。
- **一件还没出结果，不碍更正件**：真账本从正式入口走到合并验收，用的是 13:24 那一版程序，06、07 走完了，08 在算（第五节）。
- **没有要裁的。** 有一处照件里的字面可以有别的做法，我选了一种，写在第四节“怎么处置”那一条；不同意请在写更正件以前说，因为改了清单摘要会变。

## 二、主线要的三件事实

都是读程序得来的。

1. **逐动作损失留着，读完以后仍在。** 你们件里说的“F 账本”，程序里叫 F 日志，是开标签以后写的那份私有记录，名字就是 `F`。程序里另有“F 账本”，是预先存好的预测，不含误差；更正件里请写“F 日志”。它每个动作存六列：最高概率那一条的平均误差、64 条加权的、六条里最小的，各带一列相对 S0 的收益 staged_r11.py:109 [C07]；顺序对照存平均误差和它的收益两列。终点误差不逐动作存。三颗各一份，封存在 241 的私有记录文件夹里，程序里没有删它的地方。
2. **第 12a 项的赢家编号原来哪里都没有。** 算这一格的函数里有每个替换的收益矩阵，马上被取成最大值的平均 native.py:102 [C08]。离开函数以后，进程内存里只剩每窗抽到哪些供体和这个平均；写进记录的只有第 12a 项的比值和供体次序的摘要。
3. **C-eval 的平移量只在内存里。** 各外折的平移按“留出哪一折”放在一张表里，每窗取自己那一折的一份，30 帧二维 cl298_core.py:173 [C09]；它随拟合结果留在进程里 cl298_core.py:444 [C10]，进程结束就没了。新的 `F_gain` 记录头里只有它的一个汇总：全部窗里最大的平移有几毫米。

## 三、两份新记录存的是什么

**都没有动 `fit29`**，所以编号那一份不用先报代价再定。新文件 `kept43.py` 在拟合时留下菜单和误差的引用 staged_r11.py:440 [C11]，主结果和登记要的另外几份都写过以后，再算这两份 staged_r11.py:460 [C12]。

|名字|件里的哪一样|存什么|
|---|---|---|
|`F_gain`|第 1 样|每窗的替换个数；每个合法替换相对 C-eval 的增量，毫米，双精度，逐窗按菜单顺序接着放 [C13]|
|`F_pick`|第 2 样|每窗抽了几个供体，20 或 0；每窗每抽的赢家编号，从 0 数，没有赢过基线记 −1 [C13]|

- **`F_gain` 的实际公式**：J(S0, y+c) − J(V_a, y+c)，用的就是程序算 S 实现收益的那个函数 kept43.py:66 [C14]。c 是本窗外折的 C-eval 平移，C-eval 的首选轨迹是 C = S0 − c，你们写的 P 就是 S0。所以它等于 J_y(C) − J_y(C + (V_a − P))，只有末位可能因运算次序不同。正数表示这个替换比 C-eval 好。
- **`F_pick` 的赢家**：对每个供体伪目标，菜单里收益最大的那个替换，并列取第一个；最大收益不大于 0 时记 −1 kept43.py:91 [C15]。记 −1 有三种情形：没有替换赢过 S0；这一窗没有抽到供体（抽数那一列是 0）；这一窗没有可换的对象（`F_gain` 的个数那一列是 0）。
- **编号怎么用**：一窗有 m 个近邻、q 个外侧对象时，F 日志的行是 S0 一行、删除 m 行、替换 m×q 行。编号 k 就是第 1+m+k 行（从 0 数），意思是第 ⌊k/q⌋ 个近邻槽换成第 k mod q 个外侧对象，都从 0 数，两份名单都在那一窗的行头里 [C13]。相对 S0 的收益看 F 日志，相对 C-eval 的增量看 `F_gain` 同一窗的第 k 个。`S_choice` 也是这个数法。
- **`F_pick` 不存抽到的是哪些供体**。拿供体伪目标选出的动作去看本窗的真实误差，用不着供体的名字；要用名字的分析，这份记录不够。
- **范围**：过了可用性检查的每一颗。`F_gain` 是每个有替换的窗、全部合法替换，S 没有出手的窗也在内；`F_pick` 是每窗。没过检查的那一颗，两份只有记录头 [C16]。
- **对上存下的数**：`F_gain` 在 S 选中的位置（`F_statistics` 的 `S_choice`），和 `F_product` 里逐窗的 W1 相比，相差不超过 1e-7 毫米，就是两套算法比对的那个容差 [C17]；`F_pick` 的赢家收益取平均，在写的时候和内存里第 12a 项那一格逐位相比，记录头里写着几窗相同。
- **保护级别**：两份都不含真值坐标、误差向量或逐帧误差。但 `F_gain` 和 F 日志一样多地说出了标签；`F_pick` 每个编号说出供体那一窗的误差大致朝哪边，连 F 日志推不出方向的窗也在内。所以都照标签保护，不出 241 [C16]。

## 四、程序改了什么

程序清单 81 个文件（原来 80 个），逐个对照由脚本生成 [C18]：新增 1 个，改动 6 个，其余 74 个一个字节没动，`fit29` 整夹、`projection39.py`、`endpoint40.py`、`labels41.py`、`prelabel41.py` 都在里面。旧摘要是今天 13:24 交付的那一版。

|文件|旧摘要|新摘要|改了什么|
|---|---|---|---|
|`check_records42.py`|bbe763b2…|8b59a38789fa07f65532e91c7a537ff68cd2463c8a0db3090fa8927ddcdbd510 [C17]|验收这两份；缺了或不对只点名，不拒|
|`joint41.py`|62e1ca0a…|0a705f6a22d74c7cf7bf56fe97aba5009c8d9e78c4613c2a88bd2474f6c1df92 [C19]|补充表算不成时，回执里写断在哪个文件、哪一行|
|`kept43.py`|无|f1ac120dd84a2f44752141db7d7b0a8a3c21d1467cd61e85d30512eccec0668f [C16]|新增：拟合时留下菜单和误差的引用，主结果封存以后算 `F_gain`、`F_pick`|
|`seed41.py`|49a051e2…|19a0a0d1b144eb0c2cb31f83a6b011029002f0159a5775314099b05f061eab76 [C20]|判断时当这两份不在；停下来问人时写明放行的是哪一份 F（见下）|
|`SHAPES42.txt`|8b265b14…|7e212cb3c93681db6d34e1585382e73c54987c6945177c9d7d2710ed7ed6ba45 [C13]|加这两份记录的形状|
|`staged_r11.py`|0a7ecab1…|8ce52de257fc09ee1191e9e0027428cf37aeb908801f73b8d54e111a05ab34b4 [C21]|主结果封存以后写那两份；合并时补充表算不出，主表照写|
|`store41.py`|5accb377…|a99c7dd7132c0119c2e1b1f82c6744007ac4a3966e923923e216690c5f57a669 [C22]|认这两份记录的名字|

**主线点名不动的文件里，动了一个：`seed41.py`。** 你们同意“每颗那一段不改” NOTE_TO_MTR_SESSION_JOINT_AND_TWO_RETAINED_20261225.md:12 [C23]，说的是停止清单里主结果封存以前那 20 条停止条件；那 20 条一条没动。`seed41.py` 改的是封存以后的事：

- 这一颗断在 C（单动作证书账本那一段）以后，可以用内存里的标签整段重算。程序原来的规则是，重算的各份与先前封存的全同，才用重算的那一段。不改它，两份新记录里有一份不同，这一颗就会停下来等人，放行还会丢掉 C。现在判断时当这两份不在：不同、坏了、没了，只记名字 seed41.py:410 [C24]。
- 登记要的各份，还有 `F_decision`，处置与 13:24 那一版完全相同。
- 另改了一句话：停下来问人时，写明放行的是先封存的那份 F 还是重算的那份 seed41.py:232 [C25]。

**主结果封存以前只多一步**：拟合外面包一层，记下菜单和误差的引用。它出错只会少这两份记录，拟合照走。

**怎么处置，有一处是我选的。** 件里写“与终点误差那一件同样处置；算不成记缺，主结果照样封存，不二读”。时点相同：主结果封存以后、标签还在内存时算。算不成以后不同：终点误差算不成，这一颗要停下，等负责人写两次 `accept`，合并验收也拒；`F_gain`、`F_pick` 各试两次，还不成就记缺，接着走，不停、不问人，合并也不看。

- 我这样选，是因为不想为补充的记录让 07、08 等人。
- 代价是：盘或内存碰巧出一次毛病，这一颗就可能永远缺这一份，读完以后补不了。只有这一颗为别的原因停着、我回 `finish` 时，程序才会再试一次 [C21]。
- 宁可停下来等盘好的话，请现在说；那要改程序、再换一次清单摘要。

**另外两处是为做到件里写的性质：**

1. `F_gain`、`F_pick` 写不成、缺了、读不出、内容不对，验收只点名，写着不能用，退出码不变 check_records42.py:745 [C26]。
2. 补充表为什么算不成，写进合并那一步的行和回执：类别、文件、行号，不带内容 joint41.py:42 [C27]。**隔开的粗细**：补充表分两半。前一半（收益拆分那些列）有一处算不出，除 W2 以外整张空着；只有后一半（出手窗份额那些列）算不出，前一半照留。验收只点名补充表，不点到列；空的是哪几列看表，断在哪一行看回执。

## 五、验收

都用造的真值，不碰标签。整条走的场景都从正式入口起，另有单件测试直接调用函数。验收计划和它的摘要在正式这一轮以前记下 [C28]；写计划以前在副本上试跑过几样，计划里写明了。

**本机全套**：11 分钟，[C29] 84 份结果全部与该有的相符。

|你们要的性质|怎么查的|结果|
|---|---|---|
|补充表算不出，主表照写；与不出错时逐字节相同；验收点名|让补充表一开头就报错，和 13:24 那一版没出错的那次逐份比；另一例只让后一半报错|两版共有的记录和主表逐字节相同，不同的只有补充表和退出记录；合并验收点名补充表，退出码 1。只空后一半时，主表照写，前一半照留|
|`F_gain` 在 S 选中处与 W1 相符|验收逐窗比，相差不超过 1e-7 毫米|三颗都符|
|`F_gain` 的菜单顺序错开一位要报错|把存下的顺序挪一位再验|点名“在 S 选中处不是 W1”，写着不能用；退出码不变，这一颗照样收|
|`F_gain` 写不成，主结果照样封存，不二读|让它写不成；让 C 断、重算后它不同、进程又死掉；封存以后改坏它一个字节、进程死掉；重算的那一段算不出它|主结果都封存，标签没有再开，不停、不等人 [C30][C31][C32]|
|有它们没它们，其余逐字节相同|和 13:24 交付的那一版逐份比（合并的退出记录去掉时刻以后比）|本机 46 对、241 上 12 对，全同；多出来的只有这两份|
|`F_pick` 的编号在菜单长度之内或 −1；按定义另算一遍全同|测试里另写一份按定义算的，逐窗逐抽比|全同|
|`F_pick` 的编号加一要点名|把一抽的编号加一，和另算的比|点名|

- **正式运行时验收看不出的两样**，要先说清：
  - `F_pick` 某一抽的编号加了一、仍在菜单之内，看不出。它能查的是范围、抽数，和写的时候记下的那句“由这些编号算回的平均收益与第 12a 项那一格逐位相同”。要逐抽另算，得把每窗的收益矩阵也存下来，我没有加 [C17]。
  - `F_gain` 只有 S 出手的窗、S 选中的那一个和 W1 精确比；其余的只查误差不为负、与 F 日志相差不超过最大平移。S 一窗都没出手时没有可比的，验收会写一行。全部增量逐个另算过的，是造数 [C17]。
- **拆条件**：在验收、收尾（进程死了以后，不开标签，只补交接）和记赢家的地方挑了 28 处，逐一拆掉或改回，每一处都有测试报错 [C33]。不是每一条都拆过。
- **独立复核做了四轮**，找到的大多改了，最后一轮看的就是现在这一版：
  - **读程序的一位**：改过的条件逐条和 13:24 那一版对，除这两份新记录以外没有找到不同 [C34]。他列为必须改的有一条：整段重算过两次时，问句里的 `given again` 分不出是哪一次。我改在查看脚本里，它现在把文件夹名一起印出来 look41.py:191 [C35]；**程序没有动**。他关于措辞的几条，也改在查看脚本和看守说明里。
  - **比状态的一位**：测试程序是他写的，大的几组由他和我分份跑，结果由我归类。他自己的报告还没有交，交来若有新东西，我另报。进程活着的那一半，他写好还没跑过，我改了测试程序里一处读法才跑起来。
    - 新旧两版比：进程死了以后补交接，15,816 种状态答得全同 [C36]；活着的时候，2,400 种也全同 [C37]。拿第三轮复核以前那一版来比，1,977 种里有 330 种不同，说明这样比得出差别 [C38]。
    - 给两份新记录加上各种毛病：活着 4,800 种，问什么、放行哪一段都不变。补交接 32,653 种，放行哪一段、收哪些记录都不变 [C39]；其中 5 种多问了负责人一句，出自同一个底子，见下面第一处 [C40]。附带的文件夹名单、失败过的尝试的名单有时不同，不影响收什么。
    - 会改变结果的，只有人手把别处的同名文件拷进来：3,347 种里 1,695 种 [C41]。看守说明里写了不许拷。
    - 这些用的是造的小记录，验收由替身回答。另有一组用造数跑出来的整套记录和真的验收程序：两版 14 种答得全同 [C42]，加上各种毛病 140 种，结果也不变 [C43]。
- 没有改、照实写在这里的第一处：进程死了以后补交接时，`F_gain` 或 `F_pick` 的文件要是和 `STATE` 里记的不同，程序会另写一份 `STATE` [C20]。负责人先前说过话的，那句话就作废，要再说一句；两块盘的日志里要是还都缺了别的记录那一行，本来不问的也会问一句。都不丢记录，不重读。
- 第二处：两处独立的毛病凑在一起时（某份登记要的记录先前写不成，重算后又恰好不同），补写的那一份不会再和先前的比。13:24 那一版也这样 [C20]。

**241 上**，八个指定的核：

- **60 窗**：18 分钟。该过的都过，该拒的都拒，只有一个新场景先没过，错在我的测试：造的故障落到了一个 S_donor 没有出手的窗，验收按规矩拒收，进程停着等人 [C44]。改的只是测试文件，程序一个字节没动；受影响的四个场景重跑，全过 [C45]。造的数据和上一版逐字节相同。
- **全规模造数走查（5,858 窗，落盘并验收一颗，三颗只过一颗的合并）**：定版的程序 16:58 起，18:30 完，92 分钟，检查全过 [C46]。和 13:24 那一版的同一次走查逐份比：共有的 27 份记录、合并的 8 个文件字节全同，多出来的 6 份就是三颗各两份新记录 [C47]。登记要的那一次干跑，以这次定版的程序为准。

**上一份交付里还没跑完的两件，用的都是 13:24 那一版程序**：

- 真账本配 15 组造的真值：45 次单颗、15 次合并都在内存里走通（拟合和合并表，不落盘、不验收），没有一处停下 [C48][C49]。
- 真账本从正式入口走到合并验收：免标签那一遍 15:11 走完；06 于 16:26 交接，07 于 17:56 交接，都没有停 [C50]；08 从 17:56 起在算，照前两颗的用时推算 19:30 前后出来，再走合并。出来以后另报一句。
- 两版之间，`fit29`、读账本和读标签的文件相同；`staged_r11.py` 动了，封存主结果以前只多了包在拟合外面的那一层。**定版的程序还没有在真账本上走过**；签字以后免标签那一遍就用它走真账本，那时不碰标签 [C18]。

## 六、代价

在 241 上按全规模的菜单量了两次（造数，5,858 窗，299.6 万个替换）[C51]：

|记录|每颗多用的计算时间（不含写盘）|每颗多占的私有空间|
|---|---|---|
|`F_gain`|1.2 秒 [C52]|24.0 MB|
|`F_pick`|27.5 秒 [C53]，第二次量是 29.5 秒 [C54]|1.0 MB|

- **时间**花在主结果封存以后，标签那时还在内存里，所以每颗开着标签的时间多大约半分钟。
- **内存**：各窗的菜单要留到这两份都存成，约 1.5 GB；有一份写不成，就留到这一颗结束。拟合里面有一道 12 GB 的上限 cl298_core.py:36 [C55]，超了会停在主结果封存以前；这两份能碍到主结果的只有这一条路。离上限还远：定版程序的全规模走查里，整个进程的峰值，免标签那一遍最高 5.6 GB，06 开标签以后 5.3 GB [C56]。

## 七、首读最早什么时候能起

**更正件和首读批示两份都签好以后，约四个半小时，06 就能起。** 例如今晚 20:00 两份都签好，06 最早约次日 00:30 起。

|步|多久|依据|
|---|---|---|
|填放行件的六格，在 241 上摆好，跑一次起跑检查（`P check`）|约半小时|估计，没有量过 [N02]|
|用填满的放行件跑免标签那一遍|约 4 小时|**今天量到的**：真账本，13:24 那一版程序，三颗一起跑，不限速，11:11 起，15:11 完 [C57]。这四小时里一直另有我的一组测试在用同一块盘|
|看过看守说明第一节那七件事，起 06（`P 20261006`）|几分钟||

- **只签更正件不够。** 六格里有三样要从首读批示来：批示的路径和摘要、起止时间；免标签那一遍又钉着填满以后的放行件，不能赶在前面先跑。
- **两份可以同一次签，次序是这样：**
  1. 更正件定稿，先不签，把它给我。里面请写上清单摘要的全文和候选的文件名，两样都会核。
  2. 我把更正件的摘要填进候选，出一份新候选。脚本已经写好，用造的更正件和批示走通过 [C58][C59]。
  3. 批示里写明新候选的文件名或摘要 fill_ruling44.py:29 [C60]，负责人两份一起签。更正件定稿以后一个字节都不能再动，签字请写在另外的文件里。
- 放行期从批示写的那一分钟起算 72 小时。
- 24 日那一遍用了 9.28 小时，那次限了速。别人大量读写同一块盘时会比 4 小时长，长多少不知道。
- 这次改和测从 14:50 到 19:00。首读批示还没有，所以没有推迟首读。以后再换一次程序，只算重测要两小时：本机 11 分钟，241 上 60 窗 18 分钟、全规模走查 92 分钟，加上写放行件的时间。

## 八、Wayformer 那一句，核对完了

**标注和三十帧这两样，不用再加隔离。** 统筹说三颗都读完了，没有停；我逐行对了读法 [N03]。

|停止清单里的号|Wayformer 冻结的程序|我们的程序|结论|
|---|---|---|---|
|B-08，标注文件一条条拆开|bound.py:72 [C61]|labels41.py:168 [C62]|同一条规则。它读完了，我们就拆得开|
|B-07 里标注那一半：解码、认编号、去重|native_provider.py:78 [C63]|labels41.py:304 [C64]|同上|
|B-12 里标注那一半：文件的摘要|bound.py:67 [C65]|labels41.py:296 [C66]|两边都先核摘要再读|
|B-01，未来三十帧全部有效、坐标有限|native_provider.py:44 [C67]|labels41.py:286 [C68]|它对这 5,858 窗也这样要求，真值不分颗|
|B-06，场景名、自车名、有效标志|native_provider.py:33 [C69]|labels41.py:269 [C70]|它有同样的检查，没有停|

- 对的是冻结记录点名的那几份 [C71]：`adapter.py`、`native_provider.py`、`bound.py`，本机文件的摘要都与记录相同 [C72][C73][C74]。它读的场景文件和我们的是不是同一个文件夹，我没有核。
- **盖不住的都在场景扫描那一步**：B-03（自车第 20 帧状态和过去的有效位逐位相同，过去的位置和朝向相差不超过 1e-4），B-04（至少 51 个时刻，过去的时刻逐位相同），B-05（每条轨迹至少 81 帧），还有 B-07、B-12 里场景文件那一半（解得开、摘要没变）。Wayformer 只有较弱的同类检查：自车第 20 帧的时刻、自车至少 51 帧。
- 这几条不分颗：三颗读的是同一批场景文件，06 停在这里，07、08 也会停在这里，06 就花掉了。12-24 只读看过转换程序，没有发现会触发它们的；没有开过真文件。
- 所以上一份交付第二节第 2 条的“改为建议隔开标注”不用了。

## 九、给更正件的话

1. **两份新记录，建议这样写**：“过了可用性检查的每一颗，另存两份私有记录。`F_gain`：每个合法替换相对 C-eval 的增量 J_y(C) − J_y(C + (V_a − P))，毫米。`F_pick`：第 12a 项替换菜单配供体伪目标那一格，每窗每抽的赢家编号，没有赢过基线记 −1。两份在主结果封存以后、标签仍在内存时算，不另开标签；不进主表、补充表和合并；登记终点、容差、随机流、分母都不动；算不成记缺，不停、不重读；保护级别与标签相同，不出 241。” [N04]
2. **退出码 0 的意思要补一句。** 放行件里写着验收退出码“0 是全收” release41.py:56 [C75]。以后 0 只说登记要的那些齐了；`F_gain`、`F_pick` 缺了或坏了、`F_decision` 缺了，验收另写一行，退出码不变 check_records42.py:745 [C26]。
3. **补充表算不出时怎么收。** 主表照写，合并验收退出码是 1，点名补充表；`JOINT` 回执里写着断在哪个文件、哪一行。上次第 9 条请负责人先写好的那句话，把补充表也写进去：“这种情形主表有效，缺的那一项另记，由我写一句收下。”
4. **上一份交付的附表写的是上一版程序，逐行核时请对着 `first_read_s_donor/code`。** 换版以后变的只有 D-11、D-12、D-15 那一行：由庚改成“程序接住，主表照写，合并验收拒（辛）”；第二节第 2 条“主表用不着的有三行”也就剩两行，B-29 和 E-33。各行的条件一个字没改，只有行号往后移，对照在这里 [C76]。
5. **上次第五节的十条**，第 1 至 4、8、9 条照旧（第 9 条加上面第 3 条那一句），改四条：
   - **第 5 条**：更正件改的是 12-24 签的那一版。从那一版算起，是改 6 个文件、新增 1 个，其余 74 个没动，新旧摘要都在这里 [C77]。“三个文件各一行”“八处”“行号多 1”都作废。
   - **第 6 条**：值守页的 12 处更正已经合进看守说明的新一版，更正件只钉新的这一版：`WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md`，摘要 `bf9ab52f0fef2209c4a9a4e9c33dc3f8367431f8c88d2a1d430e4d40b146a952` [C78]。禁挪的 12 个文件夹也在里面。
   - **第 7 条**：真账本从正式入口走的那一遍，用的是 13:24 那一版程序，进度在第五节末尾。它还没走完，更正件里先写“06、07 已走完，08 与合并另报”，或者等我补报那一句再定稿。它走通与否不改清单摘要，除非查出程序有错。
   - **第 10 条**：旁证有了，就是第八节 B-01 那一行。

## 十、次序那两问（统筹 18:29 转来的 [C79] 第一节第 4 条）

1. **没有“换周围对象次序须过 1 毫米线才放行”这一条，不挡首读。** 四处都对过：
   - 首读入口关于次序只核一段文字，就是负责人 12-13 定的“顺序对照按双算处理” release41.py:257 [C80]；
   - 免标签那一遍设了线的，是两套独立计算之间的差 prelabel41.py:101 [C81]；S0 在正式账和证书账之间的位移只记录，不设线，那是分批的差 prelabel41.py:119 [C82]；
   - 两份顺序对照账的验收核送进模型的次序、分批、键和字段，不比预测移动了多少 verify_order.py:10 [C83]；
   - WOMD 登记只要求报告顺序对照 [C84]。开标签以后也只算平均收益、平均绝对收益、每窗最大值的平均，没有门槛 items18_k31.py:89 [C85]。
2. **所以真账本上没有结果可报**：超线次数、最大差、首选换了几次，都没有量过。WOMD 上有没有等距地图折线的并列，也没有查过。
3. 要量，不需要标签：顺序对照账里每个周围对象都有一条“移到最后一个槽位、内容不变”的预测，和 S0 相比就得到。它和 nuPlan 的打乱次序不是同一种换法，数字不能直接对比。不用改首读程序，可以和模型响应表一起出，标签读过以后也能补。主线要的话说一声。

## 十一、放行件候选

- 新候选 `RELEASE_CANDIDATE_MTR_WOMD_20261225_r3.json` [C86]，摘要 `14d7a8a1205fe107f8030ab36d5098f79d81af36c197a8405bc165cdfc316250`。它代替今天 13:24 交付里的那一份 [C87]；两份只差第四节表里那七个程序的摘要，别的一格没动。更正件第一节“放行草稿”那一格改填它。
- 还空着六格 [C88]：科学锁的路径和摘要（上一份交付叫解锁文件，填更正件）、负责人批示的路径和摘要、起止时间。有一格空着，放行检查就拒绝。
- 程序清单另存一份 `PROGRAMS_MTR_WOMD_20261225_r3.json` [C06]，它的摘要就是第一节那个清单摘要。
- 文件名里的 `r2` 是中间一版，没有交付过，不要用 [N05]。

```claims
C01 | sha | T5\cl_mainline_round_20261225_pm\NOTE_TO_MTR_SESSION_JOINT_AND_TWO_RETAINED_20261225.md | f00ae4eb3fa21f9764ec9fc3604513b16b91534a3576cf46ca9623be554b8d31
C02 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\RULING_20261225_JOINT_AND_TWO.txt | 2 | contains "我已同意"
C03 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\RULING_20261225_WF_READ_THROUGH.txt | 4 | contains "统筹答你问的那一句"
C04 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\final36_tk4\with_without50.txt | 47 | contains "checks=46 failed=0"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\PROGRAMS_OLD_NEW_20261225_r3.txt | 2 | contains "new 81 files, list digest 43617e0aa5526aa4e2aac70c4983e4dda2680128eb083edad3904737a9491533"
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\PROGRAMS_MTR_WOMD_20261225_r3.json | 43617e0aa5526aa4e2aac70c4983e4dda2680128eb083edad3904737a9491533
C07 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\staged_r11.py | 109 | contains "columns=['ADE','weighted64','min6','gain_ADE','gain_weighted64','gain_min6']"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\native.py | 102 | contains "cells['swap',name][i]=np.mean(c.window_hw(d,a.kind,a.L)[0])"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\cl298_core.py | 173 | contains "Etil = np.stack([tables[frozenset({int(fold[k])})][k] for k in range(n)])"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\cl298_core.py | 444 | contains "calibration=Etil, n6_fixed=c6_out)"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\staged_r11.py | 440 | contains "with decision42.watch() as scored,kept43.watch() as menus:"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\staged_r11.py | 460 | contains "loose(out,private,z,menus)"
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\SHAPES42.txt | 7e212cb3c93681db6d34e1585382e73c54987c6945177c9d7d2710ed7ed6ba45
C14 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\kept43.py | 66 | contains "parts.append(cl259_core.window_realized("
C15 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\kept43.py | 91 | contains "k = D.argmax(1)"
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\kept43.py | f1ac120dd84a2f44752141db7d7b0a8a3c21d1467cd61e85d30512eccec0668f
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\check_records42.py | 8b59a38789fa07f65532e91c7a537ff68cd2463c8a0db3090fa8927ddcdbd510
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\PROGRAMS_OLD_NEW_20261225_r3.txt | 3533eac1220e794cb70441948476e23c455cdf7ba80591aa1f9419b82d632802
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\joint41.py | 0a705f6a22d74c7cf7bf56fe97aba5009c8d9e78c4613c2a88bd2474f6c1df92
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\seed41.py | 19a0a0d1b144eb0c2cb31f83a6b011029002f0159a5775314099b05f061eab76
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\staged_r11.py | 8ce52de257fc09ee1191e9e0027428cf37aeb908801f73b8d54e111a05ab34b4
C22 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\store41.py | a99c7dd7132c0119c2e1b1f82c6744007ac4a3966e923923e216690c5f57a669
C23 | line | T5\cl_mainline_round_20261225_pm\NOTE_TO_MTR_SESSION_JOINT_AND_TWO_RETAINED_20261225.md | 12 | contains "2. **每颗那一段：不改。** 同意"
C24 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\seed41.py | 410 | contains "def weighs(arms):"
C25 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\seed41.py | 232 | contains "keeps = 'the F %s, without C'"
C26 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\check_records42.py | 745 | contains "beside everything: they refuse nothing"
C27 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\joint41.py | 42 | contains "lost = {} if result.supplement_fault is None"
C28 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\PLAN_DIGEST_r11.txt | 1 | contains "ACCEPTANCE_PLAN_r11.md"
C29 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\ROUND_tk4.txt | 87 | contains "NOT AS ASKED []"
C30 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\final36_tk4\run41_beside_dies.txt | 105 | contains "checks=24 failed=0"
C31 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\final36_tk4\run41_beside_gone.txt | 106 | contains "failed=0"
C32 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\final36_tk4\run41_beside_again.txt | 98 | contains "failed=0"
C33 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\MUTANTS_tk4.txt | 30 | contains "failed to notice 0"
C34 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\review4\reading.txt | 59 | contains "No difference found"
C35 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\watch\look41.py | 191 | contains "accept hands over what lies in"
C36 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\review4\closing_two_versions.txt | 1 | contains "A compared 15816, the same decision 15816, different 0"
C37 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\review4\live_two_versions.txt | 1 | contains "A compared 2400, the same 2400, different 0"
C38 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\review4\negative_control.txt | 1 | contains "A compared 1977, the same decision 1647, different 330"
C39 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\review4\beside_lists_closing.txt | 2 | contains "bad 0 []"
C40 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\review4\closing_with_the_two_sorted.txt | 6 | contains "5  natural \| answer, second, judged, names in unlogged"
C41 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\review4\closing_with_the_two_sorted.txt | 2 | contains "copied by hand: compared 3347, the same 1652, different 1695"
C42 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\review4\real_two_versions.txt | 1 | contains "A compared 14, the same decision 14, different 0"
C43 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\review4\real_with_the_two.txt | 1 | contains "B compared 140, the same decision 140, different 0"
C44 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\site\z06_1.txt | 44 | contains "beside_gone rc 1"
C45 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\site\z10_1.txt | 21 | contains "beside_gone rc 0 \| checks=24 failed=0"
C46 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\site\z10_1.txt | 34 | contains "run rc 0 checks failed=0 []"
C47 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\site\z10_1.txt | 89 | contains "only here ['F_gain', 'F_pick'] \| gone [] \| other bytes [] \| joint files 8 other []"
C48 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\stops47\ties_2.txt | 53 | contains "truths 45 \| through 45"
C49 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\records\stops47\y05_2.txt | 21 | contains "seeds through 45 of 45, joint through 15 of 15"
C50 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\site\z10_1.txt | 109 | contains "HANDED_20261007.json"
C51 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\site\cost_full.txt | 2f042146e650b2db3234ea65d30495a1f6ee9ff2158110842915976c2c1fa87a
C52 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\site\cost_full.txt | 2 | contains "F_gain 1.2 s"
C53 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\site\cost_full.txt | 3 | contains "F_pick 27.5 s"
C54 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\site\z06_1.txt | 80 | contains "F_pick 29.5 s"
C55 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\cl298_core.py | 36 | contains "RSS_LIMIT_GB = 12.0"
C56 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\site\z10_1.txt | 48 | contains ""peak_mb":5335,"rc":0"
C57 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\site\z04_1.txt | 183 | contains "15:11:37.8548912670 220 ./root/admin/EXIT_prelabel_20261006_01.json"
C58 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\fill_lock46.py | 3e3fae331875d2e9b9c3fc36c917251ce2b201fbfcf6b2508b34ba5dd684a48a
C59 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\LOCK46_TRY_20261225.txt | 15 | contains "checks failed 0"
C60 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\fill_ruling44.py | 29 | contains "need(pin in text or source.name in text"
C61 | line | T5\cl1316_wf_main\bound.py | 72 | contains "n,=struct.unpack_from('<Q',data,i)"
C62 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\labels41.py | 168 | contains "n, = struct.unpack_from('<Q', data, i)"
C63 | line | T5\cl1315_wf_first\native_provider.py | 78 | contains "if re.fullmatch('[0-9]+',raw.strip()):parseable.add(str(int(raw.strip())))"
C64 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\labels41.py | 304 | contains "good.add(str(int(s.strip()))) if re.fullmatch('[0-9]+', s.strip()) else bad.add(s)"
C65 | line | T5\cl1316_wf_main\bound.py | 67 | contains "data=read(Path(ANN),ann['sha256'])"
C66 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\labels41.py | 296 | contains "for data in framed(self.again(self.files.get, a['path'], a['sha256'])):"
C67 | line | T5\cl1315_wf_first\native_provider.py | 44 | contains "need(valid.all())"
C68 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\labels41.py | 286 | contains "need(future[:, 9].all() and np.isfinite(future[:, 0:2]).all(), 'label_window')"
C69 | line | T5\cl1315_wf_first\native_provider.py | 33 | contains "need(scene['id']==sid and str(scene['metadata']['sdc_id'])==ego)"
C70 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\labels41.py | 269 | contains "need(scene['id'] == meta['scenario_id'] == sid and str(meta['sdc_id']) == ego and ego in tracks, 'label_scene')"
C71 | sha | T5\cl1328_keyan10\wf\freeze28.json | f1d86178f6a5e55453ea12062045b8b45f5c64450c135240dbebe22f7d544fc6
C72 | sha | T5\cl1315_wf_first\adapter.py | abac056e4652a8d4e4a947480d127ca4a0e63488f40e50008d28b033fc9c942b
C73 | sha | T5\cl1315_wf_first\native_provider.py | c9d83fe799d5edce4c574df79462e6fc61a7cfb8e634e3c7cf5c5b4e7be3ce4a
C74 | sha | T5\cl1316_wf_main\bound.py | 75e76779c3403c9154518e1cb7f6a387cc97178392fe9c91d4fe471e146aed3a
C75 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\release41.py | 56 | contains "退出码 0 是全收"
C76 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\LINES_OLD_NEW_20261225.txt | 2bddda7b471e60991177bcaca8915e45d624691a963cc9a4adda6df1866274e9
C77 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\CANDIDATE_20261225_r3.txt | b4d748df96e93d2ffdae11b210f74145044e1d64b1013fcec91999bc64f40227
C78 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md | bf9ab52f0fef2209c4a9a4e9c33dc3f8367431f8c88d2a1d430e4d40b146a952
C79 | sha | T5\cl_mainline_mtr_nuplan_dev_20261225\JUDGEMENT_MTR_NUPLAN_FOUR_ITEMS_20261225.md | a3f7a695a34d7e2170cdf2e3c840de60fd312fef8a38ccffd5ee7ebd82a7cb8d
C80 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\release41.py | 257 | contains "need(same(d['order_control'], ORDER_CONTROL), 'order_control')"
C81 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\prelabel41.py | 101 | contains "need(worst <= tol[1] and unequal == 0, 'second_context')"
C82 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\prelabel41.py | 119 | contains "S0_F_to_C_mm=shift.document()"
C83 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\tail08\ocert07_r4\verify_order.py | 10 | contains "O-5  shard fields, dtypes and shapes as in the formal shard"
C84 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 70 | contains "6. 顺序对照（CL197 第 3 节 A）。"
C85 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\items18_k31.py | 89 | contains "order_max=float(oj.max()) if n_occ else None"
C86 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\RELEASE_CANDIDATE_MTR_WOMD_20261225_r3.json | 14d7a8a1205fe107f8030ab36d5098f79d81af36c197a8405bc165cdfc316250
C87 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\RELEASE_CANDIDATE_MTR_WOMD_20261225.json | a80f772e722b10e925a0d44d22be185fa46bca3e48afd363bc50449d4dcf6230
C88 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\CANDIDATE_20261225_r3.txt | 12 | contains "still open 6"
N01 | nocode | 分级与范围说明
N02 | nocode | 估计
N03 | nocode | Wayformer 三颗读完这一句是统筹 14:57 转来的，依据它写的是台账，我没有核台账
N04 | nocode | 建议的措辞
N05 | nocode | 文件名
```
