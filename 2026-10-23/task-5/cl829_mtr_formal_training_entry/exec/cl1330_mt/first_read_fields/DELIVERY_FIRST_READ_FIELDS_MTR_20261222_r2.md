# MTR WOMD 首读落盘补充：交付（改动、自造数据结果、登记项对照表）

Tier 1 - 若有错，首读会漏掉登记过的表；首读之前都能改正 [N01]。
Action: none

写于 2026-12-22 21:45，MTR WOMD（241）。答复补充件 [C45] 的乙节和丙节。只在本机用自造数据做，没有连服务器，没有接触标签。不申请首读 [N01]。

## 一、结果

- 三颗的整张统计表现在会写进私有汇总，丙节 19 个字段齐全。自造数据下，主表、补充表、C 状态与原程序逐字节相同，统计表与原程序留在内存里的那份相同 [C10][C11]。
- 正式首读用 `staged` 这一条，即本件的 `staged_r3.py`，最后一步接 `mtr_sink31.py`。`three_r3.collect` 不作入口。
- 对照表查出四处以后无法从已存数据补算的内容。投影与符号、第 12b 项已按补充件二 [C53] 在补，另件交。剩下两处要取舍，见第三节，其中噪声一处还关系到主账首读能不能先开始。

## 二、为什么用 staged

- 附录 W 规定每颗种子一个进程、一次读取，F 先收、C 后收，各有回执 [C02]。`collect` 在一个进程里连做三颗，而且不存逐动作损失。
- 登记规定跨种子的量只能用各颗进程写出的东西 [C01]。跨种子迁移、偏秩相关都要用逐动作损失，只有 `staged` 存。
- 我没有找到哪份放行文件点名过用哪一套，两套都还是候选 [C03]。上面是本端的答复，请写进首读放行件。

原 `staged.py` 自己也有一处同类缺口。每颗算完的结果只在内存里交给合并那一步 [C54]，进程一退出就没了。这次一并补上。

## 三、请统筹报负责人取舍

这两处都要在首读之前定。

|项|现状|建议|
|---|---|---|
|第 9、10 项，噪声对照|登记不许为它另开读取 [C48]，并要求噪声的闸全部通过、预测全部封存之后，才读任何一颗的真值 [C32][C36]。首读程序没有这部分。我查过的记录里没有 MTR WOMD 的噪声预测 [N02]|照 DenseTNT、NDPNet 的办法分次读，先主账、后噪声 [C34]。这同时改动两条登记：每颗只读一次，噪声闸在先。主线写明那套改序不能直接搬给 MTR [C35]，所以要单独裁定并披露。**裁定下来之前，主账首读也不能开始。** 若坚持同一次读，就要先做完噪声预测：登记的工作量估计每颗 36,420,498 个输入 [C33]，主账只有 3,150,786 个 [C46]|
|C 侧敏感性里的描述臂和安慰剂|C 日志对每个动作都存四种损失，策略一侧只存五种固定选择的损失 [C31]。C、CG、N1–N5、S_donor、M1、M2 和第 12a 项在 C 上没有算。附录 W 引入的范围包含策略分项 [C42]，第 12a 项算不算在内，登记没有写明|不补，结果里写明缺这一部分。要补就得改打分程序|

还有一处请明示：补充件二写了投影不算 C，没有写第 12b 项算不算。C 对 F 的比较范围包含描述性读数 [C42]，所以我建议第 12b 项两侧都算，程序相同，不需要新的前向。没有答复之前，我只接 F 一侧。

另有三样会落盘，而登记的可写清单 [C01] 没有点名，请一并确认：

- 每个窗里 S 选了哪个动作。原 C 日志本来就写，NDPNet 也存 [C52]。建议允许。
- 各折所选的参数和门槛。读完就补不回，只是汇总标量。建议允许。
- F、C 日志里每个动作的终点误差（FDE）。这是科研（10）原来定的格式，我没有动。登记只点名 ADE。建议放行件里写明允许并只留在私有区；不允许的话，我把这一列去掉。

## 四、改了什么

|文件|作用|
|---|---|
|`fields31.py` [C04]|把统计表原样转成可存的格式。窗数不超过 4 的格只留窗数，规则与 NDPNet 相同 [C44]。非有限值写成文字，不会使写盘中断|
|`mtr_sink31.py` [C06]|在原写盘程序上加一个成员 `MTR_F_STATISTICS_PRIVATE.json`，排在主表、补充表、C 状态之后，退出记录之前。任何退出状态都写。写失败只记进退出记录|
|`staged_r3.py` [C05]|每颗进程多写三份记录：`F_product`（合并所需）、`F_statistics`（整张统计表和各臂逐窗收益）、`C_product`。另加从这些记录恢复一颗的函数，C 的真实状态一并带过去|
|`check_statistics31.py` [C07]|验收：三颗、整张表的 79 个名字、19 个字段各六个量，缺一即不过|

两份原程序没有动，新版由原件逐处替换生成，差异见 `DIFF_staged_r3.diff` 和 `DIFF_mtr_sink31.diff`。统计代码、随机流、分母、重抽样的 31 个文件摘要与原交付一致 [C14]。

**有一份记录和别的不同。** `F_product` 写不成，合并那一步就出不了任何一颗的主表。所以第一次写失败时，程序会换个名字再写一次。两次都失败时，那一颗的进程不能退出，要换一个新的私有目录，仍用 `F_product` 这个名字补写。`staged_r3.py` 第 9、10 行的注释说成在原目录补写，是错的，下一版改正，代码不受影响。放行件里请写明这一条。

## 五、自造数据的结果

验收计划的摘要记在第一次运行之前 [C08][C09]。每颗一个进程，合并是另一个进程，只打开封存的记录。

|要成立的|结果|
|---|---|
|三颗的表都在，19 个字段都有值|成立 [C10]。拿掉一颗、一个字段、一个量、区间一端，放入非有限值，或把一颗的表放到另一颗名下，验收都不过 [C12]|
|写表失败不影响主表和补充表，不要求再读|成立。在写盘程序和单颗进程里分别人为报错，主表和补充表字节不变，每条数据流只读一遍 [C12]|
|窗数不超过 4 的格只留窗数|成立。让一颗只有 4 个窗满足 32 名候选，14 个对齐字段只剩窗数，数值不在任何文件文字里 [C11]|
|没过可用性门的那一颗也存|成立。一颗不过时三张表都在，三颗都不过时也照样写 [C11][C12]|
|另加三条：非有限值不中断写盘；从封存记录恢复后与原程序同字节，C 中途失败时也一样，改动一个字节即拒收；统计代码未变|成立 [C10][C12][C14]|

`collect` 的返回结果也经新写盘程序走过一遍，主表、补充表和统计表相同。它不算 C 对 F 的配对区间，验收因此点名缺这一项 [C13]。

一个没有参与编写的会话核了两轮。第一轮查出：C 中途失败时，合并那一步会把状态写成“未运行”；验收程序也有漏洞。都改在第二版里，第一版留底。第二轮用它自己的输入重跑，没有必须改的，主表、补充表和 F、C 日志仍与原程序逐字节相同 [N04]。

## 六、对照表

“F 日志”“C 日志”指每颗进程写的逐窗逐动作记录，“统计文件”指 `MTR_F_STATISTICS_PRIVATE.json`。除 `staged.py` 指原件外，行号都是首读包 `fit29` 里的。

|登记项|哪一行算|存进哪个文件|状态|
|---|---|---|---|
|第 1 项，输入与前向核对|不在首读程序，不用标签|各主账自己的收货记录|与首读无关|
|第 2 项，可用性门|`native.py` 132 行 [C20]|`F_product`、统计文件|只在内存，已补|
|第 3 项，E、H、Hdel、W、随机、边界、比值、中位数、最高份额、Hcomb|`items18_k31.py` 164 行起 [C15]|统计文件、`F_statistics`|只在内存，已补|
|第 4 项，窗内可加性|`items18_k31.py` 90 行 [C17]|同上|只在内存，已补|
|第 5 项，D、U1、U32、Uall 及三段差|`items18_k31.py` 92 行 [C16]|同上|只在内存，已补|
|第 6 项，顺序对照|`items18_k31.py` 87 行 [C19]|统计文件；逐槽损失在 F、C 日志 [C29]|统计表只在内存，已补|
|第 7 项，跨种子|没有算|原料在三份 F 日志|以后可算，不再读标签|
|第 8 项，CausalAgents 对照|`items18_k31.py` 100 行起 [C18]|统计文件、`F_statistics`|只在内存，已补。信号等级没有算，以后可由统计文件算|
|第 9、10 项，噪声|没有代码|无|**只有另批读取才能补，见第三节**|
|第 11 项，H 的偏秩与分层相关|没有算|原料在 F 日志|以后可算，不再读标签|
|第 12a 项，三种安慰剂的比值|`joint.py` 61 行 [C21]|`F_product`、统计文件|只在内存，已补|
|第 12b 项，偏差剖面 [C37]|没有代码|无|**只能在读取时算**，正按补充件二补。只做评估侧|
|第 13 项，C-eval、C-train 及其差|`dual.py` 7 行的列 [C23]|主表；逐窗值在 `F_product`|主表原来就写，逐窗值只在内存，已补|
|第 14 项，N6、S|同上|主表、补充表；逐窗值在 `F_product`|同上|
|第 14 项，C、CG、N1–N5、S_donor、M1、M2、N6-1se|`cl298_core.py` 379、434 行等 [C24][C25]|`F_statistics` 的逐窗收益和各折参数|只在内存，已补。N6−M1、M2−C-eval、N6−M2、N6-1se−N6 及其带没有算，以后可由逐窗收益算|
|第 15 项，W4、W2、W1、W3、状态、尺度 Δ 和 m|`joint.py` 52 行 [C22]|主表；逐窗值在 `F_product`|主表原来就写，逐窗值只在内存，已补|
|概率加权 ADE、minADE@6|`native.py` 65 行 [C28]|F、C 日志，逐动作|原来就存。汇总以后可算|
|原生 Top-1 的 ADE、FDE 总量|`main.py` 78 行 [C26]|`F_product`、统计文件|只在内存，已补|
|D_A、T_off|`main.py` 81 行 [C27]|补充表；`F_product`|补充表原来就写|
|C 对 F 的四个终点：两带、差、状态|`staged.py` 181 行 [C30]|统计文件；逐窗序列在 `C_product`|只在内存，已补|
|第 2 至 7、11、13、14（仅 N6、S）项和概率加权、minADE 的 C 侧数值|没有算|原料在 C 日志 [C29][C31]、`C_product`，支撑照 F 日志。边界替换另需对象表里的距离|以后可算，不再读标签|
|第 8 项的 C 侧数值|没有算|原料在 C 日志，另需 CausalAgents 标注和对象表|以后可算|
|其余描述臂、第 12a 项的 C 侧数值|没有代码|无|**补不回，见第三节**|
|N6-1se 的 C 侧数值|没有算|N6 与 C-eval 的 C 侧损失，加 F 的逐窗收益|应可推出，没有试过|
|投影与符号 [C40]|没有代码|无|**只能在读取时算**，正按补充件二补|
|u1–u5 不确定性，只限种子 07|没有算|预测账本加 F 日志|以后可算，不再读标签|
|评估排除数、Top-1 不在六条之内的窗数|没有算；后者在另一道无标签核对里|窗口清单、预测账本|以后可算，不用标签|
|两种分批的先验界和完整性核对|没有算|两份预测账本加已存值|以后可算，不再读标签|
|逐条损失的误差半径|没有算|可由已存损失和打分代码的舍入界推出|登记要求随读取写出，写不成须报原因 [C43]。建议以后算，照实披露|

θ 系列在 205 号登记和补充 04 里都没有条目，附录 W 只写“按适用范围”。我按不适用处理，如理解有误请指出 [N03]。

## 七、还没有核实的

- 正式的父进程、私有存储和放行检查还没有写。它们要认得新文件名，要存下每颗的交接状态，并把配对结果传给写盘程序。漏传时验收会不过。
- 验收通过只说明表和 19 个字段齐全。C 对 F 的配对、第 12a 项等只查有没有，不逐格查内容。
- 以上只在本机自造数据上成立，没有在 241 或 139 上跑过。
- 真实数据里 14 个对齐字段的窗数没有查。同为 31 个换出位的 Wayformer 有 1,121 个这样的窗 [C47]，预计不会落到 4 窗以下。

08B 和两份 O_CERT 照原安排，本件没有动它们 [N05]。

```claims
C01 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 557 | contains "只用各颗种子的进程写出的东西"
C02 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 267 | contains "C12's one-process-per-seed rule governs the combined authorized WOMD reading"
C03 | line | T5\cl1330_keyan10\mt\primary30\BEFORE_08.md | 31 | contains "上述为本机候选。正式运行还须由获准父进程按各颗真实身份连接只读输入"
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\fields31.py | 9afe86357372a422dd013dca13798efc6e5d9b4ae5d1f3ebab5d214d6af74649
C05 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\staged_r3.py | b9ffc8ef603db1f0a7aa5e18a3741c597b99bcb969db64470a55d307cdf8d84e
C06 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\mtr_sink31.py | 5e7773b5f4e50a6a7c3087e63b7de5f7ebcecb44a4130b4d8d681b03cdcd93e2
C07 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\check_statistics31.py | b8e171e34b6cf5364dd5328801a6bd03437653ebcdd9bc5c36acdbd20db57646
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\ACCEPTANCE_PLAN_r2.md | ebc5b7645df4208c9b2ce801c8152e815e8e4e14dee4b7849f271ca9df36fcc7
C09 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\records\PLAN_DIGEST_r2.txt | 2 | contains "ACCEPTANCE_PLAN_r2.md"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\records\r2\jointA.txt | 85 | contains "checks="
C11 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\records\r2\jointB.txt | 91 | contains "checks="
C12 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\records\r2\cases.txt | 91 | contains "checks="
C13 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\records\r2\collect.txt | 11 | contains "checks="
C14 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\records\r2\code.txt | 20 | contains "checks="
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
C29 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\orig\staged.py | 52 | contains "order_columns=['ADE','gain_ADE']"
C30 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\orig\staged.py | 181 | contains "def paired(result,parts,draws):"
C31 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\orig\staged.py | 53 | contains "fixed_columns=['C_eval','N6','S','S0','C_train']"
C32 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 283 | contains "Carry matched-search, retest and option C"
C33 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 228 | contains "36,420,498 per seed for WOMD"
C34 | line | T5\cl_mainline_mtr_scope_20261221\QUESTION.md | 85 | contains "for NDPNet and DenseTNT that placement is replaced by the T1–T4 sequence"
C35 | line | T5\cl_mainline_mtr_scope_20261221\ANSWER.md | 526 | contains "改序尤其不能直接搬给 MTR"
C36 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 564 | contains "第 9、10 项的闸先于读真值"
C37 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 293 | contains "Item 12b: full-distribution longitudinal bias."
C40 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 263 | contains "uncertainty, native-mode placebo and projection use §3.1's adopted per-use definitions"
C42 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 60 | contains "The exact comparison covers every registered first-round reading"
C43 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 58 | contains "for each loss an error radius given by a bound derived from the registered scoring code"
C44 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 217 | contains "stats={k:v if v.get("n",5)>4 else"
C45 | sha | T5\cl1334_first_read_fields\SUPP_FIRST_READ_FIELDS_WOMD_20261222.md | fe12932dfbcbf85d7dd1c8c685c4baa8836d54d8b7e610845542b27593e522ac
C46 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\receive08\feed29.py | 11 | contains "W,N=5858,3150786"
C47 | line | T5\cl_mainline_five_models_20261222\MAINLINE_BOARD_FIVE_20261222.md | 191 | contains "Wayformer 1,121"
C48 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 234 | contains "WOMD 上不另开读取"
C52 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 235 | contains "S_action=swaps[j]"
C53 | sha | T5\cl1334_first_read_fields\SUPP02_MTR_WOMD_PROJECTION_12B_20261222.md | adc438b67339471d1d741c1bfc451296f7b325e92bba66f38a25dbca99e181b4
C54 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\orig\staged.py | 162 | contains "products[s]=x.product"
N01 | nocode | 分级与范围说明
N02 | nocode | 本端读过的登记件、主线范围答复和 cl1330_keyan10\mt 记录里没有提到，不等于别处没有
N03 | nocode | 本端对适用范围的理解，待统筹指正
N04 | nocode | 本会话内的独立核对，两轮，回报留在会话记录里
N05 | nocode | 状态说明，08B 与两份 O_CERT 的文件未改
```
