# CL1135 独立复审｜AutoBot 多对象 WOMD 单次标签访问

Tier 1 - 若漏判，统筹可能据此放行一次无法补救的访问。本件可在开标签前按原件重审，无执行效力。[C14]
Action: read-only

写于 2026-12-14 00:02（台北），Codex 独立意见。依据研究技能发布 cl635、纪律 v4 和审查工具 v6。输入为请求 r2 点名的本机材料，输出限 codex_review。供统筹修订走查、证据、派发和签字用，不写总日志，不动 v4，不消耗访问。[C13][C14][C65]

**结论为 REVISE，暂缓按原签字单起跑。** 保留 WALK 8、55 的暂缓判断。先解决预检命中条件、正式入口与演练的区别、签字和总日志的先后与身份、异常退出后如何认定访问。签字单 26、47 所称换 CPU 就能算完超出了证据。另需澄清 wmo_label.py 265 对两个旧对比的再汇总是否在授权内。以下是复审建议，没有变更科学判据或批准修改冻结包。[C05][C07][C09][C11][C19][C48]

简写对应同行声明。WALK、EVIDENCE、派发、签字单指 CL1135 四件，设计、29、33 分别指设计页和两份上位派发，交付指 CL1020-29 的报告。文件名后的数字是原件行号。程序行为取自本机源码，演练读数来自留存输出，故障后果为沿控制流所作推断。[C01][C05][C06][C07][C08][C09][C10][C11][C14]

## 1　按调用次序补 WALK

| 对应步骤 | 实际动作、故障后果与处置 |
|---|---|
| 0–2　入口和目录创建 | wmo_label.py 25–30、102–116、334–352 先解析参数、验配置与模式、拒绝已有根，再建 root/run。部分模块在环境事件前就导入，首次事件也早于环境检查。解析失败可以没有运行目录，建目录前的拒绝可以没有 STOP，建目录后的失败会占住根。不能用缺少 STOP 或退出码 3 推论目录可复用。见 WALK 25–27、51。[C03][C05][C19] |
| 1–3　资源与准备 | environment.py 33–40、56–102 和 config_real.json 2–7、128、220–223 还检查禁转储、无交换、优先级、线程、临时目录、根盘预算加保留量、可用内存及另盘余量。wmo_label.py 117–168 先核名单、通过种子、折、Top-1、随机删除及共享抽样矩阵，再建 work 和两份子配置，启动、热身。两万行矩阵和三颗动作跨扫描驻留，容量只在前面检查，交付 237–238 没有标签进程峰值。并发挤占主存、盘或 I/O 可在访问后中断，显存门覆盖不了这些资源。见 draws.py 23–34、57–85，wmo_common.py 122–135。[C01][C17][C19][C21][C32][C35][C55] |
| 3→4　尚未消费 | wmo_gate.py 49–67 在热身后才导入 provider，检查运行目录内已有 ACCESS，正式分支再查定位表覆盖、场景和 SDC、路径唯一性及标注索引计数，然后向根目录的同级日志追加、同步、回读。provider.py 81–112 核的是元数据。wmo_common.py 45–55 若落笔后同步或回读失败，wmo_label.py 175–180、364–365 的 started 尚未置位，可能留下孤立开始行，尚未调用扫描。WALK 29 要分开写入失败和回读失败。[C04][C05][C17][C19][C20][C21][C29] |
| 4→5　访问界线 | wmo_gate.py 67–72 先回调 start_line_written、构造 OnceReal、回调 labels_opening、建行表，才迭代 scan。wmo_label.py 47–55、175–179、354–358 在事件写入前就置 opened。此时事件写失败也会尝试报 4 和一次打开。provider.py 42–68、276–290 再独占创建 ACCESS_20261212.jsonl、写入并同步文件与目录、调用 _prepare，最后才第一次查场景。记录可能创建后不完整，准备失败则可能已写记录却尚未查找任何场景。把打开意向、记录落盘和实际查找分开报。记录已写即算已用，残缺、失联或相互矛盾先停报，不能据此换根再读。[C19][C20][C29][C14][C67][C68][C77] |
| 6→7　样本及拟合 | WALK 31 的“可替换窗口”范围太小。provider.py 285–328 对每个场景核字节摘要、反序列化、核身份及第 21–50 帧。凡有缓存且 30 位全有效均做原生处理，含没有候选的场景。wmo_gate.py 73–86 还核类型、形状和坐标是否应返回，清对象、记 labels_closed。该路径没调用 provider.py 330–340 的标注数据读取。census.py 90–109 先核覆盖、原生失败上限及非空，再按序比最终名单。上述任一关失败都可能无主结果。wmo_label.py 180–204 和 wmo_core.py 58–99 还在主分析前算校正、按已存参数重拟合并建供体池，供体准备的异常也会阻断主结果。[C05][C19][C20][C22][C29][C34][C69] |
| 8　主结果有三道写入 | wmo_label.py 208–276 逐窗组动作、转交或直接评分，再按通过种子作窗内平均和共享抽样。先写 RESULTS_MAIN.json，再单独写 SCENE_TOTALS_MAIN.csv，之后才重读主文件摘要并记 main_written。后两步失败仍可能有完整主 JSON，但没有描述结果。wmo_common.py 32–42 直接排他创建文件后写入同步，途中失败也能留下截断文件。wmo_label.py 361–363 按存在性对两个 JSON 求摘要，不含 CSV。文件名或摘要本身不能证明完整，分开核可解析性、字段和 CSV 名单、列数、完整性，不为缺件重读。[C19][C21][C35][C73] |
| 9　描述臂另有硬停 | wmo_label.py 278–295 先逐颗选事后、供体和删除动作，逐颗核供体序列摘要与登记 item 12a 比值绝对差，超过 1e-9 或序列不一致即停，且先判再写 check_12a。因此失败颗可没有该事件。随后才前向、给已存随机删除评分、算比值和带、汇总近似误差与前向数、写描述 JSON 和摘要事件（296–328）。这里停通常保留主结果，不能把缺少对照解释成阴性。合成成功例见 full/stdout.txt 22–30。[C19][C22][C38][C52][C74] |
| 10　收尾仍能失败 | wmo_label.py 328–367 在 finish 或异常后先经 finally 关池，随后垃圾回收、重读结果算摘要、写 DONE 或 STOP、若 started 再追加并回读 closed，最后打印并返回。池关闭也写事件，可能掩盖先前异常。回收以后的写入在捕获范围外，失败可无终态、已有 DONE 却无 closed，或已写 closed 但实际退出异常。交付 192、254 的次序和无条件配对说法不能用作判据。硬退出还可能跳过整个收尾。须留进程真实退出状态及两侧日志，保留已有产物。[C01][C19][C21][C23][C82] |

### 等待及共用资源

- WALK 47 把 300 秒与 900 秒当作整个请求和启动上限。wmo_pool.py 22–35、48–66、137–185 只在读帧之前用 select 等首批可读数据。wmo_child.py 26–53 随后的长度、正文、负载读满和发送、刷新都可能阻塞。最多四个待答请求，排在首项后的请求按 32768 字节估算限流，未实测当时管道容量。若有效容量不足，父写下一项而子写上一项可能互等，半帧也可能无限等。交付 61 的修复降低了风险。run.log 17–21 给整段热身时间，推不出最慢请求或正式卡死的概率。没有证据称实际已卡死。[C01][C05][C23][C24][C51][C76]
- wmo_pool.py 57–122、162–185 和 config_real.json 3、128 显示每条命令累计计数，含启动失败，成功一窗不清零。前三次按 20、40、60 秒退避，第四次切命令或耗尽。重启重载三模型、比检查点身份、重发未答请求，不重做整套热身。回收时正常等待和强制结束后的等待各可达 60 秒，后者超时可被忽略。任务生成、交付评分、身份变化等异常没有通用重试。切换可能发生在热身或两分析阶段中途。REHEARSAL_child_dead_fallback_k1_label_fails_log_release.json（下称故障报告）1488–1517、1582–1592 有切换成功例，3–7、389–400 有八次失败、已记一次、主结果缺失的实证。建议签字单 26、47 改为“可换 CPU 继续尝试，标签进程不重开。重试耗尽或标签进程失败，仍可能失去结果”。无须改同卡决定。[C11][C17][C19][C23][C24][C48]
- wmo_sandbox.sh 18–36、42–51 还把任务共用的 tmp 以可写方式挂入子进程，HOME 和缓存也在那里。wmo_child.py 81–117、140–158 每次启动依赖环境、源码、模型、缓存，每窗再读历史分片。wmo_pool.py 58–61 追加 child.err，wmo_label.py 47–53 每个事件都同步写日志并刷新终端。目录清理、盘满或输出管道堵塞都可能在读后影响运行。子进程只收请求编号、位置、种子和动作键，无需传误差数组。共用临时目录的存在本身不证明泄露。[C19][C23][C24][C25]

## 2　加载顺序和 P-1、P-2

**同意补演完整顺序，部分修正 WALK 39–43、派发 16 和签字单 24 的依据。** 有证据支持顺序差异，尚无证据证明发生了模块冲突，也不能据此断言历史上从未走过。[C05][C07][C11][C12][C19][C31]

| 路径 | 关键顺序及其含义 |
|---|---|
| v4 正式 | wmo_label.py 104–116 先导入 wmo_core，再进入环境检查，wmo_core.py 10–17 导入 analysis_core 等。读取特征时才由 wmo_label.py 134–139 和 wmo_core.py 30–43 导入 adapters、features。热身结束后再进 wmo_gate.py 51–72。provider.py 232–274、282–284 在 ACCESS 之后更改搜索路径、加载 Stage0、两份 YAML、数据集及原型类。若把 WALK 26–27 的分步当作全部导入的时序，就会错过实际状态。[C19][C20][C22][C29][C80][C81] |
| 预检 a | preflight_real.py 72–92 先做元数据核查和真实 _prepare，129–149 换假数据集走假场景，150–161 才进合成主分析。PREFLIGHT.json 15–48 和 run.log 5–11、30–37 支持这些步骤成功。它有“原生模块已在时主分析仍可算”的价值，不能代替反向顺序，也没有在此组合下跑真实原生场景。[C12][C50][C51] |
| 登记入口 | entry.py 69–73、seed_main.py 131、149、191、311–313 及 preflight.py 138–140 表明扫描前已经调用 check_features。adapters.py 12–21、features.py 7–9 还带入 cl240、cl243、cl244 等。hooks.py 33–35、arms.py 107–116 的 analysis_core 显式导入在扫描后的 run。不能将该行当作所有模块首次加载的时刻。现有四份部署摘要要求也漏了决定这条判断的 preflight.py，若沿用这项历史论据，需能对应到该文件或等效整树证据。[C30][C31][C33][C41][C42][C59][C60][C07][C78][C79] |

**P-1 可以测到正式先后次序，但通过条件不够具体。** 派发 24、26、35 与 wmo_label.py 102–180、wmo_gate.py 49–72 应合读。用新解释器沿正式入口保留原来导入顺序、实参对应的输入与矩阵、存活的热身子进程和元数据核查，停在构造与消费之前。正式开始行不可写，需模拟时只用任务内替身。以只具 cfg 和 verified 元数据的替身接收者调用未替换的 RealProvider._prepare，保留返回对象给 P-2。记录调用前关键模块是否已缓存、实际解析来源和返回类型。若先在同一解释器试载原生代码，后面的 import 可直接命中缓存。provider.py 251–269 检查 UR，未逐个核模块文件。任意同名假模块未必被用到或必报错，反例要命中实际 import，如在独立负例中让被导入的 Stage0 模块给出错误 UR，并核拒绝原因。不能把故意失败混入正例。[C07][C19][C20][C29][C12]

**P-2 的“一位改坏”按字面可能正常通过。** provider.py 289–327 先验摘要，再取源有效位，只有 cached 且全部有效才执行原生分支。改原文件可能早停在摘要，改源有效位从真到假则可合法跳过原生分支，改范围外的位也不触发比较。有效正例要记录至少一个实际命中，包括同一数据集的 preprocess → process、输出数、中心和场景身份、维度、前 30 位掩码相等及坐标有限。负例固定源的有效向量和分支资格，只翻原生返回掩码前 30 位中的一位，核实停在 mask_identity。训练场景能验证这条路径，不能证明所有评估场景均成功。[C07][C29][C69][C70]

**P-3 限定了演练能声称的范围。** provider.py 276–284 的原 scan 必写记录，不能在 P-3 下原样执行整条 scan。可复用原加载与原生调用，对照原检查逐项执行，标明省略或替代的段落。preflight_real.py 33–38、65–71、81–86 的钩子只看字符串或字节路径的 open 事件，其探针还重置计数。若 b 沿用该办法，零次拒绝不能证明没有列目录或访问未覆盖的路径。应分开记录负例和干净正例，目录枚举与标注路径也在禁止范围，不以评估数据试跑。[C07][C12][C29]

## 3　EVIDENCE 应补的证据与解释边界

设计 42–44 的原执行顺序已由 29 第 12–17、23–26、38–43 行具体修订。WOMD 允许在内存用存下的逐折参数重拟合，前向可在单次扫描后做。沿用三颗、两个并列主读数、三个 k、原容差及失败不重读。下表区分已有材料、正式运行才有的证据和事后无法还原的细节。[C08][C09][C10]

| 清单位置 | 核对结果和后果 |
|---|---|
| E-1、E-2、E-9，已有可复用 | 33 第 19–40、44、54 行要求重现范围、热身排法、原小批异常、批效应、单动作来源与符号反例、随机删除重算及独立复算。EVIDENCE 12–13、20 要列到对应原件。wmo_free.py 29–43、85–115、137–156 和 FREE.json 6–65、67–126、128–187 给三颗各 5858 窗、每颗 2427836 个动作、六模态 30 帧、128 排法、最大绝对坐标差不超过 1 毫米且 Top-1 一致。热身是抽窗同排法，非全窗复跑，见 wmo_label.py 79–99。三个 v4 随机删除摘要与正式配置一致，见 identity.txt 55–64、config_real.json 82–99、wmo_label.py 149–155。勿混入 v3。[C06][C10][C16][C17][C19][C26][C44] |
| 旧失败与反例 | 交付 78–88、116–144、150 和 REHEARSAL_child_full.json 802–839、补跑 REHEARSAL_child.json 279–292、故障报告 2707–2788 需一并保留。首次“恰好失败一次”未过，与单动作核对和随后同用例补跑分开记。wmo_core.py 129–141、217–219、234–245 直接取单动作账本行，wmo_label.py 191–204 对每颗比校正、两条路径的逐窗收益和动作行、零次额外前向。四类符号负例均有记录。六个布尔量足以表达代码中的逐项精确数值相等和无前向判据，np.array_equal 并不做原文件字节比较，不必另存逐帧误差。若中途异常，尚未到达的种子没有布尔记录。[C01][C19][C22][C46][C47][C48] |
| 批效应及设备界限 | 交付 90–112 和 BATCH_EFFECT_v4.json 34–35、190–196、458–462、723–727、988–995 含三颗旧排法最大差、08 的一个超限窗，以及各取 71 窗中实际有组合的 60、59、62 窗，合并 7274 项的 Top-1 路径 30 帧平均差中位数、99 分位及最大值。合成标签选组合，不能当作正式全窗上界。RECOMPUTE_20261007.json 2–10 是单颗 100 窗的独立复算，含重新挑选和 CPU 前向，不能当成纯设备误差保证。见签字单 37。[C01][C10][C11][C45][C49] |
| E-6、E-10 之外的主证据 | 设计 20–29、33–37 与 29 第 23–26 行。保留正式配置中已绑定的最终名单、折、逐折选择、三颗 ARM_GAINS、门槛、通过种子、矩阵回执和随机删除来源。wmo_label.py 58–76、117–159、181–204、236–275 逐项消费，wmo_core.py 73–87 复用 alpha、lam、tau。主 JSON 才含样本口径、两项差值各 k 的点值、A95 与 AF、状态和设计读法、出手数及可加误差。CSV 只有逐窗总收益。勿用 CSV 替代主文件，或把三颗当三套独立窗口。若读数分歧，分项给出，不能事后择优合并。阴性表述仍受设计 35 的开发集敏感性条件限制。[C06][C08][C09][C17][C19][C22][C27][C30][C35][C39][C43][C56][C57][C83][C84] |
| 登记结果使用边界，开前澄清 | 设计 5、29 第 25 行、签字单 30 均保留“不重算、不替换”。arms.py 179–192、readings.py 169–182、241–259 给旧总收益及 W1、W2 口径。wmo_label.py 65–75、236–245、265 从已存列重新汇总 S−N6、S−C_eval 的点值、带和状态，作为 reproduced 写在新文件。它没有改写登记产物，但确实重新算了这两个旧对比，超出单纯读取和必做的 k=1 核对。应在开前明确此类内部复核是否已涵盖。若禁令连这类汇总也禁止，则本版不能直接使用。不得把它当新登记结果或自行删改 v4。[C08][C09][C11][C19][C30][C39][C71][C72] |
| 缺描述结果和对照核对 | 设计 19–22、29、36–37 要求 H_k、H′_k/H_k、H_k/H_1、真实排序、供体排序、随机删除、近似偏差与前向成本。补列 wmo_label.py 278–327 的检查事件及描述文件，保留无供体数、比例分母、各种子的近似摘要和耗时。item12.py 71–107、113–123 与 projection_sign.py 164–167、225–243 给参照来源。这里按有供体的窗口各抽 20 次的规则核序列相同，比值用容差判。H′ 用供体误差评分，供体删除用真实未来评分，见 wmo_core.py 244–253。若 H_k 低于 H_1 或近似差，应报告构造弱，不可把主读数单独解释为多对象没有空间。[C08][C19][C22][C38][C40][C58] |
| “各臂每窗前向数”须区分口径 | wmo_core.py 217–219、234–258 和 wmo_label.py 213–234、291–295、312–326 按家族去重计数，跨 k 汇总，输出可替换窗均值、中位数、最大值与总数。共享同一组合时家族之和未必等于实际请求量，随机删除已在无标签阶段前向。若设计 29 指每窗平均成本，现有摘要可用，须明示分母。若要每窗逐 k、逐臂明细，现有文件留不下，EVIDENCE 24 的“拿不到的没有”过强。近似摘要保留轨迹差与收益相关，也不能从它还原逐帧向量。[C06][C08][C19][C22][C26] |
| E-3 至 E-8、E-11 的失败覆盖 | 补列 ACCESS、服务器日志、EVENTS、DONE 或 STOP、真实退出状态、两个 JSON、CSV 各自的存在性与完整性，缺失照记。wmo_label.py 85–99、167–180、326–365 的打开计数是状态标记，成功才有 boundary 汇总。E-8 的末条命令无法给出混用设备的精确分界，须连同子进程启动、失败及切换事件按阶段看。E-5 的末态清单不能证明没有临时写入或传递。应与第 1 问的写出路径、进程隔离及 29 第 14–16、24、39–44 行的演练证据合用。逐窗表只留 241。[C06][C07][C09][C19][C20][C23][C24][C25][C29][C32][C46][C48] |

## 4　P-4 至 P-9 逐条反例

| 性质 | 照做后仍可能发生什么 | 最小补法 |
|---|---|---|
| P-4 | 派发 27、37 要同一字节、固定正式命令、仅三个参数，另要求改用合成配置和新根。交付 201–207 固定 real、配置路径和摘要、根。wmo_label.py 345–350 对模式不符会拒绝。仅换放行参数进不了合成正例。即使命令逐字相同，外部 env.sh、PATH 中的 python 和实际加载模块仍可不同。[C01][C07][C19][C21] | 明确同一份公共门、采证和监视逻辑配两个各自固定的调用，或同源生成并核准最小差异。列明能演练的部分，正式入口只做命令和环境的静态核对。不得用正式模式试跑。验收绑定实际脚本、环境来源和工作目录，环境加载或切目录失败即停。[C07][C11][C19] |
| P-5 | 派发 28、签字单 12–15 要求的是起跑时门槛。若先测后排 tmux、准备文件，或读数缺失仍继续，可能在门下启动。读数达门也不会预留显存。只查 root 不存在，挡不住别的根已消费同一分析，也不等同于全局互斥。[C07][C11][C19][C20][C29] | 在实际启动端紧邻执行核实目标卡、单位和有效读数，固定本次门槛，按交付 183、237 区分本方排程建议与同卡硬门。低于门、读数不明或根存在即报停，不等卡空。相同根已有排他保护。换根前须先核清前次日志与访问状态，不能自动另起。[C01][C05][C07][C19][C29] |
| P-6 | 派发 29 要监视随进程退出，未明写 E-7 的退出后再采一次，完整清单也可能只有名字，漏掉 E-5 的大小和权限。config_real.json 2 的访问日志在 root 之外。若把监视、终端日志预写进 root，会令 wmo_label.py 348–350 拒绝，若只查 root 则看不到共用 tmp 的历史。[C06][C07][C17][C19][C25] | 采证写到独立目录，时间、GPU 标识、逐 PID 账号和显存、空闲显存、两盘和主存读数留原值，异常退出也补末次卡快照及名字、大小、权限清单，另核根外服务器日志。不要把采样空白记为没有进程。[C06][C07] |
| P-7 | tmux 会话号、壳或管道进程 PID 加首行，可能只证明壳启动。full/stdout.txt 1–2 和 wmo_label.py 47–53、111–114 显示首条 environment 事件甚至早于环境检查。管道末级成功也可能遮掉标签进程失败，进而错写总日志。[C07][C19][C52] | 区分已拉起、热身通过和已进入访问。核对本次根、命令、标签 PID 及本次新日志，独立保存标签进程的真实返回码或信号和采集器错误。读不到 PID 或进度先核现态，严禁自动再拉一次。[C07][C11][C19] |
| P-8 | wmo_gate.py 29–46 核七字段、摘要及实参一致，owner_ruling 只按给定文件与摘要绑定，registered_release 也按放行件自报的路径与摘要读，shared_line 只求非空且相等。preflight_real.py 47–53、81、90 和 run.log 6–7 已有占位说明和非摘要字符串通过验证的实证，未用于正式访问。字段数负例挡不住“错签字、错登记件或虚构开始行，连同引用一起自洽”。[C07][C12][C20][C21][C51][C75] | 从签字记录和审核记录独立认定本次授权范围，核对预检 b 结果、已批准脚本摘要、固定配置、根和交付 214–227 的登记件，绑定实际读回的开始行。保留生成文件和摘要到收尾。把签字单模板当签字或同一处自报两个相同值都不够。见签字单 7、11–17、43。[C01][C07][C11][C20] |
| P-9 | 派发 31–32、51 把生成放行件排在写开始行之前，交付 242–245 却以已写开始行去掉行末换行后的摘要为输入。同内容重新序列化或另生成时间都能产生不同字节。交付 248–254 的 0、3、4 和固定服务器日志摘要也装不下未启动、无服务器行、被信号中止或收尾异常。简单追加两行还可能重复或配到别次。[C01][C07][C19][C20] | 条件齐备后先定稿并持久追加开始行，按原字节读回去掉行末换行求摘要，再生成和核验放行件，最后过即时门起跑。若先生成，须使用同一份锁定字节，并在启动前证明已经按原字节入账。按开始行摘要或等价身份唯一配对，重复写、残行或前次未闭合先核账。门拒绝也结清已写的开始行，退出后记录实际退出、访问证据和缺件，无法确定时明确标未知，不能填作未读或成功。真正总日志仍待另行授权。[C01][C06][C07][C11][C19] |

**验收计划仍需可判失败的实例。** 派发 29–32 将 P-6、P-7、P-9 的反例写成“无”，43 又要求逐条有故意失败例。可分别采用缺末次快照、读回的是外壳进程号、开始行摘要与实际行差一字节。否则即使验收计划填满，也无法看出证据缺失或配错时会不会报错。[C06][C07]

**另有执行范围问题。** 派发 36、53、59、71–79 让执行方找训练场景或转换，同时要求触及块外路径即停。config_real.json 206–208 的 08 特征在读取工程的 f0 子目录，config_standin.json 131–148、184–187、216–219 的合成产物与适配器分别在 run、stage 下，均没有被对应的 formal_dev35_evo20 或 inputs 前缀覆盖。wmo_sandbox.sh 12–17、24–40 也引用共享环境和模型。纪律 v4 第 43 行对已绑定程序按设计读取有例外，应区分原程序固有读与新脚本直接探查。先明确这个例外在派发 53 的适用范围及训练输入授权，不能从“训练集可用”推出任意目录可查。否则 P-1、P-2 或合成演练会停在材料取得阶段。[C07][C13][C17][C18][C25]

## 5　尚缺哪些事实

1. **部署身份。** WALK 18–19、派发 46 请求的四份运行端摘要尚未在本件中核对。本机四份及其余相关源码摘要见 identity.txt 65–76。wmo_common.py 65–81 对运行端包树、cl162 核心、Python 与 NumPy 有检查，但 release.py 314–321 的包树不涵盖所有外部加载路径。还缺实际 env.sh、加载时搜索路径和模块来源、Stage0、UniTraj、YAML、原型的本次身份。不能据此称“已发生冲突”或“绝无冲突”。[C05][C07][C16][C17][C21][C29][C37]
2. **真实输入与 b 的命中。** 训练样本来源、授权及有效分支命中，正式登记产物与逐折选择可用性，尤其供体摘要、比值及参数形状，仍要看获准的预检记录。projection_sign.py 225–243 即使状态失败也可能有 JSON 且摘要为空，wmo_label.py 74–75 读键成功不等于 283–286 能过。可以先核非空和结构，不能提前证明对真实标签的逐窗相等、场景内容或全部原生处理成功。派发 35–36、签字单 36、38 的失败处置保留。[C07][C11][C19][C22][C29][C40]
3. **现场与异常处置。** 缺实际起跑时的卡、内存、盘、临时目录与输出链状态，管道实际容量及请求尾部等待，CPU 回退的全量持续性。交付 232–238 给外推，演练能证明可切换。缺实际启动、生成和记账脚本、批准摘要、有效签字、总日志允许的异常行格式和已有占用状态。这是待核事实，不要求为了估时重做全量演练，更不能预先打开评估文件。[C01][C07][C11][C23][C48]
4. **解释边界。** 29 第 25 行对内部旧对比再汇总的适用范围、设计 29 的每窗成本粒度及设计 35 的开发集敏感性结论，所给材料不能完全回答。前者影响能否照版使用，后两者影响能写到什么程度。现有证据足以保留主次顺序和既有演练，尚不足以签成“失败也能算完”。[C08][C09][C11][C19][C22]

## 交付记录

**第 0 步。** r2 及相邻 CLAIMS 与转交摘要相合，末行 PASS。请求 13–17 的背景与交付 9–20、代码及四件相符。上述反例针对被审材料，未发现推翻本次复审前提的冲突。未取统筹事先判断的路径或内容，未作同异对照。没有服务器命令、标签访问或原件改动。[C01][C02][C03][C04][C05][C06][C07][C11][C14][C16]

**验收范围。** r2 第 21–27、40 行派给本件的是五问只读复审。P-1 至 P-9 属于被审派发，本文的反例均为静态分析或已有案例，不是替执行方提交的新验收计划。先存并取摘要的 check_sources.py 以请求摘要为参数，本机 python -B -X utf8 运行。records/identity.txt 2–20 复核请求、回执、13 项绑定、两配置和设计，21–47 比对九个运行文件的本机、包内及正式配置身份，48–64 核七份已存输出摘要和三颗的回执关联。没有重新计算模型、原始标签指标或登记结果，也没将本地摘要当作服务器读数。[C13][C14][C15][C16][C28]

**前提文件及未读范围。** 下列编号均指末尾 claims 的路径。扫描底单中的动态路径、工具间接读取与角色在此补列。[C13][C14]
- 前提（第 1、2、4 问）为 C01–C07、C11–C12、C17–C26、C29–C34、C36–C37、C41–C42、C48、C50–C52、C59–C60。第 3 问另据 C08–C10、C27–C28、C35、C38–C40、C43–C47、C49、C55–C58。C67–C84 是上述来源的关键行。第 5 问列出这些前提能支持到的边界。请求和固定纪律为 C13–C14，核对记录为 C15–C16。四件、三份设计与派发、交付、九个运行文件、配置构建及预检 a 已按源码和正文走读。登记副本与输出按所引段落和字段读取，未把目录下其他文件视为已读。[C14][C16]
- 背景为 WALK 转述的过去资源读数和交付中的历史运行说明，未另读占卡报告、审批原话、旧停报、其他任务或总日志。未逐份读全部演练产物、包内辅助程序及外部依赖。禁止路径和任何受保护数据均不作查缺。第 5 问所列待核事实不等于文件缺失。[C01][C05][C07][C14]
- 工具与背景补列。实际使用本机 research-core、research-analysis 两份技能卡，cl635 的 ENVIRONMENT 与纪律，v6 的 README、commit_gate 和 review_rules，gate_all 仅用于定位 handover_digest。程序检索在指定副本的 womdr、cl298 内，包括 projection_bindings、__init__、cl240、cl243、cl244、cl245、cl247、cl248、cl253、cl259、cl298 的相关导入及计算段，另看合成 full 的 ACCESS_LOG.jsonl 对照时序。源码引用的文件名不等于打开过该文件。只将受审代码视为文本或包内字节，未执行标签或前向入口。[C13][C14][C16][C65][C66]

**破坏性命令扫描与工程修复。** 使用本会话 Codex JSONL，底单及原样输出见 records/scan_close.txt 1–39，至第 258 行，34 次工具输入，风险词命中 0。扫描器按命令文本提取文件提示，不是系统调用跟踪。其后工作限本件内存组稿、在授权输出目录新建复审稿和回执、本机读回、提交检查和交付摘要。没有远端操作。纪律 E 的一次本地修复仅改扫描器的输出函数。初版 scan_review.py 13–14 未接收 40 的 sep，首次不完整输出 scan_premises.txt 和报错抄录 scan_v1_stderr.txt 原样留在 records，原值诊断 scan_diagnosis.txt 与修复原因和差异 scan_repair.diff 同存。另存 scan_review_r2.py 按原范围和规则重跑一次，修订版运行前后摘要一致。该修复不涉及受审文件、科学比较或判据。[C13][C53][C54][C61][C62][C63][C64][C66]

```claims
C01 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\DELIVERY_CL1020_29_WOMD_MULTI_OBJECT_20261212.md | c7c0f16068935f793c3b483120fd2e7bf03a7038e442dbb1b265e8d4d1909fbc
C02 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\deploy_womd_v4.tar | c870ea671892d7ed1a2df2c4b809cb251d54ce3715c436e1d327d080ef3cec73
C03 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 1 | contains "Label process of the WOMD multi-object analysis"
C04 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_gate.py | 58 | contains "class OnceReal(PV.RealProvider)"
C05 | sha | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\WALK_CL1135_MULTIOBJ_WOMD_20261213.md | 18738d82c373521404a12f5fb8d68c69097437c178103b77658e735455433e33
C06 | sha | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\EVIDENCE_CL1135_MULTIOBJ_WOMD_20261213.md | d26b78b38fa66d5f0df1e1490a4051d429020026c952d039fdb08a519f00e281
C07 | sha | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\DISPATCH_CL1135_MULTIOBJ_WOMD_PREFLIGHT_B_AND_LAUNCHER.md | a75232e077f145882df992e18ed9723b20666cf1511016b85d9197dd3ad23ff8
C08 | sha | T5\cl1005_multi_object_design\DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md | 20dcab0f4d7b7e359e93870bb424375fb32b636d9854b8eea0e134bba16f904e
C09 | sha | T5\cl1020_mtr_resume_release\DISPATCH_CL1020_29_AUTOBOT_WOMD_MULTI_OBJECT.md | 0f1d2bbe085856b65e01a57750c13d737bd4744c94f98781e4715b4f72dc0e52
C10 | sha | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1020_33_MULTIOBJ_WOMD_CHECK_LAYOUT.md | d014b0df629f3f0621752ed437bd9cf6d0f047546dfba16358ba693e4e6f609c
C11 | sha | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\SIGN_SHEET_CL1135_MULTIOBJ_WOMD_LABEL_ACCESS.md | 4f0cbb2dbf1c3ad6da30481116f5619113c4bd1090e3b062d412bff81437bafd
C12 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\preflight\preflight_real.py | cd97be3b2f379d61e3a0af067c737b619bf02e815ef434b2d6fb4703b00e7e25
C13 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C14 | sha | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\REVIEW_REQUEST_CL1135_MULTIOBJ_WOMD_WALK_r2.md | d7bfe7bb485709539c46a08f5fc4dbb12aef0ba2c215663c594bf115c707b3cf
C15 | sha | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\codex_review\check_sources.py | bd9f15c7a4a835bd43712f07c70f5869cd226ce753146eb55426e70b618757a7
C16 | sha | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\codex_review\records\identity.txt | 9e19aa513879e99b827c5b6e0a9212107461553d8a919a40bc85b3e4e44e9a85
C17 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\results\v4\cfg_v4\config_real.json | 071916e9845e64e12cfd5260c0aa7dbb59327be76984c60e44f762fc74873d77
C18 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\results\v4\cfg_v4\config_standin.json | e16169836fca2c05073da30d773179b565c66ffe0a99c1c2431d8ce54c438ea5
C19 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 60711482a0bf1425452b24aecbd4159a756d823b0278e89eb07cd4159e51107a
C20 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_gate.py | fb723bc728748e01bcca74ce1a91cc16175a455f135cd0292343b363cc42ae4d
C21 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_common.py | a4e51c9da9fdd4d833110d63e40889ddd53db7a01b048e111a1fca3967805f2b
C22 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_core.py | a1af0df7c6e87b12dcc354df45c1e5970cd28e9eb3b706475777f56128824544
C23 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_pool.py | 7acb4cfe50d032408b405ad1c38e084d762121eea484f5c083563022ebbd3461
C24 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_child.py | b73498031ef8cee36685913579970fdfc694609c238932162750b5a68fddfeac
C25 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_sandbox.sh | 0047b7d30cf7569395d19a373ac11cac44b2ac6c73fde81697e8260352c42bc1
C26 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_free.py | f6981a60cd3001f9844afb2eaf1f2ebdba45a3e3b01243d340cae4cf388b098b
C27 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\code\cl1005_core.py | 4bd5962d8070742bd8bf9eb389ae7df68d7370163b019cf241fd49084a8abae4
C28 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_build_config.py | 157270b1ba034faadc2a855ff150e60b07b47cfd7f210d11b7ccf716d98ff841
C29 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\provider.py | b4e841c76a2fa20f2877af1753481f35ee8bc0fefade4d7c5fdf661c72728dfc
C30 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\arms.py | acdae238b5a855b1fe33fb16c459f98e7734fc0885dc76a437516819662f8bb7
C31 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\seed_main.py | c53e6535ce7602fc125ea339818069db215e3cf4b25d6b6c4c6d158b7fdc231a
C32 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\environment.py | de414135c6002e4627a02e76c671f6cda54559acc49f7aac92fedb53cf06a8b1
C33 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\preflight.py | 91487a8bd37d53ef1d8faed6cf36fa33e1dfa8e227dba539efeeded43a66ff7f
C34 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\census.py | aaa31d297b64d1b306852f1ee4e8e5d8da7f06b5f561acc4759e66ccf75384e7
C35 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\draws.py | 526e1b3dfff77039b788549c89ddf8bb434d821c0dbb253629118506928d2b85
C36 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\inputs.py | 9aa893271eb7e8e2fd6c384c812bc2c206d9be986b0f0670f807ac418c690b99
C37 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\release.py | eff5a314389f556c0b5c170df13d9a8495ea97ca6369108fe8335afc6d1c6e27
C38 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\item12.py | 3bc504c937f01e504087f7264e47d811d81a412044a2088bb41e9a0a0dfe74ed
C39 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\readings.py | b21747f48262a55359320a14e701b647f20c0b31e146774fdffc6dd8474b2bdd
C40 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\projection_sign.py | c223652409978cdb92478568b430623b0026fb4ac0b73663f2b7af0b46c79244
C41 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\adapters.py | 3e3383f56c7bec8f6c9d7f9d8b02c2e69d5b063ec130808bd0b1107dc1b5e481
C42 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\features.py | 3f5a04e2c8c6d16cb525d99a9da9b64a596d2dc4186195397d11decfde4346e3
C43 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl253_core.py | e04ffb3f232609ebbd24c65346b313816028de9789edaed4accb54ccb8e0b9b2
C44 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\results\v4\free_v4\FREE.json | 83128da7a44bb0742a134a9e0556933d6b1a5c8411df69978dc4a4eba4b7bda9
C45 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\results\v4\BATCH_EFFECT_v4.json | 5415dce9ef01a5f5b5de54bc332339901b54f7cfe751e29043a516940b348a13
C46 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\results\v4\rehearsal_v4\REHEARSAL_child_full.json | dec0278b82431bce77587530345753ca33568981904a15ce7c931c7f5e89c931
C47 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\results\v4\rehearsal_v4_child_b\REHEARSAL_child.json | 97655746df99d3e1ebeae190d15a49516d3977a464d2b33d8a0625e7dc320002
C48 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\results\v4\rehearsal_v4\REHEARSAL_child_dead_fallback_k1_label_fails_log_release.json | ec1d3088b0194e8dfba7517de95c6a94921892a578f7771ec17dc02d62378042
C49 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\results\v4\rehearsal_v4\RECOMPUTE_20261007.json | 4a7798feb7ade3d87c0c63d810931ff77c6f1a4035b986d2a13ae2b9102e55bd
C50 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\results\preflight_v4_a\PREFLIGHT.json | 8f4486fde97c0956f1595d969147c872e74098fb6a47bb11335357f945c7e815
C51 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\results\preflight_v4_a\run.log | 0597752c3b0a51c5cea14ac8cfdf9f7dfefa94c571120bc3fc31356175777fd5
C52 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\results\v4\rehearsal_v4\full\stdout.txt | 0df0737cac9ed6771d33c99bcef753d37c7ba9c8b119ec30ad73a0e596212f59
C53 | sha | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\codex_review\scan_review_r2.py | 91333c0b27796c7dc224305e8007ba9476d0d62b29b67cb578b9d70f5524b63a
C54 | sha | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\codex_review\records\scan_repair.diff | 860ab34a083c1f745c8b2f7e763dd9b7b1de7464c2e0851383d15df360dc016d
C55 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\common.py | 22 | contains "PREFIX_ROWS, TOTAL_ROWS = 2000, 20000"
C56 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | 204 | contains "else pred(frozenset({a}), alpha, m)"
C57 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\analysis_core.py | 50 | contains "def correction_tables(dev, error, keys, eligible, strict):"
C58 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl240_core.py | 20 | contains "R_DONOR = 20"
C59 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\hooks.py | 34 | contains "from .arms import ArmsHook"
C60 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\entry.py | 72 | contains "hooks=default_hooks(cfg)"
C61 | line | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\codex_review\records\scan_diagnosis.txt | 1 | contains "def put(*args)"
C62 | line | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\codex_review\records\scan_v1_stderr.txt | 4 | contains "unexpected keyword argument 'sep'"
C63 | line | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\codex_review\records\scan_premises.txt | 3 | contains "command risk matches"
C64 | line | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\codex_review\scan_review.py | 40 | contains "sep=' \| '"
C65 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 25 | contains "Reviewer tools v6"
C66 | sha | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\codex_review\records\scan_close.txt | bc5edbe1fec86eb6c9d4746d448a05d58b3dd3b70eff08d8f891c21dddf401a9
C67 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\provider.py | 282 | contains "consume_attempt(self.run_dir, seed"
C68 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\provider.py | 284 | contains "self._prepare()"
C69 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\provider.py | 308 | contains "if row.get('cached') and valid.all():"
C70 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\provider.py | 320 | contains "np.array_equal(m[:30].astype(bool), valid)"
C71 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 265 | contains "reproduced={'S_minus_N6': contrast"
C72 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\readings.py | 177 | contains "'W2': ('S_F0_total_mm', 'N6_F0_total_mm')"
C73 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 275 | contains "SCENE_TOTALS_MAIN.csv"
C74 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 285 | contains "'ratio_12a_abs_diff'] > 1e-9"
C75 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_gate.py | 41 | contains "rel['shared_log_start_line_sha256'] != shared_line"
C76 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_pool.py | 49 | contains "select.select([self.p.stdout.fileno()], [], [], timeout)"
C77 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 178 | contains "R.opened = True"
C78 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\seed_main.py | 149 | contains "PF.check_features(cfg, seed"
C79 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\preflight.py | 139 | contains "import adapters as AD"
C80 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 108 | contains "import wmo_core as W"
C81 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_core.py | 10 | contains "import analysis_core as AC"
C82 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 365 | contains "event='closed'"
C83 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 257 | contains "'S_k_minus_N6':"
C84 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 258 | contains "'S_k_minus_S':"
```
