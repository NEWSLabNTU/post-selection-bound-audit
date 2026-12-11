# 对 GPT 侧终审的逐条处理：留出集 7b 无标签套用正式运行

Tier 3 - 判错的代价是正式封存前漏改一处会让封存包含糊或让重跑成为第二次看；恢复途径：本件只改 WALK、EVIDENCE、派发三份尚未发出的文件，不动代码与配置。
Action: none
写于 2026-12-08 12:37，会话「留出线7b」。终审回复原文 [C01]，回执 [C02]，送审的包 [C03]。总判断是“修完再启动” [C01]。下面逐条写我的判断；“采纳”的都已改进 WALK、EVIDENCE 与派发 CL999F（三份都没发出，原地修订）。[N01]

| # | 终审意见 | 我核的依据 | 判断与处理 |
|---|---|---|---|
| 1a | 私有根与 `runtime/` 必须事先存在，派发却要求私有根“不存在”且没写谁建 | 读取隔离对两者都以已存在的路径打开 [C04]；r2 启动脚本事先建好且只留 `runtime/` [C05] | 采纳，属实。启动脚本独占新建两者（0700），环境与 strace 照 r2 [N01] |
| 1b | 共同包写出后仍有多处可能失败，D13 没列 | prejoin 第 41 至 51、70 至 90 行 [C06] | 采纳，已列进 D13；按尝试规则分类 [N01] |
| 1c | 封存清单文件名先于内容存在，之后 `PUBLIC.json` 仍可能失败 | 第 538 至 552 行与第 676 至 695 行 [C07] | 采纳。新增“含糊”一类：有清单、无有效 `PUBLIC.json` 或退出 3，停下不重跑不接标签 [N01] |
| 2 | 错误消息尾行即使遮掉编号也可能带出数据相关信息；作废根的文件与时长也能透露进度 | 门槛核对与载入器的消息确实因数据而异 [C08] | 采纳。不再读消息正文，只看异常类名、traceback 里 `run` 函数那一帧的行号与抛出帧的文件和行号；以 `run` 那一帧是否在 r3 第 648 行施用策略之前为界 [C09]（门槛核对的函数定义在第 528 行，但在第 648 行之后才调用，所以按 `run` 那一帧判），之前的失败可修后重跑，之后的失败停下由负责人裁定；作废根不进摘要清单；以退出码文件确认进程结束 [N01] |
| 3a | r3 没有放松检查 | 差异 [C10] | 同意，不改 [N01] |
| 3b | 探针应在隔离前确认可读，不只是存在 | — | 采纳，写进启动前核对 [N01] |
| 3c | 交接物是有授权的保管转移，不是连续 000 保护，要写明授权与复制件留存 | 7b 资格凭据第 19 行 [C11]；补充 04 交付 [C12] | 采纳，写进 WALK 第 3 节与 EVIDENCE E15 [N01] |
| 4a | E10/E12 要指明 P_diff 分数与参照选择封在哪里 | 冻结设计第 225 行要求先封存这两样 [C13]；`P_diff` 在施用函数的返回里 [C14]，参照在第 653 行并入 [C15] | 采纳，E10 已指明字段与写出行 [N01] |
| 4b | E6 的审计钩只在隔离之后，`label_join_count` 是写死的 0 | 第 597 行起装审计钩 [C16]；第 675 行 [C17] | 采纳，属实。加 strace 进程级轨迹（照 r2），执行方只报禁用片段计数 [N01] |
| 4c | E7 是解析后的对象，E13 是拦截不是记录，E15 不证明账本保留 | prejoin 第 68 行 [C18]；载入模块第 186 行 [C19] | 采纳，逐行改写措辞；账本保留与字段清单放进补充分析计划核 [N01] |
| 4d | 区分启动前已核、运行后可报、留待后续核对；不为此扩公开摘要 | 公开字段只有三项 [C20] | 采纳，EVIDENCE 加“现在核”一栏 [N01] |
| 5 | 退出 2 不必然说明 S 有出手：输入失败也返回失败 | prelabel 第 108 行把输入失败记为失败 [C21]；空出手集合在核对函数里记通过 [C22] | 采纳，属实。登记的处置（停下、不接标签）不变；报告退出 2 时不写“S 有出手”的推断，是否区分两种由负责人裁定。这不改登记字节 [N01] |
| 6 | prejoin 只保证集合相等与子集关系，不保证标志取值 | prejoin 第 56 至 65 行 [C23] | 采纳措辞：取值与命中推导的依据改引 CL999E 交付与补充 01 [C24][C25] [N01] |
| 7a | 驱动本身摘要只记不比，启动前要单独比 | 第 202 行 [C26] | 采纳 [N01] |
| 7b | E14 需要独立的进程结束记录；E11 的时间戳只证明“不晚于” | — | 采纳：退出码文件写在私有根之外；E11 改为“不晚于推送时刻” [N01] |
| 7c | 公开字段应绑套用自身的授权，不是借盲终拟合的回执白名单 | 补充登记第 93 行准许标签前读合并位 [C27]；驱动公开三字段 [C20] | 采纳，EVIDENCE 改引这两处 [N01] |
| 7d | 补充分析计划要在“留出读取”的 WALK 之前；派发却等看到本次公开结果之后再写 | 负责人原话：在同一次接标签里补做，计划在写留出读取的 WALK、EVIDENCE、放行单之前 [C28][C29] | 负责人说的“留出读取”指接标签，本次套用不读标签，所以原安排不违反他的话。但计划写在看到合并位之后，会留下“看过结果再定计划”的话柄。我改为：补充分析计划在本派发发出之前写好并带时间戳。这比负责人的要求更早，不需要他另行裁定 [N01] |

**终审调用会话报告的几点。** 收件会话名不同而由负责人当场同意执行，报告里有引用；本机用 `python -I -B` 运行打包脚本，重算的包摘要与 C03 相同 [C30]；回执里“来自哪份派发”的字段按本次改写，调用逻辑不变；OpenAI 侧按接口默认保存了回复。这几点都不影响送审内容的确定性，记录在案。[N01]

```claims
C01 | sha | T5\cl999_heldout_protected_build_prep\apply_review_packet\review\REVIEW_APPLY_FORMAL_GPT.md | caf016e902a6a80a58cffa20fa0c76b4f1e5b5939ae76f10b55b2f7167954275
C02 | sha | T5\cl999_heldout_protected_build_prep\apply_review_packet\review\GPT_RECEIPT_APPLY_FORMAL.json | 8cd5e370b25d52c5c3349586df8ad173ed89c33b803e5ac9c4e65214527da231
C03 | sha | T5\cl999_heldout_protected_build_prep\apply_review_packet\PACKET_APPLY_FORMAL_REVIEW.md | 20787ac3611c52f64d1fe65eaa03ce4021b84df12c80df418db651a0085ffc8b
C04 | line | T5\cl965_heldout7b_apply_entry\exec\read_isolation_retry.py | 47 | contains "path_fd = os.open(path, os.O_CLOEXEC"
C05 | line | T5\cl999_heldout_protected_build_prep\exec_glue\launch\r2_d_start_241.sh | 10 | contains "test -z"
C06 | line | T5\cl965_heldout7b_apply_entry\exec\prejoin.py | 51 | contains "raise ValueError('M2 original-index digest mismatch')"
C07 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 678 | contains "seal_manifest(private_root)"
C08 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 528 | contains "raise Refused(f'{action} gate differs from the bound handoff')"
C09 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 648 | contains "policies, displacements = apply_system("
C10 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\DIFF_apply_heldout_r2_to_r3.txt | 0ba3435cdb68e518d7c3331fa5181ffa8f4e9f475cc452717c9547057c6b69e8
C11 | line | T5\cl997_heldout7b_approval_package\CRED_7B_ITEMS_03_04_05_11_v2.md | 19 | contains "由套用入口在 7b 后载入"
C12 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\REPORT_CL999A_SUPP04.md | 8e24c86dde8e2f4eeaeb92fbbedd2dd9363ff13f0e44b71dd7aa9380ceca204f
C13 | output | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | regex 先封存各臂动作、P_diff 分数及参照选择 | exactly 1
C14 | line | T5\cl965_heldout7b_apply_entry\exec\actions.py | 214 | contains "'P_diff': diff"
C15 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 653 | contains "policies['references'] = apply_references("
C16 | output | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | regex sys\.addaudithook\(read_audit\) | exactly 1
C17 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 675 | contains "'label_join_count': 0}"
C18 | line | T5\cl965_heldout7b_apply_entry\exec\prejoin.py | 68 | contains "'exposure': exposure"
C19 | line | T5\cl999_heldout_protected_build_prep\exec_glue\load_heldout.py | 186 | contains "'window attributes and cache windows differ'"
C20 | output | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | regex PUBLIC_FIELDS = \(.exit_status., .merged_bit., .decision_coverage.\) | exactly 1
C21 | line | T5\cl949_heldout_v1_1_scripts\exec_r2\prelabel.py | 108 | contains "body = {'checks': {'input_failure': str(exc)}}"
C22 | line | T5\cl949_heldout_v1_1_scripts\exec_r2\prelabel.py | 58 | contains "if not a.any():"
C23 | line | T5\cl965_heldout7b_apply_entry\exec\prejoin.py | 64 | contains "!= day_keys"
C24 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\REPORT_CL999E.md | dc177f9d7a66749b40a4099a32f3d4fb904a3a4f78696693e7bdaf757c0c1e33
C25 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\REPORT_SUPP01_CL999E.md | 068c44f681f8367d7d8ac84ae762abdf634ef48fcca04385a76a2dbd4694fefe
C26 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 202 | contains "observed[DRIVER_NAME] = sha_file(Path(root) / DRIVER_NAME)"
C27 | line | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | 93 | contains "接入标签之前可读的是一个合并的通过或失败位"
C28 | line | T5\cl999_heldout_protected_build_prep\OWNER_MESSAGE_2026-12-07_1303.txt | 3 | contains "在同一次接标签里补做几项分析"
C29 | line | T5\cl999_heldout_protected_build_prep\OWNER_MESSAGE_2026-12-07_1303.txt | 4 | contains "在写留出读取的 WALK、EVIDENCE 和放行单之前"
C30 | sha | T5\cl999_heldout_protected_build_prep\apply_review_packet\review\REPORT_APPLY_API_CALL.md | 54531c14d37d18b4d9a913c38c6a9122f5f2ec35f621c5d809289fd90e288df3
N01 | nocode | reviewer disposition of each point of the cross-family final review
```
