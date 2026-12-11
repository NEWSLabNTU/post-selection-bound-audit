# CL999B 补充 04 报告：写入器上限已改为参数（正式取 80,000,000,000）；241 新子根 r4 从头走到回执，控制 16 项全过，0.h5 仍是 1033df33；Quota 的预留只是比较上限，不占盘 [C01][C40][C41][C60]

Tier 1 - 判错的代价是正式受保护构建带着错的上限或没核过的计划脚本开跑；恢复途径：本件只写了 241 `r4` 演练根与本机 exec_build，正式构建没有开始，照所列记录重核即可。[N01]
Action: none
写于 2026-12-07 13:01，执行会话「留出H5前提」。补充 04 [C01]，回执 [C02]。交给「留出线7b」。[N01]

## 0 结论（先读这里）

- **上限改成参数：做了。** [N01]
  - 新脚本 `prod\pb_make_plan_v2.py` [C10]，必填 `--limit-bytes <正整数>` [C11]，只改 limit_bytes 这一个键 [C12]。行差见 [C13]。
  - 241 作业 v4_r2 [C14] 从环境变量读上限 [C15]，传给 v2 [C16]。本次运行用的是 80000000000 [C42]。
- **241 `r4` 整链：走通了**（#6234，开发集 3 段录制，55 个锚点）。[N01]
  - 控制 16 项全过 [C40]：原有 8 项，加正对照 P3、P4、P5 [C43][C44][C45]，负对照 N17–N21 [C46]。
  - 两遍构建的 0.h5 相同，摘要 1033df33，与 CL968 演练的 H5 相等 [C41][C47]。
  - 回执 33/33 个字段 [C48]，mcheck 通过 [C49]。
- **Quota 的实现（只读，#6230、#6232）。** [N01]
  - 超上限时，在写入之前抛 RuntimeError [C60][C61][C62]；构建程序接住异常，回执写 FAIL，退出 1 [C63]。
  - 预留不占盘：它只是拿目录已分配的字节数和上限比 [C64][C65]，E 包里没有 fallocate [C66]。
  - 实测：两遍构建期间 /home 已用空间涨了 2,099,175,424 字节，r4 的 du 是 2,098,113,081 字节 [C50][C51][C52]，差约 1 MB。
- **跟补充 04 写法不一样的一处：** 两份计划不可能和 r3 逐字节相同，因为计划里写着根目录路径。改成三项比较，见第 4 节第 1 项。[N01]
- **没有走的：** 真清单、正式根、正式构建。243 没有改动。旧演练根和 r4 都留着。[N01]

## 1 第 0 步

补充 04 的摘要是 e7cd26c3 [C01]。回执 `CLAIMS_SUPPLEMENT_04_CL999B_2.txt` 的结果是 PASS [C02]，里面记着收到的摘要 [C03]。补充里的理由与文件相符，没有找到矛盾 [N01]：
- **第 1 项。** 我上一轮的 #6206 报的是第 1 层 15 个目录、第 2 层 30 个 [C04]，与补充里“15 个录制目录各 1 行加 30 个子目录”一致。
- **第 2 项。** 写入器把 plan 的 limit_bytes 同时用作逻辑上限、H5 上限和预留 [C05]；CL133 计划里的值是 40000000000 [C06]；v1 计划脚本改的键里没有 limit_bytes [C07]。

## 2 逐项结果

1. **期望值改为 15。** 验收计划增补里 D1′ 一行的期望值写的是 15，注明依据补充 04 第 1 节第 1 项 [C20][C21]。依据仍是 #6206 的输出：会被打印的形如录制编号的条目 15 个 [C22]。243 没有改动。[N01]
2. **上限参数。** [N01]
   - v2 只在 v1 上改了三处：参数检查、读出整数、写进 limit_bytes 这一个键 [C11][C12]。行差见 [C13]。v1 保留，本轮仍然发送，供 P3 对比用 [C23]。
   - 241 作业 v4_r2：变量 PB_LIMIT_BYTES 没设时，bash 不进入任何段就停 [C15]。params.txt 里记下了上限 [C42]。
   - Quota 的读法见第 3 节。
3. **243 作业 v4 第 85 行的注释** 留到下次 243 版本变动时改，本轮没有动 243。[C24][N01]

## 3 Quota 的实现（241 E 包，只读）

摘要与计划值一致：E 包 7 个文件 [C67]，构建前 c0 段又核了一遍，全部 OK [C68]。[N01]

- **超上限时做什么。** [N01]
  - `Quota.check` 在每次写之前调用（`write_new`，以及 H5 的 `BoundedFile.write`、`truncate`）[C69][C70]。它先把目录里每个文件的大小加起来，再加上这次要写到的大小：
    - 超出逻辑上限或辅助上限（512 MiB），抛 `logical/auxiliary ceiling reached` [C60]；
    - H5 超出 H5 上限，抛 `H5 logical ceiling reached` [C61]；
    - 已分配的字节数加上这次增量超出 reservation_bytes，抛 `reserved allocation ceiling reached` [C62]。
  - 都在写入之前抛出，所以超限的那一次写不会落盘。
  - cl133 的构建程序（本机副本与 241 上的摘要一致 [C71][C72]）用 `except BaseException` 接住异常，回执写 FAIL 并带上错误信息，退出 1 [C63]。作业的构建段因此非 0 退出，后面各段不会开始。
- **预留是不是真占盘：不占。** [N01]
  - 所谓“已分配”，是把目录里每一项的 `st_blocks × 512` 加起来 [C64]，再拿去和上限比 [C65]。
  - E 包里没有 fallocate 一类的调用 [C66]。
  - cl133 的构建路径不走账本，也不调 reserve [C73]。
  - 所以 80 GB 只是一个上限值，不会预先占盘。
- **实测（我加的 X6）。** [N01]
  - pre 段 /home 已用 5,449,888,030,720 字节 [C50]，post 段 5,451,987,206,144 字节 [C51]，相差 2,099,175,424 字节。
  - r4 的 du 是 2,098,113,081 字节 [C52]。
  - 两者差 1,062,343 字节，是同一分钟里盘上的其他写入和元数据，量级远小于 80 GB。

## 4 验收计划逐行

计划增补 `ACCEPTANCE_PLAN_CL999B_SUPP04.md` [C20]，摘要在本机 09:13:17 记下 [C25]。[N01]
- 第一次真正执行的服务器调用是 #6230，开始于 12:50:31 [C26]。
- 更早的 #6224 开始于 09:08:07 [C27]，比计划摘要早，但 SSH 没连上，标准输出 0 字节 [C28]，什么都没跑。

| 行 | 结果 | 依据 |
|---|---|---|
| D1′ 期望 15 | 通过（不重跑） | [C21][C22] |
| E1 计划参数 | 通过：P3、P4、P5 PASS；N17–N21 都非 0 退出、不写输出；本机冒烟里那两种必须失败的情形确实失败了 | [C43][C44][C45][C46][C29][C30] |
| E2 80e9 整链 | 通过：0.h5 两遍相同且等于 1033df33；回执 33/33；控制 16/16 | [C41][C47][C48][C40] |
| E3 Quota | 读到类体；行为见第 3 节；写入器回执里没有 limit 字段，INFO 行为空（见下面第 2 项） | [C60][C62][C74] |
| E4 编号与私钥 | 通过：本轮 5 次调用的 request 与 stdout 里，清单编号出现 0 次，PRIVATE KEY 0 次；计数器对明文清单报 3 | [C31][C32][C33] |
| X6 预留占盘 | 不占：已用空间的变化与 r4 的 du 相差约 1 MB | [C50][C51][C52] |

[N01]

跟计划或补充写法不一样的地方：[N01]

1. **plan 与 r3 逐字节相同：做不到，改成三项比较。** [N01]
   - 原因：计划里写着根目录路径，r3 的根是 `…/r3`，本轮是 `…/r4`；r3 又不在写入范围里，不能在 r3 下面生成。
   - 实际比的三项：
     - P3：在同一组参数、同一输出路径下，v2 带 40000000000 生成的 manifest、plan_a、plan_b，与 v1 生成的逐字节相同 [C43]；
     - manifest 不含路径，直接与 r3 的比，相同 [C43]；
     - 另起一行 INFO，列出本轮 80e9 的 plan_a 与 r3 不同的键：dataset_mapping、limit_bytes、output_root、scenario_root、scene_manifest、work_dir [C75]。除 limit_bytes 外，其余五个键都含根路径 [C76]。
   - 所以“除了根路径与上限之外和 r3 相同”是成立的，但不是字面上的逐字节相同。
2. **写入器的回执里没有 limit 字段。** INFO 行为空 [C74]，r3 的回执里同样没有（#6230 第 4 节只打印出文件大小）[C77]。本机冒烟里那份回执是我造的替身，带了这两个字段 [C29]，与真实情况不符。构建用的上限以计划为准：回执里的 plan_a 摘要 [C78] 等于 plan 段写出的那份 [C79]，而那份的 limit_bytes 是 80000000000 [C45]。[N01]
3. **计划 D1′ 一行“必须通过”一栏写着“#6206 第 2 行”，** 指的是 overlap20 输出的第 2 行，它在 #6206 stdout 的第 83 行 [C22]。计划摘要已经记下，原文不改。[N01]

## 5 版本（各存新名，旧版保留）

- `prod\pb_make_plan_v2.py` [C10]，由 `scripts\make_plan_v2.py` [C80] 从 v1 [C23] 生成；行差见 [C13]。[N01]
- 241 作业 v4_r2 [C14]，由 `scripts\make_job241_v4_r2.py` [C81] 从 v3 [C82] 生成；对 v3 的行差见 [C83]。[N01]
  - 中间版 v4 [C84] 没有发送过，它的 INFO 匹配式漏抓 `h5_limit_bytes`：本机冒烟第一份只打出 reservation_bytes [C85]。
  - 我把匹配式改成 `[a-z0-9_]*` 存为 v4_r2，冒烟重跑后两项都能打出 [C29]。v4 与它的行差 [C86] 都保留。这是我自己工具的缺陷，按惯例修正后重跑。
- 新比对小工具 `prod\pb_plan_compare.py` [C17]。[N01]
- 启动模板没改 [C87]。本轮启动脚本 [C88] 用同一模板生成，模板只替换了三行，多出来的一行写的是 r4 根、243 `v4`、r3 参照和上限 [C89]。与 r13 相比，载荷只换了作业，多了 v2 和比对小工具 [C90]。[N01]
- 新的只读探针：B1 [C91]、B2 [C92]。[N01]

SUPERSEDED-OK pb_make_plan.py v1 仍是 P3 的比对底本，本轮照样发送；现行的构建计划由 pb_make_plan_v2.py 生成 [N01]
SUPERSEDED-OK pb241_job_v3.sh 旧版，作为行差底本、#6207 与 #6208 的证据保留；现行是 pb241_job_v4_r2.sh [N01]
SUPERSEDED-OK pb241_job_v4.sh 中间版，从没发送过；INFO 匹配式的缺陷由 v4_r2 修正，留作行差证据 [N01]
SUPERSEDED-OK make_job241_v4.py 生成 v4 的脚本，留作证据；现行生成脚本是 make_job241_v4_r2.py [N01]
SUPERSEDED-OK JOB_DIFF_CL999B_SUPP04_241.diff v3→v4 的行差；JOB_DIFF_CL999B_SUPP04_241_r2.diff 是 v3→v4_r2 的行差，两份都交 [N01]
SUPERSEDED-OK smoke_supp04_wsl.sh 第一份冒烟，留着作为 v4 缺陷的证据；重跑是 smoke_supp04_r2_wsl.sh [N01]
SUPERSEDED-OK WALK_CL999B_SUPP03.md 补充 03 的走查增补；补充 04 的增补只补改动的步，两份并存 [N01]

## 6 要知道的现象

- **241 两张卡都有别人在用**：#6234 开始时一张 100%，另一张 99% [C53][C54]。本件只用 CPU。两遍构建分别用了 22.01 秒、18.72 秒 [C55][C56]。[N01]
- **241 上午连不上。** #6224（09:08）[C27] 和 #6226（10:08）[C34] 两次 SSH 都超时 [C35]，路由走 NEWSLAB442。没有重连 VPN；你说恢复后，12:50 开始的 #6230 通了 [C26]。[N01]
- **ssh_log #6225、#6227–#6229、#6231、#6233、#6235** 是别的会话的调用，请求摘要不在我的发送记录里，我没有打开。[N01]
- **r4 大小** 2,098,113,081 字节 [C52]，与 r3 的 2,097,997,101 字节基本相同。都留着。[N01]
- **过滤器**：本轮三次连通的调用里，自检都通过，遮挡 0 行、挡下 0 行。[C36][N01]

## 7 文件

都在 `T5\cl999_heldout_protected_build_prep\exec_build\`：[N01]

- 走查表增补 `WALK_CL999B_SUPP04.md` [C18]，回执 [C19]。
- 验收计划增补 [C20]；行差 [C13][C83][C86]。
- 记录：
  - 控制台：`records\b1_241_quota_console_03.txt`、`b2_241_quota_console_01.txt`、`r15_241_r4_fresh_console.txt`；
  - 超时：`b1_241_quota_console_timeout_6224.txt`、`b1_241_quota_console_02.txt`、`connectivity_check_supp04_01.txt`、`connectivity_check_supp04_02.txt`；
  - 计数：`count_ids_supp04_01.txt`、`count_private_key_supp04_01.txt`；
  - 冒烟：`smoke_supp04_wsl_01.txt`、`smoke_supp04_r2_wsl_01.txt`；
  - 生成记录：`make_supp04_01.txt`、`make_supp04_02.txt`、`make_r15_launch.txt`。

## 8 前提

| 文件 | 支撑哪条 |
|---|---|
| 补充 04 与回执 [C01][C02] | 第 1 节 |
| `cl133_dev_to_241_and_783\deploy\code\run_cl133_b1.py` [C05][C63][C71] | 第 1 节、第 3 节 |
| `cl133_dev_to_241_and_783\deploy\plan_cl133_b1.json` [C06] | 第 1 节 |
| ssh_log #6206 stdout [C04][C22] | D1′ |
| ssh_log #6230 stdout 与 meta [C26][C60] | Quota |
| ssh_log #6232 stdout [C64] | 预留不占盘 |
| ssh_log #6234 stdout 与 meta [C37][C40] | r4 整链、X6 |

没有打开的：封存切分清单、12-05 那份输出、名字含受保护字样的文件、别的会话的 ssh_log、r3 下面的任何文件（只在 #6230 里读了 r3 回执的大小，并在其中查找 limit 字段）。[N01]

```claims
C01 | sha | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_04_CL999B.md | e7cd26c302584549e52ae9353fa91260e568f52aa637d00a1eb866ac294c845a
C02 | output | T5\cl999_heldout_protected_build_prep\CLAIMS_SUPPLEMENT_04_CL999B_2.txt | regex ^RESULT: PASS$ | exactly 1
C03 | line | T5\cl999_heldout_protected_build_prep\CLAIMS_SUPPLEMENT_04_CL999B_2.txt | 2 | contains "e7cd26c302584549e52ae9353fa91260e568f52aa637d00a1eb866ac294c845a"
C04 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6206_10.4.42.243\stdout.txt | 82 | contains "level 1 dirs 15; level 2 dirs 30"
C05 | line | T5\cl133_dev_to_241_and_783\deploy\code\run_cl133_b1.py | 124 | contains "limits = {'logical_limit_bytes': plan['limit_bytes']"
C06 | line | T5\cl133_dev_to_241_and_783\deploy\plan_cl133_b1.json | 26 | contains "40000000000"
C07 | output | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb_make_plan.py | regex limit_bytes | exactly 0
C10 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb_make_plan_v2.py | c998d7c4900bb32054a6ab736c41a3b5d7d8a634908c97590ff9df60a72880ca
C11 | line | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb_make_plan_v2.py | 21 | contains "args[6] != '--limit-bytes' or not re.fullmatch(r'[1-9][0-9]*', args[7])"
C12 | line | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb_make_plan_v2.py | 81 | contains "'limit_bytes': limit"
C13 | sha | T5\cl999_heldout_protected_build_prep\exec_build\PLAN_DIFF_CL999B_SUPP04.diff | cee0822b23649fe7ab33b44f6e6fa9fd375b3a505937058179f51169f0a2e44c
C14 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb241_job_v4_r2.sh | 770767f127398c93ce6d3b7a460e146ee6aedf0977642e2aafaa645a708ae908
C15 | line | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb241_job_v4_r2.sh | 38 | contains "LIMIT=${PB_LIMIT_BYTES:?}"
C16 | line | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb241_job_v4_r2.sh | 86 | contains "--limit-bytes "
C17 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb_plan_compare.py | ccf89ffd772c04f757363adc3b2d10d4627c8a20e9d90b01550987df905ae1da
C18 | sha | T5\cl999_heldout_protected_build_prep\exec_build\WALK_CL999B_SUPP04.md | 1e7adceb95248191ccc4468465b97931ef0e87ad44346d7450a95854e0c80ef4
C19 | output | T5\cl999_heldout_protected_build_prep\exec_build\CLAIMS_WALK_CL999B_SUPP04.txt | regex ^RESULT: PASS$ | exactly 1
C20 | sha | T5\cl999_heldout_protected_build_prep\exec_build\ACCEPTANCE_PLAN_CL999B_SUPP04.md | b0ac5b9b5aca87218980275552e47776c5e75fdb50d3e099e81975162092f703
C21 | line | T5\cl999_heldout_protected_build_prep\exec_build\ACCEPTANCE_PLAN_CL999B_SUPP04.md | 7 | contains "形如录制编号条目数 = 15（补充 04 第 1 节第 1 项）"
C22 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6206_10.4.42.243\stdout.txt | 83 | contains "printable 15; distinct recording ids among printable 15; overlap of those with the list 0"
C23 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb_make_plan.py | 330a5e3bf3e25555393f1242f89f66ce89e8380942f98e21521a74a58f5f3ca3
C24 | line | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_04_CL999B.md | 29 | contains "随下次版本变动一起改正"
C25 | line | T5\cl999_heldout_protected_build_prep\exec_build\records\acceptance_plan_supp04_sha.txt | 1 | contains "2026-12-07 09:13:17 +0800"
C26 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6230_10.4.42.241\meta.json | 4 | contains "2026-12-07T12:50:31+08:00"
C27 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6224_10.4.42.241\meta.json | 4 | contains "2026-12-07T09:08:07+08:00"
C28 | line | T5\cl999_heldout_protected_build_prep\exec_build\records\count_ids_supp04_01.txt | 2 | contains "6224_10.4.42.241/stdout.txt: 0 bytes"
C29 | output | T5\cl999_heldout_protected_build_prep\exec_build\records\smoke_supp04_r2_wsl_01.txt | regex ^INFO writer receipt limit fields: .h5_limit_bytes.: 80000000000 .reservation_bytes.: 80000000000 *$ | exactly 1
C30 | line | T5\cl999_heldout_protected_build_prep\exec_build\records\smoke_supp04_r2_wsl_01.txt | 29 | contains "v1 vs 80e9 plan_a equal: no (as wanted)"
C31 | output | T5\cl999_heldout_protected_build_prep\exec_build\records\count_ids_supp04_01.txt | regex ^cl131.*list recording id occurrences 0$ | exactly 10
C32 | line | T5\cl999_heldout_protected_build_prep\exec_build\records\count_ids_supp04_01.txt | 14 | contains "list_dev3.csv: 792 bytes, list recording id occurrences 3"
C33 | output | T5\cl999_heldout_protected_build_prep\exec_build\records\count_private_key_supp04_01.txt | regex ^cl131.*:0$ | exactly 10
C34 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6226_10.4.42.241\meta.json | 4 | contains "2026-12-07T10:08:43+08:00"
C35 | line | T5\cl999_heldout_protected_build_prep\exec_build\records\b1_241_quota_console_02.txt | 1 | contains "port 22: Connection timed out"
C36 | output | T5\cl999_heldout_protected_build_prep\exec_build\records\r15_241_r4_fresh_console.txt | regex dropped 0 protected-word lines; masked recording ids on 0 lines | exactly 2
C37 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6234_10.4.42.241\meta.json | 5 | contains "25cefbec0c9ab9a0ab11f89c14b0cebddb090b09815f474738372d6b498786af"
C40 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6234_10.4.42.241\stdout.txt | 178 | contains "controls PASS 16 FAIL 0"
C41 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6234_10.4.42.241\stdout.txt | 148 | contains "BYTES 0.h5: SAME; size 468014321 / 468014321; sha 1033df33aa6356b183a4e56bb66104229ea5eff9b3ea85e0629ff36cdd453d19"
C42 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6234_10.4.42.241\stdout.txt | 99 | contains "PB_LIMIT_BYTES=80000000000"
C43 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6234_10.4.42.241\stdout.txt | 168 | contains "manifest, plan_a, plan_b byte-equal to v1, manifest equal to r3, PASS"
C44 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6234_10.4.42.241\stdout.txt | 169 | contains "manifest equal, both plans differ in limit_bytes only, PASS"
C45 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6234_10.4.42.241\stdout.txt | 170 | contains "plan_a and plan_b limit_bytes = 80000000000, PASS"
C46 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6234_10.4.42.241\stdout.txt | regex ^CONTROL N[12][0-9]_plan_limit_[a-z_]*: rc 2, output written no, wanted nonzero and no, PASS$ | exactly 5
C47 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6234_10.4.42.241\stdout.txt | 155 | contains "h5 sha256 1033df33aa6356b183a4e56bb66104229ea5eff9b3ea85e0629ff36cdd453d19; CL968 rehearsal H5 1033df33aa6356b183a4e56bb66104229ea5eff9b3ea85e0629ff36cdd453d19"
C48 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6234_10.4.42.241\stdout.txt | 125 | contains "RECEIPT CHECK fields present 33 of 33; missing 0; schema and mode ok"
C49 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6234_10.4.42.241\stdout.txt | 123 | contains "MANIFEST VERDICT: PASS"
C50 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6234_10.4.42.241\stdout.txt | 112 | contains "7937302376448 5449888030720"
C51 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6234_10.4.42.241\stdout.txt | 182 | contains "7937302376448 5451987206144"
C52 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6234_10.4.42.241\stdout.txt | 183 | contains "2098113081"
C53 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6234_10.4.42.241\stdout.txt | 9 | contains "0, NVIDIA GeForce RTX 5090, 11353 MiB, 32607 MiB, 100 %"
C54 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6234_10.4.42.241\stdout.txt | 10 | contains "1, NVIDIA GeForce RTX 5090, 5042 MiB, 32607 MiB, 99 %"
C55 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6234_10.4.42.241\stdout.txt | 187 | contains "0:22.01"
C56 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6234_10.4.42.241\stdout.txt | 189 | contains "0:18.72"
C60 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6230_10.4.42.241\stdout.txt | 101 | contains "raise RuntimeError('logical/auxiliary ceiling reached"
C61 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6230_10.4.42.241\stdout.txt | 103 | contains "raise RuntimeError('H5 logical ceiling reached"
C62 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6230_10.4.42.241\stdout.txt | 108 | contains "raise RuntimeError('reserved allocation ceiling reached')"
C63 | line | T5\cl133_dev_to_241_and_783\deploy\code\run_cl133_b1.py | 154 | contains "receipt.update(status='FAIL', error="
C64 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6232_10.4.42.241\stdout.txt | 18 | contains "total += int(blocks * 512 if blocks is not None else stat.st_size)"
C65 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6230_10.4.42.241\stdout.txt | 107 | contains "if current + rounded_growth > self.limits['reservation_bytes']:"
C66 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6230_10.4.42.241\stdout.txt | regex fallocate | exactly 0
C67 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6230_10.4.42.241\stdout.txt | 20 | contains "74afc0e0ab19a556c31a64ed2f104ad7385ad2f24884650aa6542d7e48779e9c  run_dynamic_autobot_sample.py"
C68 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6234_10.4.42.241\stdout.txt | 139 | contains "E/run_dynamic_autobot_sample.py: OK"
C69 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6232_10.4.42.241\stdout.txt | 34 | contains "388:         self.quota.check(self.path, size)"
C70 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6232_10.4.42.241\stdout.txt | 39 | contains "393:         self.quota.check(self.path, size)"
C71 | sha | T5\cl133_dev_to_241_and_783\deploy\code\run_cl133_b1.py | 00180434764001f3ff3276c906fb19a6e44f01db6a77dc25bec3e82a4d7757d0
C72 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\s07_cl133_sums.txt | 4 | contains "00180434764001f3ff3276c906fb19a6e44f01db6a77dc25bec3e82a4d7757d0  code/run_cl133_b1.py"
C73 | line | T5\cl133_dev_to_241_and_783\deploy\code\run_cl133_b1.py | 14 | contains "no ledger / reservation"
C74 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6234_10.4.42.241\stdout.txt | 176 | contains "INFO writer receipt limit fields:"
C75 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6234_10.4.42.241\stdout.txt | 177 | contains "keys differing: dataset_mapping,limit_bytes,output_root,scenario_root,scene_manifest,work_dir"
C76 | line | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb_make_plan.py | 75 | contains "'dataset_mapping': {'path': T + '/scenes/dataset_mapping.pkl'"
C77 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6230_10.4.42.241\stdout.txt | 162 | contains "2123 bytes /home/thsxw/cl999_build_rehearsal/r3/h5/build_receipt.json"
C78 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6234_10.4.42.241\stdout.txt | 82 | contains "991f3d27d46ef8ef68320437141d7da7f6bdc6f09ce9cfb30e6185ddb3b6e2d5"
C79 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6234_10.4.42.241\stdout.txt | 118 | contains "wrote plan_a.json        2618 bytes  991f3d27d46ef8ef68320437141d7da7f6bdc6f09ce9cfb30e6185ddb3b6e2d5"
C80 | sha | T5\cl999_heldout_protected_build_prep\exec_build\scripts\make_plan_v2.py | a164f9008701bb4b992b108d4763178efb57f497aa3d5e15468421f0ae09496e
C81 | sha | T5\cl999_heldout_protected_build_prep\exec_build\scripts\make_job241_v4_r2.py | 75c817ca9468ecf205005d3aa541a3e018cb35a3ac187c5c9ff3ad257d1cce98
C82 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb241_job_v3.sh | 99aad65377026c901b50cdbea2e7ec1573099114d4698210bff3d39c0443d868
C83 | sha | T5\cl999_heldout_protected_build_prep\exec_build\JOB_DIFF_CL999B_SUPP04_241_r2.diff | d413d4ab3090f2c036a00dbe042e18fe75fd4b4f0e20dfd4fa5c0412cebba9b4
C84 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb241_job_v4.sh | 52597c93d4e06d5aede2d90d7029779189849d8b26c9321a928c2882c5fb7d9f
C85 | output | T5\cl999_heldout_protected_build_prep\exec_build\records\smoke_supp04_wsl_01.txt | regex ^INFO writer receipt limit fields: .reservation_bytes.: 80000000000 *$ | exactly 1
C86 | sha | T5\cl999_heldout_protected_build_prep\exec_build\JOB_DIFF_CL999B_SUPP04_241.diff | 9dd6f5c4b161ccc75e582ac55507663b092666a6fd1d62c4bed9636f8eab09ae
C87 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\launch_241_v3.sh.in | eca59c11559ab8ad19f5d1816e0d7cbe23c5c46206615d36d62a51c1f39a8a2e
C88 | sha | T5\cl999_heldout_protected_build_prep\exec_build\scripts\r15_241_r4_fresh.sh | 25cefbec0c9ab9a0ab11f89c14b0cebddb090b09815f474738372d6b498786af
C89 | line | T5\cl999_heldout_protected_build_prep\exec_build\scripts\r15_241_r4_fresh.sh.in | 15 | contains "PB_R3_REF=/home/thsxw/cl999_build_rehearsal/r3 PB_LIMIT_BYTES=80000000000"
C90 | line | T5\cl999_heldout_protected_build_prep\exec_build\records\make_r15_launch.txt | 3 | contains "payload pb_make_plan_v2.py"
C91 | sha | T5\cl999_heldout_protected_build_prep\exec_build\scripts\b1_241_quota_probe.sh | b69d8d05439141ab0bd18396de582a17c5ad6a801dc5f6f661d8ad682db080fd
C92 | sha | T5\cl999_heldout_protected_build_prep\exec_build\scripts\b2_241_quota_probe.sh | e42cd575652377c287e527ed83b94ba8ca46d4653870ae78313a3d5f1c36631e
N01 | nocode | executor report: supplement-04 outcome, Quota reading, acceptance rows, deviations, versions and file list
```
