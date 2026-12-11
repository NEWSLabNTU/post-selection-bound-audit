# CL999G 补充 01 交回：两份 H5 的写出代码按摘要比对未见不同；v₀ 与数值 L 的复算脚本、读取器、开发集正对照脚本已写好，合成自测 34/34 通过；没有读任何标签，没有运行复算，没有打开留出 H5 [C01][C02][C46][C53]

Tier 1 - 判错的代价是接标签时缺输入、读取器授权含糊或读错字段；恢复途径：本轮只比对代码摘要、写脚本、在演练根里用合成输入自测，没有读任何标签，没有运行复算，也没有打开留出 H5 或开发集 H5，可以重做。[N01]
Action: none
写于 2026-12-08 19:22，会话「留出套用连接」。派发 [C01]，补充 01 [C02]，回执 [C03]；负责人决定 [C04]，更正 [C05]。交给「留出线7b」，抄送统筹。[N01]

## 0 结论

- **第 1 节，写出代码比对。** 没有发现不同，所以不停。登记第 9.10 项规定，留出 H5 用写入器 651d3030 [C06]。规格 v0.2 给开发集 H5 绑的两个写出文件 [C07][C08][C09]，与留出受保护构建实际用到的两个文件摘要相同 [C10][C11]。留出构建的计划由开发集 CL133 计划派生，只改了数据、路径和上限几项 [C12][C15]；CL133 的 13 个代码文件在原处逐个核过 [C13][C14]。有一处我在本轮权限内核不到，见第 1 节末条。[N01]
- **第 2 至 5 节。** 三份脚本与访问记录格式都已写好。自测全部是合成输入，34 项全过 [C46]。strace 核对 31 项全过（第二版核对器）[C53]。按补充 01，复算与开发集对照都留到补充 02 绑定摘要后再跑。[N01]
- **实测耗时。** 开发集模式算摘要，在 4,295,044,512 字节的替身文件上实测：冷读 33.07 秒，约 130 MB/s；热读 4.80 秒，约 895 MB/s [C47][C48]。真实开发集 H5 本轮没碰，它的大小与所在盘见第 3 节。[N01]
- **要「留出线7b」定的五件事**见第 6 节，其中包括 cl149 访问日志由谁写。[N01]

## 1 两份 H5 写出代码的摘要比对（不打开留出 H5）

- 只比对代码摘要。没有打开留出 H5 [C62]，也没有打开开发集 H5。[N01]

| 项 | 开发集 H5（h5_b1，ab698b23） | 留出 H5（CL999C 生产构建，41f9583d） | 证据 |
|---|---|---|---|
| 写入器 `base_dataset_provenance_cl133.py` | 规格 v0.2 绑 651d3030 | 生产构建前核为 651d3030；登记第 9.10 项也绑 651d3030 | [C09][C11][C06] |
| 驱动 `run_cl133_b1.py` | 规格 v0.2 绑 00180434 | 生产构建前核为 00180434 | [C08][C10] |
| CL133 代码 13 个文件 | 同一份 CL133 文件 | 生产作业的 c0 段在原处逐个核对，13 个都是 OK | [C13][C14] |
| 构建计划 | `plan_cl133_b1.json`（名字对应 h5_b1） | plan_a 由它派生，只改数据、路径与上限七项；代码键都没改 | [C12][C15] |

- 冻结的 cl131 缓存构建程序在说明里分列了两份开发集 H5 的写入器：旧开发集 H5 用 8eb457b6，CL133 开发集 H5 用 651d3030 [C16]。正对照绑的开发集 H5 是 CL133 那份，即 h5_b1，摘要 ab698b23 [C07]。[N01]
- 计划里改动的非路径键只有 limit_bytes [C12]。它是写入器的配额上限，不是代码。[N01]
- **核不到的一处。** 开发集 h5_b1 那次构建自己写的回执（`build_receipt.json`、`writer_identity.json`）在 `dev_cl133/h5_b1` 下，不在本补充的读取范围内。所以开发集一侧“实际跑的是哪份代码”，凭的是规格绑定与计划名，不是那次运行自己的记录。要补上这一环，补充 02 可以给这两个文件的读权限，只读代码摘要字段。[N01]

## 2 v₀ 与数值 L 的无标签复算（`code\restage_v0L.py` [C23]）

- **取值。** v₀ 是缓存元数据的 `ego_speed_t0_mps`，L 是缓存元数据的 `L_w`。已绑的载入器把它们放进 `dev.v0` 与 `dev.L` [C18][C19]，驱动再把这两个量交给批次的 speed 与 excess [C20]。所以复算不另写取值代码：直接调用 a1 驱动里已绑的载入函数，它对三个系统都跑一遍 [C25]。[N01]
- **同 a1 的运行条件。** 驱动文件 `apply_heldout_r3.py` 先按摘要核对，再从代码根载入，函数原样复用：核代码、配置阶段、读收据、载入器、资格核对、模块检查。读取隔离也同 a1：Landlock 名单是 a1 的名单加上 a1 封存包和本脚本所在目录 [C26]，拒读探针读到即拒 [C27]。启动草稿照 CL999F 在 strace 下运行，轨迹写进私有根。轨迹分类用 `classify_restage_01.py`：规则照 CL999F 补充 01 的分类器原样搬来，甲类改为代码根加本脚本，白名单外不为 0 即 FAIL。[N01]
- **对账，任一不符就不封存。**
  - a1 封存清单与所列 10 个文件逐个核摘要。[N01]
  - 三个系统的窗口键、v₀ 字节、L 必须相同。[N01]
  - 窗口键及其顺序必须等于 a1 的 common.npz。[N01]
  - 由 L 按登记切点分档 [C22]，写法与 actions.py 相同 [C21][C24]，必须与每个系统已封存的 L_band 逐窗相同 [C28]。有一窗不同就不写 v0_L.npz，退出 2 [C29]。[N01]
- **输出**在私有根：v0_L.npz（格式同 prejoin 的封存件）、evidence.json、清单 v0L_manifest.json。公开文件 PUBLIC.json 只有四项：退出码、窗数、分档不符窗数、清单摘要。进程不打印任何东西。[N01]
- **启动草稿（未运行）。** `launch\v_00_precheck_restage_241.sh` 只读核对；`v_01_start_restage_241.sh` 把脚本复制到 `W/code_g1` 后启动，私有根是 `W/private_ho7b_v0L_a1`；`v_02_end_restage_241.sh` 读退出码与 PUBLIC，并分类轨迹。三份都要写 W，本补充没有这项权限，所以我没有运行任何一份。摘要见清单 [C57]。[N01]
- **合成自测 S01–S12 全过。**
  - S01：登记切点的边界值。[N01]
  - S02、S08、S09：a1 包与清单的核对。[N01]
  - S03–S07：对账，含一窗分档不符时退出 2、不写 v0_L.npz。[N01]
  - S10：输出与 PUBLIC。[N01]
  - S11：标准流不私有时退出 3。[N01]
  - S12：在真实 `W/code_r3` 上核过代码后，合成配置摘要不符，于配置阶段被拒，退出 3 [C58]。这一项只走到配置阶段，不是复算。[N01]

## 3 标签读取器（`code\ho7b_join_reader.py` [C30]）

- **读什么。** 只读两个字段，只取前 30 帧 [C35]，只读给定键的窗，每窗一次，一个生命周期（R02、R03）。窗到 H5 组的对应取自缓存元数据的 h5_group，与现有开发集读取器 H5Truth 相同 [C43]。H5Truth 读的是整段数组 [C44]。[N01]
- **留出模式，按这个次序，没有关闭开关。**
  1. 签署的 7b 批准记录：给定摘要必须等于已签记录，磁盘文件也要逐字节核对。[N01]
  2. 放行单：磁盘文件逐字节核对给定摘要。放行单里必须各恰好有一行 `seal_manifest_sha256: …` 和 `heldout_h5_sha256: …`，分别等于 a1 封存清单 [C38] 与留出 H5 的绑定值。[N01]
  3. 缓存 WINDOWS.jsonl 按摘要核对。[N01]
  4. 写访问记录的前半条 [C33]。[N01]
  5. 算 H5 文件摘要，等于绑定值 [C34] 才交给 h5py 打开。[N01]
- **开发集模式。**
  1. 路径字符串必须精确等于绑定的开发集 H5 路径 [C36]，不等就在任何文件访问之前拒绝 [C31]。[N01]
  2. 调用 check_split [C32]。[N01]
  3. 缓存 WINDOWS.jsonl 核对规格绑定的 0cf18363 [C37][C67]。[N01]
  4. 算文件摘要，并记下耗时。[N01]
  5. 打开。[N01]
- **替身绑定。** 演练用，只在它的演练根之内可用；给根外路径就拒（R10）。真实绑定写死在模块里。[N01]
- **合成自测，全过。**
  - R01–R13：留出模式的正例、重复读、重开、批准记录与放行单的五种违例、H5 摘要不符、根外路径、未知窗、日志有外来行、日志编号。[N01]
  - D01–D06：开发集模式。D01 用真实绑定指向演练根里的替身文件，在打开之前被拒。[N01]
  - 按 strace 计数（第二版核对器）[C53]：[N01]
    - 七种被拒的情形，留出 H5 的打开数都是 0。[N01]
    - 摘要不符时只有算摘要那一次打开，h5py 没有打开。[N01]
    - 访问记录总在 H5 之前打开。[N01]
    - D01 及之后的所有情形，替身目标文件的打开数都是 0。[N01]
    - 整份轨迹里，真实数据路径的打开数是 0 [C55]。[N01]
- **实测耗时。**
  - 替身文件 4,295,044,512 字节，放在 /home 机械盘 [C48]。用读取器开发集模式实际走的摘要函数测：冷读（fadvise 清缓存后）33.07 秒，热读 4.80 秒 [C47]；正对照替身那次热读 1.52 秒 [C49]。[N01]
  - 真实开发集 H5 在 /mnt/evo 的 NVMe 盘上，本轮没有读它的大小。作为参照，留出 0.h5 是 40,520,953,665 字节 [C61]。同等大小按上面实测的速率，约 45 秒到 5 分钟。这是估计，不是实测。[N01]

## 4 开发集正对照（`code\dev_control_compare.py` [C40]）

- **窗口选法。** 取绑定的开发集缓存里元数据带 h5_group 的全部窗，按 UTF-8 字节序排列 [C41]。同一份清单交给两条路径：新读取器的开发集模式，以及现有的 H5Truth [C42]。[N01]
- **比较与输出。** 逐窗比较前 30 帧的 dtype、形状与字节，只出相同与不同的计数。补充 01 第 1 节要的开发集结构元数据也一起报：两个字段的完整形状与 dtype，以及各自的窗数。不写任何数值、窗口键或路径。[N01]
- **自测。** D07 在替身上跑整个脚本，12 窗全部相同 [C59]。D08 改动一个值、一位掩码、一个 dtype，三处都被计为不同。[N01]
- **启动草稿 `launch\d_01_dev_control_241.sh`（未运行）。** 四个值待补充 02 绑定，未绑定就停下 [C65]。它在 strace 下运行，另报绑定开发集 H5 与留出构建根各自的打开次数。[N01]

## 5 留出访问记录

- 格式按补充 01 第 5 节实现 [C39]，每次接标签两行。[N01]
  - 前半条：序号、PC 时刻、241 时刻、放行单摘要、读取器摘要、封存清单摘要，目的写“唯一一次接标签”。在打开 H5 之前写 [C33][C68]。[N01]
  - 后半条：读取窗数、退出码、241 时刻。[N01]
  - 不写结果、路径或报错正文。文件只追加；有外来行或编号不连续时拒绝写入（R12、R13）。[N01]
- 演练只写在演练根里的同名替身文件。正式文件 `access_log_ho7b\HO7B_LABEL_ACCESS_LOG.md` 没有建，也没有碰。[N01]

## 6 要「留出线7b」定的事

1. **开发集正对照的输入。** 开发集缓存目录（读取器按规格绑定其 WINDOWS 摘要 0cf18363 [C67]）、check_split 用的 purpose，以及解锁所需的登记文件与摘要。[N01]
2. **cl149 访问日志由谁写。** 补充 01 要求读取前在 cl149 开发集访问日志记一条 [C63]。但我的常设约束是不打开、不追加这份日志。需要书面授权我写，或者由你那边写好之后再放行运行。[N01]
3. **放行单格式。** 读取器要求放行单里各恰好一行 `seal_manifest_sha256:` 与 `heldout_h5_sha256:`。起草时请照这个格式写，否则读取器会拒绝 [C69]。[N01]
4. **第 1 节核不到的一处**是否要补（见第 1 节末条）。[N01]
5. **补充 02 的写权限。** 复算的启动草稿要写 `W/code_g1`、`W/private_ho7b_v0L_a1` 和 `W/run_v0L_a1.exit`。[N01]

## 7 过程与记录

- 241 上我的三次连接：#6499（只读列代码与 H5Truth 源码），#6502（部署 code_g1 并跑合成自测），#6503（第二版轨迹核对）。部署后 6 个文件摘要相符 [C45]。演练根 st01 留下约 4.19 GB 的替身文件 [C60]。包装器不许在 cl131 以外删除，所以留着。[N01]
- **第一版轨迹核对没过，29/31 [C50]，是我自己工具的预期写错了，已改正。**[N01]
  - R04 那项，是测试本身读了两次日志来证明内容没变，不是读取器写了日志 [C51]。[N01]
  - “真实数据路径 3 次”，是 `W/code_r3` 目录本身被导入系统和 os.walk 打开，第一版只放行了目录下的文件 [C52]。[N01]
  - 第二版 [C56] 把 R04 的预期改成恰好 2 次，把目录本身归入代码类，并按类别出计数。它在同一份保存的轨迹上重跑，得 31/31，三次都在目录本身这一类 [C54]。被测代码与测试没有改，也没有重跑测试。第一版原样保留。[N01]
- 本机只读了派发与补充 READ 所列的目录、CL999F 的分类器，以及 cl131 记录目录里的旧记录（属写权限范围）。241 上只读了 `W/code_r3` 的代码与 W 的文件名列表；写入只在 `join_build` 下。[N01]
- 全部文件与记录的摘要见清单 [C57]。交回后停下 [N01]。

```claims
C01 | sha | T5\cl999_heldout_protected_build_prep\DISPATCH_CL999G_LABEL_JOIN_ENTRY_BUILD.md | 99b886da9d416f67b99eaa0cfed8d94c3b85ec0d41a57132623cf466392cb5b0
C02 | sha | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_01_CL999G.md | 7f7f54e45753dd514271e8b3c50de278e352cf272a659520cfd1f02e96f0e455
C03 | output | T5\cl999_heldout_protected_build_prep\CLAIMS_SUPPLEMENT_01_CL999G_4.txt | regex ^RESULT: PASS$ | exactly 1
C04 | sha | T5\cl999_heldout_protected_build_prep\OWNER_MESSAGE_2026-12-08_1803.txt | dffb3fe8560b894dd9c6ccd89d581bae7a0475cbe0f020da2c8d6fd0e8afac8c
C05 | sha | T5\cl999_heldout_protected_build_prep\OWNER_MESSAGE_2026-12-08_1807.txt | c4930576b9ffedb0b08c7900e1539b774f3ca5110f261d9c4a8e395dc73af37c
C06 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 187 | contains "按原生方式重算新 H5 记录的工具绑定写入器 651d3030"
C07 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 20 | contains "Registered dev H5 `/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5`, SHA `ab698b23ecddc4420488e6f5a345eb6dde27cabe2aa3814a0feb6765df0134fa`"
C08 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 232 | contains "00180434764001f3ff3276c906fb19a6e44f01db6a77dc25bec3e82a4d7757d0"
C09 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 233 | contains "651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7"
C10 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6250_10.4.42.241\stdout.txt | 15 | contains "/home/thsxw/cl133/code/run_cl133_b1.py: 00180434764001f3ff3276c906fb19a6e44f01db6a77dc25bec3e82a4d7757d0"
C11 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6250_10.4.42.241\stdout.txt | 16 | contains "/home/thsxw/cl133/code/base_dataset_provenance_cl133.py: 651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7"
C12 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 80 | contains "plan_a keys changed: dataset_mapping, expected_scene_count, limit_bytes, output_root, scenario_root, scene_manifest, work_dir"
C13 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 90 | contains "-- c0.out"
C14 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | regex ^[A-Za-z]+/[A-Za-z0-9_./]+: OK$ | exactly 13
C15 | line | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb_make_plan_v2.py | 14 | contains "each the CL133 plan with exactly expected_scene_count, output_root, work_dir,"
C16 | line | T5\cl999_heldout_protected_build_prep\exec_glue\records\ssh_6187_stdout.txt | 1812 | contains "old dev H5: 8eb457b6...; CL133 dev H5: 651d3030..."
C18 | line | T5\cl999_heldout_protected_build_prep\exec_glue\load_heldout.py | 99 | contains "self.L = np.array([int(m['L_w']) for m in ev], dtype=np.int64)"
C19 | line | T5\cl999_heldout_protected_build_prep\exec_glue\load_heldout.py | 101 | contains "self.v0 = np.array([float(m['ego_speed_t0_mps']) for m in ev], dtype=np.float64)"
C20 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 487 | contains "tuple(vehicles), tuple(dates), dev.v0, dev.L)"
C21 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6498_stdout.txt | 109 | contains "np.searchsorted([26, 52], excess, side='left')"
C22 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 149 | contains "1–26、27–52、≥53"
C23 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\code\restage_v0L.py | be26f604e17482c304ce66d26bdad451fd5258665fd5a95e64cade555e4529ac
C24 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\code\restage_v0L.py | 101 | contains "np.searchsorted(list(BAND_CUTS), excess, side='left')"
C25 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\code\restage_v0L.py | 227 | contains "A.load_heldout_system(system, binding_raw, receipt, roots, mods, config, allowed_splits)"
C26 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\code\restage_v0L.py | 203 | contains "abi = restrict([A.CODE, HERE, Path(config_path), *declared, *roots, Path(a1_root), *runtime],"
C27 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\code\restage_v0L.py | 218 | contains "the denied probe path was readable"
C28 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\code\restage_v0L.py | 239 | contains "('actions', 'cells', 'L_band')"
C29 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\code\restage_v0L.py | 135 | contains "if mismatch == 0:"
C30 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\code\ho7b_join_reader.py | e0839712c4903cbac6d68dc09974bba038a839ebfdcc3b022b518279926f99b5
C31 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\code\ho7b_join_reader.py | 248 | contains "h5_path != binding.dev_h5_path"
C32 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\code\ho7b_join_reader.py | 252 | contains "common.check_split('dev', purpose, unlock)"
C33 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\code\ho7b_join_reader.py | 239 | contains "reader.log.begin(pc_time, release_sha256, own_sha256(), binding.a1_manifest_sha256)"
C34 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\code\ho7b_join_reader.py | 241 | contains "if sha_file(h5_path) != binding.heldout_h5_sha256:"
C35 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\code\ho7b_join_reader.py | 287 | contains "np.asarray(traj_ds[:SCORE_FRAMES])"
C36 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\code\ho7b_join_reader.py | 85 | contains "dev_h5_path='/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5'"
C37 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\code\ho7b_join_reader.py | 87 | contains "dev_cache_windows_sha256='0cf183635e72775fd0af649e20944f0ecfd4889335539ca3cc54add5ae5abc57'"
C38 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\code\ho7b_join_reader.py | 83 | contains "a1_manifest_sha256='5267164302ee196511b09c69ce518ea09d17cf0547f135a8940fc6854b737daf'"
C39 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\code\ho7b_join_reader.py | 132 | contains "HEAD = '# HO7B 接标签访问记录（只追加）'"
C40 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\code\dev_control_compare.py | 35181dbf26530f18a2ccdbe28b9671414b6cd3368e4d47f62c6054c3c31b47fc
C41 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\code\dev_control_compare.py | 27 | contains "for wid in sorted(rows, key=lambda s: s.encode('utf-8')):"
C42 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\code\dev_control_compare.py | 81 | contains "old = H5Truth('dev', binding.dev_h5_path, cache_dir, purpose=purpose, unlock=unlock)"
C43 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6499_stdout.txt | 131 | contains "self.group[wid] = meta['h5_group']"
C44 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6499_stdout.txt | 135 | contains "return np.asarray(g['center_gt_trajs'][()]), np.asarray(g['center_gt_trajs_mask'][()])"
C45 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6502_stdout.txt | 8 | contains "code_g1 6 files MATCH"
C46 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6502_stdout.txt | 78 | contains "SELFTEST 34/34 PASS"
C47 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6502_stdout.txt | 39 | contains "cold 33.07 s (130 MB/s), warm 4.80 s (895 MB/s)"
C48 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6502_stdout.txt | 20 | contains "dev.h5 bytes 4295044512"
C49 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6502_stdout.txt | 41 | contains "{"h5_digest_seconds": 1.52"
C50 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6502_stdout.txt | 112 | contains "TRACE CHECK 29/31 FAIL"
C51 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6502_stdout.txt | 95 | contains "R04_approval_digest_one_bit: access log opens 2"
C52 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6502_stdout.txt | 111 | contains "whole trace: opens of real data paths 3"
C53 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6503_stdout.txt | 45 | contains "TRACE CHECK 31/31 PASS"
C54 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6503_stdout.txt | 42 | contains "allowed_W_code_r3_dir_itself   opens 3"
C55 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6503_stdout.txt | 44 | contains "whole trace: opens of real data paths 0"
C56 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\code\selftest_trace_check_02.py | 0856fd2ac2561b3a5c8a5ba1376161a6071536c0a6c54eb8b6119b565ef777cf
C57 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\SHA256SUMS_CL999G_SUPP01.txt | 4fe259dd9cf070d16b56c4c06f0290f2b6f1700732e64a0497f19ba5c95adc97
C58 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6502_stdout.txt | 56 | contains "exit 3 at the bound configuration stage"
C59 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6502_stdout.txt | 43 | contains "traj same 12 diff 0; mask same 12 diff 0"
C60 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6502_stdout.txt | 118 | contains "4194972"
C61 | line | T5\cl999_heldout_protected_build_prep\exec_build\REPORT_CL999C.md | 77 | contains "40,520,953,665 字节"
C62 | line | T5\cl999_heldout_protected_build_prep\OWNER_MESSAGE_2026-12-08_1807.txt | 2 | contains "前置不再读留出 H5 的结构元数据"
C63 | line | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_01_CL999G.md | 33 | contains "读取前在 cl149 的开发集访问日志记一条"
C65 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\launch\d_01_dev_control_241.sh | 12 | contains "PURPOSE='@@PURPOSE@@'"
C67 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 20 | contains "`WINDOWS.jsonl` SHA `0cf183635e72775fd0af649e20944f0ecfd4889335539ca3cc54add5ae5abc57`"
C68 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\code\ho7b_join_reader.py | 39 | contains "PURPOSE_HELDOUT = '唯一一次接标签'"
C69 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\code\ho7b_join_reader.py | 117 | contains "for name in ('seal_manifest_sha256', 'heldout_h5_sha256'):"
N01 | nocode | supplement 01 delivery of CL999G: writer-code digest comparison, three scripts and their synthetic self-tests, access-log format, timing, open questions, stop
```
