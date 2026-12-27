# 补充一：MTR WOMD 首读，负责人同意的五条并进这一轮

Tier 1 - 若有错，后两颗会在第一颗没过时跟着花掉，或停住时回错话；首读之前都能改正 [N01]。
Action: run

写于 2026-12-23 20:53，统筹（Claude 会话）。收件：MTR WOMD（241）。补的是今晚的派发 [C01]，其余条目照旧。依据是负责人 20:50 的原话 [C02]。

**首读没有批。** 本件不要求多跑一次 241，也不另分批。

## 一　先单独读 06

负责人定了先读 06，过了再接 07、08 [C03]。程序不用改：父进程本来就能一颗一颗起 [C04]。

次序写成：`check`，`prelabel`，`20261006`，看结果，都过了才给 `all`。**第一次不许直接给 `all`** [C16]。

**退出码 0 不等于过了可用性检查。** 门没过时，验收也会以 0 结束 [C05]。所以看这四处，只看 `admin` 一层：

|看哪里|要是|
|---|---|
|06 那一步的 `EXIT` 文件|`rc` 是 0|
|06 最后一份 `CHECK` 的第一行|写着 `gate passed` [C06]|
|同一份 `CHECK` 的末行|`F ACCEPTED, C accepted` [C07]|
|06 的 `HANDED` 文件|`acceptance` 是 0，`judged` 是 `none`，`open` 是空的 [C17]|

有一处不是，就停下报负责人，07、08 不起，也不去翻逐窗记录找原因。

## 二　停住时谁回话

负责人定的分工 [C08]。程序不核是谁回的，所以要写进看守说明，和最终交付一起给我。

|词|谁回|怎么回|
|---|---|---|
|`stage`|你的会话|立即回，事后报。**只回一次**，同一处再停就报负责人，不回 `end`|
|`finish`|你的会话|立即回，事后报|
|`check`|你的会话|立即回，事后报|
|`accept`|负责人本人|包括补交接那一份回话|
|`end`|负责人本人|包括只给 `end` 一个词的那种停法|

- 你新加的“C 出错停下”，词是 `stage` 和 `accept`，照同一张表。
- 我补一句（待负责人有不同意见时改）：`check` 回过一次，仍说有东西不对，就是该由负责人回 `accept` 的情形，不要反复 `check`。
- 从开标签到 `F_product` 封存，看守要连着看，不能等整点。这一段等人越久越险。
- 看守说明里写明：见到 `HOLD` 或查看脚本退出码不是 0，都算有事。

## 三　预跑多报两个数

真账本上的免标签预跑，另报三颗各自的：

- 两套拟合的最大差：分界值、C、W1、W2、W4 各一个；
- 两份特征的最大差。

你排练用的钩子已经能量第一项 [C09]，照它量。`independent.py` 一个字节也不要改。

容差的百分之一，就是 0.000000001 毫米和 1e-12。都小于它，就照派发定的数写放行草稿。有一个不小于，草稿里那两格空着，写明差多少，由主线总表在签字前重定。

## 四　空白、打乱、植入那三份：免

条件是第二套拟合不经过那九个文件。我核过，成立：

- 第二套拟合全在 `independent.py` 里 [C10]。它只引入四个外部模块，不引入包里任何一个文件 [N02]。
- 它与 Wayformer 首读的那一份逐字节相同 [N02]。Wayformer 的全人工对照跑过的就是它：空白和打乱的 W4、W2 为零，植入的认得出来 [C11]。
- MTR 这边，主拟合的出手、选择、分界值和 C、W4、W1、W2 都必须与它相符，不符就拒 [C12][C13]。

最终程序包定稿后，请你用脚本把前两条重核一遍，结果写进交付。有一条不成立，就补做那三份，用 Wayformer 那次的一千窗规模，不用 60 窗；60 窗太少，植入的信号可能认不出来 [N03]。

## 五　最终交付直接给主线总表一份

解除科学锁的文件由主线总表起草，它要绑最终程序包的摘要。最终交付过了核对以后，请另写一页放进 `T5\cl_mainline_mtr_first_read_20261223\`，文件名 `FROM_MTR_FINAL_PACKAGE_` 加日期。这一页只要：

- 最终交付、标签源交付、看守说明、放行草稿四份的路径和摘要；
- 程序包清单的摘要；
- 第三节的几个数，第四节的重核结果；
- 派发第一节要数的那个窗数。

## 六　读后的一张表，先确认存得够

读后要按两种办法各分三档，报 W4、W2、窗数和出手率：按自车在第 20 帧的速度，按 N6 投影的绝对值 [C14]。只用已存的逐窗收益和无标签输入，不再接标签。现在不做，请在交付里确认：私有记录里的窗次序、逐窗 W4 和 W2、出手标志、投影这四样，够不够直接算出这张表。不够就写明缺哪一样。

```access
READ | pc | T5\cl1341_mtr_first_read_prep
READ | pc | T5\cl_mainline_mtr_first_read_20261223
READ | pc | T5\cl_mainline_mechanism_20261223
READ | pc | T5\cl829_mtr_formal_training_entry
READ | pc | T5\cl1328_keyan10
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt
WRITE | pc | T5\cl_mainline_mtr_first_read_20261223
```

```claims
C01 | sha | T5\cl1341_mtr_first_read_prep\DISPATCH_MTR_FIRST_READ_PREP_20261223.md | 8326dc288b175cd50c537676748637dddf7e7d9ce2b2678bb3fa7e0432c9a3ff
C02 | sha | T5\cl1341_mtr_first_read_prep\OWNER_FIRST_READ_ANSWERS_20261223.txt | bff8a0cd00785fe6d0088fecf2e2f9d7b60d9d0c09a2ca3dda545b0710079173
C03 | ruling | T5\cl1341_mtr_first_read_prep\OWNER_FIRST_READ_ANSWERS_20261223.txt | 12 | contains "MTR 先单独读 06"
C04 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\code\parent41.py | 5 | contains "one seed; needs the three prelabel receipts and the seeds before it"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\code\check_records40.py | 41 | contains "C accepted or not due (gate failed)"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\code\check_records40.py | 686 | contains "gate %s"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\code\check_records40.py | 693 | contains "ACCEPTED"
C08 | ruling | T5\cl1341_mtr_first_read_prep\OWNER_FIRST_READ_ANSWERS_20261223.txt | 13 | contains "stage 只回一次"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\rehearsal\hooks41.py | 97 | contains "apart_mm=far"
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\code\fit29\independent.py | df18666243086be57ede90403b0eafd33d3d13ab18609d461173ca523330e2d9
C11 | line | T5\cl1314_keyan10\SUMMARY_CL1314.md | 11 | contains "空白与打乱的 W4、W2 均为零"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\code\fit29\independent.py | 211 | contains "observed.s_choice"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\code\fit29\independent.py | 216 | contains "np.abs(value-expected)<=eps"
C14 | line | T5\cl_mainline_mechanism_20261223\NOTE_TO_COORDINATOR_DECISION_SCALARS_AND_SPEED_TABLE_20261223.md | 37 | contains "三档"
C15 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\code\parent41.py | 09ced09b239b0a464e6a226449bdee326e7590f641ce08b722982e30e4db5f7e
C16 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\code\parent41.py | 6 | contains "all       prelabel, 20261006"
C17 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\code\seed41.py | 226 | contains "acceptance=rc, judged=judged"
N01 | nocode | 分级说明
N02 | nocode | 统筹用脚本解析 independent.py 的语法树：引入的是 hashlib、math、itertools、numpy；另把它与 cl1328_keyan10\wf\cpu28\wf24\WF21_tree.zip 内的同名文件逐字节比过，相同
N03 | nocode | 推断，没有试过
```
