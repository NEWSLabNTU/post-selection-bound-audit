# CL999B 验收计划增补（补充 02）

执行会话「留出H5前提」。补充 02（ddc7349e）第 1 节第 1–9 项。本增补写于本轮第一次服务器调用（243 调用 A）之前，摘要记在 `records\acceptance_plan_supp02_sha.txt`。原计划 `ACCEPTANCE_PLAN_CL999B.md`（76a847f4）各行照旧有效，本轮整链重跑时一并核。

每行写：检查脚本、期望值及来源、必须通过的情形、单字段违规应被拒的情形。违规情形没有被拒的那一行，不接受。脚本摘要在发送时记进 `records\sent_scripts_sha.txt`。

| 行 | 性质（补充 02） | 检查脚本 | 期望值（来源） | 必须通过 | 单字段违规，必须被拒 |
|---|---|---|---|---|---|
| B1 | 第 1 项：资格核对用复制件，期望 H5 摘要是参数；资格逻辑不变 | `prod\protected_eligibility_param_v1.py`（复制件）；241 作业 v2 的 elig 段与控制 P1、P2 | 复制件与原件 ecf79acd 只差第 66、73、75、143、144 行（行差 `COPY_DIFFS_CL999B_SUPP02.diff`）；elig 段把两遍构建相等的 0.h5 摘要传给它 | elig rc 0；P1：同一 H5 上原件与复制件的计数行和 `safe_keys.json` 逐字节相同；P2：与 #6183 的计数行和 `safe_keys.json` 逐字节相同 | N13：参数改最后一个十六进制字符，必须非 0 退出且不写投影 |
| B2 | 第 3 项：清单不进任何启动载荷、日志或本机控制台 | 本机 `scripts\pb_encrypt_list.sh`；243 `prod\pb_list_decrypt.sh`、`prod\launch_243_v2.sh.in`；本机 `scripts\count_ids_in_records.py`；243 控制 C6、N13 | 解密后的清单摘要等于 `expected_list_sha256_dev3.txt`（2690b8c3）；本轮每次 243 调用的 `request.txt` 与 stdout 中 3 个开发集录制编号出现 0 次（补充 02 第 1 节第 3 项） | list 段 PASS；C6 再解一次 PASS；计数器对上述文件报 0 | 计数器对明文清单本身必须报 3（证明它看得见编号）；N13：密文改 1 个字节后解密再核清单，必须非 0；公钥摘要给错时加密脚本必须停（本机冒烟已走） |
| B3 | 第 7 项：20 个名字只报两个整数 | `prod\pb_overlap20.py`；243 作业 v3 的 overlap20 段；控制 C7、C8 | 目录条目数 20（批准记录第 5 节写“20 个录制目录名”）；重合数照实报；该段输出不含名字（过滤器报该段遮挡录制名 0 行） | overlap20 段 PASS，只有整数行 | C7：合成目录（1 个清单编号 + 1 个其他）必须报重合 1；C8：只有其他名字时必须报 0 |
| B4 | 第 6 项：写入器输入清单 manifest.json 与已核清单、场景摘要核符 | `prod\pb_manifest_check.py`；241 作业 v2 的 mcheck 段 | 行数 55，录制 3，清单外录制 0，没有锚点的清单录制 0，场景摘要不符 0；manifest 摘要等于 f008007e（#6183） | mcheck PASS | N14：第一行录制编号换成清单外的，必须非 0；N15：第一行场景摘要改一个字符，必须非 0 |
| B5 | 第 8 项：构建回执字段齐全、取自已有输出 | `prod\pb_build_receipt.py` build 与 check；241 作业 v2 的 receipt 段 | 33 个固定字段全在；h5_sha256 = h5_b_sha256 = 1033df33（演练 H5，CL968 补充 08）；list_sha256 = 2690b8c3；input_manifest_sha256 = f008007e；coverage_identity_sha256 = 16c9e55b（CL965 A1）；safe_keys_rows 55、qualified 55、replaceable 54、bit_differences 0（#6183） | receipt 段 PASS，check 33/33 | N16：去掉 h5_sha256 后 check 必须非 0；两遍 H5 摘要不同时 build 必须停（本机冒烟已走） |
| B6 | 补充 02 第 2 节：241 上一次部分状态停点 | 241 作业 v2 的 `done_or_partial` 与 PB_FORCE_REDO=elig 续跑 | 停下并写明 partial_elig 与已存在的输出 | 先有一次正常续跑把各段记为 skipped（#6186 已走），本轮的停点续跑写出 job_stopped_at | 设 PB_FORCE_REDO=elig 时，elig 段的输出已存在而当作未完成：必须停下，不重算、不覆盖 |
| B7 | 第 9 项：过滤器挡下的那 1 行出自哪一段 | 243 调用 A 的分段计数；`launch_243_v2.sh.in` 逐段过滤 | 只报段名与行数，不报内容 | 有且只有一段报 1 行；v3 运行的逐段过滤行给出同一段 | 不适用（信息项；查不出不阻塞，补充 02 第 1 节第 9 项） |
| B8 | 回归：原计划 A1–A7、S1–S3、X1–X3 在新脚本上照旧成立 | 243 作业 v3、241 作业 v2 全部控制 | 243 控制 15 项 + C6、C7、C8、N13 = 19 项全 PASS；241 控制 N10、N11 + P1、P2、N13–N16 = 8 项全 PASS；覆盖 55/55；0.h5 两遍相同 | 两边 controls FAIL 0 | 各控制自身的违规情形见原计划与上表 |

不在所列性质里、我加的一行：

| 行 | 防的损失 | 检查 | 通过 | 违规 |
|---|---|---|---|---|
| X4 | 解密用的私钥离开 243，或进了日志 | 调用 A 只打印公钥与私钥的权限、字节数；私钥不读出、不复制；本轮任何 request.txt 与 stdout 都不含 `PRIVATE KEY` | 私钥权限 600；计数为 0 | 不适用 |
