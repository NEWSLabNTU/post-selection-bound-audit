# CL996 交付：7b 第 8 项实测大小（241、243 各一次读，241 补读一次账本头）；账本动作行数在头文件里没有，未得；GitHub 时刻未得（本机没有 gh）[C13][C21][C60]

Tier 0 - 只读；写错的代价是第 8 项预算用错数；恢复途径：按本文所列 SSH 记录重核，或再读一次。没有改任何服务器状态。
Action: none
写于 2026-12-06 22:00，执行会话「留出H5前提」。派发 CL996 [C01]，交给「留出线7b」。[N01]

## 实测表

服务器时刻取各自 `date` 的输出；243 的时钟比本机慢约 3 分钟（243 读数 21:52:33 [C34]，同一次连接在本机记的开始时刻是 21:55:45 [C51]）。字节数都是 `du -sb` 的表观大小，含目录项本身。[N01]

| 草稿表 # | 主机 | 路径 | 量 | 数值 | 命令 | SSH 记录 | 读数时刻 [N01] |
|---|---|---|---|---|---|---|---|
| #1 | 243 | dev 场景目录 `task_D_dev_anchors_2026-10-23_v1` | 总字节；文件数 | 11,124,966,117；2,919 [C30] | `du -sb`；`find -type f \| wc -l` | #6156 | 21:52:33（243 时钟）[C34] [N01] |
| #1 | 243 | 同上 | 所含录制数 | 未得：目录结构给不出。第一层 2 个目录、3 个文件，第二层 4 个目录、2,915 个文件 [C31][C32] | `find -mindepth/-maxdepth -type d/f \| wc -l` | #6156 | 同上 [N01] |
| #1 | 243 | 演练转换输出 `cl968_rehearsal/out_h0_a` | 总字节；文件数 | 224,799,773（与已有记录相同 [C68]）；59 [C33] | 同第一行 | #6156 | 同上 [N01] |
| #2 | 241 | dev H5 `dev_cl133/h5_b1` | 总字节；文件数 | 23,079,347,573；6 [C10] | 同第一行 | #6155 | 21:55:44 [C16] [N01] |
| #3 | 241 | 缓存 `formal_s20261007/cache_v2` | 总字节 | 2,357,324,640（文件 5,832）[C11] | 同第一行 | #6155 | 同上 [N01] |
| #3 | 241 | 特征 `policy_pipeline_v1_0/features` | 总字节 | 1,503,751,696（文件 11）[C12] | 同第一行 | #6155 | 同上 [N01] |
| #4 | 241 | 账本 `formal_s20261006/ledger` | 总字节 | 12,452,154,388（文件 2,917）[C13] | 同第一行 | #6155 | 同上 [N01] |
| #4 | 241 | 账本 `formal_s20261007/ledger` | 总字节 | 12,452,154,388（文件 2,917）[C14] | 同第一行 | #6155 | 同上 [N01] |
| #4 | 241 | 账本 `formal_s20261008/ledger` | 总字节 | 12,452,154,388（文件 2,917）[C15] | 同第一行 | #6155 | 同上 [N01] |
| #4 | 241 | 三个账本 | 动作行数 | 未得：三个 `HEADER.json`（各 814 字节）里没有记行数的字段，见第 2 节 [C20][C21][C40][C41] | 读头文件的键结构 | #6155、#6157 | 21:55:44、21:56:49 [C45] [N01] |
| 预算 | 241 | `/home` | 大小、已用、可用 | 7,937,302,376,448；5,425,073,938,432；2,432,196,042,752 [C17] | `df -B1` | #6155 | 21:55:44 [N01] |
| 预算 | 241 | `/mnt/evo` | 同上 | 1,967,846,068,224；1,893,316,837,376；54,508,478,464 [C18] | 同上 | #6155 | 同上 [N01] |
| 预算 | 241 | `/mnt/disk1` | 同上 | 241 上没有这个路径 [C19] | 同上 | #6155 | 同上 [N01] |
| 预算 | 243 | `/home` | 同上 | 3,936,819,662,848；3,434,780,295,168；462,014,734,336 [C35] | 同上 | #6156 | 21:52:33（243 时钟）[N01] |
| 预算 | 243 | `/mnt/evo` | 同上 | 243 上没有这个路径 [C36] | 同上 | #6156 | 同上 [N01] |
| 预算 | 243 | `/mnt/disk1` | 同上 | 15,873,632,428,032；12,207,961,751,552；3,505,644,904,448 [C37] | 同上 | #6156 | 同上 [N01] |
| 第 2 节 | 本机 | GitHub 收到 e552bae0、f21c9935、ef4f62c8 的时刻 | 时刻 | 未得：本机没有装 `gh` [C60][C61][C62] | 见第 3 节 | 无 | 21:55:51 [N01] |

SSH 记录（本机）：`T5\cl131_post_seed2_tools\phase_b\ssh_log\6155_10.4.42.241\`、`6156_10.4.42.243\`、`6157_10.4.42.241\`，三次都是 rc 0 [C56][C57][C58]。每份 `meta.json` 记的请求摘要等于所发脚本的摘要 [C50][C59][C52][C53][C54][C55]。控制台原样存在 `exec\records\q241_console.txt`、`q243_console.txt`、`q241b_console.txt`。[N01]

## 0 第 0 步

- 回执 `CLAIMS_DISPATCH_CL996_ITEM08_SIZES_2.txt` 第 2 行记的摘要等于我收到的派发摘要，最后一行 `RESULT: PASS` [C02][C03][C01]。同目录不带 `_2` 的回执是第一次检查的拒绝记录，`_2` 是它之后的通过记录。[N01]
- **收件方不是本会话。** 派发写的收件方是执行 CL995 推送的会话 [C04]。本会话是 CL968 的执行会话「留出H5前提」，没有做过 CL995，也没有它的记录。负责人把派发直接贴进了本会话，所以我照做了。本件只读元数据，不依赖 CL995 的任何状态；CL995 的报告不在本件读范围内，我没有打开。[N02]
- 派发的依据与原件一致：负责人 21:41 原话 [C05]；草稿把这几项大小留到 7b 实测 [C06]。没有发现与依据矛盾的文件或输出。[N01]
- 本件派发没有列验收性质，我没有另写验收计划。发送前在本机 WSL 合成目录上冒烟过两个脚本 [C64][C65]。[N02]

## 1 读法与申报

- **每台主机连了几次。** 243 一次。241 两次：第一次读完了表里的所有量，但我的字段过滤没在头文件里找到行数字段 [C21]；第二次只读三个 `HEADER.json` 的键结构（派发允许补读一次缺的量 [C70]）。原因在我的过滤器（只看顶层与下一层、只看几种键名），不是服务器的问题。[N01]
- **两份 SSH 记录变成三份**，多出的是 #6157。[N01]
- **场景的录制数。** 目录第二层有 2,915 个文件 [C32]，与草稿里 dev 的 2,915 这个数相同，但文件名里才有录制，派发不让列名，所以录制数写未得。账本目录各 2,917 个文件 [C13]，其中一个是 `HEADER.json`，另外的我没有分辨。[N02]
- **三个账本字节数与文件数都相同**（各 12,452,154,388 字节、2,917 个文件）[C13][C14][C15]。我只报数，没有比内容。[N01]
- **du 用时都记为 0 秒。** 多半是元数据在页缓存里；这不影响字节数。[N02]
- **241 当时的负载。** 两块卡被别的进程用到 99% 与 97% [C22][C23]，负载 45 到 55。243 的卡 70% [C38]。本件不用 GPU，也没有碰别人的进程。[N01]
- **脚本改动。** `q241.sh` 与 `q243.sh` 写好后、冒烟与发送之前，用 `sed -i` 改过一处（让 du 的退出码取自 du 本身）。发送的字节就是表里摘要所指的那份 [C53][C54]。[N01]
- **写入。** 服务器上没有写任何文件。本机只写了 `exec\` 下的脚本与记录，以及包装器自己的 `ssh_log\` 记录。两次冒烟的合成目录在 WSL 的 `/tmp` 下，留着，没有删 [C64][C65]。没有删除任何文件。[N01]

## 2 账本头文件里的行数

- 三个 `HEADER.json` 结构相同：顶层 7 个键，能看到的是 `batch_size`（128）[C41]、`cache_header_sha256`、`model`（13 个子键，都是模型与环境的标识，如 checkpoint 摘要、epoch 100、global_step 551500）、`store`、`tools_sha256`、`version` [C40]。没有一个键记动作行数。[N01]
- 每个文件有一行被受保护词过滤器挡下 [C42][C43][C44]。顶层 7 个键里看到 6 个，挡下的那一行是第 7 个键，它的名字与类型我不知道。它是不是行数，也不知道。[N02]
- 派发要求取头文件里记的行数，不数数据文件 [C72]；允许的补读已经用了，负责人又要 SSH 次数尽量少 [C05]。所以我停在这里，行数写未得，没有去数数据文件。[N02]
- 线索，没有核对：我的工作记忆里记着 CL165 的报告写 seed 3 账本有 1,688,922 个动作。那份报告不在本件读范围内，我没有打开；这个数不能当实测用。[N02]

## 3 GitHub 收到时刻

- 派发要求只在 `gh` 已装好并已登录时执行 [C71]。本机 PATH 里没有 `gh`，两个常见安装位置也都没有 [C60][C61]。按派发写未得，没有改用别的办法，没有读凭据存储。[N01]
- 检查脚本 `exec\scripts\gh_check.ps1` [C63]，它不运行 gh，也不读凭据。[N01]

## 4 前提文件节

底单由共用扫描脚本 `cl637_reviewer_tools_v4\scan_session.py` 生成，从读派发那次调用算起：`exec\records\scan_session_01.txt` [C66][C67]。[N01]

| 文件 | 标记 | 支撑 [N01] |
|---|---|---|
| 派发与回执 `_2`；负责人 21:41 消息 | 前提 | 第 0 节 [N01] |
| `CRED_7B_ITEM08_LEDGER_RETENTION_BUDGET_DRAFT.md` | 前提 | 要读哪些量 [N01] |
| `ssh_log.py` 与 SSH #6155、#6156、#6157 | 前提 | 实测表、第 2 节 [N01] |
| `exec\records\gh_check_01.txt` | 前提 | 第 3 节 [N01] |
| `exec\records\smoke_q_wsl_01.txt`、`smoke_q241b_wsl_01.txt` | 工具 | 发送前冒烟 [N01] |
| 我的工作记忆（CL165 账本行数、243 时钟偏慢、ssh 包装器用法） | 背景 | 第 2 节的线索；第 0、1 节 [N01] |

应有却不存在：账本动作行数的出处；GitHub 时刻。[N02]

## 5 文件

- 发送的脚本：`exec\scripts\q241.sh` [C53]、`q243.sh` [C54]、`q241b.sh` [C55]。[N01]
- 冒烟：`exec\scripts\smoke_q_wsl.sh`、`smoke_q241b_wsl.sh`。各脚本与冒烟记录的摘要另记在 `exec\records\sent_scripts_sha.txt`。[N01]
- `gh` 检查：`exec\scripts\gh_check.ps1` [C63]。[N01]

本报告交付后停下，等把关方的决定。[N01]

SUPERSEDED-OK ssh_log.py 同目录较新的 ssh_log_cl447_s15.py 是 CL447 专用变体，不是取代关系，按记录不用它
SUPERSEDED-OK q241.sh 同目录较新的 q241b.sh 是第二次连接只读头文件结构的另一个脚本，不是取代关系，两份都按原样发过（#6155、#6157）

```claims
C01 | sha | T5\cl996_heldout7b_item08_sizes\DISPATCH_CL996_ITEM08_SIZES.md | 7e28a8e2f3f1f75eb1f10546b70903566bda65da70723bb09a6aac61b23bda6c
C02 | line | T5\cl996_heldout7b_item08_sizes\CLAIMS_DISPATCH_CL996_ITEM08_SIZES_2.txt | 2 | contains "7e28a8e2f3f1f75eb1f10546b70903566bda65da70723bb09a6aac61b23bda6c"
C03 | line | T5\cl996_heldout7b_item08_sizes\CLAIMS_DISPATCH_CL996_ITEM08_SIZES_2.txt | 18 | contains "RESULT: PASS"
C04 | line | T5\cl996_heldout7b_item08_sizes\DISPATCH_CL996_ITEM08_SIZES.md | 5 | contains "收件方：执行了 CL995 推送"
C05 | line | T5\cl996_heldout7b_item08_sizes\OWNER_MESSAGE_2026-12-06_2141.txt | 2 | contains "241，243 已恢复，SSH 次数尽量少"
C06 | line | T5\cl972_heldout7b_blindfit_prelaunch\CRED_7B_ITEM08_LEDGER_RETENTION_BUDGET_DRAFT.md | 9 | contains "7b 时实测"
C07 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C10 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6155_10.4.42.241\stdout.txt | 19 | contains "dev_cl133/h5_b1; du -sb bytes 23079347573; files 6; du rc 0"
C11 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6155_10.4.42.241\stdout.txt | 20 | contains "cache_v2; du -sb bytes 2357324640; files 5832; du rc 0"
C12 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6155_10.4.42.241\stdout.txt | 21 | contains "features; du -sb bytes 1503751696; files 11; du rc 0"
C13 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6155_10.4.42.241\stdout.txt | 22 | contains "formal_s20261006/ledger; du -sb bytes 12452154388; files 2917; du rc 0"
C14 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6155_10.4.42.241\stdout.txt | 23 | contains "formal_s20261007/ledger; du -sb bytes 12452154388; files 2917; du rc 0"
C15 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6155_10.4.42.241\stdout.txt | 24 | contains "formal_s20261008/ledger; du -sb bytes 12452154388; files 2917; du rc 0"
C16 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6155_10.4.42.241\stdout.txt | 19 | contains "at 2026-12-06 21:55:44 +0800"
C17 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6155_10.4.42.241\stdout.txt | 45 | contains "7937302376448 5425073938432 2432196042752"
C18 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6155_10.4.42.241\stdout.txt | 48 | contains "1967846068224 1893316837376 54508478464"
C19 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6155_10.4.42.241\stdout.txt | 50 | contains "df: /mnt/disk1: No such file or directory"
C20 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6155_10.4.42.241\stdout.txt | 29 | contains "file HEADER.json; bytes 814"
C21 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6155_10.4.42.241\stdout.txt | 30 | contains "matching numeric fields 0"
C22 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6155_10.4.42.241\stdout.txt | 9 | contains "8744 MiB, 32607 MiB, 99 %"
C23 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6155_10.4.42.241\stdout.txt | 10 | contains "27153 MiB, 32607 MiB, 97 %"
C30 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6156_10.4.42.243\stdout.txt | 18 | contains "task_D_dev_anchors_2026-10-23_v1; du -sb bytes 11124966117; files 2919; du rc 0"
C31 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6156_10.4.42.243\stdout.txt | 19 | contains "SCENES_DEV depth 1: directories 2; files 3"
C32 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6156_10.4.42.243\stdout.txt | 20 | contains "SCENES_DEV depth 2: directories 4; files 2915"
C33 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6156_10.4.42.243\stdout.txt | 21 | contains "out_h0_a; du -sb bytes 224799773; files 59; du rc 0"
C34 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6156_10.4.42.243\stdout.txt | 7 | contains "2026-12-06 21:52:33 +0800"
C35 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6156_10.4.42.243\stdout.txt | 26 | contains "3936819662848 3434780295168 462014734336"
C36 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6156_10.4.42.243\stdout.txt | 28 | contains "df: /mnt/evo: No such file or directory"
C37 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6156_10.4.42.243\stdout.txt | 31 | contains "15873632428032 12207961751552 3505644904448"
C38 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6156_10.4.42.243\stdout.txt | 9 | contains "21659 MiB, 32607 MiB, 70 %"
C40 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6157_10.4.42.241\stdout.txt | 19 | contains "<top>: dict, 7 keys"
C41 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6157_10.4.42.241\stdout.txt | 20 | contains "batch_size: int = 128"
C42 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6157_10.4.42.241\stdout.txt | 40 | contains "dropped 1 protected-word lines"
C43 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6157_10.4.42.241\stdout.txt | 63 | contains "dropped 1 protected-word lines"
C44 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6157_10.4.42.241\stdout.txt | 86 | contains "dropped 1 protected-word lines"
C45 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6157_10.4.42.241\stdout.txt | 7 | contains "2026-12-06 21:56:49 +0800"
C50 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6155_10.4.42.241\meta.json | 5 | contains "ad135bc9f8743b2f909f6ffe127ddd18704aa186e0fafa338419a20707854558"
C51 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6156_10.4.42.243\meta.json | 4 | contains "2026-12-06T21:55:45+08:00"
C52 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6157_10.4.42.241\meta.json | 5 | contains "6a6ed27cd63cb0587795d0291cbf3e6e14f6f161000f2d8a4e63e65361417b05"
C53 | sha | T5\cl996_heldout7b_item08_sizes\exec\scripts\q241.sh | ad135bc9f8743b2f909f6ffe127ddd18704aa186e0fafa338419a20707854558
C54 | sha | T5\cl996_heldout7b_item08_sizes\exec\scripts\q243.sh | 7234925026b5cf622a9f24c44f71b91d053b9ecacf3fe64878589a0db7dde96a
C55 | sha | T5\cl996_heldout7b_item08_sizes\exec\scripts\q241b.sh | 6a6ed27cd63cb0587795d0291cbf3e6e14f6f161000f2d8a4e63e65361417b05
C56 | line | T5\cl996_heldout7b_item08_sizes\exec\records\q241_console.txt | 54 | contains "[ssh_log] #6155 host=10.4.42.241 rc=0"
C57 | line | T5\cl996_heldout7b_item08_sizes\exec\records\q243_console.txt | 35 | contains "[ssh_log] #6156 host=10.4.42.243 rc=0"
C58 | line | T5\cl996_heldout7b_item08_sizes\exec\records\q241b_console.txt | 89 | contains "[ssh_log] #6157 host=10.4.42.241 rc=0"
C59 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6156_10.4.42.243\meta.json | 5 | contains "7234925026b5cf622a9f24c44f71b91d053b9ecacf3fe64878589a0db7dde96a"
C60 | line | T5\cl996_heldout7b_item08_sizes\exec\records\gh_check_01.txt | 2 | contains "gh in PATH: not found"
C61 | line | T5\cl996_heldout7b_item08_sizes\exec\records\gh_check_01.txt | 3 | contains "gh.exe: False"
C62 | line | T5\cl996_heldout7b_item08_sizes\exec\records\gh_check_01.txt | 1 | contains "clock: 2026-12-06 21:55:51"
C63 | sha | T5\cl996_heldout7b_item08_sizes\exec\scripts\gh_check.ps1 | b1c0cc8be5c6b5ccf89912441e6cbed580968cd72515ee0f640cfa3cabc96b85
C64 | line | T5\cl996_heldout7b_item08_sizes\exec\records\smoke_q_wsl_01.txt | 93 | contains "smoke dir kept at /tmp/cl996_smoke_"
C65 | line | T5\cl996_heldout7b_item08_sizes\exec\records\smoke_q241b_wsl_01.txt | 67 | contains "q241b rc 0"
C66 | sha | T5\cl996_heldout7b_item08_sizes\exec\records\scan_session_01.txt | 03afec692ac799c861c5dd185087498224990e83918cb8601e9060250fcc534c
C67 | line | T5\cl996_heldout7b_item08_sizes\exec\records\scan_session_01.txt | 6 | contains "tool calls from the marker: 27"
C68 | line | T5\cl996_heldout7b_item08_sizes\DISPATCH_CL996_ITEM08_SIZES.md | 34 | contains "已有记录 224,799,773 字节"
C70 | line | T5\cl996_heldout7b_item08_sizes\DISPATCH_CL996_ITEM08_SIZES.md | 50 | contains "可以再连一次补读缺的量"
C71 | line | T5\cl996_heldout7b_item08_sizes\DISPATCH_CL996_ITEM08_SIZES.md | 44 | contains "不另想办法"
C72 | line | T5\cl996_heldout7b_item08_sizes\DISPATCH_CL996_ITEM08_SIZES.md | 37 | contains "取账本头文件里记的行数，不数数据文件"
N01 | nocode | 执行方的读数出处、申报与工作记录；不是对代码行为的断言
N02 | nocode | 对派发的读法、没做的部分与结果的读法；不是对代码行为的断言
```
