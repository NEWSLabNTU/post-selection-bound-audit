# nuPlan 交接｜08 原号行政核对与 Wayformer 评分程序盘点（修订二）

Tier 1 - 若误把观察退出当比较通过，或把合成当作实装，会误排后续。按原号原件补正，不发生新增实验 [C88]。
Action: none
台北 2026-12-26 14:54。仅本机静读，数据时点另列。本文不授权评分、补跑或改变任何口径 [C04][C88]。

本稿取代未过门禁的原稿，原稿和首次拒绝记录保留。按补条增列测试来源及同号新回执，原评分顺序、方法和口径不变 [C104][C105][C106][C107]。

## 1　118 开发账双退、双回读，全量比较已退出，查因进行中

原单为种子 20261008，两项各一次。原岗的生产及接续链未被本岗接管。日期除注明外均为 2026 年 12 月 26 日台北时间。按放行件第13、14及35、36行与回执逐件相对 [C01][C02][C12][C15][C100]。

|作业及作业摘要前缀|原生产起止|生产退出|回读原退出|账本索引摘要前缀|
|---|---|---|---|---|
|prod_formal_s08 · 2bb62b00d0cd|25 日 21:50:56 至 01:20:54|0|01:36:43 码 0|a477d4be81d4 [C12][C15]|
|prod_certificate_s08 · 511899aa3164|01:20:54 至 14:07:44|0|14:19:18 码 0|f28e461a1691 [C12][C15]|

14:10:52 的生产观察第8–13、16、22行记录两本各 2,563,170 动作，complete 为真，missing 为 0，labels_read 为假。最后一条生产进度不是终值。此观察时证书回读尚无退出记录。两本回读取自后一观察第11–12行，本岗未重新打开账本或复算内容 [C12][C15][C100]。

14:19:58 出现 full start。14:31:59 仍见原 after_prod_s08 与 full_compare_r2 进程，第23–30行是八条自检。CHAIN_COMPLETE 属于生产，AFTER08_END 和 SSH_EXIT 属于查看。该时点尚不能认定比较完成 [C12][C15][C100]。

新回执的观察时间为台北 14:52:13。第12–17、35–36行显示两次回读仍为原码，全比于 14:38:26 退出 0。比对两端索引摘要与上表各自一致，正式批 128，证书批 1，共 2,915 窗、2,563,170 动作，未读标签。程序退出成功不等于差异未超线 [C12][C109][C114]。

|全比范围|超过 1 毫米的动作数|另列变化|
|---|---:|---|
|全 64 候选|2,238|原链同刻列入查因 2,238 [C109][C114]|
|保留六路|139|集合变化 5，次序变化 20 [C109][C114]|
|首选|36|同编号超线 30，首选变化 6，首选在保留集外为 0 [C109][C114]|

三种口径不相加，不能用编号变化代替位移超线。第71–78行显示 14:38:26 查因开始，14:51:43 计划退出 0，14:51:57 首分片 PART_00 退出 0，同秒 PART_01 开始，列入 245、配套 490，观察时可见查因进程。等原链余片、合并、查因判定和实际退出。首次检查结果不能代替本次全比查因。无新增指令或接管，未见下次人工检查确时。06、07 填签已收，判定与评分共四项仍各候批 [C04][C10][C49][C109][C112][C114]。

## 2　Wayformer 评分前的边界

交接第69、108行是盘点任务来源。按本岗根、exec、score_gates 三处顶层名称查 Wayformer、WF、盘点、inventory，命中同尾 nowfill 等非盘点件，未定位到完整旧稿。这里新列源码覆盖，不宣称所有位置均无旧稿 [C49][C92]。

三颗正式无标签账已到 241，各 4,817 窗、4,975,485 动作。W5 原 FAIL 保留，系统调用补证限 06 的 100 开发窗。三账核收不证明已套用或已接标签。原第 13 项边界及接标签待决沿交接。未打开任何数据、私表、账本、受限目录或评分结果 [C08][C09][C49][C88]。

**可比限度。** 点名资料未附 AutoBot 关闭格逐表原版、Wayformer 原主表全套签署条文及其逐项对应表。下表按已点名交接及补充登记所引用的主分析、源码表名定位，不能据此认证原表穷尽或版本等同。AutoBot 可比处包括原生两菜单、供体抽样与日权、方向分档和原误差对照。两架构窗标识不同，不能配对抽号，开发近似切点也不是本格估计。原生相对量仅作背景，不恢复撤回的旧终点 [C49][C18][C17][C51][C52][C88]。

真实评分前尚需原权限与受托服务接入。按三颗共同键序交出账摘要、物理动作身份、六路原序概率、S 与 N6 实际出手、所选行或步长、去门可用性、校准与对照臂、第一轮策略、速度、全日名册和暴露标志。adapter.prepare 135–151 绑定逐颗账、窗及开发参照。Host 构造第10–36行接收可信日表与摘要、各包、覆盖比对与实投影、全名册、暴露字节及摘要。覆盖核键、每窗 30 位、城市与日数。合成名册及模拟入口不能代替这些实参 [C62][C61][C50][C66][C67][C68]。

## 3　原主表和可比项目

以下各行共用同一评分进程。每窗按原键一次送入三颗预测、同中心目标、原掩码与原因。先让原主流程消费，再取同次只读引用。前 30 帧六路按原概率取首个最大，距离转毫米。无效保留原因。下表各主项在主件落定前计算，落定后由受托端按原主件回执核身份、状态及覆盖。本机程序缺实际受托读取、提交和核回服务 [C50][C53][C56][C61][C72][C58]。

|原表或分项|输入、算术和接口|仍需核实或衔接|
|---|---|---|
|覆盖、损耗、主件表头|join22 第11–37、91–113行，资格、原掩码和同序三颗，分城市和接入后故障。fullpass 第14–22、51–94行给全动作三 ADE，原生不动、删除、合法单换分开|实投影与资格、缺失和抑制均须保持原支持 [C50][C53]|
|三项主差|postlabel_analysis 第11–22行与 fullpass 第81–88行。校准减 N6、N6 减 S、校准减 S，均以误差相减，正向表示改善。逐颗日等权与同日三颗合并，城市分层日带和车号日期双向带|核原开发参照和同日资格，读回不得把差名当作误差相减的字面次序 [C63][C53][C54][C62]|
|匹配、分配与均匀替换|N6、S 各对本系统和本录制匹配臂共四项，另两项分配差，S 对 A-S 用实际开门窗全部合法单换平均，关门沿校准。匹配表另列请求、短缺、交集和偏离|接实配额、匹配索引、合法菜单，缺配不视为弃权 [C51][C62][C63]|
|其余两项及上下文|M1 减 N6、校准减 M2。points 第82行起另给原生相对量、O11 残差、O3 门和一标准误、O16 池、O19 计数、出手率及日影响|保留 N6 开发择优限制，M2 不冒充供体轨迹或主效应 [C51][C54][C63][C18]|
|四个 θ 与 P7|θ1、θ2 为不动与均匀删除各减入选删除。θ3、θ4 为同槽平均单换及对应删除各减入选直接单换。P7 第263–292行另报 P_del、G_direct、H_cv、H_cv_tau0、强制直接换和 R_swap|依赖原第一轮输出，缺策略单列，强制项作诊断。P7 与 θ 不互代 [C57][C62][C63]|
|P_diff、实际 J、速度、O10|strata 第136–162行，前两种五档交 L 三档及边际，实际 J 只作描述。速度按原档。报 J、校准差、两策略差和出手率，前两表另列 H。O10 报难度与 J 秩相关|接原切点、分格数、速度缺失和抑制。未查看 P_diff 实值 [C52]|
|B1、B2、B3|逐对 H 原始及调整秩相关与格内汇总，实际出手对 J 或难度的加权 AUC，H 对 J 或 L 的秩相关|按可替换支持和排除数核回，不混成补充的跨颗照搬 [C52][C18]|
|A13、暴露|完整名册、连通块、开发与训练见过标志，θ 分组、正向比例和稳健点值，暴露边际、联合计数、宽严排除|未明与未见分开，绑定真实名册及暴露来源 [C55][C60][C61]|
|S3|同窗输入、原生首选及最优模态方向、速度和异日池，由 same_pass 第76–116行归约|保留原独立流及暂停状态，不能替代补充供体比 [C69][C87][C18]|

主件边界采用 after_host22 第7–17行，先完成主件，再由外部提交并确认。无成功回执不进后项。随后 predictions22 用未舍入主表验证四项预判，choice_r2 第46–84、144–156行按 S 单出、共同出手、N6 单出分账，列 B_S、D_I、G_U 与共同出手配对带，原位核 W2。合成链中的模拟回执不能代替受托私存 [C58][C59][C64][C66][C80]。

两条 nuPlan 文稿都按连续修正理解 N6。开门取校准输出加有符号修正，代码存的是待减步长，关门仍在校准输出。N6 没有换入序号。N6 起点逐替换增益待本人决定，本件不加项 [C19][C04][C56][C76]。

SUPERSEDED-OK after_host22.py 同目录 after_host22_test.py 第19行按固定摘要加载前者。测试验证主件提交与后处理的先后关系，不替代被测实现 [C58][C108][C112]。

实现和测试分别列证。C58 第7–17行完成主件、调用受托提交并核回执后才调用预判。C108 第1–20行列出成功、可选项故障、提交故障三种合成分支，第11行先核摘要，第19行加载 C58。两件仅静核，未执行或导入，测试文本不证明实读、实存或测试已在本轮通过 [C58][C108][C112]。

## 4　三份已登记补充的同次接口

按计划分别保留登记时序、用途和待批范围，不从本机合成倒推实际外部登记、读回时刻或无预览。以下均为补充分析，非登记终点。主件前 Capture 经原 push 顺序留必要只读引用及缺失码，主件成功并核完预判和共同出手后，在同一进程计算。失败记录到该项及依赖，结束清引用，不重读 [C18][C17][C16][C72][C73]。

|计划及表|同次所需输入与现有实现|读回及缺口|
|---|---|---|
|v2 第2节四组|逐原生动作三 ADE，逐合法替换校准首选 ADE，原生首选前 30 帧平方和，六臂各三 ADE 与末帧首选误差。sections 第48行起按 C+(V−P)，S 开门沿所选行的六路概率，关门沿校准。去门、M1、M2 分臂|retain_r2 第86行起按包与主件摘要、窗序、动作数、行形状及原因分四组写并核文件身份、流摘要、缺失。需另批留存、受托专属句柄、真实回执与独立读回，不能由合成代签 [C18][C76][C74][C73]|
|v2 第3节原生两菜单|有效窗，异车日同速度层，原生正误差供体近邻，有放回同抽 20 次，分别重选不动与单换、不动六路。按真实与供体各自支持给均值比、差与两带，三比算术平均另列点值|原始方向需同次保留。旧版走 donor_r5，联合版 flow 第55–61行接 three.run，禁重复抽号。真实支持和日签名待接 [C18][C70][C81][C85][C65]|
|v2 第4节次要误差|概率加权 ADE、minADE6、末帧 FDE 各报校准减 N6、N6 减 S、各指标原生菜单独立最优改善。post 第118–139行用临时逐动作 FDE|四组长期量不含逐动作 FDE，不能事后凭 ADE 赢家补算 [C18][C72][C76]|
|v2 第5、6节照搬|按物理换出槽与对象、换入对象对齐，正峰按原规则破并列，保留目标负收益。六方向及目标 H、三目标入向 T、窗间与窗内秩、同选与弃权、主 m 分类、五项拆分及三自身核对。link 第29–53行交给 transfer 与 join|合成展示六向、三 T 接口，scale 为空，须核开发 07 全精度 m 来源，缺则分类缺失。未逐项重验秩、并列和拆分。两带复用签名，不平均端点 [C18][C70][C71][C73][C80]|
|校准 v1 第2节|校准不动与所有合法单换，含关门窗。Cal2 取实出手、所选行与校准误差。报 H_C、W1 占比、开关门贡献及强制替换 AM 点值，分开未出手机会、强换代价和选择差|保留负强换值，核同支持 W1 和分解，不增逐窗 M 留存 [C17][C84][C81]|
|校准 v1 第3、6节|同一供体编号与原生方向，改用本窗校准误差定幅，伪目标 C−J(C)u，重选校准菜单。核原两列逐字节不变，三菜单 H′ 按颗、键序、有效性和原因绑定|means 第66行起提供写后读回，合成九份。真实许可、受托句柄、私域回执未接，不留逐抽值或供体身份 [C17][C85][C81][C82][C83]|
|校准 v1 第4、5节|原生误差 60 维余弦。窗数等分与固定近似切点分别做，含无定义、不可替换。条件均值与全体组外补零贡献分列。机会分母为 0 时比值缺失，仍保留有符号贡献|cosine4 接同一版照搬行，按方向恢复 T，原签名复用，额外签名独立。仅见合成联接，逐窗余弦不落盘 [C17][C80][C81][C86]|
|最后增补第一项|固定 S 实出手和同 20 抽。在 three 第185–208行逐抽损失尚在内存时，需另归约排除不动的最大改善，可负，校准误差为 0 仍算。给 AM′、两组 H′_C 贡献及 AM′ 对 AM 均值比点值|当前函数把不动纳入最优后只返均值，无法反推强换值。未见该增补接入所查联合版。不新增逐窗量 [C16][C85][C81]|
|最后增补第二项|固定每对双向物理赢家及弃权，用两颗原生误差和两颗对两个动作的位移求四个混合差，分出有符号误差项与响应项。核和及正部界，三对和合并两带、两种分档贡献点值|需在原轨迹和赢家仍在内存时完成。标量损失表和 H′ 均值不能还原混合轨迹。所查 flow 第112–125行止于校准与余弦，未见两增补接入。不得外推其他域 [C16][C81][C86]|

原合成证据按版分开。all_pc 走 roundtrip_r3、retain_r2 和原 link。joint_check 再接 sections 与 joint_sections，记录主件、共同出手保持和两处故障隔离。integrate 在该版上用 transfer_tap 和三菜单接头，三颗各 101 合成窗，九份均值文件与两版分档走通。只静核原源码与说明，未调用这些入口。无实际服务、真实读回、全规模内存占用或最后增补联调结论 [C70][C71][C75][C78][C77][C79][C80][C83]。

## 5　第 0 步、前提与工具记录

修订前提为补条及旁证，填时后摘要及末行通过，七件绑定相符，未见实证矛盾。首稿与拒件是沿革。新增前提按第 1 节的观察与第 3 节的实现分别引用。核对计划、命令头扫描及补核原始输出另附。原目录底单及记录相对旧稿，新目录以本稿为准 [C104][C105][C106][C107][C108][C109][C110][C111][C112][C113][C114]。

补核手工作业范围另含按名查看新增行政回执汇总、later26 打印原值并比对两侧摘要及动作总数、原稿另存与门禁。未改写历史件。首拒是同名前缀匹配，测试与原实现的用途已分列，未以更换工具消除拒绝 [C107][C108][C109][C112][C113][C114]。

派发及旁证填时后摘要相合，末行 PASS。16 项绑定逐件同摘要，另核两组回执与两技能。前次仅观察到证书生产，本次已见后续回执，时点不同。未发现与本次派发理由相反的证据。验收范围和原预期先记于 PLAN26，文本分界为人工核读，不添加实验或改动检查项 [C88][C89][C90][C91][C92][C27]。

原始扫描底单见 records/scope_r2.txt，原件号与下列 claims 一致，C97 起为另附记录。前提按正文各行标签归属，1 用 C01、C02、C10、C12、C15，2 用 C08、C09、C49 和 C92，3、4 用 C16 至 C19、C50 至 C87 的具名部分。C04、C05、C41 为交接背景，C27、C88、C89 为规范和范围，C90 起为工具与原记录。合成链部分依赖只按入口所列绑定识别，不宣称复核全部依赖。未列出的主表原件、关闭格材料和真实权限件不扩搜。缺后续文件的按名清单见 read26 与修正版 scope26 的目录循环，无新增 SSH [C92][C99][C100]。

首版 scope26 退出 1，原放行件第4行同时列两作业名而无摘要，首匹配取不到值。原记录保留。只打印原值后改取同件 exec 行，改输出名，原判据与回执不变。同件一次重跑退出 0，作业身份、生产、回读与三份合成记录来源核符。修正版取代首版未完成的核对 [C97][C98][C99][C100][C101][C102][C103]。

SUPERSEDED-OK scope26.py 首次工具退出留证，实际核对用 scope26_r2.py [C97][C99]。
SUPERSEDED-OK scope.txt 首次输出保留，结论只引修正版输出 [C98][C100]。

Codex 破坏性命令扫描原样附在 C100 末五行。来源是本轮会话手工摘录去重命令头和本机脚本文本，不是完整历史会话抓取。扫描命中来自扫描表达式自身第95行的备选词，未当作空输出。手补未覆盖的工具实参和后续动作包括原件查看、登记与源码逐段显示、raw26 原值打印、另名草稿和本目录回执、既定门禁及摘要。未对已有输入写入，未在服务器执行动作。门禁按既有设计核绑定件及同源文件名 [C99][C100][C101][C93][C94][C95][C96][N01]。

```claims
C01 | sha | T5\cl1346_mtr_nuplan08_release_20261225\RELEASE_MTR_NUPLAN08_PRODUCTION_20261225.md | eb1247cbccad9b486565b18201a64902b3771ace05ee50a2b32c7a95c5cbd616
C02 | sha | T5\cl1346_mtr_nuplan08_release_20261225\CLAIMS_RELEASE_MTR_NUPLAN08_PRODUCTION_20261225.txt | dc4768fcf3801ca9d5c3d39afb204d8b597e83bf21d36e2c083b95f095522396
C04 | sha | T5\cl_mainline_coord_resume_20261226\takeover\COORDINATOR_UPDATE_20261226_r3.md | 56164e499ec9390d85a9f1df90bef5f8181fd9b03bab355f40ca04bc9f8e9a27
C05 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_COORDINATOR_UPDATE_20261226_r3.txt | 59d65a7f699629ac7267fa28fdba0b4227d313269208898292337b688e4e7cd1
C08 | sha | T5\cl1331_wf_nuplan_142\exec\REPORT_WF_NUPLAN_142_20261225.md | 39c07f8c25881fa5c70d2f232b4733930af3eacb32e8ff38b1db67c7860aa012
C09 | sha | T5\cl1331_wf_nuplan_142\exec\REPORT_WF_NUPLAN_142_SUPP01_W5_20261226.md | a640a1bdefa9c43bf12e4acbac08501d98e7a6315e3e649bc0e5319e3acf59ef
C10 | sha | T5\cl1332_mtr_nuplan_118\exec\REPORT_MTR_NUPLAN_DEV_PREP_20261225.md | 29b6448e70a2f15e63d5b03917f9922bb6342a7e0ead32ac74fb9d10ea43b1b3
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_cert08_after_26141049.txt | a95db40c64740ae6fae8b07d1f41547475a0fccecb2e949473742334062ba119
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_after08_w26143149.txt | e2b13575680ea011f132bd9cc63dade8f15a9eadd1ea5b9fc8a4a824fb66a7dd
C16 | sha | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_FINAL_ADDENDUM_v1.md | 873548c3064853986f7ad090ef6ecaa755053e2717e31693e1f36aff376e002a
C17 | sha | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_CALIBRATION_COSINE_v1.md | e4a3204dc89338b5938cb5f4253dca81e7bcecba11626a1486dcdaeec301cf10
C18 | sha | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_SUPPLEMENT_v2.md | d00fde9356f3867d63a84490b8bb8352277271672cd9abcc9edc033782864438
C19 | sha | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_DESIGN_R5_FINAL_AND_B3_FIVE_ADDS_20261226.md | 201ba50c668b1d1e68262f6de0db485742bb49b6b25df757e06a3b39be892fcb
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C41 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C49 | sha | T5\cl1347_coordinator_20261226\HANDOVER_TO_CODEX_COORDINATOR_20261226.md | 07a108e8a30ffd4f92bd0712907a2e15696e4ec3fa5498996655a41254edeaa1
C50 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\audit22\join22.py | 3e40f3ea5bba16c36e2b84372a09f62f7bd69947ccd4d07fe67fed5028379c78
C51 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\audit22\points.py | 717faf833f0236fa79d8daaa7b294341527983c97488f1c8d15a00e7375da563
C52 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\audit22\strata.py | 216ba9c7125934649834e6eb8888aff4e305931c83cb55dd7bd8f8eba9271f56
C53 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\audit22\fullpass.py | 35461ddadad1ff9584cd2fac3a78b431abc15e6341e8965402d8a0577ea80b9b
C54 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\audit22\wording.py | f702a7c272b66eda2d527f110f48b498218d937c4b7cd9bd3dd0a5087db8b699
C55 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\a13_22\a13_r2.py | a404e831c864c3e16a11dc0c73ac124dbbde6d1f995926f3d2c1687bebb3dc38
C56 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\r2\inpass.py | 86ddd6213c4f736973a382b36d06c724a4a2f6d6fc6ed5af70d99a2425de9106
C57 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\wf\nuplan_apply_pc\p7_pc\p7.py | 5fd547dccac625fa5c3438f5344d56f69feed6237f68becced18f604930d6499
C58 | sha | T5\cl1330_keyan10\wf\approval22\addenda\after_host22.py | 93a594dfb6490ac82a44be362474c541eaf8b3059a9287d4221636ed7d1f472d
C59 | sha | T5\cl1330_keyan10\wf\approval22\addenda\predictions22.py | cc9e3df254954e8965db1dffaa185e50ed16758c6ae0dd29e16066ea84be4e00
C60 | sha | T5\cl1330_keyan10\wf\approval22\addenda\exposure_r2.py | 585f2397b415137682ef28c75fd2198ab0a430b273a5cd76ccfed3bbd64e7302
C61 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\a13_22\host13.py | a82f64752f660d659525c6e183928bc806c8d47fa9e3d33f86238609770c2d38
C62 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\r2\adapter.py | a2696fbc189dc4aacefbc2eb9072742ec02dfa782f1165a2c1871e8b7c32d9cb
C63 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\r2\postlabel_analysis.py | a1bf3cd3927e4b8aec116785ebda99137fd1e5c93163b670c5f7b0383f84ab0f
C64 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\choice22\choice_r2.py | 598be300f1aff40f0e2bf39b0751cc331160c5996860f346cd9c9dd67b119624
C65 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\secondary22\secondary_r2.py | 674851b4ae8682205210cdbd7fb201e494c5f8b2be7a6815d8ef54322c656871
C66 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\a13_22\chain.py | 1293da6c0de0fe58c0d2ca83460c7365ab99a0b23d39341dd027d7d44c82889f
C67 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\audit22\integration.py | 9cbc8c0b3317ff2ac05420e600ed7383618afd2a6b498b582482c7d176c05311
C68 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\wf\nuplan_apply_pc\ref22\synthetic_r3.py | f037bf1f90193a43c253f1778ec7050f76084543b32a3f511422e85b35019c22
C69 | sha | T5\cl1328_wf_origin\nuplan_s3_pc22\r3\same_pass.py | 0ad630ae77707e0c5f335529980bc46bd7364c89400c7f46062609b863aecb7c
C70 | sha | T5\cl1330_keyan10\wf\approval22\supplement_pc01\all_pc.py | 976a50a3b27f5ae9ec72b4c3c75c6f87828dec0dfa78e9ca6a100d8aba529c83
C71 | sha | T5\cl1330_keyan10\wf\approval22\supplement_pc01\all01.txt | 07153892b92efc5bf4da5e124dac2f15a0d109a4e3a3279f4378b8df2a1660e7
C72 | sha | T5\cl1330_keyan10\wf\approval22\supplement_pc01\post.py | be57e17ac04a14159acb7268e653cbe0b0663753a2eb3ddb0bde07fcc717d9d7
C73 | sha | T5\cl1330_keyan10\wf\approval22\supplement_pc01\link.py | 57ee345ea77774f83d2147d520272a532c47290f3e73fbe795e8b12e3cc167e5
C74 | sha | T5\cl1330_keyan10\wf\approval22\supplement_pc01\retain_r2.py | a9a0e3a2401b76de9c680980f522511d24882e16412e599fdabf98874b62e4a9
C75 | sha | T5\cl1330_keyan10\wf\approval22\supplement_pc01\roundtrip_r3.py | 08a2719f05dd2ac7867adcd3517a78f3878faff71e1bec94c32ceb656f46d848
C76 | sha | T5\cl1330_keyan10\wf\approval22\supplement_pc01\sections.py | 8285b66cfc8191fdb0687ae1b584941b5f0d7a176daac66260b11c481a355830
C77 | sha | T5\cl1330_keyan10\wf\approval22\supplement_pc01\joint_sections.py | fdea65e024ab1483a1a8b2cd49f44511a0c9d90beb361e5c7efb436f70c2cce5
C78 | sha | T5\cl1330_keyan10\wf\approval22\supplement_pc01\joint_check.py | 42f416c74201b210e7100ad9505e0c7a04f4c452aa70c6bf8815f3a3b93ac608
C79 | sha | T5\cl1330_keyan10\wf\approval22\supplement_pc01\joint_sections01.txt | d3a700577e28c1ebc2df590dfad99d0b8d1d52023b206d7aa7b9d0ce110cb2dc
C80 | sha | T5\cl1330_keyan10\wf\approval22\calibration_pc01\integrate.py | 278ae6bf823dbf764504b292cdec2f14d543c7aebcaa96cae1781959f48d063c
C81 | sha | T5\cl1330_keyan10\wf\approval22\calibration_pc01\flow.py | d7365fccccea4d741cf5b2819d4c31854a0ab9ca359eae989fc3ec3028e00cee
C82 | sha | T5\cl1330_keyan10\wf\approval22\calibration_pc01\means.py | 03a66fadbb18ebf9e183220c25fce364f57d0b51f786395308fe2aa58953d307
C83 | sha | T5\cl1330_keyan10\wf\approval22\calibration_pc01\flow01.txt | 795e53222d86fe002862c9f8a5dbeffb45a6aeeb2f584162695e090624affc26
C84 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\wf\nuplan_apply_pc\cal2_pc\cal2.py | 12ff8a410d21ca13cd4a7df6aeee421044c397a6deb5a1020a17aa3b2ec99dfa
C85 | sha | T5\cl1328_wf_origin\nuplan_donor_pc22\calibration_v1\three.py | 5ad9d9af9ff384f097a257e21afab06aa9a6d317e5a19a1aef0fa5d749316dc2
C86 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\cosine7b_pc\cosine4.py | 03ba72da94a8545517539392f3db5b4988be54769abcca4d0b844ecaafaf1a19
C87 | sha | T5\cl1328_wf_origin\nuplan_s3_pc22\r3\delta_r2.py | 8fc77d02b95b39c201c7f94d095737638d0e6f598d53156fb9542d03966afab6
C88 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_NUPLAN_RETURN_20261226.md | 52355b782980b20b9d2a27c150b5396b95d9095969d54483c7db7cd7f1ef44d8
C89 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_NUPLAN_RETURN_20261226.txt | cc4eef50ff09c5ea19ab612325580eeef4bc047988aee7518cd32df4517a48ca
C90 | sha | T5\cl1332_mtr_nuplan_118\return26_codex01\PLAN26.md | 99e8b997bcda3132ef1495e8830d0a46529dea9fa80641af5876f9b856253915
C91 | sha | T5\cl1332_mtr_nuplan_118\return26_codex01\read26.py | 206e8ce3259649dd3490b9f0fb6ade8267a1a8c774a97ac48b340e3530ce017d
C92 | sha | T5\cl1332_mtr_nuplan_118\return26_codex01\records\first.txt | 336b10a83ee575445f03ffffea50e58b10ba3b5f35c863d7c8cd53b50448fcdb
C93 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C94 | sha | T5\cl958_reviewer_tools_v6\r3\commit_gate.py | 784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb
C95 | sha | T5\cl958_reviewer_tools_v6\r3\README_v6.md | 71b8b0878a4a115a1ce4c154fb06b509adb45f06811c5de56345ac809829d2d9
C96 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C97 | sha | T5\cl1332_mtr_nuplan_118\return26_codex01\scope26.py | 0d68ea7eecaf0bbdeef2599c0ecf8a17beb7863017eb9c8ab992d8d1d8c2b44b
C98 | sha | T5\cl1332_mtr_nuplan_118\return26_codex01\records\scope.txt | 7a1b809f8203434cf5a9fef6b3cdce915ad6d31a138dbead61ada4a5201c6bed
C99 | sha | T5\cl1332_mtr_nuplan_118\return26_codex01\scope26_r2.py | 3f0c67d4713ebd3568a5c6ac4a08fad6ab51855478d33532ae1064b313dabd1d
C100 | sha | T5\cl1332_mtr_nuplan_118\return26_codex01\records\scope_r2.txt | d6671d785fb01b90e610b0891f4e0a34e749213588dec136fdfbc796cbbf68bb
C101 | sha | T5\cl1332_mtr_nuplan_118\return26_codex01\raw26.py | e64cd8c8a45c76b63e1055a0ac02289c507a39f10559649113d9f539ab284d0c
C102 | sha | T5\cl1332_mtr_nuplan_118\return26_codex01\records\raw.txt | 9a234ee96a3958118ede5321f2f220b231f62ac1902161b8befd20f8fc7aeb24
C103 | sha | T5\cl1332_mtr_nuplan_118\return26_codex01\records\reason.diff | a9c57afbfc43d42d0dbaa86aa6d6d896614b223f91a49d0f500ad2d3c3e56b2c
C104 | sha | T5\cl_mainline_coord_resume_20261226\takeover\NOTE_NUPLAN_RETURN_TEST_20261226.md | 579e04861116879bfa28db60f7eafb802d2dfc699d9495287a21f8a8b328a283
C105 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_NOTE_NUPLAN_RETURN_TEST_20261226.txt | d2e5c8b6c2536f3e7c51f4d966d62225ce0424679c5adad50eb2a0863381bb53
C106 | sha | T5\cl1332_mtr_nuplan_118\return26_codex01\REPORT_NUPLAN_RETURN_20261226.md | a9cd3d43881c6f1f5d6e978f15df35a420d33a647c7824111eb453796fc6fad2
C107 | sha | T5\cl1332_mtr_nuplan_118\return26_codex01\records\gate01.txt | d886ca28a5040ef3fd57ec206e9e167bfc96974a2978b0b796c4ccd195fec479
C108 | sha | T5\cl1330_keyan10\wf\approval22\addenda\after_host22_test.py | 949a10e0a8d6b18b781954606c191be2871a4b4564a8b6483956d6fc950e11c0
C109 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_after08_w26145203.txt | ad7cf4b38dadf62b2d74b8c397894a5d6492022a3b614ae5a6a6b64922a34801
C110 | sha | T5\cl1332_mtr_nuplan_118\return26_codex02\SCOPE.md | 198f96e5b23f5a0247eeeb1e20388f16739581187b2be9d0ddab35f40852a09b
C111 | sha | T5\cl1332_mtr_nuplan_118\return26_codex02\supp26.py | 6e8414178b187e94ab9fcd8399114bac0c74dd2b8f85aa9083d360fc4ce4a68f
C112 | sha | T5\cl1332_mtr_nuplan_118\return26_codex02\records\supp26.txt | e296159fadda8a80aef2a9e0980b818de5d31de1d9b6bdcc10e4b662a61adaa1
C113 | sha | T5\cl1332_mtr_nuplan_118\return26_codex02\later26.py | efe9eb8e5ab814a84b608bbff4c821dde8121b0868cfeed464b17751fb1d7d40
C114 | sha | T5\cl1332_mtr_nuplan_118\return26_codex02\records\later.txt | 55624b8144b279aabc9fc5755cb1f42e7996971a107b131cee39b031d8b9b2ab
N01 | nocode | 本次人工核读的边界及本轮操作声明
```
