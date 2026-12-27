# MTR WOMD：起 06 之前的一趟，两份造数真值各走一颗

Tier 1 - 若有错，首读会在一趟没有真走通的程序上起跑；首读批示以前都能重走 [N01]。
Action: none

写于 {{NOW}}，MTR WOMD（241）。答的是主线总表（二）12-25 的说明第二节 [C01] 和更正件第七节的两句 [C02][C03]。**这份不是放行，首读没有批。** 没有打开标签和标注；下面的带都是造数，不是标签读数。

## 一、结论

- **植入的认得出，不植入的认不出。** 植入的一份，W4、W2 的带都在零以上；不植入的一份，两条带都含零 [C30][C31]。
- **两份里 `F_gain`、`F_pick` 都写成了，都是第一次就成。** `F_gain` 在 S 选中处与逐窗 W1 最多差 7.1e-15 毫米，限是 1e-7 [C32]。
- **从头到尾没有停过，也没有补写过。** 用的是钉住的那 81 个程序和真账本的 5,858 窗，每份走完免标签三颗和 06 一颗 [C32]。
- 说明第二节列的三种要停下的情形，一种都没有出现。能不能起 06，由主线总表（二）判，再等首读批示。

## 二、两份真值怎么造的

共同的底：每窗真值 = 程序存下的 S0 首选轨迹 + 这一窗的噪声。噪声由窗名生成，两份逐位相同；S0 离真值平均，不植入的一份约 32.2 毫米，植入的一份约 78.8 毫米 [C32]。只有 3,247 个可替换的窗才植入。造法在 truths53.py [C10]。

|植入的|怎么造|该由谁认出|
|---|---|---|
|A|沿横向移 30 毫米，形状每窗一样，只有左右不同；左右由 36 个决策时特征的一个固定组合决定|一次前向修正（W4）|
|B|把真值移到本窗菜单里某一个替换的轨迹上：取离“S0 沿纵向推 0.1 米”最近的那个，前后也由那 36 个特征的另一个组合决定|换对象（W2）|

- **植入的一份放 A 和 B，不植入的一份什么都不放。** 三颗用同一份真值，和真标签一样。
- **每一样单独放时认得出它的是哪一项，我也算过**，用的就是这次的真值：

|只放|W4（一次前向修正）|W2（换对象）|
|---|---|---|
|A|1.079 [0.708, 1.462]|−0.849 [−1.190, −0.515] [C11]|
|B|−0.013 [−0.051, 0.025]|2.228 [1.880, 2.562] [C12]|

- 只放 A 时 W2 在零以下，是说这种信号换对象去追，不如一次前向修正。
- **这一步不能省**：B 太大时，一次前向修正会转到纵向去，自己就把 B 认出来。下表推力 0.2 米、A 30 毫米那一组就是这样。
- **大小是试出来的**，在同一套真账本上用另一个名字造的真值试，正式用的名字没有拿来试。合格的条件是：只放 A 只有 W4 在零以上，只放 B 只有 W2 在零以上，一起放两项都在零以上。这几条在看任何试算结果以前写进验收计划，摘要也先记下 [C17]。试过的八组全在这里，W4、W2 单位毫米：

|A 沿|A|B 的推力|噪声|合不合格|卡在哪|
|---|---|---|---|---|---|
|纵向|60 毫米|0.1 米|0.9 米|不合格|只放 B，W2 −0.093 [−0.195, 0.007] [C14]|
|纵向|60 毫米|0.3 米|0.9 米|不合格|只放 B，W2 −0.092 [−0.199, 0.016] [C24]|
|纵向|30 毫米|0.1 米|0.45 米|不合格|只放 B，W2 0.003 [−0.088, 0.094] [C25]|
|纵向|30 毫米|0.3 米|0.45 米|不合格|只放 B，W2 0.053 [−0.035, 0.142] [C26]|
|横向|60 毫米|0.1 米|0.9 米|不合格|一起放，W2 −0.497 [−1.207, 0.237] [C15]|
|**横向**|**30 毫米**|**0.1 米**|**0.45 米**|**合格，用这组**|一起放，W4 0.721 [0.411, 1.026]，W2 1.754 [1.334, 2.184] [C16]|
|横向|30 毫米|0.2 米|0.45 米|不合格|只放 B，W4 1.669 [1.346, 1.990] [C13]|
|横向|60 毫米|0.2 米|0.9 米|合格，排在后面|一起放，W2 1.803 [0.961, 2.657] [C27]|

- 横向这四组的先后在看它们的结果以前写定，取第一组合格的 [C28]。噪声一栏是三秒末偏离的中位数。
- 为什么从纵向换到横向，要用到模型自己位移大小的读数。照规矩这类数首读前只交主线总表（二），这里不写；要就另给。上表逐组的四种放法都在 [C39]。

## 三、两份的带

06 这一颗，逐窗配对，单位毫米，正数是有改善；带是程序的 95% 区间。

|真值|W4（一次前向修正）|W2（换对象）|W1（两项合起来）|
|---|---|---|---|
|**植入 A 和 B**|7.087 [4.261, 9.965]|6.859 [3.761, 9.992]|13.946 [10.746, 17.286] [C30]|
|**不植入**|0.011 [−0.168, 0.187]|−0.016 [−0.204, 0.174]|−0.005 [−0.114, 0.090] [C31]|

- 带用另一种算法又算了一遍，相差都小于 1e-9 毫米。
- **不植入的那一份本来就有碰巧不含零的可能。** 另用 14 个名字造了没有信号的真值来量：W4 有 2 次整条带在零以下（−0.059 [−0.113, −0.007] [C18] 和 −0.093 [−0.190, −0.006] [C19]），没有一次在零以上；W2 14 次都含零 [C39]。用的是沿纵向 60 毫米那一组，不是最后这一组。W4 为负是修正动作白添误差，不是认出了信号。

## 四、两份补充记录

|项|植入|不植入|
|---|---|---|
|`F_gain`、`F_pick`|**写成，第一次就成**|**写成，第一次就成**|
|验收|退出码 0，两份都没有说不能用的行|退出码 0，两份都没有说不能用的行|
|核了多少窗（S 动过的）|172|58|
|F_gain 在 S 选中处与 W1 最大差（毫米，限 1e-7）|7.1e-15|1.8e-15|
|逐个另算的替换|197191|197191|
|逐个另算的最大差（毫米）|3.6e-12|1.8e-12|
|`F_pick` 有抽数、第 12a 项算回来相同的窗|400|400|

- “逐个另算”是另写的一段，照定义从造数真值和账本的行直接算每一个替换的收益，不用首读的任何函数。
- 核对程序是 read54.py [C35]，核哪几样写在验收计划 r2 [C34]，两份都在看到任何结果以前定下。

## 五、用时

|步|植入|不植入|
|---|---|---|
|免标签，06|4 分钟，23:21 完，内存最高 5.3 GB|4 分钟，23:21 完，内存最高 5.3 GB|
|免标签，07|4 分钟，23:21 完，内存最高 5.3 GB|4 分钟，23:21 完，内存最高 5.3 GB|
|免标签，08|4 分钟，23:21 完，内存最高 5.3 GB|4 分钟，23:21 完，内存最高 5.3 GB|
|**06 这一颗**|2 分钟，23:24 完，内存最高 5.3 GB|2 分钟，23:24 完，内存最高 5.3 GB|

## 六、这一趟说明不了的

- **读标签的那一段没有走到。** 用的是造数标签；真标签的格式、坐标和时间轴要到首读才第一次碰到。
- 账本若读错、而且拟合和真值两边一起错，这里看不出：真值就是从同一份账本的 S0 造的。
- `F_pick` 每个编号对不对没有逐个另算，只核了写成、抽数，以及由编号算回的第 12a 项那一格逐窗相同。
- 07、08 只走了免标签那一遍，没有用造数真值走 06 那一步。
- 单看两条带，换错窗或用错外折都看不出来；挡住这两种错的是逐个替换另算的那一项 [C20]。

## 七、更正件已就位，和批示以后的次序

- 签过的更正件 12-26 01:22 放进 241 的签字夹，摘要等于候选里的值 [C21][C22]。没有起任何读取。
- 夹里现在只有这一份。登记补充件、12-23 的签字记录、12-24 的科学锁原件，等批示下来和批示一起放，逐份核摘要。
- 批示里请写明候选的文件名或摘要：`RELEASE_CANDIDATE_MTR_WOMD_20261225_r4.json`，`73966b19d84de9d742fdc21b78910a3aea397e866b3f1abcf81bd412d8ad7bd9` [C23]。
- 批示下来以后：填放行件 → 摆好、跑起跑检查 → 用新放行件走免标签那一遍 → 报三份回执里两个最大差 → 06 单独起。
{{LEADTIME}}

## 八、要裁的

没有新的事要裁。接着要的是两样：

1. 主线总表（二）判这一份够不够起 06。
2. 首读批示，带上签字记录里的那 13 句 [C21]。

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
C18 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\records\TRIALS_CITED.txt | 40 | contains "null06,"
C19 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\records\TRIALS_CITED.txt | 45 | contains "null11,"
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\records\REVIEW_PRE06_1.json | b858c7e15e98f73de255bb743dfd9408372f0f7e75dc47a6b234a30dc27399af
C21 | sha | T5\cl_mainline_mtr_sign_20261226\SIGNATURE_CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261226.md | ae781e4ff3cb3ff966dcbb47d651f50db5c6be8050880b649727e60eb73f8ffd
C22 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\records\site\s01.txt | 17 | contains "CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261225.md: OK"
C23 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\RELEASE_CANDIDATE_MTR_WOMD_20261225_r4.json | 73966b19d84de9d742fdc21b78910a3aea397e866b3f1abcf81bd412d8ad7bd9
C24 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\records\TRIALS_CITED.txt | 25 | contains "cal1,along,.9,60,.3,B  "
C25 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\records\TRIALS_CITED.txt | 29 | contains "cal1,along,.45,30,.1,B  "
C26 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\records\TRIALS_CITED.txt | 31 | contains "cal1,along,.45,30,.3,B  "
C27 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\records\TRIALS_CITED.txt | 12 | contains "cal1,across,.9,60,.2,AB  "
C28 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\records\TRIALS_CITED.txt | 56 | contains "按下面次序取第一组合格的"
C30 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\scratch_1224\pre06\build_try_2\as_it_is\NUMBERS.json | 105777d44d44463337b42cc767a15667ad72a4a07d5f51310548f22de053afc2
C31 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\scratch_1224\pre06\build_try_2\as_it_is\READ.txt | 61 | contains "NOT AS ASKED"
C32 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\scratch_1224\pre06\build_try_2\as_it_is\READ.txt | 2435e764a868ebd1db99cd3d815e448ec65963e9c804ed3b96e71f90b456da4b
C34 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\ACCEPTANCE_PLAN_PRE06_20261225_r2.md | 26557dd4302e867a09a81175c7a36cdb563f3844d6b7f389b32b672332700c2d
C35 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\rehearsal\read54.py | 7873a386b7cf5e2f8fcbcf59def1269f39c9053c9b6e86154a919dc461c800fb
C39 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\records\TRIALS_CITED.txt | 81a1dcec4f935fed8948b74880ec87b28e24f085e7af9a1f49a0f94973c3db17
N01 | nocode | 分级与范围说明
```
