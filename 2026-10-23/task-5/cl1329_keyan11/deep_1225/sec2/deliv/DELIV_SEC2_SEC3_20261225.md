# 给主线总表（二）（经统筹）：DenseTNT 对不上的原因查明（我读错了账本）；在评分绑定的账本上重跑乙、丙，核对通过；乙补两个数（事后描述）

Tier 1 - 若这里有错，丢的是主线总表（二）对 DenseTNT 乙、丙几格和乙补两个数的一次判读；都可在 241 已存的记录与账本上重算，不读标签，不重跑推理 [N01]。
Action: none

科研（11），Claude Code，写于 2026-12-25 22:20，台北时间。依据：主线总表（二）的便条 7d7475b5，即您转来的那一版 [C01][C108]；统筹排期，第二节先做、第三节接着做、DenseTNT 那格等第二节有结论 [C02][C03][C04]。全部只读：没读真值、标签、标注，没重跑推理 [C05][N03]。本轮没用工作流和多代理 [N02]。

## 一、结论

1. **原因已查明：不是同一份账本。** DenseTNT 首读评分绑定的是 B 账本 `/home/thsxw/womd_recv_v1/densetnt_b_cl1308`；我上次做深的乙、丙和只读诊断读的是 CL1156 那份流 `/home/thsxw/womd_recv_v1/densetnt`。三颗的摘要都不同（第二节第 1 条）。错在我用的流入口：`r9_input.py` 第 127 行按模型名取目录，DenseTNT 落到 CL1156 那份；首读评分不走这个入口，走桥接绑定（第 2 条）[C30][C40]。
2. **停止条件不成立。** 记录里的误差是在 B 流的轨迹上算的；B 流是 B1 那次模型前向输出每行截出的前 30 帧（第 2 条）。没有停，没有改任何东西 [N04]。
3. **在 B 账本上重跑了乙与丙的两种搬运，核对照原样，全部通过。** 乙的上界核对、与记录上界的对照、丙的“共同最优不超过分开最优”，8 块违反都是 0；合并的单位核对 ok。便条的性质在三颗全部动作的全部模式对上成立，复制轨迹的必败例 8 块都报出 [C50][C51][C52][C53]。上次在 CL1156 流上，这几项是 8 块都违反、单位核对不过 [C58][C59]。
4. **上次 DenseTNT 的乙、丙两种搬运和只读诊断都用的 CL1156 那份，以本次为准。** 模型响应表的 DenseTNT 格没用记录的误差，但它描述的也是 CL1156 那份，不是评分绑定的账本（第 6 条清单）。
5. **乙补两个数：** NDPNet、AutoBot、Wayformer 见第四节；DenseTNT 那格在受限文件里（第三节）。都是“事后描述，非登记结果” [C06]。

## 二、第二节逐条

### 1. 是不是同一份账本：不同

| 颗 | 首读评分绑定的预测账本（B4 收尾的 payload） | 上次读的流（CL1156 manifest 的 stream_sha256） |
|---|---|---|
| 20261006 | b03f63cf… [C11] | 0b6793ba… [C16] |
| 20261007 | c0100788… [C12] | 35759b9c… [C17] |
| 20261008 | 4a889a44… [C13] | 64e08bac… [C18] |

全摘要在 claims 里。绑定链：三颗 `seed.json` 的 binding 都是 ac3b9dd9… [C07][C08][C09]，等于首读 `bound` 文件的 facts.241.configuration [C10]；这个配置的 ledgers 取自 B4 收尾（`pair24.py` 第 138 行）[C14]；收尾的身份 833462ae… 写在 `activation24.py` 第 15 行 [C15]；241 上收尾文件 c2804f06… 的正文身份我核过等于 833462ae… [C19]，三颗 ledgers 的 payload 就是上表左列 [C11][C12][C13]。B 账本三颗 manifest 记的 stream_sha256 都等于 payload，manifest、index、footer 的摘要都等于收尾里绑定的 [C20][C21][C22][C90]。

整文件摘要没用上：我起的两个整文件 sha256 任务读得太慢，到交付时还在第一个文件（第五节）。代替的核对是逐窗的：B 流每一窗读取时都核了该窗字节的摘要，各窗摘要来自 index 文件，index 文件的摘要等于收尾里绑定的 index_sha，8 块合起来读了三颗全部 5,858 窗 [C23][C24][C50]。

### 2. 各存的是哪个量（文件与行号）

- **写账本：**
  - B1：`b12.py`（241 上 KIT24 绑定的那份，77782cd9… [C25]；我本机继承的 cl1306_keyan10 那份是 59eb53ab…，不是这一版，没用）第 60 行模型前向 `xy,p=path.predict(...)`，第 62 行要求 (6,60,2)，第 64 行转成 float64，第 96 行整行写出：序号、最高分模式、6 个模式 × 60 帧的 xy、6 个分数、键摘要 [C26][C27][C28][C29]。
  - B3：`b3.py`（bbbc584f…，KIT24 绑定 [C31][C92]）第 36 行解出这 720 个数，第 47 行每个模式取前 480 字节即前 30 帧 xy，再接 6 个分数，第 50 行写进 B 流，每行 2,933 字节 [C32][C33][C34]。`bridge/transfer.py`（c6f495a0… [C94][C95]）第 194 行落盘，第 180–181 行 manifest 记 stream_sha256 与 row_bytes=2933 [C35][C93][C36]。
  - 所以存进 B 流的是：B1 那次模型前向输出的 6 个模式（原序）的前 30 帧 xy，加 6 个分数。
- **评分：**
  - `main_candidate_CL1318.py`（76f42e62… [C37][C96]）第 93 行 DenseTNT 走桥接绑定 `dense.real_stream(cfg,seed)`，第 96 行要求账本条目的 payload 等于绑定，第 98 行全文件扫描 [C38][C39][C40]。`bridge/reader.py`（8f2c53e7… [C41][C97]）第 156 行要求授予条目等于配置里的 ledgers 条目，第 95 行要求 manifest 的 stream_sha256 等于 payload [C42][C43]。
  - `reader_r2.py`（520f92d4… [C44][C98]）第 140 行把各行的 (6,30,2) 轨迹叠起来，第 143 行逐模式误差 = 与真值逐帧欧氏距离的 30 帧均值 × 1000，第 172 行存为 mode_ade；第 142 行动作误差取最高分模式，第 175 行存为 action_ade [C45][C46][C47][C99][C48]。
  - `main_candidate_CL1318.py` 第 131 行用逐帧 hypot 与 fsum 另算一遍，第 134–135 行要求逐模式误差、动作误差、最小值三者都相等 [C49][C100]。
  - 所以评分拿去算逐模式误差的，就是 B 流里存的那 6 条 30 帧轨迹。
- **我上次读的：** `r9_input.py`（f1f19dbf…，与首读同一份 [C87][C91]）第 126–127 行 `real_stream` 按模型名取 `/home/thsxw/womd_recv_v1/densetnt` [C30]；`deep_02.py` 第 638 行、`deep_diag_01.py` 第 121 行、`resp_dt.py` 第 98 行都调它 [C55][C56][C57]。

### 3. 评分绑定的那一份还在：在，已重跑

- 位置：241 `/home/thsxw/womd_recv_v1/densetnt_b_cl1308`，三颗各 9,676,711,982 字节 [C20][C89]。
- 程序 `deep_dt_b_02.py`（dfe7f157… [C60]）：原样调用做深 `deep_02.py`（72d391a8…）的乙、丙计算（led_part、merge_part），只把 DenseTNT 的读取换成 B 账本；读前核收尾身份、manifest、index、footer、大小、来源 attempt [C61]；同一遍里按便条的性质逐动作数：每个动作 15 个模式对，误差之差超过两条轨迹 30 帧平均距离加 0.001 mm 算一次违反 [C62][C102]；必败例是每块第一个误差差距大于容差的动作，把差距最大的那对里一条轨迹复制成另一条，违反数须上升 [C63]；读取守卫拒开 CL1156 的流目录 [C64]。
- 运行（真实执行）：241，20:54:52 起，21:29:56 止，35.1 分钟；8 块逐窗部分各约 1,066–1,080 秒 [C103][C65][C66]。本机自检 19/19，241 上同 [C67][C104]。
- 结果（都是核对项，不是 DenseTNT 的数）：
  - 乙与丙：8 块与记录上界的对照不符 0、代表集上界违反 0、共同最优高于分开最优 0 [C50]；合并 5,858 窗，单位核对 ok [C51]。
  - 便条的性质：三颗全部窗、全部动作、全部模式对违反 0；流里最高分模式与记录 top1 不同 0；记录 action_ade 与 mode_ade[top1] 不等 0；必败例 8 块都报出。这四条同时成立才打出 `PROPSUM checks passed` [C52][C53][C101]。
  - 打开记录：每块 35 个，带真值字样的路径 0，CL1156 0 [C54]。
- 留在 241 的 0600 文件（内容我没打开）：`merge_densetnt.txt` 27,655 字节 36c17c7e…；`prop_all.json` 674 字节 35bc8c02… [C68][C69]；另有 8 个 chunk 与 8 个 prop 分块。

### 4. 同一份账本的定性

不适用：两份不是同一份账本。

### 5. 结论分三种写

- **原因已查明：** 上次的读取走 `r9_input.py` 第 127 行，DenseTNT 落到 CL1156 那份 [C30]；首读评分走 `main_candidate_CL1318.py` 第 93 行与 `bridge/reader.py` 第 156、95 行，绑定 B 账本 [C38][C42][C43]。在 B 账本上，便条的性质成立 [C52]。
- **已排除：**
  1. 记录里的误差不是在模型真实输出上算的：排除。评分程序在 B 流轨迹上算（第 2 条），B 流由 B1 模型前向输出截出；B 上性质违反 0 [C52]。
  2. 读取程序挑错 Top-1：上次已排除 [C70]；这次 B 上不同也是 0 [C52]。
  3. 误差只对一部分帧取平均：评分程序对 30 帧取平均 [C46]，B 上性质成立。
  4. B 账本字节与收尾不符：逐窗摘要、index 摘要、manifest 摘要都对上 [C21][C23][C50]。
- **未查到：** CL1156 那份流的内容为什么与 B 流不同（另一次推理，还是存储时的变换）。CL1156 manifest 记的写出程序 script_sha256 718563da… 没找到 [C71]。找过：本机首读代码树副本（`dense_t1_sum\join_supp\code241`）、`T5\cl1306_keyan10\dense`、241 上 `DenseTNT_CL1330_T1`（两层）、`DenseTNT_CL1312_AB`（一层，加 code 递归）、`womd_recv_v1`（一层，只列名）、CL1156 的 `LANDED_CL1156.json` 与三颗 manifest。

### 6. 清单：用过流里轨迹的 DenseTNT 分析（只列名字和文件，不列数）

| 分析 | 流 | 记录的误差 | 程序与所用文件 |
|---|---|---|---|
| 做深第一批 乙（DenseTNT） | CL1156 | 用（action_ade） | `deep_02.py` 第 638 行；流 `densetnt/densetnt_<颗>_first30.bin`；记录 `DenseTNT_CL1330_T1/restricted/<颗>/actions.jsonl` [C55] |
| 做深第一批 丙 位移搬运、路径搬运 | CL1156 | 用 | 同上 |
| 做深只读诊断 | CL1156 | 用（mode_ade、top1、action_ade） | `deep_diag_01.py` 第 121 行；同上两类文件 [C56] |
| 模型响应表 DenseTNT 格 | CL1156 | 没用 | `resp_dt.py` 第 98 行；流 [C57] |
| 本次乙、丙重跑与乙补两个数 | B | 用 | `deep_dt_b_02.py`、`deep_sec3_01.py`；B 流与同一批记录 |
| 首读自己的投影 | B | 同源（评分程序内） | `reader_r2.py` 第 150 行 [C72] |

没用流、只用记录的：做深的甲 4、丁，丙的共同最优、分开最优和照搬 [C73]；尺子表 DenseTNT（`t2_01.py`）；合池带 DenseTNT（`band_dt.py`）。“投影与符号那一行”：我这边的程序里没有以 DenseTNT 流为输入的投影或符号分析（做深的戊只做 NDPNet）[C74]；主线总表那一行用了哪些文件，我没打开主线总表，未查到。

## 三、DenseTNT 的文件

- 三个文件一次取回本机受限文件夹 `deep_1225\sec2\dt_custody\DenseTNT-sec2-r1`（只有本人可读；这个事件文件夹就是一次性的锁，不再取）：`prop_all.json` 674 字节 35bc8c02…、`merge_densetnt.txt` 27,655 字节 36c17c7e…、`s3_sum_densetnt.txt` 2,036 字节 de057f28… [C69][C68][C132]。
- 取回程序 `receive_sec2_dt.py`（b84c354e… [C133]）：先离线生成请求（ae2ef5b0… [C134]），241 上核三个文件的摘要等于各自运行打出的 DT_FILE 行，回传后本机再核摘要与每行开头；ssh 记录 #12235，22:17:12–22:17:13，rc 0，三个摘要都收下 [C135][C136]。内容我没打开。
- 里面是：`prop_all.json` 是便条性质的逐颗计数；`merge_densetnt.txt` 是 B 账本上乙、丙的全部行；`s3_sum_densetnt.txt` 是乙补两个数 DenseTNT 的 8 行，格式同第四节，汇总核对通过 [C226]。上次 `DenseTNT-deep-r1` 里作废的乙（B_ 开头的行）与丙两种搬运的列 [C137]，以本次为准；甲 4、丁、丙的共同最优、分开最优和照搬只用记录，不受影响。

## 四、乙补两个数（事后描述，非登记结果）

定义（照便条）：每窗每颗取位移最大的那个动作，即乙的第二个代表，并列取先出现的；增益 = 不动的误差减它的误差（mm）；不取底的均值与增益为正的占比，窗×颗等权，分母与乙相同 [C06][C80][C107]。性质核对：增益取底后的均值等于乙表代表数为 2 那一行的上界均值；必败例：换成第三个代表，等式不成立 [C81][C105]。

| 模型 | 支持 | 20261006 | 20261007 | 20261008 | 三颗合（窗×颗） |
|---|---|---|---|---|---|
| NDPNet | 可替换窗 | -76.00 mm；34.0%；n=3,247 [C200] | -69.85 mm；37.1%；n=3,247 [C201] | -66.09 mm；35.7%；n=3,247 [C202] | -70.65 mm；35.6%；n=9,741 [C203] |
| NDPNet | 全部窗 | -70.19 mm；36.1%；n=5,858 [C204] | -66.12 mm；38.1%；n=5,858 [C205] | -62.03 mm；37.2%；n=5,858 [C206] | -66.11 mm；37.1%；n=17,574 [C207] |
| AutoBot | 可替换窗 | -30.20 mm；45.9%；n=4,972 [C208] | -42.65 mm；42.5%；n=4,972 [C209] | -16.24 mm；46.3%；n=4,972 [C210] | -29.70 mm；44.9%；n=14,916 [C211] |
| AutoBot | 全部窗 | -27.14 mm；46.3%；n=5,858 [C212] | -43.42 mm；43.2%；n=5,858 [C213] | -13.00 mm；46.7%；n=5,858 [C214] | -27.86 mm；45.4%；n=17,574 [C215] |
| Wayformer | 可替换窗 | -43.08 mm；40.4%；n=3,247 [C216] | -56.12 mm；39.7%；n=3,247 [C217] | -47.72 mm；40.6%；n=3,247 [C218] | -48.97 mm；40.2%；n=9,741 [C219] |
| Wayformer | 全部窗 | -36.28 mm；42.1%；n=5,858 [C220] | -49.91 mm；41.5%；n=5,858 [C221] | -40.71 mm；42.2%；n=5,858 [C222] | -42.30 mm；42.0%；n=17,574 [C223] |

每格：增益不取底的均值；增益为正的窗×颗占比；窗×颗数。性质核对：上面 24 格取底后的均值都等于乙表代表数为 2 那一行 [C224]；换成第三个代表，6 个三颗合的格等式都不成立 [C225]；四个模型的汇总核对都通过 [C226]。

## 五、起止、卡点与披露

- **便条在 21:47 被原地改写，第四节没开做：** 同一个文件名，主线总表（二）21:47 重新过闸，摘要从 7d7475b5 变成 f5477f2b [C108][C109][C110]。新版加了第四节“做强第二批”（六项，四个模型）与 N07，标题和写作时间跟着改了；第二节、第三节两版一字不差，改动都在第 1、5 行与第 42 行以后 [C111][C112][C113][C114][C115]。您转来的是 7d7475b5；它已被覆盖，我从本会话自己的记录里按字节还原了一份，摘要对得上 [C01][C116]。第四节不在您转来的那一版里，我没有开做，等统筹排期、经您转来再做。
- **第三节运行（真实执行）：** 241，21:32:25 起，22:13:26 止，41.0 分钟 [C117][C118]；逐窗部分：NDPNet 21:32:25–21:50:59，AutoBot 21:51:01–21:52:43，Wayformer 21:52:44–22:02:02，DenseTNT 22:02:04–22:13:26 [C119][C120][C121][C122][C123][C124][C125][C126]。28 个分块与 4 个汇总的 rc 都是 0，进程都已退出 [C127][C128][C129]。程序 `deep_sec3_01.py` [C80]，启动脚本 `sec2_s3_run_02.sh` [C85]；本机自检 22/22，241 上同 [C130][C131]。
- **卡点 1：** 第一版 `deep_dt_b_01.py` 在 241 上核到 20261007 停了：我把来源 attempt 写成三颗同一个，过严，是我自己的核对写错了，不是账本的问题；什么都没启动。第二版按 B3 收件记录改成逐颗的 attempt，换新输出目录重跑 [C75][C76]。
- **卡点 2：** 本机 ssh 包装器两次在建日志编号目录时撞上别的会话（同一编号已存在），在连 241 之前就退出，没有发出任何命令；各重试一次 [N05]。
- **整文件摘要任务（我起的，没停）：** 20:45 起了两个整文件 sha256 任务，其中一个是重复的：我写的停止脚本带了被禁止的词，被扫描拒绝，我没有绕过这条规则 [N06]。它们算的是 CL1156 那份流（`womd_recv_v1/densetnt`）三个文件的整文件摘要，两个读得很慢：21:28 时第一个文件读到 111,607,808 / 9,676,711,982 字节 [C79]；21:09 把它们和父进程改成空闲 I/O 级 [C82][C106]；22:18 两个都还在，已跑 1 小时 33 分，仍在第一个文件，读到 520,945,664 字节 [C138][C139][C140][C141]。照 22:18 的读速估（估算，不是实测），三个文件读完要三天以上。结论不靠它们（第 1 条的逐窗核对）。要停它们需要发信号，我的脚本按规则不能写；请负责人定：由您停（PID 2406238 与父 2406098，2406490 与父 2406487），或留着让它跑完。
- **进度读数打过 DenseTNT 分块的行数：** 第二节重跑时，进度脚本两次打出 B 账本 DenseTNT 各分块文件已写的行数，也就是已处理的窗数 [C142][C143]。这不是 DenseTNT 的数值，但不在“摘要和字节数”之内，如实报。第三节 DenseTNT 部分的读数只打程序状态行（自检、打开记录、完成、汇总核对）和文件名、字节、摘要，其余行换成字节数。
- **范围披露（一句）：** 这次另开过的点名范围是：241 上 `womd_recv_v1` 一层只列名、`DenseTNT_CL1312_AB` 的 `b12.py` 一个代码文件（取回本机核摘要），本机 `cl1329_keyan11` 自己的子目录做过一次文件名检索；还原便条时在本会话自己的记录里找了便条的第一行；都属本任务目录、首读绑定的代码或我自己的记录。
- **本机继承的 `b12.py` 与绑定的不是同一版**（差 3 行观察钩子），第 2 条的行号用的是绑定那一版的本机副本 [C25][C83]。
- **241 上 `/home/thsxw/cl1329_deep_1225` 留着，没删** [C88]。

## 六、文件

| 用途 | 文件 | 摘要 |
|---|---|---|
| B 账本上的乙、丙与性质 | `deep_1225\sec2\deep_dt_b_02.py` | dfe7f157… [C60] |
| 乙补两个数 | `deep_1225\sec2\deep_sec3_01.py` | 9984a9fc… [C80] |
| 241 放置与启动 | `sec2\sec2_dtb_run_02.sh`、`sec2\sec2_s3_run_02.sh` | c1da7eb0…、11365e03… [C84][C85] |
| 241 读回 | `sec2\sec2_dtb_admin_read_call01.txt`、`sec2\sec2_s3_read_call*.txt` | [C86] |
| 绑定那一版 B1 写出程序（本机副本） | `sec2\code241_b12\b12.py` | 77782cd9… [C25] |
| 取回程序 | `sec2\dt_custody\receive_sec2_dt.py` | b84c354e… [C133] |
| 您转来的便条（按字节还原） | `sec2\deliv\NOTE_FOLLOWUP_7d7475b5_rebuilt.md`，还原程序 `sec2\deliv\rebuild_note_v3_01.py` | 7d7475b5… [C01][C116] |

```claims
C01 | sha | T5\cl1329_keyan11\deep_1225\sec2\deliv\NOTE_FOLLOWUP_7d7475b5_rebuilt.md | 7d7475b55d0bf87f47b87bdf04c3b40b6867287cd0576c6ca7efb9b25b52949e
C02 | sha | T5\cl1329_keyan11\ORDER_TONGCHOU_DEEPEN_FOLLOWUP_20261225.md | fa96a386942ab3a85bf0185a729e21711a28b9502bb227bba2baafcb4565148e
C03 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_DEEPEN_FOLLOWUP_20261225.md | 6 | contains "第二节（DenseTNT 记录误差与流轨迹对不上）现在就做，排在你手上其余各项之前。只读，不读标签，不重跑推理。"
C04 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_DEEPEN_FOLLOWUP_20261225.md | 7 | contains "第三节（乙补两个数）接着做；DenseTNT 那一格等第 1 件有结论。"
C05 | line | T5\cl1329_keyan11\deep_1225\sec2\deliv\NOTE_FOLLOWUP_7d7475b5_rebuilt.md | 31 | contains "约束：不读真值、标签、标注；不重跑模型推理"
C06 | line | T5\cl1329_keyan11\deep_1225\sec2\deliv\NOTE_FOLLOWUP_7d7475b5_rebuilt.md | 40 | contains "标“事后描述，非登记结果”"
C07 | output | T5\cl1329_keyan11\deep_1225\sec2\sec2_survey_01_call01.txt | regex ^ +K \$\.binding hex ac3b9dd9cece469186b69db9de65cc80fccdeea085e8baf12573ebc0e66c2226$ | exactly 3
C08 | output | T5\cl1329_keyan11\deep_1225\sec2\sec2_survey_01_call01.txt | regex ^JSON /home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1/restricted/2026100[678]/seed\.json sha256  | exactly 3
C09 | line | T5\cl1329_keyan11\deep_1225\sec2\sec2_survey_02_call01.txt | 160 | contains "FILE /home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1/bound json bytes 16485 sha256 05d2f50725a25bd6b0b237fd6e065f33ff3cc11c0dc0a048d14e13b424bc30c6"
C10 | line | T5\cl1329_keyan11\deep_1225\sec2\sec2_survey_02_call01.txt | 278 | contains "K $.facts.241.configuration hex ac3b9dd9cece469186b69db9de65cc80fccdeea085e8baf12573ebc0e66c2226"
C11 | line | T5\cl1329_keyan11\deep_1225\sec2\sec2_survey_02_call01.txt | 1782 | contains "K $.body.ledgers.20261006.payload hex b03f63cfe0be3b39689dbdeead8d574a65089ac9be8585b62a367c4f4c576d56"
C12 | line | T5\cl1329_keyan11\deep_1225\sec2\sec2_survey_02_call01.txt | 1791 | contains "K $.body.ledgers.20261007.payload hex c010078825e1fbf20dc34d29d07656f54eff19ee3c50c9013aeb5165768bb5fc"
C13 | line | T5\cl1329_keyan11\deep_1225\sec2\sec2_survey_02_call01.txt | 1800 | contains "K $.body.ledgers.20261008.payload hex 4a889a44c431b4e6dcd58657d8b6271f867b9b012efe6f625631cdc54edaacb1"
C14 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\pair24.py | 138 | contains "ledgers=close['ledgers'])"
C15 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\activation24.py | 15 | contains "CLOSE='833462aeed08591729e5c69e9acf24d4f847643a73173f5273595022002e3a44'"
C16 | line | T5\cl1329_keyan11\deep_1225\sec2\sec2_survey_01_call01.txt | 2381 | contains "K $.stream_sha256 hex 0b6793ba148d5e2427f713808c79aa84b73b4925d79c6be031c4ccbd14a7677d"
C17 | line | T5\cl1329_keyan11\deep_1225\sec2\sec2_survey_01_call01.txt | 2467 | contains "K $.stream_sha256 hex 35759b9cf8cd0a778278e41904bc58745686f57100cd3c38b45c2b6dced64f52"
C18 | line | T5\cl1329_keyan11\deep_1225\sec2\sec2_survey_01_call01.txt | 2553 | contains "K $.stream_sha256 hex 64e08baca44f15a277f37473fde84d9ed116755d5fbf7fbc5a95fdfec32c40e9"
C19 | line | T5\cl1329_keyan11\deep_1225\sec2\sec2_dtb_run_02_call02.txt | 13 | contains "BIND close_file c2804f067504e5df5472bc87fc8d2aeed1e9551038a8a0257b1e645f9643aae5 close_ident 833462aeed08591729e5c69e9acf24d4f847643a73173f5273595022002e3a44"
C20 | output | T5\cl1329_keyan11\deep_1225\sec2\sec2_look_03_call01.txt | regex ^-rw------- +1 thsxw users 9676711982 Dec 18 [0-9:]+ densetnt_2026100[678]_first30\.bin$ | exactly 3
C21 | output | T5\cl1329_keyan11\deep_1225\sec2\sec2_dtb_run_02_call02.txt | regex ^BIND seed 2026100[678] payload [0-9a-f]{64} manifest [0-9a-f]{64} index [0-9a-f]{64} footer [0-9a-f]{64}  | exactly 3
C22 | line | T5\cl1329_keyan11\deep_1225\sec2\deep_dt_b_02.py | 178 | contains "need(meta['stream_sha256'] == e['payload'] and meta['index_sha256'] == e['index_sha']"
C23 | line | T5\cl1329_keyan11\deep_1225\sec2\deep_dt_b_02.py | 186 | contains "need(sha(ib) == e['index_sha'], 'B window index digest')"
C24 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\r9_input.py | 92 | contains "need(sha(b)==pin and key_hash(m,self.seed,self.name,self.checkpoint,start)==key,'window identity')"
C25 | sha | T5\cl1329_keyan11\deep_1225\sec2\code241_b12\b12.py | 77782cd9c89bc153ab6e7001336997184daa9f86c966315fb1a6b7dc45992411
C26 | line | T5\cl1329_keyan11\deep_1225\sec2\code241_b12\b12.py | 60 | contains "xy,p=path.predict(model,item,'cuda:0')"
C27 | line | T5\cl1329_keyan11\deep_1225\sec2\code241_b12\b12.py | 62 | contains "ok(xy.shape==(6,60,2) and p.shape==(6,))"
C28 | line | T5\cl1329_keyan11\deep_1225\sec2\code241_b12\b12.py | 64 | contains "x=np.ascontiguousarray(xy,dtype='<f8');s=np.ascontiguousarray(p,dtype='<f8')"
C29 | line | T5\cl1329_keyan11\deep_1225\sec2\code241_b12\b12.py | 96 | contains "rawrow=struct.pack('<IB',k+count,best)+x.tobytes()+p.tobytes()+identity(seed,r,key,roster,o,a)"
C30 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\r9_input.py | 127 | contains "root=BASE/name.lower()"
C31 | line | T5\cl1329_keyan11\deep_1225\sec2\sec2_survey_01_call01.txt | 158 | contains "K $.code/cl1306_keyan10/dense/b3.py hex bbbc584f310ec84c2f025b97e9f5d1b8d4a40c9bb3b30f402e211c5a734d0878"
C32 | line | T5\cl1306_keyan10\dense\b3.py | 36 | contains "paths=struct.unpack_from('<720d',z,5)"
C33 | line | T5\cl1306_keyan10\dense\b3.py | 47 | contains "part=z[:5]+b''.join(z[5+960*j:485+960*j] for j in range(6))+z[5765:5813]"
C34 | line | T5\cl1306_keyan10\dense\b3.py | 50 | contains "check(receiver.write(part)==2933)"
C35 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\bridge\transfer.py | 194 | contains "self.wire=create(self.root,self.file,channel.payload_until_boundary(),SIZE)"
C36 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\bridge\transfer.py | 181 | contains "row_bytes=2933"
C37 | line | T5\cl1329_keyan11\deep_1225\sec2\sec2_survey_01_call01.txt | 208 | contains "main_candidate_CL1318.py hex 76f42e625658c69535c9ed8fdc28584e843221fd9e3da1945c3e0dffd8e36968"
C38 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main_candidate_CL1318.py | 93 | contains "db,pin=dense.real_stream(cfg,seed) if name=="
C39 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main_candidate_CL1318.py | 96 | contains "==pin and b["
C40 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main_candidate_CL1318.py | 98 | contains "summary=db.scan(roster,True,pin)"
C41 | line | T5\cl1329_keyan11\deep_1225\sec2\sec2_survey_01_call01.txt | 196 | contains "K $.bridge/reader.py hex 8f2c53e73df5139130c93025d1262664d3deb7ce97e4af0fe7d2b322f74a08c8"
C42 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\bridge\reader.py | 156 | contains "need(g['bound_entry']==cfg['ledgers'][str(s)]"
C43 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\bridge\reader.py | 95 | contains "meta['stream_sha256']==g['payload']"
C44 | line | T5\cl1329_keyan11\deep_1225\sec2\sec2_survey_01_call01.txt | 203 | contains "reader_r2.py hex 520f92d4f31bf653d0872ed0b2630c73815e634de444cbfebb7ae8f64d48ca5e"
C45 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 140 | contains "XY28 = np.stack([x[1] for x in rows])"
C46 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 143 | contains "M28 = (1000 * np.linalg.norm(XY28 - gt, axis=3).mean(axis=2)).tolist()"
C47 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 172 | contains "mode_ade=M28 if M28 is not None"
C48 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 175 | contains "=ade+order"
C49 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main_candidate_CL1318.py | 131 | contains "j=[math.fsum(map(math.hypot,dx.tolist(),dy.tolist()))*1000/30"
C50 | output | T5\cl1329_keyan11\deep_1225\sec2\sec2_dtb_admin_read_call01.txt | regex ^LED DenseTNT chunk [0-7]/8 windows=73[23] H_mismatch=0 bound_violations=0 common_gt_separate=0 seconds= | exactly 8
C51 | output | T5\cl1329_keyan11\deep_1225\sec2\sec2_dtb_admin_read_call01.txt | regex ^MERGE DenseTNT windows=5858 bound_violations=0 common_gt_separate=0 unit=ok$ | exactly 1
C52 | output | T5\cl1329_keyan11\deep_1225\sec2\sec2_dtb_admin_read_call01.txt | regex ^PROPSUM checks passed$ | exactly 1
C53 | line | T5\cl1329_keyan11\deep_1225\sec2\deep_dt_b_02.py | 277 | contains "ok = all(t['windows'] == NWIN and t['pairs_viol'] == 0 and t['topdiff'] == 0 and t['selfcons'] == 0"
C54 | output | T5\cl1329_keyan11\deep_1225\sec2\sec2_dtb_admin_read_call01.txt | regex ^OPEN_CHECK opened=35 truth_word_paths=0 cl1156=0$ | exactly 8
C55 | line | T5\cl1329_keyan11\deep_1225\deep_02.py | 638 | contains "st, pin = A.real_stream(model, int(seed))"
C56 | line | T5\cl1329_keyan11\deep_1225\deep_diag_01.py | 121 | contains "st, _ = A.real_stream(model, int(seed))"
C57 | line | T5\cl1329_keyan11\resp\resp_dt.py | 98 | contains "st, pin = A.real_stream('DenseTNT', seed)"
C58 | output | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | regex ^LED DenseTNT .* bound_violations=[1-9] | exactly 8
C59 | output | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | regex ^MERGE DenseTNT .* unit=FAIL$ | exactly 1
C60 | sha | T5\cl1329_keyan11\deep_1225\sec2\deep_dt_b_02.py | dfe7f157843669b41efb597f7c6b2c2df845192d7f849d98495034a1c76aeaf9
C61 | line | T5\cl1329_keyan11\deep_1225\sec2\deep_dt_b_02.py | 181 | contains "meta['source']['attempt'] == B1_ATTEMPT[seed]"
C62 | line | T5\cl1329_keyan11\deep_1225\sec2\deep_dt_b_02.py | 107 | contains "dist = 1000.0 * np.sqrt(((xy[:, None] - xy[None]) ** 2).sum(-1)).mean(-1)"
C63 | line | T5\cl1329_keyan11\deep_1225\sec2\deep_dt_b_02.py | 122 | contains "xy2[p] = xy2[q]"
C64 | line | T5\cl1329_keyan11\deep_1225\sec2\deep_dt_b_02.py | 309 | contains "raise PermissionError('guard refused the CL1156 stream folder')"
C65 | line | T5\cl1329_keyan11\deep_1225\sec2\times_dtb02_run01.txt | 5 | contains "2026-12-25 21:29:56  +35.1 min"
C66 | output | T5\cl1329_keyan11\deep_1225\sec2\sec2_dtb_admin_read_call01.txt | regex ^LED DenseTNT chunk .* seconds=10[6-8][0-9]\.[0-9]$ | exactly 8
C67 | line | T5\cl1329_keyan11\deep_1225\sec2\selftest_dt_b_02_run01.txt | 2 | contains "SELFTEST 19/19 PASS"
C68 | output | T5\cl1329_keyan11\deep_1225\sec2\sec2_dtb_admin_read_call01.txt | regex ^DT_FILE merge_densetnt 27655 36c17c7e6ec99f1d8db0688020a267d3e2fd82a2f6bf0928f3ba2aea01d20f77$ | exactly 1
C69 | output | T5\cl1329_keyan11\deep_1225\sec2\sec2_dtb_admin_read_call01.txt | regex ^DT_FILE prop_all\.json 674 35bc8c0254e2988db1338d8a41a7297d41327766b15493e332e17cf7ac1a07e5$ | exactly 1
C70 | output | T5\cl1329_keyan11\deep_1225\l241\diag_read_01_call04.txt | regex ^DIAG DenseTNT 2026100[678] [a-z]+ .* topdiff=0  | exactly 6
C71 | line | T5\cl1329_keyan11\deep_1225\sec2\sec2_survey_01_call01.txt | 2423 | contains "K $.script_sha256 hex 718563da9cc197675aedbd3898a53fd7a409fcc2d3ecaced38a6ea15aa8cbd32"
C72 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 150 | contains "paths.append((xy[top] - origin) @ rot)"
C73 | line | T5\cl1329_keyan11\deep_1225\deliv\DELIV_DEEPEN_B1_20261225_r2.md | 19 | contains "只用记录的几项（甲 4、丁，丙的共同最优、分开最优和照搬）算完"
C74 | line | T5\cl1329_keyan11\deep_1225\deep_02.py | 44 | contains "NDPNet, per seed: valued windows"
C75 | line | T5\cl1329_keyan11\deep_1225\sec2\sec2_dtb_run_01_call01.txt | 15 | contains "STOP B source anchor"
C76 | line | T5\cl1329_keyan11\deep_1225\sec2\deep_dt_b_02.py | 57 | contains "B1_ATTEMPT = {'20261006': 'DT-B1-CL1307-a01', '20261007': 'DT-B1-CL1322-07-a01', '20261008': 'DT-B1-CL1322-08-a01'}"
C79 | line | T5\cl1329_keyan11\deep_1225\sec2\sec2_progress_01_call02.txt | 26 | contains "HASH 2406238 /home/thsxw/womd_recv_v1/densetnt/densetnt_20261006_first30.bin pos 111607808 size 9676711982"
C80 | sha | T5\cl1329_keyan11\deep_1225\sec2\deep_sec3_01.py | 9984a9fc30ce909ab363a919a20043e864d76606517c01b279264ed8bd97cf56
C81 | line | T5\cl1329_keyan11\deep_1225\sec2\deep_sec3_01.py | 184 | contains "eq = abs(fl - t) <= 1e-9 * max(1.0, abs(t))"
C82 | line | T5\cl1329_keyan11\deep_1225\sec2\sec2_hash_idle_01_call01.txt | 3 | contains "IDLE 2406238 idle"
C83 | line | T5\cl1329_keyan11\deep_1225\sec2\sec2_survey_01_call01.txt | 157 | contains "K $.code/cl1306_keyan10/dense/b12.py hex 77782cd9c89bc153ab6e7001336997184daa9f86c966315fb1a6b7dc45992411"
C84 | sha | T5\cl1329_keyan11\deep_1225\sec2\sec2_dtb_run_02.sh | c1da7eb008f0309352d05df77f5c5b39504a0ea4923694cc78564bef189ee58c
C85 | sha | T5\cl1329_keyan11\deep_1225\sec2\sec2_s3_run_02.sh | 11365e039bb4ea8d330274889545d3f7dbe8c3d52ac90582577c9ae5800fdd77
C86 | sha | T5\cl1329_keyan11\deep_1225\sec2\sec2_dtb_admin_read_call01.txt | 395c645e786b83ac7d8a872d59d924348ec5fa892ed2e33614606326580efe14
C87 | sha | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\r9_input.py | f1f19dbf0a33db89cd7f1d5eeb80161b122938149b7c5f2b7e4d281552782bb1
C88 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_DEEPEN_FOLLOWUP_20261225.md | 11 | contains "241 上 /home/thsxw/cl1329_deep_1225 先留着，不删。"
C89 | line | T5\cl1329_keyan11\deep_1225\sec2\deep_dt_b_02.py | 184 | contains "need(path.stat().st_size == SIZE, 'B file size')"
C90 | line | T5\cl1329_keyan11\deep_1225\sec2\sec2_dtb_run_02_call02.txt | 17 | contains "BIND checks passed"
C91 | line | T5\cl1329_keyan11\deep_1225\sec2\sec2_survey_01_call01.txt | 211 | contains "cl1257_main/r9_input.py hex f1f19dbf0a33db89cd7f1d5eeb80161b122938149b7c5f2b7e4d281552782bb1"
C92 | sha | T5\cl1306_keyan10\dense\b3.py | bbbc584f310ec84c2f025b97e9f5d1b8d4a40c9bb3b30f402e211c5a734d0878
C93 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\bridge\transfer.py | 180 | contains "stream_sha256=h,"
C94 | sha | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\bridge\transfer.py | c6f495a0544599765f84f6566cd7a3ea15f15c0362549d9ce944a3e08b9e15d4
C95 | line | T5\cl1329_keyan11\deep_1225\sec2\sec2_survey_01_call01.txt | 201 | contains "K $.bridge/transfer.py hex c6f495a0544599765f84f6566cd7a3ea15f15c0362549d9ce944a3e08b9e15d4"
C96 | sha | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main_candidate_CL1318.py | 76f42e625658c69535c9ed8fdc28584e843221fd9e3da1945c3e0dffd8e36968
C97 | sha | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\bridge\reader.py | 8f2c53e73df5139130c93025d1262664d3deb7ce97e4af0fe7d2b322f74a08c8
C98 | sha | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 520f92d4f31bf653d0872ed0b2630c73815e634de444cbfebb7ae8f64d48ca5e
C99 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 142 | contains "J28 = (1000 * np.linalg.norm(TOP28 - gt, axis=2).mean(axis=1)).tolist()"
C100 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main_candidate_CL1318.py | 135 | contains "math.isclose(p,q,rel_tol=1e-12,abs_tol=1e-8)"
C101 | line | T5\cl1329_keyan11\deep_1225\sec2\deep_dt_b_02.py | 279 | contains "mf = all(m['done'] and m['detected'] for m in must)"
C102 | line | T5\cl1329_keyan11\deep_1225\sec2\deep_dt_b_02.py | 60 | contains "TOL = 1e-3"
C103 | line | T5\cl1329_keyan11\deep_1225\sec2\times_dtb02_run01.txt | 3 | contains "2026-12-25 20:54:52  +0.0 min"
C104 | output | T5\cl1329_keyan11\deep_1225\sec2\sec2_dtb_admin_read_call01.txt | regex ^SELFTEST 19/19 PASS$ | exactly 10
C105 | line | T5\cl1329_keyan11\deep_1225\sec2\deep_sec3_01.py | 188 | contains "mf_bad += int(eq3)"
C106 | line | T5\cl1329_keyan11\deep_1225\sec2\sec2_hash_idle_01_call01.txt | 6 | contains "IDLE 2406490 idle"
C107 | line | T5\cl1329_keyan11\deep_1225\sec2\deep_sec3_01.py | 67 | contains "r2 = reps[1] if len(reps) > 1 else 0"
C108 | line | T5\cl_mainline_deepen_b1_20261225\CLAIMS_NOTE_TO_COORDINATOR_DEEPEN_B1_FOLLOWUP_20261225_3.txt | 2 | contains "draft sha256 after fill: 7d7475b55d0bf87f47b87bdf04c3b40b6867287cd0576c6ca7efb9b25b52949e"
C109 | line | T5\cl_mainline_deepen_b1_20261225\CLAIMS_NOTE_TO_COORDINATOR_DEEPEN_B1_FOLLOWUP_20261225_4.txt | 2 | contains "draft sha256 after fill: f5477f2b73aedddb60a7765789e581199a392db3817383c5a9561b7c361d485d"
C110 | sha | T5\cl_mainline_deepen_b1_20261225\NOTE_TO_COORDINATOR_DEEPEN_B1_FOLLOWUP_20261225.md | f5477f2b73aedddb60a7765789e581199a392db3817383c5a9561b7c361d485d
C111 | output | T5\cl1329_keyan11\deep_1225\sec2\deliv\note_v3_v4_diff_01.txt | regex ^[0-9,]+[acd][0-9,]+$ | exactly 4
C112 | line | T5\cl1329_keyan11\deep_1225\sec2\deliv\note_v3_v4_diff_01.txt | 1 | contains "1c1"
C113 | line | T5\cl1329_keyan11\deep_1225\sec2\deliv\note_v3_v4_diff_01.txt | 5 | contains "5c5"
C114 | line | T5\cl1329_keyan11\deep_1225\sec2\deliv\note_v3_v4_diff_01.txt | 9 | contains "42c42,53"
C115 | line | T5\cl1329_keyan11\deep_1225\sec2\deliv\note_v3_v4_diff_01.txt | 24 | contains "54a66"
C116 | line | T5\cl1329_keyan11\deep_1225\sec2\deliv\rebuild_note_v3_01_run01.txt | 1 | contains "bytes 5346 7d7475b55d0bf87f47b87bdf04c3b40b6867287cd0576c6ca7efb9b25b52949e"
C117 | output | T5\cl1329_keyan11\deep_1225\sec2\times_s3_run01.txt | regex ^start_ns +2026-12-25 21:32:25  \+0\.0 min$ | exactly 1
C118 | output | T5\cl1329_keyan11\deep_1225\sec2\times_s3_run01.txt | regex ^end_ns +2026-12-25 22:13:26  \+41\.0 min$ | exactly 1
C119 | output | T5\cl1329_keyan11\deep_1225\sec2\times_s3_run01.txt | regex ^part_NDPNet_start_ns +2026-12-25 21:32:25  | exactly 1
C120 | output | T5\cl1329_keyan11\deep_1225\sec2\times_s3_run01.txt | regex ^part_NDPNet_end_ns +2026-12-25 21:50:59  | exactly 1
C121 | output | T5\cl1329_keyan11\deep_1225\sec2\times_s3_run01.txt | regex ^part_AutoBot_start_ns +2026-12-25 21:51:01  | exactly 1
C122 | output | T5\cl1329_keyan11\deep_1225\sec2\times_s3_run01.txt | regex ^part_AutoBot_end_ns +2026-12-25 21:52:43  | exactly 1
C123 | output | T5\cl1329_keyan11\deep_1225\sec2\times_s3_run01.txt | regex ^part_Wayformer_start_ns +2026-12-25 21:52:44  | exactly 1
C124 | output | T5\cl1329_keyan11\deep_1225\sec2\times_s3_run01.txt | regex ^part_Wayformer_end_ns +2026-12-25 22:02:02  | exactly 1
C125 | output | T5\cl1329_keyan11\deep_1225\sec2\times_s3_run01.txt | regex ^part_DenseTNT_start_ns +2026-12-25 22:02:04  | exactly 1
C126 | output | T5\cl1329_keyan11\deep_1225\sec2\times_s3_run01.txt | regex ^part_DenseTNT_end_ns +2026-12-25 22:13:26  | exactly 1
C127 | output | T5\cl1329_keyan11\deep_1225\sec2\sec2_s3_read_call11.txt | regex ^RC part_[A-Za-z]+_[0-7]\.rc 0$ | exactly 28
C128 | output | T5\cl1329_keyan11\deep_1225\sec2\sec2_s3_read_call11.txt | regex ^RC sum_[A-Za-z]+\.rc 0$ | exactly 4
C129 | output | T5\cl1329_keyan11\deep_1225\sec2\sec2_s3_read_call11.txt | regex ^RUNNING 0$ | exactly 1
C130 | line | T5\cl1329_keyan11\deep_1225\sec2\selftest_sec3_01_run01.txt | 2 | contains "SELFTEST 22/22 PASS"
C131 | output | T5\cl1329_keyan11\deep_1225\sec2\sec2_s3_read_call11.txt | regex ^SELFTEST 22/22 PASS$ | exactly 12
C132 | output | T5\cl1329_keyan11\deep_1225\sec2\sec2_s3_read_call11.txt | regex ^DT_FILE s3_sum_densetnt 2036 de057f28eb26b3f5124f8127c4715a3e72310c35167279eeac422e7b92a215b0$ | exactly 1
C133 | sha | T5\cl1329_keyan11\deep_1225\sec2\dt_custody\receive_sec2_dt.py | b84c354e6220517dc716840bb13cf1be9e225d07770aa668afab0e61084cbfe8
C134 | line | T5\cl1329_keyan11\deep_1225\sec2\dt_custody\receive_sec2_offline_run01.txt | 1 | contains "ae2ef5b03b00fec654a032b995680bf0246068e051424a09887381acc89b5780"
C135 | output | T5\cl1329_keyan11\deep_1225\sec2\dt_custody\receive_sec2_live_run01.txt | regex "n": 12235, "host": "10\.4\.42\.241", "start": "2026-12-25T22:17:12\+08:00", "end": "2026-12-25T22:17:13\+08:00", "rc": 0, | exactly 1
C136 | output | T5\cl1329_keyan11\deep_1225\sec2\dt_custody\receive_sec2_live_run01.txt | regex "accepted": \["35bc8c0254e2988db1338d8a41a7297d41327766b15493e332e17cf7ac1a07e5", "36c17c7e6ec99f1d8db0688020a267d3e2fd82a2f6bf0928f3ba2aea01d20f77", "de057f28eb26b3f5124f8127c4715a3e72310c35167279eeac422e7b92a215b0"\] | exactly 1
C137 | line | T5\cl1329_keyan11\deep_1225\deliv\DELIV_DEEPEN_B1_20261225_r2.md | 204 | contains "`merge_densetnt.txt` 里 B_ 开头的行（乙）作废；C_PAIR、C_AVG 两类行里位移搬运（dp）、路径搬运（pa）的列不作数"
C138 | output | T5\cl1329_keyan11\deep_1225\sec2\sec2_hash_status_01_call01.txt | regex ^PS 2406238 2406098 [A-Z]+ +01:33:09 IO idle$ | exactly 1
C139 | line | T5\cl1329_keyan11\deep_1225\sec2\sec2_hash_status_01_call01.txt | 3 | contains "HASH 2406238 /home/thsxw/womd_recv_v1/densetnt/densetnt_20261006_first30.bin pos 520945664 size 9676711982"
C140 | output | T5\cl1329_keyan11\deep_1225\sec2\sec2_hash_status_01_call01.txt | regex ^PS 2406490 2406487 [A-Z]+ +01:32:59 IO idle$ | exactly 1
C141 | line | T5\cl1329_keyan11\deep_1225\sec2\sec2_hash_status_01_call01.txt | 6 | contains "COUNT 2"
C142 | line | T5\cl1329_keyan11\deep_1225\sec2\sec2_progress_01.sh | 13 | contains "lines $(wc -l < "
C143 | output | T5\cl1329_keyan11\deep_1225\sec2\sec2_progress_01_call02.txt | regex ^NEW chunk_[0-7]_of_8\.tsv lines [0-9]+ bytes [0-9]+$ | exactly 8
N01 | nocode | 本件的定级：事后描述与只读核对，可在 241 已存记录与账本上重算
N02 | nocode | 本轮工作方式的自述
N03 | nocode | 只读与不读标签的自述，程序的打开记录见第二节第 3 条
N04 | nocode | 停止条件不成立，所以没有停，也没有改任何东西
N05 | nocode | 本机 ssh 包装器建日志编号目录时撞号，在连接之前退出，各重试一次
N06 | nocode | 停止重复摘要任务的脚本被 241 的扫描拒绝，没有运行
C200 | output | T5\cl1329_keyan11\deep_1225\sec2\sec2_s3_read_call11.txt | regex ^S3 NDPNet repl 20261006 n=3247 gain_mean_unfloored=\-75\.99800838391756 share_gain_pos=0\.3403141361256545 floored_mean=42\.65384779790302 table_k2=42\.65384779790302 equal=yes third_floored=26\.8161070804347 third_equal=no | exactly 1
C201 | output | T5\cl1329_keyan11\deep_1225\sec2\sec2_s3_read_call11.txt | regex ^S3 NDPNet repl 20261007 n=3247 gain_mean_unfloored=\-69\.8476050132984 share_gain_pos=0\.3714197720973206 floored_mean=43\.171377321298785 table_k2=43\.171377321298785 equal=yes third_floored=25\.737110562144156 third_equal=no | exactly 1
C202 | output | T5\cl1329_keyan11\deep_1225\sec2\sec2_s3_read_call11.txt | regex ^S3 NDPNet repl 20261008 n=3247 gain_mean_unfloored=\-66\.09044859506476 share_gain_pos=0\.35725284878349245 floored_mean=45\.005570790341466 table_k2=45\.005570790341466 equal=yes third_floored=28\.315533571535717 third_equal=no | exactly 1
C203 | output | T5\cl1329_keyan11\deep_1225\sec2\sec2_s3_read_call11.txt | regex ^S3 NDPNet repl pooled n=9741 gain_mean_unfloored=\-70\.64535399742691 share_gain_pos=0\.35632891900215585 floored_mean=43\.61026530318109 table_k2=43\.61026530318109 equal=yes third_floored=26\.956250404704857 third_equal=no | exactly 1
C204 | output | T5\cl1329_keyan11\deep_1225\sec2\sec2_s3_read_call11.txt | regex ^S3 NDPNet all 20261006 n=5858 gain_mean_unfloored=\-70\.1852486473679 share_gain_pos=0\.3605326049846364 floored_mean=44\.39654992968758 table_k2=44\.39654992968758 equal=yes third_floored=26\.80903647318679 third_equal=no | exactly 1
C205 | output | T5\cl1329_keyan11\deep_1225\sec2\sec2_s3_read_call11.txt | regex ^S3 NDPNet all 20261007 n=5858 gain_mean_unfloored=\-66\.11893047089116 share_gain_pos=0\.3808467053601912 floored_mean=44\.55810941077918 table_k2=44\.55810941077918 equal=yes third_floored=24\.727290501860573 third_equal=no | exactly 1
C206 | output | T5\cl1329_keyan11\deep_1225\sec2\sec2_s3_read_call11.txt | regex ^S3 NDPNet all 20261008 n=5858 gain_mean_unfloored=\-62\.03178897088499 share_gain_pos=0\.37214066234209625 floored_mean=47\.34967852622538 table_k2=47\.34967852622538 equal=yes third_floored=26\.99080680870889 third_equal=no | exactly 1
C207 | output | T5\cl1329_keyan11\deep_1225\sec2\sec2_s3_read_call11.txt | regex ^S3 NDPNet all pooled n=17574 gain_mean_unfloored=\-66\.11198936304801 share_gain_pos=0\.37117332422897464 floored_mean=45\.434779288897374 table_k2=45\.434779288897374 equal=yes third_floored=26\.175711261252086 third_equal=no | exactly 1
C208 | output | T5\cl1329_keyan11\deep_1225\sec2\sec2_s3_read_call11.txt | regex ^S3 AutoBot repl 20261006 n=4972 gain_mean_unfloored=\-30\.20029622246064 share_gain_pos=0\.4593724859211585 floored_mean=60\.260775182573596 table_k2=60\.260775182573596 equal=yes third_floored=35\.719420475814744 third_equal=no | exactly 1
C209 | output | T5\cl1329_keyan11\deep_1225\sec2\sec2_s3_read_call11.txt | regex ^S3 AutoBot repl 20261007 n=4972 gain_mean_unfloored=\-42\.65219221680453 share_gain_pos=0\.4253821399839099 floored_mean=50\.996620564856165 table_k2=50\.996620564856165 equal=yes third_floored=32\.83230908937629 third_equal=no | exactly 1
C210 | output | T5\cl1329_keyan11\deep_1225\sec2\sec2_s3_read_call11.txt | regex ^S3 AutoBot repl 20261008 n=4972 gain_mean_unfloored=\-16\.24287087172129 share_gain_pos=0\.46319388576025744 floored_mean=75\.81116330045204 table_k2=75\.81116330045204 equal=yes third_floored=43\.909000015506386 third_equal=no | exactly 1
C211 | output | T5\cl1329_keyan11\deep_1225\sec2\sec2_s3_read_call11.txt | regex ^S3 AutoBot repl pooled n=14916 gain_mean_unfloored=\-29\.69845310366215 share_gain_pos=0\.4493161705551086 floored_mean=62\.35618634929393 table_k2=62\.35618634929393 equal=yes third_floored=37\.48690986023247 third_equal=no | exactly 1
C212 | output | T5\cl1329_keyan11\deep_1225\sec2\sec2_s3_read_call11.txt | regex ^S3 AutoBot all 20261006 n=5858 gain_mean_unfloored=\-27\.14414297604168 share_gain_pos=0\.4626152270399454 floored_mean=61\.60331161083416 table_k2=61\.60331161083416 equal=yes third_floored=33\.02350183196676 third_equal=no | exactly 1
C213 | output | T5\cl1329_keyan11\deep_1225\sec2\sec2_s3_read_call11.txt | regex ^S3 AutoBot all 20261007 n=5858 gain_mean_unfloored=\-43\.424708928501886 share_gain_pos=0\.4315466029361557 floored_mean=50\.49789451224958 table_k2=50\.49789451224958 equal=yes third_floored=30\.718140824137368 third_equal=no | exactly 1
C214 | output | T5\cl1329_keyan11\deep_1225\sec2\sec2_s3_read_call11.txt | regex ^S3 AutoBot all 20261008 n=5858 gain_mean_unfloored=\-12\.998516874157747 share_gain_pos=0\.4665414817343803 floored_mean=76\.65410101852314 table_k2=76\.65410101852314 equal=yes third_floored=40\.44366888801607 third_equal=no | exactly 1
C215 | output | T5\cl1329_keyan11\deep_1225\sec2\sec2_s3_read_call11.txt | regex ^S3 AutoBot all pooled n=17574 gain_mean_unfloored=\-27\.855789592900443 share_gain_pos=0\.45356777057016046 floored_mean=62\.91843571386896 table_k2=62\.91843571386896 equal=yes third_floored=34\.728437181373394 third_equal=no | exactly 1
C216 | output | T5\cl1329_keyan11\deep_1225\sec2\sec2_s3_read_call11.txt | regex ^S3 Wayformer repl 20261006 n=3247 gain_mean_unfloored=\-43\.08285274972652 share_gain_pos=0\.40437326763166 floored_mean=52\.10012772708262 table_k2=52\.10012772708262 equal=yes third_floored=30\.892597698353562 third_equal=no | exactly 1
C217 | output | T5\cl1329_keyan11\deep_1225\sec2\sec2_s3_read_call11.txt | regex ^S3 Wayformer repl 20261007 n=3247 gain_mean_unfloored=\-56\.11787375958917 share_gain_pos=0\.3966738527871882 floored_mean=51\.472278950175074 table_k2=51\.472278950175074 equal=yes third_floored=32\.00690284309665 third_equal=no | exactly 1
C218 | output | T5\cl1329_keyan11\deep_1225\sec2\sec2_s3_read_call11.txt | regex ^S3 Wayformer repl 20261008 n=3247 gain_mean_unfloored=\-47\.715088800124455 share_gain_pos=0\.40622112719433323 floored_mean=58\.06557410844765 table_k2=58\.06557410844765 equal=yes third_floored=36\.432500821791386 third_equal=no | exactly 1
C219 | output | T5\cl1329_keyan11\deep_1225\sec2\sec2_s3_read_call11.txt | regex ^S3 Wayformer repl pooled n=9741 gain_mean_unfloored=\-48\.97193843648005 share_gain_pos=0\.4024227492043938 floored_mean=53\.879326928568446 table_k2=53\.879326928568446 equal=yes third_floored=33\.11066712108053 third_equal=no | exactly 1
C220 | output | T5\cl1329_keyan11\deep_1225\sec2\sec2_s3_read_call11.txt | regex ^S3 Wayformer all 20261006 n=5858 gain_mean_unfloored=\-36\.28138919594139 share_gain_pos=0\.42130419938545577 floored_mean=51\.63869226596797 table_k2=51\.63869226596797 equal=yes third_floored=27\.12384035174511 third_equal=no | exactly 1
C221 | output | T5\cl1329_keyan11\deep_1225\sec2\sec2_s3_read_call11.txt | regex ^S3 Wayformer all 20261007 n=5858 gain_mean_unfloored=\-49\.90865555486364 share_gain_pos=0\.41498805052919086 floored_mean=52\.61480676533462 table_k2=52\.61480676533462 equal=yes third_floored=28\.77490758918037 third_equal=no | exactly 1
C222 | output | T5\cl1329_keyan11\deep_1225\sec2\sec2_s3_read_call11.txt | regex ^S3 Wayformer all 20261008 n=5858 gain_mean_unfloored=\-40\.706434285133284 share_gain_pos=0\.42232843974052575 floored_mean=56\.707997259833746 table_k2=56\.707997259833746 equal=yes third_floored=30\.701853048423402 third_equal=no | exactly 1
C223 | output | T5\cl1329_keyan11\deep_1225\sec2\sec2_s3_read_call11.txt | regex ^S3 Wayformer all pooled n=17574 gain_mean_unfloored=\-42\.29882634531277 share_gain_pos=0\.41954022988505746 floored_mean=53\.653832097045445 table_k2=53\.653832097045445 equal=yes third_floored=28\.866866996449627 third_equal=no | exactly 1
C224 | output | T5\cl1329_keyan11\deep_1225\sec2\sec2_s3_read_call11.txt | regex ^S3 [A-Za-z]+ [a-z]+ [0-9a-z]+ n=[0-9]+ .* equal=yes third_floored=\S+ third_equal=[a-z]+ \( | exactly 24
C225 | output | T5\cl1329_keyan11\deep_1225\sec2\sec2_s3_read_call11.txt | regex ^S3 [A-Za-z]+ [a-z]+ pooled n=[0-9]+ .* third_equal=no \( | exactly 6
C226 | output | T5\cl1329_keyan11\deep_1225\sec2\sec2_s3_read_call11.txt | regex ^SUM [A-Za-z]+ checks passed$ | exactly 4
```
