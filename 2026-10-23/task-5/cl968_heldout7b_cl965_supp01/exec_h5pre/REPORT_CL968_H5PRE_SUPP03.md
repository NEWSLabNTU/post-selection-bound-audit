# 补充 03 交付（CL968 留出 H5 前提只读检查）：四个候选根下 dev 的数据库文件都是 0；三个原候选根没有 data/cache，项目根的 data/cache 里只有试跑缓存，按补充停下

Tier 1 - 写错的代价是 7b 凭据第 9 项把场景转换的数据来源写错；恢复途径是按本文所列 SSH 记录与原始输出重核。
Action: none
写于 2026-12-05 18:16，执行会话「留出H5前提」。补充 03 [C01]，前一份交付是补充 02 的报告 [C04]。交给「留出线7b」把关。[N01]

## 0 第 0 步

- 补充旁有两份回执：`CLAIMS_SUPPLEMENT_03_CL968_H5_PRECHECK.txt` 结论是 REFUSE，记的是另一份字节 [C05]；带 `_2` 的这份最后一行是 `RESULT: PASS`，记录的填时后摘要等于我收到的补充摘要 [C02][C03][C01]。以带 `_2` 的为准。[N01]
- 补充的理由与我读到的文件对照：第 1 节对补充 02 交付的描述（三个根都是 0、1273 个路径、两种计数）与那份报告一致 [C04]。没有发现与理由矛盾的文件或输出。[N01]
- 补充列的是要读的项目，没有列验收性质，所以本次没有验收计划。[N01]

## 1 做法

- 补充第 2 节第 1 条说“用同一份脚本（r5b）加第四个候选根” [C06]。加根、加可读性读数、放行 `test` 分片名都要改脚本，所以我写了新模板 `r6_243_dev_root.sh.in`，开头逐条写明相对 r5b 的改动 [C07][C08][C09]；判定规则、清单、计数和过滤都不变。生成脚本沿用 `make_r5b_script.py`，没有改；生成的清单与补充 02 那一轮逐字节相同 [C10][C11]。[N01]
- 可读性读数按补充第 2 节第 2 条：每个根报根本身与其 `data/cache` 的存在、是否目录、`test -r`、`test -x`；`data/cache` 一级条目里符号链接与普通目录的个数；符号链接只报解析后目标的前两级目录名 [C12]。`gate_s_pilot_v0_1` 按名字排除在条目计数之外，不进入。[N01]
- 本机 Git Bash 不能建真正的符号链接，所以这一轮的替身演练在本机 WSL Ubuntu 22.04 里跑（与 243 同一发行版）：项目根的 `data/cache` 放 10 个指向别处的分片符号链接时，脚本报符号链接 10、目标前两级目录名、项目根 146 of 146 并选中它，`test` 分片照打；两个根都齐时停下；22 项检查 0 项失败 [C13][C14][C15][C16]。[N01]

## 2 结果（SSH #5896，243 时钟 18:11:37）

发送前检查：清单 1273 行、录制序号 146 个 [C17]；录制名过滤的服务器端自检 PASS [C18]。[N01]

| 候选根 | 根本身 | 其下 `data/cache` | 在的文件 / 1273 | 全部文件都在的录制 / 146 [N01] |
|---|---|---|---|---|
| `data/raw/nuplan` | 存在、可读可进 [C19] | 不存在 [C20] | 0 [C21] | 0 [C22] |
| `extracted/nuplan-v1.1/trainval` | 存在、可读可进 [C23] | 不存在 [C24] | 0 [C25] | 0 [C26] |
| `data/extracted` | 存在、可读可进 [C27] | 不存在 [C28] | 0 [C29] | 0 [C30] |
| 项目根 `.` | 存在、可读可进 [C31] | 存在、是目录、不是符号链接、可读可进 [C32] | 0 [C33] | 0 [C34] |

- 项目根 `data/cache` 的一级条目：符号链接 0，普通目录 0，其他 0；`gate_s_pilot_v0_1` 在，按名字排除 [C35]。也就是说，除了那个 10-22 的试跑缓存，项目根的 `data/cache` 是空的。[N01]
- 四个根的阴性对照都是 0 [C36]。没有一个根是 146 [C37]，脚本停下 [C38]。按补充“若四个根都不是 146：停下报告各自的两种计数与第 2 条的读数，不再试别的目录” [C39]，我没有试别的目录；分片计数与地图文件检查没有做。[N02]

## 3 读法与下一步

- 读法：dev 转换在 10-23 用的数据库文件，现在不在 243 这四个位置的任何 `data/cache` 下。三个原候选根连 `data/cache` 都没有；补充 02 的 0 不是权限或符号链接造成的 [C20][C24][C28][C35]。[N03]
- 它们是被移走、删掉，还是当时就在别的磁盘上，从本轮读数分不出来。能回答的来源仍是 10-23 那次启动的记录（`research_execution_2026-10-23`，不在读取范围内，未打开）。[N02]
- 对 7b 的影响（推断，未查）：留出集的场景转换同样要从 nuPlan 数据库读，若 243 上现在没有解开的数据库文件，转换前要先确定数据从哪里来；`data/raw/nuplan` 下有 `zips` 目录（10-20），里面有什么本轮没有读 [C40]。[N03]

## 4 申报与工程记录

- 演练在本机 WSL 的 `/tmp` 下建替身树，不在任何服务器上。[N01]
- 每次 SSH 先执行 `nvidia-smi` 与 `free -g`：243 的 GPU 上有别人的负载（15969 MiB，73%）[C41][C42]。服务器上没有写入。[N01]
- SSH 记录的请求摘要等于本机脚本摘要，rc 0 [C43][C44]。输出里形如录制名的片段为 0 [C45]。dev 路径随脚本存进本机 SSH 记录目录，补充 03 已说记录在案即可。[N01]
- 241 没有连接（本件访问块禁止）。没有用子代理或工作流。[N01]

## 5 前提文件节

底单由共用扫描脚本生成：`records\scan_session_04.txt`，覆盖从读补充 03 起的 22 次工具调用 [C46]。之后的调用不在其中。[N01]

| 行 | 标记 | 支撑 |
|---|---|---|
| 补充 03 与两份回执 | 前提 | 第 0 节；若不同，第 0 节结论不成立 [N01] |
| 补充 02 的报告 | 前提 | 第 0 节理由对照、第 1 节沿用的脚本 [N01] |
| `cl133...\deploy\inputs\dev2915.cbound.json` | 前提 | 清单的来源 [N01] |
| `records\make_r6_01.txt` 与生成的清单、脚本 | 前提 | 第 1、2 节 [N01] |
| SSH #5896（`records\r6_243_console.txt`） | 前提 | 第 2、3 节 [N01] |
| `records\rehearse_r6_wsl_01.txt` | 前提 | 第 1 节最后一条 [N01] |
| `records\r2_243_console.txt` 第 3 节引用的那一行（约定不再打开的一段之外） | 前提 | 第 3 节最后一条 [N01] |
| `ssh_log.py`、`scan_session.py`、`scan_rec_tokens.py`、提交检查工具、WSL | 工具 | SSH、扫描、提交检查、演练 [N01] |

应有却不存在：dev 转换实际用的根目录（四个候选下都没有 dev 的数据库文件）。[N02]

## 6 破坏性命令扫描

扫描标出 6 次调用 [C46]：写本任务 `scripts\` 下的新文件、把输出重定向到 `records\` 下的新文件、发送 SSH；另有一次把 `wsl -l` 的错误输出丢弃。本机在临时目录试建过一次符号链接（失败，只留下一个空目录）。没有删除，没有改动交付过的文件。[N01]

## 7 文件

- 脚本：`scripts\r6_243_dev_root.sh.in` [C47]，生成的 `scripts\dev1273_member_paths_r6.txt` [C10] 与发送的 `scripts\r6_243_dev_root.sh` [C48]，演练 `scripts\rehearse_r6_wsl.sh` [C49]；生成器 `scripts\make_r5b_script.py` 沿用 [C50]。[N01]
- 原始输出：`records\r6_243_console.txt` [C51]；SSH 记录 #5896 在 `cl131_post_seed2_tools\phase_b\ssh_log\`。[N01]
- 检查输出：`records\make_r6_01.txt` [C52]，`records\rehearse_r6_wsl_01.txt` [C53]，`records\scan_rec_tokens_03.txt` [C54]，`records\scan_session_04.txt` [C46]。[N01]

本报告交付后停下，等把关方的决定。[N01]

SUPERSEDED-OK dev1273_member_paths.txt 有意绑定补充 02 那一轮的清单，用来说明本轮清单与它逐字节相同
SUPERSEDED-OK CLAIMS_SUPPLEMENT_03_CL968_H5_PRECHECK.txt 有意绑定较早的 REFUSE 回执，第 0 节说明以带 _2 的为准

```claims
C01 | sha | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_03_CL968_H5_PRECHECK.md | 07cb1ab9317c980397a95008b763e528ac7b7c2ee48a13c08ebe233f94a5b780
C02 | line | T5\cl968_heldout7b_cl965_supp01\CLAIMS_SUPPLEMENT_03_CL968_H5_PRECHECK_2.txt | 2 | contains "draft sha256 after fill: 07cb1ab9317c980397a95008b763e528ac7b7c2ee48a13c08ebe233f94a5b780"
C03 | line | T5\cl968_heldout7b_cl965_supp01\CLAIMS_SUPPLEMENT_03_CL968_H5_PRECHECK_2.txt | 15 | contains "RESULT: PASS"
C04 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\REPORT_CL968_H5PRE_SUPP02.md | f060344536e06b4571c936e9b4b155ca63c180271112e7ee1fd664621bdf898f
C05 | line | T5\cl968_heldout7b_cl965_supp01\CLAIMS_SUPPLEMENT_03_CL968_H5_PRECHECK.txt | 16 | contains "RESULT: REFUSE"
C06 | line | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_03_CL968_H5_PRECHECK.md | 15 | contains "用同一份脚本（`r5b`）加第四个候选根"
C07 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\r6_243_dev_root.sh | 3 | contains "Based on r5b_243_dev_root.sh.in (sent as #5895)"
C08 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\r6_243_dev_root.sh | 4 | contains "fourth candidate root: the project root itself"
C09 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\r6_243_dev_root.sh | 9 | contains "shard name printing also covers the exact name `test`"
C10 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\dev1273_member_paths_r6.txt | ccba894776d6cd46f272721884048cc82174b3214455be78d504d33b9452b80c
C11 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\dev1273_member_paths.txt | ccba894776d6cd46f272721884048cc82174b3214455be78d504d33b9452b80c
C12 | line | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_03_CL968_H5_PRECHECK.md | 16 | contains "只报指向路径的前两级目录名"
C13 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_r6_wsl_01.txt | 6 | contains "PASS entries_proj"
C14 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_r6_wsl_01.txt | 12 | contains "PASS decide"
C15 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_r6_wsl_01.txt | 13 | contains "PASS shard_test"
C16 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_r6_wsl_01.txt | 25 | contains "failures: 0"
C17 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r6_243_console.txt | 15 | contains "lines 1273 (expected 1273), recording indices 146 (expected 146)"
C18 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r6_243_console.txt | 5 | contains "SELFTEST PASS"
C19 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r6_243_console.txt | 18 | contains "root data/raw/nuplan: exists yes, dir yes, -r yes, -x yes"
C20 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r6_243_console.txt | 18 | contains "data/cache: exists no, dir no, symlink no, -r no, -x no"
C21 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r6_243_console.txt | 28 | contains "root data/raw/nuplan: files present 0 of 1273"
C22 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r6_243_console.txt | 28 | contains "recordings with all files present 0 of 146"
C23 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r6_243_console.txt | 20 | contains "root extracted/nuplan-v1.1/trainval: exists yes, dir yes, -r yes, -x yes"
C24 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r6_243_console.txt | 20 | contains "data/cache: exists no, dir no, symlink no, -r no, -x no"
C25 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r6_243_console.txt | 30 | contains "root extracted/nuplan-v1.1/trainval: files present 0 of 1273"
C26 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r6_243_console.txt | 30 | contains "recordings with all files present 0 of 146"
C27 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r6_243_console.txt | 22 | contains "root data/extracted: exists yes, dir yes, -r yes, -x yes"
C28 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r6_243_console.txt | 22 | contains "data/cache: exists no, dir no, symlink no, -r no, -x no"
C29 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r6_243_console.txt | 32 | contains "root data/extracted: files present 0 of 1273"
C30 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r6_243_console.txt | 32 | contains "recordings with all files present 0 of 146"
C31 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r6_243_console.txt | 24 | contains "root .: exists yes, dir yes, -r yes, -x yes"
C32 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r6_243_console.txt | 24 | contains "data/cache: exists yes, dir yes, symlink no, -r yes, -x yes"
C33 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r6_243_console.txt | 34 | contains "root .: files present 0 of 1273"
C34 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r6_243_console.txt | 34 | contains "recordings with all files present 0 of 146"
C35 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r6_243_console.txt | 25 | contains "root . data/cache first-level entries: symlinks 0, plain dirs 0, other 0, gate_s_pilot_v0_1 present (excluded): 1"
C36 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r6_243_console.txt | 34 | contains "negative control (synthetic missing path) found: 0 (expected 0)"
C37 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r6_243_console.txt | 36 | contains "roots with 146 of 146 recordings: 0"
C38 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r6_243_console.txt | 38 | contains "no single root holds all 146: stop after counts"
C39 | line | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_03_CL968_H5_PRECHECK.md | 18 | contains "若四个根都不是 146：停下报告各自的两种计数与第 2 条的读数，不再试别的目录"
C40 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r2_243_console.txt | 300 | contains "2026-10-20 /mnt/disk1/thsxw/unitraj_av2_v1/data/raw/nuplan/zips"
C41 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r6_243_console.txt | 9 | contains "15969 MiB, 32607 MiB, 73 %"
C42 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r6_243_console.txt | 12 | contains "Mem:              60"
C43 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\5896_10.4.42.243\meta.json | 5 | contains "35cb1858b3b218ced98dc06d3bcd79ec53f29b7f46a8d506ec894c517d0df14d"
C44 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r6_243_console.txt | 41 | contains "#5896 host=10.4.42.243 rc=0"
C45 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\scan_rec_tokens_03.txt | 4 | contains "files: 2, failures: 0"
C46 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\scan_session_04.txt | f4014e92a416ef42f1aca7f8d23806542e93353f21041cd56251732b19fca98f
C47 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\r6_243_dev_root.sh.in | 5abc4dc5d3533ac9e32157f447d7eb6b1a3f98b29c8b69483c9bef45d51e7c2d
C48 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\r6_243_dev_root.sh | 35cb1858b3b218ced98dc06d3bcd79ec53f29b7f46a8d506ec894c517d0df14d
C49 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\rehearse_r6_wsl.sh | ab9239b11e7fa6c7d82d2453a7d823ea34567d8306681836bffce549f15d5670
C50 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\make_r5b_script.py | 468af823d40a0ce2ba054f3593362b394f016f65a3070dd6b930eefb40ae8b33
C51 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r6_243_console.txt | 72676468399bef7f670aa02a67a8fd31b9f1c7e136db259d29025ab4dffc604f
C52 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\make_r6_01.txt | 09138f3de226cf6119f8bed85bb302a484ddd5975737eab224f6595db014abde
C53 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_r6_wsl_01.txt | 9cc46b9f469f9ccba71ab08bf5c568d33b630b4248d8c65fdcab2f12e1e4880e
C54 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\scan_rec_tokens_03.txt | e52eae5f508d6036bb64ca9edeb87785b8115db640c8ca078aeacd8cc49d0b66
N01 | nocode | 执行方的读数出处、申报与工作记录；不是对代码行为的断言
N02 | nocode | 停下的位置、未做的项与可回答的来源；不是对代码行为的断言
N03 | nocode | 由读数推出的读法与对 7b 的影响，标为推断或未查
```
