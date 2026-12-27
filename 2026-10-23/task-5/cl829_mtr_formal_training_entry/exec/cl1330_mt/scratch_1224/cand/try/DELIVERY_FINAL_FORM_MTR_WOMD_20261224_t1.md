# MTR WOMD：放行件定稿候选、资格回执、走查与复核（合并交付）

Tier 1 - 若有错，放行件填错格，起跑前被程序拒掉；或漏掉批首读以前该先定的一件；首读批示之前都能改正 [N01]。
Action: none

写于 2026-12-24 15:40，MTR WOMD（241）。答的是 12-24 15:19 转来的五点 [C01]。**这份不是放行，首读没有批。** 没有打开标签和标注，没有报账本里的任何读数。

## 一、结论

- **定稿候选出来了。** 四格填好，别的一格没动；剩下四格等负责人的首读批示。文件是 `first_read_final\RELEASE_CANDIDATE_MTR_WOMD_20261224.json` [C02]。
- **资格回执在，窗数是 5,858，相符** [C03]。
- **走查表、证据清单、26 条复核判断**今天 14:55 交过，这里一并列上（第四节）。
- **C 盘 13:24 已删完，全部对上，没有再跑**（第七节）。
- **批首读以前有一件要先定：S_donor 那一列存不存**（第五节第 1 条）。解除科学锁的文件签在我查出这一项之前，而且钉住了现在的程序。定了存，这份候选就作废，重出一份。

## 二、定稿候选

|格|填了什么|从哪里来|
|---|---|---|
|科学锁的路径|`/home/thsxw/mtr_womd_first_read_run1/signed/` 下，文件名和签字的那份相同|和登记页、签字件同一个文件夹。文件还没有摆过去，起跑前由我的会话摆|
|科学锁的摘要|`cc4bfe90…` [C04]|脚本从签字记录里读出，再和文件实际的摘要比，相同 [C05]|
|容差第一格|1e-7|签字记录、解锁文件、说明三处写的数相同|
|容差第二格|1e-10|同上|

- **摘要没有一个是手抄的**：派发给出说明的摘要，说明给出签字记录的，签字记录给出解锁文件的，一级一级和文件比过 [C06]。
- 解锁文件钉住的 12 个文件，今天重算都没有变 [C07]。
- 和草稿比，235 个栏目里只有这四个不同 [C08]。另一位核查员自己写脚本逐格比，结果一样。
- 有空格的时候，放行检查拒绝它 [C09]；填上造的批示以后就收 [C10]。
- 这是在本机核的，用的是正式的检查程序。本机核到的是程序、登记页、签字件、解锁文件；241 上的 52 份文件本机核不到，只是假设都在、都对 [C11]。它们在真账本预跑起跑时核过，正式的 `check` 会在 241 上再核一遍。

**批示一到怎么填。** 用 `fill_ruling44.py` [C12] 填最后四格：批示的路径和摘要，放行期从批示那一分钟起算 72 小时。造的批示试了 15 例，该收的收，该拒的拒 [C13]。它看不懂批示批的是什么，所以填之前我把批示全文读一遍。

**批示请这样写**，免得放行期里来回改：存成 UTF-8 的文件，英文文件名，不带空格；写明“MTR WOMD”、候选的文件名或摘要、“72 小时”；下批示的时间写成 `2026-12-24 18:30` 这种样子，台北时间。填好的放行件是一个新摘要，我先把它和起止时间报给统筹，再放到 241 上 `check`。

**72 小时要盖住什么。** 免标签那一遍和 06 开标签。06 开过以后，07、08 不受它限制 release41.py:311 [C14]。上次限速，免标签那一遍用了 9.28 小时；这次不限速，没人占盘时约 3 小时，这是推算 [C15]。够用。

## 三、资格回执

- 文件在，是普通文件 [C16]；窗数 5,858，相符。15:24 看的，看了一次。
- 说明写的是“那一个”，我看的是 06 的。最终交付第 96 行点名的其实是三颗各一份；07、08 那两份没有看。
- 只取了窗数一个数，别的字段没有印，没有列那个文件夹，没有开标签。
- 照写回执的程序，走到写它的那一步，5,858 窗的真值已经都读出来，三十帧的有效位也过了筛 [C17]。所以“有一窗未来三十帧不全”这个风险可以基本放下 [N02]。

## 四、走查、清单、外部复核

|件|内容|
|---|---|
|`WALK_MTR_WOMD_FIRST_READ_20261224.md` [C18]|走查表|
|`EVIDENCE_MTR_WOMD_FIRST_READ_20261224.md` [C19]|证据清单|
|`DELIVERY_WALK_EVIDENCE_REVIEW_MTR_20261224.md` [C20]|26 条逐条判断在它的第三节|

- 26 条里：说中而我们没写的 4 条，说中一半的 11 条，文件里已有的 4 条，代码里不会发生的 7 条。没有一条要求改了程序才能读。复核看的是前一版，没有看过定稿。
- **因为今天的签字和回执，这两份里有几处过时了**（文件本身不改）：

|在哪里|原来写的|现在|
|---|---|---|
|走查表第 5 步；第六节；第八节第 1 条|草稿空着八格，容差没签，解锁文件还没有|容差和科学锁已填，空着四格，都等首读批示|
|走查表第二节第 5 条|Wayformer 的资格回执不在本机，要一句话才能看|看过了，在，窗数相符|
|走查表第八节第 2 条|四件要一句话才能查|Wayformer 那一件办了窗数，其余三件仍要一句话|
|证据清单丙13|回执不在本机，剔除的个数和理由要从那里抄|回执在 241。照写它的程序，里面只有个数，没有剔除的理由 [C21]，理由要另找出处|
|上一份交付第四节第 1 条|S_donor 那一列“我建议存”，代价没写全|代价补在第五节第 1 条|
|上一份交付第四节第 2 条|可以“另写一个从已封存的 F 接着算的程序”|这句不该那样写。F 日志里没有真值坐标，要先从损失反推，等于第二次使用标签，要另批 [C22]|

## 五、要定的

**首读批示以前：**

1. **S_donor 那一列存不存。** 登记页 C3 要给 S_donor 算一个界，用到供体场景选中的那个替换 [C23]。现在的程序算出了它却不存 staged_r11.py:195 [C24]，读完补不回来。
   - **存（我的建议，和 14:55 一样）：** 三处程序各改一行；重跑本机测试和 241 的 60 窗；241 上另放一份新的程序文件夹；重出草稿和候选。**比 14:55 多出一样代价：** 解锁文件钉住了 `staged_r11.py`、程序清单和草稿，所以要出一份更正件请负责人再签 [C25]。真账本那一遍不用多跑：正式读取本来就要在开标签以前自己跑一遍 seed41.py:143 [C26]。第六节对看守说明的更正可以并进同一份更正件，一次签完。
   - **不存：** 今天这份候选照用。把“选中的那个替换”换成“供体场景所有合法替换里位移最大的那个”，仍然是真的上界，只是更松，松多少没有量过。它和登记页字面不同，要在首读以前写明。
   - 建议存的理由：这是签过的登记页要的量，补得上，又没有重来的机会。它只是一个描述臂的界，所以不存也说得过去，由负责人定。
2. **准不准我看写场景文件的转换程序。** 它在本机，叫 `convert_shards_cl250.py`，不在我的阅读范围里，不碰标签。它能定走查表里最险的一条：场景文件里若有 241 上载入不了的类，三颗都会花掉。DenseTNT 首读读通过同一批文件，所以可能性很小，看一眼就能定。**我建议准。** 若要再上 241 核，我另请。

**批示里请带的：**

3. **第二套重算反复对不上时怎么办。** 这时标签已经读全，主结果还没封存；再回 `stage`，多半是同样的结果。我建议写明：谁都不回 `end`，进程留着，等负责人看过再定 seed41.py:266 [C27]。
4. **四句话：** 用的是哪个坐标系；24 日的真账本预跑加造数整链，算不算登记要的“从头到尾干跑一次”；正控用哪一份结果；放行条件 1、2 的“父进程”指这一颗自己的进程，负责人用 `accept` 放行的缺项算已经处理。
5. **三样读完就拿不到，请确认不要：** minFDE@6；“进出六个”的细分，只有个数；C 一侧靠标注的 38 行描述。我建议都不要。登记页列“C 一侧不算”的那一段漏写了这 38 行。

**请统筹定的：**

6. **转一份名单：** 走查表第五节列了 241 上 12 个文件夹，三颗合并做完以前，别的会话不能挪、不能清。
7. **要不要补跑两样造的数：** 定稿程序全规模落盘并验收一颗，约 1 小时 7 分，是推算；三颗里只过一颗的合并。我建议跑，等批示的时候就能跑；第 1 条定了存，就用新程序跑。

## 六、更正

### 甲、签过的和统筹写的几份，和代码对不上的地方

对的是解锁文件，和主线总表那份走查、证据清单。**没有一处影响已经填的四格。**

|在哪里|写的|实际|
|---|---|---|
|主线证据清单最后一节|没有填成“由本次运行留下”的：“没有”|有一样登记页要用而不留的，就是上面的 S_donor 那一列。我的证据清单甲1 到甲10 列全了|
|主线走查第 9 步；解锁文件“06 先单独读”那一句|06 不过就不起 07、08，只靠看守说明|06 交接了而检查没过，才靠看守说明。**06 若花掉而没有交接，程序自己不起 07、08，这份放行件下两颗都读不了**，要另行裁定 seed41.py:145 [C28]|
|解锁文件第四节末段|改程序的代价是“约九小时的预跑要重做”|这不是多出来的代价，正式读取本来就要跑那一遍。多出来的是测试、换草稿、更正件再签|
|解锁文件第四节第 3 条；主线走查第 7、8 步；我的最终交付第 49 行|两套拟合比较时“F 还没有封存”|F 日志已经封存 staged_r11.py:424 [C29]，没封存的是主结果 `F_product`。结论不变：没有程序能从 F 日志接着算，那一颗多半就丢了|
|解锁文件第五节第 1 条|摘要不对、连读十次读不出、有一窗对不上，才花掉|还有一种：整颗合用 60 次重试 labels41.py:188 [C30]，用完以后再有一次读不出，也花掉|
|主线走查第 6 步|标注文件只写了摘要被拒|格式读不通也会停，那时再回 `stage` 是同样的结果|
|主线走查第 10 步|合并验收不过，“可以重做”|只有原因是盘或内存时，重做才有用|

另有 8 处只关记录或用词，列在 `scratch_1224\cand\found\signed.txt` [C31]，不影响要定的事。

### 乙、看守说明第二版的更正

看守说明 [C32] 也钉在解锁文件里，所以不换版，先列在这里。**前五条照原文做，可能丢一颗，或者报错情况。** 请统筹认下，读取时以这里为准；第五节第 1 条定了存，就一起出新版。

|行|错在哪|改成|
|---|---|---|
|114、138、141|没说什么时候不该回 `end`|**`F_product` 没封存，而 `HOLD` 给了 `stage` 或 `finish` 时，谁都不回 `end`。** 一回，进程就退出，标签只在它的内存里，这一颗就花掉 seed41.py:266 [C33]。我的会话只报断在哪里、能不能修，进程留着，等负责人定|
|34、192|文件夹只列了三个；说“每次起跑都要重核”|一共 12 个，见走查表第五节。每次起跑只核清单，**不核账本分片**，分片被清掉要到标签打开以后才停 release41.py:179 [C34]。所以起 06 以前、给 `P all` 以前，各看一次分片的个数和总大小|
|110、122|“立即回”；没说几处合用一次|标注文件、读账本、拟合，停下来都叫 `stage_failed`，**合起来我的会话只能回一次 `stage`**，第二次脚本就拒 answer41.py:55 [C35]。所以先看 `fault`，原因去掉了再回：读不出、内存不够，等好了再回；账本分片摘要不对，先放回原样的分片再回；标注文件摘要不对，放回原文件，由负责人回；格式读不通、两套拟合对不上，不回，先报|
|111、123|没叫人看 `unrecorded`；说回两次还缺就先报|`unrecorded` 记着每次没写成的原因。盘的错或内存不够，回 `finish` 有用，**而且要回满两次：第一次写原来那块盘，第二次才写备用盘** seed41.py:287 [C36]。`ValueError` 一类，再回也没有用，先报|
|190|`CHECK` 说没有 `F_decision`，“等三颗都读完再找”|没有就是没写成，读完也找不回来。能补的机会只有停在 `records_open` 的时候：看最后一份 `STATE_` 的 `handed.receipts` 里有没有它；没有，原因又是盘或内存，就回 `finish`，程序会跟着再试 staged_r11.py:314 [C37]|
|125|重算的 F“和先前封存的不同”|不一定真的不同：封存的那份当时读不出，也写成这样 seed41.py:403 [C38]。报之前先比 `STORE_` 文件里两次封存的摘要，相同就是当时读错|
|53、55|退出码 0 是“没有要报的事”|0 只说明脚本没看到，不说明程序在走。主盘写不进而空间看着够时，`HOLD` 写不出来，脚本照样给 0。已封存的名单里 `F_product` 后面带 3 或更大的号，或者进程在而很久没有新封存的，马上报|
|79|多印两行；摘要不对“当场拒绝”|场景文件全部读完才有第二行。标注文件没读成时，第一行也写“没有读完”，**标签读全没有，看 `HOLD` 给不给 `stage`**。场景文件摘要不对，那一窗不再试，其余各窗看完才拒绝 labels41.py:258 [C39]|
|103|合并的 `rc` 是 1，“不是新故障”|只有负责人放行过缺项时才是这样。三颗都没有放行过，就是新故障，主表可能没有写出来，马上报|
|37|只说看 `/home` 那块盘|`/mnt/evo` 也要看：标签文件和解释器在上面，开标签以后先读它|
|142|“重算 C”要把 F 和 C 再读一次|回 `stage` 是整段从头算：F 读两遍，C 和两本 O 各一遍，合起来约 170 GB。数没有错，说法错了|
|181、182、186|记录少几样|开始那一行加记换页开没开、负载、空间、内存；花掉或停了的那一颗也写一行；`ACCESS` 和 `HANDED` 的摘要没有程序印，进程结束以后自己算|

## 七、C 盘删除

上一条派发已经办完，这次没有再跑：

- 13:18 先看不删，四个数都对上 [C40]。
- 13:19 到 13:24 删一次，退出码 0，154 条都没了，没有留下的 [C41]。`well` 是 `true`，“清单外没了的”是空的 [C42]。
- 回执 `exec\cl1330_mt\c_drive\DELETE_RECEIPT.jsonl`，摘要 `ac03c5dd94679ebb045b8426b8fc5558a9bf8b3fd7b40d6f37a5e0003c56441e` [C43]。
- C 盘剩余从 22.9 GB 变成 54.2 GB [C44][C45]。

## 八、另外几句

- **读盘限速取消，记下了。** 正式读取本来就不用那个刹车。我的理解是：NDPNet 同时在读，不算不能起的理由，不再为它先问；我只用 9、10、12、13、14、19、20、23 号核 [N03]。理解错了请更正。
- **本机的 VPN 断过一次。** 15:22 连 241 超时，442 那条是 14:41 自己断的。只重拨了这一条，一次接通，没有动 WiFi 和 215 [C46]。连 241 一共发了两次，第一次没有到服务器。
- 241 上没有写任何东西。登记页、签字件、解锁文件、程序都没有动。

```claims
C01 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\RULING_20261224_1519.txt | 7 | contains "放行草稿填四格，照说明第一节第 1 条"
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\RELEASE_CANDIDATE_MTR_WOMD_20261224.json | e48c8e657875786fce57af34934bfaa6a355b3fb7a4cee74a825c8c1a4c3fc7f
C03 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\site241\look_1224\q01_receipt241_run2.txt | 5 | contains "windows: '5858' (expected: '5858') -> SAME"
C04 | sha | T5\cl_mainline_mtr_first_read_20261224\SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md | cc4bfe90daa3f26d1d4c3de72cfb3f1a9ef857b61fbb12710b215a8c89bfc3c9
C05 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\candidate\make_candidate43.txt | 3 | contains "science lock, signed"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\candidate\make_candidate43.txt | 2 | contains "signature record"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\candidate\make_candidate43.txt | 4 | contains "files the lock pins: 12 same bytes today: 12"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\candidate\make_candidate43.txt | 12 | contains "fields 235 changed 4"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\candidate\check44.txt | 148 | contains "the candidate as it is -> refused: open_field"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\candidate\check44.txt | 5 | contains "filled by fill_ruling44.py with a made-up ruling -> ACCEPTED"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\candidate\check44.txt | 12 | contains "digest NOT EVALUATED here, only assumed: 52"
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\fill_ruling44.py | 7ce8983b3475933154d64c40bc0858bba92dd32d3ff97ff5b4c87b1165c4c8a8
C13 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\candidate\try_fill44.txt | 23 | contains "RESULT ALL AS EXPECTED 15 cases"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\release41.py | 311 | contains "begun = os.path.lexists"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FIRST_READ_FINAL_MTR_20261224.md | 63 | contains "免标签那一遍约 3 小时"
C16 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\site241\look_1224\q01_receipt241_run2.txt | 4 | contains "there: yes, regular file"
C17 | line | T5\cl1315_wf_first\adapter.py | 168 | contains "need(len(ys)==5858 and list(ys)==list(r.ids))"
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\WALK_MTR_WOMD_FIRST_READ_20261224.md | d33483a42536b7a0806bcb1d50ebf8b83d4d37c11684caafa4a1e44493c06fbe
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\EVIDENCE_MTR_WOMD_FIRST_READ_20261224.md | 6d67f22c928db5a511a699a05370a5ab4c13dfa715d8751ab76b895de89e3ee5
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_WALK_EVIDENCE_REVIEW_MTR_20261224.md | d4cfc16d5fb49a6dea0786e71c191a829e4df9d6c8fbdf9ef7ccdbdd1445537f
C21 | line | T5\cl1315_wf_first\adapter.py | 172 | contains "counts=(len(masks),9,len(ys))"
C22 | line | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 150 | contains "that would be a second use of the labels"
C23 | line | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 166 | contains "the donor scene's chosen replacement"
C24 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 195 | contains "S_choice=z.fit.s_choice)"
C25 | line | T5\cl_mainline_mtr_first_read_20261224\SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md | 83 | contains "签后本件不改；要改，另出更正件再签"
C26 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 143 | contains "p['release'] == rel.sha and p['seed'] == s"
C27 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 266 | contains "('stage', 'end') if self.truth.scanned is not None else ('end',)"
C28 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 145 | contains "'order_of_seeds'"
C29 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 424 | contains "receipts['F']=jf.close(binding.counts)"
C30 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 188 | contains "self.wrong, self.pauses = {}, 60"
C31 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\scratch_1224\cand\found\signed.txt | 555d035a8a2145c97984ff91d2ec6f73643e1a8d26aa75fe4bbfd04d47684982
C32 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\WATCH_MTR_WOMD_FIRST_READ_20261224_r2.md | 64a58789ad535e5573aa91eb15a6c00dd688739442e7c8fea6df9a33d99a3f94
C33 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 266 | contains "x = self.wait('stage_failed'"
C34 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\release41.py | 179 | contains "files.folders.append(root)"
C35 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\watch\answer41.py | 55 | contains "second_time_at_the_same_place_ask_the_owner"
C36 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 287 | contains "self.finish(out, spare=bool(self.r.spare) and tries % 2 == 1)"
C37 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 314 | contains "if kept(out.receipts,'F_decision') is None"
C38 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 403 | contains "return [a for a in one if a in two and (one[a] is None or one[a] != two[a])]"
C39 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 258 | contains "self.wrong[at] = self.wrong.get(at, 0) + 1"
C40 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\c_drive\CHECK_REAL_20261224.txt | 7d61214af4b3bf60f3953b3ea4ab59ae6fc69884d35ace253ff3ca8ceae078f1
C41 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\c_drive\DELETE_REAL_20261224.txt | 160 | contains "exit 0"
C42 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\c_drive\DELETE_RECEIPT.jsonl | 310 | contains ""not_in_the_list_and_gone": []"
C43 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\c_drive\DELETE_RECEIPT.jsonl | ac03c5dd94679ebb045b8426b8fc5558a9bf8b3fd7b40d6f37a5e0003c56441e
C44 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\c_drive\DELETE_REAL_20261224.txt | 3 | contains ""free_on_the_drive": 22921728000"
C45 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\c_drive\DELETE_REAL_20261224.txt | 158 | contains ""free_on_the_drive": 54210834432"
C46 | line | T5\net_tools\records\reconnect_20261224_152340_vpn442_only.txt | 2 | contains "rasdial NEWSLAB442 exit 0"
N01 | nocode | 分级与范围说明
N02 | nocode | 照写回执的程序推出来的，回执里有效位的摘要没有看，也没有比
N03 | nocode | 对派发第 4 条的理解
```
