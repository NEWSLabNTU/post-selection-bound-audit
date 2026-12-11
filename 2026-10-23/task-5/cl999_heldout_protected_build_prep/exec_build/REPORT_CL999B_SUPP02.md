# CL999B 补充 02 报告：两边新子根从头整链重跑走通，正负对照 243 19 项、241 8 项全过；两处不符照实报：目录条目 15 个而非 20 个，241 停点消息没写段名 [C01][C40][C60]

Tier 1 - 判错的代价是正式受保护构建用了没核过的脚本，或在一处没解释的计数差上放行；恢复途径：本件只写了 243 `v3`、241 `r2` 两个演练根与本机 exec_build，正式构建没有开始，按所列记录重核即可。[N01]
Action: none
写于 2026-12-07 01:15，执行会话「留出H5前提」。补充 02 [C01]，回执 [C02]。交给「留出线7b」。[N01]

## 0 结论（先读这里）

- **整链：走通了，开发集 3 段录制、55 个锚点。** [N01]
  - 243 `v3` 新建运行 #6195：解密清单、清单核对、overlap20、分片清单、抽取、地图、Task B、Task D、读者、覆盖、摘要、receipt243、删除检查，控制 19 项全过 [C40]。
  - 241 `r2` 新建运行 #6196：拉取、计划、mcheck、两遍构建、逐字节比较、资格判定（复制件）、构建回执，控制 8 项全过 [C60]；0.h5 两遍相同，摘要 1033df33 [C61]。
  - 241 部分状态停点 #6199：停下了，没有重算、没有覆盖 [C80][C81]。
- **不符一：12-05 那个目录现在有 15 个条目，12-05 记录写的是 20 个。** [N01]
  - 实得：条目 15、重合 0、形如录制编号的 15 [C41]。期望 20 来自 12-05 记录 [C90]。验收计划 B3 行把 20 写成期望值 [C91]，所以 **B3 不通过**，我没有改期望值。
  - 目录本身自 2026-10-23 00:14:01 起没有变过（修改与变更时间都是这一刻）[C42]，所以不是 12-05 之后有人删了条目。
  - 两种可能，我都没查证：12-05 的遍历进了下层目录，所以打印的名字多于顶层条目数；或 12-05 的 20 是数错了。分开这两者的办法是读 12-05 那次遍历的命令（它的请求脚本，不是输出），看它下不下层。那份输出里禁开的那一段我没开，也不会开。[N01]
  - 后果：如果是第一种，overlap20 只数顶层条目，会漏掉下层的名字。正式构建前要定：照 15 个顶层条目报，还是改成数到 12-05 遍历的同一深度。交裁定，见第 4 节第 1 条。
- **不符二：241 停点消息把输出路径当成了段名。** [N01]
  - 停点写的是 `partial_/home/.../r2/safe: ... exists without .../r2/safe.done` [C82]，不是计划 B6 行要的“写明 partial_elig”[C92]。
  - 原因：`done_or_partial` 先 `shift` 再用 `$1` 拼消息 [C83]，所以 `$1` 已经是第一个输出路径。243 作业 v3 同一处一样 [C84]，241 作业 v1 也一样 [C85]。
  - 行为本身对：停在 elig 段前，elig 输出未动，停点与结束相隔 1 毫秒 [C81][C86]。
  - 我没有改：CL999B 第 3 节写“已演练的部件不改；需要改时停下报告”。修法是一行：先 `local s=$1`，消息里用 `$s`。交裁定，见第 4 节第 2 条。[C83][N01]
- **没有走的：** 真清单、正式根、真正删除（补充 02 第 5 项不删）、正式 H5 摘要。三个旧演练目录与两个新目录都留着。[N01]

## 1 第 0 步

补充 02 的摘要 ddc7349e [C01]，回执 `CLAIMS_SUPPLEMENT_02_CL999B_2.txt` 结果 PASS [C02]，并记着收到的摘要 [C03]。理由里没有找到与文件或已见状态相抵的。[N01]

## 2 逐项结果（补充 02 第 1 节）

1. **复制件。** `prod\protected_eligibility_param_v1.py` [C10]，由 `scripts\make_elig_copy.py` [C11] 从原件 ecf79acd [C12] 生成。行数不变。[N01]
   - 改了：第 66 行加参数；第 73 行写死的摘要换成注释；第 75 行错误文字；第 143–144 行多收一个末位参数。行差 [C13]。
   - 241 elig 段先比两遍构建的 0.h5 摘要相等，再把它传入 [C61][C62]。
   - 正对照 P1：同一 H5 上原件与复制件的计数行和投影逐字节相同 [C63]。P2：与 #6183 的相同 [C64]。
   - 负对照 N13：参数末位十六进制改一个字符，退出 1，不写投影 [C65]。
2. **243 正式根** 记为 `/mnt/disk1/thsxw/unitraj_av2_v1/cl999_heldout_build`。本轮没有碰它。[N01]
3. **清单传送。** 办法是密文进载荷、明文只在 243 解出。[N01]
   - 243 上生成 RSA-3072 密钥对，私钥权限 600、2484 字节，不出 243 [C43]。
   - 本机 `scripts\pb_encrypt_list.sh` [C14] 用临时 AES-256-CBC 密钥加密清单；这把密钥再用 243 公钥（RSA-OAEP、SHA-256）加密。只打印路径、字节数、摘要 [C15]。
   - 启动时 243 用 `prod\pb_list_decrypt.sh` [C16] 解出 792 字节 [C44]，list 段 PASS [C45]。控制 C6 再解一次 PASS [C46]；N13 密文改 1 字节被拒 [C47]。
   - 演练要求：本轮 5 次调用的 request.txt 与 stdout 里，3 个开发集录制编号共出现 0 次；同一计数器对明文清单本身报 3，证明它看得见编号 [C17][C18]。计数器 `scripts\count_ids_in_records.py` [C19]。
   - 为什么这样做：包装器没有传文件的通道，并把整份脚本记进 request.txt；只有密文进去，才能让清单不进日志又不绕开包装器。
4. **身份字符串** 不改。构建回执多了 `inherited_labels` 字段，写明这些是从开发集部件继承的标签，不是本次构建的标识 [C66]。[N01]
5. **删除。** delchk 只查不删：删 0 of 4，包目录条目与字节不变 [C48]。三个旧演练目录和两个新目录都没删。[N01]
6. **输入清单 manifest。** mcheck 报：行 55、录制 3、清单外录制 0、没有锚点的清单录制 0、场景摘要不符 0 [C67]，PASS [C68]。manifest 摘要 f008007e [C69]。抽取路径表与 scene_sums 的摘要进了 243 回执 [C49][C50]，也进了 241 构建回执。N14、N15 被拒 [C70][C71]。[N01]
7. **overlap20。** 见第 0 节不符一。脚本 `prod\pb_overlap20.py` [C20] 只用 `os.listdir`，不进下层、不开文件，只打印整数。调用 A 先确认目录可读，且不是链接 [C51]。C7、C8 用合成目录测重合 1 与 0，都 PASS [C52][C53]。[N01]
8. **构建回执。** 241 写 `receipt/build_receipt_cl999b.json`，check 报 33 个字段齐 [C72]，PASS [C73]。[N01]
   - 读数：h5_sha256 1033df33 [C74]；list_sha256 2690b8c3 [C75]；input_manifest_sha256 f008007e [C76]；safe_keys_rows 55、replaceable 54 [C77][C78]。
   - 回执本身摘要 7e1e383e [C79]。N16 去掉 h5_sha256 后被拒 [C87]。
9. **被挡下的那 1 行出自 allow.out 段。** [N01]
   - 调用 A 按段计数，只有 allow.out 段有 1 行带受保护字样 [C54]；v3 运行的逐段过滤也只在 allow.out 段挡下 1 行 [C55]。
   - 对照分片清单脚本的输出行：v3 的 allow.out 少的正是第 71 行打印的那一行，它的文字含 split（不同 split 值的个数）[C21]。第 72 行的 PASS 条件要求这个数等于 1 [C22]，VERDICT 是 PASS [C56]。所以那一行的值等于 1；挡下它没有挡掉判定。

## 3 验收计划逐行

计划 `ACCEPTANCE_PLAN_CL999B_SUPP02.md` [C23]。摘要在本机 00:52:41 记下 [C24]，第一次服务器调用 #6194 在本机 00:52:51 开始 [C25]，早 10 秒。[N01]

| 行 | 结果 | 依据 |
|---|---|---|
| B1 复制件 | 通过 | P1 [C63]、P2 [C64]、N13 [C65] |
| B2 清单不进日志 | 通过 | 计数 0，明文 3 [C17][C18]；C6 [C46]、N13 [C47] |
| B3 overlap20 | **不通过**：期望 20，实得 15 | [C41][C91]；C7、C8 通过 [C52][C53] |
| B4 mcheck | 通过 | [C67][C68][C69]；N14、N15 [C70][C71] |
| B5 构建回执 | 通过 | [C72][C74][C75][C76]；N16 [C87] |
| B6 停点 | **部分通过**：停下了，未重算、未覆盖；消息没写段名 | [C80][C81][C82] |
| B7 被挡的一行 | 通过：allow.out 段 | [C54][C55] |
| B8 回归 | 通过：243 19 项、241 8 项，FAIL 0；覆盖 55/55；0.h5 两遍相同 | [C40][C60][C57][C61] |
| X4 私钥 | 通过：权限 600；本轮 request.txt 与 stdout 里 PRIVATE KEY 出现 0 次 | [C43][C26] |

[N01]

## 4 交裁定的事项

1. **overlap20 的深度。** 我建议先读 12-05 遍历的请求脚本，看它下不下层（只看命令，不看输出）。[N01]
   - 它不下层：20 是数错了，照 15 个顶层条目报，B3 的期望改成 15，由你在计划上签。
   - 它下层：我把 overlap20 改成同一深度，另存新版，重跑这一段与 C7、C8。
   - 主要风险：那份请求脚本在哪个 ssh_log 序号下、是否在补充 02 的读取范围里，我都没确认，也没有去找；请在裁定里写明可读的路径。[N01]
2. **停点消息的一行修正。** 改动：`done_or_partial` 里先存段名，再拼消息。改在 241 作业 v3 和 243 作业 v4，旧版保留。[N01]
   - 重跑范围：241 `r2` 上用 PB_FORCE_REDO=elig 再走一次停点。243 作业 v4 只改这一行，我建议用行差加本机冒烟核，不在 243 再整链重跑。
   - 另一种：不改，在走查表里记下“消息里的段名要从输出路径读”。

## 5 版本（各存新名，旧版保留）

- 243 作业 v3 [C27]，由 v2 [C28] 加 overlap20 段、receipt243 段与 C6、N13、C7、C8 而来。SUPERSEDED-OK pb243_job_v2.sh 被 pb243_job_v3.sh 取代，v2 只作 #6174、#6177、#6178 的证据保留。[N01]
- 243 启动模板 v2 [C29]，由 v1 [C30] 加解密与逐段过滤而来。SUPERSEDED-OK launch_243.sh.in 被 launch_243_v2.sh.in 取代，v1 只作 #6174 的证据保留。[N01]
- 241 作业 v2 [C31]，由 v1 [C32] 加 mcheck、复制件、receipt 段、PB_FORCE_REDO 与 6 个控制而来。SUPERSEDED-OK pb241_job.sh 被 pb241_job_v2.sh 取代，v1 只作 #6183、#6186 的证据保留。[N01]
- 241 启动模板 v3 [C33]，由 v2 [C34] 加 `__EXTRA_ENV__` 与新状态段而来。SUPERSEDED-OK launch_241_v2.sh.in 被 launch_241_v3.sh.in 取代，v2 只作 #6186 的证据保留。[N01]
- 新脚本：`pb_overlap20.py` [C20]、`pb_receipt243.py` [C35]、`pb_list_decrypt.sh` [C16]、`pb_manifest_check.py` [C36]、`pb_neg_fixtures241.py` [C37]、`pb_build_receipt.py` [C38]。本机冒烟 `scripts\smoke_supp02_wsl.sh` [C39]，记录 `records\smoke_supp02_wsl_01.txt`。[N01]

替代检查的说明（每行一条）：

SUPERSEDED-OK pb243_job_v2.sh 旧版，只作 #6174、#6177、#6178 的证据保留，现行是 pb243_job_v3.sh [N01]
SUPERSEDED-OK launch_243.sh.in 旧版，只作 #6174 的证据保留，现行是 launch_243_v2.sh.in [N01]
SUPERSEDED-OK pb241_job.sh 旧版，只作 #6183、#6186 的证据保留，现行是 pb241_job_v2.sh [N01]
SUPERSEDED-OK launch_241_v2.sh.in 旧版，只作 #6186 的证据保留，现行是 launch_241_v3.sh.in [N01]
SUPERSEDED-OK list.enc 同目录的 listkey.enc 不是它的新版，是同一次加密产出的另一份密文（密钥），两份都绑定 [N01]

## 6 要知道的现象

- **Task D 的 dev_sha256 每次运行都不同**：v1 d74c9ae7 [C93]，v2 dd97235b [C94]，v3 303f5250 [C58]。原因是 write_manifest 把 task_b_csv 的路径写进清单，而三次的根目录不同。行内容逐字段比较相同（C3 PASS [C59]）。[N01]
- **241 两张卡别人在用**（#6196 开始时 100% 与 66%）[C95][C96]。本件只用 CPU。两遍构建 26.05 秒、32.56 秒 [C97][C98]。[N01]
- **ssh_log 序号里夹着别的会话的调用**（6190–6193、6197）。它们的请求摘要不在我的发送记录里，我没有打开。[N01]
- **目录大小**：243 `v3` 3,790,752,850 字节 [C99]，241 `r2` 2,097,996,928 字节 [C100]。都留着。[N01]

## 7 文件

都在 `T5\cl999_heldout_protected_build_prep\exec_build\`：[N01]

- 走查表增补 `WALK_CL999B_SUPP02.md` [C101]，回执 [C102]；原表 `WALK_CL999B_PROTECTED_BUILD.md` 不改。
- 验收计划增补 [C23]、复制件行差 [C13]。
- 传送文件 `transfer_v3\`：公钥 [C04]、两份密文 [C05][C06]。
- 发送的脚本：调用 A [C07]、243 新建 [C08]、241 新建 [C09]、241 停点 [C88]、目录时间 [C89]；摘要都在 `records\sent_scripts_sha.txt`。
- 记录：`records\a1_243_console.txt`、`r9_243_v3_console.txt`、`r10_241_r2_console.txt`、`r11_241_r2_partial_console.txt`、`a2_243_console.txt`；计数 `records\count_ids_supp02_01.txt`、`records\count_private_key_supp02_01.txt`。

## 8 前提

| 文件 | 支撑哪条 |
|---|---|
| 补充 02 与回执 [C01][C02] | 第 1 节 |
| ssh_log #6194 stdout 与 meta [C25] | 第 2 节第 3、7、9 项，X4 |
| ssh_log #6195 stdout 与 meta [C08] | 243 全链、第 3、5、7、9 项 |
| ssh_log #6196 stdout 与 meta [C09] | 241 全链、第 1、4、6、8 项 |
| ssh_log #6199 stdout 与 meta [C88] | 停点 |
| ssh_log #6200 stdout 与 meta [C89] | 目录时间 |
| 12-05 记录 `cl968_heldout7b_cl965_supp01\SUPPLEMENT_01_CL968_H5_PRECHECK.md` [C90] | 期望 20 |
| 原件 `cl965_heldout7b_apply_entry\exec2\protected_eligibility.py` [C12] | 复制件行差 |

没有打开的：封存切分清单、12-05 那份输出里禁开的那一段、那个目录下的任何文件、名字含受保护字样的文件，以及别的会话的 ssh_log。[N01]

```claims
C01 | sha | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_02_CL999B.md | ddc7349e8303c472d20cf604f676db1b1aa3ff2e984e25175916c75eae02dd13
C02 | output | T5\cl999_heldout_protected_build_prep\CLAIMS_SUPPLEMENT_02_CL999B_2.txt | regex ^RESULT: PASS$ | exactly 1
C03 | line | T5\cl999_heldout_protected_build_prep\CLAIMS_SUPPLEMENT_02_CL999B_2.txt | 2 | contains "ddc7349e8303c472d20cf604f676db1b1aa3ff2e984e25175916c75eae02dd13"
C04 | sha | T5\cl999_heldout_protected_build_prep\exec_build\transfer_v3\pub_243_v3.pem | 8699a7cb077b356d6990aa2cc956922b167ce41f9873da1d99fc5a538adf80c5
C05 | sha | T5\cl999_heldout_protected_build_prep\exec_build\transfer_v3\list.enc | 51493a528f3a22bdded92166337179e0e62db6f6862a921b1efa936cf4fd70d7
C06 | sha | T5\cl999_heldout_protected_build_prep\exec_build\transfer_v3\listkey.enc | ccf6f59fb28782a7004ac4a3328c8dc624ace87935fac281d3313aae7d3df281
C07 | sha | T5\cl999_heldout_protected_build_prep\exec_build\scripts\a1_243_keygen_probe.sh | 2bcfc072f465157b5ed1f33851730427b93711a151d94dde27f066b7afcbb065
C08 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6195_10.4.42.243\meta.json | 5 | contains "104c19f2abd7cafadfd844608c9ff8027331d46e039267f33261475f3e946e62"
C09 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6196_10.4.42.241\meta.json | 5 | contains "3ac693e22975adcb089032a6f85a36c3da59b0cd145c73010a47f669bd536057"
C10 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\protected_eligibility_param_v1.py | d6881880b6024da25c830df2a4423f9a79986826521c5e4545bffb9cc20dc2b0
C11 | sha | T5\cl999_heldout_protected_build_prep\exec_build\scripts\make_elig_copy.py | 75979386a6d4c7925476f567a299ab3cb1bbfea23b90df93c2a3c1ae6fd1989b
C12 | sha | T5\cl965_heldout7b_apply_entry\exec2\protected_eligibility.py | ecf79acd8b19a201a417cc59d4c33a97ff8d441f27e4eac84aee097ecd64424e
C13 | sha | T5\cl999_heldout_protected_build_prep\exec_build\COPY_DIFFS_CL999B_SUPP02.diff | f08aa84aa3dd769613aa0971269263de5554166af0ea2b2048b8321fe0d744db
C14 | sha | T5\cl999_heldout_protected_build_prep\exec_build\scripts\pb_encrypt_list.sh | 38ed5784d8befd768710994567f1395b89c34bff5a8f1f6b6624c4e712f6646a
C15 | line | T5\cl999_heldout_protected_build_prep\exec_build\records\encrypt_list_v3_01.txt | 1 | contains "rehearsal_inputs/list_dev3.csv 792 bytes 2690b8c3"
C16 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb_list_decrypt.sh | 2050bb21012a695ad315b29bcc6e99990af3d9614643f05a3f89e225c3df668a
C17 | output | T5\cl999_heldout_protected_build_prep\exec_build\records\count_ids_supp02_01.txt | regex ^cl131.*list recording id occurrences 0$ | exactly 10
C18 | line | T5\cl999_heldout_protected_build_prep\exec_build\records\count_ids_supp02_01.txt | 11 | contains "list_dev3.csv: 792 bytes, list recording id occurrences 3"
C19 | sha | T5\cl999_heldout_protected_build_prep\exec_build\scripts\count_ids_in_records.py | 3bdbec5c6acbcbff775b16551f231425046433cee02450428be913f9356a1325
C20 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb_overlap20.py | 48fe68eb75398525201338a89263624de6a658e18f82a190bad3b51a2d3fc8a0
C21 | line | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb_allowlist_from_zips.py | 71 | contains "ALLOWLIST distinct split values: %d (required 1)"
C22 | line | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb_allowlist_from_zips.py | 72 | contains "ok = zero == 0 and diff == 0 and len(splits) == 1"
C23 | sha | T5\cl999_heldout_protected_build_prep\exec_build\ACCEPTANCE_PLAN_CL999B_SUPP02.md | b8d611f493fe1e96ad8f61ea658f8f30b68bc6ce246e673d0d0d4b1675a86b58
C24 | line | T5\cl999_heldout_protected_build_prep\exec_build\records\acceptance_plan_supp02_sha.txt | 1 | contains "2026-12-07 00:52:41 +0800"
C25 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6194_10.4.42.243\meta.json | 4 | contains "2026-12-07T00:52:51+08:00"
C26 | output | T5\cl999_heldout_protected_build_prep\exec_build\records\count_private_key_supp02_01.txt | regex ^cl131.*:0$ | exactly 10
C27 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb243_job_v3.sh | 849fa96824a19260218ad1cf11863bd1bc44dc12f1fbc9858f1ee0a2a156506c
C28 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb243_job_v2.sh | 025c7a2e8f8615cad0964dd7556932d98f18d4275ba4500a56e0bfb1102a48d2
C29 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\launch_243_v2.sh.in | 4886ccaf6ac65d4871a2cdbb8d5d53c3035a57a9dfb43809f9aa5a10acaabff3
C30 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\launch_243.sh.in | e8d2b7cdbf18288d2f2980426e7d6f122455da2334027df534229dd63f0f2550
C31 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb241_job_v2.sh | c6a181353923e84219e575b7ee93a097e0bbd0712ba3bd38e8170a9033b534c7
C32 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb241_job.sh | 9de2e8ec3457f566cc61f837e5f7fbe86ebd6d66f2475042ce2d865ddf927c06
C33 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\launch_241_v3.sh.in | eca59c11559ab8ad19f5d1816e0d7cbe23c5c46206615d36d62a51c1f39a8a2e
C34 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\launch_241_v2.sh.in | 65f4846c10b5437d473da96dd2cc3054548200d5bfceb78cd2200582bc7d46c6
C35 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb_receipt243.py | 607a879bc31322c5180f24ffa7424820914d8c8f5b1ef16cd00146222f4d92f8
C36 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb_manifest_check.py | 827ea67e249e5f834b135d67edb803dbb6e6e74bf6132f8a5e447ba103cdaf0b
C37 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb_neg_fixtures241.py | 101d5bf11110597a990bc09b3f4d9c2325aeb5093950771aa6f600115ca3fc1c
C38 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb_build_receipt.py | d9cd32f186ec58784b1206b75c039d8318dfad18e358ecc47a16b871aec0b5cf
C39 | sha | T5\cl999_heldout_protected_build_prep\exec_build\scripts\smoke_supp02_wsl.sh | 3c48f1734f6b1e4da63e52d53c75c53af8c785310f08b3c2aaf6f435346cda8f
C40 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6195_10.4.42.243\stdout.txt | 171 | contains "controls PASS 19 FAIL 0"
C41 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6195_10.4.42.243\stdout.txt | 82 | contains "OVERLAP20 entries 15; overlap 0; entries shaped like a recording id 15; list recordings 3"
C42 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6200_10.4.42.243\stdout.txt | 2 | contains "published: modify 2026-10-23 00:14:01.535081699 +0800, change 2026-10-23 00:14:01.535081699 +0800"
C43 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6194_10.4.42.243\stdout.txt | 15 | contains "private key mode 600, bytes 2484"
C44 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6195_10.4.42.243\stdout.txt | 21 | contains "DECRYPT ok: 792 bytes"
C45 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6195_10.4.42.243\stdout.txt | 79 | contains "LISTCHECK VERDICT: PASS"
C46 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6195_10.4.42.243\stdout.txt | 167 | contains "CONTROL C6_list_decrypt_again: rc 0, wanted 0, PASS"
C47 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6195_10.4.42.243\stdout.txt | 168 | contains "CONTROL N13_list_cipher_one_byte: rc 2, wanted nonzero, PASS"
C48 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6195_10.4.42.243\stdout.txt | 134 | contains "deleted 0 of 4"
C49 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6195_10.4.42.243\stdout.txt | 120 | contains "extracted_paths_sha256 9eb29af12600f52b77f90f3a5bdad5fc3d859573abf414f13455d7442431545a"
C50 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6195_10.4.42.243\stdout.txt | 126 | contains "scene_sums_sha256 a55f7270b0cc86813082e464182befdf79df1236d54258e86dcad4804bae38cd"
C51 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6194_10.4.42.243\stdout.txt | 54 | contains "directory: yes, readable and enterable: yes, symlink: no"
C52 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6195_10.4.42.243\stdout.txt | 169 | contains "CONTROL C7_overlap20_finds_one: rc 0, wanted 0, PASS"
C53 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6195_10.4.42.243\stdout.txt | 170 | contains "CONTROL C8_overlap20_finds_none: rc 0, wanted 0, PASS"
C54 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6194_10.4.42.243\stdout.txt | 37 | contains "section allow.out: lines 9, protected-word lines 1"
C55 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6195_10.4.42.243\stdout.txt | 93 | contains "dropped 1 protected-word lines; masked recording ids on 0 lines"
C56 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6195_10.4.42.243\stdout.txt | 92 | contains "ALLOWLIST VERDICT: PASS"
C57 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6195_10.4.42.243\stdout.txt | 115 | contains "scene files 55; conversion rows 55"
C58 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6195_10.4.42.243\stdout.txt | 109 | contains "303f52505073b1592e10e62acda9ef5ef139bbcd27300e15bedb4f8746584166"
C59 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6195_10.4.42.243\stdout.txt | 153 | contains "CONTROL C3_taskd: rc 0, wanted 0, PASS"
C60 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6196_10.4.42.241\stdout.txt | 166 | contains "controls PASS 8 FAIL 0"
C61 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6196_10.4.42.241\stdout.txt | 146 | contains "BYTES 0.h5: SAME; size 468014321 / 468014321; sha 1033df33aa6356b183a4e56bb66104229ea5eff9b3ea85e0629ff36cdd453d19"
C62 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6196_10.4.42.241\stdout.txt | 153 | contains "h5 sha256 1033df33aa6356b183a4e56bb66104229ea5eff9b3ea85e0629ff36cdd453d19"
C63 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6196_10.4.42.241\stdout.txt | 160 | contains "CONTROL P1_elig_copy_equals_original: original rc 0, projection and count line equal, PASS"
C64 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6196_10.4.42.241\stdout.txt | 161 | contains "CONTROL P2_elig_copy_equals_first_rehearsal: projection and count line equal to the earlier rehearsal, PASS"
C65 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6196_10.4.42.241\stdout.txt | 162 | contains "CONTROL N13_elig_h5_param_one_hex_changed: rc 1, projection written no, wanted nonzero and no, PASS"
C66 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6196_10.4.42.241\stdout.txt | 65 | contains "labels inherited unchanged from the rehearsed development-set components; not identifiers of this build"
C67 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6196_10.4.42.241\stdout.txt | 120 | contains "MANIFEST rows 55; recordings 3; list recordings 3; manifest recordings not in list 0 (required 0); list recordings without anchors 0; scenes whose digest differs from scene_sums 0 (required 0)"
C68 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6196_10.4.42.241\stdout.txt | 121 | contains "MANIFEST VERDICT: PASS"
C69 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6196_10.4.42.241\stdout.txt | 114 | contains "f008007e4b8ceb31fedc8c4dfb553aad0c77076b257b8f0201bb8f6f7f57612c"
C70 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6196_10.4.42.241\stdout.txt | 163 | contains "CONTROL N14_mcheck_foreign_recording: rc 2, wanted nonzero, PASS"
C71 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6196_10.4.42.241\stdout.txt | 164 | contains "CONTROL N15_mcheck_scene_digest_changed: rc 2, wanted nonzero, PASS"
C72 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6196_10.4.42.241\stdout.txt | 123 | contains "RECEIPT CHECK fields present 33 of 33; missing 0; schema and mode ok"
C73 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6196_10.4.42.241\stdout.txt | 124 | contains "RECEIPT CHECK VERDICT: PASS"
C74 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6196_10.4.42.241\stdout.txt | 55 | contains "1033df33aa6356b183a4e56bb66104229ea5eff9b3ea85e0629ff36cdd453d19"
C75 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6196_10.4.42.241\stdout.txt | 75 | contains "2690b8c314b17e4471ac7755e31e3ac726238c1f6ee5ddad47b1e48a608bbe32"
C76 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6196_10.4.42.241\stdout.txt | 72 | contains "f008007e4b8ceb31fedc8c4dfb553aad0c77076b257b8f0201bb8f6f7f57612c"
C77 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6196_10.4.42.241\stdout.txt | regex ^ .safe_keys_rows.: 55,$ | exactly 1
C78 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6196_10.4.42.241\stdout.txt | regex ^ .replaceable.: 54,$ | exactly 1
C79 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6196_10.4.42.241\stdout.txt | 94 | contains "receipt sha256 7e1e383eaeade4d6af7ddbb889ddfa3a16c5b6bfd36b7b3e70aea397582e27e4"
C80 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6199_10.4.42.241\stdout.txt | 109 | contains "bytes skipped (done)"
C81 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6199_10.4.42.241\stdout.txt | 97 | contains "2026-12-07 01:03:44.613784455 +0800"
C82 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6199_10.4.42.241\stdout.txt | 97 | contains "partial_/home/thsxw/cl999_build_rehearsal/r2/safe: /home/thsxw/cl999_build_rehearsal/r2/safe exists without"
C83 | line | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb241_job_v2.sh | 38 | contains "local p; shift; for p in"
C84 | line | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb243_job_v3.sh | 58 | contains "local p; shift; for p in"
C85 | line | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb241_job.sh | 33 | contains "local p; shift; for p in"
C86 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6199_10.4.42.241\stdout.txt | 196 | contains "2026-12-07 01:03:44.614774542 +0800"
C87 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6196_10.4.42.241\stdout.txt | 165 | contains "CONTROL N16_receipt_missing_field: rc 2, wanted nonzero, PASS"
C88 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6199_10.4.42.241\meta.json | 5 | contains "aa2aa34f8cd1da5656ca4a81363421816e071e5a803c85b0aa828c8477abd056"
C89 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6200_10.4.42.243\meta.json | 5 | contains "40bbc12303049357c42c8d2ca9e700d05fcd0662bb5e66db4417e52f07f586f3"
C90 | line | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_01_CL968_H5_PRECHECK.md | 9 | contains "data/cache/gate_s_pilot_v0_1/published` 下打印了 20 个录制名"
C91 | line | T5\cl999_heldout_protected_build_prep\exec_build\ACCEPTANCE_PLAN_CL999B_SUPP02.md | 11 | contains "目录条目数 20"
C92 | line | T5\cl999_heldout_protected_build_prep\exec_build\ACCEPTANCE_PLAN_CL999B_SUPP02.md | 14 | contains "停下并写明 partial_elig 与已存在的输出"
C93 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6173_10.4.42.243\stdout.txt | 91 | contains "d74c9ae7"
C94 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6174_10.4.42.243\stdout.txt | 91 | contains "dd97235b"
C95 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6196_10.4.42.241\stdout.txt | 9 | contains "0, NVIDIA GeForce RTX 5090, 9113 MiB, 32607 MiB, 100 %"
C96 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6196_10.4.42.241\stdout.txt | 10 | contains "1, NVIDIA GeForce RTX 5090, 20936 MiB, 32607 MiB, 66 %"
C97 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6196_10.4.42.241\stdout.txt | 175 | contains "0:26.05"
C98 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6196_10.4.42.241\stdout.txt | 177 | contains "0:32.56"
C99 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6195_10.4.42.243\stdout.txt | 191 | contains "3790752850"
C100 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6196_10.4.42.241\stdout.txt | 171 | contains "2097996928"
C101 | sha | T5\cl999_heldout_protected_build_prep\exec_build\WALK_CL999B_SUPP02.md | dbd7412baf38d2a9c043536534cadfd0967914ce71442637c83208d415661e4f
C102 | output | T5\cl999_heldout_protected_build_prep\exec_build\CLAIMS_WALK_CL999B_SUPP02.txt | regex ^RESULT: PASS$ | exactly 1
N01 | nocode | executor report: rehearsal outcome, mismatches, acceptance rows, rulings requested, versions and file list
```
