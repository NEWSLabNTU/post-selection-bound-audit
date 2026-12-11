# CL799 正对照训练窗口与预测台账交付

**结论 PASS。两臂台账均覆盖 12,940 个窗口和 12,190,177 个动作。T1 逐位通过 12,940/12,940，M_X 与 M_Y 的数值自检均通过。** [C07][C09][C10][C22][C24]

| 窗口块 | 车日 | 录制 | 窗口 | 每臂动作 | 两臂合计动作 |
| --- | ---: | ---: | ---: | ---: | ---: |
| X | 19 | 57 | 6,270 | 5,901,922 | 11,803,844 |
| Y | 20 | 69 | 6,670 | 6,288,255 | 12,576,510 |
| 合计 | 39 | 126 | 12,940 | 12,190,177 | 24,380,354 |

级别 2。数值、样本归属和动作覆盖决定后续训练窗正对照能否使用。  
Action: launch  
Written 2026-12-01 06:18

241 的原进程 PID 4124827 于台北时间 2026-11-30 16:18:13 启动，于 2026-12-01 06:06:40 退出，退出码为 0。06:09:29 独立读回同一实例的退出及 P4/P5 结果。VPN 断线前后核对到同一实例。派发范围到训练预测台账和验收证据为止。[C01][C02][C22][C27]

## 验收原始证据

1. **P1 清单。** 在 243 对 18 个训练根逐个运行绑定的 r4 窗口资格判据及录制、锚点去重，排除两臂都删除的车日。脚本从 #3242 读取预期值，X 和 Y 各自的三项计数完全相同。故意删去一个窗口时，比较拒绝。#3500 给出原进程退出和计数，#3501 导出两种格式的窗口清单。[C04][C05][C07][C12][C13][C20][C27]
2. **P2 归属。** 241 核验两臂冻结训练清单摘要，M_X 529,498 行，M_Y 526,206 行。X 块 6,270/6,270 只在 M_Y 清单，Y 块 6,670/6,670 只在 M_X 清单。把一个 Y 窗放到 X 块的反例被拒绝。[C08][C21]
3. **P3 训练 cache。** 243 使用原版 CL131 cache_build、train split 和限定的训练 H5 外部链接构建一份 cache。T1 全部 12,940 窗逐位通过。243 的合成反例改一个 S0 值即被拒绝。1,609,008,571 字节的压缩包按摘要核对后，经原始传输记录写入 241，#3519 确认解包清单及全部分片。两地 cache 头字节摘要一致。[C09][C14][C15][C23][C27][C29]
4. **P4 双臂覆盖。** 两臂共用同一 cache，按相同的已绑定窗口顺序，以原版 CL131 ledger 生成台账。验收逐窗逐动作核对槽位、候选 ID 和动作元组，并核对分片完整性。按补充件的枚举，每窗含 S0，含每个实际占用非目标槽位的删除，含每个该槽位与每个外部候选的替换。N=0、3、14、15 四种预核符合原枚举，移除删除动作的三个可用反例均被原版覆盖校验拒绝。[C02][C03][C10][C14][C16][C17][C22]
5. **P5 身份和数值。** 每臂使用各自冻结的 epoch 100 检查点，M_X 步 413,700，M_Y 步 411,100。错误检查点摘要的反例被拒绝。两次运行均使用 241 GPU1，BDF 00000000:04:00.0，UUID GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581，批 128、highest、确定性计算、CUBLAS_WORKSPACE_CONFIG=:4096:8。每个窗口块取按预先固定的 SHA 排序的 50 窗，两臂共用所选 100 窗，完成重复前向、置换和批次翻转自检。两臂的 100 窗都执行了置换，所有 Top-1 一致。[C10][C18][C22][C24]
6. **P6 基线。** 241 的 #3412 和 #4732 以同一 A0 请求脚本读取基线，台北采样约为 11-30 13:17 和 12-01 06:10。13 条约定的静态记录逐项一致，PC 上两份 A0 CL237 回执字节一致，修改一个摘要的反例被拒绝。dev H5 的核对限于 stat，历史 243 基线按原 A0 的既有回执绑定。[C11][C19][C25][C27]
7. **P7 盲态。** 资格判定的未来字段限于训练未来掩码。训练 cache 的原始标准输出列出实际打开的 13 个 H5 字段，范围为历史输入、地图、目标和索引。243 替身验证中，训练真值坐标字段在数据集读取前即被拒绝。范围审计及两臂原始输出记录的动作限于预测和一致性检查。[C09][C23][C26][C27]

| 数值自检 | M_X 实测 | M_Y 实测 | 接受门槛 |
| --- | ---: | ---: | --- |
| 重复前向最大 XY 差（m） | 0 | 0 | ≤ 1e-5 |
| 重复前向最大概率差 | 0 | 0 | ≤ 1e-6 |
| 置换最大 XY 差（m） | 3.773e-5 | 1.529e-5 | ≤ 1e-3 |
| 批次翻转最大 XY 差（m） | 2.36545e-4 | 2.36546e-4 | ≤ 1e-3 |
| Top-1 | 100/100 一致 | 100/100 一致 | 一致 |

## 可复核产物

- 窗口清单为 [windows.csv](selection_exports/windows.csv) 和 [WINDOWS.jsonl](selection_exports/WINDOWS.jsonl)。同源导出结果通过摘要逐件验证。[C07][C12][C13][C20][C24]
- 随附 [cache 头](terminal_products/ledger/cache/HEADER.json)、[M_X 台账头](terminal_products/ledger/M_X/ledger/HEADER.json)、[M_Y 台账头](terminal_products/ledger/M_Y/ledger/HEADER.json)。完整 cache 和台账分片存于 241 的本任务目录。各台账索引摘要与 cache 语义摘要见两臂终态回执。[C10][C14][C16][C17][C22]
- 原始校验输出位于 terminal_products 下的 selection、cache_build 和 ledger，包括原工具与外层进程的 stdout、stderr、逐臂 invariants.json、抽样表和通过对象。#4733 及 #4734 逐件回收并校验了 30 份原件。[C24][C30][C31]
- [SSH 原始回执索引](records/evidence_inventory.json) 载有 48 次调用的台北起止时间、原有请求摘要、原始回执路径和行范围。原样的 [范围扫描输出](records/scope_scan.stdout.txt) 和 [工具记录投影](records/scope_operations.json) 随附。[C26][C27][C28]
- [本地交付 SHA-256 清单](SHA256SUMS.txt) 覆盖报告、证据、计划、请求与校验代码。跨目录保存在原 SSH 包装器内的独立回执由证据索引绑定。[C27]

## 验收计划和首次执行前绑定

| 核对 | 计划 | 首次正式运行前的绑定记录 |
| --- | --- | --- |
| 修订 P4 预核 | PREFLIGHT_CL799_P4_CORRECTED.md [C32] | records/00_preflight_pins.json [C33] |
| P1 | ACCEPTANCE_CL799_SELECTION.md [C34] | records/03_selection_source_pins.json [C35] |
| P2 | ACCEPTANCE_CL799_MEMBERSHIP.md [C36] | records/07_membership_request_pins.json [C37] |
| P3 及 P7 字段守卫 | ACCEPTANCE_CL799_CACHE.md [C38] | records/launch_243_train_cache.pins.json [C39] |
| P4、P5、P6 与 P7 交付范围 | ACCEPTANCE_CL799_LEDGERS.md [C40] | records/08_ledger_request_pins.json [C41] |

## 前提文件与范围

| 分类 | 前提或记录 | 支撑陈述 |
| --- | --- | --- |
| 前提 | 派发、P4 补充件、核对纪律和预核原件。[C01][C02][C03][C42] | P1–P7 的执行范围及 P4 枚举。 |
| 前提 | r4 计数回执 #3242、243 选择终态 #3500、窗口文件和 P1 源绑定。[C04][C07][C12][C13][C20][C35] | P1。原 r4 资格函数、历史预期和完整输出一一对应。 |
| 前提 | A4 冻结清单摘要绑定、#3502 和 membership.pass.json。[C08][C21][C37] | P2。两份训练清单身份和逐窗归属。 |
| 前提 | 243 cache 原工具输出、终态 #3513、原样传输凭据和 241 cache 头。[C09][C14][C15][C23][C29][C39] | P3、P4、P7。T1、数据来源与两臂共同输入。 |
| 前提 | 两臂原任务检查点绑定、数值及 GPU 请求冻结、台账终态及台账头。[C10][C16][C17][C22][C27][C41] | P4、P5。原工件身份、动作数、数值验收及原进程退出。 |
| 前提 | A0 前后原始回执和比较输出。[C11][C19][C25] | P6。相同请求读取的 13 条记录及本机 A0 回执。 |
| 前提 | Codex 记录投影、范围原始扫描、精确回执索引与原产物导出校验。[C24][C26][C27][C28] | P7。实际调用以及读写范围。 |
| 背景 | CL770 C 的 r4 历史计数，241/243 盘位、状态和链路回执。[C04][C27] | 计数出处、盘位选择、VPN 恢复后的同一实例读回。 |
| 工具 | CL131 原工具包按预核摘要绑定。台账编排、Codex 审计扫描和交付索引脚本按文件绑定。[C03][C18][C43][C44] | 执行、底单生成及原件校验。 |

243 的资格产物写在 /mnt/disk1/thsxw/cl417_exposure/cl799_train_20261130_01。243 的训练 cache 与归档写在 /home/thsxw/cl799_train_cache_20261130_01，将大文件写入与训练 H5 分开的 /home 路径。241 的 cache 副本、台账和数值自检写在 /home/thsxw/cl417_exposure/cl799_train_20261130_01。训练预测进程按原派发脱离 SSH 运行。PC 写入落在本次 resume_supp01 交付及原日志包装器的回执目录。[C22][C27][C29]

范围扫描取本 Codex 会话的三段工具记录，覆盖 109 项，其中 84 条命令、21 项文件变更。扫描命中 0 条删除命令，校验通过 48 条 SSH 回执，记录其中 5 次任务目录写入和 1 次归档搬运。任务的子进程写入由冻结请求、对应远端日志和产物摘要补核。交付收尾在快照之后，只读上述本地证据并在同一交付目录写报告、索引、门禁回执和摘要清单。[C24][C26][C27][C28]

本地 Python 预演缺少 h5py，原 stderr 已保留。相同训练 cache 替身核对改在绑定的 243 环境完成，使用原冻结判据。两臂原始 stderr 包含 PyTorch 的嵌套张量及只读 NumPy 缓冲区警告，标准输出、退出码与数值原件一并归档。[C22][C24][C27][C45]

```claims
C01 | sha | cl799_cl417_positive_control/DISPATCH_CL799_TRAIN_WINDOW_LEDGERS_20261130.md | 3a564d3803b1d0afbb85440ed72fea9fcdc606cc2d0b2118554922d2d887dce2
C02 | sha | cl799_cl417_positive_control/SUPPLEMENT_01_CL799_P4_CORRECTION.md | e22056973da81c964d2297eca8d82425d5f54be8c73f898e2fb1013f9abd62a1
C03 | sha | cl799_cl417_positive_control/cl799_build_01/resume_supp01/records/01_preflight.stdout.txt | c783d327858b9a40b6a014945d2208c123aae13218170a59ca3846e1efbbad9e
C04 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3242_10.4.42.243/stdout.txt | 3a93b5c0d7a9ab26a292fced09df77de0b9d08f417d02f673ef74a21b3d6f466
C05 | sha | cl799_cl417_positive_control/cl799_build_01/resume_supp01/terminal_products/selection/selection.stdout.txt | 8e14cc32e3c35754b81b40e298be2b131f4200a63d417e4c025938f179fbeb80
C06 | exec | cl131_post_seed2_tools/tools/cl131/ledger.py | 45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5
C07 | sha | cl799_cl417_positive_control/cl799_build_01/resume_supp01/terminal_products/selection/selection.pass.json | 792340367c88c4f447d2fcd73f4fab213f8e400388a823ab4cc0f71c5c5f758f
C08 | sha | cl799_cl417_positive_control/cl799_build_01/resume_supp01/terminal_products/ledger/membership.pass.json | 39fb1d68d1687bbdf0463946d1811862cec6be48ec9771a3f4260cce20e3d07f
C09 | sha | cl799_cl417_positive_control/cl799_build_01/resume_supp01/terminal_products/cache_build/cache.pass.json | 90d61f1067334fbab3f7c03825ad3b463619b31af05716da8c3e12f549a3d605
C10 | sha | cl799_cl417_positive_control/cl799_build_01/resume_supp01/terminal_products/ledger/ledgers.pass.json | dd42044667ae3b9d86a7b5c8e99844aff201dc5e4b619726f9c01edc87542668
C11 | sha | cl799_cl417_positive_control/cl799_build_01/resume_supp01/records/a0_comparison.stdout.txt | b11de64ecd5d2a1c6216b534b9b4d909a589dc670176fdf3b53b2898669de8f7
C12 | sha | cl799_cl417_positive_control/cl799_build_01/resume_supp01/selection_exports/windows.csv | 6de96732d762231529439c25d2c31cde2eb6efc346da99f69db1d867190f8479
C13 | sha | cl799_cl417_positive_control/cl799_build_01/resume_supp01/selection_exports/WINDOWS.jsonl | 733b7f387b23989479f8be39e748f63e0fb030d8293026897e7de0f5cc27d196
C14 | sha | cl799_cl417_positive_control/cl799_build_01/resume_supp01/terminal_products/ledger/cache/HEADER.json | 3ff7fc0a8d82b3ee5bed7b241f95db471c82d79ab3746382e89a21d953420581
C15 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3513_10.4.42.243/stdout.txt | 0223f2a83f17b2dbd607e10e86eae9c92e95aa05a8f993c886c4a198def915be
C16 | sha | cl799_cl417_positive_control/cl799_build_01/resume_supp01/terminal_products/ledger/M_X/ledger/HEADER.json | de2eb9143ae3ec4d893e00fbdce6f88374fa25bc416c574be881c7c5082043b1
C17 | sha | cl799_cl417_positive_control/cl799_build_01/resume_supp01/terminal_products/ledger/M_Y/ledger/HEADER.json | 18becf5375a630aecf131354ef256589844b127e8a95bc0c672e7d4ffdc65b11
C18 | exec | cl799_cl417_positive_control/cl799_build_01/resume_supp01/ledger_pair_241.py | cddcc67348db8c8f041a53b546d20fc0b8ad59e5a30e17caee0863f554414efe
C19 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3412_10.4.42.241/stdout.txt | 3c0d7e3b06bba018d0ba37f17efbfda8f58f4ee75ad2bca18510b5e3adcfcb1e
C20 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3500_10.4.42.243/stdout.txt | 911d516db7686b3b20d44bbfbfedca32717ea6ed9a830f8c5dee3bc587b410ae
C21 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3502_10.4.42.241/stdout.txt | 719b86534d08f4916a3ef7df72d89d9db91ff8fc005320ead9d6bc432a50c75b
C22 | sha | cl131_post_seed2_tools/phase_b/ssh_log/4731_10.4.42.241/stdout.txt | 9effebeabc40bcb4e4e76eb0d31a2947c4134955db2bafdea5303613b5da17af
C23 | sha | cl799_cl417_positive_control/cl799_build_01/resume_supp01/terminal_products/cache_build/cl131_cache.stdout.txt | a5235de768d585811befc528d4afb8d99d332597f040a02370ad61cbecd7c051
C24 | sha | cl799_cl417_positive_control/cl799_build_01/resume_supp01/records/collect_closeout.stdout.txt | 97a24f36565deaeced02004bb3ac7933f48d4bc071c8c3c858b4fe44e8e39e6e
C25 | sha | cl131_post_seed2_tools/phase_b/ssh_log/4732_10.4.42.241/stdout.txt | 3decef0f0a2457e7fe5389740082d737ec77e9f80aa52e99f2c0d244ec0d2949
C26 | sha | cl799_cl417_positive_control/cl799_build_01/resume_supp01/records/scope_scan.stdout.txt | 4b48b1a3b3a3792fab80dcb59273ce4e8888883de4bfadf2874bc88078523697
C27 | sha | cl799_cl417_positive_control/cl799_build_01/resume_supp01/records/evidence_inventory.json | 87e80e4dbc2799565830521f8c5b1274a4502b66998e58fcd52dd0fbeac6a0bb
C28 | sha | cl799_cl417_positive_control/cl799_build_01/resume_supp01/records/scope_operations.json | 33ff748c3db5c7ff2c11793d41907ca7efa2a516225be40c197b5f7b62436d24
C29 | sha | cl799_cl417_positive_control/cl799_build_01/resume_supp01/records/cache_archive_transfer.meta.json | b508ac77d9793f9180ffec9431f3cac804b4046865e6a432063b6dfb03bfb5a8
C30 | sha | cl131_post_seed2_tools/phase_b/ssh_log/4733_10.4.42.243/stdout.txt | 8d72c98aa78460ea4387e9b8eb06d0e620d00827b5f9dcbbbb80e900ef52bc88
C31 | sha | cl131_post_seed2_tools/phase_b/ssh_log/4734_10.4.42.241/stdout.txt | 6fa8a948c51565ee6f418c069a6fd2f49a453af7d5f447f087611ec0874091d8
C32 | sha | cl799_cl417_positive_control/cl799_build_01/resume_supp01/PREFLIGHT_CL799_P4_CORRECTED.md | d20fde46c6d1185404e88ff278e112b3a0d4bf2dffa71eed1c440a22d355e208
C33 | sha | cl799_cl417_positive_control/cl799_build_01/resume_supp01/records/00_preflight_pins.json | 264e31c7f6ee026f742671a8926d257556a0541279822cd80a123b000f8c49f1
C34 | sha | cl799_cl417_positive_control/cl799_build_01/resume_supp01/ACCEPTANCE_CL799_SELECTION.md | df0341d78f0f8e0989dbe67cc2d2c31d01db5998b99019b3a67eb2072c94e5c5
C35 | sha | cl799_cl417_positive_control/cl799_build_01/resume_supp01/records/03_selection_source_pins.json | 4427effbe190769806dc795344ed73d166ab895de9c7d8b0b4ebc46a24117a2a
C36 | sha | cl799_cl417_positive_control/cl799_build_01/resume_supp01/ACCEPTANCE_CL799_MEMBERSHIP.md | 1b37e212d21a3948307a9abd315dab0c44ec7343d676b4a8fcff12faeac0a245
C37 | sha | cl799_cl417_positive_control/cl799_build_01/resume_supp01/records/07_membership_request_pins.json | 8a3ff3f41143cf74377a89ce7c4bc816ad5384d15b8ca406550a14a1bce8295a
C38 | sha | cl799_cl417_positive_control/cl799_build_01/resume_supp01/ACCEPTANCE_CL799_CACHE.md | 321a581c4e7f5f532fcd69e9708f28a6b796fbab7e2eb60f12cddc8bb1a0a886
C39 | sha | cl799_cl417_positive_control/cl799_build_01/resume_supp01/records/launch_243_train_cache.pins.json | c5f6847bb9b6b93bcf560077c2406f649e85eed6a999991b0c829bb8a4186e22
C40 | sha | cl799_cl417_positive_control/cl799_build_01/resume_supp01/ACCEPTANCE_CL799_LEDGERS.md | 253bc6e5c584832d273d654772eb25cbae651c0a58fdaf55b62fbcaf7fb87a6d
C41 | sha | cl799_cl417_positive_control/cl799_build_01/resume_supp01/records/08_ledger_request_pins.json | c50a689e8c05db3d7b72418327cfad76eb17dd6f795afb14d0db81b397e1c47c
C42 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C43 | exec | cl799_cl417_positive_control/cl799_build_01/resume_supp01/scan_cl799_scope.py | f2de37204dad8f9f51912dca6eb0591093f67fb8ae99ef14159342a05e5a0318
C44 | exec | cl799_cl417_positive_control/cl799_build_01/resume_supp01/build_cl799_closeout_manifest.py | ecbeec6c6d39b720add9fec12413a78c42814c2808961df85bc00ba948c55ab4
C45 | sha | cl799_cl417_positive_control/cl799_build_01/resume_supp01/records/cache_selftest.stderr.txt | 9770d5f41338e53f1e200daf69a58450c2cd8c2dcc06b4cd62391f408cf82e51
```
