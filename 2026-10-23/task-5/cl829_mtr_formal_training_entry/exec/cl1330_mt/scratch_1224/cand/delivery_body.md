# MTR WOMD：放行件定稿候选、资格回执、走查与复核（合并交付）

Tier 1 - 若有错，放行件填错格，起跑前被程序拒掉；或漏掉批首读以前该先定的一件；首读批示之前都能改正 {{N 分级与范围说明}}。
Action: none

写于 {{NOW}}，MTR WOMD（241）。答的是 12-24 15:19 转来的五点 {{E records/RULING_20261224_1519.txt | 放行草稿填四格，照说明第一节第 1 条}}。**这份不是放行，首读没有批。** 没有打开标签和标注，没有报账本里的任何读数。

## 一、结论

- **定稿候选出来了。** 四格填好，别的一格没动；剩下四格等负责人的首读批示。文件是 `first_read_final\RELEASE_CANDIDATE_MTR_WOMD_20261224.json` {{S RELEASE_CANDIDATE_MTR_WOMD_20261224.json}}。
- **资格回执在，窗数是 5,858，相符** {{E site241/look_1224/q01_receipt241_run2.txt | windows: '5858' (expected: '5858') -> SAME}}。
- **走查表、证据清单、26 条复核判断**今天 14:55 交过，这里一并列上（第四节）。
- **C 盘 13:24 已删完，全部对上，没有再跑**（第七节）。
- **批首读以前有一件要先定：S_donor 那一列存不存**（第五节第 1 条）。解除科学锁的文件是在我报出这一项以前签的，而且钉住了现在的程序。定了存，这份候选就作废，重出一份。

## 二、定稿候选

|格|填了什么|从哪里来|
|---|---|---|
|科学锁的路径|`/home/thsxw/mtr_womd_first_read_run1/signed/` 下，文件名和签字的那份相同|和登记页、签字件同一个文件夹。文件还没有摆过去，起跑前由我的会话摆 {{E candidate/make_candidate43.txt | field science_lock/path}}|
|科学锁的摘要|`cc4bfe90…` {{S cl_mainline_mtr_first_read_20261224/SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md}}|脚本从签字记录里读出，再和文件实际的摘要比，相同 {{E candidate/make_candidate43.txt | science lock, signed}}|
|容差第一格|1e-7|签字记录、解锁文件、说明三处写的数相同|
|容差第二格|1e-10|同上|

- **摘要没有一个是手抄的**：派发给出说明的摘要，说明给出签字记录的，签字记录给出解锁文件的，一级一级和文件比过 {{E candidate/make_candidate43.txt | signature record ## 1}}。
- 解锁文件钉住的 12 个文件，今天重算都没有变 {{E candidate/make_candidate43.txt | files the lock pins: 12 same bytes today: 12}}。
- 和草稿比，235 个栏目里只有这四个不同 {{E candidate/make_candidate43.txt | fields 235 changed 4}}。另一位核查员自己写脚本逐格比，结果一样。
- 有空格的时候，放行检查拒绝它 {{E candidate/check44.txt | the candidate as it is -> refused: open_field}}；填上造的批示以后就收 {{E candidate/check44.txt | filled by fill_ruling44.py with a made-up ruling -> ACCEPTED}}。
- 这是在本机核的，用的是正式的检查程序。真核到的是 84 份文件的字节：程序、登记页、签字件、解锁文件、造的批示。
- 下面这些在本机只是假设：241 上 52 份文件的摘要 {{E candidate/check44.txt | digest NOT EVALUATED here, only assumed: 52}}；文件夹都在，权限对；主机、用户、解释器；运行目录没有用过；时间在放行期里。正式的 `check` 会在 241 上把这些核一遍，但它不看账本分片、场景文件和标注。

**批示一到怎么填。** 用 `fill_ruling44.py` {{S fill_ruling44.py}} 填最后四格：批示的路径和摘要，放行期从批示那一分钟起算 72 小时。造的批示试了 14 份，该收的 2 份收了，该拒的 12 份拒了 {{E candidate/try_fill44.txt | RESULT ALL AS EXPECTED 15 cases}}；另核了一次，填完只有该填的几栏变了。它看不懂批示批的是什么，所以填之前我把批示全文读一遍。

**批示请这样写**，免得放行期里来回改：存成 UTF-8 的文件，英文文件名，不带空格；写明“MTR WOMD”、候选的摘要、“72 小时”；下批示的时间写成 `2026-12-24 18:30` 这种样子，台北时间。填好的放行件是一个新摘要，我先把它和起止时间报给统筹，再放到 241 上 `check`。

**72 小时要盖住什么。** 免标签那一遍和 06 开标签。06 开过以后，07、08 不受它限制 {{L release41.py | begun = os.path.lexists}}。上次限速，免标签那一遍用了 9.28 小时；这次不限速，没人占盘时约 3 小时，这是推算 {{E DELIVERY_FIRST_READ_FINAL_MTR_20261224.md | 免标签那一遍约 3 小时}}。够用。

## 三、资格回执

- 文件在，是普通文件 {{E site241/look_1224/q01_receipt241_run2.txt | there: yes, regular file}}；窗数 5,858，相符。15:24 看的，看了一次。
- 说明写的是“那一个”，我看的是 06 的。最终交付第 96 行点名的其实是三颗各一份 {{E DELIVERY_FIRST_READ_FINAL_MTR_20261224.md | WF-MAIN-CL1313-06-a01/qualification.json`（07、08 同样）}}；07、08 那两份没有看。
- 只取了窗数一个数，别的字段没有印，没有列那个文件夹，没有开标签。
- 照写回执的程序，先逐窗要求未来三十帧全有效 {{L fit29/native.py | np.array_equal(x['valid'][21:51],np.ones(30,dtype=bool))}}，过了才写这份文件 {{E cl1315_wf_first/adapter.py | result=site.m.r2.qualify(site.m.core,site.u.exceptions,r,masks)}}。所以“有一窗未来三十帧不全”这个风险可以基本放下。这是读代码推出来的：中间有一个函数的原文我没有读到，回执里有效位的摘要也没有比 {{N 推论的范围：exceptions.eligibility 的原文不在我读的文件夹里}}。

## 四、走查、清单、外部复核

|件|内容|
|---|---|
|`WALK_MTR_WOMD_FIRST_READ_20261224.md` {{S WALK_MTR_WOMD_FIRST_READ_20261224.md}}|走查表|
|`EVIDENCE_MTR_WOMD_FIRST_READ_20261224.md` {{S EVIDENCE_MTR_WOMD_FIRST_READ_20261224.md}}|证据清单|
|`DELIVERY_WALK_EVIDENCE_REVIEW_MTR_20261224.md` {{S DELIVERY_WALK_EVIDENCE_REVIEW_MTR_20261224.md}}|26 条逐条判断在它的第三节|

- 26 条里：说中而我们没写的 4 条，说中一半的 11 条，文件里已有的 4 条，代码里不会发生的 7 条。没有一条要求改了程序才能读。复核看的是前一版，没有看过定稿。
- **因为今天的签字和回执，这两份里有几处过时了**（文件本身不改）：

@@CHANGED@@

## 五、要定的

@@RULE@@

## 六、更正

@@SIGNED@@

@@WATCH@@

## 七、C 盘删除

上一条派发已经办完，这次没有再跑：

- 13:18 先看不删，四个数都对上 {{S c_drive/CHECK_REAL_20261224.txt}}。
- 13:19 到 13:24 删一次，退出码 0，154 条都没了，没有留下的 {{E c_drive/DELETE_REAL_20261224.txt | exit 0}}。`well` 是 `true`，“清单外没了的”是空的 {{E c_drive/DELETE_RECEIPT.jsonl | "not_in_the_list_and_gone": []}}。
- 回执 `exec\cl1330_mt\c_drive\DELETE_RECEIPT.jsonl`，摘要 `ac03c5dd94679ebb045b8426b8fc5558a9bf8b3fd7b40d6f37a5e0003c56441e` {{S c_drive/DELETE_RECEIPT.jsonl}}。
- C 盘剩余从 22.9 GB 变成 54.2 GB {{E c_drive/DELETE_REAL_20261224.txt | "free_on_the_drive": 22921728000}}{{E c_drive/DELETE_REAL_20261224.txt | "free_on_the_drive": 54210834432}}。

## 八、另外几句

- **读盘限速取消，记下了。** 正式读取本来就不用那个刹车。我的理解是：NDPNet 同时在读，不算不能起的理由，不再为它先问；我只用 9、10、12、13、14、19、20、23 号核 {{N 对派发第 4 条的理解}}。理解错了请更正。
- **本机的 VPN 断过一次。** 15:22 连 241 超时，442 那条是 14:41 自己断的。只重拨了这一条，一次接通，没有动 WiFi 和 215 {{E net_tools/records/reconnect_20261224_152340_vpn442_only.txt | rasdial NEWSLAB442 exit 0}}。连 241 一共发了两次，第一次没有到服务器。
- 241 上没有写任何东西。登记页、签字件、解锁文件、程序都没有动。
