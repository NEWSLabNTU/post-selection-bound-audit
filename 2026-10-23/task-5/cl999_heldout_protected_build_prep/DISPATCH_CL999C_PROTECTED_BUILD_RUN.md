# CL999C 派发：留出受保护构建正式运行（243 抽取与转换，241 建 H5、资格核对与构建回执）

Tier 2 - 判错的代价是正式构建停在半路或写出不能用的产物，丢的是时间与一次重跑；恢复途径：压缩包与共用地图都不改，两台的产物都能在新根目录重建；本派发不读任何真值，不删任何文件。
Action: launch pb243_job_v4.sh [C01] pb241_job_v4_r2.sh [C02]
写于 2026-12-07 13:12，会话「留出线7b」。收件方：执行会话「留出H5前提」，最近交付 `T5\cl999_heldout_protected_build_prep\exec_build\REPORT_CL999B_SUPP04.md` [C03]。依据：负责人已签 7b [C04]；负责人 23:17 的四项安排 [C05] 与 23:27 的更正 [C06]；负责人 12-07 取消 243 的 50 GB 占用上限、要求两台一恢复就跑 [C07]；走查表 [C08] 与证据清单 [C09]。本派发须经统筹会话把关放行后才执行。[N01]

## 0 要守的科学约束

- 只建确认侧清单里哈希选中的 243 段录制，不替补，不建另外 631 段 [C10]。[N01]
- 清单只做摘要、表头、行数三项核对；对清单只报行数，须为 243 [C11]。清单内容不进任何载荷、日志或控制台（补充 02 第 3 项的办法照旧）。[N01]
- 任何人都不打开场景、H5、安全键文件的内容；只有作业里的资格核对复制件按设计读 30 个评分位，只输出计数与安全投影。[N01]
- 不删任何文件：删除检查只查不删 [C12]。演练目录都留着。[N01]
- 不用 GPU；作业都 nice 19。[N01]
- 记下的连接代码摘要（批准记录要求写进运行派发 [C13]）：`apply_heldout_r2.py` 61dab67d…、`load_heldout.py` 04643ffd…，完整值见 [C14][C15]。本派发不运行它们。[N01]

## 1 步骤

**第 0 步**：核本派发旁的 CLAIMS 回执末行为 RESULT: PASS 且记着你收到的摘要；对每条依据，找有没有文件或已见状态与它相抵，有就停下报告。[N01]

**第 1 步（只读前提，每台一次调用）**：243 能连上 [C06]，241 能连上。只读报告：[N01]
- 两个正式根目录都不存在：243 `/mnt/disk1/thsxw/unitraj_av2_v1/cl999_heldout_build`、241 `/home/thsxw/cl999_heldout_build`；[N01]
- 243 `/mnt/disk1`、241 `/home` 的可用字节数；[N01]
- 243 压缩包目录的文件数与总字节数，与你 #6158 的读数相同 [C16]；[N01]
- 12-05 那个目录的修改时间仍是 10-23 那一刻 [C17]；[N01]
- 241 绑定写入器的摘要仍等于 #6159 的值 [C18]。[N01]
任一项不符或任一台连不上，停下报告，什么都不建。[N01]

**第 2 步（本机，只读）**：用清单核对脚本 [C19] 核确认侧清单（批准记录第 2 节所列文件）：期望摘要读自 `EXPECTED_HELDOUT_LIST_SHA256.txt` [C20]，表头参照开发集清单，期望行数 243。只报四行：摘要是否相等、表头是否相等、行数、判定。不通过即停，什么都不建。[N01]

**第 3 步**：在 243 正式根下照演练办法生成 `transfer/` 密钥对（根目录此时只含 `transfer/`），本机加密清单，只有密文进载荷。[N01]

**第 4 步：243 正式作业。** 用 243 启动模板 [C21] 新建模式，作业 [C01]，参数：[N01]
- PB_R 为上面的 243 正式根；PB_REHEARSAL=0；PB_ROWS=243；期望摘要文件内容取自 [C20]；
- PB_MARGIN=600000000000。依据：开发集每段录制的解开数据库平均约 1,643,986,242 字节 [C22]，乘 243 约 400 GB，加场景与地图副本约 420 GB；这是估计，取 600 GB 作启动门槛。
作业脱离会话跑。读状态的时点由你定，只读、只打计数与判定。作业结束（有 `job_end.txt`）时，核 list 到 after 各段都有完成标记、没有 `job_stopped_at.txt`。[N01]

**第 5 步：241 写入前核峰值。** 只用计数：241 侧峰值约为 243 场景目录字节数加两份 H5（按场景数乘演练每场景 H5 字节数）。超过 241 `/home` 当时可用空间的十分之一即停下报告 [C23]。[N01]

**第 6 步：241 正式作业。** 用 241 启动模板 [C24] 新建模式，作业 [C02]，参数：PB_T 为 241 正式根；PB_REHEARSAL=0；PB_SRC243 为 243 正式根；PB_LIMIT_BYTES=80000000000（补充 04 第 2 项）[C25]；PB_MARGIN=300000000000（两份 H5 约 83 GB 加场景，约 3 倍余量）。作业结束时核 pull 到 receipt 各段都有完成标记、回执检查 33/33 且模式为 production。[N01]

**第 7 步：结束读数。** 两台各读一次可用空间与正式根字节数（留空间回执 [C26]）；在本机用计数器数本轮所有调用的请求与输出里清单录制编号的出现次数，须为 0。[N01]

## 2 报告只写这些（计数、摘要与判定，不写任何名字）

- 第 1、2 步的读数；清单行数（须为 243）。[N01]
- 243：overlap20 的整数；分片匹配数与无分片录制数；Task B 选出的锚点数；覆盖计数；场景数；删除检查的删除数（须为 0）。[N01]
- 241：mcheck 计数（清单外录制、无锚点的清单录制、场景摘要不符）；两遍 0.h5 与 provenance 的判定与摘要；资格计数（含 partial_excluded）；构建回执的摘要与 `input_manifest_sha256`。[N01]
- 两台的起止可用空间与正式根字节数；各段时长；清单编号计数。[N01]

## 3 停下的情形与可以自己处理的事

- 任一段停下（有 `job_stopped_at.txt`）或出现部分输出：停下报告，不清理、不改脚本、不在原根目录重跑。[N01]
- 只有连接问题、而作业里还没开始任何一段时，可以用启动模板的续跑模式在同一根目录重试，事后记下。[N01]
- 不懂的地方停下问，不猜。不要把未通过的检查改到通过。[N01]
- 下一步归我：报告到后，我追加实际输入清单摘要的记录，然后派缓存与前向一步。[N01]

```access
READ   | pc  | T5\cl999_heldout_protected_build_prep
READ   | pc  | T5\cl997_heldout7b_approval_package
READ   | pc  | D:\Codex\NewsLab RTX5090\数据集\split_registration_v2\confirmation_recordings.csv
WRITE  | pc  | T5\cl999_heldout_protected_build_prep\exec_build
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 243 | /mnt/disk1/thsxw/unitraj_av2_v1
WRITE  | 243 | /mnt/disk1/thsxw/unitraj_av2_v1/cl999_heldout_build
READ   | 241 | /home/thsxw
WRITE  | 241 | /home/thsxw/cl999_heldout_build
FORBID | pc  | T5\cl149_seed2_usability_gate
```

```claims
C01 | exec | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb243_job_v4.sh | c4a77316a930dda0447cf4d1e02ce65fba0faa5058212df807eb194176c0b0d9
C02 | exec | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb241_job_v4_r2.sh | 770767f127398c93ce6d3b7a460e146ee6aedf0977642e2aafaa645a708ae908
C03 | sha | T5\cl999_heldout_protected_build_prep\exec_build\REPORT_CL999B_SUPP04.md | fceccdc2b4c46f4defbe3945d98bcaf51e44fd1e11bd2d693132da6a600e1353
C04 | sha | T5\cl997_heldout7b_approval_package\APPROVAL_RECORD_7B_SIGNED.md | 14ecc30ad46600b984a77e89b26554b3bd3d8b1878e371c6709e08e9adb04e8a
C05 | ruling | T5\cl998_push_7b_approval\OWNER_MESSAGE_2026-12-06_2317.txt | 2 | contains "③ 写受保护构建派发"
C06 | ruling | T5\cl999_heldout_protected_build_prep\OWNER_MESSAGE_2026-12-06_2327.txt | 2 | contains "243能连上"
C07 | ruling | T5\cl999_heldout_protected_build_prep\OWNER_MESSAGE_2026-12-07_1303.txt | 11 | contains "50 GB 上限按我刚才的决定取消"
C08 | sha | T5\cl999_heldout_protected_build_prep\WALK_CL999_PROTECTED_BUILD_20261207.md | 24cd3d84309d9322aa86ca8195cfc4281c783d0f34963bfda42d3b43bcaab224
C09 | sha | T5\cl999_heldout_protected_build_prep\EVIDENCE_CL999_PROTECTED_BUILD_20261207.md | 74ca8877188be588146f73dfa2ded0cb2fd8e84b100c1e396551f0e26f697fc5
C10 | line | T5\cl997_heldout7b_approval_package\APPROVAL_RECORD_7B_DRAFT_v3.md | 36 | contains "只构建哈希选中的 243 段录制"
C11 | ruling | T5\cl997_heldout7b_approval_package\OWNER_SIGNATURE_7B_2026-12-06_2312.txt | 5 | contains "只报确认侧录制清单的行数，须为 243"
C12 | line | T5\cl997_heldout7b_approval_package\APPROVAL_RECORD_7B_DRAFT_v3.md | 42 | contains "任何删除（按第 8 项第 3 节另行裁定）"
C13 | line | T5\cl997_heldout7b_approval_package\APPROVAL_RECORD_7B_DRAFT_v3.md | 39 | contains "摘要写进运行派发"
C14 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r2.py | 61dab67dd90bac715e0ed10ad79032fb49f1fd8eb52946b9830063a2cf56c596
C15 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\load_heldout.py | 04643ffdaae1e3637211c5c50b425969020e9542f7ab95dc3ca5f45a663a5300
C16 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6158_10.4.42.243\stdout.txt | 28 | contains "regular .zip files directly inside: 11, total bytes 1210154842352"
C17 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6200_10.4.42.243\stdout.txt | 2 | contains "published: modify 2026-10-23 00:14:01.535081699 +0800"
C18 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6159_10.4.42.241\stdout.txt | 31 | contains "base_dataset_provenance_cl133.py: 651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7"
C19 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb_listcheck.py | f14d293fd3f92e0c88c8541d32a2d9468795cb97720d06419ad3f9f5dc70a6f7
C20 | sha | T5\cl999_heldout_protected_build_prep\EXPECTED_HELDOUT_LIST_SHA256.txt | a0a89a0db687c37831abf33880bf7079ebce01c0766d7ca6d3f803aafd0ffc9b
C21 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\launch_243_v2.sh.in | 4886ccaf6ac65d4871a2cdbb8d5d53c3035a57a9dfb43809f9aa5a10acaabff3
C22 | sha | T5\cl999_heldout_protected_build_prep\dev_list_development_v2_full_recordings.csv | 8998cbaa6b69655307d024c820ae6d3e4d5964a86f582b41f96b290863bac2df
C23 | line | T5\cl997_heldout7b_approval_package\CRED_7B_ITEM08_LEDGER_RETENTION_BUDGET_FINAL_v2.md | 35 | contains "超过当时可用空间的 10% 即停下报告"
C24 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\launch_241_v3.sh.in | eca59c11559ab8ad19f5d1816e0d7cbe23c5c46206615d36d62a51c1f39a8a2e
C25 | sha | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_04_CL999B.md | e7cd26c302584549e52ae9353fa91260e568f52aa637d00a1eb866ac294c845a
C26 | line | T5\cl968_heldout7b_cl965_supp01\CRED_7B_ITEM09_MACHINE_BINDING_v3.md | 33 | contains "留空间回执"
N01 | nocode | constraints, steps, report contents and stop conditions of the run; the 1,643,986,242-byte per-recording mean is my computation over the bound development list's uncompressed_db_bytes column
```
