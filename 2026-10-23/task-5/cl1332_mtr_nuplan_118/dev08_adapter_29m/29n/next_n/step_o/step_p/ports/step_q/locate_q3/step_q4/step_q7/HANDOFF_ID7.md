# P06　软件身份实退、独立发行接点与 N10 沿用依据 [C4800][C4801][C3420][C3421]
Tier 1 - 仅作当次软件身份记录。发行、装载与许可分开核收 [C3502][C3503][C4946]。
Action: none
台北 2026-12-30 11:06。118 环境岗已于原会话报第 12875 号并交还短口。原流可供独立比对，身份核对不需再次接站 [C3346][C3521][C3522][C4930]。

## 第 0 步　范围与接续 [C7012][C7013][C4800][C3420]
按第七版 research-core、research-analysis 和核对纪律 v4。原 29Q7 第一、三项和两版 30A 身份单均从相邻回执核存在、末行 PASS、所记填时摘要、收到的两件摘要。原单共用及本岗十一件，另核十七件普通依据。只把原八件计为静态原证。旧头文件和安装清单都未证明发行，未发现与这一判断相反的原证 [C7014][C7015][C4801][C4802][C4803][C4804][C4805][C4807][C4808][C4900][C4901][C4902][C4903][C4904][C4905][C4906][C7020][C7038][C7814][C7815][C7930][C7931][C4909][C4910]。
原准备令不派站。首版实发令第五行要求绝对路径，与原接收器第十二至十三行及第一百二十一行的完整命令绑定冲突，已停报，未发送或占号。统筹明确废止该版，另发 r2 以 T5 相对路径接回原命令。保留两版和原差异，仅 r2 实用 [C3400][C3401][C3402][C3403][C3534][C4810][C3535][C4947][C3530][C3357][C3500][C3507][C3508]。
r2 发前核十四份绑定文件，计划号单列，原程序、接收器和原口均与派单一致。以本会话台北 10:47:55 再交口起一小时计。原单件安装已真退，发前仅列原口号码至 12874，依本岗交接和原记录未见撤回、已用、同笔在途或其余证据矛盾。只发送本号一次 [C3420][C3421][C3422][C3423][C3424][C3425][C3501][C3504][C3505][C3506][C3509][C3344][C3345][C3350][C3351][C3341]。

## 1　软件身份和独立核验的最短路径 [C3426][C3427][C3428][C3433][C3434]
- 台北 2026-12-30 10:50:28 至 10:50:30。第 12875 号包装器退出 0、SSH 实退 0、错误流空。主机、时窗、原命令、原双流与终端回显均核合，10:50:50 原会话交还。只读隔离解释器及软件记录，未导入 h5py，未取业务输入、标签或评分 [C3502][C3503][C3521][C3514][C3515][C3516][C3517][C3522][C3346][C4809][C4810][C4912][C4922][C4923][C4924][C4925]。
- 完整原命令在 records/issued_id30.json 与命令底单第 174 行。T5/cl131_post_seed2_tools/phase_b/ssh_log/12875_10.4.42.241 的 meta.json 第 1 至 10 行，request.txt 第 1 至 125 行，stdout.txt 第 1 行共 3817 字节，stderr.txt 空。发送原件为 P06_ID_29Q7.sh 的 LF 字节，保留的 Windows 请求副本按 CRLF 另验。发送原件、接收器和原口程序前后摘要未变 [C3426][C3338][C3429][C3430][C3431][C3432][C3510][C3511][C3512][C3513][C4809][C4810][C3895][C3425][C3428]。
- 安装现场报告 Python 3.10.22。原 unitraj_cu128 下 bin/python 别名与 bin/python3.10 实址和原二进制锁相接。h5py-3.16.0.dist-info 的轮包标签为 cp310-cp310-manylinux_2_28_x86_64，构建号空。投影共 28 项，内含 25 项扩展声明。没有由这些声明推断扩展文件已逐件实装、已被进程装载或均为业务必需 [C3523][C3524][C610][C4416][C4913][C4914][C4915][C4916][C3431][C4925]。
- 与第 12803 号历史原证对照三项，即入口声明、METADATA 声明和 RECORD 原文件摘要，三项相同。旧证只给连续性。发行、实际装载和批准三项标志均为假 [C6804][C4948][C4920][C4921][C4806][C4917][C4918][C4919][C3518][C3519][C3520][C3523][C4928]。

### 1.1　可独立办理的输入与接法 [C4901][C4811][C9813]
1. 首选已批准的同版构建锁。可信构建方的一份原件可同时给两项，也可分别到件。解释器须把已锁可执行文件摘要、主机前缀、别名和实址对应到精确补丁版。h5py 须给版本、入口和经独立确定的必需扩展名、路径、实址和摘要。旧的 NumPy 依据沿用。已持普通件尚未定位可签发该来源的具名保管人 [C3537][C4909][C8928][C4913][C4914][C4915][C4916][C4931][C4907]。
2. 若无共用锁，可分别采用原解释器构建方的可信发行记录及发行仓库中与本次版本和标签对应的原 h5py 轮包。须先独立确认原件和角色，匹配标签本身不能确认来源。轮包仅用于库角色，核 METADATA、WHEEL、入口和已核定的扩展成员。无需先追首次安装或再采集同一回传。本次未取仓库原件 [C4901][C3531][C3536][C4811][C3503]。
3. 本岗按角色备基准，统筹独核来源和投影摘要，MTR 版本岗核发行。先以 build_contact7.independent 接 release_q4.build 的原件、审核投影、独立摘要和 prior。再以 compare 将各角色返回与第 12875 号 stdout.txt 原字节比回，不从观测倒填预期。能分开核，两个角色的 documents 与 proof 合并后交原 keeper.checkout 和 keeper.software，仍须同次真实装载及独立授权 [C4929][C4930][C4931][C3532][C3538][C3431][C4944][C4946][C6618][C6619][C4932][C4933]。
第 12867 号原八件与第 12874 号新单件各留其静态边界。单件另交版本岗核收。两者均不能单独证明原入口同进程装载。开发 08、留出和四笔权限原状不变 [C3539][C4910][C3301][C3302][C3334][C3335][C3804][C3805][C4902][C4938]。

## 2　验收计划与原始输出 [C4815][C4816][C4817][C4843][C4844][C4845]
本目录 step_q7 保留两版计划、原门输出、两套测试和原始输出。下表沿原补充计划，脚本共用 accept_id7_r2.py，SHA-256 为 f462eec3dc7fe8e33b4e8221ebbc1c5bc75331a2bdfd05e2e1e0a0ce5ef9da0b [C4842]。原请求、接收器、独立发行接点和各脚本的完整路径及原摘要在文末。先核计划和前件再验，现场只按原接收器接收本号，负例均在本机替身运行 [C4809][C4810][C4811][C4846][C4847][C4848][C4849][C3427][C3428]。

|性质和脚本 [C4842]|预期与原据|须过的用例|单字段须拒的用例|
|---|---|---|---|
|A 请求范围 [C4842]|原帮助首句、隔离解释器、固定三名，不查目录 [C4901][C4911][C4912][C4922]|只认原三条位置和标准库 [C4842]|首句换参数、增导入、换枚举各拒 [C4842]|
|B 主机和文件 [C4842]|原主机与前缀，独立锁定可执行字节，不跟链接 [C6324][C610][C4416][C4913][C4914][C4915][C4916][C4923][C4939]|只开三文件、释放句柄、单帧退出零 [C4842]|每次只改主机、隔离、前缀、程序、类型、长度、节点或撤一件，各退五 [C4842]|
|B 清单 [C4842]|只投影原入口、两项元数据、声明的扩展，不按行内路径取件 [C4901][C4924][C4925]|两条造扩展保留，旁行忽略 [C4842]|只改一名为上溯、重一行、缺元数据、换摘要算法、错标签或改轮包元数据均拒 [C4842]|
|C 原口 [C4842]|核编号、主机、时窗、命令、程序、双流、实退与回显，任一不合不收 [C3895][C4940][C4941][C4942][C4943][C4926][C4927]|造号、原请求和回显一一对应 [C4842]|各单改编号、首尾时点、主机、两种退出、任一摘要、请求副本、命令、终端或错误流均拒 [C4842]|
|C 观察边界 [C4842]|不把自报当发行、装载或许可，历史摘要只对照连续性 [C4907][C4921][C4917][C4918][C4919][C4928]|从原核回记录取三项，手造回传一致 [C4806][C4842]|只改一项旧见证、版本格式、路径、类型、额外字段、换行、重复键、同名歧义或任一权限位均拒 [C4842]|
|D 独立发行 [C4842]|先由统筹独核原件和投影。两角色可独立验，沿原 build [C4901][C9813][C4931][C4929]|造解释器锁和独立库记录，同一文件可兼两角色 [C4842]|只改别名、主机、来源、原文、投影摘要、扩展名或清空扩展拒。以观察或旧报告充原件也拒 [C4842]|
|D 仓库原件 [C4842]|只核经独立绑定的轮包及指定入口和必需扩展，字节逐项对应 [C4901][C4811][C4931]|手造轮包按审定名取成员。额外声明不自动列为必需 [C4842]|错角色、元数据版本、指定成员摘要均分拒 [C4842]|
|D 接回 [C4842]|实测侧只比回，原 documents 和 proof 由独核材料出具，装载仍由同进程另核 [C4930][C4946][C4932][C4933]|原三类手造来源各对观察，合并原投影键 [C4842]|只改回传补丁版、扩展摘要、轮包元数据长度或审核回值均拒 [C4842]|

首版 C.crlf 负例先在 terminal 拒绝，原期望 encoding。原值诊断定位第 297 行手造终端未模拟 Windows 换行。原包装器先按字节保存双流，后解码到终端。本机抽取其回显原句，原流 LF、CRLF 分别产生 CRLF、CRCRLF。仅这一层替身不同，批准后另版留原因、单行差分和两套原始输出，原接收器、原流与全部预期不动 [C4814][C4818][C4819][C4950][C4835][C4836][C4951][C4952][C4953][C4954][C4955][C4943][C4837][C4838][C4839][C4956][C4958][C3356][C4840][C4841][C4842][C4957][C3529]。
补充计划核后全套只运行一次。A 两正三反，B 两正十四反，C 两正三十三反，D 七正十七反。合计十三正、六十七反，原 C.crlf 在 encoding 拒绝。固定十五件和脚本前后摘要照原输出。副本只供交接，未用作另一轮独立证据 [C3525][C3526][C3527][C3528][C4849][C3435][C3434]。

## 3　N10 沿用的原程序位置 [C4902][C7813][C4934][C9660][C9661]
原件 HANDOFF_N10_LINKS_29Q.md 第 22 至 27 行及其普通程序引证可复用。ScoreFiles.collect 和 wfledger.scoring.score_ledger 都还会计分，不能作为既算 rows 和 best 的无损入口。原 commit 对 ACTIONS.jsonl 与 WINDOWS.jsonl 两条源流分别取摘要。原 write_radii 只沿原用途。未重查旧件、重跑评分或取样 [C4937][C4935][C4936][C4902]。
请由原评分与描述程序出具方指认同版两张 CSV 的生成函数、各自列名与类型、行序、单位、保留位与舍入、缺省与不可评分表示、编码和换行，以及 CL152 生成与 CL168 消费契约。既有范围未定位具名保管人。正式接收时再分别核两侧四份目标表预期摘要和两份独立 T1_B1。当前不以源流摘要或单窗 best 替代 [C4934][C4935][C4936][C3533]。

## 4　前提文件、工具问题与破坏性命令扫描 [C3013][C3014][C3440][C3441][C3810][C3811]
两次编辑工具问题独立留件。第一次为续办时内存编辑索引未保留，枚举时遇到空值，旧命令未进入核验。原会话第 33197、33215、33217 行、原值诊断、原因、旧新脚本、差异及修订查表一次的输出均保存在 records/volatile7 和相邻记录。仅恢复编辑输入 [C4820][C4821][C4822][C4823][C4824][C4825][C4826][C4827][C4828][C4829][C4830][C4831][C4832][C4833][C4834]。
第二次为本会话第 33777 至 33781 行的接收器文本显示。临时表无该键，原脚本已落盘，首个编辑工具调用 split 报错。按原文件同一范围读回一次。首错、诊断、原因、差异和旧新工具存 records/editor_id30。没有因这两处问题重发或重验 [C3404][C3405][C3406][C3407][C3408][C3409][C3410][C3411][C3412][C3413]。
前段自用 Codex 扫描原样附 step_30a/records/scan_30a.txt 和 lex_30a.txt，范围第 32954 至 33522 行，命令事件 82、调用 68、编辑 28，无未解析行。现场只有交叉的 P12 第 12873 号，原口第 33387 行，属本件背景 [C3013][C3014][C3015][C3016][C3017][C3018][C3128][C3129][C3130][C3131]。
自用 Codex 会话扫描原件为 records/scan_id7.txt，词项上下文为 records/lex_id7.txt，均在 step_q7。第 33523 至 34054 行有 106 个命令事件、63 个调用和 37 个编辑，类别有交叠，无未解析行。逐件路径按前提及所支撑节号、背景、工具列出。命令底单第 149 与 174 行对应会话第 33903 与 33962 行，各只一次。前者为单件排他落位，后者为独立只读身份。其余命中是文字、参数、扫描和时窗核验的变量 mv。该段未见删除或第三笔现场动作 [C3440][C3441][C3442][C3443][C3337][C3338][C3339][C3340][C3341][C3347]。
原包装器按设计写本机请求、双流、元记录并追加索引，未读索引内容。文证门依其设计读绑定件。扫描后的词项读回、本文、相邻回执、门及摘要读回为手补工具。同一时段内的 P12 文证作背景。后续独立 30C 读数另有底单，不纳入本单。未主张扫描系统内部行为 [C7189][C3441][C3443][C3614][C3616]。
交叉的 30C 独立扫描接第 34055 至 34143 行。其后本目录 records/end_id30.txt 补第 34144 至 34371 行，命令事件 32、调用 30、编辑 11，无未解析行。四个命中事件均为文稿、字段筛选或扫描工具。未见新增站端操作。其间第 12874 号交接首次 C3352 解析错误按统筹授权单独订正，原表头、首拒、订正程序和差异保留，另版作为本单背景与静态边界依据 [C3613][C3614][C3615][C3616][C3617][C3618][C3810][C3811][C3800][C3801][C3802][C3803][C3804][C3805][C3806]。
手补截点后仅有本机收尾扫描与输出、文稿、文证门、填时后原件和相邻回执读回，均列工具。第 1 节所列独立原件尚未获指认，不据此断言某个目录缺文件。没有主张应到却不存在的具名文件 [C3810][C3811][C3537][C4936]。

SUPERSEDED-OK P06_CLOSURE_29Q7.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C4800]。
SUPERSEDED-OK CLAIMS_P06_CLOSURE_29Q7.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4801]。
SUPERSEDED-OK P06_ID_30A_r2.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C3420]。
SUPERSEDED-OK CLAIMS_P06_ID_30A_r2.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3421]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 只引用本单指定原版及其对应角色，旧许可不沿用 [C7013]。
SUPERSEDED-OK OWNER_1308_20261226.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7014]。
SUPERSEDED-OK owner_primary29h.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C7015]。
SUPERSEDED-OK zero_close7.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4802]。
SUPERSEDED-OK zero_close7.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4803]。
SUPERSEDED-OK basis_close7.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4804]。
SUPERSEDED-OK basis_close7.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4805]。
SUPERSEDED-OK sources_close7.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4807]。
SUPERSEDED-OK sources_close7.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4808]。
SUPERSEDED-OK P06_CURRENT_BASE_AND_P12_MEASURE_29O.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C7020]。
SUPERSEDED-OK CLAIMS_P06_CURRENT_BASE_AND_P12_MEASURE_29O.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7038]。
SUPERSEDED-OK HANDOFF_RB_12867.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C7814]。
SUPERSEDED-OK CLAIMS_HANDOFF_RB_12867.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7815]。
SUPERSEDED-OK HANDOFF_P06_LINK_29Q6.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C7930]。
SUPERSEDED-OK CLAIMS_HANDOFF_P06_LINK_29Q6.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7931]。
SUPERSEDED-OK P06_ID_30A.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C3400]。
SUPERSEDED-OK CLAIMS_P06_ID_30A.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3401]。
SUPERSEDED-OK zero_id30.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C3402]。
SUPERSEDED-OK zero_id30.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3403]。
SUPERSEDED-OK receive_id7.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4810]。
SUPERSEDED-OK zero_id30r2.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C3422]。
SUPERSEDED-OK zero_id30r2.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3423]。
SUPERSEDED-OK before_id30.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C3424]。
SUPERSEDED-OK before_id30.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3425]。
SUPERSEDED-OK issued_id30.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C3426]。
SUPERSEDED-OK rc_id30.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C3427]。
SUPERSEDED-OK rc_id30.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3428]。
SUPERSEDED-OK index_id30.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C3433]。
SUPERSEDED-OK index_id30.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3434]。
SUPERSEDED-OK P06_ID_29Q7.sh 只引用本单指定原版及其对应角色，旧许可不沿用 [C4809]。
SUPERSEDED-OK meta.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C3429]。
SUPERSEDED-OK request.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3430]。
SUPERSEDED-OK stdout.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3431]。
SUPERSEDED-OK stderr.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3432]。
SUPERSEDED-OK ssh_log.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C3895]。
SUPERSEDED-OK deps241.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C610]。
SUPERSEDED-OK request_r2.sh 只引用本单指定原版及其对应角色，旧许可不沿用 [C4416]。
SUPERSEDED-OK HANDOFF_P06_BASE_29L.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C6804]。
SUPERSEDED-OK check_29l.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4806]。
SUPERSEDED-OK build_contact7.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4811]。
SUPERSEDED-OK release_q4.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C9813]。
SUPERSEDED-OK CURRENT_O_NUMPY.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C8928]。
SUPERSEDED-OK runtime_q6.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6618]。
SUPERSEDED-OK link06_q6.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6619]。
SUPERSEDED-OK HANDOFF_ENV149_r2.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C3804]。
SUPERSEDED-OK CLAIMS_HANDOFF_ENV149_r2.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3805]。
SUPERSEDED-OK PLAN_ID7.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C4815]。
SUPERSEDED-OK CLAIMS_PLAN_ID7.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4816]。
SUPERSEDED-OK gate_PLAN_ID7.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4817]。
SUPERSEDED-OK PLAN_ID7_r2.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C4843]。
SUPERSEDED-OK CLAIMS_PLAN_ID7_r2.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4844]。
SUPERSEDED-OK gate_PLAN_ID7_r2.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4845]。
SUPERSEDED-OK accept_id7_r2.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4842]。
SUPERSEDED-OK stage7.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4846]。
SUPERSEDED-OK stage7.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4847]。
SUPERSEDED-OK accept_id7_r2.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4849]。
SUPERSEDED-OK ORIGIN_REQUEST_N.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C6324]。
SUPERSEDED-OK accept_id7.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4814]。
SUPERSEDED-OK accept_id7.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4818]。
SUPERSEDED-OK terminal_accept_id7.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4819]。
SUPERSEDED-OK raw_crlf7.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4835]。
SUPERSEDED-OK raw_crlf7.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4836]。
SUPERSEDED-OK echo7.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4837]。
SUPERSEDED-OK echo7_raw.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4838]。
SUPERSEDED-OK echo7_terminal.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C4839]。
SUPERSEDED-OK reason.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4840]。
SUPERSEDED-OK fixture.diff 只引用本单指定原版及其对应角色，旧许可不沿用 [C4841]。
SUPERSEDED-OK AUX_QUEUE_29Q5.tsv 只引用本单指定原版及其对应角色，旧许可不沿用 [C7813]。
SUPERSEDED-OK HANDOFF_N10_LINKS_29Q.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C9660]。
SUPERSEDED-OK CLAIMS_HANDOFF_N10_LINKS_29Q.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C9661]。
SUPERSEDED-OK scan_30a.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C3013]。
SUPERSEDED-OK scan_30a.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3014]。
SUPERSEDED-OK scan_id7.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C3440]。
SUPERSEDED-OK scan_id7.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3441]。
SUPERSEDED-OK end_id30.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C3810]。
SUPERSEDED-OK end_id30.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3811]。
SUPERSEDED-OK volatile_raw7.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4820]。
SUPERSEDED-OK volatile_raw7.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4821]。
SUPERSEDED-OK restore_edit7.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4822]。
SUPERSEDED-OK restore_edit7.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4823]。
SUPERSEDED-OK first_lookup.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4824]。
SUPERSEDED-OK lookup_old.js 只引用本单指定原版及其对应角色，旧许可不沿用 [C4826]。
SUPERSEDED-OK lookup_r2.js 只引用本单指定原版及其对应角色，旧许可不沿用 [C4827]。
SUPERSEDED-OK lookup.diff 只引用本单指定原版及其对应角色，旧许可不沿用 [C4828]。
SUPERSEDED-OK lookup_r2.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4829]。
SUPERSEDED-OK original_33197.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C4830]。
SUPERSEDED-OK original_33215.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C4831]。
SUPERSEDED-OK original_33217.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C4832]。
SUPERSEDED-OK edit_a.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4833]。
SUPERSEDED-OK restore.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C4834]。
SUPERSEDED-OK record_edit30.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C3404]。
SUPERSEDED-OK record_edit30.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3405]。
SUPERSEDED-OK lookup.js 只引用本单指定原版及其对应角色，旧许可不沿用 [C3406]。
SUPERSEDED-OK first.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C3407]。
SUPERSEDED-OK diag_key.js 只引用本单指定原版及其对应角色，旧许可不沿用 [C3408]。
SUPERSEDED-OK diag_key.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3409]。
SUPERSEDED-OK lex_30a.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C3015]。
SUPERSEDED-OK lex_30a.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3016]。
SUPERSEDED-OK HANDOFF_P12_30A.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C3017]。
SUPERSEDED-OK CLAIMS_HANDOFF_P12_30A.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3018]。
SUPERSEDED-OK lex_id7.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C3442]。
SUPERSEDED-OK lex_id7.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3443]。
SUPERSEDED-OK scan_30c.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3614]。
SUPERSEDED-OK lex_30c.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3616]。
SUPERSEDED-OK scan_30c.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C3613]。
SUPERSEDED-OK lex_30c.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C3615]。
SUPERSEDED-OK HANDOFF_P12_30C.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C3617]。
SUPERSEDED-OK CLAIMS_HANDOFF_P12_30C.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3618]。
SUPERSEDED-OK raw_c3352.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C3800]。
SUPERSEDED-OK raw_c3352.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3801]。
SUPERSEDED-OK amend_c3352.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C3802]。
SUPERSEDED-OK amend_c3352.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3803]。
SUPERSEDED-OK gate_HANDOFF_ENV149_r2.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3806]。

```claims
C4800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_CLOSURE_29Q7.md | 889e2c960834cd95bb0f383e08ab9b23cc0d1e27f14bc1367b07a571e8fa8abf
C4801 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_CLOSURE_29Q7.txt | 3051fcae3fe53e1f4c8bb995310487a88debe97505f87c093aef0f2be7b3df9d
C3420 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_ID_30A_r2.md | 5e940c7dc646e52af55e191a7c23d06c5f672c52a19d12bd7a1ee5801ff72d3d
C3421 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_ID_30A_r2.txt | 3b7be6b4e4906973231d41b5ce4476aa0f2e58414b155fffc4780356ccdec0d1
C3502 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_ID_30A_r2.md | 6 | contains "不载入 h5py"
C3503 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_ID_30A_r2.md | 7 | contains "不能单独证明发行或实际加载"
C4946 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_CLOSURE_29Q7.md | 5 | contains "各别名和扩展实际加载另在同次运行取"
C3346 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\lex_id7.txt | 42 | contains "33975 2026-12-30T02:50:50"
C3521 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\rc_id30.txt | 120 | contains "RECEIVED 12875"
C3522 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\rc_id30.txt | 126 | contains "RESULT: PASS"
C4930 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\build_contact7.py | 55 | contains "def compare"
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7015 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C4802 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\zero_close7.py | 219ebd0ddb84e5e86aa6deb4cbd3455b6c889f565e2c5e66d3f2ee7b101fa3e1
C4803 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\zero_close7.txt | 68078a0455c4639a95714baf89bd6d28bfcea81755318dead53469ed649498e9
C4804 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\basis_close7.py | b67107c64ba224d365bd1b2427e7fe9d96fa5fbdb730a1541ed29b8abd53d3fb
C4805 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\basis_close7.txt | b753d37e2de316510542852c32306cf8ea43c26b04d9368af1c8bb24af189514
C4807 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\sources_close7.py | 712bafef392c4a825e8db419d1d0bbeeefe93ee4ce9bc6a64c21420bf22a8141
C4808 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\sources_close7.txt | 9b9c6ef1ae6e70805e2f4f1a5b8bb1bc2811c6a404f34243ada5f596077c7ec5
C4900 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_CLOSURE_29Q7.md | 4 | contains "只验新增"
C4901 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_CLOSURE_29Q7.md | 5 | contains "只读软件身份请求"
C4902 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_CLOSURE_29Q7.md | 7 | contains "已有查处不再找"
C4903 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_CLOSURE_29Q7.md | 8 | contains "不得接站"
C4904 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\zero_close7.txt | 4 | contains "last observed= RESULT: PASS"
C4905 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\basis_close7.txt | 173 | contains "observed= 11 expected= 11"
C4906 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\sources_close7.txt | 314 | contains "pins observed= 17 expected= 17"
C7020 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_CURRENT_BASE_AND_P12_MEASURE_29O.md | 6f4bc209a86de3e845eef8e2eb2f06f8302ed0f7c4dd4803718fb0e86b0eb3ec
C7038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_CURRENT_BASE_AND_P12_MEASURE_29O.txt | 0ccc85c664d1dc2d7e015de6fd09761acc96002d77b2e475bb6f784cb190b318
C7814 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\installed\HANDOFF_RB_12867.md | 6fe00dddcd8441ddcbeba5b319071905194544179f44bd6f0c06db9461dcea39
C7815 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\installed\CLAIMS_HANDOFF_RB_12867.txt | c55f224bcde6a590df1bd7aaf56baf62781e03ce1bb91ab3c52de85d531452de
C7930 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q6\HANDOFF_P06_LINK_29Q6.md | 920703196b31b3fdbca270af817f06e065453ee87974dcef4f267a735229337a
C7931 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q6\CLAIMS_HANDOFF_P06_LINK_29Q6.txt | fd63ffe742c598e047cc37697428953eee27dc0d4510c14cd3285927423a5b2a
C4909 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q6\HANDOFF_P06_LINK_29Q6.md | 16 | contains "旧头文件"
C4910 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\installed\HANDOFF_RB_12867.md | 15 | contains "STATIC8_ONLY"
C3400 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_ID_30A.md | e2c67637cf42c3b395204e3632fa0ab1de1c06dfe28917abe031a23dcc626abf
C3401 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_ID_30A.txt | ff51d0a147e3d65c75b66d44e4196bff89927e1c36a657441e7d1ff078ef7dad
C3402 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\zero_id30.py | 0c5b3acc8e65f21aaf5ed7ee6bf3d2909f76d19d423757ab8747ce6fe6601655
C3403 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\zero_id30.txt | be6c2f8c62def48de8b6c9a3b1f0bc8ac110fd27d39b6ecea813a925617769b3
C3534 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_ID_30A.md | 5 | contains "原绝对路径"
C4810 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\receive_id7.py | 55ab4c60251d022b31980b96de473054c8e594be6064c0ac90f892ee494bdca1
C3535 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\receive_id7.py | 12 | contains "REL="
C4947 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\receive_id7.py | 13 | contains "--timeout 90"
C3530 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\receive_id7.py | 121 | contains "equal('command'"
C3357 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\lex_id7.txt | 26 | contains "未发送、未占号"
C3500 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_ID_30A_r2.md | 4 | contains "原绝对路径派单未发作废"
C3507 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\before_id30.txt | 90 | contains "retired command reference"
C3508 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\before_id30.txt | 91 | contains "replaced by"
C3422 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\zero_id30r2.py | db9ba68ef58729131158ee8f1b1d01102f32db9122feb496697911883dffe846
C3423 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\zero_id30r2.txt | f616aba093133ca53058d7b3f55847002200661291ef71bb8a47f2e7ac4f2519
C3424 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\before_id30.py | 4d47109b56a0f2956ab2b53477401e0cda05654e379e5335a68df6e2c2e2b6de
C3425 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\before_id30.txt | f61db11f02f8691e2548f4a34b3b34a72444491019786b771365d29377997bc9
C3501 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_ID_30A_r2.md | 5 | contains "交口后一小时内一次"
C3504 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\zero_id30r2.txt | 4 | contains "last observed= RESULT: PASS"
C3505 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\before_id30.txt | 23 | contains "r2 count observed= 14 expected= 14"
C3506 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\before_id30.txt | 67 | contains "actual r2 command observed="
C3509 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\before_id30.txt | 221 | contains "12875 expected= 12875"
C3344 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\lex_id7.txt | 31 | contains "33887 2026-12-30T02:47:55"
C3345 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\lex_id7.txt | 36 | contains "33916 2026-12-30T02:48:44"
C3350 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\index_id30.txt | 50 | contains "renewed 33887 #12875 observed= True"
C3351 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\index_id30.txt | 51 | contains "serial handoff observed= True"
C3341 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\scan_id7.txt | 213 | contains "SSH MANUAL 2"
C3426 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\issued_id30.json | bc3dc534c5507c53598a3dd6aa7dd9b5771b93575007b343585081e48b2ffe1d
C3427 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\rc_id30.py | 6a33e892003b9336d17b425a2e2b39888cb47e5d3140432d43fc782b9bac3574
C3428 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\rc_id30.txt | b217387d0e6908323416b6cb05671182a3fed9cb2fa48f7aaa75afbf15145832
C3433 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\index_id30.py | 5ef4776e441a6c7a1b3c3e4c90d1427c408259dd6b4961ad6daa69eabff032a5
C3434 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\index_id30.txt | ed9b5f362726c38dfe4cb1bb9427a62b9cc7d7a74a8a53a7aba7c421512ce8c9
C3514 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\rc_id30.txt | 106 | contains "wrapper exit observed= 0"
C3515 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\rc_id30.txt | 107 | contains "real exit observed= 0"
C3516 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\rc_id30.txt | 112 | contains "error size observed= 0"
C3517 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\rc_id30.txt | 113 | contains "terminal observed="
C4809 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\P06_ID_29Q7.sh | 3eca62f4b0db5d32159cad97ba5c29ee0c331b8f51faa9914f2e4038ee3640d9
C4912 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\P06_BASE_29K.sh | 1 | contains "nvidia-smi --help"
C4922 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\P06_ID_29Q7.sh | 15 | contains "PATHS="
C4923 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\P06_ID_29Q7.sh | 35 | contains "def interpreter"
C4924 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\P06_ID_29Q7.sh | 107 | contains "projection(reader.read"
C4925 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\P06_ID_29Q7.sh | 109 | contains "release=False,loaded=False,authorization=False"
C3338 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\scan_id7.txt | 174 | contains "shell 33962"
C3429 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12875_10.4.42.241\meta.json | 0d110cf698b69dade61cc1084e63124988b8a01ac09c333aabf4a12467fb3fe0
C3430 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12875_10.4.42.241\request.txt | d704ced95d013e0cf21b7c5dae738af5dc57d3b54e859748eafd4b5d7b707687
C3431 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12875_10.4.42.241\stdout.txt | f31eed2f374de2b444ee1cb38eebba91124f2827a05862fbfc83031d412fd65e
C3432 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12875_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C3510 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\rc_id30.txt | 79 | contains "lines 10 bytes 393"
C3511 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\rc_id30.txt | 81 | contains "lines 125 bytes 5597"
C3512 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\rc_id30.txt | 83 | contains "lines 1 bytes 3817"
C3513 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\rc_id30.txt | 85 | contains "lines 0 bytes 0"
C3895 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C3523 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\index_id30.txt | 52 | contains "IDENTITY raw fields 3.10.22"
C3524 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\index_id30.txt | 53 | contains "COUNTS declared 28 extension declarations only 25"
C610 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\review5\code\deps241.py | 9ea67514df1de7e1a78cb1fb770ecc7be6912567f5163dbae5ad2d474a4e3e60
C4416 | sha | T5\cl1328_wf_origin\nuplan_service241_import_pc01\short01\request_r2.sh | e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5
C4913 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\review5\code\deps241.py | 13 | contains "bin/python3.10"
C4914 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\review5\code\deps241.py | 15 | contains "BINARY"
C4915 | line | T5\cl1328_wf_origin\nuplan_service241_import_pc01\short01\request_r2.sh | 18 | contains "unitraj_cu128/bin/python"
C4916 | line | T5\cl1328_wf_origin\nuplan_service241_import_pc01\short01\request_r2.sh | 19 | contains "EXE="
C6804 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\HANDOFF_P06_BASE_29L.md | 3a830f8a6880359975ff0459ae07ddf901bf71e1498945c596bd710ddb75b384
C4948 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\HANDOFF_P06_BASE_29L.md | 12 | contains "12:01:06"
C4920 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\HANDOFF_P06_BASE_29L.md | 16 | contains "未导入两库或业务模块"
C4921 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\HANDOFF_P06_BASE_29L.md | 18 | contains "此前独立锁定值"
C4806 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\check_29l.txt | 283bc13f44f489bc92a6f7d95386898edd83726e7539f1e87f0542a2ca927bb1
C4917 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\check_29l.txt | 71 | contains "h5py observed"
C4918 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\check_29l.txt | 102 | contains "h5py.METADATA observed"
C4919 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\check_29l.txt | 106 | contains "h5py.RECORD observed"
C3518 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\rc_id30.txt | 115 | contains "historical entry"
C3519 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\rc_id30.txt | 116 | contains "historical meta"
C3520 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\rc_id30.txt | 117 | contains "historical record"
C4928 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\receive_id7.py | 95 | contains "def continuity"
C4811 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\build_contact7.py | 185f6f4e2927cd287fbc87d30f406e602e3dc3250aa5ce9bf6632d84a30610b3
C9813 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\release_q4.py | ff43bf2180f1e689eb9a9492c06eae867554f38f6da75c49998e8ee948c0124c
C3537 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q6\HANDOFF_P06_LINK_29Q6.md | 16 | contains "未定位可签发"
C8928 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r3\records\CURRENT_O_NUMPY.in.json | a7769c00362de0d42d187fe7d82cf11276918a9b5eee156e34c0b1452293c9cf
C4931 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\release_q4.py | 86 | contains "def build"
C4907 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_CURRENT_BASE_AND_P12_MEASURE_29O.md | 5 | contains "不得直接抄现场观察值当预期"
C3531 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\build_contact7.py | 22 | contains "TRUSTED_RELEASE_RECORD"
C3536 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\build_contact7.py | 31 | contains "wheel role"
C4929 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\build_contact7.py | 17 | contains "def independent"
C3532 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\build_contact7.py | 28 | contains "P06_ID_Q7_OBSERVATION"
C3538 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\build_contact7.py | 56 | contains "Never populate a projection"
C4944 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q6\HANDOFF_P06_LINK_29Q6.md | 14 | contains "keeper.software"
C6618 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q6\runtime_q6.py | a967a8080eb63541542a175e374ff1371e71d37c47f32b814e0d5a38140f01ee
C6619 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q6\link06_q6.py | 3c76498a1fdc3c4d1d5b02e0c36b7605a7f9820d44a838cedbd0e11016147f97
C4932 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q6\runtime_q6.py | 137 | contains "for k,v in checked"
C4933 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q6\link06_q6.py | 148 | contains "keeper.software"
C3539 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q6\HANDOFF_P06_LINK_29Q6.md | 12 | contains "第 12867 号"
C3301 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_CL149_INSTALL_30A.md | 6 | contains "新建一个专目录及一个文件"
C3302 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_CL149_INSTALL_30A.md | 7 | contains "输出与原定全文一致"
C3334 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 37 | contains "def readback"
C3335 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 49 | contains "STATIC1_ONLY"
C3804 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a_cl149_r2\HANDOFF_ENV149_r2.md | d532542a23fe0a4ee13295e977f466140f892a3823fa25f020ab5267c568fb62
C3805 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a_cl149_r2\CLAIMS_HANDOFF_ENV149_r2.txt | 33f97846e974a94a66bacd3bfe3de7f111fefccf003ad7a43f3281852823e4f9
C4938 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q6\HANDOFF_P06_LINK_29Q6.md | 18 | contains "独立规范窗序"
C4815 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\PLAN_ID7.md | c948a76be5b7597433e212ef161ed8dfe569b0ea6271038ba5bf0e3c5029caf7
C4816 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\CLAIMS_PLAN_ID7.txt | 479f754f4b1f4ef84eb4ac5876b5607922dfbcb736499bee2d6f7e05965f4769
C4817 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\gate_PLAN_ID7.txt | 03dfcf8591bdfff72bb955019774c4df4d038ca9838eb32ea884e09e47f57bdc
C4843 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\PLAN_ID7_r2.md | dbb9bad8a76b0d38431c331c2d80a43ea2b37893d5eab4088e8c73b5dc80c67e
C4844 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\CLAIMS_PLAN_ID7_r2.txt | 7053a4bd5b12ab43e4c028f3aa662480c534f490367b37cb9f3d0d3d6f237939
C4845 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\gate_PLAN_ID7_r2.txt | 5ea68b2d56c219ed63ceaf8732b22af67de94f78459364b3ddb94389c3be59a5
C4842 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\accept_id7_r2.py | f462eec3dc7fe8e33b4e8221ebbc1c5bc75331a2bdfd05e2e1e0a0ce5ef9da0b
C4846 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\stage7.py | 624dd7868572e5c6290fa0d8aabe6c90825fd24b164e6735883f94f3a52b0d8e
C4847 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\stage7.txt | ce25e62e511ccea94317848c2e01fb9b95f9c44b83995ded2e71b2619151abc9
C4848 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\accept_id7_r2.py | f462eec3dc7fe8e33b4e8221ebbc1c5bc75331a2bdfd05e2e1e0a0ce5ef9da0b
C4849 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\accept_id7_r2.txt | 9fe114cab842d10c3428d6dc5e5df70adb5d1914bbb16dda88a42bac01255cf8
C4911 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\ORIGIN_REQUEST_N.json | 9 | contains "unitraj_cu128"
C6324 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\ORIGIN_REQUEST_N.json | 4422a5ffb94d330c87db37c6b27b754137d9d9d28e7b6f8b623cd3a6b4d430b8
C4939 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\P06_ID_29Q7.sh | 62 | contains "LIMIT[key]"
C4940 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | 46 | contains "request_sha256"
C4941 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | 52 | contains "stdout_sha256"
C4942 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | 43 | contains "request.txt"
C4943 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | 58 | contains "host=%s rc=%s"
C4926 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\receive_id7.py | 103 | contains "def receive"
C4927 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\receive_id7.py | 123 | contains "equal('real exit'"
C4814 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\accept_id7.py | bf71f9c1dcfcfaed3c19187359b4d3d5f04f7aa4579fe81d02340bc6524b0d9c
C4818 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\accept_id7.txt | 31caf5c544487bfbfc527a79f2695ee66c2262fd1b6775f9479a172ca466cb78
C4819 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\terminal_accept_id7.txt | 0983f5b5e1f85d2b35192d6a8f325d2df416fd947a391c8474e5276666328a33
C4950 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\accept_id7.txt | 107 | contains "NEG C.crlf observed= terminal expected= encoding"
C4835 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\raw_crlf7.py | 6fd6e33c5a747bb0bb5cc41874d05645164de2c6dc4682d8f58306127c4396df
C4836 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\raw_crlf7.txt | 1ab19ecd8eb689831661ed8eae4b7e2be736bf67222cec4d5fc395154b8eecb8
C4951 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\raw_crlf7.txt | 37 | contains "RAW accept_id7.py 297"
C4952 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\raw_crlf7.txt | 76 | contains "RAW receive_id7.py 131"
C4953 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\raw_crlf7.txt | 61 | contains "RAW receive_id7.py 65"
C4954 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | 53 | contains "write_bytes(so)"
C4955 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | 57 | contains "sys.stdout.write"
C4837 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\echo7.py | d36bcbe817d0006f371761b7709bd7f6151320c70d416c48b0314e27824166c5
C4838 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\echo7_raw.txt | 39f23ce0b9e04c59e5ce4aa01317efe5a479accace7378c2573259547dada6a0
C4839 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\echo7_terminal.json | 228509b18962bb4d09f4da2f99bd1bd383689a846f9221bf6855ebb462da600c
C4956 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\echo7_raw.txt | 11 | contains "7b7d0d0a"
C4958 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\echo7_raw.txt | 7 | contains "PLATFORM win32"
C3356 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\lex_id7.txt | 4 | contains "已核首错原理"
C4840 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\echo_r2\reason.txt | 1197bf8c3c0c2023a2b2d4e57af02e5e082b5403407f31140d4c78e342eab872
C4841 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\echo_r2\fixture.diff | 49d0b44ec022a2a6b2b24b5e9d1ab2371d8a2ed602b0efb3502035336ba161ce
C4957 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\accept_id7_r2.py | 297 | contains "output=(out.decode"
C3529 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\stage7.txt | 55 | contains "new file only L297"
C3525 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\index_id30.txt | 55 | contains "COVERAGE from retained output"
C3526 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\accept_id7_r2.txt | 107 | contains "NEG C.crlf observed= encoding expected= encoding"
C3527 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\accept_id7_r2.txt | 166 | contains "SUMMARY ID7 synthetic POS NEG"
C3528 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\accept_id7_r2.txt | 168 | contains "RESULT: PASS"
C3435 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\echo_r2\accept_id7_r2.txt | 9fe114cab842d10c3428d6dc5e5df70adb5d1914bbb16dda88a42bac01255cf8
C7813 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\AUX_QUEUE_29Q5.tsv | c26355b230ae2772ecf7c8b0bac19145f8b85e6d19608932833fb513e2166d76
C4934 | line | T5\cl_mainline_coord_resume_20261226\takeover\records\AUX_QUEUE_29Q5.tsv | 27 | contains "同版 CSV"
C9660 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\step_q\HANDOFF_N10_LINKS_29Q.md | 7c0654c01f1fa7a4887204369a0fc2159dacf86c2e00b862b0a9269a5cf5fa6d
C9661 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\step_q\CLAIMS_HANDOFF_N10_LINKS_29Q.txt | d51f80085e38b37dc8d3d96a429c99406ecf065f2f4be99f23493fc6d5d80fa3
C4937 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\step_q\HANDOFF_N10_LINKS_29Q.md | 22 | contains "不能作为已算"
C4935 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\step_q\HANDOFF_N10_LINKS_29Q.md | 23 | contains "ACTIONS.jsonl"
C4936 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\step_q\HANDOFF_N10_LINKS_29Q.md | 26 | contains "CL152 生成与 CL168 消费"
C3533 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\step_q\HANDOFF_N10_LINKS_29Q.md | 27 | contains "四份目标表"
C3013 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\scan_30a.py | 7b17bfa169d7c791749e289db0d7e2c76c7c108e62a384e0e103ff94404f1a57
C3014 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\scan_30a.txt | 64afa65e515e096ba63dadb324a271d710b84c4d6ebe794738141f639619ef75
C3440 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\scan_id7.py | bc288d55fceb456e233ce90981d45d7c8f2fd0fe05c492c2ea6c4eb4879413ac
C3441 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\scan_id7.txt | b031d57ac6e62d3bd9bac2499f6334eb0a83abb8b1983b7a214425195ad3f30f
C3810 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\end_id30.py | 78ad44ed64025ddc44849c85ccc4255c4db0daab0f27aaded7a38f5df01057bf
C3811 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\end_id30.txt | f483be124318d381fe391d23dc2a257bd4c39b153d736990743404d1e53897ea
C4820 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\volatile_raw7.py | cc6f6df6c5c71a30c138c387abc1949b8adba9ebc8edd6c7e87fe86a271dd107
C4821 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\volatile_raw7.txt | 3d0333bb2e0e0b2377f71a001085292469aa41d90a4a1577e34f90d52efa00fd
C4822 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\restore_edit7.py | fec2ef9517098092afdb00aa44d36697c8d84c64ad7524baf536f1b5f8fded7b
C4823 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\restore_edit7.txt | e155f7cd7b9f0e63059105e82186bc274da87af1df7602cbda4bfb9c2d7679b1
C4824 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\volatile7\first_lookup.txt | ab5d3e691a8240472e70cc336f7fb00f5e149a4bf3ef1f998b3650266926303a
C4825 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\volatile7\reason.txt | 31c6ca59200feee8e1e2fa029d9ac47d583ac19c96c8bfcc6b293fc25ed648f6
C4826 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\volatile7\lookup_old.js | 6f45bebd78405e20bceec63de7e0f1e962e3e7ba18a53c34cef3758b6e9158cd
C4827 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\volatile7\lookup_r2.js | 3d76e5b3b51d57bcdeafff1bb77938189e7ba4dc3af282a519961db956d94cd2
C4828 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\volatile7\lookup.diff | ee79ccd1e67fd5b5f9432fd35104bfc55217baedae803d78358ff4302581daff
C4829 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\volatile7\lookup_r2.txt | df57770951935e2aa851ac0f1ff2039378c1c6c738ec8ca06cf7f81062903670
C4830 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\volatile7\original_33197.json | 82817e429422906d89faad9289611c9067169010e2355761ee5cbd25863b85c7
C4831 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\volatile7\original_33215.json | 46a78cb4f5849798ec705a10bb2ae0cf37e707d3d4db1078b38a53e194ee3d71
C4832 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\volatile7\original_33217.json | 85ed3473347753db6ec2259ad0989c9cef9aec0f6befe7a9ad95b5890a690046
C4833 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\volatile7\edit_a.txt | c9cad3b128e16d00289c39293b000b67ee53bc3509764b3404d407a1ced01a23
C4834 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\volatile7\restore.json | fab93b322e8749ec102e6f1a3bdc0f317c11357e5f610ce9c67881adbdca73f1
C3404 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\record_edit30.py | 307edc05201fa13b971debbd790e5fbb477a6cbb0d62bec5e733284f687c182f
C3405 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\record_edit30.txt | e74952055ea9001fe7ff024c994c41c39016fc4ae38bb3696e92879df0a78309
C3406 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\editor_id30\lookup.js | aa34b29d665a2c91806399e44807ae5697f5d0d2665c5834e77cda1f1395855d
C3407 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\editor_id30\first.json | 4d4e1ba7faf9e67c90158ec7bd036fe6775347547904ee6056ebc89032a776e1
C3408 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\editor_id30\diag_key.js | 9bc7612b48115d48fa299d49c36d84d602146d0e83b7574d32f67e1bae4a722a
C3409 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\editor_id30\diag_key.txt | bdf6d8d7d8a9a807c66ace9183044e8481750d1db59311a3f51182917a5402fd
C3410 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\editor_id30\reason.txt | ac9c10989fce0480d8817392a3035f64867ad2c93ba7558a8360e7a0b219b12f
C3411 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\editor_id30\lookup.diff | 7e37b82a3be609aec7a45bb4a5dc565b8134a46e0a27ff63cc26f3acba4d1014
C3412 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\editor_id30\lookup_r2.js | e160b3e5d67fc3e7d768fa1c873370bc8386f1e266b5a81db42f2db26c1693b6
C3413 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\editor_id30\lookup_r2.txt | 1e49e815555f02846f1abf5615db25002877353d5e39280781c326bc8fc6fd6c
C3015 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\lex_30a.py | 454a9d6d3d89164cd1475cadd11d69facbd5f4de3b12ec5253a2c47d0cd46e9b
C3016 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\lex_30a.txt | f77d8cd001069cd384e9d028f99c5599d0a1f19005676197e63a7a42b72084ca
C3017 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\HANDOFF_P12_30A.md | 76f71aba408e4002f166eb310c8f2824be6585cbb9b4910877bb2ab852900eb5
C3018 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\CLAIMS_HANDOFF_P12_30A.txt | 2be1ae77a2a6dbf61319f7151d01b442f62665dc870d0bea2b12f278ca62022f
C3128 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\scan_30a.txt | 133 | contains "shell 33387"
C3129 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\scan_30a.txt | 182 | contains "SUMMARY 32954 33522"
C3130 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\scan_30a.txt | 183 | contains "FLAG lexical occurrences only"
C3131 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\scan_30a.txt | 185 | contains "#12873 on 2026-12-30"
C3442 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\lex_id7.py | 3807a6d653c149c24b26666d602316407d6b032b205e856aacb8f23d922851a7
C3443 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\lex_id7.txt | b433605effdc7e69c27064a3812273a0b6cea08d2a15e19dcfacc0ef36184360
C3337 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\scan_id7.txt | 149 | contains "shell 33903"
C3339 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\scan_id7.txt | 210 | contains "SUMMARY 33523 34054"
C3340 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\scan_id7.txt | 211 | contains "FLAG lexical occurrences"
C3347 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\lex_id7.txt | 44 | contains "CONTEXT 34019"
C7189 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C3614 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\records\scan_30c.txt | 92aac16c8c0e91676766b3c83cbcb2a90654af6171fc793e3b43b69593bee3eb
C3616 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\records\lex_30c.txt | f95874915f418d1efdb7f364070ca64c17fe9acea7488285911442e0cf5e26c8
C3613 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\scan_30c.py | ed5db6f0dc76a2121eb2913aa450a1b845dfacfeb5157f0d871d39a271c1407c
C3615 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\lex_30c.py | 03e2af44dcc743feb848c507b5f13a2ecc28e8086b6f896dcb1e26cbb87e2828
C3617 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\HANDOFF_P12_30C.md | b9b4bd42d67c4476d7344ef152095b0ed8685bd172fe3f596158f43296ca36f3
C3618 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\CLAIMS_HANDOFF_P12_30C.txt | 94d368b5c7c015681505baea89d65ee65c490670f902d65175a963447cb59ecd
C3800 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a_cl149_r2\raw_c3352.py | 4eccaa9147f9d1f53510b7a9e24f4e3798cfdcb7986eeb5934d294f9320c67e5
C3801 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a_cl149_r2\records\raw_c3352.txt | 6c935037178336da5889bcbdec51b6268852be340fd05912238d6b43ab1ceee4
C3802 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a_cl149_r2\amend_c3352.py | 67496bc04e6fb64bb319edbe1b265b2d16f70b318d70f5ff5f20fb2f6010864d
C3803 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a_cl149_r2\records\amend_c3352.txt | 8ed6aa7554669fb01931902e7a2c9b9caf6e3e91d572182cec3985cb4c846001
C3806 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a_cl149_r2\records\gate_HANDOFF_ENV149_r2.txt | 1cf6f619b59405c1351470ba1943d4a8ef0b2020e71f1b39d0811d2dd2c9e1c6
```
