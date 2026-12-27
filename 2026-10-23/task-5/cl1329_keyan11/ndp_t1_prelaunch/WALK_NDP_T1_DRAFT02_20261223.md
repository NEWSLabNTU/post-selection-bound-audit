# NDPNet T1 首读走查表（草稿 02）

Tier 3 - 若有错，T1 的一次性真值读取可能在花掉之后失败，或读完才发现缺一项；首读批准之前都能改正 [N01]。
Action: none

科研（11），Claude Code。2026-12-23 11:47 起稿，台北时间。照统筹派发件 fac015c0 第一、三、四节和负责人 12 月 23 日第五条转话 [C01][C02]。**这是草稿，不是放行，也不是首读批准。** 没有读真数据；241 上只跑了演练，用自造真值，读数不看。

**本稿取代草稿 01（WALK_NDP_T1_DRAFT01_20261223.md，04a01dec…）里下面列出的各行 [C03]。没有列出的行照草稿 01。** 草稿 01 写“原端，未核”的各行，现在有了原端代码：t1_site.py、t1_run.py、t1_outer.py，从 DenseTNT T1 原端派生 [C04][C05]。入口从第 3 版换成第 4 版 entry32（多了终点误差模块 fde33）[C06]。

**本表新增的简称。**
- 原端：host241 下的三个文件，装在 T1 工具包 kit02 里，工具包清单钉住 t1_judge_r2 14dc5f63 [C07]。
- 演练：241 上的整链演练，r01 带增补，r02 拿掉增补；真实启动方、正式入口、真实的无标签输入、自造真值；假号、新目录 [C08]。
- 快 8、快 9：本机快版走查 r8q（三颗都过）和 r9q（第二颗故意不过），都用真实的原端类 [C09][C10]。

## 一　改动的行

E 指 entry32.py；S 指 t1_site.py；R 指 t1_run.py；O 指 t1_outer.py；M 指 p01 包 cl1257_main/main.py。

| 步 | 做什么（进程，文件:行） | 读什么 | 留给下一步 | 会在哪里失败；花费前还是后 | 失败丢什么 | 哪次跑过 |
|---|---|---|---|---|---|---|
| 1 | 原端起进程。O 只启 R 一次，不重试，S5 那一套线程环境变量全设 1 [C11][C12]。R：平台检查（解释器摘要、线程变量）[C13][C14]；会话检查，演练号不得是真号的格式，演练目录不得是真目录 [C15][C16]；包和工具包两份清单；运行设置：核不在 0、1、3 上，20 GiB，线程 1 [C17][C18]；绑核 [C19]；torch 线程 1 [C20] | 会话文件、两份清单 | 进程绑在一个核上，单线程 | 任一检查不过，退出 2，日志里什么也不写；花费前 | 无；但这一号已经用过一次（见第二节） | 演练：用真号、用真目录各起一次，都在第一道检查被拒，退出 2，什么也没写 [C21][C22][C23]；r01、r02 空跑都退出 0 [C24][C25] |
| 2 | E 112 version() → E 31 main.code() → M 26 导入 tables29 [C26][C27][C28]；R 229 记下这个已载入的模块 [C29] | 部署树里的代码 | 读本各模块（含 tables29）已载入 | 摘要不符；花费前 | 无 | 演练两次空跑（241 本机构建，compiled true）[C24][C25]；r01、r02 正式跑见第三节 |
| 3 | 配置与证据：R 用 241 上的真实代码、配置、训练文件目录和 9 个训练文件摘要、10 个绑定输入，并在 241 上算数值清单 [C30][C31] | 部署树、训练文件、绑定输入 | cfg、pin | 不符；花费前 | 无 | 演练。**未跑的三处**：放行件的 5 个外部字段和放行文件在演练里是标明的假值 [C32]；正式时数值清单要等于放行件里的值 [C33]；S5 投影回执要读真文件 [C34]。这三处都在日志 begin 之前，不过就退出 2，不花费 |
| 8 | 三颗训练表：training30 经 S 的 Fetch 逐个读 241 上的训练文件，每个只许读一次 [C35] | 241 训练文件 | 三颗的表在内存 | 不符；花费前（第一颗的 reserve 在其后） | 无 | 演练（取件数见第三节）|
| 10 | 第一颗：E 86 在内存里记 used，随后 E 87 进 S 的 reserve [C36][C37]；S 先核次序（只许 06、07、08，依次，不跳不重）[C38]，再核此颗没有 reserve 记录 [C39]，**写日志 reserve-<颗>（这一步开始花费）**[C40]，然后才建真值来源 [C41] | 日志 | reserve-<颗> 记录 | 写日志失败；在花费点上 | 见第二节 | 演练（自造真值）；快 8、快 9 |
| 10a | **正式真值来源的第一次读取。** S 的 FormalTruth 在第一次取流时才建计划：打开定位文件，按窗口名册和缓存重算窗口次序和折号，与 cfg 比对 [C42][C43][C44] | 定位文件；名册与缓存 | 计划在内存 | 任何不符；**在 reserve-20261006 之后** | 第一颗记为用过，而没有读到真值 | **未跑过**。演练用自造真值，正式来源从不在演练里建 [C45]。次序和折号那一半用的是 main.bind 在演练里已在 241 上核过的同一组文件和同一个 identity [C46][C47]；定位文件那一半派生自 DenseTNT 原端 provider24 [C04]，DenseTNT 正式读取是否用的是同一份定位文件，**未核** |
| 14 | 原端确认该颗：S 写日志 accepted-<颗> [C48]；退出 reserve 时要求 accepted 已在，再写 closed-<颗> [C49][C50] | seed.json 摘要 | 两条记录 | 原端拒绝；花费后 | 整个首读 | 演练；快 8、快 9 |
| 15 | 第二颗、第三颗：同第 10–14 步；S 只许按 06、07、08 的次序 [C38] | 同上 | 同上 | 同上 | 已读的各颗 | 演练；快 9 有一颗不过门槛，主表仍按两颗出 [C51][C52] |
| 16–21 | 三颗都 closed 之后，合并、主表、补充表都只从盘上读。这几步失败时，用 t1_rejoin2.py 在新的旁目录里重做，原目录只读，不读真值 [C53][C54][C55] | 原目录三颗的输出和日志 | 新目录的合并文件和日志 | 种子没 closed 就拒绝 [C56] | 无新花费 | 本机：与原合并字节一致 [C57]；241：在演练 r01 上试一次，见第三节 |
| 19 | 草稿 01 这一行担心补充表那次 import tables29 失败会挡住主表。**负责人第五条转话说这个担心不成立，我核过，同意** [C02]：tables29 在第 2 步已经载入，早于第一次花费 [C28]；M 420 在同一进程里再 import，取的是已载入的模块 [C58]。R 在结果里记下进程号、模块是否同一个对象、once 期间又导入了哪些被盯的模块 [C59][C60] | — | — | 第 2 步之后不会再因导入失败 | — | 演练结果见第三节 |
| 20 | 主表：原端收件方把主表各行写进日志 primary [C61] | 主表行 | 日志 primary | 花费后 | 主表 | 演练；快 8、快 9 |
| 21 | 补充表：写日志 supplement [C62] | 补充表 | 日志 supplement | 花费后 | 补充表 | 演练；快 8、快 9 |
| 22a | R：once 返回后写日志 complete [C63]；任何异常都接住，写 result.json，记下失败的阶段和异常类别，退出 1 [C64][C65][C66] | — | result.json | 写盘失败 | 只丢 result.json | 演练 |
| 23 | 原端收尾：O 独占新建 exit.json，等子进程结束，记退出码、起止时间、历时、内存峰值、CPU 秒 [C67][C68] | — | exit.json | — | — | 演练 |
| 24 | 收货：R 在 241 上跑 t1_judge_r2，只出状态行 [C69]；导出 ndpx3，三颗中两颗过也能导出（第四节第 7 条） | joint.json 等 | — | 只读 | 无 | 演练；快 9 |

## 二　某颗在花费之前停下，会不会被记成用过（派发件第一节点名要写明的）

只有日志里的 reserve-<颗> 记录把一颗记成用过；E 86 的 used 只在内存里，进程一死就没了，不算记录 [C70]。这一次尝试号在第一次启动时就用掉，目录不再复用 [C71]。

| 停在哪里 | 日志里有什么 | 哪几颗算用过 | 还能不能再跑 |
|---|---|---|---|
| begin 之前的任何检查（第 1–3 步） | 什么也没有；检查不过退出 2 [C72]，异常退出 1，只有回溯 [C66] | 无 | 三颗都没动；这一号和目录作废，换新号要不要再批，由负责人定 |
| begin 之后、reserve-20261006 之前（第 8–9 步） | begin；result.json 里 spent 为空 [C73] | 无 | 同上 |
| reserve-20261006 之后、第一次读到真值之前（第 10a 步） | begin、reserve-20261006 | 第一颗 | 第一颗已用。修正案要求第一次查之前先写访问记录 [C74]，所以这是登记本身的规定。同一条也要求先把能做的无标签检查做完 [C83]：第 10a 步里次序和折号那一半，main.bind 在 reserve 之前已用同一组文件核过 [C46][C47]；剩下的只有打开定位文件这一处 |
| 某颗评分中途 | 该颗及之前各颗的 reserve | 已 reserve 的各颗 | 不重试 [C75] |
| 三颗都 closed 之后 | 三颗的 reserve、accepted、closed | 三颗 | 合并以后的步骤可从盘上补做（第一节第 16–21 步） |

## 三　241 整链演练

- **r01 没跑完，照补充一停下；r02 没有起。** 负责人 20:50 同意停掉 r01、r02 不起 [C84][C85]。20:59:07 停下 r01 的工作进程 [C86]，外层写下退出码 -15、历时 35,487 秒、峰值 15,431,852 KiB [C87][C88][C89]。r02 没有退出记录，日志是空的 [C90]；真目录仍不存在 [C91]。
- r01 停时还在第一颗：日志只有 begin 和第一颗的 reserve [C92]，组内没有进度行，停在哪一步读不出来。所以第一节第 10 步以后的各步，这次演练都没有在 241 上跑到。
- **改为两份短步数整链。** 照补充一第二节第 3 条：入口改完（策略训练 8 个线程、三个逐窗的量、先封主件、每颗进度行）后，在 241 上并行起两份，一份带增补，一份拿掉增补，只把策略训练的步数换成 1、2、3 [C93]。结果补进下一稿的本节；本稿第一节里写“演练”的各行，到那时按实际跑到的步改。
- 本稿第四节第 2 条写的“线程 1”，照负责人同意改回 8 个线程 [C85]，下一稿改。

## 四　草稿 01 第四节各项的现状

1. **原端代码。** 已写，见第一节第 1、10、14、20、21、23 步和第二节。还没跑过的只有第 10a 步（正式真值来源），按设计在演练里跑不到。
2. **三处差异。** 负责人裁定“运行设置照 S5 准备”[C76]；原端照办：线程 1、20 GiB、单核且不在 0、1、3 上 [C17][C18][C77][C78]。五份登记文件里没有一处写线程数 [C79]，所以没有“写了 8”要报；代码默认是 8，T1 用 1，在放行件里披露。
3. **发令前要钉的文件。** 原端核两份清单；工具包清单里有入口第 4 版各文件和 t1_judge_r2 14dc5f63 [C07]。
4. **241 上真实钉值和真实证据。** 演练在 241 上用真实输入跑过第 1–3、8 步，只差第一节第 3 步那三处正式比对和第 10a 步。
5. **读后补做。** t1_rejoin2 已写，本机通过 [C57]；241 上的一次见第三节。
6. **盘满。** 演练的启动方先核 /home 剩余空间 [C80]；真实用量见第三节。
7. **导出程序。** ndpx2 只在三颗都过时导出；ndpx3 改为按主表的通过颗数导出，不过的那一颗只出门槛，不出汇总和终点误差数值，本机自造数据 41 项全过 [C81][C82]。

## 五　放行前仍开着的

- 第一节第 10a 步：正式真值来源没在任何演练里跑过，失败会让第一颗记为用过。DenseTNT 正式读取用的定位文件是否同一份，要统筹在放行件里核。
- 第一节第 3 步的三处正式比对：在花费前，失败只是退出 2。
- 登记里的 K3a、K3b 跨颗转移（证据清单第 23 条）：读后在受限端从私有行算，程序还没写。

```claims
C01 | sha | T5\cl1338_ndp_t1_prep\DISPATCH_NDP_T1_PREP_20261223.md | fac015c031ce7d783d1a0f76c1c7dbdfde7067b36fa42f1cf59dc929e797d4c1
C02 | line | T5\cl1329_keyan11\ORDER_OWNER_R7_ACCEPT_TABLES29_20261223.md | 10 | contains "走查表第 19 步的担心不成立"
C03 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\WALK_NDP_T1_DRAFT01_20261223.md | 04a01dec57d9e03836f10395eb58cd409b97a5d000bc20da322300a276d13df3
C04 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_site.py | 4 | contains "provider24.py 17f514aa plan/read_world"
C05 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_site.py | 3 | contains "Derived from the DenseTNT T1 original side"
C06 | sha | T5\cl1329_keyan11\ndp_t1\r4\entry32\entry32.py | e2bb3e33ab671281c00ba5be8f159483acf40ab950e7a862f56c6ccd018244da
C07 | line | T5\cl1329_keyan11\ndp_t1\r4\kit02\t1\FILES.json | 1 | contains ""t1_judge_r2.py":"14dc5f634e53f464cdd05e38d68cbe7e2ecf16f62f01afe5d9780a0f0d639484""
C08 | line | T5\cl1329_keyan11\ndp_t1\r4\l241\run_t1r_01_call01.txt | 17 | contains "ADDENDUM r01 present, r02 absent"
C09 | line | T5\cl1329_keyan11\ndp_t1\r4\walk_r8q_good01.txt | 12 | contains "RESULT: PASS"
C10 | line | T5\cl1329_keyan11\ndp_t1\r4\walk_r9q_fail01.txt | 12 | contains "RESULT: PASS"
C11 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_outer.py | 20 | contains "p = subprocess.Popen([sys.executable, '-I', '-B', str(root / 't1/t1_run.py'), session, digest],"
C12 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_outer.py | 16 | contains "env.update(CUDA_VISIBLE_DEVICES='', OMP_NUM_THREADS='1', MKL_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1',"
C13 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_run.py | 92 | contains "need(sys.executable == PY and sha(Path(PY).read_bytes()) == PY_SHA, 'interpreter')"
C14 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_run.py | 91 | contains "need(all(os.environ.get(k) == '1' for k in THREAD_ENV), 'thread environment')"
C15 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_run.py | 113 | contains "need(REHEARSAL.fullmatch(att) is not None and FORMAL.search(att) is None, 'rehearsal attempt')"
C16 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_run.py | 117 | contains "need(not root.name.startswith('cl1330_ndp_t1_NDPNet-CL1330'), 'rehearsal root')"
C17 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_run.py | 135 | contains "s['cpu'] not in S5_CPUS, 'cpu')"
C18 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_run.py | 136 | contains "need(s['worker_bytes'] == WORKER_BYTES and s['threads'] == 1, 'run settings')"
C19 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_run.py | 220 | contains "os.sched_setaffinity(0, {s['cpu']})"
C20 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_run.py | 223 | contains "torch.set_num_threads(1)"
C21 | line | T5\cl1329_keyan11\ndp_t1\r4\l241\run_t1r_01_call01.txt | 49 | contains "REFUSAL refuse_attempt rc=2 {"refused": "rehearsal attempt""
C22 | line | T5\cl1329_keyan11\ndp_t1\r4\l241\run_t1r_01_call01.txt | 50 | contains "REFUSAL refuse_root rc=2 {"refused": "root""
C23 | line | T5\cl1329_keyan11\ndp_t1\r4\l241\run_t1r_01_call01.txt | 51 | contains "AFTER_REFUSALS real_root=ABSENT r01_journal=0 r01_admin=0"
C24 | line | T5\cl1329_keyan11\ndp_t1\r4\l241\run_t1r_01_call01.txt | 53 | contains "DRY /home/thsxw/cl1330_ndp_t1_NDPNet-T1-REHEARSAL-r01 rc=0"
C25 | line | T5\cl1329_keyan11\ndp_t1\r4\l241\run_t1r_01_call01.txt | 56 | contains "DRY /home/thsxw/cl1330_ndp_t1_NDPNet-T1-REHEARSAL-r02 rc=0"
C26 | line | T5\cl1329_keyan11\ndp_t1\r4\entry32\entry32.py | 112 | contains "code,header=version()"
C27 | line | T5\cl1329_keyan11\ndp_t1\r4\entry32\entry32.py | 31 | contains "code=main.code()"
C28 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 26 | contains "import gain20, tables21, executed29, tables29, paper23, paper_routes23, paper24, paper29"
C29 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_run.py | 229 | contains "t29 = sys.modules['tables29']"
C30 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_run.py | 303 | contains "need(sha((ctrain / name).read_bytes()) == h, 'training file ' + name)"
C31 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_run.py | 305 | contains "need(all(p.is_file() for p in bound) and len(bound) == 10, 'bound inputs')"
C32 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_run.py | 129 | contains "need(s['fake'] == sorted(EXTERNAL + PROJECTION + ('release',)), 'rehearsal fakes listed')"
C33 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_run.py | 269 | contains "need(sha(inv) == s['numeric_inventory_sha256'], 'numeric inventory')"
C34 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_run.py | 289 | contains "p = parse((root / 'launch/S5_PROJECTION.json').read_bytes())"
C35 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_site.py | 353 | contains "need(name in self.names and name not in self.taken, 'training fetch')"
C36 | line | T5\cl1329_keyan11\ndp_t1\r4\entry32\entry32.py | 86 | contains "self.used.add(seed)"
C37 | line | T5\cl1329_keyan11\ndp_t1\r4\entry32\entry32.py | 87 | contains "with self.host.reserve(pin,seed,scope) as src:"
C38 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_site.py | 298 | contains "need(p == self.pin and scope == 'T1' and i < 3 and seed == SEEDS[i] and self.current is None)"
C39 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_site.py | 299 | contains "need(not self.journal.committed('reserve-' + str(seed)))"
C40 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_site.py | 300 | contains "self.journal.commit('reserve-' + str(seed), dict(seed=seed, truth=self.truth.kind, pid=self.pid))"
C41 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_site.py | 302 | contains "src = self.truth.stream(seed)"
C42 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_site.py | 225 | contains "self.plan()"
C43 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_site.py | 159 | contains "release = bound_bytes(LOCATOR_FILE, RELEASE)"
C44 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_site.py | 192 | contains "need(ident([[v[1], v[0], lex[v[1]]] for v in seq]) == cfg['order_sha'])"
C45 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_site.py | 150 | contains "Not exercised by any rehearsal."
C46 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 123 | contains "need(identity([[m["id"],m["index_number"],m["lexical"]] for m in ordered])==cfg["order_sha"],"NDP order")"
C47 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 76 | contains "need(identity(folds)==cfg["folds"]"
C48 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_site.py | 318 | contains "self.journal.commit('accepted-' + str(s), dict(seed=s, private=h))"
C49 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_site.py | 308 | contains "need(self.journal.committed('accepted-' + str(seed)))"
C50 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_site.py | 309 | contains "self.journal.commit('closed-' + str(seed), dict(seed=seed))"
C51 | line | T5\cl1329_keyan11\ndp_t1\r4\walk_r9q_fail01.txt | 8 | contains "gates [True, False, True]"
C52 | line | T5\cl1329_keyan11\ndp_t1\r4\walk_r9q_fail01.txt | 9 | contains "JOINT PROJECTION: complete; passing 2; disclosure text present"
C53 | sha | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_rejoin2.py | bbdd5774866eca44d0c11cf414b1ca43b8aeab74a4f5b21739c2b9e5ecf45154
C54 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_rejoin2.py | 19 | contains "Never into the original root: a NEW sibling root <original root>_rejoin_rNN"
C55 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_rejoin2.py | 166 | contains "guard = site.LabelGuard(root, sys.prefix)"
C56 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_rejoin2.py | 183 | contains "need(st + str(x) in recs, 'seed not closed ' + str(x))"
C57 | line | T5\cl1329_keyan11\ndp_t1\r4\test_rejoin_03_run01.txt | 15 | contains "RESULT: PASS"
C58 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 420 | contains "import tables29"
C59 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_run.py | 354 | contains "result['tables29_after'] = dict(pid=os.getpid(), module_id=id(t29_after), same_object=t29_after is t29)"
C60 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_run.py | 356 | contains "result['watched_imported_again'] = [n for n in events['seen'] if n in WATCH]"
C61 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_site.py | 332 | contains "self.journal.commit('primary', dict(pin=pin, passing=list(passing), rows=[list(r) for r in rows]))"
C62 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_site.py | 339 | contains "self.journal.commit('supplement', dict(tsv=text))"
C63 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_run.py | 347 | contains "journal.commit('complete', dict(handoff=handed, stages=list(journal.stages)))"
C64 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_run.py | 349 | contains "except BaseException as exc:"
C65 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_run.py | 383 | contains "with open(root / 'admin/result.json', 'x', encoding='utf-8') as f:"
C66 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_run.py | 18 | contains "Exit codes: 0 once() returned (result.json written); 1 fault (after the journal 'begin': result.json written; before it:"
C67 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_outer.py | 14 | contains "fd = os.open(exit_file, os.O_WRONLY"
C68 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_outer.py | 23 | contains "rec = dict(pid=p.pid, rc=os.waitstatus_to_exitcode(status), start_ns=start_ns, end_ns=time.time_ns(),"
C69 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_run.py | 365 | contains "ok, lines = t1_judge_r2.judge(json.loads((out / 'joint.json').read_bytes()))"
C70 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_site.py | 13 | contains "(entry32.Runtime.used) one line earlier; that mark dies with the process and is never a record."
C71 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_site.py | 14 | contains "is spent by its first start: the root, journal and output folder are created once and never reused."
C72 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_run.py | 19 | contains "2 refused by a check before 'begin'"
C73 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_run.py | 358 | contains "result['spent'] = [x for x in SEEDS if journal.committed('reserve-' + str(x))]"
C74 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 67 | contains "durably commit the exclusive seed access record"
C83 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 67 | contains "Exhaust established label-free checks first."
C75 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 363 | contains "No retries."
C76 | line | T5\cl1329_keyan11\ORDER_OWNER_R7_ACCEPT_TABLES29_20261223.md | 11 | contains "运行设置照 S5 准备"
C77 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_run.py | 237 | contains "policies.core.Config = functools.partial(policies.core.Config, threads=1)"
C78 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_run.py | 243 | contains "need(kernel.rss_check.__globals__['RSS_LIMIT_GB'] * 2 ** 30 == s['worker_bytes'], 'kernel limit')"
C79 | line | T5\cl1329_keyan11\ndp_t1\r4\regwords\thread_count_01_run01.txt | 6 | contains "TOTAL thread_lines=0"
C80 | line | T5\cl1329_keyan11\ndp_t1\r4\l241\run_t1r.template.sh | 28 | contains "AV=$(df -Pk /home"
C81 | line | T5\cl1329_keyan11\ndp_t1\r4\export\test_ndpx_03_run01.txt | 43 | contains "RESULT: PASS"
C82 | line | T5\cl1329_keyan11\ndp_t1\r4\export\test_ndpx_03_run01.txt | 42 | contains "checks 41"
C84 | sha | T5\cl1338_ndp_t1_prep\SUPP01_NDP_T1_RUNTIME_20261223.md | b26f3df4752b300329d3b2853d709765dfd2319fcd4723559bc126192f38d626
C85 | ruling | T5\cl1341_mtr_first_read_prep\OWNER_FIRST_READ_ANSWERS_20261223.txt | 7 | contains "停掉 r01，r02 不起：同意"
C86 | line | T5\cl1329_keyan11\ndp_t1\r4\l241\t1r_stop_03_call01.txt | 14 | contains "STEP stop worker 2026-12-23 20:59:07"
C87 | line | T5\cl1329_keyan11\ndp_t1\r4\l241\t1r_stop_03_call01.txt | 17 | contains ""rc": -15"
C88 | line | T5\cl1329_keyan11\ndp_t1\r4\l241\t1r_stop_03_call01.txt | 17 | contains ""elapsed_ns": 35487445955577"
C89 | line | T5\cl1329_keyan11\ndp_t1\r4\l241\t1r_stop_03_call01.txt | 17 | contains ""maxrss_kib": 15431852"
C90 | line | T5\cl1329_keyan11\ndp_t1\r4\l241\t1r_stop_03_call01.txt | 18 | contains "EXIT_R2 ABSENT JOURNAL_R2 0"
C91 | line | T5\cl1329_keyan11\ndp_t1\r4\l241\t1r_stop_03_call01.txt | 19 | contains "REAL_ROOT ABSENT"
C92 | line | T5\cl1329_keyan11\ndp_t1\r4\l241\t1r_stop_03_call01.txt | 10 | contains "JOURNAL_R1 begin begin.done reserve-20261006 reserve-20261006.done"
C93 | line | T5\cl1338_ndp_t1_prep\SUPP01_NDP_T1_RUNTIME_20261223.md | 24 | contains "只把策略训练的步数换成本机快版用过的 1、2、3"
N01 | nocode | 分级说明，不断言代码
```
