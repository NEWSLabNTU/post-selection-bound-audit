# NDPNet T1 首读走查表（草稿 01）

Tier 3 - 若有错，T1 的一次性真值读取可能在花掉之后失败，或读完才发现缺一项；首读批准之前都能改正 [N01]。
Action: none

科研（11），Claude Code。2026-12-23 02:32，台北时间。照负责人 12 月 23 日第三条转话第 2 项写 [C01]。**这是草稿，不是放行。** 不改入口，没有连服务器，没有读真数据。

**范围。** 从发令前检查到最后一次写盘，按真实次序。入口用第 3 版（T5\cl1329_keyan11\ndp_t1\r3\）[C02]；读本用 p01 包，行号取本机收到的那份 nl04 [C03]。原端（241 上授权、保留、收件、写主表和补充表的那一方）的代码不在我手上，相应各行只能写“原端，未核”，走查里用的是替身 [C04][C05][C06]。

**本表用的简称。**
- 快 6：快版走查 r6q，入口第 3 版，PC 构建，自造数据，策略用冒烟预算；正常一次、故障一次 [C07][C08]。
- 快 5：快版走查 r5q，入口第 2 版；正常一次、拿掉增补一次 [C09][C10]。
- 全 5：全步数走查 r5，入口第 2 版，全预算，PC；仍在跑，第一颗评分用了 8,754.8 秒 [C11]。
- 检：发令前检查 precheck_t1_r2 在本机的四次 [C12][C13][C14]。
- S5：241 上正在跑的 S5 p01。读本包相同，入口和环境不同（见第二节）。
- 判：t1_judge_r2 在快 6 两次输出上的运行 [C15][C16]。

## 一　走查表

M 指 cl1257_main 目录下的读本文件；E 指入口第 3 版的 entry30 目录。

| 步 | 做什么（进程，文件:行） | 读什么 | 留给下一步 | 会在哪里失败；花费前还是后 | 失败丢什么 | 哪次走查跑过 |
|---|---|---|---|---|---|---|
| 0 | 发令前检查：precheck_t1_r2.py 核部署树的 FILES.json、逐文件摘要、投影清单 9 个文件、增补 3c21d155…、合并会打开的 5 个文件；最后一行 RESULT [C17][C18] | 241 上部署好的 T1 树 | 不写任何文件 | 任一 STOP；花费前 | 无 | 检：PC 构建和 nl04 都 PASS，拿掉增补分别 STOP 4、STOP 3。241 上的真实部署树还没有，**未跑过** |
| 1 | 原端起进程：解释器、环境变量、CPU 绑定、内存、输出目录、cfg 与 pin、原端对象、两个收件方、训练文件的一次性读取函数 | 原端自己的授权件 | 进程环境、sys.path、模块表 | 原端自己的检查；花费前 | 无 | **未跑过**。走查用替身 [C04]。线程和内存上限见第二节 |
| 2 | entry30.bind → version()：导入读本和入口模块，逐个核入口模块摘要（含 flags31），核读本紧凑身份 bda06337… [C19][C20][C21] | 部署树里的代码文件 | 所有读本模块已导入；不写文件 | 摘要或身份不符；花费前 | 无，可重发 | 快 6、快 5、全 5，但都是 PC 构建的钉值（替换 4）[C06]。**241 本机构建的 menu28.so 钉值未在入口上跑过** |
| 3 | bind 其余：evidence_link（env_link_pc、bind_pc 比对）、training30.bind 只建目录不取表、PaperSummary、Runtime、Receipt、parent30.bind → receipt_args [C22][C23] | cfg、train_refs、source_match、admission、reviewed、projection、inventory | 单次调用 once 和交付状态；不写文件 | 比对不符；花费前 | 无 | 快 6、快 5、全 5，证据是自造的。**真实证据未跑过** |
| 4 | once()：flags31 装上，包住 main.scoring [C24] | 无 | main.scoring 被替换，直到 once 返回 | 无已知失败点 | 无 | 快 6 |
| 5 | parent30 的 handoff → same_pass.k31 → main.execute 前段检查：范围、原端 released、out 不得已存在、只许全预算、原端 verify [C25][C26][C27] | cfg、原端回答 | 无 | need 失败；花费前 | 无 | 快 6 等，原端回答是替身 |
| 6 | require_refs；adapter_r3.before → 原端 audited_inputs（入口在此做 evidence_link）→ fixed_history_pc.review；原端 verified_evidence K6_pass [C28][C29][C30] | 原端交来的审计证据、K6 回执摘要 | Runtime.linked | 证据不符；花费前 | 无 | 快 6 等，替身证据 |
| 7 | main.bind：读窗口名册、缓存、特征，核折号，按读本扫三份账本，核产量 5,858 窗、3,299,254 个动作 [C31][C32] | /mnt/evo 下的输入文件与三份账本，不含标签 | ordered 在内存；三份账本句柄打开 | 摘要、产量、顺序不符；花费前 | 无 | T1 走查用替身（替换 1）[C05]。**S5 在 241 上以 E9 范围跑过同一函数** [C33]，T1 范围只差第 48–49 行那一支 |
| 8 | 三颗的训练表：逐颗 training_disposition、bound_table（解 241 训练文件）、consume_training；第三颗后 finish [C34][C35][C36] | 241 上的训练文件，一次性读取 | 训练对象用完；三颗的表在内存 | 摘要、形状不符；花费前 | 无 | 走查用替身（替换 3）[C37]。**真实训练文件的解码未跑过** |
| 9 | out.mkdir，第一次写盘 [C38] | 无 | 输出目录存在 | 已存在、权限；花费前 | 无，但目录已建，再发要换新目录（第 364 行不许已存在）[C25] | 快 6 等 |
| 10 | 第一颗 20261006：runtime.reserve → 原端保留，**这一步开始花费** [C39][C40] | 原端交出的真值来源 | 该颗已记为用过（入口内存）[C41] | 原端拒绝；在花费点上 | 原端怎样记，**未核** | 替身 |
| 11 | source_matches → scoring：逐窗取结果、独算 ADE 核对、门槛、比率、投影、两个视图各拟合一次、逐窗写行、策略训练 [C42][C43][C44][C45] | 真值结果，逐窗 | 行和部件在内存；flags31 记下两次拟合结果 | 任何异常，包括内存超限（见第二节）和策略训练出错；**花费后** | 整个首读。没有重试 [C46] | 全 5（全预算）、快 6（冒烟预算）。**PC 上内存上限检查从不生效** [C47] |
| 12 | flags31 写两个字段：核对拟合结果能重现每行，写 N6_abstain 和 S_eligible；出错则记 null，不抛 [C48][C49] | 内存中的行与拟合结果 | 行里多两个字段 | 不抛 | 只丢这两个字段，原因只在内存 LOG [C50] | 快 6 正常和故障各一次 |
| 13 | private：建颗目录，写 actions.jsonl（只许新建）、components.npz、seed.json [C51][C52] | 内存中的结果 | 三个文件 | 盘满、字段核对；**花费后** | 整个首读 | 快 6 等（文件小） |
| 14 | runtime.accept → 原端确认该颗 [C53] | seed.json 摘要 | 原端记录 | 原端拒绝；**花费后** | 整个首读 | 替身 |
| 15 | 第二颗、第三颗：重复第 10–14 步 | 同上 | 同上 | 同上；第一颗已花 | 已读的各颗都白读 | 同上 |
| 16 | accepted：逐颗按摘要重读三个文件 [C54] | 盘上三颗的输出 | 三颗结果回到内存 | 摘要不符；**三颗都已花** | 主表和补充表出不来；盘上文件还在 | 快 6 等 |
| 17 | joint：对齐、矩阵摘要、逐颗与合并、私有分解、投影合并（读增补措辞）[C55][C56] | 内存中的三颗 | j，私有分解随后从 j 中取出 [C57] | 对齐等 need 失败；投影失败只记状态、不抛 [C10]；**花费后** | 同上 | 快 6（complete）、快 5（拿掉增补时 failed 并单独报出） |
| 18 | paper1309.build；写 joint.json、restricted_summary.json；PaperSummary 收表 [C58][C59][C60] | j 与私有分解 | 两个 JSON 文件；内存中的主表行 | 外发汇总的隐私核对；**花费后** | 若在写后失败，盘上 JSON 在，主表未交 | 快 6 等 |
| 19 | import tables29，再算 33 列补充表；补充表的异常被接住 [C61][C62] | 三颗结果与 j | side21 | **导入失败不在接住的范围内** [C62]，会在主表交出前停；花费后 | 主表未交 | 快 6 等。导入失败只靠第 0 步的文件清单防 |
| 20 | k31 收尾 → receive30 → paper29 → T1Receiver → Receipt.first（accept30 核主表）→ 原端写主表 [C63][C64] | 主表行 | 原端的主表文件 | accept30 核对不过；**花费后** | 主表未交；盘上文件在 | 替身收件方 |
| 21 | 补充表：T1Receiver 投影 → Receipt.extra（核 33 列）→ 原端写补充表 [C65][C66][C67] | side21 | 原端的补充表文件 | 投影 need 失败会抛；33 列核不过只记 invalid、不抛 | 补充表 | 替身收件方 |
| 22 | once 的收尾核对：三颗回执、主表已收、通过颗数一致；flags31 卸下 [C68] | 内存 | 返回 primary accepted 与补充表状态 | need 失败；花费后，主表已交 | 无新增损失 | 快 6 |
| 23 | 原端收尾：退出记录、计时、内存峰值 | — | 原端的记录 | — | — | **未核** |
| 24 | 收货：在受限端跑 t1_judge_r2，判合并投影，报逐颗逐视图缺标志窗数，只报个数 [C69][C15][C16] | joint.json 与三份 actions.jsonl | 屏幕输出 | 只读 | 无 | 判：正常 0 缺，故障六处 25 窗全缺 |

## 二　S5 与 T1 不同的三处（要在 T1 放行件里定）

S5 正控用的读本包与 T1 相同，但 S5 自己的入口在进程里改了三样东西，T1 的路径上没有：

1. **策略训练线程。** S5 把 torch 线程设为 1，并把策略训练的配置改为 threads=1 [C70][C71]。T1 走 main.scoring → policies.run，用的是默认配置，threads=8 [C72][C73]，训练时据此设 torch 线程数 [C74]。这样 T1 策略对照（seed.json 的 controls）的数值环境与 S5 不同；配置会写进 controls.training [C75]。主表走的两次视图拟合不经过这里。
2. **内存上限。** 读本拟合时按 RSS 设上限，默认 12 GiB，超了就停 [C76][C77]。S5 把它改成 20 GiB [C78][C79]。S5 实测峰值到 01:37 为 10.28 GiB（C 路 11,034,652,672 字节）[C80]。T1 照默认，余量约 1.7 GiB；超了会在某颗拟合中停，那时已花费。PC 上这项检查从不生效，读不到 /proc 时返回空 [C47]。
3. **CPU 与环境变量。** S5 每路绑一个核，OMP、MKL、OpenBLAS 等都设为 1 [C81][C82]。T1 的这些由原端定，代码里没有。

我的建议：T1 照 S5 的三样设置跑，由原端在调用入口之前设好，不改入口字节。这样 S5 才是在同一数值环境下为 T1 作证，S5 的实测用时也可以直接用。风险：登记若写了策略训练用 8 线程，这样做就偏离登记；登记里有没有写，我还没查。另一种做法是照代码默认跑，把差异写进披露。由统筹和负责人定。

## 三　核数、内存、用时（外推）

- **依据（241 实测，S5 p01，同一读本包）。** 每路单核，CPU 占用约 85% [C81]。进程起来后建缓存约 513 秒 [C83]。第一组（三颗评分、全预算策略训练、合并）约 3,851 秒，三路都在 3,850.8–3,852.4 秒之间 [C84][C85][C86]。峰值 10.22–10.28 GiB [C87][C80]。
- **T1 的工作量。** 一次 T1 约等于 S5 的建缓存加一组：同样三颗、同样 5,858 窗、同样全预算策略训练 [C88]。T1 多出的是：三颗训练表的解码、每颗多一次几何拟合（S5 把它省了）[C89][C88]、按摘要重读三颗、主表和补充表、原端的往返。这几项没有实测。
- **估计。** 若照 S5 的设置跑（单核，线程 1）：约 4,365 秒（513 + 3,852），再乘 S5 入口自己估时用的 1.25 [C90]，约 5,460 秒。**约 1.2 到 1.5 小时**。
- **核数：1。** 照 S5 的设置。若给 8 个核且策略训练用 8 线程，可能更快，但数值环境与 S5 不同（第二节第 1 条），速度也没有实测。
- **内存：** 预计峰值与 S5 相近，约 10.3 GiB。建议原端按 16 GiB 预留，并按第二节第 2 条定上限。
- **不用的依据。** PC 全步数走查第一颗用了 2.4 小时 [C11]，只用来走代码路径：25 个自造窗，Windows，8 线程，没有绑核；它与 241 上 S5 一组约 64 分钟的差距，原因我没有查清。DenseTNT T1 的 14.21 小时与 21.3 GiB [C91] 是另一模型、两台机器的流程，也不用。第 6 版附录己“至少约 21.7 小时”那个估计依据的是旧的 a02，本估计取代它 [C92]。
- **盘：** 没有可用的实测。按快 6 每颗约 2.5 MB、25 窗粗推，真实约几 GB；不准，建议原端留 20 GiB 以上，并定一条共享盘的规则（第四节第 6 条）。

## 四　放行前还要解决的（按技能规则，下列各项不解决不放行）

1. **原端代码不在我手上。** 第 1、10、14、20、21、23 步只能写“未核”。特别是：原端在某颗花费之前停下时，是否把该颗记为用过；第一颗花费之后任何一步出错，首读即告结束，没有重试 [C46]。
2. **第二节三处差异**，要统筹和负责人定。
3. **发令前检查只核读本包** [C17]。入口第 3 版的六个文件和 t1_judge_r2 要在放行件里按摘要钉住；要不要把它们也放进发令前检查，请统筹定（那会是检查程序的新版本，不是入口）。
4. **241 上真实钉值和真实证据从没经入口跑过**（第 2、3、8 步）。按技能规则，应在 241 上用真实的无标签输入、假真值，由真实的启动方从头跑一次。这要上 241，要另批。
5. **读完之后若在第 16–21 步失败**，盘上三颗的文件还在，但没有登记过的办法从盘上补做合并、主表和补充表。补做的办法要在首读前定。
6. **盘满**：第 13、18 步在花费后写盘。共享盘上别人可能写满，建议原端预留并定规则。
7. **NDPNet 的导出程序还没写**：照 sumx2 清单加丙节 19 个字段（证据清单另列）。

## 五　本表依据的文件

见声明块。验收和走查的结果文件、入口文件的摘要，见第 7 版总报附录癸。

```claims
C01 | sha | T5\cl1329_keyan11\ORDER_OWNER_T1_DRAFTS_20261223.md | 7f3b52b559bf3e1d69ec271163b0828fe8b26ca3606ff8fa3b68150b36e2ef69
C02 | sha | T5\cl1329_keyan11\ndp_t1\r3\entry30\entry30.py | 4d10f33d7ad141ca026b531ac2265bfb3e1313aef631479f17df70ed1dec15ad
C03 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 353 | contains "def execute(cfg,pin,runtime,out,short=False,fixture=None):"
C04 | line | T5\cl1329_keyan11\ndp_t1\r3\walk_t1_r6q.py | 12 | contains "1. main.bind returns 25 invented windows"
C05 | line | T5\cl1329_keyan11\ndp_t1\r3\walk_t1_r6q.py | 12 | contains "three invented ledgers"
C06 | line | T5\cl1329_keyan11\ndp_t1\r3\walk_t1_r6q.py | 18 | contains "4. PC build: the code root is a PC build"
C07 | line | T5\cl1329_keyan11\ndp_t1\r3\walk_r6q_good01.txt | 12 | contains "RESULT: PASS"
C08 | line | T5\cl1329_keyan11\ndp_t1\r3\walk_r6q_fault01.txt | 12 | contains "RESULT: PASS"
C09 | line | T5\cl1329_keyan11\ndp_t1\walk\walk_r5q_good01.txt | 12 | contains "RESULT: PASS"
C10 | line | T5\cl1329_keyan11\ndp_t1\walk\walk_r5q_noadd01.txt | 11 | contains "RESULT: FAIL"
C11 | line | T5\cl1329_keyan11\ndp_t1\walk\walk_r5_01.txt | 2 | contains "scoring end seed 20261006 8754.8"
C12 | line | T5\cl1329_keyan11\ndp_t1\precheck_r2_good01.txt | 19 | contains "RESULT: PASS"
C13 | line | T5\cl1329_keyan11\ndp_t1\precheck_r2_noadd01.txt | 20 | contains "RESULT: STOP 4"
C14 | line | T5\cl1329_keyan11\ndp_t1\precheck_r2_noadd2_01.txt | 19 | contains "RESULT: STOP 3"
C15 | line | T5\cl1329_keyan11\ndp_t1\r3\judge_r2_good01.txt | 3 | contains "FLAGS 20261006 F0-29: rows 25; N6_abstain missing 0, bad 0; S_eligible missing 0, bad 0"
C16 | line | T5\cl1329_keyan11\ndp_t1\r3\judge_r2_fault01.txt | 8 | contains "FLAGS 20261008 F0-36-weight6: rows 25; N6_abstain missing 25, bad 0; S_eligible missing 25, bad 0; all missing"
C17 | line | T5\cl1329_keyan11\ndp_t1\precheck_t1_r2.py | 82 | contains "say(p.is_file() and sha(p) == ADDENDUM_SHA, 'ADDENDUM', ADDENDUM"
C18 | line | T5\cl1329_keyan11\ndp_t1\precheck_t1_r2.py | 87 | contains "print('RESULT:', 'PASS' if not stops else 'STOP %d' % len(stops))"
C19 | line | T5\cl1329_keyan11\ndp_t1\r3\entry30\entry30.py | 105 | contains "code,header=version()"
C20 | line | T5\cl1329_keyan11\ndp_t1\r3\entry30\entry30.py | 23 | contains "for name,h in MODULES.items(): need(sha(Path(sys.modules[name].__file__).read_bytes())==h)"
C21 | line | T5\cl1329_keyan11\ndp_t1\r3\entry30\entry30.py | 26 | contains "need(len(code)==65 and sha(raw)==READER==bind_pc.READER==training30.READER==env_link_pc.READER)"
C22 | line | T5\cl1329_keyan11\ndp_t1\r3\entry30\entry30.py | 109 | contains "training=training30.bind(cfg,pin,train_refs=train_refs,source_match=source_match,"
C23 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\receipt_args.py | 66 | contains "receive = receive30.bind(runtime, pin, first, extra)"
C24 | line | T5\cl1329_keyan11\ndp_t1\r3\entry30\entry30.py | 117 | contains "with flags31.attached(main):"
C25 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 364 | contains "need(pin==identity(cfg) and not out.exists(),"
C26 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 365 | contains "need(not short,"
C27 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\same_pass.py | 117 | contains "j=main.execute(cfg,pin,runtime,out)"
C28 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 372 | contains "adapter_r3.before(runtime,cfg,pin)"
C29 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\adapter_r3.py | 16 | contains "e=runtime.audited_inputs(digest(pin))"
C30 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\adapter_r3.py | 29 | contains "fixed_history_pc.review(runtime,config,e,pin)"
C31 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 379 | contains "ordered,dbs=bind(cfg,stack,dense=dense)"
C32 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 104 | contains "==(5858,3299254),"
C33 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\bridge.py | 85 | contains "ordered,dbs=self.main.bind(cfg,stack)"
C34 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 388 | contains "table=runtime.bound_table("
C35 | line | T5\cl1329_keyan11\ndp_t1\r3\training30.py | 172 | contains "table = _decode(seed, row, self._fetch)"
C36 | line | T5\cl1329_keyan11\ndp_t1\r3\training30.py | 187 | contains "need(self._next == 9)"
C37 | line | T5\cl1329_keyan11\ndp_t1\r3\walk_t1_r6q.py | 16 | contains "3. training30._decode returns an invented calibration table"
C38 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 396 | contains "out.mkdir(mode=0o700)"
C39 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 399 | contains "with runtime.reserve(pin,seed,"
C40 | line | T5\cl1329_keyan11\ndp_t1\r3\entry30\entry30.py | 80 | contains "with self.host.reserve(pin,seed,scope) as src:"
C41 | line | T5\cl1329_keyan11\ndp_t1\r3\entry30\entry30.py | 79 | contains "self.used.add(seed)"
C42 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 401 | contains "p,z=scoring("
C43 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 197 | contains "ls,lw,valid,gt=provider.read(seed,w)"
C44 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 227 | contains "result=r.fit(scenes,actions,targets,speeds,design,train)"
C45 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 237 | contains "extra=(policies.smoke if short else policies.run)"
C46 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 363 | contains "No retries."
C47 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | 56 | contains "except OSError:"
C48 | line | T5\cl1329_keyan11\ndp_t1\r3\entry30\flags31.py | 101 | contains "attach(out[0]['seed'], out[0]['scenes'], kept, views)"
C49 | line | T5\cl1329_keyan11\ndp_t1\r3\entry30\flags31.py | 65 | contains "d['N6_abstain'] = d['S_eligible'] = None"
C50 | line | T5\cl1329_keyan11\ndp_t1\r3\entry30\flags31.py | 19 | contains "LOG = []"
C51 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 403 | contains "receipts[seed]=private(out,p,z)"
C52 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 331 | contains "with rows.open("xb") as f:"
C53 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 404 | contains "runtime.accept(seed,receipts[seed])"
C54 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 344 | contains "need(l.digest(path)==pin,"signed seed")"
C55 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 410 | contains "j=joint("
C56 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 309 | contains "out["extension"]=projected.joint(name,products,matrix=M)"
C57 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 411 | contains "private_decomp=j.pop("_private_decomp")"
C58 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 416 | contains "(out/"joint.json").write_bytes(encode(j))"
C59 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 417 | contains "(out/"restricted_summary.json").write_bytes(encode(disclosure(j)))"
C60 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 419 | contains "need(receive(pin,paper) is True,"
C61 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 420 | contains "import tables29"
C62 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 424 | contains "except (ValueError, KeyError, TypeError, IndexError, AttributeError, ArithmeticError) as error:"
C63 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\same_pass.py | 121 | contains "need(recipient(cfg['model'],sink.table.passing,sink.rows) is True)"
C64 | line | T5\cl1329_keyan11\ndp_t1\r3\entry30\accept30.py | 80 | contains "need(self.take_primary(scope,pin,model,passing,rows) is True)"
C65 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\paper23.py | 80 | contains "self.side=project(model,side,dict(w))"
C66 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\paper29.py | 107 | contains "consume(t1(receiver, getattr(sink, 'side21', None)))"
C67 | line | T5\cl1329_keyan11\ndp_t1\r3\entry30\accept30.py | 91 | contains "ack=self.take_supplement(text)"
C68 | line | T5\cl1329_keyan11\ndp_t1\r3\entry30\entry30.py | 119 | contains "need(tuple(rt.receipts)==SEEDS and j['receipts']==rt.receipts)"
C69 | sha | T5\cl1329_keyan11\ndp_t1\r3\t1_judge_r2.py | 14dc5f634e53f464cdd05e38d68cbe7e2ecf16f62f01afe5d9780a0f0d639484
C70 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\entry5.py | 125 | contains "torch.set_num_threads(1)"
C71 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\entry5.py | 137 | contains "policies.core.Config = functools.partial(policies.core.Config, threads=1)"
C72 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\policies\policies.py | 297 | contains "cfg = core.Config(budgets=(1, 2, 3), threads=1) if short else core.Config()"
C73 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl829_mtr_formal_training_entry\exec\mtr_apply_20261212\r3\code\cl162\core.py | 336 | contains "device='cpu', threads=8,"
C74 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl829_mtr_formal_training_entry\exec\mtr_apply_20261212\r3\code\cl162\core.py | 354 | contains "torch.set_num_threads(cfg.threads)"
C75 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\policies\policies.py | 299 | contains "training=cfg.as_dict()"
C76 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | 36 | contains "RSS_LIMIT_GB = 12.0"
C77 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | 64 | contains "if g is not None and g > RSS_LIMIT_GB:"
C78 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\entry5.py | 142 | contains "kernel.RSS_LIMIT_GB = t.worker_bytes / 2 ** 30"
C79 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\entry5.py | 30 | contains "need(g['worker_bytes'] == 20 * 2 ** 30"
C80 | line | T5\cl1329_keyan11\ndp_s5_port\l241\look_v1223013744.txt | 20 | contains ""peak_bytes":11034652672"
C81 | line | T5\cl1329_keyan11\ndp_s5_port\l241\look_v1223013744.txt | 2 | contains "psr=0 pcpu=85.0"
C82 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\outer5.py | 14 | contains "OMP_NUM_THREADS='1', MKL_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1',"
C83 | line | T5\cl1329_keyan11\ndp_s5_port\l241\look_v1223013744.txt | 6 | contains ""init_s":513.219014322"
C84 | line | T5\cl1329_keyan11\ndp_s5_port\l241\look_v1223013744.txt | 7 | contains ""first_group_s":3852.405421684"
C85 | line | T5\cl1329_keyan11\ndp_s5_port\l241\look_v1223013744.txt | 13 | contains ""first_group_s":3850.78015873"
C86 | line | T5\cl1329_keyan11\ndp_s5_port\l241\look_v1223013744.txt | 19 | contains ""first_group_s":3851.270673165"
C87 | line | T5\cl1329_keyan11\ndp_s5_port\l241\look_v1223013744.txt | 8 | contains ""peak_bytes":10968018944"
C88 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\s5_timing.py | 232 | contains "extra=policies.run(scenes,actions,targets,speeds,main,r.fit,history,seed=seed,geometry_result=geometry)"
C89 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\policies\policies.py | 294 | contains "r = geometry_result if geometry_result is not None else fit(scenes, actions, targets, speeds, design, None)"
C90 | line | T5\cl1329_keyan11\ndp_s5_port\l241\look_v1223013744.txt | 7 | contains ""factor_permille":1250"
C91 | line | T5\cl1329_keyan11\REPORT_TOTAL_KEYAN11_20261222_r6.md | 361 | contains "历时 14.21 小时，CPU 合计 62.66 核时，平均 4.41 核，峰值内存 21.3 GiB"
C92 | line | T5\cl1329_keyan11\REPORT_TOTAL_KEYAN11_20261222_r6.md | 364 | contains "总历时至少约 21.7 小时"
N01 | nocode | 分级说明，不断言代码
```
