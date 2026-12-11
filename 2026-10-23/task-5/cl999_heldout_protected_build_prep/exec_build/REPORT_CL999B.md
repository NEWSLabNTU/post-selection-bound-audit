# CL999B 报告：受保护构建的生产脚本已写成，开发集 3 段录制从抽取到安全键投影全链走通；真清单、正式根目录、真正删除与正式 H5 的核对没有走 [C01][C03]

Tier 1 - 判错的代价是正式受保护构建用了没核过的脚本或不能核对的流程；恢复途径：本件只写了两个演练根目录与本机 exec_build，正式构建没有开始，按所列记录重核即可。[N01]
Action: none
写于 2026-12-07 00:23，执行会话「留出H5前提」。派发 CL999B [C01]，补充 01 [C03]，交给「留出线7b」。[N01]

## 结论（先读这里）

- **全链是否走通：走通了，用的是开发集 3 段录制、55 个锚点。** [N01]
  - 243 一次新建运行（#6174）从清单核对、分片清单、抽取、地图副本、Task B、Task D、两个读者、覆盖比较、场景摘要走到删除检查，正负对照 15 项全部通过 [C13][C34]。
  - 241 一次新建运行（#6183）从拉取、计划、两遍同机构建、逐字节比较走到资格判定与安全键投影，负对照 2 项通过 [C60][C73]。
  - 续跑：243 全部完成后的续跑（#6177）各段跳过 [C43][C44]；243 中断停点（#6178）按设计停下 [C47]；241 全部完成后的续跑（#6186）各段跳过 [C83][C84]。
- **没有走到的步骤：** [N01]
  - 用真清单做第一步（性质 1）。只用 3 行开发集清单走过 [C15]。
  - 正式根目录。241 是 `/home/thsxw/cl999_heldout_build`（补充 01 第 1 项），243 的正式根目录没有给。[N01]
  - 真正删除。只跑了 `--check-only`，删除 0 个 [C29]；7b 批准不含删除，要另行裁定。
  - **正式 H5 的资格判定会被现有脚本拒绝。** `protected_eligibility.py` 第 73 行写死期望 H5 摘要 1033df33 [C55]。演练能过，是因为演练 H5 正好逐字节等于它 [C64]；正式 H5 必然不同。这个已演练的部件要改，须裁定（第 5 节第 1 项）。
  - 241 上部分状态的停点没有演练（243 上演练了）。
  - 构建后追加“实际输入清单摘要”：选哪份文件没有定。
  - 批准记录第 5 节的 20 个名字重合数，不在本派发里。
  - 前向与账本，不在本件范围。
- **第 1 步读数**（每台一次，经包装器，只读；停止报告 01 已报，这里照抄）：[N01]

| 项 | 读数 | 来源 |
|---|---|---|
| 243 /mnt/disk1 可用 | 3,505,627,602,944 字节 | #6158 [C05] |
| 243 /home 可用 | 462,012,973,056 字节 | #6158 [C06] |
| 243 压缩包目录 | 11 个 .zip，合计 1,210,154,842,352 字节（名字没打印） | #6158 [C07] |
| 243 演练根目录 | 当时不存在 | #6158 [C08] |
| 241 /home 可用 | 2,430,608,654,336 字节 | #6159 [C09] |
| 241 /mnt/evo 可用 | 54,508,478,464 字节 | #6159 [C10] |
| 241 演练根目录 | 当时不存在 | #6159 [C11] |
| 241 绑定写入器 | 651d3030…，与 s08_job.sh 绑的值相同 | #6159 [C12] |

## 1 第 0 步

- 派发回执 `CLAIMS_DISPATCH_CL999B_PROTECTED_BUILD_SCRIPTS_4.txt` 末行 RESULT: PASS [C02]；补充 01 回执 `CLAIMS_SUPPLEMENT_01_CL999B.txt` 末行 RESULT: PASS [C04]。两者记的摘要等于本机算出的派发摘要 84f4562a… 与补充摘要 92eb8cb7… [C01][C03]。[N01]
- 与补充 01 理由相抵的文件：没有找到。乙路线所需的两段原程序从 243 取回后本机核对，三份摘要都等于原值 [C20][C21][C22]。[N01]

## 2 复制件与行差（补充 01 第 1 项）

- Task B 复制件 `prod\enumerate_anchors_param_v1.py` [C23] 由原 `enumerate_dev_anchors.py` [C20] 改出。只改了三处：[N01]
  - 加必填参数 `--split` 与 `--expected-recordings` [C97][C98]；
  - 只保留 split 等于参数值的行；
  - 录制数检查用参数值，run_result 里记参数值。
- Task D 复制件 `prod\build_c_bound_lists_param_v1.py` [C24] 由原 `build_c_bound_lists.py` [C21] 改出。只改了一处：加必填参数 `--expected-rows`，行数检查改为与它比较。生产作业把它设为 Task B 复制件输出的行数。[N01]
- 行差 `COPY_DIFFS_CL999B.diff` [C25]，由 `scripts\apply_copy_edits.py` 逐条替换生成，每条替换恰好命中一次。[N01]
- **没改、要提醒的：** 锚点编号前缀仍是 `dev15:` [C26]，输出文件名仍是 `dev_anchors.csv` [C27]。它们是身份字符串，改了会让复制件不再等价于已演练的原件，所以没改，交裁定（第 5 节第 4 项）。

正对照与负对照（243 #6174）：[N01]

| 对照 | 内容 | 结果 |
|---|---|---|
| C2 | Task B 复制件的 3 段录制行与原开发产物逐字段、同序相同 | PASS [C34] |
| C3 | Task D 复制件 55 行与 `s05_rows.json` 逐字段、同序相同 | PASS [C34] |
| N5 | split 给错 | 退出码 1，被拒 [C35] |
| N6 | 录制数加 1 | 被拒 [C34] |
| N7 | 期望行数加 1 | 被拒 [C34] |

## 3 分片与清单格式（补充 01 第 2、3 项）

- `prod\pb_allowlist_from_zips.py` [C31] 读每行 `archive` 指向的压缩包中央目录，按录制编号精确匹配。不匹配的条目名不写、不打印、不计数；抽取清单没有打开。243 #6174 读数：[N01]
  - 匹配分片共 4 个 [C16]；
  - 按压缩包：test 2 个 [C17]，train_vegas_3 1 个 [C18]，train_vegas_5 1 个 [C19]；
  - 0 个匹配的录制 0 段 [C36]；与 db_shards 不符的录制 0 段 [C37]；
  - N4（第一行 db_shards 加 1）被拒 [C34]。
- `prod\pb_listcheck.py` [C30]：表头必须等于开发集表头，数据行数必须等于期望值，摘要必须等于从 `EXPECTED_HELDOUT_LIST_SHA256.txt` 读到的值（正式运行时）。演练用 3 行开发集清单 `rehearsal_inputs\list_dev3.csv`，243 上 VERDICT PASS [C15]。N1（摘要文件给错）、N2（表头改一个字）、N3（行数加 1）都被拒 [C34]。[N01]
- 录制编号取 `recording_id` 列，车日取 `vehicle_day` 列。[N01]

## 4 验收计划逐行结果

验收计划 `ACCEPTANCE_PLAN_CL999B.md` [C38] 的摘要在 2026-12-06 23:53:46（本机时钟）记下 [C39]。第一次服务器运行 #6173 在本机 23:54:54 开始 [C40]。本机 3 行清单核对 `records\listcheck_pc_dev3_01.txt` 的文件时间是 23:52:14，早于计划摘要约 1.5 分钟；这一次是验收计划 A1 行“本机跑一次”的那一项，如实报告。[N01]

| 行 | 结果 | 证据 |
|---|---|---|
| A1 清单核对 | 通过；N1–N3 被拒 | #6174 [C15][C34] |
| A2 只处理清单里的录制 | 3 段录制、4 个分片；C1、C1b SAME；N4 被拒 | #6174 [C16][C34] |
| A3 一台机器写 H5，记主机 | 同机两遍 0.h5 SAME [C64]，provenance.jsonl SAME [C65]；主机信息已记 [C61][C62]；N10 报 DIFFERENT [C71] | #6183 |
| A4 期望键独立导出，两向覆盖 | 期望 55、观察 55、同序，遗漏与多余为 0 [C41]；N8 被拒 [C34] | #6174 |
| A5 只输出计数与安全投影 | 位差 0、合格 55、可替换 54 [C67][C68]；投影只有 key 与 qualified [C69]；N11 被拒且不写投影 [C72] | #6183 |
| A6 删除只在回执之后、只删本批 | 列 4 接受 4 拒 0 [C28]，删除 0 个 [C29]，压缩包目录不变 [C42]；N9 被拒 [C34] | #6174 |
| A7 续跑 | 各段 skipped (done) [C43][C44]；N12 停下并写明原因 [C47] | #6177、#6178 |
| S1 Task B 复制件 | C2 SAME；N5、N6 被拒 | #6174 [C34][C35] |
| S2 Task D 复制件 | C3 SAME；N7 被拒 | #6174 [C34] |
| S3 与此前演练一致 | 场景字节 C4b PASS，主比较 SAME 55 [C32]；身份摘要等于 CL965 的 16c9e55b [C33]；0.h5 等于 1033df33 [C64] | #6174、#6183 |
| X1 共用地图不被改 | S0=S1 [C48]，副本 7 个文件 1,426,578,580 字节 [C49]，S0=S2 [C50] | #6174 |
| X2 发出的字节等于本机审过的 | 每次启动逐个核载荷摘要，全部 ok；沿用的 5 个 CL968 文件等于 243 副本 | 各次控制台 |
| X3 写死的 H5 摘要 | 演练照常运行；正式构建会被拒 [C55] | 第 5 节第 1 项 |

243 #6174 还记了：Task B 选出 55 个锚点，`dev_anchors.csv` 摘要 4e2c1c49 [C51]；Task D 55 行 PASS [C52]；场景文件 55 个，等于转换行数 [C27a]；抽取计划 4 个分片，逐录制合计 4 [C53]。[N01]

241 #6183 还记了：拉取 57 个文件，sha256sum -c 全部 OK [C63]；manifest.json 摘要 f008007e，等于 CL968 的 manifest_s07.json [C66]；两遍构建各 18.88 秒与 18.70 秒，最大常驻内存约 1.11 GB [C74][C75][C76]。[N01]

## 5 交裁定的事项

1. **`protected_eligibility.py` 写死 H5 摘要。** 第 73 行是 1033df33 [C55]，正式 H5 必然不同，资格判定这一步会拒。它是已演练的部件，派发规定不改，所以我没改。可选的改法：把期望摘要改成参数，由 241 作业从 `h5/0.h5` 现算，并与 bytes 段的两遍结果交叉核对。要不要改、怎么改，请裁定。[N01]
2. **243 的正式根目录没有给。** 生产作业读 `PB_R`，正式运行前要指定。[N01]
3. **清单怎么到 243。** 现在清单放在启动脚本的载荷里，所以副本会留在本机 `ssh_log\NNNN\request.txt` 和 243 的 `inputs/list.csv`。要不要换别的办法，请定。[N01]
4. **身份字符串没改。** 包括锚点前缀 `dev15:` [C26]、`dev_anchors.csv` [C27]、计划里的 batch_id `dev-v1` [C56]、`pb_make_plan.py` 的 OLD_PREFIX [C57]。演练里它们和开发集产物逐字节相同，正式构建会带着开发集字样。[N01]
5. **真正删除没跑。** 只跑了检查模式 [C29]。[N01]
6. **追加哪份“实际输入清单摘要”。** 候选有三份：`allow/extracted_paths.txt`、`rows/rows.cbound.json`、`run/scene_sums.txt`。[N01]
7. **20 个名字的重合个数**（批准记录第 5 节）不在本派发里，没做。[N01]

## 6 自行处理的工程问题（按“自己工具的缺陷自行修好重跑、保留各版”）

- **243 作业 v1 → v2。** v1（`prod\pb243_job.sh`，34157b2b）在 #6173 跑过一次，全过 [C45][C46]。但它的 extract 段在 extract.done 存在时整段跳过，所以 N12 强制重做无效。另存为 `prod\pb243_job_v2.sh` [C14]，在新子根 `v2/` 从头整链重跑（#6174 [C13]）。v2 同时把 N5 改名：v1 的名字含 split，被过滤器挡掉一行 [C58]。SUPERSEDED-OK pb243_job.sh 被 pb243_job_v2.sh 取代，v1 只作 #6173 的证据保留。[N01]
- **241 启动模板 v1 → v2。** v1（`prod\launch_241.sh.in`）在 #6183 把 pullsum.out 末 25 行打回本机，这些行是场景文件名（例如 [C77]）。它们不是录制名，但正式构建时不该出现。另存为 `prod\launch_241_v2.sh.in` [C80]，只打汇总行和“不以 OK 结尾的行数”。用它在 241 做了全部完成后的续跑（#6186），汇总行 [C81]，不 OK 行 0 [C82]，没有文件名。SUPERSEDED-OK launch_241.sh.in 被 launch_241_v2.sh.in 取代，v1 只作 #6183 的证据保留。[N01]
- **没发出的脚本。** `r2_243_resume.sh`、`r3_243_resume_force.sh` 是为 v1 作业生成的续跑脚本，发现 v1 的缺陷后没有发送。[N01]
- **一次被拒的发送。** r8 第一次调用写了主机别名 241，包装器回 REFUSED host，没有连接，见 `records\r8_241_resume_console_refused_host_alias.txt`；改用地址后发出（#6186）。[N01]
- 作业里的内联 `python -c` 计数与造数已移进 `pb_neg_fixtures.py` [C78] 和 `pb_projection_fields.py` [C79]。pre 段打印版本号的那一句仍是 `-c`，只打版本，不做检查。[N01]

## 7 要知道的现象

- **过滤器每次在 243 的状态段挡下 1 行。** #6174 是 1 行 [C59]，r1 是 2 行（多出的那行是 N5）[C58]。挡下的那 1 行来自哪个文件没有查明：过滤器的设计是不打印内容。没有录制名被打印。[N01]
- **转换器 stderr 有 Route correction failed 警告** [C54]。场景字节与 CL968 的 out_h0_a 逐字节相同（C4b PASS [C32]），所以这些警告不改变产物。[N01]
- **#6186 时 241 两张卡被别人占着**（98% 与 96%）[C85][C86]。本件全程只用 CPU，没有碰 GPU。[N01]
- **243 的演练目录留着**：v1 根约 3.79 GB，v2 根 3,790,711,800 字节 [C87]，压缩包一个没动。241 的演练根 2,097,908,154 字节 [C88]。没有删，等指示。[N01]

## 8 文件

交付都在 `T5\cl999_heldout_protected_build_prep\exec_build\`：[N01]

- 生产脚本（`prod\`）：
  - `pb243_job_v2.sh` [C14]、`pb241_job.sh` [C29a]；
  - `launch_243.sh.in` [C89a]、`launch_241_v2.sh.in` [C80]；
  - `pb_listcheck.py` [C30]、`pb_allowlist_from_zips.py` [C31]、`pb_rows_compare.py` [C89b]、`pb_json_get.py` [C89c]、`pb_neg_fixtures.py` [C78]、`pb_make_plan.py` [C89d]、`pb_projection_fields.py` [C79]；
  - 复制件两份 [C23][C24]。
  - 全部摘要见 `records\prod_sha256.txt`（写于 launch_241_v2 之前；v2 的摘要见 `records\sent_scripts_sha.txt` 末两行）。[N01]
- 验收计划 [C38] 与摘要记录 [C39]。
- 第 1 步读数：`records\p1_243_console.txt`、`records\p1_241_console.txt`（#6158、#6159）。
- 演练记录：`records\r1_243_console.txt`、`r4_243_console.txt`、`r5_243_v2_resume_console.txt`、`r6_243_v2_resume_force_console.txt`、`r7_241_console.txt`、`r8_241_resume_console.txt`；发送脚本摘要在 `records\sent_scripts_sha.txt`。
- 走查表 `WALK_CL999B_PROTECTED_BUILD.md` [C89]。
- 行差 [C25]。

## 9 前提

| 文件 | 支撑哪条 |
|---|---|
| 派发与回执 [C01][C02]，补充与回执 [C03][C04] | 第 1 节 |
| ssh_log #6158、#6159 stdout | 第 1 步读数 |
| ssh_log #6174 stdout 与 meta [C13][C91] | 第 2–4 节、243 全链 |
| ssh_log #6177、#6178 stdout 与 meta [C92][C93] | 续跑、停点 |
| ssh_log #6183 stdout 与 meta [C60][C94] | 241 全链 |
| ssh_log #6186 stdout 与 meta [C90][C90b] | 241 续跑、v2 启动模板 |
| ssh_log #6173 stdout 与 meta [C40][C45] | v1 作业的一次运行 |
| `cl965_heldout7b_apply_entry\exec2\protected_eligibility.py` [C55][C95] | 第 5 节第 1 项 |
| `originals\` 三份 [C20][C21][C22] | 第 2 节 |

没有打开的：封存切分清单，抽取清单，名字含受保护字样的任何文件。[N01]

```claims
C01 | sha | T5\cl999_heldout_protected_build_prep\DISPATCH_CL999B_PROTECTED_BUILD_SCRIPTS.md | 84f4562aac84461fd35111b23e8024ab79de5c943edd962102ce4205838879e5
C02 | output | T5\cl999_heldout_protected_build_prep\CLAIMS_DISPATCH_CL999B_PROTECTED_BUILD_SCRIPTS_4.txt | regex ^RESULT: PASS$ | exactly 1
C03 | sha | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_01_CL999B.md | 92eb8cb7e3f515316d2de7af78971d4579058119b29c582b409b52c2aff78676
C04 | output | T5\cl999_heldout_protected_build_prep\CLAIMS_SUPPLEMENT_01_CL999B.txt | regex ^RESULT: PASS$ | exactly 1
C05 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6158_10.4.42.243\stdout.txt | 24 | contains "3505627602944  78% /mnt/disk1"
C06 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6158_10.4.42.243\stdout.txt | 25 | contains "462012973056  89% /home"
C07 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6158_10.4.42.243\stdout.txt | 28 | contains "regular .zip files directly inside: 11, total bytes 1210154842352"
C08 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6158_10.4.42.243\stdout.txt | 29 | contains "cl999_build_rehearsal: exists no"
C09 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6159_10.4.42.241\stdout.txt | 25 | contains "2430608654336  70% /home"
C10 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6159_10.4.42.241\stdout.txt | 26 | contains "54508478464  98% /mnt/evo"
C11 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6159_10.4.42.241\stdout.txt | 27 | contains "cl999_build_rehearsal: exists no"
C12 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6159_10.4.42.241\stdout.txt | 31 | contains "base_dataset_provenance_cl133.py: 651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7"
C13 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6174_10.4.42.243\stdout.txt | 55 | contains "job file sha256 025c7a2e8f8615cad0964dd7556932d98f18d4275ba4500a56e0bfb1102a48d2"
C14 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb243_job_v2.sh | 025c7a2e8f8615cad0964dd7556932d98f18d4275ba4500a56e0bfb1102a48d2
C15 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6174_10.4.42.243\stdout.txt | 71 | contains "LISTCHECK VERDICT: PASS"
C16 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6174_10.4.42.243\stdout.txt | 73 | contains "ALLOWLIST rows 3; packages read 3; shards matched 4"
C17 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6174_10.4.42.243\stdout.txt | 74 | contains "ALLOWLIST package test: 2 matched"
C18 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6174_10.4.42.243\stdout.txt | 75 | contains "ALLOWLIST package train_vegas_3: 1 matched"
C19 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6174_10.4.42.243\stdout.txt | 76 | contains "ALLOWLIST package train_vegas_5: 1 matched"
C20 | sha | T5\cl999_heldout_protected_build_prep\exec_build\originals\enumerate_dev_anchors.py | 6d014c7f71e6dfd1e3a1018e75572f948fa1238fcfb6952e59777e45e43596d2
C21 | sha | T5\cl999_heldout_protected_build_prep\exec_build\originals\build_c_bound_lists.py | fff924f2fa820c8c35582a92c657e117501c6fe69f4243649fbcae9f5dffa943
C22 | sha | T5\cl999_heldout_protected_build_prep\exec_build\originals\task_B_config.json | 8d4c91fdeb0989b4abc69476614140d02eb9a4c842f0504db50ab4039459833a
C23 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\enumerate_anchors_param_v1.py | 4b18235731854a3737c3ea0c01ac4cb2e9809c50a9df46b38e140f5f4ef5e823
C24 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\build_c_bound_lists_param_v1.py | e4fdf39e7495f12395342b9c84236492f589e716abc245bff25a3b1001b77d54
C25 | sha | T5\cl999_heldout_protected_build_prep\exec_build\COPY_DIFFS_CL999B.diff | 97c8577f20837ee44a5cd8b0e49ce2e4b68cf5daea6a4bcecf8905a81656d707
C26 | line | T5\cl999_heldout_protected_build_prep\exec_build\prod\enumerate_anchors_param_v1.py | 354 | contains "dev15:{recording_id}:{actual}"
C27 | line | T5\cl999_heldout_protected_build_prep\exec_build\prod\enumerate_anchors_param_v1.py | 438 | contains "dev_anchors.csv"
C27a | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6174_10.4.42.243\stdout.txt | 95 | contains "scene files 55; conversion rows 55"
C28 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6174_10.4.42.243\stdout.txt | 99 | contains "listed paths 4; accepted 4; refused 0"
C29 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6174_10.4.42.243\stdout.txt | 101 | contains "deleted 0 of 4"
C29a | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb241_job.sh | 9de2e8ec3457f566cc61f837e5f7fbe86ebd6d66f2475042ce2d865ddf927c06
C30 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb_listcheck.py | f14d293fd3f92e0c88c8541d32a2d9468795cb97720d06419ad3f9f5dc70a6f7
C31 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb_allowlist_from_zips.py | 2a0274e89f81a319bfd676c9013e40b5321c5344784baba5d067e2324f7b4a5f
C32 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6174_10.4.42.243\stdout.txt | 118 | contains "C4 (information) main comparison: {'SAME': 55}"
C33 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6174_10.4.42.243\stdout.txt | 120 | contains "identity_sha256 16c9e55b113efacd408b25214eebab8faa9abe44f0e139d1cdae65576a7554d7 (CL965 A1: 16c9e55b113efacd408b25214eebab8faa9abe44f0e139d1cdae65576a7554d7)"
C34 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6174_10.4.42.243\stdout.txt | 131 | contains "controls PASS 15 FAIL 0"
C35 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6174_10.4.42.243\stdout.txt | 126 | contains "CONTROL N5_taskb_wrong_subset_value: rc 1, wanted nonzero, PASS"
C36 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6174_10.4.42.243\stdout.txt | 77 | contains "ALLOWLIST recordings with 0 matches: 0 (required 0)"
C37 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6174_10.4.42.243\stdout.txt | 78 | contains "ALLOWLIST recordings whose match count differs from db_shards: 0 (required 0)"
C38 | sha | T5\cl999_heldout_protected_build_prep\exec_build\ACCEPTANCE_PLAN_CL999B.md | 76a847f407191f550bcb2dd0eb6ed982e2415bab8081a7fab47bd4c0366e90c1
C39 | line | T5\cl999_heldout_protected_build_prep\exec_build\records\acceptance_plan_sha.txt | 1 | contains "2026-12-06 23:53:46 +0800"
C40 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6173_10.4.42.243\meta.json | 4 | contains "2026-12-06T23:54:54+08:00"
C41 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6174_10.4.42.243\stdout.txt | regex .expected_rows.: 55, .missing.: 0, .observed_duplicates.: 0, .observed_rows.: 55, .ordered_equal.: true, .recordings.: 3, .unexpected.: 0 | exactly 1
C42 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6174_10.4.42.243\stdout.txt | 102 | contains "package dir at end: entries 11, bytes 1210154842352; entries changed 0"
C43 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6177_10.4.42.243\stdout.txt | 59 | contains "list skipped (done)"
C44 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6177_10.4.42.243\stdout.txt | 67 | contains "delchk skipped (done)"
C45 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6173_10.4.42.243\stdout.txt | 55 | contains "job file sha256 34157b2b4bb88b897e1f4fb0d9d92f1cb92efab2108fcc84530e21920c4e182a"
C46 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6173_10.4.42.243\stdout.txt | 130 | contains "controls PASS 15 FAIL 0"
C47 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6178_10.4.42.243\stdout.txt | 54 | contains "extract: recording row 1 has files without extract/1.done (interrupted extraction)"
C48 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6174_10.4.42.243\stdout.txt | 84 | contains "MAP-S0-S1 VERDICT: PASS"
C49 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6174_10.4.42.243\stdout.txt | 86 | contains "MAP-COPY: files compared 7 (1426578580 bytes equal in size and sha256); mismatched 0"
C50 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6174_10.4.42.243\stdout.txt | 106 | contains "MAP-S0-S2 VERDICT: PASS"
C51 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6174_10.4.42.243\stdout.txt | 89 | contains "Task B selected_anchor_count 55; dev_anchors.csv sha256 4e2c1c494f323c1d45522d749b8a5f26a75e4ddab056170b3c1b3782c0bd80b1"
C52 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6174_10.4.42.243\stdout.txt | regex .source_rows.: 55, .status.: .PASS | exactly 1
C53 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6174_10.4.42.243\stdout.txt | 81 | contains "members planned 4, member lines across recordings 4"
C54 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6174_10.4.42.243\stdout.txt | 136 | contains "Route correction failed"
C55 | line | T5\cl965_heldout7b_apply_entry\exec2\protected_eligibility.py | 73 | contains "expected_h5_sha = '1033df33aa6356b183a4e56bb66104229ea5eff9b3ea85e0629ff36cdd453d19'"
C56 | line | T5\cl133_dev_to_241_and_783\deploy\plan_cl133_b1.json | 2 | contains "dev-v1"
C57 | line | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb_make_plan.py | 18 | contains "OLD_PREFIX = '/mnt/disk1/thsxw/unitraj_av2_v1/data/scenarionet/task_D_dev_anchors_2026-10-23_v1/'"
C58 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6173_10.4.42.243\stdout.txt | 149 | contains "dropped 2 protected-word lines; masked recording ids on 0 lines"
C59 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6174_10.4.42.243\stdout.txt | 150 | contains "dropped 1 protected-word lines; masked recording ids on 0 lines"
C60 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6183_10.4.42.241\stdout.txt | 40 | contains "job file sha256 9de2e8ec3457f566cc61f837e5f7fbe86ebd6d66f2475042ce2d865ddf927c06"
C61 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6183_10.4.42.241\stdout.txt | 45 | contains "Intel(R) Core(TM) Ultra 7 270K Plus"
C62 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6183_10.4.42.241\stdout.txt | 48 | contains "python 3.10.22 h5py 3.16.0 hdf5 2.0.0 numpy 2.2.6"
C63 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6183_10.4.42.241\stdout.txt | 79 | contains "sha256sum -c rc 0; OK lines 57; files under scenes 57; sums lines 57"
C64 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6183_10.4.42.241\stdout.txt | 108 | contains "BYTES 0.h5: SAME; size 468014321 / 468014321; sha 1033df33aa6356b183a4e56bb66104229ea5eff9b3ea85e0629ff36cdd453d19"
C65 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6183_10.4.42.241\stdout.txt | 112 | contains "BYTES provenance.jsonl: SAME"
C66 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6183_10.4.42.241\stdout.txt | 82 | contains "f008007e4b8ceb31fedc8c4dfb553aad0c77076b257b8f0201bb8f6f7f57612c"
C67 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6183_10.4.42.241\stdout.txt | regex ^..bit_differences.: 0, | exactly 1
C68 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6183_10.4.42.241\stdout.txt | regex .qualified.: 55, .replaceable.: 54, | exactly 1
C69 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6183_10.4.42.241\stdout.txt | 118 | contains "projection rows 55; fields ['key', 'qualified']"
C71 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6183_10.4.42.241\stdout.txt | 120 | contains "CONTROL N10_bytes_one_byte_changed: BYTES 0.h5: DIFFERENT, wanted DIFFERENT, PASS"
C72 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6183_10.4.42.241\stdout.txt | 121 | contains "CONTROL N11_elig_wrong_identity: rc 1, projection written no, wanted nonzero and no, PASS"
C73 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6183_10.4.42.241\stdout.txt | 122 | contains "controls PASS 2 FAIL 0"
C74 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6183_10.4.42.241\stdout.txt | 131 | contains "0:18.88"
C75 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6183_10.4.42.241\stdout.txt | 133 | contains "0:18.70"
C76 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6183_10.4.42.241\stdout.txt | 132 | contains "Maximum resident set size (kbytes): 1112976"
C77 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6183_10.4.42.241\stdout.txt | 55 | contains "scenarios/sd_nuplan_v1.1_"
C78 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb_neg_fixtures.py | b000b1a3e8d98a51a991daf52bef09022e262d61c52c761bcc29a81be3645e9f
C79 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb_projection_fields.py | 00eda6072e2612994d63ba5cf2411d1db207c8de8e100d2005f287cd543fee88
C80 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\launch_241_v2.sh.in | 65f4846c10b5437d473da96dd2cc3054548200d5bfceb78cd2200582bc7d46c6
C81 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6186_10.4.42.241\stdout.txt | 39 | contains "sha256sum -c rc 0; OK lines 57; files under scenes 57; sums lines 57"
C82 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6186_10.4.42.241\stdout.txt | 40 | contains "lines not ending in ': OK': 0"
C83 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6186_10.4.42.241\stdout.txt | 47 | contains "pull skipped (done)"
C84 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6186_10.4.42.241\stdout.txt | 52 | contains "elig skipped (done)"
C85 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6186_10.4.42.241\stdout.txt | 73 | contains "0, 5104 MiB, 98 %"
C86 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6186_10.4.42.241\stdout.txt | 74 | contains "1, 20796 MiB, 96 %"
C87 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6174_10.4.42.243\stdout.txt | 147 | contains "3790711800"
C88 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6186_10.4.42.241\stdout.txt | 125 | contains "2097908154"
C89 | sha | T5\cl999_heldout_protected_build_prep\exec_build\WALK_CL999B_PROTECTED_BUILD.md | 1d588b3af25a1711179594d5b399bbee08ff042236f170aae591ce30fccd9ccf
C89a | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\launch_243.sh.in | e8d2b7cdbf18288d2f2980426e7d6f122455da2334027df534229dd63f0f2550
C89b | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb_rows_compare.py | 906b3088bb65e2b3e2df3ce8418de5b8173ca42ffb0cf2f0cc4a0fab877d1066
C89c | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb_json_get.py | ae539a04d15f2423123a5d1cf8805a5d2672ed7a9c64063527f9486286901904
C89d | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb_make_plan.py | 330a5e3bf3e25555393f1242f89f66ce89e8380942f98e21521a74a58f5f3ca3
C90 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6186_10.4.42.241\meta.json | 5 | contains "36d914a582ad19754c781494036547a6c03f7bf4e289d4d4acd35b650503a458"
C90b | sha | T5\cl999_heldout_protected_build_prep\exec_build\scripts\r8_241_resume.sh | 36d914a582ad19754c781494036547a6c03f7bf4e289d4d4acd35b650503a458
C91 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6174_10.4.42.243\meta.json | 5 | contains "ac2721c3ee40511960d5042c9b4c348aebb8a313f08a2ee0edd05b32b64032a3"
C92 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6177_10.4.42.243\meta.json | 5 | contains "6102b3eb605b3bdeaacfd4db9f035b01ccadae5dd7fea4ae202a67c9746a619a"
C93 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6178_10.4.42.243\meta.json | 5 | contains "ab37d8da728c50ca5cce30bd2ff9370ee08dab0a12e44a9a234f2d0ecd46b9b8"
C94 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6183_10.4.42.241\meta.json | 5 | contains "f658acfba4120a7915a74426ccb08e0d12b3c6172366c12613391712f52ff00f"
C95 | sha | T5\cl965_heldout7b_apply_entry\exec2\protected_eligibility.py | ecf79acd8b19a201a417cc59d4c33a97ff8d441f27e4eac84aee097ecd64424e
C97 | line | T5\cl999_heldout_protected_build_prep\exec_build\COPY_DIFFS_CL999B.diff | 7 | contains "--split"
C98 | line | T5\cl999_heldout_protected_build_prep\exec_build\COPY_DIFFS_CL999B.diff | 8 | contains "--expected-recordings"
N01 | nocode | executor report: rehearsal outcome, steps not reached, step-1 readings, acceptance rows, rulings requested, engineering changes and file list
```
