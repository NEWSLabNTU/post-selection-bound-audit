# 把关 CL1037：MTR WOMD 补充 35 的回报接受（登记算法版噪声、核对 T、新队列）；下一次回报要带的五项

Tier 1 - 判错的代价：噪声段照错的算法、幅度或次序跑完才发现，两台各损失约两天的卡时；恢复途径：噪声段不读标签，可以重算，主线账本没有碰 [N01]。
Action: none

写于 2026-12-12 21:09，会话「科研（8）」（统筹，接替「科研（7）」），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\SUPP35_NOISE_REG_RECORD_20261212.md` 的「MTR WOMD（241）」会话 [C01]。

- **转发即可。** 本件不新增任何授权；补充 CL1017-35 的范围、访问块和检查纪律 v4 照旧 [C03][C04]。
- **支撑的论文句：** 搜索读法与重测读法在 MTR 上的噪声对照（0.1 m 的 N1、N1b、N2，以及 N2 的 0.01 m）[N01]。
- **允许用子代理和工作流：** 代理的结论要由保存下来的脚本重新推出，才能写进交付；交付附代理工具调用的范围记录 [N01]。

## 0 结论

- 回报与回执相符，回执是 PASS [C01][C02]。
- **接受。** 登记算法版的程序、核对 T 的全量结果、保留四个 HOLD 文件的做法、两台的新次序，我都同意 [N01]。
- 现在没有要负责人定的事 [N01]。
- 你说零幅 32 窗核对的结果出来后再补报；第 3 节列了那次回报要带的五项 [N01]。

## 1 逐项核查

| 项 | 我看的出处 | 结果 |
|---|---|---|
| 位移算术 | 登记补充 01 第 3 项 [C05]；核对 T 的参照程序 `t_full.py` 第 73 行是源值转 float64、相加、一次转回 [C06] | 相符 |
| 随机流 | 登记正文：种子词、实验号 N1 = 1、N2 = 2 [C07]，N1b 取 3 [C08]；参照程序第 65 行自己重建随机流 [C09] | 相符；参照不调用生产的构造函数 |
| 幅度及其序号 | 登记正文的两组幅度 [C10][C11]；参照程序第 26 行 [C12] | 相符 |
| T 的覆盖 | 两台各自的汇总行：5858 窗、39,416,958 行、不同的行为 0、缓存摘要前后未变 5858 [C13][C14] | 全量，没有抽样 |
| T 能不能判不过 | 对照组：先舍入到 float32、换随机流、每窗改一个比特，三类都判出不同 [C15][C16][C17] | 能 |
| 零幅输入（登记的 P 项） | 同一次全量里幅度为零的三行 [C18] | 0 行不同 |
| 生产与 T 是同一份程序 | 零幅演练打印的两个摘要 [C19] 等于回报表里的程序摘要 [C20][C21] | 演练时相同；正式段见第 3 节第 2 项 |
| 次序 | 新队列的项目表 [C22]；六项做完才写曲线的放行文件 [C23] | 与补充第 3 节一致 |
| 零幅 32 窗核对 | 新队列每颗先做零幅核对，缺任何一项就不起段 [C24] | 还没有结果，要用卡 |
| 旧队列 | 新队列只在旧队列因 HOLD 停下时接手，别的结束方式只报告、等手工文件 [C25] | 旧算法起不来 |

## 2 三点判断

1. **HOLD 文件不移除，我同意。** 补充第 5 节第 4 条是我方写的，没有考虑旧队列还装着 float32 的程序。你的做法保住了那一条的目的：旧算法不再起跑，新次序不用再等放行 [C03]。
2. **次序与负责人 12-12 19:44 的话不冲突。** 他同意曲线另读一次真值 [C26]。你的第 1 至 4 项是第二次读取要用的全部噪声，曲线排在后面，供第三次读取 [C22]。MTR 自己的读取次序还没有成文，见第 4 节 [N01]。
3. **133 的空间。** 你把 133 放不下的段移到 139，不删文件，合补充第 4 节 [C03]。负责人写明主机和路径之前，照旧不删 [N01]。

## 3 下一次回报要带的

时点：两台上 06 的零幅核对都出结果之后；最晚 12-13 12:00，届时队列还在等卡也照样报当时的状态 [N01]。

1. 三颗种子、两台的零幅 32 窗核对结果，各附原始输出的路径 [N01]。
2. 已完成各段的启动记录里 `noise_reg.py` 与 `noise_curve.py` 的摘要，与本件 C20、C21 相同与否 [C20][C21]。
3. 新队列日志里接手那一行的原文。如果旧队列是以别的方式结束的：你先看两件事——旧队列没有起过任何 0.1 m 段，四个 HOLD 文件还在。两件都成立，你自己放手工文件让新队列接手，把原因写进文件，不用等我；有一件不成立就停下报告 [C25]。
4. 08 证书段在 16:44 核对 T 结束之后的速度，以及据此更新的两台结束时刻。你现在的估计是 139 在 12-14 22:33 到 12-15 01:10 之间跑完 [C27]。
5. 139 上 07 旧的 float32 结果所在的路径。你说它不在可写范围内，没有动 [C28]。我拿到路径后把它加进可写范围，再由你改名挪进作废目录；在那之前不动它，也不要让任何取回表或打分输入指向它 [N01]。

## 4 两个问题（来自四模型共用读取器那条线）

请在同一次回报里回答；答不了的写"尚待制定"或"没有找到"，并写你找过哪些目录 [N01]。

1. MTR 的复现登记和 WOMD 附录各在哪个路径，生效的是哪个版本。读取器线在 CL788、CL783、CL829 的执行目录里按文件名找过，没有找到 [C29]。
2. MTR 主账本的头里 `scientific_ledger` 写的是 false [C30]。它是什么含义；哪一份记录确认这三颗的正式账本可以用于登记读数 [N01]。

## 5 我读了什么

- 全文：回报、补充 CL1017-35、`reg_queue_r1.sh`、`noise_reg.py`、`t_full.py`、`zero_reg.py`、`verify_reg_seg.py`、`noise_reg_driver.sh`、登记补充 01 [C01][C03][C20][N01]。
- 部分：两台的核对 T 记录（汇总行与摘要行）、对照组输出、两台的队列启动记录、证书结束范围 [C13][C14][N01]。
- 没读：`noise_curve.py` 里的 `registered_batch`。核对 T 把它的全部输出与独立参照逐位比过，所以它的写法不影响本件的结论 [C13][C21]。三份 diff、演练脚本、时间与空间外推脚本、作废脚本也没读；外推的数我没有复算，本件不据它做判断 [N01]。
- 服务器上的状态都来自你的回报与保存的输出，我没有连服务器，未核实 [N01]。

SUPERSEDED-OK ssh_log.py 本线服务器的记录包装；ssh_log_cl447_s15.py 是 CL447 专用变体

```access
READ   | pc  | T5\cl1037_gate_supp35_mtr_womd_noise_reg
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\*
READ   | pc  | T5\cl1020_mtr_resume_release
READ   | pc  | T5\cl1017_ndp08_243_and_118_reuse
READ   | pc  | T5\cl1030_owner_words_20261212_evening\USER_INSTRUCTION_20261212_1944_CURVES_SEPARATE_READ.md
READ   | pc  | T5\cl275_noise_controls_v0_2
READ   | pc  | T5\cl428_womd_addendum04_freeze
READ   | pc  | T5\cl783_mtr_design_r10
READ   | pc  | T5\cl788_push64_wayformer_mtr
READ   | pc  | T5\cl436_womd_reader_implementation\k31_cl1027\mtr
READ   | pc  | T5\cl635_skills_release_active
WRITE  | 133 | /var/tmp/thsxw_mtr_womd*
WRITE  | 133 | /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205
WRITE  | 139 | /mnt/wd/thsxw
WRITE  | 139 | /var/tmp/thsxw_mtr_womd08_139_20261212
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\SUPP35_NOISE_REG_RECORD_20261212.md | 6a44d46f957fef25eb02f0ed3fdc309331681e6f4ddd1a43cba45e70aebca898
C02 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\CLAIMS_SUPP35_NOISE_REG_RECORD_20261212.txt | regex ^RESULT: PASS$ | exactly 1
C03 | sha | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1017_35_MTR_WOMD_NOISE_ARITH_AND_ORDER.md | f464992055136a8b60377f4d2791897a31d3928ee0143be594bc9fe1480d1539
C04 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C05 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 32 | contains "不先把位移舍入到 float32"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reg_s35\t_full.py | 73 | contains ".astype(src.dtype)"
C07 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 30 | contains "实验号 N1 = 1、N2 = 2"
C08 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 43 | contains "随机流的实验号取 3"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reg_s35\t_full.py | 65 | contains "SeedSequence([20261117, EXP[kind], idx, meta["
C10 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | contains "{0.1, 0.3, 1.0, 3.0} m"
C11 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 54 | contains "{0.01, 0.1} m"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reg_s35\t_full.py | 26 | contains "AMPS, EPS = (0.1, 0.3, 1.0, 3.0), (0.01, 0.1)"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_54_tfull.txt | 131 | contains "T_FULL PASS windows 5858 rows 39416958 rows_differing 0 windows_hash_unchanged 5858 code_versions 1"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_54_tfull.txt | 131 | contains "T_FULL PASS windows 5858 rows 39416958 rows_differing 0 windows_hash_unchanged 5858 code_versions 1"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_52_jobs.txt | 91 | contains "T_CONTROL float32_first n1 0.1 rows 18166 rows_differing 568"
C16 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_52_jobs.txt | 101 | contains "T_CONTROL other_stream n1 0.1 rows 18166 rows_differing 18166"
C17 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_52_jobs.txt | 109 | contains "T_CONTROL_ALL_PASS"
C18 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_54_tfull.txt | 130 | contains "T_ROWS n2 0.0 expected 3150786 checked 3150786"
C19 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_54_tfull.txt | 31 | contains "4c395815a3ad01fd16bf8749870ac3c1fbe22cf8881e2abd475d823b69749a89"
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reg_s35\noise_reg.py | 4c395815a3ad01fd16bf8749870ac3c1fbe22cf8881e2abd475d823b69749a89
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\curves_s28\noise_curve.py | 589912ffd0216ca53ad926561bc203d58fe7ab3080653ba1b52d9663b5257d18
C22 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reg_s35\reg_queue_r1.sh | 24 | contains "06:reg_0p1m 08:reg_0p1m 07:reg_0p1m 07:reg_n2_0p01m 06:reg_n2_0p01m 08:reg_n2_0p01m"
C23 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reg_s35\reg_queue_r1.sh | 87 | contains "NOISE_0P1M_DONE"
C24 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reg_s35\reg_queue_r1.sh | 65 | contains "zero check lacks"
C25 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reg_s35\reg_queue_r1.sh | 46 | contains "NQ_STOP seed 06: NOISE_DRIVER_HOLD"
C26 | ruling | T5\cl1030_owner_words_20261212_evening\USER_INSTRUCTION_20261212_1944_CURVES_SEPARATE_READ.md | 5 | contains "同意曲线另读一次真值"
C27 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\SUPP35_NOISE_REG_RECORD_20261212.md | 82 | contains "139 预计 12-14 22:33 到 12-15 01:10 之间全部跑完"
C28 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\SUPP35_NOISE_REG_RECORD_20261212.md | 106 | contains "07 的旧目录不在这次的可写范围内，没有动"
C29 | line | T5\cl436_womd_reader_implementation\k31_cl1027\mtr\MTR.md | 8 | contains "未定位独立 MTR 复现登记及 WOMD 附录"
C30 | line | T5\cl436_womd_reader_implementation\k31_cl1027\mtr\MTR.md | 16 | contains "生产写出处也写 scientific_ledger=false"
N01 | nocode | 统筹的把关结论、判断、要求、时点与阅读说明
```
