# CL1312 · Wayformer WOMD 训练表受限交接与第一读使用申请
Tier 2 - A wrong recipient or a repeated read could invalidate the transfer. Keep both stages closed until their own approvals.
Action: none

原端静态送审 · CL635 v6 · research-core 与 research-analysis · 2026-12-16 21:59 台北。[C01][C02][C03][C04]

请负责人分别决定下列两项。已有乙项只确认 WF-TABLE-CL1308-a01 行政收货。保留两份暂停、提前接收、补证和追认顺序，原补记 downstream_release=false。下列许可不能从该补记推导。候选源、绑定和接口见 FILES.json 与 HOST_CONTRACT.txt。[C05][C06][C07][C08][C09][C10][C11][C12]

## 甲　只申请一次 142 到 241 的受限保管交接

同意原执行端与指定的 241 受限接收端按本稿办理一次交接，条件是先完成确切入口、两端主管和通道的独审、原始授权绑定、身份和隔离核验。两端以原 thsxw 身份在 142 arm-a100 与 241 newslab-server-241 的隔离 CPU 进程操作。候选代码包仅在获准后放入原端各自受控代码区，命令、解释器、依赖和绝对路径随实际部署凭据先核。使用受控、认证、加密的专用双向流。若不能证明对端身份或原包装会记录私有流量，停在读取前，另报可用路线。不自行改路。[C01][C06][C09][C10][C11][C12][C13][C14]

限定源为 142 的 /tmp3/thsxw_wf/womd_v1/wft_tables_cl1308_a01。按 BINDINGS.json 的实际写出摘要及 custody.NAMES 顺序，20261006、20261007、20261008 各自先 C_TRAIN_<seed>.npz 后 TRAIN_12B_<seed>.json，逐件只读一次。保持六份原件，禁止读取 WF-T 数组、门值、校验列表、训练 H5、模型权重、评估输入或预测数组。不得解包分析、重算、重收原制表任务或跨域另存。PC 不接收私件字节。[C05][C06][C07][C08][C09][C10][C15][C16]

申请 142 新建同根 wft_handoff_cl1312_a01 存放本次交接行政凭据。241 独占新建 /home/thsxw/WF_TRAIN_CL1312_a01，私件在其 six 子目录。目录 0700，文件 0600，拒绝链接及覆盖。先锁双端单号，接收端预记就绪后源端核目录和身份。接收端逐件收齐、核摘要、落盘同步，核精确集合和末尾，返回确认。核两端真实进程、外层 shell、通道的退出和完成凭据后才确认保管，异常或不明原状保留，不自动续传。甲不授予语义读取权。[C09][C10][C11][C12][C13][C14]

## 乙　只申请正式第一读内分种子使用

同意在甲受限交接闭合、最终代码与独算冻结、主读自身获准且现场条件成立后，按模型、种子、用途分别绑定一次。只供 Wayformer WOMD 第一读的 W3、与 C-eval 的既定比较和训练侧第 12b 项。先核三颗非标签完整性和 WF-O 独立回读，逐颗接原受控事务。授权内先核 5,867 个候选、锚帧与自车、21–50 帧有效性和本构建九项原生例外，保留 5,858 行的存储序、源序与全体字节序空位。按 recording_id 对场景，用 window_id 取顺序对照，沿用 r2 的同一次流。原生资格、正式标签、正控与联合出件仍由各自原程序和授权负责。[C01][C12][C13][C14][C17][C18][C19][C20][C21][C22][C23]

使用原独立种子进程。三颗都按原可用性门判断，模型减 CV 的配对区间上界须有限且严格小于零。未通过的种子不打开任一训练件。通过后才按同颗身份从 241 取表一次，核模型、源、配置、权重、终态、训练记录摘要和九切点、十层计数及有符号中位数。训练快层计数为 36,854 减 5,118，合计 31,736。速度低于 0.5 m/s 保持 S0，切点等值归上层。主算、独算使用同份内存。训练切点与主读上下文分层切点分开，不替代 B。[C07][C08][C15][C16][C17][C18][C19][C20][C24][C25][C26][C27][C28]

独算核合后同颗读取一次第 12b 项。训练分层摘要只在该种子受限进程，联合方向入口只接高速层个数和允许的三秒纵向 Top-1 有符号均值，与同次评估均值及个数配对。任一侧单位数至多四只给个数，任一通过种子遇小格则合并方向与 P3 读法缺失，不拿余颗补位。少于两颗通过不作合并解读。不得把私表、分位数、逐行结果或标签交回 PC。[C12][C13][C17][C18][C19][C24][C26][C29]

两项均不授予额外标签读取、独立评分、后续噪声或曲线使用、重新生产、增删既有材料、对外发布或另行转运。只回原授权内的行政身份、绑定、摘要、退出和时间。遇异常保留原号，不补发。工时与现场文件长度未测。必须另有可核的真实部署、父端逐项授权和一次性登记、专用通道、实际容量、真实退出及受限接收证据。现无现场就绪结论。申请不含同意决定。[C01][C05][C06][C09][C10][C11][C12][C13][C14][C17][C18]

```claims
C01 | sha | T5\cl_mainline_next_after1311_20261216\NEXT_KEYAN10_AFTER_CL1311_r2.md | 013315c572e558a13cdd28069231c80b2c09af26ba222211aa6c4cd944d4e3f1
C02 | sha | T5\cl_mainline_next_after1311_20261216\CLAIMS_NEXT_KEYAN10_AFTER_CL1311_r2.txt | f4020fa32c2f8e0df1cd087a7e8ca9558fdd77f53cc5fe3809161210423a2d4e
C03 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C04 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C05 | sha | T5\cl1311_keyan10\WFTABLE_RECEIVED_CL1311.md | a5f8fe94c809ceac8b665f0002c72667b59f0c466eae5f79e4c0c0116f54d551
C06 | sha | T5\cl1311_wf_table_ops\SUPPLEMENTARY_DISPOSITION_CL1311.json | 0800808ebd5841ba3634ed513c716caaeb16a4dc171a62a38464c3be5e5e0635
C07 | sha | T5\cl1311_wf_table_parent_r4\WF-TABLE-CL1308-a01\complete.json | 429fb0665a293cb740cd983bb6bfe06670105361d4ab4ef9c02968e465907844
C08 | sha | T5\cl1312_wf_restricted_handoff\BINDINGS.json | 46d8b53b176955e3bcaca47dcc994454d34125cbee4ca342349dd4b156f60099
C09 | sha | T5\cl1312_wf_restricted_handoff\FILES.json | 4b73df48df33f1b4e276fcf30e4ca588fda4899fbbd075d6621ebff9ac958cf4
C10 | sha | T5\cl1312_wf_restricted_handoff\custody.py | 871bdd4a975de19aba555570d9c6569596fbd840f559d31b9845f9cf2666e048
C11 | sha | T5\cl1312_wf_restricted_handoff\entry.py | b98d1dea4f5280664f8c1a0ddeccf272cc8fa65c0daf20619584283c883ef867
C12 | sha | T5\cl1312_wf_restricted_handoff\HOST_CONTRACT.txt | dabc7300d87f3541d9d63fdc7ddae1f40eb3a34da84acf2db7cc6602b7221262
C13 | sha | T5\cl1312_wf_restricted_handoff\bridge.py | 906b3c695763b955f9845087087751112b99356e4ddac5e71f7fb45a6ef1f8a7
C14 | sha | T5\cl1312_wf_restricted_handoff\use.py | e0a62517f909221c509698982a9e66c8b83b0a4d5a2c45b4b41c10b0a3267500
C15 | sha | T5\cl1311_wf_origin\WF_T_RECEIPT_CL1311.json | 1c0306a8b210ad44454a2c3b4e3b5c1601fe1fa0f20644523bc28ce914c186f5
C16 | sha | T5\cl1311_wf_table_parent_r4\FILES.json | 0e208f39de010f0b98e7d1fd22deb3e205ded7590a493235f6ac61ad7a013206
C17 | sha | T5\cl1308_keyan10\wf\MODULE_WOMD_v0_6_CL1308.txt | b1b5bb208f0feebc1deaf5f7c111f4674e847975bbb191195b93c988abd968ca
C18 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C19 | sha | T5\cl1311_keyan10\reading\r2\same_pass.py | ca6a1f34fb8b3013810d8f97f00fc6869f155dfa15fc606d237bd7f9b920cf21
C20 | sha | T5\cl1308_keyan10\readers\three.py | 27c47f2a91b29cae433552805286cf4b5cbb66f22a1cf1c0f4d445cdf1183afc
C21 | sha | T5\cl1308_keyan10\readers\native.py | 93b5c2ddd35b2d363dbcea62394cd9aab2981a39097c37e96641926164ef250d
C22 | sha | T5\cl1308_keyan10\wf\native_exception.py | 9beaa1711a0d286fcad77292338b89b7e69e38d8b4b8bfad348615576b6fb3d5
C23 | sha | T5\cl1311_keyan10\reading\r2\WIRING.txt | 219f8ae073f7405687ef353e164e87bf116fc6cf2f38eb6e5a88a2d8082824a5
C24 | sha | T5\cl1308_wf_womd_tables\consumer.py | db1f8afda884b0b00bc9859c38ddf4ad02f5d3a3c9770fc3702bea09de9f85d5
C25 | sha | T5\cl1308_keyan10\readers\items18_k31.py | 45c0a5914deb4b07ae51ce650e2bfc9fb3de3d5cac198e694effeda62d3fe1e3
C26 | sha | T5\cl1308_keyan10\readers\main.py | 1e46a339d368a2b110f86ea6c623a6445bf757c69281c82e4b37aec737a8e796
C27 | sha | T5\cl1308_keyan10\readers\independent.py | df18666243086be57ede90403b0eafd33d3d13ab18609d461173ca523330e2d9
C28 | sha | T5\cl1308_keyan10\readers\analysis_core.py | 5028de3591189d8d30650ae8c21b05dcdca765c7ecb433ebab6e15df200b8f35
C29 | sha | T5\cl1308_wf_womd_tables\tables.py | 0a5aef322a1bc7ffe497d9dee71d5e800d4bad501018dbeb03e02903ec812a1c
```
