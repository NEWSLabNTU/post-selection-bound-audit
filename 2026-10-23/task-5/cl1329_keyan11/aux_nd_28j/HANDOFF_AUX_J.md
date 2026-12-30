# 科研（11）28J　四支独立接线与六项出具证据 [C1900][C1901]

Tier 1 - 窗键、种子过关位、动作来源或重抽分母错位会改变配对结果 [C1900][C1909][C1911]。
Action: none

## 1　第零步及本次边界 [C1900][C1901][C1902][C1903][C1904][C1914]

先查本单旁证存在、末行、填后摘要与来令，再核正文。派发、接收、决定、原函数交接及复合键修正共五对，加发布表、纪律、原答索引共十三件相符。原收件第 13 行区分旧函数、键型修正和实证缺口，与两份原交接和本次派由相符。补充移交只取指定行。未见与本岗派由矛盾的原证 [C1900][C1901][C1904][C1905][C1906][C1907][C1908][C1909][C1910][C1911][C1912][C1913][C1914][C1935][C1936]。

本次新增四支可独立调用的内存接线，沿用旧函数和修订版 A25。六项静核追到普通程序及历史行政记录能证明的最后一跳。无现场命令、研究件读取、旧验收复跑或实际产品签收。原停点均保留 [C1900][C1903][C1914][C1943][C1959]。

## 2　四支入口和首次验收 [C1937][C1938][C1939][C1943][C1944][C1945][C1946]

将 cl1329_keyan11 下的 aux_nd_28j、aux_28i、aux_28i_key 加入模块查找路径。按 verify_j.py 的各分支接入。Axis 用本格原窗键、颗号、过关位、原抽号和每抽从零起的窗位置，重复位置全部保留。复合键保留字段类型。pairs 依原序给出每颗的颗号和归齐后的 Cell，保留未过颗，按过关位聚合。每组每抽以组内实际抽中次数为分母，空抽留缺并报无效抽数。上游仍须独证同批版本、轴和原单位 [C1611][C1619][C1641][C1714][C1909][C1911][C1916][C1937][C1943]。

### A25　可直接算，旧 G 另核 [C1937][C1714][C1948]

cells_j.from_g 第 76–94 行。W1 和 W4 是相对校准的毫米增量。CG 总量先减同窗 B。AutoBot 的 S 取动作行，N6 沿旧非零代理。Wayformer 的两臂代理仍受条件四限制。NDPNet 用原记录位，N6 仅有非零代理时留缺。CG 的合计不拆成逐窗位。强修正需按原各颗各折所选臂交对应增量及真位，不能用合并均值补位 [C1611][C1617][C1916][C1920][C1937][C1948]。

两种次序分列。旧 G 对 N6 逐颗按 nact 选 W4 或 W1，过关颗先平均，再减 W4 过关颗均值，见旧乙第 937、997–1002 行和 fallback.py 第 100–107 行。新直算先在每颗每窗分单 S、双开差、单修正负项，分区外置零，再按过关颗及全窗汇总。两种次序不承诺逐位同值 [C1611][C2139][C1714][C1936][C1941]。

未给 prior_g 可直算，不能称旧带已复用。可选 GProof 要核原轴、颗门、抽序、两臂来源及掩码、方向、全窗分母和逐颗逐窗贡献，原记录的签收仍由保管岗核。若只留舍入汇总，走直算分支 [C1714][C1911][C1937][C1948]。

### A24　原生行、替换键和锁首 [C1938][C1947]

menu_j.from_null 第 10 行起。逐颗给颗号、过关位及原序各窗的窗键、keys_of 替换键、轨迹块的替换键、T、e、window 返回记录。替换键按 R、移出对象、移入对象排列。T 为原生在前的双精度米轨迹，每行三十帧二维，e 为对应毫米误差。核两套键、跨颗动作序、支持序、原生行、菜单长度及 actual 中首项与全菜单收益，maxdisp 行号减一定位原替换物理键。无替换时保留原生行。支持由原岗明传。需同窗原序和配对菜单，旧汇总不能恢复完整动作序 [C1630][C1641][C2060][C2071][C1920][C1933][C1938][C1947]。

### A26　原 H 两组可有条件复用 [C1937][C1939][C1949]

cells_j.from_h_split 第 96 行接原四格共同组与其余组，核同序、互斥、并回自有可换。无需 nR 和动作位。按 CG 减 N6、S 减 CG、S 减 N6 出两组及共同减其余同抽点带。三格交集不得代入 [C1611][C1641][C1937][C1949]。

旧乙第 882、1034–1042、1148–1155 行先取四格共同，再逐窗整列比较。第三批第 186 行原声明 C167 记其余组与小层 same_set=yes。old_g.py 第 115–132、151–172 行可取 fields 的第二返回值 split，原打印绑定在上游核。确认同一旧版、窗序、资格、nR、原层、颗门和原抽后，reuse_j.from_old_projection 第 9 行起核计数与原层，取 own 中层号为零者作其余，其余可换层作共同，并核 split。这个条件只适用于原 AutoBot 旧组。无上述绑定时须给原组掩码，不能由组大小反推 [C1611][C1626][C2006][C1936][C1939][C1941][C1949][C1955]。

### A27　层内增量与动作率分开 [C1937][C1950]

cells_j.from_h_layers 第 105 行起。先核同键和各颗一致的 own、nR。旧浮点计数只收可精确转为非负整数的值，逐窗核正计数与可换资格一致。先按 own 辨别旧零号，再把组外改为负一，小层仍为零。原函数在自有可换窗按原三分位严格大于才升层，逐窗对原层。W2、W4、W1、S 减 CG 分层及大减小可独立给出，缺逐窗动作位只影响相应出手率。record、proxy、count_only、missing 分开 [C1611][C1641][C1916][C1937][C1950]。

### 先定计划与独立首份输出 [C1943][C1944][C1945][C1946][C1952][C1953]

PLAN_J.md 逐行列来源、脚本、预期及单改拒因。验收脚本 verify_j.py 每支一次，计划文证先过。四支均退出 0，合计十四项正向与十八个单改拒因和定稿一致。每支输出含前后摘要、观察与预期，合成核对不证明真实部署、资格或签收 [C1943][C1944][C1945][C1946][C1947][C1948][C1949][C1950][C1953][C1959]。

|支与首份记录 [C1943]|正向及单改 [C1953]|本轮新增核对 [C1944]|
|---|---|---|
|A25　records/A25_j.txt [C1948]|四正五反 [C1948]|直算、复合键、真假门、基线 [C1948]|
|A24　records/A24_j.txt [C1947]|一正五反 [C1947]|原行、次序、首键、支持 [C1947]|
|A26　records/A26_j.txt [C1949]|五正四反 [C1949]|双分母、旧投影与直接组逐字段一致 [C1949]|
|A27　records/A27_j.txt [C1950]|四正四反 [C1950]|整计数、资格、原层、缺位仍出增量 [C1950]|

## 3　响应、历史与等次数的出具链 [C1615][C1924][C1933][C1936][C1953][C1955]

**A03**　原统筹移交第 38–40、157–158 行把三格响应表指向科研（11）出具、主线总表（二）判读，另指第四格更正。只取移交说明。原回接报告第 30、43、70–73 行记 AutoBot 初发因 INDEX 行数不符停下，后按 ACTION_IDENTITIES 另版处理。Wayformer 同次初发，原报告记退出 0。NDPNet 单格报告第 45–46 行的 #11517 为响应表退出，#11518 是结构计数，均不能证明第五格成表 [C1934][C1936][C2046][C2108][C1933][C1955]。

resp_run.py 第 209–210 行该版仅接 AutoBot 和 Wayformer。第 254–276 行写窗键、n、L、删除换入、等同原生和删除、有效数、槽内不同数、不可见、位移与重复分组。第 277–300 行核跨颗序并写 model、core、reader、version、ledgers、seeds、cross。须由统筹接第五格共用出具人及 MTR 正式账岗，核含 MTR 的实际写出版、同批 F、逐颗顺序、列清单及成表同号终收。原三格加第四格更正无法补此环，W21 分开 [C2165][C1615][C1936][C1941][C1955]。

**A04**　AutoBot 开发 features_v1.py 第 369–375、394–405 行把 idx_oi、行偏移和窗索引关联。windows_index 有 widx、window_id、vehicle_day、recording_id、N_w、L_w 及偏移。eval_windows 另写 city_stratum、fold、replaceable、ego_speed_t0_mps。第 429–433 行定义各表列序。它给出开发格索引接点，不能外推为 WOMD 拟合日序。原四格查列交接第 53–59 行仍区分首颗签收、逐颗写出和资格 [C1628][C2062][C1920][C1922][C1924][C1955]。

按格接同批主视图、原始全池、未截断原序、锚速来源、资格和对应签收。近静止、历史动态、距离、有效分母、分位单独对，已交路由及旧计数不重做。缺原池不签完整覆盖，不能由替换行数倒推对象数 [C1307][C1309][C1311][C1615][C1909][C1922]。

**A05**　response_core.py 第 84–117、171–174 行分别写删除数 n、换入数 n 乘 L、不同响应数 effective 和占比。render_model_tables_01.py 第 147–170 行消费比例、逐槽不同数及有效数不超过槽数的窗口。NDPNet 原报告第 45–46 行可接到写表和计结构的两个编号。上述列不能证明等次数抽取或 K2 同一候选支持 [C2163][C2165][C2218][C2108][C1933][C1941][C1955]。

原登记引证 C146、C202、C207 未落在本岗可追的普通程序或报告范围，到此止。统筹接 NDPNet、MTR 各原岗给 K2 行名、两类计数、等次数构造、候选支持、实际分母和该版同号收件，已有格不重筛 [C1615][C1951][C1953]。
SUPERSEDED-OK AUX_REGISTER_20261228_r3.md 本次只取原引证位置，不作当前状态 [C1951][C1953]。

## 4　供体、参数和上界的出具链 [C1615][C1918][C1920][C1922][C1933][C1955]

**A09**　第三批原报告第 72、76、151、186 行能接到 #12672、#12675 的同批记录、NDPNet 表 B3-4 和 AutoBot 同集依据。旧乙第 1114–1136 行在 P3 计数一致后，按 stratum_p3、窗位置、速度、canon 和资格传 first_donor。make_b3_tables_03.py 第 94–101 行对 NDPNet 的 I4B_MENU 只转 replaceable、with_donor、without_donor、own_actions_mean、donor_actions_mean、windows_with_different_counts、donor_replaceable [C2006][C1611][C2184][C1920][C1933][C1955]。

菜单计数无法还原供窗映射。cl298_core.py 第 437–444 行的 donor_choice 为动作位置，供窗索引在可选调试支。需原拟合日序、供窗映射、两边菜单顺序及对应交接。AutoBot 部署日序仍缺，Wayformer 条件四保留。不用安慰剂抽号、借菜单差或同长度替代 [C1632][C1909][C1615][C1920][C1941]。

**A10**　第二批原报告第 34、48 行定位 #12653 与 #12663、#12664。第 198、222、242 行的 AutoBot 表 I、J、K 分别是选参、候选内折效用、选中修正与 S 的配对。旧乙第 99–104、947–978 行分设 PARAM_ARMS、TEN、CAND，I4_PARAM 取 chosen 中非字典非列表项，TEN 未含 S 与 Sdonor。不能由 J 补两臂效用 [C2011][C1611][C1920][C1922][C1955]。

fstat_keys_01.py 第 108–119、154–162 行给词路径、形状、类型、键并集与缺键结构。cl298_core.py 第 229–232、296–303、372–380、442–444 行可对 per_fold 及内存出口。原报告第 250–255 行另按格说明。还须原岗逐格提供实际拟合用特征列序、列宽和版本，五臂各折选参与效用、门前打分及预测幅度的写出字段与同版签收。键并集或别格报告不能补向量 [C2332][C1632][C2011][C1909][C1924][C1941][C1955]。

**A11**　deep_sec4_01.py 第 164、234、311、575–601 行区分原生 H 与 B，S1_H 在颗均后按 own 和 common 出点带。t2_01.py 第 268–273、334–359 行 G2 将 H 按全窗、可换窗给逐颗和过关颗合并均值。旧甲第 817、834–837 行 I4_MINUSH 限原分支的臂减 H。校准基线、臂减 H、校准菜单允许不换的上界三者不能互换 [C2060][C1629][C1619][C1615][C1918][C1920][C1933][C1936][C1941]。

原第四节报告第 30、151–152 行留有处理过程和原生口径，首处含停点，不作完整签收。按格请原保管岗对原生及校准两类动作集、同窗支持、过关颗、同抽号、逐颗与合并点带的各自出具和终收。现有均值或合并带不能复原逐颗配对带。以上各号均据原报告，未查原日志。未证签收不推断未生产 [C2012][C1615][C1900][C1955][C1959]。

## 5　前提文件、破坏性命令扫描与例外 [C1903][C1956][C1957][C1958][C1959]

原样附 records/session_j.json 和 records/audit_j.txt。pages_j.js 自本会话 Codex read_thread 取本轮至取页点的两页记录，audit_j.py 按事件列命令和新增，按文件列前提及对应节号、背景、工具。共 66 条命令和 22 项新增，破坏性命令、超范围变更与直接联网扫描未命中。无本次服务器命令、SSH 行段或应有而缺失的指定文件。未证实的历史交接见第 3、4 节，未列实物目录 [C1956][C1957][C1958][C1959]。

v4 E 单列唯一非零命令。自用索引脚本 origin_j.py 在首个目标读取前报 KeyError，首份 records/origin_j.txt 保留。show_origin_j.py 仅打印原始索引和报错，见 records/show_origin_j.txt。原行政引证 C03、C08 带前导零，模板按 3、8 匹配，漏建索引 2103、2108。先写 records/reason_origin_j.txt，再由同一份 records/export_j.txt 补回原路径与摘要，另存 origin_j_e1.py。diff_origin_j.py 所出 records/diff_origin_j.txt 保留完整差异。比较项、顺序和预期不动，仅再跑一次，records/origin_j_e1.txt 退出 0。四支首次验收均未复跑 [C1923][C1924][C1925][C1926][C1927][C1928][C1929][C1930][C1931][C1932][C1933][C1959]。

取页后手补分页器回读和后摘要、底单写入、扫描脚本及原输出、本文、gate_i.py 与所用第六版文证程序、相邻 CLAIMS_HANDOFF_AUX_J.txt 和 records/gate_end_j.txt。取页外事项以各自留证为准。没有据其他会话、隐式库或服务器状态作判断 [C1942][C1956][C1957][C1958][C1959]。

```claims
C1307 | sha | T5\cl1329_keyan11\range_a04_28d\HANDOFF_A04_28D.md | 66655272415609e0ed836f4521e795524565cdc182ff261b19d357e7260b45ec
C1309 | sha | T5\cl1329_keyan11\range_a04_28d_distance\HANDOFF_A04_DISTANCE_28D_01.md | ead42cd66ba4c23cde7087bd0d09f1d692243469d8865295a874e2fc93d8d09c
C1311 | sha | T5\cl1329_keyan11\range_a04_28e\HANDOFF_COUNTS_28E.md | 2286d1bacf22732e6a92c281eec49d5ece95ed9dd7d8fc99d84cae627be005ae
C1611 | sha | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683
C1615 | sha | T5\cl1329_keyan11\aux_28i\records\basis_i.txt | 00b2b6135bcf60d362699be94b05231a0db681008b998619c7357f9b07498a01
C1617 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\B3_CROSSWALK_20261226.md | e5f9c68d0d85828d6aea0ae58a901362e712ba4895733a45105fcd1cb3d960e0
C1619 | sha | T5\cl1329_keyan11\b2_1226\b2_item4_03.py | 890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30
C1626 | sha | T5\cl1329_keyan11\four_tables_28g\old_g.py | 23dd39c0a8f1c9f1fa8e0c5c5e208c689691963c770135bc509a1f13ef9669ec
C1628 | sha | T5\cl162_policy_pipeline_code\code\cl162\features_v1.py | aed1535f657420decc03812d684b1d27409ce2040e59cfd8898ef72e62d91bb5
C1629 | sha | T5\cl1329_keyan11\ruler_1225\t2_01.py | 003ff1d2220dc8cdf1d991cf58d08220a45e1e7c9e78ab133244d7fb6cced5fc
C1630 | sha | T5\cl1329_keyan11\b2_1226\null_core.py | 0cdba311b797362a43d70110a53c72cf0468a1aaecf999078e4c6a4380b3ebe6
C1632 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468
C1641 | sha | T5\cl1329_keyan11\aux_28i\aux_i.py | b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d
C1714 | sha | T5\cl1329_keyan11\aux_28i_key\aux_i_key.py | 125b82840ba47b5e19b8c41662f1c2d5951db21c70798c82970428a7d61e6dfd
C1900 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PARALLEL_28J.md | 50e2011539102ad3d02f1ae22912b78db26aff5102c9eaee505d04de375160b8
C1901 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_PARALLEL_28J.txt | e697e81efcf715ab1a7f1d2e26cc32142fbba352ae413940c068ae0fe7ba2408
C1902 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1903 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C1904 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_and_pre_28j.json | 6a0e140cceaac5d996d55ee28caf4f15974a59d6413a4e79fef7cea313f083e7
C1905 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_AUX_28I.md | b196adf8f934f7ed1f4fd98c8c6984d11e9de96dbc8f3ea6ec2e9444004796ed
C1906 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_AUX_28I.txt | dade7b868d2a20020048a587162d9272b47f9b9a7b71fc7c653cc879a86ee30c
C1907 | sha | T5\cl_mainline_coord_resume_20261226\takeover\FOUR_DECISIONS_28I_r3.md | 6a09a4ffc3f0ab538f15eee76a248e2fd56d1e0f1ea447ad52e64c9e50532d77
C1908 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_FOUR_DECISIONS_28I_r3.txt | 7524e1956693caf4ceefa3883a1ca668df2696e8520a11dbec24171dd44f9fb6
C1909 | sha | T5\cl1329_keyan11\aux_28i\HANDOFF_AUX_I.md | 5afef24b5a29abb6bb25f7730c3203d7fab1f8c1a0ac986c2a71339dc10a6479
C1910 | sha | T5\cl1329_keyan11\aux_28i\CLAIMS_HANDOFF_AUX_I.txt | 45efb737a9262cf8b95aeb7c77241ba0fc62a7b1f1ae9826bf675caeb00b1e0f
C1911 | sha | T5\cl1329_keyan11\aux_28i_key\HANDOFF_A25_KEY.md | 6cc334e629fe78bba3af072205c9c581f7cc5546563de567d010f87966a8c497
C1912 | sha | T5\cl1329_keyan11\aux_28i_key\CLAIMS_HANDOFF_A25_KEY.txt | 3138afcdf4a3afb9466f6ac9be27c9742486c87d087e80b82a158445c366340a
C1913 | sha | T5\cl1329_keyan11\aux_nd_28j\zero_j.py | b72b637b82f199d748417ff4fae7c3a58ff1b1059ea91e69f8f907e7f21b5f4e
C1914 | sha | T5\cl1329_keyan11\aux_nd_28j\records\zero_j.txt | 237db7a6e62cf9e0f64cff10a999def8e72c1f67f3cbbbfe7cd695e3f85c5177
C1916 | sha | T5\cl1329_keyan11\aux_nd_28j\records\ports_j.txt | e56c12a0b1e5140b28f7f83cf41634ee7d1243a9a87640cc45411665e4608851
C1918 | sha | T5\cl1329_keyan11\aux_nd_28j\records\trace_j.txt | f59a55da3549f232f12e6e5a7e24d3f58c7c2e4df8dda99ef5ccd8c04ce8b3f2
C1920 | sha | T5\cl1329_keyan11\aux_nd_28j\records\lineage_j.txt | 2f67e63d5b0fa229032d38b6bf0e4071dbed0bf2c9591c39ad696a7446b761a8
C1922 | sha | T5\cl1329_keyan11\aux_nd_28j\records\issued_j.txt | 13cbdc2a94e9360d03bfbf4598440475059e89992dde224296667186a37ee86f
C1923 | sha | T5\cl1329_keyan11\aux_nd_28j\export_j.py | ddd4498d30fc448ea4d7f1882be339c874047a9706ec7a43952796bdbbd7508d
C1924 | sha | T5\cl1329_keyan11\aux_nd_28j\records\export_j.txt | bbda72b5cebe20b6988d8485c1061893aaa41db71763d7ad7e41e89c4c033341
C1925 | sha | T5\cl1329_keyan11\aux_nd_28j\origin_j.py | ba8d7acc00961efe594236550bd59a9571fe42b5f239d86cd6bc5ad6c2a522e1
C1926 | sha | T5\cl1329_keyan11\aux_nd_28j\records\origin_j.txt | 4244672070e8343cf4f972c6a8b2bf6a1c949c7615ce42706600136c359bafb4
C1927 | sha | T5\cl1329_keyan11\aux_nd_28j\show_origin_j.py | d13b8ae685819bc02091fbcb6b17248c58cce1aa6768d98461fbd6f86890ef84
C1928 | sha | T5\cl1329_keyan11\aux_nd_28j\records\show_origin_j.txt | 2633c742d1f69d5ddf90fa491132ec911dc193c1ade6e4241b519f29d66ee1ba
C1929 | sha | T5\cl1329_keyan11\aux_nd_28j\records\reason_origin_j.txt | 40e1f02f6295d861f43d0a1732c34fcc82f5a7c67f6fb8609fece13db8806264
C1930 | sha | T5\cl1329_keyan11\aux_nd_28j\diff_origin_j.py | c8e9eb79385324a85c296d5b04ebceac534a46861df188f216eb09f88fd4135c
C1931 | sha | T5\cl1329_keyan11\aux_nd_28j\records\diff_origin_j.txt | 51e09ad4058d3aabe85b817f3ec2e1d197641d24d7695c1bdf7ba02ff44b238e
C1932 | sha | T5\cl1329_keyan11\aux_nd_28j\origin_j_e1.py | 5080b32be4635c732ee5de74c404ba9aebf0d9434d2b1b415a98d8d811a9881c
C1933 | sha | T5\cl1329_keyan11\aux_nd_28j\records\origin_j_e1.txt | f346b79df0b9b707756aec82615fa28039a94ef1a27545e98c12560e762e6ec0
C1934 | sha | T5\cl1347_coordinator_20261226\HANDOVER_TO_CODEX_COORDINATOR_20261226.md | 07a108e8a30ffd4f92bd0712907a2e15696e4ec3fa5498996655a41254edeaa1
C1935 | sha | T5\cl1329_keyan11\aux_nd_28j\supp_j.py | 1332ba32bc25decaaad97dbc4e9dac930f4ab0864746aaf9ce9b2e3f9f7d3537
C1936 | sha | T5\cl1329_keyan11\aux_nd_28j\records\supp_j.txt | ed3f8feff4381fd5dcc9ac14c7b9e531b95ff784f25f3f96cb31bb45fbdf62d6
C1937 | sha | T5\cl1329_keyan11\aux_nd_28j\cells_j.py | 8a01bf3f1f27059ad9cd60c35b520d67763ab5daf7e9cd01727ed2ce356b4825
C1938 | sha | T5\cl1329_keyan11\aux_nd_28j\menu_j.py | 17f9857c05ecc3365e583967a4f02e6e919bfa9dcd122ca3079189fb4b6f9245
C1939 | sha | T5\cl1329_keyan11\aux_nd_28j\reuse_j.py | 1c9395538b0e3777ae27cdc7b37aeaa62680154b0364e581a4d453aa150853a0
C1941 | sha | T5\cl1329_keyan11\aux_nd_28j\records\last_j.txt | b3fe5a5d3a115078b6152c48a532561d25a048093da75a487457895b22397411
C1942 | sha | T5\cl1329_keyan11\aux_nd_28j\gate_i.py | 43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569
C1943 | sha | T5\cl1329_keyan11\aux_nd_28j\verify_j.py | 1dcb30894b6dbbb07a46c79a4f59f94ce128cad4578fd01646ad96942cfdff1f
C1944 | sha | T5\cl1329_keyan11\aux_nd_28j\PLAN_J.md | 3531bdaa54d6d9f16676895649eaae41fc743bfb797928aaa0c27a7f0cb060ef
C1945 | sha | T5\cl1329_keyan11\aux_nd_28j\CLAIMS_PLAN_J.txt | daf17bdd1a9e37155aee470b2201fd430507a5d3527a294a416b9f892ce50589
C1946 | sha | T5\cl1329_keyan11\aux_nd_28j\records\gate_plan_j.txt | 2f12025c92ba37ee38597c7558974e1b6c560bc2047d94ca61fb5ff1596398ab
C1947 | sha | T5\cl1329_keyan11\aux_nd_28j\records\A24_j.txt | 778395337e7747e267116dbcdde054c668f951039a17c15b3da11c9251f72b65
C1948 | sha | T5\cl1329_keyan11\aux_nd_28j\records\A25_j.txt | a09cc5989ab8541887213e1acacdd7f4f4e69e834fc05daa681baa7245fd865b
C1949 | sha | T5\cl1329_keyan11\aux_nd_28j\records\A26_j.txt | 2203a8dd532817ff600d2df6f3869e258b12f1acded50f16de89d9dfd4a11a41
C1950 | sha | T5\cl1329_keyan11\aux_nd_28j\records\A27_j.txt | 082a96e9a28db7a0ab596580ebb3b11c9ddf7c25f7faa3e03d9db954df73ce3a
C1951 | sha | T5\cl_mainline_coord_resume_20261226\takeover\AUX_REGISTER_20261228_r3.md | 7eda3b6e6b11f958e31435579448e8510af800a70184c4e298ccc2a99d5c2001
C1952 | sha | T5\cl1329_keyan11\aux_nd_28j\anchors_j.py | 085b6f657149472e4ef91685a8d0e3118078e7ba01114b801ed8dc73b9bd0cd6
C1953 | sha | T5\cl1329_keyan11\aux_nd_28j\records\anchors_j.txt | 269d1d579549d20e7f50cb37b979403f1094f8e60284f7f7862ca7e3178f2f5e
C1955 | sha | T5\cl1329_keyan11\aux_nd_28j\records\handover_j.txt | 2a2ba535e68cb48790fc3a9473ac1ec0fe676665078d1db7a913ae5119666496
C1956 | sha | T5\cl1329_keyan11\aux_nd_28j\pages_j.js | a2c45a105ad5d995cf643e16e45adb43f7c0a035cfb7d9039ae42c2244efbb0a
C1957 | sha | T5\cl1329_keyan11\aux_nd_28j\records\session_j.json | 421210914c6a3546aef78c517135472ffe07de7f3503c45a0daa6888b059c175
C1958 | sha | T5\cl1329_keyan11\aux_nd_28j\audit_j.py | 50633d18e6f3600c6ab72265546fb8541650c2e9e6ebcda08510db1248ff7cbe
C1959 | sha | T5\cl1329_keyan11\aux_nd_28j\records\audit_j.txt | edb2a35e1eb4e0ee1a45486af4ec9b4edc168df8f683e84aae22cc9508ba7d34
C2006 | sha | T5\cl1329_keyan11\b2_1226\deliv3\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md | bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470
C2011 | sha | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9
C2012 | sha | T5\cl1329_keyan11\deep_1225\sec4\deliv\DELIV_SEC4_20261226_r4.md | d89388875b31763a09f91fcb7fbbe91cd49a1a4342097dab4fbf200faef2e013
C2046 | sha | T5\cl1329_keyan11\deliv_1225b\MAINLINE_REJOIN_RESP_20261225_r3.md | 6ca23974fd16c318d0469b1db24627548414f1c1eb244e3a75afc596713565ae
C2060 | sha | T5\cl1329_keyan11\deep_1225\sec4\deep_sec4_01.py | e441bec0d7a96128c22b547147cb01e51491ba190ac3eb5081b2a6ecaf29d5e0
C2062 | sha | T5\cl1329_keyan11\b2_1226\pc_fields_four_1227\HANDOFF_WOMD_FOUR_FIELDS_PC_20261227.md | 23da35626dcd41920df14ec2052b0f61e5c3b3fa3c02339c3fe3b5dffd61f358
C2071 | sha | T5\cl1329_keyan11\b2_1226\null_table_01.py | 44b3b87b8cd0a2b23680a710fb2ebbfee2d09cadc15e4ec1e389c6af76b736f2
C2108 | sha | T5\cl1329_keyan11\resp\ndp_delivery\MAINLINE_RESPONSE_TABLE_NDPNET_20261225.md | 114684903fe9400ad79be9c161256f434ba921ce8e4a46a53fa77dd3a41d1027
C2139 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_folds_1226\fallback.py | 409c80c2bed8eb4f3b515158e57a6a420f689c0f1e2babeda045c7b583dbc046
C2163 | sha | T5\cl1329_keyan11\resp\response_core.py | 536c2e4fb09508f4287b2b5eb115b054ee60be94ed62527f41c5e7e92ce4ccbe
C2165 | sha | T5\cl1329_keyan11\resp\resp_run.py | 0d8e06c378deadb3b9026b18b8ff87af2ba23122d2b8bb647cf430504f5bfe3c
C2184 | sha | T5\cl1329_keyan11\b2_1226\make_b3_tables_03.py | 138ce74c24b07654bbb2feb049159c1806c0b08885b7cef5c6a1acb50ae30ef0
C2218 | sha | T5\cl1329_keyan11\resp\model_delivery\render_model_tables_01.py | ddd4315cb781fd970fe74ad854ee3fff04b2d2b7680e155034ba97f17ff32741
C2332 | sha | T5\cl1329_keyan11\b2_1226\fstat_keys_01.py | 0b7cb6d329ac832010af4f6abd1f1f63e74f53d0f564ad58db48993c80888ce2
```
