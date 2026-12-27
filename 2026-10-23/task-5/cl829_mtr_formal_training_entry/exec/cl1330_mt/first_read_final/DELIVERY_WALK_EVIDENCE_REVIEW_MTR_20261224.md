# MTR WOMD：走查表、证据清单、外部复核、C 盘删除（合并交付）

Tier 1 - 若有错，会让人误判哪一步最险，或漏掉读完就补不回的一项；首读批准之前都能改正 [N01]。
Action: none

写于 2026-12-24 14:54，MTR WOMD（241）。答的是统筹 12-24 13:17 的五点 [C01]。**这份不是放行，首读没有批。** 没有连服务器，没有打开标签和标注，没有报账本里的任何读数。

## 一、结论

- **两份文件都写完、过闸了。** 走查表 `WALK_MTR_WOMD_FIRST_READ_20261224.md` [C02]，证据清单 `EVIDENCE_MTR_WOMD_FIRST_READ_20261224.md` [C03]，都在 `first_read_final` 里。
- **外部复核发了一次，回了 26 条，逐条对代码判完。** 没有一条要求改程序才能读。真说中而我们没写的有 4 条，其中一条要批示里加一句话（第四节第 6 条）。
- **有一项登记要的数，现在的程序不会留下**：S_donor 选中了供体场景的哪一个替换 staged_r11.py:195 [C04]。读完就补不回来。要不要为它改程序，请先定（第四节第 1 条）。这是我自己写证据清单时发现的，外部复核也点了出来。
- **C 盘已删，一次做完，全部对上**（第五节）。

## 二、标签打开之后才会执行、又没跑过的步骤

走查表第二节单独列了 27 条。最要紧的四条：

1. **真的场景文件里可能还有第二个 MetaDrive 的类。** 若有，而 241 上的 Python 取不到它，5,858 窗会一起被拒，06 就没了，07、08 读同一批文件也一样。DenseTNT 首读在 241 上把同一批文件读到了底，所以可能性很小；但只要看一眼写这些文件的转换程序就能定。**建议首读前一定查。**
2. **另写的那一套重算，对着真值比。** 对不上时，重来也是同样的结果，这一颗就没了。真账本预跑里走通过，但真值是造的。
3. **读标签那一段的盘。** 同一个文件约半分钟读不出，或者许多文件各自偶然读错、把整颗合用的 60 次重试用完，都会丢这一颗。起跑前要看盘闲不闲。
4. **F 封存到主结果封存之间。** 盘闲时估计约 36 分钟，这是推算；这一段进程死掉，这一颗就没了。

## 三、外部复核 26 条，逐条判断

发给 `gpt-6.3-astra`，12-24 14:05 发出，14:22 收到，只发了一次 [C05]。原文在 `external_review\run2\ANSWER.md` [C06]。发出去的是走查表和证据清单的前一版，连同放行草稿，去掉了地址、用户名和服务器路径 [C07]。那以后两份文件又改过：先照三位核查员，再照这 26 条，最后另三位核查员把改过的句子又核一遍，还改了 20 处。所以**它没有看过定稿**。

判法：四位核查员各拿一批，从代码走到结论，能用造的数试的就试；要紧的几条我自己又对了一遍 [N02]。

**说中了，而我们没写，已写进两份文件（4 条）**

|号|它说的|判断|
|---|---|---|
|2|许多文件各自偶然读错，把 60 次重试用完|对。用完以后再错一次就拒 labels41.py:208 [C08]。造的文件上重现过。写进第 23 步和二-7|
|3|MetaDrive 顶层载得入，不等于取得到里面的类|对。我们原来写“载得入就没有这个风险”，是错的，已改（二-2）|
|15|投影、偏差、12a 的数写错而形状对，验收照收|对，造的记录上试出来了。主结果不受影响。抽几组数手算过，和记录一致，没有发现写错的数 [C09]|
|18|放行条件 1、2 的字面和程序不一样|对。条件写“父进程”，做事的是这一颗自己的进程；负责人放行缺项时，字面上不满足条件 1。不是程序错，要批示里说一句|

**说中一半（11 条）**

|号|它说的|对的一半，和不对的一半|
|---|---|---|
|4|写进度、补访问记录失败会丢一颗|不会丢，都被接住。盘满而进程随后没了，又要过几次就只能写“至少”|
|6|恒速预测参与可用性检查时会判错|不会报错。上下限确实没有人重算，但读完能不用标签重算，已写进乙1|
|7|12a 遇到空格子会出错|不会，几种空法都造过，都写成空值，照常封存 [C10]。比值没有第二套算法，这一半对|
|8|内存上限看的是峰值，降不下来|看的是当时占用 cl298_core.py:54 [C11]，会降。真标签源和上限没有在全规模一起跑过，这一半对|
|14|标注的两个计数会永久丢失|进程早死时这一颗会写“不知道”，但三颗的这两个数相同，能从另一颗抄|
|16|C 可能没有照 F 的选择|照了，造错会被拒。“没有印例外”能不能当作零，要先看过没过检查、F 收没收，已写清（丁3）|
|17|父进程先死，访问日志缺证据|大多在别的文件里有。它提醒了我：花掉而没有交接的那一颗，也必须写进日志，已改（丙2）|
|20|06 或 07 没过检查，会被当成出错|不会。只有 06 没过的整链没单独跑过，这一半对|
|21|合并验收的几个退出码会被误报|不会。哪几个算走完，原来没写，已补（第 51 步）|
|24|07、08 的例外在后半段会被拒|不会。披露要从最后一份合并回执取，已改（乙19）|
|25|导出时才发现原料在别处|对的是：有两句话的数不在八份成品里，已写明从哪里取（丁1）|

**说得对，但现在的文件已经写了（4 条）：** 12，供体选中的替换没有留下；13，单缺 `F_decision` 时没有机会补 staged_r11.py:225 [C12]；22，三颗窗单不同的那一支没跑过；26，1,550 秒不是上限，它看的那一版写错了，已改。

**代码里不会发生（7 条）**

|号|它担心的|为什么不会|
|---|---|---|
|1|真误差让第 30 步的核对不过|两种平均用同一组 100 个数，只差舍入，和真误差多大无关 statistics_core.py:7 [C13]。造的真值从零到 100 公里都试过|
|5|回 `stage` 会重读场景或重复计数|场景不会再开，标注每次从空的计数重来 labels41.py:291 [C14]|
|9|主盘写不进时到不了备用盘|到得了，造的数试过 [C15]|
|10|断电后访问标记消失|文件和文件夹都刷到盘上以后才开标签 store41.py:123 [C16]|
|11|没有标注和编号对不上混成一种|从头到尾分开记 labels41.py:301 [C17]|
|19|两套记录并存时选不定|收尾自己选定一套，九种情形都试过 [C18]|
|23|数组存放次序不同，逐字节比不过|抽样矩阵在同一个函数里生成，两处都用它 common41.py:108 [C19]|

核查时另外看到四处小毛病，都碰不到或只影响记录，**我建议都不为它们改程序** [N03]。

## 四、要裁定的

1. **S_donor 那一列要不要存（证据清单甲1）。** 登记页 C3 要算的那个界用得着它 SHAPES42.txt:755 [C20]。**我建议存**：程序改三处，每处一行；重跑本机的测试和 241 的 60 窗；出草稿的脚本跟着改；放行件里写明真账本预跑用的是上一版程序。不存，就改用一个更松的界，并写明和登记页字面不同。
2. **重算反复对不上时怎么办（走查表二-9）。** 标签已读全、主结果还没封存，这时按现在的程序，这一颗就没了 seed41.py:266 [C21]。请先定：是停下来等您看，还是另写一个从已封存的 F 接着算的程序。**我建议先定“谁都不回 `end`，进程留着，等您看过再说”**，不为它写新程序。
3. **论文要不要印 minFDE@6；“进出六个”只要个数，行不行；C 一侧靠标注的 38 行描述要不要。** 这三样读完都拿不到。我建议都不要。
4. **批示里带三句**（证据清单丙3、丙5、丙6）：确认用的是哪个坐标系，投影附加登记要放行记录写明；24 日的真账本预跑加造数整链，算不算登记要的“从头到尾干跑一次”；正控用哪一份结果。
5. **给我一句许可，去看四件不碰标签内容的东西**：写场景文件的转换程序（本机）；241 上取不取得到它写进去的类，连同主机的三处设置；Wayformer 首读留下的三个数；标签文件的大小和修改时间。第一件最要紧。
6. **批示里再加一句**：放行条件 1、2 的“父进程”，指这一颗自己的进程；负责人用 `accept` 放行的缺项，算已经处理，可以交接。
7. **请统筹转一份名单**：走查表第五节列了 241 上 12 个文件夹，合并做完以前都不能挪、不能清。要紧的是账本分片：清单还在而分片没了，起跑时发现不了，标签打开以后才停 release41.py:20 [C22]。
8. **要不要补跑两样造的数**：定稿程序全规模落盘、验收一颗，约 1 小时 7 分；三颗里只过一颗的合并。我建议跟第 1 条的重跑一起做。

容差两格仍空着，等主线总表。

## 五、C 盘删除

- **先看不删：** 四个数都对上，entries 154、files 365840、links 103、bytes 30676643344 [C23]。
- **删一次，退出码 0**，154 条都没了，没有留下的 [C24]。
- **回执：** `exec\cl1330_mt\c_drive\DELETE_RECEIPT.jsonl`，摘要 `ac03c5dd94679ebb045b8426b8fc5558a9bf8b3fd7b40d6f37a5e0003c56441e` [C25]。
- **`well` 是 `true`；“清单外没了的”是空的** [C26]。
- **C 盘剩余：** 删前 22.9 GB，删后 54.2 GB（22,921,728,000 和 54,210,834,432 字节） [C27][C28]。
- 这个脚本不会再运行。

## 六、另外几句

- 已交的看守说明里有三句要改：第 79、142、190 行。等第四节第 1 条定了，和程序一起出新版。
- 写走查表时，照 NDPNet 走查表绑的位置，逐个打开过 `cl1329_keyan11` 里的四个文件，看 DenseTNT 首读走过哪一步，没有记下任何读数 [N04]。
- 登记页、签字件、科学锁都没有动。

```claims
C01 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\RULING_20261224_1317.txt | 6 | contains "补两份文件，格式照 NDPNet 的 WALK、EVIDENCE"
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\WALK_MTR_WOMD_FIRST_READ_20261224.md | d33483a42536b7a0806bcb1d50ebf8b83d4d37c11684caafa4a1e44493c06fbe
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\EVIDENCE_MTR_WOMD_FIRST_READ_20261224.md | 6d67f22c928db5a511a699a05370a5ab4c13dfa715d8751ab76b895de89e3ee5
C04 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 195 | contains "S_choice=z.fit.s_choice)"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\external_review\run2\RECEIPT.json | 6 | contains ""status": "completed""
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\external_review\run2\ANSWER.md | ea6768b8935d0e6e0b4d43809420d05174773ddc2212ed6341728eabf82d56bf
C07 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\external_review\run2\SCAN.txt | 16 | contains "RESULT CLEAN"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 208 | contains "self.pauses -= 1"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\scratch_1224\walk\judge\out\toy15c.txt | 5 | contains "raw IDs by hand"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\scratch_1224\walk\judge\out\toy07.txt | 3 | contains "all six empty"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\fit29\cl298_core.py | 54 | contains "if line.startswith('VmRSS:'):"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 225 | contains "def unfinished(out):"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\fit29\statistics_core.py | 7 | contains "C155.SEED_HEAD=(20261114,155)"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 291 | contains "a, keep, found, out = self.entry["
C15 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\scratch_1224\walk\judge\records\toy09_run01.txt | 1 | contains "== a, b: every write to the main disk refused"
C16 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\store41.py | 123 | contains "sync(p.parent)"
C17 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 301 | contains "good, bad = found.setdefault(m.scenario_id, (set(), set()))"
C18 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\scratch_1224\walk\judge\records\toy19_run01.txt | 3 | contains "second_whole_same_F_no_STATE_at_all"
C19 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\common41.py | 108 | contains "def registered("
C20 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\SHAPES42.txt | 755 | contains "F_statistics	arrays	list of 15"
C21 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 266 | contains "('stage', 'end') if self.truth.scanned is not None else ('end',)"
C22 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\release41.py | 20 | contains "tables behind the digests (ledger41 checks them) and whether every shard is there;"
C23 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\c_drive\CHECK_REAL_20261224.txt | 7d61214af4b3bf60f3953b3ea4ab59ae6fc69884d35ace253ff3ca8ceae078f1
C24 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\c_drive\DELETE_REAL_20261224.txt | 160 | contains "exit 0"
C25 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\c_drive\DELETE_RECEIPT.jsonl | ac03c5dd94679ebb045b8426b8fc5558a9bf8b3fd7b40d6f37a5e0003c56441e
C26 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\c_drive\DELETE_RECEIPT.jsonl | 310 | contains ""not_in_the_list_and_gone": []"
C27 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\c_drive\DELETE_REAL_20261224.txt | 3 | contains ""free_on_the_drive": 22921728000"
C28 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\c_drive\DELETE_REAL_20261224.txt | 158 | contains ""free_on_the_drive": 54210834432"
N01 | nocode | 分级与范围说明
N02 | nocode | 判断的做法
N03 | nocode | 四处小毛病：标注读完那一瞬间内存不够；拟合断掉时约 1.5 GB 留到下一套；单缺 F_decision 不单独补；标注两个计数要到第一份 STATE 才写下
N04 | nocode | 打开的四个文件：provider24.py、t1_site.py、main.py 的 176 到 212 行、REPORT_TOTAL_KEYAN11_20261222_r6.md 的几行
```
