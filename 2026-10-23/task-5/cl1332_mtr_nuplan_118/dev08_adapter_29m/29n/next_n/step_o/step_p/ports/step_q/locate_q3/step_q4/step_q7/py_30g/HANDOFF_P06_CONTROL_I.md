# 开发 06 首笔控制目录、核销和两颗软件审核接收　30I [C5800][C6200][C6202][C6257][C6258]
Tier 1 - 118 环境与受托执行保管岗交统筹独核。仅本机软件与行政材料，未签发 [C5101][C5102][C5900][C5901]。
Action: none
台北 2026-12-30 13:09。首笔 01_s06_f3 以 records/CONTROL_06I2.tsv 为准，摘要 b0148ea1152561faea5e4df22b2f5228802b13761ff676ddf6959a5865e17f29。两颗软件原件均收齐，已可交统筹独核最终引用。未占日志、未启站。第 2 节给双卷及锁内取号，第 3 节给 site 和控制入口，第 4 节另列现场缺项。开发 08 原停点保持 [C6319][C6414][C6501][C6359][C6360][C6358][C6569]。

## 第 0 步　交办与核对 [C6120][C6121][C6204][C6205]
按第七版双技能、纪律 v4 与 30H 第三项。续收 Wayformer 独立对照页，原页及相邻回执也先按同一规则核符，给定的主机和版本有原文支持，无相反凭据 [C6300][C6301][C6302][C6303][C6350][C6351][C6358]。原令和 30I 两正文都先核相邻回执存在、末行 PASS、记录摘要和填时后原字节。本次控制与两份软件引证要求见本会话原话。核定的两个 binding 和各自运行表均与原岗提交版相符。两份意见只核软件，原审批、原任命、四笔分别许可和现有停点无相反原证。六十份属统筹原审范围，本岗复用其原审，不重复该审或旧入口测试 [C7012][C7013][C5800][C5801][C5802][C5803][C5900][C5901][C5820][C5821][C6200][C6201][C6202][C6203][C6204][C6205][C6255][C6257][C6258][C6278][C6279][C6569]。

## 1　两颗已归位的七份原字节及独核位置 [C6200][C6202][C6211]
- 本目录 records/approved_i/deployment.doc 与 imports.doc 分别逐字节取两篇审核正文，文件摘要分别为 1f026bc80fb480efc33ac71ccdecf42b0efa76b49b2e8aacc1d2417335cf052f 与 2d03761075f8a25df35f2a7e3b20476f7ecd069300b93b16a9f2258c9e786660。保留完整正文及其文证块，不取相邻回执代替。两颗分别放在自己的 custody 文件位。七件中其余已有四件为 host_q2.py、request_r2.sh、official.whl 与 cl149_gate.py，均沿原审核表。历史仍为 UNVERIFIED [C6200][C6201][C6202][C6203][C6212][C6213][C6252][C6253][C6267][C6268][C5812][C5815][C6510][C6564][C6255]。
- 01_s06_f3 先形成中间稿 records/REFERENCE_06I.in.json 6d3f1e3d7b539fbf63c7072e1cf80976786270cd6bbdec00dac07ba0d8c6ab20。deployment 与 imports.binding 同取 06 的 BUNDLE 摘要 77d34d9c2cc2cfdb3a743cb668ae68d94674f6d84582d0f589227908cf2a329b。保留该颗 RUNTIME_06H.json，按原审填 imports.reviewed_before_entry 为真，范围 SOFTWARE_ONLY_NO_DATA [C6214][C6269][C6265][C6250][C6254][C5035][C5036][C5811][C6211]。
- 03_s07_f3 先形成中间稿 records/REFERENCE_07I.in.json 0420d1860c87c45684682ebc44a7e5b3501a28b8ad8280f2bab89b5e37b94eb6。两处同取 07 的 BUNDLE 摘要 14bc76040a55cd83ae63ddf3df9c07062ea2da4911bcb10c7378643cc31fe57a。审核字段同口径，运行表只取 RUNTIME_07H.json。两颗 G 原引用和 H 审核表均留原件，只有上述两原文及对应绑定、导入核准更新，文件仍为候审稿 [C6215][C6270][C6266][C6251][C6254][C5038][C5039][C5814][C5815][C6211]。
- 后收统筹指定 Wayformer 原证。records/approved_i/wayformer.doc 为原 REF_WF_241.md 填时后完整字节，4a232a2943ce605068a7ddef2e53863a5a6807436af0a0bbf638da52dd6bf52e。只有 documents.wayformer 和 peer 由此新增。主机 newslab-server-241，Python 3.10.22，NumPy 2.2.6，h5py 3.16.0。该页证明本次指定的工程期望，不证明历史实跑或本次实装。原程序只比同异，不要求一致。本轮两个静态投影四项各自一致。真实主机与版本仍在当次启动器比 [C6358][C6300][C6301][C6314][C6361][C6350][C6351][C6352][C6359][C6360][C5216][C5217][C5947][C5948][C881][C890][C5209][C5252][C5919]。
- 统筹现在分别独核 records/REFERENCE_06I2.json ac280e3f3b9cde2a53af9c9f12f552d374624203f3b4229d6bbdff2507265eef 与 records/REFERENCE_07I2.json 7aee01f697fa82b74c613bbcdff5edc39f3cb56b637d717ecccbfaf3e4ddc7ad。按本颗原字节用作 custody/reference.json，独核后其摘要进入 admission.reference。两份 I2 各自运行 current_706.prepare、current_707.prepare，仅接软件七件和原内层来源，返回 authorization 为假。这里用本地计算值核格式与对应，不代独立收证。原 I 稿留档 [C6315][C6316][C6412][C6413][C6313][C6359][C6360][C6368][C881][C890][C5016][C5205][C5252]。

## 2　双卷与原日志先接，首笔无前序业务回执 [C6100][C6102][C6522]
- 控制根 /home/thsxw/cl829_mtr_scoring/site_20261225/dev0607_control/01_s06_f3。两输出父为 /home/thsxw/cl829_mtr_scoring/dev0607_26 与 /mnt/evo/thsxw/cl829_mtr_scoring/dev0607_26。台北 12 月 29 日 10:23:12 至 10:23:13 的第 12773 号已有两父和首笔控制根五级创建及核回凭据，未占业务输出或 attempt。不再建旧目录，现态、保护及未用仍待临发核。同日 10:24:32 至 10:24:33 第 12774 号证明当时控制根随 home、evo 独立。本轮只取既有交接与原程序，未复读站端日志 [C6501][C5013][C6117][C6410][C6411][C6220][C6221][C6222][C6223][C6271][C6272][C6274][C6298][C6299][C6224][C6225]。
- 29J 已撤旧 200 GB 条款。判定估计主备各 268435456 字节，控制 67108864 字节另扣 home。按预计秒数上取整且至少 6.6 小时，以十进制各取 100 GB、三倍新增向上进到 10 GB 整倍、新增加每小时 10 GB 乘预计时长三者最大。原估算两卷各需净余 100 GB。旧帧的 194055577600 与 166962868224 字节只扣控制量后分别高出 93988468736 和 66962868224 字节，未扣全。第 12890 号台北 12 月 30 日 12:16:18 的 home 观察属其他资源单。均不能用来确定本笔主备或余量 [C6100][C6101][C6275][C6276][C6277][C6110][C6292][C5715][C5716][C6296][C6297]。
- 临发另令才可复用 P06_DISKS_29I.sh 与 parse_h.parse_one 的双轮原接法。volume29j.collect 接本步 disks06.disks，实核目录、设备、权限、同段写扇区差与有效窗口。各扣未体现承诺、额外及日志，按义务去重，不能把未知当零。每扇区 512 字节，两卷各自折每小时至多 10 GB。Volumes.layout 用 desk29j.decide 选合格对中写少者，同写优先净余多者。新证必须覆盖两轮到决定时刻。预览用 receive_first 收 initial、log_meta、costs 与 disks 四件，最多 PC_LAYOUT_ONLY。终核用 review_first 接 entry29.review_06 和生效的 desk29j，最多 PC_REVIEW_ONLY [C6104][C6105][C6223][C6273][C6113][C6295][C6122][C6123][C6285][C6286][C6287][C6288][C6561][C6562][C6284][C6276][C6292][C6293][C6294][C6129]。
- 本人原任命由统筹保管共用日志权威本、初始对账与接收，118 岗负责环境与受托执行。首笔 previous 为 custodian_initial，prior 和业务前序 archive 均为空列表。统筹交 holder_authority 与初始原证，双端最大显式号 last、字节 length、全前缀摘要 prefix 须逐项相同。另源受托 log_meta 须同组、不同出处和回执，regular 为真，实路径、设备、文件号、长度、写权相合。保管任命已定，本岗未收该笔实际对账、承诺和独占凭证。此口不读取日志正文。交接号和锁内预约号分开，不能从旧号推算 [C7015][C6102][C6103][C6279][C6106][C6107][C6111][C6280][C6281][C6282][C6283][C6563][C6289][C6522][C5046][C6535][C5101][C5047]。
- **锁内末号的实际取法**　只由统筹在其授权的原件上确认。保持从两端对账到本笔真实预约的可证独占写入安排。对同一原文件在锁内取完整字节长度及前缀摘要，按 access_io.log_row 原口径读取 UTF-8 全文。合并原表中用途为 scoring 或 minimum_usability_gate 的显式号与后续“第若干条”标题号，取最大值，无编号时为零。以该值填两端 last，不能取行数、末行或 SSH 号。前缀不合、文件身份变化或无法保证独占就停。复核末号不能调用有写入行为的 log_row，也不能另写一行试占 [C6102][C6279][C6280][C6281][C6282][C6289][C6304][C6376][C6377][C6378][C6379][C6380][C6381][C6382][C6383][C6384][C6535]。
- **预期号和实际号**　锁内已确认末号加一仅可作本笔受控预期 station。keeper06 只验正整数并写入 KEEPER_CLAIM，没有在预约锁内比对它。真实号只在原 open_access 的 reserved_before_open 取得。原程序每次写行单独获取 LOCK_EX，读取后追加编号、事件，flush 和 fsync 后返回，再打开输入。独占调度须跨过两个动作，不能另持妨碍原程序获锁的文件锁。实际核销取原预约行、ACCESS.json 和同号收尾核对预期。若业务要求在开件前由同一文件锁原子拒绝预期号冲突，现有入口未提供该能力。未改写原程序、未发起预约 [C6304][C6305][C6374][C6375][C6378][C6382][C6384][C6385][C6386][C6387][C6388][C6389][C6390][C6391][C6392][C6393][C6537][C6407]。

## 3　首笔 06H 接续和单机入口 [C5812][C6218][C6257]
- 清单按首笔控制根列目标，来源相对 T5。保留最初的 records/CONTROL_06I.tsv 和随后只改三个来源位的 records/CONTROL_06I2.tsv。现 32 位中 25 件按原字节取用，包括原控制十件、keeper06.py 和 custody 下十四件。start_probe.py 只取 outer.in 中 UNISSUED_ADAPTER 的 UTF-8 解码体。custody/reference.json 待统筹独核本次七件稿。另五位 site.json、request.json、admission.json、start.spec.json、worker.sh 依本次实批。后六位不能把来源摘要当成已批目标摘要。启动文本和最终 bindings 分列。未据清单推定站端部署 [C6218][C6319][C6362][C6414][C8605][C6216][C6217][C6500][C6502][C6503][C6504][C6505][C6506][C6507][C6508][C6509][C6510][C6511][C6314][C6315][C6125][C6126][C5016][C996][C5208][C5209][C5248]。
- 首笔原件入口为 BINDINGS_0607.in.json 首行的 review/01_s06_f3.request.in 和 review/01_s06_f3.bindings.in，及增补件 01_s06_f3.in 的 spec_template 与 launch_template。PREFLIGHT_241.in.json 仍未签发，不能直接发送。最终请求须以本颗许可、同颗正式账和登记、S03、缓存、原 A1 和 groups 实际身份、原日志及双卷选定的 destination 和 backup 落定。原模板只给字段和引用，未据此接触实件。原行政位还须临启授权后核历史 path、size、mtime_s。起跑时同次产生的 START、入口、进程内载入和退出不作事前交件 [C6117][C6118][C6119][C6512][C6523][C6524][C6127][C6124][C6126][C5013][C6525][C6526][C6527][C6528][C6529][C6290][C6291][C6567][C6559]。
- **site 审核输入**　首颗用 records/SITE_REVIEW_06I2.in.json，后颗另用 records/SITE_REVIEW_07I2.in.json。相对 H 只把 imports_reviewed_before_entry 据原审填真。统筹按本次独立 issue_pin 填 attempt，实核门源码与其他依赖覆盖后才分别确认 gate_reviewed 和 other_dependencies_covered_by_original_runner。原八件签收沿 HANDOFF_RB_12867.md 给 static8，单件安装沿 STATIC1_12874.json 给 installation，PUBLICATION_6.json 给 release。按原完整字段排序、紧凑编码、UTF-8 加单 LF 得 reviewed 原字节，统筹独立给 review_pin。此时还不带 review 字段 [C6317][C6318][C6415][C6416][C6254][C6356][C6357][C6405][C6406][C7814][C952][C7937][C6402][C6403][C6404][C6394][C6395][C6417][C5206]。
- **site 实际取法**　按原 route_7.site(sw, package, three, installed, installed_pin, reviewed, review_pin, step=step, attempt=issue_pin)。06 的 sw 为 software_706，package 为 RELEASE_4.json 原字节，three 为 THREE_4.txt 原字节，installed 为上述单件静态回读原字节，installed_pin 取其经核摘要。anchor_4 还原三件核心和五件补充，再并一件门，以相同字段逐字核 reviewed。返回追加 review 字段的完整字节，供 custody/site.json。独立审核方另核这份完整字节的 site_pin，交 admission.site。check_site 还须核当笔标识与去掉 review 后的原文摘要。不能把单件安装摘要或 review_pin 代作 site_pin。原稿未生成实票 [C870][C5151][C883][C7696][C7697][C952][C6400][C6401][C6396][C6397][C6395][C6356][C5221][C6398][C6399][C5016][C5246]。
- **授权与核销顺序**　custody/admission.json 只含 scope、issue_pin、owner_pin、desk_pin、keeper_pin、request、reference、site、station、prior。station 按上节统筹锁内末号和持续独占确定预期，desk_pin 取先有独核凭据。issue 取本单据原规范字节摘要，授权时刻留在外部原凭据。行政 reviewed.keeper_pin 取保管投影，工单 keeper_pin 取执行程序，不能混用。行政 env_pin 另按有该笔 scope 与来源的完整独立对象核，实测与核定表逐项一致 [C5810][C6254][C6256][C5151][C5219][C5220][C5221][C5222][C5929][C5931][C870][C5016][C5167][C5201][C5202][C5206][C5249][C5047][C5048][C5046][C6533][C6534][C6560][C5812]。
- 以独核的 keeper06.py a088c16e58e5163bcb9a829078e11fe24d9e8c7523e37f2153c3f8c095b6037a、该程序摘要、上述 issue、最终请求摘要和 RUNTIME_06H.json 解析对象作 worker06_g.freeze 的本笔实参。由版本岗原工单合成 spec、worker 与探针，统筹以自持原件和独核工单摘要调 compare。WORKER_06G.in.json 已带保管摘要，custody 仍留 WORKER_06B.in.json 供原样重建。不能用旧增补件的旧 worker 直接运行。之后核新 launch 与更新的 bindings，按 request、worker、launch、spec、probe、bindings 六个角色分别对比批准与实际读回，且核接收者、许可、环境、双目标和日志。未生成本笔最终字节 [C5016][C8627][C996][C5166][C5203][C8631][C8632][C8633][C6556][C6557][C6558][C5811][C6129][C6530][C6531][C6532][C6513][C6126][C6506]。
- 底层原文见 records/index06_i.txt 的 OUTER 与 INNER 段。外层先核请求和工单摘要，排他建 attempt，再由独立 tmux 会话执行 worker.sh。单机 CPU，空 CUDA，固定 0 至 7 核亲和，每库单线程。先短进程 start_probe.py 核同一父号、软件和本笔规格，核回 START.json。后由 link06_b.py 以该摘要、父号和保管程序摘要进 checkout 及 software，核九件和原补充，留存 KEEPER_CLAIM、KEEPER_RECORD、KEEPER_CONTEXT。ENTRY.json 持久写回并经 confirm 留 KEEPER_CONFIRM 后才给原 scoring_entries.py 的 f3 参数。由独立启动方保护控制目录及导入根。没有对 keeper 另开命令行 [C6217][C6514][C6515][C6516][C6517][C6518][C6519][C994][C5113][C5114][C5115][C5116][C5234][C5165][C5016][C5204][C5141][C5142][C6559][C884][C992]。

## 4　06 现场必补项与实退核销 [C6110][C6520][C6358]
- **启动前**　首颗本用途仍须本人原批、统筹独核的完整软件稿、本次独占号和授权时段。临发同次核未用、无在途、无冲突、WOMD 时段、原日志初始对账及另源元数据、当刻双卷费用和主备、历史同精度属性、正式账和登记及依赖身份、当笔环境与控制根保护。核对实际部署与行政软件观察，落实 site、admission、六件原字节读回、脱离登录与独立见证安排。原条件能同次取的不增加预读或另一次运行 [C6258][C6358][C6278][C6279][C6287][C6289][C6290][C6291][C6530][C6531][C6532][C6543][C6548][C6549][C6560][C6567][C6568][C6420]。
- **同次与实退**　原缓冲核 S03 和原组装，实际启动父号、短进程见证、入口和九件同程核回均按原顺序取得。原单未给发令，未拟造授权、业务预约或启动。外层成功只说明启动器返回。原工单用独占写出 attempt/EXIT 的步骤、请求摘要和返回码。早段异常可能没有 EXIT，缺证或失联保留原号查明，绝不重复 [C6559][C6420][C6548][C6549][C6543][C6545][C6568][C6514][C6515][C6516][C6520][C6217][C6118][C6291][C6258]。
- 真退由独立见证后按 desk29j.reconcile 的首项核。步骤、种子、用途和正式身份一致，首笔无证书，外退三元组的返回码为零。custody、reserved、access、end、station 同一正号且链完整，原访问确已打开、可用、身份吻合且关闭。登记读取与不同项均须 795，支持完整且无失败。只认开发集真实登记比较通过和同一身份，双份 F3 摘要一致。外送只限 passed_count 和 sha256。以上是原验收条件，本次没有核销事实 [C6110][C6566][C6536][C6537][C6538][C6539][C6565][C6540][C6541][C6542][C6389][C6390][C6408][C6421][C6418]。
- 06 评分另请，待同颗 F3、核销、原实际处置和不同专批。07 只在其受理时再核前两笔真实核销、站号递增、六类身份不复用，软件接件无需等。开发 08 沿原停点，本次没有追加该项动作 [C6278][C6544][C6546][C6547][C5013][C5017][C870][C5118][C5119][C5120][C5153][C6569]。

## 5　验收计划、前提和破坏性命令扫描 [C6207][C6208][C6227]
- 原增量计划 PLAN_BIND_30I.md 及相邻回执已在首验前通过。attach30i.py 6af2d24412b9512e4d4df6dd507bed923afb789b45735e98d46a29bceb4d2ffb 的原始输出见 records/attach30i.txt，两个正例及十二个单改反例全部相符。进度简讯手抄时多写一位字母，随即订正，原计划及脚本前后均为同一正确摘要。无改稿重跑。其余只作本机原件索引、读回与引证，prep_control_h、zero_30i、control_parts_h、index06_i、parents_i 的脚本和 records 下同名文本附后 [C6206][C6207][C6208][C6209][C6211][C6261][C6262][C6263][C6264][C6259][C6260][C6120][C6121][C6204][C6205][C6130][C6131][C6216][C6217][C6521][C6224][C6225]。
- 前提按节号、背景和工具逐行见 records/scan_control_i.txt 原件。本岗 Codex 会话原记录第 36410 至 36840 行，前接 records/scan_env_nm_h.txt。命令 47、调用 55、编辑 13，分类可交叠，未解析零。六次调用中的词面命中均为原引证、注释与扫描文字，无站端命令或破坏性操作。旧两次建量和单卷参照仅用行政交接。只在本岗 29i 下非递归列交接名，缺项指未获本笔实证，未推断远端文件不存在。扫描后手补扫描器运行与读回、本文写入、原门读引证及自身依赖、相邻回执、门输出及摘要回读。扫描不覆盖系统全局 [C5819][C5928][C6226][C6227][C6550][C6551][C6552][C6553][C6554][C6555]。
- **对照续件**　按原审核补件，以 PLAN_PEER_I2.md 与相邻回执先固定。zero_peer_i 核原页、sources_lock_i 只摘普通程序及行政依据、peer_i2 新接两份完整软件引用。各自原脚本和 records 下同名文本见附引。每颗核对原正文、单字节改动、四个单字段转录反例和门审核越填反例。两颗原软件接收器都拒绝改动的对照原文，静态比较、审核稿边界及新件逐字节回读均符合预期。没有重做旧测试或调用站端、签发和业务程序 [C6300][C6301][C6302][C6303][C6304][C6305][C6306][C6307][C6308][C6309][C6310][C6311][C6313][C6359][C6360][C6361][C6362][C6363][C6364][C6365][C6366][C6367][C6368]。
- 续扫本会话第 36841 至 37009 行，见 records/scan_peer_i.txt。命令 33、调用 19、编辑 6，分类可交叠，未解析零。唯一词面命中为首段引注。补列本段扫描及回读、下述引证使用的既有前提及原文回读、文稿和门的本机操作。仅本机已点名源文件，未开任何真实日志或实物。前段引证和后段更新以本次交接为准，原件均保留 [C6320][C6321][C6369][C6370][C6371][C6372][C6373]。

SUPERSEDED-OK MTR_WF_ENGINEERING_30H.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C5800]。
SUPERSEDED-OK P06_DEPLOYMENT_30I.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C6200]。
SUPERSEDED-OK P06_IMPORTS_30I.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C6202]。
SUPERSEDED-OK CONTROL_06I2.tsv 只引用本单指定原版及其对应角色，旧许可不沿用 [C6319]。
SUPERSEDED-OK prep_control_h.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6120]。
SUPERSEDED-OK prep_control_h.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6121]。
SUPERSEDED-OK zero_30i.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6204]。
SUPERSEDED-OK zero_30i.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6205]。
SUPERSEDED-OK REF_WF_241.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C6300]。
SUPERSEDED-OK CLAIMS_REF_WF_241.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6301]。
SUPERSEDED-OK zero_peer_i.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6302]。
SUPERSEDED-OK zero_peer_i.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6303]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 只引用本单指定原版及其对应角色，旧许可不沿用 [C7013]。
SUPERSEDED-OK CLAIMS_MTR_WF_ENGINEERING_30H.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5801]。
SUPERSEDED-OK zero_mtrh.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5802]。
SUPERSEDED-OK zero_mtrh.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5803]。
SUPERSEDED-OK HANDOFF_ENV_30H.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C5820]。
SUPERSEDED-OK CLAIMS_HANDOFF_ENV_30H.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5821]。
SUPERSEDED-OK CLAIMS_P06_DEPLOYMENT_30I.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6201]。
SUPERSEDED-OK CLAIMS_P06_IMPORTS_30I.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6203]。
SUPERSEDED-OK attach30i.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6211]。
SUPERSEDED-OK deployment.doc 只引用本单指定原版及其对应角色，旧许可不沿用 [C6212]。
SUPERSEDED-OK imports.doc 只引用本单指定原版及其对应角色，旧许可不沿用 [C6213]。
SUPERSEDED-OK ENV_FIELDS_06H.tsv 只引用本单指定原版及其对应角色，旧许可不沿用 [C5812]。
SUPERSEDED-OK ENV_FIELDS_07H.tsv 只引用本单指定原版及其对应角色，旧许可不沿用 [C5815]。
SUPERSEDED-OK REFERENCE_06I.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C6214]。
SUPERSEDED-OK REFERENCE_06G.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C5035]。
SUPERSEDED-OK BUNDLE_06G.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C5036]。
SUPERSEDED-OK RUNTIME_06H.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C5811]。
SUPERSEDED-OK REFERENCE_07I.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C6215]。
SUPERSEDED-OK REFERENCE_07G.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C5038]。
SUPERSEDED-OK BUNDLE_07G.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C5039]。
SUPERSEDED-OK RUNTIME_07H.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C5814]。
SUPERSEDED-OK wayformer.doc 只引用本单指定原版及其对应角色，旧许可不沿用 [C6314]。
SUPERSEDED-OK current_706.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C881]。
SUPERSEDED-OK current_707.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C890]。
SUPERSEDED-OK REFERENCE_06I2.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C6315]。
SUPERSEDED-OK REFERENCE_07I2.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C6316]。
SUPERSEDED-OK peer_i2.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6313]。
SUPERSEDED-OK keeper06.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5016]。
SUPERSEDED-OK P06_VOLUME_ORDER_29J.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C6100]。
SUPERSEDED-OK P09_P06_APPOINTMENTS_29H.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C6102]。
SUPERSEDED-OK prepare.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5013]。
SUPERSEDED-OK PREFLIGHT_241.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C6117]。
SUPERSEDED-OK HANDOFF_P06_CREATE_AND_MEASURE_29I.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C6220]。
SUPERSEDED-OK CLAIMS_HANDOFF_P06_CREATE_AND_MEASURE_29I.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6221]。
SUPERSEDED-OK P06_DIRS_29I.sh 只引用本单指定原版及其对应角色，旧许可不沿用 [C6222]。
SUPERSEDED-OK P06_DISKS_29I.sh 只引用本单指定原版及其对应角色，旧许可不沿用 [C6223]。
SUPERSEDED-OK parents_i.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6224]。
SUPERSEDED-OK parents_i.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6225]。
SUPERSEDED-OK CLAIMS_P06_VOLUME_ORDER_29J.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6101]。
SUPERSEDED-OK desk29j.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6110]。
SUPERSEDED-OK HANDOFF_P12_30H.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C5715]。
SUPERSEDED-OK CLAIMS_HANDOFF_P12_30H.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5716]。
SUPERSEDED-OK HANDOFF_P06_29J.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C6104]。
SUPERSEDED-OK CLAIMS_HANDOFF_P06_29J.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6105]。
SUPERSEDED-OK disks06.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6113]。
SUPERSEDED-OK sources29j.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6122]。
SUPERSEDED-OK volume29j.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6123]。
SUPERSEDED-OK entry29.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6129]。
SUPERSEDED-OK owner_primary29h.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C7015]。
SUPERSEDED-OK CLAIMS_P09_P06_APPOINTMENTS_29H.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6103]。
SUPERSEDED-OK HANDOFF_P06_29D.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C6106]。
SUPERSEDED-OK CLAIMS_HANDOFF_P06_29D.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6107]。
SUPERSEDED-OK receive06.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6111]。
SUPERSEDED-OK admin_link.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5046]。
SUPERSEDED-OK HANDOFF_KEEP_G.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C5047]。
SUPERSEDED-OK access_io.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6304]。
SUPERSEDED-OK scoring_entries.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6305]。
SUPERSEDED-OK CONTROL_06I.tsv 只引用本单指定原版及其对应角色，旧许可不沿用 [C6218]。
SUPERSEDED-OK SOURCE_06_G.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C8605]。
SUPERSEDED-OK index06_i.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6216]。
SUPERSEDED-OK index06_i.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6217]。
SUPERSEDED-OK outer.in 只引用本单指定原版及其对应角色，旧许可不沿用 [C6125]。
SUPERSEDED-OK 01_s06_f3.in 只引用本单指定原版及其对应角色，旧许可不沿用 [C6126]。
SUPERSEDED-OK WORKER_06B.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C996]。
SUPERSEDED-OK HANDOFF_P06_29A_r2.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C6118]。
SUPERSEDED-OK CLAIMS_HANDOFF_P06_29A_r2.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6119]。
SUPERSEDED-OK BINDINGS_0607.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C6127]。
SUPERSEDED-OK compose.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6124]。
SUPERSEDED-OK SITE_REVIEW_06I2.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C6317]。
SUPERSEDED-OK SITE_REVIEW_07I2.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C6318]。
SUPERSEDED-OK HANDOFF_RB_12867.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C7814]。
SUPERSEDED-OK STATIC1_12874.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C952]。
SUPERSEDED-OK PUBLICATION_6.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C7937]。
SUPERSEDED-OK route_7.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C870]。
SUPERSEDED-OK software_706.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C883]。
SUPERSEDED-OK RELEASE_4.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C7696]。
SUPERSEDED-OK THREE_4.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7697]。
SUPERSEDED-OK SITE_REVIEW_06H.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C5810]。
SUPERSEDED-OK CLAIMS_HANDOFF_KEEP_G.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5048]。
SUPERSEDED-OK WORKER_06G.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C8627]。
SUPERSEDED-OK worker06_g.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C8631]。
SUPERSEDED-OK HANDOFF_F3_30G.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C8632]。
SUPERSEDED-OK CLAIMS_HANDOFF_F3_30G.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C8633]。
SUPERSEDED-OK link06_b.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C994]。
SUPERSEDED-OK runtime_706.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C884]。
SUPERSEDED-OK before_06_b.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C992]。
SUPERSEDED-OK keeper07.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5017]。
SUPERSEDED-OK PLAN_BIND_30I.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C6207]。
SUPERSEDED-OK CLAIMS_PLAN_BIND_30I.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6208]。
SUPERSEDED-OK scan_control_i.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6227]。
SUPERSEDED-OK attach30i.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6206]。
SUPERSEDED-OK gate_PLAN_BIND_30I.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6209]。
SUPERSEDED-OK control_parts_h.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6130]。
SUPERSEDED-OK control_parts_h.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6131]。
SUPERSEDED-OK scan_env_nm_h.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5819]。
SUPERSEDED-OK scan_control_i.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6226]。
SUPERSEDED-OK sources_lock_i.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6306]。
SUPERSEDED-OK sources_lock_i.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6307]。
SUPERSEDED-OK peer_i2.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6308]。
SUPERSEDED-OK PLAN_PEER_I2.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C6309]。
SUPERSEDED-OK CLAIMS_PLAN_PEER_I2.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6310]。
SUPERSEDED-OK gate_PLAN_PEER_I2.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6311]。
SUPERSEDED-OK scan_peer_i.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6320]。
SUPERSEDED-OK scan_peer_i.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6321]。

```claims
C5800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\MTR_WF_ENGINEERING_30H.md | 629dc98d61007186545ef06d5578c46a0cc0514cdbb4d79e8d7f6a246dbc6b70
C6200 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_DEPLOYMENT_30I.md | 1f026bc80fb480efc33ac71ccdecf42b0efa76b49b2e8aacc1d2417335cf052f
C6202 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_IMPORTS_30I.md | 2d03761075f8a25df35f2a7e3b20476f7ecd069300b93b16a9f2258c9e786660
C6257 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_control_i.txt | 133 | contains "先核双卷与原日志依据"
C6258 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_control_i.txt | 135 | contains "peer 只认已有 Wayformer 参照原证"
C5101 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\mandate_g.txt | 4 | contains "职责直接指定你为 06 及 07 的受托执行保管岗"
C5102 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\mandate_g.txt | 4 | contains "原贴签条件不变，不开业务"
C5900 | line | T5\cl_mainline_coord_resume_20261226\takeover\MTR_WF_ENGINEERING_30H.md | 7 | contains "原环境岗优先交我可用的保管文件"
C5901 | line | T5\cl_mainline_coord_resume_20261226\takeover\MTR_WF_ENGINEERING_30H.md | 8 | contains "仅用对应任务已有授权的普通软件"
C6319 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\CONTROL_06I2.tsv | b0148ea1152561faea5e4df22b2f5228802b13761ff676ddf6959a5865e17f29
C6414 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\peer_i2.txt | 110 | contains "SUMMARY CONTROL_06I2.tsv"
C6501 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\index06_i.txt | 124 | contains "SUMMARY CONTROL"
C6359 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\peer_i2.txt | 74 | contains "01_s06_f3 reference"
C6360 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\peer_i2.txt | 91 | contains "03_s07_f3 reference"
C6358 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_peer_i.txt | 67 | contains "以该页原填时字节为 wayformer.doc"
C6569 | line | T5\cl_mainline_coord_resume_20261226\takeover\MTR_WF_ENGINEERING_30H.md | 7 | contains "实际判定、评分和开发 08 的原停点不变"
C6120 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\prep_control_h.py | 89e99c15b56b6fa0a59dee7e3221d32a4861434c3243960464010ac3fd69b4d8
C6121 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\prep_control_h.txt | ce1b55233ebef2fa787e357e542dc0011ddeeb12b57563a0e286b15044819b30
C6204 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\zero_30i.py | 865d3b14ce2732133ba05d4192450e393a7ec537dd40bd5e2423bff39f46ce0d
C6205 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\zero_30i.txt | e8cab6b7cfe1a276bb21459b82177d1f58af06f758a31077a14beb966930c762
C6300 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\REF_WF_241.md | 4a232a2943ce605068a7ddef2e53863a5a6807436af0a0bbf638da52dd6bf52e
C6301 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\CLAIMS_REF_WF_241.txt | 60cb1190e0f15d6382125fdbed6d5adf2605da126f3ec1f31002fa521b8453b7
C6302 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\zero_peer_i.py | 952e7c4517bb1d01876f253c27907553adb1abb47ebf02344b1b653141d39fc2
C6303 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\zero_peer_i.txt | 8420449750f8811aafe986e5455985e39c5bb62aeb3b11ffd57f588da11d395c
C6350 | line | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\REF_WF_241.md | 4 | contains "peer.host = newslab-server-241"
C6351 | line | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\REF_WF_241.md | 13 | contains "所列凭据未证历史评分实际启动"
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C5801 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_MTR_WF_ENGINEERING_30H.txt | a211d46bd91d72401f7b222b473ffeac7c25bca3e05c2219d3a1e4e3c072e9fc
C5802 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\zero_mtrh.py | 7925316ca13847e291b77b1c8664c76e8db6e6fb4c4443eb5f75b555fbfc69d0
C5803 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\zero_mtrh.txt | 804a4d3c237da43b0e128070ec226bdb4882ad802b841bdf663b511901e9100b
C5820 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\HANDOFF_ENV_30H.md | dfb38553d458dfdad8e305a8d8e5793863bce57e0c7ed7e46cb3edfb8d8b776c
C5821 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\CLAIMS_HANDOFF_ENV_30H.txt | ef92b7ff1649e69ddb1b85104a99c86828f00839a2751ba0a34a025e3086fda8
C6201 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_DEPLOYMENT_30I.txt | a24195c7b00dfa30dbec0e169afca1fc039a14d4a831ec819ec5e7d1c9075bc2
C6203 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_IMPORTS_30I.txt | 9469cc0347ee3a3470ccaaa384d39c7d23acb067db5e09b1275a2a620c03b6a0
C6255 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_DEPLOYMENT_30I.md | 6 | contains "原始安装历史未独证"
C6278 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_VOLUME_ORDER_29J.md | 9 | contains "不得并单"
C6279 | line | T5\cl_mainline_coord_resume_20261226\takeover\P09_P06_APPOINTMENTS_29H.md | 12 | contains "由统筹保管 DEV_TRUTH_ACCESS_LOG.md"
C6211 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\attach30i.txt | 79f57b9e59931b34ba9dd8ce8d47aa0f598cc3226b0f22b455430c9f78ab6d73
C6212 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\approved_i\deployment.doc | 1f026bc80fb480efc33ac71ccdecf42b0efa76b49b2e8aacc1d2417335cf052f
C6213 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\approved_i\imports.doc | 2d03761075f8a25df35f2a7e3b20476f7ecd069300b93b16a9f2258c9e786660
C6252 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_DEPLOYMENT_30I.md | 7 | contains "该原文供部署文件位"
C6253 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_IMPORTS_30I.md | 7 | contains "此原文供导入位"
C6267 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\attach30i.txt | 77 | contains "deployment binary copy observed= True"
C6268 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\attach30i.txt | 81 | contains "imports binary copy observed= True"
C5812 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\ENV_FIELDS_06H.tsv | e619aa68fe74650fe40605d9bd2aa2907d4b3568305422143fa8f9a3e4afbacd
C5815 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\ENV_FIELDS_07H.tsv | 761a4e2ab19ae6978e6c6379a12d79fbc67944a44a47b60180466401bcb3b76a
C6510 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\index06_i.txt | 121 | contains "six independent document roles"
C6564 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 157 | contains "document binding"
C6214 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\REFERENCE_06I.in.json | 6d3f1e3d7b539fbf63c7072e1cf80976786270cd6bbdec00dac07ba0d8c6ab20
C6269 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\attach30i.txt | 84 | contains "REFERENCE_06I.in.json"
C6265 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\attach30i.txt | 49 | contains "01_s06_f3 binding"
C6250 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_DEPLOYMENT_30I.md | 5 | contains "06 的 binding"
C6254 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_IMPORTS_30I.md | 6 | contains "同意原表 imports.reviewed_before_entry 取真"
C5035 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\REFERENCE_06G.in.json | 1dcfb141dc450f5f1e49f43bc4b5fc488d14f3ee23d49d785f745f0bf1687e09
C5036 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\BUNDLE_06G.in.json | 77d34d9c2cc2cfdb3a743cb668ae68d94674f6d84582d0f589227908cf2a329b
C5811 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\RUNTIME_06H.json | a62befca57997724f086bdc4f1b7a81b7371d72eb2bc83f32386b0050a054be5
C6215 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\REFERENCE_07I.in.json | 0420d1860c87c45684682ebc44a7e5b3501a28b8ad8280f2bab89b5e37b94eb6
C6270 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\attach30i.txt | 87 | contains "REFERENCE_07I.in.json"
C6266 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\attach30i.txt | 73 | contains "03_s07_f3 binding"
C6251 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_IMPORTS_30I.md | 5 | contains "07 的 binding"
C5038 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\REFERENCE_07G.in.json | 5771c6d8338a88e14ef5d26287bc784a2151c1d5c161f03de420ab5f6ec937aa
C5039 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\BUNDLE_07G.in.json | 14bc76040a55cd83ae63ddf3df9c07062ea2da4911bcb10c7378643cc31fe57a
C5814 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\RUNTIME_07H.json | e6a959fdfa030c9b6d737366afd796f2751f86fcffe371ff107114602472feab
C6314 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\approved_i\wayformer.doc | 4a232a2943ce605068a7ddef2e53863a5a6807436af0a0bbf638da52dd6bf52e
C6361 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\peer_i2.txt | 107 | contains "SUMMARY approved_i/wayformer.doc"
C6352 | line | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\REF_WF_241.md | 11 | contains "版本原据"
C5216 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\current_706.py | 109 | contains "versions"
C5217 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\current_706.py | 111 | contains "comparison"
C5947 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\current_706.py | 110 | contains "peer"
C5948 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\current_706.py | 112 | contains "host"
C881 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\current_706.py | 144c75b3705f23aa94f960a1d9f5a47299d448487756dca6da0c63970ef27592
C890 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\current_707.py | af6dbe67d3032b3c59bcd442b4d2a6e124ce1a0ded620d2509150ac46f65c868
C5209 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 28 | contains "wayformer.doc"
C5252 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 151 | contains "a['reference']"
C5919 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\HANDOFF_F3_30G.md | 20 | contains "独立依据"
C6315 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\REFERENCE_06I2.json | ac280e3f3b9cde2a53af9c9f12f552d374624203f3b4229d6bbdff2507265eef
C6316 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\REFERENCE_07I2.json | 7aee01f697fa82b74c613bbcdff5edc39f3cb56b637d717ecccbfaf3e4ddc7ad
C6412 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\peer_i2.txt | 95 | contains "SUMMARY REFERENCE_06I2.json"
C6413 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\peer_i2.txt | 101 | contains "SUMMARY REFERENCE_07I2.json"
C6313 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\peer_i2.txt | 307659fc2cb1170243580f8058295459789fe930bea6cede82b56d86074a520b
C6368 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\peer_i2.txt | 111 | contains "No live pin"
C5016 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | a088c16e58e5163bcb9a829078e11fe24d9e8c7523e37f2153c3f8c095b6037a
C5205 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 150 | contains "custody/reference.json"
C6100 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_VOLUME_ORDER_29J.md | ecc33b9e0214ff8bfc3cc19f3b5bd350267b65d4cc95a44342753f1f56dc0beb
C6102 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P09_P06_APPOINTMENTS_29H.md | 11e5dfdad26e64e2c534e6a5564b3bbfc14a4b90cdc5d91b1e5876b5dfbebc35
C6522 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\BINDINGS_0607.in.json | 17 | contains "custodian_initial"
C5013 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prepare.py | 45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423
C6117 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f
C6410 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 35 | contains "/home/thsxw/cl829_mtr_scoring/dev0607_26"
C6411 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 36 | contains "/mnt/evo/thsxw/cl829_mtr_scoring/dev0607_26"
C6220 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\HANDOFF_P06_CREATE_AND_MEASURE_29I.md | 3952af60ff4d459272e76be146b5fa3da48e2f0bc7fa417705528266be576409
C6221 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\CLAIMS_HANDOFF_P06_CREATE_AND_MEASURE_29I.txt | 8054b4b38d38e1b1002bf96e71ff0da29b88fe22b073d325d2d7d3adb31eca8f
C6222 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\P06_DIRS_29I.sh | fe96a568145f42de62d375cc8821bb076d4662aaf401d63110372b98457e71f7
C6223 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\P06_DISKS_29I.sh | 0c02438c2894dbba19d0899b9324e3fef245dbbfffff92f134457a01669d7d55
C6271 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\HANDOFF_P06_CREATE_AND_MEASURE_29I.md | 17 | contains "控制两层"
C6272 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\HANDOFF_P06_CREATE_AND_MEASURE_29I.md | 21 | contains "控制卷与 home 同属"
C6274 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\P06_DIRS_29I.sh | 9 | contains "01_s06_f3"
C6298 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\HANDOFF_P06_CREATE_AND_MEASURE_29I.md | 16 | contains "10:23:12"
C6299 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\HANDOFF_P06_CREATE_AND_MEASURE_29I.md | 20 | contains "10:24:32"
C6224 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\parents_i.py | ce55d61484184da918ab88ebbcbbbfa016c84e200535a620213caff2293b41ba
C6225 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\parents_i.txt | d91b666b22c8b7b9be59a13e3a807e5ec299657c6674cd9c3cc60c8c0c65e30c
C6101 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_VOLUME_ORDER_29J.txt | 5c67993fa75a14c38ccf133d303d67e98d26d2c5697839b6c9e444b12a961263
C6275 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_VOLUME_ORDER_29J.md | 4 | contains "固定 200 GB"
C6276 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_VOLUME_ORDER_29J.md | 6 | contains "每小时至多 10 GB"
C6277 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_VOLUME_ORDER_29J.md | 7 | contains "判定每卷预计 268435456 字节"
C6110 | sha | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | c1267faba86d53bfd94a4329b47151b268800eb42712d506a2ba9304651a6bad
C6292 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | 101 | contains "m['logs']"
C5715 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\HANDOFF_P12_30H.md | f48b1f3e4b6b6fb68f82610590fda25651f24c71436871fb0b9f4d35ed7186b6
C5716 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\CLAIMS_HANDOFF_P12_30H.txt | ba8e910b6dec1864d1cb706d1d7b5d71fb1215fad838f22700e2d4cc3a11a9c1
C6296 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\HANDOFF_P12_30H.md | 13 | contains "home 余"
C6297 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\HANDOFF_P12_30H.md | 11 | contains "12:16:18"
C6104 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\HANDOFF_P06_29J.md | ec926f50191aeb736cdf75e31973bfa66388add07952360fd0ebfca47bd2f020
C6105 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\CLAIMS_HANDOFF_P06_29J.txt | df95837a5e023deebe1437d403eaae5ad749f98b2f0dad8ca8e228439f972f38
C6273 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\HANDOFF_P06_CREATE_AND_MEASURE_29I.md | 22 | contains "parse_one"
C6113 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\disks06.py | 69dc4635ea075d9783c481b89058aa325aa08be87ef5c50d00ea33d4a4bd09b6
C6295 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\disks06.py | 130 | contains "control_device"
C6122 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\sources29j.py | c0b20e2bad7d902b2dbef48e3b698e5060e66c1e5d38f6bcc03c29f30ff56043
C6123 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\volume29j.py | aa061b41c2e0bdbabd03a4bf1869770c4d08f6a532f1febb38290bb403a1fa6f
C6285 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\volume29j.py | 34 | contains "def collect"
C6286 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\volume29j.py | 172 | contains "def receive_first"
C6287 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\volume29j.py | 194 | contains "def review_first"
C6288 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\volume29j.py | 119 | contains "fresh_window"
C6561 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\volume29j.py | 88 | contains "log_estimate"
C6562 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\volume29j.py | 176 | contains "log_meta"
C6284 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 234 | contains "PC_LAYOUT_ONLY"
C6293 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | 106 | contains "chosen = min"
C6294 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | 167 | contains "PC_REVIEW_ONLY"
C6129 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\entry29.py | f2a568cee62e0e0c603f10fd0ade176d240d02e080f52c647809dce99c4247d8
C7015 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C6103 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P09_P06_APPOINTMENTS_29H.txt | 73ffed96d256d03e637eca93e0843f8da4b71ec3fd56de67e3f7a14508200f57
C6106 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\HANDOFF_P06_29D.md | 5620de81c765cc74caf3a6b9c0c3a959c4e35e73385ee9c5e478234064b7ab75
C6107 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\CLAIMS_HANDOFF_P06_29D.txt | 55a96cc90dccd92442526eff11742531458ba50a65be46534f7e4dc21c745668
C6111 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33
C6280 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 145 | contains "recipient custodian pc_log_id origin evidence group"
C6281 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 152 | contains "last length prefix"
C6282 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 161 | contains "real dev inode length writable"
C6283 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 212 | contains "same_metadata"
C6563 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 154 | contains "station_head"
C6289 | line | T5\cl1332_mtr_nuplan_118\primary_29a\HANDOFF_P06_29A_r2.md | 26 | contains "交接号与锁内预约号分开"
C5046 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649
C6535 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 103 | contains "actual['station_log']"
C5047 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\HANDOFF_KEEP_G.md | b86897d4de40564b80b56dc8a5871d9455970d82935c2b0711806d84d5e5cb7f
C6304 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb
C6376 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 67 | contains "def log_row"
C6377 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 68 | contains "open('r+'"
C6378 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 69 | contains "fcntl.LOCK_EX"
C6379 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 70 | contains "stream.read()"
C6380 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 73 | contains "table = re.findall"
C6381 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 74 | contains "heads = re.findall"
C6382 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 75 | contains "max(map(int, table + heads), default=0) + 1"
C6383 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 76 | contains "stream.write"
C6384 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 81 | contains "json.dumps(row"
C6305 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3
C6374 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\sources_lock_i.txt | 7 | contains "original runtime access_io"
C6375 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\sources_lock_i.txt | 153 | contains "original runtime scoring_entries"
C6385 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 82 | contains "stream.flush()"
C6386 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 83 | contains "os.fsync"
C6387 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 111 | contains "reserved_before_open"
C6388 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 115 | contains "os.open"
C6389 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 128 | contains "ACCESS.json"
C6390 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 142 | contains "else 'open_failed', number"
C6391 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | 91 | contains "with open_access"
C6392 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 104 | contains "a['station'] > 0"
C6393 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 148 | contains "station=a['station']"
C6537 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | 129 | contains "r['reserved']"
C6407 | line | T5\cl_mainline_coord_resume_20261226\takeover\REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.md | 16 | contains "预约先于打开"
C6218 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\CONTROL_06I.tsv | c3a81df1903b0ef6cafacc2d7c170adcb61b41e48f2c9ce728497741cf5667b0
C6362 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\peer_i2.txt | 92 | contains "control delta observed="
C8605 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\SOURCE_06_G.json | e2c9146cfa14e9a525d88d05afad6a0918913aaf4c2f3194194859e3cb7fc7c8
C6216 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\index06_i.py | bb8ae4af002ddb88f638c9d0376ae9921e7b3eada9b476e327bb3bb608bd97eb
C6217 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\index06_i.txt | ddeb8c06307ee09a445b73ab4696e6a8ad6d903a1931efba82c1f1625265a14f
C6500 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\index06_i.txt | 123 | contains "observed= 32 expected= 32"
C6502 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\index06_i.txt | 125 | contains "SUMMARY EXACT 24"
C6503 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\index06_i.txt | 126 | contains "SUMMARY DECODE 1"
C6504 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\index06_i.txt | 127 | contains "SUMMARY PEER 2"
C6505 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\index06_i.txt | 128 | contains "SUMMARY PER_ISSUE 5"
C6506 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\index06_i.txt | 129 | contains "final launch and bindings"
C6507 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\index06_i.txt | 86 | contains "probe embedded"
C6508 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\index06_i.txt | 119 | contains "control original files observed= True"
C6509 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\index06_i.txt | 120 | contains "link locked supports observed="
C6511 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\index06_i.txt | 122 | contains "three fixed projections"
C6125 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\outer.in | bae22a45bbb98d663ac12b8987bdc7975ebf41b80c50f3c50ff8c6c62baac7e0
C6126 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\01_s06_f3.in | 1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd
C996 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\WORKER_06B.in.json | f66ca5f03c84138ff855c23063949ed9564919ff7d17587fdd7963ab6be68f71
C5208 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 25 | contains "'inner': 'inner.json'"
C5248 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 26 | contains "THREE_4.txt"
C6118 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\HANDOFF_P06_29A_r2.md | 35d4a3ff6d1cf6180cd3340abe6f0b7c9574217f5dcbb8abb93e1479a4896100
C6119 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\CLAIMS_HANDOFF_P06_29A_r2.txt | 4fd8d9d70d7102f1efdec3845c3fa736af9a5372f05656654ac35c49db47321d
C6512 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\index06_i.txt | 90 | contains "administrative packet reserved fields"
C6523 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\BINDINGS_0607.in.json | 20 | contains "01_s06_f3.request.in"
C6524 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\BINDINGS_0607.in.json | 23 | contains "01_s06_f3.bindings.in"
C6127 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\BINDINGS_0607.in.json | 62029fbdfeb22b4c387bbea47e403989d5b701bde4545c30429ca0bbb6544f32
C6124 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\compose.py | 1c71848cf921e33b5b63efb1fa6a03e93fde367d9dc0b4b9ef2be76bf8706fbd
C6525 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prepare.py | 114 | contains "@LOG@"
C6526 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prepare.py | 115 | contains "@A1@"
C6527 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prepare.py | 116 | contains "@GROUPS@"
C6528 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prepare.py | 117 | contains "@GATE@"
C6529 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prepare.py | 155 | contains "No rendering or sending API"
C6290 | line | T5\cl1332_mtr_nuplan_118\primary_29a\HANDOFF_P06_29A_r2.md | 29 | contains "只在另获准临启时"
C6291 | line | T5\cl1332_mtr_nuplan_118\primary_29a\HANDOFF_P06_29A_r2.md | 31 | contains "同颗 A1"
C6567 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | 158 | contains "history"
C6559 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\HANDOFF_F3_30G.md | 14 | contains "attempt/ENTRY.json"
C6317 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\SITE_REVIEW_06I2.in.json | b7db57f8c960438aa82a705dffa1bb378b6fd72bc6c8894ee29b1fc9d3ca5480
C6318 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\SITE_REVIEW_07I2.in.json | 2260c40dc17ad64e4a7c28b27fae62b4aa9131c2e0abfacd3405b02fc8470f2f
C6415 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\peer_i2.txt | 98 | contains "SITE_REVIEW_06I2.in.json"
C6416 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\peer_i2.txt | 104 | contains "SITE_REVIEW_07I2.in.json"
C6356 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 70 | contains "encode(proof)==reviewed"
C6357 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 69 | contains "other_dependencies_covered_by_original_runner"
C6405 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\sources_lock_i.txt | 400 | contains "REVIEW 5810"
C6406 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\sources_lock_i.txt | 403 | contains "REVIEW 5813"
C7814 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\installed\HANDOFF_RB_12867.md | 6fe00dddcd8441ddcbeba5b319071905194544179f44bd6f0c06db9461dcea39
C952 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\STATIC1_12874.json | 7e02f3af317b8079e19d1fd02f57e90b43e37aa704347c4d291cf5c611e5bb0f
C7937 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\PUBLICATION_6.json | 87685c77d872a231056b2e5cbfd78a3c289528fc83ec33a6b9943e6f355b4d6a
C6402 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 61 | contains "x['source']==SOURCE"
C6403 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 14 | contains "STATIC8 ="
C6404 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 13 | contains "PUB ="
C6394 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 34 | contains "allow_nan=False"
C6395 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 58 | contains "h(reviewed)==review_pin"
C6417 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 57 | contains "digest(attempt)"
C5206 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 144 | contains "before site review"
C870 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 98686bebec8db5a9021b574f8f41ee0febf97ce30835bab79387a0e2d0064ac4
C5151 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 53 | contains "def site"
C883 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\software_706.py | 5af01dc83410c805c25ebc54333bf767d58846f9e80fb047d3b170a0a4ff4a65
C7696 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\RELEASE_4.json | 06e4318b3da830435bcc669a235d67db640130aba1615b5f5fd33811ffa86ee8
C7697 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\THREE_4.txt | 1f059a9e08e84f88dc06a31a34a4e3e086ea0fd7ee6e48eeb5d76f440ba2faf0
C6400 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\software_706.py | 208 | contains "def anchor_4"
C6401 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\software_706.py | 212 | contains "THREE_PIN"
C6396 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 64 | contains "sw.anchor_4"
C6397 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 65 | contains "files['cl149_gate']"
C5221 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 71 | contains "review=review_pin"
C6398 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 74 | contains "def check_site"
C6399 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 85 | contains "review binding"
C5246 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 30 | contains "'site': 'site.json'"
C5810 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\SITE_REVIEW_06H.in.json | 7a671e964d71c99eb3f0c62f56be48b65ca58464246e474ceede0db7b3c9b70d
C6256 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_IMPORTS_30I.md | 7 | contains "九件映射及其他依赖"
C5219 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 67 | contains "installation=installed_pin"
C5220 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 70 | contains "reviewed"
C5222 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 68 | contains "gate_reviewed"
C5929 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 69 | contains "other_dependencies_covered_by_original_runner"
C5931 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 66 | contains "attempt=attempt"
C5167 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 95 | contains "def _admit"
C5201 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 98 | contains "owner_pin desk_pin keeper_pin"
C5202 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 130 | contains "issue = _sha(raw)"
C5249 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 48 | contains "def _encode"
C5048 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\CLAIMS_HANDOFF_KEEP_G.txt | 533bb5d8c071ca746e9f3ed576f99740e094fdd6608a04ae07a630ebb8cbb93a
C6533 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 96 | contains "pin(keeper)"
C6534 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 38 | contains "pin(source)"
C6560 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 47 | contains "actual['runtime']"
C8627 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\WORKER_06G.in.json | be31eb351f1a48572c12ee2a490562c18ce510ec1eb304d1ba8c7444f5aa9722
C5166 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 109 | contains "def _worker"
C5203 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 137 | contains "approved worker"
C8631 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\worker06_g.py | 4f083baa80e8ffa8ee99e4a70f0e8e1ec0f805a64204b6d38a383e52644775ef
C8632 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\HANDOFF_F3_30G.md | 1e1f8c8d575f5f32c6dd45a51932d3b8dcff2756ab2065ee4e2d0c74ed00c8fa
C8633 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\CLAIMS_HANDOFF_F3_30G.txt | d10b951944817dea87d580731455f71f04990c97becf9114dcc5a8f4e89e82d1
C6556 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\worker06_g.py | 127 | contains "def freeze"
C6557 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\worker06_g.py | 145 | contains "def compare"
C6558 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\worker06_g.py | 140 | contains "spec_bytes"
C6530 | line | T5\cl1332_mtr_nuplan_118\primary_29a\entry29.py | 8 | contains "ROLES ="
C6531 | line | T5\cl1332_mtr_nuplan_118\primary_29a\entry29.py | 116 | contains "targets"
C6532 | line | T5\cl1332_mtr_nuplan_118\primary_29a\entry29.py | 106 | contains "received['pins']"
C6513 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\index06_i.txt | 91 | contains "role order observed="
C6514 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\index06_i.txt | 98 | contains "@WORKER_SHA@"
C6515 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\index06_i.txt | 99 | contains "mkdir attempt"
C6516 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\index06_i.txt | 100 | contains "tmux new-session -d"
C6517 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\index06_i.txt | 105 | contains "CUDA_VISIBLE_DEVICES="
C6518 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\index06_i.txt | 108 | contains "./start_probe.py"
C6519 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\index06_i.txt | 113 | contains "./link06_b.py"
C994 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\link06_b.py | 3d0241b0696abca7ce1c7ecc5be0c897110ee964aff7e5a77f124ca9e574d37a
C5113 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\link06_b.py | 147 | contains "keeper.checkout"
C5114 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\link06_b.py | 149 | contains "keeper.software"
C5115 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\link06_b.py | 157 | contains "keeper.keep_companion"
C5116 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\link06_b.py | 130 | contains "keeper.confirm"
C5234 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\link06_b.py | 134 | contains "return ('f3', REQUEST"
C5165 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\link06_b.py | 2 | contains "External review"
C5204 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 149 | contains "KEEPER_CLAIM.json"
C5141 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 190 | contains "def keep_companion"
C5142 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 211 | contains "def confirm"
C884 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\runtime_706.py | 62e4aa484b570c06c7690b5fd2133bb8d4083bb5074934393c5231f4121125e6
C992 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\before_06_b.py | a43f198f6fb943b4b63835aba60ee5d0fc677cd4504c61f1c75ba93372e7232a
C6520 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\index06_i.txt | 117 | contains "attempt/EXIT"
C6543 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | 152 | contains "external_witness"
C6548 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | 151 | contains "in_flight"
C6549 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | 150 | contains "womd_clear"
C6568 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | 161 | contains "owner_scope"
C6420 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\HANDOFF_F3_30G.md | 21 | contains "无须为此另加探针"
C6545 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | 162 | contains "pending"
C6566 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | 126 | contains "r['cert']"
C6536 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | 127 | contains "external_exit"
C6538 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | 130 | contains "closure"
C6539 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | 131 | contains "795"
C6565 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | 132 | contains "failure_inventory"
C6540 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | 143 | contains "registered_comparisons_valid"
C6541 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | 146 | contains "pair[0]==pair[1]"
C6542 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | 121 | contains "passed_count"
C6408 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 139 | contains "READ_COUNTS.json"
C6421 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 140 | contains "end = 'closed'"
C6418 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 132 | contains "digest_mismatch_unusable"
C6544 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | 155 | contains "sequence"
C6546 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | 164 | contains "gate_pin"
C6547 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | 166 | contains "prior_f3"
C5017 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper07.py | baf552a722de1118ae1c77bbbf51fa45c5b6c0b8c3e18b5d5d155f38c9b7a9c1
C5118 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 106 | contains "prior count"
C5119 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 112 | contains "sequence"
C5120 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 113 | contains "reused identity"
C5153 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 107 | contains "02_s06_score"
C6207 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\PLAN_BIND_30I.md | 7aec950fe60131b65e0e9cede019d94aac1ebd6f6c758d9d3dea074fae459bf2
C6208 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\CLAIMS_PLAN_BIND_30I.txt | c01924e2f8ddf9d6101e3092879d02e9499f16d96927e97e679efda03a5523ae
C6227 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_control_i.txt | 47fea34629fc903660b7492154e572dd955c5a63961bc677bc4d108267b0246a
C6206 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\attach30i.py | 6af2d24412b9512e4d4df6dd507bed923afb789b45735e98d46a29bceb4d2ffb
C6209 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\gate_PLAN_BIND_30I.txt | 24d3b83af43678ce2acacac4008944c8a33c968086970bc20308a0cf0363a369
C6261 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\attach30i.txt | 1 | contains "script before observed="
C6262 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\attach30i.txt | 89 | contains "script after observed="
C6263 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\attach30i.txt | 88 | contains "2 positive and 12 single-change negatives"
C6264 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\attach30i.txt | 90 | contains "RESULT: PASS"
C6259 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_control_i.txt | 137 | contains "增量验收计划已通过"
C6260 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_control_i.txt | 138 | contains "我上条手抄脚本摘要时多写了一个"
C6130 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\control_parts_h.py | 4c15851636ffbc345355f18edf2a906704d40c604f449927ae0be072ad42a25c
C6131 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\control_parts_h.txt | 0397a7c8df2b7eda5b900a905d608c6bf477999249766ef667224862a36b1e40
C6521 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\index06_i.txt | 341 | contains "RESULT: PASS"
C5819 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_env_nm_h.txt | 4f984612de8115db62be522bf64914d6bc630b6aaab0641a6fa6ca6290aa826b
C5928 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_env_nm_h.txt | 251 | contains "SCOPE end 36409"
C6226 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\scan_control_i.py | cff111189e565c86fe5304577e55ec67ec650c6152c0e409a3fefae98871dd26
C6550 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_control_i.txt | 128 | contains "SUMMARY 36410 36840"
C6551 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_control_i.txt | 129 | contains "FLAG lexical occurrences only"
C6552 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_control_i.txt | 131 | contains "SSH no calls for this delta"
C6553 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_control_i.txt | 132 | contains "Folder filter"
C6554 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_control_i.txt | 274 | contains "SCOPE end 36840"
C6555 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_control_i.txt | 276 | contains "RESULT: PASS"
C6306 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\sources_lock_i.py | 0730b126a099c8c38e9a6599f8dfa8e210156f3fffb650694638ba2cb61d4699
C6307 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\sources_lock_i.txt | 7c0d86c2fa7116c098f673be24df0f74ba3cceb572248403a568aab44f4079e1
C6308 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\peer_i2.py | 918a2a65fee0316b77d8f33c5a46cd433b0c58b68463be72291f9ed5b77b2039
C6309 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\PLAN_PEER_I2.md | 8ffef281c77031fb01ea25072ce772b02f75213850acc4afdc54aefeaa8d965f
C6310 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\CLAIMS_PLAN_PEER_I2.txt | 704e2d9348010be6b817461dbfd5db6078ad4d8a5cbbf35f548418b1df1f296d
C6311 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\gate_PLAN_PEER_I2.txt | 6947ec6218edf5ed27dcb0875f28acfa25692f061851779cdcb43de4d1faf12f
C6363 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\peer_i2.txt | 113 | contains "RESULT: PASS"
C6364 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\peer_i2.txt | 68 | contains "document rejection observed= document wayformer"
C6365 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\peer_i2.txt | 85 | contains "document rejection observed= document wayformer"
C6366 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\peer_i2.txt | 73 | contains "gate_reviewed observed= site boundary"
C6367 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\peer_i2.txt | 90 | contains "gate_reviewed observed= site boundary"
C6320 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\scan_peer_i.py | 93b67ba56b4dbbd8af3e4ce1d89a2e77fbde457176dd6ef4bcd718095b66158b
C6321 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_peer_i.txt | 8fb58bf8f40ca57176e62d21e81763c86a08cc41ec6364d93fae3f67ebf53b75
C6369 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_peer_i.txt | 63 | contains "SUMMARY 36841 37009"
C6370 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_peer_i.txt | 64 | contains "FLAG lexical occurrences only"
C6371 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_peer_i.txt | 66 | contains "No new station"
C6372 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_peer_i.txt | 129 | contains "SCOPE end 37009"
C6373 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_peer_i.txt | 131 | contains "RESULT: PASS"
```
