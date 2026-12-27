# MTR WOMD 首读补充件二、答复三、补充件四、五、六：合并交付

Tier 1 - 若有错，这几项会在首读时丢掉或写错；首读之前都能改正 [N01]。
Action: none

写于 2026-12-23 03:48，MTR WOMD（241）。答复补充件二 [C53]、答复三 [C55]、补充件四 [C56]、补充件五 [C80]、补充件六 [C84]。只在本机用自造数据做，没有连服务器，没有接触标签。不申请首读 [N01]。

## 一、供登记页换绑的两个文件

|文件|完整路径|SHA-256|
|---|---|---|
|投影与符号，取代登记页 C45 绑的 `projection33.py`|`D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\projection39.py`|`416ae808a62178f693d682386606edd166675a6e62a33d3426b39c406adc5bad` [C62]|
|五个终点误差汇总，取代登记页 C70 绑的 `endpoint34.py`|`D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\endpoint40.py`|`9d1a7dc59b501e2f78f28a10b7267332e30d3ef4f1d96e9e0f001b5ddd617e73` [C59]|

两个文件都是第一次交付，此后不再改写；要改就出新文件。登记页现在绑的是 `endpoint34.py`；中间的 `endpoint36.py` 和 `endpoint39.py` 登记页没有绑过。旧文件都留在原处，不再使用 [C59][C62]。

## 二、结果

- 五样都接在同一次读取里：投影与符号（只算 F）、第 12b 项（F、C 两侧）、五个终点误差汇总（只算 F）、逐窗出手标志（只有 F，C 沿用 F 的决策）、F 和 C 日志去掉逐动作 FDE。自造数据下，三颗的完整路径走到 `complete`，登记措辞齐全 [C10][C11]。
- 最终版程序已对着登记页 [C81] 的 A2、A3、A4、B1 到 B5 逐条核过。五处不符，都已改；没有改不了的。逐条见第四节。
- **B3 请统筹转主线总表改一处。** 登记页只说窗口清单不同就没有合并带，补充件六要求合并点值也不出。程序照补充件六，登记页那一句要在签字之前跟着改。
- 出手标志取自评分时的决策，每颗单存一份私有记录 `F_acted`，合并步骤不打开它。共同出手一表要的三样，即标志、逐窗的 J(C)−J(S) 和 J(C)−J(N6)，过门的每一颗都已留在私有件里，各窗等权，读后能在受限端算 [C85]。没过门的那一颗没有拟合，也就没有标志和逐臂收益，这张表对它算不出，读后也补不回。
- `N6-1se` 的 C 侧数读后可以拼出来，自造数据里与直接算的逐位相同 [C85][C86][C87]。三颗里只有种子 06 有它出手的窗，共 2 个；07、08 两颗它全部弃权，只核到 C-eval 本身。“`N6-1se` 出手而 N6 弃权”的窗，三颗都是 0 个。按代码也不会有：两臂的修正量和分数相同，`N6-1se` 的阈值不会低于 N6。
- 主表、补充表、C 状态、统计表与原程序逐字节相同。两份日志去掉 FDE 两列之后，其余各列也逐字节相同 [C10][C11]。
- 任何文件里都没有写下逐窗或逐动作的 FDE。每份记录里每一项的位置、类型和长度都要对得上清单 `SHAPES40.txt`，多一列、多一串逐窗的数都不过，换个名字也不过 [C70][C12]。答复三要的每窗 S0 减 S 的终点误差差值已由补充件四取代，没有做。
- 某一项报错，或写盘两次都失败时，同一个进程可以事后补算、补写，不用再读标签。补没补好，以已经写下的文件为准。补完后每份记录除自己的名字外与没出错时逐字节相同；合并文件的内容相同，写盘失败过的会多记下失败的名字 [C12][C78]。
- 首读入口换成 `staged_r10.py`，写盘程序换成 `mtr_sink40.py`，替换上一件的 `staged_r3.py` 和 `mtr_sink31.py`。

原先要问统筹的五处，照补充件五第三节办：

1. 2,000 次均值留着，只在每颗的私有记录里，不进合并文件，不外发。
2. F、C 日志等同标签，只留私有区。放行件里不要写“日志不含真值信息”。
3. 五项都合并、合并带是 MTR 新加的，这两点登记页已写明，本件照登记页。
4. 没过门的那一颗：F 侧第 12b 项和 E、H、Hdel 照算照存，不解读；投影、W4、W2、逐窗出手标志和逐臂收益都没有；C 不读，所以也没有 C 侧。
5. 站点号 7、并列取最小原始编号、四样不做（`fixed6`、替换组、`magnitude_motion`、`sign_motion`），都照登记页，等负责人签字。

## 三、改了什么

|文件|作用|
|---|---|
|`projection39.py` [C62]|投影与符号。统计、重抽样、小格抑制、档位和句式都调用登记的原文件，只写 MTR 不同的部分|
|`profile39.py` [C63]|第 12b 项评估侧，每颗每侧 117 格。C 侧用 C 自己的轨迹，窗口、分层和匀速预测照 F，另出 C 减 F|
|`endpoint40.py` [C59]|五个终点误差汇总。H、Hdel 用读取程序原有的规则，把 ADE 换成 FDE；点值、窗数、标准误和合并用登记的 `womdr/endpoints.py`。每颗的记录写下有序窗口清单的摘要；过门的几颗与合并步骤的清单不完全相同，合并点值和合并带都不出，状态写失败和原因|
|`projection_sign\`|上面要用的 16 个登记文件，逐字节照搬，包括增补 v0.10 [C09]。DenseTNT 缺的就是这一份|
|`staged_r10.py` [C05]|标签流里把所需的量留在内存，流走完后计算，每颗多写 `F_acted`、`F_projection`、`F_profile`、`F_endpoint`、`C_profile` 五份记录。`F_acted` 逐窗记 13 个臂的出手标志，另有一列“这个窗有没有可换的动作”，文件头按臂分开写三个窗数：出手、可换但没有出手、不可换。读标签之前先核对登记文件，缺一份或多一个字节就停，什么都没读。`finish()` 在同一进程里补算、补写，先逐窗核对再次打开的 F、C（每个输入的三种损失和留下的原始编号，F 另加过去轨迹）和抽样索引是不是原来那一份|
|`mtr_sink40.py` [C06]|私有汇总多三个成员：`MTR_F_PROJECTION_PRIVATE.json`、`MTR_F_PROFILE_PRIVATE.json`、`MTR_F_ENDPOINT_PRIVATE.json`|
|`check_records40.py` [C08]|每颗各份记录的验收。F 和 C 分开给结论，C 没到也不影响 F。除了核对文件头，还用 F 日志重算统计表里 7 行的窗数和均值（E、H、Hdel、Hdelall、W、匀速、模型减匀速）和投影的几个计数，核对是不是同一颗。出手标志与 S 的选择、逐窗收益、各折阈值互相核对；小格该不该留空，按记录自己写的窗数照登记规则重推一遍；其中主口径、Top-1 和有删除的窗数另由 F 日志核对|
|`check_extra40.py` [C07]|合并文件的验收。它从三颗的封存记录把合并重做一遍，要求七个文件逐字节相同；退出记录只有写入时间可以不同。该有的表和 C 侧状态另外单独点一遍；补充表留空的格，要有那一颗的记录写明原因。缺了就不过|

对上一件的差异见 `DIFF_staged_r10_from_r3.diff` 和 `DIFF_mtr_sink40_from_31.diff`，对原程序的见 `DIFF_staged_r10_from_original.diff`。`DIFF_projection39_from_33.diff` 和 `DIFF_endpoint40_from_34.diff` 是换绑的两个文件对登记页现绑版本的改动。

验收和首读入口还要用同一文件夹里的 `fields31.py`、`check_statistics31.py`、`TABLE_NAMES31.txt`、`KEYS33.txt` 和 `SHAPES40.txt`，请一起带上。摘要都在 `records\PLAN_DIGEST_r10.txt` [C102]。

**放行件里请加五条。**

1. 父进程在 `unfinished(out)` 返回空之前，不能结束这一颗的进程。它列出还没存好的记录和报错的分析。
2. 它不为空时，父进程在一个新的私有文件夹上调用 `finish()`。写盘失败只需补写；标签流里报错的那一项，要把 F、C 的解码输入再打开一遍，这一步不碰标签。再打开的必须是原来那一份，不是就拒绝，原状不变。这时内存约多用 220 MB，是估算，没有实测。补不成的仍留在名单里，等人处理 [C05]。
3. 结束这一颗的进程之前，先跑 `check_records40.py`。退出码 0 是全收；3 是 F 可收、C 没到；1 是有东西不对，并逐条写明。
4. 合并之后要调用 `beside()`，并把有 C 的种子告诉写盘程序（`offered`）。漏了哪一样，主表都不受影响，验收不过 [C12]。合并后跑 `check_extra40.py`：0 和 2 是全收，2 表示有些值按规则留空（小格、过门不足两颗，或那条带没有定义）；3 是 F 全对、某一颗没有 C；1 是有东西不对，并逐条写明。
5. 第二次打开 F、C 要用同一个读取函数，因为补算前要逐位核对。抽样矩阵按行连续存放，验收和合并用同一个解释器；不然求和次序不同，末位可能不同，逐字节的验收就不过。

## 四、对登记页逐条核对

登记页是 `REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md` [C81]，还没有签字。行号是最终版文件里的。“登记原件”指 `projection_sign\` 里逐字节照搬的文件。登记页 C 部分是不算的几项，补充件五没有要求核，本节不列。

|登记条目|程序的文件和行号|结论|
|---|---|---|
|A2 站点 7；S1、S5、S6、S7 同一评估集|`projection39.py` 33、`projection39.py` 46|**原来不符，已改。** 说明里原写“与 S1、S2 同一批场景”，依据写的是补充件二 [C62]|
|A3 前言，e、δ、D、g、B、L、K、1 毫米带和 `g−B ≤ D ≤ g` 都照增补 v0.10|`projection39.py` 135、`projection39.py` 140、`projection39.py` 150|相符。都调用登记的程序，合并、重抽样、随机流、分母、小格也是。逐窗累加的那几行是把登记的 `Seed.add` 照抄一遍，不是调用它；论文句子那一行的写法是 MTR 自己的 [C62]|
|A3 第 1 条，每个输入在自己留下的六路里取真实 ADE 最小|`projection39.py` 90|相符 [C62]|
|A3 第 2 条，精确并列取最小原始编号，只用于 S7|`projection39.py` 91；登记原件没有动|相符 [C62]|
|A3 第 3 条，换没有看原始编号；换入、换出另计|`projection39.py` 96、`projection39.py` 99、`projection39.py` 168|相符。换入换出的计数按种子给，没有三颗平均 [C62]|
|A3 第 4 条，首选取全部 64 路，并列取最小编号|`projection39.py` 92|相符 [C62]|
|A3 第 5 条，只用 F，每个窗的每个删除|`staged_r10.py` 235|相符 [C05]|
|A3 第 6 条，供体用第 12a 项抽到的；两版各用自己的误差方向；摘要不同就算失败|`projection39.py` 192、`projection39.py` 203|相符 [C62]|
|A3 第 7 条，1,000 次，每颗重新起随机流|`projection39.py` 209；登记原件 `cl485_core.py` 192|相符 [C62][C100]|
|A3 第 8 条，四样不做，输出里写明没有|`projection39.py` 44、`projection39.py` 208、`projection39.py` 265|**原来不符，已改。** `fixed6` 的理由原写“MTR 没有定义”，登记页说这是取舍；合并文件里原先只在过门的种子下面写，现在写在最上面 [C62]|
|A3 第 9 条，档位只给首要读数|登记原件 `cl485_core.py` 231|相符。首选那一版没有档位 [C100]|
|A3 第 10 条，只出汇总；四窗及以下的格不写值；不写窗名和动作名|`projection39.py` 213、`projection39.py` 172|相符 [C62]|
|A4 种子规则、三选二标签、只有一颗过门时不读|登记原件 `projection_sign_joint.py` 122、`projection_sign_joint.py` 126|相符 [C99]|
|A4 档位、种子限定语|登记原件 `projection_sign_joint.py` 152、`projection_sign_joint.py` 159|相符 [C99]|
|A4 句式，带 L 的值|`projection39.py` 257|相符 [C62]|
|A4 K、p、换与没换、供体、区间、句子 K|`projection39.py` 251|相符。句子 K 要的均值和范围都在文件里，句子由论文写，S1 也是这样 [C62]|
|A4 读不出时写明原因；结果如何都要印|登记原件 `projection_sign_joint.py` 125；`mtr_sink40.py` 125|相符。程序给原因，整句由论文写 [C06][C99]|
|B1 3 秒 FDE，毫米；五项的定义；H、Hdel 按 FDE 重新挑；W4、W2 不重选|`endpoint40.py` 40、`endpoint40.py` 48、`endpoint40.py` 57|相符 [C59]|
|B2 第 1 条，首选取全部 64 路|`fit29/native.py` 57；`endpoint40.py` 45|相符 [C59]|
|B2 第 2 条，只用 F|`staged_r10.py` 237|相符 [C05]|
|B2 第 3 条，E、H、Hdel 每颗都报；W4、W2 只报过门的|`endpoint40.py` 74、`endpoint40.py` 116|相符 [C59]|
|B2 第 4 条，过门种子等权平均；两颗时带标签；不足两颗不合并|`endpoint40.py` 95、`endpoint40.py` 119|相符 [C59]|
|B3 点值、窗数、跨场景标准误|登记原件 `endpoints.py` 24|相符|
|B3 2,000 次均值取共用抽样的前 2,000 行；带取 0.025 和 0.975 分位|`endpoint40.py` 80、`endpoint40.py` 107|相符 [C59]|
|B3 过门种子的有序窗口清单不同，就没有合并带|`endpoint40.py` 79、`endpoint40.py` 127、`endpoint40.py` 131|**原来不符，已改。** 原来只比窗数。现在每颗写下清单的摘要，几颗之间比，也与合并步骤自己的清单比。照补充件六，不同时点值也不出，比登记页严 [C59]|
|B4 没有状态，没有阈值，只作描述；读不出时写明原因|`endpoint40.py` 36；`endpoint40.py` 120、`endpoint40.py` 131、`endpoint40.py` 138|相符。程序给原因，整句由论文写 [C59]|
|B5 不写单窗、单动作的 FDE 和终点残差|`staged_r10.py` 103、`endpoint40.py` 79|相符 [C59][C05]|
|B5 2,000 次均值只在每颗的私有记录|`endpoint40.py` 115|相符 [C59]|
|B5 不超过 2,000 个窗不为零时可以解出单窗值|`endpoint40.py` 21|**原来不符，已改。** 程序说明原写“少于 2,000” [C59]|
|B5 四窗及以下不写值|`endpoint40.py` 79、`endpoint40.py` 94|相符 [C59]|
|B5 这一项失败不影响别的，不再读|`staged_r10.py` 263、`staged_r10.py` 529|相符 [C05]|

第五处不符是依据：四个程序的说明原来引补充件二和补充件四，现在写登记页的 A 部分和 B 部分。第 12b 项不在登记页里，仍引计划、补充件二和答复三。

补充件五、六点名的几样，各有必须不过的例子：

|要成立的|不过的例子|
|---|---|
|标志取自决策，不由收益反推|改一个窗的真值，让 S 或 N6 出手而误差恰好不变：标志仍是 1，验收收下。照收益反推标志，那一窗就成了弃权，验收不过；只改这一臂、各臂一起改都试过 [C88][C89]|
|不可换、可换但弃权分得开|两个窗数加成一个数，或都并进其中一项：不过 [C70]|
|S 的标志与已存的选择一致|改一个窗的标志，不管文件头的窗数跟不跟着改：不过。换成别的种子的标志、错开一窗，也不过 [C70]|
|标志只在私有记录|把标志以数字、文字或改名的形式放进四个合并文件，或单放一个文件：不过 [C12]|
|写标志出错，主表照常收下|成表时报错、两次写盘都失败：主表、补充表和其余记录逐字节不变，不用再读。事后可从内存补写 [C12]|
|窗口清单不同，合并点值和合并带都没有|窗数相同、一颗里两个窗对调；几颗彼此相同、与合并步骤的清单不同；少一个窗；没有写清单：都没有点值，没有带，状态写失败和原因 [C12]|
|2,000 次均值不进合并文件|把一串均值放进合并部分，或放进某一颗下面：验收不过。程序自己把均值留在里面，重做一遍也一样，验收仍不过 [C12]|
|没做的四样写成没有|四样逐个写成 0，放在写原因的地方或该放数的地方；或删掉其中一条原因：每颗的验收和合并的验收都不过 [C70][C12]|

## 五、自造数据的结果

写着“沿用”的几项没有受这次改动影响，照补充件五用昨晚 23:43 的结果，没有重跑。其余在最终版上重跑过，含一次三颗完整路径。两次的验收计划和脚本摘要都记在开跑之前 [C68][C69][C82][C83]。这一次从今天 03:01 跑到 03:35，25 窗全套 81 项、大窗数 6 项，都与预期一致 [C97][C98]。验收计划定稿之前在草稿区试跑过，改掉的是测试自身的毛病；程序上的几处是复核查出来改的，见本节末。联合步骤用的文件都由 `staged_r10.py` 自己写出，没有手工拼的。每颗 25 个窗，每颗一个进程；81 项里另有一颗 170 窗的，也收。对照用的原程序输出是昨晚那次生成的，没有重做。

|要成立的|结果|
|---|---|
|六路恒为 0 到 5 号时，与 NDPNet 程序逐数相同|（沿用）三颗都成立，不设容差 [C60]。把六路换序、编号不变，本程序不变；按位置比较的错误写法会改掉“换了没有” [C12]|
|首选不在六路内的窗照常计入|（沿用）成立 [C61]。删掉这类窗，这一项停下 [C12]|
|`g−B ≤ D ≤ g`|逐动作成立。把 D 改大、改小，或改 Top-1 那一版，都停下 [C12]|
|供体与第 12a 项一致|成立。换一个供体，报不一致 [C12]|
|三颗合并走到 `complete`，措辞非空|成立，三颗过门和两颗过门都试过 [C10][C11]。拿掉增补文件，单独报出措辞缺失 [C64]；16 个文件里任何一个多一个字节，读标签之前就停 [C65]|
|W2 等于 B_S、D_I、O 三项之和；四类窗数之和等于合格窗数|三颗都成立，O 是直接算的，不是减出来的 [C85][C86][C87]。把任何一次出手改记成弃权，或把标志错开一窗，加和都不成立；漏记一个标志，四类加起来就少一窗。B_S 的绝对值不超过 G_U，三颗都成立。B_S 只在 06、07 两颗不为零，D_I 只在 08 不为零，没有一颗三项同时不为零|
|第 12b 项先加权坐标再算误差|（沿用）117 格与参考程序相符 [C61]，其中首选和匀速另与 NDPNet 的程序相符 [C60]。先取绝对值、先算距离、只用六路、权重重新归一，都对不上 [C61]|
|C 侧报错，F 侧各表不变|成立。C 流中断试过一次，C 侧第 12b 项在收集时、计算时各报错一次，F 侧字节都不变，并写明原因 [C12]|
|五个字段三颗齐，合并值是过门种子的等权平均|成立，点值、标准误、逐次均值、合并值和带都与另写的算法相符 [C71][C72]。拿掉任何一颗或合并里的任何一项，验收不过 [C12]|
|H、Hdel 按 FDE 挑赢家|成立。沿用 ADE 的赢家，三颗都对不上 [C71]|
|W4、W2 用第 30 帧那一行校正|成立。改用第 29 帧，对不上 [C71]。同一份校正和动作还原出已存的 ADE 版 W4、W2，逐窗相符|
|`E_FDE` 等于原生总量里的 S0 FDE|成立。移动 0.000001 毫米即不过 [C70]|
|哪一段报错都不影响别的表，不要求再读|成立。投影、第 12b 项、终点误差共 17 处人为报错，出手标志另有 2 处 [C12]|
|报错或写盘失败之后能补回来|成立。上面的报错逐个补算；全部记录两次写盘都失败，也逐个补写。补算出来又写不进去的，仍算没补好，第二次再补 [C12]。另把写盘失败、报错和各种不对的输入随机排成 64 串（八种开头各 8 串，见 `records\r10\finish_*.txt`），每一步都拿文件核对，没有出错 [C78]|
|补算用的输入不对就拒绝|成立。少一窗、次序不对、换了种子、F 和 C 拿反、抽样索引不同，只动一个窗里的一个删除，损失全不变、只换一个留下的编号，或只换过去轨迹，都拒绝并保持原样 [C12]|
|合并文件里的数就是三颗封存记录给出的数|成立 [C76][C77]。带挪动、换成别的字段或只用一两颗算，表里改一位数，都不过 [C12]。主表、补充表、统计表或 C 侧的表写不出来，或补充表整列留空而没有原因，也不过，并点名 [C12]|
|用数值能核对的几样，每份记录属于这一颗|成立。整份换成别的种子、只换里面的数、各列对调、错开一窗，都不过 [C70]。C 缺了，F 里的损坏照样逐份点名 [C70]|
|正常但少见的文件不误拒|成立。几乎全是小格、邻车很少、删除什么都不改变、只有一颗过门、没有 C、没有执行份额，都收 [C12]。（沿用）另用 170 窗走通完整路径，三颗与原程序逐字节相同 [C79]：每格满 150 窗时，登记程序会多写一个词，25 窗看不到，我原先的清单会因此误拒，已补上|
|统计代码、随机流、分母、主表数值不变|成立 [C14][C10]|
|真实窗数下不误拒，补算也走得通|三颗各 5,858 窗：投影先报错，再用第二遍 F 补算出来；每颗的验收和合并后的验收都收 [C90][C91]。另有一颗 300 窗，每窗的输入清单（原样、删除、替换，下称菜单）与真实的一样大，也收 [C92]|

（沿用）耗时和内存：5,858 窗、每窗 31 个删除，三项计算共约 20 秒，标签流里多约 7 秒，进程峰值 1,361 MB，其中 937 MB 是原来就有的抽样矩阵 [C66]。这是本机的数，241 上没有测。这次的 5,858 窗检查里，一颗从打开标签流到写完记录约 460 秒 [C94]，合并约 100 秒 [C93]，合并的验收约 80 秒 [C95]，峰值都在 1,220 MB 以内。拟合部分是编的，输入总数也只有真实的约十二分之一（268,261 对 3,150,786 [C101]），真实读取要多久没有测。

**没有参与编写的会话复核过三遍**，依次看的是本件前后三稿程序（入口文件名分别是 `staged_r8`、`staged_r9`、`staged_r10`），每遍两个会话，各自写程序核对。脚本在 `records\evidence_r8`、`records\evidence_r9`、`records\evidence_r10` [N04]。三遍都没有发现哪张表的数算错。最后一遍查出的几处，都在正式跑之前改了：

- 合并验收会误拒。投影的合并文件点名的留空项只要超过五个（一个小格就占五个名字），就被当成“多出一串数”。现在放行登记过的留空项名字，并补了例子。这是最后一稿新加的检查带来的，记录本身没有问题。
- `endpoint40.py` 改了两处，都不动数字：没有合并值时一律写出原因；窗口清单不同、又缺一颗的记录时，保留前一个失败原因，缺的那颗在它自己名下写明 [C59]。
- 可用性门的几个数、“换了”加“没换”等于总数、命中数不超过分母，原来都不核对，现在核对。
- 第七节列的“只靠文件头认种子”的几样，是复核补全的。
- 测试补了几种情形：漏记一个标志，标志错开一窗，三份记录里门的数一起改，只删一条原因，弃权记成出手。

改完后又请一个没有参与编写的会话只看这些差异。程序没有查出错；`endpoint40.py` 的合并那一步，它排了 11,664 种组合，状态、原因和合并值都对得上 [C96]。它指出的几处文字不全和一处测试偏松也改了，改后只重跑了测试，没有再请人看。本件的文字另由一个会话对着原件逐处核过，查出的都已改。

途中改掉的自己的错，涉及数值的有一处：第 12b 项的匀速预测，早先一版用的是可用性门的算法，它和登记的算法在第 19 帧缺失时不同。现在用登记的那一个 [C73]。

## 六、更新后的对照表

“F 日志”“C 日志”指每颗进程写的逐窗逐动作记录，“统计文件”指 `MTR_F_STATISTICS_PRIVATE.json`。除写明 `staged` 的以外，行号都是首读包 `fit29` 里的。粗体是这次变了的行。

|登记项|哪一行算|存进哪个文件|状态|
|---|---|---|---|
|第 1 项，输入与前向核对|不在首读程序，不用标签|各主账自己的收货记录|与首读无关|
|第 2 项，可用性门|`native.py` 132 行 [C20]|`F_product`、统计文件|已补（上一件）|
|第 3 项，E、H、Hdel、W、随机、边界、比值、中位数、最高份额、Hcomb|`items18_k31.py` 164 行起 [C15]|统计文件、`F_statistics`|已补（上一件）|
|第 4、5、6 项，可加性、D 与 U 系列、顺序对照|`items18_k31.py` 90、92、87 行 [C17][C16][C19]|统计文件；逐槽损失在 F、C 日志|已补（上一件）|
|第 7 项，跨种子|没有算|原料在三份 F 日志|以后可算，不再读标签|
|第 8 项，CausalAgents 对照|`items18_k31.py` 100 行起 [C18]|统计文件、`F_statistics`|已补（上一件）。信号等级以后可算|
|**第 9、10 项，噪声**|没有代码|无|**另批读取，负责人 12 月 11 日已定** [C74]|
|第 11 项，H 的偏秩与分层相关|没有算|原料在 F 日志|以后可算，不再读标签|
|第 12a 项，三种安慰剂的比值|`joint.py` 61 行 [C21]|`F_product`、统计文件|已补（上一件）|
|**第 12b 项，评估侧** [C37]|`profile39.py` 的 `window`、`again`、`seed`|`F_profile`、`C_profile`、`MTR_F_PROFILE_PRIVATE.json`|**已补，F、C 两侧和 C 减 F**|
|**第 12b 项，训练侧**|没有代码|无|**要另外的许可，没有做** [C39]|
|第 13 项，C-eval、C-train 及其差|`dual.py` 7 行的列 [C23]|主表；逐窗值在 `F_product`|已补（上一件）|
|第 14 项，N6、S 及其余描述臂|`cl298_core.py` 379、434 行等 [C25][C24]|主表、补充表、`F_product`、`F_statistics`|已补（上一件）。几组差值和带以后可算|
|第 15 项，W4、W2、W1、W3、状态、尺度|`joint.py` 52 行 [C22]|主表；逐窗值在 `F_product`|已补（上一件）|
|**逐窗出手标志**，13 个臂|`staged_r10.py` 的 `acted_record`，取自 `cl298_core.py` 的 `ACT` [C05][C24]|`F_acted`|**已补，只在私有记录**|
|**共同出手一表**（B_S、D_I、O、G_U、四类窗数）|没有算|`F_acted` 加 `F_statistics` 的逐窗总量|以后在受限端可算，不再读标签。已用自造数据核过加和 [C85]|
|**五个终点误差汇总**|`endpoint40.py` 的 `window`、`pairs`、`seed`、`together`|`F_endpoint`、`MTR_F_ENDPOINT_PRIVATE.json`|**已补，只算 F。登记页 B 部分，待签**|
|**投影与符号** [C40]，站点 S7|`projection39.py` 的 `window`、`seed`、`together`|`F_projection`、`MTR_F_PROJECTION_PRIVATE.json`|**已补，只算 F。登记页 A 部分，待签**|
|概率加权 ADE、minADE@6|`native.py` 65 行 [C28]|F、C 日志，逐动作|原来就存。汇总以后可算|
|**逐动作 FDE**|不再写|无|**已从 F、C 日志去掉**|
|原生 Top-1 的 ADE、FDE 总量|`main.py` 78 行 [C26]|`F_product`、统计文件|已补（上一件）|
|D_A、T_off|`main.py` 81 行 [C27]|补充表、`F_product`|原来就写|
|C 对 F 的四个终点|`staged_r10.py` 的 `paired`|统计文件；逐窗序列在 `C_product`|已补（上一件）|
|C 侧的第 2 至 8、11、13、14（仅 N6、S）项、概率加权、minADE|没有算|原料在 C 日志、`C_product`，支撑照 F 日志；边界替换另需对象表里的距离，第 8 项另需 CausalAgents 标注和对象表 [C05]|以后可算，不再读标签 [N06]|
|**C 侧的其余描述臂和第 12a 项**|没有代码|无|**读完补不回。照答复三没有写程序；登记页 C 部分写的是不算并说明缺失，待签**|
|**N6-1se 的 C 侧数值**|没有算|`C_product` 的 N6 与 C-eval 两列，加 `F_acted`|**读后可算，已用自造数据试过，逐位相同** [C85]|
|u1–u5 不确定性，只限种子 07|没有算|预测账本加 F 日志|以后可算，不再读标签|
|**评估排除数、Top-1 不在六条之内的窗数**|**后者已在 `F_projection`（只有过门的种子）**；前者没有算|窗口清单、预测账本|前者以后可算，不用标签 [N06]|
|两种分批的先验界和完整性核对|没有算|两份预测账本加已存值|以后可算，不再读标签|
|逐条损失的误差半径|没有算|可由已存损失和打分代码的舍入界推出|登记要求随读取写出，写不成须报原因 [C43]。建议以后算，照实披露|

## 七、还没有核实的

- 正式的父进程、私有存储和放行检查还没有写 [N07]。它们要认得三个新成员和五份新记录，还要能收下 `F_product_3` 这样的补写名字和另一个新文件夹。
- 真的 F、C 输入能不能不碰标签就再打开一遍，要等父进程写好才能试。做不到时，标签流里报错的那一项补不回来，主表不受影响。
- 验收用的结构清单来自自造数据和读代码。真实读取时如果冒出清单里没有的写法，验收会点名报出，由人判断，文件不动。
- 5,858 窗的那次检查，拟合部分用编的数代替，菜单也比真实的小；菜单与真实一样大的只试了 300 窗。真实读取的总时长和内存没有测。
- 每颗的验收里，有一部分只靠文件头认种子，没有用数值核对。
  - 统计表：由 F 日志重算的那 7 行只核窗数和均值，区间、中位数、分位数不核（模型减匀速的区间经可用性门核对）；其余各行、其余描述臂、折内选择都不核。
  - `F_product`：W3、核对容差 eps、原生 S 的 FDE、第 12a 项、执行份额。
  - 投影：供体表、伴随统计表（主口径和 Top-1，各分全部删除和合格删除）、原始编号的计数，B、D 和零的个数，命中个数，“换了”和“没换”怎么分，收益侧的个数，有贡献的窗数，最大越界量，供体表里的两列总变差（TV）及其区间。
  - 第 12b 项的 F、C 两侧；五个终点误差里除 E 以外的四个，和 E 的标准误；1,000 次和 2,000 次均值的行次序。
- 出手标志里，S 和 C(F0) 逐窗对得上，N6 与 M1 互相对得上。其余各臂能查出的只有三种错：说没出手、收益却不为零；在不可换的窗里出手；在阈值为无穷的折里出手。`N6-1se` 另按它与 N6 的阈值次序核 [C08]。
  - 把弃权记成出手，单看记录分不开，因为真的出手也可能收益恰好为零。这时验收照收，并写明这一臂有几个这样的窗。普通的自造种子里都是 0；专门造了零收益出手的地方写出 1。读后不是 0 就要看一眼 [C08][C89]。
  - 反过来，收益恰好为零的出手若被记成弃权，S 和 C(F0) 看得出，N6 或 M1 单独改也看得出，其余各臂看不出来 [C08]。
  - 文件头的窗数是从同一列标志数出来的，查不出标志本身的错。标志对不对，靠的是程序直接照抄拟合的决策，这一点已在三颗自造种子上逐臂逐窗核过 [C85][C86][C87]。
- 只在本机 Windows 上用自造数据跑过，没有在 241 或 139 上跑过。
- 平均轨迹这一种预测，NDPNet 没有，所以只有参考程序一个对照。
- 小格抑制照登记的写法：窗数不超过 4 的格只留窗数。但全部窗口减去其余几档，仍可推出某一小档的均值，这一点 NDPNet 的程序也一样。文件只留私有区。

08B 和两份 O_CERT 照原安排，本件没有动它们 [N05]。

```claims
C05 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\staged_r10.py | 3df69cc5c1dceaefd7df0497c02b02f217a3c2dff3faf51cd46c0547d56d4541
C06 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\mtr_sink40.py | bf38585f37cd463295b1935a7dccd32609681da1702fa256a8ebb54ab40787ef
C07 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\check_extra40.py | 4acb3938abf4522a1c3a81340e1c1ad756138a4280e928d61ccffc52268ec6fd
C08 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\check_records40.py | 1c1eca1730bc6b7eae21829fee1c2e6f48b4e09defc9f9e978be50c874267f02
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\projection_sign\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b
C10 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\records\r10\jointA.txt | 119 | contains "checks="
C100 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\projection_sign\frozen\cl485_core.py | 67a947f1ea1b63dbfa9531065381027d3f587f0ff3749eae3334b277743cc685
C101 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\receive08\feed29.py | 11 | contains "W,N=5858,3150786"
C102 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\records\PLAN_DIGEST_r10.txt | 82e328f3a76508ab9b07bda39702e287b496a17332c365872978dfb09c1d0149
C11 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\records\r10\jointB.txt | 116 | contains "checks="
C12 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\records\r10\refuse.txt | 1405 | contains "checks="
C14 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\records\r10\code.txt | 26 | contains "checks="
C15 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\items18_k31.py | 164 | contains "def cl197_bootstrap(rows, indices):"
C16 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\items18_k31.py | 92 | contains "SC.candidate_alignment(D, deletions, k)"
C17 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\items18_k31.py | 90 | contains "av, fit = SC.additive(D, k)"
C18 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\items18_k31.py | 100 | contains "def label_values_formal(SC, w, selected_ids"
C19 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\items18_k31.py | 87 | contains "order_mean=float(oj.mean())"
C20 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\native.py | 132 | contains "gate=lib.items.usability_gate(stats)"
C21 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\joint.py | 61 | contains "result['ratio'][m,p]=dict(per=per"
C22 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\joint.py | 52 | contains "result['endpoint'][name]=dict(per=per"
C23 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\dual.py | 7 | contains "COLUMNS=("
C24 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 434 | contains "TOT['M2'], INC['M2'], ACT['M2']"
C25 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 379 | contains "TOT[full_nm], INC[full_nm], ACT[full_nm] = Gc + inc, inc, act"
C26 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\main.py | 78 | contains "z.native27=dict(zip(names"
C27 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\main.py | 81 | contains "z.executed29=executed_share("
C28 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\native.py | 65 | contains "return NS(J=j[a.ix,a.win],weighted="
C37 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 293 | contains "Item 12b: full-distribution longitudinal bias."
C39 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 286 | contains "Training figures require their separate permission"
C40 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 263 | contains "uncertainty, native-mode placebo and projection use §3.1's adopted per-use definitions"
C43 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 58 | contains "for each loss an error radius given by a bound derived from the registered scoring code"
C53 | sha | T5\cl1334_first_read_fields\SUPP02_MTR_WOMD_PROJECTION_12B_20261222.md | adc438b67339471d1d741c1bfc451296f7b325e92bba66f38a25dbca99e181b4
C55 | sha | T5\cl1334_first_read_fields\REPLY03_MTR_WOMD_FIRST_READ_20261222.md | 86210f0480c387972498dc576c46d38ca08f1d702d7f2e5e8bd029efd2bb9253
C56 | sha | T5\cl1334_first_read_fields\SUPP04_MTR_WOMD_FDE_AGGREGATES_20261222.md | 20ccf52c46569ddeada9c6a32914cd6f3ef5a39c94bb6a935ac1d219c6042b81
C59 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\endpoint40.py | 9d1a7dc59b501e2f78f28a10b7267332e30d3ef4f1d96e9e0f001b5ddd617e73
C60 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\records\r8\ndpnet06.txt | 74 | contains "checks="
C61 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\records\r8\reference06.txt | 76 | contains "checks="
C62 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\projection39.py | 416ae808a62178f693d682386606edd166675a6e62a33d3426b39c406adc5bad
C63 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\profile39.py | 48694d42d84f30e17f180f213e25927265b3bcfbb831e341363ff232386db549
C64 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\records\r10\missing_absent.txt | 15 | contains "checks="
C65 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\records\r10\missing_changed.txt | 18 | contains "checks="
C66 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\records\r8\scale.txt | 9 | contains "peak working set"
C68 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\ACCEPTANCE_PLAN_r8.md | f1fd690c7e50a0023ccf92c5e9e1efc82a6e455aafee4aeb24b24e35dbf4c54e
C69 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\records\PLAN_DIGEST_r8.txt | 2 | contains "ACCEPTANCE_PLAN_r8.md"
C70 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\records\r10\records06.txt | 990 | contains "checks="
C71 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\records\r10\endpointA.txt | 113 | contains "checks="
C72 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\records\r10\endpointB.txt | 101 | contains "checks="
C73 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl247_core.py | 74 | contains "def cv_pred"
C74 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1927_NOISE_PRIORITY.md | 5 | contains "噪声不拖主线读数，但是不代表噪声不做了"
C76 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\records\r10\extraA.txt | 8 | contains "COMPLETE"
C77 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\records\r10\extraB.txt | 7 | contains "COMPLETE"
C78 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\records\r10\finish_streams.txt | 10 | contains "checks="
C79 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\records\r8\many_joint.txt | 113 | contains "checks="
C80 | sha | T5\cl1334_first_read_fields\SUPP05_MTR_WOMD_REGISTRATION_ALIGN_20261223.md | 3b2baa82ff354dcafaf81b892d457202f1a9e12f0067f65df1a090874590bc16
C81 | sha | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 275fcb6611548dd9ed81251b08afa6060ddb9e9c09d5f5fb9e5d81ccc4d802ed
C82 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\ACCEPTANCE_PLAN_r10.md | 4830856d5a3edaba4b44643cbbb0a880c5463d53792ecde29396744702017ff8
C83 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\records\PLAN_DIGEST_r10.txt | 2 | contains "ACCEPTANCE_PLAN_r10.md"
C84 | sha | T5\cl1334_first_read_fields\SUPP06_MTR_WOMD_ACTED_FLAGS_20261223.md | 42c587dc1a0926714deec0f5622254ee8aa965d5828817ffc1cea173fe78efdc
C85 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\records\r10\acted06_fit.txt | 32 | contains "checks="
C86 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\records\r10\acted07_fit.txt | 32 | contains "checks="
C87 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\records\r10\acted08_fit.txt | 32 | contains "checks="
C88 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\records\r10\acted06_S.txt | 22 | contains "checks="
C89 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\records\r10\acted06_N6.txt | 22 | contains "checks="
C90 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\records\r10\big06.txt | 15 | contains "checks="
C91 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\records\r10\big_extra.txt | 2 | contains "COMPLETE"
C92 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\records\r10\big_menus.txt | 15 | contains "checks="
C93 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\records\r10\big_joint.txt | 8 | contains "joint step"
C94 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\records\r10\big06.txt | 3 | contains "label stream, statistics and records"
C95 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\records\r10\SUMMARY_BIG.txt | 7 | contains "big_extra"
C96 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\records\evidence_r10\last_changes\REPORT.txt | 60 | contains "11,664 combinations"
C97 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\records\r10\SUMMARY.txt | 83 | contains "03:13:04 end"
C98 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\records\r10\SUMMARY_BIG.txt | 8 | contains " end"
C99 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\projection_sign\womdr\projection_sign_joint.py | fcef416ca01d0969fc44625eb93b7107b10036d6f6969329791cbee07831aca2
N01 | nocode | 分级与范围说明
N04 | nocode | 本会话内的独立核对，回报留在会话记录里
N05 | nocode | 状态说明，08B 与两份 O_CERT 的文件未改
N06 | nocode | 本端按已存字段逐项核过的判断，真实读取之后才能验证
N07 | nocode | 状态说明，本件不含这部分程序
```
