# MTR WOMD 首读证据清单

Tier 3 - 若有错，读完才发现登记或论文要的某一项没有留下，而真值不能再读；首读批准之前都能改正 [N01]。
Action: none

MTR WOMD（241），Claude Code。{{NOW}}，台北时间。照统筹 12-24 13:17 的话写 [C01]，格式照 NDPNet 那一份 [C02]。**这份不是放行，首读没有批。** 和走查表配套，那里的词和步号这里照用。

逐句对过的文件（里面每一处核、确认、相同、记录、披露）：

- **登记页** [C03] 和签字记录 [C04]；
- **已签计划**的 §3.1 和 Annex W [C05]；
- **投影附加登记** v0.10 [C06]；**WOMD 补充登记 04** [C07]；分析合同 R3；
- 首读字段的各份补充、CL1341 派发和补充一、放行草稿的条件。

**“状态”一栏：** **留**：这次运行会留下。**人记**：程序不写，要人当时写下来。**后算**：原料留下了，读完能算，不用标签，但程序还没有。**拿不到**：这次读完就再也没有。

“由哪一行写出”里的文件都在程序文件夹。哪次跑过，除另写的以外都是：真账本预跑里算过，241 的 60 窗里落过盘、验收过；第一版全规模落过盘。

## 一　先看这里：读完就拿不回来的

|号|是什么|谁要|现在怎样|要不要在首读前办|
|---|---|---|---|---|
|甲1|**S_donor 用的供体场景选中了哪个替换**。它在拟合里算出 cl298_core.py:443 [C08]，没有写进任何记录|登记页 C3 要给 S_donor 算一个界，用到供体场景选中的那个替换 [C09]|**拿不到。** 它靠真误差拟合出来，读完用账本推不回来。登记页却说这些界不用标签就能算|**要定一句。** 办法一：每颗在 `F_statistics` 里多存一列序号，程序要改、重测，草稿的程序摘要要换。办法二：不改程序，改用“所有合法替换里最大的那个位移”算一个更松的界，并写明和登记页的字面不同|
|甲2|`F_decision`：每窗投影、两个残差、折和阈值 decision42.py:64 [C10]|补充一要的“按投影分档”那张表|留，但两次都写不进时，没有程序会专门再补它 staged_r11.py:225 [C11]；验收只记一笔、照收 check_records42.py:674 [C12]|不必改。**看守时多看一眼：** `CHECK` 说没有它，而别的记录又停在 `records_open`，先回 `finish`，它会跟着再试。看守说明第七节写“等三颗都读完再找”，那时已经找不到了|
|甲3|minFDE@6，和任何一窗的终点误差|没有登记文件要|拿不到。程序只留五个终点汇总，是有意的|**请确认论文的表不印 minFDE@6。** 要印，就得在首读前加|
|甲4|两套统计在真值上到底差多少|没有文件要，论文审稿可能会问|拿不到。只知道没有超过容差；差多少只在真账本预跑里量过|不必|
|甲5|没过可用性检查的那一颗：各臂、W1 到 W4、12a、投影、C 的全部|没有文件要；计划只要误差类的存档|拿不到 native.py:133 [C13]|不必，知道就行|
|甲6|C 一侧：C(F0)、CG、N1 到 N5、S_donor、M1、M2 和 12a 的分子|登记页已经写明不算、写“拿不到” [C14]|拿不到，按登记|不必；论文要写那一句（丙9）|
|甲7|12a 每窗的安慰增益；12b 每窗的带符号误差；每个动作的 D；每窗的标注标签|04 号补充登记允许写分子分母，没有要求 [C15]|拿不到。以后想换水平、换分层、加新的臂，都要再读一次标签|不必，知道就行|
|甲8|终点误差之差（例如 S0 减 S）的区间|没有；补充件曾要，后来改成不留每窗终点误差|拿不到，只有两个均值能相减|不必|

## 二　登记和计划要的，程序会留下的

|号|谁要|证据|由哪一行写出|只在何时存在|谁来核、何时|状态；哪次跑过|
|---|---|---|---|---|---|---|
|乙1|计划：可用性检查，每颗的结果都报 [C16]|`F_product`、`F_statistics` 里的 `gate`；统计文件|staged_r11.py:442 [C17]|封存以后一直在|`check_records42.py`，每颗交接前；上下限没有人重算|留；没过那一支只在本机|
|乙2|计划：八项整表，失败的也存；四窗以下只留个数|`F_statistics` 的 `table`；`MTR_F_STATISTICS_PRIVATE.json`|staged_r11.py:187 [C18]；mtr_sink40.py:124 [C19]|同上|七行对着 F 日志重算 check_records42.py:467 [C20]；合并后 `check_extra42.py` 逐字节重做|留|
|乙3|计划、04 号补充登记：Delta 先算、先记，再出区间 [C21]|统计文件的 `threshold`；主表 `Delta_mm`|staged_r11.py:512 [C22]|合并时|合并程序自己核一次；`check_extra42.py`|留。**次序只看得出在程序里，看不出在文件上**：它和区间一起写盘|
|乙4|计划：W1 到 W4，每颗和合并，区间、状态|`MTR_F_MAIN_PRIVATE.tsv`|staged_r11.py:515 [C23]|合并以后|`check_extra42.py`|留；真记录没跑过|
|乙5|计划：两套独立算法一致|`F_product` 的 `main`、`second`、容差|staged_r11.py:176 [C24]|封存以后|读的当中核 main.py:52 [C25]，验收再核|留；差多少见甲4|
|乙6|计划：原生 Top-1 的 S0、S，ADE 和 FDE|`F_product.native27`；统计文件 `native_top1`|staged_r11.py:437 [C26]|封存以后|ADE 对着日志核；S 的 FDE 没有人重算|留，只有过了的|
|乙7|计划：12a，六格，空的个数、抽签|`F_product.item_12a`；抽签的摘要|staged_r11.py:176 [C24]|封存以后|验收；投影那份再核一次抽签摘要 projection39.py:202 [C27]|留；只留比值|
|乙8|登记页 A 部分：S7，最低 ADE 那一支、Top-1 那一支、换没换、进出六个的个数、K、p、供体、1,000 次重抽、没有的写没有|`F_projection`；`MTR_F_PROJECTION_PRIVATE.json`|projection39.py:216 [C28]|封存以后|`check_records42.py` 对着日志核个数；合并后重做|留；失败的一支只在本机|
|乙9|登记页 A4：读法那一句，带 L 的数|同上，`site.reading_text`|projection39.py:259 [C29]|合并以后，至少两颗过|重做；和登记页的字面由人对|留；两颗过只在本机，**一颗过没跑过**|
|乙10|登记页 B 部分：五个终点汇总，点、窗数、标准误、2,000 次重抽均值|`F_endpoint`；`MTR_F_ENDPOINT_PRIVATE.json`|endpoint40.py:65 [C30]|封存以后；重抽均值读完不能重做|`E_FDE` 对着另一份核；另外四个只看重抽的均值和散布|留|
|乙11|登记页 B3：窗单的摘要，三颗不同就不合并|同上，`order_sha256`|endpoint40.py:79 [C31]|封存以后|验收；合并|留；不同的那一支没跑过|
|乙12|登记页 C1：C 的 W1 到 W4，和 F 的差|`C_product`；统计文件 `certificate_pairs`；`MTR_C_STATUS.json`|staged_r11.py:566 [C32]|C 封存以后|`check_records42.py`、`check_extra42.py`|留；缺 C 那一支在 241 的 60 窗走过|
|乙13|计划：12b，整个分布的前后偏差，1、2、3 秒，F 和 C|`F_profile`、`C_profile`|profile39.py:96 [C33]|封存以后|验收|留；训练那一边不算，要另批|
|乙14|补充六：每窗各臂动没动、能不能换|`F_acted`|staged_r11.py:197 [C34]|封存以后|验收|留|
|乙15|计划：每个动作的 ADE、64 加权、min6 和各自的增益，F 和 C 都留|`F`、`C` 两份日志|staged_r11.py:112 [C35]|封存以后|验收核格式和次序|留。**这两份配上账本能反推出标签，按标签保管** staged_r11.py:35 [C36]|
|乙16|登记页 A5、B5：不留未来坐标、逐帧误差、单窗终点误差|记录的字段清单|check_records42.py:9 [C37]|封存以后|验收逐个位置核；内存转储关掉 parent41.py:64 [C38]|留；换页（swap）程序不管，见丙4|
|乙17|计划、登记页：每颗只读一次|`ACCESS_<颗>.jsonl`；`second_read_requested`|seed41.py:68 [C39]|标签打开那一刻起|再开一次就拒绝；合并后核|留|
|乙18|派发：没有标注的窗数、编号对不上的个数|`STATE`、`HANDED` 的 `unannotated`、`unresolved`|seed41.py:182 [C40]|这一颗走完以后|人|留，只在 `admin`，要人带进论文|
|乙19|派发：两例例外、顺序对照那一段要披露|`JOINT_step_01.json`；放行件|joint41.py:46 [C41]|合并以后|人|留，**但八份成品里都没有**，要人带进论文|
|乙20|派发：每步的用时、内存、退出码|`EXIT_`、`HANDED_`、`JOINT_step_`|parent41.py:106 [C42]|每步结束|人|留；父进程没了就没有 `EXIT_`|

## 三　程序不写，要人当时记下的

|号|谁要|要记什么|什么时候记，过了就没有|谁记、谁核|
|---|---|---|---|---|
|丙1|派发、看守说明|共用访问日志“开始”一行：时间、用途、主机、目录、窗数、放行件和程序清单和批示的摘要、允许开几次|起 06 之前|我的会话；没有程序核 release41.py:269 [C43]|
|丙2|同上|每颗一行：退出码、结局、又要过几次、不在格子上的窗数、`ACCESS` 和 `HANDED` 的摘要|每颗交接以后。**不在格子上的窗数只印在 `.out` 里** seed41.py:84 [C44]，别的回执都没有；两份摘要没有程序算|我的会话|
|丙3|投影附加登记：每处的放行记录确认坐标系 [C45]|一句话：以目标车在预测时刻的位置和朝向为坐标系，前两维是米|**首读批示里。** 放行件没有这一格，也不收多出来的字段 release41.py:64 [C46]；程序在第 26 步逐窗核坐标|负责人或统筹写进批示|
|丙4|登记页 A5|主机的换页开着没有；开着就写明真值可能进换页|起 06 之前|我的会话，记进开始那一行|
|丙5|04 号补充登记 [C47]|干跑是三段拼起来的：真账本预跑不落盘、不合并；60 窗走到底；全规模走到底的是第一版。**算不算数，要统筹说一句**|首读批准之前|统筹|
|丙6|分析合同 R3|正控用哪一份、谁认的。放行件没有这一格|首读批准之前|统筹；上次交付写的是引用 Wayformer 首读那一份|
|丙7|04 号补充登记|三颗读完之前，没有把别的 WOMD 结果给有关的人看，一句话带日期|开始和读完各一次|负责人或统筹|
|丙8|计划、投影附加登记：两颗过时，每张表都写“三颗里两颗过” [C48]|主表没有这一句，投影和终点那两份有|出表的时候|出表的人|
|丙9|登记页 A4、C2；计划|程序不写的句子：读法不可用的理由、C 一侧哪些不可用、不得说两种打包一致；每个终点状态的那一句；p 那一栏的固定说明；每张表头写水平|写论文的时候|写论文的人，逐句对登记页|
|丙10|计划；派发|误差半径没有算，为什么；噪声要另开一次标签，两次都披露；停下以后在同一次访问里重算过没有|首读交付里|我的会话|
|丙11|看守说明|起跑前的机器状况：负载、读盘、空间、内存|起 06 之前|我的会话|
|丙12|补充一|负责人每次回话的原话，和 `ORDER` 文件放在一起|回话的时候|我的会话；程序不核是不是负责人本人|

## 四　原料会留下、程序还没有的

都不用标签，读完再写也来得及。先写好、先在造的数上试过更稳，因为读完再写程序，写的人已经看得到数。

|号|谁要|是什么|原料在哪里|
|---|---|---|---|
|丁1|投影附加登记：论文里的数由脚本从绑定摘要的文件读出，不手抄 [C49]|**导出程序**：主表、终点表、投影那一行、上面那些句子要的数|`joint/a01` 八份|
|丁2|登记页 C1：N6-1se 在 C 一侧的值、和 N6 的差；每颗有几窗 N6-1se 动了而 N6 没动，零也要报 [C50]|验收只在不为零时印|`C_product`、`F_acted`|
|丁3|登记页 C3：各臂、符号、旋转的界|三类界，每颗一个均值，写明是界|F、C 两本账本，加 `F_statistics` 的选择；S_donor 见甲1|
|丁4|登记页 C3：两本账本 S0 选的编号不同的有几窗、六个不同的有几窗|两个个数。**首读前就能算**|F、C 两本账本|
|丁5|登记页 C3：12a 在 C 一侧的分母|两个动作集|`C` 日志|
|丁6|计划：C 一侧的 H、Hdel、排名、转移、64 加权、minADE|汇总|`C` 日志|
|丁7|计划：N6 减 M1、M2 减 C-eval 等几对之差，95% 和 98.75%|每窗增益相减再重抽|`F_statistics`|
|丁8|计划：第 7 项跨种子转移、第 11 项偏相关、第 8 项的档、有资格窗上的条件均值|四样|三颗的 `F` 日志|
|丁9|补充六、补充一：W2 拆成四类的表；按速度、按投影分三档的表|两张表；**分档的界还没有定**|`F_product`、`F_acted`、`F_decision` check_records42.py:76 [C51]、无标签输入里的速度|
|丁10|论文常用的一行：原生 minADE@6、64 加权 ADE|两个均值|`F` 日志里每窗第一行|
|丁11|计划：顺序对照在 C 一侧的成对比较|一张表|`F`、`C` 日志|
|丁12|计划：训练那一边的偏差|不在这次读取里，要另批|—|

## 五　几份文件之间对不上的地方

1. **登记页 C3 说那些界不用标签；S_donor 那一条办不到**（甲1）。
2. 投影附加登记要放行记录确认坐标系；放行件没有这一格（丙3）。
3. 04 号补充登记写“中途失败即停，不改代码重跑” [C52]；现在的办法是停住等人，可以在同一次访问里用同样的程序重算。没有改代码，也没有再开标签，**但交付里要写一句**（丙10）。
4. 04 号补充登记把“以后三十帧有效”放在读取当中筛；现在的程序不筛，5,858 窗是定好的，有一窗不合就整颗拒绝（走查表二-5）。
5. 计划把噪声那几项放在同一次读取；现在的放行只开四本账本，噪声另开一次，照补充件的说法两次都披露（丙10）。
6. 登记页的 `projection39.py` 和 `endpoint40.py` 里还留着“还没有签”的旧注释 projection39.py:5 [C53]。登记页绑的就是这两个摘要，不能改，也不影响计算。
7. 分析合同 R3 写的是 NDPNet 和 DenseTNT；它单独要求的几样（有资格窗的条件均值、正控）管不管 MTR，没有写（丙6、丁8）。

## 六　办完才能放行的

1. **甲1 定一句**：多存一列，还是改用更松的界。我建议多存一列：登记页是签过的，这一列读完就没有了，而改动是两行（存的一行，验收认名字的一行）；代价是重跑本机的测试和 241 的 60 窗，草稿换两个程序摘要，免标签那一遍本来就要在正式目录里重做。
2. **甲3 确认**：论文不印 minFDE@6。
3. **批示里带三句**：坐标系（丙3）、干跑算不算数（丙5）、正控用哪一份（丙6）。
4. **起 06 之前**由我记下：开始那一行、换页、机器状况（丙1、丙4、丙11）。
5. 丁1、丁2、丁4 建议在首读前写好；其余读完再写。
6. 走查表第八节那几条。

```claims
C01 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\RULING_20261224_1317.txt | 8 | contains "登记和论文要的每一项，由哪一行写出"
C02 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\EVIDENCE_NDP_T1_DRAFT02_20261223.md | f60bcfd1a9db52c61e2b8595e75efb22ff2d2b9264e57dd73a9c1671b069d5bd
C03 | sha | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 6d87b6c79d0abfd6946aeecab82b5e5f86642babc92edeec12beca97ce697c95
C04 | sha | T5\cl1340_signatures_womd_pages\SIGNATURE_RECORD_MTR_NDPNET_WOMD_20261223.md | 082df4f1d2ed953b91dde31d87a3d3c74a3e02881118ac74601e908eedbfca8b
C05 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C06 | sha | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b
C07 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C08 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\fit29\cl298_core.py | 443 | contains "donor_choice"
C09 | line | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 166 | contains "the donor scene's chosen replacement"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\decision42.py | 64 | contains "def record(out, z, box):"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 225 | contains "def unfinished(out):"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\check_records42.py | 674 | contains "held.append('F_decision: absent, the three quantities per window were not kept')"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\fit29\native.py | 133 | contains "if not gate['pass']:return NS(gate=gate,archive=stats)"
C14 | line | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 157 | contains "They are not computed. No certificate-side computation"
C15 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 557 | contains "三颗种子全部训练结束之后，才做评估真值的读取"
C16 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 299 | contains "Report every seed's outcome"
C17 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 442 | contains "keep(out,private,'F_statistics',lambda:statistics_record(out,z))"
C18 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 187 | contains "def statistics_record(out,z):"
C19 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\mtr_sink40.py | 124 | contains "for key, build in (('statistics', lambda: fields31.record(result, paired)),"
C20 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\check_records42.py | 467 | contains "def statistics("
C21 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 389 | contains "任何终点的带与状态算出之前算出并记录"
C22 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 512 | contains "d=fsum(means)/len(ok)*.01 if len(ok)>=2 else None"
C23 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 515 | contains "report=joint.summarize(products,{s:ids for s in three.SEEDS},errors,draws)"
C24 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 176 | contains "def product_record(out,draws):"
C25 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\fit29\main.py | 52 | contains "z.independent=independent.review(rows,independent_inputs,z,seed,draws,train,*tolerances)"
C26 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 437 | contains "native27=z.native27 if passed else None,executed=z.executed29 if passed else None,"
C27 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\projection39.py | 202 | contains "seq['equal'] = seq['hook_sha256'] == seq['item12_sha256']"
C28 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\projection39.py | 216 | contains "doc.update(point=point, companion=companion, intervals=intervals, replicates=replicates,"
C29 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\projection39.py | 259 | contains "reading_text"
C30 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\endpoint40.py | 65 | contains "def seed(number, ids, held, M, fit=None):"
C31 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\endpoint40.py | 79 | contains "doc.update(windows=n, order_sha256=C.ids_digest(ids), cells=cells, columns=list(cells)"
C32 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 566 | contains "tables[s]=compare(f,c,draws,None)"
C33 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\profile39.py | 96 | contains "doc.update(cells=cells(rows, M), windows=n, a0_missing=sum(r[1] < 0 for r in rows),"
C34 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 197 | contains "def acted_record(out,z):"
C35 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 112 | contains "def row(self,m,a,y,order,cv_mm,selected=None,locked=None):"
C36 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 35 | contains "back the whole future of a window"
C37 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\check_records42.py | 9 | contains "SHAPES42"
C38 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\parent41.py | 64 | contains "RLIMIT_CORE"
C39 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 68 | contains "put(r.path('ACCESS', self.seed), wire(dict("
C40 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 182 | contains "unannotated=self.truth.unannotated, unresolved=self.truth.unresolved,"
C41 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\joint41.py | 46 | contains "disclosures=rel.doc['disclosures'], order_control=rel.doc['order_control'],"
C42 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\parent41.py | 106 | contains "put(r.admin / ('EXIT_%s.json' % name)"
C43 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\release41.py | 269 | contains "it lies on the PC; no program opens it"
C44 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 84 | contains "labels scanned"
C45 | line | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 66 | contains "Each site's release record confirms this"
C46 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\release41.py | 64 | contains "KEYS ="
C47 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 553 | contains "用替身真值把读取真值的那个入口从头到尾干跑一次"
C48 | line | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 146 | contains "With exactly two, every table and sentence showing combined results carries"
C49 | line | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 177 | contains "none is typed by hand"
C50 | line | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 152 | contains "The number of such scenes is reported per seed"
C51 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\check_records42.py | 76 | contains "F_decision=['projection', 'residual_N6_mm', 'residual_S_mm', 'replaceable', 'axis', 'fold'])"
C52 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 559 | contains "中途失败即停，不改代码重跑"
C53 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\projection39.py | 5 | contains "(275fcb66 when this was written; not signed yet)"
N01 | nocode | 分级与范围说明
```
