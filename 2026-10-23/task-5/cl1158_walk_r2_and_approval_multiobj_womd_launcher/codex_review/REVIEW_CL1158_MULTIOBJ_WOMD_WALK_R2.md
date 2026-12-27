# CL1158 独立复审｜AutoBot 多对象 WOMD 走查表第 2 版、证据清单与起跑脚本

Tier 1 - 漏判可能让一次访问在失败后被记为未用，或留下无法配对的总日志。本次为本机静态复审，报告可重做 [C18]。
Action: read-only

写于 2026-12-14 01:39，Codex 独立复审。未取得或查找科研（8）的封存判断，仅知转交的摘要。以下意见不代替签字、批准或放行 [C18][N01]。

**结论为 REVISE。建议暂缓批准件第 3 节，尤其先别写总日志开始行。** 保留已完成的预检和演练证据。放行前优先解决下面三件事，冻结包 v4 的估计量和访问次数都无需改动 [C06][C02][C16]。

| 优先事项 | 可能后果 | 最小处理 |
|---|---|---|
| 先解决写入后失联和并发，见第 5 问 | 总日志已经改了，操作者却拿不到可供读回的回执，甚至无法正常配对 | 序列化读、判、写、读回，预存本次拟追加行和摘要，为不确定写入提供受限核对路径。见 shared_log.py 65–118、批准件 47、67 [C10][C06] |
| 核对同一次运行，并把不确定和已用分开，见第 1、2、5 问 | 错目录、残缺报告或误读退出码可能把已用记成 0，后续日志守卫会接受新开始 | 对齐总日志、放行件、调用、服务器行与退出证据，能证明未用才写 0。见 wmo_evidence.py 51–102、shared_log.py 93–99、121–147、签字单 18 [C20][C10][C16] |
| 把观测故障和收尾故障列入实际处置，见第 1、3、6 问 | 终端堵塞可能传给标签进程，采证失败可留下完成标记，同目录补采会再失败 | 让标签输出脱离终端反压，保留第一次证据，补采限定为退出后读现状，检查结果另判。见 call_formal.sh 19–24、公共脚本 111–130、批准件 54 [C08][C09][C06] |

批准件 15–16、62 已锁定脚本字节并禁止执行方自行改、再演练。需改脚本的部分交统筹另定版本和授权。本件没有改动受审文件、执行 A/B、连接服务器、读真值或真总日志，也没有运行起跑或放行脚本 [C06][C18][C65]。

## 0 第 0 步与验收范围

先以用户给的 SHA-256 核对请求，观测为 `3213c382cc52c624d48bcd72bbde814abe067f48da299cd81fa54376a859e441`。旁附 CLAIMS 的填时后摘要一致，末行为 `RESULT: PASS`。请求 13–17 的一次性、已交回材料、按字节批准且待放行、演练与正式有别，分别与签字单 13–21、回报 10–16、134–139、批准件 14–17 及 identity.txt 42–48 相容。未见可推翻请求背景的记录。未运行过正式件是执行方陈述，我无法从本机证明服务器上的历史否定事实 [C18][C19][C59][C16][C03][C06]。

按请求 19–43 回答七问，采用代码路径反例和已有输出，未接手补充 01 的执行验收。`identity.py` 17–44 对请求、回执、17 个绑定、配置列出的 9 个代码文件和两组差异核验，调用脚本差在 5–8，生成脚本差在 12–15。`sources.py` 对批准表 21–28、回报 35、37–38、交付 273、正式调用 7 的本机摘要及合成样例 8 项关联再核，原始观察与期望在 `records/identity.txt` 1–48 和 `records/sources.txt` 47–70，均相符。核对脚本执行前后摘要不变，见文末绑定。未重新计算模型输出或对 51 个验收项逐项复跑 [C58][C59][C60][C63][C33][C50][C51][C18]。

以下行号均从 1 起。短名“表、清单、批准”分别指 WALK、EVIDENCE、APPROVAL，“公共、采证、总日志”分别指 wmo_start_common.sh、wmo_evidence.py、shared_log.py。方括号编号在末尾给出路径与文件摘要 [C04][C05][C06][C09][C20][C10]。

## 1 真实次序还有哪些遗漏

**有。** 表 28–43 把有重叠的进程排成一列，把数个独立失败点合并了。下列边界会改变停下后能说什么 [C04]。

1. **放行前。** 批准 35–49 的顺序为 A、B、签字及填脚本 C、交回 D、等放行、预读三门、总日志开始和读回、生成及验证放行件、调用一次。表 28–29 把预读提前到 C 前，会把过时读数带过等待期。生成器 51–59 在固定位置依次独占新建放行件和摘要文件，第二次写失败可留下孤件。表 31、55 所说的新放行件不能在原路径直接再生成。保留现场，按批准 48 处理已写的开始行 [C04][C06][C13][C53]。
2. **进程与门。** 公共 47–60、87–106 与调用 13–24 涵盖外层门、会话、内层采样与门，外层轮询和内层启动、标签初始化并行。检查的是 `formal/root` 和旁边的服务器日志，允许仅有父目录及空日志。标签脚本 wmo_label.py 345–351 先核配置与模式，再拒绝已有根、建 run。初期失败不一定有根、首事件或退出报告。公共门两次查显存、盘、内存，标签进程还在 environment.py 56–101 查禁转储、交换、优先级、线程、临时区、运行盘余量和主存。运行盘另需配置 20 亿字节加保留量，同设备保留 700 亿，否则 10 亿。仅过预读三门仍可能在这里退出 [C09][C08][C14][C55][C28][C29]。
3. **开前的共享资源。** wmo_label.py 104–168、wmo_common.py 65–81、122–135 还核读取包、登记名单顺序、过门种子、折、Top-1、随机删除存件、抽样矩阵，写 work 下两份子配置，启动、核模型、热身。wmo_pool.py 57–73、wmo_sandbox.sh 18–36 使用 child.err、管道、可写 tmp 及其 HOME 和缓存。采证、事件、结果、临时区和子进程日志都可能争同一盘，标签进程与 CPU 回退共享主存。门是采样，未预留这些资源 [C14][C22][C24][C26][C09]。
4. **服务器预约、开标签意向、消耗、实际查场景是四个点。** wmo_gate.py 49–72 先查已有 ACCESS 和源元数据，追加服务器预约，回调后构造对象，再记 labels_opening、建扫描名单。wmo_common.py 45–55 先写、同步，后读回，若读回失败，行可能在盘而 started 尚未置位，收尾不追加 closed。wmo_label.py 175–180、354–365 在写意向事件前就置 opened，故事件写失败、建名单失败或创建 ACCESS 失败也能返回 4。provider.py 42–68、276–291 在排他创建时即耗用，文件及目录同步、原生准备、首个场景打开均在其后。空记录也按已用。不可从码 4、预约或意向独断已查场景，亦不可因尚未读到数据而重试 [C21][C22][C14][C15][C16]。
5. **扫完还有进入主分析的门。** provider.py 289–328 对每个定位先验摘要再解包和核身份、有效位，缓存且全有效才走原生。wmo_gate.py 73–86 再核输出、清对象、记 labels_closed，不调用 annotations。census.py 90–109 另核覆盖、失败上限 `F ≤ floor((C+F)/100)`、非空和排序。wmo_label.py 181–204 对齐名单、堆叠，在 wmo_core.py 58–99 建残差表、核逐折参数、重拟合、建供体池。供体准备的失败也能使主结果缺失。三颗分别写 check_2，含 C_eval、S(F0) 和 k=1 的收益、行动行及 k=1 无新增前向，共六项，全部成立才继续 [C15][C21][C27][C14][C23]。
6. **主结果有三个落点。** wmo_label.py 208–276 按场景去重、前向、评分、共用抽样矩阵算带，依次写 RESULTS_MAIN.json、SCENE_TOTALS_MAIN.csv、main_written 摘要事件。wmo_common.py 32–42 直接新建写入并同步，途中失败可能有残文件。CSV 失败时 JSON 可能已完整而事件缺，反过来有文件名或摘要也不能证明内容完整。按阶段、可解析性、必需字段与可得的摘要分判，逐窗表仍留在 241 [C14][C22][C05]。
7. **描述臂有独立的硬停点。** wmo_label.py 278–328 先选事后和供体动作，再逐颗核供体序列摘要和 item 12a 比值绝对差，超过 `1e-9` 或序列不同时在该颗 check_12a 事件前停。随后才是描述前向、重评预存随机删除、算比值和带、写 RESULTS_DESCRIPTIVE.json、descriptive_written、finish。表 40 漏了这里会因核对或统计失败而保留主结果、缺描述结果，签字单 41 已点到 [C14][C16][C04]。
8. **finish 后仍会失败。** wmo_label.py 47–54、328–367 每次阶段更新还同步追加事件并刷新 stdout。正常或异常均走池清理，随后回收、重读现存结果求摘要，先写 DONE 或 STOP，再按 started 追加服务器 closed，最后打印返回。末段在异常处理之外，结束行失败可留下 DONE 和非零真实退出，早停也可能根本没结果。表 41 的“结果已在盘上”只适用于相应文件已经完整写出的分支 [C14][C22][C04]。
9. **等待没有表 47–49 那样的上界。** wmo_pool.py 22–35、48–122、137–185 与 wmo_child.py 26–53 的 900/300 秒只管初次可读，探针后还可能再等。帧中途、请求写、关闭帧写都可阻塞。最多四项在途，32768 是排队估算限制。重启重发未答项，每条命令累计失败按配置先退避 20、40、60 秒，第 4 次换命令或停，清理还有两处 60 秒等待，池可能终止自己的前向子进程。合成故障档 3–7、389–400、1493–1517 既有切 CPU 后写主结果，也有八次失败后访问已用且无主结果。保留签字单 38–42 的风险判断，卡住报负责人，不触碰标签进程 [C04][C24][C25][C29][C49][C16][C02]。

## 2 启动、重复拉起与退出状态

**正常外层路径没有发现自动二次拉起或取到采样管道末级状态。** 调用 19–24 把后台命令的 `$!` 立即传入监视，公共 111–128 先保存 pid，另存采样 loop，先 wait 指定 pid，再等 loop。正常 exec 链有实证，演练 PROCESS 第 1 行和服务器首行均为 3253542，EXIT、报告和服务器收尾均为 0。chain.log 57–66、113–118 另有快速退出外层 4、内层子命令 3，以及第二次显式调用被拒。第二次是演练链 42–43 特意发出的。固定会话、运行根和 ACCESS 排他创建提供不同层次的约束 [C08][C09][C39][C38][C41][C37][C36][C54][C14][C15]。

- **可绕过外层。** 公共 17、81–94 以非空 WMO_EV 和目录存在识别内层。若调用环境带入旧值，直接走内层，跳过新目录、会话、CALL 和外层回读，旧采证还可能被截写。内层末尾 123–130 返回的可能只是写 COMPLETE 成功，即使重定向、命令或解释器启动失败也会让调用者看到 0。无须假设正式现场已有此变量。建议约束外层入口环境、核实新采证目录及本次调用身份，禁止把内层返回套用批准 50–53 [C09][C08][C06]。
- **0 的证据范围。** 公共 63–69、95–106、113–115 的最终判断要求尚无 EXIT、事件文件非空、PID 当前命令行吻合且进程名以 python 开头。正常新根下未找到完全没起 Python 就满足这组条件的路径。但最多 60 次睡眠后并不要求 PROCESS 完整，首行也只显示，没查 JSON、时点或显示成功，PPID 只打印。它可能已起却未完整读回，或确认瞬间就退出。应把 0 解作见过该进程，继续核新首事件和最终退出 [C09][C06]。
- **3 的证据范围。** 公共 21–25、88–96 将已有根、会话冲突和 tmux 请求失败都归为 3。chain.log 113–116 已展示先起成功、后一次得 3。3 只针对那次调用。若提交后客户端失联，不能仅凭客户端非零断定服务端未建会话，这一情形未实测。若内层采样卡住，外层 4 返回后内层还可能恢复并启动。只有明确在提交前拒绝或内层明示未执行且本次无冲突，才能按批准 52 记未启动。其余含断联、其他退出码、矛盾和迟到均先查现状，禁止补发 [C09][C36][C06]。
- **退出的是哪一层。** 公共 123–124、采证 98、总日志 136–140 的 raw 是后台命令链的 wait 值。未成功 exec 时可能属于启动工具，高位退出值和信号编码有歧义，128 会令两字段都为空。缺 PID 身份时不得称为标签进程的确定信号。保留 raw、身份与终态分别报，不能用外层码、DONE 或 COMPLETE 覆盖 [C09][C20][C10]。

## 3 运行期间会不会伤到标签进程

**存在有条件的反压和失去观测风险。** 公共 83、94、111–130 没有给标签进程发信号或因超时杀它的分支。正常断开客户端有独立 tmux 会话，内层忽略 HUP。服务端或伪终端失效、其他信号、整机资源耗尽仍未覆盖。前向池 75–90 清理的是自己的子进程 [C09][C24][C06]。

- 调用 23 的 stdout 直写文件，stderr 却经进程替换的 tee 回写终端。若终端堵塞，tee 读不动，写满管道后会阻塞下一次 stderr 写。若 tee 退出，后续写可报断管。是否触发取决于实际写入，不能断言必死。事件输出另有 wmo_label.py 47–49 的同步写与刷新，盘满也能打断运行。建议输出先落独立文件，让终端另读，保留补充 01 第 33 行要求的终端观察 [C08][C14][C02]。
- 公共 28–45、109–128 的卡、盘和进程查询没有时限。启动前卡住会推迟起跑，运行中独立的采样管道阻塞主要丢样，通常不阻止标签计算或 wait pid。但前台 PROCESS 的 tee 在 wait 之前，能延迟收退出状态。成功写 EXIT 后，AFTER 卡住阻止 post，后台采样不退又会阻止 check。EXIT 写失败可能让循环等不到退出条件。采样先取数再查 EXIT，最后一条可能晚于退出。不要为补证动在跑的进程 [C09][C06]。
- **不能笼统承诺补一次。** 公共 123–130 按当前显式的 set -u 没有据 post 或 check 的返回值把守 COMPLETE。采证 27–31、51–66、102 依次排他建 FILES、服务器日志副本、POST_EXIT。若前两者任一已建，原目录重做会先撞 FILES。批准 54、清单 26 的方案限于尚未开始写且已排除原采证还会继续的情形。先保留原件，核实已退出和真实状态，部分失败另报统筹，获准后仅对同一运行补取可恢复项并注明时间。不补造当时采样，不换运行根 [C09][C20][C06][C05]。

## 4 批准第 2 节的 A、B

**保留作有限筛查。** 批准 39–40、73、92–93 对执行方点名两棵包树及定位文件状态。复审请求 31–39 未给我此权限。下述是做法评估 [C06][C18]。

- **A。** PREFLIGHT_SHOWN 12、16 有两个包的实际加载路径。Q-2 脚本 44–57、82–83、98–106、144–145 用文件 ctime 和当前树摘要，普通目录时间不计，符号链接只记链接文本，遍历未显式上报扫描目录错误。缺失或不可读的子树、已删除文件、链接目标变化可能漏掉，权限变更、缓存文件变化也可能触发。q2.log 58–70 的六个反例改的是摘要，未验证历史树完整性。沿用时注明 ctime、时区和精度，单列遍历失败、空树、链接和晚于界点的文件，按批准停报，勿追到授权树外。无历史全树摘要只能说本次可见条目未发现晚改，不能保证历史字节或加载环境相同 [C34][C31][C35][C03][C06]。
- **B。** 从经摘要确认的登记放行件取得恰好 5867 条定位，拒绝缺失、重复、越界、状态失败或非普通文件。保持一次状态调用，不开文件、不列目录、不导入场景。新建的正反判别用文件放在执行方可写工作区，不能建在评估树。preflight_b_r3.py 40–56 的钩子针对带路径的 open、listdir、scandir，不数 stat，不覆盖所有原生或描述符接口。零拦截不证明逐项恰取一次，应从受限代码和成功数另核。明确所用时间字段，Q-2 的 ctime 与内容修改时间 mtime 含义不同，界点同秒无法分辨时保留不确定 [C06][C30][C31][C15]。
- **边界。** provider.py 81–112 核的是定位与身份元数据，非历史大小基线。若 B 用 mtime，保留原时间的替换、同长度变更、路径重定向以及检查后变化都能漏过。即便取到状态也不保证随后可读。真正的逐文件字节核验在 282–293 消耗之后。不要为补这个残余把 B 扩成预读或预哈希。训练场景通过和前次三颗成功增强可行性，均不能排除这次失效 [C15][C03][C35][C06]。

## 5 总日志有没有写坏或配不上的路径

**有。** 总日志 27–81 在已有文件上以二进制追加，正常单写者路径不改旧正文，能发现已识别的孤行、重复和末尾无换行。自造日志 P9_CASES_r2 1–29、57–69 和 P9_CLOSE_r2 7–15 对这些情形及未知后拒绝新开始有证据。表 30、51、清单 14、批准 67 所称“失败的方向是不写”并不适用于下列分支 [C10][C46][C48][C04][C05][C06]。

1. **写成后没有回执。** 总日志 70–81、88–118 先写日志、flush、fsync、读回、打印，再独占创建本机 RECORD。给一个父目录不存在的 RECORD，lexists 可为假，日志已追加后创建才失败。掉电、空间不足、打印失败、读回时夹入另一条也可产生残行或孤行。退出 4 是写后差异，readback 的 5 也不代表未写。若 RECORD 缺而摘要也未可靠保存，批准 47 限定的接口没有按本用途找回该行的指令。结束行写后也有同样的确认问题，盲补可能重复 [C10][C06]。
2. **并发和格式。** 总日志 34–62、65–81、93–105、144–147 未把状态检查到追加置于共同互斥下。别的任务在两次操作之间追加完整异用途行通常无碍，在一次读写窗口内追加则可使本次写后才报错。两个同用途写者都可能先读到可写，再写重复头或尾。同一签字同秒重开且前次已配 0 时，新行内容也可能重复，事后才被 state 拒绝。行首空白、BOM、转义用途或在用途前已截断而有换行的残行能避开 40–42 的筛选。state 去 CR，readback 114 对原分段求摘要，追加的 LF 若后被转为 CRLF，读回会失败。真日志是否具备这些条件未知 [C10][C06]。
3. **配得上摘要，仍可能配错运行。** 总日志 88–105 只核签字摘要格式，110–118 对 RECORD，121–147 对传入的未闭合开始摘要。POST_EXIT 自身没有模式、运行根、放行摘要或开始摘要。现成例子中 P9_REHEARSE_r2 4–8 写正式配置和正式根，SERVER_LOG_LINES 1 是 standin、演练配置和演练根，P9_CLOSE_r2 4–8 仍成功。这是刻意构造的测试，证明同一摘要能贯穿，也显示 end 不检这层身份。若正式时拿错报告，会写入别次结果甚至打开数。生成器 39–57、verify_release 8–13、wmo_gate 29–46 不能替 PC 验总日志原文。收尾前把实际签字、PC 原行、生成件、CALL、PROCESS、服务器预约中的开始摘要、模式、根、配置、放行摘要和 PID 按可用字段逐一勾稽 [C10][C37][C47][C38][C48][C13][C52][C21][C40][C39][C63]。
4. **缺证会被写成零。** 采证 34–48、66–101 只要有 ACCESS 匹配就给 1，即使残缺也如此，符合耗用保守原则，但表 59 所称一律“未知”不实。没有匹配时仅以意向事件或终态报 1 转未知。若运行目录不可见或给错，ACCESS、事件和终态都缺，即使 raw 为 0 也能得到 0、空矛盾表。即使服务器 closed 单独说 1 也没有参与推断。反过来若意向事件在而 ACCESS 未创建，报告可为未知，不能推断真的查过场景。总日志 93–99、128–146 会照抄包括 0 在内的值，附加矛盾列表也不阻挡下一次 start。固定根仍提供另一道阻挡，不能由此声称实际发生重复访问 [C20][C04][C10][C14]。

**建议的收尾判据。** 从写前取得共同写入窗口或等价互斥，先把拟写行身份放在本次独占的持久回执中，读回按原字节唯一配对，丢确认先受限核对本用途当前状态。已知创建 ACCESS 即封住后续访问，完整性另报。记录残缺、冲突按签字单 18 视为已用，具体不确定字段保留未知，先报统筹。明确未提交或可证明在消耗前终止才记 0，并区分确未启动与启动后早退。脚本已有 --unclear 分支，是否补行待统筹按批准 50–56 裁定，在运行中或状态未厘清时不抢先封尾。没有重读、改旧行或再次启动的建议 [C02][C06][C10][C16]。

## 6 证据清单还缺什么

**缺少几项明确的取证和判定责任。** 清单 8 引用旧表七项，本轮范围没有开放旧表原件。以下指出 r2 本文与可核代码之间的缺口，已由旧项承接的只须明确指回和判法，不要求重复落盘 [C05][C18]。

| 管辖要求 | 可以保留的证据及仍缺的核对 | 缺口的后果 |
|---|---|---|
| 设计 14–22、33–34、42，派发 21–26、38 | 交付 68–90 的三颗全量单动作核对和随机删除预计算，wmo_free.py 29–43、97–116，wmo_label.py 79–99、149–168、191–204 的正式热身与三颗六项检查应分列。签收配置所绑随机件、折参数、名单和矩阵一致性以及每颗 check_2。派发要求 r̂ 现场按存参重拟合，S_k 选择及前向随之在访问后，见 wmo_core.py 73–87、113–147。把这个对设计 42 的具体调整写清 [C01][C61][C14][C23][C11][C12] | 抽样热身不能代替逐窗核对，k=1 复用账本不能充当重新前向。误称 S_k 已封存会低估访问后风险 [C14][C23] |
| 设计 27–29、35–37、44，派发 17、23，签字单 20、32 | wmo_label.py 236–270 有过门种子、Δ、两个主对比各 k=2、3、5 的点值、A95、AF、状态和跨 k 读法，cl1005_core.py 191–199 给出三分判定。两项 reproduced 要由统筹另留与登记值逐项相同或不同的记录，写明参照版本、同口径和差异处置，代码只生成。出现不同按管线故障报，保留登记值 [C11][C12][C14][C62][C16] | 仅交结果摘要看不出是否按预定口径解读，不能用一项阳性替另一项下判断，也不能拿算术对照替换登记结果 [C05][C06][C16] |
| 设计 21–22、29、35–37，补充 45 | wmo_label.py 278–327 逐颗供体摘要及比值差、H_k、两种比值、三路删除、无供体数、近似误差和前向汇总应有明确验收栏。wmo_core.py 217–219、234–258 是按族去重的组合计数，含预存随机对照，不等于本次物理调用数。失败时区分未产出和未通过。衔接开发集调参限定及 H_k 低于 H_1 时的解释 [C14][C23][C11][C02] | 描述失败不能冒充零效应，计数不可直接相加当卡时。依补充不要求逐窗逐 k 逐臂明细 [C02][C11] |
| 派发 13–16、24–26、39–44，清单 E-5、E-8、E-10 | 演练 FILES 1–13 有名称权限，单靠它不能证明临时区、管道和已消失文件的历史。应连同环境限制、子配置、挂载与隔离演练，核管道只发位置及组合索引、子进程返回预测、无标签读取权限。保留 child_started、failed、next_command、重试及阶段，尤其描述失败时最终命令字段可能缺失。逐窗 CSV 不取回 [C12][C05][C67][C28][C22][C26][C24][C25][C01][C14] | 无法说明进程隔离、切设备时点和单次扫描边界。现有材料未显示违规传输，无须新增保存敏感数组 [C12][C16] |
| 补充 27–35、42–44，清单 E-7、E-11、E-13、E-14 | 归档预检正负例、替代清单、导入路径与返回类型、env 与登记程序摘要，区分本机绑定和正式端核验。保留 CALL、GATE、首次事件原行、PID、完整命令、退出原值、终端路径及阶段日志可核位置。公共 28–45、58–59、93、103、116–121 查的是 compute-apps，用户查不到写 gone，成功读数已重排，盘及内存是提取值，非全部原始输出。采样耗时另计。清单 16 的“每个进程、每 30 秒”证据偏强 [C02][C05][C09][C03][C33][C34][C40][C42][C43][C44][C66] | 采证 117–145 不检 CALL、GATE 与首事件，运行中只数 sample 和 last_event，部分失败仍可通过。漏样、未知账号或非计算进程不能当作卡上无人 [C20][C45] |
| 补充 32–35、42，清单 E-4、E-12 | 采证 66–101、131–146 的 complete 只检查首个 ACCESS 可解析为一行，未核标签、来源、尝试数或持续写入成功。scan_started 来自意向，服务器行只列事件名和摘要，实际行另在副本。核对唯一预期记录、完整性、事件顺序、实际查场景的证据上限、预约与 closed 的次数、内容、真实退出及结果摘要。明确保留同次四件事、两份总日志行摘要、放行件和摘要的核对记录 [C20][C02][C05][C06][C38][C15] | 若只有预约或有矛盾，当前检查仍可能显示 COMPLETE。缺失的现场读数和进程状态不能靠重写报告恢复，按第 5 问处置 [C20][C09][C16] |

## 7 缺哪些事实

- **现场与真日志。** 未知真日志编码、行首、历史同用途行、写者协调、文件系统写入故障恢复，以及预定 RECORD 的可写性。请求 39 禁读，批准 47 限定接口，P9 用例不能消除此不确定性。正式端脚本、签字、环境实际字节、WMO_EV、tmux 服务状态、磁盘与卡的当场值也未独立观察，批准 39–49 不能从本地推定已执行 [C18][C06][C03][C46]。
- **数据与统计。** 回报 59–63、86–99 和 q2.log 58–78 是历史与训练例。预检替身省略真实消耗、正式对象和查标注，正式本任务的扫描本身也不调用标注查询。两个包历史快照、场景状态与内容连续性、正式时导入解析、全量主存峰值、真实检查 2、供体核对和两项登记参照实比均未知。Q-3 程序 12–30、41–55 验指定文件和文本并列随机用法，没有证明所有依赖上的行为。缺这些事实不构成提前开标签的理由 [C03][C35][C30][C34][C21][C32][C16]。
- **异常路径。** 未见此链在真实终端丢失、采样挂住、确认丢失、写半文件、并行写者或拿错退出报告时的现场结果。这里给的是静态可达路径。S02 的脚本及记录证明指定样例，不能给出这些异常的发生率。旧清单全文、签字记录原文、CL1145 裁定原文和封存判断均未在本轮另读，涉及其内容以本轮点名的转述为限 [C54][C55][C56][C57][C33][C36][C03][C06][C18]。

## 前提文件与命令扫描

路径底单逐文件见 `records/scan.txt` 40 至末行和下列同编号绑定。按用途逐项标注如下，前提对应上文题号，行号指正文实际使用的部分。文件 SHA 覆盖整份，不表示逐字审阅所有附件 [C17][C65]。

| 角色 | 底单编号及支撑范围 |
|---|---|
| 前提 | C18、C19 支撑第 0 步和问题边界。C04、C05、C06 支撑第 1–7 问受审原文。C02、C16 支撑第 1–7 问判据。C11、C12 支撑第 6 问科学范围。C01、C03 支撑第 1、2、4–7 问的原有覆盖与局限 [C65] |
| 前提 | C07、C13、C50、C51、C52、C53、C57 支撑第 0、1、5 问放行与差异。C08、C09、C10、C20 支撑第 1–3、5–6 问的启动、收尾和日志。C14、C15、C21、C22、C23、C24、C25、C26、C27、C28、C29、C61、C62 支撑第 1–6 问的运行边界、计算和读法 [C65] |
| 前提 | C30、C31、C32、C34、C35 支撑第 4、6、7 问。C33、C36、C37、C38、C39、C40、C41、C42、C43、C44、C45、C66、C67 支撑第 2、3、5、6 问的演练。C46、C47、C48 支撑第 5 问。C49 支撑第 1 问。C54、C55、C56 支撑第 2、3、6、7 问用例边界 [C65] |
| 工具及核对输出 | C17 为纪律。C58、C60、C64 分别是本机 identity.py、sources.py、scan.py，三个脚本先取摘要再执行并复取。C59、C63、C65 为对应原始输出，支撑第 0 步、第 2、5 问勾稽与本节 [C17][C59][C63][C65] |
| 背景及工具补列 | 本次用户转交和同会话前轮背景，沿用 research-core、research-analysis。本轮对 AGENTS.md 作路径探测。工具另有本会话记录、PowerShell、Python、本地补丁工具、v6 r3 的 commit_gate.py 及 review_rules.py、交回用 handover_digest.py。未用前一轮结论代替本轮核对 [C65][N01] |

Codex 自扫原件为 `records/scan.txt`。取本会话 rollout 的 335–562 行，34 次工具调用，命令候选见原件 4–37。唯一词串命中是会话 549 写入扫描器自己的匹配表，并未执行相应命令。该扫描不展开子进程，人工补核三份本地脚本只读点名材料或本会话并在本交回目录新建记录。截点之后补列读取本轮材料与审查工具、编写本报告、取摘要、过闸及交回摘要，输出限本报告和闸门回执。没有服务器观察、SSH 记录或经本轮检索证实应有而缺失的前提文件。未查的事实列在第 7 问 [C64][C65][C58][C60][C17][N01]。

标注修订记录。首次闸门回执第 73–75 行记载一项标注拒绝，原件保留为工具记录。按请求第 43 行，给草稿第 6 行的“仅知转交的摘要”补请求依据 C18，时刻由闸门重新填入，增加本说明及原回执绑定 C68。复审意见与判据不变 [C68][C18]。

SUPERSEDED-OK make_release.py 同目录的 make_release_unfilled.py 为未填负例，沿用请求第 9 行的区别 [C18][C07]

```claims
C01 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\DELIVERY_CL1020_29_WOMD_MULTI_OBJECT_20261212.md | c7c0f16068935f793c3b483120fd2e7bf03a7038e442dbb1b265e8d4d1909fbc
C02 | sha | T5\cl1142_gate_codex_review_multiobj_womd_walk_and_supp_cl1135\SUPP01_CL1135_PROPERTIES_REPLACED_AFTER_REVIEW.md | 4fb641473f769046138b72b8c292f45c6a4f11ff1ebeecaa2e81a2b23c781ac4
C03 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\REPORT_CL1142_CL1145_PREFLIGHT_R3_AND_LAUNCHER.md | 183b05cafd86245cc529c5b8f29a7a1572f3d3456c1724254a232cdac4bfebd8
C04 | sha | T5\cl1158_walk_r2_and_approval_multiobj_womd_launcher\WALK_CL1158_MULTIOBJ_WOMD_r2.md | 5bd4ad4e08af23ba80dc27e842dc6d639b41e9ef1145dfbda914cecd39926ffe
C05 | sha | T5\cl1158_walk_r2_and_approval_multiobj_womd_launcher\EVIDENCE_CL1158_MULTIOBJ_WOMD_r2.md | c7156fa881f025d8e72f84899daf6c02b22711bb2ee4db5df509b4da224659ec
C06 | sha | T5\cl1158_walk_r2_and_approval_multiobj_womd_launcher\APPROVAL_CL1158_MULTIOBJ_WOMD_LAUNCHER_BY_SHA.md | 518f1d1a9c1fe352b36f703d0b5f4efb7d235e1e17042e9b187aba1140e9c980
C07 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\make_release.py | 310f23da87fc3e5338e514a2c465c61e09ca6e768136da5842add3e2474caf75
C08 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\call_formal.sh | dd7fbaca919e8f57f6632b1c412bb50dd16d0c95d5e61d40c35a7563dcd03c67
C09 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\wmo_start_common.sh | 23599501d9be50b449db78ad2c14e9b3ed363604736703950cc4f6cdbeee9d81
C10 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\shared_log.py | fa86691a3ead4f47b426c1e4ef6a9a30c35f8c114fce9a1666a2cd59224d701c
C11 | sha | T5\cl1005_multi_object_design\DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md | 20dcab0f4d7b7e359e93870bb424375fb32b636d9854b8eea0e134bba16f904e
C12 | sha | T5\cl1020_mtr_resume_release\DISPATCH_CL1020_29_AUTOBOT_WOMD_MULTI_OBJECT.md | 0f1d2bbe085856b65e01a57750c13d737bd4744c94f98781e4715b4f72dc0e52
C13 | sha | T5\cl1158_walk_r2_and_approval_multiobj_womd_launcher\make_release_filled_85f3acd5.py | eca61d950a57d97a5f6361d47812002300932eb6fa3f63f805f8bd789dc28721
C14 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 60711482a0bf1425452b24aecbd4159a756d823b0278e89eb07cd4159e51107a
C15 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\provider.py | b4e841c76a2fa20f2877af1753481f35ee8bc0fefade4d7c5fdf661c72728dfc
C16 | sha | T5\cl1142_gate_codex_review_multiobj_womd_walk_and_supp_cl1135\SIGN_SHEET_CL1142_MULTIOBJ_WOMD_LABEL_ACCESS_r2.md | c7e0992a14a834eded43c66a9cede05f24db8d72a97011de6ac5513f116f87d5
C17 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C18 | sha | T5\cl1158_walk_r2_and_approval_multiobj_womd_launcher\REVIEW_REQUEST_CL1158_MULTIOBJ_WOMD_WALK_R2_AND_LAUNCHER.md | 3213c382cc52c624d48bcd72bbde814abe067f48da299cd81fa54376a859e441
C19 | sha | T5\cl1158_walk_r2_and_approval_multiobj_womd_launcher\CLAIMS_REVIEW_REQUEST_CL1158_MULTIOBJ_WOMD_WALK_R2_AND_LAUNCHER.txt | b18fb8eea7d78baa69c8573bc2bd4ff748fecb9fea62cec52fba1896d3d822a4
C20 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\wmo_evidence.py | 046ae516491ccd49061139a185771b74afdae410779921d0738bd97ed9d1ae87
C21 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_gate.py | fb723bc728748e01bcca74ce1a91cc16175a455f135cd0292343b363cc42ae4d
C22 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_common.py | a4e51c9da9fdd4d833110d63e40889ddd53db7a01b048e111a1fca3967805f2b
C23 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_core.py | a1af0df7c6e87b12dcc354df45c1e5970cd28e9eb3b706475777f56128824544
C24 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_pool.py | 7acb4cfe50d032408b405ad1c38e084d762121eea484f5c083563022ebbd3461
C25 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_child.py | b73498031ef8cee36685913579970fdfc694609c238932162750b5a68fddfeac
C26 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_sandbox.sh | 0047b7d30cf7569395d19a373ac11cac44b2ac6c73fde81697e8260352c42bc1
C27 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\census.py | aaa31d297b64d1b306852f1ee4e8e5d8da7f06b5f561acc4759e66ccf75384e7
C28 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\environment.py | de414135c6002e4627a02e76c671f6cda54559acc49f7aac92fedb53cf06a8b1
C29 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\results\v4\cfg_v4\config_real.json | 071916e9845e64e12cfd5260c0aa7dbb59327be76984c60e44f762fc74873d77
C30 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage\preflight_b_r3.py | 69d46774ac9fd06ff2106733a00b2ec397327de0106057491f3b183c6d7fe29a
C31 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\src\q2_identity.py | 774aed714fb6b2cb05356ccc7c382af0424036b9087ef18a96745ae3d0ff890c
C32 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\src\q3_source_check.py | 25c0f16131397f167c5f316b25096dfc2e445260d6188dffef77171a1038829f
C33 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\CHECK_S02.txt | 85c98c9324a11706b51faf5580db3f9e11e69d12d34f089faaffedd40ea0137e
C34 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\PREFLIGHT_SHOWN.txt | e67da07842f61e25e6bdf6752e45982869a41753ba1af3f3b9669a150c114850
C35 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched\q\q2.log | 29b2048c433d9f11bdcb617fb3ba37d8bd3df42fd287c31844c8a6985617fe3a
C36 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched_s02\chain.log | 20521d5c74e7480ba825ebf41753083513231bba64caa400c58d450b27a4b2d3
C37 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched_s02\ev\POST_EXIT.json | 5df3366070f2215f59c8dd6096147ac977f73c22c1274a91892fdbb5f298e6af
C38 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched_s02\ev\SERVER_LOG_LINES.txt | a8eccea39379023ab9644513a70bd2f57db764cf1394a1c3274160478b1e1b22
C39 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched_s02\ev\PROCESS.txt | 262aeb85da9941c9c697a3616642912d04b51999735b5c04f9007bc270d1e6e9
C40 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched_s02\ev\CALL.txt | 0da41588ab6c6ec629f6fdab16f9860fcd71eaa3c191a603ee3b51b675d204ac
C41 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched_s02\ev\EXIT | d86f30b423e03377af9d547e4e741621568e884b641a3d782e5f0da87d874ba8
C42 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched_s02\ev\GATE.txt | bc9c8fa66866bc249239624a302f8083f76a5d6b021fcf27d7e3c09fbb0c72ad
C43 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched_s02\ev\BEFORE.txt | b1e2e4a4a9d3f37216091b3d25de2e07ffc5a73d8c6a96b0f035399cbbb9a2d2
C44 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched_s02\ev\DURING.txt | 0874a3da6580d6df6f6e3c485078f428e31b0c53498e53627a2cfa9f85f9d497
C45 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched_s02\ev\EVIDENCE_CHECK.txt | aa4478d0a37fcd967300192cbc1f0718e47d60d7937514bbc3fa98c27b0656de
C46 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\P9_CASES_r2.txt | dca3c3cbb194c0e6806a873b2f9ebe6ad9c8850570dcf23c2ea27c4c1832682b
C47 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\P9_REHEARSE_r2.txt | 1450b649a475b89173675e8fc80089ee0b57f3c35dbd908547755f16083d5f0f
C48 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\P9_CLOSE_r2.txt | 0ff18b784628cb83ad8ed0cc4fdb0a5d1ae57f9822c5f249f065333ad1895057
C49 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\results\v4\rehearsal_v4\REHEARSAL_child_dead_fallback_k1_label_fails_log_release.json | ec1d3088b0194e8dfba7517de95c6a94921892a578f7771ec17dc02d62378042
C50 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\call_rehearsal.sh | 6264d87d6b2f624bf8669c50058362e8360895b53faa5d4ead2bba305d98e6d6
C51 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\make_release_rehearsal.py | 65d9816464293188193e9be2e8118a53c12a18bd01899b098178dc4f68b1a1b1
C52 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\verify_release.py | ad726a17da8cb4de2523c7122d9ee0bba0a8d11fa46c7d229606856be8e59fef
C53 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\fill_ruling_sha.py | 184a1e9a8f7461408396e24e394d192f04713b396835195540e1e5d14e3067a7
C54 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\chain_s02.sh | b3c01aa6289af2a1bdd504b6e01ccb91fc31435a10065564cce5fb74f715eeb7
C55 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\t_gate.sh | 4638a6ef40e8756fb65ada690f2629b338db18ae7f3e48f440cff6c3d46ff740
C56 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\t_evidence.sh | 75f98887abc19274914c96a7a07932e09f6481afd7cf4cfea304f790f2c3602d
C57 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\check_release.py | a9720638e2f4ca6f55aa52dbbe575fe9c218e983435fbcfdcab23f9b9f3c4387
C58 | sha | T5\cl1158_walk_r2_and_approval_multiobj_womd_launcher\codex_review\identity.py | 43181659ce16ebf68dd93b31208424be287175f212cf7d4b0e3bed066325b587
C59 | sha | T5\cl1158_walk_r2_and_approval_multiobj_womd_launcher\codex_review\records\identity.txt | 4cb672b82bae784e591ede4430c6801020bb150ea5e8270c97a958ed8f5451e6
C60 | sha | T5\cl1158_walk_r2_and_approval_multiobj_womd_launcher\codex_review\sources.py | 5b3972d84df0277b256021911dd4cbbeb5ada9c1fd961b4ec0ff0ce7c20929f1
C61 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_free.py | f6981a60cd3001f9844afb2eaf1f2ebdba45a3e3b01243d340cae4cf388b098b
C62 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\code\cl1005_core.py | 4bd5962d8070742bd8bf9eb389ae7df68d7370163b019cf241fd49084a8abae4
C63 | sha | T5\cl1158_walk_r2_and_approval_multiobj_womd_launcher\codex_review\records\sources.txt | 70641361b01605c1e70b241257066802f7404f7af1d29d78d1605920e411433c
C64 | sha | T5\cl1158_walk_r2_and_approval_multiobj_womd_launcher\codex_review\scan.py | 5b07faa9a602194810ea3c3a136005905d548aaacfeb5b6cf100a01570185bb4
C65 | sha | T5\cl1158_walk_r2_and_approval_multiobj_womd_launcher\codex_review\records\scan.txt | d930262453129c1e9b8ff6efd1cc084e8aa0ace5502508a117f5aea4cf0de7b6
C66 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched_s02\ev\AFTER.txt | 24b9e2c3002518c8052727130e8da66fd1a5628a0efaa2f4a986bc5b1720fbf7
C67 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched_s02\ev\FILES.txt | 2be9f6a362fec38322dfe561f49a20392fa70cfdae5c70776a4a06229748ac6b
C68 | sha | T5\cl1158_walk_r2_and_approval_multiobj_womd_launcher\codex_review\CLAIMS_REVIEW_CL1158_MULTIOBJ_WOMD_WALK_R2.txt | 53e8e983aba4014d5a67c14892d217c1e12a123905c311126f2f7309d580f5d1
N01 | nocode | 本人独立判断、会话背景与交回范围说明
```
