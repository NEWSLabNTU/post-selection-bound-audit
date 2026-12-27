# MTR WOMD 首读证据清单

Tier 3 - 若有错，读完才发现登记或论文要的某一项没有留下，而真值不能再读；首读批准之前都能改正 [N01]。
Action: none

MTR WOMD（241），Claude Code。2026-12-24 14:53，台北时间。照统筹 12-24 13:17 的话写 [C01]，格式照 NDPNet 那一份 [C02]。**这份不是放行，首读没有批。** 和走查表配套，那里的词和步号这里照用。

逐句对过的文件（里面每一处核、确认、相同、记录、披露）：

- **登记页** [C03] 和签字记录 [C04]；
- **已签计划**的 §3.1 和 Annex W [C05]；
- **投影附加登记** v0.10 [C06]；**04 号补充登记** [C07]；分析合同 R3；
- 首读字段的各份补充、CL1341 派发和补充一、放行草稿的条件。

**“状态”一栏：** **留**：这次运行会留下。**人记**：程序不写，要人当时写下来。**后算**：原料留下了，读完能算，不用标签，但程序还没有。**拿不到**：读完以后，不再用一次标签就得不到。从 F、C 日志反推出标签再算，等于第二次使用标签，要负责人另批，登记页不提议 [C08]。

“由哪一行写出”里的文件都在程序文件夹。**哪次跑过**，除另写的以外：每颗自己的那几份，真账本预跑里算过，241 的 60 窗里落过盘、验收过，第一版全规模落过盘。两个例外：`F_decision` 是后来加的，没有在全规模下落过盘 staged_r11.py:444 [C09]；合并才有的数和访问记录，真账本预跑里没有，只在造的数上走过。

## 一　先看这里：读完就拿不回来的

|号|是什么|谁要|现在怎样|要不要在首读前办|
|---|---|---|---|---|
|甲1|**S_donor 用的供体场景选中了哪个替换**。拟合里算出 cl298_core.py:443 [C10]，没有写进任何记录|登记页 C3 要给 S_donor 算一个界，用到供体场景选中的那个替换 [C11]|**拿不到。** 它靠真误差拟合出来，读完不用标签算不出来。登记页却说这些界不用标签就能算|**要定一句**，见第六节第 1 条|
|甲2|`F_decision`：每窗投影、两个残差、折和阈值 decision42.py:64 [C12]|补充一要的“按投影分档”那张表|留，但两次都写不进时，程序不停、不专门补 staged_r11.py:225 [C13]；验收只记一笔、照收 check_records42.py:674 [C14]|不必改。只缺它一份，或别的缺项程序自己补齐、又只剩它时，程序不停，也没有 `HOLD`，**这时没有机会补**。还有别的记录没存好、停在 `records_open` 时，**看守多看一眼**：看**最后一份 `STATE_`** 的 `handed.receipts` 里有没有 `F_decision`。没有，再看 `unrecorded` 记的词：是读写盘的错或内存不够，就回 `finish`，它会跟着再试；每次都是 `ValueError`，是拟合当时没取到 decision42.py:55 [C15]，再回也补不出，照记缺一份。**一旦回了 `accept` 就不再补**，等 `CHECK` 说没有它时已经补不了。看守说明第七节写“等三颗都读完再找”，那句是错的，要改 [C16]|
|甲3|minFDE@6，和任何一窗、任何一个动作的终点误差|登记页、已签计划、投影附加登记、04 号补充登记里都没有|拿不到。留下的终点误差只有五个汇总（乙10），加上过了检查的种子 S0 和 S 原生 Top-1 的两个均值（乙6），是有意的|**请确认论文的表不印 minFDE@6。** 要印，就得在首读前加|
|甲4|登记页读法表里，中、低两档要印“换没换”和“进出六个”的拆分 [C17]|登记页 A4|“换没换”有分组的 L；**“进出六个”只留个数，没有按进出分组的 L** projection39.py:169 [C18]，拿不到|**请主线确认一句**：只要个数，还是要分组的 L。登记页 A3 第 3 条写的是“记录并报告”，我按个数理解|
|甲5|没过可用性检查的那一颗：各臂、W1 到 W4、12a、投影、C 的全部|没有文件要；计划只要误差类的存档|拿不到 native.py:133 [C19]|不必，知道就行|
|甲6|C 一侧：C(F0)、CG、N1 到 N5、S_donor、M1、M2 和 12a 的分子|登记页已经写明不算、写“拿不到” [C20]|拿不到，按登记|不必；论文要写那一句（丙9）|
|甲7|12a 每窗的安慰增益；12b 每窗的带符号误差；投影里每个动作的 g 和 B；每窗的标注标签|没有文件要；04 号补充登记只允许写逐次重抽的分子分母|拿不到。要再用一次标签的是：12a、12b 换水平或换分层，投影和五个终点汇总换分层，靠标注算的 38 行换水平或换分层，加新的臂。**换水平时投影和五个终点汇总不用**，每颗的重抽值都封存着 projection39.py:216 [C21]；W1 到 W4 和各臂增益换水平、换分层都不用；每个动作的 D 就是 F 日志里的两列增益，留着|不必，知道就行|
|甲8|S0 和别的臂的终点误差之差的区间|没有|拿不到，只有两个均值能相减。C-eval 减 N6、N6 减 S 两个差有区间（乙10）|不必|
|甲9|两套统计的**阈值**在真值上差多少|没有|拿不到，只在真账本预跑里量过。特征不用真值，免标签回执里的就是这次的差；C、W1 到 W4 的差能算：`F_product` 里两套都留着 staged_r11.py:185 [C22]|不必|
|甲10|C 一侧靠标注算的 38 行描述（`label_in_*`、`label_out_*`） items18_k31.py:93 [C23]|计划把 CausalAgents 列为探索性读数 [C24]；登记页 C1 说描述读数两本账本都算，列“C 一侧不算”的清单时没有提到它们|F 一侧有。C 一侧拿不到：C 那一遍不带标注，每窗的标注编号也没有留下|**请主线确认一句**：不要这 38 行的 C 值，论文写“拿不到”|

## 二　登记和计划要的，程序会留下的

|号|谁要|证据|由哪一行写出|只在何时存在|谁来核、何时|状态；哪次跑过|
|---|---|---|---|---|---|---|
|乙1|计划：可用性检查，每颗的结果都报 [C25]|`F_product`、`F_statistics` 里的 `gate`；统计文件|staged_r11.py:442 [C26]|封存以后一直在|`check_records42.py`，每颗交接前，只重算窗数和均值，不重算上下限 check_records42.py:476 [C27]。读完可以不用标签，拿 F 日志加登记的抽签再算一遍，程序还没写|留；没过那一支：241 的 60 窗走过（08）|
|乙2|计划：八项整表，失败的也存；四窗以下只留个数|`F_statistics` 的 `table`；`MTR_F_STATISTICS_PRIVATE.json`|staged_r11.py:187 [C28]；mtr_sink40.py:124 [C29]|同上|七行只重算窗数和均值 check_records42.py:467 [C30]，区间、分位数和其余各行没有人重算；合并后 `check_extra42.py` 重做的是合并|留|
|乙3|计划、04 号补充登记：Delta 先算、先记，再出区间 [C31]|统计文件的 `threshold`（连同尺度 m 和它取的那一颗）；主表 `Delta_mm`|staged_r11.py:512 [C32]|合并时，至少两颗过；否则是空|合并程序自己核一次；`check_extra42.py`|留。**次序只看得出在程序里，看不出在文件上**：它和区间一起写盘|
|乙4|计划：W1 到 W4，每颗和合并，区间、状态；C-eval 减 C-train|`MTR_F_MAIN_PRIVATE.tsv`|staged_r11.py:515 [C33]|合并以后；至少一颗过才有这份文件，至少两颗过才有合并行和状态|`check_extra42.py`|留；真记录没跑过|
|乙5|计划：两套独立算法一致|`F_product` 的 `main`、`second`、容差|staged_r11.py:176 [C34]|封存以后|读的当中核 main.py:52 [C35]，验收再核|留；差多少见甲9|
|乙6|计划：原生 Top-1 的 S0、S，ADE 和 FDE|`F_product.native27`；统计文件 `native_top1`|staged_r11.py:437 [C36]|封存以后|ADE 对着日志核；S 的 FDE 没有人重算|留，只有过了的|
|乙7|计划：12a，六格，空的个数、抽签|`F_product.item_12a`；抽签的摘要|staged_r11.py:176 [C34]|封存以后|**六个比值没有第二套算法核过，只核了抽签** independent.py:277 [C37]；验收只看六格在不在。今天在本机用造的数手算过四个（sign、rot），和记录一致；donor 两个没有手算|留；只留比值|
|乙8|登记页 A 部分、投影附加登记：S7，最低 ADE 那一支、Top-1 那一支、换没换、进出六个的个数、K、p、供体、1,000 次重抽；带内个数和 D 的分布、g=0 和零误差的个数、供体池空的窗数|`F_projection`；`MTR_F_PROJECTION_PRIVATE.json`|projection39.py:216 [C21]|封存以后|`check_records42.py` 对着日志只核损失、动作、删除的个数和背后的窗数；**L、K、p 的命中数、换没换、供体、带内各数没有人按数值再核**，读完也不能重算；合并后重做只是把封存的数再合一遍|留；没过检查、投影不算的那一支：241 的 60 窗走过（08）。投影一直算不成的，没跑过，只拿终点误差那份演过|
|乙9|登记页 A4：读法那一句，带 L 的数|同上，`reading_text`|projection39.py:259 [C38]|合并以后，至少两颗过|重做；和登记页的字面由人对|留；两颗过的合并在 241 走过，一颗过今天只在本机用几个函数试过，没有经过正式入口|
|乙10|登记页 B 部分：五个终点汇总，点、窗数、标准误、2,000 次重抽均值|每颗的 `F_endpoint`；合并的 `MTR_F_ENDPOINT_PRIVATE.json`（不含重抽均值）|endpoint40.py:65 [C39]|封存以后；重抽均值读完不能重做|`E_FDE` 对着另一份核，`H_FDE`、`Hdel_FDE` 核在 0 和 `E_FDE` 之间，过了的五个、没过的三个，都看重抽的均值和散布；没有人从原数重算|留。没过的那颗，前三项标着存档，不得和读数一起印|
|乙11|登记页 B3：窗单的摘要，三颗不同就不合并|同上，`order_sha256`|endpoint40.py:79 [C40]|封存以后|验收；合并|留；不同的那一支今天只在本机用几个函数试过：只有终点误差那份记失败，主表不变 endpoint40.py:130 [C41]。真跑时名册次序已在 `index` 里，哪一颗不同，合并先退出 10|
|乙12|登记页 C1：C 的 W1 到 W4，和 F 的差|`C_product`；统计文件 `certificate_pairs`；`MTR_C_STATUS.json`|staged_r11.py:566 [C42]|C 封存以后|`check_records42.py`、`check_extra42.py`|留；缺 C 那一支在 241 的 60 窗走过|
|乙13|计划：12b，整个分布的前后偏差，1、2、3 秒，F 和 C|`F_profile`、`C_profile`|profile39.py:96 [C43]|封存以后|**只核格子的名字、窗数和形式，数值没有人重算**|留；训练那一边不算，要另批|
|乙14|补充六：每窗各臂动没动、能不能换|`F_acted`|staged_r11.py:197 [C44]|封存以后|验收|留|
|乙15|计划：每个动作的 ADE、64 加权、min6 和各自的增益，F 和 C 都留；先 F 后 C，回执分开|`F`、`C` 两份日志；C 的表头写着 F 的摘要|staged_r11.py:112 [C45]|封存以后|验收核格式和次序|留。**这两份配上账本能反推出标签，按标签保管** staged_r11.py:35 [C46]|
|乙16|登记页 A5、B5：不留未来坐标、逐帧误差、单窗终点误差|记录的字段清单|check_records42.py:84 [C47]|封存以后|验收逐个位置核；内存转储关掉 parent41.py:64 [C48]|留；换页（swap）程序不管，见丙4|
|乙17|计划、登记页：每颗只读一次|`ACCESS_<颗>.jsonl`，只能新建一次。第一行是开标签的记录；后面补的行才有又要过几次，以最后一行为准，补行写不进时不停，要看 `.out`；两份在同一块盘上，盘满而进程随后没了，又要过几次就只能写“至少”|seed41.py:68 [C49]|标签打开那一刻起|再开一次就拒绝；**合并后没有程序核它，由人看三份**。退出记录里的 `second_read_requested` 是写死的，不能当证据 mtr_sink40.py:141 [C50]|留|
|乙18|派发：没有标注的窗数、编号对不上的个数|`STATE`、`HANDED` 的 `unannotated`、`unresolved`|seed41.py:182 [C51]|从第一份 `STATE_` 起。进程死在那之前，或 C 重来以后死掉，这一颗就写成 `not known`：先看它较早的 `STATE_`；没有，从另一颗抄并写明，三颗用同一份窗单和标注，两个数相同 labels41.py:175 [C52]|人。没有标注记录的窗进前一个数；有记录而编号对不上的，进后一个数 labels41.py:301 [C53]|留，只在 `admin`，要人带进论文|
|乙19|派发：两例例外、顺序对照那一段要披露|每次合并各写一份 `JOINT_step_<序号>.json`，以最后一份为准：出过 0、2 或 3 的，那一份就是最后一份；放行过缺项的，每一份都是 1，也用最后一份。第一次合并中断时没有 `_01` joint41.py:38 [C54]；放行件|joint41.py:46 [C55]|合并以后|人|留，**但八份成品里都没有**，要人带进论文|
|乙20|派发：每步的用时、内存、退出码|`EXIT_`、`HANDED_`、`JOINT_step_`|parent41.py:106 [C56]|每步结束|人|留；父进程没了就没有 `EXIT_`；死后收尾补写的 `HANDED_` 里没有用时和内存|
|乙21|计划：W2 的净改善、净避免，动了和没动的窗各占多少|`MTR_F_SUPPLEMENT_PRIVATE.tsv`|mtr_sink40.py:31 [C57]|合并以后，至少一颗过|`check_extra42.py` 重做|留；真记录没跑过|
|乙22|计划 §3.1：原生 Top-1 不在保留六个里的窗数，要披露|免标签回执 `PRELABEL_<颗>.json` 的 `F`、`C` 两段，三颗都有 main.py:25 [C58]；过了的颗在 `F_projection` 里再有一份|prelabel41.py:117 [C59]；projection39.py:178 [C60]|**首读前就有**|人，读完两处互相对一下|留；句子由人写|
|乙23|04 号补充登记：重抽矩阵前 2,000 行和冻结版逐元素相同|程序每次照登记的种子另生成一遍，逐个比，不等就停。**它没有打开冻结的那一份**|independent.py:152 [C61]|起跑时|“照这个种子生成的”由程序核；“和冻结版相同”要人对。首读前还没有正式的 `F_statistics`：照登记的种子算出前 2,000 行，按 8 字节整数算摘要，今天在本机算过 [C62]，和冻结版同样格式的摘要比；读完再看 `F_statistics` 里 `resampling` 那个摘要是不是同一个|留|

## 三　程序不写，要人当时记下的

|号|谁要|要记什么|什么时候记，过了就没有|谁记、谁核|
|---|---|---|---|---|
|丙1|派发、看守说明|共用访问日志“开始”一行：时间、用途、主机、目录、窗数、放行件和程序清单和批示的摘要、允许开几次|起 06 之前|我的会话；没有程序核 release41.py:269 [C63]|
|丙2|同上|每颗一行：退出码、结局、又要过几次、不在格子上的窗数、`ACCESS` 和 `HANDED` 的摘要|每颗**结束**以后，没有 `HANDED_` 的也写 [C64]：退出码、用时、内存抄 `EXIT_`，停在哪里抄最后一份 `HOLD_` 和 `ORDER_`，又要过几次抄 `ACCESS_` 最后一行；父进程先没了的，用时和内存抄 `HANDED_`；没有的写“没有”。不在格子上的窗数只印在 `.out` 里 seed41.py:84 [C65]，漏记了可以再抄；两份摘要没有程序算|我的会话|
|丙3|投影附加登记：每处的放行记录确认坐标系 [C66]|一句话：以目标车在预测时刻的位置和朝向为坐标系，前两维是米|**首读批示里。** 放行件没有这一格，也不收多出来的字段 release41.py:64 [C67]；程序在第 26 步逐窗核坐标|负责人或统筹写进批示|
|丙4|登记页 A5|主机的换页开着没有；开着就写明真值可能进换页|起 06 之前|我的会话，记进开始那一行|
|丙5|04 号补充登记 [C68]；登记页 A5 [C69]|登记页那一条，241 的 60 窗已经满足。04 号那一条，干跑是三段拼起来的：真账本预跑不落盘、不合并；60 窗走到底；全规模走到底的是第一版。**算不算数，要统筹说一句**|首读批准之前|统筹|
|丙6|分析合同 R3|正控用哪一份、谁认的。放行件没有这一格|首读批准之前|统筹；上次交付写的是引用 Wayformer 首读那一份|
|丙7|04 号补充登记第 8 节第 7 条 [C70]|读完之前没有放行 ML 课用 241 上的 WOMD 数据，一句话带日期|开始和读完各一次|负责人或统筹|
|丙8|计划、投影附加登记：两颗过时，每张表都写“三颗里两颗过” [C71]；没过的印成“archived, not interpreted”|主表、统计文件、偏差文件都没有这一句，投影和终点那两份有|出表的时候|出表的人|
|丙9|登记页 A2、A4、B4、C2；计划；04 号补充登记|程序不写的句子：读法不可用的理由；C 一侧哪些不可用、12a 供体比值连界也不给、不得说两种打包一致；K 那一句（带种子范围）；p 那一栏的固定说明；终点表的四种写法；S7 是架构次要站点、不算独立重复；12a 每个动作集一句，12b 合并读法在训练一边没算之前写 NA；N6 减 M1、M2 减 C-eval 的读法，两个水平不一致就标明；“在 WOMD 场景折内重新标定、重新拟合”，不说迁移；场景带都假定场景独立；每张表头写水平|写论文的时候|写论文的人，逐句对登记页|
|丙10|计划；派发|误差半径没有算，为什么；噪声另开一次标签，两次都披露；停下以后在同一次访问里重算过没有|首读交付里|我的会话|
|丙11|看守说明|起跑前的机器状况：负载、读盘、空间、内存|起 06 之前|我的会话|
|丙12|补充一|负责人每次回话的原话，和 `ORDER` 文件放在一起|回话的时候|我的会话；程序不核是不是负责人本人|
|丙13|计划 [C72]|资格过滤和预处理剔除的个数和理由。这次的程序里有 5,867 个场景和 5,858 窗两个总数 prelabel41.py:29 [C73]，看得出差 9 个，看不出理由，也没有更前面那道过滤的个数|首读交付里，从早先的资格回执抄，写明回执的摘要。回执不在本机|我的会话|

## 四　原料会留下、程序还没有的

都不用标签，读完再写也来得及。先写好、先在造的数上试过更稳，因为读完再写程序，写的人已经看得到数。每一个后写的程序都要照小格规则：四窗以下只写个数。

|号|谁要|是什么|原料在哪里|
|---|---|---|---|
|丁1|投影附加登记：参考值由脚本从绑定摘要的文件读出并留日志，不手抄 [C74]。论文其余的数照同样办法，是我们加的|**导出程序**：主表、终点表、投影那一行、丙9 那些句子要的数|最后一份 `JOINT_step_` 指的那个文件夹，八份；一颗都没过时六份。丙9 里 N6 减 M1、M2 减 C-eval 两句的数不在这八份里 dual.py:7 [C75]，照丁2 取|
|丁2|**登记页 C2、04 号补充登记：各描述臂在 F 账本上相对 C-eval 的增量，每颗和合并，95% 的带。这是登记读数，不是可选项** [C76]|C(F0)、CG、N1 到 N5、S_donor、M1、M2、N6-1se 各自减 C-eval；加上 N6 减 M1、M2 减 C-eval、N6 减 M2、N6-1se 减 N6。前两对的合并量另列 98.75% 的带|`F_statistics`。**合并的八份里一个数都没有**。哪一颗的 `F_statistics` 是放行缺着的，它这些数以后补不出|
|丁3|登记页 C1：N6-1se 在 C 一侧的值、和 N6 的差；每颗有几窗 N6-1se 动了而 N6 没动，零也要报 [C77]|只要有一窗，这一颗就没有 C 一侧的 N6-1se 值，写不可用。验收只在不为零时印 check_records42.py:541 [C78]：`CHECK` 第一行写着 `gate passed`、F 写 ACCEPTED、又没有这一行，三样都对才是零。写着 `gate failed` 的那一颗没有拟合，写“不适用”；`F_acted` 或 `F_statistics` 缺了，F 是 REFUSED，也不能当作零|`C_product`、`F_acted`|
|丁4|登记页 C3：各臂、符号、旋转的界|每颗一个均值，写明是界。校正类各臂的原数已经有：免标签回执里的 `S0_F_to_C_mm` 均值 prelabel41.py:119 [C79]，增量和两臂之差取它的两倍。没有程序的是符号、旋转和 S_donor|F、C 两本账本，加 `F_statistics` 的选择。S_donor 另要无标签的历史输入（算车速，定供体是哪一窗）、`F_acted`，和甲1 那一列|
|丁5|登记页 C3：两本账本 S0 选的编号不同的有几窗、六个不同的有几窗；计划：两种打包之间 Top-1 换了几个，连概率差|几个个数。**首读前就能算**|F、C 两本账本|
|丁6|登记页 C3：12a 在 C 一侧的分母|两个动作集|`C` 日志|
|丁7|计划：C 一侧的 H、Hdel、可加性、theta、不靠标注的描述行、排名、转移、64 加权、minADE；坐标差的处置|汇总。靠标注的 38 行拿不到，见甲10|`C` 日志；`boundary` 另要无标签的场景清单|
|丁8|计划：第 7 项跨种子转移、第 11 项偏相关、第 8 项的档、有资格窗上的条件均值|连同：小格排除了几窗、缺的种子对逐一列出、NA 的读法缺了几个输入|三颗的 `F` 日志；靠标注算的几行，日志里算不出来，从 `F_statistics` 的 `table` 取|
|丁9|补充六、补充一：W2 拆成四类的表；按速度、按投影分三档的表|两张表；**分档的界还没有定**|`F_product`、`F_acted`、`F_decision` check_records42.py:76 [C80]、无标签输入里的速度|
|丁10|论文常用的一行：原生 minADE@6、64 加权 ADE|两个均值|`F` 日志里每窗第一行|
|丁11|计划：顺序对照在 C 一侧的成对比较|一张表|`F`、`C` 日志|
|丁12|计划：训练那一边的偏差|不在这次读取里，要另批|—|

## 五　几份文件之间对不上的地方

1. **登记页 C3 说那些界不用标签；S_donor 那一条办不到**（甲1）。
2. 投影附加登记要放行记录确认坐标系；放行件没有这一格（丙3）。
3. 04 号补充登记写“中途失败即停，不改代码重跑” [C81]；现在的办法是停住等人，可以在同一次访问里用同样的程序重算。没有改代码，场景文件也不再打开。停在标注文件那一步时，回 `stage` 会把标注文件再读一遍 labels41.py:293 [C82]，算同一次访问，`ACCESS_` 里的次数加一。**交付里照实写**（丙10）。
4. 04 号补充登记把“以后三十帧有效”放在读取当中筛；现在的程序不筛，5,858 窗是定好的，有一窗不合就整颗拒绝（走查表二-5）。
5. 04 号补充登记和计划要噪声各项的闸都签收、预测都封存以后，才读任何一颗的真值，并且同一次读取。**这一条已经定过，不用再问**：补充件三写明，负责人 12 月 11 日定了噪声不挡主账首读，主线一次、噪声一次 [C83]。两次都要披露（丙10）。
6. 登记页的 `projection39.py` 和 `endpoint40.py` 里还留着“还没有签”的旧注释 projection39.py:5 [C84]。登记页绑的就是这两个摘要，不能改，也不影响计算。
7. 分析合同 R3 写的是 NDPNet 和 DenseTNT；它单独要求的几样（有资格窗的条件均值、正控）管不管 MTR，没有写（丙6、丁8）。
8. **放行草稿的条件 1、2 写“父进程”，现在的程序里做这两件事的是这一颗自己的进程**：`parent41.py` 只等，不调用 `finish()`，也不结束它 seed41.py:287 [C85]。负责人对缺项回了 `accept`、再对验收回一次 `accept`，这一颗会带着缺项交接并结束，和条件 1 的字面不同。这五条由程序逐字核对 release41.py:258 [C86]，只改草稿会被拒。

## 六　办完才能放行的

1. **甲1 定一句。** 办法一：每颗在 `F_statistics` 里多存一列序号。要改三处：`staged_r11.py` 存的一行，`check_records42.py` 认名字的一行，`SHAPES42.txt` 加一行列数。**漏了第三处，每一颗过了检查的种子都会在验收时被拒** SHAPES42.txt:755 [C87]。新列的名字不能带数字，表头 `arms` 那句说明一个字不能动，否则同样被拒。代价：重跑本机的测试和 241 的 60 窗，草稿换三个程序摘要；出草稿的脚本现在要求程序和真账本预跑那一次完全相同 [C88]，要跟着改，并在放行件里写明预跑用的是上一版。新程序在真账本上的那一遍不用另跑：正式的 `prelabel` 本来就要在开标签之前把它跑完。办法二：不改程序，改用“所有合法替换里最大的那个位移”算一个更松的界，并写明和登记页的字面不同。我建议办法一：登记页是签过的，这一列读完就没有了。
2. **甲3、甲4、甲10 各确认一句**：论文不印 minFDE@6；“进出六个”只要个数；C 一侧不要靠标注的那 38 行。
3. **批示里带四句**：坐标系（丙3）；干跑算不算数（丙5）；正控用哪一份（丙6）；条件 1、2 的“父进程”指这一颗自己的进程，负责人用 `accept` 放行的缺项算已经处理，可以交接（第五节第 8 条）。
4. **起 06 之前**由我记下：开始那一行、换页、机器状况（丙1、丙4、丙11）。
5. 丁1、丁2、丁3、丁5 建议在首读前写好；其余读完再写。乙23 的摘要在首读前对一次。
6. 走查表第八节那几条。

```claims
C01 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\RULING_20261224_1317.txt | 8 | contains "登记和论文要的每一项，由哪一行写出"
C02 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\EVIDENCE_NDP_T1_FINAL01_20261224.md | fa976e1f8c9ac97987576e6c1a472cf187f5a3f9de06c180c1e8cefb93d8f036
C03 | sha | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 6d87b6c79d0abfd6946aeecab82b5e5f86642babc92edeec12beca97ce697c95
C04 | sha | T5\cl1340_signatures_womd_pages\SIGNATURE_RECORD_MTR_NDPNET_WOMD_20261223.md | 082df4f1d2ed953b91dde31d87a3d3c74a3e02881118ac74601e908eedbfca8b
C05 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C06 | sha | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b
C07 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C08 | line | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 150 | contains "that would be a second use of the labels, needs the owner's separate approval"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 444 | contains "keep(out,private,'F_decision',lambda:decision42.record(out,z,scored))"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\fit29\cl298_core.py | 443 | contains "s_choice=jS, donor_choice=jD, checks=chk,"
C11 | line | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 166 | contains "the donor scene's chosen replacement"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\decision42.py | 64 | contains "def record(out, z, box):"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 225 | contains "def unfinished(out):"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\check_records42.py | 674 | contains "held.append('F_decision: absent, the three quantities per window were not kept')"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\decision42.py | 55 | contains "box['fault'] = type(e).__name__"
C16 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\WATCH_MTR_WOMD_FIRST_READ_20261224_r2.md | 190 | contains "等三颗都读完再找"
C17 | line | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 53 | contains "printed with the switch and membership split"
C18 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\projection39.py | 169 | contains """"Raw-ID changes over all deletions."
C19 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\fit29\native.py | 133 | contains "if not gate['pass']:return NS(gate=gate,archive=stats)"
C20 | line | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 157 | contains "They are not computed. No certificate-side computation"
C21 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\projection39.py | 216 | contains "doc.update(point=point, companion=companion, intervals=intervals, replicates=replicates,"
C22 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 185 | contains "main=g.duals[0],second=g.duals[1])"
C23 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\fit29\items18_k31.py | 93 | contains "if selected_ids is not None:"
C24 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291 | contains "CausalAgents remains exploratory"
C25 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 299 | contains "Report every seed's outcome"
C26 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 442 | contains "keep(out,private,'F_statistics',lambda:statistics_record(out,z))"
C27 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\check_records42.py | 476 | contains "is not that of the F journal"
C28 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 187 | contains "def statistics_record(out,z):"
C29 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\mtr_sink40.py | 124 | contains "for key, build in (('statistics', lambda: fields31.record(result, paired)),"
C30 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\check_records42.py | 467 | contains "def statistics("
C31 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 389 | contains "任何终点的带与状态算出之前算出并记录"
C32 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 512 | contains "d=fsum(means)/len(ok)*.01 if len(ok)>=2 else None"
C33 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 515 | contains "report=joint.summarize(products,{s:ids for s in three.SEEDS},errors,draws)"
C34 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 176 | contains "def product_record(out,draws):"
C35 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\fit29\main.py | 52 | contains "z.independent=independent.review(rows,independent_inputs,z,seed,draws,train,*tolerances)"
C36 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 437 | contains "native27=z.native27 if passed else None,executed=z.executed29 if passed else None,"
C37 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\fit29\independent.py | 277 | contains "check(list(donor_draws(keys,lex,j0,speeds,seed))==result.placebo[1])"
C38 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\projection39.py | 259 | contains "t['reading_text'] = ' '.join(x for x in (line, t['qualifier_text'], t['label']) if x)"
C39 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\endpoint40.py | 65 | contains "def seed(number, ids, held, M, fit=None):"
C40 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\endpoint40.py | 79 | contains "doc.update(windows=n, order_sha256=C.ids_digest(ids), cells=cells, columns=list(cells)"
C41 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\endpoint40.py | 130 | contains "category='window_lists_differ'"
C42 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 566 | contains "tables[s]=compare(f,c,draws,None)"
C43 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\profile39.py | 96 | contains "doc.update(cells=cells(rows, M), windows=n, a0_missing=sum(r[1] < 0 for r in rows),"
C44 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 197 | contains "def acted_record(out,z):"
C45 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 112 | contains "def row(self,m,a,y,order,cv_mm,selected=None,locked=None):"
C46 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 35 | contains "back the whole future of a window"
C47 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\check_records42.py | 84 | contains "SHAPES = set((HERE / 'SHAPES42.txt').read_text('utf-8')"
C48 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\parent41.py | 64 | contains "resource.setrlimit(resource.RLIMIT_CORE, (0, 0))"
C49 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 68 | contains "put(r.path('ACCESS', self.seed), wire(dict("
C50 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\mtr_sink40.py | 141 | contains "second_read_requested=False, at_ns=int(clock()))"
C51 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 182 | contains "unannotated=self.truth.unannotated, unresolved=self.truth.unresolved,"
C52 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 175 | contains "the same for the three seeds"
C53 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 301 | contains "good, bad = found.setdefault(m.scenario_id, (set(), set()))"
C54 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\joint41.py | 38 | contains "k = 1 + sum(1 for _ in r.joint.iterdir())"
C55 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\joint41.py | 46 | contains "disclosures=rel.doc['disclosures'], order_control=rel.doc['order_control'],"
C56 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\parent41.py | 106 | contains "put(r.admin / ('EXIT_%s.json' % name)"
C57 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\mtr_sink40.py | 31 | contains "NAMES = dict(primary='MTR_F_MAIN_PRIVATE.tsv', supplement='MTR_F_SUPPLEMENT_PRIVATE.tsv',"
C58 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\fit29\main.py | 25 | contains "return dict(zip(('actions','tied','outside','S0_outside'"
C59 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\prelabel41.py | 117 | contains "context_difference_within_tolerance=True"
C60 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\projection39.py | 178 | contains "S0_top1_outside_its_six=dict(windows=sum(bool(r.top_outside[0]) for r in rows)))"
C61 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\fit29\independent.py | 152 | contains "check(np.array_equal(rows[start:start+100],rng.integers(0,n,size=(100,n))))"
C62 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\scratch_1224\walk\judge\out\digest_of_draws.txt | 2 | contains "ddae706c7c39acf47e81da9c3f106fd9bc6113f144f8003f7e0a2561cca4937d"
C63 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\release41.py | 269 | contains "it lies on the PC; no program opens it"
C64 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\RELEASE_DRAFT_MTR_WOMD_20261224.json | 1 | contains ""access_log":"
C65 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 84 | contains "labels scanned"
C66 | line | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 66 | contains "Each site's release record confirms this"
C67 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\release41.py | 64 | contains "KEYS = {'kind', 'version', 'mode'"
C68 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 553 | contains "用替身真值把读取真值的那个入口从头到尾干跑一次"
C69 | line | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 62 | contains "the code is run through the formal entry on synthetic data to the three-seed joint status "complete""
C70 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 561 | contains "在主研究完成 WOMD 评估真值的读取之前，用户不放行 ML 课使用 241 上的任何 WOMD 数据"
C71 | line | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 146 | contains "With exactly two, every table and sentence showing combined results carries"
C72 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 273 | contains "Preserve qualification and native preprocessing exclusions with reason counts"
C73 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\prelabel41.py | 29 | contains "SCENES = 5867"
C74 | line | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 177 | contains "Read by script from hash-bound files and logged; none is typed by hand."
C75 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\fit29\dual.py | 7 | contains "COLUMNS="
C76 | line | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 158 | contains "The formal-ledger values of these arms and of item 12a are the registered readings"
C77 | line | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 152 | contains "The number of such scenes is reported per seed"
C78 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\check_records42.py | 541 | contains "N6-1se acts in %d windows where N6 does not"
C79 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\prelabel41.py | 119 | contains "S0_F_to_C_mm=shift.document()"
C80 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\check_records42.py | 76 | contains "F_decision=['projection', 'residual_N6_mm', 'residual_S_mm', 'replaceable', 'axis', 'fold'])"
C81 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 559 | contains "中途失败即停，不改代码重跑"
C82 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 293 | contains "if self.asks > 1:"
C83 | line | T5\cl1334_first_read_fields\REPLY03_MTR_WOMD_FIRST_READ_20261222.md | 16 | contains "噪声对照不挡主账首读"
C84 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\projection39.py | 5 | contains "(275fcb66 when this was written; not signed yet)"
C85 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 287 | contains "self.finish(out, spare=bool(self.r.spare) and tries % 2 == 1)"
C86 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\release41.py | 258 | contains "need(same(d['conditions'], CONDITIONS), 'conditions')"
C87 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\SHAPES42.txt | 755 | contains "F_statistics	arrays	list of 15"
C88 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\make_draft42.py | 19 | contains "the_pass_ran_with_other_programs"
N01 | nocode | 分级与范围说明
```
