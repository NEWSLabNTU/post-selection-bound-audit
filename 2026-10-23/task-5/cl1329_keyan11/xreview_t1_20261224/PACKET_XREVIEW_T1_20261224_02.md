# 跨家族复核：NDPNet T1 首读——找出花费之后才会出错、而我们没走过的步骤

你是另一家族的独立复核者。下面附了一次一次性真值读取（T1 首读）的走查表、证据清单、放行件三份定稿候选，以及这次运行实际加载的全部代码。**只问一件事：找出花费之后才会出错、而我们还没走过的步骤。** 别的不用评。

## 一　读材料之前要知道的

1. **什么叫花费。** 正式运行分三颗依次跑（20261006、20261007、20261008）。每颗在建真值来源之前，原端先往日志提交一条 `reserve-<颗>` 记录（附件 B 的 t1_site.py 295–310 行，提交在 300 行）。这条写下，这一颗唯一的一次真值读取就算用掉，之后无论成败都不能再读。第一颗 reserve 之前停下，只丢时间。**第一颗 reserve 之后发生的任何失败都算“花费之后”**，包括第二、第三颗在它们自己 reserve 之前的检查失败（因为那时第一颗已经读过），也包括三颗都读完以后合并、写表、写结果时的失败。
2. **运行顺序（简述，详见走查表第一节）。** 外层 t1_outer.py 起 t1_run.py；t1_run 做平台、会话、放行件、数值清单、S5 投影回执等检查，--dry 到这里打印后退出、不写日志；正式时写 environment.json、开日志 begin、绑定、过 adapter；然后逐颗：reserve → 建真值来源（FormalTruth.plan）→ 读场景（read_world、stream）→ 读本主表拟合与评分 → 先封（seal37，策略训练之前）→ 策略对照训练（policies，8 线程，全步数）→ 写受限目录 → accepted；三颗后合并（joint）、主表、补充表、result.json，外层写 exit.json。
3. **我们已经走过的。** 都在同一台服务器、同一个解释器、同一份代码上：
   - 演练 r01–r10：用演练号、真实的无标签输入、**合成真值**，经真实的起跑路径整链跑；策略训练只跑短步数。r08 是带先封的整链（三颗都封上、比对相同）；r10 是用正式工具包 kit05、写死的 8 个核、32 GiB 的一次空跑（--dry），算出的数值清单摘要与批定值相同。
   - 第 10a 步检查：用 kit05 原样的 t1_site.py、真实名册和缓存，走正式真值来源的计划；定位文件换成了替身（附件 C2 chk10a_01.py 5–7 行），12 个必须不通过的改动都停在预定那一行。
   - S5 正控：同一份读本包在真实标签上跑完 107 组（这是读本主表和投影代码在真标签上的覆盖；T1 专有的原端代码 t1_*.py、seal37、flags31、fde33、win35、accept30 不在其中）。
   - 另一模型 DenseTNT 的 T1 首读已经在同一台服务器、同一解释器、同一份定位文件上完成；它的真值来源代码（附件 C1 provider24.py）与我们的 t1_site.py 对应段落几乎逐字相同。这只是旁证。
4. **我们自己知道还没走过的（不用再报这几条，除非你看到我们对它们的理解有错）：**
   - t1_site.py 159 行打开真定位文件、162–164 行解析真字节、165 行和 181–185 行（10a 只在替身上走过）；
   - 读真场景（read_world、stream）；
   - 全步数、8 线程的策略训练（演练只跑短步数）；
   - 正式模式下的 t1_run 分支（正式号、放行件摘要、正式外部字段）——第一次走是正式起跑前那一次 --dry，它不花费；
   - 正式日志、正式根目录下的写入（演练写在演练根目录）。
5. **材料里改过的地方。** 服务器地址、服务器主机名、服务器上的账户目录、本机用户目录在附件里换成了占位符（`<HOST-IP>`、`<HOST-NAME-…>`、`<HOME>`、`<EVO>`、`<USER>`、`<PC-HOME>`）；路径别的部分没动。真实文件里这些是绝对路径。三份定稿候选末尾的 claims 块是我们自己的引用核对（每条指向本机文件的某一行），你可以用它对照代码行号，但不必核。
6. 附件 B、C 的代码每行前面加了行号（`行号| `），行号就是真实文件的行号。

## 二　要的回答

每条发现一段，格式：

- **编号**；**位置**：文件:行（可以多处）；
- **花费之后怎样出错**：具体机制——什么输入或状态、走到哪一行、抛什么或写错什么；
- **为什么我们没走过**：对照走查表的哪一行、哪次演练，说明演练和正式运行在这一点上哪里不同（例如：合成真值与真值的差别、短步数与全步数、演练根目录与正式根目录、第一颗与第二、三颗、单颗与三颗合并）；
- **花费之前不读标签能怎样查**（如果能）；
- **后果**：丢一颗的读取 / 丢整次 / 只丢一项证据 / 只是事后能补；
- **把握**：确定（能从代码行直接看出）/ 可能（依赖你看不到的数据或环境）。

只报你能指到代码行的。没把握的放在最后一节“推测”，标明推测。花费之前就会停下、不花费的问题不要报（第一点说的例外除外）。不需要风格、重构、一般性建议或对科学设计的评论。如果你认为某个“我们自己知道还没走过的”步骤风险比我们想的大，可以单独说，但要给出代码依据。

最后用一两句话说：在你看来，花费之后最可能出错的是哪一步。

## 三　附件

- A1 走查表定稿候选；A2 证据清单定稿候选；A3 放行件定稿候选
- B 正式工具包 kit05（原端代码，全部）
- C1 DenseTNT 的真值来源代码 provider24.py（旁证）；C2 第 10a 步检查程序 chk10a_01.py；C3 起是读本包里 T1 在花费前后会执行的模块（含策略训练核心和拟合核心）
- 读本包里其余模块没附全文，只在最后一个附件里列出路径和 SHA-256。它们与 S5 正控用的是同一份包里的同一字节，S5 在真实标签上跑完了 107 组；其中哪些函数在 S5 里执行过，我们没有逐个核。若某条发现取决于其中某一份，请写明，我们来核。

每个附件以单独一行 `===== 附件 …… =====` 开头，标明文件、SHA-256 和行数。

===== 附件 A1：cl1329_keyan11/ndp_t1_prelaunch/WALK_NDP_T1_FINAL01_20261224.md（走查表定稿候选；SHA-256 5d7e621925e712416f9a8272fc2a7273cc55c43284631725d59f3794d004dc5d；241 行）=====

# NDPNet T1 首读走查表（定稿候选 01）

Tier 3 - 若有错，T1 的一次性真值读取可能在花掉之后失败，或读完才发现缺一项；首读批准之前都能改正 [N01]。
Action: none

科研（11），Claude Code，写于 2026-12-24 13:33，台北时间。照统筹 12-24 验收第 2 条 [C01]。**这是定稿候选，不是放行，也不是首读批准。** 没有读真数据；241 上只跑了演练（自造真值，读数不看）和不读标签的检查。

**本稿取代草稿 03（WALK_NDP_T1_DRAFT03_20261224.md，见 [C02]），并经它取代草稿 02、01。** 三稿是逐层改行的；本稿并成一张完整的表，行号一律按 kit05 现行的文件重核。新并进两处：r10 在写死的 8 个核上的空跑实测 [C03]；第 10a 步在真实无标签输入上的检查 [C04]。

**简称。** R = t1_run.py（r7）；S = t1_site.py；E = entry37.py；O = t1_outer.py；P = seal37.py；以上都在 T1 工具包 kit05 里，清单 ad788ba1… [C05]。M = p01 读本包里 cl1257_main/main.py；p01 包清单 4ec1182a… [C06]。演练：r03、r04（12-23 晚，kit03，策略短步数 1、2、3）；r07（12-24，kit04，带先封，先封被 seal36 全拒）；r08（12-24，kit05，带先封，验收七行全过）[C07]；r10（12-24，kit05，只空跑，写死的 8 个核）[C03]。

## 一　走查表

| 步 | 做什么（进程，文件:行） | 读什么 | 留给下一步 | 会在哪里失败；花费前还是后 | 失败丢什么 | 哪次跑过 |
|---|---|---|---|---|---|---|
| 0 | 起跑前，241 上的外层启动方：只读核起跑条件（S5 已收货并经统筹验收；MTR 各进程允许用的核与这 8 个核没有交集；/home 剩余不低于 20 GiB、可用内存不低于 40 GiB）[C08][C09]；建根目录和 admin、launch、code、t1、journal（journal 须是 0700 的空目录）[C10][C11]；放入放行件、会话文件和 S5 投影回执；**用正式会话只空跑一次**，空跑一字不写 [C12] | 241 的 /proc、df、会话 | 空目录树 | 任一不符就停，不起正式；花费前 | 无；日志是空的，这一号要不要换由负责人定 | 门槛照 r08 守候脚本 [C09]；演练模式的空跑：r03、r04、r07、r08、r10。**正式模式的空跑没跑过**：它就是第 2–7 步正式分支的第一次实跑 |
| 1 | O：独占建 exit.json 和 child.txt，S5 那一套线程环境变量全设 1，只启 R 一次，不重试 [C13][C14][C15] | 会话路径和摘要 | 子进程 | exit.json 已在就起不来；花费前 | 无 | r03、r04、r07、r08 |
| 2 | R platform()：用户号、主机名、-I -B、无 GPU、线程变量全 1、解释器路径和摘要、umask、关 core、nice 19 [C16][C17] | 解释器 | 进程设置 | 退出 2，什么也不写；花费前 | 无 | 演练各次 |
| 3 | R session() 正式分支：正式号格式、根目录；absent、fake 为空；五个外部字段、两个投影摘要、放行件摘要都不是演练假值；8 个核且不含 0、1、3；策略 8 线程；内存上限写死 32 GiB；策略步数 null、计时步数 0；end_ns 未过 [C18][C19][C20][C21][C22] | 会话文件 | 会话 | 退出 2；花费前 | 无 | 演练分支各次；**正式分支由第 0 步的正式空跑第一次走** |
| 4 | R run()：根和子目录属主与权限、journal 空、restricted 和 result.json 不在、R 的位置；p01 包与 kit05 两份清单逐件核摘要；正式时核 launch/RELEASE.md 的摘要 [C23][C24] | 部署树、放行件 | — | 退出 2；花费前 | 无 | 清单：演练各次，r10 也核过两层摘要 [C25]；放行件摘要：正式空跑第一次走 |
| 5 | R body()：导入监视；8 个核在允许范围内并绑核 [C26]；torch 线程 1；E.version() 核 7 个入口模块摘要和读本紧凑身份 [C27][C28]；各模块、读本、tables29 的位置；menu28 已编译 [C29]；读本内存上限由 12 GiB 改为 32 GiB [C30]；策略 8 线程，单线程检查 | 部署树里的代码 | 读本各模块（含 tables29）已载入；进程绑在 8 个核上 | 检查不过退出 2；异常退出 1，只有回溯 [C31]；花费前 | 无 | 演练各次；写死的这 8 个核：r10 [C32] |
| 6 | R 配置和证据：环境记录、数值清单；正式时数值清单摘要须等于会话里的值 [C33]；读 launch/S5_PROJECTION.json，closed、restricted 须等于会话，只取 rows、events [C34][C35]；E.evidence_link → bind_pc.compare：号、包、授权件，三个标志为 False，107 行 24 个事件，两个摘要，五个外部字段，正控 [C36][C37][C38] | 数值来源记录、S5 投影回执 | cfg、pin、proof、投影 | 退出 2 或 1；花费前 | 无 | 演练用假值。**r10 在写死的 8 个核、32 GiB 上算出数值清单 aad37f41…，与放行件相同** [C32][C39][C40]；环境记录里没有模式一项，所以正式模式算出的也是它 [C41]。S5 投影回执在本机过了 T1 要用的全部字段检查 [C42]。正式值第一次走：正式空跑 |
| 7 | R：9 个训练文件摘要、10 个绑定输入都在 [C43]；空跑在此打印一行退出 [C12] | 训练文件 | — | 退出 2；花费前 | 无 | 演练各次；r10 打印 9 和 10 [C44] |
| 8 | R 写 admin/environment.json（只许新建）[C45]；建 FormalTruth，不打开任何文件 [C46][C47]；Journal（0700、空）[C11]；**写日志 begin** [C48] | — | begin 记录；这一号从此用掉 [C49] | 写盘失败；花费前，无颗用过 | 这一号；三颗都没动 | 演练各次（建的是 SyntheticTruth） |
| 9 | E.bind：再核 version()、identity、数值清单、来源记录；training30.bind；PaperSummary、Runtime、Receipt、parent30.bind [C50][C51] | — | once | 异常接住，写 result.json，退出 1 [C52][C53]；花费前 | 这一号 | 演练各次 |
| 10 | once()：装上 P、win35、flags31、fde33 [C54] → handoff → M execute 前段：out 不在、只许全预算 [C55][C56] → adapter_r3.before → audited_inputs → evidence_link 用正式值再核一次 [C57][C58][C59][C60] | proof | linked | 同上；花费前 | 这一号 | 演练用假值；同一个 evidence_link 在第 6 步由正式空跑用正式值核过；adapter 对正控只核 64 位十六进制和相等 [C61] |
| 11 | M bind：名册、缓存、特征、折号、三份账本；产量 5,858 窗、3,299,254 个动作 [C62][C63] | 241 上的无标签输入和账本 | ordered、dbs | 不符；花费前 | 这一号 | r03、r04、r07、r08 在 241 真实输入上；S5 用同一函数 |
| 12 | 三颗训练表：bound_table；Fetch 每个训练文件只许读一次 [C64][C65][C66][C67] | 241 训练文件 | 三颗的表 | 不符；花费前（第一颗 reserve 在其后） | 这一号 | r03、r04、r07、r08 |
| 13 | M out.mkdir [C68] | — | restricted/ | 已存在、权限；花费前 | 这一号 | 演练各次 |
| 14 | 第一颗：E 在内存记 used [C69]；S Host.reserve 核次序（只许 06、07、08 依次）、核此颗没有 reserve 记录，**写日志 reserve-<颗>（从这里开始花费）**，然后取真值流 [C70][C71][C72][C73] | 日志 | reserve 记录 | 写日志失败；在花费点上 | 见第二节 | 演练（自造真值）；r08 三颗都写了 reserve、accepted、closed [C74] |
| 10a | **FormalTruth.plan**，第一次取流时建 [C75]：读定位文件、名册、缓存，各按绑定摘要 [C76]；解析定位文件，须 5,867 项（165 行）[C77]；名册每行 anchor 20、sdc_id 整数且等于 roster 第一项（170–171 行）；缓存每行 cached、下标不重复且在 0–5866（178–179 行）；窗号在名册里（180 行）；定位项的 scenario_id、sdc_id，路径在真值根下、.pkl、不重复，摘要格式（181–185 行）[C78]；两边 5,858 窗且集合相同（190 行）；顺序、折号摘要（192–193 行）[C79] | 定位文件、名册、缓存 | 计划在内存，三颗共用 | 任何不符；**在 reserve-20261006 之后** | 第一颗算用过而没读到真值 | **12-24 在 241 上走过**：kit05 原样的 plan 在真实名册和缓存上跑完 5,858 窗，12 个必须不通过的改动都停在预定那一行 [C04][C80]。**只剩 t1_site.py 165、181–185 行没走过** [C01]。说细一点：检查里定位文件换成了由名册造的替身 [C81]，所以 159 行没有打开真文件，162–164 行解析的是替身的字节；这几行的“真文件”那一半也没走过。定位文件只 stat 过一次 [C82]。旁证（不是 NDPNet 走过）：这几行与 DenseTNT 首读 provider24 的对应行逐字相同 [C83][C84][C85]，定位文件、名册、缓存的路径和摘要相同 [C86][C87][C88][C89]；DenseTNT 的真值来源只在 241 上建，用的是同一个解释器 [C90][C91][C92]；统筹也写明 DenseTNT 已在同一份定位文件上过了这一步 [C93] |
| 16 | 逐窗读场景 read_world：按摘要打开、反序列化，核窗号与自车号，第 20 帧有效，位置和朝向与名册 pose 逐位相同，取 30 帧 [C94]；任何异常改报 source HOLD [C95] | 241 真值场景 | 每窗 valid、y | **花费后** | 整个首读，不重试 [C96] | **NDPNet 没走过**：演练从不建正式来源 [C97]。旁证：与 provider24 的 read_world 逐字相同，只差元组拆包 [C98]；DenseTNT 首读在 241 上用同一解释器读过同一批场景，跑完 [C99]。那时的 numpy 等包版本，我没有核 |
| 17 | scoring：逐窗取真值、独算 ADE 核对、门槛、比率、投影、两个视图各拟合一次、逐窗写行 [C100][C101][C102]；读本内存上限 32 GiB [C30] | 真值、行 | 行和部件在内存 | 任何异常、内存超限；花费后 | 整个首读 | 演练自造真值；r08 峰值 16,974,884,864 字节，在 22,372,084 KiB 之下 [C103] |
| 12a | P 先封：policies.run 入口把本颗三件写到 early_seal/<颗>/，再写 SEAL.json；正式写完后比对写 compare.json；写之前查无坐标和逐帧误差；每步接住异常只记 LOG [C104][C105][C106][C107] | 内存中的行 | 五个文件 | 不抛 | 只丢先封件 | 失败支：r07 三颗被 seal36 拒，后面照常跑完 [C108]；成功支：r08 三颗都在第一次策略训练之前封上、比对相同 [C109][C110] |
| 19 | 策略训练 policies.run，8 个线程，全步数 [C111][C112] | — | controls | 异常；花费后 | 整个首读 | 演练只跑短步数 1、2、3 [C113]。**全步数、8 线程在 NDPNet 上没跑过**；S5 跑过全步数但是 1 个线程 [C114]。旁证：DenseTNT T1 用同一份策略代码（policies.py、core.py 摘要相同）和代码默认的 8 线程跑完 [C115][C116][C117][C118] |
| 20 | flags31、win35、fde33 写字段；出错记 null 和 LOG，不抛 [C119][C120] | — | 行里的字段 | 不抛 | 只丢这些字段 | 演练各次 |
| 21 | private：建颗目录，写 actions.jsonl（只许新建）、components.npz、seed.json [C121][C122][C123]；P 比对先封 | — | 三个文件 | 盘满、字段核对；花费后 | 整个首读 | 演练各次 |
| 22 | accept：S 写 accepted-<颗>；退出 reserve 时要求 accepted 已在，再写 closed-<颗> [C124][C125][C126] | seed.json 摘要 | 两条记录 | 花费后 | 整个首读 | 演练各次 |
| 23 | 第二、三颗：同第 14、16–22 步；计划只建一次 [C75] | 同上 | 同上 | 同上 | 已读的各颗 | 演练各次 |
| 24 | 三颗 closed 之后：按摘要重读三颗 [C127]，joint [C128]，主表 [C129]，写 joint.json、restricted_summary.json [C130]，交主表 → accept30 → S 写日志 primary [C131][C132][C133] | 盘上三颗 | 日志 primary | 花费后 | 无新花费；t1_rejoin2 可在新的旁目录补做，原目录只读，不读真值 [C134][C135] | 演练各次；补做在本机通过 [C136] |
| 25 | tables29（第 5 步已载入）→ 补充表 → S 写日志 supplement [C137][C138] | 同上 | 日志 supplement | 补充表的异常接住；花费后 | 补充表 | 演练各次 |
| 26 | once 收尾核对 [C139]；R 写日志 complete，记下各 LOG、峰值、用时；在 241 上跑 t1_judge_r2，只出状态行；写 result.json [C140][C141][C142][C52] | — | result.json | 判读异常接住；写盘失败只丢 result.json | — | 演练各次 |
| 27 | O 等子进程结束，写 exit.json：退出码、起止、历时、峰值、CPU 秒 [C143] | — | exit.json | — | — | 演练各次 |
| 28 | 收货：ndpx3 导出，只读它点名的文件，不读 early_seal；访问日志照登记补记 | joint.json 等 | 导出件 | 只读 | 无 | r08：只开了点名的 10 件，四种塞入先封件都被拒 [C144][C145] |

## 二　某颗在花费之前停下，会不会被记成用过

只有日志里的 reserve-<颗> 把一颗记成用过；E 的 used 只在内存里，进程一死就没了 [C146]。这一号在第一次启动时就用掉，目录不再复用 [C49]。

| 停在哪里 | 日志里有什么 | 哪几颗算用过 | 还能不能再跑 |
|---|---|---|---|
| 第 0 步正式空跑不过 | 什么也没有；空跑不写日志 [C12] | 无 | 三颗都没动；这一号要不要换，由负责人定 |
| begin 之前（第 1–7 步） | 什么也没有；检查不过退出 2 [C147]，异常退出 1，只有回溯 [C31] | 无 | 同上 |
| begin 之后、reserve-20261006 之前（第 8–13 步） | begin；result.json 里 spent 为空 [C148] | 无 | 同上 |
| reserve-20261006 之后、第一次读到真值之前（第 10a 步） | begin、reserve-20261006 | 第一颗 | 第一颗已用。修正案要求第一次查之前先写访问记录 [C149]，也要求先做完能做的无标签检查 [C150]：第 10a 步除 165、181–185 行外已在 241 上走过（见第一节） |
| 某颗评分中途 | 该颗及之前各颗的 reserve | 已 reserve 的各颗 | 不重试 [C96] |
| 三颗都 closed 之后 | 三颗的 reserve、accepted、closed | 三颗 | 第 24–25 步可在旁目录补做 |

## 三　241 上跑过的

- r01（12-23，kit02，单核）停在第一颗，r02 没起，负责人同意 [C151]。
- r03、r04（12-23 晚，kit03）：两份都跑完；r03 合并判读通过，r04 拿掉增补，合并投影单独报失败，照设计 [C152][C153]。
- r05 没起跑（凑不出 8 个空闲核，按设计退出 6）；r06 按 S5 变慢的规定停下，已报 [C154]。
- r07（12-24，kit04）：跑完，rc 0；三颗的先封都被 seal36 拒掉，正式写出不受影响 [C108]。
- r08（12-24，kit05）：09:33:42 起跑，10:53:44 整链结束，rc 0；验收七行全过 [C155][C156][C157]。
- r10（12-24 11:46，kit05）：只空跑一次，写死的 8 个核、32 GiB，退出码 0；数值清单 aad37f41…，与放行件相同；空跑后 journal、admin 都空，正式根不存在 [C32][C158][C159]。
- 第 10a 步检查（12-24 11:48，在 r10 的根里）：通过；护栏拒绝 0 次，根和解释器之外只打开了名册和缓存 [C80][C160]。

## 四　放行前仍开着的

1. 放行件的〔锁〕、〔批〕各格。
2. 第 3、4、6 步的正式分支：由第 0 步正式空跑第一次走；不过就退出 2，不花费。
3. 第 10 步用正式值过 adapter：在 begin 之后、第一颗 reserve 之前；失败用掉这一号，不用颗。同一个 evidence_link 在第 6 步由正式空跑核过。
4. 第 10a 步：只剩 165、181–185 行（另见那一行的细说）；有 DenseTNT 的旁证。
5. 第 16 步读场景、第 19 步全步数 8 线程策略训练：NDPNet 没走过，在花费之后；都只有 DenseTNT 的旁证。
6. K3a、K3b 跨颗转移的程序：照统筹第 4 条，等 T1 跑起来再写，不挡首读 [C161]。

```claims
C01 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_ACCEPT_S5_FINAL_20261224.md | 5 | contains "写明 10a 只剩 t1_site.py 165、181–185 行没走过"
C02 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\WALK_NDP_T1_DRAFT03_20261224.md | deb4db1b75b1132e893d2243231ab2f834e8068ff666611203dd59cd7ba377d8
C03 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\dry_t1s10_01_call01.txt | 13 | contains "INVENTORY_MATCH yes aad37f41e1d141f8017f0a7a96cea5fcfbfc17d3026cd053ba05ab384fa3f880"
C04 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10a_01_call01.txt | 29 | contains "CHK10A_RESULT PASS base True mustfail 12 of 12 dense True deny_opened 0 standin_calls 13"
C05 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\FILES.json | ad788ba155265eb8c74ba2f0284a59800352fbb469db9f550aaabdaa18576af6
C06 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\FILES.json | 4ec1182aa3009f6aee162391c804f0f5c7c59d11e0f0212b30ba04160c21a952
C07 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 52 | contains "ACC_RESULT PASS {'E1': 'PASS', 'E2': 'PASS', 'E3': 'PASS', 'E4': 'PASS', 'E5': 'PASS', 'E6': 'PASS', 'E7': 'PASS'}"
C08 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_R08_RULINGS_20261224.md | 6 | contains "起跑条件改成：S5 已收货并经我验收，MTR 已让出这 8 个核，内存和磁盘够。"
C09 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\sup_t1s8_01.sh | 85 | contains "MemAvailable"
C10 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 223 | contains "for d in ('admin', 'launch', 'code', 't1'):"
C11 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 70 | contains "stat.S_IMODE(st.st_mode) == 0o700, 'journal dir')"
C12 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 7 | contains "training catalogue and the nine training-file digests, presence of the ten bound inputs) and prints one line; it writes"
C13 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_outer.py | 14 | contains "fd = os.open(exit_file, os.O_WRONLY \| os.O_CREAT \| os.O_EXCL \| os.O_NOFOLLOW, 0o600)"
C14 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_outer.py | 16 | contains "env.update(CUDA_VISIBLE_DEVICES='', OMP_NUM_THREADS='1', MKL_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1',"
C15 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_outer.py | 20 | contains "p = subprocess.Popen([sys.executable, '-I', '-B', str(root / 't1/t1_run.py'), session, digest],"
C16 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 118 | contains "need(os.getuid() == os.geteuid() == 1000090 and socket.gethostname() == '<HOST-NAME-241>', 'host')"
C17 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 121 | contains "need(sys.executable == PY and sha(Path(PY).read_bytes()) == PY_SHA, 'interpreter')"
C18 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 140 | contains "need(FORMAL.fullmatch(att) is not None, 'formal attempt')"
C19 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 149 | contains "need(s['absent'] == [] and s['fake'] == [], 'formal: nothing absent, nothing fake')"
C20 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 154 | contains "need(token(s['release_sha256']) != fake('release'), 'formal release')"
C21 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 170 | contains "need(s['worker_bytes'] == FORMAL_BYTES and s['policy_steps'] is None and s['timing_steps'] == 0,"
C22 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 176 | contains "need(type(s['end_ns']) is int and s['end_ns'] > time.time_ns(), 'end')"
C23 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 227 | contains "need(not os.path.lexists(out) and not os.path.lexists(root / 'admin/result.json'), 'fresh root')"
C24 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 233 | contains "need(sha((root / 'launch/RELEASE.md').read_bytes()) == s['release_sha256'], 'release file')"
C25 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\dry_t1s10_01_call01.txt | 6 | contains "FILES_JSON 4ec1182aa3009f6aee162391c804f0f5c7c59d11e0f0212b30ba04160c21a952 ad788ba155265eb8c74ba2f0284a59800352fbb469db9f550aaabdaa18576af6"
C26 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 258 | contains "need(set(s['cpus']) <= os.sched_getaffinity(0), 'cpus not allowed')"
C27 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\entry37.py | 49 | contains "for name,h in MODULES.items(): need(sha(Path(sys.modules[name].__file__).read_bytes())==h)"
C28 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\entry37.py | 52 | contains "need(len(code)==65 and sha(raw)==READER==bind_pc.READER==training30.READER==env_link_pc.READER)"
C29 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 275 | contains "need(sys.modules['cl240_core']._ADE28 is not None, 'menu28 compiled')"
C30 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 283 | contains "kernel.RSS_LIMIT_GB = s['worker_bytes'] / 2 ** 30"
C31 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 42 | contains "Exit codes: 0 once() returned (result.json written); 1 fault (after the journal 'begin': result.json written; before it:"
C32 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\dry_t1s10_01_call01.txt | 10 | contains ""cpus": [8, 11, 15, 16, 17, 18, 21, 22], "dry": "ok""
C33 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 314 | contains "need(sha(inv) == s['numeric_inventory_sha256'], 'numeric inventory')"
C34 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 335 | contains "need(p['closed'] == s['projection']['closed'] and p['restricted'] == s['projection']['restricted'], 'S5 receipt')"
C35 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 336 | contains "rows, evs = p['rows'], p['events']"
C36 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 344 | contains "t.evidence_link(cfg, proof, checked, proj, inv, code_map)"
C37 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\bind_pc.py | 102 | contains "need(projection['release'] is projection['certified'] is projection['zero_proven'] is False,'raw projection')"
C38 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\bind_pc.py | 108 | contains "need(evidence['k6_receipt']==cfg['positive_control'] and evidence['method']=='S5','independent acceptance')"
C39 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\dry_t1s10_01_call01.txt | 8 | contains ""worker_bytes": 34359738368"
C40 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\RELEASE_NDP_T1_DRAFT01_20261224.md | 58 | contains "aad37f41…（全长见 C60"
C41 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 302 | contains "envdoc = dict(host='241', python=sys.version.split()[0], numpy=np.__version__, torch=torch.__version__,"
C42 | line | T5\cl1329_keyan11\ndp_s5_port\l241\run_receipt_p01_01_run01.txt | 4 | contains "T1_FIELDS match=True rows_107=True events_24=True closed=True restricted=True flags_false=True hex=True"
C43 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 350 | contains "need(all(p.is_file() for p in bound) and len(bound) == 10, 'bound inputs')"
C44 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\dry_t1s10_01_call01.txt | 10 | contains ""bound_inputs": 10, "compiled": true"
C45 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 359 | contains "with open(root / 'admin/environment.json', 'xb') as f:"
C46 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 372 | contains "truth = site.FormalTruth(main, cfg)"
C47 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 150 | contains "opened only after reserve-<first seed> is committed.  Not exercised by any rehearsal."
C48 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 377 | contains "journal.commit('begin', dict(pin=pin, mode=s['mode'], package=s['package_sha256'], kit=s['kit_sha256'],"
C49 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 14 | contains "is spent by its first start: the root, journal and output folder are created once and never reused."
C50 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\entry37.py | 135 | contains "training=training30.bind(cfg,pin,train_refs=train_refs,source_match=source_match,"
C51 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\entry37.py | 140 | contains "handoff,state=parent30.bind(cfg,pin,rt,out,receipt.first,receipt.extra)"
C52 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 434 | contains "with open(root / 'admin/result.json', 'x', encoding='utf-8') as f:"
C53 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 395 | contains "except BaseException as exc:"
C54 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\entry37.py | 143 | contains "with seal37.attached(main,out), win35.attached(main), flags31.attached(main), fde33.attached(main,out):"
C55 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 364 | contains "need(pin==identity(cfg) and not out.exists(),"
C56 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 365 | contains "need(not short,"
C57 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 372 | contains "adapter_r3.before(runtime,cfg,pin)"
C58 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\adapter_r3.py | 16 | contains "e=runtime.audited_inputs(digest(pin))"
C59 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\entry37.py | 90 | contains "evidence_link(self.cfg,e,*self.link)"
C60 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\adapter_r3.py | 29 | contains "fixed_history_pc.review(runtime,config,e,pin)"
C61 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\adapter_r3.py | 11 | contains "need(isinstance(v,str) and re.fullmatch('[0-9a-f]{64}',v) is not None)"
C62 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 379 | contains "ordered,dbs=bind(cfg,stack,dense=dense)"
C63 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 104 | contains "==(5858,3299254),"
C64 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 388 | contains "table=runtime.bound_table("
C65 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\training30.py | 172 | contains "table = _decode(seed, row, self._fetch)"
C66 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\training30.py | 187 | contains "need(self._next == 9)"
C67 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 353 | contains "need(name in self.names and name not in self.taken, 'training fetch')"
C68 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 396 | contains "out.mkdir(mode=0o700)"
C69 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\entry37.py | 105 | contains "self.used.add(seed)"
C70 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 298 | contains "need(p == self.pin and scope == 'T1' and i < 3 and seed == SEEDS[i] and self.current is None)"
C71 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 299 | contains "need(not self.journal.committed('reserve-' + str(seed)))"
C72 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 300 | contains "self.journal.commit('reserve-' + str(seed), dict(seed=seed, truth=self.truth.kind, pid=self.pid))"
C73 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 302 | contains "src = self.truth.stream(seed)"
C74 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s8_admin_01_call01.txt | 27 | contains "["20261008", "sealed"], ["20261008", "compare equal"]"
C75 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 224 | contains "if self.rows is None:"
C76 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 159 | contains "release = bound_bytes(LOCATOR_FILE, RELEASE)"
C77 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 165 | contains "need(type(loc) is dict and len(loc) == 5867)"
C78 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 184 | contains "need(p.parent.parent == Path(TRUTH_ROOT) and p.suffix == '.pkl' and str(p) == v['path'])"
C79 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 193 | contains "need(ident([[v[1], self.main.common.fold_of(v[1])] for v in seq]) == cfg['folds'])"
C80 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10a_01_call01.txt | 11 | contains "BASE plan passed rows 5858"
C81 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\chk10a_01.py | 5 | contains "t1_site's module-level bound_bytes is wrapped so that the locator file is never opened; plan gets a stand-in built from"
C82 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10a_01_call01.txt | 3 | contains "LOCATOR_STAT size=4888633 mtime=2026-12-06 00:06:05.408293361 +0800"
C83 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\provider24.py | 68 | contains "need(type(loc) is dict and len(loc) == 5867)"
C84 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\provider24.py | 85 | contains "need(v['scenario_id'] == sid and str(v['sdc_id']) == ego)"
C85 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\provider24.py | 87 | contains "need(p.parent.parent == Path(ROOT) and p.suffix == '.pkl' and str(p) == v['path'])"
C86 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\provider24.py | 22 | contains "LOCATOR_FILE = '<HOME>/cl436_womd_reader/formal_dev35_evo20/bindings/RELEASE.json'"
C87 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\provider24.py | 25 | contains "RELEASE = '6477f2e2a488012f1b903c19820f81a4f8c277b2538e10da66bfc8ec9e607588'"
C88 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 38 | contains "RELEASE = '6477f2e2a488012f1b903c19820f81a4f8c277b2538e10da66bfc8ec9e607588'"
C89 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10a_01_call01.txt | 24 | contains "DENSE paths_equal True True digests_equal True True bytes_equal True True"
C90 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\worker24.py | 14 | contains "'241':('<EVO>/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python','181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8')}"
C91 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\worker24.py | 100 | contains "need(sys.executable==u['python'])"
C92 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\worker24.py | 188 | contains "if host=='241':"
C93 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_ACCEPT_DRY_10A_20261224.md | 10 | contains "DenseTNT 已在同一份定位文件上过了这一步"
C94 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 215 | contains "need(np.isfinite(pose).all() and np.array_equal(xy0, np.asarray(pose[:2], dtype=xy0.dtype)))"
C95 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 236 | contains "raise RuntimeError('NDPNet T1 source HOLD') from None"
C96 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 363 | contains "No retries."
C97 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 18 | contains "(formal only, never constructed in a rehearsal): provider24's locator plan and converted-scene reader, unchanged in"
C98 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\provider24.py | 137 | contains "need(np.isfinite(pose).all() and np.array_equal(xy0,np.asarray(pose[:2],dtype=xy0.dtype)))"
C99 | line | T5\cl1329_keyan11\REPORT_TOTAL_KEYAN11_20261222_r6.md | 361 | contains "历时 14.21 小时，CPU 合计 62.66 核时，平均 4.41 核，峰值内存 21.3 GiB"
C100 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 401 | contains "p,z=scoring("
C101 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 197 | contains "ls,lw,valid,gt=provider.read(seed,w)"
C102 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 227 | contains "result=r.fit(scenes,actions,targets,speeds,design,train)"
C103 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 33 | contains "E5 exit_rc 0 maxrss_kib 16577036 limit_kib 22372084 result_peak_bytes 16974884864"
C104 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\seal37.py | 11 | contains "when main.scoring calls policies.run (before the policy training starts)"
C105 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\seal37.py | 20 | contains "writes <out>/early_seal/<seed>/compare.json"
C106 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\seal37.py | 25 | contains "Every step is in try/except: a failure is logged in LOG"
C107 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\seal37.py | 123 | contains "if not (all(clean_row(s) for s in scenes) and clean(rest)"
C108 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s7_01_call01.txt | 19 | contains "ROW E2 PASS"
C109 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 9 | contains "s_before_first_policy_start 65.3"
C110 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 14 | contains "ROW E1 PASS"
C111 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 237 | contains "extra=(policies.smoke if short else policies.run)"
C112 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 68 | contains "POLICY_THREADS = 8"
C113 | line | T5\cl1338_ndp_t1_prep\SUPP01_NDP_T1_RUNTIME_20261223.md | 24 | contains "只把策略训练的步数换成本机快版用过的 1、2、3"
C114 | line | T5\cl1338_ndp_t1_prep\DISPATCH_NDP_T1_PREP_20261223.md | 22 | contains "S5 在进程里设成 1"
C115 | line | T5\cl1338_ndp_t1_prep\DISPATCH_NDP_T1_PREP_20261223.md | 26 | contains "DenseTNT T1 的策略训练用的是代码默认值，读本里默认是 8"
C116 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\LAYOUT.tsv | 23 | contains "23fa02647aa2c3fc865d7d3c90c65d8f9f347d82ad8f598907323a9829b4b455"
C117 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\policies\policies.py | 23fa02647aa2c3fc865d7d3c90c65d8f9f347d82ad8f598907323a9829b4b455
C118 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl829_mtr_formal_training_entry\exec\mtr_apply_20261212\r3\code\cl162\core.py | 9650470ad37c7748c40030811652e6c4d6b6f3ddbe8eac18847f3b7f6b25743a
C119 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\flags31.py | 65 | contains "d['N6_abstain'] = d['S_eligible'] = None"
C120 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\flags31.py | 19 | contains "LOG = []"
C121 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 403 | contains "receipts[seed]=private(out,p,z)"
C122 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 331 | contains "with rows.open("xb") as f:"
C123 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 338 | contains "meta.write_bytes(encode(dict(p,rows=l.digest(rows),components=l.digest(path))))"
C124 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 404 | contains "runtime.accept(seed,receipts[seed])"
C125 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 318 | contains "self.journal.commit('accepted-' + str(s), dict(seed=s, private=h))"
C126 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 309 | contains "self.journal.commit('closed-' + str(seed), dict(seed=seed))"
C127 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 344 | contains "need(l.digest(path)==pin,"signed seed")"
C128 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 410 | contains "j=joint("
C129 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 414 | contains "paper=paper1309.build(j,private_decomp)"
C130 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 417 | contains "(out/"restricted_summary.json").write_bytes(encode(disclosure(j)))"
C131 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 419 | contains "need(receive(pin,paper) is True,"
C132 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\accept30.py | 80 | contains "need(self.take_primary(scope,pin,model,passing,rows) is True)"
C133 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 332 | contains "self.journal.commit('primary', dict(pin=pin, passing=list(passing), rows=[list(r) for r in rows]))"
C134 | sha | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_rejoin2.py | bbdd5774866eca44d0c11cf414b1ca43b8aeab74a4f5b21739c2b9e5ecf45154
C135 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_rejoin2.py | 19 | contains "Never into the original root: a NEW sibling root <original root>_rejoin_rNN"
C136 | line | T5\cl1329_keyan11\ndp_t1\r4\test_rejoin_03_run01.txt | 15 | contains "RESULT: PASS"
C137 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 420 | contains "import tables29"
C138 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 339 | contains "self.journal.commit('supplement', dict(tsv=text))"
C139 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\entry37.py | 145 | contains "need(tuple(rt.receipts)==SEEDS and j['receipts']==rt.receipts)"
C140 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 393 | contains "journal.commit('complete', dict(handoff=handed, stages=list(journal.stages)))"
C141 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 410 | contains "result['seal_log'] = [list(map(str, x)) for x in seal37.LOG]"
C142 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 416 | contains "ok, lines = t1_judge_r2.judge(json.loads((out / 'joint.json').read_bytes()))"
C143 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_outer.py | 23 | contains "rec = dict(pid=p.pid, rc=os.waitstatus_to_exitcode(status), start_ns=start_ns, end_ns=time.time_ns(),"
C144 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 27 | contains "E4 rc 0 opened_files 10 names ['journal/primary', 'restricted/20261006/seed.json'"
C145 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 32 | contains "ROW E4 PASS"
C146 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 13 | contains "that mark dies with the process and is never a record."
C147 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 44 | contains "inventories, settings, configuration), nothing written in the journal."
C148 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 404 | contains "result['spent'] = [x for x in SEEDS if journal.committed('reserve-' + str(x))]"
C149 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 67 | contains "durably commit the exclusive seed access record"
C150 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 67 | contains "Exhaust established label-free checks first."
C151 | ruling | T5\cl1341_mtr_first_read_prep\OWNER_FIRST_READ_ANSWERS_20261223.txt | 7 | contains "停掉 r01，r02 不起：同意"
C152 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s_admin_02_call01.txt | 2 | contains "OK True"
C153 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s_admin_02_call01.txt | 7 | contains "failed (stage reading, category unexpected_FileNotFoundError)"
C154 | sha | T5\cl1329_keyan11\STOP_T1_WALK36_R06_20261224.md | 7aa33f0de92eb7a26da1aceb4946dd0ab40bbe935bdbf8fd9472a5c34c7a7218
C155 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s8_look_w1224105329.txt | 11 | contains "09:33:42 LAUNCHED NDPNet-T1-REHEARSAL-r08"
C156 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s8_look_w1224110343.txt | 16 | contains "10:53:44 CHAIN_END NDPNet-T1-REHEARSAL-r08"
C157 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s8_look_w1224105329.txt | 54 | contains ""pid": 93441, "rc": 0"
C158 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\dry_t1s10_01_call01.txt | 9 | contains "DRY rc=0 seconds=2"
C159 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\dry_t1s10_01_call01.txt | 11 | contains "AFTER_DRY journal=0 admin=0 restricted=ABSENT real_root=ABSENT"
C160 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10a_01_call01.txt | 26 | contains "GUARD refused [] outside_files 2"
C161 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_ACCEPT_S5_FINAL_20261224.md | 7 | contains "K3a、K3b 的程序等 T1 跑起来再写，不挡首读。"
N01 | nocode | 分级说明，不断言代码
```

===== 附件 A2：cl1329_keyan11/ndp_t1_prelaunch/EVIDENCE_NDP_T1_FINAL01_20261224.md（证据清单定稿候选；SHA-256 fa976e1f8c9ac97987576e6c1a472cf187f5a3f9de06c180c1e8cefb93d8f036；157 行）=====

# NDPNet T1 首读证据清单（定稿候选 01）

Tier 3 - 若有错，T1 读完才发现登记或论文要的某一项没有留下，而真值读取不能再来；首读批准之前都能改正 [N01]。
Action: none

科研（11），Claude Code，写于 2026-12-24 13:33，台北时间。照统筹 12-24 验收第 2 条 [C01]。**这是定稿候选，不是放行。** 与走查表定稿候选 01、放行件定稿候选 01 配套。

**本稿取代草稿 03（EVIDENCE_NDP_T1_DRAFT03_20261224.md，见 [C02]），并经它取代草稿 02、01。** 三稿是逐层改行的；本稿并成一张完整的表，编号沿用（1–33），行号按 kit05 和 p01 包重核；新加 34–36 号：S5 投影回执、第 10a 步检查记录、r10 的数值清单实测。登记文件的逐词那一遍（五份共 909 行，抽出 243 行逐行读过）见草稿 02 第一节，本稿不重抄 [C03]。

**状态三种：** 本次运行会留下；已在首读前留下；拿不到。R = t1_run.py；S = t1_site.py；M = p01 包 cl1257_main/main.py。

| 号 | 谁要 | 证据 | 由哪一行写出 | 只在何时存在 | 谁来核、何时 | 状态；哪次跑过 |
|---|---|---|---|---|---|---|
| 1 | 论文主表 8 项，各通过颗和合并 [C04] | 主表行 | 日志 primary 记录，全文入日志 [C05] | 写入后一直在 | accept30 核加和与合并均值，收件时 [C06] | 本次运行会留下。合并或主表失败时 t1_rejoin2 只用盘上三颗补做，本机产物与原次逐字节相同 [C07][C08] |
| 2 | 论文补充表 33 列 [C09] | 补充表文本 | 日志 supplement 记录 [C10] | 同上 | accept30 | 本次运行会留下。外层出错时读本先收下主表再停，外层错误的类型只在内存 [C11]，**拿不到** |
| 3 | 合并投影与符号（增补 v0.10）[C12] | joint.json 的 extension.projection | M 309 行算，416 行写 [C13][C14] | 写盘后一直在 | t1_judge_r2，收货时 [C15] | 本次运行会留下 |
| 4 | 门槛、通过颗数、逐颗与合并各臂 | joint.json 的 gates、passing、per_seed 等 | M 415–416 行 [C16][C14] | 同上 | 导出程序 ndpx3 [C17] | 本次运行会留下 |
| 5 | 外发最小汇总 | restricted_summary.json | M 417 行，经隐私核对 [C18] | 同上 | 导出与核收 | 本次运行会留下 |
| 6 | 首读字段丙节 19 项，每颗 [C19] | seed.json 的 summary | M 214 行算，239 行放入，338 行写盘 [C20][C21][C22]；窗数不超过 4 的格只留窗数 [C23] | 写盘后一直在 | ndpx3 | 本次运行会留下 |
| 7 | sumx2 清单其余各组 | joint.json 与三份 seed.json | 同 3、4、6 号 | 同上 | ndpx3 | 本次运行会留下 |
| 8 | 出手分解要的逐窗 J(C)、J(S)、J(N6)（X=W1，Y=W4）[C24] | 每颗 actions.jsonl 每行两个视图的 C_eval、S、N6、W1、W4 | M 234 行 [C25]；331–334 行写盘 [C26] | 写盘后一直在 | 受限端，凭负责人的导出令事后算 [C27] | 本次运行会留下。**241 受限目录里的三份 actions.jsonl 在事后算完之前不能删** |
| 9 | 逐窗出手标志：S 用 S_abstain，N6 用 N6_abstain | 同上各行 | S：M 235 行 [C28]；N6：flags31 67 行 [C29] | 同上 | t1_judge_r2 报逐颗逐视图缺标志窗数 | 本次运行会留下；出错时该视图全记 null [C30] |
| 10 | 资格（有无可换对象） | 各行的 S_eligible、outside | flags31 67 行；outside 是场景原有字段 [C29][C31] | 同上 | 同上 | 本次运行会留下 |
| 11 | 登记权重 | 无单列：每窗等权 | 每窗自成一日一录制 [C32]；汇总取均值 [C33] | — | 事后按行数 | 本次运行会留下（隐含） |
| 12 | 支持与普查：完整结果窗、行数、折号、顺序、自助矩阵 | seed.json 的 census、fold_sha、bootstrap 等 | M 199、242 行 [C34][C35] | 写盘后一直在 | main.accepted 与 joint 的对齐核对 [C36] | 本次运行会留下 |
| 13 | 策略对照与其训练配置 | seed.json 的 controls.training | 策略核心的配置写出 [C37] | 写盘后一直在 | ndpx3 | 本次运行会留下；8 个线程，与 DenseTNT T1 相同，与 S5 的 1 不同，放行件披露 [C38][C39] |
| 14 | S5 正控为 T1 作证：同一读本、同一份 S5 回执 | 会话里的 positive_control 和两个投影摘要；proof 的 k6_receipt | R 324 行把正控放进 proof [C40]；bind_pc 108 行、adapter_r3 24 行核相等 [C41][C42] | 会话文件和放行件在 launch/ 一直在 | 原端，花费前 | **已填**：放行件定稿候选第四节〔S5〕三格 |
| 15 | 数值环境（负责人裁定是科学条件） | admin/environment.json：解释器及其摘要、numpy、torch、主表单线程、策略 8 线程、8 个核、32 GiB [C43][C44] | R 写入，只许新建 | 写入后一直在 | 统筹核收 | 本次运行会留下；r03、r04、r07、r08 都写过 |
| 16 | 用时、CPU、内存峰值 | result.json 的 peak_bytes 和每颗峰值 [C45][C46]；外层 exit.json [C47] | R、外层 | 同上 | 估时核对 | 本次运行会留下；r08 外层峰值 16,577,036 KiB [C48] |
| 17 | 标志、终点误差、先封各自出错的原因 | result.json 的 flags_log、fde_log、seal_log [C49][C50][C51] | R | 同上 | — | 本次运行会留下；r08 的 seal_log 三颗都是 sealed、compare equal [C52] |
| 18 | 首读一次交回的字段：sumx2 清单、丙节 19 项、终点误差五项 | 导出件 | ndpx3.py：按主表通过颗数导出，不过的那一颗只出门槛 [C17] | — | 本机自造数据 41 项全过 [C53] | **已写好并验收**；r08 上只开了点名的 10 件输入，四种塞入先封件都被拒 [C54][C55] |
| 19 | 逐窗 N6 门控分数与阈值 | 无 | 只在内存，只写出是否出手 [C56] | 进程活着时 | — | **拿不到**；现有要求只要标志 |
| 20 | 终点误差五项 | restricted/endpoint_aggregates/ 下的聚合 | fde33 [C57] | 写盘后一直在 | ndpx3 | 本次运行会留下聚合；逐窗、逐动作的 FDE 按补充件 4 不写盘 [C58] |
| 21 | 策略对照的逐窗决策 | 无 | 只写汇总 [C37] | 进程活着时 | — | **拿不到**；现有要求只用汇总 |
| 22 | 原端确认 | 日志 accepted-<颗>，含该颗私有文件摘要 [C59] | S | 写入后一直在 | 原端 | 本次运行会留下 |
| 23 | 合同 K3a、K3b 跨颗迁移 [C60][C61]；跨颗只用已存的键和标量 [C62] | 每颗每窗的动作键和每个动作的 ADE | actions.jsonl，字段含 actions、action_ade [C63] | 写盘后一直在 | 受限端，事后 | 本次运行会留下所需输入；**计算程序照统筹第 4 条等 T1 跑起来再写，不挡首读** [C64] |
| 24 | 增补：坐标系由各站的放行件确认 [C65] | 放行件一句 | 读本用 (p−o)@rot 换到目标坐标 [C66] | 首读前 | 统筹 | **已写进放行件定稿候选第六节第 6 条**（同 33 号） |
| 25 | 增补：界 g−B ≤ D ≤ g 不被违反；空池窗计数并报告 [C67][C68] | 合并投影的 max_bound_violation_mm 与 donor 项 | projection_sign_joint 62 行 [C69] | 写盘后一直在 | t1_judge_r2 与导出 | 本次运行会留下 |
| 26 | 合同 T1 行：随读数披露偏离 A04 的次序 [C70] | joint.json 的 scope | M 303 行 [C71] | 写盘后一直在 | 主线总表 | 本次运行会留下；披露句由主线写 |
| 27 | 合同 T3 行：T3 前核该颗 T1 已完成、门槛已过 [C72] | 日志 closed-<颗>；seed.json 的 gate | 原端日志；读本 scoring | 写入后一直在 | T3 放行时 | 本次运行会留下 |
| 28 | 读取修订 02 r5 第 1.6 节：第一次查真值之前先落盘独占访问记录 [C73] | 日志 reserve-<颗> | S 在建真值来源之前提交 [C74] | 写入后一直在 | 原端 | 本次运行会留下；花费之前停下的颗没有 reserve 记录 |
| 29 | 合同 E10：按速度、加速度分层的 CV 与 Top-1 带符号残差，1、2、3 秒 [C75] | seed.json 的 profiles | M 219 行 [C76] | 写盘后一直在 | ndpx3 | 本次运行会留下 |
| 30 | 补充二第二节：策略训练开始之前先封存一份 [C77] | early_seal/<颗>/ 下五个文件 | seal37，在 policies.run 入口写，正式写完后比对 [C78][C79] | 写盘后一直在，受限目录 | 每颗 compare.json；r08 验收 E1、E7 | 本次运行会留下；出错只记日志，不挡正式结果 [C80]；r08 三颗都封上、比对相同 [C81]，查不到坐标和逐帧误差 [C82] |
| 31 | 补充三第二节：先封后总峰值不超过 22,372,084 KiB [C83] | exit.json 的 maxrss_kib；result.json 的 peak_bytes | 外层和 R [C47][C45] | 写入后一直在 | r08 验收 E5 | r08 过：16,577,036 KiB [C48] |
| 32 | 补充三第一节：speed 是第 20 帧的速度，读后按窗号补这一列 [C84] | 无标签输入里每窗的 speed | 读本读入时只核有限且不为负 [C85] | 一直在 | 读后，主线 | 不碰标签，私有行不改 |
| 33 | 增补第 2 条：坐标系的确认 [C65] | 放行件第六节第 6 条 | — | 首读前 | 统筹 | **已写进放行件** |
| 34 | T1 原端读 S5 投影回执，核两个摘要，只用 rows、events [C86]；bind_pc 核号、包、授权件、三个标志、107 行 24 事件 [C87] | S5_PROJECTION.json：18,890 字节，一行，摘要 25ddde0a… [C88] | receipt_p01（943b62d9…）经 run_receipt_p01_01.py 写出 [C89][C90] | 本机 restricted_pc 下一直在；起跑时原样放进正式根 launch/ | R 335 行和 bind_pc，正式空跑和正式起跑时各核一次 | **已在首读前留下**；T1 要用的字段本机全过 [C91] |
| 35 | 修正案：先做完能做的无标签检查 [C92]；统筹验收第 2 条 [C93] | 第 10a 步检查的调用记录 #11450 与检查程序 | chk10a_01.py（95003048…）[C94] | ssh 包装器日志和本机调用记录一直在 | 统筹 | **已在首读前留下**：通过，只剩 165、181–185 行 [C95][C96] |
| 36 | 统筹 12-24 批复第 2 条：正式 --dry 须算出同一个数值清单摘要 [C97] | r10 空跑记录 #11447 | kit05 原样的 R --dry [C98] | 同上 | 统筹；正式空跑时再算一次 | **已在首读前留下**：写死的 8 个核、32 GiB，算出 aad37f41…，相同 [C99][C100] |

**读完就拿不到的：** 2 号的外层错误类型；19、21 号（现有要求不用）；20 号的逐窗 FDE（设计如此）。

**仍开着的：** 23 号的计算程序（统筹第 4 条，不挡首读）。

```claims
C01 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_ACCEPT_S5_FINAL_20261224.md | 5 | contains "走查表、证据清单、放行件各出定稿候选（新文件）"
C02 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\EVIDENCE_NDP_T1_DRAFT03_20261224.md | 833b0115cb9cc50d53873c051c54b9422f1ff229e70bca75bb0c96db9fb81473
C03 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\EVIDENCE_NDP_T1_DRAFT02_20261223.md | 10 | contains "五份共 909 行，抽出 243 行"
C04 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\accept30.py | 6 | contains "FIELDS=('B','W3','W4','N6_S0','W2','W1','S_S0','B_minus_W3')"
C05 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 332 | contains "self.journal.commit('primary', dict(pin=pin, passing=list(passing), rows=[list(r) for r in rows]))"
C06 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\accept30.py | 48 | contains "for k,v in values.items():close(math.fsum(points[str(s)][k] for s in members)/len(members),v)"
C07 | sha | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_rejoin2.py | bbdd5774866eca44d0c11cf414b1ca43b8aeab74a4f5b21739c2b9e5ecf45154
C08 | line | T5\cl1329_keyan11\ndp_t1\r4\test_rejoin_03_run01.txt | 15 | contains "RESULT: PASS"
C09 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\accept30.py | 54 | contains "need(len(header)==len(set(header))==33 and tuple(next(rows))==header)"
C10 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 339 | contains "self.journal.commit('supplement', dict(tsv=text))"
C11 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 426 | contains "receive.side21_error=type(error).__name__"
C12 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b
C13 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 309 | contains "out["extension"]=projected.joint(name,products,matrix=M)"
C14 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 416 | contains "(out/"joint.json").write_bytes(encode(j))"
C15 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_judge_r2.py | 14dc5f634e53f464cdd05e38d68cbe7e2ecf16f62f01afe5d9780a0f0d639484
C16 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 415 | contains "j["receipts"]=receipts"
C17 | sha | T5\cl1329_keyan11\ndp_t1\r4\export\ndpx3.py | 0a90b8439bfdb07ea6f4aeaff4413654319e65f8262d4a8b0a758f5b7960b84f
C18 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 417 | contains "(out/"restricted_summary.json").write_bytes(encode(disclosure(j)))"
C19 | line | T5\cl1334_first_read_fields\SUPP_FIRST_READ_FIELDS_WOMD_20261222.md | 81 | contains "`alignment_raw_` 和 `alignment_abstain_` 两组，各七项"
C20 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 214 | contains "stats=r.items18.cl197_bootstrap(bases,M[:common.PREFIX_ROWS])"
C21 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 239 | contains "summary=stats"
C22 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 338 | contains "meta.write_bytes(encode(dict(p,rows=l.digest(rows),components=l.digest(path))))"
C23 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 217 | contains "stats={k:v if v.get("n",5)>4 else {"n":v["n"]} for k,v in stats.items()}"
C24 | line | T5\cl_mainline_transfer_20261222\CHOICE_20261222.md | 20 | contains "令 $X=J(C)-J(S)$、$Y=J(C)-J(N6)$"
C25 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 234 | contains "row[key]=dict(C_eval=c,N6=n,S=s,W4=n-c,W2=s-n,W1=s-c"
C26 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 334 | contains "f.write(encode(s)+b"\n")"
C27 | line | T5\cl1336_answer_keyan11_acted_flags\ANSWER_KEYAN11_ACTED_FLAGS_20261222.md | 28 | contains "汇总以后凭负责人的导出令在受限端算"
C28 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 235 | contains "S_action=swaps[j] if j>=0 else None,S_abstain=j<0,"
C29 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\flags31.py | 67 | contains "d['N6_abstain'], d['S_eligible'] = vals[i]"
C30 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\flags31.py | 65 | contains "d['N6_abstain'] = d['S_eligible'] = None"
C31 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 333 | contains "id index fold slots outside winner U32"
C32 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 218 | contains "day=idx,rec=idx"
C33 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 270 | contains "point=float(x.mean())"
C34 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 199 | contains "census.append([w,bool(valid.all())])"
C35 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 242 | contains "fold_sha=identity([[s["id"],s["fold"]] for s in scenes]),bootstrap=dict(seed=common.MATRIX_SEED,"
C36 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 249 | contains "("census","fold_sha","ordered_ids_sha256","bootstrap","binding")"
C37 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\policies\policies.py | 299 | contains "training=cfg.as_dict()"
C38 | line | T5\cl1338_ndp_t1_prep\SUPP01_NDP_T1_RUNTIME_20261223.md | 22 | contains "策略训练改回代码默认的 8 个线程"
C39 | line | T5\cl1338_ndp_t1_prep\DISPATCH_NDP_T1_PREP_20261223.md | 22 | contains "S5 在进程里设成 1"
C40 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 324 | contains "k6_receipt=links['positive_control']"
C41 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\bind_pc.py | 108 | contains "need(evidence['k6_receipt']==cfg['positive_control'] and evidence['method']=='S5','independent acceptance')"
C42 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\adapter_r3.py | 24 | contains "need(digest(e['k6_receipt'])==config['positive_control'])"
C43 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 304 | contains "torch_threads=1, interop_threads=1, policy_threads=POLICY_THREADS, blas_threads=1,"
C44 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 359 | contains "with open(root / 'admin/environment.json', 'xb') as f:"
C45 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 430 | contains "result['peak_bytes'] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024"
C46 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 413 | contains "result['seed_peaks'] = progress.peaks"
C47 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_outer.py | 4 | contains "exit code, start/end wall clock, elapsed ns, peak resident KiB, user and system CPU"
C48 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 33 | contains "E5 exit_rc 0 maxrss_kib 16577036 limit_kib 22372084"
C49 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 407 | contains "result['flags_log'] = [list(map(str, x)) for x in flags31.LOG]"
C50 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 408 | contains "result['fde_log'] = [list(map(str, x)) for x in fde33.LOG]"
C51 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 410 | contains "result['seal_log'] = [list(map(str, x)) for x in seal37.LOG]"
C52 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s8_admin_01_call01.txt | 27 | contains "["20261006", "sealed"], ["20261006", "compare equal"], ["20261007", "sealed"], ["20261007", "compare equal"], ["20261008", "sealed"], ["20261008", "compare equal"]"
C53 | line | T5\cl1329_keyan11\ndp_t1\r4\export\test_ndpx_03_run01.txt | 43 | contains "RESULT: PASS"
C54 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 27 | contains "E4 rc 0 opened_files 10 names ['journal/primary', 'restricted/20261006/seed.json'"
C55 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 32 | contains "ROW E4 PASS"
C56 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl248_core.py | 50 | contains "act = np.isfinite(score) & (np.asarray(score) > tau)"
C57 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\fde33.py | cb9293281c3e3270f6d00cdaeaa3485ae65e76924a0f78d9f3d36fa54a18a1a4
C58 | line | T5\cl1334_first_read_fields\SUPP04_MTR_WOMD_FDE_AGGREGATES_20261222.md | 30 | contains "逐窗、逐动作的 FDE 都不写盘。"
C59 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 318 | contains "self.journal.commit('accepted-' + str(s), dict(seed=s, private=h))"
C60 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 72 | contains "Apply the identical physical swap on the target and record J0_target−JR_target."
C61 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 73 | contains "K3b R/A three-seed incoming transfer"
C62 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 103 | contains "Use only saved, permitted keys and scalars for cross-seed work"
C63 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 333 | contains "mode_ade minADE6 action_ade"
C64 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_ACCEPT_S5_FINAL_20261224.md | 7 | contains "K3a、K3b 的程序等 T1 跑起来再写，不挡首读。"
C65 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 66 | contains "Each site's release record confirms this."
C66 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 205 | contains "(p-o)@rot"
C67 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 187 | contains "No action violates g − B ≤ D ≤ g"
C68 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 169 | contains "Empty-pool windows are counted and reported."
C69 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\projection_sign_joint.py | 62 | contains "'max_bound_violation_mm': ('max_bound_violation_mm',)}[at[0]]"
C70 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 101 | contains "disclose the deviation with these readings"
C71 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 303 | contains "T1 original input only. A04 noise and curves separated under T1-T4. No such reads here."
C72 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 103 | contains "verify the seed's completed T1 and passing usability result before any T3 access"
C73 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 67 | contains "durably commit the exclusive seed access record"
C74 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 300 | contains "self.journal.commit('reserve-' + str(seed), dict(seed=seed, truth=self.truth.kind, pid=self.pid))"
C75 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 64 | contains "Speed/acceleration-stratified signed Top-1 and CV residuals at 1/2/3 s"
C76 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 219 | contains "prof=profiles(history,actions,targets,speeds,M)"
C77 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\seal37.py | 3 | contains "策略训练开始之前，把这一颗除策略对照"
C78 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\seal37.py | 16 | contains "<out>/early_seal/<seed>/: actions.jsonl, components.npz, seed.json"
C79 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\seal37.py | 20 | contains "writes <out>/early_seal/<seed>/compare.json"
C80 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\seal37.py | 25 | contains "Every step is in try/except: a failure is logged in LOG"
C81 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 14 | contains "ROW E1 PASS"
C82 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 51 | contains "ROW E7 PASS"
C83 | line | T5\cl1338_ndp_t1_prep\SUPP03_NDP_T1_WALK36_AND_C_DRIVE_20261224.md | 28 | contains "总峰值不超过 22,372,084 KiB"
C84 | line | T5\cl1338_ndp_t1_prep\SUPP03_NDP_T1_WALK36_AND_C_DRIVE_20261224.md | 16 | contains "读后按窗号补这一列就行，私有行不用改"
C85 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 79 | contains "x["speed"]>=0 and math.isfinite(x["speed"])"
C86 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 335 | contains "need(p['closed'] == s['projection']['closed'] and p['restricted'] == s['projection']['restricted'], 'S5 receipt')"
C87 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\bind_pc.py | 103 | contains "need(len(projection['rows'])==107 and len(projection['events'])==24,'scope')"
C88 | line | T5\cl1329_keyan11\ndp_s5_port\l241\run_receipt_p01_01_run01.txt | 2 | contains "S5_PROJECTION.json bytes 18890 sha256 25ddde0ac7de052a4a004077337cd9fbbb50a3da6b76d7016185798fc2f86471 lines 1"
C89 | sha | T5\cl1329_keyan11\ndp_s5_port\l241\receipt_p01.py | 943b62d99f20db8627422a132595fd0c9908701560bb26cded5ced88278cb2fa
C90 | sha | T5\cl1329_keyan11\ndp_s5_port\l241\run_receipt_p01_01.py | ff2e0fef9dfa33c5ca168c6acd8ee974248fcf1bf852c48c204bb0d8791d2ac6
C91 | line | T5\cl1329_keyan11\ndp_s5_port\l241\run_receipt_p01_01_run01.txt | 4 | contains "T1_FIELDS match=True rows_107=True events_24=True closed=True restricted=True flags_false=True hex=True"
C92 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 67 | contains "Exhaust established label-free checks first."
C93 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_ACCEPT_S5_FINAL_20261224.md | 5 | contains "写明 10a 只剩 t1_site.py 165、181–185 行没走过"
C94 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10a_01_call01.txt | 2 | contains "CHK_FILE 9500304855db007f4a517346cec06437e8aa8dda6f20b3a4e62fcff7093497da"
C95 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10a_01_call01.txt | 29 | contains "CHK10A_RESULT PASS base True mustfail 12 of 12 dense True deny_opened 0 standin_calls 13"
C96 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\chk10a_01.py | 5 | contains "t1_site's module-level bound_bytes is wrapped so that the locator file is never opened"
C97 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_R08_RULINGS_20261224.md | 5 | contains "正式起跑前的 --dry 必须算出同一个摘要，不同就停。"
C98 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\dry_t1s10_01_call01.txt | 9 | contains "DRY rc=0 seconds=2"
C99 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\dry_t1s10_01_call01.txt | 13 | contains "INVENTORY_MATCH yes aad37f41e1d141f8017f0a7a96cea5fcfbfc17d3026cd053ba05ab384fa3f880"
C100 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\dry_t1s10_01_call01.txt | 8 | contains ""cpus": [8, 11, 15, 16, 17, 18, 21, 22]"
N01 | nocode | 分级说明，不断言代码
```

===== 附件 A3：cl1329_keyan11/ndp_t1_prelaunch/RELEASE_NDP_T1_FINAL01_20261224.md（放行件定稿候选；SHA-256 9740b590b08882e5aa02f41c59fc60420fbcd405a08ff8dbb5a8f125d54657df；194 行）=====

# NDPNet T1 首读放行件（定稿候选 01）

Tier 3 - 若有错，T1 的一次性真值读取可能在花掉之后失败，或读完才发现缺一项；签发之前都能改正 [N01]。
Action: none

科研（11），Claude Code，写于 2026-12-24 13:34，台北时间。照统筹 12-24 验收第 1、2 条 [C84][C85]。**这是定稿候选，不是放行，也不是首读批准。** 本稿取代草稿 01（RELEASE_NDP_T1_DRAFT01_20261224.md，见 [C86]）。比草稿 01 多了三样：〔S5〕三格已填；第三节核清单的摘要由 r10 实测；第五节写进第 10a 步的检查结果。空格只剩两类：〔锁〕科学锁；〔批〕负责人的批示和起止时间。哪个字段归哪一类是我按代码里的用途分的，统筹可以改。

## 一　放行的是什么

- NDPNet T1 首读，一次，不重试 [C02]。尝试号 `NDPNet-CL1330-T1-a01`，目录 `<HOME>/cl1330_ndp_t1_NDPNet-CL1330-T1-a01`，主机 241 [C03][C04]。12-24 11:48 第 10a 步检查结束时这个目录仍不存在 [C87]。
- 三颗依次 20261006、20261007、20261008；第一颗的 reserve 记录写下，这一颗就算用过 [C05]。
- 解释器 `<EVO>/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python`，摘要 181f1035… [C06]。不换 Torch、NumPy、解释器或数值构建。

## 二　钉住的文件

| 件 | SHA-256 | 依据 |
|---|---|---|
| p01 读本包清单 FILES.json | 4ec1182a… | [C07] |
| T1 工具包 kit05 的清单 FILES.json（会话里的 kit_sha256） | ad788ba1… | [C08] |
| kit05 打包件 t1.tgz | ae411dcf… | [C09] |
| 入口 entry37.py（先封从这里进） | 280a2cce… | [C10] |
| 先封 seal37.py | c96bcfd6… | [C11] |
| 原端 t1_run.py（r7，FORMAL_BYTES 已写 32 GiB） | f7dc4997… | [C12] |
| 原端 t1_site.py、t1_outer.py、t1_prog36.py | 5e1ee5e0…、6606e5bc…、2b5e553a… | [C13][C14][C15] |
| 逐窗的量 win35.py、终点误差 fde33.py、出手标志 flags31.py、收件 accept30.py | b400a7d5…、cb929328…、4e81e2c8…、dceb6085… | [C16][C17][C18][C19] |
| 判读 t1_judge_r2.py | 14dc5f63… | [C20] |
| 导出程序 ndpx3.py（原样，不改） | 0a90b843… | [C21] |
| 终点误差登记页（负责人 12-23 11:33 已签） | 69467957… | [C22] |
| S5 投影回执 S5_PROJECTION.json（起跑时原样放进 launch/） | 25ddde0a… | [C88] |

工具包里其余各件（bind_pc、env_link_pc、training30 和三份 records）照 kit05 清单，不另列 [C08]。kit05 与 r07 用的 kit04 只差三件：entry37 替 entry36，seal37 替 seal36，t1_run r7 替 r6；原因是 r07 在 241 上三颗的先封都被 seal36 拒掉（见第六节第 2 条）。统筹 12-24 已批准这一换 [C77]。

## 三　运行设置（负责人签）

| 项 | 值 | 代码 | 依据 |
|---|---|---|---|
| 读本的拟合内存上限 | 34,359,738,368 字节（32 GiB） | t1_run.py 66、170 行 [C23][C24] | 补充三第一节第 1 条 [C25] |
| 策略训练线程 | 8 | t1_run.py 68 行 [C26] | 补充一第二节第 1 条 [C27] |
| 核 | 写死 r07 用过的 8 个：[8, 11, 15, 16, 17, 18, 21, 22]（不含 0、1、3） | t1_run.py 65、166 行 [C28][C29] | 统筹 12-24 批复第 2 条 [C68]；r07 [C59] |
| 策略步数、计时步数 | 正式：null、0 | t1_run.py 170 行 [C24] | 计时只在演练里 |
| 主表两次拟合 | 单线程（BLAS 环境变量 1，torch 线程 1） | t1_run.py 262–263 行 [C30] | 照 S5 |
| 先封 | 每颗策略训练之前写 `restricted/early_seal/<颗>/` 五个文件并比对；写之前查不含坐标和逐帧误差，只有每行的物体编号列表 `slots`、`outside` 全是整数时放过 | seal37.py 17、46、123、136 行 [C31][C61][C63][C32] | 补充二、补充三 |
| 最晚起跑时间（会话 end_ns） | 〔批〕 | t1_run.py 176 行 [C33] | — |

**核清单为什么写死。** 环境记录里写着这 8 个核的编号 [C34]，数值清单把环境记录的摘要收进去 [C35]，正式会话的数值清单摘要必须等于当场算出来的值，不等就停 [C36]；数值清单的复核要钉住这个摘要 [C37]。所以换一组核，数值清单摘要就变，复核也得重做。统筹 12-24 批定：写死 r07 用过的 8 个核和它在 241 上算出的数值清单摘要 aad37f41… [C68][C59][C60]。

**kit05 下这组核的摘要已实测。** 12-24 11:46 在 241 上用演练号 r10、kit05、32 GiB、写死的这 8 个核只空跑一次，退出码 0，打印的数值清单摘要等于 aad37f41… [C89][C90][C91]。环境记录里没有模式一项 [C92]，所以正式模式算出的也应是它；正式起跑前的 --dry 再算一次，不同就停（第五节第 2 条）。

## 四　会话里的外部字段

| 字段 | 填什么 | 类 |
|---|---|---|
| positive_control | `25ddde0ac7de052a4a004077337cd9fbbb50a3da6b76d7016185798fc2f86471`：S5 投影回执文件的摘要 [C88][C106]（代码里当作 k6_receipt 用 [C38]，见下面的说明） | 〔S5〕已填 |
| projection.closed | `736dfa05751b06dec976f6c88384154369c749bed7c64fab1853f517a23b19e2`：S5 收货记录 #11449 的输出摘要 [C93][C107] | 〔S5〕已填 |
| projection.restricted | `ac384d0f8e68f6bbb7967d5a69d80fcbb456c1e8a99b4f6e44a2970a31073c27`：S5 的 E9.json 摘要 [C94][C108] | 〔S5〕已填 |
| launch/S5_PROJECTION.json | 本机受限目录那一份原样放进正式根 launch/：18,890 字节、一行，107 行、24 个事件，两个摘要与上两行相同，本机已核 [C88][C95][C39][C40][C41] | 〔S5〕已填 |
| source | T1 所用来源的记录摘要；DenseTNT T1 填的是它的启用记录 [C42] | 〔锁〕 |
| fixed_decision_sha256 | 固定决定的记录摘要 [C43] | 〔锁〕 |
| inventory_review_sha256 | 数值清单复核的摘要，复核须钉住下一行 [C37] | 〔锁〕 |
| numeric_inventory_sha256 | aad37f41…（全长见 C60；r07 算出，r10 在 kit05 下复算相同；统筹 12-24 批定）[C60][C68][C89] | 已定（随核清单） |
| clearance | 负责人首读批示的摘要；DenseTNT T1 填的是负责人的裁定 [C42] | 〔批〕 |
| release_sha256 | 本放行件定稿后的摘要，写进会话；原端核这一份 [C44] | 定稿时算 |

**正控这一格为什么填投影回执。** 代码对这一格只核 64 位十六进制的格式，并核 proof 里的 k6_receipt 与它相等；而 proof 里的值就是从这一格取的 [C96][C38][C97][C98]。所以填什么由记录的含义定，代码不分。DenseTNT T1 填的是它的 K6 验收件的摘要 [C99][C100]。NDPNet 的正控是 S5；统筹 12-24 验收的是 S5 收货，内容核在验收之后由 receipt_p01 做，结果就是这份投影回执 [C84]。我填投影回执，因为它是 T1 真正读进去的那份文件；统筹若要照 DenseTNT 填验收件的摘要，改这一格即可，不影响别的格。

正式会话里这些字段都不得是演练用的假值，absent 和 fake 都必须是空表 [C45]。读本自己在花费前再核 source、clearance、positive_control 三格的格式 [C46]。

## 五　起跑

1. 起跑条件（统筹 12-24 批复第 3 条）：S5 已收货并经统筹验收；MTR 已让出这 8 个核；内存和磁盘够 [C71]。不再要求这 8 个核都空闲 [C71]。内存和磁盘照守候用的门槛：起跑前读 /home 剩余空间和可用内存，低于 20 GiB、40 GiB 就等 [C47]。“MTR 已让出”我起跑前只读核一次：MTR 各进程允许用的核（/proc 里的 Cpus_allowed_list）与这 8 个核没有交集；这是我提的核法，统筹已照办 [C101]。S5 收货已经统筹验收 [C84]。
2. 只空跑一次（--dry，用正式会话，日志不写一个字，不花费）：正式模式下算出的数值清单摘要与会话里写的 aad37f41… 不同，t1_run 当场停，退出不为 0 [C36][C68]；空跑那一行还打印核清单、算出的摘要、已编译、9 个训练文件、10 个绑定输入 [C48]，都须与本放行件相同，不同就停，不起正式。这一次空跑也是正式分支（正式号、放行件摘要、正式外部字段、S5 投影回执、数值清单比对）在 241 上的第一次实跑 [C102]。
3. 首读仍要负责人批（第七节）[C71]。由外层启动方起，只起一次，不重试 [C49]。
4. 跑完：在 241 上跑 t1_judge_r2，只出状态行；用 ndpx3 导出；访问日志照登记补记。
5. 时长：演练里计时项外推的总时长受负载影响太大，不作依据；参考值是 DenseTNT 实测 14.2 小时；不再加测；正式跑起来后，按第一颗已完成的拟合推算 [C72]。
6. 第 10a 步（正式真值来源的计划）：12-24 在 241 上用 kit05 原样的代码、真实名册和缓存走过，12 个必须不通过的改动都停在预定那一行 [C103]；**只剩 t1_site.py 165、181–185 行没走过** [C104]。那次定位文件换成了替身，159 行没打开真文件，162–164 行解析的是替身 [C105]。这几行与 DenseTNT 首读的对应行逐字相同，定位文件、名册、缓存的摘要也相同，DenseTNT 在 241 上用同一个解释器走过（旁证，详见走查表定稿候选第 10a 行）。
7. 花费之后、NDPNet 没走过的两步：逐窗读场景、全步数 8 线程的策略训练。都只有 DenseTNT 的旁证（同一份代码、同一解释器、同一批场景）；详见走查表定稿候选第 16、19 行。

## 六　要披露的

1. 策略训练 8 个线程，与 DenseTNT T1 相同；S5 正控是 1 个线程 [C50][C51]。只影响策略对照，不影响主表。
2. 先封：每颗在策略训练之前把本颗三件写一份到 early_seal 下，并与正式写出的比对。r07 上三颗的先封都被我自己的 seal36 拒掉（每行的物体编号列表恰好 30 个，被当成了坐标），正式写出不受影响，六个文件与 r03 逐字节相同 [C65][C66]；改成 seal37 后在 r08 上重验：三颗都在策略训练之前封上，比对都相同 [C78][C79]，先封件里查不到坐标和逐帧误差 [C80]。导出程序取回的东西里没有先封件，塞进一件都被拒 [C81][C82]。
3. 内存上限 32 GiB；带先封整链在 241 上的总峰值：r07 为 16,586,728 KiB，但那次先封没写出 [C67]；r08 为 16,577,036 KiB，先封写了盘 [C83]；底是 22,372,084 KiB [C52]。
4. 终点误差五项照已签的登记页算；W4_FDE、W2_FDE 只算主先验视图 F0-29 [C22][C53]。
5. 输入里的 speed 是第 20 帧的速度；读后按窗号补这一列 [C54]。
6. 坐标：增补要求各站的放行件确认用的是目标在预测时刻的朝向对齐坐标系 [C55]。NDPNet 走 sqlite 这一路 [C58]，读本把每个动作的轨迹减去目标原点、再乘以按目标朝向建的旋转矩阵 [C56][C57]，本放行件据此确认。
7. 正控一格填的是 S5 投影回执的摘要，不是验收件的摘要；理由见第四节。

## 七　负责人

- 首读批示：〔批〕
- 起止时间：〔批〕

```claims
C02 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 363 | contains "No retries."
C03 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 62 | contains "FORMAL = re.compile(r'NDPNet-CL1330-T1-a[0-9]{2}')"
C04 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 143 | contains "root = HOME / ('cl1330_ndp_t1_' + att)"
C05 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 13 | contains "that mark dies with the process and is never a record."
C06 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 60 | contains "PY_SHA = '181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'"
C07 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 64 | contains "P01 = '4ec1182aa3009f6aee162391c804f0f5c7c59d11e0f0212b30ba04160c21a952'"
C08 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\FILES.json | ad788ba155265eb8c74ba2f0284a59800352fbb469db9f550aaabdaa18576af6
C09 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1.tgz | ae411dcf1cb14fd26d13a003be674733e6b5f04f33efb26c3205e3c36b3d4294
C10 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\entry37.py | 280a2ccec76f71aad25d3ca86fccba68759261c29819193a5221246d283f3ce1
C11 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\seal37.py | c96bcfd6f0475c7cdc9a0cd0db8c1addd3d49eb55955de2ee3166659150ce01a
C12 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | f7dc4997500222aeab05f7dd12fa00f9a0d4e3e4b4fac815f02d54ae7e462806
C13 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 5e1ee5e0fc25201fdeb60917b8c156e11014ab1186b57c624ff1f51522390b0b
C14 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_outer.py | 6606e5bc1412be38597699aca1f451be346485fd6963727d6aadafe546572602
C15 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_prog36.py | 2b5e553a99077ea0d06ee38bd4ad30a385eb9942e932782a3a8aa6aaf737c1f1
C16 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\win35.py | b400a7d51a23ca9b94b06b5f7efb0d1962d2e2a758c47e3b9778649d13673356
C17 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\fde33.py | cb9293281c3e3270f6d00cdaeaa3485ae65e76924a0f78d9f3d36fa54a18a1a4
C18 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\flags31.py | 4e81e2c8d75bafb70e73661377b347e3d754111d1e32b509156ec930abaea2bc
C19 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\accept30.py | dceb60852eff04090313f82cbc21ce4b03e1e8c0246a77d2e8f2f115f630f65d
C20 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_judge_r2.py | 14dc5f634e53f464cdd05e38d68cbe7e2ecf16f62f01afe5d9780a0f0d639484
C21 | sha | T5\cl1329_keyan11\ndp_t1\r4\export\ndpx3.py | 0a90b8439bfdb07ea6f4aeaff4413654319e65f8262d4a8b0a758f5b7960b84f
C22 | line | T5\cl1329_keyan11\ORDER_OWNER_FDE_REG_SIGNED_20261223.md | 5 | contains "69467957e9a2f6f94063384e8cbda8bc203d3ee906207cff0cbde4263a3c71c4"
C23 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 66 | contains "FORMAL_BYTES = 34359738368"
C24 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 170 | contains "need(s['worker_bytes'] == FORMAL_BYTES and s['policy_steps'] is None and s['timing_steps'] == 0,"
C25 | line | T5\cl1338_ndp_t1_prep\SUPP03_NDP_T1_WALK36_AND_C_DRIVE_20261224.md | 12 | contains "内存上限定 32 GiB（34,359,738,368 字节）"
C26 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 68 | contains "POLICY_THREADS = 8"
C27 | line | T5\cl1338_ndp_t1_prep\SUPP01_NDP_T1_RUNTIME_20261223.md | 22 | contains "策略训练改回代码默认的 8 个线程"
C28 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 65 | contains "S5_CPUS = (0, 1, 3)"
C29 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 166 | contains "and c == sorted(set(c)) and not set(c) & set(S5_CPUS), 'cpus')"
C30 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 262 | contains "torch.set_num_threads(1)"
C31 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\seal37.py | 17 | contains "(the three files' digests and the stage 'before policy training');"
C32 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\seal37.py | 136 | contains "stage='before policy training', files=files"
C33 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 176 | contains "need(type(s['end_ns']) is int and s['end_ns'] > time.time_ns(), 'end')"
C34 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 305 | contains "cpus=s['cpus'], kernel_memory_bytes=s['worker_bytes'], device='cpu')"
C35 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 311 | contains "record_sha256=sha(envbytes)"
C36 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 314 | contains "need(sha(inv) == s['numeric_inventory_sha256'], 'numeric inventory')"
C37 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\env_link_pc.py | 4 | contains "The official review must bind the completed inventory hash."
C38 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 324 | contains "k6_receipt=links['positive_control']"
C39 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 72 | contains "PROJECTION = ('closed', 'restricted')"
C40 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 335 | contains "'S5 receipt')"
C41 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\bind_pc.py | 103 | contains "need(len(projection['rows'])==107 and len(projection['events'])==24,'scope')"
C42 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\pair24.py | 137 | contains "source=ACTIVE_T1,clearance=approval['ruling']"
C43 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\env_link_pc.py | 73 | contains "need_keys = ('fixed_decision_sha256','numeric_inventory_sha256','inventory_review_sha256')"
C44 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 233 | contains "need(sha((root / 'launch/RELEASE.md').read_bytes()) == s['release_sha256'], 'release file')"
C45 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 149 | contains "need(s['absent'] == [] and s['fake'] == [], 'formal: nothing absent, nothing fake')"
C46 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 110 | contains "for k in ("source","clearance","positive_control"):"
C47 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\sup_t1s8_01.sh | 85 | contains "MemAvailable"
C48 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 353 | contains "line = dict(dry='ok', attempt=s['attempt'], mode=s['mode'], cpus=s['cpus'], pin=pin, numeric_inventory=sha(inv),"
C49 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_outer.py | 20 | contains "p = subprocess.Popen([sys.executable, '-I', '-B', str(root / 't1/t1_run.py'), session, digest],"
C50 | line | T5\cl1338_ndp_t1_prep\DISPATCH_NDP_T1_PREP_20261223.md | 26 | contains "DenseTNT T1 的策略训练用的是代码默认值，读本里默认是 8"
C51 | line | T5\cl1338_ndp_t1_prep\DISPATCH_NDP_T1_PREP_20261223.md | 22 | contains "S5 在进程里设成 1"
C52 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10457_<HOST-IP>\stdout.txt | 1 | contains "22372084"
C53 | line | T5\cl1329_keyan11\ORDER_OWNER_FDE_REG_SIGNED_20261223.md | 6 | contains "W4_FDE、W2_FDE 只算主先验视图 F0-29"
C54 | line | T5\cl1338_ndp_t1_prep\SUPP03_NDP_T1_WALK36_AND_C_DRIVE_20261224.md | 16 | contains "输入里的 `speed` 就是第 20 帧的速度"
C55 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 66 | contains "Each site's release record confirms this."
C56 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 205 | contains "(p-o)@rot"
C57 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 99 | contains "angle = meta["heading"] if model.adapter == "sqlite" else 0."
C58 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 33 | contains ""NDPNet": Model(31,"sqlite",6,"S5",("geometry","sigmoid"),True)}"
C59 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s7_admin_01_call01.txt | 13 | contains "F cpus [8, 11, 15, 16, 17, 18, 21, 22]"
C60 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s7_admin_01_call01.txt | 44 | contains "aad37f41e1d141f8017f0a7a96cea5fcfbfc17d3026cd053ba05ab384fa3f880"
C61 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\seal37.py | 46 | contains "ID_FIELDS = ('slots', 'outside')"
C63 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\seal37.py | 123 | contains "if not (all(clean_row(s) for s in scenes) and clean(rest)"
C65 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\seal_why_01_call01.txt | 2 | contains "SEAL 20261006 seal ValueError \| truth coordinates or per-frame errors in an item"
C66 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s7_01_call01.txt | 19 | contains "ROW E2 PASS"
C67 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s7_01_call01.txt | 27 | contains "maxrss_kib 16586728 limit_kib 22372084"
C68 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_R08_RULINGS_20261224.md | 5 | contains "放行件写死 r07 的 8 个核（8、11、15、16、17、18、21、22）和清单摘要 aad37f41…。正式起跑前的 --dry 必须算出同一个摘要，不同就停。"
C71 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_R08_RULINGS_20261224.md | 6 | contains "起跑条件改成：S5 已收货并经我验收，MTR 已让出这 8 个核，内存和磁盘够。不再要求 8 个核都空闲。首读仍要负责人批。"
C72 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_R08_RULINGS_20261224.md | 7 | contains "写明这个算法受负载影响太大，参考值是 DenseTNT 实测 14.2 小时。不用再加测；正式跑起来后，按第一颗已完成的拟合推算。"
C77 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_R08_RULINGS_20261224.md | 4 | contains "seal36/entry36 换成 seal37/entry37、kit05，批准，写进报告的偏离一节。"
C78 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 14 | contains "ROW E1 PASS"
C79 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 9 | contains "s_before_first_policy_start 65.3"
C80 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 51 | contains "ROW E7 PASS"
C81 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 27 | contains "E4 rc 0 opened_files 10 names ['journal/primary', 'restricted/20261006/seed.json'"
C82 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 32 | contains "ROW E4 PASS"
C83 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 33 | contains "E5 exit_rc 0 maxrss_kib 16577036 limit_kib 22372084"
C84 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_ACCEPT_S5_FINAL_20261224.md | 4 | contains "照你 12-22 的计划用 receipt_p01.py 核 S5 内容，出投影回执，填放行件〔S5〕三格。"
C85 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_ACCEPT_S5_FINAL_20261224.md | 5 | contains "走查表、证据清单、放行件各出定稿候选（新文件）：并进 r10 实测和 10a 的结果"
C86 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\RELEASE_NDP_T1_DRAFT01_20261224.md | 59c5b9f7dd3e3772f65c7eebf2a824676bde91d59b26816de0520fa35f01635e
C87 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10a_01_call01.txt | 30 | contains "AFTER real_root=ABSENT restricted=ABSENT journal=0 admin=0"
C88 | line | T5\cl1329_keyan11\ndp_s5_port\l241\run_receipt_p01_01_run01.txt | 2 | contains "S5_PROJECTION.json bytes 18890 sha256 25ddde0ac7de052a4a004077337cd9fbbb50a3da6b76d7016185798fc2f86471 lines 1"
C89 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\dry_t1s10_01_call01.txt | 13 | contains "INVENTORY_MATCH yes aad37f41e1d141f8017f0a7a96cea5fcfbfc17d3026cd053ba05ab384fa3f880"
C90 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\dry_t1s10_01_call01.txt | 9 | contains "11:46:13 DRY rc=0 seconds=2"
C91 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\dry_t1s10_01_call01.txt | 8 | contains ""cpus": [8, 11, 15, 16, 17, 18, 21, 22]"
C92 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 302 | contains "envdoc = dict(host='241', python=sys.version.split()[0], numpy=np.__version__, torch=torch.__version__,"
C93 | line | T5\cl1329_keyan11\ndp_s5_port\l241\run_receipt_p01_01_run01.txt | 1 | contains "record 11449 closed 736dfa05751b06dec976f6c88384154369c749bed7c64fab1853f517a23b19e2"
C94 | line | T5\cl1329_keyan11\ndp_s5_port\l241\run_receipt_p01_01_run01.txt | 1 | contains "restricted ac384d0f8e68f6bbb7967d5a69d80fcbb456c1e8a99b4f6e44a2970a31073c27"
C95 | line | T5\cl1329_keyan11\ndp_s5_port\l241\run_receipt_p01_01_run01.txt | 4 | contains "T1_FIELDS match=True rows_107=True events_24=True closed=True restricted=True flags_false=True hex=True"
C96 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 111 | contains "need(re.fullmatch("[0-9a-f]{64}",cfg[k]) is not None,k)"
C97 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\bind_pc.py | 108 | contains "need(evidence['k6_receipt']==cfg['positive_control'] and evidence['method']=='S5','independent acceptance')"
C98 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\adapter_r3.py | 24 | contains "need(digest(e['k6_receipt'])==config['positive_control'])"
C99 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\pair24.py | 138 | contains "positive_control=approval['accepted_K6']"
C100 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\worker24.py | 125 | contains "need(sha(k6)==u['accepted_K6'] and sha(private)==u['T1_private'] and k6 and private)"
C101 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_ACCEPT_DRY_10A_20261224.md | 4 | contains "MTR 已让出"
C102 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 5 | contains "A real run is started only by <root>/t1/t1_outer.py.  --dry runs every step before the journal (platform, session,"
C103 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10a_01_call01.txt | 29 | contains "CHK10A_RESULT PASS base True mustfail 12 of 12 dense True deny_opened 0 standin_calls 13"
C104 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_ACCEPT_S5_FINAL_20261224.md | 5 | contains "写明 10a 只剩 t1_site.py 165、181–185 行没走过"
C105 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\chk10a_01.py | 5 | contains "t1_site's module-level bound_bytes is wrapped so that the locator file is never opened"
C106 | sha | T5\cl1329_keyan11\ndp_s5_port\l241\restricted_pc\S5_PROJECTION.json | 25ddde0ac7de052a4a004077337cd9fbbb50a3da6b76d7016185798fc2f86471
C107 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\11449_<HOST-IP>\stdout.txt | 736dfa05751b06dec976f6c88384154369c749bed7c64fab1853f517a23b19e2
C108 | sha | T5\cl1329_keyan11\ndp_s5_port\l241\restricted_pc\E9.json | ac384d0f8e68f6bbb7967d5a69d80fcbb456c1e8a99b4f6e44a2970a31073c27
N01 | nocode | 分级说明，不断言代码
```

===== 附件 B1：kit05/t1/t1_outer.py（正式工具包 kit05；SHA-256 6606e5bc1412be38597699aca1f451be346485fd6963727d6aadafe546572602；29 行）=====

````python
    1| """NDPNet T1 outer record on 241 (research 11, 2026-12-23), as S5 code/outer5.py (exit241.json of K6 a03).
    2| usage: python -I -B <root>/t1/t1_outer.py <root> <session json> <session sha256>
    3| Starts <root>/t1/t1_run.py once with the same interpreter and the S5 lane environment, no retry, waits, and writes
    4| <root>/admin/exit.json exclusively: exit code, start/end wall clock, elapsed ns, peak resident KiB, user and system CPU
    5| seconds.  Reads no result."""
    6| import json, os, subprocess, sys, time
    7| from pathlib import Path
    8| 
    9| root, session, digest = Path(sys.argv[1]), sys.argv[2], sys.argv[3]
   10| assert sys.flags.isolated and sys.dont_write_bytecode and os.environ.get('CUDA_VISIBLE_DEVICES') == ''
   11| assert root.parent == Path('<HOME>') and root.name.startswith('cl1330_ndp_t1_')
   12| assert Path(__file__).resolve() == root / 't1/t1_outer.py' and Path(session).parent == root / 'launch'
   13| exit_file = root / 'admin' / 'exit.json'
   14| fd = os.open(exit_file, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
   15| env = {k: v for k, v in os.environ.items() if k in ('PATH', 'LANG', 'LC_ALL', 'HOME', 'USER')}
   16| env.update(CUDA_VISIBLE_DEVICES='', OMP_NUM_THREADS='1', MKL_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1',
   17|            NUMEXPR_NUM_THREADS='1', VECLIB_MAXIMUM_THREADS='1')
   18| child_out = open(root / 'admin' / 'child.txt', 'xb')
   19| start_ns, t0 = time.time_ns(), time.monotonic_ns()
   20| p = subprocess.Popen([sys.executable, '-I', '-B', str(root / 't1/t1_run.py'), session, digest],
   21|                      cwd=str(root), env=env, stdin=subprocess.DEVNULL, stdout=child_out, stderr=subprocess.STDOUT)
   22| _, status, ru = os.wait4(p.pid, 0)
   23| rec = dict(pid=p.pid, rc=os.waitstatus_to_exitcode(status), start_ns=start_ns, end_ns=time.time_ns(),
   24|            elapsed_ns=time.monotonic_ns() - t0, maxrss_kib=ru.ru_maxrss, user_s=ru.ru_utime, system_s=ru.ru_stime)
   25| p.returncode = rec['rc']
   26| child_out.close()
   27| os.write(fd, (json.dumps(rec, sort_keys=True) + '\n').encode())
   28| os.fsync(fd)
   29| os.close(fd)
````

===== 附件 B2：kit05/t1/t1_run.py（正式工具包 kit05；SHA-256 f7dc4997500222aeab05f7dd12fa00f9a0d4e3e4b4fac815f02d54ae7e462806；450 行）=====

````python
    1| """NDPNet T1 original-side worker on 241 (research 11, 2026-12-23; dispatch DISPATCH_NDP_T1_PREP_20261223.md fac015c0...
    2| sections 1-3 and 5; owner 12-23: run settings as S5).  One process, one attempt, no retry.
    3| 
    4| usage: python -I -B <root>/t1/t1_run.py <session json> <session sha256> [--dry]
    5| A real run is started only by <root>/t1/t1_outer.py.  --dry runs every step before the journal (platform, session,
    6| root and both inventories, CPU pin, single-thread settings, imports and version(), configuration, evidence link,
    7| training catalogue and the nine training-file digests, presence of the ten bound inputs) and prints one line; it writes
    8| nothing.  Order of a real run:
    9|   platform guard (as S5 site_entry.platform_guard) -> session -> root, package and kit inventories -> CPU pin ->
   10|   torch threads 1 -> entry32.version() (imports main and, through main.code(), tables29) -> policy threads 1 and kernel
   11|   memory limit 20 GiB (S5 entry5.py lines 125-143) -> configuration, evidence, numeric inventory -> environment record
   12|   -> journal 'begin' -> entry32.bind -> once() (per seed: journal reserve-<seed> before the truth source) -> journal
   13|   'complete' -> result.json.
   14| Modes: 'formal' (FormalTruth, real attempt pattern, no fake field, nothing absent, release file present) and
   15| 'rehearsal' (SyntheticTruth, LabelGuard, the fake attempt pattern, every external field a labelled fake, the
   16| addendum may be listed absent to show the joint projection's own failure).  A rehearsal session naming the real attempt
   17| pattern or the real root is refused before anything is touched.  end_ns is the latest start; there is no timer.
   18| Version r5 (research 11, 2026-12-23, ndp_t1/r5/host241): supplement SUPP01_NDP_T1_RUNTIME_20261223.md (b26f3df4...)
   19| section 2 items 1 and 3, the owner's 20:50 "8 个线程...同意", and SUPP02 (ed9732bc...) section 1:
   20|   - policy training goes back to the policy core's default of 8 threads (core.Config(); r4 forced threads=1); the
   21|     session names 8 pinned cores ('cpus', none of S5's 0, 1, 3); the main-table fits run as before (BLAS environment 1,
   22|     torch threads 1, and torch threads set back to 1 after each seed's policy training);
   23|   - the entry is r5 (entry35: win35, the per-window quantities of SUPP01 section 3, before flags31 and fde33);
   24|   - 'worker_bytes' (the reader's kernel memory limit) is a session value: a rehearsal may give 20 to 48 GiB, to measure
   25|     the peak; a formal session is refused until FORMAL_BYTES is set from the measured peaks (SUPP02 section 1: "余量由
   26|     我据这几个数定");
   27|   - a rehearsal session may set 'policy_steps' [1, 2, 3] (the local quick walk's policy budgets) and 'timing_steps'
   28|     200 (per learned policy, the seconds per step at 8 threads); a formal session must give null and 0;
   29|   - t1_prog35.Progress writes progress lines into admin/log.jsonl (seed, fit, fit stage, policy, policy fit, private,
   30|     joint; resident memory with each line; each seed's own peak).
   31| No other change.
   32| Version r5b (ndp_t1/r5/host241b): imports t1_prog36 (the timing with one discarded warm-up fit) in place of t1_prog35.
   33| No other change.
   34| Version r6 (ndp_t1/r5/host241c; SUPP03_NDP_T1_WALK36_AND_C_DRIVE_20261224.md 43ab8a21..., sections 1 and 2): the entry
   35| is r6 (entry36, which enters seal36 first: each seed's early seal before its policy training); seal36 joins the module
   36| place check and the watch list; result.json carries seal_log; FORMAL_BYTES is 34,359,738,368 (32 GiB, SUPP03 section 1
   37| item 1).  No other change.
   38| Version r7 (ndp_t1/r5/host241d, 2026-12-24): the entry is r7 (entry37 with seal37: the rows' object-id lists 'slots'
   39| and 'outside' pass the seal's no-coordinates check when every entry is an integer; on 241 the r07 walk refused every
   40| seal on them).  seal37 replaces seal36 in the import, the module place check, the watch list and seal_log.  No other
   41| change.
   42| Exit codes: 0 once() returned (result.json written); 1 fault (after the journal 'begin': result.json written; before it:
   43| traceback only, nothing written in the journal); 2 refused by a check before 'begin' (session, platform, root,
   44| inventories, settings, configuration), nothing written in the journal."""
   45| import functools
   46| import hashlib
   47| import json
   48| import os
   49| import re
   50| import resource
   51| import socket
   52| import stat
   53| import sys
   54| import time
   55| import traceback
   56| from copy import deepcopy
   57| from pathlib import Path, PurePosixPath
   58| 
   59| PY = '<EVO>/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
   60| PY_SHA = '181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'
   61| HOME = Path('<HOME>')
   62| FORMAL = re.compile(r'NDPNet-CL1330-T1-a[0-9]{2}')
   63| REHEARSAL = re.compile(r'NDPNet-T1-REHEARSAL-r[0-9]{2}')
   64| P01 = '4ec1182aa3009f6aee162391c804f0f5c7c59d11e0f0212b30ba04160c21a952'
   65| S5_CPUS = (0, 1, 3)
   66| FORMAL_BYTES = 34359738368          # 32 GiB, SUPP03 section 1 item 1 (from the measured peaks, SUPP02 section 1)
   67| REHEARSAL_BYTES = (20 * 2 ** 30, 48 * 2 ** 30)
   68| POLICY_THREADS = 8
   69| SHORT_STEPS = [1, 2, 3]
   70| TIMING_STEPS = 200
   71| EXTERNAL = ('source', 'clearance', 'positive_control', 'fixed_decision_sha256', 'inventory_review_sha256')
   72| PROJECTION = ('closed', 'restricted')
   73| FAKE = 'NDPNet-T1-REHEARSAL-FAKE-NOT-A-RECEIPT:'
   74| ENTRY = 'tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main'
   75| ADDENDUM = ('tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/governing/'
   76|             'projection_sign/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md')
   77| KEYS = {'attempt', 'mode', 'root', 'package_sha256', 'kit_sha256', 'absent', 'cpus', 'worker_bytes', 'policy_threads',
   78|         'policy_steps', 'timing_steps', 'end_ns', 'release_sha256', 'external', 'projection', 'numeric_inventory_sha256',
   79|         'fake'}
   80| THREAD_ENV = ('OMP_NUM_THREADS', 'MKL_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'NUMEXPR_NUM_THREADS',
   81|               'VECLIB_MAXIMUM_THREADS')
   82| SEEDS = (20261006, 20261007, 20261008)
   83| WATCH = ('tables29', 'tables21', 'executed29', 'gain20', 'main', 'fde33', 'flags31', 'win35', 'seal37')
   84| 
   85| 
   86| class Refused(Exception):
   87|     pass
   88| 
   89| 
   90| def need(ok, why):
   91|     if not ok:
   92|         raise Refused(why)
   93| 
   94| 
   95| def sha(b):
   96|     return hashlib.sha256(b).hexdigest()
   97| 
   98| 
   99| def fake(name):
  100|     return sha((FAKE + name).encode())
  101| 
  102| 
  103| def token(h):
  104|     need(type(h) is str and re.fullmatch('[0-9a-f]{64}', h) is not None, 'digest')
  105|     return h
  106| 
  107| 
  108| def parse(raw):
  109|     def unique(items):
  110|         d = dict(items)
  111|         need(len(d) == len(items), 'duplicate key')
  112|         return d
  113|     return json.loads(raw, object_pairs_hook=unique)
  114| 
  115| 
  116| def platform():
  117|     import ctypes
  118|     need(os.getuid() == os.geteuid() == 1000090 and socket.gethostname() == '<HOST-NAME-241>', 'host')
  119|     need(sys.flags.isolated and sys.dont_write_bytecode and os.environ.get('CUDA_VISIBLE_DEVICES') == '', 'flags')
  120|     need(all(os.environ.get(k) == '1' for k in THREAD_ENV), 'thread environment')
  121|     need(sys.executable == PY and sha(Path(PY).read_bytes()) == PY_SHA, 'interpreter')
  122|     os.umask(0o077)
  123|     resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
  124|     c = ctypes.CDLL(None)
  125|     need(c.prctl(4, 0, 0, 0, 0) == 0, 'dumpable')
  126|     os.nice(19 - os.nice(0))
  127|     need(os.nice(0) == 19 and c.syscall(251, 1, 0, 3 << 13) == 0 and c.syscall(252, 1, 0) >> 13 == 3, 'nice')
  128| 
  129| 
  130| def session(path, digest):
  131|     """Pure: reads only the session file.  Refuses before the root is touched."""
  132|     path = Path(path)
  133|     raw = path.read_bytes()
  134|     need(sha(raw) == token(digest), 'session digest')
  135|     s = parse(raw)
  136|     need(set(s) == KEYS, 'session keys')
  137|     mode, att = s['mode'], s['attempt']
  138|     need(mode in ('formal', 'rehearsal') and type(att) is str, 'mode')
  139|     if mode == 'formal':
  140|         need(FORMAL.fullmatch(att) is not None, 'formal attempt')
  141|     else:
  142|         need(REHEARSAL.fullmatch(att) is not None and FORMAL.search(att) is None, 'rehearsal attempt')
  143|     root = HOME / ('cl1330_ndp_t1_' + att)
  144|     need(s['root'] == str(root) and path.parent == root / 'launch', 'root')
  145|     if mode == 'rehearsal':
  146|         need(not root.name.startswith('cl1330_ndp_t1_NDPNet-CL1330'), 'rehearsal root')
  147|     need(set(s['external']) == set(EXTERNAL) and set(s['projection']) == set(PROJECTION), 'external keys')
  148|     if mode == 'formal':
  149|         need(s['absent'] == [] and s['fake'] == [], 'formal: nothing absent, nothing fake')
  150|         for k in EXTERNAL:
  151|             need(token(s['external'][k]) != fake(k), 'formal external ' + k)
  152|         for k in PROJECTION:
  153|             need(token(s['projection'][k]) != fake(k), 'formal projection ' + k)
  154|         need(token(s['release_sha256']) != fake('release'), 'formal release')
  155|         token(s['numeric_inventory_sha256'])
  156|     else:
  157|         need(s['absent'] in ([], [ADDENDUM]), 'rehearsal absent')
  158|         need(s['fake'] == sorted(EXTERNAL + PROJECTION + ('release',)), 'rehearsal fakes listed')
  159|         need(all(s['external'][k] == fake(k) for k in EXTERNAL), 'rehearsal external fakes')
  160|         need(all(s['projection'][k] == fake(k) for k in PROJECTION), 'rehearsal projection fakes')
  161|         need(s['release_sha256'] == fake('release') and s['numeric_inventory_sha256'] is None, 'rehearsal release')
  162|     need(s['package_sha256'] == P01, 'package')
  163|     token(s['kit_sha256'])
  164|     c = s['cpus']
  165|     need(type(c) is list and len(c) == POLICY_THREADS and all(type(x) is int and x >= 0 for x in c)
  166|          and c == sorted(set(c)) and not set(c) & set(S5_CPUS), 'cpus')
  167|     need(s['policy_threads'] == POLICY_THREADS, 'policy threads')
  168|     if mode == 'formal':
  169|         need(FORMAL_BYTES is not None, 'formal memory limit not set')
  170|         need(s['worker_bytes'] == FORMAL_BYTES and s['policy_steps'] is None and s['timing_steps'] == 0,
  171|              'formal run settings')
  172|     else:
  173|         need(type(s['worker_bytes']) is int and REHEARSAL_BYTES[0] <= s['worker_bytes'] <= REHEARSAL_BYTES[1]
  174|              and s['worker_bytes'] % 2 ** 30 == 0, 'rehearsal memory limit')
  175|         need(s['policy_steps'] in (None, SHORT_STEPS) and s['timing_steps'] in (0, TIMING_STEPS), 'rehearsal steps')
  176|     need(type(s['end_ns']) is int and s['end_ns'] > time.time_ns(), 'end')
  177|     return s, root, raw
  178| 
  179| 
  180| def inventory(folder, pin, absent):
  181|     m = parse(Path(folder, 'FILES.json').read_bytes())
  182|     need(sha(Path(folder, 'FILES.json').read_bytes()) == pin, 'inventory digest ' + folder.name)
  183|     need(isinstance(m, dict) and 'FILES.json' not in m and set(absent) <= set(m), 'inventory form')
  184|     seen = set()
  185|     for p in folder.rglob('*'):
  186|         need(not p.is_symlink(), 'link')
  187|         if not p.is_dir():
  188|             seen.add(p.relative_to(folder).as_posix())
  189|     need(seen == (set(m) - set(absent)) | {'FILES.json'}, 'inventory members ' + folder.name)
  190|     for k, h in m.items():
  191|         q = PurePosixPath(k)
  192|         need(not q.is_absolute() and '..' not in q.parts and '\\' not in k, 'member name')
  193|         if k not in absent:
  194|             need(sha((folder / k).read_bytes()) == h, 'member digest ' + k)
  195|     return m
  196| 
  197| 
  198| def directory(p, empty=False):
  199|     st = p.lstat()
  200|     need(stat.S_ISDIR(st.st_mode) and st.st_uid == os.getuid() and stat.S_IMODE(st.st_mode) & 0o077 == 0, 'dir ' + p.name)
  201|     if empty:
  202|         need(not os.listdir(p), 'dir not empty ' + p.name)
  203| 
  204| 
  205| class Log:
  206|     def __init__(self, path):
  207|         self.f = open(path, 'xb', buffering=0) if path else None
  208|         self.t0 = time.monotonic_ns()
  209| 
  210|     def __call__(self, stage, **kw):
  211|         line = dict(kw, t=stage, at_ns=time.time_ns(), mono_ns=time.monotonic_ns() - self.t0, pid=os.getpid(),
  212|                     peak_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024)
  213|         if self.f:
  214|             self.f.write((json.dumps(line, sort_keys=True) + '\n').encode())
  215|             os.fsync(self.f.fileno())
  216| 
  217| 
  218| def run(session_path, digest, dry):
  219|     platform()
  220|     s, root, raw = session(session_path, digest)
  221|     rehearsal = s['mode'] == 'rehearsal'
  222|     directory(root)
  223|     for d in ('admin', 'launch', 'code', 't1'):
  224|         directory(root / d)
  225|     directory(root / 'journal', empty=True)
  226|     out = root / 'restricted'
  227|     need(not os.path.lexists(out) and not os.path.lexists(root / 'admin/result.json'), 'fresh root')
  228|     need(Path(__file__).resolve() == root / 't1/t1_run.py', 'worker location')
  229|     code, t1 = root / 'code', root / 't1'
  230|     inventory(code, s['package_sha256'], s['absent'])
  231|     inventory(t1, s['kit_sha256'], [])
  232|     if not rehearsal:
  233|         need(sha((root / 'launch/RELEASE.md').read_bytes()) == s['release_sha256'], 'release file')
  234|     log = Log(None if dry else root / 'admin/log.jsonl')
  235|     log('accepted', attempt=s['attempt'], mode=s['mode'], session=digest)
  236|     return body(s, root, raw, digest, code, t1, out, rehearsal, dry, log)
  237| 
  238| 
  239| def body(s, root, raw, digest, code, t1, out, rehearsal, dry, log):
  240|     guard = None
  241|     sys.path[:0] = [str(t1), str(code / ENTRY), str(code)]
  242|     import t1_site as site
  243|     if rehearsal:
  244|         guard = site.LabelGuard(root, sys.prefix)
  245|         sys.addaudithook(guard.hook)
  246|         guard.active = True
  247|     events = dict(on=False, seen=[])
  248| 
  249|     def watch(event, args):
  250|         if events['on'] and event == 'import' and args and args[0] not in events['seen']:
  251|             events['seen'].append(args[0])
  252|     sys.addaudithook(watch)
  253|     events['on'] = True
  254|     import colorsys                              # positive control: a first import statement raises the event
  255|     events['on'] = False
  256|     need(events['seen'] == ['colorsys'], 'import watch')
  257|     events['seen'].clear()
  258|     need(set(s['cpus']) <= os.sched_getaffinity(0), 'cpus not allowed')
  259|     os.sched_setaffinity(0, set(s['cpus']))
  260|     import numpy as np
  261|     import torch
  262|     torch.set_num_threads(1)
  263|     torch.set_num_interop_threads(1)
  264|     import entry37 as t
  265|     code_map, header = t.version()
  266|     import main, policies, bind_pc, training30, env_link_pc, source5, flags31, fde33, win35, accept30, t1_judge_r2, seal37
  267|     import site_custody, t1_prog36
  268|     t29 = sys.modules['tables29']
  269|     for mod in (t, site, bind_pc, training30, env_link_pc, flags31, fde33, win35, seal37, accept30, t1_judge_r2,
  270|                 t1_prog36):
  271|         need(Path(mod.__file__).resolve().parent == t1, 'module place ' + mod.__name__)
  272|     need(Path(main.__file__).resolve() == code / ENTRY / 'main.py' and Path(t29.__file__).resolve() == code / ENTRY /
  273|          'tables29.py' and Path(source5.__file__).resolve() == code / 'source5.py', 'reader place')
  274|     identity29 = dict(pid=os.getpid(), module_id=id(t29), file_sha256=sha(Path(t29.__file__).read_bytes()))
  275|     need(sys.modules['cl240_core']._ADE28 is not None, 'menu28 compiled')
  276|     # Policy training: the core's default threads (8); a rehearsal may shorten the budgets.  Kernel limit: the session's.
  277|     if s['policy_steps'] is not None:
  278|         policies.core.Config = functools.partial(policies.core.Config, budgets=tuple(s['policy_steps']))
  279|     kernel = main.r.fit.__globals__['cl298_core']
  280|     need(kernel is main.r.cl298_core is sys.modules['cl298_core'], 'kernel')
  281|     need(kernel.score_ext.__globals__ is kernel.rss_check.__globals__ is vars(kernel), 'kernel globals')
  282|     need(kernel.score_ext.__globals__['rss_check'] is kernel.rss_check and kernel.RSS_LIMIT_GB == 12, 'kernel default')
  283|     kernel.RSS_LIMIT_GB = s['worker_bytes'] / 2 ** 30
  284|     need(kernel.rss_check.__globals__['RSS_LIMIT_GB'] * 2 ** 30 == s['worker_bytes'], 'kernel limit')
  285|     pc = policies.core.Config()
  286|     need(pc.threads == POLICY_THREADS and list(pc.budgets) == (s['policy_steps'] or list(policies.core.BUDGETS)),
  287|          'policy settings')
  288|     single = (os.sched_getaffinity(0) == set(s['cpus']) and torch.get_num_threads() == torch.get_num_interop_threads()
  289|               == 1 and not torch.cuda.is_initialized() and len(os.listdir('/proc/self/task')) == 1)
  290|     need(single, 'single thread before the policy training')
  291|     log('settings', cpus=s['cpus'], policy_threads=pc.threads, policy_budgets=list(pc.budgets), torch_threads=1,
  292|         kernel_bytes=s['worker_bytes'], timing_steps=s['timing_steps'])
  293|     # Configuration and evidence (the walk's construction, with the 241 bytes in place of the fixtures).
  294|     records = t1 / 'records'
  295|     bind_pc.CODE = code
  296|     bind_pc.PC = t1 / 'ndp'
  297|     cfg, _ = bind_pc.fields()
  298|     source = (records / 'numeric_sources_ndp_r2.json').read_bytes()
  299|     src = env_link_pc.fields(source)
  300|     reader = json.dumps(code_map, sort_keys=True, separators=(',', ':')).encode() + b'\n'
  301|     historical = (records / 'fixed_output_scope.json').read_bytes()
  302|     envdoc = dict(host='241', python=sys.version.split()[0], numpy=np.__version__, torch=torch.__version__,
  303|                   interpreter=PY, interpreter_sha256=PY_SHA, package=s['package_sha256'], reader=t.READER,
  304|                   torch_threads=1, interop_threads=1, policy_threads=POLICY_THREADS, blas_threads=1,
  305|                   cpus=s['cpus'], kernel_memory_bytes=s['worker_bytes'], device='cpu')
  306|     envbytes = (json.dumps(envdoc, sort_keys=True, separators=(',', ':')) + '\n').encode()
  307|     record = dict(host='241', versions='python %s; numpy %s; torch %s' % (envdoc['python'], envdoc['numpy'],
  308|                                                                          envdoc['torch']),
  309|                   precision='bound code defaults on CPU, no GPU',
  310|                   layout='p01 package %s; %d pinned cores; main-table fits 1 thread; policy training %d threads'
  311|                   % (s['package_sha256'][:8], len(s['cpus']), POLICY_THREADS), record_sha256=sha(envbytes), record_lines='admin/environment.json line 1')
  312|     inv = env_link_pc.prepare(source, reader, record)
  313|     if not rehearsal:
  314|         need(sha(inv) == s['numeric_inventory_sha256'], 'numeric inventory')
  315|     links = dict(s['external'], numeric_inventory_sha256=sha(inv))
  316|     env = {k: dict(x['fixed'], gpu=x['producer']['gpu'], host=x['producer']['producer'], layout=x['layout'],
  317|                    framework='not recorded', record_lines='records/numeric_sources_ndp_r2.json per_seed')
  318|            for k, x in src['per_seed'].items()}
  319|     cfg.update(links, training_status={str(x): 'available' for x in SEEDS}, review_only=False)
  320|     pin = main.identity(cfg)
  321|     checked = dict(links, reader_manifest_bytes=reader, reader_record=record, source_map_bytes=source,
  322|                    source_map_sha256=sha(source), environment=deepcopy(env), closed=s['projection']['closed'],
  323|                    restricted=s['projection']['restricted'])
  324|     proof = dict(reader=code_map, ledger_refs=cfg['ledgers'], environment=env, k6_receipt=links['positive_control'],
  325|                  method='S5', fixed_output=sha(historical), fixed_output_bytes=historical,
  326|                  fixed_review=dict(links, source_scope=sha(historical), noise=False, cross_environment_pair=False,
  327|                                    same_seed_ledger_window_only=True, config=pin),
  328|                  source=cfg['source'], scope='T1', shared_support=cfg['order_sha'], bound_folds=cfg['folds'],
  329|                  readback_verified=True, isolation_verified=True, training_status=cfg['training_status'],
  330|                  environment_signoff=True, admission_certified=True, source_kind='signed_main')
  331|     if rehearsal:
  332|         rows, evs = [None] * 107, [None] * 24
  333|     else:
  334|         p = parse((root / 'launch/S5_PROJECTION.json').read_bytes())
  335|         need(p['closed'] == s['projection']['closed'] and p['restricted'] == s['projection']['restricted'], 'S5 receipt')
  336|         rows, evs = p['rows'], p['events']
  337|     proj = dict(bind_pc.MATCH, rows=rows, events=evs, closed=s['projection']['closed'],
  338|                 restricted=s['projection']['restricted'], zero_proven=False, release=False, certified=False)
  339|     refs = (code / ENTRY / 'train_refs.json').read_bytes()
  340|     match = (records / 'T1_SOURCE_MATCH.json').read_bytes()
  341|     _, files, marker = training30.catalog(refs, match)
  342|     admission = dict(source_map_sha256=sha(source), marker_sha256=marker, binding=pin, files=files,
  343|                      profiles={str(x): dict(status='pending') for x in SEEDS})
  344|     t.evidence_link(cfg, proof, checked, proj, inv, code_map)
  345|     training30.bind(cfg, pin, train_refs=refs, source_match=match, admission=admission, load_once=lambda n: None)
  346|     ctrain = Path(training30.ROOT)
  347|     for name, h in files.items():
  348|         need(sha((ctrain / name).read_bytes()) == h, 'training file ' + name)
  349|     bound = site_custody.inputs((code / 's5_source_pins.json').read_bytes())
  350|     need(all(p.is_file() for p in bound) and len(bound) == 10, 'bound inputs')
  351|     log('configured', pin=pin, inventory=sha(inv))
  352|     if dry:
  353|         line = dict(dry='ok', attempt=s['attempt'], mode=s['mode'], cpus=s['cpus'], pin=pin, numeric_inventory=sha(inv),
  354|                     environment_record=sha(envbytes), compiled=True, training_files=len(files), bound_inputs=len(bound),
  355|                     absent=s['absent'], peak_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024,
  356|                     outside_opened=sorted(guard.outside) if guard else None)
  357|         print(json.dumps(line, sort_keys=True), flush=True)
  358|         return 0
  359|     with open(root / 'admin/environment.json', 'xb') as f:
  360|         f.write(envbytes)
  361|     capture = dict(ordered=None, dbs=None)
  362|     if rehearsal:
  363|         real_bind = main.bind
  364| 
  365|         def bind_capture(c, stack, fixture=None, *, dense=None):
  366|             got = real_bind(c, stack, fixture, dense=dense)
  367|             capture['ordered'], capture['dbs'] = got
  368|             return got
  369|         main.bind = bind_capture
  370|         truth = site.SyntheticTruth(capture, source5)
  371|     else:
  372|         truth = site.FormalTruth(main, cfg)
  373|     journal = site.Journal(root / 'journal', s['attempt'], digest)
  374|     host = site.Host(main, cfg, pin, proof, journal, truth, log)
  375|     takers = site.Consumers(journal, log)
  376|     fetch = site.Fetch(ctrain, files, log)
  377|     journal.commit('begin', dict(pin=pin, mode=s['mode'], package=s['package_sha256'], kit=s['kit_sha256'],
  378|                                  cpus=s['cpus'], tables29=identity29, inventory=sha(inv)))
  379|     log('begin')
  380|     result = dict(attempt=s['attempt'], mode=s['mode'], session=digest, cpus=s['cpus'], pin=pin, status='fault',
  381|                   tables29_before=identity29)
  382|     progress = t1_prog36.Progress(main, policies, kernel, log, timing_steps=s['timing_steps']).install()
  383|     stage = 'bind'
  384|     try:
  385|         once, state, receipt = t.bind(cfg, pin, host, out, reviewed=checked, projection=proj, inventory=inv,
  386|                                       admission=admission, train_refs=refs, source_match=match, load_once=fetch,
  387|                                       primary=takers.primary, supplement=takers.supplement)
  388|         stage = 'once'
  389|         events['on'] = True
  390|         handed = once()
  391|         events['on'] = False
  392|         stage = 'complete'
  393|         journal.commit('complete', dict(handoff=handed, stages=list(journal.stages)))
  394|         result.update(status='complete', handoff=handed)
  395|     except BaseException as exc:
  396|         events['on'] = False
  397|         result.update(stage=stage, error=type(exc).__name__, error_text=str(exc)[:200],
  398|                       trace=traceback.format_exc().splitlines()[-4:])
  399|     t29_after = sys.modules.get('tables29')
  400|     result['tables29_after'] = dict(pid=os.getpid(), module_id=id(t29_after), same_object=t29_after is t29)
  401|     result['imports_during_once'] = sorted(events['seen'])
  402|     result['watched_imported_again'] = [n for n in events['seen'] if n in WATCH]
  403|     result['journal'] = list(journal.stages)
  404|     result['spent'] = [x for x in SEEDS if journal.committed('reserve-' + str(x))]
  405|     result['fetched'] = list(fetch.taken)
  406|     result['consumers'] = list(takers.taken)
  407|     result['flags_log'] = [list(map(str, x)) for x in flags31.LOG]
  408|     result['fde_log'] = [list(map(str, x)) for x in fde33.LOG]
  409|     result['win_log'] = [list(map(str, x)) for x in win35.LOG]
  410|     result['seal_log'] = [list(map(str, x)) for x in seal37.LOG]
  411|     progress.uninstall()
  412|     result['timing'] = progress.timed
  413|     result['seed_peaks'] = progress.peaks
  414|     if (out / 'joint.json').exists():
  415|         try:
  416|             ok, lines = t1_judge_r2.judge(json.loads((out / 'joint.json').read_bytes()))
  417|             result['judge'] = dict(ok=ok, lines=lines)
  418|         except Exception as exc:
  419|             result['judge'] = dict(ok=False, lines=['judge raised ' + type(exc).__name__])
  420|     else:
  421|         result['judge'] = dict(ok=False, lines=['no joint.json'])
  422|     sizes = {}
  423|     if out.is_dir():
  424|         for p in sorted(out.rglob('*')):
  425|             if p.is_file():
  426|                 sizes[p.relative_to(out).as_posix()] = p.stat().st_size
  427|     result['out_files'] = sizes
  428|     result['out_bytes'] = sum(sizes.values())
  429|     result['journal_bytes'] = sum(p.stat().st_size for p in (root / 'journal').iterdir() if p.is_file())
  430|     result['peak_bytes'] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024
  431|     if guard:
  432|         result['label_guard'] = dict(refused=guard.refused, outside_opened=sorted(guard.outside))
  433|     log('result', status=result['status'])
  434|     with open(root / 'admin/result.json', 'x', encoding='utf-8') as f:
  435|         json.dump(result, f, sort_keys=True, indent=1, default=str)
  436|     return 0 if result['status'] == 'complete' else 1
  437| 
  438| 
  439| if __name__ == '__main__':
  440|     args = sys.argv[1:]
  441|     dry = args[2:] == ['--dry']
  442|     if len(args) not in (2, 3) or (len(args) == 3 and not dry):
  443|         print('usage: t1_run.py <session json> <session sha256> [--dry]')
  444|         sys.exit(2)
  445|     try:
  446|         code = run(args[0], args[1], dry)
  447|     except Refused as exc:
  448|         print(json.dumps(dict(refused=str(exc), at_ns=time.time_ns())), flush=True)
  449|         code = 2
  450|     sys.exit(code)
````

===== 附件 B3：kit05/t1/t1_site.py（正式工具包 kit05；SHA-256 5e1ee5e0fc25201fdeb60917b8c156e11014ab1186b57c624ff1f51522390b0b；359 行）=====

````python
    1| """NDPNet T1 original side on 241: journal, truth sources, host object, consumers (research 11, 2026-12-23).
    2| 
    3| Derived from the DenseTNT T1 original side (dense_t1_sum/join_supp/code241: registrar24.py 45f4110f Registrar.commit and
    4| reserve, provider24.py 17f514aa plan/read_world, worker24.py 758a3cc3 session checks) for dispatch
    5| DISPATCH_NDP_T1_PREP_20261223.md (fac015c0...) section 1.  Changed against DenseTNT, and only these: model NDPNet; no 118
    6| leg, pair, relay or 118 rows (NDPNet ledgers are on 241); the attempt and directories come from the session file; the
    7| entry is the NDPNet T1 entry r4 (entry32.bind); the identity used by the formal truth plan is the reader's own
    8| main.identity (NDPNet's order and fold digests are main.identity digests, not provider24.ident digests).
    9| 
   10| Spend rule (dispatch section 1, "某颗在花费之前停下，会不会被记成用过"): a seed is recorded as used only by the journal
   11| record reserve-<seed>, committed by Host.reserve immediately before the truth source for that seed is constructed.  A
   12| stop before that commit leaves no reserve record for that seed.  The NDPNet entry also marks the seed used in memory
   13| (entry32.Runtime.used) one line earlier; that mark dies with the process and is never a record.  The attempt itself
   14| is spent by its first start: the root, journal and output folder are created once and never reused.
   15| 
   16| Two truth sources.  SyntheticTruth (rehearsal only): for each window the S5 calibration background (source5.background)
   17| on that window's own seed-ledger S0 Top-1 path, from the real label-free ledgers; it opens no file.  FormalTruth
   18| (formal only, never constructed in a rehearsal): provider24's locator plan and converted-scene reader, unchanged in
   19| substance.  A rehearsal installs LabelGuard, which refuses any open of the truth roots and records every file opened
   20| outside the root and the interpreter prefix."""
   21| import hashlib
   22| import json
   23| import os
   24| import pickle
   25| import re
   26| import stat
   27| import sys
   28| import threading
   29| import time
   30| from contextlib import contextmanager
   31| from pathlib import Path
   32| 
   33| import numpy as np
   34| 
   35| SEEDS = (20261006, 20261007, 20261008)
   36| TRUTH_ROOT = '<EVO>/womd_eval/formal_v1/converted'
   37| LOCATOR_FILE = '<HOME>/cl436_womd_reader/formal_dev35_evo20/bindings/RELEASE.json'
   38| RELEASE = '6477f2e2a488012f1b903c19820f81a4f8c277b2538e10da66bfc8ec9e607588'
   39| DENY = ('<EVO>/womd_eval', '<HOME>/cl436_womd_reader')
   40| DENY_WORDS = ('converted', 'truth', 'heldout', 'held_out', 'groundtruth', 'ground_truth')
   41| 
   42| 
   43| def need(ok, why='NDPNet T1 HOLD'):
   44|     if not ok:
   45|         raise RuntimeError(why)
   46| 
   47| 
   48| def sha(b):
   49|     return hashlib.sha256(b).hexdigest()
   50| 
   51| 
   52| def wire(x):
   53|     return json.dumps(x, ensure_ascii=False, sort_keys=True, allow_nan=False).encode()
   54| 
   55| 
   56| def unique(pairs):
   57|     x = dict(pairs)
   58|     need(len(x) == len(pairs), 'duplicate key')
   59|     return x
   60| 
   61| 
   62| # ----------------------------------------------------------------------------------------------- journal
   63| class Journal:
   64|     """registrar24.Registrar.commit: one exclusive durable record per stage, committed only with its .done directory.
   65|     Neither an interrupted write nor a failed callback can be reclaimed.  Records chain by digest."""
   66| 
   67|     def __init__(self, path, attempt, session):
   68|         self.path, self.attempt, self.session = Path(path), attempt, session
   69|         st = self.path.lstat()
   70|         need(stat.S_ISDIR(st.st_mode) and st.st_uid == os.getuid() and stat.S_IMODE(st.st_mode) == 0o700, 'journal dir')
   71|         need(not os.listdir(self.path), 'journal not empty')
   72|         self.fd = os.open(self.path, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
   73|         self.chain = session
   74|         self.stages = []
   75| 
   76|     def commit(self, name, body):
   77|         data = wire(dict(attempt=self.attempt, session=self.session, previous=self.chain, stage=name, body=body))
   78|         flags = os.O_EXCL | os.O_CREAT | os.O_NOFOLLOW | os.O_RDWR | os.O_CLOEXEC
   79|         f = os.open(name, flags, 0o600, dir_fd=self.fd)
   80|         try:
   81|             need(os.write(f, data) == len(data), 'journal write')
   82|             os.fsync(f)
   83|             st = os.fstat(f)
   84|             need(st.st_nlink == 1 and stat.S_IMODE(st.st_mode) == 0o600, 'journal mode')
   85|             need(os.pread(f, len(data) + 1, 0) == data, 'journal readback')
   86|         finally:
   87|             os.close(f)
   88|         os.fsync(self.fd)
   89|         os.mkdir(name + '.done', 0o700, dir_fd=self.fd)
   90|         os.fsync(self.fd)
   91|         self.chain = sha(data)
   92|         self.stages.append(name)
   93|         return self.chain
   94| 
   95|     def committed(self, name):
   96|         return os.path.isdir(os.path.join(self.path, name + '.done'))
   97| 
   98| 
   99| # ----------------------------------------------------------------------------------------------- truth sources
  100| class SyntheticTruth:
  101|     """Rehearsal only.  Outcome = source5.background (the S5 recipe) on the window's own S0 Top-1 path of this seed's
  102|     real ledger.  Valid on all 30 frames, as the registered population (validity all30)."""
  103|     kind = 'synthetic'
  104| 
  105|     def __init__(self, capture, source5):
  106|         self.capture, self.source5 = capture, source5
  107| 
  108|     def stream(self, seed):
  109|         ordered, dbs = self.capture['ordered'], self.capture['dbs']
  110|         need(ordered is not None and dbs is not None, 'synthetic truth needs the bound windows')
  111|         by = {m['id']: m for m in ordered}
  112|         db = dbs[seed][0]
  113|         seen = set()
  114|         source5 = self.source5
  115| 
  116|         class Stream:
  117|             def read(self, s, w):
  118|                 need(s == seed and w in by and w not in seen, 'synthetic read order')
  119|                 seen.add(w)
  120|                 m = by[w]
  121|                 rows = db.window(m)
  122|                 _, paths, _, winner = rows[0]
  123|                 y = np.array(source5.background(m, seed, np.asarray(paths), int(winner)), dtype=np.float64)
  124|                 return s, w, np.ones(30, dtype=bool), y
  125|         return Stream()
  126| 
  127| 
  128| def _stamp(a):
  129|     return a.st_dev, a.st_ino, a.st_size, a.st_ctime_ns, a.st_mtime_ns
  130| 
  131| 
  132| def bound_bytes(p, h):
  133|     """provider24.bound_bytes, unchanged."""
  134|     p = Path(p)
  135|     need(p.resolve(strict=True) == p)
  136|     flags = os.O_RDONLY | os.O_CLOEXEC | os.O_NOFOLLOW | os.O_NONBLOCK
  137|     with os.fdopen(os.open(p, flags), 'rb') as f:
  138|         a = os.fstat(f.fileno())
  139|         need(stat.S_ISREG(a.st_mode) and a.st_size > 0)
  140|         data = f.read()
  141|         need(len(data) == a.st_size and _stamp(a) == _stamp(os.fstat(f.fileno())) == _stamp(p.lstat()))
  142|     need(sha(data) == h)
  143|     return data
  144| 
  145| 
  146| class FormalTruth:
  147|     """Formal only.  provider24.plan and read_world, with NDPNet's configuration: native menu cfg['native'] (digest
  148|     cfg['roster']), cache cfg['cache'] (cfg['cache_sha']), the locator file (RELEASE); order and fold digests computed
  149|     with the reader's main.identity and common.fold_of, as main.bind checks them.  The locator file and the scenes are
  150|     opened only after reserve-<first seed> is committed.  Not exercised by any rehearsal."""
  151|     kind = 'formal'
  152| 
  153|     def __init__(self, main, cfg):
  154|         self.main, self.cfg = main, cfg
  155|         self.rows = None
  156| 
  157|     def plan(self):
  158|         cfg, ident = self.cfg, self.main.identity
  159|         release = bound_bytes(LOCATOR_FILE, RELEASE)
  160|         native = bound_bytes(cfg['native'], cfg['roster'])
  161|         cache = bound_bytes(cfg['cache'], cfg['cache_sha'])
  162|         text = release.decode('utf8')
  163|         token, = re.finditer(r'"locators"\s*:\s*\{', text)
  164|         loc, _ = json.JSONDecoder(object_pairs_hook=unique).raw_decode(text, token.end() - 1)
  165|         need(type(loc) is dict and len(loc) == 5867)
  166|         rows = {}
  167|         for line in native.splitlines():
  168|             r = json.loads(line, object_pairs_hook=unique)
  169|             sid = r['window_id']
  170|             need(sid == r['scenario_id'] and sid not in rows and r['anchor'] == 20)
  171|             need(type(r['sdc_id']) is int and r['sdc_id'] == r['roster'][0])
  172|             rows[sid] = (str(r['sdc_id']), tuple(r['pose']))
  173|         seq, seen, indices, paths = [], set(), set(), set()
  174|         lex = {w: i for i, w in enumerate(sorted(rows, key=lambda x: x.encode('utf8')))}
  175|         for line in cache.splitlines():
  176|             c = json.loads(line, object_pairs_hook=unique)
  177|             sid, i = c['window_id'], c['superset_index']
  178|             need(c['scenario_id'] == sid and sid not in seen and c['status'] == 'cached')
  179|             need(type(i) is int and 0 <= i < 5867 and i not in indices)
  180|             ego, pose = rows[sid]
  181|             v = loc[sid]
  182|             need(v['scenario_id'] == sid and str(v['sdc_id']) == ego)
  183|             p, h = Path(v['path']), v['sha256']
  184|             need(p.parent.parent == Path(TRUTH_ROOT) and p.suffix == '.pkl' and str(p) == v['path'])
  185|             need(p not in paths and re.fullmatch('[0-9a-f]{64}', h) and int(h, 16))
  186|             seen.add(sid)
  187|             paths.add(p)
  188|             indices.add(i)
  189|             seq.append((i, sid, ego, pose, p, h))
  190|         need(len(rows) == len(seq) == 5858 and seen == set(rows))
  191|         seq.sort(key=lambda v: v[0])
  192|         need(ident([[v[1], v[0], lex[v[1]]] for v in seq]) == cfg['order_sha'])
  193|         need(ident([[v[1], self.main.common.fold_of(v[1])] for v in seq]) == cfg['folds'])
  194|         self.rows = {v[1]: (v[1], v[2], v[3], v[4], v[5]) for v in seq}
  195| 
  196|     @staticmethod
  197|     def read_world(rec):
  198|         """provider24.read_world, unchanged in substance."""
  199|         sid, ego, pose, p, h = rec
  200|         scene = pickle.loads(bound_bytes(p, h))
  201|         need(scene['id'] == sid and str(scene['metadata']['sdc_id']) == ego)
  202|         track = scene['tracks'][ego]
  203|         need(str(track['metadata']['object_id']) == ego)
  204|         state = track['state']
  205|         bits = np.asarray(state['valid'])
  206|         if bits.ndim == 2 and bits.shape[1] == 1:
  207|             bits = bits[:, 0]
  208|         need(bits.ndim == 1 and len(bits) >= 51 and bits.dtype.kind in 'biuf')
  209|         need(bits[20] == 1 and np.isin(bits[21:51], (0, 1)).all())
  210|         valid = bits[21:51].astype(np.bool_, copy=True)
  211|         xy = state['position']
  212|         xy0 = np.asarray(xy[20])[:2]
  213|         angle = np.asarray(state['heading'][20]).reshape(-1)
  214|         need(xy0.dtype.kind == angle.dtype.kind == 'f' and angle.size == 1)
  215|         need(np.isfinite(pose).all() and np.array_equal(xy0, np.asarray(pose[:2], dtype=xy0.dtype)))
  216|         need(angle[0] == np.asarray(pose[2], dtype=angle.dtype))
  217|         y = None
  218|         if valid.all():
  219|             y = np.array(xy[21:51, :2], dtype=np.float64, copy=True)
  220|             need(y.shape == (30, 2) and np.isfinite(y).all())
  221|         return valid, y
  222| 
  223|     def stream(self, seed):
  224|         if self.rows is None:
  225|             self.plan()
  226|         rows, owner = self.rows, self
  227|         seen = set()
  228| 
  229|         class Stream:
  230|             def read(self, s, w):
  231|                 need(s == seed and w in rows and w not in seen)
  232|                 seen.add(w)
  233|                 try:
  234|                     valid, y = owner.read_world(rows[w])
  235|                 except Exception:
  236|                     raise RuntimeError('NDPNet T1 source HOLD') from None
  237|                 return s, w, valid, y
  238|         return Stream()
  239| 
  240| 
  241| # ----------------------------------------------------------------------------------------------- label guard
  242| class LabelGuard:
  243|     """Rehearsal only.  Refuses (PermissionError) any open of a truth root or of a path whose name carries a truth word,
  244|     outside the root and the interpreter prefix; records every file opened outside root, prefix, /proc, /sys, /dev."""
  245| 
  246|     def __init__(self, root, prefix):
  247|         self.root, self.prefix = str(root), str(prefix)
  248|         self.refused, self.outside = [], {}
  249|         self.active = False
  250| 
  251|     def hook(self, event, args):
  252|         if not self.active or event != 'open' or not args or not isinstance(args[0], (str, bytes, os.PathLike)):
  253|             return
  254|         p = os.path.abspath(os.fsdecode(args[0]))
  255|         if p.startswith(self.root + '/') or p.startswith(self.prefix + '/') or p.startswith(('/proc/', '/sys/', '/dev/')):
  256|             return
  257|         low = p.lower()
  258|         if p.startswith(DENY) or any(w in low for w in DENY_WORDS):
  259|             self.refused.append(p)
  260|             raise PermissionError('rehearsal label guard: ' + p)
  261|         self.outside[p] = self.outside.get(p, 0) + 1
  262| 
  263| 
  264| # ----------------------------------------------------------------------------------------------- host
  265| class Host:
  266|     """The host object entry32.Runtime delegates to (the walk's NS host, made real): one immutable authorization, a
  267|     journal record before each seed's truth source, acceptance recorded, no retry."""
  268|     scope = 'T1'
  269| 
  270|     def __init__(self, main, cfg, pin, proof, journal, truth, log):
  271|         self.main, self.cfg, self.pin, self.proof = main, cfg, pin, proof
  272|         self.journal, self.truth, self.log = journal, truth, log
  273|         self.pid, self.thread = os.getpid(), threading.get_ident()
  274|         self.current, self.done, self.order = None, [], []
  275| 
  276|     def _check(self):
  277|         need(os.getpid() == self.pid and threading.get_ident() == self.thread and self.main.identity(self.cfg) == self.pin)
  278| 
  279|     def released(self, p, c):
  280|         self._check()
  281|         return p == self.pin and c is self.cfg
  282| 
  283|     def verify(self, p, c):
  284|         self._check()
  285|         return p == self.pin == self.main.identity(c)
  286| 
  287|     def verified_evidence(self, p, c, stage):
  288|         return p == self.pin and c is self.cfg and stage in ('K6_pass', 'fixed_output_and_CL1278')
  289| 
  290|     def audited_inputs(self, p):
  291|         need(p == self.pin)
  292|         return self.proof
  293| 
  294|     @contextmanager
  295|     def reserve(self, p, seed, scope):
  296|         self._check()
  297|         i = len(self.done)
  298|         need(p == self.pin and scope == 'T1' and i < 3 and seed == SEEDS[i] and self.current is None)
  299|         need(not self.journal.committed('reserve-' + str(seed)))
  300|         self.journal.commit('reserve-' + str(seed), dict(seed=seed, truth=self.truth.kind, pid=self.pid))
  301|         self.log('reserve', seed=seed)
  302|         src = self.truth.stream(seed)
  303|         self.current = (seed, src)
  304|         try:
  305|             yield src
  306|         finally:
  307|             self.current = None
  308|         need(self.journal.committed('accepted-' + str(seed)))
  309|         self.journal.commit('closed-' + str(seed), dict(seed=seed))
  310|         self.done.append(seed)
  311| 
  312|     def source_matches(self, p, s, y, kind):
  313|         return p == self.pin and kind == 'signed_main' and self.current is not None and self.current[0] == s \
  314|             and y is self.current[1]
  315| 
  316|     def accept(self, s, h):
  317|         need(self.current is not None and self.current[0] == s and type(h) is str and len(h) == 64)
  318|         self.journal.commit('accepted-' + str(s), dict(seed=s, private=h))
  319|         self.log('accepted', seed=s)
  320|         return True
  321| 
  322| 
  323| class Consumers:
  324|     """primary and supplement consumers of accept30.Receipt: one journal record each, no output elsewhere."""
  325| 
  326|     def __init__(self, journal, log):
  327|         self.journal, self.log = journal, log
  328|         self.taken = []
  329| 
  330|     def primary(self, scope, pin, model, passing, rows):
  331|         need(not self.taken and (scope, model) == ('T1', 'NDPNet'))
  332|         self.journal.commit('primary', dict(pin=pin, passing=list(passing), rows=[list(r) for r in rows]))
  333|         self.taken.append('primary')
  334|         self.log('primary', passing=len(passing))
  335|         return True
  336| 
  337|     def supplement(self, text):
  338|         need(self.taken == ['primary'] and type(text) is str)
  339|         self.journal.commit('supplement', dict(tsv=text))
  340|         self.taken.append('supplement')
  341|         self.log('supplement')
  342|         return True
  343| 
  344| 
  345| class Fetch:
  346|     """load_once for training30: each named calibration file read once from the bound directory, bytes only."""
  347| 
  348|     def __init__(self, directory, names, log):
  349|         self.directory, self.names, self.log = Path(directory), set(names), log
  350|         self.taken = []
  351| 
  352|     def __call__(self, name):
  353|         need(name in self.names and name not in self.taken, 'training fetch')
  354|         self.taken.append(name)
  355|         p = self.directory / name
  356|         need(p.resolve(strict=True) == p and p.is_file(), 'training file')
  357|         raw = p.read_bytes()
  358|         self.log('fetch', name=name, bytes=len(raw))
  359|         return raw
````

===== 附件 B4：kit05/t1/entry37.py（正式工具包 kit05；SHA-256 280a2ccec76f71aad25d3ca86fccba68759261c29819193a5221246d283f3ce1；150 行）=====

````python
    1| """Passive NDPNet-only T1 interface. No command, credentials, provider, registry,
    2| deployment, or file sink. Call in a fresh, externally verified private host only.
    3| 
    4| Version r3 (research 11, 2026-12-23, ndp_t1/r3): adds flags31 (pinned in MODULES) and runs the single handoff inside
    5| flags31.attached(main), which writes each window's N6 acted flag and S eligibility into the restricted private rows
    6| (answer ANSWER_KEYAN11_ACTED_FLAGS_20261222.md, c2d3279f...).  No reader byte and no other check changed.
    7| 
    8| Version r4 (research 11, 2026-12-23, ndp_t1/r4/entry32): copies r3 (entry30.py 4d10f33d...) and adds fde33 (pinned in
    9| MODULES) around the same single handoff: the five endpoint aggregates of supplement 4 (SUPP04_MTR_WOMD_FDE_AGGREGATES_
   10| 20261222.md, 20ccf52c...) section 1, written only under <out>/endpoint_aggregates/ (dispatch DISPATCH_NDP_T1_PREP_
   11| 20261223.md, fac015c0..., section 5; owner: "终点误差：要加").  accept30.py and flags31.py are r3's bytes.  No reader
   12| byte and no other check changed.
   13| 
   14| Version r5 (research 11, 2026-12-23, ndp_t1/r5/entry35): copies r4 (entry32.py e2bb3e33...) and adds win35 (pinned in
   15| MODULES), entered before flags31 and fde33 around the same single handoff: the per-window quantities of supplement
   16| SUPP01_NDP_T1_RUNTIME_20261223.md (b26f3df4...) section 3 (N6 signed projection before the threshold and the fold
   17| threshold; the mean per-frame length in mm of the residual predicted by the fit N6 chose and by the fit S chose),
   18| written only into the restricted private rows of view F0-29 (owner 20:50: "要").  accept30.py, flags31.py and
   19| fde33.py are r4's bytes.  No reader byte and no other check changed.
   20| 
   21| Version r6 (research 11, 2026-12-23, ndp_t1/r5/entry36): copies r5 (entry35.py 3c9bb7a2...) and adds seal36 (pinned in
   22| MODULES), entered first, before win35, flags31 and fde33: before each seed's policy training it writes the seed's
   23| private files without the policy controls into <out>/early_seal/<seed>/, and after main.private compares them with the
   24| final files (SUPP02_NDP_T1_MEMORY_AND_EARLY_SEAL_20261223.md, ed9732bc..., section 2).  win35.py, accept30.py,
   25| flags31.py and fde33.py are r5's bytes.  No reader byte and no other check changed.
   26| 
   27| Version r7 (research 11, 2026-12-24, ndp_t1/r5/entry37): copies r6 (entry36.py 785a348c...) with seal37 in place of
   28| seal36 (seal37 lets the rows' object-id lists 'slots' and 'outside' pass its no-coordinates check when every entry is an
   29| integer; on 241 the r07 walk refused every seal on them).  No other change.
   30| """
   31| import hashlib,json,sys
   32| from pathlib import Path
   33| from contextlib import contextmanager
   34| from accept30 import Receipt,SEEDS,need
   35| 
   36| READER='bda06337ac494eb15a91ac16c0151ddd5f5974cc058bdc8e159d6d2bc6ef1dd2'
   37| SOURCE_MAP='72a19d104199d4acf80bda8c727ce51a40a96c73906b92a615231c8d15c144ef'
   38| MODULES={'training30':'c8bd921fec4c374d0ce12a3019c1da5c66935c882c5774a6e092f784c522c166',
   39|          'env_link_pc':'e281b54a525a8661be2e8cc873efb107e27e4ec65f0be8f3736cfc14ac0e8b04',
   40|          'bind_pc':'656282b4a54898755ad4ae7669e6a9fb31a3d1be3ce5f31c4158809db735e834',
   41|          'flags31':'4e81e2c8d75bafb70e73661377b347e3d754111d1e32b509156ec930abaea2bc',
   42|          'fde33':'cb9293281c3e3270f6d00cdaeaa3485ae65e76924a0f78d9f3d36fa54a18a1a4',
   43|          'win35':'b400a7d51a23ca9b94b06b5f7efb0d1962d2e2a758c47e3b9778649d13673356',
   44|          'seal37':'c96bcfd6f0475c7cdc9a0cd0db8c1addd3d49eb55955de2ee3166659150ce01a'}
   45| def sha(b): return hashlib.sha256(b).hexdigest()
   46| 
   47| def version():
   48|     import main,parent30,paper1309,paper23,paper24,paper29,training30,env_link_pc,bind_pc,flags31,fde33,win35,seal37
   49|     for name,h in MODULES.items(): need(sha(Path(sys.modules[name].__file__).read_bytes())==h)
   50|     code=main.code()
   51|     raw=json.dumps(code,sort_keys=True,separators=(',',':')).encode()+b'\n'
   52|     need(len(code)==65 and sha(raw)==READER==bind_pc.READER==training30.READER==env_link_pc.READER)
   53|     need(SOURCE_MAP==env_link_pc.SOURCE==training30.SOURCE_MAP)
   54|     need(parent30.paper1309 is paper1309 and tuple(main.SEEDS)==SEEDS)
   55|     return code,paper23.HEAD+paper24.EXTRA+paper29.SIGNED
   56| 
   57| def evidence_link(cfg,evidence,reviewed,projection,inventory,code):
   58|     import parent30,bind_pc,env_link_pc
   59|     need(cfg['scope']=='T1' and cfg['model']=='NDPNet' and cfg['review_only'] is False)
   60|     need(sha(inventory)==cfg['numeric_inventory_sha256']!=SOURCE_MAP)
   61|     need(env_link_pc.compare(cfg,evidence,inventory,reviewed)==sha(inventory))
   62|     ref=parent30.require_refs(cfg)
   63|     need(cfg['ledgers']==ref)
   64|     fields=dict(parent30.INPUTS,code=code,fixed_output=bind_pc.FIXED,model='NDPNet',scope='T1',ledgers=ref)
   65|     source=env_link_pc.fields(reviewed['source_map_bytes'])
   66|     fixed={s:v['fixed'] for s,v in source['per_seed'].items()}
   67|     bind_pc.compare(fields,fixed,cfg,evidence,projection,reviewed)
   68| 
   69| class Runtime:
   70|     """Delegate one immutable authorization to the existing host. Never award a pass."""
   71|     def __init__(self,host,pin,cfg,training,summary,reviewed,projection,inventory,code):
   72|         need(host.scope=='T1')
   73|         self.scope='T1'
   74|         self.host,self.pin,self.cfg=host,pin,cfg
   75|         self.training,self.paper_summary=training,summary
   76|         self.link=(reviewed,projection,inventory,code)
   77|         self.linked=False
   78|         self.finished=False
   79|         self.receipts={}
   80|         self.active=None
   81|         self.used=set()
   82|         self.released=host.released
   83|         self.verify=host.verify
   84|         self.verified_evidence=host.verified_evidence
   85|         self.training_disposition=training.training_disposition
   86|         self.bound_table=training.bound_table
   87|     def audited_inputs(self,pin):
   88|         need(not self.linked and pin==self.pin)
   89|         e=self.host.audited_inputs(pin)
   90|         evidence_link(self.cfg,e,*self.link)
   91|         self.linked=True
   92|         return e
   93|     def training_profile_disposition(self,pin,seed,ck):
   94|         need(self.linked and pin==self.pin and not self.finished)
   95|         result=self.training.training_profile_disposition(pin,seed,ck)
   96|         if seed==SEEDS[-1]:
   97|             need(self.training.finish() is True)
   98|             self.finished=True
   99|         return result
  100|     @contextmanager
  101|     def reserve(self,pin,seed,scope):
  102|         need(self.finished and self.linked and pin==self.pin and scope==self.scope)
  103|         i=len(self.receipts)
  104|         need(self.active is None and i<len(SEEDS) and seed==SEEDS[i] and len(self.used)==i)
  105|         self.used.add(seed)
  106|         with self.host.reserve(pin,seed,scope) as src:
  107|             self.active=(seed,src)
  108|             try:
  109|                 yield src
  110|                 need(seed in self.receipts)
  111|             finally:self.active=None
  112|     def source_matches(self,pin,seed,src,kind):
  113|         need(self.active is not None and self.active[0]==seed and src is self.active[1])
  114|         need(pin==self.pin and kind=='signed_main')
  115|         return self.host.source_matches(pin,seed,src,kind)
  116|     def accept(self,seed,receipt):
  117|         need(self.active is not None and self.active[0]==seed and seed not in self.receipts)
  118|         need(type(receipt) is str and len(receipt)==64 and bytes.fromhex(receipt).hex()==receipt)
  119|         # Original host commits or raises. Explicit rejection is never ignored.
  120|         result=self.host.accept(seed,receipt)
  121|         need(result is None or result is True)
  122|         self.receipts[seed]=receipt
  123| 
  124| def bind(cfg,pin,host,out,*,reviewed,projection,inventory,admission,train_refs,source_match,
  125|          load_once,primary,supplement):
  126|     """All arguments except the consumers originate in the separately verified host.
  127|     No grant inferred from a projection, a PC source map or a training reference.
  128|     Returns the single-use call and the original delivery state for exception handling.
  129|     """
  130|     import main,parent30,paper1309,training30,env_link_pc,flags31,fde33,win35,seal37
  131|     code,header=version()
  132|     need(main.identity(cfg)==pin and cfg['code']==code and cfg['fixed_output']==env_link_pc.FIXED)
  133|     need(cfg['numeric_inventory_sha256']==sha(inventory)!=SOURCE_MAP)
  134|     need(admission['source_map_sha256']==reviewed['source_map_sha256']==SOURCE_MAP)
  135|     training=training30.bind(cfg,pin,train_refs=train_refs,source_match=source_match,
  136|                              admission=admission,load_once=load_once)
  137|     sink=paper1309.PaperSummary(pin,'NDPNet')
  138|     rt=Runtime(host,pin,cfg,training,sink,reviewed,projection,inventory,code)
  139|     receipt=Receipt(pin,sink,cfg['training_status'],header,primary,supplement)
  140|     handoff,state=parent30.bind(cfg,pin,rt,out,receipt.first,receipt.extra)
  141|     def once():
  142|         # Never expose j, private rows or decomposition to the administrative channel.
  143|         with seal37.attached(main,out), win35.attached(main), flags31.attached(main), fde33.attached(main,out):
  144|             j=handoff()
  145|         need(tuple(rt.receipts)==SEEDS and j['receipts']==rt.receipts)
  146|         need(receipt.accepted and state.primary_accepted and main.identity(cfg)==pin)
  147|         need(tuple(j['passing'])==sink.table.passing and len(j['gates'])==3)
  148|         need(tuple(s for s,g in zip(SEEDS,j['gates']) if g['pass'] is True)==sink.table.passing)
  149|         return dict(primary='accepted',supplement=receipt.side)
  150|     return once,state,receipt
````

===== 附件 B5：kit05/t1/seal37.py（正式工具包 kit05；SHA-256 c96bcfd6f0475c7cdc9a0cd0db8c1addd3d49eb55955de2ee3166659150ce01a；263 行）=====

````python
    1| """NDPNet T1 early seal of each seed's main table before its policy training (research 11, 2026-12-23).  T1 entry r6 only.
    2| 
    3| Governing: SUPP02_NDP_T1_MEMORY_AND_EARLY_SEAL_20261223.md (ed9732bc...) section 2: "策略训练开始之前，把这一颗除策略对照
    4| 以外的全部内容先封存一份。"  The reader (p01 package) writes a seed's private files only after its policy training
    5| (main.scoring calls policies.run, then execute calls private()); no reader byte is changed here.
    6| 
    7| During one T1 call this module:
    8|   1. passes every cl298_core.score_ext call through and keeps, within each main.scoring call, the return of the first
    9|      len(main.VIEWS) calls (the two view fits of the main table) and, from the first call's _debug dict, the per-window
   10|      values exactly as win35.extract computes them (the same pure function on the same dict);
   11|   2. when main.scoring calls policies.run (before the policy training starts): finds main.scoring's and main.execute's
   12|      frames, takes a deep copy of the rows and writes into the copy what flags31.attach and win35.attach will write into
   13|      the real rows after scoring returns (their own attach functions on the copy; the log lines they add for the copy
   14|      are removed again), builds the seed product exactly as main.scoring's return expression builds it, without
   15|      'controls', adds binding and scope as main.execute does, and writes, as main.private writes them, into
   16|      <out>/early_seal/<seed>/: actions.jsonl, components.npz, seed.json (rows and components digests), then SEAL.json
   17|      (the three files' digests and the stage 'before policy training');
   18|   3. after main.private returns: compares <out>/<seed>/ with the seal: actions.jsonl and components.npz byte for byte,
   19|      and seed.json as a dict: final == seal + {'controls': final controls}, nothing else added, dropped or changed;
   20|      writes <out>/early_seal/<seed>/compare.json (ok and the names of what differs, never a value).
   21| The seal is placed beside the seed's folder because main.private creates <out>/<seed>/ exclusively (a folder made there
   22| earlier would make the formal write fail).  Before writing, every item is checked to hold no truth coordinates and no
   23| per-frame errors: no key among BAD_KEYS, no list of 30 numbers or of 30 number pairs, no array with a 30-long axis (every
   24| per-action list of NDPNet K31 has at least 32 items, so this cannot catch a legitimate field).
   25| Every step is in try/except: a failure is logged in LOG (and, where possible, in compare.json) and never raised; the
   26| policy training, main.private and everything after run unchanged.  The real rows and the product are never changed.
   27| The seal never enters joint.json, restricted_summary.json, the endpoint aggregates or the export (they read named files).
   28| 
   29| Version r2 (seal37, research 11, 2026-12-24, ndp_t1/r5/entry37): on 241 the r07 walk refused all three seals because
   30| the rows' 'slots' and 'outside' lists can hold exactly 30 entries (r07: 105 windows and 33 windows in each seed).  They
   31| are object ids from the label-free roster, which the reader requires to be ints, so they are neither coordinates nor
   32| errors.  write_seal now checks each row with clean_row: these two fields pass when every entry is an integer; every
   33| other field, and an id list holding anything else, is checked by clean() as before.  No other change."""
   34| import copy
   35| import hashlib
   36| import json
   37| import sys
   38| 
   39| import numpy as np
   40| 
   41| FOLDER = 'early_seal'
   42| LOG = []
   43| TEST = None
   44| BAD_KEYS = frozenset({'gt', 'target', 'targets', 'paths', 'Y', 'M6', 'history', 'residual', 'xy'})
   45| FRAMES = 30
   46| ID_FIELDS = ('slots', 'outside')       # label-free object ids (the reader requires ints)
   47| ROW_FIELDS = frozenset(('id index fold slots outside winner U32 lexical actions top1 mode_ade minADE6 action_ade abstain '
   48|                         'alignment donor_indices F0-29 F0-36-weight6').split())
   49| 
   50| 
   51| def _num(x):
   52|     return isinstance(x, (int, float)) and not isinstance(x, bool)
   53| 
   54| 
   55| def clean(x):
   56|     """True when x holds no truth coordinates and no per-frame errors (see the module text)."""
   57|     if isinstance(x, dict):
   58|         return not (set(map(str, x)) & BAD_KEYS) and all(clean(v) for v in x.values())
   59|     if isinstance(x, (list, tuple)):
   60|         if len(x) == FRAMES and (all(_num(v) for v in x) or
   61|                                  all(isinstance(v, (list, tuple)) and len(v) == 2 and all(map(_num, v)) for v in x)):
   62|             return False
   63|         return all(clean(v) for v in x)
   64|     if isinstance(x, np.ndarray):
   65|         return FRAMES not in x.shape
   66|     return True
   67| 
   68| 
   69| def clean_row(s):
   70|     """clean() for one private row, except that the id lists ID_FIELDS pass when every entry is an integer (int or a
   71|     numpy integer, never bool).  An id list holding anything else, and every other field, is checked by clean()."""
   72|     for k, v in s.items():
   73|         if (k in ID_FIELDS and isinstance(v, (list, tuple))
   74|                 and all(isinstance(i, (int, np.integer)) and not isinstance(i, bool) for i in v)):
   75|             continue
   76|         if str(k) in BAD_KEYS or not clean(v):
   77|             return False
   78|     return True
   79| 
   80| 
   81| def sha_file(p):
   82|     return hashlib.sha256(p.read_bytes()).hexdigest()
   83| 
   84| 
   85| def _frame(main, name):
   86|     f = sys._getframe(1)
   87|     while f is not None:
   88|         if f.f_code.co_name == name and f.f_globals is vars(main):
   89|             return f
   90|         f = f.f_back
   91|     raise RuntimeError('frame %s not found' % name)
   92| 
   93| 
   94| def product(main, scenes):
   95|     """The seed product without 'controls', from main.scoring's and main.execute's frames (scoring's return
   96|     expression, then execute's p.update(binding=pin, scope=cfg['scope']))."""
   97|     L = _frame(main, 'scoring').f_locals
   98|     E = _frame(main, 'execute').f_locals
   99|     r, draws = main.r, main.draws
  100|     common = r.common
  101|     M = L['M']
  102|     ids = [x['id'] for x in scenes]
  103|     p = dict(model=L['name'], seed=L['seed'], census=L['census'], scenes=scenes, summary=L['stats'], gate=L['gate'],
  104|              placebos=L['report'], donor_sha=L['donors'], projection=L['projection'], profiles=L['prof'],
  105|              checked=L['count'],
  106|              W3_status='available' if scenes[0][main.VIEWS[0]]['W3'] is not None else 'pending',
  107|              ordered_ids_sha256=common.ids_digest(ids), fold_sha=main.identity([[s['id'], s['fold']] for s in scenes]),
  108|              bootstrap=dict(seed=common.MATRIX_SEED, shape=list(M.shape), sha=draws.matrix_digest(M)),
  109|              pwADE='unavailable', probability_F1='unavailable')
  110|     p.update(binding=E['pin'], scope=E['cfg']['scope'])
  111|     return p, L['parts']
  112| 
  113| 
  114| def write_seal(main, folder, p, parts):
  115|     """As main.private, into folder, without 'controls'; then SEAL.json.  Raises on any failure."""
  116|     if 'controls' in p:
  117|         raise ValueError('controls in the seal')
  118|     scenes = p['scenes']
  119|     for s in scenes:
  120|         if set(s) != ROW_FIELDS:
  121|             raise ValueError('scene fields')
  122|     rest = {k: v for k, v in p.items() if k != 'scenes'}
  123|     if not (all(clean_row(s) for s in scenes) and clean(rest) and all(clean(np.asarray(v)) for v in parts.values())):
  124|         raise ValueError('truth coordinates or per-frame errors in an item')
  125|     folder.parent.mkdir(mode=0o700, exist_ok=True)
  126|     folder.mkdir(mode=0o700)
  127|     rows = folder / 'actions.jsonl'
  128|     with rows.open('xb') as f:
  129|         for s in scenes:
  130|             f.write(main.encode(s) + b'\n')
  131|     comp = folder / 'components.npz'
  132|     np.savez_compressed(comp, **parts)
  133|     meta = folder / 'seed.json'
  134|     meta.write_bytes(main.encode(dict(rest, rows=main.l.digest(rows), components=main.l.digest(comp))))
  135|     files = {n: sha_file(folder / n) for n in ('actions.jsonl', 'components.npz', 'seed.json')}
  136|     (folder / 'SEAL.json').write_bytes(main.encode(dict(seed=p['seed'], stage='before policy training', files=files)))
  137|     return files
  138| 
  139| 
  140| def compare(seal, final):
  141|     """(ok, reasons): seal + controls == final.  Names only, never values."""
  142|     why = []
  143|     for n in ('actions.jsonl', 'components.npz'):
  144|         if not (seal / n).is_file() or not (final / n).is_file():
  145|             why.append(n + ' missing')
  146|         elif (seal / n).read_bytes() != (final / n).read_bytes():
  147|             why.append(n + ' bytes differ')
  148|     try:
  149|         a = json.loads((seal / 'seed.json').read_bytes())
  150|         b = json.loads((final / 'seed.json').read_bytes())
  151|         if 'controls' in a:
  152|             why.append('seal holds controls')
  153|         if 'controls' not in b:
  154|             why.append('final lacks controls')
  155|         for k in sorted((set(a) | set(b)) - {'controls'}):
  156|             if k not in a:
  157|                 why.append('seed.json: ' + k + ' only in the final file')
  158|             elif k not in b:
  159|                 why.append('seed.json: ' + k + ' only in the seal')
  160|             elif a[k] != b[k]:
  161|                 why.append('seed.json: ' + k + ' differs')
  162|     except Exception as e:
  163|         why.append('seed.json ' + type(e).__name__)
  164|     return not why, why
  165| 
  166| 
  167| class attached:
  168|     """Install for one T1 call; restores main.scoring, main.private, policies.run and cl298_core.score_ext on exit."""
  169| 
  170|     def __init__(self, main, out):
  171|         from pathlib import Path
  172|         self.main, self.out = main, Path(out)
  173| 
  174|     def __enter__(self):
  175|         import policies
  176|         import flags31
  177|         import win35
  178|         m = self.main
  179|         kernel = m.r.fit.__globals__['cl298_core']
  180|         W, K9 = kernel.W, kernel.K9
  181|         views = tuple(m.VIEWS)
  182|         o = dict(scoring=m.scoring, private=m.private, run=policies.run, score_ext=kernel.score_ext)
  183|         self.orig = (o, kernel, policies)
  184|         st = dict(on=False, kept=[], win=None, sealed={})
  185|         out = self.out
  186| 
  187|         def score_ext(dev, X, Y0, E, acts, *a, **k):
  188|             if not st['on'] or len(st['kept']) >= len(views):
  189|                 return o['score_ext'](dev, X, Y0, E, acts, *a, **k)
  190|             first = not st['kept']
  191|             d = k.get('_debug')
  192|             own = first and d is None
  193|             if own:
  194|                 d = {}
  195|                 k['_debug'] = d
  196|             res = o['score_ext'](dev, X, Y0, E, acts, *a, **k)
  197|             st['kept'].append(res)
  198|             if first:
  199|                 try:
  200|                     st['win'] = (win35.extract(d, res, dev.fold, dev.repl, W, K9), res)
  201|                 except Exception as e:
  202|                     st['win'] = e
  203|                 if own:
  204|                     d.clear()
  205|             return res
  206| 
  207|         def run(scenes, actions, targets, speeds, design, fit, history, *, seed, geometry_result=None):
  208|             if st['on']:
  209|                 try:
  210|                     rows = copy.deepcopy(scenes)
  211|                     n1, n2 = len(flags31.LOG), len(win35.LOG)
  212|                     try:
  213|                         win35.attach(seed, rows, st['win'])
  214|                         flags31.attach(seed, rows, list(st['kept']), views)
  215|                     finally:
  216|                         del flags31.LOG[n1:]
  217|                         del win35.LOG[n2:]
  218|                     p, parts = product(m, rows)
  219|                     if p['seed'] != seed:
  220|                         raise ValueError('seed')
  221|                     files = write_seal(m, out / FOLDER / str(seed), p, parts)
  222|                     st['sealed'][seed] = files
  223|                     LOG.append((seed, 'sealed', len(rows)))
  224|                 except Exception as e:
  225|                     LOG.append((seed, 'seal ' + type(e).__name__, str(e)[:160]))
  226|                 if TEST is not None:
  227|                     TEST.setdefault('seal_called', []).append(seed)
  228|             return o['run'](scenes, actions, targets, speeds, design, fit, history, seed=seed,
  229|                             geometry_result=geometry_result)
  230| 
  231|         def scoring(*args, **kw):
  232|             st['on'], st['kept'], st['win'] = True, [], None
  233|             try:
  234|                 return o['scoring'](*args, **kw)
  235|             finally:
  236|                 st['on'], st['kept'], st['win'] = False, [], None
  237| 
  238|         def private(out_, p, parts):
  239|             seed = p.get('seed')
  240|             res = o['private'](out_, p, parts)
  241|             try:
  242|                 if seed in st['sealed']:
  243|                     ok, why = compare(out / FOLDER / str(seed), out / str(seed))
  244|                     (out / FOLDER / str(seed) / 'compare.json').write_bytes(
  245|                         m.encode(dict(seed=seed, ok=ok, differs=why)))
  246|                     LOG.append((seed, 'compare ' + ('equal' if ok else 'DIFFERS'), ';'.join(why)[:160]))
  247|                 else:
  248|                     LOG.append((seed, 'compare skipped', 'no seal'))
  249|             except Exception as e:
  250|                 LOG.append((seed, 'compare ' + type(e).__name__, str(e)[:160]))
  251|             return res
  252| 
  253|         kernel.score_ext = score_ext
  254|         m.scoring, m.private = scoring, private
  255|         policies.run = run
  256|         return self
  257| 
  258|     def __exit__(self, *exc):
  259|         o, kernel, policies = self.orig
  260|         self.main.scoring, self.main.private = o['scoring'], o['private']
  261|         policies.run = o['run']
  262|         kernel.score_ext = o['score_ext']
  263|         return False
````

===== 附件 B6：kit05/t1/flags31.py（正式工具包 kit05；SHA-256 4e81e2c8d75bafb70e73661377b347e3d754111d1e32b509156ec930abaea2bc；110 行）=====

````python
    1| """NDPNet T1 per-window acted flags (research 11, 2026-12-23).  T1 entry r3 only.
    2| 
    3| Answer ANSWER_KEYAN11_ACTED_FLAGS_20261222.md (c2d3279f...) section 1: the N6 acted flag goes into each seed's
    4| restricted private file (actions.jsonl), from the same read, the same fold fits and the same prior view as the main
    5| table.  The reader (p01 package) keeps it only in memory (cl298_core ACT['N6|F0'], from gated(): score > tau).
    6| Every reader byte stays unchanged.  During one T1 call this module:
    7|   1. wraps main.scoring; inside each call it wraps reader_r2.fit for exactly the first len(main.VIEWS) calls (the
    8|      per-view fits in scoring's view loop), keeps those result objects and then restores the original fit, so the
    9|      policy training that follows receives the original function;
   10|   2. after scoring returns, checks per view that the kept result reproduces, in row order, every row's C_eval, N6, S
   11|      and S flag exactly; only then writes into that view's dict N6_abstain (not result.acted['N6|F0'][i]) and
   12|      S_eligible (len(outside) >= 1, the reader's own repl rule, cross-checked against the row's replacement menu);
   13|   3. on any exception or mismatch writes None to both fields of that view for every row (missing record, never an
   14|      abstention), keeps the reason in LOG and never raises, so the main table and the supplement go on unchanged.
   15| Scene-level keys are unchanged, so main.private's field check is unchanged.  The flags never enter joint.json or
   16| restricted_summary.json: both are built from per-seed and pooled statistics, not from rows.
   17| """
   18| FIELDS = ('N6_abstain', 'S_eligible')
   19| LOG = []
   20| 
   21| 
   22| def _flags(rows, key, res):
   23|     """Per-window (N6_abstain, S_eligible) for one view, or raise."""
   24|     n = len(rows)
   25|     base = res.baseline
   26|     n6, s = res.totals['N6|F0'], res.totals['S|F0']
   27|     a6, a_s = res.acted['N6|F0'], res.acted['S|F0']
   28|     if not (len(base) == len(n6) == len(s) == len(a6) == len(a_s) == n):
   29|         raise ValueError('length')
   30|     out = []
   31|     for i, row in enumerate(rows):
   32|         v = row[key]
   33|         if not (v['C_eval'] == float(base[i]) and v['N6'] == float(n6[i]) and v['S'] == float(s[i])):
   34|             raise ValueError('row %d: kept fit does not reproduce the row' % i)
   35|         f = v['S_abstain']
   36|         if type(f) is not bool or f != (not bool(a_s[i])):
   37|             raise ValueError('row %d: S flag' % i)
   38|         acted6 = bool(a6[i])
   39|         if not acted6 and v['N6'] != v['C_eval']:
   40|             raise ValueError('row %d: N6 abstained but N6 differs from C_eval' % i)
   41|         eligible = len(row['outside']) >= 1
   42|         if eligible != any(k[0] == 'R' for k in row['actions']):
   43|             raise ValueError('row %d: menu' % i)
   44|         if not eligible and (acted6 or not f):
   45|             raise ValueError('row %d: acted without a replacement menu' % i)
   46|         out.append((not acted6, eligible))
   47|     return out
   48| 
   49| 
   50| def attach(seed, rows, kept, views):
   51|     """Write the two fields into every row's view dicts.  Never raises."""
   52|     for v, key in enumerate(views):
   53|         try:
   54|             if v >= len(kept):
   55|                 raise ValueError('fit result not kept')
   56|             vals = _flags(rows, key, kept[v])
   57|             LOG.append((seed, key, 'written', len(vals)))
   58|         except Exception as e:
   59|             vals = None
   60|             LOG.append((seed, key, type(e).__name__, str(e)[:160]))
   61|         try:
   62|             for i, row in enumerate(rows):
   63|                 d = row[key]
   64|                 if vals is None:
   65|                     d['N6_abstain'] = d['S_eligible'] = None
   66|                 else:
   67|                     d['N6_abstain'], d['S_eligible'] = vals[i]
   68|         except Exception as e:
   69|             LOG.append((seed, key, 'write ' + type(e).__name__, str(e)[:160]))
   70| 
   71| 
   72| class attached:
   73|     """Install for one T1 call; restores main.scoring and reader_r2.fit on exit."""
   74| 
   75|     def __init__(self, main):
   76|         self.main = main
   77| 
   78|     def __enter__(self):
   79|         m = self.main
   80|         r = m.r
   81|         orig_scoring, orig_fit = m.scoring, r.fit
   82|         views = tuple(m.VIEWS)
   83|         self.orig = (orig_scoring, orig_fit)
   84| 
   85|         def scoring(*args, **kw):
   86|             kept = []
   87| 
   88|             def fit(*a, **k):
   89|                 res = orig_fit(*a, **k)
   90|                 if len(kept) < len(views):
   91|                     kept.append(res)
   92|                 if len(kept) >= len(views):
   93|                     r.fit = orig_fit
   94|                 return res
   95|             r.fit = fit
   96|             try:
   97|                 out = orig_scoring(*args, **kw)
   98|             finally:
   99|                 r.fit = orig_fit
  100|             try:
  101|                 attach(out[0]['seed'], out[0]['scenes'], kept, views)
  102|             except Exception as e:
  103|                 LOG.append((None, None, 'attach ' + type(e).__name__, str(e)[:160]))
  104|             return out
  105|         m.scoring = scoring
  106|         return self
  107| 
  108|     def __exit__(self, *exc):
  109|         self.main.scoring, self.main.r.fit = self.orig
  110|         return False
````

===== 附件 B7：kit05/t1/fde33.py（正式工具包 kit05；SHA-256 cb9293281c3e3270f6d00cdaeaa3485ae65e76924a0f78d9f3d36fa54a18a1a4；359 行）=====

````python
    1| """NDPNet T1 endpoint aggregates, the five FDE fields (research 11, 2026-12-23).  T1 entry r4 only.
    2| fde33 supersedes fde32.py (881fb61f..., kept, never run): the joint document's seed entries now drop 'columns' (five
    3| field names, the same as the cells' keys) as well as the replicate means, so that the joint passes this module's own
    4| rule of no list longer than three items.  No other change.
    5| 
    6| Governing: supplement 4 (SUPP04_MTR_WOMD_FDE_AGGREGATES_20261222.md, 20ccf52c...) section 1, whose fields and definitions
    7| are those of the signed reader amendment 02 r5 (3f0745ea...) section 1; dispatch DISPATCH_NDP_T1_PREP_20261223.md
    8| (fac015c0...) section 5; the owner's "终点误差：要加".  A port of MTR's endpoint40.py (9d1a7dc5...): the same seed, pool,
    9| pooled and together; the per-window values come from NDPNet's own scoring instead of MTR's journal.
   10| 
   11| FDE: 1000 x the distance between the Top-1 path and the truth at frame 30 (index 29), mm.
   12|   E_FDE     S0, every final window, L = 0 included
   13|   H_FDE     best gain over the legal replacements, chosen afresh by FDE, never below 0; 0 at L = 0
   14|   Hdel_FDE  best gain over the deletions, chosen afresh by FDE, never below 0; 0 at L = 0
   15|   W4_FDE    FDE(C) - FDE(N6)     W2_FDE    FDE(N6) - FDE(S)     (view F0-29, the main arm)
   16| E, H, Hdel: the registered womdr/items18.cl152_quantities with FDE in the place of ADE.
   17| W4, W2: the C, N6 and S predictions the reader already scored on ADE: C = y0 - Etil (Etil the C-med table of the window's
   18| outer fold), N6 = C - c6 where N6 acted, S = the replacement S chose minus Etil where S acted, else C.  Nothing is fitted
   19| or chosen again.
   20| Points, counts, SE: womdr/endpoints.scene_summary and check_seed; the W4 and W2 pooled points also through
   21| endpoints.pool.  Band: the first 2,000 rows of the draw matrix the seed's scoring built (draws.build_matrix's own return,
   22| checked against the product's bootstrap digest); per row the window mean; over the passing seeds the equal-weight mean;
   23| the 2.5% and 97.5% quantiles.  E, H, Hdel for every seed; W4, W2 only for a seed that passed the usability gate; pooled
   24| over the passing seeds when at least two passed and they share one ordered window list with the joint step.
   25| 
   26| How the values are caught, without changing a reader byte:
   27|   1. during each main.scoring call, the first call of cl298_core.score_ext (the fit of view F0-29, on the first pass of
   28|      scoring's view loop) is made with _debug={} (score_ext's own parameter, documented to change no computation); from
   29|      it Rout (the residual after the C-med table) and c6_out (the N6 correction, 0 where N6 did not act) are copied and
   30|      the dict is dropped; the call's own arguments give E = y0 - y and each replaceable window's Top-1 action paths; its
   31|      return gives the C, N6 and S totals, the acts and the replacement S chose.  score_ext is restored at once;
   32|   2. during the same scoring call draws.build_matrix's return is kept (a reference, no copy);
   33|   3. after scoring returns: checks (the caught fit is view F0-29: exactly the rows' C_eval, N6, S; the rebuilt C, N6, S
   34|      predictions give the rows' gains; every action's 30-frame mean distance equals the reader's own action_ade, the
   35|      reader's reconcile tolerance; the kept matrix has the product's bootstrap digest), then the cells and the 2,000
   36|      replicate means, written to <out>/endpoint_aggregates/<seed>.json;
   37|   4. when the handoff ends, by success or by failure: the seed records are read back and <out>/endpoint_aggregates/
   38|      joint.json is written, without the replicate means.
   39| NDPNet's reader keeps no native S0 FDE total, so the MTR check "E_FDE equals the native S0 FDE" becomes the per-action
   40| check against action_ade in step 3.
   41| A failure is that record's own state (status 'failed', the stage, a bounded category); nothing is raised into the reader
   42| and no other output file is touched.  No error of a single window or action is written.  The replicate means stay in the
   43| seed records: the draws are fixed and public, so where 2,000 windows or fewer differ from zero the means determine the
   44| single values; that is why they never enter the joint document.
   45| """
   46| import hashlib
   47| import json
   48| import math
   49| import os
   50| import sys
   51| from math import fsum
   52| from pathlib import Path
   53| 
   54| import numpy as np
   55| 
   56| FRAME, REPLICATES = 29, 2000
   57| ITEM = 'endpoint_aggregates'
   58| FOLDER = 'endpoint_aggregates'
   59| VIEW = 'F0-29'
   60| SEEDS = (20261006, 20261007, 20261008)
   61| REL, ABS = 1e-12, 1e-8                      # main.reconcile's tolerance for the independent ADE
   62| NOTE = ('Descriptive only: no A to E state, no comparison with the ADE margin, no primary endpoint is changed. H_FDE and '
   63|         'Hdel_FDE choose their winner by FDE; W4_FDE and W2_FDE keep the decisions made on ADE.')
   64| TWO = 'two of three registered seeds passed the usability gate'
   65| ADAPTER = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
   66| LOG = []
   67| TEST = None            # synthetic walks only: a dict that receives each seed's caught inputs; stays None in T1
   68| 
   69| 
   70| def _reg():
   71|     from womdr import endpoints, items18, common, writers, projection_sign, draws
   72|     return endpoints, items18, common, writers, projection_sign, draws
   73| 
   74| 
   75| def need(ok, category):
   76|     if not ok:
   77|         from womdr.common import Stop
   78|         raise Stop(category)
   79| 
   80| 
   81| def close(a, b):
   82|     return math.isclose(float(a), float(b), rel_tol=REL, abs_tol=ABS)
   83| 
   84| 
   85| def native(cap, rows, frame=FRAME):
   86|     """Per window (E, H, Hdel) by FDE, in row order.  Checks every action against the reader's action_ade."""
   87|     _, I18, _, _, _, _ = _reg()
   88|     E, acts, L = cap['E'], cap['acts'], cap['L']
   89|     n = len(rows)
   90|     need(E.shape == (n, 30, 2) and len(L) == n and np.isfinite(E).all(), 'fde_shape')
   91|     out = np.zeros((n, 3))
   92|     for i, row in enumerate(rows):
   93|         need(int(L[i]) == len(row['outside']), 'fde_menu')
   94|         if i in acts:
   95|             Y, kind = np.asarray(acts[i]['Y'], dtype=float), np.asarray(acts[i]['kind'])
   96|             need(Y.ndim == 3 and Y.shape[1:] == (30, 2) and len(kind) == len(Y) and int(kind[0]) == 0, 'fde_menu')
   97|             need(np.array_equal(Y[0], cap['Y0'][i]), 'fde_menu')
   98|             D = Y - Y[0] + E[i]                  # each action's path minus the truth; exactly E[i] for S0
   99|         else:
  100|             need(int(L[i]) == 0, 'fde_menu')
  101|             kind, D = np.array([0]), E[i][None]
  102|         dist = 1000.0 * np.linalg.norm(D, axis=-1)
  103|         ade = row['action_ade']
  104|         need(len(ade) >= len(D) and np.isfinite(dist).all(), 'fde_native')
  105|         for k in range(len(D)):
  106|             need(close(fsum(dist[k].tolist()) / 30, ade[k]), 'fde_native')
  107|         J = dist[:, frame]
  108|         q = I18.cl152_quantities(J, J, J, kind, None, int(L[i]))
  109|         out[i] = q['S0_top1'], q['H_top1'], q['Hdel_top1']
  110|     return out
  111| 
  112| 
  113| def pairs(cap, rows, frame=FRAME):
  114|     """Per window (W4, W2) at frame 30 from the C, N6 and S predictions the reader scored; checked against the rows."""
  115|     E, R, c6, res, acts = cap['E'], cap['Rout'], cap['c6'], cap['result'], cap['acts']
  116|     n = len(rows)
  117|     need(R.shape == c6.shape == (n, 30, 2), 'fde_shape')
  118|     a6, aS, jS = res.acted['N6|F0'], res.acted['S|F0'], res.s_choice
  119|     out = np.zeros((n, 2))
  120|     for i in range(n):
  121|         eC = R[i]
  122|         if bool(a6[i]):
  123|             eN = R[i] - c6[i]
  124|         else:
  125|             need(not np.any(c6[i]), 'fde_rebuild')
  126|             eN = eC
  127|         j = int(jS[i])
  128|         if bool(aS[i]):
  129|             Y, kind = np.asarray(acts[i]['Y'], dtype=float), np.asarray(acts[i]['kind'])
  130|             swaps = Y[kind == 2]
  131|             need(0 <= j < len(swaps), 'fde_rebuild')
  132|             eS = R[i] + (swaps[j] - Y[0])
  133|         else:
  134|             need(j == -1, 'fde_rebuild')
  135|             eS = eC
  136|         e0 = np.linalg.norm(E[i], axis=-1).mean()
  137|         gain = lambda e: 1000.0 * (e0 - np.linalg.norm(e, axis=-1).mean())
  138|         v = rows[i][VIEW]
  139|         need(close(gain(eC), v['C_eval']) and close(gain(eN), v['N6']) and close(gain(eS), v['S']), 'fde_rebuild')
  140|         f = lambda e: 1000.0 * float(np.linalg.norm(e[frame]))
  141|         out[i] = f(eC) - f(eN), f(eN) - f(eS)
  142|     return out
  143| 
  144| 
  145| def same_view(cap, rows):
  146|     """The caught fit is the F0-29 fit whose values the rows hold (exact, as main.scoring took them)."""
  147|     res = cap['result']
  148|     for i, row in enumerate(rows):
  149|         v = row[VIEW]
  150|         need(v['C_eval'] == float(res.baseline[i]) and v['N6'] == float(res.totals['N6|F0'][i])
  151|              and v['S'] == float(res.totals['S|F0'][i]), 'fde_view')
  152| 
  153| 
  154| def seed(number, product, cap, M, frame=FRAME, rows_from=0):
  155|     """One seed's record: cells and, above the small-cell limit, the 2,000 replicate means.  Never raises."""
  156|     EP, _, C, W, PS, DR = _reg()
  157|     passed = bool(product.get('gate', {}).get('pass')) if isinstance(product, dict) else False
  158|     doc = dict(analysis=ITEM, arm=VIEW, status='failed', failure=None, seed=number, unit='mm', frame=frame + 1,
  159|                gate='passed' if passed else 'failed', adapter_sha256=ADAPTER)
  160|     try:
  161|         need(cap is not None and cap.get('result') is not None, 'fde_not_caught')
  162|         rows = product['scenes']
  163|         ids = [r['id'] for r in rows]
  164|         n = len(ids)
  165|         need(C.ids_digest(ids) == product['ordered_ids_sha256'], 'fde_order')
  166|         same_view(cap, rows)
  167|         X = native(cap, rows, frame)
  168|         if passed:
  169|             X = np.column_stack((X, pairs(cap, rows, frame)))
  170|         need(np.isfinite(X).all(), 'fde_value')
  171|         need(M is not None and DR.matrix_digest(M) == product['bootstrap']['sha'] and M.shape[1] == n
  172|              and len(M) >= rows_from + REPLICATES, 'fde_matrix')
  173|         cells = {k: EP.scene_summary(x, n) for k, x in zip(EP.NATIVE + EP.PAIRS, X.T)}
  174|         EP.check_seed(cells, n, passed)
  175|         doc.update(windows=n, order_sha256=C.ids_digest(ids), cells=cells, columns=list(cells),
  176|                    replicates=[] if n <= C.SUPPRESS_AT else [
  177|                        (np.bincount(row, minlength=n) @ X / n).tolist() for row in M[rows_from:rows_from + REPLICATES]],
  178|                    status='complete')
  179|     except Exception as e:
  180|         doc = {k: v for k, v in doc.items() if k not in ('windows', 'order_sha256', 'cells', 'columns', 'replicates')}
  181|         doc.update(status='failed', failure=dict(stage='compute', category=PS.category_of(e)))
  182|     return W._clean(doc)
  183| 
  184| 
  185| def not_run(number, category, stage='not run'):
  186|     return dict(analysis=ITEM, arm=VIEW, status='failed', seed=number, failure=dict(stage=stage, category=category))
  187| 
  188| 
  189| def pool(cells, passers, n):
  190|     """Points only: the mean over the passing seeds.  W4 and W2 go through the registered pool() as well."""
  191|     EP, _, C, _, _, _ = _reg()
  192|     if n <= C.SUPPRESS_AT:
  193|         return {k: EP.suppressed(n) for k in EP.NATIVE + EP.PAIRS}
  194|     out = {k: dict(point=fsum(cells[s][k]['point'] for s in passers) / len(passers), unit='mm', support=n)
  195|            for k in EP.NATIVE + EP.PAIRS}
  196|     need({k: out[k] for k in EP.PAIRS} == EP.pool({s: cells[s] for s in passers}, passers, n), 'fde_pool')
  197|     return out
  198| 
  199| 
  200| def pooled(docs, passers, n):
  201|     """Points by pool(), bands from the replicate means of the passing seeds, which share each draw and one list."""
  202|     EP, _, C, _, _, _ = _reg()
  203|     out = pool({s: docs[s]['cells'] for s in passers}, passers, n)
  204|     if n > C.SUPPRESS_AT:
  205|         R = np.array([docs[s]['replicates'] for s in passers], dtype=float)
  206|         need(R.shape == (len(passers), REPLICATES, 5) and np.isfinite(R).all(), 'fde_replicates')
  207|         for k, x in zip(EP.NATIVE + EP.PAIRS, R.mean(0).T):
  208|             out[k]['ci95'] = np.quantile(x, [.025, .975]).tolist()
  209|     return out
  210| 
  211| 
  212| def shape_ok(obj):
  213|     """The joint document: no replicate key and no list longer than three items anywhere."""
  214|     if isinstance(obj, dict):
  215|         return 'replicates' not in obj and all(shape_ok(v) for v in obj.values())
  216|     if isinstance(obj, (list, tuple)):
  217|         return len(obj) <= 3 and all(shape_ok(v) for v in obj)
  218|     return True
  219| 
  220| 
  221| def together(docs, ref):
  222|     """docs: seed -> record read back (or None).  ref: (windows, order digest) of the joint step's ordered list, or
  223|     None.  The passing seeds are those whose record says the gate passed.  Never raises."""
  224|     EP, _, C, W, PS, _ = _reg()
  225|     passers = [s for s in SEEDS if docs.get(s) and docs[s].get('gate') == 'passed']
  226|     keep = lambda s, d: dict({k: v for k, v in d.items() if k not in ('replicates', 'columns')},
  227|                              gate='passed' if s in passers else 'failed: archived, not interpreted')
  228|     out = dict(analysis=ITEM, status='complete', failure=None, note=NOTE, frame=FRAME + 1, passing=passers,
  229|                seeds={str(s): keep(s, docs.get(s) or not_run(s, 'record_absent')) for s in SEEDS}, pooled=None,
  230|                label=TWO if len(passers) == 2 else None,
  231|                reason=None if len(passers) >= 2 else 'fewer than two seeds passed the gate: no pooled value')
  232|     try:
  233|         have = {s: d for s, d in docs.items() if d and d.get('status') == 'complete'}
  234|         need(all(d['seed'] == s for s, d in have.items()), 'fde_seed_record')
  235|         for s, d in have.items():
  236|             EP.check_seed(d['cells'], d['windows'], s in passers)
  237|         if len(passers) >= 2:
  238|             if not set(passers) <= set(have):
  239|                 out.update(status='failed', failure=dict(stage='joint', category='passing_record_incomplete'))
  240|             elif ref is not None and {(have[s]['windows'], have[s]['order_sha256']) for s in passers} == {tuple(ref)}:
  241|                 out['pooled'] = pooled(have, passers, ref[0])
  242|             else:
  243|                 out.update(status='failed', failure=dict(stage='joint', category='window_lists_differ'), reason='the '
  244|                            'passing seeds and the joint step do not have one ordered window list: no pooled point and '
  245|                            'no pooled band')
  246|         absent = [str(s) for s in SEEDS if s not in have]
  247|         if absent and out['failure'] is None:
  248|             out.update(status='failed', failure=dict(stage='joint', category='seed_record_absent', seeds=absent))
  249|     except Exception as e:
  250|         out.update(status='failed', pooled=None, failure=dict(stage='joint', category=PS.category_of(e)))
  251|     if out['pooled'] is None and out['reason'] is None:
  252|         out['reason'] = 'no pooled value: ' + out['failure']['category']
  253|     out = W._clean(out)
  254|     if not shape_ok(out):
  255|         out = dict(analysis=ITEM, status='failed', pooled=None, passing=passers,
  256|                    failure=dict(stage='joint', category='fde_joint_shape'), reason='refused: per-draw values in the joint')
  257|     return out
  258| 
  259| 
  260| def encode(doc):
  261|     return json.dumps(doc, ensure_ascii=False, sort_keys=True, allow_nan=False).encode('utf8')
  262| 
  263| 
  264| def write_new(path, data):
  265|     fd = os.open(str(path), os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
  266|     with os.fdopen(fd, 'wb') as f:
  267|         f.write(data)
  268|         f.flush()
  269|         os.fsync(f.fileno())
  270| 
  271| 
  272| class attached:
  273|     """Install for one T1 call; restores main.scoring, draws.build_matrix and cl298_core.score_ext on exit."""
  274| 
  275|     def __init__(self, main, out):
  276|         self.main, self.out = main, Path(out)
  277|         self.ref = None
  278|         self.written = {}
  279| 
  280|     def folder(self):
  281|         f = self.out / FOLDER
  282|         if not f.is_dir():
  283|             f.mkdir(mode=0o700)
  284|         return f
  285| 
  286|     def __enter__(self):
  287|         m = self.main
  288|         kernel = m.r.fit.__globals__['cl298_core']
  289|         draws = m.draws
  290|         orig_scoring, orig_score_ext, orig_build = m.scoring, kernel.score_ext, draws.build_matrix
  291|         self.orig = (orig_scoring, kernel, orig_score_ext, draws, orig_build)
  292| 
  293|         def scoring(*args, **kw):
  294|             cap, kept = {}, []
  295| 
  296|             def score_ext(dev, X, Y0, E, acts, *a, **k):
  297|                 kernel.score_ext = orig_score_ext
  298|                 d = {}
  299|                 k['_debug'] = d
  300|                 res = orig_score_ext(dev, X, Y0, E, acts, *a, **k)
  301|                 try:
  302|                     cap.update(E=np.array(E, dtype=float), Y0=np.array(Y0, dtype=float), acts=acts,
  303|                                L=np.asarray(dev.L).copy(), Rout=np.array(d['Rout'], dtype=float),
  304|                                c6=np.array(d['c6_out'], dtype=float), result=res)
  305|                 except Exception as e:
  306|                     LOG.append((args[1] if len(args) > 1 else None, 'catch ' + type(e).__name__))
  307|                 d.clear()
  308|                 return res
  309| 
  310|             def build_matrix(n):
  311|                 M = orig_build(n)
  312|                 if not kept:
  313|                     kept.append(M)
  314|                 return M
  315|             kernel.score_ext, draws.build_matrix = score_ext, build_matrix
  316|             try:
  317|                 out = orig_scoring(*args, **kw)
  318|             finally:
  319|                 kernel.score_ext, draws.build_matrix = orig_score_ext, orig_build
  320|             try:
  321|                 number = out[0]['seed']
  322|                 if TEST is not None:
  323|                     p = out[0]
  324|                     TEST[number] = dict(cap=dict(cap), M=kept[0] if kept else None, gate=dict(p['gate']),
  325|                                         bootstrap=dict(p['bootstrap']), order=p['ordered_ids_sha256'],
  326|                                         rows=[dict(id=r['id'], outside=list(r['outside']), action_ade=list(r['action_ade']),
  327|                                                    view=dict(r[VIEW])) for r in p['scenes']])
  328|                 doc = seed(number, out[0], cap if cap else None, kept[0] if kept else None)
  329|                 if self.ref is None and number == SEEDS[0] and isinstance(out[0].get('scenes'), list):
  330|                     self.ref = (len(out[0]['scenes']), out[0].get('ordered_ids_sha256'))
  331|                 path = self.folder() / ('%d.json' % number)
  332|                 write_new(path, encode(doc))
  333|                 self.written[number] = hashlib.sha256(path.read_bytes()).hexdigest()
  334|                 LOG.append((number, 'seed record', doc['status']))
  335|             except Exception as e:
  336|                 LOG.append((None, 'seed ' + type(e).__name__, str(e)[:160]))
  337|             cap.clear()
  338|             kept.clear()
  339|             return out
  340|         m.scoring = scoring
  341|         return self
  342| 
  343|     def __exit__(self, *exc):
  344|         orig_scoring, kernel, orig_score_ext, draws, orig_build = self.orig
  345|         self.main.scoring = orig_scoring
  346|         kernel.score_ext, draws.build_matrix = orig_score_ext, orig_build
  347|         try:
  348|             docs = {}
  349|             for s in SEEDS:
  350|                 p = self.out / FOLDER / ('%d.json' % s)
  351|                 docs[s] = json.loads(p.read_bytes()) if s in self.written and p.is_file() else None
  352|                 if docs[s] is not None and hashlib.sha256(p.read_bytes()).hexdigest() != self.written[s]:
  353|                     docs[s] = None
  354|             if self.written and self.out.is_dir():
  355|                 write_new(self.folder() / 'joint.json', encode(together(docs, self.ref)))
  356|                 LOG.append((None, 'joint record', 'written'))
  357|         except Exception as e:
  358|             LOG.append((None, 'joint ' + type(e).__name__, str(e)[:160]))
  359|         return False
````

===== 附件 B8：kit05/t1/win35.py（正式工具包 kit05；SHA-256 b400a7d51a23ca9b94b06b5f7efb0d1962d2e2a758c47e3b9778649d13673356；181 行）=====

````python
    1| """NDPNet T1 per-window quantities for the post-read table (research 11, 2026-12-23).  T1 entry r5 only.
    2| 
    3| Governing: supplement SUPP01_NDP_T1_RUNTIME_20261223.md (b26f3df4...) section 3, agreed by the owner at 20:50
    4| (OWNER_FIRST_READ_ANSWERS_20261223.txt, bff8a0cd..., line 4).  Main prior view only (F0-29).  For every window with a
    5| replacement menu, from the same read, the same outer-fold fits and the same choices as the main table:
    6|   N6_projection  the signed inner product <rhat, v_k> of N6's chosen fit in the window's outer fold, taken before the
    7|                  threshold (cl259_core.n6_inner; N6 acts where the layer has a training window, the product is not 0
    8|                  and its absolute value exceeds the fold threshold);
    9|   N6_threshold   that outer fold's N6 threshold tau;
   10|   N6_fit_mm      the residual predicted by N6's chosen fit (the ridge fit of the alpha N6 chose in that outer fold),
   11|                  as its mean per-frame length in mm: cl248_core.gate_score(BASEB[alpha_N6][a][k]);
   12|   S_fit_mm       the same for the fit S chose in that outer fold (alpha of S's choice).
   13| Windows without a replacement menu (L = 0) get None in all four.  A value that is not finite is written as the string
   14| 'inf', '-inf' or 'nan', so the row stays valid JSON.  The S replacement displacement is not recorded (section 3).
   15| 
   16| How the values are caught, without changing a reader byte:
   17|   1. on entry, cl298_core.score_ext is replaced, for this T1 call only, by a pass-through; during each main.scoring
   18|      call it is armed for its first call (the fit of view F0-29, the first pass of scoring's view loop).  The armed
   19|      call runs score_ext with _debug (score_ext's own parameter, documented to change no computation; when fde33 is
   20|      attached it is fde33's dict, else one of ours), and before it returns reads from that dict BASEB, fields, n6,
   21|      c6_out and pos_r, and from the return per_fold and acted.  Every later call passes straight through;
   22|   2. per outer fold: N6's chosen (alpha, kappa, tau) in the dict equals the one in per_fold; the test windows equal
   23|      the dict's; from fields('N6', a, alpha) the signed products; the gate rebuilt from them (has, product != 0,
   24|      |product| > tau) must equal the reader's own N6 acted flags, and the correction rebuilt from them
   25|      (cl259_core.n6_corr with the chosen kappa) must equal the reader's own c6_out on every acted window (this fixes
   26|      the sign); then the four values;
   27|   3. after scoring returns: the kept fit must reproduce, row by row and exactly, every row's C_eval, N6 and S of view
   28|      F0-29 (the rows are in the fit's window order); only then the four values are written into that view's dict.
   29| On any exception or mismatch all four fields are None for every row of that seed (a missing record), the reason goes
   30| to LOG, and nothing is raised: the main table, the flags and the endpoint aggregates go on unchanged.
   31| Scene-level keys are unchanged, so main.private's field check is unchanged.  The values never enter joint.json or
   32| restricted_summary.json: both are built from per-seed and pooled statistics, not from rows.
   33| Entry order (entry35): win35 is entered before flags31 and fde33, so fde33's own first-call wrapper calls this module's
   34| pass-through, which calls the original score_ext with fde33's _debug dict; fde33 copies and clears it after this
   35| module has read it."""
   36| import math
   37| 
   38| import numpy as np
   39| 
   40| VIEW = 'F0-29'
   41| FIELDS = ('N6_projection', 'N6_threshold', 'N6_fit_mm', 'S_fit_mm')
   42| LOG = []
   43| TEST = None          # PC tests only: a dict that receives each seed's kept values
   44| 
   45| 
   46| def _num(x):
   47|     x = float(x)
   48|     if math.isfinite(x):
   49|         return x
   50|     return 'nan' if math.isnan(x) else ('inf' if x > 0 else '-inf')
   51| 
   52| 
   53| def extract(d, res, fold, repl, W, K9):
   54|     """Per window the four values (tuple) or None, from score_ext's _debug dict d and its return res; or raise."""
   55|     fold = np.asarray(fold)
   56|     repl = np.asarray(repl, dtype=bool)
   57|     n = len(fold)
   58|     BASEB, fields, n6, pos_r, c6 = d['BASEB'], d['fields'], d['n6'], d['pos_r'], d['c6_out']
   59|     pf6 = {x['outer_fold']: x['chosen'] for x in res.per_fold['N6|F0']}
   60|     pfs = {x['outer_fold']: x['chosen'] for x in res.per_fold['S|F0']}
   61|     act6 = np.asarray(res.acted['N6|F0'], dtype=bool)
   62|     if not (len(act6) == n == len(pos_r) and set(pf6) == set(pfs) == set(n6) == set(int(f) for f in fold[repl])):
   63|         raise ValueError('folds')
   64|     out = [None] * n
   65|     for a in sorted(pf6):
   66|         ch = n6[a]['ch']
   67|         if any(ch[k] != pf6[a][k] for k in ('alpha', 'p', 'tau')):
   68|             raise ValueError('fold %d: N6 choice' % a)
   69|         te = np.flatnonzero((fold == a) & repl)
   70|         if not np.array_equal(te, n6[a]['te']):
   71|             raise ValueError('fold %d: test windows' % a)
   72|         F = fields('N6', a, ch['alpha'])
   73|         pte = pos_r[te]
   74|         ip = np.asarray(F['ip'], dtype=np.float64)[pte]
   75|         ok = np.asarray(F['has'], dtype=bool)[pte] & (ip != 0)
   76|         sc = np.where(ok, np.abs(ip), np.nan)
   77|         acted = np.isfinite(sc) & (sc > ch['tau'])
   78|         if not np.array_equal(acted, act6[te]):
   79|             raise ValueError('fold %d: N6 acted flags not reproduced' % a)
   80|         c, _, _ = K9.n6_corr(ip, np.asarray(F['V'])[pte], np.asarray(F['mk'])[pte], np.asarray(F['has'])[pte], ch['p'])
   81|         if not np.array_equal(np.where(acted[:, None, None], c, 0.0), c6[te]):
   82|             raise ValueError('fold %d: N6 correction not reproduced' % a)
   83|         g6 = W.gate_score(BASEB[ch['alpha']][a][te])
   84|         gs = W.gate_score(BASEB[pfs[a]['alpha']][a][te])
   85|         tau = _num(ch['tau'])
   86|         for j, k in enumerate(te):
   87|             out[int(k)] = (_num(ip[j]), tau, _num(g6[j]), _num(gs[j]))
   88|     if any((v is None) == bool(repl[k]) for k, v in enumerate(out)):
   89|         raise ValueError('coverage')
   90|     return out
   91| 
   92| 
   93| def check_rows(rows, res, vals):
   94|     """The kept fit is the F0-29 fit whose values the rows hold; or raise."""
   95|     n = len(rows)
   96|     base, n6, s = res.baseline, res.totals['N6|F0'], res.totals['S|F0']
   97|     if not (len(base) == len(n6) == len(s) == len(vals) == n):
   98|         raise ValueError('length')
   99|     for i, row in enumerate(rows):
  100|         v = row[VIEW]
  101|         if not (v['C_eval'] == float(base[i]) and v['N6'] == float(n6[i]) and v['S'] == float(s[i])):
  102|             raise ValueError('row %d: kept fit does not reproduce the row' % i)
  103|         if (vals[i] is None) != (len(row['outside']) == 0):
  104|             raise ValueError('row %d: menu' % i)
  105| 
  106| 
  107| def attach(seed, rows, kept):
  108|     """Write the four fields into every row's F0-29 dict.  Never raises."""
  109|     vals = None
  110|     try:
  111|         if not isinstance(kept, tuple):
  112|             raise kept if isinstance(kept, Exception) else ValueError('fit not kept')
  113|         vals, res = kept
  114|         check_rows(rows, res, vals)
  115|         LOG.append((seed, VIEW, 'written', sum(v is not None for v in vals)))
  116|     except Exception as e:
  117|         vals = None
  118|         LOG.append((seed, VIEW, type(e).__name__, str(e)[:160]))
  119|     try:
  120|         for i, row in enumerate(rows):
  121|             x = vals[i] if vals is not None else None
  122|             row[VIEW].update(zip(FIELDS, x if x is not None else (None,) * len(FIELDS)))
  123|     except Exception as e:
  124|         LOG.append((seed, VIEW, 'write ' + type(e).__name__, str(e)[:160]))
  125|     if TEST is not None:
  126|         TEST[seed] = None if vals is None else list(vals)
  127| 
  128| 
  129| class attached:
  130|     """Install for one T1 call; restores main.scoring and cl298_core.score_ext on exit."""
  131| 
  132|     def __init__(self, main):
  133|         self.main = main
  134| 
  135|     def __enter__(self):
  136|         m = self.main
  137|         kernel = m.r.fit.__globals__['cl298_core']
  138|         W, K9 = kernel.W, kernel.K9
  139|         orig_scoring, orig_score_ext = m.scoring, kernel.score_ext
  140|         self.orig = (orig_scoring, kernel, orig_score_ext)
  141|         state = dict(armed=False, kept=None)
  142| 
  143|         def score_ext(dev, X, Y0, E, acts, *a, **k):
  144|             if not state['armed']:
  145|                 return orig_score_ext(dev, X, Y0, E, acts, *a, **k)
  146|             state['armed'] = False
  147|             d = k.get('_debug')
  148|             own = d is None
  149|             if own:
  150|                 d = {}
  151|                 k['_debug'] = d
  152|             res = orig_score_ext(dev, X, Y0, E, acts, *a, **k)
  153|             try:
  154|                 state['kept'] = (extract(d, res, dev.fold, dev.repl, W, K9), res)
  155|             except Exception as e:
  156|                 state['kept'] = e
  157|             if own:
  158|                 d.clear()
  159|             return res
  160| 
  161|         def scoring(*args, **kw):
  162|             state['armed'], state['kept'] = True, None
  163|             try:
  164|                 out = orig_scoring(*args, **kw)
  165|             finally:
  166|                 state['armed'] = False
  167|             kept, state['kept'] = state['kept'], None
  168|             try:
  169|                 attach(out[0]['seed'], out[0]['scenes'], kept)
  170|             except Exception as e:
  171|                 LOG.append((None, None, 'attach ' + type(e).__name__, str(e)[:160]))
  172|             return out
  173|         kernel.score_ext = score_ext
  174|         m.scoring = scoring
  175|         return self
  176| 
  177|     def __exit__(self, *exc):
  178|         orig_scoring, kernel, orig_score_ext = self.orig
  179|         self.main.scoring = orig_scoring
  180|         kernel.score_ext = orig_score_ext
  181|         return False
````

===== 附件 B9：kit05/t1/accept30.py（正式工具包 kit05；SHA-256 dceb60852eff04090313f82cbc21ce4b03e1e8c0246a77d2e8f2f115f630f65d；93 行）=====

````python
    1| """Independent in-domain check on the ORIGINAL PaperSummary rows and supplement.
    2| No result fetch, fitting, access, output files, or new scientific acceptance rule.
    3| """
    4| import csv,io,math
    5| SEEDS=(20261006,20261007,20261008)
    6| FIELDS=('B','W3','W4','N6_S0','W2','W1','S_S0','B_minus_W3')
    7| def need(v):
    8|     if not v: raise ValueError('NDPNet T1 receipt mismatch')
    9| def number(v):
   10|     return type(v) in (float,int) and math.isfinite(v)
   11| def close(x,y):
   12|     need(number(x) and number(y) and abs(x-y)<=1e-9)
   13| 
   14| def primary(passing,rows,training):
   15|     need(type(passing) is tuple and passing==tuple(s for s in SEEDS if s in passing))
   16|     blocks=[('seed',(s,)) for s in passing]
   17|     if len(passing)>=2: blocks.append(('joint',passing))
   18|     need(type(rows) is tuple and len(rows)==8*len(blocks))
   19|     label='two of three registered seeds pass' if len(passing)==2 else str(len(passing))+' of three registered seeds pass'
   20|     points={}
   21|     for i,(group,members) in enumerate(blocks):
   22|         values={}
   23|         available=all(training[str(s)]=='available' for s in members)
   24|         delta=None
   25|         for row,k in zip(rows[8*i:8*i+8],FIELDS):
   26|             need(len(row)==13 and row[:6]==('NDPNet',label,'F0-29','mm',group,members) and row[7]==k)
   27|             _,point,ci,bad,state,status=row[7:]
   28|             if group=='joint':
   29|                 if delta is None:delta=row[6]
   30|                 need(number(delta) and delta>=0 and row[6]==delta)
   31|             else:need(row[6] is None)
   32|             if k in ('W3','B_minus_W3') and not available:
   33|                 need((point,ci,bad,state,status)==(None,None,None,None,'training unavailable'))
   34|                 continue
   35|             need(number(point) and type(bad) is int and bad>=0)
   36|             if bad:need(ci is None and status=='interval unavailable')
   37|             else:
   38|                 need(status=='available' and type(ci) is tuple and len(ci)==2 and all(map(number,ci)) and ci[0]<=ci[1])
   39|             if group=='joint' and not bad and k in ('W1','W2','W3','W4'):
   40|                 need(state in ('A','B','C','D','E'))
   41|             else:need(state is None)
   42|             values[k]=point
   43|         close(values['N6_S0']-values['B'],values['W4'])
   44|         close(values['S_S0']-values['N6_S0'],values['W2'])
   45|         close(values['S_S0']-values['B'],values['W1'])
   46|         if available:close(values['B']-values['W3'],values['B_minus_W3'])
   47|         if group=='joint':
   48|             for k,v in values.items():close(math.fsum(points[str(s)][k] for s in members)/len(members),v)
   49|         points[str(members[0]) if group=='seed' else 'mean']=values
   50|     return points
   51| 
   52| def supplemental(text,points,header):
   53|     rows=csv.reader(io.StringIO(text),delimiter='\t',strict=True)
   54|     need(len(header)==len(set(header))==33 and tuple(next(rows))==header)
   55|     rows=list(rows)
   56|     need(len(rows)==len(points))
   57|     complete=True
   58|     for row,(key,v) in zip(rows,points.items()):
   59|         need(len(row)==33 and row[:3]==['NDPNet','WOMD',key])
   60|         # Preserve the original precision, order and explicit absences.
   61|         close(float(row[3]),v['W2'])
   62|         for x in row[3:-1]:
   63|             if x:need(math.isfinite(float(x)))
   64|         need(row[-1]=='same_read' or row[-1].startswith('absent:'))
   65|         if row[-1]!='same_read' or '' in row[4:-1]:complete=False
   66|     return 'complete' if complete else 'partial'
   67| 
   68| class Receipt:
   69|     def __init__(self,pin,sink,training,header,take_primary,take_supplement):
   70|         self.pin,self.sink,self.training,self.header=pin,sink,training,header
   71|         self.take_primary,self.take_supplement=take_primary,take_supplement
   72|         self.started=False
   73|         self.accepted=False
   74|         self.side='not_called'
   75|     def first(self,scope,pin,model,passing,rows):
   76|         need(not self.started and (scope,pin,model)==('T1',self.pin,'NDPNet'))
   77|         self.started=True
   78|         need(rows is self.sink.rows and passing==self.sink.table.passing)
   79|         self.points=primary(passing,rows,self.training)
   80|         need(self.take_primary(scope,pin,model,passing,rows) is True)
   81|         self.accepted=True
   82|         return True
   83|     def extra(self,text):
   84|         need(self.accepted and self.side=='not_called')
   85|         self.side='checking'
   86|         try:status=supplemental(text,self.points,self.header)
   87|         except (ValueError,TypeError,StopIteration,csv.Error,OverflowError):
   88|             self.side='invalid'
   89|             return False
   90|         self.side='unconfirmed'
   91|         ack=self.take_supplement(text)
   92|         if ack is True:self.side=status
   93|         return ack is True
````

===== 附件 B10：kit05/t1/t1_judge_r2.py（正式工具包 kit05；SHA-256 14dc5f634e53f464cdd05e38d68cbe7e2ecf16f62f01afe5d9780a0f0d639484；114 行）=====

````python
    1| """Acceptance rule for the NDPNet T1 joint projection, version r2 (research 11, 2026-12-23, ndp_t1/r3).
    2| 
    3| judge(joint) is copied unchanged from ndp_t1/t1_judge.py (supplement SUPP_FIRST_READ_FIELDS section A2, second row):
    4| a failed or incomplete joint projection fails acceptance and is reported on its own line.
    5| 
    6| New in r2 (owner message 2026-12-23, ORDER_OWNER_T1_DRAFTS_20261223.md item 1): flag_counts(out) reports, per seed and
    7| per prior view, how many windows of the restricted private rows (<out>/<seed>/actions.jsonl, written by main.private)
    8| lack the per-window flags that entry r3's flags31 writes (N6_abstain, S_eligible).  A field is missing when its key is
    9| absent or its value is None (flags31 writes None for every row of a view whose flags it could not make); a value that
   10| is present but not a bool is counted apart as bad.  A row that does not parse counts as missing in every view and is
   11| also counted as unreadable.  Only counts are printed: no window id, no value.  The counts never change the result:
   12| the flags are a supplement, and the result line and exit code follow judge() only.
   13| 
   14| It opens the private rows, so it runs on the restricted side, under the account that owns the T1 output.
   15| 
   16| usage: python3 -I -B t1_judge_r2.py <T1 output folder>
   17| Output: JOINT PROJECTION lines, then one FLAGS line per seed and view, last line RESULT: PASS|FAIL; exit 0|1.
   18| """
   19| import json
   20| import sys
   21| from pathlib import Path
   22| 
   23| SEEDS = (20261006, 20261007, 20261008)
   24| VIEWS = ('F0-29', 'F0-36-weight6')
   25| FIELDS = ('N6_abstain', 'S_eligible')
   26| 
   27| 
   28| def judge(joint):
   29|     lines = []
   30|     ext = joint.get('extension') if isinstance(joint, dict) else None
   31|     proj = ext.get('projection') if isinstance(ext, dict) else None
   32|     if not isinstance(proj, dict):
   33|         return False, ['JOINT PROJECTION: missing from joint.json']
   34|     status = proj.get('status')
   35|     if status != 'complete':
   36|         f = proj.get('failure') if isinstance(proj.get('failure'), dict) else {}
   37|         lines.append('JOINT PROJECTION: %s (stage %s, category %s)' % (status, f.get('stage'), f.get('category')))
   38|         return False, lines
   39|     site = proj.get('site') if isinstance(proj.get('site'), dict) else {}
   40|     n = proj.get('n_passing')
   41|     disclosure = proj.get('disclosure')
   42|     ok = isinstance(disclosure, str) and bool(disclosure.strip())
   43|     lines.append('JOINT PROJECTION: complete; passing %s; disclosure text %s' % (n, 'present' if ok else 'EMPTY'))
   44|     if isinstance(n, int) and n >= 2:
   45|         tier = site.get('tier')
   46|         if tier is None:
   47|             lines.append('JOINT PROJECTION: no reading tier (reason %r); reading text not applicable' % site.get('reason'))
   48|         else:
   49|             texts = all(isinstance(site.get(k), str) and site.get(k).strip()
   50|                         for k in ('reading_text', 'sentence_B_clause'))
   51|             lines.append('JOINT PROJECTION: tier present; reading text and sentence-B clause %s'
   52|                          % ('present' if texts else 'MISSING'))
   53|             ok = ok and texts
   54|     return ok, lines
   55| 
   56| 
   57| def flag_counts(out):
   58|     """Returns (counts, lines).  counts[seed] is None when the seed has no private rows file."""
   59|     out = Path(out)
   60|     counts, lines = {}, []
   61|     for seed in SEEDS:
   62|         path = out / str(seed) / 'actions.jsonl'
   63|         if not path.is_file():
   64|             counts[seed] = None
   65|             lines.append('FLAGS %d: no private rows file' % seed)
   66|             continue
   67|         rows = unreadable = 0
   68|         c = {v: {f: dict(missing=0, bad=0) for f in FIELDS} for v in VIEWS}
   69|         with open(path, 'rb') as fh:
   70|             for raw in fh:
   71|                 if not raw.strip():
   72|                     continue
   73|                 rows += 1
   74|                 try:
   75|                     r = json.loads(raw)
   76|                 except ValueError:
   77|                     unreadable += 1
   78|                     r = None
   79|                 for v in VIEWS:
   80|                     d = r.get(v) if isinstance(r, dict) else None
   81|                     for f in FIELDS:
   82|                         x = d.get(f) if isinstance(d, dict) else None
   83|                         if x is None:
   84|                             c[v][f]['missing'] += 1
   85|                         elif type(x) is not bool:
   86|                             c[v][f]['bad'] += 1
   87|         counts[seed] = dict(rows=rows, unreadable=unreadable, views=c)
   88|         for v in VIEWS:
   89|             m6, ms = c[v]['N6_abstain']['missing'], c[v]['S_eligible']['missing']
   90|             lines.append('FLAGS %d %s: rows %d; N6_abstain missing %d, bad %d; S_eligible missing %d, bad %d%s'
   91|                          % (seed, v, rows, m6, c[v]['N6_abstain']['bad'], ms, c[v]['S_eligible']['bad'],
   92|                             '; all missing' if rows > 0 and m6 == ms == rows else ''))
   93|         if unreadable:
   94|             lines.append('FLAGS %d: unreadable rows %d' % (seed, unreadable))
   95|     return counts, lines
   96| 
   97| 
   98| def main(out):
   99|     out = Path(out)
  100|     jp = out / 'joint.json'
  101|     if jp.is_file():
  102|         ok, lines = judge(json.loads(jp.read_bytes()))
  103|     else:
  104|         ok, lines = False, ['JOINT PROJECTION: joint.json missing']
  105|     for line in lines:
  106|         print(line)
  107|     for line in flag_counts(out)[1]:
  108|         print(line)
  109|     print('RESULT:', 'PASS' if ok else 'FAIL', '(joint projection; flags reported, not judged)')
  110|     return 0 if ok else 1
  111| 
  112| 
  113| if __name__ == '__main__':
  114|     sys.exit(main(sys.argv[1]))
````

===== 附件 B11：kit05/t1/t1_prog36.py（正式工具包 kit05；SHA-256 2b5e553a99077ea0d06ee38bd4ad30a385eb9942e932782a3a8aa6aaf737c1f1；193 行）=====

````python
    1| """NDPNet T1 progress lines, per-seed memory peaks and the policy step timing (research 11, 2026-12-23).  Original side
    2| only (241 kit, not pinned by the entry); supplement SUPP01_NDP_T1_RUNTIME_20261223.md (b26f3df4...) section 2 item 3.
    3| 
    4| Progress(main, policies, kernel, log, ...) installs, for one T1 call, pass-through wrappers that call the original
    5| function first or last and only add a log line (stage name, counters, seconds, resident memory; never a value of a
    6| window, a label, a score or a path):
    7|   main.scoring    'seed start' (resets the process's peak resident size, /proc/self/clear_refs 5) and 'seed scored';
    8|   main.private    'seed private' and 'seed written' (with VmHWM: the seed's own peak since 'seed start');
    9|   main.joint      'joint start' and 'joint end';
   10|   kernel.score_ext  'fit start' / 'fit end' with the call's number inside the seed (1, 2: the two views of the main
   11|                   table; 3: the policy adapter's geometry fit);
   12|   kernel.rss_check  'fit stage' with the reader's own stage tag (after_tables, after_C_CG, pass2, after_S, N_N6_a3,
   13|                   end, ...), after the original check has run;
   14|   policies.run    'policies start' and 'policies end'; afterwards torch.set_num_threads(1) again, the setting the
   15|                   main-table fits of the next seed ran under before (the policy core sets 8 threads in every fit);
   16|   policies.core.nested  'policy start' / 'policy end' (policy name, number of fits);
   17|   policies.core.train   'policy fit' (policy, steps trained, seconds), one line per fit.
   18| Timing (rehearsal only, timing_steps > 0, first seed only): before that seed's policy training, with the same tables the
   19| policy adapter builds, one fit per learned policy (outer fold 0, inner fold 1, the registered derived seed) trained for 1
   20| step and for timing_steps steps with core.Config(budgets=(steps,)) and the core's default thread count; the line
   21| 'timing' gives seconds and (t_steps - t_1) / (steps - 1) per policy.  Its fits are thrown away; each fit draws its own
   22| generator streams (core.make_net forks the torch generator), so the policy training that follows is unchanged.
   23| Every wrapper's own failure is caught and logged; the original call's exception passes unchanged.  uninstall() restores
   24| every original.
   25| t1_prog36 supersedes t1_prog35 (099a2e22..., run once, in the PC walk r10q): the timing first trains one discarded 1-step
   26| fit (in r10q the first measured fit, 1 step of G_direct, took 2.5 s of first-call set-up, which made its per-step figure
   27| negative).  No other change."""
   28| import os
   29| import time
   30| 
   31| STAGES = []
   32| 
   33| 
   34| def _status():
   35|     out = {}
   36|     try:
   37|         with open('/proc/self/status') as f:
   38|             for line in f:
   39|                 k = line.split(':')[0]
   40|                 if k in ('VmHWM', 'VmRSS'):
   41|                     out[k] = int(line.split()[1]) * 1024
   42|     except OSError:
   43|         pass
   44|     return out
   45| 
   46| 
   47| def _reset_peak():
   48|     try:
   49|         with open('/proc/self/clear_refs', 'w') as f:
   50|             f.write('5')
   51|         return True
   52|     except OSError:
   53|         return False
   54| 
   55| 
   56| class Progress:
   57|     def __init__(self, main, policies, kernel, log, *, timing_steps=0):
   58|         self.main, self.policies, self.kernel, self.log = main, policies, kernel, log
   59|         self.timing_steps = int(timing_steps)
   60|         self.seed = None
   61|         self.fit = 0
   62|         self.timed = None
   63|         self.peaks = {}
   64|         self.orig = None
   65| 
   66|     def line(self, stage, **kw):
   67|         try:
   68|             kw.update(_status())
   69|             kw.setdefault('seed', self.seed)
   70|             self.log(stage, **kw)
   71|         except Exception:
   72|             pass
   73| 
   74|     def install(self):
   75|         m, pol, k = self.main, self.policies, self.kernel
   76|         core = pol.core
   77|         o = dict(scoring=m.scoring, private=m.private, joint=m.joint, score_ext=k.score_ext, rss_check=k.rss_check,
   78|                  run=pol.run, nested=core.nested, train=core.train)
   79|         self.orig = o
   80|         me = self
   81| 
   82|         def scoring(*a, **kw):
   83|             me.seed, me.fit = (a[1] if len(a) > 1 else None), 0
   84|             me.line('seed start', peak_reset=_reset_peak())
   85|             t0 = time.monotonic()
   86|             out = o['scoring'](*a, **kw)
   87|             me.line('seed scored', seconds=round(time.monotonic() - t0, 1))
   88|             return out
   89| 
   90|         def private(out, p, parts):
   91|             me.line('seed private')
   92|             r = o['private'](out, p, parts)
   93|             st = _status()
   94|             me.peaks[str(me.seed)] = st.get('VmHWM')
   95|             me.line('seed written')
   96|             return r
   97| 
   98|         def joint(*a, **kw):
   99|             me.seed = None
  100|             me.line('joint start')
  101|             r = o['joint'](*a, **kw)
  102|             me.line('joint end')
  103|             return r
  104| 
  105|         def score_ext(*a, **kw):
  106|             me.fit += 1
  107|             n = me.fit
  108|             me.line('fit start', fit=n)
  109|             t0 = time.monotonic()
  110|             r = o['score_ext'](*a, **kw)
  111|             me.line('fit end', fit=n, seconds=round(time.monotonic() - t0, 1))
  112|             return r
  113| 
  114|         def rss_check(tag, chk):
  115|             r = o['rss_check'](tag, chk)
  116|             me.line('fit stage', fit=me.fit, tag=str(tag))
  117|             return r
  118| 
  119|         def run(scenes, actions, targets, speeds, design, fit, history, *, seed, geometry_result=None):
  120|             if me.timing_steps > 0 and me.timed is None:
  121|                 me.timed = {}
  122|                 try:
  123|                     me.timing(scenes, targets, speeds, history, seed)
  124|                 except Exception as e:
  125|                     me.timed['error'] = type(e).__name__ + ': ' + str(e)[:160]
  126|                 me.line('timing', **{'timing': me.timed})
  127|             me.line('policies start')
  128|             t0 = time.monotonic()
  129|             try:
  130|                 return o['run'](scenes, actions, targets, speeds, design, fit, history, seed=seed,
  131|                                 geometry_result=geometry_result)
  132|             finally:
  133|                 me.line('policies end', seconds=round(time.monotonic() - t0, 1))
  134|                 try:
  135|                     import torch
  136|                     torch.set_num_threads(1)
  137|                 except Exception as e:
  138|                     me.line('threads reset failed', error=type(e).__name__)
  139| 
  140|         def nested(dev, lab, s, policy, cfg, log, variant='own'):
  141|             me.line('policy start', policy=policy, threads=cfg.threads, budgets=list(cfg.budgets))
  142|             t0 = time.monotonic()
  143|             r = o['nested'](dev, lab, s, policy, cfg, log, variant)
  144|             me.line('policy end', policy=policy, fits=len(log), seconds=round(time.monotonic() - t0, 1))
  145|             return r
  146| 
  147|         def train(dev, lab, s, policy, train_days, seed, cfg, max_step, log, variant='own'):
  148|             t0 = time.monotonic()
  149|             r = o['train'](dev, lab, s, policy, train_days, seed, cfg, max_step, log, variant)
  150|             me.line('policy fit', policy=policy, steps=int(max_step), seconds=round(time.monotonic() - t0, 2))
  151|             return r
  152| 
  153|         m.scoring, m.private, m.joint = scoring, private, joint
  154|         k.score_ext, k.rss_check = score_ext, rss_check
  155|         pol.run, core.nested, core.train = run, nested, train
  156|         return self
  157| 
  158|     def timing(self, scenes, targets, speeds, history, seed):
  159|         import numpy as np
  160|         import torch
  161|         pol = self.policies
  162|         core = pol.core
  163|         train = self.orig['train']
  164|         d, lab, _, _ = pol.tables(scenes, history, seed)
  165|         d.v0 = np.asarray(speeds)
  166|         si = core.SYSTEMS.index(seed)
  167|         days = set(range(len(d.day_names))) - d.fold_days(0)
  168|         fit_days = days - d.fold_days(1)
  169|         sd = core.derived_seed(core.SYSTEMS[si], 0, 1)
  170|         steps = self.timing_steps
  171|         train(d, lab, si, core.LEARNED[0], fit_days, sd, core.Config(budgets=(1,)), 1, [])   # discarded warm-up
  172|         for policy in core.LEARNED:
  173|             got = {}
  174|             for n in (1, steps):
  175|                 cfg = core.Config(budgets=(n,))
  176|                 t0 = time.perf_counter()
  177|                 train(d, lab, si, policy, fit_days, sd, cfg, n, [])
  178|                 got[n] = time.perf_counter() - t0
  179|                 got['threads'] = cfg.threads
  180|                 got['torch_threads'] = torch.get_num_threads()
  181|             self.timed[policy] = dict(seconds_1=round(got[1], 3), seconds_n=round(got[steps], 3), steps=steps,
  182|                                       per_step=round((got[steps] - got[1]) / (steps - 1), 5),
  183|                                       threads=got['threads'], torch_threads=got['torch_threads'])
  184| 
  185|     def uninstall(self):
  186|         if not self.orig:
  187|             return
  188|         o = self.orig
  189|         m, pol, k = self.main, self.policies, self.kernel
  190|         m.scoring, m.private, m.joint = o['scoring'], o['private'], o['joint']
  191|         k.score_ext, k.rss_check = o['score_ext'], o['rss_check']
  192|         pol.run, pol.core.nested, pol.core.train = o['run'], o['nested'], o['train']
  193|         self.orig = None
````

===== 附件 B12：kit05/t1/bind_pc.py（正式工具包 kit05；SHA-256 656282b4a54898755ad4ae7669e6a9fb31a3d1be3ce5f31c4158809db735e834；142 行）=====

````python
    1| """PC-only reader linkage. No launch, approvals, data readers or environment inference.
    2| 
    3| Research 11 successor (2026-12-22) of cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp_t1_pc/bind_pc.py
    4| (0d7dcbbf...).  Owner 12-22: the T1 entry must carry the p01 identity, and T1 swaps to the same speed-up reader as
    5| the S5 p01 positive control.  Changed, and only these: CODE (the p01 package, the bytes deployed on 241), READER
    6| (a7f7d951..., 65 entries), package size 102, MATCH (p01 attempt, p01 grant digest as context, p01 package), RECEIVER
    7| and its path (l241/receipt_p01.py), and the expected delta against the first T1 tree in index().  Every check of
    8| fields() and compare() is otherwise the original.
    9| 
   10| Version r2 (ndp_t1/r2): the T1 entry hashes the reader as compact JSON plus a newline (entry30.version,
   11| training30.bind).  The p01 package's code.json holds the same 65 names and digests but was written without the final
   12| newline (file a7f7d951..., compact form bda06337...).  So READER is now the compact identity bda06337..., as in the
   13| other three T1 modules, and fields() checks the package's code.json bytes against CODE_JSON and then requires its
   14| compact form to give READER.  This is the only check added; v1 (ndp_t1/bind_pc.py) is superseded.
   15| """
   16| import ast
   17| import hashlib
   18| import json
   19| import re
   20| from pathlib import Path
   21| 
   22| HERE = Path(__file__).resolve().parent
   23| T5 = HERE.parents[2]
   24| PC = T5 / 'cl1330_keyan10/ndp'
   25| PORT = T5 / 'cl1329_keyan11/ndp_s5_port'
   26| CODE = PORT / 'nl04/code'
   27| RECEIPT = PORT / 'l241/receipt_p01.py'
   28| ENTRY = 'cl436_womd_reader_implementation/k31_cl1027/cl1257_main/'
   29| DEV35 = 'cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/'
   30| OLD = T5 / 'cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp'
   31| SEEDS = ('20261006','20261007','20261008')
   32| FIXED = '8750f7071b1dbddc299d616dc475901a30ff98cfe430d8df93f3596652b6a76b'
   33| SOURCE = '3434af1b7fb0572edf21a7d8cb5d95fbe7ad44f2c9559b52953ee400e2325e36'
   34| READER = 'bda06337ac494eb15a91ac16c0151ddd5f5974cc058bdc8e159d6d2bc6ef1dd2'
   35| CODE_JSON = 'a7f7d9516b62c278edbd3c3bbadf3d8f9e245c10b950d9508fb8e43a234715f1'
   36| ORIGINAL = '23210de000a5dabf954384ebd25c8a03ce56a7ff052ec3a75f26770792c111c0'
   37| RECEIVER = '943b62d99f20db8627422a132595fd0c9908701560bb26cded5ced88278cb2fa'
   38| MATCH = dict(attempt='E9-S5-125705-p01',
   39|              context='8e4d6043b68000b2d742c8055b9a6189373711e3fe3fd0a5a4c1b6239075a9ac',
   40|              package='4ec1182aa3009f6aee162391c804f0f5c7c59d11e0f0212b30ba04160c21a952')
   41| CHANGED = sorted(['cl436_womd_reader_implementation/k31_cl1027/cl1084_g/candidate/reader_r2.py',
   42|                   ENTRY+'adapter_r3.py', ENTRY+'main.py', DEV35+'cl298/cl240_core.py', DEV35+'womdr/draws.py',
   43|                   DEV35+'womdr/projection_bindings.py'])
   44| ADDED = {ENTRY+'fixed_history_pc.py', DEV35+'cl298/menu28.c', DEV35+'cl298/menu28.so'}
   45| PC_ONLY = {'DELEGATED_S5_PC.txt':'14540580eb3085a9bfb8441d63a6933a43ea12aff002374b24849fb134f875da',
   46|            'DELEGATED_S5_BINDING.txt':'2ea9d07972ea69f6fc727c489a6b3b3ce2bc63f7bf51df392cfbfdd6ba2320c6'}
   47| EXTERNAL = ('source','clearance','positive_control','fixed_decision_sha256',
   48|             'numeric_inventory_sha256','inventory_review_sha256')
   49| 
   50| def need(v, why):
   51|     if not v: raise ValueError(why)
   52| 
   53| def digest(raw):
   54|     return hashlib.sha256(raw).hexdigest()
   55| 
   56| def check(path, pin):
   57|     raw = path.read_bytes()
   58|     need(digest(raw)==pin, path.name)
   59|     return raw
   60| 
   61| def fields():
   62|     # Only existing PC code, receipt identities and support references. Never dereference a data path.
   63|     files=json.loads(check(CODE/'FILES.json',MATCH['package']))
   64|     code=json.loads(check(CODE/'code.json',CODE_JSON))
   65|     need(digest(json.dumps(code,sort_keys=True,separators=(',',':')).encode()+b'\n')==READER,'reader identity')
   66|     src=json.loads(check(CODE/'s5_source_pins.json',SOURCE))
   67|     fixed=json.loads(check(PC.parent/'records/fixed_output_scope.json',FIXED))
   68|     need(src['model']==fixed['model']=='NDPNet' and src['scope']==fixed['source_scope']=='E9','scope')
   69|     need(fixed['T1'] is fixed['V'] is fixed['authorization'] is False,'history only')
   70|     need(set(src['training_status'].values())=={'pending_control'},'control provenance')
   71|     need(len(code)==65 and len(files)==102,'size')
   72|     for name,h in code.items():
   73|         need(files['tree/'+name]==h,'reader membership')
   74|         check(CODE/'tree'/name,h)
   75|     entry=CODE/'tree'/ENTRY
   76|     assignments={n.targets[0].id:ast.literal_eval(n.value) for n in ast.parse((entry/'parent30.py').read_bytes()).body
   77|                  if isinstance(n,ast.Assign) and n.targets[0].id in ('INPUTS','REF_SHA')}
   78|     refs=json.loads(check(entry/'ledger_refs.json',assignments['REF_SHA']))
   79|     need(refs==src['ledgers'] and set(refs)==set(SEEDS),'three readbacks')
   80|     need(src['support']==assignments['INPUTS'] and all(src['support'][k]==v for k,v in fixed['matched_support'].items()),'support')
   81|     need(files['tree/'+ENTRY+'train_refs.json']==src['support']['train_sha'],'training reference only')
   82|     env={}
   83|     for row in fixed['history']:
   84|         s=row['seed']
   85|         ref=refs[s]
   86|         need(row['ledger']==ref and len(ref)==7 and 'calibration' not in ref,'source')
   87|         need(row['producer_build']==row['effective_precision']=='unknown','unknown history')
   88|         need(row['producer_record_verified'] is row['paired_environment_resolved'] is False,'history facts')
   89|         env[s]={k:row[k] for k in ('original_sha256','generation_receipt_sha256','adapter_sha256',
   90|                                  'producer_record_verified','paired_environment_resolved')}
   91|         env[s].update(build='unknown',precision='unknown',checkpoint=ref['checkpoint'],payload=ref['payload'])
   92|     need(tuple(env)==SEEDS,'order')
   93|     return dict(src['support'],model='NDPNet',scope='T1',fixed_output=FIXED,code=code,ledgers=refs),env
   94| 
   95| def compare(expected,env,cfg,evidence,projection,reviewed):
   96|     """Pure comparison for the original custodian. reviewed is supplied from outside,
   97|     never inferred from receipt_p01.project. Does not certify, sign, reserve or call T1."""
   98|     need(all(cfg[k]==v for k,v in expected.items()),'reader/source drift')
   99|     need(set(cfg['training_status'])==set(SEEDS) and
  100|          set(cfg['training_status'].values())<={'available','pending_absent','pending_invalid'},'T1 training')
  101|     need(all(projection[k]==v for k,v in MATCH.items()),'wrong control')
  102|     need(projection['release'] is projection['certified'] is projection['zero_proven'] is False,'raw projection')
  103|     need(len(projection['rows'])==107 and len(projection['events'])==24,'scope')
  104|     for k in ('closed','restricted'):
  105|         need(re.fullmatch('[0-9a-f]{64}',projection[k]) and reviewed[k]==projection[k],'wrong S5 receipt')
  106|     for k in EXTERNAL:
  107|         need(re.fullmatch('[0-9a-f]{64}',cfg[k]) and reviewed[k]==cfg[k],'external field '+k)
  108|     need(evidence['k6_receipt']==cfg['positive_control'] and evidence['method']=='S5','independent acceptance')
  109|     need(evidence['reader']==cfg['code'] and evidence['ledger_refs']==cfg['ledgers'],'identity')
  110|     need(evidence['fixed_output']==FIXED and digest(evidence['fixed_output_bytes'])==FIXED,'fixed archive')
  111|     need(set(evidence['environment'])==set(env),'history scope')
  112|     for s,record in env.items():
  113|         supplied=evidence['environment'][s]
  114|         for k,v in record.items():
  115|             need(type(supplied[k]) is type(v) and supplied[k]==v,'altered history')
  116|     # This checks only the link. parent30.bind and main.execute retain ALL original checks.
  117| 
  118| def index():
  119|     expected,env=fields()
  120|     for name,h in PC_ONLY.items(): check(PC/name,h)
  121|     check(RECEIPT,RECEIVER)
  122|     old=json.loads(check(OLD/'code.json',ORIGINAL))
  123|     code=expected['code']
  124|     changed=sorted(k for k in old if code[k]!=old[k])
  125|     need(changed==CHANGED and set(code)-set(old)==ADDED,'delta')
  126|     def functions(raw):
  127|         return {n.name:ast.dump(n) for n in ast.parse(raw).body if isinstance(n,ast.FunctionDef)}
  128|     m=ENTRY+'main.py'
  129|     a=functions(check(OLD/'tree'/m,old[m]))
  130|     b=functions(check(CODE/'tree'/m,code[m]))
  131|     need(set(a)==set(b) and {k for k in a if a[k]!=b[k]}=={'bind','code'},'main delta')
  132|     need({'scoring','joint','execute'}<=set(a),'reader')
  133|     return dict(authority=False,review_only=True,branch='fixed outputs within seed, ledger and window only',
  134|                 code_path=CODE.relative_to(T5).as_posix()+'/tree',reader_manifest=READER,baseline=ORIGINAL,
  135|                 identical=len(old)-len(changed),changed=changed,added=sorted(ADDED),source_pins=SOURCE,
  136|                 ledgers=digest((CODE/'tree'/ENTRY/'ledger_refs.json').read_bytes()),
  137|                 support=expected['order_sha'],fixed_output=FIXED,history=env,preparation=PC_ONLY,
  138|                 control_identity=MATCH,control_receiver=RECEIVER,required_external_fields=list(EXTERNAL),
  139|                 training_status=None,training_profile=None,scientific_acceptance=None,
  140|                 restrictions=['producer build and effective precision unknown','06 adapter differs from 07/08',
  141|                               'ten-window replay agrees internally; historical Top-1 differences 3/7 retained',
  142|                               'no cross-environment pair, noise, V, E8 or training inference'])
````

===== 附件 B13：kit05/t1/env_link_pc.py（正式工具包 kit05；SHA-256 e281b54a525a8661be2e8cc873efb107e27e4ec65f0be8f3736cfc14ac0e8b04；102 行）=====

````python
    1| """NDPNet PC pre-read check. No data path, issuer, reservation or signature.
    2| 
    3| The custodian supplies the *independently checked* source map and current
    4| reader record. The official review must bind the completed inventory hash.
    5| The PC source map cannot substitute for this inventory. No config identity
    6| is embedded in the inventory, so the dependency graph is acyclic.
    7| """
    8| from hashlib import sha256
    9| import json
   10| import re
   11| 
   12| SOURCE = '72a19d104199d4acf80bda8c727ce51a40a96c73906b92a615231c8d15c144ef'
   13| FIXED = '8750f7071b1dbddc299d616dc475901a30ff98cfe430d8df93f3596652b6a76b'
   14| READER = 'bda06337ac494eb15a91ac16c0151ddd5f5974cc058bdc8e159d6d2bc6ef1dd2'
   15| SEEDS = ('20261006', '20261007', '20261008')
   16| 
   17| 
   18| def require(value, field):
   19|     if not value:
   20|         raise ValueError(field)
   21| 
   22| 
   23| def digest(b):
   24|     return sha256(b).hexdigest()
   25| 
   26| 
   27| def pack(obj):
   28|     return (json.dumps(obj, sort_keys=True, ensure_ascii=False,
   29|                        allow_nan=False, separators=(',', ':')) + '\n').encode()
   30| 
   31| 
   32| def token(s):
   33|     require(type(s) is str and re.fullmatch('[0-9a-f]{64}', s), 'digest')
   34|     return s
   35| 
   36| 
   37| def fields(source):
   38|     require(type(source) is bytes and digest(source) == SOURCE, 'PC sources')
   39|     data = json.loads(source)
   40|     require(data['signoff'] is None and data['runtime_verified'] is False and
   41|             data['authorization'] is False, 'source role')
   42|     require(tuple(data['per_seed']) == SEEDS, 'source set')
   43|     require(len(data['primary']) == 8 and len(data['supplement']) == 33, 'columns')
   44|     return data
   45| 
   46| 
   47| def prepare(source, reader_bytes, reader_record):
   48|     """Assemble the evidence to review. Inputs contain administrative fields only."""
   49|     data = fields(source)
   50|     require(digest(reader_bytes) == READER and len(json.loads(reader_bytes)) == 65, 'reader')
   51|     names = {'host', 'versions', 'precision', 'layout', 'record_sha256', 'record_lines'}
   52|     require(set(reader_record) == names and reader_record['host'] == '241', 'reader site')
   53|     token(reader_record['record_sha256'])
   54|     for name in names:
   55|         v = reader_record[name]
   56|         require(type(v) is str and v.strip().lower() not in
   57|                 ('', 'unknown', 'pending', 'unproven'), name)
   58|     return pack(dict(model='NDPNet', source_map_sha256=SOURCE, fixed_output=FIXED,
   59|                      reader_manifest=READER, reader_record=reader_record,
   60|                      columns={k:data[k] for k in ('primary','supplement')},
   61|                      per_seed=data['per_seed'], contrasts=data['contrasts'],
   62|                      profile_12b=data['profile_12b'], training_origin='118',
   63|                      evaluation_origin='243', fixed_only=True, noise=False))
   64| 
   65| 
   66| def compare(cfg, evidence, inventory_bytes, reviewed):
   67|     """Compare the preselected branch only. Authenticating the evidence is external.
   68| 
   69|     reviewed is the verified in-memory handoff, with source_map_bytes,
   70|     reader_manifest_bytes, reader_record, environment and three digest inputs.
   71|     This function neither returns nor sets a scientific acceptance flag.
   72|     """
   73|     need_keys = ('fixed_decision_sha256','numeric_inventory_sha256','inventory_review_sha256')
   74|     require(cfg['model'] == 'NDPNet' and cfg['scope'] == 'T1', 'scope')
   75|     require(cfg['fixed_output'] == evidence['fixed_output'] == FIXED, 'branch')
   76|     require(digest(evidence['fixed_output_bytes']) == FIXED, 'source')
   77|     require(reviewed['source_map_sha256'] == SOURCE, 'source map')
   78|     expected = prepare(reviewed['source_map_bytes'], reviewed['reader_manifest_bytes'],
   79|                        reviewed['reader_record'])
   80|     require(expected == inventory_bytes and digest(expected) == cfg['numeric_inventory_sha256'],
   81|             'inventory binding')
   82|     require(cfg['code'] == evidence['reader'] == json.loads(reviewed['reader_manifest_bytes']), 'reader mismatch')
   83|     for k in need_keys:
   84|         require(token(cfg[k]) == reviewed[k] == evidence['fixed_review'][k], k)
   85|     for k in ('same_seed_ledger_window_only', 'noise', 'cross_environment_pair'):
   86|         require(evidence['fixed_review'][k] is (k == 'same_seed_ledger_window_only'), k)
   87|     require(evidence['fixed_review']['source_scope'] == FIXED, 'source scope')
   88|     require(pack(evidence['environment']) == pack(reviewed['environment']), 'reviewed environment')
   89|     require(set(evidence['environment']) == set(cfg['ledgers']) == set(SEEDS), 'seeds')
   90|     source = json.loads(expected)
   91|     for h in json.loads(evidence['fixed_output_bytes'])['history']:
   92|         s = h['seed']
   93|         ref = source['per_seed'][s]
   94|         env = evidence['environment'][s]
   95|         require(cfg['ledgers'][s] == h['ledger'], 'ledger')
   96|         require(all(env[k] == v and type(env[k]) is type(v) for k,v in ref['fixed'].items()), 'history')
   97|         require(env['gpu'] == ref['producer']['gpu'] and env['host'] == ref['producer']['producer']
   98|                 and env['layout'] == ref['layout'], 'placement')
   99|         require(env['build'] == env['precision'] == 'unknown' and
  100|                 env['producer_record_verified'] is env['paired_environment_resolved'] is False,
  101|                 'unknown producer')
  102|     return digest(inventory_bytes)
````

===== 附件 B14：kit05/t1/training30.py（正式工具包 kit05；SHA-256 c8bd921fec4c374d0ce12a3019c1da5c66935c882c5774a6e092f784c522c166；188 行）=====

````python
    1| """In-memory NDPNet T1 training adapter for the frozen K31 parent.
    2| 
    3| No credentials, file access, dispatch or scoring. The original registrar verifies
    4| the admission independently, including the formal inventory -> source map link.
    5| Supply the three methods on the original runtime. Supply only immutable bytes
    6| from the original authenticated 241 receiver via load_once, after release.
    7| """
    8| import hashlib
    9| import io
   10| import json
   11| import re
   12| import zipfile
   13| 
   14| import numpy as np
   15| 
   16| SEEDS = (20261006, 20261007, 20261008)
   17| KEYS = tuple(map(str, SEEDS))
   18| TRAIN = "6bded4adb96276c17adfe82783b4007253efda4cb0ecec0df2b25c3ce51ed706"
   19| MATCH = "265e7ea7f9b6b16b7f2f27366dadbfc281419300707457eb0ee1ef5a2da0537e"
   20| SOURCE_MAP = "72a19d104199d4acf80bda8c727ce51a40a96c73906b92a615231c8d15c144ef"
   21| READER = "bda06337ac494eb15a91ac16c0151ddd5f5974cc058bdc8e159d6d2bc6ef1dd2"
   22| SIGN = "fde20764bbc627d63b91b5f3103d26d6399508d6ae219927220ad1e90f174b6a"
   23| ROOT = "<HOME>/womd_recv_v1/ctrain/"
   24| FRAME = "heading frame at raw frame 20: +x forward, +y left; frames raw 21..50; metres"
   25| RULE = "quantile linear; searchsorted side right; median; v0 >= 0.5; fewer than 5 stops"
   26| 
   27| 
   28| def need(ok):
   29|     if not ok:
   30|         raise ValueError("NDPNet training binding rejected")
   31| 
   32| 
   33| def sha(raw):
   34|     need(type(raw) is bytes)
   35|     return hashlib.sha256(raw).hexdigest()
   36| 
   37| 
   38| def token(h):
   39|     need(type(h) is str and re.fullmatch("[0-9a-f]{64}", h) and int(h, 16))
   40|     return h
   41| 
   42| 
   43| def _unique(items):
   44|     obj = dict(items)
   45|     need(len(obj) == len(items))
   46|     return obj
   47| 
   48| 
   49| def _names(s):
   50|     return (f"C_TRAIN_ndpnet_{s}_META.json", f"C_TRAIN_ndpnet_{s}.npz",
   51|             f"RECORDS_ndpnet_{s}.npz")
   52| 
   53| 
   54| def catalog(train_refs, source_match):
   55|     """PC-safe identity reconciliation. Neither source is an authorization."""
   56|     need(sha(train_refs) == TRAIN and sha(source_match) == MATCH)
   57|     refs = json.loads(train_refs, object_pairs_hook=_unique)
   58|     match = json.loads(source_match, object_pairs_hook=_unique)
   59|     need(refs["signed"] == SIGN and refs["root"] == match["calibration_root"] == ROOT)
   60|     need(refs["marker"] == match["landed_marker_sha"])
   61|     need(match["model"] == "NDPNet" and set(match["by_seed"]) == set(KEYS))
   62|     files = {}
   63|     for s in KEYS:
   64|         row = match["by_seed"][s]
   65|         need(row["historical_241"]["checkpoint"] == row["producer243"]["checkpoint_sha256"])
   66|         need(set(row["calibration_files"]) == set(_names(s)))
   67|         for name, item in row["calibration_files"].items():
   68|             need(item["sha256"] == refs["files"][name] and item["bytes"] > 0)
   69|             files[name] = token(item["sha256"])
   70|     need(len(files) == 9)
   71|     return match["by_seed"], files, token(refs["marker"])
   72| 
   73| 
   74| def _profile(row):
   75|     if row == {"status": "pending"}:
   76|         return dict(row)
   77|     need(set(row) == {"status", "origin_verified", "summary_only", "reference"})
   78|     need(row["status"] == "accepted_aggregate")
   79|     need(row["origin_verified"] is True and row["summary_only"] is True)
   80|     token(row["reference"])
   81|     return dict(row)
   82| 
   83| 
   84| def _join(cfg, pin, admission, rows, files, marker):
   85|     need(admission["binding"] == token(pin))
   86|     need(admission["source_map_sha256"] == SOURCE_MAP)
   87|     need(token(cfg["numeric_inventory_sha256"]) != SOURCE_MAP)
   88|     need(admission["marker_sha256"] == marker and admission["files"] == files)
   89|     need(set(admission["profiles"]) == set(cfg["ledgers"]) == set(KEYS))
   90|     need(cfg["training_status"] == {s: "available" for s in KEYS})
   91|     profiles = {}
   92|     for s in KEYS:
   93|         need(cfg["ledgers"][s] == rows[s]["historical_241"])
   94|         profiles[s] = _profile(admission["profiles"][s])
   95|     return profiles
   96| 
   97| 
   98| def bind(cfg, pin, *, train_refs, source_match, admission, load_once):
   99|     """No table fetch here. Both approvals and the one-use boundary stay external."""
  100|     need(cfg["scope"] == "T1" and cfg["model"] == "NDPNet" and cfg["review_only"] is False)
  101|     need(sha(json.dumps(cfg, sort_keys=True, ensure_ascii=False, allow_nan=False).encode()) == token(pin))
  102|     code = json.dumps(cfg["code"], sort_keys=True, separators=(",", ":")).encode() + b"\n"
  103|     need(sha(code) == READER and cfg["train_sha"] == TRAIN and callable(load_once))
  104|     rows, files, marker = catalog(train_refs, source_match)
  105|     profiles = _join(cfg, pin, admission, rows, files, marker)
  106|     return _Training(pin, rows, profiles, load_once)
  107| 
  108| 
  109| def _decode(seed, row, fetch):
  110|     meta_name, table_name, record_name = _names(seed)
  111|     expected = row["calibration_files"]
  112|     ck = row["historical_241"]["checkpoint"]
  113| 
  114|     def take(name):
  115|         raw = fetch(name)
  116|         need(sha(raw) == expected[name]["sha256"] and len(raw) == expected[name]["bytes"])
  117|         return raw
  118| 
  119|     meta = json.loads(take(meta_name), object_pairs_hook=_unique)
  120|     need(meta["model"] == "ndpnet" and type(meta["seed"]) is int and meta["seed"] == seed)
  121|     need(meta["weight_sha256"] == ck and meta["table_sha256"] == expected[table_name]["sha256"])
  122|     need(meta["records_sha256"] == expected[record_name]["sha256"])
  123|     need(meta["frame"] == FRAME and meta["rule"] == RULE)
  124|     hist = row["counts_evidence_only"]
  125|     for k, n in (("roots", 100), ("records", hist["selected"]),
  126|                  ("selected", hist["selected"]), ("used", hist["used"])):
  127|         need(type(meta[k]) is int and meta[k] == n)
  128|     support = meta["per_stratum"]
  129|     need(type(support) is list and len(support) == 10)
  130|     need(all(type(n) is int and n >= 5 for n in support))
  131|     need(sum(support) == meta["used"] and support == hist["per_stratum"])
  132|     bins = meta["v0_counts_1mps"]
  133|     need(type(bins) is list and len(bins) == 31 and all(type(n) is int and n >= 0 for n in bins))
  134|     need(sum(bins) == meta["used"])
  135|     raw = take(table_name)
  136|     with zipfile.ZipFile(io.BytesIO(raw)) as z:
  137|         need(sorted(z.namelist()) == ["cuts.npy", "values.npy"])
  138|         need(all(item.compress_type == zipfile.ZIP_STORED for item in z.infolist()))
  139|     with np.load(io.BytesIO(raw), allow_pickle=False) as pack:
  140|         cuts, values = pack["cuts"], pack["values"]
  141|     for a, shape in ((cuts, (9,)), (values, (10, 30, 2))):
  142|         need(a.dtype == np.dtype("<f8") and a.shape == shape and np.isfinite(a).all())
  143|         a.setflags(write=False)
  144|     need(cuts[0] >= 0.5 and not np.any(np.diff(cuts) < 0) and np.any(values))
  145|     return dict(model="NDPNet", seed=seed, checkpoint=ck, support=tuple(support),
  146|                 cuts=cuts, values=values)
  147| 
  148| 
  149| class _Training:
  150|     """Same order as main.execute. A failed call cannot be retried on this object."""
  151|     def __init__(self, pin, rows, profiles, load_once):
  152|         self._pin, self._rows, self._profiles = pin, rows, profiles
  153|         self._fetch = load_once
  154|         self._next = 0
  155| 
  156|     def _enter(self, phase, seed):
  157|         index, self._next = self._next, -1
  158|         need(0 <= index < 9 and index % 3 == phase)
  159|         need(type(seed) is int and seed == SEEDS[index // 3])
  160|         return index, self._rows[str(seed)]
  161| 
  162|     def training_disposition(self, pin, seed, status):
  163|         i, _ = self._enter(0, seed)
  164|         need(pin == self._pin and status == "available")
  165|         self._next = i + 1
  166|         return True
  167| 
  168|     def bound_table(self, train_sha, model, seed, checkpoint):
  169|         i, row = self._enter(1, seed)
  170|         need(train_sha == TRAIN and model == "NDPNet" and checkpoint == row["historical_241"]["checkpoint"])
  171|         try:
  172|             table = _decode(seed, row, self._fetch)
  173|         except Exception:
  174|             raise ValueError("NDPNet training table rejected") from None
  175|         need(self._next == -1)
  176|         self._next = i + 1
  177|         return table
  178| 
  179|     def training_profile_disposition(self, pin, seed, checkpoint):
  180|         i, row = self._enter(2, seed)
  181|         need(pin == self._pin and checkpoint == row["historical_241"]["checkpoint"])
  182|         result = dict(self._profiles[str(seed)], binding=pin, seed=seed, checkpoint=checkpoint)
  183|         self._next = i + 1
  184|         return result
  185| 
  186|     def finish(self):
  187|         need(self._next == 9)
  188|         return True
````

===== 附件 C1：cl1329_keyan11/dense_t1_sum/join_supp/code241/provider24.py（DenseTNT 的真值来源（旁证）；SHA-256 17f514aac952e014e839c6f8a369f9f0e529fa3d2f6df8ea220cec8c0a9f4709；245 行）=====

````python
    1| """Dormant DenseTNT T1 provider for the original isolated 241 registrar only.
    2| No CLI, locator discovery, signing, independent reservation, output or retry.
    3| """
    4| import hashlib
    5| import json
    6| import os
    7| import pickle
    8| import re
    9| import resource
   10| import socket
   11| import stat
   12| import sys
   13| import threading
   14| import time
   15| from contextlib import contextmanager
   16| from pathlib import Path
   17| 
   18| import numpy as np
   19| 
   20| SEEDS = (20261006, 20261007, 20261008)
   21| ROOT = '<EVO>/womd_eval/formal_v1/converted'
   22| LOCATOR_FILE = '<HOME>/cl436_womd_reader/formal_dev35_evo20/bindings/RELEASE.json'
   23| MENU_FILE = '<EVO>/cl1137_reader_real_inputs/inputs/windows.jsonl'
   24| CACHE_FILE = '<EVO>/cl1137_reader_real_inputs/inputs/indexes/cache/WINDOWS.jsonl'
   25| RELEASE = '6477f2e2a488012f1b903c19820f81a4f8c277b2538e10da66bfc8ec9e607588'
   26| INDEX = '7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90'
   27| CACHE = 'cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f'
   28| E9 = 'cef56dcfca4b2cdb87f7f48fe9f0e114656d6c158dec2c9d07009462ed62125c'
   29| LAYOUT = 'ea4f5f1e14291dccf41b8d206fd934777de1f31942ae75ffcda9f7577747db1d'
   30| 
   31| 
   32| def need(ok):
   33|     if not ok:
   34|         raise RuntimeError('DenseTNT T1 source HOLD')
   35| 
   36| 
   37| def sha(b):
   38|     return hashlib.sha256(b).hexdigest()
   39| 
   40| 
   41| def ident(x):
   42|     return sha(json.dumps(x, ensure_ascii=False, sort_keys=True, allow_nan=False).encode())
   43| 
   44| 
   45| def source_pin(cfg, seed):
   46|     """Commitment for grant.sources. No locator values or outcome reads."""
   47|     need(cfg['model'] == 'DenseTNT' and cfg['scope'] == 'T1' and seed in SEEDS)
   48|     need(cfg['roster'] == INDEX and cfg['cache_sha'] == CACHE)
   49|     return ident(dict(model='DenseTNT', scope='T1', seed=seed, activation=cfg['source'],
   50|                       order=cfg['order_sha'], folds=cfg['folds'], native=INDEX, cache=CACHE,
   51|                       release=RELEASE, root=ROOT, field='SDC state.position world xy metres',
   52|                       anchor=20, frames=[21,51], validity='all30', population=5858))
   53| 
   54| 
   55| def unique(pairs):
   56|     x = dict(pairs)
   57|     need(len(x) == len(pairs))
   58|     return x
   59| 
   60| 
   61| def plan(cfg, release, native, cache):
   62|     # Parent supplies authorized original bytes. Parse the locator member only.
   63|     need(all(type(b) is bytes and sha(b) == h for b,h in
   64|              ((release,RELEASE),(native,INDEX),(cache,CACHE))))
   65|     text = release.decode('utf8')
   66|     token, = re.finditer(r'"locators"\s*:\s*\{',text)
   67|     loc,_ = json.JSONDecoder(object_pairs_hook=unique).raw_decode(text,token.end()-1)
   68|     need(type(loc) is dict and len(loc) == 5867)
   69|     rows = {}
   70|     for line in native.splitlines():
   71|         r = json.loads(line,object_pairs_hook=unique)
   72|         sid = r['window_id']
   73|         need(sid == r['scenario_id'] and sid not in rows and r['anchor'] == 20)
   74|         need(type(r['sdc_id']) is int and r['sdc_id'] == r['roster'][0])
   75|         rows[sid] = (str(r['sdc_id']),tuple(r['pose']))
   76|     seq, seen, indices, paths = [], set(), set(), set()
   77|     lex = {w:i for i,w in enumerate(sorted(rows,key=lambda x:x.encode('utf8')))}
   78|     for line in cache.splitlines():
   79|         c = json.loads(line,object_pairs_hook=unique)
   80|         sid,i = c['window_id'],c['superset_index']
   81|         need(c['scenario_id'] == sid and sid not in seen and c['status'] == 'cached')
   82|         need(type(i) is int and 0 <= i < 5867 and i not in indices)
   83|         ego,pose = rows[sid]
   84|         v = loc[sid]
   85|         need(v['scenario_id'] == sid and str(v['sdc_id']) == ego)
   86|         p,h = Path(v['path']),v['sha256']
   87|         need(p.parent.parent == Path(ROOT) and p.suffix == '.pkl' and str(p) == v['path'])
   88|         need(p not in paths and re.fullmatch('[0-9a-f]{64}',h) and int(h,16))
   89|         seen.add(sid)
   90|         paths.add(p)
   91|         indices.add(i)
   92|         seq.append((i,sid,ego,pose,p,h))
   93|     need(len(rows) == len(seq) == 5858 and seen == set(rows))
   94|     seq.sort(key=lambda v:v[0])
   95|     need(ident([[i[1],i[0],lex[i[1]]] for i in seq]) == cfg['order_sha'])
   96|     need(ident([[v[1],int(sha(('womd-fold-v1|'+v[1]).encode()),16)%5]
   97|                 for v in seq]) == cfg['folds'])
   98|     return tuple(seq)
   99| 
  100| 
  101| def stamp(a):
  102|     return a.st_dev,a.st_ino,a.st_size,a.st_ctime_ns,a.st_mtime_ns
  103| 
  104| 
  105| def bound_bytes(p,h):
  106|     need(p.resolve(strict=True) == p)
  107|     flags = os.O_RDONLY | os.O_CLOEXEC | os.O_NOFOLLOW | os.O_NONBLOCK
  108|     with os.fdopen(os.open(p,flags),'rb') as f:
  109|         a = os.fstat(f.fileno())
  110|         need(stat.S_ISREG(a.st_mode) and a.st_size > 0)
  111|         data = f.read()
  112|         need(len(data) == a.st_size and stamp(a) == stamp(os.fstat(f.fileno())) == stamp(p.lstat()))
  113|     # Only the individually authenticated original converted scene is deserialized.
  114|     need(sha(data) == h)
  115|     return data
  116| 
  117| 
  118| def read_world(rec):
  119|     _,sid,ego,pose,p,h = rec
  120|     scene = pickle.loads(bound_bytes(p,h))
  121|     need(scene['id'] == sid and str(scene['metadata']['sdc_id']) == ego)
  122|     track = scene['tracks'][ego]
  123|     need(str(track['metadata']['object_id']) == ego)
  124|     state = track['state']
  125|     bits = np.asarray(state['valid'])
  126|     if bits.ndim == 2 and bits.shape[1] == 1:
  127|         bits = bits[:,0]
  128|     need(bits.ndim == 1 and len(bits) >= 51 and bits.dtype.kind in 'biuf')
  129|     need(bits[20] == 1 and np.isin(bits[21:51],(0,1)).all())
  130|     valid = bits[21:51].astype(np.bool_,copy=True)
  131|     xy = state['position']
  132|     xy0 = np.asarray(xy[20])[:2]
  133|     angle = np.asarray(state['heading'][20]).reshape(-1)
  134|     need(xy0.dtype.kind == angle.dtype.kind == 'f' and angle.size == 1)
  135|     # Identity check in converter storage precision only. No fitted frame,
  136|     # tolerance, coordinate replacement or fallback to a different source.
  137|     need(np.isfinite(pose).all() and np.array_equal(xy0,np.asarray(pose[:2],dtype=xy0.dtype)))
  138|     need(angle[0] == np.asarray(pose[2],dtype=angle.dtype))
  139|     y = None
  140|     if valid.all():
  141|         y = np.array(xy[21:51,:2],dtype=np.float64,copy=True)
  142|         need(y.shape == (30,2) and np.isfinite(y).all())
  143|     return valid,y
  144| 
  145| 
  146| class Source:
  147|     scope = 'T1'
  148| 
  149|     def __init__(self,grant,authenticated_pin,cfg,fd):
  150|         # Trusted parent verifies the separate T1 ruling, code and exact grant
  151|         # before construction. The metadata capability is retained unopened.
  152|         self.g,self.pin,self.cfg,self.fd = grant,authenticated_pin,cfg,fd
  153|         self.pid,self.thread = os.getpid(),threading.get_ident()
  154|         self.rows = None
  155|         self.phase,self.index = 'idle',0
  156|         self.guard = threading.Lock()
  157|         self.check()
  158|         need(grant['ruling'] == cfg['clearance'] != E9 and grant['layout'] == LAYOUT)
  159|         need(grant['K6_decision'] == 'accepted' and grant['K6_groups'] == 107)
  160|         need(grant['accepted_K6'] == cfg['positive_control'] and grant['private_scope'] == 'T1')
  161|         need(grant['scope'] == 'T1' and grant['model'] == 'DenseTNT' and grant['seeds'] == list(SEEDS))
  162|         need(grant['sources'] == {str(s):source_pin(cfg,s) for s in SEEDS})
  163|         need(cfg['native'] == MENU_FILE and cfg['cache'] == CACHE_FILE)
  164| 
  165|     def check(self):
  166|         need(os.getpid() == self.pid and threading.get_ident() == self.thread)
  167|         need(socket.gethostname() == '<HOST-NAME-241>' and os.getuid() == os.geteuid() == 1000090)
  168|         need(sys.flags.isolated and sys.dont_write_bytecode and __debug__)
  169|         need(resource.getrlimit(resource.RLIMIT_CORE)[0] == 0)
  170|         need(ident(self.g) == self.pin and ident(self.cfg) == self.g['configuration'])
  171|         need(self.g['not_before_ns'] <= time.time_ns() < self.g['expires_ns'])
  172|         a = os.fstat(self.fd)
  173|         need(stat.S_ISDIR(a.st_mode) and a.st_uid == os.getuid() and stat.S_IMODE(a.st_mode) == 0o700)
  174|         need([a.st_dev,a.st_ino] == self.g['journal'])
  175| 
  176|     def committed(self,name):
  177|         # Same administrative journal as Registrar.commit. No other attempt.
  178|         flags = os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC | os.O_NONBLOCK
  179|         with os.fdopen(os.open(name,flags,dir_fd=self.fd),'rb') as f:
  180|             a = os.fstat(f.fileno())
  181|             need(stat.S_ISREG(a.st_mode) and a.st_nlink == 1 and 0 < a.st_size <= 65536)
  182|             need(a.st_uid == os.getuid() and stat.S_IMODE(a.st_mode) == 0o600)
  183|             raw = f.read()
  184|             need(stamp(os.fstat(f.fileno())) == stamp(a) and len(raw) == a.st_size)
  185|         done = os.stat(name+'.done',dir_fd=self.fd,follow_symlinks=False)
  186|         need(stat.S_ISDIR(done.st_mode) and done.st_uid == os.getuid() and stat.S_IMODE(done.st_mode) == 0o700)
  187|         v = json.loads(raw,object_pairs_hook=unique)
  188|         need(ident(v) == sha(raw) and v['stage'] == name and v['attempt'] == self.g['attempt'])
  189|         need(v['grant'] == self.pin and v['config'] == self.g['configuration'])
  190|         return v,sha(raw)
  191| 
  192|     @contextmanager
  193|     def reserve(self,pin,seed,scope):
  194|         need(self.guard.acquire(blocking=False))
  195|         try:
  196|             self.check()
  197|             need(self.phase == 'idle' and self.index < 3 and seed == SEEDS[self.index])
  198|             need(scope == self.scope and pin == self.g['configuration'])
  199|             self.phase = 'locked'
  200|             prev = 'reader' if self.index == 0 else 'closed-'+str(SEEDS[self.index-1])
  201|             reserve,rh = self.committed('reserve-'+str(seed))
  202|             h = self.g['sources'][str(seed)]
  203|             need(reserve['previous'] == self.committed(prev)[1] and reserve['body'] == h)
  204|             if self.index == 0:
  205|                 try:
  206|                     self.rows = plan(self.cfg, bound_bytes(Path(LOCATOR_FILE),RELEASE),
  207|                                      bound_bytes(Path(MENU_FILE),INDEX),bound_bytes(Path(CACHE_FILE),CACHE))
  208|                 except Exception:
  209|                     raise RuntimeError('DenseTNT T1 metadata HOLD') from None
  210|             owner = self
  211|             offset = 0
  212|             class Stream:
  213|                 source_sha256 = h
  214|                 def read(self,s,w):
  215|                     nonlocal offset
  216|                     need(owner.phase == 'reading')
  217|                     owner.phase = 'locked'
  218|                     need(owner.pid == os.getpid() and owner.thread == threading.get_ident())
  219|                     need(time.time_ns() < owner.g['expires_ns'] and s == seed and offset < 5858)
  220|                     rec = owner.rows[offset]
  221|                     need(rec[1] == w)
  222|                     try:
  223|                         valid,y = read_world(rec)
  224|                     except Exception:
  225|                         raise RuntimeError('DenseTNT T1 source HOLD') from None
  226|                     need(time.time_ns() < owner.g['expires_ns'])
  227|                     offset += 1
  228|                     owner.phase = 'reading'
  229|                     return s,w,valid,y
  230|             self.phase = 'reading'
  231|             yield Stream()
  232|             need(self.phase == 'reading' and offset == 5858)
  233|             self.phase = 'locked'
  234|             self.check()
  235|             accepted,_ = self.committed('accepted-'+str(seed))
  236|             need(accepted['previous'] == rh)
  237|             self.index += 1
  238|             self.phase = 'idle' if self.index < 3 else 'complete'
  239|             if self.phase == 'complete':
  240|                 self.rows = None
  241|         except BaseException:
  242|             self.phase,self.rows = 'locked',None
  243|             raise
  244|         finally:
  245|             self.guard.release()
````

===== 附件 C2：cl1329_keyan11/ndp_t1/r5/l241/chk10a_01.py（第 10a 步检查程序；SHA-256 9500304855db007f4a517346cec06437e8aa8dda6f20b3a4e62fcff7093497da；189 行）=====

````python
    1| """Step 10a label-free walk (research 11, 2026-12-24; coordinator acceptance ORDER_TONGCHOU_ACCEPT_DRY_10A_20261224.md
    2| item 2).  Runs the kit05 FormalTruth.plan (t1_site.py lines 157-194) unchanged, in the unpacked rehearsal root r10, under
    3| the production interpreter, with the rehearsal label guard of t1_site active (it refuses any open under the truth root
    4| and the locator folder) and the imports of t1_run.body in the same order.  Only the locator source is replaced:
    5| t1_site's module-level bound_bytes is wrapped so that the locator file is never opened; plan gets a stand-in built from
    6| the roster in its place (the 5,858 names with their sdc ids, 9 filler names, paths under a STANDIN folder that does not
    7| exist, digests of a fixed text).  The roster and the cache are read once through the real bound_bytes with their bound
    8| digests (cfg from bind_pc.fields, as t1_run).  Then one base pass, which must pass, and single-field changes, each of
    9| which must stop plan at the named line.  Also the comparison with the roster DenseTNT's first read used (provider24.py
   10| lines 23-27, 206-207: same paths, same digests).  Prints counts, digests, line numbers and exception types only.
   11| Writes nothing.  Usage: python -I -B chk10a_01.py ROOT"""
   12| import hashlib
   13| import json
   14| import os
   15| import sys
   16| import traceback
   17| from pathlib import Path
   18| 
   19| ROOT = Path(sys.argv[1]).resolve()
   20| CORES = {8, 11, 15, 16, 17, 18, 21, 22}
   21| ENTRY = 'tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main'
   22| SITE_SHA = '5e1ee5e0fc25201fdeb60917b8c156e11014ab1186b57c624ff1f51522390b0b'
   23| # DenseTNT T1 provider (provider24.py 17f514aa..., lines 23, 24, 26, 27), read on the PC from the delivered copy.
   24| DENSE_MENU = '<EVO>/cl1137_reader_real_inputs/inputs/windows.jsonl'
   25| DENSE_CACHE_FILE = '<EVO>/cl1137_reader_real_inputs/inputs/indexes/cache/WINDOWS.jsonl'
   26| DENSE_INDEX = '7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90'
   27| DENSE_CACHE = 'cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f'
   28| K, J = 100, 200          # fixed rows changed by the must-fail cases
   29| 
   30| 
   31| def sha(b):
   32|     return hashlib.sha256(b).hexdigest()
   33| 
   34| 
   35| def say(*a):
   36|     print(*a, flush=True)
   37| 
   38| 
   39| code, t1 = ROOT / 'code', ROOT / 't1'
   40| sys.path[:0] = [str(t1), str(code / ENTRY), str(code)]
   41| import t1_site as site
   42| guard = site.LabelGuard(ROOT, sys.prefix)
   43| sys.addaudithook(guard.hook)
   44| guard.active = True
   45| os.sched_setaffinity(0, CORES)
   46| import numpy as np
   47| import torch
   48| torch.set_num_threads(1)
   49| torch.set_num_interop_threads(1)
   50| import entry37 as t
   51| t.version()
   52| import main
   53| import bind_pc
   54| say('SITE', Path(site.__file__).resolve(), sha(Path(site.__file__).read_bytes()) == SITE_SHA)
   55| if sha(Path(site.__file__).read_bytes()) != SITE_SHA:
   56|     raise SystemExit('t1_site digest')
   57| bind_pc.CODE = code
   58| bind_pc.PC = t1 / 'ndp'
   59| cfg, _ = bind_pc.fields()
   60| say('CFG native', cfg['native'], 'cache', cfg['cache'])
   61| say('CFG roster', cfg['roster'], 'cache_sha', cfg['cache_sha'], 'order_sha', cfg['order_sha'][:8], 'folds', cfg['folds'][:8])
   62| 
   63| # The two label-free inputs, read once with the bound digests (t1_site.bound_bytes, lines 131-143).
   64| real = site.bound_bytes
   65| NATIVE = real(cfg['native'], cfg['roster'])
   66| CACHE = real(cfg['cache'], cfg['cache_sha'])
   67| say('READ native_bytes', len(NATIVE), 'sha', sha(NATIVE), 'cache_bytes', len(CACHE), 'sha', sha(CACHE))
   68| nl, cl = NATIVE.splitlines(), CACHE.splitlines()
   69| nrows = [json.loads(x) for x in nl]
   70| crows = [json.loads(x) for x in cl]
   71| say('LINES native', len(nl), 'cache', len(cl))
   72| 
   73| # Stand-in for the locator member: built from the roster only.
   74| loc = {}
   75| for r in nrows:
   76|     w = r['window_id']
   77|     loc[w] = dict(scenario_id=w, sdc_id=r['sdc_id'], path=site.TRUTH_ROOT + '/STANDIN-NOT-A-SCENE/' + w + '.pkl',
   78|                   sha256=sha(('STANDIN:' + w).encode()))
   79| for n in range(5867 - len(loc)):
   80|     w = 'STANDIN-FILLER-%d' % n
   81|     loc[w] = dict(scenario_id=w, sdc_id=0, path=site.TRUTH_ROOT + '/STANDIN-NOT-A-SCENE/' + w + '.pkl',
   82|                   sha256=sha(('STANDIN:' + w).encode()))
   83| STANDIN = json.dumps(dict(locators=loc)).encode()
   84| CUR = dict(native=NATIVE, cache=CACHE)
   85| CALLS = dict(locator=0)
   86| 
   87| 
   88| def bound_standin(p, h):
   89|     p = str(p)
   90|     if p == site.LOCATOR_FILE:
   91|         if h != site.RELEASE:
   92|             raise SystemExit('stand-in: release digest')
   93|         CALLS['locator'] += 1
   94|         return STANDIN
   95|     if p == cfg['native'] and h == cfg['roster']:
   96|         return CUR['native']
   97|     if p == cfg['cache'] and h == cfg['cache_sha']:
   98|         return CUR['cache']
   99|     raise SystemExit('stand-in: unexpected path ' + p)
  100| 
  101| 
  102| site.bound_bytes = bound_standin
  103| 
  104| 
  105| def plan_with(native, cache, c):
  106|     CUR['native'], CUR['cache'] = native, cache
  107|     tr = site.FormalTruth(main, c)
  108|     tr.plan()
  109|     return tr
  110| 
  111| 
  112| def pairs_digest(rows):
  113|     return sha(json.dumps([[v[0], v[1]] for v in rows.values()], separators=(',', ':')).encode())
  114| 
  115| 
  116| # Base pass.
  117| tr = plan_with(NATIVE, CACHE, cfg)
  118| base = pairs_digest(tr.rows)
  119| ok_base = len(tr.rows) == 5858
  120| say('BASE plan passed rows', len(tr.rows), 'window_sdc_digest', base, 'locator_standin_calls', CALLS['locator'])
  121| 
  122| 
  123| def swap(lines, k, row):
  124|     out = list(lines)
  125|     out[k] = json.dumps(row).encode()
  126|     return b'\n'.join(out) + b'\n'
  127| 
  128| 
  129| def mustfail(name, native, cache, c, kind, line):
  130|     try:
  131|         plan_with(native, cache, c)
  132|     except Exception as e:
  133|         here = [f.lineno for f in traceback.extract_tb(e.__traceback__)
  134|                 if Path(f.filename).resolve() == Path(site.__file__).resolve() and f.name == 'plan']
  135|         at = here[-1] if here else None
  136|         good = type(e).__name__ == kind and at == line
  137|         say('MUSTFAIL', name, 'REFUSED' if good else 'WRONG_PLACE', type(e).__name__, 'line', at,
  138|             'expected', kind, line)
  139|         return good
  140|     say('MUSTFAIL', name, 'PASSED_WRONGLY')
  141|     return False
  142| 
  143| 
  144| res = []
  145| r = dict(nrows[K]); r['anchor'] = 21
  146| res.append(mustfail('anchor_21', swap(nl, K, r), CACHE, cfg, 'RuntimeError', 170))
  147| r = dict(nrows[K]); r['sdc_id'] = float(r['sdc_id'])
  148| res.append(mustfail('sdc_id_float', swap(nl, K, r), CACHE, cfg, 'RuntimeError', 171))
  149| r = dict(nrows[K]); r['sdc_id'] = r['roster'][0] + 1
  150| res.append(mustfail('sdc_id_not_roster0', swap(nl, K, r), CACHE, cfg, 'RuntimeError', 171))
  151| c = dict(crows[K]); c['status'] = 'pending'
  152| res.append(mustfail('cache_status_pending', NATIVE, swap(cl, K, c), cfg, 'RuntimeError', 178))
  153| c = dict(crows[K]); c['superset_index'] = crows[J]['superset_index']
  154| res.append(mustfail('cache_index_duplicate', NATIVE, swap(cl, K, c), cfg, 'RuntimeError', 179))
  155| c = dict(crows[K]); c['superset_index'] = 5867
  156| res.append(mustfail('cache_index_5867', NATIVE, swap(cl, K, c), cfg, 'RuntimeError', 179))
  157| c = dict(crows[K]); c['superset_index'] = -1
  158| res.append(mustfail('cache_index_minus1', NATIVE, swap(cl, K, c), cfg, 'RuntimeError', 179))
  159| c = dict(crows[K]); c['window_id'] = c['scenario_id'] = 'STANDIN-NOT-IN-ROSTER'
  160| res.append(mustfail('cache_window_not_in_roster', NATIVE, swap(cl, K, c), cfg, 'KeyError', 180))
  161| w = nrows[K]['window_id']
  162| n2 = b'\n'.join(x for x, y in zip(nl, nrows) if y['window_id'] != w) + b'\n'
  163| c2 = b'\n'.join(x for x, y in zip(cl, crows) if y['window_id'] != w) + b'\n'
  164| res.append(mustfail('cache_one_window_missing', NATIVE, c2, cfg, 'RuntimeError', 190))
  165| res.append(mustfail('both_one_window_fewer', n2, c2, cfg, 'RuntimeError', 190))
  166| c = dict(crows[K]); c['superset_index'] = crows[J]['superset_index']
  167| d = dict(crows[J]); d['superset_index'] = crows[K]['superset_index']
  168| cx = list(cl); cx[K] = json.dumps(c).encode(); cx[J] = json.dumps(d).encode()
  169| res.append(mustfail('cache_two_indices_swapped', NATIVE, b'\n'.join(cx) + b'\n', cfg, 'RuntimeError', 192))
  170| cf = dict(cfg); cf['folds'] = ('0' if cfg['folds'][0] != '0' else '1') + cfg['folds'][1:]
  171| res.append(mustfail('folds_digest_one_char', NATIVE, CACHE, cf, 'RuntimeError', 193))
  172| 
  173| # DenseTNT first read: same paths and same digests; the bytes read here have that digest.
  174| dense = [cfg['native'] == DENSE_MENU, cfg['cache'] == DENSE_CACHE_FILE, cfg['roster'] == DENSE_INDEX,
  175|          cfg['cache_sha'] == DENSE_CACHE, sha(NATIVE) == DENSE_INDEX, sha(CACHE) == DENSE_CACHE]
  176| say('DENSE paths_equal', dense[0], dense[1], 'digests_equal', dense[2], dense[3], 'bytes_equal', dense[4], dense[5])
  177| r = dict(nrows[K]); r['sdc_id'] = r['roster'][0] + 1
  178| m = swap(nl, K, r)
  179| dense_mf = sha(m) != DENSE_INDEX
  180| say('MUSTFAIL dense_one_sdc_changed', 'REFUSED' if dense_mf else 'PASSED_WRONGLY', 'digest_differs', dense_mf)
  181| say('GUARD refused', guard.refused, 'outside_files', len(guard.outside))
  182| for p in sorted(guard.outside):
  183|     if not p.startswith(str(ROOT) + '/'):
  184|         say('GUARD outside', p)
  185| deny = [p for p in guard.outside if p.startswith(site.DENY)]
  186| allok = ok_base and all(res) and len(res) == 12 and all(dense) and dense_mf and not guard.refused and not deny \
  187|     and CALLS['locator'] == 1 + len(res)
  188| say('CHK10A_RESULT', 'PASS' if allok else 'FAIL', 'base', ok_base, 'mustfail', sum(res), 'of', len(res),
  189|     'dense', all(dense) and dense_mf, 'deny_opened', len(deny), 'standin_calls', CALLS['locator'])
````

===== 附件 C3：p01/source5.py（读本包 p01；SHA-256 69ea9b005e387a4859f9f4df25362fc61ebd62d42b8f88520dbaa54dd99fcc43；120 行）=====

````python
    1| """NDPNet only. One calibration background. No file containing outcomes is accepted."""
    2| import hashlib
    3| import math
    4| import numpy as np
    5| 
    6| SEEDS = (20261006, 20261007, 20261008)
    7| GROUP = "cal.1.P0.0.0"
    8| PLAN = dict(model="NDPNet", site="S5", group=GROUP, scope="E9", units="mm",
    9|             entropy=[125705, 1268, 1, 1, "seed_index", "lexical"],
   10|             tier=[0.5, 5.0], noise=[-5.,5.], longitudinal=[-20.,0.,20.],
   11|             eps_mm=1e-6, windows=5858, eligible=3247, actions=3299254,
   12|             purpose="timing_only", training=False, grant_K6=False)
   13| ROW = np.dtype([("ordinal","<u4"), ("top","u1"), ("xy","<f8",(6,30,2)), ("scores","<f8",6)])
   14| U = np.array([t / 30 for t in range(1,31)])
   15| 
   16| def need(x):
   17|     if not x:
   18|         raise ValueError("S5 source mismatch")
   19| 
   20| def background(m, seed, paths, winner):
   21|     i = SEEDS.index(seed)
   22|     lex = int(m["lexical"])
   23|     need(0 <= lex < PLAN["windows"] and 0 <= winner < 6)
   24|     c,s = math.cos(m["heading"]),math.sin(m["heading"])
   25|     rot = np.array([[c,-s],[s,c]])
   26|     base = (paths[winner]-m["origin"]) @ rot
   27|     tier = int(m["speed"] >= 0.5) + int(m["speed"] >= 5.)
   28|     p = np.random.SeedSequence([125705,1268,1,1,i,lex])
   29|     noise = np.random.Generator(np.random.PCG64(p)).choice([-5.,5.],size=(30,2))
   30|     noise[:,0] += U * (-20.,0.,20.)[tier]
   31|     world = (base + noise/1000) @ rot.T + m["origin"]
   32|     need(world.shape == (30,2) and np.isfinite(world).all())
   33|     world.setflags(write=False)
   34|     return world
   35| 
   36| def records(raw, m, first, pin):
   37|     # Decode a separate verified byte stream. Do not consume reader windows or fitted arrays.
   38|     n,l = len(m["slots"])-1, len(m["outside"])
   39|     keys = [("S0",-1,-1)] + [("D",i,-1) for i in range(1,n+1)]
   40|     keys.extend(("R",i,j) for i in range(1,n+1) for j in range(l))
   41|     keys.extend(("O",i,-1) for i in range(1,n+1))
   42|     need(len(raw)==len(keys)*2933 and hashlib.sha256(raw).hexdigest()==pin)
   43|     a = np.frombuffer(raw,ROW)
   44|     need(np.array_equal(a["ordinal"],np.arange(first,first+len(keys))))
   45|     need(np.array_equal(a["scores"].argmax(1),a["top"]))
   46|     return list(zip(keys,a["xy"],a["scores"],a["top"]))
   47| 
   48| class Target:
   49|     synthetic = True
   50|     def __init__(self, seed):
   51|         self.seed, self.y = seed, {}
   52|     def read(self,seed,w):
   53|         need(seed == self.seed and w in self.y)
   54|         return seed,w,np.ones(30,dtype=bool),self.y.pop(w)
   55| 
   56| class Runtime:
   57|     scope = "E9"
   58|     def __init__(self, main, config, receipt, ordered, dbs, mark):
   59|         self.main, self.config, self.receipt = main, config, receipt
   60|         self.pin = main.identity(config)
   61|         self.ordered, self.dbs, self.mark = ordered, dbs, mark
   62|         self.targets = {}
   63|         need(tuple(dbs) == SEEDS and len(ordered) == PLAN["windows"])
   64|         lexical = sorted(m["id"] for m in ordered)
   65|         need(all(lexical[m["lexical"]] == m["id"] for m in ordered))
   66|         need(sum(bool(m["outside"]) for m in ordered) == PLAN["eligible"])
   67|         need(main.identity([[m["id"],m["index_number"],m["lexical"]] for m in ordered]) == config["order_sha"])
   68|     def verify(self,pin,config):
   69|         return (self.pin == pin == self.main.identity(config) and config["plant"] == PLAN
   70|                 and config["clearance"] == self.receipt["authorization"] and self.receipt["config"] == pin)
   71|     def audited_inputs(self,pin):
   72|         need(self.verify(pin,self.config))
   73|         return self.receipt
   74|     def verified_evidence(self,pin,config,stage):
   75|         return (stage == "plan" and self.verify(pin,config) and
   76|                 config["scientific_approval"] == self.main.identity(PLAN) == config["positive_control"])
   77|     def reference_windows(self,pin,seed):
   78|         need(self.pin == pin and seed == SEEDS[len(self.targets)])
   79|         self.mark("reference", seed)
   80|         db,_ = self.dbs[seed]
   81|         target = self.targets[seed] = Target(seed)
   82|         with db.path.open("rb") as f:
   83|             for m in self.ordered:
   84|                 w = m["id"]
   85|                 start,n,_,h = db.index[w]
   86|                 need(w not in target.y and n == m["actions"])
   87|                 f.seek(2933*start)
   88|                 rec = records(f.read(n*2933),m,start,h)
   89|                 _,paths,_,winner = rec[0]
   90|                 world = target.y[w] = background(m,seed,paths,winner)
   91|                 yield m,rec,world
   92|     def source_matches(self,pin,seed,provider,kind):
   93|         return (pin == self.pin and kind == "synthetic_only" and
   94|                 provider is self.targets[seed] and len(provider.y) == len(self.ordered))
   95| 
   96| def run(main,boundary,oracle,adapter,cfg,evidence,ordered,dbs,mark):
   97|     host = Runtime(main,cfg,evidence,ordered,dbs,mark)
   98|     v = adapter.S5(main,boundary,oracle,host,cfg,host.pin,eps=PLAN["eps_mm"])
   99|     need(v.commit_inputs_and_reference(host.pin,v.receipt) is True)
  100|     products, parts = [], {}
  101|     for seed,(db,meta) in dbs.items():
  102|         mark("seed",seed)
  103|         status = cfg["training_status"][str(seed)]
  104|         b = dict(meta,training_status=status,training_profile=boundary.consume_training(
  105|             host,host.pin,seed,db.checkpoint,host.scope))
  106|         p,z = v.seed(seed,ordered,db,b,host.targets[seed])
  107|         need(not host.targets[seed].y and p["checked"] == PLAN["actions"])
  108|         need(p["projection"]["status"] == "complete")
  109|         for row in p["scenes"]:
  110|             row.pop("top1")
  111|         products.append(p)
  112|         parts[seed] = z
  113|         mark("seed_checked",seed)
  114|     mark("joint",None)
  115|     result = v.joint(products,parts)
  116|     need(v.finished and result["extension"]["projection"]["status"] != "failed")
  117|     # Do not export the gate roster, predictions, values or intervals.
  118|     return dict(checked_views=len(v.checked),outer_pairs=5*len(v.checked),
  119|                 windows=len(ordered),seeds=len(products),joint_checked=True,
  120|                 pooled_branch_checked=result["n_passing"]>=2)
````

===== 附件 C4：p01/site_custody.py（读本包 p01；SHA-256 93907e518680a82106396fa7458c5369ee71fca65149562218e80ebc109e7979；144 行）=====

````python
    1| """NDPNet E9 only. Exact package inventory and a single write-only restricted sink."""
    2| import dataclasses,hashlib,json,os,stat,sys
    3| from pathlib import Path,PurePosixPath
    4| 
    5| ENTRY='tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main'
    6| SOURCE='3434af1b7fb0572edf21a7d8cb5d95fbe7ad44f2c9559b52953ee400e2325e36'
    7| BUCKET='3a01e7adbecc5a8c753ace14512959ac2c7e3961b17031257979bc794f69befe'
    8| SEEDS=(20261006,20261007,20261008)
    9| def need(v):
   10|     if not v:raise ValueError('S5 sealed domain')
   11| def sha(raw):return hashlib.sha256(raw).hexdigest()
   12| def pack(x):return json.dumps(x,ensure_ascii=False,allow_nan=False,sort_keys=True,separators=(',',':')).encode()
   13| def unique(items):
   14|     out=dict(items)
   15|     need(len(out)==len(items))
   16|     return out
   17| def parse(raw):return json.loads(raw,object_pairs_hook=unique)
   18| def token(v):
   19|     need(type(v) is str and len(v)==64 and all(x in '0123456789abcdef' for x in v))
   20|     return v
   21| def checked(p,h):
   22|     need(p.resolve(strict=True)==p and p.is_file())
   23|     raw=p.read_bytes()
   24|     need(sha(raw)==token(h))
   25|     return raw
   26| 
   27| def inventory(code,pin,pins):
   28|     manifest=code/'FILES.json'
   29|     m=parse(checked(manifest,pin))
   30|     need(isinstance(m,dict) and 'FILES.json' not in m)
   31|     seen=set()
   32|     for p in code.rglob('*'):
   33|         need(not p.is_symlink())
   34|         if p.is_dir():continue
   35|         need(p.is_file())
   36|         seen.add(p.relative_to(code).as_posix())
   37|     need(seen==set(m)|{'FILES.json'})
   38|     for k,h in m.items():
   39|         q=PurePosixPath(k)
   40|         need(not q.is_absolute() and '..' not in q.parts and k==q.as_posix() and '\\' not in k)
   41|         checked(code/k,h)
   42|     need(tuple(pins)==(m['first_bucket.py'],BUCKET,m['retained107/FILES.sha256']))
   43|     need(m['s5_buckets_pc.py']==BUCKET and m['s5_source_pins.json']==SOURCE)
   44|     need({'parent.py','bridge.py','lane.py','admission.py','site_entry.py','site_resources.py',
   45|           'site_custody.py','code.json','source5.py','s5_timing.py','k6_projection_r2.py',
   46|           'k6_directed_pc.py',ENTRY+'/main.py',ENTRY+'/adapter_r3.py',ENTRY+'/fixed_history_pc.py',
   47|           ENTRY+'/train_refs.json','retained107/GROUPS_CL1318.tsv'}<=set(m))
   48|     need(not set(m).intersection({'host5.py','prior_a01.py','grant.json','OWNER_S5_A02.txt'}))
   49|     reader={}
   50|     for line in (code/'retained107/FILES.sha256').read_text(encoding='utf8').splitlines():
   51|         h,name=line.split('  ',1)
   52|         k='retained107/'+name
   53|         need(k not in reader and h==m[k])
   54|         reader[k]=h
   55|     need(set(reader)=={k for k in m if k.startswith('retained107/') and k!='retained107/FILES.sha256'})
   56|     return m
   57| 
   58| def inputs(source):
   59|     need(sha(source)==SOURCE)
   60|     data=parse(source)
   61|     path=Path(data['derived_241'])
   62|     paths=[path/'LANDED_CL1169.json']+[Path(data['support'][k]) for k in ('native','cache','features')]
   63|     for s in SEEDS:
   64|         b=data['ledgers'][str(s)]
   65|         paths.extend([path/b['manifest'],path/('ndpnet_'+str(s)+'.bin')])
   66|     need(len(set(paths))==10)
   67|     return tuple(paths)
   68| 
   69| def coded(x):
   70|     # Tagged pairs preserve tuple/group keys, sets, scalar values and Response records.
   71|     if dataclasses.is_dataclass(x):
   72|         need(type(x).__name__=='Response')
   73|         return {'@response':coded(dataclasses.asdict(x))}
   74|     if isinstance(x,dict):
   75|         if all(type(k) is str and not k.startswith('@') for k in x):
   76|             return {k:coded(v) for k,v in x.items()}
   77|         return {'@pairs':[[coded(k),coded(v)] for k,v in x.items()]}
   78|     if isinstance(x,(tuple,set,frozenset)):
   79|         return {'@'+type(x).__name__:[coded(v) for v in (x if isinstance(x,tuple) else sorted(x))]}
   80|     if isinstance(x,list):return [coded(v) for v in x]
   81|     if type(x).__module__.split('.')[0]=='numpy':
   82|         need(getattr(x,'ndim',1)==0)
   83|         return coded(x.item())
   84|     need(x is None or type(x) in (float,int,str,bool))
   85|     return x
   86| 
   87| def verify_output(rows,summary,proof,plan):
   88|     need(len(rows)==107 and tuple(rows)==tuple(plan) and tuple(summary['table_checks'])==tuple(plan))
   89|     need(summary['scope']=='E9' and summary['training']=='pending_control')
   90|     need(summary['release'] is False and summary['zero_proven'] is False)
   91|     need(proof.faults() and proof.cv_both() and proof.finished)
   92|     need(summary['faults_by_seed']==proof.by_seed and summary['joint_faults']==proof.detected)
   93|     need(summary['directed_endpoints']==proof.endpoints and set(proof.endpoints)=={'joint','seed only'})
   94|     need(tuple(proof.events)==summary['fault_events'] and len(proof.events)==24)
   95|     single={'physical','fold','views','sign','arms','native','draw'}
   96|     joint={'pool','failed','report'}
   97|     need(set(proof.by_seed)==set(SEEDS) and all(v==single for v in proof.by_seed.values()))
   98|     need(proof.detected==joint)
   99|     events=set()
  100|     for g,owner,name,good,bad,module,line in proof.events:
  101|         need(g==(0,'P2',4,0) and good=='control_accepted' and bad=='mutation_rejected')
  102|         need(type(module) is str and module and type(line) is int and line>0)
  103|         events.add((owner,name))
  104|     need(events=={(s,k) for s in SEEDS for k in single}|{('joint',k) for k in joint})
  105|     for label,members in (('seed only',SEEDS[:1]),('joint',SEEDS[:2])):
  106|         z=proof.endpoints[label]
  107|         need(z['passing']==members and z['rows']==8*(len(members)+int(len(members)>=2)))
  108|         need(z['W2_fault'] in ('rejected','not_separated'))
  109|     for g,r in rows.items():
  110|         need(set(r)=={'table_check','cells','choices','passing','moves','retained','eligible','matched_joint','views'})
  111|         c=r['table_check']
  112|         need(c==summary['table_checks'][g] and c['primary']['group']==g)
  113|         good=r['passing']
  114|         need(good==summary['eligibility'][g]==c['primary']['passing'])
  115|         need(c['primary']['scope']=='E9' and c['primary']['training']=='pending_control')
  116|         need(c['primary']['primary_rows']==8*(len(good)+int(len(good)>=2)))
  117|         # Preserve any supplemental failure/incompleteness verbatim without gating on it.
  118|     need(summary['joint_support']==(len({r['passing'] for r in rows.values()})==1 and len(good)>=2))
  119|     need({'diagnostics','eligibility','amplitudes','proof','moves'}<=set(summary))
  120| 
  121| def exclusive(p):
  122|     need(p.parent.resolve(strict=True)==p.parent)
  123|     fd=os.open(p,os.O_WRONLY|os.O_CREAT|os.O_EXCL|getattr(os,'O_NOFOLLOW',0),0o600)
  124|     f=os.fdopen(fd,'wb')
  125|     if os.name=='posix':
  126|         d=os.open(p.parent,os.O_DIRECTORY)
  127|         try:os.fsync(d)
  128|         finally:os.close(d)
  129|     return f
  130| 
  131| class Sink:
  132|     def __init__(self,file,context,attempt,package):
  133|         self.file=exclusive(file)
  134|         self.header=dict(schema='S5-restricted-1',context=context,attempt=attempt,package=package,
  135|                          scope='E9',training='pending_control',T1=False,V=False)
  136|     def receive(self,rows,summary,proof,plan):
  137|         need(not self.file.closed and self.file.tell()==0)
  138|         verify_output(rows,summary,proof,plan)
  139|         raw=pack(dict(self.header,rows=coded(rows),summary=coded(summary)))+b'\n'
  140|         with self.file as f:
  141|             need(f.write(raw)==len(raw))
  142|             f.flush()
  143|             os.fsync(f.fileno())
  144|         return sha(raw)
````

===== 附件 C5：p01/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/main.py（读本包 p01；SHA-256 267040b9982aa3a2ed48eb5225f96023666e97c41abd241f13a9a7b59d922d6e；428 行）=====

````python
    1| """CL1257 T1 candidate from CL1114. Pre-reservation input stage only in this dispatch."""
    2| import r9_input as adapter
    3| import basis1308,dual1308
    4| import json,sys,math,re,hashlib
    5| from pathlib import Path
    6| from contextlib import ExitStack
    7| import numpy as np
    8| H=Path(__file__).resolve().parents[1]/"cl1114_h"
    9| sys.path[:0]=[str(H.parent/"cl1084_g/candidate"),str(H/"policies"),str(H/"projection")]
   10| import reader_r2 as r,ledger as l
   11| r.dependencies()
   12| import cl247_core as profile
   13| from reader_r2 import require as need, common, draws, encode, sha
   14| SEEDS=common.SEEDS
   15| VIEWS=("F0-29","F0-36-weight6")
   16| 
   17| def identity(a):
   18|     return sha(encode(a))
   19| 
   20| def code():
   21|     import policies,projected
   22|     projected.PS.load_core()
   23|     import paper1309
   24|     files=[__file__,paper1309.__file__,basis1308.__file__,dual1308.__file__,adapter.__file__,adapter.r.__file__,l.__file__,r.__file__,policies.__file__,projected.__file__,policies.core.__file__,policies.fx.__file__]
   25|     import adapter_r3
   26|     import gain20, tables21, executed29, tables29, paper23, paper_routes23, paper24, paper29
   27|     import receipt_args, receive30, same_pass, parent30
   28|     files.extend(mod.__file__ for mod in (adapter_r3,gain20,tables21,executed29,tables29,
   29|         paper23,paper_routes23,paper24,paper29,receipt_args,receive30,same_pass,parent30))
   30|     import fixed_history_pc
   31|     files.append(fixed_history_pc.__file__)
   32|     bound={Path(f).relative_to(H.parents[2]).as_posix():l.digest(Path(f)) for f in files}
   33|     members={line[66:]:line[:64] for line in r.DEV.with_suffix(".tar.sha256").read_text("utf8").splitlines()}
   34|     for k in ["cl131/__init__.py","cl131/cache_build.py","cl131/common.py","cl131/ledger.py","cl131/model_adapter.py","cl131/native_rows.py","cl131/scoring.py","cl131/semantics.py","cl298/analysis_core.py","cl298/cl240_core.py","cl298/cl243_core.py","cl298/cl244_core.py","cl298/cl245_core.py","cl298/cl247_core.py","cl298/cl248_core.py","cl298/cl253_core.py","cl298/cl259_core.py","cl298/cl298_core.py","frozen/cl155_posthoc.py","frozen/cl172_analysis.py","frozen/cl172_sampler.py","frozen/statistics_core.py","womdr/__init__.py","womdr/common.py","womdr/draws.py","womdr/endpoints.py","womdr/inputs.py","womdr/item11.py","womdr/items18.py","womdr/projection_bindings.py","womdr/projection_sign.py","womdr/projection_sign_joint.py","womdr/step1a.py","womdr/wrappers.py","womdr/writers.py","frozen/cl485_core.py","frozen/cl474_core.py","cl298/menu28.c","cl298/menu28.so"]:
   35|         p=r.DEV/k
   36|         need(l.digest(p)==members[k],"core digest")
   37|         bound[p.relative_to(H.parents[2]).as_posix()]=members[k]
   38|     return bound
   39| 
   40| 
   41| def bind(cfg,stack,fixture=None,*,dense=None):
   42|     name=cfg["model"]
   43|     model=r.MODELS[name]
   44|     rehearsal=cfg["scope"]=="synthetic"
   45|     need(rehearsal==(fixture is not None),"binding scope")
   46|     if not rehearsal:
   47|         need(cfg["scope"] in ("E9","T1"),"scope")
   48|         if cfg["scope"]=="E9":
   49|             need(cfg["plant"]["model"]==name and cfg["scientific_approval"]==identity(cfg["plant"]),"E9 parameters")
   50|         need(l.digest(Path(__file__).with_name("train_refs.json"))==cfg["train_sha"],"training references")
   51|         need(cfg["code"]==code(),"code")
   52|         if name=="DenseTNT":
   53|             need(dense is not None and dense.admit_reader(cfg,adapter) is True,"Dense B binding required")
   54|     need(set(cfg["ledgers"])==set(map(str,SEEDS)),"three ledgers")
   55|     native,cache,features=[Path(cfg[k]) for k in ("native","cache","features")]
   56|     for k,p in zip(("roster","cache_sha","features_sha"),(native,cache,features)):
   57|         need(l.digest(p)==cfg[k],k)
   58|     frows=[]
   59|     with features.open(encoding="utf8") as f:
   60|         for line in f:
   61|             x=json.loads(line)
   62|             h=x["history"]
   63|             for pre in ("s0","cand"):
   64|                 if pre=="cand" and not h["cand_ids"]:
   65|                     continue
   66|                 k=pre+"_obj_trajs"
   67|                 h[k]=np.asarray(h[k],dtype=np.float64)
   68|                 # Infer the original mask dtype. The ordered check below still requires bool.
   69|                 h[k+"_mask"]=np.asarray(h[k+"_mask"])
   70|             frows.append(x)
   71|     by={x["id"]:x for x in frows}
   72|     roster=l.roster(native,cache)
   73|     need(set(roster)==set(by) and len(by)==len(frows),"history coverage")
   74|     ordered=sorted(roster.values(),key=lambda x:x["index_number"])
   75|     folds=[[m["id"],common.fold_of(m["id"])] for m in ordered]
   76|     need(identity(folds)==cfg["folds"] and set(z[1] for z in folds)==set(range(5)),"folds")
   77|     for m,(_,fold) in zip(ordered,folds):
   78|         x=by[m["id"]]
   79|         need(x["fold"]==fold and x["speed"]>=0 and math.isfinite(x["speed"]),"history")
   80|         if not rehearsal:
   81|             L=len(m["outside"])
   82|             need((x["N"],x["L"],x["eligible_context"])==(len(m["slots"])-1+L,L,L>0),"context coverage")
   83|         m.update(speed=x["speed"],context=r.finite(x["context"],(18,)),fold=fold)
   84|         h=x["history"]
   85|         for pre,ids in (("s0",m["slots"]),("cand",m["outside"])):
   86|             label="slot_ids" if pre=="s0" else "cand_ids"
   87|             need(h[label]==ids,"history order")
   88|             k=pre+"_obj_trajs"
   89|             n=32 if pre=="s0" else len(ids)
   90|             if not n:
   91|                 h[k]=np.empty((0,21,39))
   92|                 h[k+"_mask"]=np.empty((0,21),bool)
   93|                 continue
   94|             h[k]=r.finite(h[k],(n,21,39))
   95|             mask=np.asarray(h[k+"_mask"])
   96|             need(mask.shape==(n,21) and mask.dtype==bool and mask[:len(ids)].any(1).all(),"mask")
   97|             h[k+"_mask"]=mask
   98|         m["history"]=h
   99|         cv=profile.cv_pred(h["s0_obj_trajs"][0,:,:2],h["s0_obj_trajs_mask"][0])
  100|         t=m["heading"]
  101|         rot=np.array([[math.cos(t),-math.sin(t)],[math.sin(t),math.cos(t)]])
  102|         m["cv"]=None if cv is None else cv@rot.T+m["origin"]
  103|     if not rehearsal:
  104|         need((len(ordered),sum(m["actions"] for m in ordered))==(5858,3299254),"production counts")
  105|     if rehearsal:
  106|         need(tuple(fixture)==tuple(SEEDS),"fixture seeds")
  107|         for seed,(db,b) in fixture.items():
  108|             need(db.name==name and db.seed==seed and db.checkpoint==b["checkpoint"]==cfg["ledgers"][str(seed)]["checkpoint"],"fixture identity")
  109|         return ordered,fixture
  110|     for k in ("source","clearance","positive_control"):
  111|         need(re.fullmatch("[0-9a-f]{64}",cfg[k]) is not None,k)
  112|     dbs={}
  113|     for seed in SEEDS:
  114|         b=cfg["ledgers"][str(seed)]
  115|         db,pin=dense.real_stream(cfg,seed) if name=="DenseTNT" else adapter.real_stream(name,seed)
  116|         need(b["manifest"]==(f'ndpnet_{seed}.manifest.json' if name=="NDPNet" else f'densetnt_{seed}_manifest.json'),"manifest name")
  117|         need(l.digest(db.path.parent/b["manifest"])==b["manifest_sha"],"manifest")
  118|         need(b["payload"]==pin and b["checkpoint"]==db.checkpoint,"main identity")
  119|         need(b["accepted"]==identity([name,seed,pin,db.checkpoint,b["readback_sha"]]),"readback")
  120|         if name=="NDPNet":
  121|             summary=db.scan(roster,True,pin,actual_prepare=r.prepare_scene)
  122|             need(summary==(3299254,3247,b["S0_F0_sha"]),"NDP S0/F0")
  123|             need(identity([[m["id"],m["index_number"],m["lexical"]] for m in ordered])==cfg["order_sha"],"NDP order")
  124|         else:
  125|             summary=db.scan(roster,True,pin)
  126|         if name=="DenseTNT":
  127|             need(summary==(3299254,3247,b["S0_F0_sha"]),"B4 input agreement")
  128|             need(identity([[m["id"],m["index_number"],m["lexical"]] for m in ordered])==cfg["order_sha"],"B4 order")
  129|         need("calibration" not in b,"no embedded training values")
  130|         dbs[seed]=db,dict(b)
  131|     need(len({db.checkpoint for db,_ in dbs.values()})==3,"seed checkpoints")
  132|     return ordered,dbs
  133| 
  134| def prepare(m,db,model):
  135|     return r.prepare_scene(m,db.window(m),model)
  136| 
  137| def stage(name,ordered,dbs,reference):
  138|     # Common hand-off. Stop before the first provider call, even on PC.
  139|     need(tuple(dbs)==tuple(SEEDS),"seed order")
  140|     rows=0
  141|     for seed,(db,_) in dbs.items():
  142|         for m in ordered:
  143|             pack=prepare(m,db,r.MODELS[name])
  144|             reference(seed,m,pack)
  145|             rows+=len(pack[0])
  146|     return rows
  147| 
  148| def reconcile(scene,pack,y):
  149|     # Alternate reduction uses scalar Euclidean distances, physical identities and original world rows.
  150|     rows=pack[0]
  151|     need(len(rows)==len(scene["action_ade"])==len(scene["mode_ade"]),"length")
  152|     for k,(key,xy,scores,_) in enumerate(rows):
  153|         top=max(range(6),key=scores.__getitem__)
  154|         need(list(key)==scene["actions"][k] and top==scene["top1"][k],"key")
  155|         j=[math.fsum(math.hypot(a-b,c-d) for (a,c),(b,d) in zip(mode,y))*1000/30 for mode in xy]
  156|         for p,q in zip(j+[j[top],min(j)],scene["mode_ade"][k]+[scene["action_ade"][k],scene["minADE6"][k]]):
  157|             need(math.isclose(p,q,rel_tol=1e-12,abs_tol=1e-8),"independent ADE")
  158|     return len(rows)
  159| 
  160| def profiles(history,actions,targets,speeds,M):
  161|     t=np.array([r.C.speed_tier(v) for v in speeds])
  162|     a=[]; cv=[]
  163|     for h in history:
  164|         xy=h["s0_obj_trajs"][0,:,:2]; m=h["s0_obj_trajs_mask"][0]
  165|         a.append(profile.a0_tier(profile.a0_est(xy[:,0],m)))
  166|         p=profile.cv_pred(xy,m)
  167|         cv.append(np.full((30,2),np.nan) if p is None else p)
  168|     a=np.array(a)
  169|     cells=[("all",np.ones(len(a),bool))]+[("p%d"%i,t==i) for i in range(3)]
  170|     cells+=[("p%da%d"%(i,k),(t==i)&(a==k)) for i in range(3) for k in range(3)]
  171|     out=dict(training="pending",mix="unavailable",a0_missing=int((a<0).sum()))
  172|     D=draws.Draws(M)
  173|     for label,p in (("CV",cv),("top1",[s["Y"][0] for s in actions])):
  174|         for ti in (9,19,29):
  175|             error=(np.stack(p)-np.stack(targets))[:,ti,0]
  176|             for key,keep in cells:
  177|                 x=np.where(keep,error,np.nan)
  178|                 u=int(np.isfinite(x).sum())
  179|                 row={"n":u}
  180|                 if u>4:
  181|                     band,bad=draws.strict_band(draws.mean_draws(D,x,len(M))[0],"A95")
  182|                     row.update(mean_m=float(np.nanmean(x)),median_m=float(np.nanmedian(x)),A95=band,undefined=int(bad))
  183|                 out[label+"_"+str(ti+1)+"_"+key]=row
  184|     return out
  185| 
  186| def swap_paths(db,meta,m,origin,rot):
  187|     return np.asarray([(p-origin)@rot for k,p,_,_ in db.window(m) if k[0]=="R"]).reshape(-1,6,30,2)
  188| 
  189| def scoring(name,seed,ordered,db,meta,provider,short):
  190|     import policies,projected
  191|     model=r.MODELS[name]
  192|     scenes,actions,bases,targets,speeds,designs,census,history=[],[],[],[],[],[],[],[]
  193|     count=0
  194|     for m in ordered:
  195|         w=m["id"]
  196|         pack=prepare(m,db,model)
  197|         ls,lw,valid,gt=provider.read(seed,w)
  198|         need((ls,lw)==(seed,w) and valid.shape==(30,) and valid.dtype==bool,"outcome identity")
  199|         census.append([w,bool(valid.all())])
  200|         if not valid.all():continue
  201|         s,b,a,x,t=r.score_prepared(m,pack,gt,model,len(scenes))
  202|         count+=reconcile(s,pack,gt)
  203|         rows,o,rot=pack[:3]
  204|         n=len(s["slots"])-1
  205|         a["deletion6"]=np.asarray([(p-o)@rot for k,p,_,_ in rows if k[0]=="D"]).reshape(n,6,30,2)
  206|         a["replacement6"]=lambda m=m,o=o,rot=rot:swap_paths(db,meta,m,o,rot)
  207|         b["Hdelall"]=max([0.]+[b["E"]-z for z in s["action_ade"][1:n+1]])
  208|         for k in ("H","Hdel","Hcomb","Hdelall","H_nat"):
  209|             b[k+"_eligible"]=b[k] if m["outside"] else None
  210|         scenes.append(s);bases.append(b);actions.append(a);targets.append(t)
  211|         speeds.append(m["speed"]);designs.append(x);history.append(m["history"])
  212|     need(len(scenes)>4,"final support")
  213|     M=draws.build_matrix(len(scenes))
  214|     stats=r.items18.cl197_bootstrap(bases,M[:common.PREFIX_ROWS])
  215|     gate=r.items18.usability_gate(stats)
  216|     if gate["n"]<=4:gate={"n":gate["n"],"pass":False}
  217|     stats={k:v if v.get("n",5)>4 else {"n":v["n"]} for k,v in stats.items()}
  218|     report,parts,donors=r.ratios(scenes,actions,targets,speeds,seed,M,bases)
  219|     prof=profiles(history,actions,targets,speeds,M)
  220|     prof["calibration_disposition"]=meta["training_status"]
  221|     prof["training"]=meta["training_profile"]
  222|     projection=projected.seed(name,seed,scenes,actions,targets,speeds,donor_sha=donors)
  223|     for view,key in zip(model.features,VIEWS):
  224|         design=np.stack([d[view] for d in designs])
  225|         table=meta.get("calibration") if key==VIEWS[0] else None
  226|         train=r.training(table,name,seed,db.checkpoint)
  227|         result=r.fit(scenes,actions,targets,speeds,design,train)
  228|         if key==VIEWS[0]:main=design
  229|         for i,row in enumerate(scenes):
  230|             c=float(result.baseline[i]); n=float(result.totals["N6|F0"][i]); s=float(result.totals["S|F0"][i])
  231|             j=int(result.s_choice[i])
  232|             swaps=[k for k in row["actions"] if k[0]=="R"]
  233|             need(-1<=j<len(swaps) and (j>=0)==bool(result.acted["S|F0"][i]),"choice")
  234|             row[key]=dict(C_eval=c,N6=n,S=s,W4=n-c,W2=s-n,W1=s-c,W3=None if train is None else float(result.external[i]),
  235|                 S_action=swaps[j] if j>=0 else None,S_abstain=j<0,
  236|                 other_totals={k:float(v[i]) for k,v in result.totals.items() if k not in ("N6|F0","S|F0","baseline")})
  237|     extra=(policies.smoke if short else policies.run)(scenes,actions,targets,speeds,main,r.fit,history,seed=seed)
  238|     ids=[x["id"] for x in scenes]
  239|     return dict(model=name,seed=seed,census=census,scenes=scenes,summary=stats,gate=gate,placebos=report,
  240|             donor_sha=donors,projection=projection,controls=extra,profiles=prof,checked=count,
  241|             W3_status="available" if scenes[0][VIEWS[0]]["W3"] is not None else "pending",ordered_ids_sha256=common.ids_digest(ids),
  242|             fold_sha=identity([[s["id"],s["fold"]] for s in scenes]),bootstrap=dict(seed=common.MATRIX_SEED,
  243|             shape=list(M.shape),sha=draws.matrix_digest(M)),pwADE="unavailable",probability_F1="unavailable"),parts
  244| 
  245| def align(name,products):
  246|     need([p["seed"] for p in products]==list(SEEDS),"three complete")
  247|     ref=products[0]
  248|     for p in products:
  249|         need(p["model"]==name and all(p[k]==ref[k] for k in ("census","fold_sha","ordered_ids_sha256","bootstrap","binding")),"seed binding")
  250|         need([s["id"] for s in p["scenes"]]==[w for w,ok in p["census"] if ok],"joint windows")
  251|         for a,b in zip(ref["scenes"],p["scenes"]):
  252|             need(all(a[k]==b[k] for k in ("id","index","fold","slots","outside","actions")),"menu join")
  253|             for v in VIEWS:
  254|                 z=b[v]
  255|                 need(all(math.isclose(z[k],u,abs_tol=1e-9) for k,u in
  256|                     (("W4",z["N6"]-z["C_eval"]),("W2",z["S"]-z["N6"]),("W1",z["S"]-z["C_eval"]))),"paired arms")
  257| 
  258| def ws(P,M,pooled):
  259|     D=draws.Draws(M)
  260|     out={}
  261|     delta=.01*np.mean([np.mean([s["action_ade"][0] for s in p["scenes"]]) for p in P]) if pooled else None
  262|     for view in VIEWS:
  263|         out[view]={"W3":{"status":"pending"}}
  264|         fields=["C_eval","N6","S","W1","W2","W4"]
  265|         if view==VIEWS[0] and all(p["W3_status"]=="available" for p in P):fields.append("W3")
  266|         extras=list(P[0]["scenes"][0][view]["other_totals"])
  267|         for key in fields+extras:
  268|             x=np.mean([[s[view][key] if key in fields else s[view]["other_totals"][key]-s[view]["C_eval"]
  269|                        for s in p["scenes"]] for p in P],axis=0)
  270|             point=float(x.mean())
  271|             band,bad=draws.strict_band(draws.mean_draws(D,x,len(M))[0],"A95")
  272|             z=dict(point=point,A95=band,undefined=int(bad))
  273|             if key.startswith("W") and pooled and band:
  274|                 z["state"]={"jia":"A","yi":"B","bing":"C","ding":"D","wu":"E"}[r.cl253_core.state(point,*band,delta)]
  275|             out[view][key if key in fields else key+" minus C_eval"]=z
  276|     return dict(delta_mm=delta,views=out)
  277| 
  278| def average_ratios(parts):
  279|     out={}
  280|     for k in sorted(set.union(*(set(p) for p in parts))):
  281|         if not all(k in p for p in parts):
  282|             out[k]={"state":"incomplete"};continue
  283|         with np.errstate(invalid="ignore",divide="ignore"):
  284|             q=np.mean([(a/c)/(b/d) for a,c,b,d in [p[k].T for p in parts]],axis=0)
  285|         band,bad=draws.strict_band(q[1:],"A95")
  286|         out[k]=dict(point=float(q[0]) if np.isfinite(q[0]) else None,band=band,undefined=int(bad))
  287|     return out
  288| 
  289| def joint(name,products,parts):
  290|     import projected
  291|     scopes={p["scope"] for p in products}
  292|     need(scopes in ({"E9"},{"T1"}),"mixed or unknown reader origin")
  293|     role=next(iter(scopes))
  294|     align(name,products)
  295|     M=draws.build_matrix(len(products[0]["scenes"]))
  296|     need(draws.matrix_digest(M)==products[0]["bootstrap"]["sha"],"matrix")
  297|     P=[p for p in products if p["gate"]["pass"]]
  298|     n=len(P)
  299|     label="two of three registered seeds pass" if n==2 else str(n)+" of three registered seeds pass"
  300|     out=dict(model=name,gates=[p["gate"] for p in products],n_passing=n,label=label,
  301|              passing=[p["seed"] for p in P],W3="available" if P and all(p["W3_status"]=="available" for p in P) else "pending",status="archive only" if not n else "seed only" if n==1 else "joint",
  302|              scope=("K6 synthetic outcomes only. E9 is the internal plant code, not the contract truth placebo."
  303|                     if role=="E9" else "T1 original input only. A04 noise and curves separated under T1-T4. No such reads here."),
  304|              per_seed={str(p["seed"]):ws([p],M,False) for p in P})
  305|     if n>=2:
  306|         out.update(ws(P,M,True))
  307|         out["mean_of_ratios"]=average_ratios([parts[p["seed"]] for p in P])
  308|     out["_private_decomp"]=basis1308.combine(P,out,M,VIEWS[0],draws)
  309|     out["extension"]=projected.joint(name,products,matrix=M)
  310|     return out
  311| 
  312| def disclosure(out):
  313|     # Minimal export. Pair and projection packs stay internal pending specific row approval.
  314|     fields=("model","gates","n_passing","label","passing","W3","status","scope","per_seed","delta_mm","views","mean_of_ratios")
  315|     result={k:out[k] for k in fields if k in out}
  316|     def safe(x):
  317|         if isinstance(x,dict):
  318|             need(not (set(x)&{"scenes","gt","target","targets","paths","actions","Y","M6","history","residual","donor_indices","id","key","slot","S_action"}),"private")
  319|             if "n" in x and x["n"]<=4:need(set(x)<={"n","pass"},"small cell")
  320|             for v in x.values():safe(v)
  321|         if isinstance(x,list):
  322|             need(len(x)<=3,"vector")
  323|             for v in x:safe(v)
  324|     safe(result)
  325|     return result
  326| 
  327| def private(out,p,parts):
  328|     folder=out/str(p["seed"])
  329|     folder.mkdir()
  330|     rows=folder/"actions.jsonl"
  331|     with rows.open("xb") as f:
  332|         for s in p.pop("scenes"):
  333|             need(set(s)==set("id index fold slots outside winner U32 lexical actions top1 mode_ade minADE6 action_ade abstain alignment donor_indices F0-29 F0-36-weight6".split()),"scene fields")
  334|             f.write(encode(s)+b"\n")
  335|     path=folder/"components.npz"
  336|     np.savez_compressed(path,**parts)
  337|     meta=folder/"seed.json"
  338|     meta.write_bytes(encode(dict(p,rows=l.digest(rows),components=l.digest(path))))
  339|     return l.digest(meta)
  340| 
  341| def accepted(out,seed,pin,binding):
  342|     folder=out/str(seed)
  343|     path=folder/"seed.json"
  344|     need(l.digest(path)==pin,"signed seed")
  345|     p=json.loads(path.read_bytes())
  346|     rows=folder/"actions.jsonl"; comp=folder/"components.npz"
  347|     need(p["binding"]==binding and p["seed"]==seed and l.digest(rows)==p["rows"] and l.digest(comp)==p["components"],"handoff")
  348|     with rows.open("rb") as f:
  349|         p["scenes"]=[json.loads(line) for line in f]
  350|     with np.load(comp,allow_pickle=False) as z:parts=dict(z)
  351|     return p,parts
  352| 
  353| def execute(cfg,pin,runtime,out,short=False,fixture=None):
  354|     if fixture is not None:
  355|         need(cfg["scope"]=="synthetic" and pin==identity(cfg) and runtime is None and out is None,"input check")
  356|         with ExitStack() as stack:
  357|             ordered,dbs=bind(cfg,stack,fixture[0])
  358|             return stage(cfg["model"],ordered,dbs,fixture[1])
  359|     need(cfg["scope"]=="T1" and cfg["model"]=="NDPNet" and cfg.get("review_only") is False,"NDP T1 only")
  360|     # Dormant until signed activation. Never enter a reservation during CL1257.
  361|     need(cfg["scope"] in ("T1","E9") and runtime is not None and runtime.released(pin,cfg),"release required")
  362|     # runtime is a trusted external capability: verify signed manifest and per-stage evidence,
  363|     # reserve atomically once, supply per-seed context and irrevocable acceptance. No retries.
  364|     need(pin==identity(cfg) and not out.exists(),"release")
  365|     need(not short,"full budget only")
  366|     need(runtime.scope==cfg["scope"] and runtime.verify(pin,cfg) is True,"authorization")
  367|     # Resolve the existing authorized in-process table recipient before access.
  368|     import paper1309
  369|     import adapter_r3
  370|     import parent30
  371|     parent30.require_refs(cfg)
  372|     adapter_r3.before(runtime,cfg,pin)
  373|     need(runtime.verified_evidence(pin,cfg,stage="K6_pass") is True,"S5 measured evidence")
  374|     need(set(cfg["training_status"])==set(map(str,SEEDS)),"training scope")
  375|     receive=runtime.paper_summary
  376|     need(callable(receive),"same-call paper recipient")
  377|     with ExitStack() as stack:
  378|         dense=runtime.dense_binding if cfg["model"]=="DenseTNT" else None
  379|         ordered,dbs=bind(cfg,stack,dense=dense)
  380|         need(pin==identity(cfg),"binding changed")
  381|         for seed,(db,b) in dbs.items():
  382|             if cfg["model"]=="DenseTNT":
  383|                 b["calibration"]=dense.bound_table(r,cfg["train_sha"],cfg["model"],seed,db.checkpoint)
  384|             else:
  385|                 status=cfg["training_status"][str(seed)]
  386|                 need(runtime.training_disposition(pin,seed,status) is True,"training disposition")
  387|                 if status=="available":
  388|                     table=runtime.bound_table(cfg["train_sha"],cfg["model"],seed,db.checkpoint)
  389|                     need(r.training(table,cfg["model"],seed,db.checkpoint) is not None,"training mismatch")
  390|                     b["calibration"]=table
  391|                 else:
  392|                     need(status in ("pending_absent","pending_invalid"),"no dummy calibration")
  393|                     b["calibration"]=None
  394|                 b["training_status"]=status
  395|                 b["training_profile"]=adapter_r3.consume_training(runtime,pin,seed,db.checkpoint,"T1")
  396|         out.mkdir(mode=0o700)
  397|         receipts={}
  398|         for seed in SEEDS:
  399|             with runtime.reserve(pin,seed,cfg["scope"]) as source:
  400|                 need(runtime.source_matches(pin,seed,source,"signed_main") is True,"source domain")
  401|                 p,z=scoring(cfg["model"],seed,ordered,*dbs[seed],source,short)
  402|                 p.update(binding=pin,scope=cfg["scope"])
  403|                 receipts[seed]=private(out,p,z)
  404|                 runtime.accept(seed,receipts[seed])
  405|                 del p,z
  406|     products=[];parts={}
  407|     for seed in SEEDS:
  408|         p,parts[seed]=accepted(out,seed,receipts[seed],pin)
  409|         products.append(p)
  410|     j=joint(cfg["model"],products,parts)
  411|     private_decomp=j.pop("_private_decomp")
  412|     # Original seed receipts, support, independent check and paired indices have closed.
  413|     # Assemble before JSON emission. Never place the new columns in either JSON.
  414|     paper=paper1309.build(j,private_decomp)
  415|     j["receipts"]=receipts
  416|     (out/"joint.json").write_bytes(encode(j))
  417|     (out/"restricted_summary.json").write_bytes(encode(disclosure(j)))
  418|     # Acknowledge the complete authorized internal table before joint success.
  419|     need(receive(pin,paper) is True,"paper summary not consumed")
  420|     import tables29
  421|     # Preserve the signed primary handoff even if supplemental arithmetic fails.
  422|     try:
  423|         receive.side21=tables29.t1(products,j,1e-9)
  424|     except (ValueError, KeyError, TypeError, IndexError, AttributeError, ArithmeticError) as error:
  425|         receive.side21=None
  426|         receive.side21_error=type(error).__name__
  427|     j["_private_decomp"]=private_decomp
  428|     return j
````

===== 附件 C6：p01/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/r9_input.py（读本包 p01；SHA-256 421a4f0aa5c289ec986d30042499175318fc477be4772bec3e84834495271fdb；186 行）=====

````python
    1| """CL1257 R9 entry shared by PC and 241. No label provider or score function."""
    2| from pathlib import Path
    3| import json, sys, time, math, hashlib
    4| import numpy as np
    5| import primitives as r
    6| from primitives import need, sha, encode
    7| from hashlib import sha256
    8| 
    9| ROW=np.dtype([('ordinal','<u4'),('top','u1'),('xy','<f8',(6,30,2)),('scores','<f8',6)],align=False)
   10| SEEDS=r.common.SEEDS
   11| BASE=Path('<HOME>/womd_recv_v1')
   12| H=Path('<EVO>/cl1137_reader_real_inputs')
   13| CP=["acf535295ab8535c826174e8bffb4393de57e02eaf60b7c045c273d4f0ef534b","6bfadb0329ab2de0f7bb7417088b9bb65935e6c862760f9ae531cf6b12e33f8e","91260117e385fa9890dec66427989df4972b29407c3b026cec5db7ed03477d17"]
   14| def eq(test,got,want):
   15|     print(test,'observed',got,'expected',want,flush=True)
   16|     need(got==want,test)
   17| 
   18| def roster(native,cache,history,real=False,retain=False):
   19|     menu=r.roster(native,cache)
   20|     seen=set()
   21|     with history.open('rb') as f:
   22|         for line in f:
   23|             x=json.loads(line)
   24|             w=x['id']
   25|             need(w in menu and w not in seen,'history join')
   26|             seen.add(w)
   27|             m=menu[w]
   28|             h=x['history']
   29|             n,L=len(m['slots'])-1,len(m['outside'])
   30|             need((h['slot_ids'],h['cand_ids'])==(m['slots'],m['outside']),'physical order')
   31|             need(x['fold']==r.fold(w) and math.isfinite(x['speed']) and x['speed']>=0,'fold/speed')
   32|             if real:need((x['N'],x['L'],x['eligible_context'])==(n+L,L,L>0),'coverage')
   33|             m.update(context=r.finite(x['context'],(18,)),speed=x['speed'],fold=x['fold'])
   34|             if retain:m['history']=h
   35|     need(seen==set(menu),'coverage')
   36|     ordered=sorted(menu.values(),key=lambda m:m['index_number'])
   37|     folds=[[m['id'],m['fold']] for m in ordered]
   38|     if real:
   39|         eq('windows eligible actions folds',[len(ordered),sum(bool(m['outside']) for m in ordered),
   40|            sum(m['actions'] for m in ordered),len(set(v for _,v in folds))],[5858,3247,3299254,5])
   41|     print('order_sha',sha(encode([[m['id'],m['index_number'],m['lexical']] for m in ordered])),
   42|           'fold_sha',sha(encode(folds)),'fold_counts',np.bincount([f for _,f in folds]).tolist())
   43|     return menu,ordered
   44| 
   45| def key_hash(m,seed,model,checkpoint,start):
   46|     h=sha256()
   47|     for j,(_,label,used,old,new) in enumerate(r.physical(m)):
   48|         k=[m['id'],m['slots'][0],20,label,used,old,new]
   49|         if model=='NDPNet':k=[j+start,'ndpnet',seed,checkpoint]+k
   50|         h.update((json.dumps(k,separators=(',',':'))+'\n').encode())
   51|     return h.hexdigest()
   52| 
   53| def verify_seed(seed,actual,ck,expected):
   54|     need(seed==actual and ck==expected,'A5 seed/checkpoint')
   55| 
   56| def verify_size(n,rows):
   57|     need(ROW.itemsize==2933 and n==rows*2933,'A2 span')
   58| 
   59| def verify_pair(actual,manifest):
   60|     need(actual==manifest,'A1 manifest')
   61| 
   62| def block(b,m,start,name):
   63|     verify_size(len(b),m['actions'])
   64|     a=np.frombuffer(b,ROW)
   65|     need(np.array_equal(a['ordinal'],np.arange(start,start+len(a))),'A3 ordinal')
   66|     q=a['scores']
   67|     need(np.isfinite(a['xy']).all() and np.isfinite(q).all(),'A4 finite')
   68|     if name=='NDPNet':need(q.min()>=0 and q.max()<=1 and (q.sum(axis=1)>0).all(),'A4 sigmoid')
   69|     need(np.array_equal(a['top'],q.argmax(axis=1)),'A4 first max')
   70|     return a
   71| 
   72| def inputs(m,z,name):
   73|     q=z['scores']
   74|     need(np.isfinite(z['xy']).all() and np.isfinite(q).all() and int(z['top'])==int(q.argmax()),'S0 winner')
   75|     if name=='NDPNet':need(q.min()>=0 and q.max()<=1 and q.sum()>0,'S0 sigmoid')
   76|     c,s=math.cos(m['heading']),math.sin(m['heading'])
   77|     native=(z['xy']-m['origin'])@np.array([[c,-s],[s,c]])
   78|     X={v:r.finite(r.features(m,native,q,v),(29 if v=='geometry' else 36,)) for v in r.MODELS[name].features}
   79|     return native,X
   80| 
   81| class Stream:
   82|     def __init__(self,name,seed,path,checkpoint,windows):
   83|         self.name,self.seed,self.path,self.checkpoint=name,seed,path,checkpoint
   84|         self.index={w[0]:w[1:] for w in windows}
   85|         need(len(self.index)==len(windows),'A3 duplicate')
   86|     def window(self,m):
   87|         start,n,key,pin=self.index[m['id']]
   88|         with self.path.open('rb') as f:
   89|             f.seek(start*ROW.itemsize)
   90|             b=f.read(n*ROW.itemsize)
   91|         a=block(b,m,start,self.name)
   92|         need(sha(b)==pin and key_hash(m,self.seed,self.name,self.checkpoint,start)==key,'window identity')
   93|         return [(k[0],v['xy'],v['scores'],int(v['top'])) for k,v in zip(r.physical(m),a)]
   94|     def scan(self,menu,full,expected,*,actual_prepare=None):
   95|         first=0
   96|         need(list(menu)==list(self.index),'A3 file order')
   97|         verify_size(self.path.stat().st_size,sum(m['actions'] for m in menu.values()))
   98|         whole=sha256()
   99|         xh=sha256()
  100|         count=0
  101|         with self.path.open('rb') as f:
  102|             for w,m in menu.items():
  103|                 start,n,key,pin=self.index[w]
  104|                 need((start,n)==(first,m['actions']),'A3 span')
  105|                 if full:
  106|                     b=f.read(n*ROW.itemsize)
  107|                     whole.update(b)
  108|                     a=block(b,m,start,self.name)
  109|                     need(sha(b)==pin,'A3 slice')
  110|                     need(key_hash(m,self.seed,self.name,self.checkpoint,start)==key,'A3 keys')
  111|                     z=a[0]
  112|                 else:
  113|                     # DenseTNT stream bound by CL1157 plus current CL1220. Only fetch S0.
  114|                     f.seek(start*ROW.itemsize)
  115|                     z=np.frombuffer(f.read(ROW.itemsize),ROW)[0]
  116|                     need(z['ordinal']==start,'S0 ordinal')
  117|                 native,X=inputs(m,z,self.name)
  118|                 if actual_prepare is not None:
  119|                     need(full and self.name=="NDPNet","actual S0 path")
  120|                     # Reuse this validated block. No extra file access or outcome source.
  121|                     pack=[(k[0],v['xy'],v['scores'],int(v['top'])) for k,v in zip(r.physical(m),a)]
  122|                     _,_,_,actual,views=actual_prepare(m,pack,r.MODELS[self.name])
  123|                     need(actual.shape==native.shape and actual.dtype==native.dtype and
  124|                          actual.tobytes()==native.tobytes() and list(X)==list(views),"S0 path")
  125|                     for key in X:
  126|                         need(views[key].shape==X[key].shape and views[key].dtype==X[key].dtype
  127|                              and views[key].tobytes()==X[key].tobytes(),"F0 path")
  128|                 xh.update(w.encode()+native.tobytes())
  129|                 if m['outside']:
  130|                     for v in X.values():xh.update(v.tobytes())
  131|                     count+=1
  132|                 first+=n
  133|         if full:verify_pair(whole.hexdigest(),expected)
  134|         return first,count,xh.hexdigest()
  135| 
  136| def real_stream(name,seed):
  137|     root=BASE/name.lower()
  138|     i=SEEDS.index(seed)
  139|     if name=='NDPNet':
  140|         entry=json.loads((root/'LANDED_CL1169.json').read_bytes())['files'][i]
  141|         mp=root/entry['manifest']
  142|         eq('manifest',r.digest(mp),entry['manifest_sha256'])
  143|         m=json.loads(mp.read_bytes())
  144|         s=m['source']
  145|         rc=json.loads(m['origin_receipt_utf8'])
  146|         rb=json.loads(m['origin_readback_utf8'])
  147|         ck=s['checkpoint_sha256']
  148|         verify_seed(seed,m['seed'],ck,CP[i])
  149|         eq('A5 model seed checkpoint source',
  150|            [rc['model'],rc['seed'],rc['checkpoint_sha256'],rc['prediction_sha256']],
  151|            ['ndpnet',seed,CP[i],rb['sqlite_sha256']])
  152|         eq('A5 adapter/generator',[rc['adapter_sha256'],rc['action_code_sha256']],[s['adapter_sha256'],s['actions_sha256']])
  153|         need(rc['rehearsal'] is False and rb['sample'] is False and rb['result']==m['status']=='PASS','A5 readback')
  154|         eq('A5 native index',[rc['action_table_sha256'],rb['index_sha256']],['7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90']*2)
  155|         eq('A5 readback',[rb['seed'],rb['checkpoint_sha256'],rb['model'],m['model'],entry['seed']],[seed,ck,'ndpnet','ndpnet',seed])
  156|         eq('A1 file bytes sha',[m['file'],m['bytes'],m['sha256']],[entry['file'],entry['bytes'],entry['sha256']])
  157|         eq('A2 row count width windows',[m['rows'],m['row_bytes'],m['verified_windows']],[3299254,2933,5858])
  158|         wins=[(x['window_id'],x['first'],x['rows'],x['key_sha256'],x['stream_sha256']) for x in m['windows']]
  159|         pin=m['sha256']
  160|     else:
  161|         m=json.loads((root/f'densetnt_{seed}_manifest.json').read_bytes())
  162|         ck=m['source']['checkpoint_sha256']
  163|         idx=root/f'densetnt_{seed}_windows.jsonl'
  164|         wins=[(x['window_id'],x['start'],x['rows'],x['key_sha256'],x['bytes_sha256']) for x in map(json.loads,idx.read_bytes().splitlines())]
  165|         pin=m['stream_sha256']
  166|     need(m['seed']==seed and m['model']==name.lower(),'model seed')
  167|     file=root/m['file']
  168|     need(file.parent==root and file.resolve(strict=True)==file,'path')
  169|     return Stream(name,seed,file,ck,wins),pin
  170| 
  171| def run(name,seed):
  172|     import resource
  173|     t=time.perf_counter()
  174|     cpu=time.process_time()
  175|     print('BEGIN',name,seed)
  176|     st,pin=real_stream(name,seed)
  177|     menu,ordered=roster(H/'inputs/windows.jsonl',H/'inputs/indexes/cache/WINDOWS.jsonl',H/'k31_a.jsonl',True)
  178|     n,c,h=st.scan(menu,name=='NDPNet',pin)
  179|     eq('rows by index, S0, F0-29, F0-36',[n,len(menu),c,c],[3299254,5858,3247,3247])
  180|     print('S0_F0_sha',h,'checkpoint',st.checkpoint)
  181|     print('PASS',name,seed,'A1-A5 + S0/F0' if name=='NDPNet' else 'S0/F0 only',
  182|           'wall_s',round(time.perf_counter()-t,3),'cpu_s',round(time.process_time()-cpu,3),
  183|           'rss_KiB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
  184| 
  185| if __name__=='__main__':
  186|     run(sys.argv[1],int(sys.argv[2]))
````

===== 附件 C7：p01/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/primitives.py（读本包 p01；SHA-256 dc1d4e3e00c6c16630af6f109266d9063ad707f03efe3262d1db48801ecf7bbb；169 行）=====

````python
    1| """Shared R9 input primitives. Verbatim CL1084 ledger.py and reader_r2.py blocks."""
    2| import json,math
    3| from pathlib import Path
    4| from types import SimpleNamespace
    5| from dataclasses import dataclass
    6| import numpy as np
    7| import hashlib
    8| common=SimpleNamespace(SEEDS=(20261006,20261007,20261008))
    9| K=31
   10| 
   11| def need(condition, reason):
   12|     if not condition:
   13|         raise ValueError(reason)
   14| 
   15| def digest(path):
   16|     h = hashlib.sha256()
   17|     with path.open("rb") as stream:
   18|         for b in iter(lambda:stream.read(1024*1024),b""):
   19|             h.update(b)
   20|     return h.hexdigest()
   21| 
   22| def roster(native, cache):
   23|     with cache.open(encoding="utf8") as f:
   24|         c = [json.loads(x) for x in f]
   25|     by = {m["window_id"]:m for m in c}
   26|     with native.open(encoding="utf8") as f:
   27|         a = [json.loads(x) for x in f]
   28|     need(len(by)==len(c)==len(a)==len(set(x["window_id"] for x in a))>0, "coverage")
   29|     out = {}
   30|     for row in a:
   31|         w = row["window_id"]
   32|         m = by[w]
   33|         need(row["scenario_id"]==m["scenario_id"]==w and m["status"]=="cached", "cache join")
   34|         slots, outside = row["roster"],row["outside"]
   35|         n,L = len(slots)-1,len(outside)
   36|         need(K==31 and 0<=n<=K and (not L or n==K) and row["actions"]==1+2*n+K*L, "K31")
   37|         need(row["sdc_id"]==slots[0] and row["anchor"]==20 and len(set(slots+outside))==1+n+L
   38|              and all(type(i) is int for i in slots+outside), "physical identity")
   39|         need(len(row["pose"])==3 and np.isfinite(row["pose"]).all(), "pose")
   40|         idx = m["superset_index"]
   41|         need(type(idx) is int and idx>=0, "index")
   42|         out[w]=dict(id=w,index_number=idx,slots=slots,outside=outside,origin=row["pose"][:2],
   43|                     heading=row["pose"][2],actions=row["actions"])
   44|     need(len(set(x["index_number"] for x in out.values()))==len(out), "duplicate index")
   45|     for u,w in enumerate(sorted(out,key=lambda x:x.encode())):
   46|         out[w]["lexical"]=u
   47|     return out
   48| 
   49| 
   50| def physical(r):
   51|     slots, outside = r["slots"],r["outside"]
   52|     yield ("S0",-1,-1),"S0",slots,None,None
   53|     for kind in ("D","R","O"):
   54|         for i in range(1,len(slots)):
   55|             prefix=slots[:i]+slots[i+1:]
   56|             if kind=="R":
   57|                 for j,actor in enumerate(outside):
   58|                     yield (kind,i,j),f"R:{i}:{j}",prefix+[actor],slots[i],actor
   59|             elif kind=="D":
   60|                 yield (kind,i,-1),f"D:{i}",prefix,slots[i],None
   61|             else:
   62|                 yield (kind,i,-1),f"O:{i}",prefix+[slots[i]],slots[i],slots[i]
   63| 
   64| 
   65| @dataclass(frozen=True)
   66| class Model:
   67|     slots: int
   68|     adapter: str
   69|     modes: int
   70|     site: str
   71|     features: tuple
   72|     order: bool
   73|     seeds: tuple = common.SEEDS
   74| 
   75| MODELS = {"DenseTNT": Model(31,"sqlite",6,"S6",("geometry","log"),True),
   76|           "NDPNet": Model(31,"sqlite",6,"S5",("geometry","sigmoid"),True)}
   77| 
   78| def require(valid, reason):
   79|     if not valid:
   80|         raise ValueError(reason)
   81| 
   82| 
   83| def encode(obj):
   84|     return json.dumps(obj, ensure_ascii=False, sort_keys=True, allow_nan=False).encode("utf8")
   85| 
   86| 
   87| def sha(data):
   88|     return hashlib.sha256(data).hexdigest()
   89| 
   90| 
   91| def menu(slots, outside, model):
   92|     n = len(slots) - 1
   93|     require(0 <= n <= model.slots and (not outside or n == model.slots), "occupancy")
   94|     ids = slots + outside
   95|     require(len(set(ids)) == len(ids) and None not in ids, "duplicate actor")
   96|     yield "S0", -1, -1
   97|     for i in range(1, n + 1):
   98|         yield "D", i, -1
   99|     for i in range(1, n + 1):
  100|         for j in range(len(outside)):
  101|             yield "R", i, j
  102|     if model.order:
  103|         for i in range(1, n + 1):
  104|             yield "O", i, -1
  105| 
  106| 
  107| 
  108| def features(meta, paths, scores, view):
  109|     k = int(scores.argmax())
  110|     geom = np.r_[paths[k, [9, 19, 29]].ravel(), paths[:, 29].std(axis=0)]
  111|     if view != "geometry":
  112|         weights = scores.copy()
  113|         if view == "log":
  114|             weights = np.exp(weights - weights.max())
  115|         require(weights.min() >= 0 and weights.sum() > 0, "bad weights")
  116|         if view == "prob":
  117|             require(abs(weights.sum() - 1) <= 1e-6, "probability sum")
  118|         else:
  119|             weights /= weights.sum()
  120|         geom = np.r_[weights, weights[k] - np.sort(weights)[-2], geom]
  121|     length = len(meta["outside"])
  122|     require(len(meta["context"]) == 18, "context width")
  123|     return np.r_[meta["context"], (len(meta["slots"])-1 + length)/100, length/100, meta["speed"], geom]
  124| 
  125| 
  126| @dataclass(frozen=True)
  127| class Inputs:
  128|     roster: list
  129|     predictions: object
  130|     train: object
  131|     checkpoint: str
  132| 
  133| 
  134| def finite(value, shape):
  135|     a = np.array(value, dtype=float, copy=True)
  136|     require(a.shape == shape and np.isfinite(a).all(), "nonfinite or shape")
  137|     return a
  138| 
  139| 
  140| def prepare_scene(meta, rows, model):
  141|     expected = list(menu(meta["slots"], meta["outside"], model))
  142|     angle = meta["heading"] if model.adapter == "sqlite" else 0.
  143|     c, s = math.cos(angle), math.sin(angle)
  144|     rot = np.array([[c, -s], [s, c]])
  145|     origin = meta["origin"] if model.adapter == "sqlite" else np.zeros(2)
  146|     checked = []
  147|     for pos, (key, xy, scores, top) in enumerate(rows):
  148|         require(pos < len(expected) and key == expected[pos], "menu identity")
  149|         xy = finite(xy, (model.modes, 30, 2))
  150|         scores = finite(scores, (model.modes,))
  151|         require(isinstance(top, (int, np.integer)) and not isinstance(top, bool)
  152|                 and top == int(scores.argmax()), "top1")
  153|         if model.adapter == "wf":
  154|             require(scores.min() >= 0 and abs(scores.sum()-1) <= 1e-6, "probability sum")
  155|         if "sigmoid" in model.features:
  156|             require(scores.min() >= 0 and scores.max() <= 1 and scores.sum() > 0, "sigmoid")
  157|         if pos == 0:
  158|             native = (xy - origin) @ rot
  159|             X = {v: finite(features(meta, native, scores, v), (29 if v == "geometry" else 36,))
  160|                  for v in model.features}
  161|         checked.append((key, xy, scores, int(top)))
  162|     require(len(checked) == len(expected), "incomplete menu")
  163|     return checked, origin, rot, native, X
  164| 
  165| 
  166| 
  167| 
  168| def fold(key):
  169|     return int(sha(("womd-fold-v1|"+key).encode()),16)%5
````

===== 附件 C8：p01/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/adapter_r3.py（读本包 p01；SHA-256 2c6dbfd6201bcc1f7395a9c51c3aab17890478c5b14687a80f935b644d778536；82 行）=====

````python
    1| """Candidate interfaces. This file does not provision a signer or implement runtime.
    2| All proofs must come from independently authenticated bindings, never the run directory.
    3| """
    4| from math import isfinite
    5| from itertools import product
    6| import re
    7| 
    8| def need(x):
    9|     if not x:raise ValueError('unresolved scope or evidence')
   10| def digest(v):
   11|     need(isinstance(v,str) and re.fullmatch('[0-9a-f]{64}',v) is not None)
   12|     return v
   13| def before(runtime,config,pin):
   14|     need(config['model']=='NDPNet' and config['scope'] in ('E9','T1'))
   15|     need(config.get('review_only') is False and runtime.scope==config['scope'])
   16|     e=runtime.audited_inputs(digest(pin))
   17|     need(e['source']==config['source'] and e['scope']==runtime.scope)
   18|     need(e['reader']==config['code'] and e['ledger_refs']==config['ledgers'])
   19|     need(e['shared_support']==config['order_sha'] and e['bound_folds']==config['folds'])
   20|     need(e['readback_verified'] is True and e['isolation_verified'] is True)
   21|     need(e['training_status']==config['training_status'])
   22|     if runtime.scope=='T1':
   23|         need(e['environment_signoff'] is True and e['method']=='S5')
   24|         need(digest(e['k6_receipt'])==config['positive_control'])
   25|         need(e['admission_certified'] is True and e['source_kind']=='signed_main')
   26|         if 'fixed_output' in config:
   27|             # Selection is part of the independently signed config. No fallback.
   28|             import fixed_history_pc
   29|             fixed_history_pc.review(runtime,config,e,pin)
   30|         else:
   31|             need('fixed_output' not in e)
   32|             for seed,b in config['ledgers'].items():
   33|                 item=e['environment'][seed]
   34|                 need(item['checkpoint']==b['checkpoint'] and item['payload']==b['payload'])
   35|                 need(item['producer_record_verified'] is True and item['paired_environment_resolved'] is True)
   36|                 for k in ['host','gpu','build','framework','precision','layout','record_lines']:
   37|                     need(isinstance(item[k],str) and item[k].strip() not in ('','unknown','pending','unproven'))
   38|     else:
   39|         need(e['source_kind']=='synthetic_only' and e['no_truth_handle'] is True)
   40|         need(e['independent_domain'] is True and e['plan']==config['scientific_approval'])
   41|         # No trained residual arrays or training inputs in this control path.
   42|         need(set(config['training_status'].values())=={'pending_control'})
   43|     return e
   44| def compare_private(verifier,pin,seed,view,result,scenes):
   45|     # verifier must have built its own menu, folds and artificial targets before comparison.
   46|     # Compare inside the protected domain. No window artifacts cross to the scientific reader.
   47|     need(verifier.compare_fit(pin,seed,view,result,scenes) is True)
   48| def consume_training(runtime,pin,seed,checkpoint,scope):
   49|     if scope=='E9':return 'not applicable to K6'
   50|     # No substitute from correction tables. Only pre-cleared aggregates or a recorded absence.
   51|     result=runtime.training_profile_disposition(pin,seed,checkpoint)
   52|     need(result['binding']==pin and result['seed']==seed and result['checkpoint']==checkpoint)
   53|     need(result['status'] in ('pending','accepted_aggregate'))
   54|     if result['status']=='pending':return 'pending'
   55|     need(result['origin_verified'] is True and result['summary_only'] is True)
   56|     # Store the approved reference only, not the training product.
   57|     return {'accepted_profile_ref':digest(result['reference'])}
   58| def break_review(samples,background):
   59|     """Proposed disjoint reporting. This function has no success branch for a new scientific gate."""
   60|     names={'P1a','P1b','P2'}
   61|     need(set(samples)==names)
   62|     N=len(samples['P2'])
   63|     need(N in (3,19))
   64|     evidence={}
   65|     for name in sorted(names):
   66|         xs=samples[name]
   67|         need(set(xs)==set(range(1,N+1)))
   68|         values=[]
   69|         for j,z in xs.items():
   70|             need(z['same_anchor'] and z['same_support'] and z['same_null_id']==background[j]['id'])
   71|             need(z['nontrivial_vector_changes']>0 and z['shuffled_all_roles'] is True)
   72|             if name=='P2':need(z['actual_menu_selected'] is True)
   73|             k='W2' if name=='P2' else 'W4'
   74|             r=z['U']-background[j][k]
   75|             need(isfinite(r))
   76|             values.append((r,z['recovers_still'] is True))
   77|         evidence[name]=dict(max_abs=max(abs(v) for v,_ in values),
   78|                             recovers_any=any(b for _,b in values))
   79|     return evidence,'descriptive only, residual equivalence rule not signed'
   80| def complete_cells(rows):
   81|     need(set(rows)==set(product(('F0-29','F0-36-weight6'),('06','07','08','pooled'),('W4','W2'))))
   82|     return 'inventory only'
````

===== 附件 C9：p01/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/parent30.py（读本包 p01；SHA-256 25388e06669a5d84ef07cfba561617f8709fddd9a3a433f4f1178def9cb39da4；35 行）=====

````python
    1| """Passive argument assembly for the existing same_pass.k31 call. No launcher or issuer."""
    2| import json
    3| from pathlib import Path
    4| from hashlib import sha256
    5| import paper1309, receive30, receipt_args, same_pass
    6| 
    7| INPUTS = {'native': '<EVO>/cl1137_reader_real_inputs/inputs/windows.jsonl', 'roster': '7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90', 'cache': '<EVO>/cl1137_reader_real_inputs/inputs/indexes/cache/WINDOWS.jsonl', 'cache_sha': 'cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f', 'features': '<EVO>/cl1137_reader_real_inputs/k31_a.jsonl', 'features_sha': '74e266244df5e42b5fa10d1b4eca13f2cda39b37f23d7682f9bb2ae2a9609855', 'folds': '877b21fb7f5ebde8618e232bfbafcbabe9c832fac7c59075fea307a67ad1a6d4', 'order_sha': '8904d9e76b64dd2b2ff4670f7d1e4179c42ef1b40dd2efecb3276e5805e6374f', 'train_sha': '6bded4adb96276c17adfe82783b4007253efda4cb0ecec0df2b25c3ce51ed706'}
    8| REF_SHA = "72067554dda46fca45625872b91c761dcf399e37d20e67a5aa64aef33ac21776"
    9| 
   10| def require_refs(cfg):
   11|     raw = Path(__file__).with_name("ledger_refs.json").read_bytes()
   12|     if sha256(raw).hexdigest() != REF_SHA or any(cfg[k] != v for k,v in INPUTS.items()):
   13|         raise ValueError("CL1268 input binding")
   14|     refs = json.loads(raw)
   15|     if set(cfg["ledgers"]) != set(refs):
   16|         raise ValueError("CL1268 seed scope")
   17|     for s, ref in refs.items():
   18|         b = cfg["ledgers"][s]
   19|         if any(b[k] != v for k,v in ref.items()) or "calibration" in b:
   20|             raise ValueError("CL1268 per-seed receipt")
   21|     return refs
   22| 
   23| def bind(cfg,pin,runtime,out,primary,supplement):
   24|     # The owner of the runtime supplies a new PaperSummary and both private consumers.
   25|     import main
   26|     args, state = receipt_args.arguments(main,paper1309,receive30,cfg,pin,runtime,out,
   27|                                          primary,supplement,require_refs(cfg))
   28|     used = False
   29|     def handoff():
   30|         nonlocal used
   31|         if used:
   32|             raise ValueError("already handed off")
   33|         used = True
   34|         return same_pass.k31(*args)
   35|     return handoff,state
````

===== 附件 C10：p01/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/paper1309.py（读本包 p01；SHA-256 b5131c09da4522c27622458d7ff6a30297c2aaaca6f2e9625d1a5b725c65bcf2；109 行）=====

````python
    1| """Internal paper table, executed once inside the authorized K31 joint call.
    2| No data loader, file output, publication authorization or new resampling.
    3| Only the registered three-completed-seed path is covered.
    4| """
    5| from math import isfinite
    6| from typing import NamedTuple
    7| 
    8| SEEDS=(20261006,20261007,20261008)
    9| COLUMNS=(('B','C_eval'),('W3','W3'),('W4','W4'),('N6_S0','N6'),
   10|          ('W2','W2'),('W1','W1'),('S_S0','S'),('B_minus_W3','C_eval_minus_C_train'))
   11| 
   12| class Cell(NamedTuple):
   13|     field:str
   14|     point:object
   15|     a95:object
   16|     undefined:object
   17|     state:object
   18|     availability:str
   19| 
   20| class Group(NamedTuple):
   21|     group:str
   22|     members:tuple
   23|     values:tuple
   24| 
   25| class Table(NamedTuple):
   26|     model:str
   27|     label:str
   28|     passing:tuple
   29|     view:str
   30|     units:str
   31|     delta_mm:object
   32|     groups:tuple
   33| 
   34| def require(v):
   35|     if not v:raise ValueError('incomplete K31 paper handoff')
   36| 
   37| def cell(key,item,pooled):
   38|     if item is None:
   39|         require(key in ('W3','B_minus_W3'))
   40|         return Cell(key,None,None,None,None,'training unavailable')
   41|     point=float(item['point'])
   42|     require(isfinite(point))
   43|     bad=item['undefined']
   44|     require(type(bad) is int and bad>=0)
   45|     ci=item['A95']
   46|     if bad:
   47|         require(ci is None)
   48|     else:
   49|         ci=tuple(map(float,ci))
   50|         require(len(ci)==2 and all(map(isfinite,ci)) and ci[0]<=ci[1])
   51|     graded=pooled and not bad and key in ('W1','W2','W3','W4')
   52|     state=item.get('state')
   53|     require(state in ('A','B','C','D','E') if graded else state is None)
   54|     return Cell(key,point,ci,bad,state,'interval unavailable' if bad else 'available')
   55| 
   56| def build(j,private):
   57|     require(j['model'] in ('NDPNet','DenseTNT') and len(j['gates'])==3)
   58|     passing=tuple(s for s,g in zip(SEEDS,j['gates']) if g['pass'])
   59|     n=len(passing)
   60|     require(tuple(j['passing'])==passing and j['n_passing']==n)
   61|     require(set(j['per_seed'])=={str(s) for s in passing} and set(private['per'])==set(passing))
   62|     require((private['joint'] is not None)==(n>=2))
   63|     require(j['status']==('archive only' if not n else 'seed only' if n==1 else 'joint'))
   64|     groups=[]
   65|     def group(tag,members,data,source):
   66|         require(set(data)=={original for _,original in COLUMNS})
   67|         require((data['W3'] is None)==(data['C_eval_minus_C_train'] is None))
   68|         for _,key in COLUMNS:
   69|             if key=='C_eval_minus_C_train':continue
   70|             if data[key] is None:require(key=='W3' and source[key]=={'status':'pending'})
   71|             else:require(data[key]==source[key])
   72|         values=tuple(cell(k,data[v],tag=='joint') for k,v in COLUMNS)
   73|         return Group(tag,members,values)
   74|     for s in passing:
   75|         groups.append(group('seed',(s,),private['per'][s],j['per_seed'][str(s)]['views']['F0-29']))
   76|     delta=None
   77|     if n>=2:
   78|         delta=float(j['delta_mm'])
   79|         require(isfinite(delta) and delta>=0)
   80|         groups.append(group('joint',passing,private['joint'],j['views']['F0-29']))
   81|     return Table(j['model'],j['label'],passing,'F0-29','mm',delta,tuple(groups))
   82| 
   83| 
   84| class PaperSummary:
   85|     """Bind runtime.paper_summary to one instance before opening this model.
   86|     The enclosing authorized process owns table and rows until its normal teardown.
   87|     No label access, output sink, second scoring call or registry of its own.
   88|     """
   89|     def __init__(self,expected_pin,model):
   90|         require(model in ('DenseTNT','NDPNet'))
   91|         require(type(expected_pin) is str and len(expected_pin)==64)
   92|         self.pin,self.model=expected_pin,model
   93|         self.table=self.rows=None
   94| 
   95|     def __call__(self,pin,table):
   96|         require(self.table is None and pin==self.pin)
   97|         require(isinstance(table,Table) and table.model==self.model)
   98|         require(table.view=='F0-29' and table.units=='mm')
   99|         expected=[('seed',(s,)) for s in table.passing]
  100|         if len(table.passing)>=2:expected.append(('joint',table.passing))
  101|         require(expected==[(g.group,g.members) for g in table.groups])
  102|         rows=[]
  103|         for g in table.groups:
  104|             require(tuple(v.field for v in g.values)==tuple(k for k,_ in COLUMNS))
  105|             for v in g.values:
  106|                 rows.append((table.model,table.label,table.view,table.units,g.group,g.members,
  107|                              table.delta_mm if g.group=='joint' else None,*v))
  108|         self.table,self.rows=table,tuple(rows)
  109|         return True
````

===== 附件 C11：p01/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/paper23.py（读本包 p01；SHA-256 7494b89d6367200de35b0c48620ae596f7eacdc001d3b33dddb8dbf66ff3df78；88 行）=====

````python
    1| """Final internal paper projection from authorized aggregate outputs only (mm).
    2| No files, scene data, scores, fitting, gates or graph of its own. One table per line.
    3| """
    4| from math import isfinite,fsum
    5| SEEDS=(20261006,20261007,20261008)
    6| LINES={'ARM':('AutoBot','WOMD'),'Q6':('AutoBot','nuPlan'),
    7|        'WF36':('Wayformer','WOMD'),'WF-plan':('Wayformer','nuPlan'),
    8|        'MTR-F':('MTR','WOMD'),'MTR-plan':('MTR','nuPlan'),
    9|        'NDPNet':('NDPNet','WOMD'),'DenseTNT':('DenseTNT','WOMD')}
   10| HEAD=('model','dataset','member','W2_mm','net_improve_mm','net_avoid_mm',
   11|       'h_S_mm','h_N_mm','p_mm','q_mm','cost_improve_mm','cost_avoid_mm','R_mm')
   12| 
   13| def require(ok):
   14|     if not ok:raise ValueError('aggregate mismatch')
   15| def close(x,y):
   16|     require(type(x) in (int,float) and isfinite(x) and abs(x-y)<=1.e-9)
   17| def project(line,side,core):
   18|     """core is the original unrounded W2 by member tuple. Never replace its point or interval."""
   19|     name=LINES[line]
   20|     keys=list(core)
   21|     passing=tuple(key[0] for key in keys if len(key)==1)
   22|     require(passing==tuple(s for s in SEEDS if s in passing))
   23|     combine=len(passing)>=(3 if line in ('ARM','Q6','WF-plan','MTR-plan') else 2)
   24|     require(keys==[(s,) for s in passing]+([passing] if combine else []))
   25|     if side is not None:
   26|         main=side['W2_side_mm']
   27|         app=side['gain_appendix_mm']
   28|         require(len(main)==len(app)==len(keys))
   29|     rows=[]
   30|     for i,k in enumerate(keys):
   31|         d=core[k];close(d,d)
   32|         if side is None:
   33|             v=(None,)*9
   34|         else:
   35|             m,a=main[i],app[i]
   36|             require(len(m)==6 and len(a)==10)
   37|             for r in (m,a):require(r[0]==line and tuple(r[1])==k and r[2]=='mm')
   38|             close(m[3],d)
   39|             v=tuple(m[4:])+tuple(a[3:])
   40|             if any(x is None for x in v):
   41|                 require(all(x is None for x in v))
   42|             else:
   43|                 require(all(type(x) in (float,int) and isfinite(x) for x in v))
   44|                 improve,avoid,hs,hn,p,q,c1,c2,r=v
   45|                 require(min(hs,hn,p,q)>=0 and min(c1,c2)>=-1e-9)
   46|                 for x,y in ((improve+avoid,d),(avoid,hn-hs),(p-improve,c1),
   47|                             (q-avoid,c2),(r,d-hn),(r,improve-hs)):close(x,y)
   48|         rows.append(name+('mean' if len(k)>1 else str(k[0]),d)+v)
   49|     if combine:
   50|         for col in range(3,len(HEAD)):
   51|             vals=[r[col] for r in rows[:-1]]
   52|             if None in vals:require(rows[-1][col] is None)
   53|             else:close(rows[-1][col],fsum(vals)/len(vals))
   54|     return tuple(rows)
   55| 
   56| def from_side(line,side):
   57|     # CL1321 arm, WF, Q6 and future joins have already checked original points.
   58|     return project(line,side,{tuple(r[1]):r[3] for r in side['W2_side_mm']})
   59| 
   60| def existing(line,approved):
   61|     key={'Q6':'gain21_tables','WF36':'gain21_tables','MTR-plan':'gain23','ARM':None}[line]
   62|     return from_side(line,approved if key is None else approved[key])
   63| 
   64| class T1Receiver:
   65|     """Sixth argument from Dense link18.read or NDPNet PaperSummary.side21.
   66|     Put original table first. Keep output in the same authorized domain.
   67|     """
   68|     def __init__(self,pin,model,primary):
   69|         require(model in ('DenseTNT','NDPNet') and callable(primary))
   70|         self.pin,self.model,self.primary=pin,model,primary
   71|         self.used=False
   72|         self.side=None
   73|     def __call__(self,scope,pin,model,passing,rows,side):
   74|         require(not self.used and (scope,pin,model)==('T1',self.pin,self.model))
   75|         self.used=True
   76|         require(self.primary(scope,pin,model,passing,rows) is True)
   77|         w=[(tuple(r[5]),r[8]) for r in rows if r[7]=='W2']
   78|         require(all(r[0]==model and r[2:4]==('F0-29','mm') for r in rows))
   79|         require(len(dict(w))==len(w) and tuple(k[0] for k,v in w if len(k)==1)==tuple(passing))
   80|         self.side=project(model,side,dict(w))
   81|         return True
   82|     def ndp(self,sink):
   83|         require(self.model==sink.model=='NDPNet')
   84|         return self('T1',sink.pin,sink.model,sink.table.passing,sink.rows,getattr(sink,'side21',None))
   85| 
   86| def tsv(rows):
   87|     def display(x):return '' if x is None else str(x)
   88|     return '\n'.join('\t'.join(map(display,r)) for r in (HEAD,*rows))+'\n'
````

===== 附件 C12：p01/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/paper24.py（读本包 p01；SHA-256 b9b5eb2f87fa240f72e5b548955609fa4f87d93f55dd064d3b5fb947ec8f3169；56 行）=====

````python
    1| """Same-table extension. No file or experiment access. Inputs are paper23 rows."""
    2| import csv
    3| from io import StringIO
    4| from math import isfinite,fsum
    5| import paper23 as p
    6| 
    7| EXTRA=('N6_positive_mm','N6_negative_mm','N6_abs_mm','oracle_positive_mm','oracle_negative_mm')
    8| def extend(rows):
    9|     seen=set()
   10|     output=[]
   11|     for r in rows:
   12|         p.require(len(r)==len(p.HEAD) and r[:2] in p.LINES.values() and tuple(r[:3]) not in seen)
   13|         seen.add(tuple(r[:3]))
   14|         d,i,a,hs,hn,x,y,ci,ca,oracle=r[3:]
   15|         if d is not None:p.close(d,d)
   16|         p.require(d is not None or all(v is None for v in r[4:]))
   17|         # Retain primary in the absence of the four supplemental means.
   18|         if any(v is None for v in (hs,hn,x,y)):
   19|             ext=(None,)*5
   20|         else:
   21|             p.require(min(hs,hn,x,y)>=0 and all(isfinite(v) for v in (hs,hn,x,y)))
   22|             av=hn-hs
   23|             improve=d-av
   24|             for u,v in [(a,av),(i,improve),(ci,x-improve),(ca,y-av),(oracle,d-hn)]:
   25|                 if u is not None:p.close(u,v)
   26|             change=x+y
   27|             ext=(change,change-d,2*change-d,x,x-(d-hn))
   28|             p.require(all(v>=-1e-9 for v in ext))
   29|             p.close(ext[0]-ext[1],d)
   30|             p.close(ext[3]-ext[4],d-hn)
   31|         output.append(tuple(r)+ext)
   32|     return tuple(output)
   33| 
   34| def tabulate(text):
   35|     # Accept the private in-memory TSV from paper_routes23 or paper23.tsv.
   36|     stream=csv.reader(StringIO(text),delimiter='\t')
   37|     p.require(tuple(next(stream))==p.HEAD)
   38|     rows=extend(tuple(r[:3])+tuple(float(x) if x else None for x in r[3:]) for r in stream)
   39|     dst=StringIO()
   40|     w=csv.writer(dst,delimiter='\t',lineterminator='\n')
   41|     w.writerow(p.HEAD+EXTRA)
   42|     w.writerows(rows)
   43|     return dst.getvalue()
   44| 
   45| def t1(receiver):
   46|     import paper_routes23 as r
   47|     return tabulate(r.t1_table(receiver))
   48| def wf(core,supplement):
   49|     import paper_routes23 as r
   50|     return tabulate(r.wf(core,supplement))
   51| def plan(line,registered,approved):
   52|     import paper_routes23 as r
   53|     return tabulate(r.plan(line,registered,approved))
   54| def mtr_f(points,side):
   55|     import paper_routes23 as r
   56|     return tabulate(r.mtr_f(points,side))
````

===== 附件 C13：p01/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/paper29.py（读本包 p01；SHA-256 743418030a7118b3b44f916201a531bca2f808f39456aea5ae4ef37e7c400bba；113 行）=====

````python
    1| """CL1329 candidate r2. Final table with the executed-window columns appended.
    2| Takes the finished paper24 text and the separate executed rows. The 18 original columns
    3| are copied through unchanged. No file or experiment access. Supersedes ..\\paper29.py.
    4| 
    5| Carried from the read: D_A, T_off, the N6 gain against C inside executed windows,
    6| the execution count, the verified double-fallback empty-menu count and the window count.
    7| Derived here from those and from the original columns of the same row:
    8|   D_off = W2 - D_A            u = (T_off - D_off)/2      v = (T_off + D_off)/2
    9|   a_A = a + u                 b_A = b - v                R_A = R + u
   10|   absD_A = E|D| - T_off  with E|D| = 2(p+q) - W2
   11|   absY_A = E|Y| - T_off  with E|Y| = N_A_vs_C - D_off + 2 h_N
   12| """
   13| import csv
   14| from io import StringIO
   15| import paper23 as p
   16| import paper24
   17| 
   18| SIGNED = ('D_A_mm', 'T_off_mm', 'D_off_mm', 'N_A_vs_C_mm', 'u_off_mm', 'v_off_mm',
   19|           'a_A_mm', 'b_A_mm', 'R_A_mm', 'absD_A_mm', 'absY_A_mm',
   20|           'S_acted', 'empty_double_fallback', 'windows', 'D_A_status')
   21| TOL = 1e-6
   22| 
   23| 
   24| def member(k):
   25|     k = tuple(k)
   26|     return 'mean' if len(k) > 1 else str(k[0])
   27| 
   28| 
   29| def derive(r, cell):
   30|     on, t_off, borrowed, acted, empty, windows = cell
   31|     p.require(type(acted) is int and type(windows) is int and 0 <= acted <= windows)
   32|     p.require(empty is None or (type(empty) is int and 0 <= empty <= windows - acted))
   33|     p.require(r[3] != '' and t_off >= 0.)
   34|     w2 = float(r[3])
   35|     off = w2 - on
   36|     # The seed-level checks ran with the reader's own tolerance. These repeat them on
   37|     # the table values with a slack far below the reported precision.
   38|     p.require(abs(off) <= t_off + TOL)
   39|     if acted == 0:
   40|         p.require(on == 0. and borrowed == 0.)
   41|     u, v = (t_off - off) / 2, (t_off + off) / 2
   42|     rest = ('',) * 5
   43|     if all(x != '' for x in r[4:13]):
   44|         a, b, hs, hn, pp, q, c1, c2, big_r = (float(x) for x in r[4:13])
   45|         p.require(t_off <= min(2 * (pp - a) + off, 2 * q - off) + TOL)
   46|         a_on, b_on = a + u, b - v
   47|         p.require(abs(a_on + b_on - on) <= TOL)
   48|         gross = 2 * (pp + q) - w2
   49|         abs_y = borrowed - off + 2 * hn
   50|         p.require(gross - t_off >= -TOL and abs_y - t_off >= -TOL)
   51|         rest = (a_on, b_on, big_r + u, gross - t_off, abs_y - t_off)
   52|     return (on, t_off, off, borrowed, u, v) + rest + (acted, '' if empty is None else empty,
   53|                                                       windows, 'same_read')
   54| 
   55| 
   56| def join(text, line, executed, status):
   57|     stream = csv.reader(StringIO(text), delimiter='\t')
   58|     head = tuple(next(stream))
   59|     p.require(head == p.HEAD + paper24.EXTRA)
   60|     name = p.LINES[line]
   61|     by = {}
   62|     for r in (executed or ()):
   63|         p.require(len(r) == 9 and r[0] == line and r[2] == 'mm' and member(r[1]) not in by)
   64|         by[member(r[1])] = tuple(r[3:])
   65|     dst = StringIO()
   66|     w = csv.writer(dst, delimiter='\t', lineterminator='\n')
   67|     w.writerow(head + SIGNED)
   68|     reason = status if str(status).startswith('absent:') else 'absent:not supplied'
   69|     for r in stream:
   70|         p.require(len(r) == len(head) and tuple(r[:2]) == name)
   71|         cell = by.pop(r[2], None)
   72|         if cell is None or cell[0] is None:
   73|             w.writerow(tuple(r) + ('',) * (len(SIGNED) - 1) + (reason,))
   74|         else:
   75|             w.writerow(tuple(r) + derive(r, cell))
   76|     p.require(not by)
   77|     return dst.getvalue()
   78| 
   79| 
   80| def safe(text, line, side):
   81|     """Never withhold the original table because of the added columns."""
   82|     executed = None if side is None else side.get('executed_mm')
   83|     status = 'absent:no supplement' if side is None else side.get('executed_status', 'absent:not wired')
   84|     try:
   85|         return join(text, line, executed, status)
   86|     except ValueError as x:
   87|         return join(text, line, None, 'absent:' + (str(x) or 'table join'))
   88| 
   89| 
   90| def t1(receiver, side):
   91|     """DenseTNT through t1_receiver29. NDPNet through ndp_finish below: pass the
   92|     PaperSummary.side21 mapping itself, because receiver.side keeps the 13 projected
   93|     columns only and would drop the added keys."""
   94|     return safe(paper24.t1(receiver), receiver.model, side)
   95| 
   96| 
   97| def ndp_finish(runtime, receiver, consume):
   98|     """NDPNet T1. Wraps the original paper_routes23.ndp_finish unchanged and hands the
   99|     final text to consume after the primary table was received."""
  100|     import paper_routes23
  101|     sink = runtime.paper_summary
  102|     inner = paper_routes23.ndp_finish(runtime, receiver)
  103| 
  104|     def finish(model, passed, rows):
  105|         ok = inner(model, passed, rows)
  106|         if ok is True:
  107|             consume(t1(receiver, getattr(sink, 'side21', None)))
  108|         return ok
  109|     return finish
  110| 
  111| 
  112| def mtr_f(points, side):
  113|     return safe(paper24.mtr_f(points, side), 'MTR-F', side)
````

===== 附件 C14：p01/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/tables29.py（读本包 p01；SHA-256 90c58528991b51d9b8f7d821ce297c0d9af9aa1718035abbd157a677e7bf0827；67 行）=====

````python
    1| """CL1329 candidate r2 for the DenseTNT and NDPNet T1 call. Restricted projection only.
    2| Calls the original tables21.t1 unchanged, then adds two keys taken from the same
    3| aligned F0-29 rows. No file read, write, score or approval.
    4| Supersedes ..\\tables29.py (5dcc7c9e...): the flag is now checked against the original
    5| action and its legality in the scene's own menu, W4 of the same row is summed directly
    6| inside the executed windows, and T_off is carried beside D_A.
    7| """
    8| import tables21 as base
    9| import executed29 as e
   10| 
   11| VIEW = 'F0-29'
   12| 
   13| 
   14| def window(scene):
   15|     """Original flag, independent action evidence, empty-menu flag for one scene.
   16|     Returns None when the flag is absent."""
   17|     r = scene[VIEW]
   18|     f = r.get('S_abstain')
   19|     if type(f) is not bool or 'S_action' not in r:
   20|         return None
   21|     swaps = [k for k in scene['actions'] if k[0] == 'R']
   22|     chosen = r['S_action']
   23|     # The scoring program wrote the flag and the action from one choice index.
   24|     # The action must be a member of this scene's own legal replacement menu.
   25|     e.need(chosen is None or chosen in swaps, 'action outside the legal menu')
   26|     return (not f), chosen is not None, not swaps
   27| 
   28| 
   29| def executed(side, products, j, eps):
   30|     ok = tuple(j['passing'])
   31|     desc = e.described(side, ok)
   32|     per, why = {}, []
   33|     for p in products:
   34|         s = p['seed']
   35|         if s not in ok:
   36|             continue
   37|         try:
   38|             scenes = p['scenes']
   39|             n = len(scenes)
   40|             marks = [window(x) for x in scenes]
   41|             if any(m is None for m in marks):
   42|                 per[s] = None
   43|                 why.append('execution flag')
   44|                 continue
   45|             rows = [x[VIEW] for x in scenes]
   46|             v = j['per_seed'][str(s)]['views'][VIEW]
   47|             cell = e.one([r['W1'] for r in rows], [r['W4'] for r in rows], [r['W2'] for r in rows],
   48|                          [m[0] for m in marks], [m[1] for m in marks], [1. / n] * n, eps,
   49|                          empty=[m[2] for m in marks])
   50|             per[s] = e.close(cell, v['W1']['point'], v['W2']['point'], eps, desc[s])
   51|         except e.CAUGHT as x:
   52|             # Only this seed and the mean are emptied. The pooled set is not changed.
   53|             per[s] = None
   54|             why.append(str(x) or type(x).__name__)
   55|     return e.layout(j['model'], ok, per), ('same_read' if not why else 'absent:' + why[0])
   56| 
   57| 
   58| def t1(products, j, eps):
   59|     # Same original T1 call, after acceptance, before the products are discarded.
   60|     side = dict(base.t1(products, j, eps))
   61|     try:
   62|         side['executed_mm'], side['executed_status'] = executed(side, products, j, eps)
   63|     except e.CAUGHT as x:
   64|         # A defect here empties this field only. The original supplement stays as it was.
   65|         side['executed_mm'] = None
   66|         side['executed_status'] = 'absent:' + (str(x) or type(x).__name__)
   67|     return side
````

===== 附件 C15：p01/tree/cl436_womd_reader_implementation/k31_cl1027/cl1114_h/policies/policies.py（读本包 p01；SHA-256 23fa02647aa2c3fc865d7d3c90c65d8f9f347d82ad8f598907323a9829b4b455；311 行）=====

````python
    1| """CL1114 H-2 policy adapter. Arrays supplied in memory, no data readers.
    2| The caller has initialized reader_r2.dependencies(). run uses the source training budgets.
    3| smoke explicitly changes step counts on synthetic fixtures and adds separate H examples.
    4| """
    5| import hashlib
    6| import importlib.util
    7| from pathlib import Path
    8| from types import SimpleNamespace
    9| import numpy as np
   10| 
   11| 
   12| _ROOT = Path(__file__).resolve().parents[4]
   13| _LIB = _ROOT / "cl829_mtr_formal_training_entry/exec/mtr_apply_20261212/r3/code/cl162"
   14| 
   15| 
   16| def _source(name):
   17|     spec = importlib.util.spec_from_file_location("cl1114_local_" + name, _LIB / (name + ".py"))
   18|     mod = importlib.util.module_from_spec(spec)
   19|     spec.loader.exec_module(mod)
   20|     return mod
   21| 
   22| 
   23| core, fx = _source("core"), _source("features_v1")
   24| K = 31
   25| 
   26| 
   27| def check(test, why):
   28|     if not test:
   29|         raise ValueError(why)
   30| 
   31| 
   32| def avg(v):
   33|     v = np.asarray(v, float)
   34|     check(v.ndim == 1 and np.isfinite(v).all(), "nonfinite cell")
   35|     return float(v.mean()) if len(v) > 4 else None
   36| 
   37| 
   38| def report(v):
   39|     return {"n": len(v), "mean_mm": avg(v)}
   40| 
   41| 
   42| def action_map(scene):
   43|     l = len(scene["outside"])
   44|     n = len(scene["slots"]) - 1
   45|     check(0 <= n <= K and (not l or n == K), "occupancy")
   46|     expect = ([("S0", -1, -1)] + [("D", i, -1) for i in range(1, n + 1)] +
   47|               [("R", i, j) for i in range(1, n + 1) for j in range(l)] +
   48|               [("O", i, -1) for i in range(1, n + 1)])
   49|     ade = np.asarray(scene["action_ade"], float)
   50|     check(list(map(tuple, scene["actions"])) == expect and ade.shape == (len(expect),)
   51|           and np.isfinite(ade).all(), "physical order")
   52|     return ade, n, l
   53| 
   54| 
   55| def features(s, h):
   56|     l = len(s["outside"])
   57|     check(list(h["cand_ids"]) == list(s["outside"]) and list(h["slot_ids"]) == list(s["slots"]),
   58|           "history identity")
   59|     t, m, c, q = [np.asarray(h[k]) for k in
   60|                   ("s0_obj_trajs", "s0_obj_trajs_mask", "cand_obj_trajs", "cand_obj_trajs_mask")]
   61|     for a, b, n in ((t, m, K+1), (c, q, l)):
   62|         check(a.ndim == 3 and a.shape[:2] == b.shape == (n, 21) and a.shape[2] >= 35 and
   63|               b.dtype == bool and b.any(axis=1).all() and np.isfinite(a[b]).all(), "history")
   64|     fx.ego_precheck(m)
   65|     # CL162 supplies the h16/c6 and context. Do not run its candidate_ranks re-sort.
   66|     ho, hi = [np.stack([fx.h_vec(x, valid) for x, valid in zip(a, b)])
   67|               for a, b in ((t[1:], m[1:]), (c, q))]
   68|     co, ci = [np.stack([fx.c_vec(x, valid) for x, valid in zip(a, b)])
   69|               for a, b in ((t[1:], m[1:]), (c, q))]
   70|     ctx = fx.ctx_vec(t, m)
   71|     n = K + l
   72|     o, j = np.repeat(np.arange(1, K+1), l), np.tile(np.arange(l), K)
   73|     rank = np.column_stack([o/K, (K+j+1)/n, (K+j+1-o)/n, np.full(len(o), n/100), np.full(len(o), l/100)])
   74|     a, b = ho[o-1], hi[j]
   75|     d, e = co[o-1], ci[j]
   76|     x = np.column_stack([rank, a, b, b-a, abs(b-a), np.tile(ctx, (len(o), 1)), d, e, e-d, abs(e-d)])
   77|     xd = np.column_stack([np.arange(1, K+1)/K, np.full(K, n/100), np.full(K, l/100),
   78|                           ho, np.tile(ctx, (K, 1)), co])
   79|     check(x.shape == (K*l, 111) and xd.shape == (K, 43)
   80|           and np.isfinite(x).all() and np.isfinite(xd).all(), "feature axes")
   81|     cv = fx.hcv_window(t, m, c, q)
   82|     cv_row = None if cv["s_w"] is None else (cv["o_star"]-1)*l + cv["i_star"]
   83|     # CL152 boundary rule: last slot must be valid. First minimum over valid outsiders.
   84|     valid = np.flatnonzero(q[:, -1])
   85|     boundary = None
   86|     if m[K, -1] and len(valid):
   87|         dist = np.linalg.norm(c[valid, -1, :2].astype(float) - t[0, -1, :2], axis=1)
   88|         boundary = (K-1)*l + int(valid[np.argmin(dist)])
   89|     return x, xd, cv["s_w"], cv_row, boundary
   90| 
   91| 
   92| def tables(scenes, history, seed):
   93|     # Each scenario is both a singleton recording and a singleton day, giving equal weights.
   94|     n = len(scenes)
   95|     check(n == len(history) and n > 4 and seed in core.SYSTEMS and core.K == fx.K == K, "source")
   96|     ids = [s["id"] for s in scenes]
   97|     folds = np.array([s["fold"] for s in scenes])
   98|     check(len(set(ids)) == n and np.array_equal(folds, [int(hashlib.sha256(
   99|           ("womd-fold-v1|" + a).encode()).hexdigest(), 16) % 5 for a in ids]), "fold identity")
  100|     mask = np.array([bool(s["outside"]) for s in scenes])
  101|     check(set(folds[mask]) == set(range(5)), "missing eligible fold")
  102|     ii = np.arange(n)
  103|     eligible = np.array(sorted(ii[mask], key=lambda i: ids[i].encode()))
  104|     widx = np.full(n, -1)
  105|     widx[eligible] = np.arange(len(eligible))
  106|     counts = np.array([K*len(scenes[i]["outside"]) for i in eligible])
  107|     d = SimpleNamespace(n=n, day=ii, rec=ii, repl=mask, fold=folds, widx=widx, repl_eval=eligible,
  108|                         win_share=np.ones(n), day_names=ids, day_recs=[[i] for i in ii],
  109|                         rec_members=[[i] for i in ii], n_rows=counts,
  110|                         row_off=counts.cumsum()-counts, n_oi=int(counts.sum()),
  111|                         days_mask=lambda days: np.isin(ii, sorted(days)),
  112|                         fold_days=lambda a: set(ii[folds == a]))
  113|     d.hcv_s = np.full(len(eligible), np.nan)
  114|     d.hcv_row = np.full(len(eligible), -1)
  115|     d.x_oi = np.empty((d.n_oi, 111))
  116|     d.x_o = np.empty((K*len(eligible), 43))
  117|     d.row_o = np.empty(d.n_oi, int)
  118|     rg, dg = np.empty(d.n_oi), np.empty(len(d.x_o))
  119|     boundary, uniform = [], np.zeros(n)
  120|     for w, i in enumerate(eligible):
  121|         ade, _, l = action_map(scenes[i])
  122|         x, xd, score, row, b = features(scenes[i], history[i])
  123|         start = d.row_off[w]
  124|         a, z = slice(start, start+K*l), slice(w*K, (w+1)*K)
  125|         d.x_oi[a], d.x_o[z], d.row_o[a] = x, xd, np.repeat(np.arange(1, K+1), l)
  126|         if row is not None:
  127|             d.hcv_s[w], d.hcv_row[w] = score, start + row
  128|         dg[z], rg[a] = ade[0]-ade[1:K+1], ade[0]-ade[1+K:1+K+K*l]
  129|         uniform[i] = rg[a].mean()
  130|         if b is not None:
  131|             boundary.append(rg[start+b])
  132|     # The engine indexes labels by system and metric. Expose only this seed's Top-1.
  133|     class Bound:
  134|         def __init__(self, data):
  135|             self.data = data
  136| 
  137|         def __getitem__(self, key):
  138|             check(key[0] == core.SYSTEMS.index(seed) and key[1] == 0, "unbound label")
  139|             return self.data[key[2:]]
  140|     return d, {"D": Bound(rg), "Gdel": Bound(dg)}, uniform, boundary
  141| 
  142| 
  143| def first(d, lab, seed, cfg, uniform):
  144|     si = core.SYSTEMS.index(seed)
  145|     out = {"S0": dict(report(np.zeros(d.n)), acted=0, rate=0.0),
  146|            "R_swap": dict(report(uniform), acted=int(d.repl.sum()), rate=avg(d.repl))}
  147|     def add(name, acts):
  148|         cells = core.components(d, lab, si, acts)
  149|         check(not (acts.g & ~d.repl).any(), "ineligible action")
  150|         out[name] = dict(report(cells["U"]), acted=int(acts.g.sum()), rate=avg(acts.g),
  151|                          selected_mean_mm=avg(cells["U"][acts.g]),
  152|                          components_mm={k: avg(v) for k, v in cells.items() if k != "U"})
  153|     add("H_cv_zero", core.apply_threshold(d, "swap", d.hcv_s, d.hcv_row, 0., d.repl_eval))
  154|     for name in ("H_cv", "G_direct", "P_del", "G_rank"):
  155|         fits = []
  156|         x = core.nested(d, lab, si, name, cfg, fits)
  157|         add(name, x["oof"])
  158|         out[name]["fits"] = len(fits)
  159|         out[name]["outer_folds"] = len(x["selections"])
  160|         out[name]["exploratory"] = name == "G_rank"
  161|         if name == "G_direct":
  162|             add("G_direct_forced", x["forced"])
  163|     return out
  164| 
  165| def second(scenes, result):
  166|     check(len(result.s_choice) == len(scenes), "round-two support")
  167|     for i, s in enumerate(scenes):
  168|         v = s["F0-29"]
  169|         j = int(result.s_choice[i])
  170|         l = len(s["outside"])
  171|         check(-1 <= j < K*l and bool(result.acted["S|F0"][i]) == (j >= 0), "S gate")
  172|         expected = ("R", j//l+1, j % l) if j >= 0 else ()
  173|         check(tuple(v["S_action"] or ()) == expected, "S identity")
  174|         check(v["C_eval"] == result.baseline[i] and v["N6"] == result.totals["N6|F0"][i]
  175|               and v["S"] == result.totals["S|F0"][i], "round-two totals")
  176|         check((j >= 0 or v["S"] == v["C_eval"]) and (l or v["N6"] == v["C_eval"]),
  177|               "round-two abstention")
  178|     return dict(arms={k: report(v) for k, v in result.totals.items()},
  179|                 acted={k: int(v.sum()) for k, v in result.acted.items()},
  180|                 original_input=True, retest="requires identical-input repeat product")
  181| 
  182| 
  183| def paired(scenes, boundary):
  184|     # K7 uses the raw J values of the chosen actions, including when S gained after calibration.
  185|     parts = {"hindsight": [], "S": []}
  186|     orders = []
  187|     for s in scenes:
  188|         v, n, l = action_map(s)
  189|         if n:
  190|             o = v[0]-v[-n:]
  191|             orders.append([o.mean(), abs(o).mean(), o.max()])
  192|         gains = v[0]-v[1+n:1+n+n*l]
  193|         best = None
  194|         if l and gains.max() > 0:
  195|             a = min(np.flatnonzero(gains == gains.max()),
  196|                     key=lambda t: (t//l, str(s["outside"][t % l]).encode()))
  197|             best = [int(a//l+1), int(a % l)]
  198|         check(s["winner"] == best, "hindsight identity")
  199|         for name, pair in (("hindsight", best), ("S", (s["F0-29"]["S_action"] or [])[1:])):
  200|             if not pair:
  201|                 parts[name].append([0., 0., 0., 0., 0., 0.])
  202|                 continue
  203|             i, j = pair
  204|             check(1 <= i <= n and 0 <= j < l, "K7 identity")
  205|             jd, jo, jr = v[i], v[-n+i-1], v[1+n+(i-1)*l+j]
  206|             parts[name].append([1., v[0]-jr, v[0]-jo, jo-jr, jd-jr, jd-jo])
  207|     controls = {"boundary": report(boundary), "boundary_abs": report(np.abs(boundary))}
  208|     for col, name in enumerate(("order_mean", "order_absolute_mean", "order_max")):
  209|         controls[name] = report([o[col] for o in orders])
  210|     k7 = {}
  211|     names = ("J0-JR", "J0-JO", "JO-JR", "JD-JR", "JD-JO")
  212|     for name, rows in parts.items():
  213|         a = np.array(rows)
  214|         on = a[:, 0].astype(bool)
  215|         k7[name] = dict(n=len(a), selected=int(on.sum()),
  216|                         all_mm={k:avg(a[:, j]) for j,k in enumerate(names,1)},
  217|                         selected_mm={k:avg(a[on, j]) for j,k in enumerate(names,1)})
  218|     return controls, k7
  219| 
  220| 
  221| def x_summary(scenes, actions):
  222|     x = np.zeros((len(scenes), 120))
  223|     for i, (s, a) in enumerate(zip(scenes, actions)):
  224|         check(len(a["kind"]) == len(a["Y"]) and a["kind"][0] == 0, "summary axis")
  225|         offsets = a["Y"][a["kind"] == 2] - a["Y"][0]
  226|         check(offsets.shape == (K*len(s["outside"]), 30, 2), "summary coverage")
  227|         if len(offsets):
  228|             x[i] = np.r_[offsets.mean(0).ravel(), offsets.std(0).ravel()]
  229|     return x
  230| 
  231| 
  232| def matched_s(d, actions, targets, design, r):
  233|     """Hypothesis example only. Recreate N6's chosen ridge per outer fold under identical
  234|     exclusion sets. S reuses those predictions and tunes only its own lambda and gate."""
  235|     import cl298_core as C
  236|     error = np.stack([a["Y"][0] for a in actions])-np.stack(targets)
  237|     keys = C.Z.all_keys(3)
  238|     elig = {k:d.repl & ~np.isin(d.fold, sorted(k)) for k in keys}
  239|     tables_ = C.AC.correction_tables(d, error, keys, elig, True)
  240|     resid = {k:np.stack([error[i]-tables_[C.Z.resid_key(k, g)][i] for i,g in enumerate(d.fold)])
  241|              for k in keys if len(k)<=2}
  242|     out = r.baseline.copy()
  243|     params = []
  244|     for selected in r.per_fold["N6|F0"]:
  245|         a = selected["outer_fold"]
  246|         alpha = selected["chosen"]["alpha"]
  247|         scores = np.zeros((d.n, len(C.K9.LAM8)))
  248|         realized = np.zeros_like(scores)
  249|         for g in range(5):
  250|             k = C.Z.model_key(a, g)
  251|             m = elig[k]
  252|             idx = np.flatnonzero(d.repl & (d.fold == g))
  253|             q = C.Q.Ridge(design[m], resid[k][m].reshape(-1, 60), alpha)
  254|             rh = q.predict(design[idx]).reshape(-1, 30, 2)
  255|             for i, prior in zip(idx, rh):
  256|                 y, sw = actions[i]["Y"], actions[i]["kind"] == 2
  257|                 pri = C.K9.prior_stack(prior[None], C.K9.LAM8)
  258|                 sc, jj = C.score_menu(y, 0, sw, pri)
  259|                 scores[i] = sc
  260|                 realized[i] = C.K9.window_realized(y, 0, sw, resid[k][i:i+1])[0, jj]
  261|         keep = d.fold != a
  262|         tr = np.flatnonzero(keep & d.repl)
  263|         opts = []
  264|         for j, lam in enumerate(C.K9.LAM8):
  265|             for row in C.Z.grid_candidates(core, d, scores[tr, j], realized[tr, j], tr, keep):
  266|                 opts.append(dict(row, alpha=alpha, lam=lam, j=j))
  267|         best = C.K5.select_joint3(opts, core.SEL_TOL_MM)
  268|         j = best["j"]
  269|         on = (~keep) & d.repl & (scores[:, j] > best["tau"])
  270|         out[on] += realized[on, j]
  271|         params.append(a)
  272|     check(sorted(params) == list(range(5)), "hypothesis folds")
  273|     return out
  274| 
  275| 
  276| def hypothetical(d, scenes, actions, targets, speeds, design, fit, r):
  277|     x = np.column_stack([design, x_summary(scenes, actions)])
  278|     rx = fit(scenes, actions, targets, speeds, x, None)
  279|     s, sx = [matched_s(d, actions, targets, view, result) for view,result in ((design,r), (x,rx))]
  280|     n, nx = r.totals["N6|F0"], rx.totals["N6|F0"]
  281|     check(np.array_equal(r.baseline, rx.baseline) and not ((nx-n)[~d.repl]).any(), "matched support")
  282|     queries = int(d.n_oi)
  283|     return {"Next-A": report(nx-n), "Next-B": {"N6": report(n), "S": report(s), "N6_X": report(nx),
  284|              "S_X": report(sx), "interaction": report((sx-nx)-(s-n)),
  285|              "shared": "N6 alpha within view. S retunes lambda and gate.",
  286|              "queries": {"N6":0, "S":queries, "N6_X":queries, "S_X":queries}}}
  287| 
  288| 
  289| def _run(scenes, actions, targets, speeds, design, fit, history, seed, geometry_result, short):
  290|     check(len(scenes) == len(actions) == len(targets) == len(speeds) == len(history) and
  291|           np.shape(design) == (len(scenes), 29), "policy inputs")
  292|     d, lab, uniform, b = tables(scenes, history, seed)
  293|     d.v0 = np.asarray(speeds)
  294|     r = geometry_result if geometry_result is not None else fit(scenes, actions, targets, speeds, design, None)
  295|     k1 = second(scenes, r)
  296|     k2, k7 = paired(scenes, b)
  297|     cfg = core.Config(budgets=(1, 2, 3), threads=1) if short else core.Config()
  298|     result = dict(scope="PC synthetic step smoke" if short else "candidate full budgets",
  299|                   seed=int(seed), n=d.n, n_eligible=int(d.repl.sum()), training=cfg.as_dict(),
  300|                   first=first(d, lab, seed, cfg, uniform), K1=k1, K2=k2, K7=k7)
  301|     if short:
  302|         result["hypothetical_only"] = hypothetical(d, scenes, actions, targets, speeds, design, fit, r)
  303|     return result
  304| 
  305| 
  306| def run(scenes, actions, targets, speeds, design, fit, history, *, seed, geometry_result=None):
  307|     return _run(scenes, actions, targets, speeds, design, fit, history, seed, geometry_result, False)
  308| 
  309| 
  310| def smoke(scenes, actions, targets, speeds, design, fit, history, *, seed, geometry_result=None):
  311|     return _run(scenes, actions, targets, speeds, design, fit, history, seed, geometry_result, True)
````

===== 附件 C16：p01/tree/cl829_mtr_formal_training_entry/exec/mtr_apply_20261212/r3/code/cl162/core.py（读本包 p01；SHA-256 9650470ad37c7748c40030811652e6c4d6b6f3ddbe8eac18847f3b7f6b25743a；853 行）=====

````python
    1| """CL162 FREEZE CANDIDATE: policy-stage engine of POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md (3e59ed99...) P3-P6.
    2| 
    3| Data, three-level aggregation, P3 standardization, P5 training (MSE regressor for G_direct / P_del, pairwise G_rank),
    4| H_cv, the 12-point grid, the selection rule, nested evaluation and the final (B-line) procedure.
    5| Labels enter only through cl162.labels.open_label_table (synthetic marker required).
    6| """
    7| import csv
    8| import hashlib
    9| import io
   10| import json
   11| import math
   12| import os
   13| 
   14| import numpy as np
   15| 
   16| K = 31
   17| SYSTEMS = (20261006, 20261007, 20261008)
   18| METRICS = ('top1', 'pw', 'min6')
   19| BUDGETS = (1000, 3000, 10000)
   20| RHOS = (0.01, 0.02, 0.05, 0.10, 0.15, 0.25, 0.35, 0.50, 0.75, 1.00)
   21| N_GRID = 12
   22| SEL_TOL_MM = 1e-6
   23| BATCH = 8192
   24| RANK_WINDOWS, RANK_PAIRS, RANK_EPS_MM = 64, 512, 0.01
   25| N_FOLDS = 5
   26| FINAL_A = 5                     # a' = 5 for the final policy's fits
   27| LEARNED = ('G_direct', 'P_del', 'G_rank')
   28| # v1.2 (CL224, POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_04 draft v0.2): G_direct label-variant diagnostics.  'own' is the
   29| # v1.1 behaviour (regression target = the target system's own Top-1 gain); the other two replace only the regression
   30| # target of each fit (section 2); scoring, selection and every other path keep reading the original labels.
   31| LABEL_VARIANTS = ('own', 'additive', 'loso_mean')
   32| VARIANT_ID = {'additive': 'V_add', 'loso_mean': 'V_loso'}
   33| 
   34| 
   35| class FitStopped(RuntimeError):
   36|     """A fit stopped by rule (zero weight sum, non-finite loss / input); the policy's evaluation is incomplete."""
   37| 
   38| 
   39| class VariantRefused(RuntimeError):
   40|     """v1.2: a label-variant shape / action-binding / slice / finiteness check failed; the run stops (addendum 04 s2)."""
   41| 
   42| 
   43| def ukey(s):
   44|     return s.encode('utf-8')
   45| 
   46| 
   47| def sha256_bytes(b):
   48|     return hashlib.sha256(b).hexdigest()
   49| 
   50| 
   51| def sha256_file(path):
   52|     h = hashlib.sha256()
   53|     with open(path, 'rb') as f:
   54|         for chunk in iter(lambda: f.read(1 << 22), b''):
   55|             h.update(chunk)
   56|     return h.hexdigest()
   57| 
   58| 
   59| def fsum_mean(values):
   60|     values = list(values)
   61|     return math.fsum(values) / len(values)
   62| 
   63| 
   64| # ================================================================================================ data
   65| class Dev:
   66|     """Label-free dev structure: evaluation windows, replaceable windows, features, H_cv geometry."""
   67| 
   68|     def __init__(self, feat_dir, verify=True, load_x=True):
   69|         self.feat_dir = feat_dir
   70|         with open(os.path.join(feat_dir, 'MANIFEST.json'), encoding='utf-8') as f:
   71|             self.manifest = json.load(f)
   72|         if verify:
   73|             for name, ent in sorted(self.manifest.items()):
   74|                 if sha256_file(os.path.join(feat_dir, name)) != ent['sha256']:
   75|                     raise RuntimeError('feature file %s differs from MANIFEST.json' % name)
   76|         with open(os.path.join(feat_dir, 'eval_windows.csv'), newline='', encoding='utf-8') as f:
   77|             ev = list(csv.DictReader(f))
   78|         with open(os.path.join(feat_dir, 'windows_index.csv'), newline='', encoding='utf-8') as f:
   79|             wi = list(csv.DictReader(f))
   80|         self.window_id = [r['window_id'] for r in ev]
   81|         if self.window_id != sorted(self.window_id, key=ukey):
   82|             raise RuntimeError('eval_windows.csv not in window_id byte order')
   83|         self.n = len(ev)
   84|         self.day_names = sorted({r['vehicle_day'] for r in ev}, key=ukey)
   85|         self.rec_names = sorted({r['recording_id'] for r in ev}, key=ukey)
   86|         dpos = {d: j for j, d in enumerate(self.day_names)}
   87|         rpos = {r: j for j, r in enumerate(self.rec_names)}
   88|         self.day = np.array([dpos[r['vehicle_day']] for r in ev], dtype=np.int64)
   89|         self.rec = np.array([rpos[r['recording_id']] for r in ev], dtype=np.int64)
   90|         self.rec_day = np.full(len(self.rec_names), -1, dtype=np.int64)
   91|         for e in range(self.n):
   92|             if self.rec_day[self.rec[e]] not in (-1, self.day[e]):
   93|                 raise RuntimeError('recording in two vehicle-days')
   94|             self.rec_day[self.rec[e]] = self.day[e]
   95|         self.day_city = {}
   96|         self.day_fold = {}
   97|         for r in ev:
   98|             d = dpos[r['vehicle_day']]
   99|             if self.day_city.setdefault(d, r['city_stratum']) != r['city_stratum'] or \
  100|                     self.day_fold.setdefault(d, int(r['fold'])) != int(r['fold']):
  101|                 raise RuntimeError('day with two strata or folds')
  102|         self.fold = np.array([int(r['fold']) for r in ev], dtype=np.int64)
  103|         self.L = np.array([int(r['L_w']) for r in ev], dtype=np.int64)
  104|         self.repl = np.array([int(r['replaceable']) for r in ev], dtype=bool)
  105|         self.widx = np.array([int(r['widx']) for r in ev], dtype=np.int64)
  106|         self.v0 = np.array([float(r['ego_speed_t0_mps']) for r in ev], dtype=np.float64)
  107|         # recording / day membership (lists of eval indices) for the exact (fsum) aggregation
  108|         self.rec_members = [[] for _ in self.rec_names]
  109|         for e in range(self.n):
  110|             self.rec_members[self.rec[e]].append(e)
  111|         self.day_recs = [[] for _ in self.day_names]
  112|         for r in range(len(self.rec_names)):
  113|             self.day_recs[self.rec_day[r]].append(r)
  114|         n_rec_day = np.array([len(self.day_recs[d]) for d in range(len(self.day_names))], dtype=np.float64)
  115|         n_win_rec = np.array([len(m) for m in self.rec_members], dtype=np.float64)
  116|         # alpha_w: the window's share in the three-level aggregation over all dev evaluation windows
  117|         self.alpha = 1.0 / (len(self.day_names) * n_rec_day[self.day] * n_win_rec[self.rec])
  118|         # P5 window share inside a training day: 1 / (recordings of the day x evaluation windows of the recording)
  119|         self.win_share = 1.0 / (n_rec_day[self.day] * n_win_rec[self.rec])
  120|         # replaceable windows
  121|         self.n_repl = len(wi)
  122|         self.repl_eval = np.empty(self.n_repl, dtype=np.int64)
  123|         pos = {w: e for e, w in enumerate(self.window_id)}
  124|         self.row_off = np.array([int(r['row_offset']) for r in wi], dtype=np.int64)
  125|         self.n_rows = np.array([int(r['n_rows']) for r in wi], dtype=np.int64)
  126|         self.cand_off = np.array([int(r['cand_offset']) for r in wi], dtype=np.int64)
  127|         for j, r in enumerate(wi):
  128|             if int(r['widx']) != j:
  129|                 raise RuntimeError('windows_index.csv widx order')
  130|             self.repl_eval[j] = pos[r['window_id']]
  131|             if self.widx[pos[r['window_id']]] != j:
  132|                 raise RuntimeError('eval_windows widx mismatch')
  133|         self.n_oi = int(self.n_rows.sum())
  134|         self.n_o = K * self.n_repl
  135|         self.row_window = np.repeat(np.arange(self.n_repl), self.n_rows)        # widx of each x_oi row
  136|         idx = np.load(os.path.join(feat_dir, 'index_oi.npy'))
  137|         self.row_o = idx[:, 1].astype(np.int64)
  138|         self.row_i = idx[:, 2].astype(np.int64)
  139|         if not np.array_equal(idx[:, 0].astype(np.int64), self.row_window):
  140|             raise RuntimeError('index_oi.npy window column differs from windows_index.csv')
  141|         # H_cv geometry
  142|         self.m_o = np.load(os.path.join(feat_dir, 'hcv_m_o.npy'))
  143|         self.m_i = np.load(os.path.join(feat_dir, 'hcv_m_i.npy'))
  144|         self.hcv_s, self.hcv_row = self._hcv()
  145|         # E-prox per action: m(o) - m(i), NaN when either side is not scoreable
  146|         self.prox = self.m_o[self.row_window, self.row_o - 1] - self.m_i[self.cand_off[self.row_window] + self.row_i]
  147|         self.x_oi = self.x_o = None
  148|         if load_x:
  149|             self.x_oi = np.load(os.path.join(feat_dir, 'x_oi.npy'))
  150|             self.x_o = np.load(os.path.join(feat_dir, 'x_o.npy'))
  151|             if self.x_oi.shape != (self.n_oi, 111) or self.x_o.shape != (self.n_o, 43):
  152|                 raise RuntimeError('feature table shapes')
  153|             if not (np.isfinite(self.x_oi).all() and np.isfinite(self.x_o).all()):
  154|                 raise FitStopped('non-finite feature value (P3: stop)')
  155| 
  156|     def _hcv(self):
  157|         """Per replaceable window: s_w (NaN = H_cv unscoreable) and the x_oi row of (o*, i*) (-1 if unscoreable)."""
  158|         s = np.full(self.n_repl, np.nan)
  159|         row = np.full(self.n_repl, -1, dtype=np.int64)
  160|         for w in range(self.n_repl):
  161|             mo = self.m_o[w]
  162|             L = int(self.n_rows[w] // K)
  163|             mi = self.m_i[self.cand_off[w]:self.cand_off[w] + L]
  164|             so = np.flatnonzero(np.isfinite(mo))
  165|             si = np.flatnonzero(np.isfinite(mi))
  166|             if len(so) == 0 or len(si) == 0:
  167|                 continue
  168|             o = int(so[np.argmax(mo[so])])           # first maximum = smallest slot on ties
  169|             i = int(si[np.argmin(mi[si])])           # first minimum = earliest in ledger order on ties
  170|             s[w] = mo[o] - mi[i]
  171|             row[w] = self.row_off[w] + o * L + i
  172|         return s, row
  173| 
  174|     def days_mask(self, days):
  175|         """Evaluation-window mask of a set of day indices."""
  176|         return np.isin(self.day, np.asarray(sorted(days), dtype=np.int64))
  177| 
  178|     def fold_days(self, a):
  179|         return {d for d, f in self.day_fold.items() if f == a}
  180| 
  181| 
  182| # ================================================================================================ aggregation
  183| def agg3(dev, values, keep=None):
  184|     """Three-level aggregation (window -> recording -> vehicle-day, equal day weight) with exact fsum means.
  185| 
  186|     values: per evaluation window.  keep: boolean mask of the windows that enter (None = all).  A recording with no
  187|     kept window and a day with no kept recording drop out (conditional mean).  Returns
  188|     {'mean', 'day_values' {day index: value}, 'n_windows', 'n_recordings', 'n_days'}; mean is NaN when nothing is kept.
  189|     """
  190|     values = np.asarray(values, dtype=np.float64)
  191|     if keep is None:
  192|         keep = np.ones(dev.n, dtype=bool)
  193|     rec_val = {}
  194|     for r, members in enumerate(dev.rec_members):
  195|         kept = [values[e] for e in members if keep[e]]
  196|         if kept:
  197|             if not all(math.isfinite(v) for v in kept):
  198|                 raise FitStopped('non-finite window value in aggregation')
  199|             rec_val[r] = fsum_mean(kept)
  200|     day_val = {}
  201|     for d, recs in enumerate(dev.day_recs):
  202|         kept = [rec_val[r] for r in recs if r in rec_val]
  203|         if kept:
  204|             day_val[d] = fsum_mean(kept)
  205|     mean = fsum_mean(day_val.values()) if day_val else math.nan
  206|     return {'mean': mean, 'day_values': day_val, 'n_windows': int(np.sum(keep)), 'n_recordings': len(rec_val),
  207|             'n_days': len(day_val)}
  208| 
  209| 
  210| # ================================================================================================ thresholds and selection
  211| def quantile7(sorted_s, p):
  212|     """Hyndman-Fan type 7 on an ascending array (window-equal)."""
  213|     n = len(sorted_s)
  214|     if n == 1:
  215|         return float(sorted_s[0])
  216|     h = (n - 1) * p
  217|     lo = int(math.floor(h))
  218|     if lo >= n - 1:
  219|         return float(sorted_s[-1])
  220|     return float(sorted_s[lo] + (h - lo) * (sorted_s[lo + 1] - sorted_s[lo]))
  221| 
  222| 
  223| def grid_thresholds(S):
  224|     """The 12 P6 grid points for the score set S (finite scores).  Returns [(grid number 1..12, tau)].
  225|     S empty: no quantile is computed and every point is full abstention (+inf), so the selection rule ends at point 1."""
  226|     S = np.sort(np.asarray(S, dtype=np.float64))
  227|     if len(S) == 0:
  228|         return [(g, math.inf) for g in range(1, N_GRID + 1)]
  229|     out = [(1, math.inf)]
  230|     for j, rho in enumerate(RHOS):
  231|         out.append((j + 2, -math.inf if rho == 1.00 else quantile7(S, 1.0 - rho)))
  232|     out.append((12, 0.0))
  233|     return out
  234| 
  235| 
  236| def select_candidate(cands):
  237|     """cands: dicts with U, rate, T (None for H_cv -> treated as 0), grid.  P6 selection rule."""
  238|     if not cands:
  239|         raise ValueError('no candidates')
  240|     u_max = max(c['U'] for c in cands)
  241|     kept = [c for c in cands if u_max - c['U'] <= SEL_TOL_MM]
  242|     return min(kept, key=lambda c: (c['rate'], c['T'] if c['T'] is not None else 0, c['grid']))
  243| 
  244| 
  245| # ================================================================================================ policy actions
  246| class Actions:
  247|     """One policy's actions over all evaluation windows (abstention: g = 0, row = -1, o = 0)."""
  248| 
  249|     def __init__(self, dev, kind):
  250|         self.kind = kind                                   # 'swap' or 'del'
  251|         self.g = np.zeros(dev.n, dtype=bool)
  252|         self.row = np.full(dev.n, -1, dtype=np.int64)      # x_oi row of the chosen swap
  253|         self.o = np.zeros(dev.n, dtype=np.int64)           # chosen slot (swap: o of the row; del: deleted slot)
  254|         self.score = np.full(dev.n, np.nan)               # s_w (NaN: no score / not replaceable / unscoreable)
  255|         self.pred = np.full(dev.n, np.nan)                # predicted score of the chosen action (mm; MSE models)
  256|         self.tau = np.full(dev.n, np.nan)                 # threshold applied in this window
  257|         self.T = np.zeros(dev.n, dtype=np.int64)          # budget of the snapshot that scored the window (0: none)
  258| 
  259|     def digest(self):
  260|         b = io.BytesIO()
  261|         for a in (self.g.astype(np.int8), self.row, self.o):
  262|             b.write(np.ascontiguousarray(a).tobytes())
  263|         return sha256_bytes(b.getvalue())
  264| 
  265| 
  266| def window_values(dev, lab, s, acts, metric='top1'):
  267|     """U_w (zero-extended) of the actions under system index s's labels for one metric."""
  268|     mi = METRICS.index(metric)
  269|     u = np.zeros(dev.n)
  270|     on = np.flatnonzero(acts.g)
  271|     if acts.kind == 'swap':
  272|         u[on] = lab['D'][s, mi, acts.row[on]]
  273|     else:
  274|         u[on] = lab['Gdel'][s, mi, dev.widx[on] * K + acts.o[on] - 1]
  275|     return u
  276| 
  277| 
  278| def components(dev, lab, s, acts):
  279|     """P4 component arithmetic (Top-1 ADE): U, Del, F, F_excess, Del_rand (P_del), theta2 term (P_del)."""
  280|     U = window_values(dev, lab, s, acts)
  281|     on = np.flatnonzero(acts.g)
  282|     Del = np.zeros(dev.n); F = np.zeros(dev.n); Fx = np.zeros(dev.n); Dr = np.zeros(dev.n); t2 = np.zeros(dev.n)
  283|     G = lab['Gdel'][s, 0]
  284|     w = dev.widx[on]
  285|     if acts.kind == 'swap':
  286|         gdel = G[w * K + acts.o[on] - 1]
  287|         Del[on] = gdel
  288|         F[on] = U[on] - gdel
  289|         L = dev.n_rows[w] // K
  290|         start = dev.row_off[w] + (acts.o[on] - 1) * L
  291|         D = lab['D'][s, 0]
  292|         rowmean = np.array([fsum_mean(D[a:a + l]) for a, l in zip(start, L)])
  293|         Fx[on] = U[on] - rowmean
  294|         return {'U': U, 'Del': Del, 'F': F, 'F_excess': Fx}
  295|     Gw = G.reshape(-1, K)
  296|     Del[on] = U[on]
  297|     mean14 = np.array([fsum_mean(Gw[j]) for j in w])
  298|     Dr[on] = mean14
  299|     t2[on] = U[on] - mean14
  300|     return {'U': U, 'Del': Del, 'F': F, 'Del_rand': Dr, 'theta2_term': t2}
  301| 
  302| 
  303| def apply_threshold(dev, kind, scores, best, tau, eval_idx, pred=None, T=0):
  304|     """Actions for the evaluation windows `eval_idx` from per-window scores (aligned with eval_idx; NaN = no score),
  305|     the best action per window (x_oi row for swap, slot for del) and a numeric threshold: act iff s_w > tau."""
  306|     a = Actions(dev, kind)
  307|     sc = np.asarray(scores, dtype=np.float64)
  308|     act = np.isfinite(sc) & (sc > tau)
  309|     a.score[eval_idx] = sc
  310|     a.tau[eval_idx] = tau
  311|     a.T[eval_idx] = T
  312|     on = eval_idx[act]
  313|     a.g[on] = True
  314|     if kind == 'swap':
  315|         a.row[on] = best[act]
  316|         a.o[on] = dev.row_o[best[act]]
  317|     else:
  318|         a.o[on] = best[act]
  319|     if pred is not None:
  320|         a.pred[on] = pred[act]
  321|     return a
  322| 
  323| 
  324| def merge(acts_list, dev):
  325|     out = Actions(dev, acts_list[0].kind)
  326|     for a in acts_list:
  327|         m = ~np.isnan(a.tau)                               # windows this part assigned (tau may be +-inf)
  328|         for name in ('g', 'row', 'o', 'score', 'pred', 'tau', 'T'):
  329|             getattr(out, name)[m] = getattr(a, name)[m]
  330|     return out
  331| 
  332| 
  333| # ================================================================================================ training
  334| class Config:
  335|     def __init__(self, budgets=BUDGETS, batch=BATCH, rank_windows=RANK_WINDOWS, rank_pairs=RANK_PAIRS,
  336|                  clip=None, device='cpu', threads=8, score_batch=65536):
  337|         self.budgets = tuple(int(b) for b in budgets)
  338|         self.batch = int(batch)
  339|         self.rank_windows = int(rank_windows)
  340|         self.rank_pairs = int(rank_pairs)
  341|         self.clip = None if clip in (None, 'none', 'None') else float(clip)
  342|         self.device = device
  343|         self.threads = int(threads)
  344|         self.score_batch = int(score_batch)
  345| 
  346|     def as_dict(self):
  347|         return dict(budgets=list(self.budgets), batch=self.batch, rank_windows=self.rank_windows,
  348|                     rank_pairs=self.rank_pairs, clip=self.clip, device=self.device, threads=self.threads,
  349|                     score_batch=self.score_batch)
  350| 
  351| 
  352| def setup_torch(cfg):
  353|     import torch
  354|     torch.set_num_threads(cfg.threads)
  355|     torch.use_deterministic_algorithms(True)
  356|     torch.backends.cudnn.benchmark = False
  357|     torch.backends.cuda.matmul.allow_tf32 = False
  358|     torch.backends.cudnn.allow_tf32 = False
  359|     torch.set_float32_matmul_precision('highest')
  360|     return torch
  361| 
  362| 
  363| def make_net(d, init_seed):
  364|     """Q2 Ranker structure; parameters drawn on CPU from a dedicated torch generator state (init stream)."""
  365|     import torch
  366|     import torch.nn as nn
  367| 
  368|     class Ranker(nn.Module):
  369|         def __init__(self, d):
  370|             super().__init__()
  371|             self.net = nn.Sequential(nn.LayerNorm(d), nn.Linear(d, 64), nn.SiLU(), nn.Linear(64, 32), nn.SiLU(),
  372|                                      nn.Linear(32, 1))
  373| 
  374|         def forward(self, x):
  375|             return self.net(x).squeeze(-1)
  376| 
  377|     with torch.random.fork_rng(devices=[]):
  378|         torch.manual_seed(init_seed)
  379|         net = Ranker(d)
  380|     return net
  381| 
  382| 
  383| def derived_seed(s, a, b):
  384|     """P5: seed = s x 100 + 10 a' + b'."""
  385|     return int(s) * 100 + 10 * int(a) + int(b)
  386| 
  387| 
  388| def stream_seeds(seed):
  389|     """Independent streams of one fit: init (torch.manual_seed value) and sampling (numpy PCG64), both from
  390|     numpy SeedSequence([seed, stream id]) with stream ids 1 (init) and 2 (sampling)."""
  391|     init = int(np.random.SeedSequence([seed, 1]).generate_state(1, np.uint64)[0] % (2 ** 63))
  392|     samp = np.random.SeedSequence([seed, 2])
  393|     return init, samp
  394| 
  395| 
  396| class Standardizer:
  397|     def __init__(self, mean, sd, mask):
  398|         self.mean, self.sd, self.mask = mean, sd, mask
  399| 
  400|     @classmethod
  401|     def fit(cls, X, p, chunk=200000):
  402|         """P3: weights p (sum 1), float64 weighted population mean / variance over the whole training table."""
  403|         d = X.shape[1]
  404|         s1 = np.zeros(d)
  405|         for a0 in range(0, X.shape[0], chunk):
  406|             s1 += (p[a0:a0 + chunk, None] * X[a0:a0 + chunk]).sum(axis=0)
  407|         mean = s1
  408|         s2 = np.zeros(d)
  409|         for a0 in range(0, X.shape[0], chunk):
  410|             s2 += (p[a0:a0 + chunk, None] * (X[a0:a0 + chunk] - mean) ** 2).sum(axis=0)
  411|         sd = np.sqrt(s2)
  412|         mask = sd < 1e-6
  413|         return cls(mean, sd, mask)
  414| 
  415|     def transform(self, X, chunk=200000):
  416|         out = np.empty(X.shape, dtype=np.float32)
  417|         sd = np.where(self.mask, 1.0, self.sd)
  418|         for a0 in range(0, X.shape[0], chunk):
  419|             z = np.clip((np.asarray(X[a0:a0 + chunk], dtype=np.float64) - self.mean) / sd, -10.0, 10.0)
  420|             z[:, self.mask] = 0.0
  421|             out[a0:a0 + chunk] = z.astype(np.float32)
  422|         return out
  423| 
  424|     def digest(self):
  425|         return sha256_bytes(self.mean.tobytes() + self.sd.tobytes() + self.mask.astype(np.int8).tobytes())
  426| 
  427| 
  428| def weighted_draw(rng, cdf, size):
  429|     """Sampling with replacement proportional to the normalized weights: u ~ U[0, 1) from PCG64, index =
  430|     searchsorted(cdf, u * cdf[-1], side='right'), clipped to the last row."""
  431|     u = rng.random(size)
  432|     idx = np.searchsorted(cdf, u * cdf[-1], side='right')
  433|     return np.minimum(idx, len(cdf) - 1)
  434| 
  435| 
  436| class TrainTable:
  437|     """Training action table of one fit for G_direct / G_rank (x_oi rows) or P_del (x_o rows)."""
  438| 
  439|     def __init__(self, dev, lab, s, policy, train_days, variant='own'):
  440|         if variant != 'own' and policy != 'G_direct':
  441|             raise ValueError('label variants exist only for G_direct')
  442|         dm = dev.days_mask(train_days)
  443|         wins = np.sort(dev.widx[dm & dev.repl])                  # replaceable training windows, byte order
  444|         self.wins = wins
  445|         if policy == 'P_del':
  446|             rows = (wins[:, None] * K + np.arange(K)[None, :]).ravel()
  447|             self.X = dev.x_o
  448|             self.y = lab['Gdel'][s, 0, rows]
  449|             n_act = np.full(len(wins), K)
  450|         else:
  451|             rows = np.concatenate([np.arange(dev.row_off[w], dev.row_off[w] + dev.n_rows[w]) for w in wins]) \
  452|                 if len(wins) else np.zeros(0, dtype=np.int64)
  453|             self.X = dev.x_oi
  454|             if variant == 'own':
  455|                 self.y = lab['D'][s, 0, rows]
  456|             else:                                                # v1.2: only the regression target changes
  457|                 self.y = variant_target(dev, lab, s, variant, wins)
  458|             n_act = dev.n_rows[wins]
  459|         self.rows = rows.astype(np.int64)
  460|         share = dev.win_share[dev.repl_eval[wins]]
  461|         w = np.repeat(share / n_act, n_act)
  462|         tot = math.fsum(w.tolist()) if len(w) else 0.0
  463|         if not tot > 0.0:
  464|             raise FitStopped('training table weight sum is 0: the fit stops and no model is produced')
  465|         self.p = w / tot
  466|         self.n_act = n_act
  467|         self.win_p = share / math.fsum(share.tolist())            # G_rank window draw weights
  468|         self.win_start = np.concatenate([[0], np.cumsum(n_act)[:-1]]).astype(np.int64) if len(wins) else np.zeros(0, np.int64)
  469| 
  470|     def digest(self):
  471|         return sha256_bytes(self.rows.tobytes() + self.y.astype(np.float64).tobytes() + self.p.tobytes())
  472| 
  473| 
  474| def train(dev, lab, s, policy, train_days, seed, cfg, max_step, log, variant='own'):
  475|     """One fit; returns (standardizer, {T: state_dict}) for the budgets <= max_step.  Snapshots are taken right
  476|     after the T-th parameter update.  Training only up to the largest needed budget gives the same parameters at
  477|     that budget as a full 10,000-step run (same streams, same order)."""
  478|     torch = setup_torch(cfg)
  479|     import torch.nn.functional as Fn
  480|     tt = TrainTable(dev, lab, s, policy, train_days, variant)
  481|     Xtr = tt.X[tt.rows]
  482|     std = Standardizer.fit(Xtr, tt.p)
  483|     Z = std.transform(Xtr)
  484|     del Xtr
  485|     dev_t = torch.device(cfg.device)
  486|     Zt = torch.from_numpy(Z).to(dev_t)
  487|     init_seed, samp_ss = stream_seeds(seed)
  488|     rng = np.random.Generator(np.random.PCG64(samp_ss))
  489|     net = make_net(Z.shape[1], init_seed).to(dev_t)
  490|     opt = torch.optim.AdamW(net.parameters(), lr=1e-3, betas=(0.9, 0.999), eps=1e-8, weight_decay=1e-4)
  491|     snaps = {}
  492|     want = [b for b in cfg.budgets if b <= max_step]
  493|     rec = {'policy': policy, 'system': SYSTEMS[s], 'seed': seed, 'init_seed': init_seed,
  494|            'sampling_seedsequence': [seed, 2], 'train_days': [dev.day_names[d] for d in sorted(train_days)],
  495|            'train_windows': int(len(tt.wins)), 'train_rows': int(len(tt.rows)), 'train_table_sha256': tt.digest(),
  496|            'standardizer_sha256': std.digest(), 'masked_columns': [int(j) for j in np.flatnonzero(std.mask)],
  497|            'steps': int(max_step), 'snapshots': {}, 'loss_at_snapshot': {}}
  498|     if variant != 'own':
  499|         rec['label_variant'] = variant
  500|     if policy in ('G_direct', 'P_del'):
  501|         yt = torch.from_numpy((tt.y / 100.0).astype(np.float32)).to(dev_t)
  502|         cdf = np.cumsum(tt.p)
  503|         for step in range(1, max_step + 1):
  504|             idx = torch.from_numpy(weighted_draw(rng, cdf, cfg.batch)).to(dev_t)
  505|             pred = net(Zt[idx])
  506|             loss = torch.mean((pred - yt[idx]) ** 2)
  507|             opt.zero_grad(set_to_none=True)
  508|             loss.backward()
  509|             if cfg.clip is not None:
  510|                 torch.nn.utils.clip_grad_norm_(net.parameters(), cfg.clip)
  511|             opt.step()
  512|             lv = float(loss.detach())
  513|             if not math.isfinite(lv):
  514|                 raise FitStopped('non-finite training loss at step %d' % step)
  515|             if step in want:
  516|                 snaps[step] = {k: v.detach().cpu().clone() for k, v in net.state_dict().items()}
  517|                 rec['loss_at_snapshot'][str(step)] = lv
  518|     else:  # G_rank
  519|         y = tt.y
  520|         wcdf = np.cumsum(tt.win_p)
  521|         for step in range(1, max_step + 1):
  522|             picks = weighted_draw(rng, wcdf, cfg.rank_windows)
  523|             seg_rows, coef_b, tgt, pa, pb, coef_p, sgn = [], [], [], [], [], [], []
  524|             for k in picks:
  525|                 a0, n = int(tt.win_start[k]), int(tt.n_act[k])
  526|                 dv = y[a0:a0 + n]
  527|                 valid = np.abs(dv) > RANK_EPS_MM
  528|                 nv = int(valid.sum())
  529|                 ia = rng.integers(0, n, cfg.rank_pairs)
  530|                 ib = rng.integers(0, n, cfg.rank_pairs)
  531|                 dd = dv[ia] - dv[ib]
  532|                 keep = np.abs(dd) > RANK_EPS_MM
  533|                 nk = int(keep.sum())
  534|                 seg_rows.append(np.arange(a0, a0 + n))
  535|                 coef_b.append(valid / nv / cfg.rank_windows if nv else np.zeros(n))
  536|                 tgt.append((dv > 0).astype(np.float64))
  537|                 pa.append(a0 + ia)
  538|                 pb.append(a0 + ib)
  539|                 coef_p.append(keep / nk / cfg.rank_windows if nk else np.zeros(cfg.rank_pairs))
  540|                 sgn.append(np.sign(dd))
  541|             R = np.concatenate(seg_rows); A = np.concatenate(pa); B = np.concatenate(pb)
  542|             allrows = torch.from_numpy(np.concatenate([R, A, B])).to(dev_t)
  543|             sc = net(Zt[allrows])
  544|             nR, nA = len(R), len(A)
  545|             s_r, s_a, s_b = sc[:nR], sc[nR:nR + nA], sc[nR + nA:]
  546|             cb = torch.from_numpy(np.concatenate(coef_b).astype(np.float32)).to(dev_t)
  547|             tg = torch.from_numpy(np.concatenate(tgt).astype(np.float32)).to(dev_t)
  548|             cp = torch.from_numpy(np.concatenate(coef_p).astype(np.float32)).to(dev_t)
  549|             sg = torch.from_numpy(np.concatenate(sgn).astype(np.float32)).to(dev_t)
  550|             bce = Fn.binary_cross_entropy_with_logits(s_r, tg, reduction='none')
  551|             loss = 2.0 * torch.sum(cb * bce) + torch.sum(cp * Fn.softplus(-sg * (s_a - s_b)))
  552|             opt.zero_grad(set_to_none=True)
  553|             loss.backward()
  554|             if cfg.clip is not None:
  555|                 torch.nn.utils.clip_grad_norm_(net.parameters(), cfg.clip)
  556|             opt.step()
  557|             lv = float(loss.detach())
  558|             if not math.isfinite(lv):
  559|                 raise FitStopped('non-finite training loss at step %d' % step)
  560|             if step in want:
  561|                 snaps[step] = {k: v.detach().cpu().clone() for k, v in net.state_dict().items()}
  562|                 rec['loss_at_snapshot'][str(step)] = lv
  563|     for T, sd in snaps.items():
  564|         b = io.BytesIO()
  565|         for k in sorted(sd):
  566|             b.write(k.encode() + b'\0' + sd[k].numpy().tobytes())
  567|         rec['snapshots'][str(T)] = sha256_bytes(b.getvalue())
  568|     log.append(rec)
  569|     return std, snaps, net
  570| 
  571| 
  572| def predict(dev, cfg, policy, std, state, net, rows):
  573|     """Scores of x_oi rows (G_direct, G_rank) or x_o rows (P_del) with one snapshot; mm (x100) for MSE models,
  574|     raw for G_rank.  float32 forward, returned as float64."""
  575|     import torch
  576|     X = dev.x_o if policy == 'P_del' else dev.x_oi
  577|     net.load_state_dict(state)
  578|     net.eval()
  579|     dev_t = torch.device(cfg.device)
  580|     out = np.empty(len(rows), dtype=np.float64)
  581|     with torch.inference_mode():
  582|         for a0 in range(0, len(rows), cfg.score_batch):
  583|             z = std.transform(X[rows[a0:a0 + cfg.score_batch]])
  584|             out[a0:a0 + cfg.score_batch] = net(torch.from_numpy(z).to(dev_t)).double().cpu().numpy()
  585|     net.train()
  586|     if not np.isfinite(out).all():
  587|         raise FitStopped('non-finite prediction')
  588|     return out * 100.0 if policy in ('G_direct', 'P_del') else out
  589| 
  590| 
  591| def window_scores(dev, policy, wins, preds):
  592|     """Per replaceable window (wins = widx array): s_w = max prediction and the first maximizing action in ledger
  593|     order (x_oi row for swaps, slot 1..14 for deletions).  preds aligned with the concatenated rows of wins."""
  594|     s = np.empty(len(wins)); best = np.empty(len(wins), dtype=np.int64); pbest = np.empty(len(wins))
  595|     off = 0
  596|     for j, w in enumerate(wins):
  597|         n = K if policy == 'P_del' else int(dev.n_rows[w])
  598|         seg = preds[off:off + n]
  599|         k = int(np.argmax(seg))
  600|         s[j] = seg[k]
  601|         pbest[j] = seg[k]
  602|         best[j] = (k + 1) if policy == 'P_del' else int(dev.row_off[w]) + k
  603|         off += n
  604|     return s, best, pbest
  605| 
  606| 
  607| def rows_of(dev, policy, wins):
  608|     if policy == 'P_del':
  609|         return (np.asarray(wins)[:, None] * K + np.arange(K)[None, :]).ravel()
  610|     return np.concatenate([np.arange(dev.row_off[w], dev.row_off[w] + dev.n_rows[w]) for w in wins]) \
  611|         if len(wins) else np.zeros(0, dtype=np.int64)
  612| 
  613| 
  614| # ================================================================================================ candidates
  615| def candidate_table(dev, lab, s, kind, train_days, scored):
  616|     """All P6 candidates on the training days.  scored: {T: (eval_idx, s_w, best, pred)} with T = None for H_cv.
  617|     The score set S of a T is the finite held-out scores; U and the action rate are zero-extended day-equal means
  618|     over every evaluation window of the training days."""
  619|     keep = dev.days_mask(train_days)
  620|     rows = []
  621|     for T in sorted(scored, key=lambda t: -1 if t is None else t):
  622|         eidx, sc, best, pred = scored[T]
  623|         S = sc[np.isfinite(sc)]
  624|         for grid, tau in grid_thresholds(S):
  625|             acts = apply_threshold(dev, kind, sc, best, tau, eidx, pred)
  626|             u = window_values(dev, lab, s, acts)
  627|             U = agg3(dev, u, keep)
  628|             R = agg3(dev, acts.g.astype(np.float64), keep)
  629|             rows.append({'T': T, 'grid': grid, 'tau': tau, 'U': U['mean'], 'rate': R['mean'],
  630|                          'acted': int(np.sum(acts.g & keep)), 'S_size': int(len(S))})
  631|     return rows
  632| 
  633| 
  634| def fit_and_score(dev, lab, s, policy, fit_days, score_wins, seed, cfg, budgets, log, keep_preds=False, variant='own'):
  635|     std, snaps, net = train(dev, lab, s, policy, fit_days, seed, cfg, max(budgets), log, variant)
  636|     rows = rows_of(dev, policy, score_wins)
  637|     out = {}
  638|     for T in budgets:
  639|         p = predict(dev, cfg, policy, std, snaps[T], net, rows)
  640|         sc, best, pb = window_scores(dev, policy, score_wins, p)
  641|         out[T] = (sc, best, pb, p if keep_preds else None)
  642|     return out, std, snaps
  643| 
  644| 
  645| def kind_of(policy):
  646|     return 'del' if policy == 'P_del' else 'swap'
  647| 
  648| 
  649| def hcv_scored(dev, wins):
  650|     eidx = dev.repl_eval[wins]
  651|     return eidx, dev.hcv_s[wins], dev.hcv_row[wins]
  652| 
  653| 
  654| def nested(dev, lab, s, policy, cfg, log, variant='own'):
  655|     """P6 nested evaluation for one system and policy.  Returns OOF actions (all 2,915 windows), forced-action
  656|     diagnostic actions (G_direct), per-fold selections and the E-sel score vector (G_direct).
  657|     v1.2: variant != 'own' (G_direct only) replaces the regression target of every fit (inner and outer) and nothing
  658|     else: candidate scoring, the selection of (T*, tau*) and the actions read the original labels `lab`; no forced
  659|     actions and no E-sel vector are produced (addendum 04 s1)."""
  660|     if variant not in LABEL_VARIANTS:
  661|         raise ValueError('unknown label variant %r' % variant)
  662|     diag = variant != 'own'
  663|     if diag and policy != 'G_direct':
  664|         raise ValueError('label variants exist only for G_direct')
  665|     si = s
  666|     sysv = SYSTEMS[si]
  667|     kind = kind_of(policy)
  668|     parts, forced_parts, selections = [], [], []
  669|     esel = np.full(dev.n_oi, np.nan) if policy == 'G_direct' and not diag else None
  670|     for a in range(N_FOLDS):
  671|         train_days = set(range(len(dev.day_names))) - dev.fold_days(a)
  672|         test_wins = np.sort(dev.widx[dev.days_mask(dev.fold_days(a)) & dev.repl])
  673|         test_eidx = dev.repl_eval[test_wins]
  674|         if policy == 'H_cv':
  675|             tr_wins = np.sort(dev.widx[dev.days_mask(train_days) & dev.repl])
  676|             e, sc, best = hcv_scored(dev, tr_wins)
  677|             cands = candidate_table(dev, lab, si, kind, train_days, {None: (e, sc, best, None)})
  678|             ch = select_candidate(cands)
  679|             e2, sc2, best2 = hcv_scored(dev, test_wins)
  680|             parts.append(apply_threshold(dev, kind, sc2, best2, ch['tau'], e2))
  681|             selections.append({'outer_fold': a, 'chosen': ch, 'candidates': cands})
  682|             continue
  683|         scored = {T: ([], [], [], []) for T in cfg.budgets}
  684|         for b in range(N_FOLDS):
  685|             if b == a:
  686|                 continue
  687|             fit_days = train_days - dev.fold_days(b)
  688|             wins_b = np.sort(dev.widx[dev.days_mask(dev.fold_days(b)) & dev.repl])
  689|             res, _, _ = fit_and_score(dev, lab, si, policy, fit_days, wins_b, derived_seed(sysv, a, b), cfg,
  690|                                       cfg.budgets, log, variant=variant)
  691|             for T in cfg.budgets:
  692|                 sc, best, pb, _ = res[T]
  693|                 scored[T][0].append(dev.repl_eval[wins_b]); scored[T][1].append(sc)
  694|                 scored[T][2].append(best); scored[T][3].append(pb)
  695|         scored = {T: tuple(np.concatenate(v) for v in vals) for T, vals in scored.items()}
  696|         cands = candidate_table(dev, lab, si, kind, train_days, scored)
  697|         ch = select_candidate(cands)
  698|         res, std, snaps = fit_and_score(dev, lab, si, policy, train_days, test_wins, derived_seed(sysv, a, 5), cfg,
  699|                                         (ch['T'],), log, keep_preds=(policy == 'G_direct' and not diag),
  700|                                         variant=variant)
  701|         sc, best, pb, p = res[ch['T']]
  702|         parts.append(apply_threshold(dev, kind, sc, best, ch['tau'], test_eidx,
  703|                                      pred=pb if policy != 'G_rank' else None, T=ch['T']))
  704|         if policy == 'G_direct' and not diag:
  705|             forced_parts.append(apply_threshold(dev, kind, sc, best, -math.inf, test_eidx, pred=pb, T=ch['T']))
  706|             esel[rows_of(dev, policy, test_wins)] = p
  707|         selections.append({'outer_fold': a, 'chosen': ch, 'candidates': cands,
  708|                            'outer_seed': derived_seed(sysv, a, 5)})
  709|     out = {'oof': merge(parts, dev), 'selections': selections}
  710|     if diag:
  711|         out['label_variant'] = variant
  712|     elif policy == 'G_direct':
  713|         out['forced'] = merge(forced_parts, dev)
  714|         out['esel'] = esel
  715|     return out
  716| 
  717| 
  718| # ================================================================================================ v1.2 label variants
  719| def variant_target(dev, lab, s, variant, wins):
  720|     """Addendum 04 v0.2 s2: float64 regression target (mm) of the G_direct training rows of the windows `wins`
  721|     (training windows of one fit, byte order), aligned with TrainTable.rows.  Reads only these windows' labels.
  722| 
  723|     additive: per window, the full 14 x L_w Top-1 table M (row r = row_offset[w] + (o-1) L_w + i) is replaced by its
  724|       cell-equal least-squares additive fit  M^_oi = mean_i(M_oi) + mean_o(M_oi) - mean(M)  (math.fsum means);
  725|       L_w = 1 copies the window's labels unchanged.
  726|     loso_mean: D[s', 0, r] and D[s'', 0, r] of the two other systems (table order), (a + b) / 2 in float64.
  727|     The caller (train) applies v1.1's / 100 and float32 conversion unchanged."""
  728|     D = lab['D']
  729|     parts = []
  730|     if variant == 'loso_mean':
  731|         s1, s2 = [x for x in range(len(SYSTEMS)) if x != s]
  732|     for w in wins:
  733|         a, n = int(dev.row_off[w]), int(dev.n_rows[w])
  734|         L = n // K
  735|         if variant == 'additive':
  736|             M = np.asarray(D[s, 0, a:a + n], dtype=np.float64).reshape(K, L)
  737|             if L == 1:
  738|                 parts.append(M.reshape(-1).copy())
  739|                 continue
  740|             mu = math.fsum(M.reshape(-1).tolist()) / n
  741|             row = np.array([math.fsum(M[o].tolist()) / L for o in range(K)])        # mean over i for each o
  742|             col = np.array([math.fsum(M[:, i].tolist()) / K for i in range(L)])     # mean over o for each i
  743|             parts.append((row[:, None] + col[None, :] - mu).reshape(-1))
  744|         elif variant == 'loso_mean':
  745|             x1 = np.asarray(D[s1, 0, a:a + n], dtype=np.float64)
  746|             x2 = np.asarray(D[s2, 0, a:a + n], dtype=np.float64)
  747|             parts.append((x1 + x2) / 2.0)
  748|         else:
  749|             raise ValueError('unknown label variant %r' % variant)
  750|     y = np.concatenate(parts) if parts else np.zeros(0, dtype=np.float64)
  751|     if not np.isfinite(y).all():
  752|         raise VariantRefused('non-finite label-variant target')
  753|     return y
  754| 
  755| 
  756| def variant_binding_check(dev, lab, variant):
  757|     """Addendum 04 v0.2 s2 checks, run once before any diagnostic fit; any failure raises VariantRefused (stop).
  758|     shape: D is (3 systems, 3 metrics, n_oi) float64.  action binding: every x_oi row r of window w carries
  759|     index_oi (w, o, i) with r = row_offset[w] + (o-1) L_w + i, o = 1..14, i = 0..L_w-1 (the common feature / action
  760|     index the table is bound to through its feature binding).  system order / slices (loso_mean): a real table's
  761|     slices name (20261006, 20261007, 20261008) in table order and each system's D equals its bound slice SHA
  762|     (np.save bytes, as cl162.labels); a synthetic table's header lists that system order.  finiteness: Top-1 of all
  763|     three systems.  The table's own unlock and SHA checks (cl162.labels.open_label_table) are unchanged."""
  764|     if variant not in LABEL_VARIANTS or variant == 'own':
  765|         raise ValueError('not a label variant: %r' % variant)
  766|     D = lab['D']
  767|     if not (isinstance(D, np.ndarray) and D.dtype == np.float64 and D.ndim == 3 and
  768|             D.shape == (len(SYSTEMS), len(METRICS), dev.n_oi)):
  769|         raise VariantRefused('D shape / dtype %s %s, need (3, 3, %d) float64'
  770|                              % (getattr(D, 'shape', None), getattr(D, 'dtype', None), dev.n_oi))
  771|     for w in range(dev.n_repl):
  772|         a, n = int(dev.row_off[w]), int(dev.n_rows[w])
  773|         L = n // K
  774|         if n != K * L or L < 1:
  775|             raise VariantRefused('window %d: n_rows %d is not 14 x L_w' % (w, n))
  776|         if not (np.array_equal(dev.row_window[a:a + n], np.full(n, w)) and
  777|                 np.array_equal(dev.row_o[a:a + n], np.repeat(np.arange(1, K + 1), L)) and
  778|                 np.array_equal(dev.row_i[a:a + n], np.tile(np.arange(L), K))):
  779|             raise VariantRefused('window %d: index_oi rows differ from r = row_offset + (o-1) L_w + i' % w)
  780|     if variant == 'loso_mean':
  781|         hdr = lab.get('header') or {}
  782|         sl = hdr.get('slices')
  783|         if sl is not None:
  784|             if not isinstance(sl, list) or len(sl) != len(SYSTEMS):
  785|                 raise VariantRefused('real table does not bind three system slices')
  786|             for k, ent in enumerate(sl):
  787|                 if not isinstance(ent, dict) or ent.get('system') != SYSTEMS[k]:
  788|                     raise VariantRefused('slice %d does not name system %d' % (k, SYSTEMS[k]))
  789|                 b = io.BytesIO()
  790|                 np.save(b, np.ascontiguousarray(D[k]), allow_pickle=False)
  791|                 if sha256_bytes(b.getvalue()) != (ent.get('arrays') or {}).get('D'):
  792|                     raise VariantRefused('system %d: D differs from its bound slice SHA (action binding)' % SYSTEMS[k])
  793|         elif list(hdr.get('systems') or []) != list(SYSTEMS):
  794|             raise VariantRefused('label header system order %r, need %r' % (hdr.get('systems'), list(SYSTEMS)))
  795|     for k in range(len(SYSTEMS)):
  796|         if not np.isfinite(D[k, 0]).all():
  797|             raise VariantRefused('non-finite Top-1 label of system %d' % SYSTEMS[k])
  798|     return True
  799| 
  800| 
  801| def final_policy(dev, lab, s, policy, cfg, log, out_dir=None):
  802|     """B line: five-fold held-out scores on all 40 days select (T*, tau*); refit on 40 days (a' = 5, b' = 5)."""
  803|     sysv = SYSTEMS[s]
  804|     kind = kind_of(policy)
  805|     all_days = set(range(len(dev.day_names)))
  806|     if policy == 'H_cv':
  807|         wins = np.sort(dev.widx[dev.repl])
  808|         e, sc, best = hcv_scored(dev, wins)
  809|         cands = candidate_table(dev, lab, s, kind, all_days, {None: (e, sc, best, None)})
  810|         ch = select_candidate(cands)
  811|         return {'chosen': ch, 'candidates': cands, 'selected_not_nested_U': ch['U']}
  812|     scored = {T: ([], [], [], []) for T in cfg.budgets}
  813|     for b in range(N_FOLDS):
  814|         fit_days = all_days - dev.fold_days(b)
  815|         wins_b = np.sort(dev.widx[dev.days_mask(dev.fold_days(b)) & dev.repl])
  816|         res, _, _ = fit_and_score(dev, lab, s, policy, fit_days, wins_b, derived_seed(sysv, FINAL_A, b), cfg,
  817|                                   cfg.budgets, log)
  818|         for T in cfg.budgets:
  819|             sc, best, pb, _ = res[T]
  820|             scored[T][0].append(dev.repl_eval[wins_b]); scored[T][1].append(sc)
  821|             scored[T][2].append(best); scored[T][3].append(pb)
  822|     scored = {T: tuple(np.concatenate(v) for v in vals) for T, vals in scored.items()}
  823|     cands = candidate_table(dev, lab, s, kind, all_days, scored)
  824|     ch = select_candidate(cands)
  825|     std, snaps, net = train(dev, lab, s, policy, all_days, derived_seed(sysv, FINAL_A, 5), cfg, ch['T'], log)
  826|     out = {'chosen': ch, 'candidates': cands, 'selected_not_nested_U': ch['U'],
  827|            'final_seed': derived_seed(sysv, FINAL_A, 5), 'standardizer_sha256': std.digest()}
  828|     if out_dir is not None:
  829|         os.makedirs(out_dir, exist_ok=True)
  830|         stem = os.path.join(out_dir, '%s_s%d' % (policy, sysv))
  831|         out['standardizer_file_sha256'] = save_arrays(stem + '_standardizer',
  832|                                                       {'mean': std.mean, 'sd': std.sd, 'mask': std.mask.astype(np.int8)})
  833|         out['weights_file_sha256'] = save_arrays(stem + '_weights', {k: v.numpy() for k, v in snaps[ch['T']].items()})
  834|     return out
  835| 
  836| 
  837| def save_arrays(stem, arrays):
  838|     """Deterministic container (no zip timestamps, no torch serialization id): <stem>.bin holds the arrays' C-order
  839|     bytes in sorted key order; <stem>.json lists key, dtype, shape, byte offset and the .bin SHA-256."""
  840|     keys = sorted(arrays)
  841|     b = io.BytesIO()
  842|     index = []
  843|     for k in keys:
  844|         a = np.ascontiguousarray(arrays[k])
  845|         index.append({'key': k, 'dtype': str(a.dtype), 'shape': list(a.shape), 'offset': b.tell()})
  846|         b.write(a.tobytes())
  847|     data = b.getvalue()
  848|     with open(stem + '.bin', 'wb') as f:
  849|         f.write(data)
  850|     meta = {'arrays': index, 'bin_sha256': sha256_bytes(data), 'byte_order': 'little'}
  851|     with open(stem + '.json', 'w', encoding='utf-8') as f:
  852|         json.dump(meta, f, indent=1, sort_keys=True)
  853|     return meta['bin_sha256']
````

===== 附件 C17：p01/tree/cl829_mtr_formal_training_entry/exec/mtr_apply_20261212/r3/code/cl162/features_v1.py（读本包 p01；SHA-256 7d21365fd2d8f6d708bb010bbca80b22cd143c514b0805a13eeaf5939a12f7af；447 行）=====

````python
    1| """CL162 FREEZE CANDIDATE: policy-stage features of POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md (3e59ed99...) P3 and
    2| the H_cv geometry of P4.  Ported from the CL156 candidate policy_features.py (978469e1..., draft v0.1).
    3| 
    4| Label-free: reads only cache_v2 (HEADER.json, WINDOWS.jsonl, per-window meta and the four arrays s0_/cand_
    5| obj_trajs[_mask]) and the registered fold table folds.csv (7eba2e8a...).  It never opens a ledger, truth or scoring
    6| output and never calls a predictor.
    7| 
    8| Changes against the CL156 candidate (v1.0 P3):
    9|  - length / width (c columns 7-8) and the ego valid-frame fraction (ctx column 19) removed: x(o, i) 111, x(o) 43;
   10|  - path length has one reading only: consecutive valid frames joined across gaps (CL156 reading 'A');
   11|  - the ego rate in ctx is the h column 11 algorithm on the ego (last two valid frames);
   12|  - an evaluation window whose ego is invalid at the anchor frame stops the pre-check (FeatureError);
   13|  - H_cv: a window whose ego is not valid at frames 19 and 20 has no scoreable object (H_cv unscoreable, abstains);
   14|    it is no longer an error.
   15| obj_trajs layout: see REPORT_CL156.md section 1.  Frames k = 0..20, anchor 20, t_k = 0.1 (k - 20) s.
   16| """
   17| import argparse
   18| import csv
   19| import hashlib
   20| import json
   21| import math
   22| import os
   23| import sys
   24| import time
   25| 
   26| import numpy as np
   27| 
   28| PAST, ANCHOR, DT, K = 21, 20, 0.1, 31
   29| COL_TYPE = (6, 7, 8)
   30| COL_SIN, COL_COS = 33, 34
   31| COL_TS = 32
   32| HCV_HORIZON = 3.0
   33| FEATURE_VERSION = 'policy-features-v1.0'
   34| 
   35| H_NAMES = ['last_x', 'last_y', 'vavg_x', 'vavg_y', 'dist_last', 'dist_min', 'dist_mean', 'type_vehicle',
   36|            'type_pedestrian', 'type_cyclist', 'speed_last2', 'path_rate', 'heading_sin', 'heading_cos',
   37|            'valid_frac', 'time_span']
   38| H_DEFS = ['x of the last valid frame (m)', 'y of the last valid frame (m)',
   39|           '(p_last - p_first) / (t_last - t_first), x; 0 with one valid frame',
   40|           '(p_last - p_first) / (t_last - t_first), y; 0 with one valid frame',
   41|           'distance of the last valid frame to the origin', 'min of that distance over valid frames',
   42|           'mean of that distance over valid frames', 'obj_trajs col 6 at the last valid frame',
   43|           'obj_trajs col 7 at the last valid frame', 'obj_trajs col 8 at the last valid frame',
   44|           'displacement / time between the last two valid frames; 0 with one valid frame',
   45|           'path length (valid frames joined across gaps) / time_span; 0 with one valid frame',
   46|           'heading sin at the last valid frame', 'heading cos at the last valid frame',
   47|           'valid frames / 21', 't_last - t_first (s)']
   48| C_NAMES = ['last_x', 'last_y', 'dv_x', 'dv_y', 'heading_sin', 'heading_cos']
   49| C_DEFS = ['x at the last valid frame', 'y at the last valid frame', 'velocity x over the last two valid frames (0 if one)',
   50|           'velocity y over the last two valid frames (0 if one)', 'heading sin at the last valid frame',
   51|           'heading cos at the last valid frame']
   52| RANK_NAMES = ['o_slot_div31', 'ri_div_Nw', 'ri_minus_o_div_Nw', 'Nw_div100', 'Lw_div100']
   53| RANK_DEFS = ['slot of o / 31', 'r_i / N_w', '(r_i - slot of o) / N_w', 'N_w / 100', 'L_w / 100']
   54| CTX_NAMES = ['mean_h%02d_%s' % (j + 1, n) for j, n in enumerate(H_NAMES)] + ['ego_speed_last2', 'ego_path_len']
   55| CTX_DEFS = ['mean over S0 slots 1-31 of h column %d' % (j + 1) for j in range(16)] + [
   56|     'ego displacement / time between its last two valid frames', 'ego history path length (valid frames joined across gaps)']
   57| 
   58| 
   59| def _block(prefix, names, defs, what):
   60|     return [(prefix + n, '%s: %s' % (what, d)) for n, d in zip(names, defs)]
   61| 
   62| 
   63| X_OI_COLS = (_block('rank_', RANK_NAMES, RANK_DEFS, 'rank')
   64|              + [('ho%02d_%s' % (j + 1, n), 'h(o) col %d: %s' % (j + 1, d)) for j, (n, d) in enumerate(zip(H_NAMES, H_DEFS))]
   65|              + [('hi%02d_%s' % (j + 1, n), 'h(i) col %d: %s' % (j + 1, d)) for j, (n, d) in enumerate(zip(H_NAMES, H_DEFS))]
   66|              + [('hd%02d_%s' % (j + 1, n), 'h(i) - h(o) col %d' % (j + 1)) for j, n in enumerate(H_NAMES)]
   67|              + [('ha%02d_%s' % (j + 1, n), '|h(i) - h(o)| col %d' % (j + 1)) for j, n in enumerate(H_NAMES)]
   68|              + [('ctx_' + n, 'ctx: ' + d) for n, d in zip(CTX_NAMES, CTX_DEFS)]
   69|              + [('co%d_%s' % (j + 1, n), 'c(o) col %d: %s' % (j + 1, d)) for j, (n, d) in enumerate(zip(C_NAMES, C_DEFS))]
   70|              + [('ci%d_%s' % (j + 1, n), 'c(i) col %d: %s' % (j + 1, d)) for j, (n, d) in enumerate(zip(C_NAMES, C_DEFS))]
   71|              + [('cd%d_%s' % (j + 1, n), 'c(i) - c(o) col %d' % (j + 1)) for j, n in enumerate(C_NAMES)]
   72|              + [('ca%d_%s' % (j + 1, n), '|c(i) - c(o)| col %d' % (j + 1)) for j, n in enumerate(C_NAMES)])
   73| X_OI_NAMES = [c[0] for c in X_OI_COLS]
   74| # x(o): rank columns 1, 4, 5; h(o); ctx; c(o)  -> positions inside x(o, i)
   75| X_O_POS = [0, 3, 4] + list(range(5, 21)) + list(range(69, 87)) + list(range(87, 93))
   76| X_O_NAMES = [X_OI_NAMES[p] for p in X_O_POS]
   77| assert len(X_OI_NAMES) == 111 and len(X_O_POS) == 43 and len(CTX_NAMES) == 18
   78| assert X_OI_NAMES[69] == 'ctx_mean_h01_last_x' and X_OI_NAMES[87] == 'co1_last_x' and X_OI_NAMES[93] == 'ci1_last_x'
   79| 
   80| 
   81| class FeatureError(Exception):
   82|     pass
   83| 
   84| 
   85| # ------------------------------------------------------------------------------------------------ per object
   86| def valid_frames(mask):
   87|     v = np.flatnonzero(np.asarray(mask).astype(bool))
   88|     if len(v) == 0:
   89|         raise FeatureError('object without a valid history frame')
   90|     return v
   91| 
   92| 
   93| def path_length(p, V):
   94|     """Sum of segment lengths joining consecutive valid frames in time order; gaps are bridged (the only reading)."""
   95|     return math.fsum(float(np.hypot(*(p[V[j + 1]] - p[V[j]]))) for j in range(len(V) - 1))
   96| 
   97| 
   98| def last2_velocity(p, V):
   99|     if len(V) < 2:
  100|         return np.zeros(2)
  101|     kl, kp = int(V[-1]), int(V[-2])
  102|     return (p[kl] - p[kp]) / (DT * (kl - kp))
  103| 
  104| 
  105| def h_vec(traj, mask):
  106|     """h(x), 16 values (v1.0 P3)."""
  107|     traj = np.asarray(traj)
  108|     V = valid_frames(mask)
  109|     p = traj[:, 0:2].astype(np.float64)
  110|     kf, kl = int(V[0]), int(V[-1])
  111|     pl = p[kl]
  112|     n = len(V)
  113|     span = DT * (kl - kf)
  114|     vavg = (pl - p[kf]) / span if n >= 2 else np.zeros(2)
  115|     d = np.hypot(p[V, 0], p[V, 1])
  116|     if n >= 2:
  117|         speed = float(np.hypot(*last2_velocity(p, V)))
  118|         rate = path_length(p, V) / span
  119|     else:
  120|         speed, rate = 0.0, 0.0
  121|     ty = [float(traj[kl, c]) for c in COL_TYPE]
  122|     return np.array([pl[0], pl[1], vavg[0], vavg[1], d[-1], d.min(), d.mean(), ty[0], ty[1], ty[2], speed, rate,
  123|                      float(traj[kl, COL_SIN]), float(traj[kl, COL_COS]), n / PAST, span], dtype=np.float64)
  124| 
  125| 
  126| def c_vec(traj, mask):
  127|     """c(x), 6 values at the last valid frame (v1.0 P3)."""
  128|     traj = np.asarray(traj)
  129|     V = valid_frames(mask)
  130|     p = traj[:, 0:2].astype(np.float64)
  131|     kl = int(V[-1])
  132|     dv = last2_velocity(p, V)
  133|     return np.array([p[kl, 0], p[kl, 1], dv[0], dv[1], float(traj[kl, COL_SIN]), float(traj[kl, COL_COS])],
  134|                     dtype=np.float64)
  135| 
  136| 
  137| def anchor_dist(traj, mask):
  138|     if not bool(np.asarray(mask)[ANCHOR]):
  139|         return False, None
  140|     xy = np.asarray(traj)[ANCHOR, 0:2].astype(np.float64)
  141|     return True, float(np.hypot(xy[0], xy[1]))
  142| 
  143| 
  144| # ------------------------------------------------------------------------------------------------ H_cv
  145| def hcv_scoreable(mask):
  146|     m = np.asarray(mask).astype(bool)
  147|     return bool(m[ANCHOR - 1] and m[ANCHOR])
  148| 
  149| 
  150| def hcv_m(traj, ego_traj):
  151|     """m(x) = min over t in [0, 3] s of |r + u t| (closed form; u = 0 -> t = 0)."""
  152|     p = np.asarray(traj)[:, 0:2].astype(np.float64)
  153|     pe = np.asarray(ego_traj)[:, 0:2].astype(np.float64)
  154|     r = p[ANCHOR] - pe[ANCHOR]
  155|     u = (p[ANCHOR] - p[ANCHOR - 1]) / DT - (pe[ANCHOR] - pe[ANCHOR - 1]) / DT
  156|     uu = float(u @ u)
  157|     t = 0.0 if uu == 0.0 else min(max(-float(r @ u) / uu, 0.0), HCV_HORIZON)
  158|     return float(np.hypot(*(r + u * t)))
  159| 
  160| 
  161| def hcv_window(s0_trajs, s0_mask, cand_trajs, cand_mask):
  162|     """m per S0 slot 1-14 and candidate (None = not scoreable), (o*, i*), s_w (None = H_cv unscoreable)."""
  163|     ego_ok = hcv_scoreable(s0_mask[0])
  164|     ego = s0_trajs[0]
  165|     m_o = [hcv_m(s0_trajs[s], ego) if ego_ok and hcv_scoreable(s0_mask[s]) else None for s in range(1, K + 1)]
  166|     m_i = [hcv_m(cand_trajs[i], ego) if ego_ok and hcv_scoreable(cand_mask[i]) else None for i in range(len(cand_trajs))]
  167|     o_star = i_star = None
  168|     for s, m in enumerate(m_o, 1):              # slots ascending; strict > keeps the smaller slot on ties
  169|         if m is not None and (o_star is None or m > m_o[o_star - 1]):
  170|             o_star = s
  171|     for i, m in enumerate(m_i):                 # ledger order; strict < keeps the earlier candidate on ties
  172|         if m is not None and (i_star is None or m < m_i[i_star]):
  173|             i_star = i
  174|     s_w = None if o_star is None or i_star is None else m_o[o_star - 1] - m_i[i_star]
  175|     return {'m_o': m_o, 'm_i': m_i, 'o_star': o_star, 'i_star': i_star, 's_w': s_w, 'ego_scoreable': ego_ok,
  176|             'n_scoreable_o': sum(m is not None for m in m_o), 'n_scoreable_i': sum(m is not None for m in m_i)}
  177| 
  178| 
  179| # ------------------------------------------------------------------------------------------------ per window
  180| def candidate_ranks(cand_trajs, cand_mask, cand_ids):
  181|     """r_i = 14 + 1-based place: anchor-valid candidates first by anchor distance ascending, ties by ID UTF-8 bytes;
  182|     anchor-invalid candidates after them, ordered by ID UTF-8 bytes only."""
  183|     keys = []
  184|     for i in range(len(cand_ids)):
  185|         ok, d = anchor_dist(cand_trajs[i], cand_mask[i])
  186|         keys.append((0, d, cand_ids[i].encode('utf-8'), i) if ok else (1, 0.0, cand_ids[i].encode('utf-8'), i))
  187|     r = np.empty(len(cand_ids), dtype=np.int64)
  188|     for pos, key in enumerate(sorted(keys)):
  189|         r[key[3]] = K + 1 + pos
  190|     return r
  191| 
  192| 
  193| def ego_precheck(s0_mask):
  194|     if not bool(np.asarray(s0_mask)[0][ANCHOR]):
  195|         raise FeatureError('ego invalid at the anchor frame (P3: such a window must not exist; stop)')
  196| 
  197| 
  198| def ctx_vec(s0_trajs, s0_mask):
  199|     H = np.stack([h_vec(s0_trajs[s], s0_mask[s]) for s in range(1, K + 1)])
  200|     ego_precheck(s0_mask)
  201|     p = np.asarray(s0_trajs[0])[:, 0:2].astype(np.float64)
  202|     V = valid_frames(s0_mask[0])
  203|     speed = float(np.hypot(*last2_velocity(p, V))) if len(V) >= 2 else 0.0
  204|     return np.concatenate([H.mean(axis=0), [speed, path_length(p, V)]])
  205| 
  206| 
  207| def window_features(w):
  208|     """w: s0_obj_trajs (15,21,39), s0_obj_trajs_mask (15,21), cand_obj_trajs (L,21,39), cand_obj_trajs_mask (L,21),
  209|     slot_ids, cand_ids, N_w, L_w.  Returns x_oi (14 L, 111), x_o (14, 43) and the index columns (ledger order)."""
  210|     s0t, s0m = np.asarray(w['s0_obj_trajs']), np.asarray(w['s0_obj_trajs_mask']).astype(bool)
  211|     ct, cm = np.asarray(w['cand_obj_trajs']), np.asarray(w['cand_obj_trajs_mask']).astype(bool)
  212|     L, N = int(w['L_w']), int(w['N_w'])
  213|     if L < 1 or N != K + L or len(w['cand_ids']) != L or ct.shape[0] != L:
  214|         raise FeatureError('not a replaceable window or inconsistent N_w / L_w')
  215|     if any(x is None for x in w['slot_ids'][:K + 1]):
  216|         raise FeatureError('S0 not full in a replaceable window')
  217|     ego_precheck(s0m)
  218|     h_o = np.stack([h_vec(s0t[s], s0m[s]) for s in range(1, K + 1)])
  219|     h_i = np.stack([h_vec(ct[i], cm[i]) for i in range(L)])
  220|     c_o = np.stack([c_vec(s0t[s], s0m[s]) for s in range(1, K + 1)])
  221|     c_i = np.stack([c_vec(ct[i], cm[i]) for i in range(L)])
  222|     ctx = ctx_vec(s0t, s0m)
  223|     r = candidate_ranks(ct, cm, w['cand_ids'])
  224|     o_idx = np.repeat(np.arange(1, K + 1), L)
  225|     i_idx = np.tile(np.arange(L), K)
  226|     ho, hi, co, ci = h_o[o_idx - 1], h_i[i_idx], c_o[o_idx - 1], c_i[i_idx]
  227|     rank = np.column_stack([o_idx / K, r[i_idx] / N, (r[i_idx] - o_idx) / N, np.full(len(o_idx), N / 100.0),
  228|                             np.full(len(o_idx), L / 100.0)])
  229|     x_oi = np.column_stack([rank, ho, hi, hi - ho, np.abs(hi - ho), np.tile(ctx, (len(o_idx), 1)),
  230|                             co, ci, ci - co, np.abs(ci - co)])
  231|     x_o = np.column_stack([np.arange(1, K + 1) / K, np.full(K, N / 100.0), np.full(K, L / 100.0), h_o,
  232|                            np.tile(ctx, (K, 1)), c_o])
  233|     return {'x_oi': x_oi, 'x_o': x_o, 'o': o_idx, 'i': i_idx, 'r_i': r}
  234| 
  235| 
  236| def mechanical_checks(w, feats):
  237|     """The four mechanical checks (CL156): finite; x(o) columns identical over a window's (o, i) rows and equal to
  238|     the separate x(o); S0 anchor distances non-decreasing over valid slots; r_i a permutation of 15..N_w."""
  239|     out = {'finite': bool(np.isfinite(feats['x_oi']).all() and np.isfinite(feats['x_o']).all())}
  240|     L = int(w['L_w'])
  241|     same = True
  242|     for o in range(1, K + 1):
  243|         rows = feats['x_oi'][(o - 1) * L:o * L][:, X_O_POS]
  244|         if not (np.array_equal(rows, np.tile(rows[0], (L, 1))) and np.array_equal(rows[0], feats['x_o'][o - 1])):
  245|             same = False
  246|     out['x_o_identical'] = same
  247|     s0t, s0m = np.asarray(w['s0_obj_trajs']), np.asarray(w['s0_obj_trajs_mask']).astype(bool)
  248|     d = [anchor_dist(s0t[s], s0m[s]) for s in range(1, K + 1)]
  249|     dv = [x[1] for x in d if x[0]]
  250|     out['s0_dist_nondecreasing'] = all(dv[j] >= dv[j - 1] for j in range(1, len(dv)))
  251|     out['s0_dist_ties'] = sum(1 for j in range(1, len(dv)) if dv[j] == dv[j - 1])
  252|     out['s0_anchor_invalid_slots'] = [s for s, x in zip(range(1, K + 1), d) if not x[0]]
  253|     out['r_i_permutation'] = sorted(feats['r_i'].tolist()) == list(range(K + 1, int(w['N_w']) + 1))
  254|     return out
  255| 
  256| 
  257| # ------------------------------------------------------------------------------------------------ driver (241)
  258| def sha256_file(path):
  259|     h = hashlib.sha256()
  260|     with open(path, 'rb') as f:
  261|         for chunk in iter(lambda: f.read(1 << 20), b''):
  262|             h.update(chunk)
  263|     return h.hexdigest()
  264| 
  265| 
  266| def read_jsonl(path):
  267|     with open(path, encoding='utf-8') as f:
  268|         return [json.loads(line) for line in f if line.strip()]
  269| 
  270| 
  271| def load_cache_window(cache_dir, row, keys=('s0_obj_trajs', 's0_obj_trajs_mask', 'cand_obj_trajs', 'cand_obj_trajs_mask')):
  272|     mp = os.path.join(cache_dir, row['meta_file'])
  273|     if sha256_file(mp) != row['meta_sha256']:
  274|         raise FeatureError('cache meta SHA mismatch %s' % mp)
  275|     with open(mp, encoding='utf-8') as f:
  276|         meta = json.load(f)
  277|     arrays = None
  278|     if row.get('npz_file'):
  279|         ap = os.path.join(cache_dir, row['npz_file'])
  280|         if sha256_file(ap) != row['npz_sha256']:
  281|             raise FeatureError('cache npz SHA mismatch %s' % ap)
  282|         with np.load(ap, allow_pickle=False) as z:
  283|             arrays = {k: np.asarray(z[k]) for k in keys}
  284|     return meta, arrays
  285| 
  286| 
  287| def wcsv(path, rows, cols):
  288|     with open(path, 'w', newline='', encoding='utf-8') as f:
  289|         wr = csv.DictWriter(f, fieldnames=cols, lineterminator='\n')
  290|         wr.writeheader()
  291|         for r in rows:
  292|             wr.writerow({k: ('' if r.get(k) is None else (repr(r[k]) if isinstance(r[k], float) else r[k])) for k in cols})
  293| 
  294| 
  295| def write_manifest(out):
  296|     man = {}
  297|     for name in sorted(os.listdir(out)):
  298|         p = os.path.join(out, name)
  299|         if name == 'MANIFEST.json' or not os.path.isfile(p):
  300|             continue
  301|         ent = {'sha256': sha256_file(p), 'bytes': os.path.getsize(p)}
  302|         if name.endswith('.npy'):
  303|             arr = np.load(p, mmap_mode='r')
  304|             ent.update(shape=list(arr.shape), dtype=str(arr.dtype))
  305|         man[name] = ent
  306|     with open(os.path.join(out, 'MANIFEST.json'), 'w', encoding='utf-8') as f:
  307|         json.dump(man, f, indent=1, sort_keys=True)
  308|     return man
  309| 
  310| 
  311| def run(a):
  312|     t0 = time.time()
  313|     if sha256_file(os.path.join(a.cache, 'HEADER.json')) != a.cache_header_sha256:
  314|         raise FeatureError('cache HEADER.json SHA mismatch')
  315|     if sha256_file(a.folds_csv) != a.folds_sha256:
  316|         raise FeatureError('folds.csv SHA mismatch')
  317|     with open(a.folds_csv, newline='', encoding='utf-8') as f:
  318|         folds = {r['vehicle_day']: r for r in csv.DictReader(f)}
  319|     rows = {r['window_id']: r for r in read_jsonl(os.path.join(a.cache, 'WINDOWS.jsonl'))}
  320|     wids = sorted(rows, key=lambda s: s.encode('utf-8'))
  321|     metas = {wid: load_cache_window(a.cache, dict(rows[wid], npz_file=None))[0] for wid in wids}
  322|     missing = sorted({metas[w]['vehicle_day'] for w in wids} - set(folds))
  323|     if missing:
  324|         raise FeatureError('cache vehicle_days not in folds.csv: %s' % missing)
  325|     repl = [wid for wid in wids if int(metas[wid]['N_w']) > K]
  326|     n_rows = sum(K * int(metas[w]['L_w']) for w in repl)
  327|     n_cand = sum(int(metas[w]['L_w']) for w in repl)
  328|     os.makedirs(a.out, exist_ok=False)
  329|     x_oi = np.lib.format.open_memmap(os.path.join(a.out, 'x_oi.npy'), 'w+', np.float64, (n_rows, 111))
  330|     x_o = np.lib.format.open_memmap(os.path.join(a.out, 'x_o.npy'), 'w+', np.float64, (len(repl) * K, 43))
  331|     idx_oi = np.lib.format.open_memmap(os.path.join(a.out, 'index_oi.npy'), 'w+', np.int32, (n_rows, 4))  # widx, o, i, r_i
  332|     m_o = np.lib.format.open_memmap(os.path.join(a.out, 'hcv_m_o.npy'), 'w+', np.float64, (len(repl), K))
  333|     m_i = np.lib.format.open_memmap(os.path.join(a.out, 'hcv_m_i.npy'), 'w+', np.float64, (n_cand,))
  334|     checks = {'feature_version': FEATURE_VERSION, 'evaluation_windows': len(wids), 'replaceable_windows': len(repl),
  335|               'rows_x_oi': n_rows, 'rows_x_o': len(repl) * K, 'candidates': n_cand,
  336|               'ego_anchor_invalid_windows': [], 'finite': True, 'x_o_identical': True, 'r_i_permutation': True,
  337|               's0_nonmonotone_windows': [], 's0_dist_ties': 0, 's0_anchor_invalid_slots': 0,
  338|               'windows_with_s0_anchor_invalid': 0, 'ego_with_gap_windows': 0, 'ego_frame19_invalid_windows': 0}
  339|     # pre-check over every evaluation window: ego valid at the anchor frame
  340|     for wid in wids:
  341|         meta, arr = load_cache_window(a.cache, rows[wid], keys=('s0_obj_trajs_mask',))
  342|         if not bool(np.asarray(arr['s0_obj_trajs_mask'])[0][ANCHOR]):
  343|             checks['ego_anchor_invalid_windows'].append(wid)
  344|     if checks['ego_anchor_invalid_windows']:
  345|         with open(os.path.join(a.out, 'CHECKS.json'), 'w', encoding='utf-8') as f:
  346|             json.dump(checks, f, indent=1, sort_keys=True)
  347|         raise FeatureError('pre-check: %d windows with the ego invalid at the anchor frame' % len(checks['ego_anchor_invalid_windows']))
  348|     win_rows, hcv_rows = [], []
  349|     off = coff = 0
  350|     for widx, wid in enumerate(repl):
  351|         meta, arr = load_cache_window(a.cache, rows[wid])
  352|         w = dict(arr, slot_ids=meta['slot_ids'], cand_ids=meta['cand_ids'], N_w=meta['N_w'], L_w=meta['L_w'])
  353|         L = int(meta['L_w'])
  354|         ft = window_features(w)
  355|         ck = mechanical_checks(w, ft)
  356|         checks['finite'] &= ck['finite']
  357|         checks['x_o_identical'] &= ck['x_o_identical']
  358|         checks['r_i_permutation'] &= ck['r_i_permutation']
  359|         if not ck['s0_dist_nondecreasing']:
  360|             checks['s0_nonmonotone_windows'].append(wid)
  361|         checks['s0_dist_ties'] += ck['s0_dist_ties']
  362|         checks['s0_anchor_invalid_slots'] += len(ck['s0_anchor_invalid_slots'])
  363|         checks['windows_with_s0_anchor_invalid'] += int(bool(ck['s0_anchor_invalid_slots']))
  364|         em = np.asarray(arr['s0_obj_trajs_mask'])[0].astype(bool)
  365|         Ve = np.flatnonzero(em)
  366|         checks['ego_with_gap_windows'] += int(len(Ve) >= 2 and bool(np.any(np.diff(Ve) > 1)))
  367|         checks['ego_frame19_invalid_windows'] += int(not em[ANCHOR - 1])
  368|         n = K * L
  369|         x_oi[off:off + n] = ft['x_oi']
  370|         x_o[widx * K:(widx + 1) * K] = ft['x_o']
  371|         idx_oi[off:off + n] = np.column_stack([np.full(n, widx), ft['o'], ft['i'], ft['r_i'][ft['i']]])
  372|         hv = hcv_window(arr['s0_obj_trajs'], arr['s0_obj_trajs_mask'], arr['cand_obj_trajs'], arr['cand_obj_trajs_mask'])
  373|         m_o[widx] = [np.nan if x is None else x for x in hv['m_o']]
  374|         m_i[coff:coff + L] = [np.nan if x is None else x for x in hv['m_i']]
  375|         win_rows.append({'widx': widx, 'window_id': wid, 'vehicle_day': meta['vehicle_day'],
  376|                          'recording_id': meta['recording_id'], 'N_w': meta['N_w'], 'L_w': L, 'row_offset': off,
  377|                          'n_rows': n, 'cand_offset': coff})
  378|         hcv_rows.append({'widx': widx, 'window_id': wid, 'ego_scoreable': int(hv['ego_scoreable']),
  379|                          'n_scoreable_o': hv['n_scoreable_o'], 'n_scoreable_i': hv['n_scoreable_i'],
  380|                          'o_star': hv['o_star'], 'i_star': hv['i_star'], 's_w': hv['s_w'],
  381|                          'unscoreable': int(hv['s_w'] is None)})
  382|         off += n
  383|         coff += L
  384|         if (widx + 1) % 250 == 0:
  385|             print('[cl162-features] %d / %d windows, %.0f s' % (widx + 1, len(repl), time.time() - t0), flush=True)
  386|     for v in (x_oi, x_o, idx_oi, m_o, m_i):
  387|         v.flush()
  388|     widx_of = {r['window_id']: r['widx'] for r in win_rows}
  389|     eval_rows = []
  390|     for wid in wids:
  391|         m = metas[wid]
  392|         fr = folds[m['vehicle_day']]
  393|         eval_rows.append({'window_id': wid, 'vehicle_day': m['vehicle_day'], 'recording_id': m['recording_id'],
  394|                           'city_stratum': fr['city_stratum'], 'fold': int(fr['fold']), 'N_w': int(m['N_w']),
  395|                           'L_w': int(m['L_w']), 'replaceable': int(int(m['N_w']) > K), 'widx': widx_of.get(wid, -1),
  396|                           'ego_speed_t0_mps': float(m['ego_speed_t0_mps'])})
  397|     wcsv(os.path.join(a.out, 'windows_index.csv'), win_rows,
  398|          ['widx', 'window_id', 'vehicle_day', 'recording_id', 'N_w', 'L_w', 'row_offset', 'n_rows', 'cand_offset'])
  399|     wcsv(os.path.join(a.out, 'eval_windows.csv'), eval_rows,
  400|          ['window_id', 'vehicle_day', 'recording_id', 'city_stratum', 'fold', 'N_w', 'L_w', 'replaceable', 'widx',
  401|           'ego_speed_t0_mps'])
  402|     wcsv(os.path.join(a.out, 'hcv_windows.csv'), hcv_rows,
  403|          ['widx', 'window_id', 'ego_scoreable', 'n_scoreable_o', 'n_scoreable_i', 'o_star', 'i_star', 's_w', 'unscoreable'])
  404|     write_column_list(os.path.join(a.out, 'columns_v1_0.csv'))
  405|     checks['hcv_counts'] = {'replaceable': len(hcv_rows), 'scoreable_windows': sum(1 for r in hcv_rows if not r['unscoreable']),
  406|                             'unscoreable_windows': sum(r['unscoreable'] for r in hcv_rows),
  407|                             'windows_ego_not_scoreable': sum(1 for r in hcv_rows if not r['ego_scoreable']),
  408|                             'windows_no_scoreable_o': sum(1 for r in hcv_rows if r['n_scoreable_o'] == 0),
  409|                             'windows_no_scoreable_i': sum(1 for r in hcv_rows if r['n_scoreable_i'] == 0)}
  410|     folds_eval = {}
  411|     for r in eval_rows:
  412|         f_ = folds_eval.setdefault(r['fold'], {'days': set(), 'recordings': set(), 'replaceable': 0, 'evaluation': 0})
  413|         f_['days'].add(r['vehicle_day']); f_['recordings'].add(r['recording_id'])
  414|         f_['replaceable'] += r['replaceable']; f_['evaluation'] += 1
  415|     checks['folds'] = {str(k): {'days': len(v['days']), 'recordings': len(v['recordings']), 'replaceable': v['replaceable'],
  416|                                 'evaluation': v['evaluation']} for k, v in sorted(folds_eval.items())}
  417|     checks['seconds'] = time.time() - t0
  418|     checks['numpy_version'] = np.__version__
  419|     checks['python_version'] = sys.version
  420|     with open(os.path.join(a.out, 'CHECKS.json'), 'w', encoding='utf-8') as f:
  421|         json.dump(checks, f, indent=1, sort_keys=True, ensure_ascii=False)
  422|     write_manifest(a.out)
  423|     ok = (checks['finite'] and checks['x_o_identical'] and checks['r_i_permutation']
  424|           and not checks['s0_nonmonotone_windows'] and not checks['ego_anchor_invalid_windows'])
  425|     print('[cl162-features] done; mechanical checks pass=%s' % ok, file=sys.stderr)
  426|     return 0 if ok else 5
  427| 
  428| 
  429| def write_column_list(path):
  430|     rows = [{'table': 'x_oi', 'position': j, 'name': n, 'definition': d} for j, (n, d) in enumerate(X_OI_COLS)]
  431|     rows += [{'table': 'x_o', 'position': j, 'name': X_OI_NAMES[p], 'definition': 'x_oi position %d' % p}
  432|              for j, p in enumerate(X_O_POS)]
  433|     wcsv(path, rows, ['table', 'position', 'name', 'definition'])
  434| 
  435| 
  436| def main(argv=None):
  437|     ap = argparse.ArgumentParser(description='CL162: v1.0 label-free policy features, H_cv geometry, column list')
  438|     ap.add_argument('--cache', required=True)
  439|     ap.add_argument('--cache-header-sha256', required=True)
  440|     ap.add_argument('--folds-csv', required=True)
  441|     ap.add_argument('--folds-sha256', required=True)
  442|     ap.add_argument('--out', required=True)
  443|     return run(ap.parse_args(argv))
  444| 
  445| 
  446| if __name__ == '__main__':
  447|     sys.exit(main())
````

===== 附件 C18：p01/tree/cl436_womd_reader_implementation/k31_cl1027/cl1084_g/candidate/reader_r2.py（读本包 p01；SHA-256 520f92d4f31bf653d0872ed0b2630c73815e634de444cbfebb7ae8f64d48ca5e；426 行）=====

````python
    1| """CL1084 PC candidate. Synthetic outcome path only. No real provider or persistent access marker."""
    2| from dataclasses import dataclass
    3| from pathlib import Path
    4| import hashlib
    5| import json
    6| import math
    7| import os
    8| import sys
    9| 
   10| import numpy as np
   11| 
   12| ROOT = Path(__file__).resolve().parents[1]
   13| DEV = ROOT.parents[1] / "s12/records/cl885_candidate_and_A/candidate/dev35"
   14| 
   15| sys.path[:0] = [str(DEV),str(DEV/"frozen"),str(DEV/"cl298")]
   16| from types import SimpleNamespace
   17| from womdr import draws, common, items18
   18| import ledger
   19| import statistics_core
   20| import cl253_core
   21| 
   22| @dataclass(frozen=True)
   23| class Model:
   24|     slots: int
   25|     adapter: str
   26|     modes: int
   27|     site: str
   28|     features: tuple
   29|     order: bool
   30|     seeds: tuple = common.SEEDS
   31| 
   32| MODELS = {"DenseTNT": Model(31,"sqlite",6,"S6",("geometry","log"),True),
   33|           "NDPNet": Model(31,"sqlite",6,"S5",("geometry","sigmoid"),True)}
   34| 
   35| def require(valid, reason):
   36|     if not valid:
   37|         raise ValueError(reason)
   38| 
   39| 
   40| def encode(obj):
   41|     return json.dumps(obj, ensure_ascii=False, sort_keys=True, allow_nan=False).encode("utf8")
   42| 
   43| 
   44| def sha(data):
   45|     return hashlib.sha256(data).hexdigest()
   46| 
   47| 
   48| def menu(slots, outside, model):
   49|     n = len(slots) - 1
   50|     require(0 <= n <= model.slots and (not outside or n == model.slots), "occupancy")
   51|     ids = slots + outside
   52|     require(len(set(ids)) == len(ids) and None not in ids, "duplicate actor")
   53|     yield "S0", -1, -1
   54|     for i in range(1, n + 1):
   55|         yield "D", i, -1
   56|     for i in range(1, n + 1):
   57|         for j in range(len(outside)):
   58|             yield "R", i, j
   59|     if model.order:
   60|         for i in range(1, n + 1):
   61|             yield "O", i, -1
   62| 
   63| 
   64| 
   65| def features(meta, paths, scores, view):
   66|     k = int(scores.argmax())
   67|     geom = np.r_[paths[k, [9, 19, 29]].ravel(), paths[:, 29].std(axis=0)]
   68|     if view != "geometry":
   69|         weights = scores.copy()
   70|         if view == "log":
   71|             weights = np.exp(weights - weights.max())
   72|         require(weights.min() >= 0 and weights.sum() > 0, "bad weights")
   73|         if view == "prob":
   74|             require(abs(weights.sum() - 1) <= 1e-6, "probability sum")
   75|         else:
   76|             weights /= weights.sum()
   77|         geom = np.r_[weights, weights[k] - np.sort(weights)[-2], geom]
   78|     length = len(meta["outside"])
   79|     require(len(meta["context"]) == 18, "context width")
   80|     return np.r_[meta["context"], (len(meta["slots"])-1 + length)/100, length/100, meta["speed"], geom]
   81| 
   82| 
   83| @dataclass(frozen=True)
   84| class Inputs:
   85|     roster: list
   86|     predictions: object
   87|     train: object
   88|     checkpoint: str
   89| 
   90| 
   91| def finite(value, shape):
   92|     a = np.array(value, dtype=float, copy=True)
   93|     require(a.shape == shape and np.isfinite(a).all(), "nonfinite or shape")
   94|     return a
   95| 
   96| 
   97| def prepare_scene(meta, rows, model):
   98|     expected = list(menu(meta["slots"], meta["outside"], model))
   99|     angle = meta["heading"] if model.adapter == "sqlite" else 0.
  100|     c, s = math.cos(angle), math.sin(angle)
  101|     rot = np.array([[c, -s], [s, c]])
  102|     origin = meta["origin"] if model.adapter == "sqlite" else np.zeros(2)
  103|     checked = []
  104|     for pos, (key, xy, scores, top) in enumerate(rows):
  105|         require(pos < len(expected) and key == expected[pos], "menu identity")
  106|         xy = finite(xy, (model.modes, 30, 2))
  107|         scores = finite(scores, (model.modes,))
  108|         require(isinstance(top, (int, np.integer)) and not isinstance(top, bool)
  109|                 and top == int(scores.argmax()), "top1")
  110|         if model.adapter == "wf":
  111|             require(scores.min() >= 0 and abs(scores.sum()-1) <= 1e-6, "probability sum")
  112|         if "sigmoid" in model.features:
  113|             require(scores.min() >= 0 and scores.max() <= 1 and scores.sum() > 0, "sigmoid")
  114|         if pos == 0:
  115|             native = (xy - origin) @ rot
  116|             X = {v: finite(features(meta, native, scores, v), (29 if v == "geometry" else 36,))
  117|                  for v in model.features}
  118|         checked.append((key, xy, scores, int(top)))
  119|     require(len(checked) == len(expected), "incomplete menu")
  120|     return checked, origin, rot, native, X
  121| 
  122| 
  123| 
  124| def score_prepared(meta, prepared, gt, model, ordinal):
  125|     slots, outside = meta["slots"], meta["outside"]
  126|     require(model.slots==31 and len(prepared[0])==meta["actions"]==1+2*(len(slots)-1)+31*len(outside),"K31 scored")
  127|     rows, origin, rot, native, X = prepared
  128|     winning = rows[0][-1]
  129|     require(gt.shape == (30, 2) and np.isfinite(gt).all(), "label shape")
  130|     ade, order, paths, kind = [], [], [], []
  131|     # CL1329 timing tree E: one stacked array for the row distances; same operations per element.
  132|     J28 = M28 = None
  133|     # T1 only. A dtype conversion with copy=True can preserve Fortran order.
  134|     # Noncanonical inputs keep the original row-wise reductions below.
  135|     if (type(gt) is np.ndarray and gt.dtype == np.float64 and len(rows) > 0 and
  136|             gt.flags.c_contiguous and gt.flags.aligned and gt.strides == (16, 8) and
  137|             all(type(x[1]) is np.ndarray and x[1].dtype == np.float64 and x[1].shape == (6, 30, 2)
  138|                 and x[1].flags.c_contiguous and x[1].flags.aligned and x[1].strides == (480, 16, 8)
  139|                 and type(x[3]) is int and 0 <= x[3] < 6 for x in rows)):
  140|         XY28 = np.stack([x[1] for x in rows])
  141|         TOP28 = XY28[np.arange(len(rows)), [x[3] for x in rows]]
  142|         J28 = (1000 * np.linalg.norm(TOP28 - gt, axis=2).mean(axis=1)).tolist()
  143|         M28 = (1000 * np.linalg.norm(XY28 - gt, axis=3).mean(axis=2)).tolist()
  144|         del XY28, TOP28
  145|     for pos28, (key, xy, scores, top) in enumerate(rows):
  146|         J = J28[pos28] if J28 is not None else float(1000 * np.linalg.norm(xy[top] - gt, axis=1).mean())
  147|         if key[0] == "O":
  148|             order.append(J)
  149|             continue
  150|         paths.append((xy[top] - origin) @ rot)
  151|         kind.append(("S0", "D", "R").index(key[0]))
  152|         ade.append(J)
  153|     n, L = len(slots)-1, len(outside)
  154|     D = (ade[0] - np.asarray(ade[n+1:])).reshape(model.slots, L)
  155|     deletion = ade[0] - np.asarray(ade[1:n+1])
  156|     best = max(0., float(D.max())) if L else 0.
  157|     winner = None
  158|     if best > 0:
  159|         i, j = min(np.argwhere(D == best), key=lambda ij: (ij[0], str(outside[ij[1]]).encode()))
  160|         winner = [int(i)+1, int(j)]
  161|     cv = float(1000*np.linalg.norm(meta["cv"] - gt, axis=1).mean()) if meta["cv"] is not None else None
  162|     base = dict(E=ade[0], H=best, Hdel=max(0., float(deletion.max())) if L else 0.,
  163|                 model_minus_CV=None if cv is None else ade[0]-cv, W=max(0., -float(D.min())) if L else 0.)
  164|     base["Hcomb"] = max(best, base["Hdel"])
  165|     base.update(statistics_core.additive(D, ordinal)[0])
  166|     base.update(statistics_core.candidate_alignment(D, deletion, ordinal))
  167|     public = dict(id=meta["id"], index=meta["index_number"], fold=common.fold_of(meta["id"]),
  168|                   slots=slots, outside=outside, ade=ade, order_ade=order,
  169|                   winner=winner, U32=base.get("alignment_abstain_U32"))
  170|     action = dict(Y=np.array(paths), kind=np.array(kind), M6=native, k0=winning, row_offset=0)
  171|     public.update(lexical=meta["lexical"],actions=[list(x[0]) for x in rows],top1=[x[3] for x in rows],
  172|                   mode_ade=M28 if M28 is not None else [(1000*np.linalg.norm(x[1]-gt,axis=2).mean(axis=1)).tolist() for x in rows],
  173|                   abstain=winner is None)
  174|     public["minADE6"] = [min(v) for v in public["mode_ade"]]
  175|     public["action_ade"]=ade+order
  176|     del public["ade"],public["order_ade"]
  177|     public["alignment"]={k:v for k,v in base.items() if k.startswith("alignment_")}
  178|     base["H_nat"]=ade[0]-public["minADE6"][0]
  179|     return public, base, action, X, (gt-origin) @ rot
  180| 
  181| 
  182| 
  183| def dependencies():
  184|     # Only Python 3.9 needs postponed annotation evaluation for the unchanged module.
  185|     if sys.version_info < (3,10) and "analysis_core" not in sys.modules:
  186|         import __future__, importlib.util
  187|         path = DEV/"cl298/analysis_core.py"
  188|         spec = importlib.util.spec_from_file_location("analysis_core",path)
  189|         m = importlib.util.module_from_spec(spec)
  190|         sys.modules["analysis_core"] = m
  191|         exec(compile(path.read_bytes(),str(path),"exec",flags=__future__.annotations.compiler_flag),m.__dict__)
  192|     global cl243_core, cl259_core, cl298_core, CorrectionTable, C
  193|     import cl243_core, cl259_core, cl298_core, cl240_core as C
  194|     from analysis_core import CorrectionTable
  195| 
  196| 
  197| class Grid:
  198|     SEL_TOL_MM = 1e-6
  199|     @staticmethod
  200|     def grid_thresholds(s):
  201|         # Contract D5. Preserve duplicate thresholds and grid position.
  202|         rates=(.01,.02,.05,.10,.15,.25,.35,.50,.75)
  203|         middle=np.quantile(s,[1-x for x in rates]).tolist() if len(s) else [math.inf]*9
  204|         return enumerate([math.inf]+middle+[-math.inf,0.])
  205| 
  206| 
  207| def scenario_agg(dev,values,keep=None):
  208|     x=np.asarray(values,float)
  209|     require(x.shape==(dev.n,), "scenario count")
  210|     return {"mean":float((x if keep is None else x[keep]).mean())}
  211| 
  212| 
  213| def fit(rows, actions, targets, speeds, design, train):
  214|     folds = np.array([r["fold"] for r in rows])
  215|     lengths = np.array([len(r["outside"]) for r in rows])
  216|     ids = [r["id"] for r in rows]
  217|     idx=np.arange(len(ids))
  218|     dev=SimpleNamespace(n=len(ids),day=idx,rec=idx,v0=np.asarray(speeds),fold=folds,L=lengths,
  219|                         repl=lengths>=1,window_id=ids,superset_index=np.array([r["index"] for r in rows]))
  220|     y0 = np.stack([a["Y"][0] for a in actions])
  221|     acts = {i: a for i, a in enumerate(actions) if lengths[i]}
  222|     donor = cl259_core.first_donor(cl243_core.stratum_p3(dev.v0), dev.day, dev.v0, ids, dev.repl)
  223|     result = cl298_core.score_ext(dev, design, y0, y0-np.stack(targets), acts, donor, Grid, scenario_agg,
  224|         lambda fold: folds != fold, strict_tables=True, workers=1, log=lambda _: None,
  225|         external=CorrectionTable(*train) if train is not None else None, n6_1se_units=cl298_core.scenario_units)
  226|     return result
  227| 
  228| 
  229| def preflight(name, batch, selected):
  230|     """PC only. Resolve every prediction before the first access. Retain the selected snapshot."""
  231|     from copy import deepcopy
  232|     dependencies()
  233|     model = MODELS[name]
  234|     require(model.slots==31,"K31 preflight")
  235|     require(set(batch) == set(model.seeds) and model.features, "seed set or undefined views")
  236|     h = hashlib.sha256(encode([name, model.seeds]))
  237|     roster_key = None
  238|     for seed in model.seeds:
  239|         raw = batch[seed]
  240|         require(isinstance(raw.checkpoint, str) and raw.checkpoint and callable(raw.predictions), "binding")
  241|         ordered = sorted(deepcopy(raw.roster), key=lambda m: m["index_number"])
  242|         require(len({r["id"] for r in ordered}) == len({r["index_number"] for r in ordered})
  243|                 == len(ordered) > common.SUPPRESS_AT, "roster")
  244|         key = []
  245|         scenes = []
  246|         speeds = []
  247|         h.update(encode([seed, raw.checkpoint, raw.train is not None]))
  248|         for m in ordered:
  249|             wid, index = m["id"], m["index_number"]
  250|             require(isinstance(wid, str) and wid and type(index) is int and 0 <= index < 2**63
  251|                     and m["checkpoint"] == raw.checkpoint, "binding")
  252|             fold = common.fold_of(wid)
  253|             require(m.get("fold", fold) == fold and 0 <= fold < 5, "fold")
  254|             require(all(isinstance(x, (str, int)) and str(x) for x in m["slots"]+m["outside"]), "actor")
  255|             m["speed"] = float(finite(m["speed"], ()))
  256|             require(m["speed"] >= 0, "speed")
  257|             m["context"] = finite(m["context"], (18,))
  258|             if model.adapter == "sqlite":
  259|                 m["heading"] = float(finite(m["heading"], ()))
  260|                 m["origin"] = finite(m["origin"], (2,))
  261|             if m["cv"] is not None:
  262|                 m["cv"] = finite(m["cv"], (30, 2))
  263|             key.append([wid, index, fold, m["slots"], m["outside"], m["lexical"]])
  264|             speeds.append(m["speed"])
  265|             h.update(encode([key[-1], m["speed"], m["context"].tolist(), m.get("heading"),
  266|                              np.asarray(m.get("origin")).tolist(), np.asarray(m["cv"]).tolist()]))
  267|             pack = prepare_scene(m, raw.predictions(deepcopy(m)), model)
  268|             for action, xy, scores, top in pack[0]:
  269|                 h.update(encode([action, top]))
  270|                 h.update(xy.tobytes())
  271|                 h.update(scores.tobytes())
  272|             if seed == selected:
  273|                 scenes.append((m, pack))
  274|         require({row[2] for row in key} == set(range(5)), "fold coverage")
  275|         require(roster_key is None or key == roster_key, "cross-seed roster")
  276|         roster_key = key
  277| 
  278|         train = training(raw.train,name,seed,raw.checkpoint)
  279|         if train is not None:
  280|             CorrectionTable(*train)(np.asarray(speeds))
  281|             for field in train: h.update(field.tobytes())
  282|         if seed == selected: snapshot = scenes,train
  283|     return snapshot,h.hexdigest()
  284| 
  285| 
  286| def training(table,name,seed,ck):
  287|     # D6: invalid / zero placeholder is unavailable, not a model fit.
  288|     if table is None: return None
  289|     try:
  290|         if (table["model"],table["seed"],table["checkpoint"])!=(name,seed,ck): return None
  291|         counts=np.asarray(table["support"])
  292|         if counts.shape!=(10,) or counts.dtype.kind not in "iu" or np.min(counts)<5: return None
  293|         cuts=finite(table["cuts"],(9,))
  294|         values=finite(table["values"],(10,30,2))
  295|         if cuts[0]<.5 or np.any(np.diff(cuts)<0) or not np.any(values): return None
  296|         return cuts,values
  297|     except (ValueError,KeyError,TypeError):
  298|         return None
  299| 
  300| 
  301| def ratios(scenes,actions,targets,speeds,seed,M,bases):
  302|     # Item 12a. Orient donor residuals in each SDC frame. Shared draws for both menus.
  303|     ids=[s["id"] for s in scenes]
  304|     n=len(ids)
  305|     E=np.stack([a["Y"][0]-t for a,t in zip(actions,targets)])
  306|     j0=np.array([b["E"] for b in bases])
  307|     pools=C.donor_pools([C.speed_tier(v) for v in speeds],list(range(n)),j0,ids)
  308|     numer={m+"_"+p:np.full(n,np.nan) for m in ("swap","native") for p in ("donor","sign","rot")}
  309|     den={"swap":np.array([b["H"] for b in bases]),"native":np.array([b["H_nat"] for b in bases])}
  310|     drawn=[]
  311|     for i,(row,a) in enumerate(zip(scenes,actions)):
  312|         rng=np.random.Generator(np.random.PCG64(np.random.SeedSequence(
  313|             [20261118,12,common.SEED_INDEX[seed],row["lexical"]])))
  314|         pool=np.asarray(pools[i],int)
  315|         donors=pool[rng.integers(0,len(pool),size=20)] if len(pool) else np.array([],int)
  316|         drawn.append(donors)
  317|         row["donor_indices"]=donors.tolist()
  318|         fields={"sign":-E[i],"rot":np.stack([C.rot(E[i],1),C.rot(E[i],3)])}
  319|         if len(donors): fields["donor"]=C.scaled_donor_fields(E[donors],j0[i])
  320|         for p,ep in fields.items():
  321|             y=a["Y"]
  322|             h=C.window_hw(C.gains(y,0,y[0]-ep),a["kind"],len(row["outside"]))[0]
  323|             numer["swap_"+p][i]=float(np.mean(h))
  324|             numer["native_"+p][i]=float(np.mean(cl253_core.hnat_placebo(a["M6"],a["k0"],ep)))
  325|     D=draws.Draws(M)
  326|     parts,report={},{}
  327|     for key,num in numer.items():
  328|         d=den[key.split("_")[0]]
  329|         u=int(np.isfinite(num).sum())
  330|         q=dict(support=[u,n],empty_pool=n-u if key.endswith("_donor") else 0)
  331|         report[key]=q
  332|         if min(u,n)<=common.SUPPRESS_AT:
  333|             q["state"]="suppressed"
  334|             continue
  335|         sn=math.fsum(num[np.isfinite(num)].tolist())
  336|         sd=math.fsum(d.tolist())
  337|         rd,(sx,cx,sy,cy)=draws.ratio_of_means_draws(D,num,d,len(M))
  338|         parts[key]=np.vstack(([sn,u,sd,n],np.column_stack((sx,cx,sy,cy))))
  339|         band,bad=draws.strict_band(rd,"A95")
  340|         q.update(point=(sn/u)/(sd/n) if sd else None,interval=band,undefined_draws=int(bad),
  341|                  state="defined" if sd else "zero denominator")
  342|     for key in ("H","Hcomb"):
  343|         x=np.array([b[key] for b in bases])
  344|         _,(sx,cx,sy,cy)=draws.ratio_of_means_draws(D,x,j0,common.PREFIX_ROWS)
  345|         parts[key+"_over_E"]=np.vstack(([math.fsum(x),n,math.fsum(j0),n],np.column_stack((sx,cx,sy,cy))))
  346|     return report,parts,common.donor_sequence_sha256(ids,drawn)
  347| 
  348| 
  349| def evaluate(name,seed,batch,provider,enter,out):
  350|     """PC-only exercise. enter is an in-memory testing sentinel, no access record."""
  351|     require(seed in common.SEEDS and provider.synthetic is True and callable(provider.read),"synthetic only")
  352|     require(not out.exists(),"new output directory")
  353|     (ordered,train),binding=preflight(name,batch,seed)
  354|     model=MODELS[name]
  355|     enter()
  356|     scenes, actions, bases, targets, speeds, designs, census = [], [], [], [], [], [], []
  357|     for meta, prepared in ordered:
  358|         wid = meta["id"]
  359|         label_seed, label_id, valid, gt = provider.read(seed, wid)
  360|         require((label_seed, label_id) == (seed, wid) and valid.shape == (30,) and valid.dtype == bool, "pairing")
  361|         census.append([wid, bool(valid.all())])
  362|         if not valid.all():
  363|             continue
  364|         public, base, act, X, target = score_prepared(meta, prepared, gt, model, len(scenes))
  365|         scenes.append(public)
  366|         bases.append(base)
  367|         actions.append(act)
  368|         targets.append(target)
  369|         speeds.append(meta["speed"])
  370|         designs.append(X)
  371|     require(len(scenes) > common.SUPPRESS_AT, "small cohort")
  372|     matrix = draws.build_matrix(len(scenes))
  373|     stats = items18.cl197_bootstrap(bases, matrix[:common.PREFIX_ROWS])
  374|     gate = items18.usability_gate(stats)
  375|     report,parts,donors=ratios(scenes,actions,targets,speeds,seed,matrix,bases)
  376|     for view in model.features:
  377|         result=fit(scenes,actions,targets,speeds,np.stack([d[view] for d in designs]),train)
  378|         key="F0-29" if view=="geometry" else "F0-36-weight6"
  379|         for i,row in enumerate(scenes):
  380|             c=float(result.baseline[i])
  381|             n=float(result.totals["N6|F0"][i])
  382|             s=float(result.totals["S|F0"][i])
  383|             a=dict(C_eval=c,N6=n,S=s,W4=n-c,W2=s-n,W1=s-c,
  384|                    W3=None if train is None else float(result.external[i]))
  385|             if view=="geometry":
  386|                 j=int(result.s_choice[i])
  387|                 swap_keys=[k for k in row["actions"] if k[0]=="R"]
  388|                 require(-1<=j<len(swap_keys) and (j>=0)==bool(result.acted["S|F0"][i]),"policy identity")
  389|                 a["S_action"]=swap_keys[j] if j>=0 else None
  390|                 a["S_abstain"]=j<0
  391|                 a["other_totals"]={k:float(v[i]) for k,v in result.totals.items()
  392|                                    if k not in ("N6|F0","S|F0","baseline")}
  393|             row[key]=a
  394|     ids=[x["id"] for x in scenes]
  395|     stats={k:v if v.get("n",len(ids))>4 else {"n":v["n"]} for k,v in stats.items()}
  396|     if gate["n"]<=4: gate={"n":gate["n"],"pass":False}
  397|     out.mkdir()
  398|     path=out/"components.npz"
  399|     np.savez_compressed(path,**parts)
  400|     product=dict(model=name,seed=seed,scope="synthetic only",binding=binding,census=census,
  401|                  gate=gate,scenes=scenes,summary=stats,placebos=report,donor_sha=donors,
  402|                  W3_status="pending" if train is None else "available",
  403|                  ordered_ids_sha256=common.ids_digest(ids),fold_sha=sha(encode([[s["id"],s["fold"]] for s in scenes])),
  404|                  bootstrap=dict(seed=common.MATRIX_SEED,shape=matrix.shape,sha=draws.matrix_digest(matrix)),
  405|                  components=dict(sha=ledger.digest(path),rows="point then draw index in order",
  406|                                  columns=["numerator_sum","numerator_count","denominator_sum","denominator_count"]),
  407|                  pwADE="unavailable",probability_F1="unavailable")
  408|     with (out/"main.json").open("xb") as stream:stream.write(encode(product))
  409| 
  410| def connect(stack, name, files, native, cache, features_by_id, train_by_seed):
  411|     """Bind the three SQL sources. No outcome inputs here."""
  412|     rows=ledger.roster(native,cache)
  413|     require(set(rows)==set(features_by_id) and set(files)==set(common.SEEDS),"coverage")
  414|     batch={}
  415|     for seed,(path,receipt,receipt_sha) in files.items():
  416|         db,meta,total=ledger.open_db(path,receipt,receipt_sha,native,name.lower(),seed,True)
  417|         stack.callback(db.close)
  418|         require(total==sum(m["actions"] for m in rows.values()),"action count")
  419|         windows=[]
  420|         for wid,m in rows.items():
  421|             data=features_by_id[wid]
  422|             require(set(data)=={"context","cv","speed","fold"},"feature fields")
  423|             windows.append(dict(**m,**data,checkpoint=meta["checkpoint_sha256"]))
  424|         batch[seed]=Inputs(windows,lambda r,db=db,meta=meta:ledger.window(db,meta,r),
  425|                            train_by_seed.get(seed),meta["checkpoint_sha256"])
  426|     return batch
````

===== 附件 C19：p01/tree/cl436_womd_reader_implementation/k31_cl1027/cl1084_g/candidate/ledger.py（读本包 p01；SHA-256 5c902d953522e011a8abc7fc709ad70ee99e5627b207e99a5cd9a58bda0504e4；161 行）=====

````python
    1| """CL1084. Label-free K31 format. No provider, scores or access log."""
    2| from pathlib import Path
    3| import hashlib, json, re, sqlite3, struct, gzip
    4| import numpy as np
    5| 
    6| SCHEMA = ("CREATE TABLE metadata (key TEXT PRIMARY KEY,value TEXT)",
    7|           "CREATE TABLE predictions (model TEXT,seed INTEGER,checkpoint_sha256 TEXT,window_id TEXT,sdc_id INTEGER,anchor INTEGER,action TEXT,consumed_ids TEXT,outgoing INTEGER,incoming INTEGER,top_index INTEGER,xy60 BLOB,scores BLOB,PRIMARY KEY(window_id,action)) WITHOUT ROWID")
    8| FIXED = dict(frame="WOMD world xy metres",xy_dtype="<f8",xy_shape=[6,60,2],scores_dtype="<f8",
    9|              mode_order="native unchanged; zero-based; top_index=argmax(scores)",comparison="xy60[:, :30, :]")
   10| HASHES = ("checkpoint_sha256","action_table_sha256","adapter_sha256","action_code_sha256")
   11| K = 31
   12| 
   13| def need(condition, reason):
   14|     if not condition:
   15|         raise ValueError(reason)
   16| 
   17| def digest(path):
   18|     h = hashlib.sha256()
   19|     with path.open("rb") as stream:
   20|         for b in iter(lambda:stream.read(1024*1024),b""):
   21|             h.update(b)
   22|     return h.hexdigest()
   23| 
   24| def roster(native, cache):
   25|     with cache.open(encoding="utf8") as f:
   26|         c = [json.loads(x) for x in f]
   27|     by = {m["window_id"]:m for m in c}
   28|     with native.open(encoding="utf8") as f:
   29|         a = [json.loads(x) for x in f]
   30|     need(len(by)==len(c)==len(a)==len(set(x["window_id"] for x in a))>0, "coverage")
   31|     out = {}
   32|     for row in a:
   33|         w = row["window_id"]
   34|         m = by[w]
   35|         need(row["scenario_id"]==m["scenario_id"]==w and m["status"]=="cached", "cache join")
   36|         slots, outside = row["roster"],row["outside"]
   37|         n,L = len(slots)-1,len(outside)
   38|         need(K==31 and 0<=n<=K and (not L or n==K) and row["actions"]==1+2*n+K*L, "K31")
   39|         need(row["sdc_id"]==slots[0] and row["anchor"]==20 and len(set(slots+outside))==1+n+L
   40|              and all(type(i) is int for i in slots+outside), "physical identity")
   41|         need(len(row["pose"])==3 and np.isfinite(row["pose"]).all(), "pose")
   42|         idx = m["superset_index"]
   43|         need(type(idx) is int and idx>=0, "index")
   44|         out[w]=dict(id=w,index_number=idx,slots=slots,outside=outside,origin=row["pose"][:2],
   45|                     heading=row["pose"][2],actions=row["actions"])
   46|     need(len(set(x["index_number"] for x in out.values()))==len(out), "duplicate index")
   47|     for u,w in enumerate(sorted(out,key=lambda x:x.encode())):
   48|         out[w]["lexical"]=u
   49|     return out
   50| 
   51| def metadata(db, binding):
   52|     tables=dict(db.execute("SELECT name,sql FROM sqlite_master WHERE type='table'"))
   53|     need(tables==dict(zip(("metadata","predictions"),SCHEMA)), "schema")
   54|     raw = dict(db.execute("SELECT key,value FROM metadata"))
   55|     m = {k:json.loads(v) for k,v in raw.items()}
   56|     need(set(m)==set(FIXED)|set(HASHES)|{"model","seed","checkpoint","rehearsal"}, "metadata keys")
   57|     need(all(m[k]==v for k,v in FIXED.items()) and m["model"] in ("ndpnet","densetnt")
   58|          and m["seed"] in (20261006,20261007,20261008) and type(m["rehearsal"]) is bool, "metadata")
   59|     need(all(re.fullmatch("[0-9a-f]{64}",m[k]) for k in HASHES), "hash format")
   60|     need(m==binding, "receipt metadata")
   61|     return m
   62| 
   63| def open_db(path, receipt, pinned_receipt, native, model, seed, rehearsal):
   64|     need(digest(receipt)==pinned_receipt, "receipt sha")
   65|     b = json.loads(receipt.read_bytes())
   66|     n = b.pop("predictions")
   67|     need(b.pop("sqlite_bytes")==path.stat().st_size and b.pop("prediction_sha256")==digest(path), "file")
   68|     need((b["model"],b["seed"],b["rehearsal"])==(model,seed,rehearsal) and
   69|          b["action_table_sha256"]==digest(native), "source")
   70|     db=sqlite3.connect(path.resolve().as_uri()+"?mode=ro&immutable=1",uri=True)
   71|     try:
   72|         m=metadata(db,b)
   73|         need(db.execute("SELECT count(*) FROM predictions").fetchone()[0]==n, "receipt count")
   74|         return db,m,n
   75|     except Exception:
   76|         db.close()
   77|         raise
   78| 
   79| def physical(r):
   80|     slots, outside = r["slots"],r["outside"]
   81|     yield ("S0",-1,-1),"S0",slots,None,None
   82|     for kind in ("D","R","O"):
   83|         for i in range(1,len(slots)):
   84|             prefix=slots[:i]+slots[i+1:]
   85|             if kind=="R":
   86|                 for j,actor in enumerate(outside):
   87|                     yield (kind,i,j),f"R:{i}:{j}",prefix+[actor],slots[i],actor
   88|             elif kind=="D":
   89|                 yield (kind,i,-1),f"D:{i}",prefix,slots[i],None
   90|             else:
   91|                 yield (kind,i,-1),f"O:{i}",prefix+[slots[i]],slots[i],slots[i]
   92| 
   93| def decode(row, meta, r, expected):
   94|     model,seed,ck,w,sdc,anchor,action,ids,old,new,k,xy,scores=row
   95|     key,label,used,o,i=expected
   96|     need((model,seed,ck,w,sdc,anchor)==(meta["model"],meta["seed"],meta["checkpoint_sha256"],
   97|                                            r["id"],r["slots"][0],20), "source identity")
   98|     need((action,json.loads(ids),old,new)==(label,used,o,i), "physical action")
   99|     need(isinstance(xy,bytes) and len(xy)==5760 and isinstance(scores,bytes) and len(scores)==48, "blob length")
  100|     paths=np.frombuffer(xy,"<f8").reshape(6,60,2)
  101|     s=np.frombuffer(scores,"<f8")
  102|     need(np.isfinite(paths).all() and np.isfinite(s).all(), "finite")
  103|     need(type(k) is int and k==int(np.argmax(s)), "first maximum")
  104|     return key,paths[:,:30],s,k
  105| 
  106| def window(db,meta,r,s0=False):
  107|     rows={row[6]:row for row in db.execute("SELECT * FROM predictions WHERE window_id=?",(r["id"],))}
  108|     n,L=len(r["slots"])-1,len(r["outside"])
  109|     need(K==31 and len(rows)==(1 if s0 else 1+2*n+K*L), "window count")
  110|     for expected in physical(r):
  111|         need(expected[1] in rows,"missing action")
  112|         yield decode(rows.pop(expected[1]),meta,r,expected)
  113|         if s0: break
  114|     need(not rows,"extra action")
  115| 
  116| def extraction(path, metadata_file, receipt, roster_map, native, seed):
  117|     """CL1087. Check only bound S0 bytes in memory via the same schema and decoder."""
  118|     log=receipt.read_text("utf-8-sig").splitlines()
  119|     header=next(l for l in log if l.startswith("METADATA "))
  120|     bound={k:json.loads(v) for k,v in json.loads(header[9:]).items()}
  121|     need(bound["seed"]==seed and bound["model"]=="densetnt" and bound["rehearsal"] is False
  122|          and bound["action_table_sha256"]==digest(native),"source")
  123|     exitline=next(l for l in log if l.startswith("EXIT 0 "))
  124|     need(log[-1]=="RESULT OK" and "HOST <HOST-NAME-133> SEED "+str(seed) in "\n".join(log)
  125|          and Path(exitline.split(" LOCAL ")[1].split(" BYTES ")[0])==path.resolve(),"provenance")
  126|     expect=exitline.split(" SHA256 ")[1]
  127|     actual=digest(path)
  128|     print(seed,"compressed SHA observed",actual,"expected",expect)
  129|     need(actual==expect,"gzip")
  130|     db=sqlite3.connect(":memory:")
  131|     try:
  132|         db.execute("PRAGMA temp_store=MEMORY")
  133|         for ddl in SCHEMA: db.execute(ddl)
  134|         db.executemany("INSERT INTO metadata VALUES (?,?)",
  135|                        [(k,json.dumps(v)) for k,v in json.loads(metadata_file.read_bytes()).items()])
  136|         meta=metadata(db,bound)
  137|         h=hashlib.sha256()
  138|         n=0
  139|         with gzip.open(path,"rb") as src:
  140|             while True:
  141|                 hdr=src.read(12)
  142|                 if not hdr: break
  143|                 a,b,c=struct.unpack("<III",hdr)
  144|                 need(0<a<65536 and (b,c)==(5760,48),"record size")
  145|                 payload=src.read(a+b+c)
  146|                 need(len(payload)==a+b+c,"truncated")
  147|                 h.update(hdr+payload)
  148|                 fields=json.loads(payload[:a])
  149|                 need(len(fields)==11 and fields[6]=="S0", "only S0")
  150|                 db.execute("INSERT INTO predictions VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)",
  151|                            (*fields,payload[a:a+b],payload[a+b:]))
  152|                 n+=1
  153|         target=next(l for l in log if l.startswith("LOCAL_STREAM ")).split()[-1]
  154|         print(seed,"stream SHA observed",h.hexdigest(),"expected",target)
  155|         need(h.hexdigest()==target and f"ROWS {n} STREAM_SHA256 {target} WINDOWS {n} ZERO_ROW_WINDOWS 0" in log,"stream")
  156|         need(n==len(roster_map)==5858,"row count")
  157|         checked=sum(1 for r in roster_map.values() for _ in window(db,meta,r,True))
  158|         print(seed,"format/finite/first maximum observed",checked,"expected",5858,flush=True)
  159|         need(checked==5858,"checked count")
  160|     finally:
  161|         db.close()
````

===== 附件 C20：p01/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl298_core.py（读本包 p01；SHA-256 a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6；443 行）=====

````python
    1| """CL298 extended core (SPEC_CL298_v0_2.md ee74e296...): one fit per seed, dataset-independent.
    2| 
    3| Single entry `score_ext` (the counterpart of CL279 analysis_core.run/score_errors): the caller injects the window table
    4| (dev), the F0 matrix, the stored ledger actions, the error y0 - y (from its own truth source), the aggregator, the keep
    5| masks and the P6 grid.  Nothing here opens a file.  The bound modules are imported unchanged; the statements taken from
    6| cl259_run.run (f3b87a55...) and cl290_run.run (d976dac9...) keep their order, batches and float64 arithmetic:
    7| 
    8|   tables     analysis_core.correction_tables (shared strict path) -> C-med (P10, P3 fallback) per exclusion set;
    9|              P10 strata of the same build_prior call kept for N6.
   10|   residuals  R_of / Rout / G_c as cl259_run.py:231-236.
   11|   ridge      fit / pred / BASEB (F0) as cl290_run.py:384-414 (= cl259_run.py:254-291).
   12|   C, CG      cl259_run.py:277-313 (F0 branch), selection by cl244_core.select_lam_alpha / cl253_core.select_joint3.
   13|   pass 2     per replaceable window: scoring call (label-free; menu of the source window, prior lam * rhat of the
   14|              receiving window) then a separate realisation call (cl259_core.window_realized with the receiving
   15|              window's residuals).  S: source = the window itself; S_donor: source = first_donor(w).
   16|   S, S_donor cl290_run.py:555-590 (s_arm / lam_keys).
   17|   N1-N6      cl259_run.py:460-529 (F0 only).
   18|   M1, M2     cl290_run.py:777-803 (outer folds only, no tuning).
   19|   N6-1se     SPEC_CL298_v0_2.md section 4 (addendum 04 draft v0.5 section 6; NOT FROZEN in addendum 04).
   20| """
   21| import math
   22| from types import SimpleNamespace
   23| 
   24| import numpy as np
   25| 
   26| import analysis_core as AC
   27| import cl240_core as C
   28| import cl243_core as P
   29| import cl244_core as Q
   30| import cl245_core as Z
   31| import cl248_core as W
   32| import cl253_core as K5
   33| import cl259_core as K9
   34| 
   35| N_FOLDS = 5
   36| RSS_LIMIT_GB = 12.0
   37| UNFROZEN = '补充说明 04 未冻结'
   38| N_ARMS = tuple('%s|F0' % nm for nm in K9.N_ARMS)
   39| GATED = ('CG|F0', 'S|F0', 'Sdonor|F0') + N_ARMS + ('M1', 'M2', 'N6-1se')
   40| 
   41| 
   42| class ResourceStop(RuntimeError):
   43|     pass
   44| 
   45| 
   46| class N6SEStop(RuntimeError):
   47|     """N6-1se: fewer than two units in the inner holdout -> the sample SE is undefined; stop and report."""
   48| 
   49| 
   50| def rss_gb():
   51|     try:
   52|         with open('/proc/self/status') as f:
   53|             for line in f:
   54|                 if line.startswith('VmRSS:'):
   55|                     return float(line.split()[1]) / 1048576.0
   56|     except OSError:
   57|         return None
   58|     return None
   59| 
   60| 
   61| def rss_check(where, chk):
   62|     g = rss_gb()
   63|     chk.setdefault('rss_gb', {})[where] = g
   64|     if g is not None and g > RSS_LIMIT_GB:
   65|         raise ResourceStop('resident memory %.2f GB exceeds %.0f GB at %s' % (g, RSS_LIMIT_GB, where))
   66| 
   67| 
   68| def lam_out(v):
   69|     return 'dir' if v == K9.DIR else v
   70| 
   71| 
   72| # ------------------------------------------------------------------------------------------------ units for N6-1se
   73| def scenario_units(dev, z, keep):
   74|     """WOMD: one unit per kept scenario (all of them, zeros included)."""
   75|     return np.asarray(z, dtype=np.float64)[np.asarray(keep, dtype=bool)]
   76| 
   77| 
   78| def day_units(dev, z, keep):
   79|     """nuPlan form (synthetic checks only): per recording the mean over its kept windows, per vehicle-day the mean over
   80|     its recordings with a kept window; one value per day with a kept window (zeros included)."""
   81|     z = np.asarray(z, dtype=np.float64); keep = np.asarray(keep, dtype=bool)
   82|     by_rec = {}
   83|     for k in np.flatnonzero(keep):
   84|         by_rec.setdefault(int(dev.rec[k]), []).append(k)
   85|     by_day = {}
   86|     for r, ks in sorted(by_rec.items()):
   87|         by_day.setdefault(int(dev.day[ks[0]]), []).append(math.fsum(z[ks]) / len(ks))
   88|     return np.array([math.fsum(v) / len(v) for _, v in sorted(by_day.items())], dtype=np.float64)
   89| 
   90| 
   91| def select_1se(rows, u_star, se):
   92|     """N6-1se threshold choice among the 12 original P6 rows of (alpha*, kappa*): U >= U* - SE, then the lowest rate,
   93|     then the smallest grid number.  No SEL_TOL_MM, no new quantile."""
   94|     ok = [c for c in rows if c['U'] >= u_star - se]
   95|     return min(ok, key=lambda c: (c['rate'], c['grid']))
   96| 
   97| 
   98| # ------------------------------------------------------------------------------------------------ scoring / realisation
   99| def score_menu(Y, s0, sw, pri, chunk=64):
  100|     """Scoring call (label-free): cl243_core.dhat on the source window's original action axis Y for every prior of pri,
  101|     first maximum over the swap rows in ledger order (cl259_core.pick_dhat).  Returns (score (P,), j (P,))."""
  102|     return K9.pick_dhat(Y, s0, sw, pri, chunk=chunk)[0]
  103| 
  104| 
  105| def realize_menu(Y, s0, sw, res5, a_p, j):
  106|     """Realisation call: realised gains of the source menu under the receiving window's residuals res5 (5, 30, 2)
  107|     (cl259_core.window_realized), taken at the already fixed swap index j of each prior (outer fold a_p)."""
  108|     return K9.window_realized(Y, s0, sw, res5)[a_p, j]
  109| 
  110| 
  111| _G = None
  112| 
  113| 
  114| def _p2(k):
  115|     return pass2_window(_G, k)
  116| 
  117| 
  118| def pass2_window(G, k):
  119|     acts, donor, base_of, R_of, fold = G['acts'], G['donor'], G['base_of'], G['R_of'], G['fold']
  120|     a_p, ch = G['a_p'], G['chunk']
  121|     pri = K9.prior_stack(base_of(k), K9.LAM8)[G['pri_run']]
  122|     Y, kind = acts[k]['Y'], acts[k]['kind']
  123|     s0 = int(np.flatnonzero(kind == C.A_S0)[0]); sw = kind == C.A_REP
  124|     sS, jS = score_menu(Y, s0, sw, pri, ch)
  125|     d = int(donor[k])
  126|     if d >= 0:
  127|         Yd, kd = acts[d]['Y'], acts[d]['kind']
  128|         s0d = int(np.flatnonzero(kd == C.A_S0)[0]); swd = kd == C.A_REP
  129|         sD, jD = score_menu(Yd, s0d, swd, pri, ch)
  130|     # ---- realisation (after the winners are fixed); residuals of the receiving window k
  131|     g = int(fold[k])
  132|     res5 = np.stack([R_of[Z.model_key(a, g)][k] for a in range(N_FOLDS)])
  133|     uS = realize_menu(Y, s0, sw, res5, a_p, jS)
  134|     if d >= 0:
  135|         uD = realize_menu(Yd, s0d, swd, res5, a_p, jD)
  136|     else:
  137|         sD = np.full(len(pri), np.nan); jD = np.full(len(pri), -1, dtype=np.int64); uD = np.full(len(pri), np.nan)
  138|     return k, (sS, jS, uS), (sD, jD, uD)
  139| 
  140| 
  141| # ------------------------------------------------------------------------------------------------ main entry
  142| def score_ext(dev, X, Y0, E, acts, donor, pc, agg, keep_of, *, strict_tables, external=None, n6_1se_units=None,
  143|               workers=1, chunk=64, folds_run=None, log=print, _debug=None):
  144|     """dev: n, window_id, fold, day, rec, v0, repl.  X (n, 36): F0 matrix (rows of non-replaceable windows unused).
  145|     Y0, E (n, 30, 2): S0 Top-1 and y0 - y.  acts {k: {'Y', 'kind', 'M6', 'k0'}} for every replaceable window k (Y: full
  146|     float64 Top-1 action axis of the ledger).  donor (n,): first_donor.  pc: grid_thresholds, SEL_TOL_MM.
  147|     agg(dev, values, keep) -> {'mean'}.  keep_of(a): windows outside outer fold a.  n6_1se_units: None (skip N6-1se)
  148|     or units(dev, z, keep).  folds_run: outer folds to run (timing only; default all).  _debug: synthetic tests only (a
  149|     dict that receives references to intermediate objects; it changes no computation)."""
  150|     global _G
  151|     chk = {}
  152|     n = dev.n
  153|     fold, day, rec, v0, repl = dev.fold, dev.day, dev.rec, dev.v0, dev.repl
  154|     folds_run = list(range(N_FOLDS)) if folds_run is None else list(folds_run)
  155|     r_idx = np.flatnonzero(repl)
  156|     n_rep = int(len(r_idx))
  157|     pos_r = np.full(n, -1, dtype=np.int64); pos_r[r_idx] = np.arange(n_rep)
  158|     grid_api = SimpleNamespace(grid_thresholds=pc.grid_thresholds, agg3=agg)
  159|     tol = pc.SEL_TOL_MM
  160|     keys = Z.all_keys(3)
  161|     allowed = {K: ~np.isin(fold, sorted(K)) for K in keys}
  162|     elig = {K: repl & allowed[K] for K in keys}
  163|     if not (E.shape == (n, 30, 2) and Y0.shape == (n, 30, 2) and np.isfinite(E).all()):
  164|         raise ValueError('error / S0 arrays')
  165|     # ================================================================ C-med tables (shared strict path), residuals
  166|     tables = AC.correction_tables(dev, E, keys, elig, strict_tables)
  167|     strata10 = {K: P.build_prior(E, v0, day, rec, elig[K], 'P10')['strata'] for K in keys if len(K) <= 2}
  168| 
  169|     def et(K, k):
  170|         return tables[Z.resid_key(K, fold[k])][k]
  171|     R_of = {K: np.stack([E[k] - et(K, k) for k in range(n)]) for K in keys if len(K) <= 2}
  172|     Rout = np.stack([R_of[frozenset({int(fold[k])})][k] for k in range(n)])
  173|     Etil = np.stack([tables[frozenset({int(fold[k])})][k] for k in range(n)])
  174|     Gc = Q.corr_gain(E, Etil)
  175|     ext_gain = Q.corr_gain(E, external(v0)) if external is not None else None
  176|     del tables, Etil
  177|     rss_check('after_tables', chk)
  178|     # ================================================================ ridge fits, BASEB (F0)
  179|     fits = {}
  180| 
  181|     def fit(K, alpha):
  182|         key = (K, alpha)
  183|         if key not in fits:
  184|             m = allowed[K] & repl
  185|             fits[key] = Q.Ridge(X[m], R_of[K][m].reshape(-1, 60), alpha)
  186|         return fits[key]
  187| 
  188|     def pred(K, alpha, idx):
  189|         return fit(K, alpha).predict(X[idx]).reshape(-1, 30, 2)
  190|     BASEB = {}
  191|     for alpha in K5.ALPHAS_B:
  192|         BASEB[alpha] = {a: np.zeros((n, 30, 2)) for a in range(N_FOLDS)}
  193|     for a in range(N_FOLDS):
  194|         tr = np.flatnonzero((fold != a) & repl)
  195|         for alpha in K5.ALPHAS_B:
  196|             ph = np.empty((len(tr), 30, 2))
  197|             for b in range(N_FOLDS):
  198|                 if b == a:
  199|                     continue
  200|                 mb = fold[tr] == b
  201|                 ph[mb] = pred(Z.model_key(a, b), alpha, tr[mb])
  202|             for g_ in range(N_FOLDS):
  203|                 m = np.flatnonzero((fold == g_) & repl)
  204|                 BASEB[alpha][a][m] = ph[fold[tr] == g_] if g_ != a else pred(frozenset({a}), alpha, m)
  205|     # ================================================================ C, CG (F0)
  206|     TOT, INC, ACT, PF = {'baseline': Gc}, {}, {}, {}
  207|     incC = np.zeros(n); incCG = np.zeros(n); actCG = np.zeros(n, dtype=bool)
  208|     PF['C|F0'], PF['CG|F0'] = [], []
  209|     for a in folds_run:
  210|         keep = keep_of(a)
  211|         tr = np.flatnonzero((fold != a) & repl); te = np.flatnonzero((fold == a) & repl)
  212|         Rtr = np.stack([R_of[Z.model_key(a, fold[k])][k] for k in tr])
  213|         cC, cG = [], []
  214|         for alpha in K5.ALPHAS_B:
  215|             ph = BASEB[alpha][a][tr]
  216|             for lam in K5.LAM_C_B:
  217|                 inc = np.zeros(n); inc[tr] = K5.c_outer(Rtr, ph, lam)
  218|                 cC.append({'lam': lam, 'alpha': alpha, 'U': agg(dev, inc, keep)['mean']})
  219|             for lam in K5.LAM_GATED_B:
  220|                 p = lam * ph
  221|                 for c in Z.grid_candidates(grid_api, dev, W.gate_score(p), Q.corr_gain(Rtr, p), tr, keep):
  222|                     c['lam'] = lam; c['alpha'] = alpha
  223|                     cG.append(c)
  224|         chC = Q.select_lam_alpha(cC)
  225|         incC[te] = K5.c_outer(Rout[te], BASEB[chC['alpha']][a][te], chC['lam'])
  226|         chG = K5.select_joint3(cG, tol)
  227|         gi, ga, _ = K5.cg_outer(Rout[te], BASEB[chG['alpha']][a][te], chG['lam'], chG['tau'])
  228|         incCG[te], actCG[te] = gi, ga
  229|         PF['C|F0'].append({'outer_fold': a, 'chosen': {'alpha': chC['alpha'], 'lam': chC['lam'], 'inner_U': chC['U']}})
  230|         PF['CG|F0'].append({'outer_fold': a, 'chosen': chG})
  231|     TOT['C|F0'], INC['C|F0'], ACT['C|F0'] = Gc + incC, incC, repl.copy()
  232|     TOT['CG|F0'], INC['CG|F0'], ACT['CG|F0'] = Gc + incCG, incCG, actCG
  233|     rss_check('after_C_CG', chk)
  234|     # ================================================================ pass 2: scoring then realisation (memory only)
  235|     AB = [(a, alpha) for a in range(N_FOLDS) for alpha in K9.ALPHAS]
  236|     ab_pos = {x: j for j, x in enumerate(AB)}
  237|     a_of = np.array([a for a, _ in AB], dtype=np.int64)
  238|     NA, N8 = len(AB), len(K9.LAM8)
  239|     set_run = [j for j, (a, _) in enumerate(AB) if a in folds_run]
  240|     pri_run = np.array([j * N8 + li for j in set_run for li in range(N8)], dtype=np.int64)
  241|     ip_, il_ = pri_run // N8, pri_run % N8
  242| 
  243|     def base_of(k):
  244|         return np.stack([BASEB[alpha][a][k] for a, alpha in AB])
  245|     SS = {nm: (np.full((NA, N8, n), np.nan), np.full((NA, N8, n), -1, dtype=np.int64), np.full((NA, N8, n), np.nan))
  246|           for nm in ('S', 'donor')}
  247|     _G = {'acts': acts, 'donor': donor, 'base_of': base_of, 'R_of': R_of, 'fold': fold, 'a_p': a_of[ip_],
  248|           'chunk': int(chunk), 'pri_run': pri_run}
  249| 
  250|     def store(res):
  251|         k, s_, d_ = res
  252|         for nm, v in (('S', s_), ('donor', d_)):
  253|             for t in range(3):
  254|                 SS[nm][t][ip_, il_, k] = v[t]
  255|     ks = [int(k) for k in r_idx]
  256|     if workers > 1:
  257|         import multiprocessing as mp
  258|         with mp.get_context('fork').Pool(int(workers)) as pool:
  259|             for cnt, res in enumerate(pool.imap(_p2, ks, chunksize=4)):
  260|                 store(res)
  261|                 if (cnt + 1) % 500 == 0:
  262|                     log('pass 2 %d/%d windows' % (cnt + 1, n_rep))
  263|                     rss_check('pass2', chk)
  264|     else:
  265|         for cnt, k in enumerate(ks):
  266|             store(pass2_window(_G, k))
  267|             if (cnt + 1) % 500 == 0:
  268|                 log('pass 2 %d/%d windows' % (cnt + 1, n_rep))
  269|                 rss_check('pass2', chk)
  270|     _G = None
  271|     rss_check('after_pass2', chk)
  272| 
  273|     # ================================================================ S, S_donor (s_arm / lam_keys)
  274|     def s_arm(store_nm, chooser):
  275|         act = np.zeros(n, dtype=bool); inc = np.zeros(n); jch = np.full(n, -1, dtype=np.int64); sels = []
  276|         for a in folds_run:
  277|             keep = keep_of(a)
  278|             tr = r_idx[fold[r_idx] != a]; te = r_idx[fold[r_idx] == a]
  279|             cands = []
  280|             for alpha in K9.ALPHAS:
  281|                 for li, lam in enumerate(K9.LAM8):
  282|                     p_ = ab_pos[(a, alpha)]
  283|                     s_, u_ = SS[store_nm][0][p_, li], SS[store_nm][2][p_, li]
  284|                     for c in Z.grid_candidates(grid_api, dev, s_[tr], u_[tr], tr, keep):
  285|                         c['lam'] = lam; c['alpha'] = alpha
  286|                         c['_x'] = (store_nm, alpha, li, lam)
  287|                         cands.append(c)
  288|             ch = chooser(cands)
  289|             _, alpha, li, lam = ch['_x']
  290|             p_ = ab_pos[(a, alpha)]
  291|             s_, j_, u_ = (v_[p_, li] for v_ in SS[store_nm])
  292|             on = te[np.isfinite(s_[te]) & (s_[te] > ch['tau'])]
  293|             act[on] = True; inc[on] = u_[on]; jch[on] = j_[on]
  294|             o = {k_: v_ for k_, v_ in ch.items() if k_ != '_x'}
  295|             o['lam'] = lam_out(o['lam'])
  296|             sels.append({'outer_fold': a, 'chosen': o})
  297|         return act, inc, jch, sels
  298|     actS, incS, jS, PF['S|F0'] = s_arm('S', lambda cs: K5.select_joint3(cs, tol))
  299|     TOT['S|F0'] = Z.total_with_action(Gc, actS, incS); INC['S|F0'] = np.where(actS, incS, 0.0); ACT['S|F0'] = actS
  300|     actD, incD, jD, PF['Sdonor|F0'] = s_arm('donor', lambda cs: K9.select_s(cs, tol))
  301|     TOT['Sdonor|F0'] = Z.total_with_action(Gc, actD, incD); INC['Sdonor|F0'] = np.where(actD, incD, 0.0)
  302|     ACT['Sdonor|F0'] = actD
  303|     del SS
  304|     rss_check('after_S', chk)
  305|     # ================================================================ N1-N6 (F0)
  306|     n6fit = {K: K9.n6_fit(R_of[K][elig[K]], strata10[K][elig[K]]) for K in keys if len(K) <= 2}
  307|     chk['N6_layers_per_exclusion_set'] = {'min': int(min(len(v_) for v_ in n6fit.values())),
  308|                                           'max': int(max(len(v_) for v_ in n6fit.values()))}
  309|     fcache = {}
  310| 
  311|     def fields(arm, a, alpha):
  312|         key = (arm, a, alpha)
  313|         if key not in fcache:
  314|             rh = BASEB[alpha][a][r_idx]
  315|             if arm in ('N1', 'N3', 'N4'):
  316|                 u = rh if arm == 'N1' else (K9.n3_field(rh) if arm == 'N3' else
  317|                                             np.stack([K9.n4_field(rh[j], acts[int(k)]['M6'], acts[int(k)]['k0'])
  318|                                                       for j, k in enumerate(r_idx)]))
  319|                 fcache[key] = {'u': u, 'g': W.gate_score(rh)}
  320|             elif arm in ('N2', 'N5'):
  321|                 fcache[key] = {'rh': rh}
  322|             else:
  323|                 V = np.zeros((n_rep, 30, 2)); mk = np.zeros(n_rep); has = np.zeros(n_rep, dtype=bool)
  324|                 for g_ in range(N_FOLDS):
  325|                     K = Z.model_key(a, g_)
  326|                     m = np.flatnonzero(fold[r_idx] == g_)
  327|                     V[m], mk[m], has[m] = K9.n6_lookup(n6fit[K], strata10[K][r_idx[m]])
  328|                 fcache[key] = {'V': V, 'mk': mk, 'has': has, 'ip': K9.n6_inner(rh, V)}
  329|         return fcache[key]
  330| 
  331|     def corr(arm, a, alpha, prm, sel_):
  332|         F = fields(arm, a, alpha)
  333|         if arm in ('N1', 'N3', 'N4'):
  334|             c, ok = K9.step_corr(F['u'][sel_], prm['p'])
  335|             return c, K9.gate_nan(F['g'][sel_], ok)
  336|         if arm == 'N2':
  337|             c, ok = K9.n2_corr(F['rh'][sel_], prm['p'])
  338|             return c, K9.gate_nan(W.gate_score(F['rh'][sel_]), ok)
  339|         if arm == 'N5':
  340|             c, sd_, ok = K9.n5_corr(F['rh'][sel_], prm['lam'], prm['b'])
  341|             return c, K9.gate_nan(sd_, ok)
  342|         c, aip, ok = K9.n6_corr(F['ip'][sel_], F['V'][sel_], F['mk'][sel_], F['has'][sel_], prm['p'])
  343|         return c, K9.gate_nan(aip, ok)
  344|     grids = {nm: [{'p': s} for s in K9.STEPS] for nm in ('N1', 'N2', 'N3', 'N4')}
  345|     grids['N5'] = [{'lam': lam, 'b': b} for lam in K9.LAM8 for b in K9.STEPS]
  346|     grids['N6'] = [{'p': kp} for kp in K9.KAPPAS]
  347|     forced = {}
  348|     n6 = {}                                                   # per a: chosen row, its 12 rows, tr / te
  349|     c6_out = np.zeros((n, 30, 2))
  350|     for full_nm in N_ARMS:
  351|         arm = full_nm.split('|')[0]
  352|         chooser = K9.select_n5 if arm == 'N5' else K9.select_step
  353|         inc = np.zeros(n); act = np.zeros(n, dtype=bool); sels = []; nforced = 0
  354|         for a in folds_run:
  355|             keep = keep_of(a)
  356|             tr = np.flatnonzero((fold != a) & repl); te = np.flatnonzero((fold == a) & repl)
  357|             Rtr = np.stack([R_of[Z.model_key(a, fold[k])][k] for k in tr])
  358|             ptr, pte = pos_r[tr], pos_r[te]
  359|             cands = []
  360|             for alpha in K9.ALPHAS:
  361|                 for prm in grids[arm]:
  362|                     c, sc = corr(arm, a, alpha, prm, ptr)
  363|                     for cd in Z.grid_candidates(grid_api, dev, sc, Q.corr_gain(Rtr, c), tr, keep):
  364|                         cd['alpha'] = alpha
  365|                         cd.update(prm)
  366|                         cands.append(cd)
  367|             ch = chooser(cands, tol)
  368|             c, sc = corr(arm, a, ch['alpha'], ch, pte)
  369|             gi, ga = W.gated(Q.corr_gain(Rout[te], c), sc, ch['tau'])
  370|             inc[te], act[te] = gi, ga
  371|             nforced += int(np.sum(~np.isfinite(sc)))
  372|             sels.append({'outer_fold': a, 'chosen': dict(ch)})
  373|             if arm == 'N6':
  374|                 c6_out[te] = np.where(ga[:, None, None], c, 0.0)
  375|                 rows = [cd for cd in cands if cd['alpha'] == ch['alpha'] and cd['p'] == ch['p']]
  376|                 n6[a] = {'ch': ch, 'rows': rows, 'tr': tr, 'te': te, 'Rtr': Rtr, 'ptr': ptr, 'pte': pte, 'keep': keep,
  377|                          'c': c, 'sc': sc}
  378|             rss_check('N_%s_a%d' % (arm, a), chk)
  379|         TOT[full_nm], INC[full_nm], ACT[full_nm] = Gc + inc, inc, act
  380|         PF[full_nm] = sels
  381|         forced[full_nm] = nforced
  382|     chk['N_forced_not_acting_outer_windows'] = forced
  383|     # ================================================================ N6-1se (addendum 04 not frozen)
  384|     if n6_1se_units is not None:
  385|         inc1 = np.zeros(n); act1 = np.zeros(n, dtype=bool); sels1 = []
  386|         for a in folds_run:
  387|             x = n6[a]; ch = x['ch']; tr, te = x['tr'], x['te']
  388|             ci, sci = corr('N6', a, ch['alpha'], ch, x['ptr'])
  389|             gii, gai = W.gated(Q.corr_gain(x['Rtr'], ci), sci, ch['tau'])
  390|             z = np.zeros(n); z[tr] = gii
  391|             zu = n6_1se_units(dev, z, x['keep'])
  392|             D = int(len(zu))
  393|             if D < 2:
  394|                 raise N6SEStop('N6-1se: outer fold %d has D = %d units (< 2)' % (a, D))
  395|             se = float(np.std(zu, ddof=1) / math.sqrt(D))
  396|             if len(x['rows']) != 12:
  397|                 raise RuntimeError('N6-1se: expected the 12 P6 rows of (alpha*, kappa*), got %d' % len(x['rows']))
  398|             ch1 = select_1se(x['rows'], ch['U'], se)
  399|             gi1, ga1 = W.gated(Q.corr_gain(Rout[te], x['c']), x['sc'], ch1['tau'])
  400|             inc1[te], act1[te] = gi1, ga1
  401|             o = dict(ch1)
  402|             o.update({'U_star': ch['U'], 'tau_star': ch['tau'], 'SE': se, 'D_units': D,
  403|                       'agg_z_equals_U_star': bool(agg(dev, z, x['keep'])['mean'] == ch['U']), 'flag': UNFROZEN})
  404|             sels1.append({'outer_fold': a, 'chosen': o})
  405|         TOT['N6-1se'], INC['N6-1se'], ACT['N6-1se'] = Gc + inc1, inc1, act1
  406|         PF['N6-1se'] = sels1
  407|     # ================================================================ M1, M2 (outer only, no tuning)
  408|     incM1 = np.zeros(n); actM1 = np.zeros(n, dtype=bool)
  409|     incM2 = np.zeros(n); actM2 = np.zeros(n, dtype=bool); n_m1_g0 = 0; n_m2_nodonor = 0
  410|     act6 = ACT['N6|F0']
  411|     for a in folds_run:
  412|         ch = n6[a]['ch']
  413|         te = np.flatnonzero((fold == a) & repl)
  414|         pte = pos_r[te]
  415|         F = fields('N6', a, ch['alpha'])
  416|         rh = BASEB[ch['alpha']][a][te]
  417|         on6 = act6[te]
  418|         g_ = W.gate_score(rh)
  419|         use = on6 & (g_ > 0)
  420|         n_m1_g0 += int(np.sum(on6 & ~(g_ > 0)))
  421|         cM1 = np.where(use[:, None, None], (ch['p'] * (F['mk'][pte] / np.where(use, g_, 1.0)))[:, None, None] * rh, c6_out[te])
  422|         cM1 = np.where(on6[:, None, None], cM1, 0.0)
  423|         incM1[te] = np.where(on6, Q.corr_gain(Rout[te], cM1), 0.0); actM1[te] = on6
  424|         dte = donor[te]
  425|         hasd = dte >= 0
  426|         n_m2_nodonor += int(np.sum(~hasd))
  427|         rhd = np.zeros((len(te), 30, 2))
  428|         rhd[hasd] = BASEB[ch['alpha']][a][dte[hasd]]
  429|         ip2 = K9.n6_inner(rhd, F['V'][pte])
  430|         c2, aip2, ok2 = K9.n6_corr(ip2, F['V'][pte], F['mk'][pte], F['has'][pte] & hasd, ch['p'])
  431|         gi2, ga2 = W.gated(Q.corr_gain(Rout[te], c2), K9.gate_nan(aip2, ok2), ch['tau'])
  432|         incM2[te], actM2[te] = gi2, ga2
  433|     TOT['M1'], INC['M1'], ACT['M1'] = Gc + incM1, incM1, actM1
  434|     TOT['M2'], INC['M2'], ACT['M2'] = Gc + incM2, incM2, actM2
  435|     chk['M1_acted_with_g_rhat_0_kept_c6'] = n_m1_g0
  436|     chk['M2_windows_without_donor'] = n_m2_nodonor
  437|     if _debug is not None:
  438|         _debug.update(BASEB=BASEB, fields=fields, act6=act6, c6_out=c6_out, n6=n6, Rout=Rout, donor=donor, pos_r=pos_r)
  439|     else:
  440|         del fcache
  441|     rss_check('end', chk)
  442|     return SimpleNamespace(baseline=Gc, external=ext_gain, totals=TOT, increments=INC, acted=ACT, per_fold=PF,
  443|                            s_choice=jS, donor_choice=jD, checks=chk)
````

===== 附件 D：读本包里没附全文的模块（22 份；与 S5 正控同一份包的同一字节）=====

- p01/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/basis1308.py：SHA-256 cfb3a77bc6d4aec6f773dfb8f602e99d32a414598e34b42b5fc47ef5a49c99e9，2523 字节
- p01/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/dual1308.py：SHA-256 0f6c503067c2e9e82c1621e43816efcfaa1ca060cd946bc8a8b0ca697304a66e，3337 字节
- p01/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/gain20.py：SHA-256 2b84beab945280e86ba43eeab7e0c051d056b3ce8ff756f727d259a810d5950a，6372 字节
- p01/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/tables21.py：SHA-256 385bcae506d5f0a514497d125aa2468da15040a17acbd6963615f1a7209c40b0，2763 字节
- p01/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/executed29.py：SHA-256 c7856e4c379aa5dc64baa1cc48ebfcd9a9d68704820507e5eaf7c33fd6840278，10610 字节
- p01/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/paper_routes23.py：SHA-256 69aa79a3c1a34a0d64b944d6147c48939dd30968f35cb423d8ba78cfadbffbec，2438 字节
- p01/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/receipt_args.py：SHA-256 fbe61b54726985e6355541532f435d4d1298c9b19f06cb0f7c3fa40af177b04a，3047 字节
- p01/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/receive30.py：SHA-256 ca2b9b1130d8bdf26197e3bf406fc219aa8e80294f60d301cdab0a3430ce70bc，1708 字节
- p01/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/same_pass.py：SHA-256 ca6a1f34fb8b3013810d8f97f00fc6869f155dfa15fc606d237bd7f9b920cf21，6406 字节
- p01/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/fixed_history_pc.py：SHA-256 adf02613a5d4978954faad2c37bd0f91e1a6ac6dab2664c215f813dab8cce183，3489 字节
- p01/tree/cl436_womd_reader_implementation/k31_cl1027/cl1114_h/projection/projected.py：SHA-256 5fb6d2b0e44c24f52a04f8379b9ab6295a93704f58df239fdfcebc418a28c3e1，13531 字节
- p01/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl247_core.py：SHA-256 4234d407a9d2a1a5632e5a5c21efb92f440e7ce5d563216a3a700adf1b65a4db，8118 字节
- p01/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/common.py：SHA-256 01b2b80b24dc0d1bfb981467c123847af9479d42db87cd63c4cc9db2284fb4f4，4172 字节
- p01/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/draws.py：SHA-256 edc4aee1d9daab37eff39e51bbb8edecc86116e95ad5dfdb9976284e34c1ee90，6781 字节
- p01/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/items18.py：SHA-256 0d06e9c3d0bf69a2d6643596bd19456eee9ead89a7b390dab67e021122a1cb3a，15030 字节
- p01/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/projection_sign.py：SHA-256 c223652409978cdb92478568b430623b0026fb4ac0b73663f2b7af0b46c79244，13024 字节
- p01/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/projection_sign_joint.py：SHA-256 fcef416ca01d0969fc44625eb93b7107b10036d6f6969329791cbee07831aca2，9531 字节
- p01/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/projection_bindings.py：SHA-256 385440dc49d5ec43823046221147e88d910bc7c71c7fc1a43c4bd102ccdc529d，2398 字节
- p01/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/step1a.py：SHA-256 16278df3888569c1b601054f9ed806ef62f595ae1d44acc43e605811fb7e3244，11933 字节
- p01/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/writers.py：SHA-256 6a3935a6f2884f3500d3f1f0b91ab1e1b2ac3a15ed96b0f3569cded4b408caba，11444 字节
- p01/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/item11.py：SHA-256 20c56093c3ffb8e3b41e1ec92d2794a50ff3fec6719386868b96a0fc421e0fe6，3945 字节
- p01/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/frozen/cl172_analysis.py：SHA-256 60965bf642cfe674b2268a7f3ab4c124f09b9b0658bae2557cbe2172f7ee6b0f，20298 字节
