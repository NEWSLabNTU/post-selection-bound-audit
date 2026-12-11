# CL999A 补充 04 交付：三份交接物按摘要复制完，封存目录复原为 0 和 000；r3 驱动、真实配置与代码根已就位，P3 在配置阶段通过，P4 未发现会拒的分支 [C01][C05][C06][C07][C30][C33]

Tier 1 - 判错的代价是正式套用在配置阶段或载入阶段被拒，或封存目录没复原；恢复途径：本轮只复制按摘要核过的文件、只走到 load_config 结束，没有解码交接物，没有读留出缓存与账本内容，没有前向；W 下新增的只有 inputs 里的复制件与配置、code_r3、probe_supp04，都可重做。[N01]
Action: none
写于 2026-12-08 11:08，会话「留出套用连接」。补充 04 [C01]，回执 [C02]。交给「留出线7b」。[N01]

## 0 结论

- **交接物：** 三个系统各用一次调用，按补充 04 第 1 节的顺序做完。复制件摘要都等于回执的 `handoff_sha256`，复原后目录 0、文件 000，三次都是 RESTORE OK [C05][C06][C07][C56][C59][C61]。[N01]
- **其余输入：** 安全键、受保护回执、参照文件复制前后摘要不变，复制件摘要相同 [C10][C11][C12]。三张回执与三份绑定从已发布的副本按载荷写入 `W/inputs/public` [C13][C65]。[N01]
- **r3 与代码根：** r3 只有两处改动加驱动改名，逐行差异另附 [C24]。`W/code_r3` 共 35 个文件，34 个绑定文件逐个对上 r3 内嵌的摘要表 [C30]。[N01]
- **P3：** 真实配置走到 load_config 结束被接受，许可切分为 ho7b；配置摘要、16 个所列文件摘要各改一位都被拒；P1 的三个必败情形都被拒 [C33][C34][C35][C36][C37]。[N01]
- **P4：** 下表 15 条分支，没有一条在真实值下会拒。两条只能在正式运行中核实，第 2 节写明。[N01]
- **与补充 04 不同的两处**，第 3 节写明：第 5 步改为把复制件设成 000，因为 SSH 包装器不许在 W 下删文件（这一步没有触发）；交接物文件的复原 stat 在目录设回 0 之前做，因为权限为 0 的目录里的文件无法 stat。[N01]

## 1 复制记录

| 系统 | 复制件 | 摘要 | 字节 | 复制件权限 | 封存目录权限 前/后 | 文件权限 前/后 | 封存目录状态改变时间 前 → 后 |
|---|---|---|---|---|---|---|---|
| 20261006 | `W/inputs/handoffs/s20261006.bin` | 22650936…9e269 | 236889 | 0400 | 0 / 0 | 000 / 000 | 2026-12-06 14:01:53 → 2026-12-08 10:54:39 [C05][C55][C08] |
| 20261007 | `W/inputs/handoffs/s20261007.bin` | 49459486…2bcf0 | 236889 | 0400 | 0 / 0 | 000 / 000 | 2026-12-06 17:04:08 → 2026-12-08 10:54:48 [C06][C58] |
| 20261008 | `W/inputs/handoffs/s20261008.bin` | 90ef12f6…c8212 | 236889 | 0400 | 0 / 0 | 000 / 000 | 2026-12-06 20:06:02 → 2026-12-08 10:54:57 [C07][C60][C09] |

- 三次都打印了 DIGEST MATCH [C62][C63][C64]。状态改变时间的前后值按补充 04 第 1 节进 EVIDENCE；修改时间与大小前后不变，完整值在原始记录里 [C08]。[N01]
- 没有列任何目录，没有出现 `SEAL.json`，没有打印交接物内容。`handoffs` 目录权限 700 [C57]。[N01]
- 其余复制件（都是 0400）：`safe_keys_ho7b.json` a81ef6cd、`build_receipt_cl999b.json` 332ce77c、`references_cl965.json` c77f65a2 [C10][C11][C12]。[N01]
- **参照文件的来历。** 它与 CL965 的 `records/first_round_binding.json` 同摘要 c77f65a2；CL965 演练暂存时把这份记录原样写成 `input/references.json` [C14][C15]。生成脚本是 `prepare_references.py` c243e839 [C16]，读回记录 `reference_preparation.txt` 的 `binding_sha256` 就是 c77f65a2 [C17]。脚本的输入，由 `first_round_refs.read_binding` 按 CL965 补充 02 列的摘要读取：CL231 own 的 `MANIFEST.json`、`logs/runs_sha256.txt`、9 份 selection，以及 H_cv τ=0 的三份 CSV [C18][C19]。CL965 补充 02 的文件不在本件读取范围里，我没有打开，路径与摘要取自 CL965 报告 [C20]。资产目录原位作读取根，24 个文件的摘要表在 `verify_references_241.sh` [C21]。[N01]

## 2 P4：真实值与演练值不同的分支

| # | 分支（代码行） | 真实运行取值 | 演练取值 | 证据 | 判断 |
|---|---|---|---|---|---|
| 1 | 模式对（r3 第 141 行）[C81] | heldout / real | dev_heldout_loader / standin | P3 接受 [C33] | 过 [N01] |
| 2 | 批准摘要与许可切分（r3 第 295 行）[C82] | W/approval 两份副本，ho7b | 不经过 | 副本摘要 [C22][C66]，P3 接受 [C33][C34] | 过 [N01] |
| 3 | 载入规格切分（r3 第 310 行，载入模块第 175 行）[C83][C92] | ho7b | dev | P3 接受 [C33][C38] | 过 [N01] |
| 4 | 公共回执（r3 第 324、359 行）[C89][C77] | 已发布摘要钉住，h5 等于 ab698b23 | h5 为空 | P3 接受，三个必败被拒 [C35][C36][C37] | 过 [N01] |
| 5 | 回执与交接物、绑定摘要相等（r3 第 325 行）[C88] | 已发布副本 | 替身 | P3 接受 [C33] | 过 [N01] |
| 6 | 受保护回执字段名（r3 第 332、335 行）[C86][C93] | coverage_receipt_sha256、input_manifest_sha256 | coverage、source | P3 接受；P4 读数三个字段都在、绑住所配安全键 [C33][C39] | 过 [N01] |
| 7 | 读取隔离与拒读探针（r3 第 595、605 行）[C90][C78] | 探针 `W/inputs/denied_probe_cl999a.txt` | 演练目录下的探针 | 隔离规则按所列文件逐个授予，文件只给读文件权 [C23]；W/inputs 目录本身不在规则里 | 预期 EACCES，正式运行中核实 [N01] |
| 8 | 账本头身份（载入模块第 193 到 200 行）[C80] | ho7b、full、cl131-ledger-1、128、工具摘要 914a27ae、缓存头规范摘要 0d8a16bf、三个检查点 | 开发集账本 | 241 读数 [C25][C26][C27][C67][C68][C69][C28][C70][C71]；配置里的规格就取这些值 [C31] | 过 [N01] |
| 9 | 规格检查点等于绑定（r3 第 498 行）[C84] | 84e51bcd、e5faf007、2fc343be | 开发集同值 | 账本头读数与已发布绑定相同 [C28][C29] | 过 [N01] |
| 10 | 交接物身份模式（r3 第 372 行）[C79] | real | standin | cl449 写交接物时身份模式取绑定的模式 [C40]，三份绑定的模式都是 real [C41] | 过（未解码核实）[N01] |
| 11 | F0 列序与检查点（r3 第 633 行）[C85] | v5 代码写出的列序 | 同 | 交接物列序取 LabelFree 的列名 [C42]；回执代码清单为 8bc12a07 [C43]，与演练替身同一代码 | 过 [N01] |
| 12 | 安全键入口（`eligibility_from_safe_keys`） | 4817 行 | 开发集替身 | P4 读数：排序、唯一、规范序列化、覆盖完整，合格集等于窗口集 [C44][C45] | 过 [N01] |
| 13 | prejoin 暴露（cl965 `prejoin.py` 第 64 行）[C48] | 243 个城市日 | 开发集替身 | P4 读数：daily_flags 243 个日等于窗口的城市日集，tight 40 ⊆ wide 264 ⊆ 窗口集 [C46][C47][C72][C73][C74][C75] | 过 [N01] |
| 14 | 证据里的批准摘要（r3 第 668 行）[C76] | 写入两份批准摘要 | 写 null | 只记录，不拒 | 过 [N01] |
| 15 | 窗口属性与缓存窗口、分组相等（载入模块第 186、218 行）[C87][C91] | 属性 4817 行 | 开发集 | 属性行数 4817 [C45]，缓存窗口数 4817 [C49]；两集合是否相同要读缓存索引，本轮未读 | 正式运行中核实 [N01] |

- r2 演练里 P8 用的"真实模式替身配置"带空 h5，r3 会在 load_receipt 拒掉它。这是 P1 要的行为，不是新问题 [C37]。[N01]
- 第 7 条有一个前提：正式运行的私有目录不能包含 `W/inputs`，否则探针会落在可写可读的目录里。[N01]

## 3 偏离与说明

- **第 5 步改为设 000。** 第一版三个脚本被 SSH 包装器在本机拒掉，没有发出：它只许删 `/home/thsxw/cl131/` 下的文件 [C50]。改出的版本在摘要不符时把复制件设成 000 并停下；三次都是 DIGEST MATCH，这条路径没有走到 [C62][C63][C64]。旧脚本留档。[N01]
- **复原 stat 的顺序。** 第 4 步写的是先复原两处再 stat。权限为 0 的目录里的文件无法 stat，所以文件先设回 000 并 stat，目录再设回 0 并 stat，然后两者一起判 RESTORE。脚本说明里写了这一点 [C51]。[N01]
- **P4 读数读了三份输入的内容。** 安全键、暴露、窗口属性在进程内比较，只打印计数与是非，不在 P3 之内，也没打开缓存与账本 [C52]。[N01]
- **探查写入。** 第一次只读探查在 `W/probe_supp04/tools` 写了一个读头字段的工具，在本件写入范围里 [C53]。[N01]
- **本机误操作一次。** 我在本机又误起了一个空的 `python -` 输入，什么也没执行，随即结束。[N01]
- P3 那次调用的读数显示 241 的 GPU0 被别的进程占满；本轮只用 CPU，没有碰别人的进程 [C54]。[N01]
- 第一次提交检查被拒：含竖线的正则行无法解析、一处代码行引用缺标签。本稿按检查改了行写法，没有改检查 [N01]。

## 4 交回清单

- `exec_glue\apply_heldout_r3.py` [C03]，对 r2 的逐行差异 `supp04\DIFF_apply_heldout_r2_to_r3.txt` [C24]。[N01]
- 真实配置 `supp04\config\config_ho7b_real.json` [C31]，241 上的同一份在 `W/inputs/config_ho7b_real.json` [C32]。[N01]
- 241 原始记录副本在 `supp04\records`（#6466、#6468 到 #6471、#6473、#6474），脚本在 `supp04\launch`，工具在 `supp04\tools`，摘要清单 [C04]。[N01]
- 下一步归「留出线7b」：写正式运行的 WALK、EVIDENCE 与派发。我停在这里。[N01]

SUPERSEDED-OK apply_heldout_r2.py r3 逐行差异的基准文件
SUPERSEDED-OK SUPPLEMENT_03_CL999A.md 补充 04 补充而不取代补充 03

```claims
C01 | sha | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_04_CL999A.md | e8e7bce0e22ac130bdba269b140f92988b33b6210cb940c0c896e5e48d0f9dd1
C02 | output | T5\cl999_heldout_protected_build_prep\CLAIMS_SUPPLEMENT_04_CL999A.txt | regex ^RESULT: PASS$ | exactly 1
C03 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 93d83f37ad4eb96c58b7aec0b5d19d07d4bb752409f227bf207153aba1f76824
C04 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\SHA256SUMS_CL999A_SUPP04.txt | 976b9fa1faec6b118c69ab4fe32070afe06a9a483b934a88b4215018ac8656a4
C05 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6468_stdout.txt | 15 | contains "copy s20261006.bin: sha256 22650936d0710d7bba02453f9cfcf7958349df2f96833aea4d8b52f0089e9269 bytes 236889 mode 400 owner thsxw"
C06 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6469_stdout.txt | 15 | contains "copy s20261007.bin: sha256 49459486355102a0cc6abd630f13ba7ec777f367f5b6028cf4cd2ddb2c52bcf0 bytes 236889 mode 400 owner thsxw"
C07 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6470_stdout.txt | 15 | contains "copy s20261008.bin: sha256 90ef12f61ab6f8273b2df7656b0975303b69f6a06071dc971a8da92cac0c8212 bytes 236889 mode 400 owner thsxw"
C08 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6468_stdout.txt | 11 | contains "after <SD>: mode 0 owner thsxw size 4096 mtime 2026-12-06 14:01:53"
C09 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6470_stdout.txt | 11 | contains "ctime 2026-12-08 10:54:57"
C10 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6471_stdout.txt | regex a81ef6cd1d039a3226ae01876f9b23e7370a0bc590e738239a1a39328062226c OK$ | exactly 3
C11 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6471_stdout.txt | regex 332ce77cf38500845624132fe1251fbfdbc921e83f6e0c2a20249b54abcd0721 OK$ | exactly 3
C12 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6471_stdout.txt | regex c77f65a271f1dcf2824a2ea7a79540ec4dde083698126d4fd49e8cce68fc1b6a OK$ | exactly 3
C13 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6471_stdout.txt | regex ^  CL984_s2026100[678]_a1_RECEIPT\.json [0-9a-f]{64} OK$ | exactly 3
C14 | sha | T5\cl965_heldout7b_apply_entry\exec\records\first_round_binding.json | c77f65a271f1dcf2824a2ea7a79540ec4dde083698126d4fd49e8cce68fc1b6a
C15 | line | T5\cl965_heldout7b_apply_entry\exec\make_stage_bundle.py | 18 | contains "files['input/references.json'] = (source / 'records/first_round_binding.json').read_bytes()"
C16 | sha | T5\cl965_heldout7b_apply_entry\exec\prepare_references.py | c243e839674b57d3b377d710a61f8dc040bd03918e4bf49f71e42f53ce71b8c6
C17 | output | T5\cl965_heldout7b_apply_entry\exec\records\reference_preparation.txt | regex ^\{.binding_sha256.: .c77f65a271f1dcf2824a2ea7a79540ec4dde083698126d4fd49e8cce68fc1b6a | exactly 1
C18 | line | T5\cl965_heldout7b_apply_entry\exec\first_round_refs.py | 44 | contains "manifest = json.loads(open_declared('runs/own/MANIFEST.json'))"
C19 | line | T5\cl965_heldout7b_apply_entry\exec\REPORT_CL965.md | 51 | contains "CL231 own/MANIFEST.json、运行清单及 9 份最终 selection"
C20 | line | T5\cl965_heldout7b_apply_entry\exec\REPORT_CL965.md | 63 | contains "657e68790d81f2570392c39e6ab74e25a15f561fededfde33f5c346fd952c0bd"
C21 | sha | T5\cl965_heldout7b_apply_entry\exec\verify_references_241.sh | 15447938de23215b3218d3968e36eb2150c5b492fd3fd5a585bbcc4ef23d0db9
C22 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6466_stdout.txt | 40 | contains "816d8a181895559d414bc02c273c9560529da8ec8d71855f975a89e69a49e11f  APPROVAL_RECORD_7B_DRAFT_v3.md"
C23 | line | T5\cl965_heldout7b_apply_entry\exec\read_isolation_retry.py | 50 | contains "rights &= READ_FILE"
C24 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\DIFF_apply_heldout_r2_to_r3.txt | 0ba3435cdb68e518d7c3331fa5181ffa8f4e9f475cc452717c9547057c6b69e8
C25 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6466_stdout.txt | 112 | contains "914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26"
C26 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6466_stdout.txt | 92 | contains "0d8a16bff873df7f83af6394a8a54a8555418d132a4060c9c0ecc94cd634db03"
C27 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6466_stdout.txt | regex ^  .batch_size.: 128,$ | exactly 3
C28 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6466_stdout.txt | 117 | contains "84e51bcd26bffdcfdac323cc730616cc30ebc6f924a8735a054c123b4d03ff70"
C29 | output | T5\cl995_push_blindfit_seals\staging\push_cl995_2026-12-06\bindings\cl977_s20261006.json | regex .checkpoint_sha256.: *.84e51bcd26bffdcfdac323cc730616cc30ebc6f924a8735a054c123b4d03ff70 | exactly 1
C30 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6473_stdout.txt | 45 | contains "code files: 35 (expected 35 = 34 bound + driver)"
C31 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\config\config_ho7b_real.json | 8f09ae6d8e7f386e3eb74b7938bbb006e60d2f6b9bde5800674a49bcfa7c83e6
C32 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6473_stdout.txt | regex ^/home/thsxw/cl999_ho7b_decision/inputs/config_ho7b_real.json: OK$ | exactly 1
C33 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6474_stdout.txt | 80 | contains "CHECK P3 PASS"
C34 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6474_stdout.txt | regex ^  .[cd][a-z]+_digest_one_hex[a-z0-9_.:]*.: .REFUSED | exactly 17
C35 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6474_stdout.txt | regex ^  .p1_real_receipt_h5_one_hex_published_pin.: .REFUSED: 20261007: real-mode receipt is not the published receipt 2a6ee6a9 | exactly 1
C36 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6474_stdout.txt | regex ^  .p1_real_receipt_h5_one_hex_h5_rule.: .REFUSED: 20261007: public receipt status, h5, system or code manifest | exactly 1
C37 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6474_stdout.txt | regex ^  .p1_real_receipt_under_standin_rule.: .REFUSED: 20261007: public receipt status, h5, system or code manifest | exactly 1
C38 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6474_stdout.txt | 39 | contains "ho7b"
C39 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6474_stdout.txt | regex ^  .binds_configured_safe_keys.: true,$ | exactly 1
C40 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\worker.py | 294 | contains "'entry_version': 'cl449-blindfit-1.0', 'system': system, 'mode': b['mode'],"
C41 | output | T5\cl995_push_blindfit_seals\staging\push_cl995_2026-12-06\bindings\cl977_s20261008.json | regex .mode.: *.real. | exactly 1
C42 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\worker.py | 307 | contains "'f0_columns': lf.f0_names"
C43 | output | T5\cl995_push_blindfit_seals\staging\push_cl995_2026-12-06\receipts\CL984_s20261007_a1_RECEIPT.json | regex .code_manifest_sha256.:.8bc12a071cfb9083279758c8e36c1e683a6b35cdc5700e327380e37dc65ec1b2 | exactly 1
C44 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6474_stdout.txt | regex ^  .qualified_sorted_equals_windows.: true,$ | exactly 1
C45 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6474_stdout.txt | 133 | contains "CHECK P4-INPUTS PASS"
C46 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6474_stdout.txt | regex ^  .flag_days_equal_window_city_days.: true,$ | exactly 1
C47 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6474_stdout.txt | regex ^  .daily_flags.: 243,$ | exactly 1
C48 | line | T5\cl965_heldout7b_apply_entry\exec\prejoin.py | 64 | contains "if {tuple(flags['day']) for flags in exposure['daily_flags']} != day_keys:"
C49 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | 133 | contains "cached windows 4817"
C50 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | 12 | contains "ALLOWED_RM = ('/home/thsxw/cl131/',"
C51 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\tools\make_s4_handoffs_02.py | 9 | contains "a file inside a mode-0 dir cannot be stat-ed"
C52 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\tools\p4_inputs_01.py | 5383d21da6ade9987fd978c84f5b84e5efb120f52672c536c406d8f2808e61d8
C53 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6466_stdout.txt | 88 | contains "probe_supp04/tools/header_fields_01.py: OK"
C54 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6474_stdout.txt | regex ^0, [0-9]+ MiB, 100 %$ | exactly 1
C55 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6468_stdout.txt | 12 | contains "restore: chmod file rc 0, chmod dir rc 0, file mode 0, dir mode 0"
C56 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6468_stdout.txt | 13 | contains "RESTORE OK"
C57 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6468_stdout.txt | 7 | contains "handoffs dir: mode 700 owner thsxw"
C58 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6469_stdout.txt | 12 | contains "restore: chmod file rc 0, chmod dir rc 0, file mode 0, dir mode 0"
C59 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6469_stdout.txt | 13 | contains "RESTORE OK"
C60 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6470_stdout.txt | 12 | contains "restore: chmod file rc 0, chmod dir rc 0, file mode 0, dir mode 0"
C61 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6470_stdout.txt | 13 | contains "RESTORE OK"
C62 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6468_stdout.txt | 16 | contains "DIGEST MATCH receipt handoff_sha256"
C63 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6469_stdout.txt | 16 | contains "DIGEST MATCH receipt handoff_sha256"
C64 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6470_stdout.txt | 16 | contains "DIGEST MATCH receipt handoff_sha256"
C65 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6471_stdout.txt | regex ^  cl977_s2026100[678]\.json [0-9a-f]{64} OK$ | exactly 3
C66 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6466_stdout.txt | 41 | contains "14ecc30ad46600b984a77e89b26554b3bd3d8b1878e371c6709e08e9adb04e8a  APPROVAL_RECORD_7B_SIGNED.md"
C67 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6466_stdout.txt | regex ^  .split.: .ho7b.,?$ | exactly 4
C68 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6466_stdout.txt | regex ^  .store.: .full.,?$ | exactly 3
C69 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6466_stdout.txt | regex ^  .version.: .cl131-ledger-1.,?$ | exactly 3
C70 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6466_stdout.txt | 154 | contains "e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645"
C71 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6466_stdout.txt | 191 | contains "2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381"
C72 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6474_stdout.txt | regex ^  .tight.: 40,$ | exactly 1
C73 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6474_stdout.txt | regex ^  .wide.: 264,$ | exactly 1
C74 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6474_stdout.txt | regex ^  .tight_subset_wide.: true,$ | exactly 1
C75 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6474_stdout.txt | regex ^  .wide_subset_windows.: true$ | exactly 1
C76 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 668 | contains "'approval_sha256': APPROVAL_SHA256 if mode == 'real' else None"
C77 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 359 | contains "h5_ok = receipt.get('h5_sha256') == REAL_RECEIPT_H5_SHA256 if real else receipt.get('h5_sha256') is None"
C78 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 605 | contains "Path(config['denied_probe']).read_bytes()"
C79 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 372 | contains "identity['mode'] != mode"
C80 | line | T5\cl999_heldout_protected_build_prep\exec_glue\load_heldout.py | 193 | contains "need(lh['split'] == spec['split'] and lh['store'] == 'full'"
C81 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 141 | contains "('heldout', 'real')"
C82 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 295 | contains "split in OPEN_SPLITS"
C83 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 310 | contains "spec['split'] not in allowed_splits"
C84 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 498 | contains "spec['checkpoint_sha256'] != binding['inputs']['checkpoint_sha256']"
C85 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 633 | contains "identity['f0_columns'] != model.f0_names"
C86 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 332 | contains "missing = [role for role in PROTECTED_RECEIPT_ROLES if fields[role] not in protected]"
C87 | line | T5\cl999_heldout_protected_build_prep\exec_glue\load_heldout.py | 186 | contains "window attributes and cache windows differ"
C88 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 325 | contains "entry['handoff']['sha256'] != receipt['handoff_sha256']"
C89 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 324 | contains "load_receipt(entry['receipt'], int(sid), config['handoff_mode'] == 'real')"
C90 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 595 | contains "abi = restrict("
C91 | line | T5\cl999_heldout_protected_build_prep\exec_glue\load_heldout.py | 218 | contains "window attributes grouping differs from the cache"
C92 | line | T5\cl999_heldout_protected_build_prep\exec_glue\load_heldout.py | 175 | contains "need(spec['split'] in allowed_splits"
C93 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 335 | contains "protected[fields['safe_keys_sha256']] != config['safe_keys']['sha256']"
N01 | nocode | handoff copy record, input copies, r3 changes, real config, P3 readings, P4 branch table, deviations and hand-back for supplement 04
```
