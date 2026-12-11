# 补充 06 交付（CL968 前提）：固定 PYTHONHASHSEED=0、用复制出来的地图，同一批 55 个锚点转两遍，A 与 B 逐字节相同 [C40]

Tier 1 - 写错的代价是 7b 第 9 项绑定一个再造不出同一份场景的环境，或把复制地图这条路线说得比证据更稳；恢复途径是按本文所列 SSH 记录、原始输出与 243 上留着的 `cl968_rehearsal/` 重核。
Action: none
写于 2026-12-05 20:10，执行会话「留出H5前提」。补充 06 [C01]，前一份交付是补充 05 的报告 [C03]。交给「留出线7b」把关。[N01]

## 0 第 0 步

- 补充旁的 `CLAIMS_SUPPLEMENT_06_CL968_H5_PRECHECK_2.txt` 第 2 行记的填时后摘要等于我收到的补充摘要，第 24 行 `RESULT: PASS` [C02][C04][C01]；不带 `_2` 的旧回执末行是 REFUSE [C05]，以 `_2` 为准。[N01]
- 补充第 0 节的三条理由（55 个锚点字段全同、字节不同；差在键序；原地读共用地图改了一个版本子目录的时间）与我补充 05 的读数一致 [C06][C07][C08]，把关记录第 1 行也在 [C09]。没有发现与理由矛盾的文件或输出。[N01]

## 1 验收计划与结果

计划文件 `ACCEPTANCE_PLAN_CL968_S06.md` [C10]，摘要 aaee57b7 在本机 19:56:15 记下，此前没有运行过任何 s06 脚本；之后的首跑依次是本地正式演练 f1（WSL 时间 19:56:37 起）和 243 第 15 轮 [C11][C12]。为与补充 05 的同名性质区分，输出里写作 S06-P1、S06-P2、S06-P3。[N01]

| 性质 | 243 真跑 | 应失败情形（本地正式演练 f1）[N01] |
|---|---|---|
| S06-P1 两遍都用种子 0 | 两遍转换进程存活时抓到的环境里各有一行 `PYTHONHASHSEED=0`，PASS [C13][C14][C15] | 第二遍不设种子：抓到的环境里没有该行，FAIL [C16] [N01] |
| S06-P2 地图来自副本 | 两遍的 `--map-root` 在运行时解析为 `cl968_rehearsal/maps/nuplan-maps-v1.0`，不在共用树下，PASS [C17][C18][C19] | 第二遍指向共用地图树：FAIL [C20] [N01] |
| S06-P3 复制没有改源 | 源树复制前后两份快照（10 个目录各层的修改与变更时间，7 个文件的大小、时间与 sha256）逐行相同，PASS [C21][C22] | 两次快照之间改掉源树一个子目录的时间：FAIL [C23] [N01] |
| X1（我加）写入不出 cl968_rehearsal | 两遍守卫拒绝 0 次 [C24][C25]；转换后源地图树对复制前逐行相同，dev 场景目录（7 个目录、2919 个文件）对转换前逐行相同 [C26][C27][C28]；代码目录、ScenarioNet、环境 src、压缩包、dev 场景目录、HOME 缓存目录下比作业开始更新的条目 0 [C29][C30]；matplotlib 的字体缓存写在各遍输出的 `.runtime/mpl/` 下，见第 3 节最后一条。PASS | 由同一比较器把关，情形 D 判 FAIL [C23] [N01] |
| X2（我加）副本逐文件与源相同 | 7 个文件共 1426578580 字节，大小与 sha256 全同，目录与文件集合相同，PASS [C31][C32] | 副本里一个文件改一个字节：FAIL [C33] [N01] |

发送路径的工具检查（不属验收）：真实发送脚本在替身根上 10 个摘要全对、启动后作业在前置检查处停下（替身 dbroot 没有真实成员）；同一根重跑被拒，退出 4；改一个期望摘要则不启动，退出 5、无 pid 文件 [C34][C35][C36][C37][C38]。[N01]

## 2 做法

- 地图（第 1 条）：作业先确认共用地图根是实目录不是链接，做快照 S0（含 sha256），再 `cp -a` 到 `cl968_rehearsal/maps/`，然后对源做 S1、对副本做 C1，S0 对 S1 判 S06-P3，S1 对 C1 判副本是否逐文件相同；任一不过即停、不转换 [C39]。复制用时约 0.5 秒（243 时钟 19:56:51.78 至 19:56:52.27）[C41][C42]。[N01]
- 两遍转换（第 2 条）：驱动、入口、环境、dbroot、锚点表都沿用补充 05 留在 243 上的文件，发送脚本先逐个核对摘要（驱动 36d05ea4、比较 59bca7f3、P1 检查 077b7c6c、成员表、锚点表）才启动 [C43][C44][C45]。dbroot 不再解包，转换前用补充 05 的 P1 检查确认里面仍是那 4 个成员 [C46]。命令行与补充 05 第 12 轮相同，差别只在 `PYTHONHASHSEED=0`、`--map-root` 指向副本、各遍自己的输出、报告与 XDG 目录 [C47][C48]。两遍串行，`nice -n 19`，`setsid nohup` 脱离终端，开始、结束与返回码各留文件 [C49][C50][C51]。[N01]
- 运行时证据（P1、P2）：驱动本身不打印种子和解析后的地图根；为不改驱动，作业在每遍转换进程起来后读它的 `/proc/<pid>/environ` 与 `cmdline`，对 `--map-root` 做 `readlink -f`，并每秒查一次它打开的文件 [C52]。[N01]
- 对比（第 3 条）：`s05_compare.py` 跑三组：A 对 B、A 对 dev 场景、A 对补充 05 的 `out/`；A 对 B 若不是全部 SAME 才跑第 13 轮的字节诊断 [C53]。[N01]
- 转换后（第 4 条）：源地图树 S2 对 S0、dev 场景目录 D1 对 D0 逐行比较，以及较新条目计数 [C54]。[N01]

## 3 结果（243，SSH #5905-#5907）

- **A 对 B：55 个文件全部逐字节相同**（SAME 55），两边 `dataset_summary` 这 55 条也相同 [C40][C55]。字节诊断因此没有运行 [C56]。[N01]
- A 对 dev 场景：55 个都是字节不同、字段相同，差异叶子 0，summary 0 [C57][C58]。A 对补充 05 的 `out/`：同样 55 个字节不同、字段相同 [C59][C60]。每组比较自带的对照（同一锚点判 SAME、错配锚点判 DIFFERENT）都通过 [C61]。[N01]
- 时间与版本：A 转换 123.414 秒，第一行 65.553 秒；B 转换 63.3 秒，第一行 10.995 秒 [C62][C63][C64][C65]。补充 05 同一批是 90.904 秒。Python 3.9.23，numpy 1.23.4 [C66]。两遍导入的两个适配器摘要与补充 05 相同（96e58bc6、d1f1f2fb）[C67][C68]。stderr 除 20 行 `Route correction failed` 外，A 多一行 matplotlib 的建字体缓存提示 [C69]。[N01]
- 副本被打开的痕迹：两遍之后，副本里 `us-ma-boston/9.12.1817` 目录的修改与变更时间变成 19:59:10.50（243 时钟，在 B 的转换时段内），副本其余条目不变 [C70][C49][C50]；源树不变 [C26]。每秒一次的打开文件查询在两遍里都没看到地图文件 [C19][C71]，所以 P2 只靠解析后的地图根成立，这一条目录时间是旁证。[N01]
- 字体缓存的去向（第 17 轮，只读）：入口把 `MPLCONFIGDIR`、`XDG_CACHE_HOME`、`TMPDIR` 设到 runtime 目录下 [C72]，三份输出各有 `.runtime/mpl/fontlist-v390.json` [C73][C74]；HOME 下的 `fontlist-v390.json` 仍是 10-16 的 [C75]，`/tmp` 下没有 matplotlib 临时目录 [C76]。所以没有写到 cl968_rehearsal 之外。[N01]
- 资源：作业进程树不在 GPU 进程里 [C77][C78]。新写入：maps 1426623636 字节，out_h0_a 与 out_h0_b 各 224799773 字节，run06 703143 字节 [C79][C80][C81]；没有删除任何东西。[N01]

## 4 读法

- 在这 55 个锚点上，固定 `PYTHONHASHSEED=0` 后同一条链两遍逐字节相同 [C40]；补充 05 里没设种子时字节与 dev 不同，差在键序 [C07]。两者合起来支持“字节差来自每个进程的字符串哈希随机”这一推断；本件没有做不设种子的对照遍，所以“种子是唯一变量”没有直接验证（A、B 之间其他条件也相同，地图副本与共用树逐文件相同）。[N03]
- 复制出来的地图给出的字段与 dev 场景、与补充 05（共用地图）全部相同 [C57][C59]，共用地图树这次没被改动 [C26]。[N02]
- A 对 dev 字节仍不同 [C57]：10-23 的 dev 转换没有用种子 0（推断，未查；那次的命令行没有记录）。若 7b 要求留出场景能逐字节再造，第 9 项要写入 `PYTHONHASHSEED=0` 和地图副本的位置；已有的 dev 场景不会因此与新转的逐字节相同，只能逐字段比较。这一条由把关方决定。[N03]
- 两遍用时差近一倍（A 的第一行 65.6 秒、B 的第一行 11.0 秒）[C63][C65]。同机有别人的 GPU 负载，我没有测 CPU 负载或页缓存，原因未查；A 首行包含建字体缓存与首次读地图。[N03]

## 5 申报与工程记录

1. 运行时证据的取法不在补充原文里：P1、P2 读的是转换进程的 `/proc`，不是驱动的打印；驱动按补充要求未改 [C52][C43]。[N01]
2. 作业里留了三个 `CL968_REH_*` 变量（只给本地演练的应失败情形用）；243 上的作业把它们的值打印出来，全是默认值 [C82]。[N01]
3. matplotlib 字体缓存一事是第 16 轮后发现、第 17 轮只读核实的，结论见第 3 节；第 16 轮的 HOME 较新计数没有覆盖到它，原因是缓存根本不在 HOME。[N01]
4. 时钟：243 比本机慢约 3 分钟。本机 19:59:52 发出第 15 轮 [C83]，243 输出的时钟是 19:56:45 [C84]。文中 243 上的时间都用 243 时钟。[N01]
5. 会话扫描里没有时间戳的条目是前一条的重复记录；`make_r15_script.py` 实际运行一次，输出见生成记录 [C85][C86]。[N01]
6. 每次 SSH 先执行 `nvidia-smi` 与 `free -g`；3 次请求摘要都等于本机脚本摘要，rc 0 [C87][C88][C89]。输出里形如录制名的片段为 0 [C90]。发送前拒绝词与破坏性命令扫描均 0 命中 [C91][C92][C93]。241 没有连接，没有用子代理或工作流。账本仍用补充 05 的空壳，产物未登记 [C94]。[N01]

## 6 前提文件节

底单由共用扫描脚本生成：`records\scan_session_07.txt`，覆盖从读补充 06 起的 67 次工具调用 [C95][C96]；之后的调用（本报告与提交检查）不在其中。[N01]

| 行 | 标记 | 支撑 [N01] |
|---|---|---|
| 补充 06 与 `_2` 回执；把关记录 | 前提 | 第 0 节 [N01] |
| 补充 05 的报告；`records\r8`、`r11`、`r12`、`r13`、`r14` 控制台 | 前提 | 第 0 节对照、沿用文件的摘要、命令行与入口代码 [N01] |
| `scripts\s05_drive.py`、`s05_compare.py`、`s05_job_r2.sh`、`r11_243_launch.sh.in`、`make_r11_script.py`、`rehearse_s05_wsl_r2.sh`、替身 `anchor_81_adapter.py` | 前提 | 第 2 节的设计依据 [N01] |
| SSH #5905-#5907 与 `records\r15`-`r17` 控制台 | 前提 | 第 1、3 节 [N01] |
| `records\rehearse_s06_wsl_f1.txt`、`make_r15_01.txt` | 前提 | 第 1 节应失败情形与发送路径 [N01] |
| `ACCEPTANCE_PLAN_CL968_S06.md`、`ACCEPTANCE_PLAN_CL968_S05.md` | 前提 / 背景 | 第 1 节；后者为格式参考 [N01] |
| `REPORT_CL968_H5PRE_SUPP01.md`、`SUPP04.md` | 背景 | 找扫描工具用法 [N01] |
| `ssh_log.py`、`scan_session.py`、`scan_rec_tokens.py`、`scan_deny_s05.py`、提交检查、WSL | 工具 | [N01] |

应有却不存在：10-23 dev 转换的命令行与环境变量（第 4 节第 3 条因此是推断）[C06]。[N02]

## 7 破坏性命令扫描

扫描标出的调用 [C95]：写本任务 `scripts\`、`records\`、`rehearse_s06_inputs\` 下的新文件与本计划，把输出重定向到 `records\` 下的新文件，发送 SSH。243 上只在 `cl968_rehearsal/` 下建 `inputs06`、`run06`、`maps`、`out_h0_a`、`out_h0_b` 并写入。演练在本机 WSL 的 `/tmp` 下。没有删除，没有改动交付过的文件。[N01]

## 8 文件

- 计划：`ACCEPTANCE_PLAN_CL968_S06.md` [C10]。[N01]
- 243 上运行的：`scripts\s06_job.sh`、`s06_treesnap.py`、`s06_treecmp.py`、`s06_pcheck.py` [C97][C98][C99][C100]；发送的 `r15_243_launch.sh` 由 `make_r15_script.py` 用 `r15_243_launch.sh.in` 与 `r15_fixed_sums.txt` 生成 [C101][C102][C103][C104]；只读轮 `r16_243_status.sh`、`r17_243_mplcache.sh` [C105][C106]。[N01]
- 本机演练：`rehearse_s06_wsl.sh` [C107]；替身目录 `rehearse_s06_inputs\`，适配器标明 STAND-IN [C108]，入口副本 550cc8e0 [C109]。[N01]
- 原始输出：`records\r15`-`r17_243_console.txt` [C110][C111][C112]，SSH 记录在 `cl131_post_seed2_tools\phase_b\ssh_log\`。检查与演练输出：`records\make_r15_01.txt` [C86]、`rehearse_s06_wsl_f1.txt` [C113]、`scan_deny_s06_01`-`03.txt` [C91][C92][C93]、`scan_rec_tokens_06.txt` [C114]、`scan_session_07.txt` [C95]。[N01]
- 243：`cl968_rehearsal/` 下补充 05 与本件的文件都留着，删不删由负责人定。[N01]

本报告交付后停下，等把关方的决定。[N01]

SUPERSEDED-OK ssh_log.py 同目录较新的 ssh_log_cl447_s15.py 是 CL447 专用变体，不是取代关系，按记录不用它

```claims
C01 | sha | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_06_CL968_H5_PRECHECK.md | d3b062fbdd9f4caa982f512d5b4e902210940119b6711ae309655c61a1015079
C02 | line | T5\cl968_heldout7b_cl965_supp01\CLAIMS_SUPPLEMENT_06_CL968_H5_PRECHECK_2.txt | 2 | contains "draft sha256 after fill: d3b062fbdd9f4caa982f512d5b4e902210940119b6711ae309655c61a1015079"
C03 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\REPORT_CL968_H5PRE_SUPP05.md | 7bc402d7aad18181e405ece59a3c0a8e5b55366815c2d38d8298310e81657784
C04 | line | T5\cl968_heldout7b_cl965_supp01\CLAIMS_SUPPLEMENT_06_CL968_H5_PRECHECK_2.txt | 24 | contains "RESULT: PASS"
C05 | line | T5\cl968_heldout7b_cl965_supp01\CLAIMS_SUPPLEMENT_06_CL968_H5_PRECHECK.txt | 25 | contains "RESULT: REFUSE"
C06 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\REPORT_CL968_H5PRE_SUPP01.md | 4911acc3848eba4a7e40389168fe14752767651e1f9c24f489194a5fe3c20db0
C07 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r13_243_console.txt | 73 | contains "order: files affected 55, instances 241"
C08 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r14_243_console.txt | 23 | contains "2026-12-05 19:00:14.952853627 +0800"
C09 | line | T5\cl968_heldout7b_cl965_supp01\GATE_CL968_SUPP05.md | 1 | contains "补充 05 交付"
C10 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\ACCEPTANCE_PLAN_CL968_S06.md | aaee57b7b8c4b8bba9916849b9eb6f1d5ad548c18c6936bcf851ecb4ac9b69ad
C11 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\ACCEPTANCE_PLAN_CL968_S06.md | 3 | contains "本计划写在任何 s06 脚本运行之前"
C12 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_s06_wsl_f1.txt | 26 | contains "19:56:37 snap_dev0.txt"
C13 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 95 | contains "PYTHONHASHSEED lines: PYTHONHASHSEED=0"
C14 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 131 | contains "PYTHONHASHSEED lines: PYTHONHASHSEED=0"
C15 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 218 | contains "S06-P1 VERDICT: PASS"
C16 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_s06_wsl_f1.txt | 156 | contains "S06-P1 VERDICT: FAIL"
C17 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 96 | contains "mapres: /mnt/disk1/thsxw/unitraj_av2_v1/cl968_rehearsal/maps/nuplan-maps-v1.0"
C18 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 132 | contains "mapres: /mnt/disk1/thsxw/unitraj_av2_v1/cl968_rehearsal/maps/nuplan-maps-v1.0"
C19 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 219 | contains "S06-P2 VERDICT: PASS"
C20 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_s06_wsl_f1.txt | 219 | contains "S06-P2 VERDICT: FAIL"
C21 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 184 | contains "snapshot: dirs 10, files 7, symlinks 0, other 0, file bytes 1426578580, sha256 yes"
C22 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 199 | contains "S06-P3 VERDICT: PASS"
C23 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_s06_wsl_f1.txt | 242 | contains "S06-P3 VERDICT: FAIL"
C24 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 146 | contains "refused_writes (0): []"
C25 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 167 | contains "refused_writes (0): []"
C26 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 205 | contains "X1-MAP VERDICT: PASS"
C27 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 208 | contains "X1-DEV VERDICT: PASS"
C28 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 190 | contains "snapshot: dirs 7, files 2919"
C29 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 226 | contains "task_D_dev_anchors_2026-10-23_v1 (all depths): 0"
C30 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 227 | contains "/home/thsxw/.cache (depth 3): 0"
C31 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 201 | contains "COPY: files compared 7 (1426578580 bytes equal in size and sha256); mismatched 0; without sha256 0; only in source 0; only in copy 0"
C32 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 202 | contains "COPY VERDICT: PASS"
C33 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_s06_wsl_f1.txt | 250 | contains "COPY VERDICT: FAIL"
C34 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_s06_wsl_f1.txt | 253 | contains "digest lines ok: 10; BAD: 0"
C35 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_s06_wsl_f1.txt | 255 | contains "case F stopped at: p1pre"
C36 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_s06_wsl_f1.txt | 259 | contains "r15 rc=4"
C37 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_s06_wsl_f1.txt | 265 | contains "r15 rc=5"
C38 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_s06_wsl_f1.txt | 266 | contains "job.pid present in H: no"
C39 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\s06_job.sh | 7 | contains "S06-P3 = S0 vs S1 identical; COPY = S1 vs C1 same entries"
C40 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 291 | contains "main comparison: {'SAME': 55}"
C41 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 40 | contains "copy_start.txt: 2026-12-05 19:56:51.777045427 +0800"
C42 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 41 | contains "copy_end.txt: 2026-12-05 19:56:52.272007428 +0800"
C43 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r15_243_console.txt | 26 | contains "ok   inputs/s05_drive.py 36d05ea454a71ed835cc24d38c715ba5353174a10cc7fa371306aa91b5c0294c"
C44 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r15_243_console.txt | 27 | contains "ok   inputs/s05_compare.py 59bca7f3df91a4d5f36a71ef494a2148d2f685c502a8d0cf083d81a9013b4c2f"
C45 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r15_243_console.txt | 30 | contains "ok   inputs/s05_rows.json 78c9cf9c5f43259fbc9240e840d313a51ca05d68988f49b5038fde743282db95"
C46 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 182 | contains "P1 VERDICT: PASS"
C47 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 62 | contains "PYTHONHASHSEED=0 CUDA_VISIBLE_DEVICES="
C48 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r12_243_console.txt | 38 | contains "PYTHONPATH=/mnt/disk1/thsxw/unitraj_av2_v1/repos/ScenarioNet CUDA_VISIBLE_DEVICES="
C49 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 46 | contains "convert_start_b.txt: 2026-12-05 19:59:04.734368511 +0800"
C50 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 47 | contains "convert_end_b.txt: 2026-12-05 20:00:10.371138507 +0800"
C51 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 53 | contains "job_end.txt: 2026-12-05 20:00:19.319642446 +0800"
C52 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\s06_job.sh | 11 | contains "while each converter is alive: /proc/<pid>/environ, cmdline, exe and the resolved --map-root are captured"
C53 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\s06_job.sh | 16 | contains "comparisons (item 3, s05_compare.py): A vs B, A vs dev scenes, A vs supplement 05 out/"
C54 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\s06_job.sh | 13 | contains "after both passes (item 4): S2 (M, sha256) vs S0, D1 vs D0"
C55 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 292 | contains "dataset_summary entries compared: 55; differing leaves 0 over 0 paths"
C56 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 431 | contains "== bytediag_AB.out: not run"
C57 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 357 | contains "main comparison: {'DIFFERENT_BYTES_SAME_FIELDS': 55}"
C58 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 358 | contains "dataset_summary entries compared: 55; differing leaves 0 over 0 paths"
C59 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 423 | contains "main comparison: {'DIFFERENT_BYTES_SAME_FIELDS': 55}"
C60 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 424 | contains "dataset_summary entries compared: 55; differing leaves 0 over 0 paths"
C61 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 295 | contains "P3 VERDICT: PASS"
C62 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 67 | contains "123.414"
C63 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 149 | contains "row seconds: n 55, min 0.346, median 0.911, max 65.553, sum 115.8"
C64 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 104 | contains "63.3"
C65 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 170 | contains "row seconds: n 55, min 0.370, median 0.835, max 10.995, sum 55.7"
C66 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 68 | contains "python 3.9.23; numpy 1.23.4"
C67 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 151 | contains "anchor_81_adapter.py sha256 96e58bc6dfe763e1cc7248b102b98a2611af11a254264979bab3958139b60076"
C68 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 173 | contains "anchor_backward_velocity_adapter.py sha256 d1f1f2fb269384ff6dd8eec9b7f577f984f62192f5cb98ea663c61f103b3d7b7"
C69 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 71 | contains "Matplotlib is building the font cache"
C70 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 211 | contains "changed D us-ma-boston/9.12.1817 1796468414952853627 1796471811867835125 -> 1796471950498834370 1796471950498834370"
C71 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 133 | contains "fdseen: 0 distinct"
C72 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r8_243_console.txt | 57 | contains "MPLCONFIGDIR"
C73 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r17_243_console.txt | 41 | contains "cl968_rehearsal/out_h0_a/.runtime/mpl/fontlist-v390.json"
C74 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r17_243_console.txt | 42 | contains "cl968_rehearsal/out_h0_b/.runtime/mpl/fontlist-v390.json"
C75 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r17_243_console.txt | 31 | contains "2026-10-16 19:38:21.102787049 +0800 fontlist-v390.json"
C76 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r17_243_console.txt | 44 | contains "== matplotlib-* directly under /tmp, any time: 0"
C77 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 17 | contains "GPU process not in job tree"
C78 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 18 | contains "GPU process not in job tree"
C79 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 433 | contains "1426623636"
C80 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 434 | contains "224799773"
C81 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 436 | contains "703143"
C82 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 38 | contains "rehearsal overrides: SEED_A=0 SEED_B=0 MAPROOT_B_OVERRIDE=''"
C83 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\scan_session_07.txt | 61 | contains "052 2026-12-05T11:59:52.939Z PowerShell"
C84 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r15_243_console.txt | 32 | contains "job pid 1646852 launched 2026-12-05 19:56:45 +0800"
C85 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\make_r15_01.txt | 11 | contains "24dae93deda301996e336871524f6b050c057f74acb92ef5ff8c593c02fe2b0f  r15_243_launch.sh"
C86 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\make_r15_01.txt | 89a3496c5baad52f4f119aedd2a1f5ab74d82e3cd0ba53f22c9ba2f970b8310e
C87 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\5905_10.4.42.243\meta.json | 5 | contains "24dae93deda301996e336871524f6b050c057f74acb92ef5ff8c593c02fe2b0f"
C88 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\5906_10.4.42.243\meta.json | 5 | contains "3c389124abe880e7094e29fa37996794dee28789d7333250f64ab208d5ad5cba"
C89 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\5907_10.4.42.243\meta.json | 5 | contains "ce493418a0f4a66aff4069178ca660c81ffe46e1bc31b3838dbc64a71953c0c8"
C90 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\scan_rec_tokens_06.txt | 8 | contains "files: 6, failures: 0"
C91 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\scan_deny_s06_01.txt | 2b48354d4294eac804ebf9db07255a00467c8d0d03a09be2718372fa87c95b48
C92 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\scan_deny_s06_02.txt | 4540f10a565793586331eb4c6b5a4b5047cd4994628c654934dd7e589f0d9997
C93 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\scan_deny_s06_03.txt | 6c1fccaa474ed3d92a65d06cc6e4a48f22796c969903820eca135ef7fa7aeb5e
C94 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 147 | contains "STUB_NOT_REGISTERED"
C95 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\scan_session_07.txt | 03fc2ca6c20b16b88715987b82f188cde17dd12801872365ed2653b9c81582db
C96 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\scan_session_07.txt | 6 | contains "tool calls from the marker: 67"
C97 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\s06_job.sh | fa669d8a78ec8118288d24b7e1434ef38afa46caae5d7fdd6f8c7b6515bd2d99
C98 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\s06_treesnap.py | d6de24e771e46e9aca5f74cb41edfb9f1dc497bfc2996a555187cbd4bbfc9b12
C99 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\s06_treecmp.py | f443989a759cd7fa71cc559f1ce4b974f0ff03b3ffe2d069dca2500534c5d46f
C100 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\s06_pcheck.py | 0153ae126a290c6bbb4cc7c192d21581c51c3020367775a3cf15d499b1ffa17d
C101 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\r15_243_launch.sh | 24dae93deda301996e336871524f6b050c057f74acb92ef5ff8c593c02fe2b0f
C102 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\make_r15_script.py | bbe97d7676c6b76283bba4c8a14feb29c493573c6e8cf2058eac56ae68bef350
C103 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\r15_243_launch.sh.in | 482ad0a4c7f6861cd99829301be4272736d94ac67c80ca5b7cf6d178728970b6
C104 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\r15_fixed_sums.txt | 805be7344d34d935a00ab3b595e8fa8f22860bde43dfd552767ac41d33e3162a
C105 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\r16_243_status.sh | 3c389124abe880e7094e29fa37996794dee28789d7333250f64ab208d5ad5cba
C106 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\r17_243_mplcache.sh | ce493418a0f4a66aff4069178ca660c81ffe46e1bc31b3838dbc64a71953c0c8
C107 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\rehearse_s06_wsl.sh | 11fada4333d6fcd873d2086686f8d28275a4f2cc07b6f94a49fbacef59847dae
C108 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\rehearse_s06_inputs\anchor_81_adapter.py | 1 | contains "STAND-IN for the CL968 s06 local rehearsal only"
C109 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\rehearse_s06_inputs\production_entry.py | 550cc8e04d627ceba7c83a1890421a7f3253fcaa342da9d2057679868637bfae
C110 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r15_243_console.txt | e04325682dfaf396d1666852df97af518499e2a3dc7160b3f2e309a529b40624
C111 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | e13531b47f216ebe6b4bac3aeccf2b2902cf597091372202dbbf53e5c56d85aa
C112 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r17_243_console.txt | d352343cf33d186ccd83df9eace86a34648d407c2506c900e38371c9efa6f3bd
C113 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_s06_wsl_f1.txt | 7dc74120b1bc2f319c1fd76f7cc90c6a36c5d78d436d9b848c1ea1d6fb599f59
C114 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\scan_rec_tokens_06.txt | 68926fcb46088cf605eaa1e7c291673d6b88fe897fdad36abab96ac5c1f53d40
N01 | nocode | 执行方的读数出处、申报与工作记录；不是对代码行为的断言
N02 | nocode | 判定与停下的位置；不是对代码行为的断言
N03 | nocode | 由读数推出的读法与对 7b 的影响，标为推断或未查
```
