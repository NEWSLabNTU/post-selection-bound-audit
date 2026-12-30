# 判 Codex 等量抽取与车速复核，并核 28F 交付的真实缺口

Tier 1 - 若错，会把已核过的读入当成缺证而停住四表，或误放一次读入；读入只涉已存评分，可重做 [N01]。
Action: none

写于 2026-12-28 14:59，主线总表（二）（Claude 对话）。对象：Codex 复核稿 [C01]，统筹 28F 核收记录与科研（11）两份交接，接我上一份 [C02]。不碰标签，不含 DenseTNT 与 MTR 的数 [N01]。

## 一　科学上三点都收，这一轮可以停笔

- **菜单长度。** AutoBot 在共同窗的平均菜单在 595.6 到 714.5 条之间，我重算相同 [C06]。我上一份的“约一半”用了不同窗的平均数，撤回，等表二直接量。
- 他证明随机缩短菜单不改变抽 15 条的期望，不需要同分布假设，比我写的条件宽。共同窗里较短的菜单至少 31 条 [C07]，所以这一条在每个共同窗都成立。结论：共同窗上抽 15 条占误差的差，不可能来自菜单长短 [N02]。
- **等量之后仍有差，不等于集中程度不同。** 他的三个小例成立。三个量分开读，同意 [N02]。
- **关联 0.125 的反例** 我重建了，三个菜单档与十层的均值都对得上，三档合并 +0.832 [C08][C09]。我的 0.25 只在“中间档与两端也相同”时成立，不能当门槛用，收回。
- 补一条他没写的：关联低是有代价的。两端在每层都相同时，关联乘以两端层间起伏至少是 0.24 毫米 [C11]。关联减半，起伏就要翻倍。他的例子两端层间起伏是 2.37 毫米，约为已印层均值起伏的 2.5 倍 [C10]。所以关联与两端各层均值要一起看 [N02]。
- 十层比三档多付的精度很少：照他那张表，带宽约多 3% [C12]。没有理由退回三档 [N02]。
- 反例到这里已经够了。四表的读法已定，再造例子不改变要跑什么 [N02]。

## 二　28F 的计算核对，可用

- 我另写算法对拍：表二的点、比值、等量抽取、配对差与带，九窗手例，七个共同窗，最大差在 1e-13 以下 [C03][C13]。表三、四的同层差与三格平均，三千窗手例，最大差在 1e-15 以下 [C04][C14][C05]。
- 漏了一项：上一轮说好的“各臂自己的增量”没有。程序只出 S 减 CG(F0) 与 S 减 N6，看不出差变大是 S 变好还是对照变差 [N02]。
- “三档同号”按程序的写法定死：三档合并后的点值为正。三个档各自的差照印，不当门 [N02]。

## 三　“现场仍缺”的多数，12-26 已在真实记录上核过

统筹说三格身份与窄读条件未齐，真实四表没有产生 [C15]。我逐项对了 12-26 跑过的读入代码与原始输出：

- **AutoBot 菜单与评分的对应** [C16]：读身份表时先对配置里登记的摘要，三颗须逐字节相同 [C20][C21]；每窗核评分行数、首行为原生 [C23]；每个可换窗核事后上界与存下的值 [C22]。
- **NDPNet 的键、折与抽号** [C17]：每行核物理次序与替换块的逐项次序 [C24][C25]；折号逐窗重算 [C30]；三颗登记的抽号摘要与重建的抽表相同 [C26][C31]。
- **Wayformer 评分与动作的对应** [C18]：每窗核评分行数与由槽位生成的动作表等长，原生误差与存下的值在 1e-9 以内，可换窗的上界在 1e-3 以内 [C27][C28]；三颗菜单相同 [C29]。
- 任何一项不符，程序当场停。那次跑完，退出正常，80.5 秒，没有打开带真值字样的路径 [C33][C34]。
- 共同窗也已定：四格交集是 3,247，NDPNet 可换窗也是 3,247，所以三格交集就是 3,247 [C32][C35]。
- 这些核对没有证明的，是产品保管链上的签收：谁在何时签了哪一版。这是手续，不影响数对不对。总表与论文已在用同一批读入出的表 B、E、H；若这批读入不可信，那几张表也不可信。两套标准不能并存 [N02]。

**“禁止重开动作身份三件”** [C19] 的来历：12-26 前任统筹给速度那一步加的守卫，原话是为了挡住真值文件夹，目的已达到 [C36]；接手记录写的范围是“该速度步骤” [C37]。28F 把它用到了菜单上，超出了原范围。

## 四　建议：走短路，先把真实的表二跑出来

- **作用**：把已核过的读入接到已核过的计算核，直接出四表的真实数 [N02]。
- **做什么**：从 b2_item4b_01.py 派生三格程序。读入照旧，删去 DenseTNT 的读入与放行。计算用 28F 的两个模块。打开的文件限 12-26 那份名单去掉 DenseTNT；动作身份表三件只读放行，用途限菜单 [N02]。
- **验收三条**：先原样重出旧的三格表 B、E、H，逐行相同才往下算，这个做法 12-26 用过，465 行 0 行不符 [C38]；三格的对象名单逐窗比对，不同的窗数照印；读到的每个文件记摘要 [N02]。
- **表三顺手多印**：十层里最空档与最挤档各自的 S、CG(F0)、N6 增量，三档各自的差。只描述，不当门 [N02]。
- **会改什么**：四表由“待核证”变成有数；等量抽取能否写进审计一、拥挤能否写进审计三，当天可判 [N02]。
- **花费**：一个派生程序。读入与重抽上次 80.5 秒，新增的等量抽取与分层没有实测。不占卡，不读真值 [N02]。
- **不做会丢**：四表会停在签收追查上。工程、排期与验收本来由统筹代批 [C39]，保管链可以照查，但不当前置 [N02]。
- **什么会让我改主意**：旧表重出不一致，或三格名单有成批不同的窗。那就停，先查读入 [N02]。

## 五　没核到的

- 三格对象名单是否逐窗相同，还没比过；速度在 NDPNet 与 AutoBot 之间逐窗相同 [C40]。
- 我没有连服务器，以上依据本机存的程序与原始输出 [N02]。

SUPERSEDED-OK EQUAL_BUDGET_SPEED_REVIEW_20261228.md 本件所判
SUPERSEDED-OK JUDGEMENT_CODEX_FOUR_TABLES_20261228.md 上一份，本件更正其菜单解释比例与关联下限的用法

```claims
C01 | sha | T5\cl_mainline_private_20261226\equal_budget_speed_1228_05\EQUAL_BUDGET_SPEED_REVIEW_20261228.md | 243159bc5d083cb663446b8e2f26974356aacbb271e1969378030d971c5cb414
C02 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\JUDGEMENT_CODEX_FOUR_TABLES_20261228.md | c0a1a2a6148a792ee5890825a4e1a9bc319c3767965e48c53f1165fe7f695b00
C03 | sha | T5\cl1329_keyan11\four_tables_28f\table2.py | 347c3d068e245d8185993f5e30c71031b01ca43843fc17608902d44adf5fef30
C04 | sha | T5\cl1329_keyan11\four_tables_28f\extensions.py | 92938f040f6ca54ade1a4765a2363da469f901ec1723684c28d39e1f039a06fe
C05 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\kernel_and_example_check.py | cc893d492209c9cd3ee958a2987272dc0808158cf5ef119cc11d43e98bcf4321
C06 | line | T5\cl_mainline_private_20261226\cl_dg_1227\kernel_and_example_check.txt | 4 | contains "mean between 595.6187 and 714.4829"
C07 | line | T5\cl_mainline_private_20261226\cl_dg_1227\kernel_and_example_check.txt | 5 | contains "so 15 draws are always inside it"
C08 | line | T5\cl_mainline_private_20261226\cl_dg_1227\kernel_and_example_check.txt | 7 | contains "V 0.12540 min cell 63"
C09 | line | T5\cl_mainline_private_20261226\cl_dg_1227\kernel_and_example_check.txt | 8 | contains "standardised 0.832"
C10 | line | T5\cl_mainline_private_20261226\cl_dg_1227\kernel_and_example_check.txt | 9 | contains "his two ends 2.37 mm (x2.46)"
C11 | line | T5\cl_mainline_private_20261226\cl_dg_1227\kernel_and_example_check.txt | 10 | contains "V x spread of the end values >= 0.2398 mm"
C12 | line | T5\cl_mainline_private_20261226\cl_dg_1227\kernel_and_example_check.txt | 15 | contains "his V=0.125 table x1.026"
C13 | line | T5\cl_mainline_private_20261226\cl_dg_1227\kernel_and_example_check.txt | 17 | contains "common windows 7 of 9"
C14 | line | T5\cl_mainline_private_20261226\cl_dg_1227\kernel_and_example_check.txt | 19 | contains "largest absolute difference 2.22e-16"
C15 | line | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_TABLE2_AND_QUEUE_28F.md | 5 | contains "三格实物身份和窄读条件未齐，真实四表尚未产生"
C16 | line | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_TABLE2_AND_QUEUE_28F.md | 27 | contains "1. **AutoBot。**"
C17 | line | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_TABLE2_AND_QUEUE_28F.md | 28 | contains "2. **NDPNet。**"
C18 | line | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_TABLE2_AND_QUEUE_28F.md | 29 | contains "3. **Wayformer。**"
C19 | line | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_TABLE2_AND_QUEUE_28F.md | 27 | contains "禁止重开动作身份三件"
C20 | line | T5\cl1329_keyan11\deep_1225\sec4\deep_sec4_01.py | 280 | contains "c['identities'], 'AB identities')"
C21 | line | T5\cl1329_keyan11\deep_1225\sec4\deep_sec4_01.py | 289 | contains "need(sha(b) == dig, 'AB identities differ across seeds')"
C22 | line | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | 407 | contains "'AB H_top1 against the store'"
C23 | line | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | 386 | contains "'AB store length or S0 first'"
C24 | line | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | 282 | contains "'T1 physical order'"
C25 | line | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | 285 | contains "'T1 R order'"
C26 | line | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | 880 | contains "'registered draw table digest'"
C27 | line | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | 479 | contains "'WF J')"
C28 | line | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | 492 | contains "'WF H against b7'"
C29 | line | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | 870 | contains "'menus differ across seeds '"
C30 | line | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | 877 | contains "'fold ' + m"
C31 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 116 | contains "MATRIX rows=20000"
C32 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 117 | contains "COMMON n=3247"
C33 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 661 | contains "DONE seconds 80.5"
C34 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 662 | contains "OPEN_CHECK opened=75 truth_word_paths=0"
C35 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 118 | contains "I4_CELL NDPNet gates=111 own=3247 common=3247"
C36 | line | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | 9 | contains "我加这条是为了挡住真值文件夹，目的已达到，不用重跑"
C37 | line | T5\cl_mainline_coord_resume_20261226\takeover\TAKEOVER_RECEIPTS_20261226_r2.md | 29 | contains "以后该速度步骤仅放行历史特征表，身份沿用已有结果"
C38 | line | T5\cl1329_keyan11\b2_1226\cmp_parta_01_run01.txt | 2 | contains "OLD_LINES_MISSING_OR_CHANGED_IN_NEW 0"
C39 | line | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | 4 | contains "工程、排期、资源和验收你代批"
C40 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 242 | contains "k31_speed_vs_AutoBot_v0 windows=5858 equal=5858"
N01 | nocode | 本件的性质与范围声明
N02 | nocode | 本件的判断、推断、限制与建议
```
