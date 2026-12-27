# MTR WOMD：起 06 之前的一趟，两份造数真值各走一颗

Tier 1 - 若有错，首读会在一趟没有真走通的程序上起跑；首读批示以前都能重走 [N01]。
Action: none

写于 {{NOW}}，MTR WOMD（241）。答主线总表（二）12-25 的说明第二节 [C01]，和更正件第七节的两句 [C02][C03]。**这份不是放行，首读没有批。** 没有打开标签和标注；下面的带都是造数，不是标签读数。

## 一、结论

- **植入的认得出，不植入的认不出。** 植入的一份，W4（一次前向修正）和 W2（换对象）的带都在零以上；不植入的一份，两条带都含零 [C30][C31]。
- **两样补充记录 `F_gain`、`F_pick`，两份里都写成了，都是第一次就成。** `F_gain` 在 S 选中处与逐窗 W1 最多差 7.1e-15 毫米，限是 1e-7 [C32]。
- **从正式入口的造数模式走，从头到尾没有停过，也没有补写过。** 用的是钉住的那 81 个程序和真账本的 5,858 窗，每份走免标签三颗和 06 一颗 [C32]。
- **06 比我原先推算的慢。** 一颗用了 4 小时 1 分，推算是约 1 小时；标签读进内存到主结果封存用了 2 小时 41 分。见第五节。
- 说明列的三种要停下的情形，一种都没有出现。能不能起 06，由主线总表（二）判，再等首读批示。

下面的数这样读：W4 是一次前向修正（N6）比校准基线多出的改善，W2 是换对象（S）在它之上再多的，W1 是两项之和。单位毫米，正数是改善，方括号是 95% 区间，两端一律往外取到三位。`F_gain` 记每个替换比校准基线好多少；`F_pick` 记第 12a 项每次抽数里收益最大的是哪个替换。

## 二、两份真值怎么造的

每窗真值 = 程序存下的 S0 首选轨迹 + 这一窗的噪声 + 植入的信号。造法在 truths53.py [C10]。

- **噪声**由名字和窗名生成，两份逐位相同。沿横向大，纵向只有它的四成；三十帧平均偏离的中位数约 97 毫米 [C29]。
- S0 与真值平均相差：不植入的一份约 128.3 毫米，植入的一份约 135.9 毫米 [C32]。
- 只在 3,247 个可替换的窗里植入。三颗用同一份真值，和真标签一样。

|植入的|怎么造|该由谁认出|
|---|---|---|
|A|沿横向平均移 30 毫米（三秒末约 69 毫米）。形状每窗一样，只有左右不同；左右由 36 个决策时特征的一个固定组合决定|一次前向修正（W4）|
|B|把真值移到本窗菜单里某一个替换的轨迹上：取离“S0 沿纵向平均推 100 毫米”最近的那个；前后由那 36 个特征的另一个组合决定|换对象（W2）|

植入的一份放 A 和 B，不植入的一份都不放。**A、B 单独放时由哪一项认出**，也用同样的噪声和信号算过（快算法，不走正式入口）：

|只放|W4（一次前向修正）|W2（换对象）|
|---|---|---|
|A|1.079 [0.708, 1.462]|−0.849 [−1.190, −0.515] [C11]|
|B|−0.013 [−0.051, 0.025]|2.228 [1.880, 2.562] [C12]|

- 只放 A 时 W2 在零以下：这种信号靠换对象去追，不如一次前向修正。
- **第三节的带，起跑前已经看过一次。** 大小定下以后，我先用快算法看了这个名字的四份真值（A 和 B、都不放、只 A、只 B），都合条件才起跑；不合就停下报，不重抽。正式入口走出来的两份，W4、W2 和那时看的逐数相同（比到小数三位）[C29][C41]。所以正式一趟新走通的是入口、落盘、两样补充记录和验收。
- 大小怎么选的，见第七节。

## 三、两份的带

06 这一颗，逐窗配对。

|真值|W4（一次前向修正）|W2（换对象）|W1（两项合起来）|
|---|---|---|---|
|**植入 A 和 B**|0.985 [0.623, 1.345]|1.517 [1.072, 1.968]|2.502 [2.169, 2.833] [C30]|
|**不植入**|−0.021 [−0.062, 0.021]|0.020 [−0.025, 0.064]|−0.001 [−0.022, 0.019] [C31]|

- 带用另一种算法又算了一遍，相差都小于 1e-9 毫米。
- **不植入的也可能碰巧不含零。** 另造 14 份没有信号的真值来量：W4 有 2 份整条带在零以下，没有一份在零以上；W2 都含零 [C39]。那 14 份的噪声比这次大一倍，主要沿纵向。W4 为负是修正白添误差，不是认出信号。

## 四、两样补充记录

|项|植入|不植入|
|---|---|---|
|`F_gain`、`F_pick`|**写成，第一次就成**|**写成，第一次就成**|
|验收（这两样缺了或坏了，才另出一行）|末行 `F ACCEPTED, C accepted`，退出码 0，没有点名这两样的行|末行 `F ACCEPTED, C accepted`，退出码 0，没有点名这两样的行|
|S 换了对象的窗（只有这些窗可比）|3246|46|
|`F_gain` 在 S 选中处与 W1 最大差（毫米，限 1e-7）|7.1e-15|1.8e-15|
|逐个另算的替换|2996460|2996460|
|逐个另算的最大差（毫米，限 1e-7）|9.1e-13|9.1e-13|
|`F_pick`：程序自己核对第 12a 项相同的窗|5858|5858|

- “逐个另算”的算式是另写的，不用首读算收益的函数。窗、菜单、速度和交叉验证的折号仍由首读的程序读出，这几处若错，这里看不出。
- 验收另印了 24 行 `HELD`，两份一样：都是旁支剖面表里窗数太少、按登记的小格规则不印的格子 [C53][C54]，与这两样记录无关。
- 核对程序 read54.py [C35] 和验收计划 r2 [C34]，都在看到真账本上任何结果以前定下 [C17]。

## 五、用时

两份同时跑，三颗免标签也同时跑，各格不能相加。全程从 12-26 00:07 到 12-26 10:48，共 10 小时 41 分，头 17 分钟是快算法先看一遍和造真值 [C33]。

|步|植入|不植入|
|---|---|---|
|免标签，06|378 分钟，06:43 完，内存最高 5.2 GB|378 分钟，06:43 完，内存最高 5.3 GB|
|免标签，07|382 分钟，06:47 完，内存最高 5.4 GB|382 分钟，06:47 完，内存最高 5.4 GB|
|免标签，08|382 分钟，06:47 完，内存最高 5.4 GB|382 分钟，06:47 完，内存最高 5.4 GB|
|**06 这一颗**|241 分钟，10:48 完，内存最高 5.4 GB|241 分钟，10:48 完，内存最高 5.4 GB|

**06 这一颗从起跑到走完 4 小时 1 分；其中标签读进内存到主结果封存，2 小时 41 分** [C43][C45]。两份的时刻差不过 1 秒：

|走到哪|时刻|离上一步|
|---|---|---|
|起跑|06:47:41||
|输入核完，标签读进内存|07:08:10|20 分钟|
|F 日志（逐动作的损失）封存|08:42:55|95 分钟|
|主结果 `F_product` 封存|09:48:49|66 分钟|
|`F_gain`、`F_pick` 都封存|09:49:25|不到 1 分钟|
|C 封存；验收随即走完|10:48:38|59 分钟|

- **比我 12-24 推算的长得多。** 那时按盘闲算，每颗约 1 小时 [C47]，F 日志到主结果约 36 分钟 [C48]。今晚每份读 182 GB，平均每秒 12.6 MB。
- **大部分不是限速造成的。** 我给每个进程设了每秒 40 MB 的上限，单按它算至少要 76 分钟，这一颗用了 241 分钟 [C55]。正式读取不设限速 [C56]。看过两次盘：7:12 忙 93% [C49]，9:41 忙 22% [C50]。慢在哪里，没有逐段查。
- **这关系到签字记录第三节第 2 句说的那一段。** 进程若在主结果封存以前死掉，这一颗就花掉。首读时这一段多长，看那时的盘。正式还要先扫 5,858 个场景文件，那要多久没有量过。看守说明已经写了：盘上有别人大量读写，先问负责人再起 [C51]。
- **看守说明有两处和今晚对不上。** 它已随更正件签过，不改；我当班时这样办：
  - “一小时没有新封存的，马上报” [C46]：正常走也有两段超过一小时。到点照报，同时报读了多少字节、还在不在读。
  - “开标签在起跑以后几分钟” [C52]：今晚是 20 分钟。仍从起跑就连着看，不受影响。
- 免标签那一遍比 12-25 白天慢：那次同样三颗约 4 小时 [C42]。今晚同一块盘上别的任务也一直在读。
- 两份读的是同一批文件，第二份大多从内存里取到，所以盘的负担和正式只走三颗差不多（推断）[N02]。
- 241 上的进程都已结束。文件夹 `/mnt/evo/thsxw/cl1346_pre06_b01` 留着，662 MB [C43]，什么都没有删。

## 六、这一趟说明不了的

- **读标签的那一段没有走到。** 标签和标注都是造的，每窗三十帧都当作有效。真标签的格式、坐标、时间轴，和“三十帧不满就停”，要到首读才第一次碰到。
- **两套拟合在这两份造数真值下对得上，不等于真标签下也对得上。** 更正件说的那处一次性风险还在 [C40]。
- 植入的方向和大小，是在同一本账上挑到认得出为止的。这一趟说明程序认得出这样的信号，不说明能认多小的，也不预告 06 的结果。
- 账本若读错，拟合和真值会一起错，这里看不出：真值就是从同一份账本的 S0 造的。
- 替换错拿了邻窗的，或校准表取错了折，单看两条带看不出来；这两样靠逐个替换另算挡住 [C20]。两项修正各自拟合时分折对不对，靠首读程序里另写的第二套拟合核，对不上会停。
- `F_pick` 的编号没有另算：只看了写成没有、抽了几次，和程序自己记下的第 12a 项核对。
- 07、08 只走了免标签那一遍。三颗合并、写主表没有走；钉住的这一版还没有在真账本上合并过，这一步不碰标签，可以重跑。
- 造数模式不核修正表的摘要链，也不查内存，这两样到新放行件起跑时才走到。

## 七、大小怎么选的

用另一个名字（随机数的种子）造的真值，在同一套真账本上试，全用快算法。正式的名字没有拿来挑大小。

- **合格的条件**：只放 A，只有 W4 在零以上；只放 B，只有 W2 在零以上；一起放，两项都在零以上。在看到真账本上任何结果以前写进验收计划，摘要也先记下 [C17]。
- **先后**：计划里先排的是 A 沿纵向。纵向都不合格，才加横向四组。横向的先后在看它们的结果以前写定，取第一组合格的 [C28]，条件没有改。
- 为什么换到横向，要用到模型自己位移大小的读数。这类数首读前只交主线总表（二），这里不写；要就另给。
- **单独放不能省**：B 压过噪声时，一次前向修正自己就会把 B 认出来。下表倒数第二组就是这样；末一组推力相同，噪声大一倍，就没有。

试过的八组全在这里。B 总在 A 的另一个方向。前三栏都是三十帧平均的距离，噪声取各窗的中位数。

|A|B 的推力|噪声|结果|
|---|---|---|---|
|纵向 60 毫米|100 毫米|190 毫米|不合格：只放 B，W2 −0.093 [−0.195, 0.007] [C14]|
|纵向 60 毫米|300 毫米|190 毫米|不合格：只放 B，W2 −0.092 [−0.199, 0.016] [C24]|
|纵向 30 毫米|100 毫米|96 毫米|不合格：只放 B，W2 0.003 [−0.088, 0.094] [C25]|
|纵向 30 毫米|300 毫米|96 毫米|不合格：只放 B，W2 0.053 [−0.035, 0.142] [C26]|
|横向 60 毫米|100 毫米|190 毫米|不合格：一起放，W2 −0.497 [−1.207, 0.237] [C15]|
|**横向 30 毫米**|**100 毫米**|**96 毫米**|**合格，用这组**：一起放，W4 0.721 [0.411, 1.026]，W2 1.754 [1.334, 2.184] [C16]|
|横向 30 毫米|200 毫米|96 毫米|不合格：只放 B，W4 1.669 [1.346, 1.990] [C13]|
|横向 60 毫米|200 毫米|190 毫米|合格，排在后面：一起放，W2 1.803 [0.961, 2.657] [C27]|

- 不合格的只写一条缘由。各组算过的放法都在 [C39]；只放 A 与推力无关，同方向、同大小、同噪声的共用一次；横向没有试过都不放的。

## 八、更正件已就位，和批示以后的次序

- 签过的更正件 12-26 01:22 放进 241 的签字夹，摘要等于候选里的值 [C21][C22]。没有起任何读取。
- 夹里现在只有这一份。登记补充件、12-23 的签字记录、12-24 的科学锁原件，等批示下来和批示一起放，逐份核摘要。
- 批示正文要有三样：“MTR WOMD”；下批示的时刻（年-月-日 时:分，72 小时从这一分钟算）；候选的文件名或摘要：`RELEASE_CANDIDATE_MTR_WOMD_20261225_r4.json`，`73966b19d84de9d742fdc21b78910a3aea397e866b3f1abcf81bd412d8ad7bd9` [C23]。
- 批示下来以后：填放行件 → 摆好、跑起跑检查 → 用新放行件走免标签那一遍 → 报三份回执里两套拟合、两份特征的最大差 → 不超过 1e-9 和 1e-12，才单独起 06；超了就不起，先报 [C38]。
- **这两个最大差，这一趟已经先量到了。** 六份回执里，两套拟合最多差 1.5e-11 毫米，两份特征最多差 2.8e-14 [C37]。程序和账本都相同；作数的仍是新放行件那三份。
- **时间**：从批示到 06 起跑，约 4.5 到 7 小时 [N02]。其中填放行件和摆放约半小时，没有量过；其余是免标签那一遍，看盘忙不忙，量到过 4 小时 [C42] 和今晚的 6.4 小时 [C32]。06 起跑以后还要几小时，见第五节。

## 九、等的两样

没有要裁的，负责人现在不用做什么。先由主线总表（二）判这一份；判过以后由它出首读批示稿，带上签字记录里的 13 句 [C21]，再请负责人下批示。

```claims
C01 | sha | T5\cl_mainline_mtr_correction_20261225\NOTE_TO_MTR_SESSION_PRE06_RUN_20261225.md | 6bcb8c2f654bd2a187722558e54892885fc997d4cc63b131eee23f96277a282c
C02 | line | T5\cl_mainline_mtr_correction_20261225\CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261225.md | 125 | contains "MTR WOMD 的正控在它自己的真账本上做"
C03 | line | T5\cl_mainline_mtr_correction_20261225\CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261225.md | 145 | contains "起 06 之前，本件钉的程序先在真账本配造的真值上"
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\rehearsal\truths53.py | f8a24cbced751d840d6975f2a76c9a3f97d2dfb9fba04fab1de784756c8cbe2b
C11 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\records\TRIALS_CITED.txt | 52 | contains "before06,across,.45,30,.1,A  "
C12 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\records\TRIALS_CITED.txt | 53 | contains "before06,across,.45,30,.1,B  "
C13 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\records\TRIALS_CITED.txt | 9 | contains "cal1,across,.45,30,.2,B  "
C14 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\records\TRIALS_CITED.txt | 23 | contains "cal1,along,.9,60,.1,B  "
C15 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\records\TRIALS_CITED.txt | 34 | contains "cal1,across,.9,60,.1,AB  "
C16 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\records\TRIALS_CITED.txt | 8 | contains "cal1,across,.45,30,.1,AB  "
C17 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\records\PLAN_DIGEST_r2_231601.txt | 1 | contains "ACCEPTANCE_PLAN_PRE06_20261225_r2.md"
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\records\REVIEW_PRE06_1.json | b858c7e15e98f73de255bb743dfd9408372f0f7e75dc47a6b234a30dc27399af
C21 | sha | T5\cl_mainline_mtr_sign_20261226\SIGNATURE_CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261226.md | ae781e4ff3cb3ff966dcbb47d651f50db5c6be8050880b649727e60eb73f8ffd
C22 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\records\site\s01.txt | 17 | contains "CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261225.md: OK"
C23 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\RELEASE_CANDIDATE_MTR_WOMD_20261225_r4.json | 73966b19d84de9d742fdc21b78910a3aea397e866b3f1abcf81bd412d8ad7bd9
C24 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\records\TRIALS_CITED.txt | 25 | contains "cal1,along,.9,60,.3,B  "
C25 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\records\TRIALS_CITED.txt | 29 | contains "cal1,along,.45,30,.1,B  "
C26 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\records\TRIALS_CITED.txt | 31 | contains "cal1,along,.45,30,.3,B  "
C27 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\records\TRIALS_CITED.txt | 12 | contains "cal1,across,.9,60,.2,AB  "
C28 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\records\TRIALS_CITED.txt | 56 | contains "按下面次序取第一组合格的"
C29 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\records\TRIALS_CITED.txt | 51 | contains "before06,across,.45,30,.1,none  "
C30 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\records\site\final\NUMBERS.json | ebf88599f90ab178b4160eceba9a16d5a7b5f7236874304151cd10113f31c1c8
C31 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\records\site\final\READ.txt | 61 | contains "NOT AS ASKED"
C32 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\records\site\final\READ.txt | 86fc11dcca91846d3945ca418fcf8feb05f74180a45e371123e96bf6f6044136
C33 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\records\site\final\console.txt | 1 | contains "run.sh pid 143300"
C34 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\ACCEPTANCE_PLAN_PRE06_20261225_r2.md | 26557dd4302e867a09a81175c7a36cdb563f3844d6b7f389b32b672332700c2d
C35 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\rehearsal\read54.py | 7873a386b7cf5e2f8fcbcf59def1269f39c9053c9b6e86154a919dc461c800fb
C37 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\records\site\final\APART.txt | 29bd62ebf1271159da9a3201c0b078c854c2e00e86e6f689497a840a124d230d
C38 | line | T5\cl_mainline_mtr_correction_20261225\CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261225.md | 53 | contains "新放行件下三份免标签回执里"
C39 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\records\TRIALS_CITED.txt | 81a1dcec4f935fed8948b74880ec87b28e24f085e7af9a1f49a0f94973c3db17
C40 | line | T5\cl_mainline_mtr_correction_20261225\CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261225.md | 110 | contains "这是首读剩下的最大一处一次性风险"
C41 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\records\TRIALS_CITED.txt | 50 | contains "before06,across,.45,30,.1,AB  "
C42 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\DELIVERY_JOINT_AND_TWO_RETAINED_MTR_WOMD_20261225.md | 135 | contains "真账本，13:24 那一版程序，三颗一起跑，不限速"
C43 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\records\site\c03_1.txt | 799121ad2b84260d17ff59bf10b2892af9af6db7a7665150b38ca2c32b80a84f
C45 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\records\site\c02_1.txt | 43155c14cb757a183d734973091bd0ea98614f0605f01ceee52f9e0a6421da69
C46 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md | 72 | contains "一小时没有新封存的，马上报"
C47 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FIRST_READ_FINAL_MTR_20261224.md | 63 | contains "06、07、08 各约 1 小时"
C48 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_WALK_EVIDENCE_REVIEW_MTR_20261224.md | 22 | contains "盘闲时估计约 36 分钟"
C49 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\records\site\b04_6.txt | 34 | contains "sdb read 38 MB/s, busy 93 %"
C50 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\records\site\b04_8.txt | 34 | contains "sdb read 34 MB/s, busy 22 %"
C51 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md | 38 | contains "有别人在大量读写时，先问负责人"
C52 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md | 78 | contains "开标签在起跑以后几分钟"
C53 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\records\site\final\planted__root__admin__CHECK_20261006_01.json | 72a576520888561346af62fcd15aedd1173d05dcd0e6a58387ad3f96a18a0d62
C54 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\check_records42.py | 53 | contains "HELD lines name what the registered small-cell rules keep back"
C55 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\records\PACE60_1.txt | 9e7cc1552a398a8447263dec0f5d1cee75d914286da2098f807e919906494eca
C56 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md | 42 | contains "环境里没有 `FIRST_READ_PACE` 这个名字"
N01 | nocode | 分级与范围说明
N02 | nocode | 估计
```
