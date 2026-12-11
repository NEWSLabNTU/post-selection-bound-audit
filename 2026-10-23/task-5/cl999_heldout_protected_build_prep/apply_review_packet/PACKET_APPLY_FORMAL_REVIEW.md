
===== FILE cl999_heldout_protected_build_prep/WALK_CL999_APPLY_FORMAL_20261208.md (whole file; sha256 464c33fc2be3ed3b47e9857bf0debf54d4eb0ecedbb19290358f9ec40361dabc) =====

    1  # WALK：留出集 7b 无标签套用的正式运行（r3 驱动，241，单进程，CPU）
    2  
    3  Tier 3 - 判错的代价是正式封存包不是登记的那一份，或封存前后的失败被当成可以重跑；恢复途径：封存清单写出之前的任何失败都不读私有内容、换新根重跑；封存清单写出之后的结果就是登记的那一份，合并位为失败时按登记停下。
    4  Action: seal apply_heldout_r3.py [C01]
    5  写于 2026-12-08 11:32，会话「留出线7b」。代码 r3 [C01] 与载入器 [C02]，真实配置 [C03]，代码根与配置阶段探查见补充 04 交付 [C04]。被审的上一步：补充 04 交付把关通过（见同目录 GATE_CL999A_SUPP04）。[N01]
    6  
    7  ## 0 运行的形状
    8  
    9  - 一个父进程，在 241 上以 `python -I -B` 运行 `W/code_r3/apply_heldout_r3.py CONFIG CONFIG_SHA256 PRIVATE_DIR`，标准流都接 `/dev/null` [C05]。不起子进程，不用 GPU：特征计算设为 CPU、4 线程 [C06]。[N01]
   10  - 真实运行与演练 r2 的差别只在输入（留出缓存与账本、真实交接物、真实回执、批准记录、暴露文件）和两处 r3 改动 [C07]；代码路径与 r2 演练相同，演练在开发集上以载入器模式走完全程到封存，rc 0、合并位 1 [C08]。[N01]
   11  - 唯一的“支出”是第一份写出了封存清单的私有根：它就是登记的封存包 [C22]。本运行不读任何标签，不读真值 [C10]。[N01]
   12  
   13  ## 1 步骤表
   14  
   15  | # | 步骤（进程，代码行） | 输入 | 留给下一步的状态 | 这里会失败的情形 | 失败的代价 | 已演练 |
   16  |---|---|---|---|---|---|---|
   17  | L0 | 启动前核对（执行方 shell） | 代码根 35 个文件、配置 8f09ae6d、新私有根、拒读探针文件 | 无 | 代码根摘要不符；私有根已存在或在 `W/inputs` 之内；探针文件不存在 | 无，未启动 | 代码根与配置在 P3 核过 [C04][N01] |
   18  | L1 | 分离启动（setsid，标准流接 /dev/null） | 同上 | 进程号与启动时刻记录 | 启动脚本写错 | 无 | r2 演练的启动方式 [C08][N01] |
   19  | D1 | 标准流检查（父，第 563 行）[C05] | /proc/self/fd | 无 | 标准流不是 /dev/null | 无，退出 3 | r2 [C08][N01] |
   20  | D2 | 代码核对（第 564 行）[C09] | 代码根 | `code_digests` | 任一摘要不符 | 无 | P3 [C04][N01] |
   21  | D3 | 配置阶段（第 567 行）[C10] | 配置、所列 16 个文件、批准记录、三张回执 | `config`、读取根 | 摘要、模式、批准、回执、规格不符 | 无 | P3 用的就是这份配置，16 个摘要各改一位都被拒 [C04][N01] |
   22  | D4 | 导入并核对来源（第 569 至 591 行） | 代码根 | 模块表（全部来自代码根） | 标签侧模块被加载；模块不在代码根 | 无 | r2 [C08][N01] |
   23  | D5 | 读取隔离（第 595 行）[C11] | 代码根、配置、所列文件、读取根、运行时库 | Landlock 规则，私有根可写 | 内核不支持；规则建立失败 | 无 | r2 用开发集路径；真实路径未演练，失败在封存之前 [N01] |
   24  | D6 | 拒读探针（第 609 行）[C12] | `W/inputs/denied_probe_cl999a.txt` | 无 | 探针可读，或探针不存在（未捕获的异常） | 无，退出 3 | 真实路径未演练；L0 核对探针存在且私有根不在 `W/inputs` 之内 [N01] |
   25  | D7 | 读参照与暴露 | 参照 c77f65a2、暴露 9d2ff9bd | 内存中的两份 JSON | 摘要不符 | 无 | 参照与 r2 演练同一份 [C13][N01] |
   26  | D8 | 每个系统：回执（真实规则）与绑定 | 已发布回执与绑定 | 回执、绑定字节 | 回执不是已发布的那份；h5 不等 | 无 | P3 的三个必败情形 [C04][N01] |
   27  | D9 | 每个系统：留出载入器（载入模块第 171 至 294 行）[C14] | 留出缓存与该系统账本 | 批次、F0、账本访问器 | 缓存或账本摘要、切分、窗口集合与属性不等、逐窗身份 | 无，封存之前 | 开发集上以同一载入器演练 [C08]；留出缓存上未演练；窗口集合相等只能在本步核实（P4 第 15 条） [N01] |
   28  | D10 | 每个系统：解码交接物（第 632 行）[C15] | 交接物复制件 | 参数数组 | 身份系统或模式、代码清单、绑定不符；F0 列序或检查点不符 | 无 | 替身交接物同一格式与同一代码；真实字节未解码过 [N01] |
   29  | D11 | 第一个系统：资格（第 637 行）[C16] | 安全键 a81ef6cd、受保护回执 332ce77c | 合格集与覆盖 | 合格键不等于批次键 | 无 | P4 读数：合格集等于窗口集 [C17][N01] |
   30  | D12 | 每个系统：施用策略、参数不变、门槛核对、参照 | 批次、参数、账本 | 各臂动作 | 参数被改；门槛与交接物不符；参照资产缺失 | 无 | r2 [C08][N01] |
   31  | D13 | 封存包（第 660 行，prejoin 第 54 至 90 行）[C18][C19] | 共同批次、资格、暴露、各系统结果 | `common.npz`、三份系统包、位移目录、`package.json` | 资格键或暴露覆盖不符；标签前核对的输入失败 | **这里开始写封存件**；封存清单写出之前失败的根作废 | P4 读数：暴露的 243 个日等于窗口城市日，tight ⊆ wide ⊆ 窗口集 [C20]；r2 走完 [N01] |
   32  | D14 | 收尾核对（第 662 至 664 行）[C21] | 模块表、代码根 | 无 | 标签侧模块被加载；代码根被改 | 已写的封存件作废，不读 | r2 [N01] |
   33  | D15 | 证据、封存清单、公开摘要（第 665 至 680 行）[C22][C23] | 私有根 | `driver_evidence.json`、`seal_manifest.json`、`PUBLIC.json` | 写入失败 | 封存清单已写出则以它为准 | r2 [N01] |
   34  
   35  ## 2 等待、共享资源与时间
   36  
   37  - 无等待点。运行时长按 r2 演练估：开发集 2915 窗从启动后的等待开始到结束约 22 分钟（00:59:48 到 01:21:49）[C24][C29]，留出 4817 窗按窗数比例估约 37 分钟，只是估计，没有在留出缓存上测过。[N01]
   38  - 241 的 GPU0 被别的进程占满 [C25]；本运行只用 CPU，不碰别人的进程。写入只在新私有根，可用空间约 2 TB [C26]。[N01]
   39  - 执行方启动后读一次进度确认进程在跑，然后释放聊天侧的等待；约 40 分钟后读一次结束记录。完成的标志是私有根里 `PUBLIC.json` 存在并可读出退出状态，且 `seal_manifest.json` 存在。[N01]
   40  
   41  ## 3 尝试规则（状态机）
   42  
   43  1. 每次尝试用新私有根：`W/private_ho7b_a1`、`a2`……不在 `W/inputs` 之内。[N01]
   44  2. **作废的尝试：**私有根里没有 `seal_manifest.json`。执行方只读 `PUBLIC.json`；若退出状态为 3，可读 `apply_error.txt` 的最后一行，打印前把窗口编号、录制名和时间戳一律替换为占位符。其余私有文件不打开，根目录设为 000 留档。修复后换新根重跑；这不算第二次封存，因为没有任何封存结果被读过。[N01]
   45  3. **登记的封存：**第一份写出了 `seal_manifest.json` 的根。退出状态 0：完成。退出状态 2：合并位失败，按登记停下报告，不接标签，不展示明细，排查限于合成数据与开发集已存产物，要看留出明细由负责人裁定 [C27]。合并位失败本身说明至少一个系统的 S 有出手，这已登记为披露 [C28]。[N01]
   46  4. 登记的封存之后不再起任何尝试。[N01]
   47  
   48  ## 4 演练没有覆盖、但都在封存之前的步骤
   49  
   50  D5、D6、D9、D10 在真实输入上没有演练。它们任一失败都在 D13 之前，代价只是换新根重跑，所以不阻挡启动。D13 之后的步骤在 r2 里以同一代码、同一进程顺序走过 [C08]。[N01]
   51  
   52  ```claims
   53  C01 | exec | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 93d83f37ad4eb96c58b7aec0b5d19d07d4bb752409f227bf207153aba1f76824
   54  C02 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\load_heldout.py | 04643ffdaae1e3637211c5c50b425969020e9542f7ab95dc3ca5f45a663a5300
   55  C03 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\config\config_ho7b_real.json | 8f09ae6d8e7f386e3eb74b7938bbb006e60d2f6b9bde5800674a49bcfa7c83e6
   56  C04 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6474_stdout.txt | 80 | contains "CHECK P3 PASS"
   57  C05 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 563 | contains "the driver requires private standard streams"
   58  C06 | output | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | regex pc\.setup_torch\(pc\.Config\(device=.cpu., threads=4\)\) | exactly 1
   59  C07 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\DIFF_apply_heldout_r2_to_r3.txt | 0ba3435cdb68e518d7c3331fa5181ffa8f4e9f475cc452717c9547057c6b69e8
   60  C08 | line | T5\cl999_heldout_protected_build_prep\exec_glue\REPORT_CL999A_SUPP01.md | 13 | contains "rc 0，合并位 1"
   61  C09 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 564 | contains "code_digests = verify_code(CODE)"
   62  C10 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 567 | contains "load_config(config_path, config_sha, LH)"
   63  C11 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 595 | contains "abi = restrict("
   64  C12 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 609 | contains "the denied probe path was readable"
   65  C13 | sha | T5\cl965_heldout7b_apply_entry\exec\records\first_round_binding.json | c77f65a271f1dcf2824a2ea7a79540ec4dde083698126d4fd49e8cce68fc1b6a
   66  C14 | line | T5\cl999_heldout_protected_build_prep\exec_glue\load_heldout.py | 186 | contains "'window attributes and cache windows differ'"
   67  C15 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 632 | contains "arrays, identity = load_handoff(entry['handoff'], receipt, system, mode, load)"
   68  C16 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 637 | contains "eligibility, counts = eligibility_from_safe_keys(config"
   69  C17 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6474_stdout.txt | 133 | contains "CHECK P4-INPUTS PASS"
   70  C18 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 660 | contains "passed = stage(common_batch, eligibility, exposure, result, private_root, code_digests, prelabel,"
   71  C19 | line | T5\cl965_heldout7b_apply_entry\exec\prejoin.py | 64 | contains "!= day_keys"
   72  C20 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\REPORT_CL999A_SUPP04.md | 8e24c86dde8e2f4eeaeb92fbbedd2dd9363ff13f0e44b71dd7aa9380ceca204f
   73  C21 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 664 | contains "raise Refused('code root changed during the run')"
   74  C22 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 678 | contains "seal_manifest(private_root)"
   75  C23 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 679 | contains "status = 0 if passed else 2"
   76  C24 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6198_10.4.42.241\meta.json | regex .start.: .2026-12-07T00:59:48 | exactly 1
   77  C29 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6198_10.4.42.241\meta.json | regex .end.: .2026-12-07T01:21:49 | exactly 1
   78  C25 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6474_stdout.txt | 2 | contains "0, 26256 MiB, 100 %"
   79  C26 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\records\e5_241_receive_console.txt | 1 | contains "available at W before writing 2083425271808"
   80  C27 | line | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | 93 | contains "失败时停下报告，不接标签，不展示明细"
   81  C28 | line | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | 119 | contains "说明至少一个系统的 S 有出手"
   82  N01 | nocode | reviewer walk of the formal apply run: steps, states, failure costs, attempt rule
   83  ```

===== FILE cl999_heldout_protected_build_prep/EVIDENCE_CL999_APPLY_FORMAL_20261208.md (whole file; sha256 d920e6e9e0778390feb92054ac6d22a65ef7e1dc69c84d270f7018e660e3a08f) =====

    1  # EVIDENCE：留出集 7b 无标签套用正式运行要留下的证据
    2  
    3  Tier 3 - 判错的代价是接标签时拿不出登记要求的某项证据（谁在什么代码、什么输入上封存了什么），而那时已无法补；恢复途径：下表每一项在启动前写明由谁、在哪一行写出，缺的在启动前补。
    4  Action: seal apply_heldout_r3.py [C01]
    5  写于 2026-12-08 11:31，会话「留出线7b」。配套 WALK 在同目录。[N01]
    6  
    7  | # | 谁需要 | 证据 | 由谁写出 | 只在何时可得 | 谁来比对、何时 | 状态 |
    8  |---|---|---|---|---|---|---|
    9  | E1 | 7b 批准：真实运行只能经明确的 7b 入口 [C02] | 两份批准记录摘要 | 驱动写进 `driver_evidence.json` 的 `approval_sha256`（第 668 行，真实模式才写）[C03] | 运行时 | 我，接标签前读执行方报出的摘要 | 由运行保留 [N01] |
   10  | E2 | 代码身份 | 代码根逐文件摘要、模块来源表 | 第 564 行核对，结果写进证据的 `code_sha256` 与 `modules_from_code_root` [C04] | 运行时 | 我，与 r3 内嵌表比 | 由运行保留 [N01] |
   11  | E3 | 配置身份 | 配置摘要 8f09ae6d | 证据的 `config_sha256` [C05] | 运行时 | 我 | 由运行保留 [N01] |
   12  | E4 | 交接物身份 | 三份交接物摘要 | 系统包的 `bindings.fit_handoff`（第 657 行附近）[C06]；复制记录在补充 04 交付 [C07] | 已在 | 我，与三张回执比 | 由运行保留；复制记录已存 [N01] |
   13  | E5 | 封存目录被临时开过权限 | 三处封存目录状态改变时间前后值 | 补充 04 的 #6468 至 #6470 原始记录 [C08][C09] | 已在 | 下次推送随披露一起加时间戳 | 启动前已取得 [N01] |
   14  | E6 | 无标签边界：本运行不读标签与真值 | 打开尝试清单、接标签次数 0、未加载的接标签后模块、Landlock 版本 | 证据的 `python_open_attempts`、`label_join_count`、`post_join_modules_not_loaded`、`landlock_abi`（第 665 至 675 行）[C10] | 运行时 | 我，读执行方报出的计数与清单中的禁用片段数 | 由运行保留 [N01] |
   15  | E7 | 暴露剔除集与四个车日标志（登记 8.2 与第 165 行）[C11] | 暴露文件 9d2ff9bd 原样进 `common.npz` | prejoin 写共同包（第 66 至 72 行）[C12] | 运行时 | 接标签时的分析代码 | 由运行保留 [N01] |
   16  | E8 | 资格与覆盖 | 资格键、覆盖计数 | `common.npz` 的 `eligibility`；`PUBLIC.json` 的 `decision_coverage`（`write_public`）[C13] | 运行时 | 我，读公开摘要 | 由运行保留 [N01] |
   17  | E9 | 标签前三项核对（补充登记第 6 节）[C14] | 合并位；明细与假组成员 | 合并位进 `PUBLIC.json`；明细进 `displacement/<系统>.json`，只封存不展示 [C15] | 运行时 | 合并位由执行方报；明细接标签后由登记代码读 | 由运行保留 [N01] |
   18  | E10 | 各臂动作在标签前封存（冻结设计第 7 节第 2 条）[C16] | 三份系统包与位移文件的摘要 | `seal_manifest.json`（第 678 行）[C17] | 运行结束时 | 执行方算清单文件摘要并报给我 | 由运行保留 [N01] |
   19  | E11 | 封存时刻的外部证明 | 封存清单的摘要 | 执行方报出 | 运行结束后 | 下次推送加时间戳，必须先于接标签 | 运行后取得；推送前不接标签 [N01] |
   20  | E12 | 参照与参数 | 参照文件摘要、各系统解码参数摘要 | 证据的 `references_sha256`、`parameter_sha256` [C18] | 运行时 | 我，参照与 c77f65a2 比 | 由运行保留 [N01] |
   21  | E13 | 窗口集合：属性与缓存相同 | 载入器的拒绝条件 | 载入模块第 186 行，不等即拒 [C19] | 运行时 | 运行本身 | 由运行保留（不等则作废重跑）[N01] |
   22  | E14 | 尝试记录 | 每次尝试的私有根、启动与结束时刻（241 与 PC 两边）、退出状态 | 执行方的启动记录与 ssh 记录 | 运行时 | 我 | 启动时由执行方记录 [N01] |
   23  | E15 | 补充分析（负责人 12-07 13:00 安排）要的账本字段 | 三份账本保持原样 | 本运行只读账本 [C20] | 接标签时 | 补充分析计划 | 由运行保留；计划在留出读取的 WALK 之前交 [N01] |
   24  
   25  - 这次没有“取不到”的一行。E5 一项已经发生（封存目录元数据变了），它是如实披露，不是缺口。[N01]
   26  - 补充分析计划不在本运行范围内，它在接标签那一步按负责人的安排执行，执行前交 [C21]。[N01]
   27  
   28  ```claims
   29  C01 | exec | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 93d83f37ad4eb96c58b7aec0b5d19d07d4bb752409f227bf207153aba1f76824
   30  C02 | sha | T5\cl997_heldout7b_approval_package\APPROVAL_RECORD_7B_SIGNED.md | 14ecc30ad46600b984a77e89b26554b3bd3d8b1878e371c6709e08e9adb04e8a
   31  C03 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 668 | contains "'approval_sha256': APPROVAL_SHA256 if mode == 'real' else None"
   32  C04 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 564 | contains "code_digests = verify_code(CODE)"
   33  C05 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\config\config_ho7b_real.json | 8f09ae6d8e7f386e3eb74b7938bbb006e60d2f6b9bde5800674a49bcfa7c83e6
   34  C06 | output | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | regex .fit_handoff.: receipt\[.handoff_sha256.\] | exactly 1
   35  C07 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6468_stdout.txt | 15 | contains "sha256 22650936d0710d7bba02453f9cfcf7958349df2f96833aea4d8b52f0089e9269 bytes 236889"
   36  C08 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6470_stdout.txt | 11 | contains "ctime 2026-12-08 10:54:57"
   37  C09 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\REPORT_CL999A_SUPP04.md | 8e24c86dde8e2f4eeaeb92fbbedd2dd9363ff13f0e44b71dd7aa9380ceca204f
   38  C10 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 675 | contains "'label_join_count': 0}"
   39  C11 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 165 | contains "三个正式系统使用同一剔除集合"
   40  C12 | line | T5\cl965_heldout7b_apply_entry\exec\prejoin.py | 68 | contains "'exposure': exposure"
   41  C13 | output | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | regex PUBLIC_FIELDS = \(.exit_status., .merged_bit., .decision_coverage.\) | exactly 1
   42  C14 | line | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | 93 | contains "接入标签之前可读的是一个合并的通过或失败位"
   43  C15 | line | T5\cl949_heldout_v1_1_scripts\exec_r2\prelabel.py | 1 | contains "write the private package and return a single public bit"
   44  C16 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 225 | contains "先封存各臂动作"
   45  C17 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 678 | contains "seal_manifest(private_root)"
   46  C18 | output | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | regex .references_sha256.: sha_bytes\(refs_raw\) | exactly 1
   47  C19 | line | T5\cl999_heldout_protected_build_prep\exec_glue\load_heldout.py | 186 | contains "'window attributes and cache windows differ'"
   48  C20 | output | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | regex mods\.ledger\.load_shard\(spec\[.ledger_dir.\] | exactly 1
   49  C21 | line | T5\cl999_heldout_protected_build_prep\OWNER_MESSAGE_2026-12-07_1303.txt | 4 | contains "在写留出读取的 WALK、EVIDENCE 和放行单之前，先写一份带时间戳的补充分析计划"
   50  N01 | nocode | reviewer inventory of the evidence the formal apply run must keep
   51  ```

===== FILE cl999_heldout_protected_build_prep/DISPATCH_CL999F_APPLY_FORMAL_RUN.md (whole file; sha256 48d5cbb32ff81c881abc04dc055503fc78458e24d4de80a434cf85c68b6db759) =====

    1  # CL999F 派发：留出集 7b 无标签套用的正式运行（r3 驱动，241，CPU），跑到封存，只读公开摘要
    2  
    3  Tier 3 - 判错的代价是正式封存包不是登记的那一份，或把封存之后的结果当成可以重跑；恢复途径：封存清单写出之前的失败换新根重跑，私有内容不读；封存清单写出之后不再起任何尝试。
    4  Action: seal apply_heldout_r3.py [C01]
    5  写于 2026-12-08 11:32，会话「留出线7b」。收件方：「留出套用连接」，最近交付 `exec_glue\supp04\REPORT_CL999A_SUPP04.md` [C02]。本派发要等 GPT 侧跨模型族审的意见处理完、统筹把关放行后才发出；配套 WALK 与 EVIDENCE 在同目录 [C03][C04]。[N01]
    6  
    7  ## 0 绑定
    8  
    9  - 驱动 `W/code_r3/apply_heldout_r3.py` 93d83f37 [C01]，载入器 04643ffd [C05]，代码根 35 个文件按 r3 内嵌表核对 [C06]。[N01]
   10  - 配置 `W/inputs/config_ho7b_real.json` 8f09ae6d [C07]：输入模式 heldout、交接物模式 real、许可切分 ho7b。配置里列的 16 个文件，摘要都以配置为准。[N01]
   11  - 不改驱动、载入器、配置、禁用片段表或任何已绑模块。[N01]
   12  
   13  ## 1 做什么
   14  
   15  1. **启动前核对（只读）：** [N01]
   16     - 代码根逐文件摘要等于 r3 内嵌表；配置摘要等于 8f09ae6d；[N01]
   17     - 新私有根 `W/private_ho7b_a1` 不存在，且不在 `W/inputs` 之内；[N01]
   18     - 拒读探针 `W/inputs/denied_probe_cl999a.txt` 存在；[N01]
   19     - 记下 241 与 PC 两边时钟、可用空间、GPU 占用（只看，不碰别人的进程）。[N01]
   20  2. **启动：** 照 r2 演练的启动方式，`setsid` 分离，标准输入、输出、错误都接 `/dev/null`，`python -I -B W/code_r3/apply_heldout_r3.py <配置> 8f09ae6d… <私有根>`（摘要写全）。记进程号与启动时刻。只用 CPU。[N01]
   21  3. **等待：** 启动后读一次，确认进程在跑，然后不必守着。按 WALK 的估计约 40 分钟后读结束记录；这只是按开发集演练时长推的估计 [C03]。[N01]
   22  4. **结束读数：** 只读 `PUBLIC.json`（退出状态、合并位、覆盖计数）。算私有根里 `seal_manifest.json` 的摘要；私有根内别的文件只算摘要，不打开。[N01]
   23  
   24  ## 2 尝试规则
   25  
   26  - **作废：**私有根里没有 `seal_manifest.json`。只读 `PUBLIC.json`；退出状态为 3 时可读 `apply_error.txt` 最后一行，打印前把窗口编号、录制名、时间戳一律换成占位符。别的私有文件不打开，这个根设为 000 留档。属于工程问题的，在不改科学约束的前提下修好，换新根 `W/private_ho7b_a2` 重跑并记下；要改驱动、载入器或配置才能过，停下报告。[N01]
   27  - **登记的封存：**第一份写出了 `seal_manifest.json` 的私有根。退出状态 0：完成，报告。退出状态 2（合并位失败）：按登记停下报告，不接标签，不看明细 [C08]。[N01]
   28  - 登记的封存之后，不再起任何尝试。[N01]
   29  
   30  ## 3 报告只写这些
   31  
   32  - 启动前核对的结果；每次尝试的私有根、进程号、启动与结束时刻（两边时钟）、退出状态。[N01]
   33  - `PUBLIC.json` 的三项；`seal_manifest.json` 的摘要与字节数；私有根内各文件的摘要清单。[N01]
   34  - 不打印动作、分数、参数、位移明细或任何窗口级内容。[N01]
   35  - 交回后停下。下一步归我：封存清单摘要随下次推送加时间戳，再写补充分析计划与留出读取的 WALK。[N01]
   36  
   37  ## 4 停下的情形
   38  
   39  - 启动前核对任一项不符；需要改已绑代码或配置；合并位失败；或出现本派发没写到的情况。停下报告，不改检查让它通过。[N01]
   40  - 不懂的地方停下问，不猜。[N01]
   41  
   42  ```access
   43  READ   | pc  | T5\cl999_heldout_protected_build_prep
   44  WRITE  | pc  | T5\cl999_heldout_protected_build_prep\exec_glue
   45  WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
   46  READ   | 241 | /home/thsxw/cl999_ho7b_decision
   47  READ   | 241 | /home/thsxw/cl131/policy_real_cl231/runs/own/final
   48  WRITE  | 241 | /home/thsxw/cl999_ho7b_decision/private_ho7b_a1
   49  WRITE  | 241 | /home/thsxw/cl999_ho7b_decision/private_ho7b_a2
   50  ```
   51  
   52  SUPERSEDED-OK apply_heldout_r2.py 正式运行用的是 r3，r2 只作差异基准
   53  
   54  ```claims
   55  C01 | exec | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 93d83f37ad4eb96c58b7aec0b5d19d07d4bb752409f227bf207153aba1f76824
   56  C02 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\REPORT_CL999A_SUPP04.md | 8e24c86dde8e2f4eeaeb92fbbedd2dd9363ff13f0e44b71dd7aa9380ceca204f
   57  C03 | output | T5\cl999_heldout_protected_build_prep\WALK_CL999_APPLY_FORMAL_20261208.md | regex ^# WALK | exactly 1
   58  C04 | output | T5\cl999_heldout_protected_build_prep\EVIDENCE_CL999_APPLY_FORMAL_20261208.md | regex ^# EVIDENCE | exactly 1
   59  C05 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\load_heldout.py | 04643ffdaae1e3637211c5c50b425969020e9542f7ab95dc3ca5f45a663a5300
   60  C06 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\REPORT_CL999A_SUPP04.md | regex 34 个绑定文件逐个对上 r3 内嵌的摘要表 | exactly 1
   61  C07 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\config\config_ho7b_real.json | 8f09ae6d8e7f386e3eb74b7938bbb006e60d2f6b9bde5800674a49bcfa7c83e6
   62  C08 | line | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | 93 | contains "失败时停下报告，不接标签，不展示明细"
   63  N01 | nocode | binding, steps, attempt rule, report contents and stop conditions of the formal apply run
   64  ```

===== FILE cl999_heldout_protected_build_prep/exec_glue/apply_heldout_r3.py (whole file; sha256 93d83f37ad4eb96c58b7aec0b5d19d07d4bb752409f227bf207153aba1f76824) =====

    1  """CL999A held-out label-free apply driver, version r3: chains the bound modules, by digest, up to the sealed package.
    2  
    3  Supersedes apply_heldout_r2.py 61dab67d... (kept unchanged as delivered). Changes per supplement 03 (8b1afd4d...) P1
    4  and supplement 04 (e8e7bce0...): in real mode a public receipt must be one of the three published blind-final-fit
    5  receipts (file digest equal to the value embedded below, from the 7b approval draft line 26) and its h5_sha256 must
    6  equal the dev H5 digest bound in cl449 realbind.py; stand-in modes keep the r2 rule (h5_sha256 empty). The driver
    7  file name changes to apply_heldout_r3.py. Nothing else differs from r2.
    8  
    9  r2 superseded apply_heldout.py ea55d505... (kept unchanged as delivered). r2 changes per supplement 01 (66e8f4ee...):
   10  the held-out loader load_heldout.py (ruling 1) is bound by digest; code is verified first and the configuration
   11  stage checks every declared file by digest (handoffs hashed, not parsed), the signed approval record and its draft
   12  in real mode, and the loader spec, before any input is parsed (ruling 2); inside the system loop the loader runs
   13  before the handoff is opened; protected-receipt fields are read by the names the run configuration gives (ruling 3).
   14  
   15  Derived from the CL965 rehearsal entry apply_dev_retry.py (c66dd89c...). Bound modules are never edited. Every
   16  module this driver imports is first byte-checked against the digest tables below; imports come only from CODE,
   17  the directory that holds this file (python must run with -I, so no PYTHONPATH, user site or working directory).
   18  
   19  usage: python -I -B CODE/apply_heldout_r3.py CONFIG CONFIG_SHA256 PRIVATE_DIR
   20  exit: 0 joint pre-label bit passed, 2 bit failed, 3 refused or failed (traceback only in PRIVATE_DIR).
   21  Nothing is printed. PRIVATE_DIR/PUBLIC.json is the only file meant to be read before the label join.
   22  The driver ends at the seal; it contains no label-join path.
   23  """
   24  
   25  import hashlib
   26  import json
   27  import os
   28  import sys
   29  import traceback
   30  from pathlib import Path
   31  
   32  CODE = Path(__file__).resolve().parent
   33  SYSTEMS = (20261006, 20261007, 20261008)
   34  
   35  # ---- digest tables -------------------------------------------------------------------------------------------
   36  # Stage 1 list SHA256SUMS_CL965.txt d1cb1eb5...: the files this driver imports from it.
   37  STAGE1 = {
   38      'actions.py': '32d8f4496c56ef0728e26a8839943ac29ef324251d21a8d4a49e88f7fcd9fbd4',
   39      'handoff.py': '0f01d7a8cab65443ca26f3a21c983cc41cce66003dfb0555d9dfbafe802e6978',
   40      'prejoin.py': '48fb4c1fbadd5172b0792796f4836a63ce814f29bbf1de6821ace1dafdfa68d4',
   41      'first_round_refs.py': 'a70bbb59888034f92080c986fdea61a15240790fdce65c0dfd51397224c8155b',
   42      'read_isolation_retry.py': '3a4cc47728de39d0a45169882d4fb46a4632d3028baf03f7c0e7aa806b2a1c2e',
   43  }
   44  # Stage 2 list SOURCE_BINDINGS_CL965_STAGE2.txt f87f5b0c...: key serializer and coverage comparator.
   45  STAGE2 = {
   46      'anchor_keys_v1.py': '4f8ba77c4cf30c066eadf61521e67a4c8163e0f5a51079e4363d0a6efac9b42e',
   47      'coverage_v1.py': '926efa8a247f4395c522d3b5ae8d1f7aa9c345eabbf9cee62812a6078143f156',
   48  }
   49  # CL949 displacement-share modules loaded before the seal (M1 and M2/M3).
   50  CL949_LOADED = {
   51      'displacement.py': '7dfaef9a6d42be31e958b0841d7e1cfe6d65cf1a658a63c186ead768827825e6',
   52      'prelabel.py': '0bfe9ee2b4f6718274c8e59025fc780ffbac74933442b7b42d8838be8b6cbdb1',
   53  }
   54  # CL949 post-join modules (M4, M5): bound into the seal for the later join, never staged or imported here.
   55  CL949_POST_JOIN = {
   56      'bands.py': '9d394c0ecb2e3f8a61afffb49feb2313f8185a6a411e9636aeb17eb79db8a80e',
   57      'postlabel.py': '1fadad15f1484a50f25398e8a6526c50421d8c8a0f6b29f04455ed8b0ff2eb66',
   58  }
   59  # CL449 v5 code manifest 8bc12a07..., in cl449/codefiles.py CODE_FILES order (the receipts carry this digest).
   60  V5_MANIFEST_SHA256 = '8bc12a071cfb9083279758c8e36c1e683a6b35cdc5700e327380e37dc65ec1b2'
   61  V5_CODE_FILES = (
   62      ('cl449/__init__.py', 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'),
   63      ('cl449/codefiles.py', 'b7900950e8967e7904c798902d6b6525c27b254246f365f4ebf6ca2b91a6b9d3'),
   64      ('cl449/receipt.py', '1f476d97ff168bb1d562ad7039e8742bb00a57635651b523fa0c0ddcc0ce8227'),
   65      ('cl449/wire.py', '47d06b0cf9be920c2e37168ef42539b61991e7ff84fbfc64577cfb66cb647913'),
   66      ('cl449/supervisor.py', 'a5378a53e65a32209589e6c06780ee39b1816bc81e1f167cf59dd3ebd8caf8d8'),
   67      ('cl449/worker.py', '303d534dd38a5407ccb8ccbfbb82c4d471b78e76dbb42bdb6644acd356205522'),
   68      ('cl449/realbind.py', 'f1a19dae52fc1de39ba1ae9d789bf1ed446cb6590cfb5148fbc5938c8812b9d9'),
   69      ('cl449/inputs.py', '14c2502820994812c5d12ec948f116c9485344597e5fb7b897f1cbc7667aa3e0'),
   70      ('cl449/truth.py', '9f299c6b90c64e32a30b214ba3d9dee363ed6eb6008a8d897680264632b0cee0'),
   71      ('cl449/fitcore.py', '90ab50ec12b19031ed4af292ce143d402e60db510e2284eff1f665b6188296e5'),
   72      ('cl449/pdiff.py', 'c8d0c8dfd1ee81fe88d6b98fea5cccc1ed324df51e2091f3abce7020a74a2957'),
   73      ('cl449/seal.py', '2b02da8eff7de840ddccb2b6849f2a6caa3b8c50cee60c5dd3cf11ceb7fcc18f'),
   74      ('frozen/cl259/cl240_core.py', '00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40'),
   75      ('frozen/cl259/cl243_core.py', '5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8'),
   76      ('frozen/cl259/cl244_core.py', '97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c'),
   77      ('frozen/cl259/cl245_core.py', 'd41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb'),
   78      ('frozen/cl259/cl247_core.py', '4234d407a9d2a1a5632e5a5c21efb92f440e7ce5d563216a3a700adf1b65a4db'),
   79      ('frozen/cl259/cl248_core.py', '2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de'),
   80      ('frozen/cl259/cl253_core.py', 'e04ffb3f232609ebbd24c65346b313816028de9789edaed4accb54ccb8e0b9b2'),
   81      ('frozen/cl259/cl259_core.py', '1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68'),
   82      ('frozen/cl162v12/cl162/__init__.py', 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'),
   83      ('frozen/cl162v12/cl162/core.py', '933547dfeb81e5cd035ca8416772cae0f255fd37bece3e6b106a4d9cad1b6a60'),
   84      ('frozen/cl162v12/cl162/features_v1.py', 'aed1535f657420decc03812d684b1d27409ce2040e59cfd8898ef72e62d91bb5'),
   85      ('frozen/cl131/cl131/__init__.py', '989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126'),
   86      ('frozen/cl131/cl131/cache_build.py', 'b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3'),
   87      ('frozen/cl131/cl131/common.py', '26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa'),
   88      ('frozen/cl131/cl131/invariants.py', 'd63d43a6b1d8c9a5b403f10f91bb9ec58232e1a5153344c99b183781fe17bfc0'),
   89      ('frozen/cl131/cl131/ledger.py', '45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5'),
   90      ('frozen/cl131/cl131/lw_report.py', 'a81005df7cda325b086a5d1e4f55f3af9dafb45e256836e72ff24fa0875b71b4'),
   91      ('frozen/cl131/cl131/model_adapter.py', '24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb'),
   92      ('frozen/cl131/cl131/native_rows.py', 'a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa'),
   93      ('frozen/cl131/cl131/predictor_quality.py', 'e49f026fc27575b713547537ebb0c34b03a3a4e4fd23c5e737001e0593f5db4e'),
   94      ('frozen/cl131/cl131/scoring.py', '3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231'),
   95      ('frozen/cl131/cl131/semantics.py', 'ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289'),
   96      ('frozen/cl131/cl131/speed.py', '795735dd5bda8f6d059e07f48a8283463848dbbc546ecd3c012ee7b701fc1dd2'),
   97      ('frozen/scorer/ego_scorer.py', '2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5'),
   98      ('frozen/scorer/reference_predictors.py', 'c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb'),
   99      ('launch/blindfit_launch.sh', 'e0107b32b508696d4bbf84fa35b68c45d9548a0900c0a6ca5288a3f9ffda7ed1'),
  100  )
  101  # Staged path under CODE -> path in the v5 manifest. The whole cl131 package is staged because
  102  # cl131.common.tools_sha256() hashes every .py file in its own directory.
  103  V5_STAGED = {
  104      'cl449/__init__.py': 'cl449/__init__.py',
  105      'cl449/inputs.py': 'cl449/inputs.py',
  106      **{f'{name}.py': f'frozen/cl259/{name}.py' for name in
  107         ('cl240_core', 'cl243_core', 'cl244_core', 'cl247_core', 'cl248_core', 'cl253_core', 'cl259_core')},
  108      **{f'cl162/{name}': f'frozen/cl162v12/cl162/{name}' for name in ('__init__.py', 'core.py', 'features_v1.py')},
  109      **{f'cl131/{name}': f'frozen/cl131/cl131/{name}' for name in
  110         ('__init__.py', 'cache_build.py', 'common.py', 'invariants.py', 'ledger.py', 'lw_report.py', 'model_adapter.py',
  111          'native_rows.py', 'predictor_quality.py', 'scoring.py', 'semantics.py', 'speed.py')},
  112  }
  113  # CL999A supplement 01 ruling 1: the held-out label-free loader (new module, written before the protected build).
  114  CL999A_LOADER = {'load_heldout.py': '04643ffdaae1e3637211c5c50b425969020e9542f7ab95dc3ca5f45a663a5300'}
  115  DRIVER_NAME = 'apply_heldout_r3.py'
  116  # Supplement 03 P1: the real run accepts only the three published blind-final-fit receipts (file digests from the 7b
  117  # approval draft line 26), each with h5_sha256 equal to cl449 realbind.py H5_SHA256 (the dev H5 the fit read).
  118  REAL_RECEIPT_SHA256 = {20261006: 'bb1cb5848b46e9f89709bf0f65660cc7aa9828e29078df474365529f24070317',
  119                         20261007: '2a6ee6a9c6e779061cbad558018e999fff86fbf41453af4a2672f54bb94aa2e7',
  120                         20261008: '1689d8343efd9e0e1e2a4f4c34dbcd64dc63d02001773a4d81c63d280ea0d8d4'}
  121  REAL_RECEIPT_H5_SHA256 = 'ab698b23ecddc4420488e6f5a345eb6dde27cabe2aa3814a0feb6765df0134fa'
  122  # Ruling 2 / spec 6.2 item 2: the real run is the explicitly authorized 7b entry (signed record and the signed draft).
  123  APPROVAL_SHA256 = {'draft': '816d8a181895559d414bc02c273c9560529da8ec8d71855f975a89e69a49e11f',
  124                     'signed': '14ecc30ad46600b984a77e89b26554b3bd3d8b1878e371c6709e08e9adb04e8a'}
  125  OPEN_SPLITS = ('dev', 'train', 'synthetic')
  126  # Ruling 3: roles the driver reads from the protected receipt; the field name of each role comes from the run config.
  127  PROTECTED_RECEIPT_ROLES = ('safe_keys_sha256', 'coverage', 'source')
  128  BINDING_LISTS = {
  129      'SHA256SUMS_CL965.txt': 'd1cb1eb56c3b145de077234e0cdbe4307e193dca9f8cc7a2291a7be6259dc46f',
  130      'SOURCE_BINDINGS_CL965_STAGE2.txt': 'f87f5b0c2014f1d9daa9cc9d049f57414e13642ad4eec2561170f18171efd721',
  131      'cl449_v5_code_manifest': V5_MANIFEST_SHA256,
  132  }
  133  # Module names whose presence in sys.modules would mean a label-side path was loaded.
  134  FORBIDDEN_MODULES = ('bands', 'postlabel', 'postlabel_analysis', 'day_bands', 'stat_inference', 'h5py',
  135                       'cl162.labels', 'cl162.label_variants', 'cl449.truth', 'cl449.worker', 'cl449.supervisor',
  136                       'cl131.scoring', 'apply_synthetic')
  137  # Path fragments a declared input may never contain.
  138  FORBIDDEN_INPUT_TOKENS = ('.h5', 'truth', 'unlock', 'label', 'sealed', 'confirmation', 'judgement', 'scenario',
  139                            'real_fit', 'cl149_seed2_usability_gate', '真值', '封存')
  140  CONFIG_SCHEMA = 'cl999a-apply-config-v2'
  141  MODES = {('dev_rehearsal', 'standin'), ('dev_heldout_loader', 'standin'), ('heldout', 'real')}
  142  LOADER_MODES = ('dev_heldout_loader', 'heldout')
  143  PUBLIC_FIELDS = ('exit_status', 'merged_bit', 'decision_coverage')
  144  
  145  
  146  class Refused(Exception):
  147      """A binding, digest, schema or boundary refusal before or during the run."""
  148  
  149  
  150  def sha_bytes(data):
  151      return hashlib.sha256(data).hexdigest()
  152  
  153  
  154  def sha_file(path):
  155      with open(path, 'rb') as handle:
  156          return sha_bytes(handle.read())
  157  
  158  
  159  # ---- code identity ---------------------------------------------------------------------------------------------
  160  def v5_manifest_digest():
  161      lines = ''.join(f'{sha}  {rel}\n' for rel, sha in V5_CODE_FILES)
  162      return sha_bytes(lines.encode('ascii'))
  163  
  164  
  165  def expected_code():
  166      if v5_manifest_digest() != V5_MANIFEST_SHA256:
  167          raise Refused('embedded v5 table does not reproduce the bound code manifest')
  168      v5 = dict(V5_CODE_FILES)
  169      table = {**STAGE1, **STAGE2, **CL949_LOADED, **CL999A_LOADER,
  170               **{staged: v5[rel] for staged, rel in V5_STAGED.items()}}
  171      if len(table) != len(STAGE1) + len(STAGE2) + len(CL949_LOADED) + len(CL999A_LOADER) + len(V5_STAGED):
  172          raise Refused('duplicate staged module name')
  173      return table
  174  
  175  
  176  def verify_code(root):
  177      """Byte-check every staged module; refuse any other file or directory under the code root."""
  178      table = expected_code()
  179      allowed_dirs = {'', 'cl449', 'cl131', 'cl162'}
  180      seen = set()
  181      for directory, dirs, files in os.walk(root):
  182          rel_dir = os.path.relpath(directory, root).replace(os.sep, '/')
  183          rel_dir = '' if rel_dir == '.' else rel_dir
  184          if rel_dir not in allowed_dirs:
  185              raise Refused(f'unexpected directory in code root: {rel_dir}')
  186          for name in files:
  187              rel = f'{rel_dir}/{name}' if rel_dir else name
  188              if rel == DRIVER_NAME:
  189                  continue
  190              if rel not in table:
  191                  raise Refused(f'unexpected file in code root: {rel}')
  192              seen.add(rel)
  193      missing = sorted(set(table) - seen)
  194      if missing:
  195          raise Refused(f'missing staged modules: {missing}')
  196      observed = {}
  197      for rel, want in sorted(table.items()):
  198          got = sha_file(Path(root) / rel)
  199          if got != want:
  200              raise Refused(f'{rel}: observed {got}, bound {want}')
  201          observed[rel] = got
  202      observed[DRIVER_NAME] = sha_file(Path(root) / DRIVER_NAME)
  203      return observed
  204  
  205  
  206  REQUIRED_FROM_CODE = ('actions', 'handoff', 'prejoin', 'first_round_refs', 'read_isolation_retry', 'displacement',
  207                        'prelabel', 'anchor_keys_v1', 'coverage_v1', 'cl240_core', 'cl244_core', 'cl259_core',
  208                        'cl131', 'cl131.cache_build', 'cl131.common', 'cl131.ledger', 'cl131.semantics', 'cl162',
  209                        'cl162.core', 'cl162.features_v1', 'cl449', 'cl449.inputs', 'load_heldout')
  210  
  211  
  212  def fix_import_path():
  213      """Imports resolve from CODE first, then only the interpreter's own library directories."""
  214      if not sys.flags.isolated or not sys.flags.dont_write_bytecode:
  215          raise Refused('the driver must run under python -I -B')
  216      prefixes = tuple(str(Path(p).resolve()) for p in {sys.prefix, sys.base_prefix, sys.exec_prefix})
  217      kept, dropped = [], []
  218      for entry in sys.path:
  219          resolved = str(Path(entry).resolve()) if entry else ''
  220          (kept if resolved and resolved.startswith(prefixes) else dropped).append(entry)
  221      sys.path[:] = [str(CODE), *kept]
  222      return dropped
  223  
  224  
  225  def check_loaded_modules(required=()):
  226      names = {}
  227      for name, module in list(sys.modules.items()):
  228          if name in FORBIDDEN_MODULES:
  229              raise Refused(f'label-side module loaded: {name}')
  230          path = getattr(module, '__file__', None)
  231          if path and str(Path(path).resolve()).startswith(str(CODE) + os.sep):
  232              names[name] = str(Path(path).resolve().relative_to(CODE))
  233      missing = [name for name in required if name not in names]
  234      if missing:
  235          raise Refused(f'bound modules not loaded from the code root: {missing}')
  236      return dict(sorted(names.items()))
  237  
  238  
  239  # ---- configuration and inputs ------------------------------------------------------------------------------------
  240  def entry_path(entry):
  241      if not isinstance(entry, dict) or set(entry) - {'path', 'sha256', 'select'} or not entry.get('path'):
  242          raise Refused('malformed input entry')
  243      if not isinstance(entry.get('sha256'), str) or len(entry['sha256']) != 64:
  244          raise Refused('input entry without a full digest')
  245      return Path(entry['path'])
  246  
  247  
  248  def forbidden_path(path):
  249      text = str(path).lower()
  250      return any(token in text for token in FORBIDDEN_INPUT_TOKENS)
  251  
  252  
  253  def declared_entries(config):
  254      """Every file the run reads by entry, named; real mode adds the approval record and its signed draft."""
  255      mode = config['input_mode']
  256      named = [(name, config[name]) for name in ('references', 'safe_keys', 'protected_receipt', 'exposure')]
  257      if mode in LOADER_MODES:
  258          named.append(('window_attributes', config['window_attributes']))
  259      if mode == 'heldout':
  260          named += [(f'approval_{k}', config['approval'][k]) for k in ('draft', 'signed')]
  261      for sid in sorted(config['systems']):
  262          named += [(f'{sid}.{n}', config['systems'][sid][n]) for n in ('binding', 'handoff', 'receipt')]
  263      return named
  264  
  265  
  266  def load_config(path, expected_sha, LH):
  267      """Configuration stage (ruling 2): everything below runs before any input is parsed; handoffs are only hashed."""
  268      raw = Path(path).read_bytes()
  269      if sha_bytes(raw) != expected_sha:
  270          raise Refused('configuration digest differs from the run dispatch')
  271      config = json.loads(raw)
  272      if config.get('schema') != CONFIG_SCHEMA or (config.get('input_mode'), config.get('handoff_mode')) not in MODES:
  273          raise Refused('configuration schema or mode pair')
  274      if sorted(config['systems']) != [str(s) for s in SYSTEMS]:
  275          raise Refused('configuration systems')
  276      mode = config['input_mode']
  277      try:
  278          named = declared_entries(config)
  279      except (KeyError, TypeError) as exc:
  280          raise Refused(f'configuration lacks a declared input: {exc}') from None
  281      declared = [entry_path(entry) for _, entry in named]
  282      roots = [Path(p) for p in config['read_roots']] + [Path(config['reference_assets_dir'])]
  283      for item in [*declared, *roots]:
  284          if not item.is_absolute() or forbidden_path(item):
  285              raise Refused(f'declared input path not allowed: {item}')
  286      probe = Path(config['denied_probe'])
  287      if not probe.is_absolute() or inside(probe, [*declared, *roots]):
  288          raise Refused('the denied probe must be an absolute path outside every declared input')
  289      # the explicitly authorized 7b entry (real mode only): approval digests and the split it authorizes
  290      if mode == 'heldout':
  291          for key, want in APPROVAL_SHA256.items():
  292              if config['approval'][key]['sha256'] != want:
  293                  raise Refused(f'approval {key} digest is not the signed {want[:8]}')
  294          split = config.get('authorized_split')
  295          if not isinstance(split, str) or not split or split in OPEN_SPLITS:
  296              raise Refused('real mode needs an authorized held-out split name')
  297          allowed_splits = (split,)
  298      elif 'approval' in config or 'authorized_split' in config:
  299          raise Refused('approval entries belong to the real mode only')
  300      else:
  301          allowed_splits = ('dev',)
  302      # the loader spec of every system (pure check, no I/O), its paths inside the read roots
  303      if mode in LOADER_MODES:
  304          for sid in sorted(config['systems']):
  305              spec = config['systems'][sid].get('heldout_inputs')
  306              try:
  307                  LH.check_spec(spec)
  308              except LH.HeldoutRefused as exc:
  309                  raise Refused(f'{sid}: {exc}') from None
  310              if spec['window_attributes_sha256'] != config['window_attributes']['sha256'] or spec['split'] not in allowed_splits:
  311                  raise Refused(f'{sid}: loader spec attributes digest or split')
  312              for key in ('cache_dir', 'ledger_dir'):
  313                  if forbidden_path(spec[key]) or not inside(spec[key], roots):
  314                      raise Refused(f'{sid}: loader spec {key} outside the declared read roots')
  315      elif any('heldout_inputs' in config['systems'][sid] for sid in config['systems']):
  316          raise Refused('loader specs belong to the loader modes only')
  317      # every declared file by digest (read and hashed; nothing parsed except the public and protected receipts)
  318      for name, entry in named:
  319          item = entry_path(entry)
  320          if not item.is_file() or sha_file(item) != entry['sha256']:
  321              raise Refused(f'{name}: missing or digest differs from the configuration')
  322      for sid in sorted(config['systems']):
  323          entry = config['systems'][sid]
  324          receipt = load_receipt(entry['receipt'], int(sid), config['handoff_mode'] == 'real')
  325          if entry['handoff']['sha256'] != receipt['handoff_sha256'] or entry['binding']['sha256'] != receipt['binding_sha256']:
  326              raise Refused(f'{sid}: handoff or binding digest differs from its public receipt')
  327      fields = config.get('protected_receipt_fields')
  328      if not isinstance(fields, dict) or sorted(fields) != sorted(PROTECTED_RECEIPT_ROLES) or \
  329              not all(isinstance(v, str) and v for v in fields.values()):
  330          raise Refused('protected receipt field names must be given for every role')
  331      protected = json.loads(read_entry(config['protected_receipt']))
  332      missing = [role for role in PROTECTED_RECEIPT_ROLES if fields[role] not in protected]
  333      if missing:
  334          raise Refused(f'protected receipt lacks the fields for {missing}')
  335      if protected[fields['safe_keys_sha256']] != config['safe_keys']['sha256']:
  336          raise Refused('protected receipt does not bind the configured safe keys')
  337      return config, declared, roots, allowed_splits
  338  
  339  
  340  def read_entry(entry):
  341      data = entry_path(entry).read_bytes()
  342      if sha_bytes(data) != entry['sha256']:
  343          raise Refused(f'{entry["path"]}: digest differs from the configuration')
  344      return data
  345  
  346  
  347  def inside(path, roots):
  348      resolved = Path(path).resolve()
  349      return any(resolved == Path(r).resolve() or Path(r).resolve() in resolved.parents for r in roots)
  350  
  351  
  352  def load_receipt(entry, system, real):
  353      """Public receipt. Real mode: the published file by digest, h5 equal to the bound dev H5; stand-in: h5 empty."""
  354      if real and entry['sha256'] != REAL_RECEIPT_SHA256[system]:
  355          raise Refused(f'{system}: real-mode receipt is not the published receipt {REAL_RECEIPT_SHA256[system][:8]}')
  356      receipt = json.loads(read_entry(entry))
  357      if entry.get('select') is not None:
  358          receipt = receipt[entry['select']]
  359      h5_ok = receipt.get('h5_sha256') == REAL_RECEIPT_H5_SHA256 if real else receipt.get('h5_sha256') is None
  360      if (receipt.get('status') != 'SUCCESS' or receipt.get('exit_status') != 0 or not h5_ok
  361              or receipt.get('system') != system or receipt.get('code_manifest_sha256') != V5_MANIFEST_SHA256):
  362          raise Refused(f'{system}: public receipt status, h5, system or code manifest')
  363      return receipt
  364  
  365  
  366  def load_handoff(entry, receipt, system, mode, load):
  367      """Real handoffs only through the configured path plus the receipt's handoff digest."""
  368      data = read_entry(entry)
  369      if entry['sha256'] != receipt['handoff_sha256']:
  370          raise Refused(f'{system}: handoff digest differs from its receipt')
  371      arrays, identity, _ = load(data, receipt['handoff_sha256'])
  372      if identity['system'] != system or identity['mode'] != mode:
  373          raise Refused(f'{system}: handoff identity system or mode')
  374      if identity['code_manifest_sha256'] != receipt['code_manifest_sha256'] or identity['binding_sha256'] != receipt['binding_sha256']:
  375          raise Refused(f'{system}: handoff identity differs from its receipt')
  376      return arrays, identity
  377  
  378  
  379  def eligibility_from_safe_keys(config, batch_keys, window_id, anchor_key, coverage):
  380      """Protected-build safe keys at decision ingress: canonical keys, both-direction coverage, same order."""
  381      raw = read_entry(config['safe_keys'])
  382      receipt_raw = read_entry(config['protected_receipt'])
  383      receipt = json.loads(receipt_raw)
  384      fields = config['protected_receipt_fields']
  385      if any(fields[role] not in receipt for role in PROTECTED_RECEIPT_ROLES):
  386          raise Refused('protected receipt lacks a configured field')
  387      if receipt[fields['safe_keys_sha256']] != sha_bytes(raw):
  388          raise Refused('protected receipt does not bind these safe keys')
  389      rows = json.loads(raw)
  390      if not isinstance(rows, list) or any(set(row) != {'key', 'qualified'} or type(row['qualified']) is not bool
  391                                           for row in rows):
  392          raise Refused('safe keys must carry only key and qualified')
  393      keys = [row['key'] for row in rows]
  394      if keys != sorted(keys, key=lambda k: k.encode('utf-8')) or len(set(keys)) != len(keys):
  395          raise Refused('safe keys order or duplicates')
  396      qualified = []
  397      for row in rows:
  398          recording, timestamp, track = json.loads(row['key'])
  399          if anchor_key(recording, timestamp, track) != row['key']:
  400              raise Refused('safe key is not in canonical serialization')
  401          if row['qualified']:
  402              qualified.append(window_id(recording, timestamp, track))
  403      counts = coverage.compare(qualified, batch_keys)
  404      if not coverage.complete(counts) or sorted(qualified, key=lambda k: k.encode('utf-8')) != list(batch_keys):
  405          raise Refused('qualified safe keys and the label-free window set differ')
  406      return {'source': receipt[fields['source']], 'keys': tuple(batch_keys), 'coverage_digest': sha_bytes(receipt_raw),
  407              'safe_keys_sha256': sha_bytes(raw), 'decision_coverage': counts,
  408              'protected_coverage': receipt[fields['coverage']]}, counts
  409  
  410  
  411  # ---- dev rehearsal loader (the CL965 adapter, unchanged in substance) ------------------------------------------------
  412  def windows(features_dir, dev, batch_type):
  413      import csv
  414      import re
  415  
  416      with (Path(features_dir) / 'eval_windows.csv').open(encoding='utf-8', newline='') as stream:
  417          rows = list(csv.DictReader(stream))
  418      recs = tuple(row['recording_id'] for row in rows)
  419      days = tuple(row['vehicle_day'] for row in rows)
  420      cities = tuple(row['city_stratum'] for row in rows)
  421      vehicles, dates = [], []
  422      for recording in recs:
  423          match = re.fullmatch(r'(\d{4}\.\d{2}\.\d{2})\.\d{2}\.\d{2}\.\d{2}_(veh-[A-Za-z0-9-]+)', recording)
  424          if match is None:
  425              raise ValueError('invalid recording date and vehicle identity')
  426          date, vehicle = match.groups()
  427          dates.append(date.replace('.', '-'))
  428          vehicles.append(vehicle)
  429      return batch_type(tuple(dev.window_id), recs, days, cities, tuple(vehicles), tuple(dates), dev.v0, dev.L)
  430  
  431  
  432  def reference_features(dev, inputs, tools):
  433      import numpy as np
  434  
  435      for name, shape in (('x_o', (dev.n_o, 43)), ('x_oi', (dev.n_oi, 111))):
  436          filename = name + '.npy'
  437          path = Path(inputs['features_dir']) / filename
  438          tools.check_file(path, dev.manifest[filename]['sha256'])
  439          features = np.load(path, mmap_mode='r', allow_pickle=False)
  440          if features.shape != shape or not np.isfinite(features).all():
  441              raise ValueError('invalid bound action-feature table')
  442          setattr(dev, name, features)
  443  
  444  
  445  def load_dev_system(system, binding_raw, receipt, roots, mods):
  446      """The bound CL449 dev loader. It needs the dev folds file, so it cannot load held-out days (spec 6.2)."""
  447      if sha_bytes(binding_raw) != receipt['binding_sha256']:
  448          raise Refused(f'{system}: binding differs from its receipt')
  449      binding = json.loads(binding_raw)
  450      inputs = binding['inputs']
  451      if binding.get('system') != system or inputs.get('split') != 'dev':
  452          raise Refused(f'{system}: dev rehearsal binding system or split')
  453      for key in ('features_dir', 'cache_dir', 'ledger_dir', 'folds_csv'):
  454          if not inside(inputs[key], roots):
  455              raise Refused(f'{system}: binding input {key} outside the declared read roots')
  456      model = mods.tools.LabelFree(mods.pc, mods.features_v1, mods.ledger, mods.cache_build, mods.common, binding, system)
  457      batch = windows(inputs['features_dir'], model.dev, mods.Batch)
  458      reference_features(model.dev, inputs, mods.tools)
  459      rows = mods.ledger._ledger_rows(inputs['ledger_dir'])
  460  
  461      def ledger(i):
  462          shard, _ = mods.ledger.load_shard(inputs['ledger_dir'], rows[batch.keys[i]])
  463          return shard['a_type'], shard['traj'][:, :, :30, :2], shard['probs']
  464  
  465      identification = {key: {'sha256': rows[key]['sha256'], 'n_actions': rows[key]['n_actions'],
  466                              'cache_npz_sha256': rows[key]['cache_npz_sha256']} for key in batch.keys}
  467      return batch, model, ledger, identification
  468  
  469  
  470  def batch_from_rows(rows, dev, batch_type):
  471      """The same batch as windows(), from the loader's per-window rows (grouping from the cache, city from the rows)."""
  472      import re
  473  
  474      recs = tuple(row['recording_id'] for row in rows)
  475      days = tuple(row['vehicle_day'] for row in rows)
  476      cities = tuple(row['city'] for row in rows)
  477      vehicles, dates = [], []
  478      for recording in recs:
  479          match = re.fullmatch(r'(\d{4}\.\d{2}\.\d{2})\.\d{2}\.\d{2}\.\d{2}_(veh-[A-Za-z0-9-]+)', recording)
  480          if match is None:
  481              raise ValueError('invalid recording date and vehicle identity')
  482          date, vehicle = match.groups()
  483          dates.append(date.replace('.', '-'))
  484          vehicles.append(vehicle)
  485      if tuple(row['window_id'] for row in rows) != tuple(dev.window_id):
  486          raise Refused('loader rows and window order differ')
  487      return batch_type(tuple(dev.window_id), recs, days, cities, tuple(vehicles), tuple(dates), dev.v0, dev.L)
  488  
  489  
  490  def load_heldout_system(system, binding_raw, receipt, roots, mods, config, allowed_splits):
  491      """Ruling 1: the held-out loader on the configured spec; the fit binding only supplies the checkpoint identity."""
  492      if sha_bytes(binding_raw) != receipt['binding_sha256']:
  493          raise Refused(f'{system}: binding differs from its receipt')
  494      binding = json.loads(binding_raw)
  495      if binding.get('system') != system:
  496          raise Refused(f'{system}: binding system')
  497      spec = config['systems'][str(system)]['heldout_inputs']
  498      if spec['checkpoint_sha256'] != binding['inputs']['checkpoint_sha256']:
  499          raise Refused(f'{system}: loader spec checkpoint differs from the fit binding')
  500      attributes_raw = read_entry(config['window_attributes'])
  501      try:
  502          model = mods.LH.HeldoutInputs(mods.pc, mods.features_v1, mods.ledger, mods.cache_build, mods.semantics, mods.C,
  503                                        mods.Q, mods.common, spec, attributes_raw, allowed_splits)
  504      except mods.LH.HeldoutRefused as exc:
  505          raise Refused(f'{system}: {exc}') from None
  506      batch = batch_from_rows(model.rows, model.dev, mods.Batch)
  507      rows = model.lrows
  508  
  509      def ledger(i):
  510          shard, _ = mods.ledger.load_shard(spec['ledger_dir'], rows[batch.keys[i]])
  511          return shard['a_type'], shard['traj'][:, :, :30, :2], shard['probs']
  512  
  513      identification = {key: {'sha256': rows[key]['sha256'], 'n_actions': rows[key]['n_actions'],
  514                              'cache_npz_sha256': rows[key]['cache_npz_sha256']} for key in batch.keys}
  515      return batch, model, ledger, identification
  516  
  517  
  518  # ---- policy checks carried over from the rehearsal entry ----------------------------------------------------------
  519  def parameter_digests(arrays):
  520      return {name: sha_bytes(value.tobytes()) for name, value in arrays.items()}
  521  
  522  
  523  def verify_policy_gates(arrays, actions, np):
  524      for action, tau in (('N6', 'n6.tau'), ('M2', 'm2.ref_n6_tau'), ('S', 's.tau')):
  525          row = actions[action]
  526          want = np.isfinite(row['score']) & (row['score'] > arrays[tau][0])
  527          if not np.array_equal(row['acted'], want):
  528              raise Refused(f'{action} gate differs from the bound handoff')
  529      if not np.array_equal(actions['M1']['acted'], actions['N6']['acted']):
  530          raise Refused('M1 gate differs from the inherited N6 gate')
  531  
  532  
  533  def seal_manifest(private_root):
  534      """Per-system and shared digests of every sealed file (spec section 8 plus the v1.1 list)."""
  535      def digest_of(rel):
  536          return sha_file(private_root / rel)
  537  
  538      manifest = {'shared': {rel: digest_of(rel) for rel in ('common.npz', 'displacement/sha256.json', 'package.json',
  539                                                             'driver_evidence.json')},
  540                  'systems': {str(s): {'system_npz': digest_of(f'system_{s}.npz'),
  541                                       'displacement_json': digest_of(f'displacement/{s}.json')} for s in SYSTEMS}}
  542      with (private_root / 'seal_manifest.json').open('x', encoding='utf-8') as handle:
  543          json.dump(manifest, handle, sort_keys=True, separators=(',', ':'))
  544      return sha_file(private_root / 'seal_manifest.json')
  545  
  546  
  547  def write_public(private_root, exit_status, merged_bit, counts):
  548      body = {'exit_status': exit_status, 'merged_bit': merged_bit, 'decision_coverage': counts}
  549      if tuple(sorted(body)) != tuple(sorted(PUBLIC_FIELDS)):
  550          raise Refused('public summary fields')
  551      with (private_root / 'PUBLIC.json').open('x', encoding='utf-8') as handle:
  552          json.dump(body, handle, sort_keys=True, separators=(',', ':'))
  553  
  554  
  555  # ---- the run ------------------------------------------------------------------------------------------------------
  556  class Modules:
  557      pass
  558  
  559  
  560  def run(config_path, config_sha, private_root):
  561      fds = {name: os.readlink(f'/proc/self/fd/{name}') for name in ('0', '1', '2') if os.path.exists(f'/proc/self/fd/{name}')}
  562      if any(target != '/dev/null' for target in fds.values()):
  563          raise Refused('the driver requires private standard streams')
  564      code_digests = verify_code(CODE)
  565      dropped_paths = fix_import_path()
  566      import load_heldout as LH
  567      config, declared, roots, allowed_splits = load_config(config_path, config_sha, LH)
  568  
  569      import numpy as np
  570      import torch  # noqa: F401  (loaded before the read boundary, as in the rehearsal entry)
  571      import cl240_core
  572      import cl244_core
  573      import cl259_core as core
  574      import displacement
  575      import prelabel
  576      from actions import Batch, apply_system
  577      from anchor_keys_v1 import key as anchor_key
  578      import coverage_v1 as coverage
  579      from cl131 import cache_build, common, ledger, semantics
  580      from cl162 import core as pc, features_v1
  581      from cl449 import inputs as tools
  582      from first_round_refs import apply as apply_references
  583      from handoff import load
  584      from prejoin import stage
  585      from read_isolation_retry import restrict
  586  
  587      mods = Modules()
  588      mods.pc, mods.features_v1, mods.ledger, mods.cache_build, mods.common, mods.tools, mods.Batch = (
  589          pc, features_v1, ledger, cache_build, common, tools, Batch)
  590      mods.semantics, mods.C, mods.Q, mods.LH = semantics, cl240_core, cl244_core, LH
  591      loaded_before = check_loaded_modules(REQUIRED_FROM_CODE)
  592  
  593      runtime = [Path(sys.prefix), Path(sys.base_prefix), Path('/usr/lib'), Path('/lib'), Path('/dev/urandom'),
  594                 Path('/etc/ld.so.cache')]
  595      abi = restrict([CODE, Path(config_path), *declared, *roots, *runtime], private_root, private_root / 'runtime')
  596      pc.setup_torch(pc.Config(device='cpu', threads=4))
  597      opened = set()
  598  
  599      def read_audit(event, args):
  600          if event == 'open' and isinstance(args[0], (str, bytes)):
  601              opened.add(str(args[0]))
  602  
  603      sys.addaudithook(read_audit)
  604      try:
  605          Path(config['denied_probe']).read_bytes()
  606      except PermissionError:
  607          pass
  608      else:
  609          raise Refused('the denied probe path was readable')
  610  
  611      mode = config['handoff_mode']
  612      loader_mode = config['input_mode'] in LOADER_MODES
  613      refs_raw = read_entry(config['references'])
  614      refs = json.loads(refs_raw)
  615      exposure = json.loads(read_entry(config['exposure']))
  616      result, verified_parameters = {}, {}
  617      common_batch, common_actions, eligibility, counts = None, None, None, None
  618      for system in SYSTEMS:
  619          sid = str(system)
  620          entry = config['systems'][sid]
  621          receipt = load_receipt(entry['receipt'], system, mode == 'real')
  622          binding_raw = read_entry(entry['binding'])
  623          # label-free inputs first; the handoff is opened only after this system's loader has passed
  624          if loader_mode:
  625              batch, model, accessor, action_id = load_heldout_system(system, binding_raw, receipt, roots, mods, config,
  626                                                                      allowed_splits)
  627              ledger_binding = {'ledger_header': entry['heldout_inputs']['ledger_header_sha256'],
  628                                'ledger_index': entry['heldout_inputs']['ledger_index_sha256']}
  629          else:
  630              batch, model, accessor, action_id = load_dev_system(system, binding_raw, receipt, roots, mods)
  631              ledger_binding = {k: receipt['input_sha256'][k] for k in ('ledger_header', 'ledger_index')}
  632          arrays, identity = load_handoff(entry['handoff'], receipt, system, mode, load)
  633          if (identity['f0_columns'] != model.f0_names
  634                  or identity['checkpoint']['sha256'] != json.loads(binding_raw)['inputs']['checkpoint_sha256']):
  635              raise Refused(f'{system}: handoff feature order or checkpoint')
  636          if common_batch is None:
  637              eligibility, counts = eligibility_from_safe_keys(config, batch.keys, common.window_id, anchor_key, coverage)
  638          elif (batch.keys, batch.recording, batch.day, batch.city, batch.vehicle, batch.date) != (
  639                  common_batch.keys, common_batch.recording, common_batch.day, common_batch.city,
  640                  common_batch.vehicle, common_batch.date):
  641              raise Refused('system grouping or common window identities differ')
  642          common_batch = batch
  643          identities = {k: (row['n_actions'], row['cache_npz_sha256']) for k, row in action_id.items()}
  644          if common_actions is not None and identities != common_actions:
  645              raise Refused('cross-system action identities differ')
  646          common_actions = identities
  647          expected_params = parameter_digests(arrays)
  648          policies, displacements = apply_system(batch, arrays, model.F0, model.Y0, accessor, core, pc)
  649          if parameter_digests(arrays) != expected_params:
  650              raise Refused('decoded parameters changed during apply')
  651          verify_policy_gates(arrays, policies, np)
  652          verified_parameters[sid] = expected_params
  653          policies['references'] = apply_references(model.dev, system, refs[sid], pc,
  654                                                    asset_root=Path(config['reference_assets_dir']))
  655          result[system] = {'actions': policies, 'action_identity': action_id, 'displacement': displacements,
  656                            'bindings': {'ledger': ledger_binding,
  657                                         'references': refs[sid], 'fit_handoff': receipt['handoff_sha256'],
  658                                         'inputs': receipt['input_sha256']}}
  659  
  660      passed = stage(common_batch, eligibility, exposure, result, private_root, code_digests, prelabel,
  661                     displacement.Windows)
  662      loaded_after = check_loaded_modules(REQUIRED_FROM_CODE)
  663      if verify_code(CODE) != code_digests:
  664          raise Refused('code root changed during the run')
  665      evidence = {'schema': 'cl999a-driver-evidence-v2', 'config_sha256': config_sha,
  666                  'input_mode': config['input_mode'], 'handoff_mode': mode, 'landlock_abi': abi,
  667                  'loader': 'load_heldout.HeldoutInputs' if loader_mode else 'cl449.inputs.LabelFree',
  668                  'allowed_splits': list(allowed_splits), 'approval_sha256': APPROVAL_SHA256 if mode == 'real' else None,
  669                  'protected_receipt_fields': config['protected_receipt_fields'],
  670                  'denied_probe': 'EACCES', 'code_sha256': code_digests, 'binding_lists': BINDING_LISTS,
  671                  'post_join_modules_not_loaded': CL949_POST_JOIN, 'modules_from_code_root': loaded_after,
  672                  'modules_before_boundary': loaded_before, 'import_paths_dropped': dropped_paths,
  673                  'parameter_sha256': verified_parameters,
  674                  'references_sha256': sha_bytes(refs_raw), 'python_open_attempts': sorted(opened),
  675                  'label_join_count': 0}
  676      with (private_root / 'driver_evidence.json').open('x', encoding='utf-8') as handle:
  677          json.dump(evidence, handle, ensure_ascii=False, separators=(',', ':'), sort_keys=True)
  678      seal_manifest(private_root)
  679      status = 0 if passed else 2
  680      write_public(private_root, status, int(bool(passed)), counts)
  681      return status
  682  
  683  
  684  def main(argv):
  685      private = Path(argv[3])
  686      try:
  687          return run(Path(argv[1]), argv[2], private)
  688      except Exception:
  689          with (private / 'apply_error.txt').open('x', encoding='utf-8') as handle:
  690              traceback.print_exc(file=handle)
  691          try:
  692              write_public(private, 3, 0, None)
  693          except Exception:
  694              pass
  695          return 3
  696  
  697  
  698  if __name__ == '__main__':
  699      raise SystemExit(main(sys.argv))

===== FILE cl999_heldout_protected_build_prep/exec_glue/load_heldout.py (whole file; sha256 04643ffdaae1e3637211c5c50b425969020e9542f7ab95dc3ca5f45a663a5300) =====

    1  """CL999A held-out label-free loader (supplement 01, ruling 1). New module; no bound module is changed.
    2  
    3  Spec SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2 section 6.2 item 2: implement the held-out transform from its pure column
    4  functions; no invented folds for new days.  The bound dev loader cl449.inputs.LabelFree reads a feature table that
    5  the legacy CLI cl162.features_v1.run built with a dev folds file.  This module computes the same table from the
    6  decision-time cache with the bound pure functions only:
    7    cl162.features_v1: window_features, mechanical_checks, hcv_window, ego_precheck, X_O_NAMES, CTX_NAMES, K;
    8    cl131: cache_build.cache_index / load_window, ledger._ledger_rows / load_shard, semantics.enumerate_actions,
    9           common.sha256_file / tools_sha256 (every CL131 reader keeps its closed-split path guard);
   10    cl162.core.Dev._hcv (called unchanged on the fold-free structure);
   11    cl240_core.top1_xy and cl244_core.s0_summary (S0 Top-1 and the S0 summaries, as LabelFree).
   12  It never reads a folds file, never assigns a fold and carries no fold field.  Window grouping (recording, vehicle
   13  day) comes from the cache metadata and must agree with the per-window attribute rows; the city comes only from those
   14  rows (columns named as in the bound window-manifest template f4f7f0f5: window_id, recording_id, vehicle_day, city).
   15  Apart from the feature table source and the absent fold steps, the checks are LabelFree's, in the same order.
   16  """
   17  import csv
   18  import io
   19  import json
   20  import os
   21  
   22  import numpy as np
   23  
   24  SPEC_KEYS = ('cache_dir', 'cache_header_sha256', 'cache_header_canonical_sha256', 'cache_windows_sha256',
   25               'ledger_dir', 'ledger_header_sha256', 'ledger_index_sha256', 'ledger_batch_size', 'split', 'tools_sha256',
   26               'checkpoint_sha256', 'checkpoint_filename', 'window_attributes_sha256')
   27  ATTRIBUTE_COLUMNS = ('window_id', 'recording_id', 'vehicle_day', 'city')
   28  UNRESOLVED = 'UNRESOLVED'
   29  FOLD_TOKENS = ('fold',)
   30  DEV_FIELDS_WITH_FOLDS = ('fold', 'day_fold', 'fold_days', 'fold_counts', 'feat_dir', 'manifest')
   31  
   32  
   33  class HeldoutRefused(Exception):
   34      """A held-out input binding, schema, grouping or key-order failure (before any truth reader exists)."""
   35  
   36  
   37  class HeldoutNonFinite(Exception):
   38      """A non-finite label-free required quantity."""
   39  
   40  
   41  def need(cond, why):
   42      if not cond:
   43          raise HeldoutRefused(why)
   44  
   45  
   46  def check_spec(spec):
   47      """Pure check of the loader input spec (no I/O): exact keys, no fold-related key or value."""
   48      need(isinstance(spec, dict), 'loader spec must be a mapping')
   49      for key, value in spec.items():
   50          need(not any(t in key.lower() for t in FOLD_TOKENS), 'fold-related key in the loader spec: %s' % key)
   51          if isinstance(value, str):
   52              need(not any(t in value.lower() for t in FOLD_TOKENS), 'fold-related value in the loader spec: %s' % key)
   53      need(tuple(sorted(spec)) == tuple(sorted(SPEC_KEYS)), 'loader spec keys')
   54      for key in ('cache_header_sha256', 'cache_header_canonical_sha256', 'cache_windows_sha256', 'ledger_header_sha256',
   55                  'ledger_index_sha256', 'tools_sha256', 'checkpoint_sha256', 'window_attributes_sha256'):
   56          need(isinstance(spec[key], str) and len(spec[key]) == 64, 'loader spec digest %s' % key)
   57      need(os.path.isabs(spec['cache_dir']) and os.path.isabs(spec['ledger_dir']), 'loader spec paths must be absolute')
   58      return spec
   59  
   60  
   61  def read_attributes(raw):
   62      """Per-window attribute rows (CSV bytes): {window_id: (recording_id, vehicle_day, city)}; any fold column refused."""
   63      text = raw.decode('utf-8')
   64      reader = csv.DictReader(io.StringIO(text, newline=''))
   65      header = reader.fieldnames or []
   66      need(not any(any(t in name.lower() for t in FOLD_TOKENS) for name in header), 'fold column in window attributes')
   67      need(all(name in header for name in ATTRIBUTE_COLUMNS), 'window attributes lack %s' % [
   68          c for c in ATTRIBUTE_COLUMNS if c not in header])
   69      rows = list(reader)
   70      if 'model' in header:
   71          rows = [r for r in rows if r['model'] == 'autobot']
   72      out = {}
   73      for r in rows:
   74          need(r['window_id'] not in out, 'window attributes: duplicate window %s' % r['window_id'])
   75          need(r['city'] and r['city'] != UNRESOLVED, 'window attributes: unresolved city for %s' % r['window_id'])
   76          out[r['window_id']] = (r['recording_id'], r['vehicle_day'], r['city'])
   77      return out
   78  
   79  
   80  class HeldoutDev:
   81      """The attributes of cl162.core.Dev that the apply path reads, computed from the cache; no fold field."""
   82  
   83      def __init__(self, PC, FV, CB, cache_dir, crows, wids, metas):
   84          K = FV.K
   85          self.window_id = list(wids)
   86          need(self.window_id == sorted(self.window_id, key=lambda s: s.encode('utf-8')), 'window order')
   87          self.n = len(wids)
   88          ev = [metas[w] for w in wids]
   89          self.day_names = sorted({m['vehicle_day'] for m in ev}, key=lambda s: s.encode('utf-8'))
   90          self.rec_names = sorted({m['recording_id'] for m in ev}, key=lambda s: s.encode('utf-8'))
   91          dpos = {d: j for j, d in enumerate(self.day_names)}
   92          rpos = {r: j for j, r in enumerate(self.rec_names)}
   93          self.day = np.array([dpos[m['vehicle_day']] for m in ev], dtype=np.int64)
   94          self.rec = np.array([rpos[m['recording_id']] for m in ev], dtype=np.int64)
   95          self.rec_day = np.full(len(self.rec_names), -1, dtype=np.int64)
   96          for e in range(self.n):
   97              need(self.rec_day[self.rec[e]] in (-1, self.day[e]), 'recording in two vehicle-days')
   98              self.rec_day[self.rec[e]] = self.day[e]
   99          self.L = np.array([int(m['L_w']) for m in ev], dtype=np.int64)
  100          self.repl = np.array([int(m['N_w']) > K for m in ev], dtype=bool)
  101          self.v0 = np.array([float(m['ego_speed_t0_mps']) for m in ev], dtype=np.float64)
  102          self.rec_members = [[] for _ in self.rec_names]
  103          for e in range(self.n):
  104              self.rec_members[self.rec[e]].append(e)
  105          self.day_recs = [[] for _ in self.day_names]
  106          for r in range(len(self.rec_names)):
  107              self.day_recs[self.rec_day[r]].append(r)
  108          n_rec_day = np.array([len(self.day_recs[d]) for d in range(len(self.day_names))], dtype=np.float64)
  109          n_win_rec = np.array([len(m) for m in self.rec_members], dtype=np.float64)
  110          self.alpha = 1.0 / (len(self.day_names) * n_rec_day[self.day] * n_win_rec[self.rec])
  111          self.win_share = 1.0 / (n_rec_day[self.day] * n_win_rec[self.rec])
  112          # the feature table, in the CLI's order (replaceable windows in window order), from the bound pure functions
  113          repl_ids = [w for w in wids if int(metas[w]['N_w']) > K]
  114          self.n_repl = len(repl_ids)
  115          self.widx = np.full(self.n, -1, dtype=np.int64)
  116          pos = {w: e for e, w in enumerate(wids)}
  117          self.repl_eval = np.array([pos[w] for w in repl_ids], dtype=np.int64)
  118          self.widx[self.repl_eval] = np.arange(self.n_repl)
  119          Ls = np.array([int(metas[w]['L_w']) for w in repl_ids], dtype=np.int64)
  120          self.n_rows = K * Ls
  121          self.row_off = np.concatenate([[0], np.cumsum(self.n_rows)[:-1]]).astype(np.int64) if self.n_repl else \
  122              np.zeros(0, dtype=np.int64)
  123          self.cand_off = np.concatenate([[0], np.cumsum(Ls)[:-1]]).astype(np.int64) if self.n_repl else \
  124              np.zeros(0, dtype=np.int64)
  125          self.n_oi = int(self.n_rows.sum())
  126          self.n_o = K * self.n_repl
  127          self.row_window = np.repeat(np.arange(self.n_repl), self.n_rows)
  128          self.x_oi = np.empty((self.n_oi, len(FV.X_OI_NAMES)), dtype=np.float64)
  129          self.x_o = np.empty((self.n_o, len(FV.X_O_NAMES)), dtype=np.float64)
  130          self.row_o = np.empty(self.n_oi, dtype=np.int64)
  131          self.row_i = np.empty(self.n_oi, dtype=np.int64)
  132          self.m_o = np.empty((self.n_repl, K), dtype=np.float64)
  133          self.m_i = np.empty(int(Ls.sum()), dtype=np.float64)
  134          self.mechanical = {'x_o_identical': True, 'finite': True, 'r_i_permutation': True, 's0_nonmonotone': 0}
  135          # every window: verified read and the CLI's ego pre-check; replaceable windows: features and H_cv geometry
  136          j = -1
  137          for w in wids:
  138              meta = metas[w]
  139              _, arrays = CB.load_window(cache_dir, crows[w])
  140              FV.ego_precheck(arrays['s0_obj_trajs_mask'])
  141              if int(meta['N_w']) <= K:
  142                  continue
  143              j += 1
  144              win = {k: arrays[k] for k in ('s0_obj_trajs', 's0_obj_trajs_mask', 'cand_obj_trajs', 'cand_obj_trajs_mask')}
  145              win.update(slot_ids=meta['slot_ids'], cand_ids=meta['cand_ids'], N_w=meta['N_w'], L_w=meta['L_w'])
  146              ft = FV.window_features(win)
  147              ck = FV.mechanical_checks(win, ft)
  148              need(ck['finite'] and ck['x_o_identical'] and ck['r_i_permutation'] and ck['s0_dist_nondecreasing'],
  149                   'mechanical feature check failed in %s' % w)
  150              a, n = int(self.row_off[j]), int(self.n_rows[j])
  151              self.x_oi[a:a + n] = ft['x_oi']
  152              self.x_o[j * K:(j + 1) * K] = ft['x_o']
  153              self.row_o[a:a + n] = ft['o']
  154              self.row_i[a:a + n] = ft['i']
  155              hv = FV.hcv_window(win['s0_obj_trajs'], win['s0_obj_trajs_mask'], win['cand_obj_trajs'],
  156                                 win['cand_obj_trajs_mask'])
  157              self.m_o[j] = [np.nan if x is None else x for x in hv['m_o']]
  158              c = int(self.cand_off[j])
  159              self.m_i[c:c + int(Ls[j])] = [np.nan if x is None else x for x in hv['m_i']]
  160          self.hcv_s, self.hcv_row = PC.Dev._hcv(self)
  161          self.prox = self.m_o[self.row_window, self.row_o - 1] - self.m_i[self.cand_off[self.row_window] + self.row_i]
  162          if not (np.isfinite(self.x_oi).all() and np.isfinite(self.x_o).all()):
  163              raise HeldoutNonFinite('non-finite feature value')
  164          for name in DEV_FIELDS_WITH_FOLDS:
  165              need(not hasattr(self, name), 'fold-dependent field present: %s' % name)
  166  
  167  
  168  class HeldoutInputs:
  169      """Held-out counterpart of cl449.inputs.LabelFree: same checks and outputs, feature table from HeldoutDev."""
  170  
  171      def __init__(self, PC, FV, L, CB, SEM, C, Q, common, spec, attributes_raw, allowed_splits):
  172          check_spec(spec)
  173          need(common.sha256_bytes(attributes_raw) == spec['window_attributes_sha256'], 'window attributes digest')
  174          attrs = read_attributes(attributes_raw)
  175          need(spec['split'] in allowed_splits, 'split %r is not authorized for this run' % spec['split'])
  176          # ---- cache identity and links
  177          cd = spec['cache_dir']
  178          need(common.sha256_file(os.path.join(cd, 'HEADER.json')) == spec['cache_header_sha256'], 'cache HEADER digest')
  179          need(common.sha256_file(os.path.join(cd, 'WINDOWS.jsonl')) == spec['cache_windows_sha256'], 'cache WINDOWS digest')
  180          cheader, crows = CB.cache_index(cd)
  181          need(common.sha256_json(cheader) == spec['cache_header_canonical_sha256'], 'cache header canonical digest')
  182          with open(common.guard_path(os.path.join(cd, 'WINDOWS.jsonl')), encoding='utf-8') as f:
  183              n_cache_lines = sum(1 for line in f if line.strip())
  184          need(n_cache_lines == len(crows), 'cache index lines')
  185          wids = sorted(crows, key=lambda s: s.encode('utf-8'))
  186          need(sorted(attrs, key=lambda s: s.encode('utf-8')) == wids, 'window attributes and cache windows differ')
  187          # ---- ledger identity
  188          ld = spec['ledger_dir']
  189          need(common.sha256_file(os.path.join(ld, 'HEADER.json')) == spec['ledger_header_sha256'], 'ledger HEADER digest')
  190          need(common.sha256_file(os.path.join(ld, 'LEDGER.jsonl')) == spec['ledger_index_sha256'], 'ledger index digest')
  191          lh = common.load_json(os.path.join(ld, 'HEADER.json'))
  192          mdl = lh['model']
  193          need(lh['split'] == spec['split'] and lh['store'] == 'full' and lh['version'] == 'cl131-ledger-1'
  194               and int(lh['batch_size']) == int(spec['ledger_batch_size'])
  195               and lh['tools_sha256'] == spec['tools_sha256'] == common.tools_sha256() == cheader['tools_sha256']
  196               and lh['cache_header_sha256'] == spec['cache_header_canonical_sha256']
  197               and mdl['checkpoint_sha256'] == spec['checkpoint_sha256']
  198               and os.path.basename(mdl['checkpoint_path']) == spec['checkpoint_filename']
  199               and mdl['matmul_precision'] == 'highest' and mdl['deterministic'] is True, 'ledger header identity')
  200          need(cheader['split'] == spec['split'], 'cache split')
  201          lrows = L._ledger_rows(ld)
  202          with open(common.guard_path(os.path.join(ld, 'LEDGER.jsonl')), encoding='utf-8') as f:
  203              n_lines = sum(1 for line in f if line.strip())
  204          need(n_lines == len(lrows) and sorted(lrows, key=lambda s: s.encode('utf-8')) == wids, 'ledger windows')
  205          # ---- per-window metadata (verified reads), grouping cross-checked with the attribute rows
  206          metas = {}
  207          for w in wids:
  208              row = crows[w]
  209              need(row['status'] == 'cached' and lrows[w]['cache_npz_sha256'] == row['npz_sha256'] and row.get('npz_file'),
  210                   'cache row %s' % w)
  211              meta, _ = CB.load_window(cd, dict(row, npz_file=None))
  212              need(common.sha256_file(os.path.join(cd, row['npz_file'])) == row['npz_sha256'], 'cache npz %s' % w)
  213              need(meta.get('window_id') == w and meta.get('status') == 'cached'
  214                   and int(meta['L_w']) == max(int(meta['N_w']) - C.K, 0)
  215                   and len(meta['slot_ids']) == C.K + 1 and meta['slot_ids'][0] is not None
  216                   and len(meta['cand_ids']) == int(meta['L_w']), 'cache meta %s' % w)
  217              need(attrs[w][0] == meta['recording_id'] and attrs[w][1] == meta['vehicle_day'],
  218                   'window attributes grouping differs from the cache for %s' % w)
  219              metas[w] = meta
  220          dev = HeldoutDev(PC, FV, CB, cd, crows, wids, metas)
  221          self.dev = dev
  222          if not np.all(np.isfinite(dev.v0)):
  223              raise HeldoutNonFinite('ego speed')
  224          Nw = np.array([int(metas[w]['N_w']) for w in wids], dtype=np.float64)
  225          self.rows = [{'window_id': w, 'recording_id': metas[w]['recording_id'], 'vehicle_day': metas[w]['vehicle_day'],
  226                        'city': attrs[w][2]} for w in wids]
  227          self.ledger_header = lh
  228          self.cache_header = cheader
  229          # ---- pass 1a (LabelFree text, unchanged in substance): shards, action keys, S0 Top-1, swap menus
  230          n = dev.n
  231          self.Y0 = np.empty((n, 30, 2)); self.S0S = np.empty((n, 15))
  232          self.TS0 = np.empty((n, 6, 60, 2), dtype=np.float32); self.PS0 = np.empty((n, 6), dtype=np.float32)
  233          self.YALL, self.KIND = {}, {}
  234          n_actions = 0
  235          for k, w in enumerate(dev.window_id):
  236              arrays, side = L.load_shard(ld, lrows[w])
  237              need(side['window_id'] == w and side['cache_npz_sha256'] == crows[w]['npz_sha256'], 'shard side %s' % w)
  238              kind = np.asarray(arrays['a_type']).astype(np.int64)
  239              o = np.asarray(arrays['o_slot']).astype(np.int64); i = np.asarray(arrays['i_index']).astype(np.int64)
  240              traj, probs = arrays['traj'], arrays['probs']
  241              na = len(kind)
  242              need(na == int(lrows[w]['n_actions']) == int(side['n_actions']) and traj.shape == (na, 6, 60, 5)
  243                   and probs.shape == (na, 6) and len(o) == na and len(i) == na, 'shard shapes %s' % w)
  244              need(kind[0] == C.A_S0 and int(np.sum(kind == C.A_S0)) == 1, 'S0 row %s' % w)
  245              meta = metas[w]
  246              need(side['slot_ids'] == meta['slot_ids'] and side['cand_ids'] == meta['cand_ids'], 'shard identities %s' % w)
  247              want = SEM.enumerate_actions(meta['slot_ids'], meta['cand_ids'])
  248              need([(int(a), int(b_), int(c)) for a, b_, c in zip(kind, o, i)] == [tuple(x) for x in want],
  249                   'action keys %s' % w)
  250              cands = side['cand_ids']
  251              need(cands == sorted(cands, key=lambda s: s.encode('utf-8')) and len(set(cands)) == len(cands),
  252                   'candidate order %s' % w)
  253              de = o[kind == C.A_DEL]
  254              need(bool(np.all(np.diff(de) > 0)) and (len(de) == 0 or (de[0] >= 1 and de[-1] <= C.K)), 'deletions %s' % w)
  255              s0 = 0
  256              if not np.all(np.isfinite(probs[s0])) or not np.all(np.isfinite(traj[s0][:, :30, :2])):
  257                  raise HeldoutNonFinite('S0 prediction %s' % w)
  258              need(int(arrays['top1'][s0]) == int(np.argmax(np.asarray(probs[s0], dtype=np.float64))), 'S0 top1 %s' % w)
  259              yy, kk = C.top1_xy(traj[s0:s0 + 1], probs[s0:s0 + 1])
  260              Mk = np.asarray(traj[s0])[:, :30, :2].astype(np.float64)
  261              need(np.array_equal(yy[0], Mk[int(kk[0])]), 'S0 top1 trajectory %s' % w)
  262              self.Y0[k] = yy[0]
  263              self.S0S[k] = Q.s0_summary(traj[s0], probs[s0])
  264              self.TS0[k] = traj[s0][..., :2]
  265              self.PS0[k] = probs[s0]
  266              sw = kind == C.A_REP
  267              if dev.repl[k]:
  268                  Lk = int(dev.L[k])
  269                  need(Lk == len(cands) and Lk >= 1, 'swap menu size %s' % w)
  270                  o_l, i_l = o[sw], i[sw]
  271                  need(np.array_equal(o_l, np.repeat(np.arange(1, C.K + 1), Lk))
  272                       and np.array_equal(i_l, np.tile(np.arange(Lk), C.K)), 'swap order %s' % w)
  273                  wi = int(dev.widx[k]); a0, M = int(dev.row_off[wi]), int(dev.n_rows[wi])
  274                  need(M == C.K * Lk and np.array_equal(dev.row_o[a0:a0 + M], o_l)
  275                       and np.array_equal(dev.row_i[a0:a0 + M], i_l), 'feature rows vs swaps %s' % w)
  276                  if not np.all(np.isfinite(traj[sw][:, :, :30, :2])) or not np.all(np.isfinite(probs[sw])):
  277                      raise HeldoutNonFinite('swap prediction %s' % w)
  278                  Y, _ = C.top1_xy(traj, probs)
  279                  need(np.array_equal(Y[s0], self.Y0[k]), 'S0 row of Y %s' % w)
  280                  self.YALL[k], self.KIND[k] = Y, kind
  281                  n_actions += na
  282              else:
  283                  need(not sw.any(), 'swaps in a non-replaceable window %s' % w)
  284          if not (np.all(np.isfinite(self.Y0)) and np.all(np.isfinite(self.S0S))):
  285              raise HeldoutNonFinite('Y0 or S0 summaries')
  286          self.n_actions_kept = n_actions
  287          # ---- F0 on the replaceable rows (LabelFree column order)
  288          ctx_pos = [FV.X_O_NAMES.index('ctx_' + nm) for nm in FV.CTX_NAMES]
  289          r_idx = np.flatnonzero(dev.repl)
  290          ctx = np.stack([np.asarray(dev.x_o[int(dev.widx[k]) * C.K])[ctx_pos] for k in r_idx]) if len(r_idx) \
  291              else np.zeros((0, 18))
  292          Lw = dev.L.astype(np.float64)
  293          self.F0 = np.column_stack([ctx, Nw[r_idx] / 100.0, Lw[r_idx] / 100.0, dev.v0[r_idx], self.S0S[r_idx]])
  294          need(self.F0.shape == (len(r_idx), 36), 'F0 shape')
  295          if not np.all(np.isfinite(self.F0)):
  296              raise HeldoutNonFinite('F0')
  297          self.f0_names = ['ctx_' + nm for nm in FV.CTX_NAMES] + ['N_w_div100', 'L_w_div100',
  298                                                                   'ego_speed_t0_mps_cache_anchor'] + list(S0S_NAMES)
  299          self.r_idx = r_idx
  300          self.lrows = lrows
  301  
  302  
  303  S0S_NAMES = ['s0_prob_mode%d' % k for k in range(6)] + ['s0_top1_minus_second_prob'] + \
  304      ['s0_top1_%s_at_%ds_m' % (c, s) for s in (1, 2, 3) for c in ('x', 'y')] + ['s0_end_sd_x_m', 's0_end_sd_y_m']
  305  
  306  
  307  def check_f0_names(model, expected):
  308      """The handoff's F0 column order must equal the loader's, name by name."""
  309      need(list(expected) == list(model.f0_names), 'F0 column order differs from the handoff')

===== FILE cl999_heldout_protected_build_prep/exec_glue/supp04/DIFF_apply_heldout_r2_to_r3.txt (whole file; sha256 0ba3435cdb68e518d7c3331fa5181ffa8f4e9f475cc452717c9547057c6b69e8) =====

    1  --- apply_heldout_r2.py
    2  +++ apply_heldout_r3.py
    3  @@ -1,6 +1,12 @@
    4  -"""CL999A held-out label-free apply driver, version r2: chains the bound modules, by digest, up to the sealed package.
    5  +"""CL999A held-out label-free apply driver, version r3: chains the bound modules, by digest, up to the sealed package.
    6   
    7  -Supersedes apply_heldout.py ea55d505... (kept unchanged as delivered). Changes per supplement 01 (66e8f4ee...):
    8  +Supersedes apply_heldout_r2.py 61dab67d... (kept unchanged as delivered). Changes per supplement 03 (8b1afd4d...) P1
    9  +and supplement 04 (e8e7bce0...): in real mode a public receipt must be one of the three published blind-final-fit
   10  +receipts (file digest equal to the value embedded below, from the 7b approval draft line 26) and its h5_sha256 must
   11  +equal the dev H5 digest bound in cl449 realbind.py; stand-in modes keep the r2 rule (h5_sha256 empty). The driver
   12  +file name changes to apply_heldout_r3.py. Nothing else differs from r2.
   13  +
   14  +r2 superseded apply_heldout.py ea55d505... (kept unchanged as delivered). r2 changes per supplement 01 (66e8f4ee...):
   15   the held-out loader load_heldout.py (ruling 1) is bound by digest; code is verified first and the configuration
   16   stage checks every declared file by digest (handoffs hashed, not parsed), the signed approval record and its draft
   17   in real mode, and the loader spec, before any input is parsed (ruling 2); inside the system loop the loader runs
   18  @@ -10,7 +16,7 @@
   19   module this driver imports is first byte-checked against the digest tables below; imports come only from CODE,
   20   the directory that holds this file (python must run with -I, so no PYTHONPATH, user site or working directory).
   21   
   22  -usage: python -I -B CODE/apply_heldout_r2.py CONFIG CONFIG_SHA256 PRIVATE_DIR
   23  +usage: python -I -B CODE/apply_heldout_r3.py CONFIG CONFIG_SHA256 PRIVATE_DIR
   24   exit: 0 joint pre-label bit passed, 2 bit failed, 3 refused or failed (traceback only in PRIVATE_DIR).
   25   Nothing is printed. PRIVATE_DIR/PUBLIC.json is the only file meant to be read before the label join.
   26   The driver ends at the seal; it contains no label-join path.
   27  @@ -106,7 +112,13 @@
   28   }
   29   # CL999A supplement 01 ruling 1: the held-out label-free loader (new module, written before the protected build).
   30   CL999A_LOADER = {'load_heldout.py': '04643ffdaae1e3637211c5c50b425969020e9542f7ab95dc3ca5f45a663a5300'}
   31  -DRIVER_NAME = 'apply_heldout_r2.py'
   32  +DRIVER_NAME = 'apply_heldout_r3.py'
   33  +# Supplement 03 P1: the real run accepts only the three published blind-final-fit receipts (file digests from the 7b
   34  +# approval draft line 26), each with h5_sha256 equal to cl449 realbind.py H5_SHA256 (the dev H5 the fit read).
   35  +REAL_RECEIPT_SHA256 = {20261006: 'bb1cb5848b46e9f89709bf0f65660cc7aa9828e29078df474365529f24070317',
   36  +                       20261007: '2a6ee6a9c6e779061cbad558018e999fff86fbf41453af4a2672f54bb94aa2e7',
   37  +                       20261008: '1689d8343efd9e0e1e2a4f4c34dbcd64dc63d02001773a4d81c63d280ea0d8d4'}
   38  +REAL_RECEIPT_H5_SHA256 = 'ab698b23ecddc4420488e6f5a345eb6dde27cabe2aa3814a0feb6765df0134fa'
   39   # Ruling 2 / spec 6.2 item 2: the real run is the explicitly authorized 7b entry (signed record and the signed draft).
   40   APPROVAL_SHA256 = {'draft': '816d8a181895559d414bc02c273c9560529da8ec8d71855f975a89e69a49e11f',
   41                      'signed': '14ecc30ad46600b984a77e89b26554b3bd3d8b1878e371c6709e08e9adb04e8a'}
   42  @@ -309,7 +321,7 @@
   43               raise Refused(f'{name}: missing or digest differs from the configuration')
   44       for sid in sorted(config['systems']):
   45           entry = config['systems'][sid]
   46  -        receipt = load_receipt(entry['receipt'], int(sid))
   47  +        receipt = load_receipt(entry['receipt'], int(sid), config['handoff_mode'] == 'real')
   48           if entry['handoff']['sha256'] != receipt['handoff_sha256'] or entry['binding']['sha256'] != receipt['binding_sha256']:
   49               raise Refused(f'{sid}: handoff or binding digest differs from its public receipt')
   50       fields = config.get('protected_receipt_fields')
   51  @@ -337,13 +349,17 @@
   52       return any(resolved == Path(r).resolve() or Path(r).resolve() in resolved.parents for r in roots)
   53   
   54   
   55  -def load_receipt(entry, system):
   56  +def load_receipt(entry, system, real):
   57  +    """Public receipt. Real mode: the published file by digest, h5 equal to the bound dev H5; stand-in: h5 empty."""
   58  +    if real and entry['sha256'] != REAL_RECEIPT_SHA256[system]:
   59  +        raise Refused(f'{system}: real-mode receipt is not the published receipt {REAL_RECEIPT_SHA256[system][:8]}')
   60       receipt = json.loads(read_entry(entry))
   61       if entry.get('select') is not None:
   62           receipt = receipt[entry['select']]
   63  -    if (receipt.get('status') != 'SUCCESS' or receipt.get('exit_status') != 0 or receipt.get('h5_sha256') is not None
   64  +    h5_ok = receipt.get('h5_sha256') == REAL_RECEIPT_H5_SHA256 if real else receipt.get('h5_sha256') is None
   65  +    if (receipt.get('status') != 'SUCCESS' or receipt.get('exit_status') != 0 or not h5_ok
   66               or receipt.get('system') != system or receipt.get('code_manifest_sha256') != V5_MANIFEST_SHA256):
   67  -        raise Refused(f'{system}: public receipt status, system or code manifest')
   68  +        raise Refused(f'{system}: public receipt status, h5, system or code manifest')
   69       return receipt
   70   
   71   
   72  @@ -602,7 +618,7 @@
   73       for system in SYSTEMS:
   74           sid = str(system)
   75           entry = config['systems'][sid]
   76  -        receipt = load_receipt(entry['receipt'], system)
   77  +        receipt = load_receipt(entry['receipt'], system, mode == 'real')
   78           binding_raw = read_entry(entry['binding'])
   79           # label-free inputs first; the handoff is opened only after this system's loader has passed
   80           if loader_mode:

===== FILE cl999_heldout_protected_build_prep/exec_glue/supp04/config/config_ho7b_real.json (whole file; sha256 8f09ae6d8e7f386e3eb74b7938bbb006e60d2f6b9bde5800674a49bcfa7c83e6) =====

    1  {
    2   "approval": {
    3    "draft": {
    4     "path": "/home/thsxw/cl999_ho7b_decision/approval/APPROVAL_RECORD_7B_DRAFT_v3.md",
    5     "sha256": "816d8a181895559d414bc02c273c9560529da8ec8d71855f975a89e69a49e11f"
    6    },
    7    "signed": {
    8     "path": "/home/thsxw/cl999_ho7b_decision/approval/APPROVAL_RECORD_7B_SIGNED.md",
    9     "sha256": "14ecc30ad46600b984a77e89b26554b3bd3d8b1878e371c6709e08e9adb04e8a"
   10    }
   11   },
   12   "authorized_split": "ho7b",
   13   "denied_probe": "/home/thsxw/cl999_ho7b_decision/inputs/denied_probe_cl999a.txt",
   14   "exposure": {
   15    "path": "/home/thsxw/cl999_ho7b_decision/inputs/exposure_ho7b.json",
   16    "sha256": "9d2ff9bd7b8f09fb79576e3ed1960c003c0a9d2987a2c5c9ab927908cb1f3ec6"
   17   },
   18   "handoff_mode": "real",
   19   "input_mode": "heldout",
   20   "protected_receipt": {
   21    "path": "/home/thsxw/cl999_ho7b_decision/inputs/build_receipt_cl999b.json",
   22    "sha256": "332ce77cf38500845624132fe1251fbfdbc921e83f6e0c2a20249b54abcd0721"
   23   },
   24   "protected_receipt_fields": {
   25    "coverage": "coverage_receipt_sha256",
   26    "safe_keys_sha256": "safe_keys_sha256",
   27    "source": "input_manifest_sha256"
   28   },
   29   "read_roots": [
   30    "/home/thsxw/cl999_ho7b_decision/cache",
   31    "/home/thsxw/cl999_ho7b_decision/ledger_s20261006",
   32    "/home/thsxw/cl999_ho7b_decision/ledger_s20261007",
   33    "/home/thsxw/cl999_ho7b_decision/ledger_s20261008"
   34   ],
   35   "reference_assets_dir": "/home/thsxw/cl131/policy_real_cl231/runs/own/final",
   36   "references": {
   37    "path": "/home/thsxw/cl999_ho7b_decision/inputs/references_cl965.json",
   38    "sha256": "c77f65a271f1dcf2824a2ea7a79540ec4dde083698126d4fd49e8cce68fc1b6a"
   39   },
   40   "safe_keys": {
   41    "path": "/home/thsxw/cl999_ho7b_decision/inputs/safe_keys_ho7b.json",
   42    "sha256": "a81ef6cd1d039a3226ae01876f9b23e7370a0bc590e738239a1a39328062226c"
   43   },
   44   "schema": "cl999a-apply-config-v2",
   45   "systems": {
   46    "20261006": {
   47     "binding": {
   48      "path": "/home/thsxw/cl999_ho7b_decision/inputs/public/cl977_s20261006.json",
   49      "sha256": "531d979e3bd1db1237e79e8848a20e32d92047a7c80892a423b2a2e5f0c0cf41"
   50     },
   51     "handoff": {
   52      "path": "/home/thsxw/cl999_ho7b_decision/inputs/handoffs/s20261006.bin",
   53      "sha256": "22650936d0710d7bba02453f9cfcf7958349df2f96833aea4d8b52f0089e9269"
   54     },
   55     "heldout_inputs": {
   56      "cache_dir": "/home/thsxw/cl999_ho7b_decision/cache",
   57      "cache_header_canonical_sha256": "0d8a16bff873df7f83af6394a8a54a8555418d132a4060c9c0ecc94cd634db03",
   58      "cache_header_sha256": "edccc2b6ba953d6e57efedcb2c611b7155dd6ae8d96986f382694b62ce5ef8a8",
   59      "cache_windows_sha256": "908f3340ca55cbdef27df7dc4adb7659daffffa0a7667bcb768604c2f378ad88",
   60      "checkpoint_filename": "epoch=100-b067089d59cd14d7d.ckpt",
   61      "checkpoint_sha256": "84e51bcd26bffdcfdac323cc730616cc30ebc6f924a8735a054c123b4d03ff70",
   62      "ledger_batch_size": 128,
   63      "ledger_dir": "/home/thsxw/cl999_ho7b_decision/ledger_s20261006",
   64      "ledger_header_sha256": "c1378fc1e19e4d6ab94b2c760795c3fda3ae85d28dada25fd1c9131485643df1",
   65      "ledger_index_sha256": "5659bad53f3b471cd2f90871fd66a13d74012cf4a0ebc63efa28021386ff54e6",
   66      "split": "ho7b",
   67      "tools_sha256": "914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26",
   68      "window_attributes_sha256": "c4add5b3d1ecf29cd94853b77865d154e1a2b8b1d451ab9d444fd6089e6aa430"
   69     },
   70     "receipt": {
   71      "path": "/home/thsxw/cl999_ho7b_decision/inputs/public/CL984_s20261006_a1_RECEIPT.json",
   72      "sha256": "bb1cb5848b46e9f89709bf0f65660cc7aa9828e29078df474365529f24070317"
   73     }
   74    },
   75    "20261007": {
   76     "binding": {
   77      "path": "/home/thsxw/cl999_ho7b_decision/inputs/public/cl977_s20261007.json",
   78      "sha256": "491c64b7bec57b2ee2738d686bdc6ece71544fa0b3d58ebfc06f43b1735c1bc0"
   79     },
   80     "handoff": {
   81      "path": "/home/thsxw/cl999_ho7b_decision/inputs/handoffs/s20261007.bin",
   82      "sha256": "49459486355102a0cc6abd630f13ba7ec777f367f5b6028cf4cd2ddb2c52bcf0"
   83     },
   84     "heldout_inputs": {
   85      "cache_dir": "/home/thsxw/cl999_ho7b_decision/cache",
   86      "cache_header_canonical_sha256": "0d8a16bff873df7f83af6394a8a54a8555418d132a4060c9c0ecc94cd634db03",
   87      "cache_header_sha256": "edccc2b6ba953d6e57efedcb2c611b7155dd6ae8d96986f382694b62ce5ef8a8",
   88      "cache_windows_sha256": "908f3340ca55cbdef27df7dc4adb7659daffffa0a7667bcb768604c2f378ad88",
   89      "checkpoint_filename": "epoch=100-b32f9d9371c094e85.ckpt",
   90      "checkpoint_sha256": "e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645",
   91      "ledger_batch_size": 128,
   92      "ledger_dir": "/home/thsxw/cl999_ho7b_decision/ledger_s20261007",
   93      "ledger_header_sha256": "ee086a113088769c8a163dccfbe37a649cbea828b63b42804ee84388e93aed16",
   94      "ledger_index_sha256": "adbab74fa1d110fd28a398e85be296db8dec40e9336e8e828b1fd839471b7e68",
   95      "split": "ho7b",
   96      "tools_sha256": "914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26",
   97      "window_attributes_sha256": "c4add5b3d1ecf29cd94853b77865d154e1a2b8b1d451ab9d444fd6089e6aa430"
   98     },
   99     "receipt": {
  100      "path": "/home/thsxw/cl999_ho7b_decision/inputs/public/CL984_s20261007_a1_RECEIPT.json",
  101      "sha256": "2a6ee6a9c6e779061cbad558018e999fff86fbf41453af4a2672f54bb94aa2e7"
  102     }
  103    },
  104    "20261008": {
  105     "binding": {
  106      "path": "/home/thsxw/cl999_ho7b_decision/inputs/public/cl977_s20261008.json",
  107      "sha256": "1dba6297a08bbdf20d8c292bb363e640a3a8b6359c2a8e8c7f01dcd960a145ca"
  108     },
  109     "handoff": {
  110      "path": "/home/thsxw/cl999_ho7b_decision/inputs/handoffs/s20261008.bin",
  111      "sha256": "90ef12f61ab6f8273b2df7656b0975303b69f6a06071dc971a8da92cac0c8212"
  112     },
  113     "heldout_inputs": {
  114      "cache_dir": "/home/thsxw/cl999_ho7b_decision/cache",
  115      "cache_header_canonical_sha256": "0d8a16bff873df7f83af6394a8a54a8555418d132a4060c9c0ecc94cd634db03",
  116      "cache_header_sha256": "edccc2b6ba953d6e57efedcb2c611b7155dd6ae8d96986f382694b62ce5ef8a8",
  117      "cache_windows_sha256": "908f3340ca55cbdef27df7dc4adb7659daffffa0a7667bcb768604c2f378ad88",
  118      "checkpoint_filename": "epoch=100-b64f61b32ff894cdf.ckpt",
  119      "checkpoint_sha256": "2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381",
  120      "ledger_batch_size": 128,
  121      "ledger_dir": "/home/thsxw/cl999_ho7b_decision/ledger_s20261008",
  122      "ledger_header_sha256": "2811533823f15f897f31c5ddfaafcf2ca0183e6c64be3cb3a36eefa7a04fc05b",
  123      "ledger_index_sha256": "144379305b9b2312f26ada55512b8aa9eef06ebca61bdac728ab803889204a6b",
  124      "split": "ho7b",
  125      "tools_sha256": "914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26",
  126      "window_attributes_sha256": "c4add5b3d1ecf29cd94853b77865d154e1a2b8b1d451ab9d444fd6089e6aa430"
  127     },
  128     "receipt": {
  129      "path": "/home/thsxw/cl999_ho7b_decision/inputs/public/CL984_s20261008_a1_RECEIPT.json",
  130      "sha256": "1689d8343efd9e0e1e2a4f4c34dbcd64dc63d02001773a4d81c63d280ea0d8d4"
  131     }
  132    }
  133   },
  134   "window_attributes": {
  135    "path": "/home/thsxw/cl999_ho7b_decision/inputs/window_attributes.csv",
  136    "sha256": "c4add5b3d1ecf29cd94853b77865d154e1a2b8b1d451ab9d444fd6089e6aa430"
  137   }
  138  }

===== FILE cl999_heldout_protected_build_prep/exec_glue/supp04/REPORT_CL999A_SUPP04.md (whole file; sha256 8e24c86dde8e2f4eeaeb92fbbedd2dd9363ff13f0e44b71dd7aa9380ceca204f) =====

    1  # CL999A 补充 04 交付：三份交接物按摘要复制完，封存目录复原为 0 和 000；r3 驱动、真实配置与代码根已就位，P3 在配置阶段通过，P4 未发现会拒的分支 [C01][C05][C06][C07][C30][C33]
    2  
    3  Tier 1 - 判错的代价是正式套用在配置阶段或载入阶段被拒，或封存目录没复原；恢复途径：本轮只复制按摘要核过的文件、只走到 load_config 结束，没有解码交接物，没有读留出缓存与账本内容，没有前向；W 下新增的只有 inputs 里的复制件与配置、code_r3、probe_supp04，都可重做。[N01]
    4  Action: none
    5  写于 2026-12-08 11:08，会话「留出套用连接」。补充 04 [C01]，回执 [C02]。交给「留出线7b」。[N01]
    6  
    7  ## 0 结论
    8  
    9  - **交接物：** 三个系统各用一次调用，按补充 04 第 1 节的顺序做完。复制件摘要都等于回执的 `handoff_sha256`，复原后目录 0、文件 000，三次都是 RESTORE OK [C05][C06][C07][C56][C59][C61]。[N01]
   10  - **其余输入：** 安全键、受保护回执、参照文件复制前后摘要不变，复制件摘要相同 [C10][C11][C12]。三张回执与三份绑定从已发布的副本按载荷写入 `W/inputs/public` [C13][C65]。[N01]
   11  - **r3 与代码根：** r3 只有两处改动加驱动改名，逐行差异另附 [C24]。`W/code_r3` 共 35 个文件，34 个绑定文件逐个对上 r3 内嵌的摘要表 [C30]。[N01]
   12  - **P3：** 真实配置走到 load_config 结束被接受，许可切分为 ho7b；配置摘要、16 个所列文件摘要各改一位都被拒；P1 的三个必败情形都被拒 [C33][C34][C35][C36][C37]。[N01]
   13  - **P4：** 下表 15 条分支，没有一条在真实值下会拒。两条只能在正式运行中核实，第 2 节写明。[N01]
   14  - **与补充 04 不同的两处**，第 3 节写明：第 5 步改为把复制件设成 000，因为 SSH 包装器不许在 W 下删文件（这一步没有触发）；交接物文件的复原 stat 在目录设回 0 之前做，因为权限为 0 的目录里的文件无法 stat。[N01]
   15  
   16  ## 1 复制记录
   17  
   18  | 系统 | 复制件 | 摘要 | 字节 | 复制件权限 | 封存目录权限 前/后 | 文件权限 前/后 | 封存目录状态改变时间 前 → 后 |
   19  |---|---|---|---|---|---|---|---|
   20  | 20261006 | `W/inputs/handoffs/s20261006.bin` | 22650936…9e269 | 236889 | 0400 | 0 / 0 | 000 / 000 | 2026-12-06 14:01:53 → 2026-12-08 10:54:39 [C05][C55][C08] |
   21  | 20261007 | `W/inputs/handoffs/s20261007.bin` | 49459486…2bcf0 | 236889 | 0400 | 0 / 0 | 000 / 000 | 2026-12-06 17:04:08 → 2026-12-08 10:54:48 [C06][C58] |
   22  | 20261008 | `W/inputs/handoffs/s20261008.bin` | 90ef12f6…c8212 | 236889 | 0400 | 0 / 0 | 000 / 000 | 2026-12-06 20:06:02 → 2026-12-08 10:54:57 [C07][C60][C09] |
   23  
   24  - 三次都打印了 DIGEST MATCH [C62][C63][C64]。状态改变时间的前后值按补充 04 第 1 节进 EVIDENCE；修改时间与大小前后不变，完整值在原始记录里 [C08]。[N01]
   25  - 没有列任何目录，没有出现 `SEAL.json`，没有打印交接物内容。`handoffs` 目录权限 700 [C57]。[N01]
   26  - 其余复制件（都是 0400）：`safe_keys_ho7b.json` a81ef6cd、`build_receipt_cl999b.json` 332ce77c、`references_cl965.json` c77f65a2 [C10][C11][C12]。[N01]
   27  - **参照文件的来历。** 它与 CL965 的 `records/first_round_binding.json` 同摘要 c77f65a2；CL965 演练暂存时把这份记录原样写成 `input/references.json` [C14][C15]。生成脚本是 `prepare_references.py` c243e839 [C16]，读回记录 `reference_preparation.txt` 的 `binding_sha256` 就是 c77f65a2 [C17]。脚本的输入，由 `first_round_refs.read_binding` 按 CL965 补充 02 列的摘要读取：CL231 own 的 `MANIFEST.json`、`logs/runs_sha256.txt`、9 份 selection，以及 H_cv τ=0 的三份 CSV [C18][C19]。CL965 补充 02 的文件不在本件读取范围里，我没有打开，路径与摘要取自 CL965 报告 [C20]。资产目录原位作读取根，24 个文件的摘要表在 `verify_references_241.sh` [C21]。[N01]
   28  
   29  ## 2 P4：真实值与演练值不同的分支
   30  
   31  | # | 分支（代码行） | 真实运行取值 | 演练取值 | 证据 | 判断 |
   32  |---|---|---|---|---|---|
   33  | 1 | 模式对（r3 第 141 行）[C81] | heldout / real | dev_heldout_loader / standin | P3 接受 [C33] | 过 [N01] |
   34  | 2 | 批准摘要与许可切分（r3 第 295 行）[C82] | W/approval 两份副本，ho7b | 不经过 | 副本摘要 [C22][C66]，P3 接受 [C33][C34] | 过 [N01] |
   35  | 3 | 载入规格切分（r3 第 310 行，载入模块第 175 行）[C83][C92] | ho7b | dev | P3 接受 [C33][C38] | 过 [N01] |
   36  | 4 | 公共回执（r3 第 324、359 行）[C89][C77] | 已发布摘要钉住，h5 等于 ab698b23 | h5 为空 | P3 接受，三个必败被拒 [C35][C36][C37] | 过 [N01] |
   37  | 5 | 回执与交接物、绑定摘要相等（r3 第 325 行）[C88] | 已发布副本 | 替身 | P3 接受 [C33] | 过 [N01] |
   38  | 6 | 受保护回执字段名（r3 第 332、335 行）[C86][C93] | coverage_receipt_sha256、input_manifest_sha256 | coverage、source | P3 接受；P4 读数三个字段都在、绑住所配安全键 [C33][C39] | 过 [N01] |
   39  | 7 | 读取隔离与拒读探针（r3 第 595、605 行）[C90][C78] | 探针 `W/inputs/denied_probe_cl999a.txt` | 演练目录下的探针 | 隔离规则按所列文件逐个授予，文件只给读文件权 [C23]；W/inputs 目录本身不在规则里 | 预期 EACCES，正式运行中核实 [N01] |
   40  | 8 | 账本头身份（载入模块第 193 到 200 行）[C80] | ho7b、full、cl131-ledger-1、128、工具摘要 914a27ae、缓存头规范摘要 0d8a16bf、三个检查点 | 开发集账本 | 241 读数 [C25][C26][C27][C67][C68][C69][C28][C70][C71]；配置里的规格就取这些值 [C31] | 过 [N01] |
   41  | 9 | 规格检查点等于绑定（r3 第 498 行）[C84] | 84e51bcd、e5faf007、2fc343be | 开发集同值 | 账本头读数与已发布绑定相同 [C28][C29] | 过 [N01] |
   42  | 10 | 交接物身份模式（r3 第 372 行）[C79] | real | standin | cl449 写交接物时身份模式取绑定的模式 [C40]，三份绑定的模式都是 real [C41] | 过（未解码核实）[N01] |
   43  | 11 | F0 列序与检查点（r3 第 633 行）[C85] | v5 代码写出的列序 | 同 | 交接物列序取 LabelFree 的列名 [C42]；回执代码清单为 8bc12a07 [C43]，与演练替身同一代码 | 过 [N01] |
   44  | 12 | 安全键入口（`eligibility_from_safe_keys`） | 4817 行 | 开发集替身 | P4 读数：排序、唯一、规范序列化、覆盖完整，合格集等于窗口集 [C44][C45] | 过 [N01] |
   45  | 13 | prejoin 暴露（cl965 `prejoin.py` 第 64 行）[C48] | 243 个城市日 | 开发集替身 | P4 读数：daily_flags 243 个日等于窗口的城市日集，tight 40 ⊆ wide 264 ⊆ 窗口集 [C46][C47][C72][C73][C74][C75] | 过 [N01] |
   46  | 14 | 证据里的批准摘要（r3 第 668 行）[C76] | 写入两份批准摘要 | 写 null | 只记录，不拒 | 过 [N01] |
   47  | 15 | 窗口属性与缓存窗口、分组相等（载入模块第 186、218 行）[C87][C91] | 属性 4817 行 | 开发集 | 属性行数 4817 [C45]，缓存窗口数 4817 [C49]；两集合是否相同要读缓存索引，本轮未读 | 正式运行中核实 [N01] |
   48  
   49  - r2 演练里 P8 用的"真实模式替身配置"带空 h5，r3 会在 load_receipt 拒掉它。这是 P1 要的行为，不是新问题 [C37]。[N01]
   50  - 第 7 条有一个前提：正式运行的私有目录不能包含 `W/inputs`，否则探针会落在可写可读的目录里。[N01]
   51  
   52  ## 3 偏离与说明
   53  
   54  - **第 5 步改为设 000。** 第一版三个脚本被 SSH 包装器在本机拒掉，没有发出：它只许删 `/home/thsxw/cl131/` 下的文件 [C50]。改出的版本在摘要不符时把复制件设成 000 并停下；三次都是 DIGEST MATCH，这条路径没有走到 [C62][C63][C64]。旧脚本留档。[N01]
   55  - **复原 stat 的顺序。** 第 4 步写的是先复原两处再 stat。权限为 0 的目录里的文件无法 stat，所以文件先设回 000 并 stat，目录再设回 0 并 stat，然后两者一起判 RESTORE。脚本说明里写了这一点 [C51]。[N01]
   56  - **P4 读数读了三份输入的内容。** 安全键、暴露、窗口属性在进程内比较，只打印计数与是非，不在 P3 之内，也没打开缓存与账本 [C52]。[N01]
   57  - **探查写入。** 第一次只读探查在 `W/probe_supp04/tools` 写了一个读头字段的工具，在本件写入范围里 [C53]。[N01]
   58  - **本机误操作一次。** 我在本机又误起了一个空的 `python -` 输入，什么也没执行，随即结束。[N01]
   59  - P3 那次调用的读数显示 241 的 GPU0 被别的进程占满；本轮只用 CPU，没有碰别人的进程 [C54]。[N01]
   60  - 第一次提交检查被拒：含竖线的正则行无法解析、一处代码行引用缺标签。本稿按检查改了行写法，没有改检查 [N01]。
   61  
   62  ## 4 交回清单
   63  
   64  - `exec_glue\apply_heldout_r3.py` [C03]，对 r2 的逐行差异 `supp04\DIFF_apply_heldout_r2_to_r3.txt` [C24]。[N01]
   65  - 真实配置 `supp04\config\config_ho7b_real.json` [C31]，241 上的同一份在 `W/inputs/config_ho7b_real.json` [C32]。[N01]
   66  - 241 原始记录副本在 `supp04\records`（#6466、#6468 到 #6471、#6473、#6474），脚本在 `supp04\launch`，工具在 `supp04\tools`，摘要清单 [C04]。[N01]
   67  - 下一步归「留出线7b」：写正式运行的 WALK、EVIDENCE 与派发。我停在这里。[N01]
   68  
   69  SUPERSEDED-OK apply_heldout_r2.py r3 逐行差异的基准文件
   70  SUPERSEDED-OK SUPPLEMENT_03_CL999A.md 补充 04 补充而不取代补充 03
   71  
   72  ```claims
   73  C01 | sha | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_04_CL999A.md | e8e7bce0e22ac130bdba269b140f92988b33b6210cb940c0c896e5e48d0f9dd1
   74  C02 | output | T5\cl999_heldout_protected_build_prep\CLAIMS_SUPPLEMENT_04_CL999A.txt | regex ^RESULT: PASS$ | exactly 1
   75  C03 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 93d83f37ad4eb96c58b7aec0b5d19d07d4bb752409f227bf207153aba1f76824
   76  C04 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\SHA256SUMS_CL999A_SUPP04.txt | 976b9fa1faec6b118c69ab4fe32070afe06a9a483b934a88b4215018ac8656a4
   77  C05 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6468_stdout.txt | 15 | contains "copy s20261006.bin: sha256 22650936d0710d7bba02453f9cfcf7958349df2f96833aea4d8b52f0089e9269 bytes 236889 mode 400 owner thsxw"
   78  C06 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6469_stdout.txt | 15 | contains "copy s20261007.bin: sha256 49459486355102a0cc6abd630f13ba7ec777f367f5b6028cf4cd2ddb2c52bcf0 bytes 236889 mode 400 owner thsxw"
   79  C07 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6470_stdout.txt | 15 | contains "copy s20261008.bin: sha256 90ef12f61ab6f8273b2df7656b0975303b69f6a06071dc971a8da92cac0c8212 bytes 236889 mode 400 owner thsxw"
   80  C08 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6468_stdout.txt | 11 | contains "after <SD>: mode 0 owner thsxw size 4096 mtime 2026-12-06 14:01:53"
   81  C09 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6470_stdout.txt | 11 | contains "ctime 2026-12-08 10:54:57"
   82  C10 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6471_stdout.txt | regex a81ef6cd1d039a3226ae01876f9b23e7370a0bc590e738239a1a39328062226c OK$ | exactly 3
   83  C11 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6471_stdout.txt | regex 332ce77cf38500845624132fe1251fbfdbc921e83f6e0c2a20249b54abcd0721 OK$ | exactly 3
   84  C12 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6471_stdout.txt | regex c77f65a271f1dcf2824a2ea7a79540ec4dde083698126d4fd49e8cce68fc1b6a OK$ | exactly 3
   85  C13 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6471_stdout.txt | regex ^  CL984_s2026100[678]_a1_RECEIPT\.json [0-9a-f]{64} OK$ | exactly 3
   86  C14 | sha | T5\cl965_heldout7b_apply_entry\exec\records\first_round_binding.json | c77f65a271f1dcf2824a2ea7a79540ec4dde083698126d4fd49e8cce68fc1b6a
   87  C15 | line | T5\cl965_heldout7b_apply_entry\exec\make_stage_bundle.py | 18 | contains "files['input/references.json'] = (source / 'records/first_round_binding.json').read_bytes()"
   88  C16 | sha | T5\cl965_heldout7b_apply_entry\exec\prepare_references.py | c243e839674b57d3b377d710a61f8dc040bd03918e4bf49f71e42f53ce71b8c6
   89  C17 | output | T5\cl965_heldout7b_apply_entry\exec\records\reference_preparation.txt | regex ^\{.binding_sha256.: .c77f65a271f1dcf2824a2ea7a79540ec4dde083698126d4fd49e8cce68fc1b6a | exactly 1
   90  C18 | line | T5\cl965_heldout7b_apply_entry\exec\first_round_refs.py | 44 | contains "manifest = json.loads(open_declared('runs/own/MANIFEST.json'))"
   91  C19 | line | T5\cl965_heldout7b_apply_entry\exec\REPORT_CL965.md | 51 | contains "CL231 own/MANIFEST.json、运行清单及 9 份最终 selection"
   92  C20 | line | T5\cl965_heldout7b_apply_entry\exec\REPORT_CL965.md | 63 | contains "657e68790d81f2570392c39e6ab74e25a15f561fededfde33f5c346fd952c0bd"
   93  C21 | sha | T5\cl965_heldout7b_apply_entry\exec\verify_references_241.sh | 15447938de23215b3218d3968e36eb2150c5b492fd3fd5a585bbcc4ef23d0db9
   94  C22 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6466_stdout.txt | 40 | contains "816d8a181895559d414bc02c273c9560529da8ec8d71855f975a89e69a49e11f  APPROVAL_RECORD_7B_DRAFT_v3.md"
   95  C23 | line | T5\cl965_heldout7b_apply_entry\exec\read_isolation_retry.py | 50 | contains "rights &= READ_FILE"
   96  C24 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\DIFF_apply_heldout_r2_to_r3.txt | 0ba3435cdb68e518d7c3331fa5181ffa8f4e9f475cc452717c9547057c6b69e8
   97  C25 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6466_stdout.txt | 112 | contains "914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26"
   98  C26 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6466_stdout.txt | 92 | contains "0d8a16bff873df7f83af6394a8a54a8555418d132a4060c9c0ecc94cd634db03"
   99  C27 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6466_stdout.txt | regex ^  .batch_size.: 128,$ | exactly 3
  100  C28 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6466_stdout.txt | 117 | contains "84e51bcd26bffdcfdac323cc730616cc30ebc6f924a8735a054c123b4d03ff70"
  101  C29 | output | T5\cl995_push_blindfit_seals\staging\push_cl995_2026-12-06\bindings\cl977_s20261006.json | regex .checkpoint_sha256.: *.84e51bcd26bffdcfdac323cc730616cc30ebc6f924a8735a054c123b4d03ff70 | exactly 1
  102  C30 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6473_stdout.txt | 45 | contains "code files: 35 (expected 35 = 34 bound + driver)"
  103  C31 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\config\config_ho7b_real.json | 8f09ae6d8e7f386e3eb74b7938bbb006e60d2f6b9bde5800674a49bcfa7c83e6
  104  C32 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6473_stdout.txt | regex ^/home/thsxw/cl999_ho7b_decision/inputs/config_ho7b_real.json: OK$ | exactly 1
  105  C33 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6474_stdout.txt | 80 | contains "CHECK P3 PASS"
  106  C34 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6474_stdout.txt | regex ^  .[cd][a-z]+_digest_one_hex[a-z0-9_.:]*.: .REFUSED | exactly 17
  107  C35 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6474_stdout.txt | regex ^  .p1_real_receipt_h5_one_hex_published_pin.: .REFUSED: 20261007: real-mode receipt is not the published receipt 2a6ee6a9 | exactly 1
  108  C36 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6474_stdout.txt | regex ^  .p1_real_receipt_h5_one_hex_h5_rule.: .REFUSED: 20261007: public receipt status, h5, system or code manifest | exactly 1
  109  C37 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6474_stdout.txt | regex ^  .p1_real_receipt_under_standin_rule.: .REFUSED: 20261007: public receipt status, h5, system or code manifest | exactly 1
  110  C38 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6474_stdout.txt | 39 | contains "ho7b"
  111  C39 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6474_stdout.txt | regex ^  .binds_configured_safe_keys.: true,$ | exactly 1
  112  C40 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\worker.py | 294 | contains "'entry_version': 'cl449-blindfit-1.0', 'system': system, 'mode': b['mode'],"
  113  C41 | output | T5\cl995_push_blindfit_seals\staging\push_cl995_2026-12-06\bindings\cl977_s20261008.json | regex .mode.: *.real. | exactly 1
  114  C42 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\worker.py | 307 | contains "'f0_columns': lf.f0_names"
  115  C43 | output | T5\cl995_push_blindfit_seals\staging\push_cl995_2026-12-06\receipts\CL984_s20261007_a1_RECEIPT.json | regex .code_manifest_sha256.:.8bc12a071cfb9083279758c8e36c1e683a6b35cdc5700e327380e37dc65ec1b2 | exactly 1
  116  C44 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6474_stdout.txt | regex ^  .qualified_sorted_equals_windows.: true,$ | exactly 1
  117  C45 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6474_stdout.txt | 133 | contains "CHECK P4-INPUTS PASS"
  118  C46 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6474_stdout.txt | regex ^  .flag_days_equal_window_city_days.: true,$ | exactly 1
  119  C47 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6474_stdout.txt | regex ^  .daily_flags.: 243,$ | exactly 1
  120  C48 | line | T5\cl965_heldout7b_apply_entry\exec\prejoin.py | 64 | contains "if {tuple(flags['day']) for flags in exposure['daily_flags']} != day_keys:"
  121  C49 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | 133 | contains "cached windows 4817"
  122  C50 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | 12 | contains "ALLOWED_RM = ('/home/thsxw/cl131/',"
  123  C51 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\tools\make_s4_handoffs_02.py | 9 | contains "a file inside a mode-0 dir cannot be stat-ed"
  124  C52 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\tools\p4_inputs_01.py | 5383d21da6ade9987fd978c84f5b84e5efb120f52672c536c406d8f2808e61d8
  125  C53 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6466_stdout.txt | 88 | contains "probe_supp04/tools/header_fields_01.py: OK"
  126  C54 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6474_stdout.txt | regex ^0, [0-9]+ MiB, 100 %$ | exactly 1
  127  C55 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6468_stdout.txt | 12 | contains "restore: chmod file rc 0, chmod dir rc 0, file mode 0, dir mode 0"
  128  C56 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6468_stdout.txt | 13 | contains "RESTORE OK"
  129  C57 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6468_stdout.txt | 7 | contains "handoffs dir: mode 700 owner thsxw"
  130  C58 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6469_stdout.txt | 12 | contains "restore: chmod file rc 0, chmod dir rc 0, file mode 0, dir mode 0"
  131  C59 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6469_stdout.txt | 13 | contains "RESTORE OK"
  132  C60 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6470_stdout.txt | 12 | contains "restore: chmod file rc 0, chmod dir rc 0, file mode 0, dir mode 0"
  133  C61 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6470_stdout.txt | 13 | contains "RESTORE OK"
  134  C62 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6468_stdout.txt | 16 | contains "DIGEST MATCH receipt handoff_sha256"
  135  C63 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6469_stdout.txt | 16 | contains "DIGEST MATCH receipt handoff_sha256"
  136  C64 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6470_stdout.txt | 16 | contains "DIGEST MATCH receipt handoff_sha256"
  137  C65 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6471_stdout.txt | regex ^  cl977_s2026100[678]\.json [0-9a-f]{64} OK$ | exactly 3
  138  C66 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6466_stdout.txt | 41 | contains "14ecc30ad46600b984a77e89b26554b3bd3d8b1878e371c6709e08e9adb04e8a  APPROVAL_RECORD_7B_SIGNED.md"
  139  C67 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6466_stdout.txt | regex ^  .split.: .ho7b.,?$ | exactly 4
  140  C68 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6466_stdout.txt | regex ^  .store.: .full.,?$ | exactly 3
  141  C69 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6466_stdout.txt | regex ^  .version.: .cl131-ledger-1.,?$ | exactly 3
  142  C70 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6466_stdout.txt | 154 | contains "e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645"
  143  C71 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6466_stdout.txt | 191 | contains "2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381"
  144  C72 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6474_stdout.txt | regex ^  .tight.: 40,$ | exactly 1
  145  C73 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6474_stdout.txt | regex ^  .wide.: 264,$ | exactly 1
  146  C74 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6474_stdout.txt | regex ^  .tight_subset_wide.: true,$ | exactly 1
  147  C75 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6474_stdout.txt | regex ^  .wide_subset_windows.: true$ | exactly 1
  148  C76 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 668 | contains "'approval_sha256': APPROVAL_SHA256 if mode == 'real' else None"
  149  C77 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 359 | contains "h5_ok = receipt.get('h5_sha256') == REAL_RECEIPT_H5_SHA256 if real else receipt.get('h5_sha256') is None"
  150  C78 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 605 | contains "Path(config['denied_probe']).read_bytes()"
  151  C79 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 372 | contains "identity['mode'] != mode"
  152  C80 | line | T5\cl999_heldout_protected_build_prep\exec_glue\load_heldout.py | 193 | contains "need(lh['split'] == spec['split'] and lh['store'] == 'full'"
  153  C81 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 141 | contains "('heldout', 'real')"
  154  C82 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 295 | contains "split in OPEN_SPLITS"
  155  C83 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 310 | contains "spec['split'] not in allowed_splits"
  156  C84 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 498 | contains "spec['checkpoint_sha256'] != binding['inputs']['checkpoint_sha256']"
  157  C85 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 633 | contains "identity['f0_columns'] != model.f0_names"
  158  C86 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 332 | contains "missing = [role for role in PROTECTED_RECEIPT_ROLES if fields[role] not in protected]"
  159  C87 | line | T5\cl999_heldout_protected_build_prep\exec_glue\load_heldout.py | 186 | contains "window attributes and cache windows differ"
  160  C88 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 325 | contains "entry['handoff']['sha256'] != receipt['handoff_sha256']"
  161  C89 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 324 | contains "load_receipt(entry['receipt'], int(sid), config['handoff_mode'] == 'real')"
  162  C90 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 595 | contains "abi = restrict("
  163  C91 | line | T5\cl999_heldout_protected_build_prep\exec_glue\load_heldout.py | 218 | contains "window attributes grouping differs from the cache"
  164  C92 | line | T5\cl999_heldout_protected_build_prep\exec_glue\load_heldout.py | 175 | contains "need(spec['split'] in allowed_splits"
  165  C93 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 335 | contains "protected[fields['safe_keys_sha256']] != config['safe_keys']['sha256']"
  166  N01 | nocode | handoff copy record, input copies, r3 changes, real config, P3 readings, P4 branch table, deviations and hand-back for supplement 04
  167  ```

===== FILE cl999_heldout_protected_build_prep/exec_glue/REPORT_CL999A_SUPP01.md (whole file; sha256 803526c06c502aba575b261458fd6f77eaa40d0b09d17d4734d1ffddfa65e7fc) =====

    1  # CL999A 补充 01 报告：留出载入器、配置阶段拒绝、P1 第二版
    2  
    3  写于 2026-12-07，会话「留出套用连接」。回应 `SUPPLEMENT_01_CL999A.md`（66e8f4ee）[C01]，其回执末行 RESULT: PASS [C02]。补充（不取代）`REPORT_CL999A.md`（1dd84eb0）[C03]。交付后停下，等「留出线7b」。[N01]
    4  
    5  ## 0 结论
    6  
    7  - **驱动下一版** `apply_heldout_r2.py`，摘要 61dab67d [C04]。**新载入器** `load_heldout.py`，摘要 04643ffd [C05]。已绑模块一个没改。
    8  - **四条裁定都已实现，验收计划增补各行全部通过：**
    9    - 各行的违规情形全部被拒；
   10    - 计划摘要 9926007f [C06] 记于首次运行之前：记录时刻 00:40:19 [C07]，241 第一次调用 00:40:28 [C08]。
   11  - **载入器正对照通过。** 三个系统、47 个字段全部逐字节相同，裁定要求的决策时特征与 F0 前 20 列都在内；新结构上没有折字段 [C09][C10][C11]。
   12  - **载入器负对照：** 七种全部被拒 [C12]，对照总判 PASS [C13]。
   13  - **开发集演练：** 在新的一次性目录 r2 跑完，rc 0，合并位 1 [C14][C15]，覆盖 2,915/2,915。
   14  - **封存包比对：** 与 CL965 重试包逐字段比对通过 [C16]，与 r1 比对也通过 [C17]。三个系统的 npz 各 3,272 个数组，与两者逐字节相同；其余差异全在 P1 期的预期差异表里，表未改。
   15  - **P1 第二版：**
   16    - r2 轨迹零违规 [C18]；
   17    - 在 r1 已存轨迹上只复跑检查，零违规 [C19]；
   18    - P1 第一版在 r1 上的 FAIL 原样保留 [C20]，见第 3 节。
   19  - **未碰：** 任何留出输入，以及 243。
   20  
   21  ## 1 四条裁定怎么落实
   22  
   23  **裁定 1：载入器**
   24  
   25  `load_heldout.HeldoutInputs` 只调用已绑的这些函数，不读折文件，不读开发特征表，不编折：
   26  - `features_v1` 纯列函数：`window_features`、`mechanical_checks`、`hcv_window`、`ego_precheck`；
   27  - CL131 读取函数（路径守卫照旧）；
   28  - `cl162.core.Dev._hcv`（原样调用）；
   29  - `cl240_core.top1_xy`、`cl244_core.s0_summary`（与 `LabelFree` 用的一样）。
   30  
   31  城市只取自逐窗属性行；录制和车日由缓存给出，并与属性行交叉核对。真实模式在配置阶段核批准草稿（816d8a18）和已签记录（14ecc30a）的摘要。这一项的验收见 L3：P8 通过 [C21]，三种违规都被拒，进程级也被拒 [C22]。
   32  
   33  载入器正对照的证据是"读根不含特征表和折文件"：r2 正式演练的 Landlock 读根只有缓存和账本目录（`config_loader.json` 的 `read_roots`）。P1 v2 也证明，r2 轨迹里没有读打开落到读根之外 [C18]。
   34  
   35  **裁定 2：顺序**
   36  
   37  `load_config` 在打开任何输入之前依次核对：
   38  1. 配置摘要；
   39  2. 模式；
   40  3. 所列输入齐全；
   41  4. 路径；
   42  5. 批准摘要（只在真实模式）；
   43  6. 载入器规格（纯检查）；
   44  7. 每个所列文件的摘要（交接物只算摘要，不解码）；
   45  8. 公开回执对交接物和绑定的摘要；
   46  9. 受保护回执的字段。
   47  
   48  载入器自身由此前的 `verify_code` 按内嵌摘要核过。交接物要等该系统的载入器跑过之后才解码。
   49  
   50  进程级证据（P8，strace）：
   51  - **批准草稿摘要改一位：** rc 3，三份交接物打开次数都是 0，缓存、账本、参照资产目录下零次打开；
   52  - **交接物摘要改一位：** rc 3，每份交接物只打开一次（算摘要），缓存、账本目录零次打开 [C22]。
   53  
   54  **裁定 3：回执**
   55  
   56  字段名由配置项 `protected_receipt_fields` 给出，三个角色（`safe_keys_sha256`、`coverage`、`source`）必须给全，回执里按名取，缺字段即拒，驱动不自定字段名。安全键格式仍是 `protected_eligibility.py`（ecf79acd）的格式 [C23]。
   57  
   58  演练用的字段名就是 P1 期替身回执里的名字。CL999B 生产脚本定名后，只需改配置，不改驱动。
   59  
   60  **裁定 4：P1**
   61  
   62  按方案 A 写了第二版检查：
   63  - 代码根下的文件按绑定摘要表逐路径精确比对；
   64  - 其余路径（含解释器环境）只做片段检查，片段只用派发写的那些：`truth`、`真值`、`sealed`、`封存`、`confirmation`、`judgement`（派发约束 3），加 `.h5`（派发约束 1「不读留出场景或 H5」）；
   65  - scenarionet 的两个文件（`.pth` 与编辑安装查找器）读到了，也做了片段检查，没有命中 [C18]。
   66  
   67  ## 2 验收计划增补的结果
   68  
   69  | 行 | 结果 | 证据 |
   70  | --- | --- | --- |
   71  | L1 正对照 | PASS。三个系统各 47 个字段都相等。耗时：`LabelFree` 238–309 s，`HeldoutInputs` 30–160 s | [C09][C10][C11] |
   72  | L2 负对照（七种） | 全部以 `HeldoutRefused` 被拒 | [C12] |
   73  | L3 批准摘要 | 真实替身配置通过；草稿改一位、已签副本改一字节、缺批准项，三种都被拒 | [C21] |
   74  | L4 前提顺序 | 配置层四种违规都被拒；进程级两次都是 rc 3，打开次数如第 1 节所述 | [C21][C22] |
   75  | L5 回执按名 | 映射到不存在的字段名、映射缺角色，两种都被拒；正式演练 rc 0 | [C21][C14] |
   76  | P0 | 35 个文件（34 个绑定模块加驱动）全部相符；载入器翻转一位、多一个 `numpy.py`，两种都被拒 | [C24][C25] |
   77  | P1 v2（r2） | 零违规，拒绝探针一次 `EACCES`；三种植入都被检出；配置加 `.h5` 读根被拒 | [C18] |
   78  | P1 v2（r1 轨迹，只复跑检查） | 零违规；三种植入都被检出 | [C19] |
   79  | P2 | PASS | [C26] |
   80  | P3 与流拒绝 | PASS；流拒绝时 rc 3，标准输出 0 字节，零次打开输入 | [C27][C28] |
   81  | P4 | PASS | [C29] |
   82  | P5 | PASS；在载入器副本里植入 `import postlabel`，被检出 | [C30] |
   83  | R 比对 | 两组都是 `COMPARE02 PASS`。拒绝情形：第一次失败（自身工具缺陷，见第 3 节），改为 `cmpneg_02` 后通过，植入的数组与 `system` 值都被点名 | [C16][C17][C31] |
   84  
   85  落盘时（P0 之前），三份 r1 替身按原法重建，与 r1 逐字节相同 [C32]。
   86  
   87  ## 3 自身工具问题与偏离
   88  
   89  1. **P1 第一版在 r1 上 FAIL**（自查片段 `label` 命中 `prelabel.py`）[C20]。按裁定 4 不改它，结果保留；第二版是新文件里的新检查。
   90  2. **`acceptance_checks_02.py cmpneg` 第一次运行失败**（#6201 末尾 `exit 1`）[C33]。原因：比较器 `compare_packages_02.main` 里调用了 `sys.stdout.reconfigure`，被我在 StringIO 重定向下调用就报 AttributeError。这是检查工具自身的缺陷，与被验代码和期望值无关。处理：新写 `tools/cmpneg_02.py`（1308d897）[C34]，植入方式和期望结果都不变，改为把比较器当独立进程调用。在新目录 `checks/cmp_plant_02` 里跑，PASS [C31]。旧检查与它的失败输出都保留。
   91  3. **两次越界操作，均如实记下：**
   92     - 一次手误，起了一个空的交互式 python：heredoc 里没有代码，什么也没执行；
   93     - 一次用 `python -c` 汇总已存的比较输出：这违反了"检查一律写成脚本"的规矩。已改为 `tools/summarize_compare.py`（de90522f）[C35]，在同一份已存输出上重跑，数字相同。
   94  4. **工程处理：**
   95     - 先跑载入器对照，通过后才启动驱动，以免载入器有错白跑一次演练；
   96     - P8、流拒绝和 r1 轨迹的复跑放在启动前（只跑到配置阶段）；
   97     - 两个等待脚本是手写的，等待上限及其依据写在脚本头 [C36][C37]。
   98  
   99  ## 4 需要裁定或对齐的事项
  100  
  101  1. **城市来源与属性文件字段名。** 载入器读 `window_id`、`recording_id`、`vehicle_day`、`city` 四列，列名取自已绑逐窗清单模板（f4f7f0f5）。有 `model` 列时只取 autobot 行。留出侧这份文件由谁产出、列名是否就这四个，要等 CL999B 交付后对齐（裁定 3 已说由审核方对齐）。
  102  2. **留出库路径命名。** 以下两处守卫都会拒绝留出库路径里含相应片段的情况：
  103     - CL131 的 `guard_path`：任一路径段为 `confirmation` 或 `sealed\d*`；
  104     - 驱动所列输入的禁用片段（`label`、`scenario`、`sealed`、`confirmation` 等）。
  105  
  106     留出缓存和账本的目录名需要避开这些片段，否则真实运行会在配置阶段或读取时被拒。已绑模块不改；是否调整驱动的片段表，请裁定。
  107  3. **授权 split 名。** 真实模式的 split 名取自配置项 `authorized_split`：不能是 `dev`、`train`、`synthetic`，并且必须与留出缓存和账本表头里的 split 一致。CL131 缓存 CLI 只认 `dev`、`train`、`synthetic`，因此留出缓存的 split 名怎么产生，属于构建侧的事项。
  108  4. **配置阶段读交接物的字节。** 裁定 2 写的是"只核摘要"。驱动在配置阶段读出三份真实交接物的字节来算摘要，但不解码。如果算摘要也只能放到前提全部核过之后，请指出。
  109  5. **提交检查。** 本报告附了 claims 段，我用自己写的预检（`tools/claims_precheck.py`）核过每一行。但 commit_gate v6 在哪里、怎么运行，我不知道，也没有去搜，所以报告旁暂时没有 CLAIMS 回执。请告知 commit_gate v6 的位置，或由审核方代跑。
  110  
  111  ## 5 SSH 调用（都经包装器，每次先 `nvidia-smi` 与 `free -g`）
  112  
  113  | # | 内容 | 结果 |
  114  | --- | --- | --- |
  115  | 6187、6188 | 只读探查（冻结副本、缓存与账本布局） | rc 0 |
  116  | 6190 | r2 落盘与 P0 | rc 0 [C38] |
  117  | 6191 | 载入器对照，后台启动 | rc 0 |
  118  | 6192 | P8、流拒绝、r1 轨迹的 P1 v2 | rc 0 [C39] |
  119  | 6193 | 等载入器对照结束（上限 40 min） | rc 0 |
  120  | 6197 | 驱动演练，后台启动 | rc 0 [C40] |
  121  | 6198 | 等演练结束（上限 40 min） | rc 0 |
  122  | 6201 | 运行后检查与比对 | rc 0（其中 cmpneg 失败）[C41] |
  123  | 6203 | `cmpneg_02` | rc 0 [C42] |
  124  
  125  其间的 #6189、6194–6196、6199、6200、6202 不是本任务的调用：#6189、6202 属于 CL829，#6194–6196 属于 CL999B，其余没有打开。
  126  
  127  241 上的写入都在 `/home/thsxw/cl999_glue_rehearsal/r2` 内。r1 只读了已存轨迹，没有写入。没有用 sudo，没有碰别人的进程。
  128  
  129  ## 6 文件
  130  
  131  - **被验代码：**
  132    - `apply_heldout_r2.py`
  133    - `load_heldout.py`
  134  - **计划与说明：**
  135    - `ACCEPTANCE_PLAN_CL999A_SUPP01.md`
  136    - `WALKTHROUGH_CL999A_SUPP01.md`（444bd173）[C43]
  137    - `records/PLAN_SUPP01_SHA256.txt`
  138  - **检查工具：**
  139    - `tools/acceptance_checks_02.py`（a5b18b13）[C44]
  140    - `tools/loader_controls.py`（af76f5db）[C45]
  141    - `tools/cmpneg_02.py`
  142    - `tools/prep_rehearsal_inputs_02.py`
  143    - `tools/make_launch_02.py`
  144    - `tools/claims_precheck.py`
  145    - `tools/summarize_compare.py`
  146    - `tools/syntax_check_03.py`、`_04.py`
  147  - **241 脚本：** `launch/r2_a`–`r2_i`（摘要写在 `SHA256SUMS_CL999A_SUPP01.txt`）。
  148  - **记录：** `records/ssh_<n>_stdout.txt` 与 `meta.json`，覆盖上表每一次调用；`records/step0_supp01_local.txt`。
  149  
  150  P1 期的文件一个没改。
  151  
  152  ```claims
  153  C01 | sha | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_01_CL999A.md | 66e8f4eea71304ed06e79f684a3695f67ce064a0136eef820921743376586e4f
  154  C02 | output | T5\cl999_heldout_protected_build_prep\CLAIMS_SUPPLEMENT_01_CL999A.txt | regex ^RESULT: PASS$ | exactly 1
  155  C03 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\REPORT_CL999A.md | 1dd84eb0d1d4b4da92f09cd69e67e8a2a988ee93c85d67a02b27d63d2183bf8a
  156  C04 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r2.py | 61dab67dd90bac715e0ed10ad79032fb49f1fd8eb52946b9830063a2cf56c596
  157  C05 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\load_heldout.py | 04643ffdaae1e3637211c5c50b425969020e9542f7ab95dc3ca5f45a663a5300
  158  C06 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\ACCEPTANCE_PLAN_CL999A_SUPP01.md | 9926007fb58537593c4b8d41f84013095f174f1b531e8dedc80fcb7bed8dfd5c
  159  C07 | line | T5\cl999_heldout_protected_build_prep\exec_glue\records\PLAN_SUPP01_SHA256.txt | 17 | contains "recorded 2026-12-07T00:40:19+0800 before the first run"
  160  C08 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6190_10.4.42.241\meta.json | 4 | contains "2026-12-07T00:40:28+08:00"
  161  C09 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6193_10.4.42.241\stdout.txt | regex "positive": "PASS", "required_by_ruling_all_identical": true, .*"system": "20261006", "unequal": \[\] | exactly 1
  162  C10 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6193_10.4.42.241\stdout.txt | regex "positive": "PASS", "required_by_ruling_all_identical": true, .*"system": "20261007", "unequal": \[\] | exactly 1
  163  C11 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6193_10.4.42.241\stdout.txt | regex "positive": "PASS", "required_by_ruling_all_identical": true, .*"system": "20261008", "unequal": \[\] | exactly 1
  164  C12 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6193_10.4.42.241\stdout.txt | 12 | contains "{"all_refused": true"
  165  C13 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6193_10.4.42.241\stdout.txt | 13 | contains "LOADER_CONTROLS PASS"
  166  C14 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6198_10.4.42.241\stdout.txt | 10 | contains "RC: 0"
  167  C15 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6198_10.4.42.241\stdout.txt | 12 | contains ""expected_rows":2915,"missing":0,"observed_duplicates":0,"observed_rows":2915,"unexpected":0},"exit_status":0,"merged_bit":1"
  168  C16 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6201_10.4.42.241\stdout.txt | 27 | contains "COMPARE02 PASS"
  169  C17 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6201_10.4.42.241\stdout.txt | 38 | contains "COMPARE02 PASS"
  170  C18 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6201_10.4.42.241\stdout.txt | 7 | contains "CHECK p1v2 PASS"
  171  C19 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6192_10.4.42.241\stdout.txt | 12 | contains "CHECK p1v2 PASS"
  172  C20 | line | T5\cl999_heldout_protected_build_prep\exec_glue\records\ssh_6176_stdout.txt | 7 | contains "CHECK p1 FAIL"
  173  C21 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6192_10.4.42.241\stdout.txt | 7 | contains "CHECK p8 PASS"
  174  C22 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6192_10.4.42.241\stdout.txt | regex "approval_draft_digest_one_hex": \{"error_last_line": "Refused: approval draft digest is not the signed 816d8a18", "handoff_open_counts": \{[^}]*bin": 0, [^}]*bin": 0, [^}]*bin": 0\}, "opens_under_store_or_asset_dirs": \[\] | exactly 1
  175  C23 | sha | T5\cl965_heldout7b_apply_entry\exec2\protected_eligibility.py | ecf79acd8b19a201a417cc59d4c33a97ff8d441f27e4eac84aee097ecd64424e
  176  C24 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6190_10.4.42.241\stdout.txt | 52 | contains "code files: 35 (expected 35)"
  177  C25 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6190_10.4.42.241\stdout.txt | 58 | contains "CHECK p0 PASS"
  178  C26 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6201_10.4.42.241\stdout.txt | 9 | contains "CHECK p2 PASS"
  179  C27 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6201_10.4.42.241\stdout.txt | 11 | contains "CHECK p3 PASS"
  180  C28 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6192_10.4.42.241\stdout.txt | 9 | contains "CHECK stream PASS"
  181  C29 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6201_10.4.42.241\stdout.txt | 13 | contains "CHECK p4 PASS"
  182  C30 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6201_10.4.42.241\stdout.txt | 15 | contains "CHECK p5 PASS"
  183  C31 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6203_10.4.42.241\stdout.txt | 8 | contains "CHECK cmpneg_02 PASS"
  184  C32 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6190_10.4.42.241\stdout.txt | regex ^same as r1: | exactly 3
  185  C33 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6201_10.4.42.241\stdout.txt | 16 | contains "exit 1"
  186  C34 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\tools\cmpneg_02.py | 1308d897b0a64709bdace8127f2f3e9ef6c940db2e315b6315e243d711502a5c
  187  C35 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\tools\summarize_compare.py | de90522f3f440879a14ac884e1b21fbb878009e3704b6c08f7afc2563020300b
  188  C36 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\launch\r2_g_wait_controls_241.sh | f5df8fd76969e299d8f0820e8d3f8d0ac02b474208ab3083d75420018f42709d
  189  C37 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\launch\r2_h_wait_run_241.sh | 72dcc57555660f3b7bc934294220b4a7c98f52262566ec32b7f0ba310d470f6b
  190  C38 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6190_10.4.42.241\meta.json | 5 | contains "f401a2ab7f34ff911362ab7fc5e4462d4d19251b612cb74f3e573cafbd215a11"
  191  C39 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6192_10.4.42.241\meta.json | 5 | contains "48c6d490d20c22699bd5a7abaeefdc7d1fddfa99cceb3e6659e727663af4d8df"
  192  C40 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6197_10.4.42.241\meta.json | 5 | contains "33ad7c2f8b3d3160009729bdb41edc6cbfb6db7c129df376da9dcea6f155567e"
  193  C41 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6201_10.4.42.241\meta.json | 5 | contains "41dc328a808a4d13ad39225ce908dbf4e6c66c0fd99cac0889d5c43fa5dbce69"
  194  C42 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6203_10.4.42.241\meta.json | 5 | contains "6f83a9947b5c7ef5e15bad7b80f27a517eeebaad223a8c4dcce934574ed055df"
  195  C43 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\WALKTHROUGH_CL999A_SUPP01.md | 444bd1736c89e85b56ecdbc5c8a3925112beb4ba4fcb6dd2d1a51469c3abe7c4
  196  C44 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\tools\acceptance_checks_02.py | a5b18b134348068d5338cd13dff405b93c032365da027ae1e3e746b3626a5754
  197  C45 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\tools\loader_controls.py | af76f5db7af1ed65db664a7b40480d4c27e3cd0ff3d16d126503b8f32251723e
  198  N01 | nocode | executor report: outcome, how each ruling is implemented, acceptance rows, own-tool failures and slips, items for ruling, SSH list and file list
  199  ```

===== FILE cl965_heldout7b_apply_entry/exec/prejoin.py (whole file; sha256 48fb4c1fbadd5172b0792796f4836a63ce814f29bbf1de6821ace1dafdfa68d4) =====

    1  """Stage 1 private outputs and frozen CL949 prelabel invocation."""
    2  
    3  import json
    4  import math
    5  import os
    6  from collections import Counter
    7  from datetime import datetime, timezone
    8  
    9  import numpy as np
   10  
   11  from handoff import digest
   12  
   13  
   14  def windows_for(batch, windows_type):
   15      day_recording = list(zip(zip(batch.city, batch.day), batch.recording))
   16      windows_per_recording = Counter(day_recording)
   17      recordings_per_day = Counter(day for day, _ in windows_per_recording)
   18      denominator = np.array([len(recordings_per_day) * recordings_per_day[day] * windows_per_recording[day, rec]
   19                              for day, rec in day_recording], dtype=np.float64)
   20      return windows_type(batch.keys, 1.0 / denominator, batch.recording, batch.day, batch.city, batch.vehicle, batch.date)
   21  
   22  
   23  def write_package(path, body):
   24      arrays = {}
   25  
   26      def encode(value):
   27          if isinstance(value, np.ndarray):
   28              key = f'a{len(arrays)}'
   29              arrays[key] = value
   30              return {'array': key}
   31          if isinstance(value, np.generic):
   32              return encode(value.item())
   33          if isinstance(value, float) and not math.isfinite(value):
   34              return {'float': value.hex()}
   35          if isinstance(value, (tuple, list)):
   36              return [encode(entry) for entry in value]
   37          if isinstance(value, dict):
   38              return {key: encode(entry) for key, entry in value.items()}
   39          return value
   40  
   41      metadata = json.dumps(encode(body), ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False)
   42      arrays['metadata'] = np.frombuffer(metadata.encode('utf-8'), dtype=np.uint8)
   43      with path.open('xb') as destination:
   44          np.savez(destination, **arrays)
   45      return digest(path.read_bytes())
   46  
   47  
   48  def validate_m2(actions):
   49      m2 = actions['M2']
   50      if m2['map_sha256'] != digest(m2['mapping'].astype('<i8', copy=False).tobytes()):
   51          raise ValueError('M2 original-index digest mismatch')
   52  
   53  
   54  def stage(batch, eligibility, exposure, systems, root, code_digests, prelabel, windows_type):
   55      """Write the rehearsal package; return only the joint prelabel bit."""
   56      if tuple(eligibility['keys']) != batch.keys or not eligibility['coverage_digest']:
   57          raise ValueError('common eligible keys and producer coverage receipt differ')
   58      if not all(name in exposure for name in ('daily_flags', 'tight_hit_keys', 'wide_hit_keys', 'pipeline_sha256')):
   59          raise ValueError('exposure binding is incomplete')
   60      if not set(exposure['tight_hit_keys']) <= set(exposure['wide_hit_keys']) <= set(batch.keys):
   61          raise ValueError('exposure keys are inconsistent with the common universe')
   62      windows = windows_for(batch, windows_type)
   63      day_keys = set(zip(batch.city, batch.day))
   64      if {tuple(flags['day']) for flags in exposure['daily_flags']} != day_keys:
   65          raise ValueError('exposure day coverage')
   66      common = {'schema': 'cl965-stage1-rehearsal-v1', 'keys': batch.keys, 'alpha': windows.alpha,
   67                'recording': batch.recording, 'day': batch.day, 'vehicle': batch.vehicle,
   68                'city': batch.city, 'date': batch.date, 'eligibility': eligibility, 'exposure': exposure,
   69                'codes': code_digests}
   70      manifest = {'common.npz': write_package(root / 'common.npz', common)}
   71      inputs = {}
   72      for system, entry in systems.items():
   73          validate_m2(entry['actions'])
   74          file = f'system_{system}.npz'
   75          manifest[file] = write_package(root / file, {name: entry[name] for name in ('actions', 'bindings', 'action_identity')})
   76          inputs[system] = (windows, entry['bindings']['ledger'], entry['displacement'])
   77      output = root / 'displacement'
   78      output.mkdir(mode=0o700)
   79      passed = prelabel.seal_prelabel(inputs, output, code_digests)
   80      checks = {}
   81      for system in systems:
   82          body = json.loads((output / f'{system}.json').read_bytes())
   83          checks[str(system)] = ('input_failure' if 'input_failure' in body['checks'] else
   84                                 'pass' if all(body['checks'].values()) else 'check_failure')
   85      manifest['displacement/sha256.json'] = digest((output / 'sha256.json').read_bytes())
   86      index = {'artifacts': manifest, 'prelabel_status': checks, 'rehearsal_passed': passed,
   87               'staged_utc': datetime.now(timezone.utc).isoformat(timespec='seconds')}
   88      with (root / 'package.json').open('x', encoding='utf-8') as handle:
   89          json.dump(index, handle, sort_keys=True, separators=(',', ':'))
   90      return passed

===== FILE cl965_heldout7b_apply_entry/exec/read_isolation_retry.py (whole file; sha256 3a4cc47728de39d0a45169882d4fb46a4632d3028baf03f7c0e7aa806b2a1c2e) =====

    1  """Linux filesystem access boundary for CL965's deciding process."""
    2  
    3  import ctypes
    4  import os
    5  import platform
    6  import resource
    7  import stat
    8  
    9  
   10  READ_FILE, READ_DIR = 1 << 2, 1 << 3
   11  WRITE_FILE, MAKE_REG, MAKE_DIR = 1 << 1, 1 << 8, 1 << 7
   12  REMOVE_FILE = 1 << 5
   13  READ = READ_FILE | READ_DIR
   14  WRITE = WRITE_FILE | MAKE_REG | MAKE_DIR
   15  
   16  
   17  class Ruleset(ctypes.Structure):
   18      _fields_ = [('handled_access_fs', ctypes.c_uint64)]
   19  
   20  
   21  class PathRule(ctypes.Structure):
   22      _pack_ = 1
   23      _fields_ = [('allowed_access', ctypes.c_uint64), ('parent_fd', ctypes.c_int32)]
   24  
   25  
   26  def restrict(read_roots, private_destination, runtime_scratch):
   27      if platform.system() != 'Linux' or platform.machine() not in ('x86_64', 'aarch64'):
   28          raise OSError('landlock unavailable on this platform')
   29      libc = ctypes.CDLL(None, use_errno=True)
   30  
   31      def checked(code):
   32          if code == -1:
   33              raise OSError(ctypes.get_errno(), 'landlock')
   34          return code
   35  
   36      # Drop inherited descriptors before the ruleset is built. Only standard streams remain.
   37      limit, _ = resource.getrlimit(resource.RLIMIT_NOFILE)
   38      os.closerange(3, limit)
   39      abi = checked(libc.syscall(444, None, 0, 1))
   40      if abi < 3:
   41          raise OSError('landlock ABI 3 required')
   42      rules = Ruleset((1 << 15) - 1)
   43      rules_fd = checked(libc.syscall(444, ctypes.byref(rules), ctypes.sizeof(rules), 0))
   44      try:
   45          destinations = [(private_destination, READ | WRITE), (runtime_scratch, READ | WRITE | REMOVE_FILE)]
   46          for path, rights in [*((path, READ) for path in read_roots), *destinations]:
   47              path_fd = os.open(path, os.O_CLOEXEC | os.O_PATH)
   48              try:
   49                  if not stat.S_ISDIR(os.fstat(path_fd).st_mode):
   50                      rights &= READ_FILE | WRITE_FILE
   51                  rule = PathRule(rights, path_fd)
   52                  checked(libc.syscall(445, rules_fd, 1, ctypes.byref(rule), 0))
   53              finally:
   54                  os.close(path_fd)
   55          checked(libc.prctl(38, 1, 0, 0, 0))  # PR_SET_NO_NEW_PRIVS
   56          checked(libc.syscall(446, rules_fd, 0))
   57      finally:
   58          os.close(rules_fd)
   59      return abi

===== FILE cl949_heldout_v1_1_scripts/exec_r2/prelabel.py (whole file; sha256 0bfe9ee2b4f6718274c8e59025fc780ffbac74933442b7b42d8838be8b6cbdb1) =====

    1  """M2 and M3: write the private package and return a single public bit."""
    2  
    3  import hashlib
    4  import json
    5  import math
    6  from collections import Counter
    7  from pathlib import Path
    8  
    9  import numpy as np
   10  
   11  from displacement import SYSTEMS, TOL, _geometry
   12  
   13  
   14  WEIGHT_RTOL = 1e-12
   15  
   16  
   17  def _weight_check(windows):
   18      # Same day and recording identities as Windows.series.
   19      identities = list(zip(zip(windows.city, windows.day), windows.recording))
   20      windows_per_recording = Counter(identities)
   21      recordings_per_day = Counter(day for day, _ in windows_per_recording)
   22      expected = np.array([1.0 / (len(recordings_per_day) * recordings_per_day[day] * windows_per_recording[day, rec])
   23                           for day, rec in identities], dtype=np.float64)
   24      given = np.asarray(windows.alpha, dtype=np.float64)
   25      if given.shape != expected.shape:
   26          return {'passed': False, 'rtol': WEIGHT_RTOL, 'observed_shape': given.shape, 'expected_shape': expected.shape}
   27      relative = np.abs(given - expected) / expected
   28      mismatch = np.flatnonzero(~(relative <= WEIGHT_RTOL))
   29      return {'passed': len(mismatch) == 0, 'rtol': WEIGHT_RTOL,
   30              'mismatches': [{'window_key': windows.keys[i], 'observed': given[i], 'expected': expected[i],
   31                              'relative_error': relative[i]} for i in mismatch]}
   32  
   33  
   34  def placebo_groups(windows, acted, size, system):
   35      seed = [20261204, 914, SYSTEMS.index(system) + 1]
   36      available = sorted(np.flatnonzero(acted), key=lambda i: windows.keys[i].encode('utf-8'))
   37      rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence(seed)))
   38      groups = [np.sort(rng.choice(available, size=size, replace=False)).tolist() for _ in range(200)]
   39      return seed, groups
   40  
   41  
   42  def group_check(geometry, acted):
   43      if not acted.any():
   44          return True
   45      expected_cut = float(np.quantile(geometry['distance'][acted], .80))
   46      expected = acted & (geometry['distance'] > expected_cut)
   47      return (geometry['cut'] == expected_cut and np.array_equal(geometry['members'], expected)
   48              and (not expected.any() or geometry['sigma'] >= geometry['pi']))
   49  
   50  
   51  def placebo_check(groups, acted, size):
   52      available = set(np.flatnonzero(acted))
   53      return len(groups) == 200 and all(len(g) == size and len(set(g)) == size and set(g) <= available for g in groups)
   54  
   55  
   56  def check_prelabel(windows, payload, system, seed, groups):
   57      a = payload['acted']
   58      if not a.any():
   59          return {'1': True, '2': True, '3': True}
   60      d1, d2 = payload['first'], payload['second']
   61      h = a & ~payload['n6_acted']
   62      size = int(d1['members'].sum())
   63      expected_seed, expected_members = placebo_groups(windows, a, size, system)
   64      return {'1': group_check(d1, a) and group_check(d2, a),
   65              '2': bool((np.abs(d2['distance'][h] - d1['distance'][h]) <= TOL).all()),
   66              '3': placebo_check(groups, a, size) and seed == expected_seed and groups == expected_members}
   67  
   68  
   69  def _json(value):
   70      if isinstance(value, np.ndarray):
   71          return _json(value.tolist())
   72      if isinstance(value, np.generic):
   73          return _json(value.item())
   74      if isinstance(value, float) and not math.isfinite(value):
   75          return None
   76      if isinstance(value, (list, tuple)):
   77          return [_json(entry) for entry in value]
   78      if isinstance(value, dict):
   79          return {str(k): _json(v) for k, v in value.items()}
   80      return value
   81  
   82  
   83  def _write(path, value):
   84      data = (json.dumps(_json(value), separators=(',', ':'), sort_keys=True, ensure_ascii=False, allow_nan=False) + '\n').encode('utf-8')
   85      with path.open('xb') as out:
   86          out.write(data)
   87      return hashlib.sha256(data).hexdigest()
   88  
   89  
   90  def seal_prelabel(system_inputs, output_dir, code_digests):
   91      """Private directory is provided by the authorized caller; normal return is a single bool."""
   92      passed = True
   93      destination = Path(output_dir)
   94      manifest = {}
   95      for system in SYSTEMS:
   96          windows, ledger_digests, arrays = system_inputs[system]
   97          weights = None
   98          try:
   99              weights = _weight_check(windows)
  100              if not weights['passed']:
  101                  raise ValueError('alpha differs from the three-level weights implied by the mapping')
  102              computed = _geometry(windows, **arrays)
  103              seed, groups = placebo_groups(windows, computed['acted'], int(computed['first']['members'].sum()), system)
  104              checks = check_prelabel(windows, computed, system, seed, groups)
  105              body = {**computed, 'placebo_seed': seed, 'placebo_members': groups, 'checks': checks}
  106              passed = passed and all(checks.values())
  107          except (ValueError, TypeError, IndexError, KeyError) as exc:
  108              body = {'checks': {'input_failure': str(exc)}}
  109              passed = False
  110          body.update(system=system, keys=windows.keys, alpha=windows.alpha, ledger_digests=ledger_digests, weight_check=weights,
  111                      mapping=list(zip(windows.keys, windows.recording, windows.day, windows.city, windows.vehicle, windows.date)),
  112                      weight_counts=windows.binding(), code_digests=code_digests)
  113          name = f'{system}.json'
  114          manifest[name] = _write(destination / name, body)
  115      _write(destination / 'sha256.json', manifest)
  116      return bool(passed)
  117  
  118  
  119  def read_after_connection(system, directory, windows, ledger_digests):
  120      """Read and verify the private package at the caller's sole authorized post-connection stage."""
  121      root = Path(directory)
  122      manifest = json.loads((root / 'sha256.json').read_bytes())
  123      name = f'{system}.json'
  124      data = (root / name).read_bytes()
  125      if hashlib.sha256(data).hexdigest() != manifest[name]:
  126          raise ValueError('sealed payload digest mismatch')
  127      body = json.loads(data)
  128      mapping = [list(row) for row in zip(windows.keys, windows.recording, windows.day, windows.city, windows.vehicle, windows.date)]
  129      if (body['system'] != system or body['mapping'] != mapping or body['keys'] != list(windows.keys)
  130              or body['ledger_digests'] != ledger_digests or not np.array_equal(windows.alpha, body['alpha'])
  131              or body['checks'] != {'1': True, '2': True, '3': True}):
  132          raise ValueError('sealed payload does not match the connected window identity')
  133      for k in ('acted', 'n6_acted', 'top1_change', 'nearest_change'):
  134          body[k] = np.array(body[k], dtype=bool)
  135      for group in ('first', 'second'):
  136          body[group]['distance'] = np.array(body[group]['distance'], dtype=np.float64)
  137          body[group]['members'] = np.array(body[group]['members'], dtype=bool)
  138      return body

===== FILE cl943_keyan2_heldout_v1_1_freeze/HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md (lines 83-121; sha256 d6cd8d7debd80ce3bbb4ac6a8cae22d60bd281cae6ec3247beba1d1086d17052) =====

   83  ## 6 核对
   84  
   85  接入标签之前，在留出集封存的动作上做并封存结果：[N02]
   86  
   87  1. 分组方向：每个系统两个组非空时，组内位移的最小值严格大于分点，A 内其余窗的位移不大于分点，σ 不小于 π。应失败的情形：把大位移组错取成同样大小的小位移组。[N02]
   88  2. N6 不出手的窗里 D″ 与 D′ 相差不超过 1e-9 mm。应失败的情形：把 N6 的步长加到了 S 的输出上。[N02]
   89  3. 安慰剂的假组：在 A 内按封存的随机数无放回等概率抽与 G′ 同样大小的假组 200 次，成员封存。[N02]
   90  
   91  对第 1 至 3 项的增补：两种位移各自在 A 上独立求分点并核对全部成员是否恰等于严格高于分点的窗口，非空组再核对 σ≥π；空组也核验无一窗超过分点。第 2 项的负例是在 A 内 N6 弃权窗违规施用非零步并使两距离不同。每系统按冻结窗口键的 UTF-8 字节序排列 A，以 PCG64(SeedSequence([20261204,914,系统序号])) 独立生成 200 次等概率不放回子集，系统序号按冻结三系统顺序取 1、2、3，各次之间允许重复。[N02]
   92  
   93  标签之前三项核对的处置：三项的明细与假组成员只封存、不展示；接入标签之前可读的是一个合并的通过或失败位，它列入 7b 所绑定的无标签套用入口的日志边界 [C47]。出手集合为空时三项按无可核对记通过。失败时停下报告，不接标签，不展示明细；排查限于合成数据与 dev 已存产物，确需查看留出明细时由负责人裁定。失败位本身说明至少一个系统的 S 有出手，这一点记入披露 [C32]。[N02]
   94  
   95  接入标签之后：[N02]
   96  
   97  4. 锚点：x′ 与 x 在全集上的均值与聚类带，和冻结件已登记的 S − C-med 与 S − N6 的点值与聚类带相差不超过 1e-9 mm。对每系统及共同支持均值，先逐日按城市、车日键比较完整签名与两个既有对比的配对日贡献（绝对差 ≤10⁻⁹ mm）；签名错位按 4.2 完整性失败。用既有目录该签名的原束复算锚点，核对可用状态及可用日级端点；若另以新批合法束展示日级带，仅当束摘要相同时要求端点一致。聚类带独立核对可用状态及可用端点；同一原因的统计缺带按原规则报告。锚点和安慰剂均不增加或推进两个登记目录的随机流。应失败的情形：把三级权重换成窗口等权。[C03][N02]
   98  5. 第 2 节第 5 项两条约束的违反数为零。应失败的情形：所选动作的行号错一位。[N02]
   99  6. 安慰剂：对第 3 项的每个假组重算份额与 V′，只算日级带，报带不含零的比例；它是描述，不设通过线。[N02] 每系统各假组在重抽中固定，份额用同一系统 A 的加权 D′ 总和作分母，复用核实签名的全集日级索引束；列抽样次数、有限可报告带数及其中不含零的比例，分母为零记 NA。只作描述。[N02]
  100  7. 算式：逐系统 V′ 等于 G′ 对 x′ 的贡献减 σ′ 乘 S − C-med 的系统点值，V″ 等于 G″ 对 x 的贡献减 σ″ 乘 C_x，V 等于 G′ 对 x 的贡献减 σ′ 乘 C_x，相差不超过 1e-9 mm。应失败的情形：把 σ′ 用到了 V″ 上。[N02]
  101  
  102  7b 之前：脚本定稿并记摘要，七项全部跑通。第一种位移一路在 dev 的已存结果上跑（未修正基线的 S-PI-med，已有交付可对 [C21]）。第二种位移不在已交付的那份 dev 结果里，用替身数据跑：替身里要有 N6 出手与不出手两类窗、与 S 输出不同的 N6 输出，以及由合成的标签算出的增量，使第 2、5、7 三项各有一个通过的情形和一个被检出的情形。dev 上的演练限于重用已交付的未修正基线产物与合成数据，不为此在 dev 上重跑选择或 N6，也不构成在修正后基线上做新 dev 比较的豁免。[N02]
  103  
  104  ## 7 版本
  105  
  106  冻结件写“修改另发新版本、保留修订日志” [C22]。本补充与原冻结正文组成留出登记 v1.1；保留 v1.0 原件。v1.1 的版本页逐项记录新增描述量、三项双带扩围及标签前封存项，固定 v1.0 与本补充的完整摘要；独立复审并冻结、打时间戳后，7b 引用 v1.1 版本页及其完整摘要并核对两个组成文件。[N02]
  107  
  108  ## 8 不登记的量
  109  
  110  过半量；按收益幅度造的参照；按窗数份额的富集量；S_proj；以“S 与 N6 至少一方出手的窗”为总体的超比例量。[N02]
  111  
  112  ## 9 披露
  113  
  114  1. 五分之一分组、两种位移与超比例量这个统计量，是看过 nuPlan dev 的探索性结果之后选的：未修正基线、S-PI-med、三系统平均，位移最高的五分之一占位移份额 60.7%、承载收益 71.6%（组贡献 6.376 mm 除以出手贡献 8.899 mm），超出部分 0.946 mm，名义 98.75% 日级带 0.110 至 1.781；S-PI-mean 的带含零 [C33]；第三个系统的点值为 −0.019 mm，带 −1.114 至 1.076 [C26][C27][C28][C29][C30][C31][C34][C35][C36]。实测值与带端点取自执行方原始报告；收益份额由组贡献除以出手贡献得到，带的名义水平按登记，端点向外取整。修正后基线上，dev 已有的是 S 的整体增量读数（S − C-med、S − N6 等 [C49]）；这组位移份额的量，统筹没有找到它在修正后基线上的 dev 读数，也没有穷举全部 dev 产物。[N03]
  115  2. 第二种位移在 WOMD 补充说明 05 里没有登记（那里读取后不能重建）；留出集上它能在标签之前算出，所以在这里登记。V 是为与 WOMD 对照而保留的点值。[N02]
  116  3. S 不出手而 N6 出手的窗不在本补充的总体里；这些窗对已登记的 S − N6 有贡献，本补充不对它们作分解。[N02]
  117  4. 留出集的合格车日数在登记时未知，分辨力不能事先给定。[N02]
  118  5. 英文句子没有在登记时固定（负责人 12-05 00:00 的决定）；登记固定的是中文含义、判读规则与门槛。[N02]
  119  6. 标签之前三项核对的合并位在接入标签之前可读。它为“失败”时，说明至少一个系统的 S 有出手；这是失败分支带出的信息，登记时已知并在此披露。[N02]
  120  
  121  ```claims

===== FILE cl413_rulings_1635_freeze_heldout/HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md (lines 159-166; sha256 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87) =====

  159  ## 8. 暴露检验的前置条件与解封后的报告顺序
  160  
  161  **8.1　解封前的暴露工作**　11 月 17 日 00:31 已确认暴露检验的 dev 部分前置。dev 共同观测普查及安慰剂校准可先做；设计须独立复审后冻结。dev 交叉以 7 个车辆编号、26 车日为主域（23 个登记拉斯维加斯日及 3 个未认证日），另报同一对模型仅在已知城市日上的敏感性，先做一对种子，按精度规则决定是否追加，重训等 WOMD 第三颗种子训练完。11 月 17 日 09:40 记录“记录”第 2 条确认选择器暴露比较（第三层）可选，第 27 轮材料包第 7 行为转述。11-20 裁定第三层跳过；四个指标及读法随本登记独立冻结，由 7b 引用版本及 SHA-256。 〔定义：PACKET_ROUND27.md:7；response_fable52/RESPONSE_ROUND26.md:47〕〔裁定：11-17 00:31 记录第 3 条；11-17 09:40 记录“记录”第 2 条（第 9 行）；11-19 15:46 记录 nuPlan 待办第 1 条〕 〔裁定：11-20 10:47 记录〕〔定义：F29:420–444；F29:529–539；10:47 记录:31–33、38〕
  162  
  163  **8.2　一次读取后的报告次序**　先报全部合格录制的结果，再按车日的四个二值指标分别报告：车辆 ID 是否见于 dev，车辆 ID 是否见于预测器训练，日期是否见于 dev，日期是否见于同城预测器训练。各侧报平均 H、原生 J(S0)、N6 − C-med 与 S − N6。校准背景行的归属见 11.18 的 12:19 裁定。四个边际二分只报点值，不给带；每侧至少 30 窗且 5 个车日才显示均值。两侧均达门槛后，按 11.18 已裁定的单单位规则决定是否列“未见过 − 见过”之差。另作仅列计数的联合支持表。未知状态、同城日期、三系统显示与原 Stage 2 日期表见 11.18。7b 批准后在接标签前，按已绑定的训练池、dev 录制元数据及获准留出录制元数据，分别比对车辆编号、日期及已认证城市／日期，冻结四个车日标志。用可核实的历史 ego 锚点在同一认证城市、同一米制平面及同一绝对时基比对原训练名单；紧档为距离 ≤ 100 m 且时间差 ≤ 10 s，宽档为 ≤ 300 m 且 ≤ 60 s。分别封存命中窗的安全键及不可判定覆盖，两档均含等号。不同层的城市与路线构成不同，暴露比较只作观察性描述。 〔定义：EXPOSURE_TEST_DESIGN_v0_6_DRAFT.md〈第四层：获批 7b 后的留出分层〉，版本与 SHA-256 由 7b 绑定；PACKET_ROUND26.md:111–113；response_codex/RESPONSE_ROUND26.md:11〕 〔裁定：11-20 10:47 记录〕〔定义：F29:529–539；C30:124；F30:193；10:47 记录:31–33、38〕
  164  
  165  〔裁定：11-20 12:19 记录〕　紧、宽两档各自只剔除核实命中原训练名单的窗。三个正式系统使用同一剔除集合，在剩余共同合格窗上重算录制内、日内、有效日三级权重。每档只报原生 J、H、N6 − C-med、S − N6 的点值和覆盖（原支持、命中、不可判定、保留窗／录制／日数），不给带；空录制退出，无余窗日 NA，重新在剔除后实际支持上套用 30 窗且 5 日的显示门槛。dev 剔除敏感性另按暴露设计只作 J、H、Hdel。暴露设计引用本登记的留出表定义。〔问题单:28；复审 #12〕
  166  

===== FILE cl410_rulings_1539_freeze_exposure/EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md (lines 220-238; sha256 bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e) =====

  220  ## 7. 第四层：获批 7b 后的留出分层
  221  
  222  **D8　文件关系与先后**〔裁定：11-20 10:47 记录〕
  223  
  224  1. 解封前完成已界定的暴露 dev 部分，记录第三层跳过及 T3 终局。完成并审定 Stage 2 所称的 D2（dev 依赖诊断，区别于本稿 D2 授权项），逐项落实 Stage 2 丙部时限：第三模型方案、相关启封前补登记、留出账本保留内容与预算等。落实已登记的资格与分析代码。留出登记**独立冻结**，7b 引用其确切版本及 SHA；草稿、复审通过、诊断通过或本暴露稿冻结均不能代替 7b 批准。〔复审:43–46,133；Stage2:74–75,424–430,438–440；读后:52,72；裁定:30,38〕
  225  2. 每个正式系统在部署进程内用全部 40 个 dev 日做获准的终拟合与参数数值检查；单次拟合已有封存件时按原登记复用。封存特征代码与列、标准化与掩码、权重／阈值、C-med 表、N6 与 S 的参数、P_diff、参照、分析代码及时间戳；固定终点、分母、带和分层读法，外部只露另行登记准许的退出状态、哈希与计数。所选参数值、“选出的行是否全不出手”标志、候选表现及 P_diff 输出一直封存到各自另行登记的放行点；留出读取之前不得读该标志。7b 获批后才读留出无标签输入、做前向与规定账本；先封存各臂动作、P_diff 分数及参照选择，再接入标签一次。复用同次读取做主表、分层和敏感性，不为分层再拟合、改阈值或重选终点。〔11:36:20；留出集登记“全 dev 五折终拟合及其读取边界”（版本与 SHA-256 由 7b 绑定）；本轮复审:23；Policy:37–43,164,207–209；复审:45–47；R0940:9–10；R1546:24–28〕
  226  3. **先报合格全集。** 三个正式系统分别计算，再取等权算术平均；观测对象为有评估窗的留出车日的三级等权均值，整日无评估窗记 NA 并列数，不固定除以 243。在同一合格窗上，gN = J(C-med) − J(N6)、gS = J(C-med) − J(S)，均取各臂实际执行冻结回退后的误差。先算臂值，再报 gN 和 gS − gN。仅 S 弃权时后者为 −gN，仅 N6 弃权时为 gS，两臂都弃权为 0；窗均留在分母。缺输出单列缺失，不当弃权或填零。原生 J 与相对原生的校准收益均取实际值。主报 N6 − C-med，关键次要为 S − N6，另列描述性 S − C-med。三者在全集均给城市分层日级学生化带与车辆编号／日期双向聚类带，标“名义 98.75%，对这些对比未验证”。冻结的 θ1–θ4 及各自适用规则照原登记；H_cv、G_direct、P_del 只作描述参照。N6 改善日数和收益集中度属报告诊断。〔本轮复审:17；本轮把关:47；SPEC253:12–13；复审:14,43–48；R2152:15–19；R1546:23–28；Stage2:70–74,216–225,234–241；Policy:13–15,174–177〕
  227  4. 对全集的三个对比，将 0、Δ **分别**与两条带比较，以较宽带约束文字。两带外且同侧，写相对两条名义带均偏离该参考值；仅在日级带外，写与参考值之差未超出车辆与日期层面的波动；在两带内，写相对两带方向未分清；仅在聚类带外，两带如实并列，不由参照值的位置推断带宽大小，也不加强结论。谈宽度时印出两带的端点或实际宽度。参照值恰等端点计在带内；单带列可用带的端点与缺带原因，两带均缺只列可算点与原因。具体措辞以独立冻结的留出登记为准，不作显著性、p 值、置信区间或总体推断。〔本轮复审:29,106；11:36:19；留出集登记“缺带、退化与不可计算”（版本与 SHA-256 由 7b 绑定）；Stage2:212–225；R1546:24–27；复审:47〕
  228  5. **再报四个观察性边际。** 每个车日在每个指标下整体归入“见过／未见过”一侧：①编号是否在 dev，②日期是否在 dev，③是否有已认证同城、同日期训练记录，④编号是否在训练池。任一指标未知均单列覆盖，不归未见。同城指标无法确定时记 NA，不以任意城市日期替代。44/86 仅为任意城市训练日期重合。Stage 2 原有“日期是否在 dev **或**训练出现过”（不论城市）按原规定独立列示。〔D03:140–145；复审:48,106–107,133；Stage2:228,240–241〕
  229  
  230  〔裁定：11-20 12:19 记录〕　同城同日标志按存在性判定：有一条核实的同城同日训练记录即为见过；无核实命中但有可能匹配的未决记录，记不可判定；可排除全部候选才为未见。留出侧具体来源、读取器与支持由其独立登记绑定。〔问项:27；本轮复审:15,21〕
  231  
  232  6. 每个指标列两侧共同合格窗、录制、车日、不同编号、不同日期及城市构成。先在录制内平均窗，再在车日内平均录制，最后侧内车日等权。本设计的各侧量为 §3 的两个增量及原生 J、H 的均值，差为“未见 − 见过”。该差为正表示该量在未见侧较高。四个边际的侧值与差均只给点值。资格前，编号在 dev 为见 14／未见 13，编号在训练为 26／1，日期在 dev 为 29／57；同城训练日期两侧支持及四指标交集均须待获批后实测。〔C30:16,124；复审:48,100,106–107,133〕
  233  7. 各侧至少 **30 个不同窗口且 5 个不同车日**才显示点，两个等号都通过；低于任一下限仍列计数。另一侧达标可独立显示。空侧的量为 NA。两侧点都可显示才考虑报差。三个系统有一个缺失则三系统均值 NA；任何组成点被抑制也抑制相应显示均值。不并稀疏侧，不按收益调门槛。另列一张四指标**仅计数**的联合支持表展示重叠和未知覆盖，不报交叉格的结果或带。〔裁定:38；C30:124；F29:534–536；F30:193；派发:53–59〕
  234  
  235  〔裁定：11-20 12:19 记录〕　四个边际的 C-med − S0 校准背景行只在独立留出登记中定义，本设计引用其“一次读取后的报告次序”与“四个暴露指标的边际报告”两节。差值的单一单位规则按指标自身单位数：编号指标数不同车辆编号，日期指标数不同日期。任一侧仅 1 个相关单位即标“单一单位侧，不报差”，达显示线的侧点仍列；每侧恰有 2 个相关单位即通过这一项。〔问项:17–19；本轮把关:32；留出集登记的版本与 SHA-256 由 7b 绑定〕
  236  
  237  8. 7b 获批后，留出普查及剔窗敏感性按**独立冻结、由 7b 引用的留出集登记**执行。本设计仅沿用两件事：同一经认证城市坐标系内，用 (100 m, 10 s)、(300 m, 60 s) 两档同时检查距离与绝对时间差，均含等号；同一档对所比较各臂成对剔除经核实命中原正式训练名单的同一批留出窗。获准读取器、总体与分母、覆盖和剔后表的行／带／显示门槛归留出登记，输出范围由该登记“一次读取后的报告次序”一节处理。本处不移用 dev 的三份名单、分块或 16/10/14 分母。〔本轮复审:21；本轮把关:49；问项:28；留出集登记“解封前的暴露工作”“一次读取后的报告次序”“独立冻结及 7b 凭据清单”“四个暴露指标的边际报告”（版本与 SHA-256 由 7b 绑定）〕
  238  

===== FILE cl997_heldout7b_approval_package/CRED_7B_ITEMS_03_04_05_11_v2.md (lines 10-36; sha256 7f5e5f8d729fad7c694cd38a961f0a1b8470846c72974fcad7589fd1b33097cc) =====

   10  
   11  | 内容 | 绑定的原件 | 结果 |
   12  |---|---|---|
   13  | 盲终拟合入口 | v5 冻结把关记录，可执行清单 8bc12a07…（完整值见所绑把关记录第 6 行）[C04] | 三张回执的代码清单摘要都等于它 [C05][C06][C07] |
   14  | 无标签套用入口：模块集 | 第一阶段清单 [C08]；第二阶段源文件绑定 [C09]；位移份额模块 `prelabel.py`、`displacement.py`、`bands.py`、`postlabel.py` [C10][C11][C12][C13] | 两阶段已验收 [C14]；位移模块经 CL952 把关 [C15] |
   15  | 无标签套用入口：日志边界 | 标签之前可读的只有位移份额三项核对的合并通过或失败位，它列入 7b 绑定的套用入口日志边界 [C16] | 批准后把上列模块串成一次运行的连接代码还没有写；它只能按上列摘要原样载入模块，摘要写进运行派发并另行把关，不增加标签前可读字段 [N02] |
   16  | N6 与 S 分存的两套 α | 交接物里各臂单独存 α [C17] | 在封存物里，7b 前不读数值 |
   17  | 封存终拟合物 | 三份交接物的 SHA-256 写在三张回执里 [C05][C06][C07] | 回执、放行文件、绑定与签署已于提交 e552bae008d7974fd07dac318ab85fe31464300f 推送，提交时刻 2026-12-06T21:20:48+08:00 [C18]；新克隆逐行核过 [C19] |
   18  | 运行日志与许可字段逐项对应 | 规格的完整白名单 [C20]；登记 11.6 的可读字段 [C21]；回执字段由冻结的生成函数固定 [C22]，其摘要在绑定里 [C23] | 见下表 |
   19  | 有定义的臂：数值门槛（含 +∞）与原网格号 | 写出前，worker 对交接物的确切字节逐数核对所选行的 τ（含正负无穷）、原网格号与行号 [C24][C25]，核对在落名之前 [C26][C27] | 三系统都 SUCCESS，三份交接物都通过了逐数核对；数值本身 7b 前不读，由套用入口在 7b 后载入 |
   20  | N6-1se | m 字段逐数核对 [C28]；有定义时核 SE、τ、网格号与行号，未定义时核状态、原因、空 SE／τ／编号 [C29]；未定义不存所选动作率 [C30] | 三系统 m 都是 40 [C05][C06][C07]，N6-1se 有定义；未定义分支在 CL449 用替身钩子走过 [C31]，真实运行没走到 |
   21  
   22  回执字段与许可字段的对应 [C05][C20][C21]：
   23  
   24  | 回执字段 | 对应 | 说明 |
   25  |---|---|---|
   26  | `status`、`exit_status` | 退出状态 | 许可 |
   27  | `code_manifest_sha256`、`binding_sha256`、`input_sha256.*`、`h5_sha256`、`handoff_sha256` | 固定代码、输入与封存输出的 SHA-256 | 许可 |
   28  | `fold_counts_days_recordings_windows_replaceable` | 五折的车日、录制、窗口数 | 第 4 列可替换窗口数不是拟合产物：它与前三列一起是运行前写死在入口里的期望计数 [C32]，回执只是重复它 |
   29  | `p10_to_p3_fallbacks`、`nonfinite_flag`、`n6_1se_m` | P10 回退次数、非有限标志、m | 许可 |
   30  | `schema`、`entry_version`、`launch_id`、`system`、`receipt_utc` | 信封 | 规格要求系统与折的位置在运行前固定、回执编码在启动前绑定 [C20]；这五项都在运行前确定，不含任何拟合结果。`receipt_utc` 是发布槽时刻，不是拟合完成时刻 |
   31  
   32  ## 第 4 项：已封存的 P_diff 参数及未读其 dev 输出的声明
   33  
   34  - 封存：P_diff 的标准化参数、种子、更新数与网络状态写进交接物 [C33]，写出前逐数核对 [C34]，随第 3 项的三份交接物一起封存与推送 [C18]。[N01]
   35  - 声明：P_diff 在盲终拟合里只训练，不调用预测、评估或嵌套拟合，不留损失记录 [C35]；回执里没有 P_diff 的任何输出 [C22]；三份交接物没有被任何人打开（执行方自述，服务器上未核）。本线没有读过 P_diff 的任何 dev 输出，dev 输出禁读在启封后继续有效 [C21]。[N01]
   36  

===== FILE cl449_heldout_blind_fit_entry/code/cl449/supervisor.py (lines 340-365; sha256 a5378a53e65a32209589e6c06780ee39b1816bc81e1f167cf59dd3ebd8caf8d8) =====

  340          _sleep_until(_slot(t0, delay, period, k))
  341          out.update(status='FAILED', nf=rec['nonfinite'] if rec else None, utc=_slot(t0, delay, period, k))
  342          return
  343      # ---- 9. commit of SUCCESS at the worker's slot
  344      t_slot = _slot(t0, delay, period, rec['slot'])
  345      seal_rec = json.dumps({'schema': 'cl449-seal-v1', 'handoff_sha256': rec['handoff'], 'entry_version': receipt.ENTRY_VERSION,
  346                             'launch_id': launch_id, 'system': system,
  347                             'sealed_utc': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(t_slot))},
  348                            sort_keys=True, separators=(',', ':')).encode('ascii') + b'\n'
  349      _link_unnamed(pending, 'SEAL.json', seal_rec, 0)
  350      out.update(status='SUCCESS', counts=rec['counts'], fb=rec['fallbacks'], nf=0, m=rec['m'], handoff=rec['handoff'],
  351                 h5=rec['h5'], utc=t_slot)
  352      data = receipt.build(launch_id, system, 'SUCCESS', out['code'], out['bsha'], out['ins'], out['h5'], out['counts'],
  353                           out['fb'], 0, out['m'], out['handoff'], t_slot)
  354      if fixture == 'kill_supervisor_before_receipt':
  355          os.kill(os.getpid(), signal.SIGKILL)
  356      _link_unnamed(pub, 'RECEIPT.json', data, 0o444)    # commit point
  357      state['committed'] = True
  358      if fixture == 'kill_supervisor_after_receipt':
  359          os.kill(os.getpid(), signal.SIGKILL)
  360      sealed = os.path.join(run_root, 'sealed', 's%d' % system)
  361      os.rename(pending, sealed)
  362      os.chmod(sealed, 0)
  363      _fsync_dir(os.path.join(run_root, 'sealed'))
  364  
  365  

===== FILE cl449_heldout_blind_fit_entry/REPORT_CL449.md (lines 336-344; sha256 1a9b2dba1f995b681dda8bb07ec7a00fd932aa25e65a45697128e4e096e36085) =====

  336  - **真实拟合建议：**`publish_delay_s` = 10,800（3 h，是演练最长单次 38 min 的数倍，使发布时刻与结果无关）；`max_runtime_s` = 28,800（8 h）。三个系统按种子顺序各启动一次。
  337  
  338  **封存边界如何满足 O2 裁定**（进程边界、封存后去读权限、摘要推送时间戳、不设账号隔离）：
  339  - 拟合与核对在同一进程内完成；进程外只有回执（白名单字段）与退出状态。
  340  - 封存目录与文件权限 000；private 根 0300（不可列出）。
  341  - 交接物摘要写在回执里，供推送外部时间戳。
  342  
  343  单账号主机上，这不能在操作系统层面阻止同一身份的人员打开，只能靠规程：留出读取前不 chmod、不列 private、运行期间不用 top / nvidia-smi / ps 观察 worker。CPU/GPU 活动与进程存在时刻在进程外可见，是这一安排的残余（见 9.6）。
  344  

===== FILE cl999_heldout_protected_build_prep/OWNER_MESSAGE_2026-12-07_1303.txt (whole file; sha256 3e6d5fa7d6e10c26691a100c3ebf68ad406badf18006037a43ae8fb0a2da5176) =====

    1  统筹会话 2026-12-07 13:03 转告负责人的决定（原话照录）：
    2  
    3  关于 AutoBot nuPlan 留出读取，我决定不改冻结的登记，但在同一次接标签里补做几项分析（把审稿 rebuttal 可能要的实验提前）：
    4  1. 在写留出读取的 WALK、EVIDENCE 和放行单之前，先写一份带时间戳的补充分析计划，与读取程序一起交统筹把关、由我签放行单时一并批准；不改 HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md 的任何字节。
    5  2. 执行次序：登记要求的全部输出先写出、算摘要、封存；之后在同一进程里跑补充分析，不另开第二次接标签。补充分析任何一项出错，只跳过那一项并记下原因，不影响已封存的登记输出。
    6  3. 补充分析内容（只作描述，报点值与登记里同样的两条名义带，不对 0 或 Δ 下结论）：
    7     (a) 真值安慰剂供体比值，换对象与原生模态两种，构造与 AutoBot nuPlan 开发集、WOMD 第 12a 项一致；
    8     (b) N6 − C-med、S − N6 与事后空间 H 的概率加权 ADE、minADE@6、三秒 Top-1 FDE 版本；
    9     (c) 若留出账本含删除动作，加投影—符号的 L。
   10  4. 先核 7b 第 8 项的账本保留项目：缺哪项所需字段，就把那一项从计划里删掉并写明原因，不为它新增前向。
   11  其余照原计划：50 GB 上限按我刚才的决定取消，15/20 出勘误记录，243 和 241 一恢复就跑。
