# CL999A 补充 03：正式套用前，驱动在真实模式下会拒掉三张真实回执；改出 r3，并把真实交接物按摘要复制进套用输入目录

Tier 1 - 判错的代价是正式套用在配置阶段被拒，或为了过拒而放松检查；恢复途径：本件只改连接代码、复制按摘要核过的文件、在配置阶段做只读探查，不读留出缓存，不解码交接物，可重做。
Action: run apply_heldout_r2.py [C01]
写于 2026-12-08 10:16，会话「留出线7b」。收件方：「留出套用连接」，最近交付 `exec_glue\REPORT_CL999A_SUPP01.md` [C02]。本件补充派发 CL999A、补充 01 与补充 02 [C03]。[N01]

## 0 我走查真实路径时发现的两处

1. **回执的 h5 字段。** r2 的 `load_receipt` 要求回执的 `h5_sha256` 为空，否则拒 [C04]。三张真实盲终拟合回执是 SUCCESS，`h5_sha256` 记的是盲终拟合读过的开发集 H5，即 ab698b23 [C05]；cl449 回执写法规定 SUCCESS 时这一项照填 [C06]。所以 r2 在真实模式的配置阶段就会拒掉三张回执。演练用的是替身回执，这一行没有走到。这是我把关 CL999A 时漏的：我没拿真实回执的字段去对驱动的检查。[N01]
2. **交接物的位置。** 真实交接物由 cl449 写在运行根下的 `sealed/s<系统>/HANDOFF.bin` [C07]，运行根是 `/home/thsxw/cl131/cl449_blindfit/real_fit/s<系统>` [C08]。这个路径含驱动禁用片段表里的 `real_fit` 和 `sealed` [C09]，在配置阶段会被拒。补充 02 第 4 条已定：禁用片段表不改，受保护构建的文件按摘要复制进套用的无标签输入目录再读 [C10]。交接物、绑定、回执照同一做法。[N01]

## 1 要守的性质

- **P1 真实回执只认三张已发布的。** 真实模式下，回执的 `h5_sha256` 必须等于 cl449 `realbind.py` 绑定的开发集 H5 摘要 [C11]，空值或其他值都拒；替身模式维持原规则。三张回执的文件摘要必须分别等于 7b 批准草稿第 26 行列的三个值 [C12]。必败情形：真实回执的 h5 改一位要被拒；替身回执带非空 h5 要被拒。[N01]
- **P2 交接物只按摘要搬，不解码。** 每个系统只读 `HANDOFF.bin` 这一个确切路径，不列 `sealed` 或 `real_fit` 下的任何目录。复制到套用输入目录后，摘要必须等于回执里的 `handoff_sha256`。绑定用已发布的那份，摘要等于回执的 `binding_sha256` [C13]。禁用片段表不改。[N01]
- **P3 真实配置在配置阶段过一遍。** 用正式运行将用的真实配置，只走到 `load_config` 结束：代码核对、批准摘要、所列文件逐个摘要核对、回执与受保护回执。不读留出缓存与账本内容，不解码交接物，不前向。必败情形：配置摘要改一位，或任一所列文件摘要改一位，都在这一阶段被拒。[N01]
- **P4 真实值与替身值不同的分支，逐条列出。** 从 `load_config` 到封存，凡是按模式、交接物模式或回执字段分支的检查，都列出真实运行会取的值和演练取的值。演练没走到真实值的，写明证据（代码行或探查读数）说明会过。像第 0 节第 1 条那样会拒的，也报出来。[N01]

## 2 交回与停下

- 交回：r3 驱动与它对 r2 的逐行差异、三份交接物的复制记录（只给摘要与字节数）、真实配置文件及其摘要、P3 的探查读数、P4 的分支表，以及按 v6 提交检查的报告。下一步归我：用 r3 写正式运行的 WALK、EVIDENCE 和派发。[N01]
- 停下：任一份交接物、绑定或回执的摘要对不上；P3 在配置阶段之外读了任何留出内容；或要改禁用片段表、v5 代码清单、已绑模块才能过。停下报告，不改检查让它通过。[N01]
- 不懂的地方停下问，不猜。[N01]

```access
READ   | pc  | T5\cl999_heldout_protected_build_prep
READ   | pc  | T5\cl995_push_blindfit_seals\staging\push_cl995_2026-12-06
READ   | pc  | T5\cl449_heldout_blind_fit_entry\code
READ   | pc  | T5\cl997_heldout7b_approval_package
READ   | pc  | T5\cl965_heldout7b_apply_entry\exec
WRITE  | pc  | T5\cl999_heldout_protected_build_prep\exec_glue
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 241 | /home/thsxw/cl999_ho7b_decision
WRITE  | 241 | /home/thsxw/cl999_ho7b_decision/inputs
READ   | 241 | /home/thsxw/cl131/cl449_blindfit/real_fit/s20261006/sealed/s20261006/HANDOFF.bin
READ   | 241 | /home/thsxw/cl131/cl449_blindfit/real_fit/s20261007/sealed/s20261007/HANDOFF.bin
READ   | 241 | /home/thsxw/cl131/cl449_blindfit/real_fit/s20261008/sealed/s20261008/HANDOFF.bin
```

SUPERSEDED-OK SUPPLEMENT_02_CL999A.md 本件是补充 03，补充而不取代补充 02

```claims
C01 | exec | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r2.py | 61dab67dd90bac715e0ed10ad79032fb49f1fd8eb52946b9830063a2cf56c596
C02 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\REPORT_CL999A_SUPP01.md | 803526c06c502aba575b261458fd6f77eaa40d0b09d17d4734d1ffddfa65e7fc
C03 | sha | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_02_CL999A.md | 1eb1ce655c6b074ff8d283efc599c4356eb56d39424f60691bc0f04c11818c3f
C04 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r2.py | 344 | contains "receipt.get('h5_sha256') is not None"
C05 | output | T5\cl995_push_blindfit_seals\staging\push_cl995_2026-12-06\receipts\CL984_s20261006_a1_RECEIPT.json | regex .h5_sha256.:.ab698b23ecddc4420488e6f5a345eb6dde27cabe2aa3814a0feb6765df0134fa | exactly 1
C06 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\receipt.py | 89 | contains "or handoff_sha256 is not None or h5_sha256 is not None):"
C07 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\supervisor.py | 360 | contains "sealed = os.path.join(run_root, 'sealed', 's%d' % system)"
C08 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\realbind.py | 7 | contains "CANONICAL_ROOT = '/home/thsxw/cl131/cl449_blindfit/real_fit/s%d'"
C09 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r2.py | 127 | contains "'real_fit', 'cl149_seed2_usability_gate'"
C10 | line | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_02_CL999A.md | 29 | contains "受保护构建的安全键与回执按摘要复制进套用的无标签输入目录再读"
C11 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\realbind.py | 18 | contains "H5_SHA256 = 'ab698b23ecddc4420488e6f5a345eb6dde27cabe2aa3814a0feb6765df0134fa'"
C12 | line | T5\cl997_heldout7b_approval_package\APPROVAL_RECORD_7B_DRAFT_v3.md | 26 | contains "bb1cb5848b46e9f89709bf0f65660cc7aa9828e29078df474365529f24070317"
C13 | sha | T5\cl995_push_blindfit_seals\staging\push_cl995_2026-12-06\bindings\cl977_s20261006.json | 531d979e3bd1db1237e79e8848a20e32d92047a7c80892a423b2a2e5f0c0cf41
N01 | nocode | findings, properties to hold, return items and stop conditions for the driver r3 and the real-input staging
```
