# 补充 08 交付（CL968 前提）：同一批场景在 241 再写一遍，0.h5 与 provenance 逐字节相同；删除脚本本机演练 15 个情形全对；241 与 lab drive 上没有压缩包第二份，142、118 没查 [C20][C21][C40][C41]

Tier 1 - 写错的代价是 7b 第 9 项“同机重建逐字节相同”一句用错了依据，或删除步骤带着缺陷进入留出生产；恢复途径是按本文所列 SSH 记录与原始输出重核，241 上 `/home/thsxw/cl968_h5rehearsal/` 原样留着。
Action: none
写于 2026-12-05 22:36，执行会话「留出H5前提」。补充 08 [C01]，前一份交付是补充 07 的报告 [C02]。交给「留出线7b」把关。[N01]

## 0 第 0 步

- 补充旁的回执第 2 行记的摘要等于我收到的补充摘要，第 24 行 `RESULT: PASS` [C03][C04][C01]。[N01]
- 补充的三条理由都与统筹转告的原文一致：同机再写一遍 H5 [C05]；删除风险与删除条件 [C06]；只读查第二份 [C06]。补充 07 的把关记录也在 [C07]。没有发现与理由矛盾的文件或输出。[N01]
- 需要说明的三处，照下面的读法执行：[N02]
  - **“用同一个作业 `s07_job.sh`”与“不重新拉取、写到 `h5_b/`、不比 dev H5”合不到一起。** 这个作业把拉取 [C08]、`h5/` 输出目录 [C09] 和与 dev H5 的比较 [C10] 都写死在文件里，原样运行就会重拉、写 `h5/`、读 dev H5。我另写了 `s08_job.sh` [C11]：构建一步的启动行照 `s07_job.sh` 第 90 行，只把计划换成 `plan_s08.json` [C12][C13]；不拉取，不碰 dev H5。`plan_s08.json` 只改 output_root 与 work_dir 两个键 [C14]。第 4 节 P1 核对了两遍用的是同一批输入与同一写入器。[N02]
  - **142、118 没有查。** 补充第 5 节第 4 条要求 SSH 经包装器 [C15]，而这个包装器只接受 241 与 243 两个地址，别的地址直接拒绝 [C16][C17]。我没有改用别的途径。118 的地址我这边也没有记录。[N02]
  - **lab drive 的位置补充里没写。** 本机没有映射网络盘。第 23 轮在 241 上看到一个 sshfs 挂载 `/home/thsxw/labdrive_home`，来源是 `140.112.28.100:/home` [C18]，我把它当作 lab drive 去查。241 上另外两个 sshfs 挂载在别的用户目录下（来源同一台主机）[C19]，不在本件读范围内，没有查。[N02]

## 1 验收计划与结果

- 计划文件 `ACCEPTANCE_PLAN_CL968_S08.md` [C22]，摘要在本机 22:10:30 记下 [C23][C24]。[N01]
- 记摘要之前运行过的（计划里写明）：第 23 轮只读查找；删除演练与 H5 演练各一次开发运行（dev1）。dev1 之后改了演练脚本（加情形 D15、`exec 2>&1`、R4 的目录存在性检查），被检查的三个脚本没有改。[N01]
- 记摘要之后依次运行：删除演练 f1、H5 演练 f1、第 24 轮发送、第 25 与 26 轮只读读取。[N01]

| 性质 | 241 真跑 / 本机正式演练 | 应失败情形 [N01] |
|---|---|---|
| P1 两份 H5 用同一批输入与同一写入器 | 241：第一遍的场景核对 57 行 OK；第二遍构建前、后两张场景摘要表都与 243 源摘要逐行相同；两份回执都是 BUILT、55 个场景、读前核对 55 个、provenance 基 651d3030、模块路径相同；两份计划只差两个键。PASS [C25][C26][C27][C28][C29][C30] | 第二遍之前把一个场景文件改一个字节（R3）：替身构建拒读停下；用 R3 的摘要表判 FAIL [C31][C32] [N01] |
| P2 删除脚本只删清单内、目录内的普通文件 | 合规清单：退出 0，清单内 5 个全删，清单外 9 个全在。PASS [C33][C34] | 清单混进一条目录外路径（压缩包目录里的文件，D02）：退出 4，全部文件都还在 [C35] [N01] |
| P3 删除脚本守护压缩包 | 合规运行中压缩包目录开始与结束相同。PASS [C36][C109] | 运行中让一个“压缩包”长一个字节（D14）：退出 5，报目录变了 [C37] [N01] |
| X1（我加）第二遍不改 CL133 目录、第一份 H5、场景目录 | 三项前后快照逐行相同。PASS [C38][C39][C42] | 沿用补充 06 演练情形 D [N01] |
| X2（我加）删除脚本不被绕过 | 符号链接、带 `..` 的路径、目录、通配符、重复行、缺失文件、缺回执、目录布局重叠，各情形都按预期退出，文件全在；15 个情形全对 [C43] | 每个情形本身就是一条违例 [N01] |
| X3（我加）发送脚本 | 本机用真实 `r24_241_launch.sh`：不给覆盖表时停在沿用文件核对、不建目录；给了覆盖表 13 行摘要全对、作业启动；同一目录再发被拒，退出 4 [C44][C45][C46] | (a) 与 (c) 本身就是应失败的情形 [N01] |

## 2 第 1 节：同机再写一遍 H5（第 24 至 26 轮）

- 发送前核对：241 上沿用的 10 个输入文件摘要全对 [C47]；第 23 轮确认 `h5_b/`、`work_b/`、`run_b/` 都不存在，补充 07 的作业已结束 [C48][C49]。[N01]
- 作业 22:11:36 启动 [C50]，构建 22:11:49 到 22:12:12（标记文件的时间）[C100][C101]，作业 22:12:15 结束 [C51]。构建与比较都没有占 GPU。[N01]
- 逐字节比较两个输出目录的 6 个文件：[N01]

| 文件 | 两份是否逐字节相同 [N01] |
|---|---|
| `0.h5`（468,014,321 字节，两份摘要都是 1033df33…） | 相同 [C20] [N01] |
| `provenance.jsonl` | 相同 [C21] [N01] |
| `native.log` | 相同 [C52] [N01] |
| `build_receipt.json` | 不同：只在 h5 与 provenance_jsonl 的 path、pid、plan_sha256、seconds 上不同 [C53][C54] [N01] |
| `writer_identity.json` | 不同：只在 pid 上不同 [C55][C56] [N01] |
| `file_list.pkl` | 不同（长 2 字节）[C57]；把第二份里的 `h5_b` 路径读作 `h5` 后两份相等：684 个数组相等；684 个字符串在替换前全都不同，替换后全都相等 [C103][C104] [N01] |

- 因为 `0.h5` 与 `provenance.jsonl` 逐字节相同，按键按字段的比较按计划跳过 [C58]。键的遗漏、多余、重复与字段差异这几项没有单独计数；两份字节相同，这几项都为 0。[N01]
- 对第 9 项的读法：在 55 个锚点上，同一台 241、同一批场景、同一写入器两遍写出的 `0.h5` 与 `provenance.jsonl` 逐字节相同；附带的三个文件只差输出路径、进程号、计划摘要和用时。[N02]

## 3 第 2 节：删除脚本

- 脚本 `scripts\cl968_delete_extracted.py` [C59]，只在本机 WSL 的合成目录里运行过，没有发到任何服务器。[N01]
- 写进脚本的规则：[N01]
  - 读解开日志的确切文件清单，每行一个绝对路径。拒收通配符（`*?[]`）、目录、重复行和不规整的路径 [C60]。[N01]
  - 每个路径跟随符号链接取真实路径，必须落在转换目录之内；lstat 必须是普通文件，链接本身也拒收。路径不得落在压缩包目录、地图目录、两个演练目录或另给的受保护目录之内。两个演练目录写死在脚本里 [C61]。[N01]
  - 转换目录本身不得是、包含或位于受保护目录。[N01]
  - 有一条不合格就整批不删，退出非零。[N01]
  - 必须有完成回执（非空普通文件）才运行，回执覆盖哪些读取方留到第 2 阶段定。[N01]
  - 开始与结束各记一次压缩包目录的条目、类型与大小，不同则退出 5。[N01]
  - 删除用 `os.unlink` 逐个删，删前再核一次类型 [C62]。[N01]
  - 输出只有计数、原因和清单行号，不打印路径，因为路径里有录制名。[N01]
- 演练 `scripts\rehearse_s08_delete.py` [C63]，15 个情形全部按预期 [C43]。P3 的应失败情形：演练脚本在本进程里把 `os.unlink` 包一层，删到第二个文件时让一个“压缩包”长一个字节，被删脚本本身没有改 [C37]。[N01]
- 没有演练的：真实解开日志的格式（第 2 阶段才有），以及多个进程同时读写同一目录的情形。脚本的清单格式是我定的，解开步骤要按这个格式写日志，或在两者之间加一步转换。[N02]

## 4 第 3 节：压缩包有没有第二份

| 位置 | 查法 | 结果 [N01] |
|---|---|---|
| 241 `/home/thsxw`（含挂在其下的 lab drive） | 按 11 个包名精确查找 | 0 个，193 s，137 行错误 [C64] [N01] |
| 241 `/mnt/evo` | 同上 | 0 个，5,642 行错误 [C65] [N01] |
| 241 `/mnt/old241home` | 同上 | 0 个，无错误 [C66] [N01] |
| 241 `/mnt/toshiba` | 同上 | 0 个，35 行错误 [C67] [N01] |
| lab drive（241 上 `labdrive_home`） | 单独再查一遍 | 直接下面 10 个条目都可读可进；查找 22 s，0 个，0 行错误；其中没有 `thsxw` 目录 [C68][C69][C70][C71] [N01] |
| 241 `/home/thsxw` 去掉 lab drive | 同上，按第一层目录数错误 | 900 s 超时没跑完（rc 124）；到超时为止 0 个；137 行错误全在 `cl131` 下，都是权限不足 [C105][C113][C114][C115]。完整的一遍是第 23 轮那次（193 s 跑完，见本表第一行），这一轮只用来定位错误行 [N01] |
| 142、118 | 没查 | 包装器不接受这两个地址（第 0 节）[C16] [N01] |

- 错误行是查找时进不去的目录（权限不足等），这些目录里有没有同名文件不知道。/mnt/evo 的 5,642 行错误多半是别的账户的目录；我没有逐条列出路径，只报了计数。[N02]
- 查到的结果只能说：在 241 本账户可读的范围里，以及 lab drive 上，没有与 243 上那 11 个包同名的文件。[N02]

## 5 申报与工程记录

- **时间。** 21:56 读补充 [C72]，交付时刻即文首的写于时间。[N01]
- **新写的作业。** 理由见第 0 节，`s08_job.sh` 的构建行与 `s07_job.sh` 相同 [C12][C13]。[N01]
- **计划之前的运行。** 第 23 轮（只读查找与前提）在记计划摘要之前发出；删除演练与 H5 演练的 dev1 也在之前；计划里写明了。[N01]
- **演练 dev1 的输出文件开头被 stderr 覆盖**（WSL 把两个流分别写进同一文件）。f1 前在演练脚本开头加了 `exec 2>&1`，dev1 记录留着 [C73]。[N01]
- **本机 WSL 有 `/home/thsxw`。** 那是 WSL 用户的家目录。R4 用真实计划时，替身驱动程序会去读 `/home/thsxw/cl968_h5rehearsal/...`。R4 前后各查一次，`/home/thsxw/cl968_h5rehearsal` 在 WSL 里都不存在 [C74][C75]；替身构建以退出 1 停下 [C112]，没有在那里建出任何东西。具体停在哪一步没有查。[N01]
- **第 25 轮比 `file_list.pkl` 时脚本出错。** 原因是对象里有 numpy 数组，用 `==` 比较不行。错误信息那一行含受保护词，被过滤器挡下，只报了计数 [C76]。第 26 轮改用 `np.array_equal` 重做，结果见第 2 节 [C103]。[N01]
- **第 26 轮查找超时。** 去掉 lab drive 后的 `/home/thsxw` 查找用了 900 s 也没跑完（rc 124）[C105]，比第 23 轮整棵树查找的 193 s 慢得多 [C64]。原因没有查；两轮都以最低 I/O 优先级运行。第 3 节的结论用的是第 23 轮跑完的那一遍。[N01]
- **删除。** 任何服务器上都没有删除文件，删除脚本没有在任何服务器上运行。本机 WSL 的 `/tmp` 下删过、改过合成文件：[N01]
  - 查找冒烟脚本 `smoke_r23_wsl.sh` 开始和结束时用 `rm -rf` 删掉它自己的合成目录 `/tmp/cl968_s08_smoke_r23`，并对其中一个子目录 `chmod 000` 再改回 [C116][C117]；[N01]
  - 删除演练按设计删除它自建的合成文件；[N01]
  - H5 演练 R3 在合成场景目录里给一个文件追加了一个字节。[N01]
- **写入范围：**[N01]
  - 241 上只在 `/home/thsxw/cl968_h5rehearsal/` 下新建了 `run_b/`、`h5_b/`、`work_b/` [C77]，并在 `inputs/` 下新写了 3 个文件 [C78][C110][C111]。[N01]
  - 243、142、118 上没有任何操作。[N01]
  - 本机演练目录在 WSL 的 `/tmp` 下，留着 [C79]。[N01]
- **GPU。** 第 23 轮时 241 的 0 号卡被别的进程用到 100% [C81]；本件不用 GPU，没有动它。[N01]
- **录制名过滤。** 每轮都先在服务器上自检过滤器，交付前又用共用脚本数了一遍各轮记录里录制名形状的条目：第 23 至 26 轮控制台、两份正式演练记录、冒烟记录与 `plan_s08.json` 都是 0 [C118][C119][C120][C121]。[N01]

## 6 前提文件节

底单由共用扫描脚本 `cl637_reviewer_tools_v4\scan_session.py` 生成，从读补充 08 那次调用算起：`records\scan_session_09.txt` [C122][C72]。下表是按这份底单标的。[N01]

| 文件 | 标记 | 支撑 [N01] |
|---|---|---|
| 补充 08 与回执；统筹转告 21:52；补充 07 的报告与把关记录 | 前提 | 第 0 节 [N01] |
| 补充 04 的报告与第 7 轮输出（11 个包名与大小） | 前提 | 第 4 节的查找对象 [N01] |
| `s07_job.sh`、`s07_inputs\plan_s07.json`、CL133 `run_cl133_b1.py` | 前提 | 第 0 节对作业的读法；计划只改两个键 [N01] |
| `ssh_log.py` | 前提 | 142、118 没查的原因 [N01] |
| SSH #5921、#5922、#5928、#5929；`records\r23`-`r26` 控制台 | 前提 | 第 1、2、4 节 [N01] |
| `records\rehearse_s08_wsl_f1.txt`、`rehearse_s08_delete_f1.txt`、`plan_digest_s08.txt`、`make_s08_inputs_01.txt`、`make_r24_01.txt` | 前提 | 第 1、3 节 [N01] |
| 补充 07 的 `rehearse_s07_inputs\build_fixture.py`、`standin_driver.py`；`make_r20_script.py` | 工具 | 演练夹具与发送脚本生成器 [N01] |
| `records\rehearse_s08_wsl_dev1.txt`、`rehearse_s08_delete_dev1.txt`、`smoke_r23_wsl_01.txt` | 背景 | 第 5 节 [N01] |
| 我的记忆里关于 142 的记录（CL463：用另一个包装器） | 背景 | 第 0 节；没有使用 [N01] |

应有却不存在：142、118 的查找结果；lab drive 在 241 之外的挂载位置。[N02]

## 7 破坏性命令扫描

- 发到 241 的脚本都过了拒绝词与破坏性命令扫描，0 处 [C82][C83][C84][C85]。[N01]
- 删除脚本 `cl968_delete_extracted.py` 本身含 `os.unlink`，只在本机合成目录里运行。[N01]
- 查找冒烟脚本 `smoke_r23_wsl.sh` 含 `rm -rf` 与 `chmod`，对象只是它自己在 WSL `/tmp` 下建的合成目录，见第 5 节 [C116][C117]。[N01]
- 本机写的都是本任务 `scripts\`、`records\`、`s08_inputs\`、`rehearse_s08_inputs\` 下的新文件与本计划。[N01]

## 8 文件

- 计划：`ACCEPTANCE_PLAN_CL968_S08.md` [C22]。[N01]
- 241 上运行的：`scripts\s08_job.sh`、`s08_p1check.py` [C11][C86]、`s08_inputs\plan_s08.json` [C87]；发送脚本 `r24_241_launch.sh` [C88]，由 `make_r20_script.py` 用 `r24_241_launch.sh.in` 生成 [C89][C90]。只读轮：`r23_241_find.sh`、`r25_241_readout.sh`、`r26_241_readout.sh` [C91][C92][C93]。[N01]
- 计划生成器 `make_s08_inputs.py` [C94]。[N01]
- 删除脚本与演练：`cl968_delete_extracted.py` [C59]、`rehearse_s08_delete.py` [C63]。[N01]
- H5 演练：`rehearse_s08_wsl.sh` [C95]；替身 `rehearse_s08_inputs\standin_driver_s08.py`，标明 STAND-IN [C96]。查找冒烟：`smoke_r23_wsl.sh`。[N01]
- 原始输出：`records\r23`-`r26` 控制台 [C97][C98][C99][C102]，SSH 记录在 `cl131_post_seed2_tools\phase_b\ssh_log\`。[N01]
- 241：`/home/thsxw/cl968_h5rehearsal/` 原样留着，删不删由负责人定。[N01]

本报告交付后停下，等把关方的决定。[N01]

SUPERSEDED-OK ssh_log.py 同目录较新的 ssh_log_cl447_s15.py 是 CL447 专用变体，不是取代关系，按记录不用它

```claims
C01 | sha | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_08_CL968_H5_PRECHECK.md | 579a982c0b12321e1cba9a503c43e3197d4a069eac2308e770a9355acb504643
C02 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\REPORT_CL968_H5PRE_SUPP07.md | 9fde82156b833081dc5ae06a1b41253e46e3a933ac1ef5d669181140a8dc03e6
C03 | line | T5\cl968_heldout7b_cl965_supp01\CLAIMS_SUPPLEMENT_08_CL968_H5_PRECHECK.txt | 2 | contains "579a982c0b12321e1cba9a503c43e3197d4a069eac2308e770a9355acb504643"
C04 | line | T5\cl968_heldout7b_cl965_supp01\CLAIMS_SUPPLEMENT_08_CL968_H5_PRECHECK.txt | 24 | contains "RESULT: PASS"
C05 | line | T5\cl968_heldout7b_cl965_supp01\COORD_RELAY_2026-12-05_2152.txt | 7 | contains "用同一批场景再写一遍 H5"
C06 | line | T5\cl968_heldout7b_cl965_supp01\COORD_RELAY_2026-12-05_2152.txt | 5 | contains "是的，这是很大的风险"
C07 | line | T5\cl968_heldout7b_cl965_supp01\GATE_CL968_SUPP07.md | 1 | contains "补充 07 交付"
C08 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\s07_job.sh | 56 | contains "# ---- pull"
C09 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\s07_job.sh | 30 | contains "H=$T/h5;"
C10 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\s07_job.sh | 106 | contains "--dev-h5-sha"
C11 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\s08_job.sh | ddadb637d20a7221481d1e826f3480a3719e7efbcd6337c223354e5c921f2416
C12 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\s07_job.sh | 90 | contains "nice -n 19 $PY -I -B $B/code/run_cl133_b1.py"
C13 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\s08_job.sh | 75 | contains "nice -n 19 $PY -I -B $B/code/run_cl133_b1.py"
C14 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\make_s08_inputs_01.txt | 2 | contains "plan keys changed: output_root, work_dir"
C15 | line | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_08_CL968_H5_PRECHECK.md | 40 | contains "SSH 经包装器"
C16 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | 9 | contains "HOSTS = {'10.4.42.241', '10.4.42.243'}"
C17 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | 29 | contains "REFUSED host"
C18 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r23_241_console.txt | 44 | contains "/home/thsxw/labdrive_home fuse.sshfs thsxw@140.112.28.100:/home"
C19 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r23_241_console.txt | 46 | contains "fuse.sshfs"
C20 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r24_241_console.txt | 165 | contains "BYTES 0.h5: SAME; size 468014321 / 468014321; sha 1033df33aa6356b183a4e56bb66104229ea5eff9b3ea85e0629ff36cdd453d19"
C21 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r24_241_console.txt | 169 | contains "BYTES provenance.jsonl: SAME"
C22 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\ACCEPTANCE_PLAN_CL968_S08.md | 3e3c131baa42df804c56bc4dbe5445118f4e3fb132da6252d4d302cf460795f1
C23 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\plan_digest_s08.txt | 1 | contains "2026-12-05 22:10:30"
C24 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\plan_digest_s08.txt | 2 | contains "3e3c131baa42df804c56bc4dbe5445118f4e3fb132da6252d4d302cf460795f1"
C25 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r24_241_console.txt | 151 | contains "build 1 scene check: OK lines 57, other result lines 0, rc 0"
C26 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r24_241_console.txt | 152 | contains "build 2 before: entries 57, equal to SUMS 57, missing 0, extra 0"
C27 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r24_241_console.txt | 153 | contains "build 2 after: entries 57, equal to SUMS 57, missing 0, extra 0"
C28 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r24_241_console.txt | 155 | contains "build 2 receipt: status BUILT; scenes 55; scene reads verified 55; provenance base 651d3030"
C29 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r24_241_console.txt | 160 | contains "plan keys differing: output_root, work_dir"
C30 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r24_241_console.txt | 161 | contains "P1 VERDICT: PASS"
C31 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_s08_wsl_f1.txt | 239 | contains "build rc 1"
C32 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_s08_wsl_f1.txt | 263 | contains "P1 VERDICT: FAIL"
C33 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_s08_delete_f1.txt | 1 | contains "D01 exit 0 (expected 0); state ok: listed present 0 of 5, others present 9 of 9"
C34 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_s08_delete_f1.txt | 50 | contains "P2 VERDICT: PASS"
C35 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_s08_delete_f1.txt | 6 | contains "D02 exit 4 (expected 4); state ok: package file; listed present 5 of 5, others present 9 of 9"
C36 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_s08_delete_f1.txt | 4 | contains "entries changed 0"
C37 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_s08_delete_f1.txt | 45 | contains "D14 exit 5 (expected 5); state ok"
C38 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r24_241_console.txt | 179 | contains "X1-CL133 VERDICT: PASS"
C39 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r24_241_console.txt | 182 | contains "X1-H5A VERDICT: PASS"
C40 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r25_241_console.txt | 35 | contains "hits: 0"
C41 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r23_241_console.txt | 96 | contains "tree /mnt/evo: find rc 1 (124 = timed out), hits 0"
C42 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r24_241_console.txt | 185 | contains "X1-SCENES VERDICT: PASS"
C43 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_s08_delete_f1.txt | 52 | contains "cases 15; CASE PASS 15; CASE FAIL 0"
C44 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_s08_wsl_f1.txt | 267 | contains "(a) without fixed override: rc 5"
C45 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_s08_wsl_f1.txt | 268 | contains "(b) with fixed override: rc 0; ok lines 13; BAD lines 0"
C46 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_s08_wsl_f1.txt | 271 | contains "(c) second launcher rc 4"
C47 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r24_241_console.txt | 33 | contains "ok   inputs/plan_s07.json 110eb73e"
C48 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r23_241_console.txt | 25 | contains "absent: /home/thsxw/cl968_h5rehearsal/run_b"
C49 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r23_241_console.txt | 30 | contains "JOB_DONE"
C50 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r24_241_console.txt | 40 | contains "launched 2026-12-05 22:11:36"
C51 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r24_241_console.txt | 187 | contains "2026-12-05 22:12:15"
C52 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r24_241_console.txt | 168 | contains "BYTES native.log: SAME"
C53 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r24_241_console.txt | 166 | contains "BYTES build_receipt.json: DIFFERENT"
C54 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r25_241_console.txt | 19 | contains "keys whose values differ: h5, pid, plan_sha256, provenance_jsonl, seconds"
C55 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r24_241_console.txt | 170 | contains "BYTES writer_identity.json: DIFFERENT"
C56 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r25_241_console.txt | 22 | contains "writer_identity.json: top-level keys 5 / 5; keys whose values differ: pid"
C57 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r24_241_console.txt | 167 | contains "BYTES file_list.pkl: DIFFERENT; size 311554 / 311556"
C58 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r24_241_console.txt | 173 | contains "cmp skipped: 0.h5 and provenance.jsonl byte-identical"
C59 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\cl968_delete_extracted.py | 8ca5baa83fa8dd485e5c556b2b733e793d9e5fe25fa16e087e32bac11940928f
C60 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\cl968_delete_extracted.py | 34 | contains "GLOB = set('*?[]')"
C61 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\cl968_delete_extracted.py | 32 | contains "PROTECT_ALWAYS = ('/home/thsxw/cl968_rehearsal', '/home/thsxw/cl968_h5rehearsal',"
C62 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\cl968_delete_extracted.py | 157 | contains "os.unlink(p)"
C63 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\rehearse_s08_delete.py | 4ff8b97b6e4a21618652bc62e5db9866394f0d6427824b9a8de872c3c8a06b4e
C64 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r23_241_console.txt | 95 | contains "tree /home/thsxw: find rc 1 (124 = timed out), hits 0, error lines 137, seconds 193"
C65 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r23_241_console.txt | 96 | contains "hits 0, error lines 5642"
C66 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r23_241_console.txt | 97 | contains "tree /mnt/old241home: find rc 0 (124 = timed out), hits 0, error lines 0"
C67 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r23_241_console.txt | 98 | contains "hits 0, error lines 35"
C68 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r25_241_console.txt | 31 | contains "entries directly in labdrive_home: 10; readable and enterable: 10"
C69 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r25_241_console.txt | 34 | contains "find in labdrive_home: rc 0 (124 = timed out), seconds 22"
C70 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r25_241_console.txt | 36 | contains "error lines: 0"
C71 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r25_241_console.txt | 32 | contains "labdrive_home/thsxw: absent"
C73 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_s08_wsl_dev1.txt | 3 | contains "OB_DONE"
C74 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_s08_wsl_f1.txt | 266 | contains "before R4: absent"
C75 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_s08_wsl_f1.txt | 270 | contains "after R4 (b): absent"
C76 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r25_241_console.txt | 28 | contains "dropped 1 protected-word lines"
C77 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r24_241_console.txt | 34 | contains "created /home/thsxw/cl968_h5rehearsal/run_b"
C78 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r24_241_console.txt | 36 | contains "ok   inputs/s08_job.sh"
C79 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_s08_wsl_f1.txt | 1 | contains "== rehearsal dir /tmp/cl968_s08_"
C81 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r23_241_console.txt | 10 | contains "32607 MiB, 100 %"
C82 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\scan_deny_s08_01.txt | 067b35b04d39112d9b07d96853de6086b755f203443befd1ebefbf3f68d83215
C83 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\scan_deny_s08_02.txt | 0cfc0d54bbd4a8ba3f4c179db80b1ddb6aa4c45ec10ecce670016986eb869521
C84 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\scan_deny_s08_03.txt | cebc602f30aac409e00ccdc2b46d4bd143741c135c6eee11aabdac1a3e8b89ca
C85 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\scan_deny_s08_04.txt | f9f04085565c8e04a3f8942dbbdd8fb15b45fce0884c91f6484f0107d3b96896
C86 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\s08_p1check.py | 1c22f3a75dc6ac64f34856a11d6141eed25056ca6b1505e84022dd6b2dcd04d8
C87 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\s08_inputs\plan_s08.json | d4d15a8934fbb0005ef614470d46088faf929322292b372b66733bd1fe9cce63
C88 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\r24_241_launch.sh | b156d943226cbecbd14ebaa81c480c32870524c7ec09d42952b2aecb0a5510cc
C89 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\make_r20_script.py | 2ca71f771a2fd4c61d2be80e828db1c2e7e7d8d5601a2ab84b23278bf0baefb7
C90 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\r24_241_launch.sh.in | 0e47b81e9209716b42e70f7e84495811b73f49ecc0ccfdf5ea689c47c5b66ec4
C91 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\r23_241_find.sh | 546d577b07810d0880fbbadc7e97661d0728e4699c2b0da56347d33c2b9bceaa
C92 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\r25_241_readout.sh | cb60f1eaee51e4f6f957bf4ba1498011af7928783c5a40ce959cfe6802e4d4cc
C93 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\r26_241_readout.sh | 578a524170c38ed9671631d9bf595fd1d25263d891881dd97de58490563db256
C94 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\make_s08_inputs.py | 204a6e9eafbe664c4e97abd50ae39121178476985a8f96f7a8b411bce377a26d
C95 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\rehearse_s08_wsl.sh | c230270729f3a147ce00051c4879fe7fbbb5e455f3cf643e1d689d458b674d63
C96 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\rehearse_s08_inputs\standin_driver_s08.py | 1 | contains "STAND-IN"
C97 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r23_241_console.txt | 1231c303d415f371292ec3de1b3e6624936ccae36f7c9d3545e201d57502b2c3
C98 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r24_241_console.txt | fdab6ff5577636fbb9033b3999da74d5dba86d369efab63ab9fb2d9761b1477b
C99 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r25_241_console.txt | 907cc51d42113d0311bb9fc4bece5df675732a92b7979edfed53319b5eb97523
C100 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r24_241_console.txt | 49 | contains "22:11:49 build_start.txt"
C101 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r24_241_console.txt | 48 | contains "22:12:12 build_end.txt"
C72 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\scan_session_09.txt | 10 | contains "001 2026-12-05T13:56:30"
C102 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r26_241_console.txt | 9a5408b686725b4c0b0982b5ce18c3198a459f3cee4e127bf09683c36db04885
C103 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r26_241_console.txt | 19 | contains "equal as stored: False; equal after reading <T>/h5_b as <T>/h5: True"
C104 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r26_241_console.txt | 20 | contains "leaf counts: arrays 684, strings 684, strings_differing_before_substitution 684"
C105 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r26_241_console.txt | 23 | contains "find rc 124 (124 = timed out), seconds 900"
C106 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_s08_wsl_f1.txt | 7c3d1d405f3449cc7a4c3bfe3b59a90d205eeea94f2163bd0786cebd52c2947c
C107 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_s08_delete_f1.txt | 0efe188b23e145cd785c8bbfff9f3963117ed51d36e47e3801688d710d91ad48
C108 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C109 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_s08_delete_f1.txt | 51 | contains "P3 VERDICT: PASS"
C110 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r24_241_console.txt | 37 | contains "ok   inputs/s08_p1check.py"
C111 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r24_241_console.txt | 38 | contains "ok   inputs/plan_s08.json"
C112 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_s08_wsl_f1.txt | 269 | contains "job_stopped_at: build: rc 1"
C113 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r26_241_console.txt | 24 | contains "hits: 0"
C114 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r26_241_console.txt | 25 | contains "error lines: 137"
C115 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r26_241_console.txt | 26 | contains "under cl131 / permission denied: 137"
C116 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\smoke_r23_wsl.sh | 5 | contains "S=/tmp/cl968_s08_smoke_r23; rm -rf"
C117 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\smoke_r23_wsl.sh | 14 | contains "chmod 755"
C118 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\scan_rec_tokens_08.txt | 9 | contains "files: 7, failures: 0"
C119 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\scan_rec_tokens_08.txt | c728eb256927f41eed2d6ac1a692fa77e5dfd75eac1aa6e68360e505a9f8b8d4
C120 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\scan_rec_tokens_09.txt | 3 | contains "files: 1, failures: 0"
C121 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\scan_rec_tokens_09.txt | b009a3b0ceff1253e1da6bf806fedb2e5fc2c220c0f8e687e3674843343b5fc6
C122 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\scan_session_09.txt | 3bc787d601ffc309ee91d456ba5afa6ef7433be17fa0a38f7f3eeaae477ab5cf
N01 | nocode | 执行方的读数出处、申报与工作记录；不是对代码行为的断言
N02 | nocode | 对指示的读法、没做的部分与结果的读法；不是对代码行为的断言
```
