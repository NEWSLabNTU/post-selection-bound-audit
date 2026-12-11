# CL819 独立终审意见 · 修订 03 → 修订 09 r1

Tier 1 - 若错误接收，正式运行可能耗去不可补开的开发集访问。可在发行批准前修订并复审。
Action: read-only

**判定：REVISE，暂缓发行批准。** 两个可以分别发生的故障都可能损失一个已使用的名额：A 角色为可选产物积累数据时失败，以及子进程在持久回执之后、进程间传递结束之前退出。B3 r2 还缺少能证明其他入口已经退出日志临界区的交接。登记计算未见变更。这些都是根据源码和条文推出的可达情形，本次正式访问消耗为 0。[C02][C03][C04][C10][C16]

下文“03”和“09”分别指派发第 2A 节两棵树。行号均为原文件行号。同名文件省略一次文件名。G 加数字表示派发 claims 中相应编号的原件，全文行号副本在 records/C编号.txt。新增的包外程序没有 03 同名基线，以下给出继承的调用点或前版条文。严重度依派发定义；“消耗”按触发该情形时的名额计算。[C01][C20]

## 1　全部差异及其依据

十组文件均作了逐字节比较。analysis、constructed、两个 vendor 文件相同。其余六个文件有 80 个连续差异区块；records/code.diff 是完整差异，records/hunks.txt 给出每块的新旧行号、函数和插入位置。下表把同一性质的块合并，行号跨过的未改代码可由 diff 区分。G19→G20→G21→G05 是继承的冻结链；G16、G17、G18 是科学口径。G22–G33 是改动授权，G36 和 G15 是两项负责人裁定。[C01][C20]

| 文件与函数或键 | 03 行 | 09 行 | 条款与判定 |
|---|---:|---:|---|
| controller 模块导入，receipt_entry、existing_receipt、pending_directory、append_receipt、durable_local_record、recover_pending_append | 7–15、49–65 | 7–16、51–186 | G22 T2/T3/T8；G23 §1.1–3；G24 项12。固定根、原字节前缀、时间、编号及幂等应答。[C01] |
| controller 的 receipt_text、append_success | 79、87、194–203 | 200、208、315–324 | G22 T8 换版本标识；G23 §1.4 与 G33 R3 分别说明约简文件与可选文件处置。[C01][C02] |
| controller 的 fetch_reports、inspect_journal、preflight_log_guard、local_record、short_command、ShortConnections、acknowledge_snapshot | 156–165、210–213，原流式回调 267–282 | 277–286、331–405、421–508 | G22 T2–T5，G23 §1.1–3，G24 项13。预检只读、断线后对账、区分未确认与已确认。[C01] |
| controller 的 bounded_evidence 与连接证据名 | 243–245 | 406–418、426–442、545–553 | G29 问题1（规范根下最长路径）；G29 第17行允许传输记账变更。[C01] |
| controller.main 参数、配置、包根、访问前后检查、轮询、接回、接续、发布 | 216–302 | 511–650 | G22 T1–T6/T8，G23 §1.1、7、应答超时条，G24 项13，G25 项3；报告返回值的例外见孤儿表。[C01][C09] |
| preflight.module_identity；TrainingEpochPause、training_process_present、training_epoch_check | 265–295、305–343 | 265–296、308–375 | G22 T5/T7、G23 §1.5、G24 项14/18。恢复导入路径符合 G29 第17行的工程范围，未见单独指名本函数的条款。[C01] |
| preflight_journal、run_preflight、save_check/step、e/h 新尝试、i/j 回执、历史报告、rehearsal_worker | 347–430、519 | 378–509、598–599 | G22 T2/T5，G23 §1.7–8 和应答超时条，G24 项16，G29 问题2。运行身份、步骤缓存、合成根和超时分类。[C01][C06] |
| roles.search | 193–231 | 193–236 | G15 项1–3、G33 R1。八个份额保留原 q 顺序与各窗起点；收集失败的边界见 M1。[C02] |
| runtime.authenticated | 73 | 73 | G22 范围第36行、T8，改被核对的部署 tar 名。[C01] |
| truth 的导入、document_bytes、atomic_bytes/record、optional_record、replace_report、persist/recover_role_result | 3–15、98、274–275 | 3–128、767–775、1080–1084 | G22 T2/T5，G23 §1.1/4/7，G29 问题2。持久发布、标量白名单、DATA/WORK 分离、保存历史。[C01][C03] |
| truth 的 process_identity/paths/metadata、same_process、group_present、transport_config、run_directory/identity、reject_incomplete_open、startup_lock、reconcile_launch、starter_present、no_role_attempt、continuation_eligible、reconcile_accesses | 15 附近新增；旧入口 179–194 | 133–371 | G22 T1–T6，G23 §1.1/2/6/7，G24 项14。进程所有权、分代、先对账后判断接续。[C01] |
| truth 的 AcknowledgementTimeout、RunSession、FileJournal、validate_ack、detached_argv、transport_operation、remote_journal、main | 274–297；15 附近新增 | 374–604、1088–1127 | G22 T1–T6；G23 启动和超时条；G24 项16。实际默认入口另见第4节。[C01][C05][C06] |
| truth 的 persist_raw_gains、run_role、interrupted_receipt | 44–98、129–144 | 634–775、807–833 | G33 R2，G15 项1–3；G23 §1.2/4、G29 问题2、G36。完整或残缺打开标记决定物理打开已知与否。[C01][C02][C03] |
| truth 的 cross_output_verified、cross_transaction、run_truth_stage 及内部 run | 179–228、266–269 | 868–1084 | G22 T5；G23 §1.1/4/7/9；G32 §2。采纳已验证的完整包装结果，保存不完整目录，恢复父进程路径，取回已完成角色的标量。[C01][C03] |
| config 的 access_authorities 与 transport | 220 后、250 后 | 221–232、263–268 | G22 T8 明列两项依据，T6 明列 30 秒、60 秒、24 小时、60 秒。原有数值键未改。[C01][C20] |

**孤儿改动表**（区分行为依据与大类工程授权）。[C01]

| 03 → 09 | 未找到的依据 | 后果 |
|---|---|---|
| controller 299–302 → 623–645 | G22 T3/T4 支持取回和接回，未找到授权去掉“期望报告缺失则返回失败”这一语义的条款。 | O1/M4。终端返回 0 就可能掩盖发布缺失。[C09] |
| preflight.module_identity 265–295 → 265–296 | G29 有一般工程授权；G32 §2 明指 truth 阶段。点名管辖文本未给这个预检函数自身的改动缘由。 | NOTE。成功执行到末尾时恢复原路径，0 次；不把它归为 G32 的指令。[C01] |

## 2　哪些路径会白花访问

**M1 · MUST · 可选收益收集失败会使登记结果失效。** 03 roles 211–230、truth 44–98 → 09 roles 211–235、truth 739–751、767–774。打开并取得第一扇窗后，先保留 gains，再扩展 offsets，然后才约简。若列表扩展抛 MemoryError，search 未返回，外层保留 stopped，原本可算的登记结果也无法交付。写 NPZ 时捕获异常覆盖不到这一处。G15 项2、G33 R1/R2 所需性质是可选留存降级时仍完成必需约简。触发角色消耗 1 次。[C02][C03]

**M2 · MUST · 已提交的 completed 回执会被进程退出码推翻。** 03 truth 98–119 → 09 truth 769–775、779–796、807–811、1017–1028、325–339。约简载荷、引用、actual 均已持久化后，子进程在管道发送前异常退出。父进程收到 EOF，从 actual 取回 completed，却因非零退出把内存回执改为 stopped；桌面追加这个版本，接续又拒绝已公布的 stopped 回执。可靠载荷与权威日志给同一角色两个结论。应由已提交且经身份/摘要核对的结果决定处置；处置过程须保留退出证据且不重开。触发角色已消耗 1 次。[C03][C04]

**M3 · MUST · 可在访问前发现的正式输入问题留到 A1 之后。** 03 roles 54–60、137–158、193–231 → 09 roles 54–60、137–158、211–235。举例：正式窗口表某个正 L 窗的 J_S0_mm 缺失或无法转成数，窗口数、支撑、scorable 和文件摘要均可能通过（例如批准的表本身就有该问题）。A 在 get 之后才取该字段转 float。预检 d 的两侧是用合成教师现算的值，未在该处解析这个历史字段；h 的合成原表也替代了正式基准。应把已绑定原表的字段存在性、可解析性和有限性在访问前核实；与真值的数值相等仍然在访问内核。静态反例不说明实际 CSV 有坏值。触发时 1 次。[C07][C21]

**单开、窗口和输出边界 · NOTE。** 03/09 runtime 118–193；03 roles 193–298 → 09 roles 193–303。包装器拒绝同角色第二次 acquire、重复或计划外的 wid；finish 要求预期集合全部出现。A 读正 L 窗，B/C 读全窗；C 的描述入口替换同一 scoring 模块的工厂，finally 恢复。计数证明范围是经该包装器的构造和 get。真实 HDF5 组到 window_id 的语义映射仍取决于已绑构造器及缓存。真实 H5 内容不应提前散列。未完成的打开与有意图但打开情况未知者保留证据，不补开；不确定访问按 G36 占 1 个名额，物理数仍未知。[C05][C07][C22]

03 roles 245–312 → 09 roles 250–317；vendor/cl168_cross 两树 103–105、320–368。CL152 在边界动作及最优替换切换组计数 ≤4 时挡住后续描述写入；CL168 用其实际处理函数取有效 rho 和两个非弃权方向的计数，再与绑定区间比。G05:188 记载 v2 三个区间均为 [6,2455]。候选新增的持久化白名单、NPZ 字段不含坐标、逐帧向量或小格分位数；外部 CL152 写表实现不在十文件差异内。前置拒绝本身消耗 0 次；其输入可能来自已使用的 B 角色。[C07][C08][C23]

## 3　登记计算与次序

**NOTE。** 03/09 analysis 21–69、86–150、169–214、337 起；03 roles 193–231 → 09 roles 193–236；03 truth 216–229 → 09 truth 1031–1045。两种搜索幅度均为 0.1、0.3、1、3 m，N2 为 0.01、0.1 m。正幅预测沿用既有产物；本差异没有改变随机流、动作枚举、打分、约简、三级聚合、配对日重抽、阈值或论文判读句。新增收集引用的正是交给 reduce_draws 的原数组。登记次序仍为 A1、A2、A3，再按种子和幅度依次 B1/C1 … B6/C6；每对后接无真值的 CL168。三次加十二次。逐次收益及 D1–D5 是额外描述，不参与分类。结论限于代码差异；未据此声称跑出了真实数值。[C01][C02][C05][C08][C16]

## 4　演练没有覆盖的生产分支

**默认入口与工厂 · NOTE。** 03 truth 179–201、44–73 → 09 truth 520–529、560–571、951–989、711–745、1105–1123；两树 roles 13–39。RPC 建同一身份并把参数传给分离解释器，truth_run_01 与 config 的 work/run 拼接一致。默认父进程在首次开访前核 run 路径、dev、解释器、分析模块位置、绑定文件/清单、三个种子的 roster、输入出处和容量。每个 spawn 子进程重新认证、装入正式 Roles，并核 scoring、scorer、reference_predictors 等解析位置。G32 的路径恢复在 cross 的 finally 及下一次 spawn 前都存在。未发现这些路径常量间的确定性错配。目录权限、外部模块实物、动态导入及真实输入的可用性是现场前提。[C05][C07][C20]

**A1 整文件身份 · NOTE。** 03/09 runtime 135–174；03 truth 69 附近 → 09 truth 736–741。真实分支在同一个已打开句柄上取得 VFD handle，fstat 定大小，再用 pread 按偏移读到该大小，短读或 SHA 不合即停。不会为散列重新打开文件或挪动共享偏移。预检 e 在自行创建的小 H5 上确实走过此段；G38:84–88 的全规模 N 用 synthetic_identity。一个 Linux 可用的普通文件描述符、读取期间内容稳定及绑定摘要正确是成功条件。实际驱动不提供此类 fd、内容不同或读失败，A1 已耗 1 次。G32 明确接受只在首次打开时核内容；启动前大小/mtime 对照属于另一项证据。[C05][C21]

**S1 · SHOULD · 生产分离命令未显式建立 BE7。** 03 controller 284–288 → 09 controller 451–458、truth 520–529、566–570。实际命令设置单线程和 nice 19；没有显式设置或验证 G31 项4、G32 第70行、G14 第31行所需的 best-effort 7。若 SSH 服务已有正确的继承策略，实际值可能合规；N 的包外驱动优先级不足以证明正式入口。开访前可核，0 次。[C05][C24]

**S2 · SHOULD · 预检 i 在默认脚本入口会误判真正的应答超时。** 03 preflight 358–430、truth 282–297 → 09 preflight 389、429–430、484、494–499；truth 374、439、492、521、1116–1120。文件作为脚本启动时 FileJournal 属于 __main__；run_preflight 另以模块名导入 AcknowledgementTimeout。两次定义的类身份不同。真正到期时，外层可写 ack_timeout，但 i.json 被记为普通失败；后续 step 拒绝复用这项。G24 项16 要求两处识别同一超时。预检上的反例消耗 0 次。[C05][C06]

## 5　发行、安装、启动与中断

**M4 · MUST · 成功返回可以缺最终报告。** 03 controller 299–302 → 09 controller 277–309、623–645。远端有 rc=0 的终态，但取回列表缺预期报告时，fetch 可以正常返回空映射。主程序只在缺 terminal 时重算 complete，跳过 publication 后仍返回 0。若此前 15 条已记，不能靠新跑 15 次取得报告；结束信号的生成者必须独立核实已发布报告和条目。终态与报告不一致须作为可对账的失败处理。触发可发生在 15 次已消耗之后。[C09][C10]

**构建、独立核对与安装 · NOTE。** G34 原版、G35 修订08 → G14:36–104、207–313、417–492、495–531；builder 11–86、verifier 14–70（03 部署树没有这两个修订04发行入口）。候选 TASK、输出目录、首次提取根及安装断言彼此吻合。构建依序校验审批/快照/工具/v2，生成 manifest、tar、带实际签署时刻的冻结、v3，再交独立核对器按成员与字节比对。安装核六目标原状、暂存字节、固定 verifier，再在每次 rename 前持久记 intent；恢复按原件的位置与摘要纠正写到一半的移动。安装后的 verifier 对规范树核验，不再提取。所有步骤均在访问前，0 次。[C11][C12]

**S3 · SHOULD · 构建留下半截冻结时程序缺少处置分支。** G34/G35 的发行序列 → G14:72–83；builder 46–53、66–86。输出根独占创建，冻结文件可能先于 v3 和 RELEASE_INPUTS 落盘；断在中间，原命令不能在固定目录接着跑。草稿要求停、保留旧件，但未规定如何确认已生成冻结的处置。两条 PowerShell 原生命令间还缺首条退出码闸；同一 extract-new 命令若由第二位操作员在已提取目录再跑，也会在独占创建处停。需区分首次创建和对既有树的复核。若安装在建 history 前因错误 SHA/缺工具失败，规定的恢复入口本身要求该 history 存在（G14:216、256、261、420）；应有“生产六目标未动”的处置。上述各情形消耗 0 次。[C11][C12]

**S4 · SHOULD · 独立核对依赖解释器保留断言。** G14:77–81、499–500、528；verifier 14–71。审批、tar、freeze、v3、提取及安装树的关键比较写成 assert；命令的 -B 仅控制字节码写入。在优化模式下关键比较不执行，尾部仍可打印 passed。正式核对须建立断言有效的证据。0 次。[C11][C12]

**P8 与 B2 · NOTE。** G14:7–14、26–30、503–525；03 controller 210–213、243–249 → 09 controller 331–359、570–583。P8 规定每次正式启动或接续前先 nvidia-smi，再用绑定解释器取得路径、三项版本、时区时间和独立本机记录；查询失败或版本不符即停。两份 P8 脚本只在草稿中列名/摘要，本次核到合同层。B2 随 G41:13 更新为启动前现读末个编号，仍须绑定与本次相符的 access_start、日志字节和时刻。新 B3 的 LOG_BEFORE 字段只有时间/大小/SHA，单凭它不能证明末号；不能让旧预检末号悄然代替本次读数。0 次。[C10][C11][C12]

## 6　B3 信号、在途访问与退出

**M5 · MUST · 信号判定与打开之间有空档。** 03/09 controller 23–38；03 controller 49–65 → 09 controller 61–79、96–122；G41:8–15、57–72。一个开访前入口先读到空闲，然后 CL286 发布 RUNNING，下一刻该入口才打开日志或 H5。它即使在 60 秒内关日志，也可能在信号存在时开始访问。若先写开访条目再等待，途中已记为开访却还未打开的状态亦无对应处置。120 秒宽限能在硬时限成立时排空已准入的日志句柄，不能证明信号存续期零打开；两次相同摘要也看不到只读打开。反过来，信号出现前确已打开 H5 的访问可正常结束，读后条目带原事件时间排队。需要让准入和信号交接具有明确顺序，涵盖读者、已经准入但尚未打开的入口、队列重放及随后 attempt。冲突若引发未编号尾项插入，会使 existing_receipt 的整段相等检查失败，阻断既有应答；触发时可能已有 1 次或更多访问。[C10][C13]

**M6 · MUST · ENDED 的存在不足以证明结束。** 两树对应是 controller 旧 267–302、新 465–508、623–645；标记本身为 G41:19–62 的包外新增。判定按 ENDED 路径是否存在，格式错误的 RUNNING 会关闸，却没有对残缺、错 attempt、错身份或缺终止裁定的 ENDED 做同等验证。独占创建与 fsync 之间即可看见空文件；桌面崩溃后，其他线可能永久把残缺结束回执当成有效。terminated 的释放还需要确认原进程、待记访问和应答已处置，否则恢复的控制端与队列重放会再次争用日志。一次合规完成后写坏 ENDED 并不证明那次仍活着，但已丧失条目清单及日志摘要的可核证结束证据。0 至已耗 15 次，取决于中断位置。[C09][C10][C13]

**S5 · SHOULD · 队列有人工终止出口，但等待没有上限。** G41:57–71；03/09 控制端同上。P8 在立信号后失败、静默检查异常、启动前桌面掉电，均可留下 RUNNING；如无人提交终止裁定，其他线可无限等待。不能按文件年龄自动释放。应明确未启动、已运行失联、待接续三种状态的责任人、复核触发及终结证据。成功追加后、队列标记前崩溃的重放也须能识别原事件；“不重复”是规定的性质，尚无各线实现证据。该等待可在 0 次时发生。P6 沿用 G37 的有条件接收；报告可写守卫覆盖内未观察到打开，不能写实测为零。G41:84 的正式运行过去式须待实际运行证据形成后使用。[C10][C13][C17]

## 7　补充说明 04 与实际写入

**NOTE · 字段与定义可对齐。** 03 roles 193–231、truth 44–98 → 09 roles 193–236、truth 634–708、767–775。正 L 的窗口按 UTF-8 ID 排列，每个方法/幅度各有 float64 gains 和 int64 offsets；offsets 有窗数加一项，末项为总抽数。metadata 记录角色、模型种子、方法、幅度及序号、单位、两个身份摘要；q 是该窗切片内从零开始的行号。03/09 analysis 21–69 可据此重算 P、带符号 mean、worst、P32。D1 用 N1 的槽内抽样和 N1b 的整窗抽样，外接已交付的同窗集 H^(b)；D2 连回 H_w；D3 的 N1 槽由 q 整除 L 后加一；D4 以 wid、方法、幅度、q 跨种子配对；D5 按 G16:44–47 用**全体 2,915 窗中的原始 w**重建角度，不能用 NPZ 中正 L 窗的行序作 w。正式 roster、H、跨表动作和历史预算曲线仍是分析输入。可选产物缺失时按 G42:22 披露该种子。此项审查消耗 0 次。[C02][C08][C14][C16]

**D3 的列和索引。** G42:30、57–58 引用生成器将 best_swap 写为完整单窗动作数组的零基行，将 o_slot 写入同窗动作行。独立的、逐字节相同的 vendor/cl168_cross.py 两树 52、155、168–183、194–206 确实消费 o_slot，并把排序后最优交换映回整组原始行号再核 windows.best_swap。因此源代码合同支持这两列，应在 H_w>0 的同窗全部动作中索引，不能在只保留替换的子表中再次索引。三颗种子的实物 CSV 表头及逐行兑现未在本次授权范围观测；这两种证据层级不混用。[C08][C14]

**S6 · SHOULD · 文件完整性跨掉电仍有缺口。** 03 truth 98 → 09 truth 693–700、769–774、999–1007。NPZ 本体经 fsync 后 rename，但新目录项未同步；相比之下持久回执发布会同步父目录。掉电后可能出现回执记 written 而 NPZ 路径丢失。接续只验证约简引用与 products，未把 A 的可选 NPZ 由回执再核一次。应按可选产物的真实状态披露，不能让缺件作废既有登记结果。若触发，该 A 已耗 1 次。[C03][C08]

## 8　尚缺的事实与证据边界

- 现场解释器、VFD、真实文件同一性、大小/mtime、容量、挂载、优先级及生产导入链未在本次实测。A1 散列是登记允许的首次物理打开的一部分。[C05][C21][C24]
- 三套正式 CSV 的实物表头、完整 roster 与历史 H^(b) 表没有被打开。G42 的生成代码引句及 vendor 的消费路径支持格式结论；它们无法代替实物逐种子核验。[C08][C14]
- 各线的信号读取、开访准入、队列持久化/去重、结束标记发布程序及带工具摘要的确认，均未作为本派发的复审对象。P8 驱动/查询正文、B2 当次读数、安装根已有工具状态、正式审批/冻结/部署、启动裁定与成功报告也不能由草稿补出。[C10][C11][C12][C13]
- 已给 G37 的 P1–P5 有条件接收照记，P6 保持证据限制。未再演练。无须扩大读取范围即可作出本次 REVISE；上述待核项均不据以放行。[C17]

### 核对与工具范围

第 0 步结果、前后脚本摘要、原始全差异、逐行证据和工具调用记录均保存在本目录 records。输入清单在 review_inputs.py；review_sources.py 的编号副本保留原文件相对路径和原文行号。输入角色：G05、G15–G37 是规格、冻结和授权链；G14/G41/G42 及两棵树是被审对象；G02/G03/G38/G39 支持登记与演练边界；G01/G40 是流程依据。受保护数据、真实日志、外部脚本及中间候选树未检索。范围审计按本会话自己的工具输入计数，子代理 0，远端调用 0。脚本只作本机静态读取与审查附件写入。[C01][C18][C20]

步骤说明：先保存并钉住第 0 步脚本和逐行清点脚本；问题 1–8 的显式正例/反例表在逐行清点后、决定性引文提取前才单独落盘。因此该计划的摘要仅能证明它早于引文提取，不能当作早于首次清点的预登记。未把技术核对的 PASS 用作候选代码的通过判定。[C18][C19]

```claims
C01 | output | cl819_cl286_rev09_final_review/records/decision_evidence.txt | regex ^inventory hunks 80$ | exactly 1
C02 | output | cl819_cl286_rev09_final_review/records/decision_evidence.txt | regex raw\['chunks'\]\.append\(gains\) | exactly 1
C03 | output | cl819_cl286_rev09_final_review/records/decision_evidence.txt | regex atomic_record\(Path\(run_dir\).*actual\.json | exactly 1
C04 | output | cl819_cl286_rev09_final_review/records/decision_evidence.txt | regex receipt\.update\(status='stopped', child_exitcode= | exactly 1
C05 | output | cl819_cl286_rev09_final_review/records/decision_evidence.txt | regex fd = self\.underlying\.f\.id\.get_vfd_handle\(\) | exactly 1
C06 | output | cl819_cl286_rev09_final_review/records/decision_evidence.txt | regex timed_out = current == 'i' and isinstance\(exc, AcknowledgementTimeout\) | exactly 1
C07 | output | cl819_cl286_rev09_final_review/records/decision_evidence.txt | regex score\[0\] - float\(w\['J_S0_mm'\]\) | exactly 1
C08 | output | cl819_cl286_rev09_final_review/records/decision_evidence.txt | regex int\(swap\[a_star\]\) != int\(w\['best_swap'\]\) | exactly 1
C09 | output | cl819_cl286_rev09_final_review/records/decision_evidence.txt | regex ^publication new_cl286_controller.py 645\s+return rc$ | exactly 1
C10 | line | cl819_cl286_rev09_final_review/records/C41.txt | 22 | contains "RUNNING.json"
C11 | line | cl819_cl286_rev09_final_review/records/C14.txt | 15 | contains "--query-sha"
C12 | line | cl819_cl286_rev09_final_review/records/release_revision01.py.txt | 49 | contains "exist_ok=False"
C13 | line | cl819_cl286_rev09_final_review/records/C41.txt | 63 | contains "terminated"
C14 | line | cl819_cl286_rev09_final_review/records/C42.txt | 58 | contains "np.flatnonzero(k == A_REP)"
C16 | line | cl819_cl286_rev09_final_review/records/C05.txt | 259 | contains "N1/N1b amplitudes 0.1/0.3/1.0/3.0 m"
C17 | line | cl819_cl286_rev09_final_review/records/C37.txt | 10 | contains "P6 维持 UNKNOWN"
C18 | sha | cl819_cl286_rev09_final_review/review_sources.py | 47ec4bda1c07599857a23db78f2a7e72de5b587ba0c54b3c1a220cf84b507695
C19 | sha | cl819_cl286_rev09_final_review/STATIC_REVIEW_PLAN.md | 6f4599293e46d1a9e4cdf2c2fa35fa55e6eba54a3b2ee4299a738335a85d8b35
C20 | sha | cl819_cl286_rev09_final_review/DISPATCH_CODEX_FINAL_DIFF_REVIEW_REV09_r2.md | 57fbfecbfc33ca82ae60968a8f53a19451786209e1f4007913162ca2df4ea3a7
C21 | line | cl819_cl286_rev09_final_review/records/new_cl286_preflight.py.txt | 234 | contains "roles.SC.score_window"
C22 | line | cl819_cl286_rev09_final_review/records/C36.txt | 17 | contains "不补开"
C23 | line | cl819_cl286_rev09_final_review/records/C05.txt | 189 | contains "[6,2455]"
C24 | line | cl819_cl286_rev09_final_review/records/C31.txt | 15 | contains "ionice -c2 -n7"
```
