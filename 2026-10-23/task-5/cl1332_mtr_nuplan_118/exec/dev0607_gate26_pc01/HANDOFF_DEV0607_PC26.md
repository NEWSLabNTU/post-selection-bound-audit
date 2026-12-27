# MTR nuPlan 开发集 06 与 07 起跑前交付

Tier 3 - 一次真实打开可能耗尽对应用途的读取机会。本件只交本机候选和验收记录，四次均未批，缺证继续停在准备阶段 [C01][C03][N01]。
Action: none
台北 2026-12-26 15:43。交主线核收。未上站、未发令、未读研究输入或共用访问日志，未动 08。241 的 WOMD 岗从打开标签到主结果封存期间，四步全部避让 [C01][C03][C43][N01]。

## 第 0 步与补正

原单和补单的正文、回执摘要及末行 RESULT: PASS 均核符。复核未见新的证据冲突。把关稿第 28 行当时未见填签交付，现用接收记录第 31 至 33 行及 241 第 12665 号补齐。走查第 61 行关于不算收益的说法按把关稿第二节更正，见第 5 项 [C01][C02][C03][C04][C05][C06][C09][C10][C40]。

原配置检索把 Get-Content -TotalCount 1 交给 ConvertFrom-Json，原样诊断只有左花括号。首错和诊断保留。依补单改成先核同一份 06 S03 原字节，再用 json.loads 全文解析一次，打印结构后取顶层 a1。两包部署清单对此文件给出同一摘要。未沿 files 打开任何引用，未把名单身份摘要当 A1 文件摘要 [C03][C18][C32][C33][C34][C40]。

## 六项验收与适用范围

执行前的 PLAN26 逐项列出脚本摘要、预期出处、通过与单改拒例。准备程序记录 116 行观察与预期，合成记录 188 行，含成员、正例和预期拒绝。两者分别退出 0。计数来自扫描记录，非独立试验次数。原两颗全量演练各 51 项及其中 36 次开前拒绝只核原文，未复跑 [C21][C22][C35][C36][C37][C38][C40][C41][C43][N01]。

### 1　两组已签材料的边界

第 12665 号输出第 16、31、62、92、110 行及各自 RC 行支持两颗填签、独核和包装器退出。逐颗 ORDER_OWNER、ORDER_RULING、PACKING_OWNER、PACKING_RULING 的 FILE 与 SIGNED_FILE 四对相符，路径和完整摘要在 bindings 的 fixed.signed。每颗 R4、R5 共 12 个反例，含两种空白，均按原验收拒绝。保留次序和装批超线及原签字含义。原 check_signed 用 scoring=False 核入口，装批另查 access_gate。未做 F3，未证明真实评分分支通过 [C09][C10][C11][C12][C13][C26][C27][C40][C47][C55]。

### 2　四套独立候选与最终字节

review 下每行四件依次为 request、worker、launch、bindings，后缀均为 .in。PACK.sha256 逐件列全摘要。JSON 外包明确标记未发或阻断，不得当请求或命令使用。合成只核字节、槽位、命令结构和替身状态，未运行入口或 shell [C35][C36][C37][C39][C41][N01]。

|顺序与文件前缀|实值依赖与候选原件|
|---|---|
|01_s06_f3|先对共用日志和保管方排期。仅 06 判定专用授权进入 GATE，795 窗 [C01][C44][C45][C46][C47]|
|02_s06_score|先收 01。沿用其最低可用性授权引用，另要 06 评分授权 SCORE、01 核准的 F3 文件引用、装批结论摘要 SETTLED，2915 窗 [C01][C48][C49][C50][C51]|
|03_s07_f3|先收 02。仅 07 判定专用授权进入 GATE，795 窗 [C01][C52][C53][C54][C55]|
|04_s07_score|先收 03。沿用其最低可用性授权引用，另要 07 评分授权 SCORE、03 核准的 F3 文件引用、装批结论摘要 SETTLED，2915 窗 [C01][C56][C57][C58][C59]|

**每步独立定稿，严禁预签下一步。** 先按 PACK 核相应四原件。固定同颗 R3 包清单及 24 项、登记、检查点、正式与证书索引、装批回执和签字链。第 05 部署稿的 RANK 与 B10 由 r06 复制至 disp_r2，第 13 填签稿用该位置。索引使用 INDEX.json 的摘要。两份清单与部署表已对照，未重新计算站点源码、研究文件或签字件。现场仍要逐一核实路径、摘要、嵌套引用、解释器与模块来源 [C11][C15][C16][C17][C18][C19][C20][C26][C35][C40][N01]。

**填值顺序。** 每个占位只接受 bindings.substitution 指定的来源。真实授权须逐步核本人原批、用途、种子、有效期、登记文件与摘要、非草稿及原访问门。GATE、SCORE、F3 整个字段替换成 path 与 sha256 对象。另核 F3 两份一致、同颗同正式账同名单、dev、非构造、非演练、判定通过且完整对账，取主份。评分的 decision 指签字裁定，receipts.disposition 另指现场以原函数核出的 settled.json，须逐字段等于返回值并为 settled 和 include。不得拿裁定摘要填 SETTLED [C23][C24][C26][C27][C35][C36][N01]。

A1 和 GROUPS 只填同颗 r3_full 的 A1.primary/A1.json 与 groups.json 在另批现场核验后的文件摘要。核 A1 名单与 S03 的 a1，分组依原 manifest、provenance 和同颗账本逐键核映射及完整唯一性，缓存按账头摘要。旧演练复用的是无标签映射和名单，禁用构造授权、构造回执、模拟日志或模拟判定。缺实物身份即停。LOG 只能由共用日志保管方交现用 241 正本绝对路径及对应 PC 本，一并核编号、文件身份、权限与卷。现有材料未证该绝对路径，不能另建替代或从演练编号接号 [C01][C06][C15][C23][C24][C29][C30][C34][C35][N01]。

**字节复核。** 核现场后定 PRIMARY、BACKUP 与 LOG。只取 UNISSUED_TEMPLATE 内层，按 prepare.enc 的 UTF-8、排序、紧凑 JSON 加单个 LF 写出新审稿，拒任何未填项。先核 request.json 全字节，摘要填入 worker 的两处 REQUEST_SHA。只取 UNISSUED_SCRIPT 解码原文，保持 LF 与末行换行，核 worker.sh 摘要。再将两摘要填入 launch 原文，核最终启动字节。三件及新绑定表由独立方对实批逐字复核，保管端与站点副本对摘要，送入前再核实余、日志和时窗。任何变化退回，不得现场临改。未产生以上正式字节 [C01][C31][C35][C36][C41][N01]。

**脱离登录。** 预定原机单步私有控制根 site_20261225/dev0607_control/步骤名。保管端同一时刻只交一个号，先核未发无在途。原机独占 mkdir attempt 后才开同名独立 tmux，限核 0 至 7，禁卡。由 worker 在原评分子进程退出后独占写 attempt/EXIT，核步骤、请求摘要、真实退出及原机任务终结。控制目录下的 private.out 和 private.err 只留原域。断联只查原号，不依据 SSH、tmux 返回或会话消失判完成。无实退、已有 attempt 或任何异常即保留停报。跨号互斥靠保管方排期，单号目录只防本号。241 尚无本候选的断联、锁或真退实证 [C01][C06][C15][C35][C36][C41][N01]。

### 3　两卷和单份风险

候选父目录 /home/thsxw/cl829_mtr_scoring/dev0607_26 和 /mnt/evo/thsxw/cl829_mtr_scoring/dev0607_26，各接对应步骤名。子目录保留给原入口新建。控制根在 /home，日志按实卷单计。第 47 件台北 12 月 26 日 00:45:46 的旧快照只供定位。每步临启记录同刻 resolved、st_dev、底层设备、权限、实余、已承诺未体现写量、同时段共用写速及预计新增，别把同盘目录算双份。/home 低于 200 GB 停。两端均足后选写入少的一端为主，同负载取净余多者。任一项未知停，选择变化重核定稿 [C01][C06][C14][C24][C35][C36][C41][N01]。

规划字节估算按每账 2563170 动作、2915 窗。每动作与每窗各暂计 4096 字节，主端每动作每账另计数值界 2048 字节，每卷另估 268435456 字节，控制项预留 67108864 字节。单次评分主 31788548096、备 21289803776，判定各 268435456，控制另计。这是排期估算，无上界保证。实启须用原域可核写量修订，日志增量和同卷占用归实际设备，承诺只扣未体现部分 [C19][C25][C28][C36][C41][N01]。

仅主端有 ACCESS、READ_COUNTS、ORDER、失败记录和两套数值界。前两者失败会丢打开或读数证据，事件失败会中断后段，失败记录自身也可能缺失，界失败可被捕获。每项单核，不能以双份得分推定其他文件完好 [C05][C23][C24][C28]。

### 4　开前属性

台北 12 月 8 日 00:06:55 至 00:07:01 的第 6368 号第 8 行，完整路径见原行与 fixed.h5，50936357525 字节，Unix 整秒 1795341705。仅为 Wayformer 07 判定前的一次预检。第 6391 号评分预检没有这一项，两个实际打开时刻均缺独立属性实测。逐次只按相同路径、字节、整秒核，缺项或变化即停，无亚秒推断。属性一致不能替代内容鉴别，打开后仍按原描述符核整份摘要，不符按已耗不可用处理 [C03][C08][C23][C35][C36][C41]。

### 5　收益隔离

原评分实际写逐动作收益和每窗最优替换。三颗原生误差到齐并按登记锁定 Δ_MTR 前，禁止任何人汇总、打印或转出这些量。更正件第 3 节第 5 项后置。三秒终点误差仅描述。主备复核及独立重算对外只给通过数和摘要，失败同限，原错误详情不转。替身拒绝额外均值或最优项。此项仅核出口契约，未执行实际重算或评估真实异常流 [C01][C05][C24][C25][C28][C36][C37][C41][N01]。

### 6　逐次收尾

本机保管方与站点逐笔对用途、种子、正式与适用证书摘要、前缀和最新编号。日志表格与标题取最大显式号加一，锁内预约 reserved_before_open，单核 ACCESS 的 opened、usable、摘要和同号，独立核 READ_COUNTS 去重、支持及闭合 closed。预约不能证明实际打开，open_failed 也不能排除文件描述符曾打开。日志分叉、缺证、占号、非正常收尾或不明一律停报，禁重开。每笔外部退出与访问证据分开收 [C01][C23][C24][C36][C41][N01]。

判定核 795 窗与原两项比较、passed 和双份 F3。评分核 2915 窗与两账各自主备 RECEIPT、ACTIONS 和 WINDOWS 摘要、无缺件、写失败或待裁项。依 ORDER 核正式提交、正式界阶段、证书提交、证书描述，逐查 FORMAL_RADII 与 CERTIFICATE_RADII 的文件、回执状态、输入回执与摘要，另核 CERTIFICATE_F3 双份描述及证书相关失败标志。描述不充当正式判定。界阶段已结束或退出 0 均不足以认齐。局部失败保全已落正式成果，逐项列缺停报 [C07][C23][C24][C25][C26][C28][C29][C36][C41][N01]。

## 前提与命令扫描

前提按下方 claims 逐件定位。第 0 步用 C01 至 C05 和 C32 至 C34，第 1 项用 C09 至 C13，第 2 项用 C15 至 C24、C26、C27、C29 至 C31、C39 及 C44 至 C59，第 3 项用 C06、C14、C19、C24、C25、C28，第 4 项用 C03、C08、C23，第 5 至 6 项用 C01、C05、C07、C23 至 C29。背景为原走查和证据清单，历史引用以本件写明的补正为限。工具为 C33、C35 至 C38、C42，原输出 C34、C40、C41、C43。所缺为尚未交来的现场证据，不作文件不存在的断言 [C01][C03][C40][C41][C43][N01]。

本会话 Codex 扫描原文见 records/scan01.txt。台北 15:27 起至扫描调用，序号 10491 至 10827，共 47 条调用，词法命中 0。范围含本次首错，源码中的 replace 是字符串操作。扫描未展开 JS 与宿主内部调用，手补为本机读文、查看文件名、写本单独占目录、摘要、一次配置解析、准备、合成与扫描。扫描后仅整理本目录记录、核摘要、撰本文及文证核验。未执行模板，未新增 SSH 号。工具按自身设计读取所绑文件 [C32][C33][C35][C36][C37][C42][C43][N01]。

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_NUPLAN_DEV_FOUR_PREP_20261226.md | 271e53ab802b8b0c08aecdbfd489b15a8ec91bc758ab598982dbaee65320c5c7
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_NUPLAN_DEV_FOUR_PREP_20261226.txt | a7a893a00eaab76141179480a667303631766bbb6afa228607833974371a12e9
C03 | sha | T5\cl_mainline_coord_resume_20261226\takeover\SUPP01_NUPLAN_DEV_PRECHECK_HISTORY_20261226_r3.md | a31e0fe9f808aad9cd9340eb272d1c781f793ca5ac28fa6bee3d054ab8adf021
C04 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_SUPP01_NUPLAN_DEV_PRECHECK_HISTORY_20261226_r3.txt | 3cce6342e7c8db5e59c6acce0d2c162542b6cf5aa2ba7e05a5702a1e23efc015
C05 | sha | T5\cl_mainline_mtr_nuplan_dev_20261226\GATE_WALK_EVIDENCE_R2_MTR_NUPLAN_DEV_20261226.md | c7a508bfb2102d0b1266a498b307ffac081aedd20feb4b35eb1c7eea1e80bfc8
C06 | sha | T5\cl1332_mtr_nuplan_118\exec\WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md | bdfd614325522acca5300bdc8be1ea93abcac7d07d0c540bebce20d20dbf740e
C07 | sha | T5\cl1332_mtr_nuplan_118\exec\EVIDENCE_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md | 10ea32c60c2455005ba1a52440c0550e9c0d087d931376eaa0dce82253a16bc2
C08 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6368_10.4.42.241\stdout.txt | 7189bf6f46009b919e87ec1d9ddd8b725771510e5aa4bddfff06f12bd3ff4bec
C09 | sha | T5\cl_mainline_coord_resume_20261226\takeover\TAKEOVER_RECEIPTS_20261226_r2.md | 195cba5bc8156b06031c919c6c0c3743a4de504845328d147b53318ffa4f0246
C10 | sha | T5\cl1332_mtr_nuplan_118\exec\site241\out\d13_sign_real_01.txt | dc7473502408d9db74224d4d3f809a5b08343ee7a4e87f98c8d0fc425f9014ad
C11 | sha | T5\cl1332_mtr_nuplan_118\exec\site241\remote\d13_sign_real.sh | 0cd8cefedce1c9765436c7dbfdfae28fd2e1fb28e89b7d062bbd25c82eaab940
C12 | sha | T5\cl1332_mtr_nuplan_118\exec\dispositions\sign\check_signed.py | 241fd8bd2b08ce1d443f0ebf0435f134417591f92f4ba5e349e8063d84c2fc28
C13 | sha | T5\cl1332_mtr_nuplan_118\exec\dispositions\sign\ACCEPTANCE_PLAN_SIGN_REAL.md | de13e464e68985d304cbbc7d63686baa1053e9065098ee9932094e0f49afeeb9
C14 | sha | T5\cl1332_mtr_nuplan_118\exec\site241\out\c30_disk_01.txt | 74562573cda17ac99ff79a54d93c1133ba89cd5a9ce79ad8afc38e97f1e59a7a
C15 | sha | T5\cl1332_mtr_nuplan_118\exec\site241\remote\r03_full.sh | 454094fcc9cafbf7f07156af6782b6f3b051626fd56d116d173ee546d5a0f109
C16 | sha | T5\cl1332_mtr_nuplan_118\exec\site241\remote\r06_disp.sh | a27301703345f0029594f85670b4393e889f3a2c0e189f8eaa0189050fc5fee7
C17 | sha | T5\cl1332_mtr_nuplan_118\exec\site241\remote\d05_disp.sh | af93c6f5a7c8a899b0682401879b536d5c49c207802ff725860b641527b1e53b
C18 | sha | T5\cl1332_mtr_nuplan_118\exec\site241\remote\d03_scoring_r3.sh | 3c09888670a906ee223316bf89ea3d62179566dfd33e2c5881a732ebc5690230
C19 | sha | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\index_all.log | 45cba64b4086b28bd552f1247c93a458ea163c0c31db13950b826d30edd8190b
C20 | sha | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\packing_same.txt | b3fd05397021d6d2cced30731eb153e554ab053719e994a97a458293794d1660
C21 | sha | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\full_s06.log | 88c3629543968b2ac9fc0fd09a45a6f08d4c1999111d29655fedde47f5d21772
C22 | sha | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\full_s07.log | a6fb0ffef415fc1517d2c055456cb3f54c8cc0cbe6ca7f617040b3e7eec10478
C23 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb
C24 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3
C25 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 74459d6e5716784bdb3c448908eecfb132f72e04295888a5fe9cebfccee887f9
C26 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\preconditions.py | f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60
C27 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\packing_gate.py | 9119af799c85100e1df7f6c95dbbefdf98fdfa5f6047986f6a6c51cceda10b45
C28 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\scoring.py | 0b5cd29df584a2491e69c55aa114da418c5a4c683398e1fcacc778013f9fd07e
C29 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\f3_inputs.py | 8a0ba0883c1305e366ebd538aad13d4f4ad2d00f4c50c0ef9e27ce6958d60064
C30 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\rehearse_mtr.py | f4a559317e3e59732cf4ac18c0ed19ec3465eb8ba7b25af4d459347845b52fb7
C31 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\storage.py | 3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65
C32 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\records\source_lookup_01.txt | 98c6c4350c3a16f9ce8e8e20d4aec1a0f7dfd7c3e40de60cd3fec5ebfe03b6e7
C33 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\extract_schema.py | 02a8df1fd9bb14122d7f955892de1ceca578d9500cfa6325a517147b562cad75
C34 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\records\schema02.txt | 68c2a2b77d9f76a622def29c57771d8ea66db8ca5a478acf0fa533cbb77be90e
C35 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prepare.py | 45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423
C36 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\desk.py | 8f7bce5743064e9bef0837788967ecf44a54e1e5aad9dc599afb0079e9600baf
C37 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\synthetic.py | f86679943b04120a701976abdeac0a744c3f4845054516aaceb5d44d470df648
C38 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\PLAN26.md | dbc953cc6967da3f5504f9de8620a55b5b35f48d53330f9d5bdb88c5accbb6f1
C39 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\PACK.sha256 | f80b622ab370cdd77d05e7a06dac8767324d86f925b50b9ee7408c208ed13793
C40 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\records\prepare01.txt | d7b0f481bda2627c04a87b45922b665a33955fab0dee0d66da4e0900a89690b3
C41 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\records\synthetic01.txt | 69bf6efa8836268b4da1c9e92a113af5089be76f48f6cf9656954568d36e7d30
C42 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\scan26.py | 498cd73ca75af9f368f0681ee45c27b9dbfb761db89092b38faa384187d80031
C43 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\records\scan01.txt | 70e5cda1f0a79ff3db287f9bc8f8485fba198af5bff3785ec6669b7630534a41
C44 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\review\01_s06_f3.request.in | 2d3b09431eb555fa7913a399ef9c75a2af81c65e58e16d128dc22d2c5d4fb3c6
C45 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\review\01_s06_f3.worker.in | ce11cf87c0985ef77e439088229acdad4399fd583d358c15cfe54115d2de1675
C46 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\review\01_s06_f3.launch.in | 2765dd254ecb670f64582cb663b9910e4f9779c9aba384dee0328d9ec1294235
C47 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\review\01_s06_f3.bindings.in | 9428ffa0f59645f299cc146b47606a2af43c2dd33115606dcfa09811282184ff
C48 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\review\02_s06_score.request.in | 08dd30dd88c68ac7a8cff8de5318ac5d08330d87797891ec194c7a7d59900116
C49 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\review\02_s06_score.worker.in | 78410a407a47b889dfe518be60588171e27e6ec1dfcae5d0630354f0ab3735a6
C50 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\review\02_s06_score.launch.in | 6d02d0c63f83c9f7315e88154c96272422f2e32ff3e8b9f4745d90b77b4ad7b0
C51 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\review\02_s06_score.bindings.in | f0a663237bb14cf7075ddf753800980e00916a13c69941db3d0c93dd788d676d
C52 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\review\03_s07_f3.request.in | a9e0f0933108368306c5197780c576fe16181b2ec3ebc9e77a24e39c8e90291e
C53 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\review\03_s07_f3.worker.in | efc137a256eaeb52a48709c5b3c2bcb09270a46fcf72e15104df056a76383ec4
C54 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\review\03_s07_f3.launch.in | 489a4e5fd3ec2eac66b1848cdf3aea36b4c276dbdeaed28b96a60765b13c5862
C55 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\review\03_s07_f3.bindings.in | 37c8cf9c9659ef0cc67c5363af69e0f137b25fcf8b63c68b171218b55152c61a
C56 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\review\04_s07_score.request.in | 2854c756b4f05583187af5be8e220cbe1e64d1b2449b74713f92fc0e6679c315
C57 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\review\04_s07_score.worker.in | c10039e286ab34a68fef4442040a24f4295b19d013226ad550c86eedfe378a77
C58 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\review\04_s07_score.launch.in | e8178302ceaee4ff055072fa1639645a214eea316995b1e1b4de5ad72f71c1d1
C59 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\review\04_s07_score.bindings.in | f7bbdec0053016f6132eda3126f45431288f721fd5dc3b53cc6cf38c3b2f61ee
N01 | nocode | 本机候选的工程选择、排期估算、人工交接责任和未核范围，不代替现场或本人批准
```
