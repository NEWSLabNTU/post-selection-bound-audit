# 派发 CL999A：留出集无标签套用入口的连接代码（写好、在开发集上演练一次、记摘要；在受保护构建开始之前）

Tier 1 - 写错的代价是批准后串联已绑模块的代码出错或偷换模块，要到套用阶段才暴露；恢复途径：本件只写代码与开发集演练，可重做；不碰任何留出输入。
Action: run apply_dev_retry.py [C01]
写于 2026-12-06 23:32，会话「留出线7b」。收件方：负责人新开的 Claude Code 会话，会话名「留出套用连接」[N01]。原来做 CL965 的会话已找不到，本件按新会话写，背景都在第 0 节所列文件里 [C02]。依据：负责人已签 7b [C03]；已签批准记录规定连接代码在受保护构建开始之前写好并记下摘要，摘要写进运行派发，只能按所列摘要原样载入模块，标签前可读的只有已登记的计数与合并位 [C04]；负责人 23:17 要求写连接代码、只按已绑定版本原样载入、写完记摘要 [C05]。[N01]

SUPERSEDED-OK REPORT_CL965_STAGE2.md 同目录的 CAP_CHECK 报告是同一阶段的补充交付，不取代第二阶段报告

SUPERSEDED-OK ssh_log.py 同目录较新的 ssh_log_cl447_s15.py 是 CL447 专用变体，不是取代关系

## 0 背景与先读（新会话）

先读完这些再动手，读不到就停下问：[N01]

- 第一阶段报告与接口 [C17][C12]，241 上那次成功演练的重试说明 [C18] 与启动脚本 [C19]；演练根目录在 241 的 `/home/thsxw/cl131/cl965_apply_entry/stage1_r2_retry`，输入、代码与验收计划都在里面 [C19]。[N01]
- 第二阶段报告与接口 [C02][C20]；位移份额模块的接口与调用次序 [C21]。[N01]
- 已签批准记录第 3、4 节 [C04]。[N01]
- 连 241 只经 SSH 包装器 [C22]，每次先执行 `nvidia-smi` 与 `free -g`；不碰别人的进程与 MPS 服务，不用 sudo。[N01]

## 1 要写的东西

`apply_heldout.py`：留出集的套用入口驱动，从你在 241 上跑通的第一阶段演练入口 `apply_dev_retry.py` [C01] 改出。它把下列已绑模块串成一次运行，模块本身一个字节不改：[N01]

- 第一阶段清单所列文件 [C06]；第二阶段源文件绑定所列文件 [C07]；位移份额模块 `prelabel.py`、`displacement.py`、`bands.py`、`postlabel.py` [C08][C09][C10][C11]。[N01]
- 每个模块在导入或执行之前先按上列摘要核字节，不符即停；导入路径只来自一个固定目录，不从环境变量或当前目录取。[N01]

要守的性质（实现由你定）：[N01]

1. 输入只有获批的无标签输入：受保护构建给出的安全键与资格标志、决策时缓存与 F0、三个系统的无标签账本、三份盲终拟合交接物、首轮参照、暴露标志；不读 H5、场景未来、标签、评分。读集隔离沿用第一阶段的做法 [C12]。[N01]
2. 三份真实交接物只在真实运行时由路径与回执里的交接物摘要核对后载入 [C13]；本次演练用你演练时的替身交接物，不打开真实交接物。[N01]
3. 标签前可读的输出只有退出状态、各项计数与位移份额三项核对的合并位 [C14]；其余全部写进私有保存区并记摘要。[N01]
4. 输出的封存包按规格第 8 条全部内容与 v1.1 位移份额清单组织，每系统一份，记每个文件的摘要 [C15][C16]。[N01]
5. 驱动到封存为止，不含任何连接标签的代码路径。[N01]

## 2 要做的事

1. 第 0 步：本派发旁的 CLAIMS 回执末行 PASS 且摘要等于你收到的字节；上列模块摘要逐个与 C06–C11 相符。不符即停。[N01]
2. 写 `apply_heldout.py` 与它的验收计划（每条性质一行：检查脚本、一个必须通过的情形、一个单字段违规应当被拒的情形；违规情形没被拒的那一行不接受），计划摘要在第一次运行前记下。[N02]
3. 在 241 上用你演练过的开发集无标签输入与替身交接物，在新建的一次性目录里跑一次 `apply_heldout.py` 全程到封存包；核对它与 `apply_dev_retry.py` 的演练结果在相同输入上逐字段相同，差异逐条说明来源 [C01]。[N01]
4. 写一张走查表：真实运行时每一步跑什么（文件:行）、在哪个进程、读什么、留下什么状态、能在哪里失败、失败时花掉了什么；哪些步骤本次演练没有走到。[N01]

## 3 约束

- 不碰任何留出输入：不打开封存切分清单、不连 243、不读留出场景或 H5；不打开三份真实交接物与盲终拟合的封存目录 [C13]。[N01]
- 已绑模块不改；需要改才能串起来时停下报告，不要改。工程问题在这些约束内自行解决，记进报告。[N01]
- 不打开名字含 truth、真值、sealed、封存、confirmation、judgement 的路径，不打开开发集访问日志。看不懂就经负责人问，不要猜。[N01]

## 4 交付

`T5\cl999_heldout_protected_build_prep\exec_glue\`：`apply_heldout.py` 与它的摘要、验收计划与摘要、演练记录与比对结果、走查表、报告 `REPORT_CL999A.md`（最前面写驱动摘要、演练是否与旧入口逐字段相同、没有走到的步骤）。交付后停下，由「留出线7b」把关。[N01]

```access
READ   | pc  | T5\cl965_heldout7b_apply_entry
READ   | pc  | T5\cl949_heldout_v1_1_scripts\exec_r2
READ   | pc  | T5\cl997_heldout7b_approval_package\APPROVAL_RECORD_7B_DRAFT_v3.md
READ   | pc  | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md
READ   | pc  | T5\cl943_keyan2_heldout_v1_1_freeze
WRITE  | pc  | T5\cl999_heldout_protected_build_prep\exec_glue
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 241 | /home/thsxw/cl131
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env
WRITE  | 241 | /home/thsxw/cl999_glue_rehearsal
FORBID | 243 | *
FORBID | 241 | /home/thsxw/cl131/cl449_blindfit/real_fit
FORBID | pc  | T5\cl149_seed2_usability_gate
```

```claims
C01 | exec | T5\cl965_heldout7b_apply_entry\exec\apply_dev_retry.py | c66dd89c2e9a207be691789e35ac3a054e0f7b6a505c312189870fa148c0d009
C02 | sha | T5\cl965_heldout7b_apply_entry\exec2\REPORT_CL965_STAGE2.md | d2b097ac294cea266d65a52dee5381fd7690fba566c1c77786511f236e07fc29
C03 | sha | T5\cl997_heldout7b_approval_package\APPROVAL_RECORD_7B_SIGNED.md | 14ecc30ad46600b984a77e89b26554b3bd3d8b1878e371c6709e08e9adb04e8a
C04 | sha | T5\cl997_heldout7b_approval_package\APPROVAL_RECORD_7B_DRAFT_v3.md | 816d8a181895559d414bc02c273c9560529da8ec8d71855f975a89e69a49e11f
C05 | ruling | T5\cl998_push_7b_approval\OWNER_MESSAGE_2026-12-06_2317.txt | 2 | contains "写套用入口的连接代码，只按已绑定版本原样载入模块，写完记下摘要"
C06 | sha | T5\cl965_heldout7b_apply_entry\exec\SHA256SUMS_CL965.txt | d1cb1eb56c3b145de077234e0cdbe4307e193dca9f8cc7a2291a7be6259dc46f
C07 | sha | T5\cl965_heldout7b_apply_entry\exec2\SOURCE_BINDINGS_CL965_STAGE2.txt | f87f5b0c2014f1d9daa9cc9d049f57414e13642ad4eec2561170f18171efd721
C08 | sha | T5\cl949_heldout_v1_1_scripts\exec_r2\prelabel.py | 0bfe9ee2b4f6718274c8e59025fc780ffbac74933442b7b42d8838be8b6cbdb1
C09 | sha | T5\cl949_heldout_v1_1_scripts\exec_r2\displacement.py | 7dfaef9a6d42be31e958b0841d7e1cfe6d65cf1a658a63c186ead768827825e6
C10 | sha | T5\cl949_heldout_v1_1_scripts\exec_r2\bands.py | 9d394c0ecb2e3f8a61afffb49feb2313f8185a6a411e9636aeb17eb79db8a80e
C11 | sha | T5\cl949_heldout_v1_1_scripts\exec_r2\postlabel.py | 1fadad15f1484a50f25398e8a6526c50421d8c8a0f6b29f04455ed8b0ff2eb66
C12 | sha | T5\cl965_heldout7b_apply_entry\exec\INTERFACE_CL965.md | 8bed3cd0ee21c884987bfc8680cc65bd4a0160dca485d2b1b88283fb111545c1
C13 | sha | T5\cl997_heldout7b_approval_package\CRED_7B_ITEMS_03_04_05_11_v2.md | 7f5e5f8d729fad7c694cd38a961f0a1b8470846c72974fcad7589fd1b33097cc
C14 | line | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | 93 | contains "它列入 7b 所绑定的无标签套用入口的日志边界"
C15 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 104 | contains "Before **one** label join, seal the ordered keys"
C16 | line | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | 44 | contains "封存清单并入 7b 的账本保留内容"
C17 | sha | T5\cl965_heldout7b_apply_entry\exec\REPORT_CL965.md | 0ae03ab7c347f46c3ca5134c2f1c746328761d572b84ec3d14385f27bc00861f
C18 | sha | T5\cl965_heldout7b_apply_entry\exec\RETRY_CL965_R2.md | 6c3f9a1214f1ccb130d9db483d0275545c7efeddf415382fffa44957d8812986
C19 | line | T5\cl965_heldout7b_apply_entry\exec\launch_r2_retry.sh | 4 | contains "root=/home/thsxw/cl131/cl965_apply_entry/stage1_r2_retry"
C20 | sha | T5\cl965_heldout7b_apply_entry\exec2\INTERFACE_CL965_STAGE2.md | 39f6155736c2f5dd8ff0ba8e1f24ef344ef52d48d5aac202b728dbf50cbc82bb
C21 | sha | T5\cl949_heldout_v1_1_scripts\exec_r2\INTERFACE.md | d079a4fdc2a90978bad9d927de18d1cfe8ad72b475bb354f97b5fb88b1ab41a0
C22 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
N02 | nonacceptance | the failing cases belong to the executor's own acceptance plan; this dispatch names no failing case itself
N01 | nocode | scope, properties and constraints of the glue-writing task; the rehearsed entry carries the exec claim
```
