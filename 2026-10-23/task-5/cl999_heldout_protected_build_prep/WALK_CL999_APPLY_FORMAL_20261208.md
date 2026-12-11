# WALK：留出集 7b 无标签套用的正式运行（r3 驱动，241，单进程，CPU）；按 GPT 侧终审修订

Tier 3 - 判错的代价是正式封存包不是登记的那一份，或封存前后的失败被当成可以重跑；恢复途径：封存清单写出之前的任何失败都不读私有内容、换新根重跑；封存清单写出之后的结果就是登记的那一份，合并位为失败时按登记停下。
Action: seal apply_heldout_r3.py [C01]
写于 2026-12-08 12:38，会话「留出线7b」。本版按 GPT 侧终审意见修订，逐条处理见同目录 RESPONSE_GPT_APPLY_FORMAL [C30]；终审读的是修订前的版本 [C31]。代码 r3 [C01] 与载入器 [C02]，真实配置 [C03]，代码根与配置阶段探查见补充 04 交付 [C04]。被审的上一步：补充 04 交付把关通过（见同目录 GATE_CL999A_SUPP04）。[N01]

## 0 运行的形状

- 启动方式照 r2 演练 [C32]：启动前由启动脚本独占新建私有根及其 `runtime/` 子目录（都 0700），`TMPDIR` 与 `HOME` 指向 `runtime/`，`CUDA_VISIBLE_DEVICES` 置空，进程在 `strace -f` 下运行、只记打开类调用、轨迹写进私有根；包装脚本把驱动的退出码写到私有根之外的 `W/run_<尝试>.exit`。读取隔离要求私有根与 `runtime/` 事先存在 [C33]。[N01]
- 一个父进程，在 241 上以 `python -I -B` 运行 `W/code_r3/apply_heldout_r3.py CONFIG CONFIG_SHA256 PRIVATE_DIR`，标准流都接 `/dev/null` [C05]。不起子进程，不用 GPU：特征计算设为 CPU、4 线程 [C06]。[N01]
- 真实运行与演练 r2 的差别只在输入（留出缓存与账本、真实交接物、真实回执、批准记录、暴露文件）和两处 r3 改动 [C07]；代码路径与 r2 演练相同，演练在开发集上以载入器模式走完全程到封存，rc 0、合并位 1 [C08]。[N01]
- 唯一的“支出”是第一份写出了封存清单的私有根：它就是登记的封存包 [C22]。本运行不读任何标签，不读真值 [C10]。[N01]

## 1 步骤表

| # | 步骤（进程，代码行） | 输入 | 留给下一步的状态 | 这里会失败的情形 | 失败的代价 | 已演练 |
|---|---|---|---|---|---|---|
| L0 | 启动前核对（执行方 shell） | 驱动本身摘要 93d83f37 [C01]（`verify_code` 只记驱动摘要，不比 [C34]）、其余 34 个文件按内嵌表、配置 8f09ae6d、新私有根、拒读探针 | 无 | 任一摘要不符；私有根已存在或在 `W/inputs` 之内；探针在隔离前不可读 | 无，未启动 | 代码根与配置在 P3 核过 [C04][N01] |
| L1 | 新建私有根与 `runtime/`，分离启动（setsid，标准流接 /dev/null，strace 包装） | 同上 | 进程号、启动时刻、退出码文件路径 | 启动脚本写错 | 无 | r2 演练的启动方式 [C32][N01] |
| D1 | 标准流检查（父，第 563 行）[C05] | /proc/self/fd | 无 | 标准流不是 /dev/null | 无，退出 3 | r2 [C08][N01] |
| D2 | 代码核对（第 564 行）[C09] | 代码根 | `code_digests` | 任一摘要不符 | 无 | P3 [C04][N01] |
| D3 | 配置阶段（第 567 行）[C10] | 配置、所列 16 个文件、批准记录、三张回执 | `config`、读取根 | 摘要、模式、批准、回执、规格不符 | 无 | P3 用的就是这份配置，16 个摘要各改一位都被拒 [C04][N01] |
| D4 | 导入并核对来源（第 569 至 591 行） | 代码根 | 模块表（全部来自代码根） | 标签侧模块被加载；模块不在代码根 | 无 | r2 [C08][N01] |
| D5 | 读取隔离（第 595 行）[C11] | 代码根、配置、所列文件、读取根、运行时库 | Landlock 规则，私有根可写 | 内核不支持；规则建立失败 | 无 | r2 用开发集路径；真实路径未演练，失败在封存之前 [N01] |
| D6 | 拒读探针（第 609 行）[C12] | `W/inputs/denied_probe_cl999a.txt` | 无 | 探针可读，或探针不存在（未捕获的异常） | 无，退出 3 | 真实路径未演练；L0 核对探针存在且私有根不在 `W/inputs` 之内 [N01] |
| D7 | 读参照与暴露 | 参照 c77f65a2、暴露 9d2ff9bd | 内存中的两份 JSON | 摘要不符 | 无 | 参照与 r2 演练同一份 [C13][N01] |
| D8 | 每个系统：回执（真实规则）与绑定 | 已发布回执与绑定 | 回执、绑定字节 | 回执不是已发布的那份；h5 不等 | 无 | P3 的三个必败情形 [C04][N01] |
| D9 | 每个系统：留出载入器（载入模块第 171 至 294 行）[C14] | 留出缓存与该系统账本 | 批次、F0、账本访问器 | 缓存或账本摘要、切分、窗口集合与属性不等、逐窗身份 | 无，封存之前 | 开发集上以同一载入器演练 [C08]；留出缓存上未演练；窗口集合相等只能在本步核实（P4 第 15 条） [N01] |
| D10 | 每个系统：解码交接物（第 632 行）[C15] | 交接物复制件 | 参数数组 | 身份系统或模式、代码清单、绑定不符；F0 列序或检查点不符 | 无 | 替身交接物同一格式与同一代码；真实字节未解码过 [N01] |
| D11 | 第一个系统：资格（第 637 行）[C16] | 安全键 a81ef6cd、受保护回执 332ce77c | 合格集与覆盖 | 合格键不等于批次键 | 无 | P4 读数：合格集等于窗口集 [C17][N01] |
| D12 | 每个系统：施用策略、参数不变、门槛核对、参照 | 批次、参数、账本 | 各臂动作 | 参数被改；门槛与交接物不符；参照资产缺失 | 无 | r2 [C08][N01] |
| D13 | 封存包（第 660 行，prejoin 第 54 至 90 行）[C18][C19] | 共同批次、资格、暴露、各系统结果 | `common.npz`、三份系统包、位移目录、`package.json` | 资格键或暴露覆盖不符；共同包写出后：M2 映射摘要核对、系统包写出、位移文件写出与回读、索引写出（prejoin 第 41 至 51、70 至 90 行）[C35]；标签前核对的输入失败会变成正常返回的“失败”，即退出 2 [C36] | **这里开始写封存件**；封存清单写出之前失败的根作废，但按第 3 节分类 | P4 读数：暴露的 243 个日等于窗口城市日，tight ⊆ wide ⊆ 窗口集 [C20]；r2 走完 [N01] |
| D14 | 收尾核对（第 662 至 664 行）[C21] | 模块表、代码根 | 无 | 标签侧模块被加载；代码根被改 | 已写的封存件作废，不读 | r2 [N01] |
| D15 | 证据、封存清单、公开摘要（第 665 至 680 行）[C22][C23] | 私有根 | `driver_evidence.json`、`seal_manifest.json`、`PUBLIC.json` | 封存清单文件名在内容写完之前已存在；之后的回算与 `PUBLIC.json` 独占写仍可能失败 [C22] | 见第 3 节第 3 类：停下，不重跑，不接标签 | r2 [N01] |

## 2 等待、共享资源与时间

- 无等待点。运行时长按 r2 演练估：开发集 2915 窗从启动后的等待开始到结束约 22 分钟（00:59:48 到 01:21:49）[C24][C29]，留出 4817 窗按窗数比例估约 37 分钟，只是估计，没有在留出缓存上测过。[N01]
- 241 的 GPU0 被别的进程占满 [C25]；本运行只用 CPU，不碰别人的进程。写入只在新私有根，可用空间约 2 TB [C26]。[N01]
- 执行方启动后读一次进度确认进程在跑，然后释放聊天侧的等待；约 40 分钟后读一次结束记录。完成的标志是私有根里 `PUBLIC.json` 存在并可读出退出状态，且 `seal_manifest.json` 存在。[N01]

## 3 尝试规则（状态机）

每次尝试用新私有根：`W/private_ho7b_a1`、`a2`……不在 `W/inputs` 之内。先以退出码文件确认进程已经结束，再分类；超时、根不可读、没有结束记录都不算可重跑的失败。[N01]

1. **作废，可修后重跑：**进程已结束，私有根里没有 `seal_manifest.json`，且出错位置在策略施用之前。判断只用 `apply_error.txt` 里异常的类名、traceback 中 `run` 函数那一帧的行号、抛出帧的文件与行号；不读、不打印错误消息正文。`run` 那一帧在 r3 第 648 行施用策略之前（配置、读取隔离、探针、载入器、交接物解码）[C37]，属工程问题，在不改科学约束的前提下修好，换新根重跑。作废的根不列入摘要清单，设为 000 留档。[N01]
2. **作废，但不重跑：**私有根里没有 `seal_manifest.json`，`run` 那一帧在第 648 行或之后（策略施用、门槛核对、参照、prejoin、prelabel）[C37]。停下报告类名与帧位置，由负责人裁定。[N01]
3. **含糊：**`seal_manifest.json` 存在，但 `PUBLIC.json` 不存在、不可解析，或退出状态为 3。停下，不重跑，不接标签，由负责人裁定。[N01]
4. **登记的封存：**`seal_manifest.json` 与 `PUBLIC.json` 都在，退出状态为 0 或 2。退出 0：完成。退出 2：按登记停下报告，不接标签，不展示明细，排查限于合成数据与开发集已存产物，要看留出明细由负责人裁定 [C27]。退出 2 既可能来自三项核对失败，也可能来自核对的输入失败 [C36]；登记里“失败位说明 S 有出手”的披露 [C28] 只对前一种成立，所以报告退出 2 时不写这句推断，两者由负责人裁定是否区分。[N01]
5. 登记的封存之后，不再起任何尝试。[N01]

**交接物的保管。** 三份交接物的原件在封存目录里一直是 000，补充 04 依 7b 资格凭据“由套用入口在 7b 后载入” [C38] 临时开权限复制，复制件 0400 留在 `W/inputs/handoffs`，摘要等于回执；原件权限已复原，封存目录的状态改变时间变了 [C39]。这是一次有授权的保管转移，不是连续的 000 保护；复制件只由驱动读取。[N01]

## 4 演练没有覆盖、但都在封存之前的步骤

D5、D6、D9、D10 在真实输入上没有演练。它们任一失败都在 D13 之前、第 648 行之前，按第 3 节第 1 类换新根重跑，所以不阻挡启动。D13 之后的步骤在 r2 里以同一代码、同一进程顺序走过 [C08]。[N01]

```claims
C01 | exec | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 93d83f37ad4eb96c58b7aec0b5d19d07d4bb752409f227bf207153aba1f76824
C02 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\load_heldout.py | 04643ffdaae1e3637211c5c50b425969020e9542f7ab95dc3ca5f45a663a5300
C03 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\config\config_ho7b_real.json | 8f09ae6d8e7f386e3eb74b7938bbb006e60d2f6b9bde5800674a49bcfa7c83e6
C04 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6474_stdout.txt | 80 | contains "CHECK P3 PASS"
C05 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 563 | contains "the driver requires private standard streams"
C06 | output | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | regex pc\.setup_torch\(pc\.Config\(device=.cpu., threads=4\)\) | exactly 1
C07 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\DIFF_apply_heldout_r2_to_r3.txt | 0ba3435cdb68e518d7c3331fa5181ffa8f4e9f475cc452717c9547057c6b69e8
C08 | line | T5\cl999_heldout_protected_build_prep\exec_glue\REPORT_CL999A_SUPP01.md | 13 | contains "rc 0，合并位 1"
C09 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 564 | contains "code_digests = verify_code(CODE)"
C10 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 567 | contains "load_config(config_path, config_sha, LH)"
C11 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 595 | contains "abi = restrict("
C12 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 609 | contains "the denied probe path was readable"
C13 | sha | T5\cl965_heldout7b_apply_entry\exec\records\first_round_binding.json | c77f65a271f1dcf2824a2ea7a79540ec4dde083698126d4fd49e8cce68fc1b6a
C14 | line | T5\cl999_heldout_protected_build_prep\exec_glue\load_heldout.py | 186 | contains "'window attributes and cache windows differ'"
C15 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 632 | contains "arrays, identity = load_handoff(entry['handoff'], receipt, system, mode, load)"
C16 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 637 | contains "eligibility, counts = eligibility_from_safe_keys(config"
C17 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6474_stdout.txt | 133 | contains "CHECK P4-INPUTS PASS"
C18 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 660 | contains "passed = stage(common_batch, eligibility, exposure, result, private_root, code_digests, prelabel,"
C19 | line | T5\cl965_heldout7b_apply_entry\exec\prejoin.py | 64 | contains "!= day_keys"
C20 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\REPORT_CL999A_SUPP04.md | 8e24c86dde8e2f4eeaeb92fbbedd2dd9363ff13f0e44b71dd7aa9380ceca204f
C21 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 664 | contains "raise Refused('code root changed during the run')"
C22 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 678 | contains "seal_manifest(private_root)"
C23 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 679 | contains "status = 0 if passed else 2"
C24 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6198_10.4.42.241\meta.json | regex .start.: .2026-12-07T00:59:48 | exactly 1
C29 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6198_10.4.42.241\meta.json | regex .end.: .2026-12-07T01:21:49 | exactly 1
C25 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6474_stdout.txt | 2 | contains "0, 26256 MiB, 100 %"
C26 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\records\e5_241_receive_console.txt | 1 | contains "available at W before writing 2083425271808"
C27 | line | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | 93 | contains "失败时停下报告，不接标签，不展示明细"
C28 | line | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | 119 | contains "说明至少一个系统的 S 有出手"
C30 | output | T5\cl999_heldout_protected_build_prep\RESPONSE_GPT_APPLY_FORMAL.md | regex ^# | exactly 1
C31 | sha | T5\cl999_heldout_protected_build_prep\apply_review_packet\PACKET_APPLY_FORMAL_REVIEW.md | 20787ac3611c52f64d1fe65eaa03ce4021b84df12c80df418db651a0085ffc8b
C32 | line | T5\cl999_heldout_protected_build_prep\exec_glue\launch\r2_d_start_241.sh | 13 | contains "CUDA_VISIBLE_DEVICES="
C33 | line | T5\cl965_heldout7b_apply_entry\exec\read_isolation_retry.py | 47 | contains "path_fd = os.open(path, os.O_CLOEXEC"
C34 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 202 | contains "observed[DRIVER_NAME] = sha_file(Path(root) / DRIVER_NAME)"
C35 | line | T5\cl965_heldout7b_apply_entry\exec\prejoin.py | 51 | contains "raise ValueError('M2 original-index digest mismatch')"
C36 | line | T5\cl949_heldout_v1_1_scripts\exec_r2\prelabel.py | 108 | contains "body = {'checks': {'input_failure': str(exc)}}"
C37 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 648 | contains "policies, displacements = apply_system(batch, arrays, model.F0, model.Y0, accessor, core, pc)"
C38 | line | T5\cl997_heldout7b_approval_package\CRED_7B_ITEMS_03_04_05_11_v2.md | 19 | contains "由套用入口在 7b 后载入"
C39 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6470_stdout.txt | 11 | contains "ctime 2026-12-08 10:54:57"
N01 | nocode | reviewer walk of the formal apply run: steps, states, failure costs, attempt rule
```
