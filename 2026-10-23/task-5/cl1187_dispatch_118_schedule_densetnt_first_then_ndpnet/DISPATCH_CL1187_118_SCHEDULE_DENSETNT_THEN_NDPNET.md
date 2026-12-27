# 派发 CL1187：118 后续排程。主账本重写之后先做完 DenseTNT 噪声，再做 NDPNet

Tier 1 - 判错的代价：118 两张卡空等几小时，或正幅前向跑完才发现登记的核对没做全；恢复途径：本件只排次序、要材料，外加一项只用处理器的核对，不读标签，可以重做 [N01]。
Action: run T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_checks_r5.py

写于 2026-12-14 13:52，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：「NDPNet 和 DenseTNT 训练准备（2）」，即收到批准 CL1185 的会话 [C01]。

转发即可执行 [N01]。服务的论文内容：DenseTNT 和 NDPNet 在 WOMD 上的噪声对照（登记补充 04 第 9、10 项）[N01]。

## 0 裁定

负责人已定：118 主账本重写之后，加噪先排 DenseTNT，NDPNet 排在其后 [C02]。CL1185 第 5 节写的“等负责人拍板，拍板前不照它起新作业”从现在起取消，次序照下表 [N01]。CL1185 其余各节不变 [C01]。

**各项 GPU 作业仍要我按摘要批准才能起** [N01]。现在就能做的只有第 2 节第 1、2 项和备料 [N01]。

## 1 次序和时刻

| 次序 | 118 两张卡做什么 | 估计做完 |
|---|---|---|
| 1，在跑 | DenseTNT 主账本重写，三颗 | 06 约 16:39，三颗约 23:34 [C03] |
| 2 | DenseTNT 零幅 N2，三颗 | 12-15 09:29 [C04] |
| 3 | DenseTNT 0.1 m 读数子集，两张卡一起做完一颗再做下一颗，06、07、08 | 12-15 22:22、12-16 11:15、12-17 00:09 [C05][C06][C07] |
| 4 | NDPNet 的 07、08，每颗都是零幅 N1、零幅 N2、0.1 m 读数子集 | 12-21 到 12-24 [C08][C09] |

- 时刻都是估计：按同卡两个进程每秒 132.47 次算，不含核对、搬盘和等批准 [C10]。NDPNet 那一行没有实测的多进程速度，是个范围 [N01]。
- 0.3、1.0、3.0 m 三条曲线不在这张表里，不排 [N01]。
- 主线有作业要上 118 时，噪声照旧在片的边界让卡 [N01]。

## 2 今天和明早要做的，按急的排

**1. 盘，18:22 之前要解决。** `/` 在 13:46 剩 44.5 GB [C11]。照现在的写法，约 18:22 起新片会被 30 GB 那条线挡住，那时 36 片只起了 18 片 [C12]。零幅 N1 那 36 个结果库挪走以后，一直写到完也够 [C13]。
   - 你的拷贝程序我读了全文，只读源文件，只写 NAS 新目录，两次核摘要 [C14]。接着做完 [N01]。
   - 拷完并回读一致，立刻给我删除清单。**删除要负责人亲口点名主机和路径，没有之前一个字节都不动** [N01]。我这边同时去问 [N01]。
   - 30 GB 那条线不许放低 [N01]。

**2. 登记的 P、T、U、K 要在全部窗上做一遍，现在就起，只用处理器。** 这是我漏掉的，你没有做错 [N01]。
   - 补充说明 01 第 1 节写的范围：P、T 是“全部抽取”，T 还要“全部 N2 动作”；U 是每个窗口每次抽取；K 是每个计划中的输入行 [C15][C16][C17][C18]。
   - 118 上只在四个窗上做过，都过了 [C19]。把关 CL1076 当时只要求“用真场景过一遍”，没有写全部窗 [C20]。我没有找到把范围缩小的裁定 [N01]。
   - 这一轮的范围：5,858 窗；零幅，加 0.1 m 子集用到的四条臂，即 N1 0.1 m、N1b 0.1 m、N2 0.01 m 和 0.1 m [N01]。曲线那几档等排到时再补 [N01]。D（落盘位移）不是登记项，照样做，排最后 [N01]。
   - 按四窗的用时外推约 74 核时，12 个进程约 6 小时 [C21]。这些输入与种子无关，做一遍管三颗；请你从代码上核实这一点再用 [N01]。
   - 程序用现有的三份，只加分片和汇总 [C22][C23][C24]。核对内容、反例和入口 r4 的字节不变 [C25]。
   - 降到最低优先级跑。主账本每片用时若明显变长，就减进程 [N01]。
   - K 的替身输出量大，不要写在 `/` 上：写 NAS 新目录，或者读完即弃、不落盘，由你定 [N01]。
   - **不用为它空卡**：正幅获批起跑时它若还没做完，就边跑边补。有一处不符，立刻停正幅，报我 [N01]。

**3. 18:00 前：0.1 m 子集的存放方案。** 每颗 61.08 GB [C26]。NAS 在 118 上能写，可用 17.4 TB [C27]，所以终点定为 NAS [N01]。方案要写清 [N01]：
   - 每片写在哪里，何时搬，搬完怎样回读核摘要；同时在盘上的最多几片、多少 GB。
   - 网盘断了怎么办：只等，不丢片，不重算已核过的片。
   - 优先给一个不用删本地文件的写法。若非删不可，就写出固定的目录和条件（“回读一致以后，由作业删自己刚写的那一片”），我请负责人一次点名。

**4. 06 那颗重写做完后两小时内：对比表。** 内容照 CL1175 第 3 节第 1、2 项 [C28]。我当晚拿它请负责人定基准：DenseTNT 的噪声能不能整套以 118 自己的主账本作基准 [N01]。

**5. 21:00 前：零幅 N2 的起跑包。** 我看到你的草稿了 [C29][C30]。做法我同意：当场与主账本逐位比，只存不相同的行，并留下相同行的摘要供事后复核 [N01]。这样几乎不占盘 [N01]。它能自己接在主账本后面，保留这个写法 [C31]。正式批准等你交包 [N01]。

**6. 12-15 07:00 前：正幅 0.1 m 子集的起跑包。** 要含 [N01]：
   - 四条臂、三颗，次序照第 1 节；等零幅 N2 正常结束自己接上。
   - 一份“全部真输入走过一遍”的记录，就是第 2 项的结果；没做完就写做到哪里。
   - 一张卡上真模型两窗的试跑：每条臂的键齐，落盘位移与计划相符，同一输入跑两次逐位相同。
   - 逐片核对、存放方案的实现、让卡和续跑脚本，各一份摘要。
   - 基准那一项留成配置，等负责人定了再填。

## 3 卡不空着

- 每一项在前一项结束前就挂好，自己接 [N01]。
- **正幅起跑要三样齐：负责人定了基准；零幅 N2 过了闸 V；我按摘要批准** [N01]。
- 12-15 零幅 N2 做完时若还缺一样，两张卡先做次序表最后一项里 NDPNet 07 的零幅 N1，一片一片做；三样齐了就在片的边界让出来 [N01]。这不改负责人定的次序，只是不让卡空着 [N01]。为此请在 **12-15 09:00 前**交这一臂在 118 上的起跑包；243 那套程序改路径和卡号即可 [N01]。

## 4 NDPNet 那一段要提前备的

1. **能不能换机器。** 07、08 的主账本在 243 上写的 [C32][C33]。请照 CL1185 交 118 对 243 的表 [N01]。若差得不能接受，118 上要先重写这两颗的主账本，一个进程每颗约 26.4 卡时，日子再往后一天左右 [C34][N01]。这件事 12-16 12:00 前要定 [N01]。
2. **同卡几个进程最快**，用 243 测出来的数 [N01]。
3. **P、T、U、K 全部窗**，NDPNet 自己做一遍，要求同第 2 节第 2 项，排在 DenseTNT 那一遍后面 [N01]。
4. **零幅 N2 的判据。** NDPNet 在同一张卡上前后两次也不逐位相同，照字面过不了闸 V [C35][N01]。243 的重复前向表一齐，我就写一张给负责人签的单子 [N01]。
5. **整包 12-16 18:00 前给我**，好在 12-17 零点前批完接上 [N01]。

**243 那张卡：先把 06 整颗做完** [N01]。零幅 N1 已批的三颗次序不变，06 在最前 [N01]。06 的零幅 N1 做完后，下一项是 06 的零幅 N2，不是 07 [N01]。06 零幅 N2 的包请在 **12-15 12:00 前**给我；还没批时让 07 先跑着，不停卡，批了再在片的边界换过来 [N01]。原因：07、08 按第 1 节要放 118，同一颗的零幅和正幅应在同一台机器上 [N01]。

## 5 只有负责人能定的，我去问，你不用等着

| 事 | 什么时候问 |
|---|---|
| 删 118 上那 36 个零幅 N1 结果库 | 现在 [N01] |
| DenseTNT 噪声整套以 118 的主账本作基准 | 06 的对比表一到，今晚 [N01] |
| 正幅的片搬完后由作业自己删本地（方案确实需要时） | 今晚一起问 [N01] |
| NDPNet 零幅 N2 的判据 | 243 的重复前向表一到 [N01] |

## 6 停下来报的

P、T、U、K 有一处不符；NAS 回读摘要不符；要碰访问块以外的路径；要停别人或别的会话的进程；要删任何文件；交包赶不上第 2 到第 4 节的时间（提前说，别等到点） [N01]。

工程问题自己修了接着做，逐次列出。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注，算工程问题，不属纪律 A 第 6 类：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执，列出改了哪些地方；出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C36]。

## 7 我读了什么

- 全文：主账本重写的作业脚本；零幅 N2 的作业草稿和入口 r6 对 r4 的差异；拷贝程序；零幅 N1 的交付；CL1076 的交付和把关；补充说明 01 第 1 到第 5 节；补充 04 第 9、10 项的条文 [N01]。
- 没读：三份核对程序的全文（只读了说明和开头）；零幅 N2 的核对与汇总程序、它的测试；这些等你交包时读 [N01]。
- 服务器现场是你的读数，我没有连接 [N01]。

```access
READ   | pc  | T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet
READ   | pc  | T5\cl1185_approval_243_n1zero_frames_and_118_plan
READ   | pc  | T5\cl1175_approval_118_dense_main_rewrite_ctrain_resume_ndp07_path
READ   | pc  | T5\cl275_noise_controls_v0_2
READ   | pc  | T5\cl428_womd_addendum04_freeze
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | 118 | /home/thsxw/dense_main118_20261214
WRITE  | 118 | /home/thsxw/dense_checks118_20261214
WRITE  | 118 | /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1187_dense_checks118
WRITE  | 118 | /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1077_dense_n1zero118
READ   | 118 | /home/thsxw/dense_n1zero118_20261213
READ   | 118 | /home/thsxw/dense_s0pre118_20261213
READ   | 118 | /home/thsxw/cl820
READ   | 118 | /home/thsxw/ndpnet_densetnt_dense_linux_20261202
READ   | 118 | /mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1
```

```claims
C01 | sha | T5\cl1185_approval_243_n1zero_frames_and_118_plan\APPROVAL_CL1185_243_N1ZERO_FRAMES_118_PLAN.md | 2eb0dfa94d14e238ab708921ce382a5f2214094a434a450436d8db27daa3bde6
C02 | line | T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\USER_INSTRUCTION_20261214_1347_118_DENSETNT_FIRST.md | 5 | contains "118 主账本重写之后，加噪先排 DenseTNT"
C03 | output | T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\SCHEDULE_118.txt | regex MAIN rewrite: seed 06 ends about 12-14 16:39 ; three seeds end 12-14 23:34$ | exactly 1
C04 | output | T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\SCHEDULE_118.txt | regex ^ZERO_N2 three seeds, both cards, 9\.9 h, ends 12-15 09:29$ | exactly 1
C05 | output | T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\SCHEDULE_118.txt | regex ^SUBSET 0\.1 m, seed 1 of 3 ends 12-15 22:22$ | exactly 1
C06 | output | T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\SCHEDULE_118.txt | regex ^SUBSET 0\.1 m, seed 2 of 3 ends 12-16 11:15$ | exactly 1
C07 | output | T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\SCHEDULE_118.txt | regex ^SUBSET 0\.1 m, seed 3 of 3 ends 12-17 00:09$ | exactly 1
C08 | output | T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\SCHEDULE_118.txt | regex gain 1\.5 ; without an own main ledger 12-21 02:37 ; | exactly 1
C09 | output | T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\SCHEDULE_118.txt | regex gain 1\.0 ; without an own main ledger 12-23 03:51 ; with one 12-24 06:16$ | exactly 1
C10 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\outputs\NUMBERS_ABD_01.txt | regex ^D 2 processes per_s 132\.47 each 66\.23 ratio 1\.538 | exactly 1
C11 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1185_state118_04 | regex ^44543877120 /$ | exactly 1
C12 | output | T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\SCHEDULE_118.txt | regex ^DISK nothing removed ; the 30 GB line stops new shards from 12-14 18:22 on, 18 of 36 started  | exactly 1
C13 | output | T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\SCHEDULE_118.txt | regex ^DISK 36 files removed ; the 30 GB line is never reached ; free when all are written 42\.4 GB$ | exactly 1
C14 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1185_nas_copy\code\copy_n1zero.py | 444ace7c80299db9b2db1abe6266615fe9e5a5254e8da21569004cbc9fdf751a
C15 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 15 | contains "P 零幅的输入逐字节相同（全部抽取，不前向）"
C16 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 16 | contains "全部抽取与全部 N2 动作，每个登记的幅度，不前向"
C17 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 17 | contains "重算每个窗口、每次抽取的对象与位移"
C18 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 18 | contains "给每个计划中的输入行一个唯一标记"
C19 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_CL1076_S0PRE118_20261213.md | 79 | contains "四个真实场景窗"
C20 | line | T5\cl1076_gate_ndp_p2_and_dense_r4_s0_precheck\GATE_CL1076_DENSE_R4_AND_S0_PRECHECK_118_r2.md | 41 | contains "在 118 的 CPU 上用真场景过一遍"
C21 | output | T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\SCHEDULE_118.txt | regex ^CHECKS all 5,858 windows, .* together 74 core-h; 12 processes 6\.1 h$ | exactly 1
C22 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_checks_r5.py | 2ae09dbb937edba415716caa6ac7e82b4b1f7c21d438bba69f118e409df81c8a
C23 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_marker_readback_r2.py | eabe1931ec556a9120d75b938d0175011e03c64283bf3b51de517a11e46364f7
C24 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_landed_check_r3.py | affdfc00e348dff0236ff2afcdcc54e4f78fb3f765d0c5cd9468838f6c58e80d
C25 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r4.py | b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461
C26 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\noise118_readiness\HOURS118_20261213.txt | regex ^STORAGE_GB without_O zero 20\.83 reading_subset 61\.08  | exactly 1
C27 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1185_nas_survey_01 | regex ^113997365571584 17419206586368 /home/thsxw/labdrive_home$ | exactly 1
C28 | line | T5\cl1175_approval_118_dense_main_rewrite_ctrain_resume_ndp07_path\APPROVAL_CL1175_118_DENSE_MAIN_REWRITE_AND_CTRAIN_RESUME_BY_SHA.md | 48 | contains "118 对 133 的差，06 全部动作"
C29 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\code\n0_ledger_r6.py | 48bd192fa1072181bb70ec4ede916c0228ef768810e05c067a80ab73d317f60a
C30 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\code\n2zero_job.sh | ec53cad8bb3739ca51e57e8f2f39f6979ed1d1965f9a59c2346f0a135e2f87ea
C31 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\code\n2zero_job.sh | 17 | contains "LANE_END $1 rc=0$"
C32 | line | T5\cl1185_approval_243_n1zero_frames_and_118_plan\files\config_N1_02.json | 48 | contains "/home/thsxw/ndpnet_densetnt_evalprep_20261203_s07_20261210/ledger_ndpnet_20261007"
C33 | line | T5\cl1185_approval_243_n1zero_frames_and_118_plan\files\config_N1_02.json | 54 | contains "/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203_s08_20261211/ledger_ndpnet_20261008"
C34 | output | T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\SCHEDULE_118.txt | regex ^NDPNET main ledger written on 118, one seed, one process 26\.4 card-h$ | exactly 1
C35 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\outputs\NUMBERS_ABD_01.txt | regex ^A 2026100[678] rows 5858 bitwise_equal 0  | exactly 3
C36 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 统筹的决定、要求、估计、推断、阅读说明与未核事项
```
