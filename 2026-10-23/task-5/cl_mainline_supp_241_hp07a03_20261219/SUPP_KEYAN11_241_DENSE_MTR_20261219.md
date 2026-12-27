# 给科研（11）｜241 已交还，立即并行推进 MTR 训练校正与 DenseTNT 正控

Tier 3 - 涉及正式读取资格、一次性使用和数值环境。沿用原授权及分工。
Action: none
Kind: supplement

**收到就分两路办。请 MTR WOMD 原执行端现在核 241 GPU0，条件齐即做三颗训练预测。你同时收齐 118 的修订 E 证据，落实 241 的 K6 实际入口，新号一齐就合送。** 两路互不等待整轮报告。DenseTNT 优先争取第三个模型正式读数。[C01][C29] 2–6 [C05] 27–37、54、75–78

**HP07 已于 12 月 19 日 13:41:46（台北）按失败交还，资源互斥解除，无后继预约。** 直接用科研（10）的[交还原件](../cl1329_keyan10/HP07_A03_FAILED_HANDBACK29_r3.md)第 5–9 行及 [#9862](../cl131_post_seed2_tools/phase_b/ssh_log/9862_10.4.42.241/stdout.txt)第 3–13 行。留存失败锁和原计次，不等查因、不等成功标记、不替它重开。科研（10）继续查因。K6 在跑时不受理新的 HP07。[C26][C27][C28][C30][C02] 3–9 [C05] 45

## 一、现在就用 241 的空档

- **立即联系原端。** 13:41:26 主线复核 GPU0 空闲 32,135 MiB，未见计算进程。MTR 训练根已有 CPU 起源关闭记录，未见 GPU 优先凭据或三颗预测、配对目录。13:41:42 原端再次核见空卡。发令前只刷新会变的资源与占用，不把快照当预约。[C03] 18–27、40–50 [C27] 8–13 [C31]
- **若你不能直接联系原执行端，立即把下段回给我转达。** 不等 118 结束，不在协调端代签。原端已动作就只核原号，避免重复发令。[C09] 15–25 [C10] 20–25 [C29] 5–6

> 给 MTR WOMD 原执行端：HP07-a03 已失败交还，见 T5 下 `cl1329_keyan10/HP07_A03_FAILED_HANDBACK29_r3.md` 第 5–9 行。请立即接 MT-CL1308-a02 原号，复用 #9537，完成 407 项映射、隔离导入、实载、朝向、容量及 GPU0 当期优先权核验。原条件齐就按颗做训练预测和独立配对，先回首颗实际启动与有效进度。若未能启动，请立即报首个阻塞、经办方和预计解决时刻。[C09] 15–21 [C12] 14–20 [C13] 7–18 [C14] 9–16 [C26] 5

三颗净预测估计合计约 0.94 卡时 [C40]，另计装载、读写与验收。沿用原训练域，06、07、08 分进程，GPU0 逐颗独占。逐颗核无其他计算进程、同卡身份、HP07 与 WF-O 释放依据、有效租期。每颗预测闭合后才做该颗独立 CPU 配对，配对不占卡。只回行政计数、摘要及退出，校正表留 241。保留 07 的 a0008 配置。[C11] 12–22 [C12] 20 [C15] 69–85、101–119 [C16] 82–106 [C32][C33]

## 二、DenseTNT 从合成核对进入实际 K6

1. **直接收已有结果。** 118 的 E2 主算、独算单侧故障均已检出，整规模合成首组与 A、E 摘要一致。13:41:26 连续组已有 91 行，尚未见结束标记。核最终退出、107 组身份和逐组摘要，缺哪项只补哪项。原 E 与修订 E2 分开，合成通过不能代替实际正控。[C17] 12–24、32–41 [C04] 11–15 [C24] 17–26
2. **把专版接到正式入口。** 原绑定拒绝裸 E2，S1 通过 51 项并拒绝四种错件。该测试只到 `main.code()`。沿用已核差异，核实际 `consume241 → main.bind`、最终成员表与实载的 `menu28.so`、核心和抽样程序，保留独立 NumPy 重拟合。明确 K6 覆盖哪一版 T1，剩余差异随同一单交代。旧号停用入口及旧预算不能直接复用。[C19] 9–30 [C20] 1–3、15–21 [C21] 59–74 [C22] 27–36 [C05] 31–35 [C34][C35]
3. **原端准备与合送同步。** 新号、最终构建、原域全扫、三颗私表各一次、资源、有效期和 64 小时自动停续一次合送。已核实的 B5、切源和方法不重办。获准即用既有密文中转完成必要在线交接，随后由 241 自主运行。保留 a02 预算停止记录，无须另占一轮全尺寸试跑。[C05] 29–37、75 [C21] 59–74
4. **以本号计时决定续跑。** 以实际初始化 I 和含回执的首个零档 G，按 `ceil(I + 133.5 × G) + 7200 ≤ 230400` 秒判断 [C41]。首组计入 107 组。授权、资源与预算满足即自主续余下 106 组，超限按原规则收货交还。保留植入、打断、四格交叉评分、同抽衰减及独算判据。并行备齐 T1，科学正控通过即送正式首读，不能把预算通过当成论文出数。[C05] 31–37 [C23] 53–63、93–127 [C25] 17–21

## 三、两路同时就绪时怎么排

**优先保护 K6 首组计时。** 118 合成 G 约 1539.49 秒 [C42]。代入 241 旧 I，预算推算约 59.26 小时 [C43]，G 再增加约 127.81 秒就触线 [C44]。这是跨机情景，不能承诺实际通过。首组期间避免新开大规模读盘、解压或 CPU 配对。无需为尚未就绪的 K6 空等 GPU。[C17] 33–37 [C18] 1–14 [C25] 12–21

- MTR 先具备条件就先做。K6 就绪时若可安全并行就并行，按两边实际峰值核主存、CPU、读盘、隔离及许可。K6 原要求 70 GiB，另保留至少 24 GiB，不能把同一份可用主存分给两项。若冲突，让已起的阶段正常结束，下一阶段优先 K6，资源允许即接回 MTR，无须等完 107 组。[C03] 23–27 [C15] 72–85 [C22] 12、35、111–135 [C36][C37]
- 两项均按各自原绑定核实际 Python、Torch、NumPy、BLAS、CUDA、线程、精度及批摆放。不得为并行改数值环境。139 仍由原端按实证接续 07、08。MTR 的 F/C 超线查因、N4 读前核验和 243 查因并行，受影响的 MTR 科学读取仍待查。上述查因不阻塞 DenseTNT。[C05] 19–25、47–55 [C09] 23–25 [C14] 9–16

**先报实际启动或卡点，后交一份短 Markdown。** K6 报新号、首组 I/G、峰值、停续决定和首个后续进度。MTR 报三颗预测及配对各自实收。按实际进度滚动更新第三模型正控、验收、首读三个时间。既有许可内自行处理工程问题，不新增本机唤醒、重复审批或 PDF。[C01][C05] 73–78 [C29] 5–6

---

本件采用 CL635 核对纪律 v4、工具 v6，补充[上一版指令](../cl_mainline_next_keyan11_k6_20261219/NEXT_KEYAN11_K6_MTR_HP07_20261219_r2.md)的调度顺序。沿用原执行权和原数据边界，本件不签发新号、追加访问或授权正式评分。[C01][C05][C10][C26]

```access
READ | pc | T5\cl_mainline_supp_241_hp07a03_20261219
READ | pc | T5\cl1329_keyan10
READ | pc | T5\cl1329_keyan11
WRITE | pc | T5\cl1329_keyan11
READ | 118 | /home/thsxw/k11_k6sim/runs
READ | 241 | /home/thsxw/KEYAN10_HP07_A03_ORDER29/outer.exit
```

```claims
C01 | sha | T5\cl_mainline_supp_241_hp07a03_20261219\OWNER_241.txt | ca45c1f68d43535639373861d8b50f937808e4e93fd77615d23ddaf86cb9bcbf
C02 | sha | T5\cl_mainline_supp_241_hp07a03_20261219\SENT_KEYAN10_241.txt | 75abd3b65788cc148c6bf6f90a3b44cad59528e354ab8c0f014543d93fe34b15
C03 | sha | T5\cl_mainline_supp_241_hp07a03_20261219\STATUS_241.txt | 15940524734c8fe8e5dfa5be9c1ba07cbe655108ae7b0012df4a03c30309376f
C04 | sha | T5\cl_mainline_supp_241_hp07a03_20261219\STATUS_118.txt | 9d9d7f13fa8c3a7db8b10dad89395d973b34629e4a9f54286c63a2acc9b5143b
C05 | sha | T5\cl_mainline_next_keyan11_k6_20261219\NEXT_KEYAN11_K6_MTR_HP07_20261219_r2.md | a37a19c0a767d20ebefab6e5ebf34862bab4ac6448df31c419393342886562ea
C06 | sha | T5\cl1329_keyan10\HP07_A03_STOP29.md | 7e3ad29bc59f4435af6b94f02b79672e08d1f5e24110ea28c5df43a1bd90cffa
C07 | sha | T5\cl1329_keyan10\HP07_RECOVERY29_r2.md | 8bd4ff08abfe401317041dfeaae37e09fd894fded067753b81a742c33e86241e
C08 | sha | T5\cl1329_keyan10\a03\OWNER.txt | 44e0f4332cb846279ab2f1fbd63cfe89f9bbbf0f3def79365bfbf892c60cf3da
C09 | sha | T5\cl1329_keyan11\OWNER_PASTE_KEYAN10_20261219_0144.txt | 3e4fa549caf3f7d326338373b5afef79950cdeed78eff34b69213fdc9b0a36e3
C10 | sha | T5\cl1329_keyan11\TAKEOVER_KEYAN11_20261218.md | 69743323c3251086b982fbc47141d38c36c0e10fa888fed0338f13a28e916c5c
C11 | sha | T5\cl1308_keyan10\REQUEST_MTR_T_CL1308.md | 5da57a41ee7ff5f9ec80c85df4bab5a16e3c758658ca49962432dd8a2dc57b4a
C12 | sha | T5\cl1309_keyan10\REQUEST_MT_RECOVERY_CL1309_r2.md | b3dc6f1052f93c67a136fe84ff031002f55fb049821f336581f79d752254e3d7
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\REPORT_MT_A02_CLOSED.md | b4a277056f903b863abeefd70944d1cb41376e1316383743b65c3cb7ad950e2e
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mt241_local_r2\HANDOFF_DEP241.md | 5ce0ab2c3f9383e691d33fd92d76f15eb4877b6ef2c5edf9d407b29ad49824c3
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mt241_local_r2\code\site241.py | ffa37c4571db526afaa6da2f0fa744ab35014c60a740c590fc45c11467b971a6
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mt241_local_r2\code\controller.py | 649b14cdefd904321987ea7c589e571ba6782435fb5534104c323c7bbfc35195
C17 | sha | T5\cl1329_keyan11\k6sim\records\wait_e2_118_01.out | d27c7d3e6a8bd2cc07a6512243ea119ca7023f67e43864430b4c027a435db266
C18 | sha | T5\cl1329_keyan11\newnum\BUDGET_E2_01.txt | 509d2cd400c6df0071758a254aa2f94499463b61a9c4bd4e1dbc2d413f518a17
C19 | sha | T5\cl1329_keyan11\k6sim\records\special_118_01.out | b518b7a4a0fde4d5abb534e329380c00120aaf5f671c1c4e2726d764eb8bd640
C20 | sha | T5\cl1329_keyan11\newnum\code_check_01.py | 32f557a3fdcbc27741375047267a897ee3f7f296bdac7a94d23effb1acaad674
C21 | sha | T5\cl1329_keyan11\newnum\NEWNUM_SCAN_01.txt | f749dd2ea38252ceff95318e5e89ce90577477b2a9b2feb040472edba2fa166b
C22 | sha | T5\cl1327_keyan10\dense\authority24.py | 8794e667913cb0d9a7e02830b20781c35e4d8dda0c6e6bcbb106671da5bc1211
C23 | sha | T5\cl1327_keyan10\dense\budget21_r2.py | 0ea94553938f88a2fa7472746fd1f2a8dac0078709ea4ea6af9e5e61d12c3319
C24 | sha | T5\cl1329_keyan11\k6sim\e2\runE2_01.sh | c2c959632b3ecee51355f1210f2529c0686a127b8e1086bc6edbf6690ffe9385
C25 | sha | T5\cl1329_keyan11\newnum\budget_e2_01.py | 066d78dc4e72c53a08e064c67017a991e4fcad88f1cfbdc344bf03645f9965f9
C26 | sha | T5\cl1329_keyan10\HP07_A03_FAILED_HANDBACK29_r3.md | a5860c885fd0787bd289708a418e37915d287d814f69af99ed7e2fe73a6608c1
C27 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9862_10.4.42.241\stdout.txt | 27bfd9ec36871867331cd8f060bc64a4d9b0bcd718802da18d053769ea4585cc
C28 | sha | T5\cl1329_keyan10\CLAIMS_HP07_A03_FAILED_HANDBACK29_r3.txt | 9f1ba359f1f09c82940bd383d36e3863ff3228f58e359627f0d43f4f909add68
C29 | sha | T5\cl1329_keyan11\OWNER_PASTE_20261219_1122.txt | c805b2f0323d0a2bb53cf773922cb3feb8c38a0398242d5f1257853f031a98c8
C30 | line | T5\cl1329_keyan10\HP07_A03_FAILED_HANDBACK29_r3.md | 5 | contains "HP07 资源互斥已解除"
C31 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\9862_10.4.42.241\stdout.txt | 11 | contains "32135, 0 compute_processes 0"
C32 | line | T5\cl829_mtr_formal_training_entry\exec\cl1311_mt241_local_r2\code\site241.py | 106 | contains "return not pids and self.priority()"
C33 | line | T5\cl829_mtr_formal_training_entry\exec\cl1311_mt241_local_r2\code\controller.py | 97 | contains "A CPU pair has no card lease"
C34 | line | T5\cl1329_keyan11\k6sim\records\special_118_01.out | 17 | contains "REFUSED  treeE2"
C35 | line | T5\cl1329_keyan11\newnum\code_check_01.py | 17 | contains "bound = main.code()"
C36 | line | T5\cl1327_keyan10\dense\authority24.py | 35 | contains "g['reserve_ram']>=24*GB"
C37 | line | T5\cl1327_keyan10\dense\authority24.py | 135 | contains "required=dict(ram=70*GB"
C38 | ruling | T5\cl_mainline_supp_241_hp07a03_20261219\OWNER_241.txt | 1 | contains "尽快利用241的空闲时段，不要耽搁第三个模型的正式出数。"
C40 | value | T5\cl1329_keyan11\OWNER_PASTE_KEYAN10_20261219_0144.txt | 21 | 约 (\d+\.\d+) 卡时 | 0.94 | exact | single
C41 | value | T5\cl1327_keyan10\dense\budget21_r2.py | 58 | ceil\(I\+(133\.5)G\) | 133.5 | exact | single
C42 | value | T5\cl1329_keyan11\newnum\BUDGET_E2_01.txt | 1 | G_118_revised_E_seconds (\S+)$ | 1539.49 | point | single
C43 | value | T5\cl1329_keyan11\newnum\BUDGET_E2_01.txt | 7 | need_hours (\S+)$ | 59.26 | exact | single
C44 | value | T5\cl1329_keyan11\newnum\BUDGET_E2_01.txt | 12 | G_spare_seconds (\S+)$ | 127.81 | exact | single
```
