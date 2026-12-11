# 补充 04 交付（CL968 留出 H5 前提只读检查）：`data/raw/nuplan/zips` 下的 11 个压缩包装着 dev 的全部 1273 个数据库文件、146 段录制全齐 [C41][C42]

Tier 1 - 写错的代价是 7b 凭据第 9 项把场景转换的数据来源写错；恢复途径是按本文所列 SSH 记录与原始输出重核。
Action: none
写于 2026-12-05 18:27，执行会话「留出H5前提」。补充 04 [C01]，前一份交付是补充 03 的报告 [C04]。交给「留出线7b」把关。[N01]

## 0 第 0 步

- 补充旁的 `CLAIMS_SUPPLEMENT_04_CL968_H5_PRECHECK.txt` 最后一行是 `RESULT: PASS`，记录的填时后摘要等于我收到的补充摘要 [C02][C03][C01]。[N01]
- 补充第 1 节对补充 03 交付的描述与那份报告一致 [C04]。没有发现与理由矛盾的文件或输出。[N01]
- 补充列的是要读的项目，没有列验收性质，所以本次没有验收计划。[N01]

## 1 做法

- 新模板 `r7_243_zips.sh.in`，开头写明做什么 [C05]：列 `zips` 下的普通文件（编号、字节数、修改时间、文件名，名字经录制名与受保护词过滤）；对每个 `.zip` 用系统 `python3 -I -B` 的 `zipfile` 只读中央目录（不解压、不写），按编号报条目数、`.db` 条目数、等于 dev 清单路径的条目数与命中的录制数；最后报合计与判定。包内条目名一律不打印。生成器沿用 `make_r5b_script.py`，清单与前两轮逐字节相同 [C06][C07]。[N01]
- 补充没有要求、我加的一项计数：`.db` 条目中文件名与 dev 某个文件同名、但路径不同的个数，用来区分“包里没有”与“包里有但路径前缀不同”。只计数。[N01]
- 本机 WSL Ubuntu 22.04 替身演练：坏包报读错、非 zip 跳过、同名不同路径的 100 条只进诊断计数、名字带受保护词的包名被过滤但其计数照报、全齐时判定为全齐、少一个包时判定为不齐；20 项检查 0 项失败 [C08][C09][C10][C11][C12][C13]。[N01]

## 2 结果（SSH #5897，243 时钟 18:21:30）

发送前检查：清单 1273 行、录制序号 146 个 [C14]；录制名过滤的服务器端自检 PASS [C15]。`zips` 目录存在、可读可进 [C16]；普通文件 11 个，其他条目 0，隐藏条目 0 [C17]。[N01]

| 编号 | 压缩包 | 修改时间 | dev 路径命中 | 命中录制 | 同名不同路径 [N01] |
|---|---|---|---|---|---|
| 1 | `nuplan-v1.1_test.zip` [C18] | 10-18 | 104 | 13 [C29] | 0 |
| 2 | `nuplan-v1.1_train_boston.zip` [C19] | 10-17 | 119 | 18 [C30] | 0 |
| 3 | `nuplan-v1.1_train_pittsburgh.zip` [C20] | 10-17 | 150 | 21 [C31] | 0 |
| 4 | `nuplan-v1.1_train_singapore.zip` [C21] | 10-17 | 149 | 23 [C32] | 0 |
| 5 | `nuplan-v1.1_train_vegas_1.zip` [C22] | 10-18 | 53 | 4 [C33] | 0 |
| 6 | `nuplan-v1.1_train_vegas_2.zip` [C23] | 10-19 | 183 | 13 [C34] | 0 |
| 7 | `nuplan-v1.1_train_vegas_3.zip` [C24] | 10-18 | 273 | 19 [C35] | 0 |
| 8 | `nuplan-v1.1_train_vegas_4.zip` [C25] | 10-18 | 151 | 17 [C36] | 0 |
| 9 | `nuplan-v1.1_train_vegas_5.zip` [C26] | 10-19 | 65 | 11 [C37] | 0 |
| 10 | `nuplan-v1.1_train_vegas_6.zip` [C27] | 10-20 | 26 | 7 [C38] | 0 |
| 11 | `nuplan-v1.1_val.zip` [C28] | 10-19 | 0 | 0 [C39] | 0 |

- 每个包的条目数、`.db` 条目数与字节数见各行引用的原始输出行 [C18][C29]。[N01]
- 合计：11 个包都读到了 [C40]；dev 路径命中合计 1273，不同的 dev 路径命中 1273 of 1273 [C41]；全部文件都在包里的录制 146 of 146 [C42]；判定为“包里装着全部 1273 个 dev 路径与全部 146 段录制” [C43]。按补充第 2 节第 4 条，到此停下。[N02]
- 交叉核对：每个包的命中数与命中录制数，和本机从 dev 清单算出的各分片文件数、录制数逐个相同（例如 `test` 104 个文件、13 段录制，`train_vegas_3` 273 个、19 段）[C44][C45][C29][C35]；没有一段录制跨分片 [C46]。同名不同路径的诊断计数全是 0，说明包内路径与清单的 `data/cache/<分片>/<日志>.db` 写法一致 [C29][C39]。[N01]

## 3 读法

- 压缩包是 dev 场景转换的数据来源：dev 用到的每一个数据库文件都以清单里的相对路径存在于这些包中 [C41][C42]。[N01]
- 转换入口按 `dbroot / member_path` 读普通文件（补充 01 的报告），而现在 243 上没有解开的 `data/cache`（补充 03 的报告）[C47][C04]。所以 10-23 转换时这些包应当被解到某个目录作 `--dbroot`，之后那个目录不在了；解到哪里、何时删除，本轮读数不能回答。[N03]
- 对 7b（推断，未查）：留出集若也来自这些分片，转换前要先把所需的包解开；11 个包合计 1210154842352 字节，约 1.1 TiB（我把各行字节数相加；与 `df -h` 同为 1024 进制）[C18][C28]，`/mnt/disk1` 在第 1 轮可用 3.2T（补充 01 的报告）[C47]；解开后的大小没有读。解开与否、解到哪里是把关方的决定，本件不放行解压。[N03]

## 4 申报与工程记录

- 每次 SSH 先执行 `nvidia-smi` 与 `free -g`：243 的 GPU 上有别人的负载（15989 MiB，80%）[C48][C49]。服务器上没有写入，只读了 11 个包的中央目录。[N01]
- SSH 记录的请求摘要等于本机脚本摘要，rc 0 [C50][C51]。输出里形如录制名的片段为 0 [C52]。dev 路径随脚本存进本机 SSH 记录目录（补充 03 已说记录在案即可）。[N01]
- 241 没有连接。没有用子代理或工作流。[N01]

## 5 前提文件节

底单由共用扫描脚本生成：`records\scan_session_05.txt`，覆盖从读补充 04 起的 20 次工具调用 [C53]。之后的调用不在其中。[N01]

| 行 | 标记 | 支撑 |
|---|---|---|
| 补充 04 与其回执 | 前提 | 第 0 节；若不同，第 0 节结论不成立 [N01] |
| 补充 03、补充 01 的报告 | 前提 | 第 0 节理由对照、第 3 节的入口读法与空间读数 [N01] |
| `cl133...\deploy\inputs\dev2915.cbound.json` | 前提 | 清单的来源 [N01] |
| `records\make_r7_01.txt` 与生成的清单、脚本 | 前提 | 第 1、2 节 [N01] |
| SSH #5897（`records\r7_243_console.txt`） | 前提 | 第 2、3 节 [N01] |
| `records\rehearse_r7_wsl_01.txt` | 前提 | 第 1 节最后一条 [N01] |
| `ssh_log.py`、`scan_session.py`、`scan_rec_tokens.py`、提交检查工具、WSL | 工具 | SSH、扫描、提交检查、演练 [N01] |

应有却不存在：10-23 转换时解包目录的记录（三处配置与运行目录里都没有，见补充 01 的报告）[C47]。[N02]

## 6 破坏性命令扫描

扫描标出 8 次调用 [C53]：写本任务 `scripts\` 下的新文件（模板写好后、第一次运行前改过两处：文件编号改为不含隐藏文件，使 bash 列表与 python 的编号一致）、把输出重定向到 `records\` 下的新文件、发送 SSH。演练在本机 WSL 的 `/tmp` 下。没有删除，没有改动交付过的文件。[N01]

## 7 文件

- 脚本：`scripts\r7_243_zips.sh.in` [C54]，生成的 `scripts\dev1273_member_paths_r7.txt` [C06] 与发送的 `scripts\r7_243_zips.sh` [C55]，演练 `scripts\rehearse_r7_wsl.sh` [C56]；生成器 `scripts\make_r5b_script.py` 沿用 [C57]。[N01]
- 原始输出：`records\r7_243_console.txt` [C58]；SSH 记录 #5897 在 `cl131_post_seed2_tools\phase_b\ssh_log\`。[N01]
- 检查输出：`records\make_r7_01.txt` [C59]，`records\rehearse_r7_wsl_01.txt` [C60]，`records\scan_rec_tokens_04.txt` [C61]，`records\scan_session_05.txt` [C53]。[N01]

本报告交付后停下，等把关方的决定。[N01]

SUPERSEDED-OK dev1273_member_paths.txt 有意绑定补充 02 那一轮的清单，用来说明本轮清单与它逐字节相同

```claims
C01 | sha | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_04_CL968_H5_PRECHECK.md | 43a35a02a8eaf34adc68138d136dc117498d87785a1e597c3420d262dcb9c0ef
C02 | line | T5\cl968_heldout7b_cl965_supp01\CLAIMS_SUPPLEMENT_04_CL968_H5_PRECHECK.txt | 2 | contains "draft sha256 after fill: 43a35a02a8eaf34adc68138d136dc117498d87785a1e597c3420d262dcb9c0ef"
C03 | line | T5\cl968_heldout7b_cl965_supp01\CLAIMS_SUPPLEMENT_04_CL968_H5_PRECHECK.txt | 15 | contains "RESULT: PASS"
C04 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\REPORT_CL968_H5PRE_SUPP03.md | 79d226542f7aeddefe385c36c9963c16e6d63b79ec89de54e0ed6bd066d7179e
C05 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\r7_243_zips.sh | 2 | contains "round 7 on 243 (read-only, no extraction)"
C06 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\dev1273_member_paths_r7.txt | ccba894776d6cd46f272721884048cc82174b3214455be78d504d33b9452b80c
C07 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\dev1273_member_paths.txt | ccba894776d6cd46f272721884048cc82174b3214455be78d504d33b9452b80c
C08 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_r7_wsl_01.txt | 7 | contains "PASS name_dropped"
C09 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_r7_wsl_01.txt | 8 | contains "PASS f1"
C10 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_r7_wsl_01.txt | 10 | contains "PASS f3"
C11 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_r7_wsl_01.txt | 17 | contains "PASS verdict"
C12 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_r7_wsl_01.txt | 22 | contains "PASS c2_verdict"
C13 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_r7_wsl_01.txt | 23 | contains "failures: 0"
C14 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r7_243_console.txt | 15 | contains "lines 1273 (expected 1273), recording indices 146 (expected 146)"
C15 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r7_243_console.txt | 5 | contains "SELFTEST PASS"
C16 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r7_243_console.txt | 18 | contains "zips dir: exists yes, -r yes, -x yes"
C17 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r7_243_console.txt | 30 | contains "regular files: 11, other entries (dirs, broken links, ...; names not printed): 0, hidden entries (not listed, not read): 0"
C18 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r7_243_console.txt | 19 | contains "file 1: 95919476643 bytes, mtime 2026-10-18 04:53:45.603867276 +0800, name nuplan-v1.1_test.zip"
C19 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r7_243_console.txt | 20 | contains "mtime 2026-10-17 19:02:55.468251326 +0800, name nuplan-v1.1_train_boston.zip"
C20 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r7_243_console.txt | 21 | contains "mtime 2026-10-17 17:38:03.042162844 +0800, name nuplan-v1.1_train_pittsburgh.zip"
C21 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r7_243_console.txt | 22 | contains "mtime 2026-10-17 18:48:11.827235972 +0800, name nuplan-v1.1_train_singapore.zip"
C22 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r7_243_console.txt | 23 | contains "mtime 2026-10-18 14:50:36.265489490 +0800, name nuplan-v1.1_train_vegas_1.zip"
C23 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r7_243_console.txt | 24 | contains "mtime 2026-10-19 01:53:52.519180954 +0800, name nuplan-v1.1_train_vegas_2.zip"
C24 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r7_243_console.txt | 25 | contains "mtime 2026-10-18 14:45:50.667484528 +0800, name nuplan-v1.1_train_vegas_3.zip"
C25 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r7_243_console.txt | 26 | contains "mtime 2026-10-18 18:34:26.181722836 +0800, name nuplan-v1.1_train_vegas_4.zip"
C26 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r7_243_console.txt | 27 | contains "mtime 2026-10-19 15:58:33.782061547 +0800, name nuplan-v1.1_train_vegas_5.zip"
C27 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r7_243_console.txt | 28 | contains "mtime 2026-10-20 00:02:11.275565729 +0800, name nuplan-v1.1_train_vegas_6.zip"
C28 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r7_243_console.txt | 29 | contains "mtime 2026-10-19 08:39:19.753603643 +0800, name nuplan-v1.1_val.zip"
C29 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r7_243_console.txt | 33 | contains "file 1: entries 1351, .db entries 1349, dev path hits 104, recordings hit 13, diagnostic: .db with a dev file name under another path 0"
C30 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r7_243_console.txt | 34 | contains "file 2: entries 1649, .db entries 1647, dev path hits 119, recordings hit 18, diagnostic: .db with a dev file name under another path 0"
C31 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r7_243_console.txt | 35 | contains "file 3: entries 1562, .db entries 1560, dev path hits 150, recordings hit 21, diagnostic: .db with a dev file name under another path 0"
C32 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r7_243_console.txt | 36 | contains "file 4: entries 2398, .db entries 2396, dev path hits 149, recordings hit 23, diagnostic: .db with a dev file name under another path 0"
C33 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r7_243_console.txt | 37 | contains "file 5: entries 1752, .db entries 1750, dev path hits 53, recordings hit 4, diagnostic: .db with a dev file name under another path 0"
C34 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r7_243_console.txt | 38 | contains "file 6: entries 1928, .db entries 1926, dev path hits 183, recordings hit 13, diagnostic: .db with a dev file name under another path 0"
C35 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r7_243_console.txt | 39 | contains "file 7: entries 1814, .db entries 1812, dev path hits 273, recordings hit 19, diagnostic: .db with a dev file name under another path 0"
C36 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r7_243_console.txt | 40 | contains "file 8: entries 948, .db entries 946, dev path hits 151, recordings hit 17, diagnostic: .db with a dev file name under another path 0"
C37 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r7_243_console.txt | 41 | contains "file 9: entries 564, .db entries 562, dev path hits 65, recordings hit 11, diagnostic: .db with a dev file name under another path 0"
C38 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r7_243_console.txt | 42 | contains "file 10: entries 583, .db entries 581, dev path hits 26, recordings hit 7, diagnostic: .db with a dev file name under another path 0"
C39 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r7_243_console.txt | 43 | contains "file 11: entries 1383, .db entries 1381, dev path hits 0, recordings hit 0, diagnostic: .db with a dev file name under another path 0"
C40 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r7_243_console.txt | 44 | contains "zips read: 11 of 11 files"
C41 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r7_243_console.txt | 45 | contains "total dev path hits over all zips: 1273; distinct dev paths hit: 1273 of 1273"
C42 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r7_243_console.txt | 46 | contains "recordings with all files in the zips: 146 of 146; recordings with any file in the zips: 146 of 146"
C43 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r7_243_console.txt | 47 | contains "verdict: zips hold all 1273 dev paths and all 146 recordings"
C44 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\make_r7_01.txt | 3 | contains "dev list shard test: 104 files, 13 recordings"
C45 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\make_r7_01.txt | 9 | contains "dev list shard train_vegas_3: 273 files, 19 recordings"
C46 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\make_r7_01.txt | 13 | contains "recordings spanning more than one shard: 0"
C47 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\REPORT_CL968_H5PRE_SUPP01.md | 4911acc3848eba4a7e40389168fe14752767651e1f9c24f489194a5fe3c20db0
C48 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r7_243_console.txt | 9 | contains "15989 MiB, 32607 MiB, 80 %"
C49 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r7_243_console.txt | 12 | contains "Mem:              60"
C50 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\5897_10.4.42.243\meta.json | 5 | contains "71686219f9563a591c5d098eec59ed13decc484b094ba93583a11e165a92e934"
C51 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r7_243_console.txt | 52 | contains "#5897 host=10.4.42.243 rc=0"
C52 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\scan_rec_tokens_04.txt | 4 | contains "files: 2, failures: 0"
C53 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\scan_session_05.txt | 54142857226332330dc32892cbf4919ae84f690300eb8e4f93ceaff242405197
C54 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\r7_243_zips.sh.in | be9c830443bbb6b5af6c59168a5928f7dacdefb67ff07dcc0e9cee228f543ba6
C55 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\r7_243_zips.sh | 71686219f9563a591c5d098eec59ed13decc484b094ba93583a11e165a92e934
C56 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\rehearse_r7_wsl.sh | f547a8f7c051729f7c5dc124387abd0d9af556ca32c82708e05c11a9a485d3ab
C57 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\make_r5b_script.py | 468af823d40a0ce2ba054f3593362b394f016f65a3070dd6b930eefb40ae8b33
C58 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r7_243_console.txt | a91a047cc91f3fc3349aa8e25a1adb37ca7e83da1cc91a14c3eebf04451b5ac8
C59 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\make_r7_01.txt | adfb82180c34f22707f445d9e1fc7f332e3aeace7e5ef1f9df6922a908764a3e
C60 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_r7_wsl_01.txt | b94aa9832e2dbafb2ad2fe2d068ae897987ea72dbf51dff62b91dc7c8572fba7
C61 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\scan_rec_tokens_04.txt | 7dc25ee8a9c388ae0b4a35cd5fa146a55b5a7baa09f4644827f79e781779f267
N01 | nocode | 执行方的读数出处、申报与工作记录；不是对代码行为的断言
N02 | nocode | 停下的位置与判定；不是对代码行为的断言
N03 | nocode | 由读数推出的读法与对 7b 的影响，标为推断或未查
```
