# EVIDENCE：留出集 7b 无标签套用正式运行要留下的证据；按 GPT 侧终审修订

Tier 3 - 判错的代价是接标签时拿不出登记要求的某项证据（谁在什么代码、什么输入上封存了什么），而那时已无法补；恢复途径：下表每一项在启动前写明由谁、在哪一行写出，缺的在启动前补。
Action: seal apply_heldout_r3.py [C01]
写于 2026-12-08 12:37，会话「留出线7b」。配套 WALK 在同目录。本版按 GPT 侧终审修订，逐条处理见 RESPONSE_GPT_APPLY_FORMAL [C22]。[N01]

“现在核”一栏分三种：**启动前已核**（在外部、不读私有根就能核的输入）；**运行后可报**（`PUBLIC.json` 三项与私有根各文件的摘要，登记准许读的只有这些 [C13][C14]）；**留待授权的后续核对**（在私有证据或系统包里面的字段，接标签那一步才读）。公开摘要不为补这张表而增加字段。[N01]

| # | 谁需要 | 证据 | 由谁写出 | 现在核 | 状态 |
|---|---|---|---|---|---|
| E1 | 7b 批准：真实运行只能经明确的 7b 入口 [C02] | 两份批准记录摘要 | 配置阶段比对（P3 已演练）；结果写进 `driver_evidence.json` 的 `approval_sha256`（第 668 行，真实模式才写）[C03] | 启动前已核（配置里的摘要）；字段留待后续核对 | 由运行保留 [N01] |
| E2 | 代码身份 | 驱动摘要 93d83f37、34 个绑定文件摘要、模块来源表 | 启动前核驱动摘要（驱动只记不比 [C23]）；运行中第 564 行比对 34 个文件，结果写进证据的 `code_sha256` 与 `modules_from_code_root` [C04] | 启动前已核；字段留待后续核对 | 由运行保留 [N01] |
| E3 | 配置身份 | 配置摘要 8f09ae6d | 命令行参数，配置阶段比对；证据的 `config_sha256` [C05] | 启动前已核 | 由运行保留 [N01] |
| E4 | 交接物身份 | 三份交接物摘要 | 配置阶段与回执比对；系统包的 `bindings.fit_handoff` [C06]；复制记录 [C07] | 启动前已核（复制件摘要等于回执）；包内字段留待后续核对 | 由运行保留 [N01] |
| E5 | 封存目录被临时开过权限 | 三处封存目录状态改变时间前后值 | 补充 04 的原始记录 [C08][C09] | 已有 | 下次推送随披露加时间戳 [N01] |
| E6 | 无标签边界 | 进程级打开类调用轨迹；Python 打开清单；模块来源表 | strace 轨迹写进私有根（照 r2 演练 [C24]）；证据的 `python_open_attempts` 只收审计钩装上之后的 Python 打开 [C25]；`label_join_count` 是写死的 0，`post_join_modules_not_loaded` 是摘要表，不是导入记录 [C10] | 运行后可报：执行方用脚本对轨迹只打印禁用片段的计数，不打印路径；其余留待后续核对 | 由运行保留 [N01] |
| E7 | 暴露剔除集与四个车日标志（登记 8.2 与第 165 行）[C11] | 暴露文件字节摘要 9d2ff9bd；解析后的暴露对象（含两档未定键与覆盖） | 文件字节由配置摘要绑定；解析后的对象由 prejoin 写进 `common.npz`（第 68 行）[C12]；标志取值、命中推导与未定覆盖的依据在上游：CL999E 交付与补充 01 [C26][C27] | 启动前已核（摘要）；包内对象留待后续核对 | 由运行保留 [N01] |
| E8 | 资格与覆盖 | 资格键、覆盖计数 | `common.npz` 的 `eligibility`；`PUBLIC.json` 的 `decision_coverage` [C13] | 运行后可报 | 由运行保留 [N01] |
| E9 | 标签前三项核对（补充登记第 6 节）[C14] | 合并位；明细与假组成员 | 合并位进 `PUBLIC.json`；明细进 `displacement/<系统>.json` [C15] | 合并位运行后可报；明细留待接标签后的登记代码 | 由运行保留 [N01] |
| E10 | 冻结设计第 7 节第 2 条：先封存各臂动作、P_diff 分数及参照选择 [C16] | 各系统的动作、`P_diff` 分数、参照选择 | 施用函数返回的私有结果含 `P_diff` [C28]；参照结果在第 653 行并入 [C29]；二者随 `actions` 写进系统包；封存清单记系统包摘要（第 678 行）[C17] | 系统包摘要运行后可报；字段留待接标签那一步 | 由运行保留 [N01] |
| E11 | 封存的外部证明 | 封存清单摘要 | 执行方运行后算出 | 运行后可报 | 下次推送加时间戳，证明清单不晚于推送时刻已存在；先推送，后接标签 [N01] |
| E12 | 参照与参数 | 参照文件摘要、各系统解码参数摘要 | 证据的 `references_sha256`、`parameter_sha256` [C18] | 参照摘要启动前已核（配置 c77f65a2）；字段留待后续核对 | 由运行保留 [N01] |
| E13 | 窗口集合：属性与缓存相同 | 载入器的拒绝条件（第 186 行）[C19] | 这是拦截，不是写出的比对记录；运行能走过载入器即说明相等 | 运行后可报（以通过为证） | 由运行保留 [N01] |
| E14 | 尝试记录 | 每次尝试的私有根、进程号、启动时刻（两边时钟）、包装脚本写在私有根之外的退出码文件 | 执行方的启动脚本 | 运行后可报 | 启动时记录 [N01] |
| E15 | 交接物的保管转移 | 授权依据、复制件位置与权限、原件复原记录 | 补充 04 与其交付 [C30][C07] | 已有 | 写进 WALK 第 3 节；不称为连续的 000 保护 [N01] |

- 本运行不证明账本日后的保留，也不核负责人补充分析所需的字段清单：那一项按负责人 12-07 13:03 安排的第 4 条，在补充分析计划里核 [C21]。[N01]
- 这次没有“取不到”的一行。E5 与 E15 是已发生的事，如实披露。[N01]

```claims
C01 | exec | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 93d83f37ad4eb96c58b7aec0b5d19d07d4bb752409f227bf207153aba1f76824
C02 | sha | T5\cl997_heldout7b_approval_package\APPROVAL_RECORD_7B_SIGNED.md | 14ecc30ad46600b984a77e89b26554b3bd3d8b1878e371c6709e08e9adb04e8a
C03 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 668 | contains "'approval_sha256': APPROVAL_SHA256 if mode == 'real' else None"
C04 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 564 | contains "code_digests = verify_code(CODE)"
C05 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\config\config_ho7b_real.json | 8f09ae6d8e7f386e3eb74b7938bbb006e60d2f6b9bde5800674a49bcfa7c83e6
C06 | output | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | regex .fit_handoff.: receipt\[.handoff_sha256.\] | exactly 1
C07 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6468_stdout.txt | 15 | contains "sha256 22650936d0710d7bba02453f9cfcf7958349df2f96833aea4d8b52f0089e9269 bytes 236889"
C08 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6470_stdout.txt | 11 | contains "ctime 2026-12-08 10:54:57"
C09 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\REPORT_CL999A_SUPP04.md | 8e24c86dde8e2f4eeaeb92fbbedd2dd9363ff13f0e44b71dd7aa9380ceca204f
C10 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 675 | contains "'label_join_count': 0}"
C11 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 165 | contains "三个正式系统使用同一剔除集合"
C12 | line | T5\cl965_heldout7b_apply_entry\exec\prejoin.py | 68 | contains "'exposure': exposure"
C13 | output | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | regex PUBLIC_FIELDS = \(.exit_status., .merged_bit., .decision_coverage.\) | exactly 1
C14 | line | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | 93 | contains "接入标签之前可读的是一个合并的通过或失败位"
C15 | line | T5\cl949_heldout_v1_1_scripts\exec_r2\prelabel.py | 1 | contains "write the private package and return a single public bit"
C16 | output | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | regex 先封存各臂动作、P_diff 分数及参照选择 | exactly 1
C17 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 678 | contains "seal_manifest(private_root)"
C18 | output | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | regex .references_sha256.: sha_bytes\(refs_raw\) | exactly 1
C19 | line | T5\cl999_heldout_protected_build_prep\exec_glue\load_heldout.py | 186 | contains "'window attributes and cache windows differ'"
C21 | line | T5\cl999_heldout_protected_build_prep\OWNER_MESSAGE_2026-12-07_1303.txt | 10 | contains "先核 7b 第 8 项的账本保留项目"
C22 | output | T5\cl999_heldout_protected_build_prep\RESPONSE_GPT_APPLY_FORMAL.md | regex ^# | exactly 1
C23 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 202 | contains "observed[DRIVER_NAME] = sha_file(Path(root) / DRIVER_NAME)"
C24 | line | T5\cl999_heldout_protected_build_prep\exec_glue\launch\r2_d_start_241.sh | 18 | contains "strace -f -qq -yy -e trace=open,openat,openat2"
C25 | output | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | regex sys\.addaudithook\(read_audit\) | exactly 1
C26 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\REPORT_CL999E.md | dc177f9d7a66749b40a4099a32f3d4fb904a3a4f78696693e7bdaf757c0c1e33
C27 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\REPORT_SUPP01_CL999E.md | 068c44f681f8367d7d8ac84ae762abdf634ef48fcca04385a76a2dbd4694fefe
C28 | line | T5\cl965_heldout7b_apply_entry\exec\actions.py | 214 | contains "'P_diff': diff"
C29 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 653 | contains "policies['references'] = apply_references("
C30 | sha | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_04_CL999A.md | e8e7bce0e22ac130bdba269b140f92988b33b6210cb940c0c896e5e48d0f9dd1
N01 | nocode | reviewer inventory of the evidence the formal apply run must keep
```
