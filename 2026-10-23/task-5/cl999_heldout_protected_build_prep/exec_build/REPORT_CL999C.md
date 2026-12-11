# CL999C 报告：留出受保护构建正式运行完成——243 抽取与转换全部段通过（4817 个场景，删除 0）；241 两遍 0.h5 相同（41f9583d，40,520,953,665 字节），回执 33/33、模式 production；清单编号在本轮记录中出现 0 次 [C01][C40][C60][C62][C63][C90]

Tier 2 - 判错的代价是缓存与前向用上不能用的产物，丢的是时间和一次重跑；恢复途径：压缩包与共用地图都没改，两台的产物都能在新根目录重建。本件不读真值，不删文件。[N01]
Action: none
写于 2026-12-08 00:13，执行会话「留出H5前提」。派发 CL999C [C01]，补充 01 [C02]，回执 [C03]。交给「留出线7b」。[N01]

## 0 结论（先读这里）

- **两台都跑完了，各段都有完成标记，没有停点文件。** [N01]
  - 243：从 list 到 after 都完成 [C40]。
  - 241：从 pull 到 receipt 都完成 [C60]。
- **243：抽取与转换。** [N01]
  - 清单 243 行 [C24]。
  - 分片匹配 2430 个，没有分片的录制 0 段 [C25][C26]。
  - Task B 选出 4817 个锚点 [C41]，转换 4817 行 [C42]，覆盖 4817/4817、缺 0 [C43]，场景文件 4817 个 [C44]。
  - 删除检查：删除 0 of 2430 [C45]，压缩包目录前后相同 [C46]。
- **241：H5 与核对。** [N01]
  - mcheck 三项都是 0 [C61]。
  - 两遍构建的 0.h5 相同 [C62]，provenance 也相同 [C64]。
  - 资格核对 4817/4817，位差 0，partial_excluded 0 [C65][C66]。
  - 回执 33/33 [C63]，模式是 production [C67]。
- **清单编号与私钥。** 本轮自己的 57 次调用 [C91]，以及本机记录与启动脚本，共 182 份文件 [C90]：确认侧清单的 243 个编号一共出现 0 次 [C38]。区分大小写数 `PRIVATE KEY`，也是 0 行 [C92]。[N01]
- **下一步归你：** 追加实际输入清单的摘要记录，然后派缓存与前向一步（派发第 3 节）。[N01]

## 1 第 0–2 步

- **第 0 步。** 派发回执 PASS，补充 01 回执 PASS 并记着收到的摘要 [C03][C04]。依据与文件相符，没有矛盾。第一次停下是因为路径缺了 `splits\` 一级（停止报告 01 [C05]）。补充 01 给出了确切路径 [C06]。[N01]
- **第 1 步**（13:17–13:20，#6247、#6248，见停止报告 01 [C05]）：全部相符。开跑前又读了一次：[N01]
  - 243 写入前正式根仍不存在，可用 3,490,289,127,424 字节 [C10][C11]；
  - 241 正式根仍不存在，可用 2,392,392,519,680 字节 [C12][C13]。
- **第 2 步**（本机）：[N01]
  - 摘要相等，表头相等 [C14][C15]；
  - 共 244 行，数据 243 行，空行 0 [C16]；
  - 判定 PASS [C17]。
  - 清单只经过核对脚本和加密脚本，内容没有打印。

## 2 第 3–4 步：243

- **密钥。** 正式根下只建了 `transfer/` [C18]。私钥权限 600 [C19]，公钥摘要 8184c38f [C20]，与本机存的那份相同 [C21]。[N01]
- **加密。** 本机加密时核了清单摘要 e0a2073f [C22]，密文 list.enc 76789b3c、listkey.enc 3e0bb75e [C23][C37]。载荷只含密文；启动脚本里清单编号出现 0 次 [C90]。243 上解密出 51,395 字节 [C27]。[N01]
- **作业**（#6253；作业文件 c4a77316 [C28]；参数 PB_REHEARSAL=0、PB_ROWS=243、PB_MARGIN=600000000000 [C29]）。[N01]
  - 下面的时刻都按 243 的时钟，它比本机慢约 3 分钟；时长不受影响。
  - 开始于 13:48:21 [C47]，结束于 16:47:33 [C48]，共 2 小时 59 分 12 秒。
  - 其中 readers 段从 15:25:37 到 16:44:32 [C49][C50]，转换本身 4660.5 秒 [C42]。
  - 抽取约 1.6 小时，Task B 用了 621.8 秒（[C41] 同一行）。

| 项 | 读数 | 依据 |
|---|---|---|
| overlap20 | entries 45，overlap 0；第 1 层 15，第 2 层 30；可打印的形如录制编号 15，与清单重合 0 | [C30][C31] |
| 分片 | 2430 个匹配；没有匹配的录制 0；匹配数与 db_shards 不符 0 | [C25][C26][C32] |
| 抽取 | 计划 2430 个成员，实际 2430 个 | [C51] |
| 地图 | 共用树复制前后相同；副本 7 个文件、1,426,578,580 字节相等；作业结束时共用树仍不变 | [C52][C53][C54] |
| Task B / Task D | 选出 4817；Task D 源行 4817 | [C41][C55] |
| readers | 键 4817、录制 243、分片 2430；拒绝的写入 0 | [C56][C57] |
| 覆盖 | 期望 4817、观测 4817，缺 0、多 0、重复 0，顺序相同 | [C43] |
| 场景 | 4817 个文件，等于转换行数 | [C44] |
| receipt243 | PASS；清单录制编号文件摘要 0d712029 | [C58][C59] |
| 删除检查 | 删除 0 of 2430；压缩包目录 11 个文件、1,210,154,842,352 字节，前后不变 | [C45][C46] |

[N01]

## 3 第 5–6 步：241

- **第 5 步，峰值** [C70]。[N01]
  - 243 的场景 19,106,534,924 字节，加两份 dataset pkl 30,077,545 字节 [C71][C72]。
  - 两份 H5 按演练的每场景字节数估算，每份 40,989,545,169 字节。
  - 合计 101,115,702,807 字节，低于 241 当时可用空间 2,364,633,407,488 [C73] 的十分之一 236,463,340,748。可以开跑。
- **第 6 步，作业**（#6284；作业文件 770767f1 [C74]；参数 PB_REHEARSAL=0、PB_LIMIT_BYTES=80000000000、PB_MARGIN=300000000000 [C75]）。[N01]
  - 开始于 16:59:01 [C76]，结束于 23:54:40 [C77]，共 6 小时 55 分 39 秒。
  - 两遍构建分别用了 1:48:03、1:53:46 [C78][C79]。
  - pull、plan、mcheck、bytes、elig 各段的时长，状态里没有单独打出来。

| 项 | 读数 | 依据 |
|---|---|---|
| pull | 4819 个文件摘要全部 OK | [C80] |
| mcheck | 4817 行、243 段录制；清单外录制 0，没有锚点的清单录制 0，场景摘要不符 0 | [C61] |
| 0.h5 | 两遍相同，40,520,953,665 字节，sha256 41f9583d（全值见声明 C62） | [C62][C81][C82] |
| provenance | 两遍相同，132ea04f… | [C64] |
| 资格 | 核对 4817 个场景、144,510 个评分位，位差 0；qualified 4817，replaceable 4081，partial_excluded 0，source_eligibility_failed 0 | [C65][C66][C83][C84][C85] |
| 构建回执 | 33/33 个字段，模式 production，判定 PASS；摘要 332ce77c（全值见声明 C86） | [C63][C67][C86][C87] |
| input_manifest_sha256 | f0e4b74d（全值见声明 C88） | [C88] |
| 回执里的清单 | 243 行，摘要 e0a2073f | [C89][C93] |

[N01]

## 4 第 7 步：起止空间与根目录字节数

| 主机 | 开始时可用 | 结束时可用 | 正式根字节 |
|---|---|---|---|
| 243 `/mnt/disk1` | 3,490,289,127,424（写入前）[C11] | 3,055,498,444,800（00:01，243 时钟）[C94] | 434,705,014,597 [C95] |
| 241 `/home` | 2,364,345,098,240（作业 pre 段）[C96] | 2,194,659,741,696（00:04）[C97] | 100,318,395,947 [C98] |

[N01]

- 两台上还有别人的作业在跑：241 两张卡开工时一张 100%，另一张 88%；243 一张卡 70%，负载 30。所以“开始减结束”的差值不全是本件占的。本件实际占用以正式根字节数为准。[N01]
- 清单编号计数见第 0 节 [C90][C91]。[N01]

## 5 要知道的现象

- **243 的时钟比本机慢约 3 分钟**（停止报告 01 已记）。第 2、4 节的 243 时刻都按它自己的时钟。[N01]
- **243 转换日志里有很多 `Route correction failed` 错误行。** 演练 #6206 里同样有 [C33]，当时转换照样全部完成。本次也是全部 4817 行完成、覆盖相等 [C42][C43]。[N01]
- **h5sha.out 那一行把正式 H5 的摘要与 CL968 演练 H5 的摘要并列** [C99]。两者本来就不该相等；这一行只是信息，不是判定。[N01]
- **本机轮询中断过。** [N01]
  - 20:35–21:06 有 4 次 SSH 超时 [C34]。
  - 21:37 本机进程资源不足（fork 失败），轮询退出 [C35]。
  - 两台的作业都是脱离会话跑的，不受影响。22:22 读状态时作业仍在跑 [C36]，之后重新起了轮询。
- **私钥计数的第一版没区分大小写**，把 “private key mode 600” 之类 6 处说明文字也算了进去。另存了区分大小写的计数，结果是 0 [C92]；第一版留着。[N01]
- **加密第一次调错了 bash**：调到 WSL 的 bash，找不到脚本，退出 127，什么都没写；改用 Git bash 后成功 [C22]。[N01]
- 我没有打开清单内容、场景、H5 或安全键文件；状态脚本先把正式根路径换成 `<ROOT>`，再过名字过滤器。[N01]

SUPERSEDED-OK list.enc listkey.enc 是同时生成的另一份密文（包着对称密钥），不是 list.enc 的新版本；两份都在本件绑定 [N01]
SUPERSEDED-OK count_private_key_cl999c_01.txt 第一版不区分大小写，留着；本件绑定的是区分大小写的 count_private_key_cl999c_02.txt [N01]

## 6 文件

都在 `T5\cl999_heldout_protected_build_prep\exec_build\`：[N01]
- **脚本：**
  - `scripts\p3_243_prod_keygen.sh` [C100]；
  - 启动脚本 `scripts\p4_243_prod_fresh.sh` [C101]、`scripts\p6_241_prod_fresh.sh` [C102]；
  - 状态：`scripts\s_243_prod_status.sh` [C103]、`scripts\s_241_prod_status.sh` [C104]；
  - 大小：`scripts\e_243_prod_sizes.sh` [C105]；
  - 轮询：`scripts\poll_243_prod.sh`、`scripts\poll_241_prod.sh`。
- **传送文件：** `transfer_prod\`，公钥 [C21] 与两份密文 [C23]。
- **记录：**
  - `records\c2_listcheck_pc_02.txt`、`encrypt_list_prod_01.txt`、`p5_peak_check.txt`；
  - 控制台：`p3_243_prod_keygen_console.txt`、`p4_243_prod_fresh_console.txt`、`p6_241_prod_fresh_console.txt`；
  - 轮询：`s243_poll\`、`s241_poll\`；
  - 大小：`e_243_prod_sizes_01.txt`、`e_243_prod_sizes_02.txt`；
  - 计数：`count_ids_cl999c_01.txt`、`count_private_key_cl999c_02.txt`、`cl999c_my_calls.txt`、`cl999c_count_files.txt`；
  - 生成记录：`make_p4_launch.txt`、`make_p6_launch.txt`。

```claims
C01 | sha | T5\cl999_heldout_protected_build_prep\DISPATCH_CL999C_PROTECTED_BUILD_RUN.md | 4a17f78f17b4aec75ebfdddab0e1699161f5035ae779a2a2b6985680bad2807f
C02 | sha | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_01_CL999C.md | b98b1da46f0903a3e21879afedbfddde841b2ea0a933e4ee0ba37fa6e85de875
C03 | output | T5\cl999_heldout_protected_build_prep\CLAIMS_SUPPLEMENT_01_CL999C.txt | regex ^RESULT: PASS$ | exactly 1
C04 | line | T5\cl999_heldout_protected_build_prep\CLAIMS_SUPPLEMENT_01_CL999C.txt | 2 | contains "b98b1da46f0903a3e21879afedbfddde841b2ea0a933e4ee0ba37fa6e85de875"
C05 | sha | T5\cl999_heldout_protected_build_prep\exec_build\REPORT_CL999C_STOP01.md | 55a58c3ea154f851e491973abae711791fb365ab764b355e3b165f9f8df4c335
C06 | line | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_01_CL999C.md | 11 | contains "split_registration_v2\splits\confirmation_recordings.csv"
C10 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6251_10.4.42.243\stdout.txt | 12 | contains "R exists before: no"
C11 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6251_10.4.42.243\stdout.txt | 11 | contains "available 3490289127424"
C12 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6250_10.4.42.241\stdout.txt | 9 | contains "R exists no"
C13 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6250_10.4.42.241\stdout.txt | 13 | contains "available 2392392519680"
C14 | line | T5\cl999_heldout_protected_build_prep\exec_build\records\c2_listcheck_pc_02.txt | 1 | contains "LISTCHECK digest equal: yes"
C15 | line | T5\cl999_heldout_protected_build_prep\exec_build\records\c2_listcheck_pc_02.txt | 2 | contains "LISTCHECK header equal to reference: yes"
C16 | line | T5\cl999_heldout_protected_build_prep\exec_build\records\c2_listcheck_pc_02.txt | 3 | contains "LISTCHECK lines 244; data rows 243 (expected 243); empty data lines 0"
C17 | line | T5\cl999_heldout_protected_build_prep\exec_build\records\c2_listcheck_pc_02.txt | 4 | contains "LISTCHECK VERDICT: PASS"
C18 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6251_10.4.42.243\stdout.txt | 15 | contains "root entries: transfer"
C19 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6251_10.4.42.243\stdout.txt | 16 | contains "private key mode 600"
C20 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6251_10.4.42.243\stdout.txt | 17 | contains "8184c38f326aa43834b6b7768f3e976eb7766ffc91270bdb4cefa3c4dce4319c"
C21 | sha | T5\cl999_heldout_protected_build_prep\exec_build\transfer_prod\pub_243_prod.pem | 8184c38f326aa43834b6b7768f3e976eb7766ffc91270bdb4cefa3c4dce4319c
C22 | line | T5\cl999_heldout_protected_build_prep\exec_build\records\encrypt_list_prod_01.txt | 1 | contains "51395 bytes e0a2073f17297a5d72a81e958339a193eb91c24f172d611149514c51c9572494"
C23 | sha | T5\cl999_heldout_protected_build_prep\exec_build\transfer_prod\list.enc | 76789b3c6790b80e5c606a3a299a3ca93b8361fa8e21db9b72d01f0c879bb658
C37 | sha | T5\cl999_heldout_protected_build_prep\exec_build\transfer_prod\listkey.enc | 3e0bb75e757a0f057a737eed54045d25882cb5e2ecaa5fcfdf98f74aed82886d
C24 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6253_10.4.42.243\stdout.txt | 77 | contains "data rows 243 (expected 243)"
C25 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6253_10.4.42.243\stdout.txt | 86 | contains "ALLOWLIST rows 243; packages read 10; shards matched 2430"
C26 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6253_10.4.42.243\stdout.txt | 97 | contains "ALLOWLIST recordings with 0 matches: 0 (required 0)"
C27 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6253_10.4.42.243\stdout.txt | 21 | contains "DECRYPT ok: 51395 bytes"
C28 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6253_10.4.42.243\stdout.txt | regex ^job file sha256 c4a77316a930dda0447cf4d1e02ce65fba0faa5058212df807eb194176c0b0d9$ | exactly 1
C29 | line | T5\cl999_heldout_protected_build_prep\exec_build\scripts\p4_243_prod_fresh.sh.in | 19 | contains "PB_REHEARSAL=0 PB_ROWS=243 PB_MARGIN=600000000000"
C30 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6253_10.4.42.243\stdout.txt | 81 | contains "OVERLAP20 entries 45; overlap 0; level 1 dirs 15; level 2 dirs 30"
C31 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6253_10.4.42.243\stdout.txt | 82 | contains "printable 15; distinct recording ids among printable 15; overlap of those with the list 0"
C32 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6253_10.4.42.243\stdout.txt | regex ^ALLOWLIST recordings whose match count differs from db_shards: 0 .required 0.$ | exactly 1
C33 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6206_10.4.42.243\stdout.txt | 183 | contains "Route correction failed"
C34 | output | T5\cl999_heldout_protected_build_prep\exec_build\records\s241_poll\summary.txt | regex rc=255$ | exactly 4
C35 | line | T5\cl999_heldout_protected_build_prep\exec_build\records\poll_241_first_run_output.txt | 2 | contains "fork: retry: Resource temporarily unavailable"
C36 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6343_10.4.42.241\stdout.txt | 7 | contains "bytes.done"
C40 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6281_10.4.42.243\stdout.txt | 7 | contains "after.done allow.done allow.rc copy.rc coverage.done coverage.rc delchk.done delchk.rc extract.done job_end.txt list.done list.rc maps.done overlap20.done overlap20.rc readers.done readers.rc receipt243.done receipt243.rc sums.done taskb.done taskb.rc taskd.done taskd.rc"
C41 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6281_10.4.42.243\stdout.txt | 18 | contains "selected_anchor_count"
C42 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6281_10.4.42.243\stdout.txt | 28 | contains "rows_converted"
C43 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6281_10.4.42.243\stdout.txt | 32 | contains "ordered_equal"
C44 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6281_10.4.42.243\stdout.txt | 34 | contains "scene files 4817; conversion rows 4817"
C45 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6281_10.4.42.243\stdout.txt | 51 | contains "deleted 0 of 2430"
C46 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6281_10.4.42.243\stdout.txt | 52 | contains "package dir at end: entries 11, bytes 1210154842352; entries changed 0"
C47 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6281_10.4.42.243\stdout.txt | 72 | contains "job_start.txt: 2026-12-07 13:48:21"
C48 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6281_10.4.42.243\stdout.txt | 64 | contains "2026-12-07 16:47:33"
C49 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6281_10.4.42.243\stdout.txt | 73 | contains "readers_start.txt: 2026-12-07 15:25:37"
C50 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6281_10.4.42.243\stdout.txt | 74 | contains "readers_end.txt: 2026-12-07 16:44:32"
C51 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6281_10.4.42.243\stdout.txt | 10 | contains "members planned 2430, member lines across recordings 2430"
C52 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6281_10.4.42.243\stdout.txt | 13 | contains "MAP-S0-S1 VERDICT: PASS"
C53 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6281_10.4.42.243\stdout.txt | 15 | contains "files compared 7 (1426578580 bytes equal in size and sha256); mismatched 0"
C54 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6281_10.4.42.243\stdout.txt | 56 | contains "MAP-S0-S2 VERDICT: PASS"
C55 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6281_10.4.42.243\stdout.txt | 22 | contains "source_rows"
C56 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6281_10.4.42.243\stdout.txt | 24 | contains "5446e1797a46957934186659670aeba45cef8e6c184bb8a1b9d6d3c8c8fc7346"
C57 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6281_10.4.42.243\stdout.txt | 30 | contains "refused writes: 0"
C58 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6281_10.4.42.243\stdout.txt | 45 | contains "RECEIPT243 VERDICT: PASS"
C59 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6281_10.4.42.243\stdout.txt | 39 | contains "list_recording_ids_sha256 0d71202928fdd51bd20bb1234ad4ab90185332dc227ab7160b388f1b4c5b8aba"
C60 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 7 | contains "builda.done builda.rc buildb.done buildb.rc bytes.done elig.done elig.rc job_end.txt mcheck.done plan.done pull.done receipt.done"
C61 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 85 | contains "MANIFEST rows 4817; recordings 243; list recordings 243; manifest recordings not in list 0 (required 0); list recordings without anchors 0"
C62 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 111 | contains "BYTES 0.h5: SAME; size 40520953665 / 40520953665; sha 41f9583d19493dbbbab084498001226ce43f0ee478759ecd2e585dc792653c3c"
C63 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 88 | contains "RECEIPT CHECK fields present 33 of 33; missing 0; schema and mode ok"
C64 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 115 | contains "BYTES provenance.jsonl: SAME"
C65 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | regex mask_bits_checked.: 144510, .mask_checked.: 4817, .partial_excluded.: 0, .qualified.: 4817, .replaceable.: 4081, .source_eligibility_failed.: 0 | exactly 1
C66 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | regex ^..bit_differences.: 0, .coverage.: .*missing.: 0 | exactly 1
C67 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 42 | contains "production"
C70 | line | T5\cl999_heldout_protected_build_prep\exec_build\records\p5_peak_check.txt | 6 | contains "verdict: peak within one tenth: proceed"
C71 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6282_10.4.42.243\stdout.txt | 3 | contains "scenarios bytes 19106534924"
C72 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6282_10.4.42.243\stdout.txt | 4 | contains "dataset pkl bytes 30077545"
C73 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6283_10.4.42.241\stdout.txt | 13 | contains "available 2364633407488"
C74 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 63 | contains "job file sha256 770767f127398c93ce6d3b7a460e146ee6aedf0977642e2aafaa645a708ae908"
C75 | line | T5\cl999_heldout_protected_build_prep\exec_build\scripts\p6_241_prod_fresh.sh.in | 15 | contains "PB_REHEARSAL=0 PB_SRC243=/mnt/disk1/thsxw/unitraj_av2_v1/cl999_heldout_build PB_LIMIT_BYTES=80000000000 PB_MARGIN=300000000000"
C76 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6284_10.4.42.241\stdout.txt | 49 | contains "== 2026-12-07 16:59:01"
C77 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 128 | contains "2026-12-07 23:54:40"
C78 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 130 | contains "1:48:03"
C79 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 132 | contains "1:53:46"
C80 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 9 | contains "sha256sum -c rc 0; OK lines 4819; files under scenes 4819; sums lines 4819"
C81 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 21 | contains "41f9583d19493dbbbab084498001226ce43f0ee478759ecd2e585dc792653c3c"
C82 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 20 | contains "41f9583d19493dbbbab084498001226ce43f0ee478759ecd2e585dc792653c3c"
C83 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 45 | contains "partial_excluded"
C84 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 51 | contains "4081"
C85 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 56 | contains "source_eligibility_failed"
C86 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 60 | contains "receipt sha256 332ce77cf38500845624132fe1251fbfdbc921e83f6e0c2a20249b54abcd0721"
C87 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 61 | contains "RECEIPT VERDICT: PASS"
C88 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 38 | contains "f0e4b74dc1b6413456e050477a3d4462c5fa4ee5739e1c14b5b1ebe1ef35d0c8"
C89 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 40 | contains "243"
C90 | output | T5\cl999_heldout_protected_build_prep\exec_build\records\count_ids_cl999c_01.txt | regex list recording id occurrences 0$ | exactly 182
C38 | line | T5\cl999_heldout_protected_build_prep\exec_build\records\count_ids_cl999c_01.txt | 183 | contains "ids in list 243; total occurrences 0"
C91 | output | T5\cl999_heldout_protected_build_prep\exec_build\records\cl999c_my_calls.txt | regex _10.4.42.24[13] [0-9a-f]{8}$ | exactly 57
C92 | line | T5\cl999_heldout_protected_build_prep\exec_build\records\count_private_key_cl999c_02.txt | 2 | contains "case-sensitive 'PRIVATE KEY' lines: 0"
C93 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | regex list_sha256.: .e0a2073f17297a5d72a81e958339a193eb91c24f172d611149514c51c9572494 | exactly 1
C94 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6367_10.4.42.243\stdout.txt | 6 | contains "available 3055498444800"
C95 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6367_10.4.42.243\stdout.txt | 5 | contains "root bytes 434705014597"
C96 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 75 | contains "2364345098240"
C97 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 140 | contains "2194659741696"
C98 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 141 | contains "root bytes 100318395947"
C99 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | regex ^h5 sha256 41f9583d.*CL968 rehearsal H5 1033df33 | exactly 1
C100 | sha | T5\cl999_heldout_protected_build_prep\exec_build\scripts\p3_243_prod_keygen.sh | 7a12a23527583b4085e03049c362f7c2bd7540016f4a3a518036f9db97fc0cdf
C101 | sha | T5\cl999_heldout_protected_build_prep\exec_build\scripts\p4_243_prod_fresh.sh | 2b6dc9cccc5ef3c53f9fd534b9898f99aa6295ce059ff9a175a0739a0ff0cbe2
C102 | sha | T5\cl999_heldout_protected_build_prep\exec_build\scripts\p6_241_prod_fresh.sh | 6e1848bba655b9785dbb4d70eab24094276a31b490895bdb6e2484e3502aad40
C103 | sha | T5\cl999_heldout_protected_build_prep\exec_build\scripts\s_243_prod_status.sh | d20e0f48325ffbf9ab7481076045d08d991db8392f965282fa190074817a2d42
C104 | sha | T5\cl999_heldout_protected_build_prep\exec_build\scripts\s_241_prod_status.sh | 69d19f8e4d3ac7a12128a7e8adf304471b11cae0558afa95b91d8811199b83e7
C105 | sha | T5\cl999_heldout_protected_build_prep\exec_build\scripts\e_243_prod_sizes.sh | aaa051a10a36526a27cbd6fc7d269bc2d5609d29f609d1819591258df62f234b
N01 | nocode | executor report of the CL999C production run: steps, readings, verdicts, events and file list
```
