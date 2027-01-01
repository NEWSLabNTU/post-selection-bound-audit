# WOMD 机制二读实跑走查｜Wayformer 单格拟批稿
Tier 3 - 一次性读取如混用首读权限或错误样本，机制结论无法补救。本文止于本机审阅，未获准开读 [N01]。
Action: none
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 主件及补充 01、02 第九版、03 第十六版和签页、04 第五版合用。逐格单批，MTR 另案 [C1][C2][C3][C4][C5][C6][C7][C8]。

## 结论和范围
本格沿原账重算。下面的调用、来源和写出范围供逐格请批。未接站，未读取标签、首读逐窗值或正式结果，未执行计算。模拟成绩、旧命令和这份走查都没有放行效力 [C7][C1][N01]。

本格在 241 原域按 20261006、20261007、20261008 三颗办理。原岗持件并操作，科研（11）提供共用程序。底版位于 cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/ready_31f，以同级 aim_31f 的同名文件覆盖。原八工人、31H2 目标机库和原抽号不变。共用代码及写出分别按 measured_next.py 和 packet_fields_j.py 的实际绑定核对 [C9][C10][C11][C12][N01]。

## 一　Wayformer｜CL1328 同进程
**读取单位。** 原生源按原序遍历一次，同一份目标供三颗各额外使用一次。原预筛 5,867 件，9 件只取身份及自车有效位，5,858 件进入共同的三十帧目标轴。旧游标对每件读取完整字节并核摘要，排除件不取未来坐标。不能把权限写成只碰 5,858 个文件，也不允许三次重扫。旧 wf16.site_calls 的首次预约要求历史零访问，严禁以该用途申请二读 [C13][C14][C15][C16][C17]。

**入口。** 由 CL1328 原持件进程在 241 核定部署后执行下列命令。标准输入仅为此次独立核定的批准件摘要。与本次文件 WF-P12-31F.grant.json 及用途、有效期、代码清单、源序、原例外和三颗首读绑定相符后，entry_i.py 的 launch_241 在原进程一次交入各颗 REDUCED.bin，以 keeper._target_bank 供给 run_241。原八工人预先起好。下面是原入口命令，未运行 [C15][C10][C18][C19][C14]。
```bash
nvidia-smi --help >/dev/null 2>&1 || exit $?
set -eu
umask 077
ulimit -c 0
unset LD_PRELOAD LD_LIBRARY_PATH
export CUDA_VISIBLE_DEVICES='' NVIDIA_VISIBLE_DEVICES=void CUDA_CACHE_DISABLE=1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export BLIS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1
cd "$HOME/WF-P12-31F.entry"
exec "/mnt/evo/${USER}/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python" -I -B -c '
import os,sys,importlib
sys.path.insert(0,os.path.abspath("cl1328_wf_origin"))
entry=importlib.import_module("p12_29h.fit_h.29i.entry_i")
raise SystemExit(entry.launch_241(sys.stdin.buffer.readline(66).decode("ascii").strip()))
' >/dev/null 2>&1
```
沿 entry_i.py 的 wayformer_31f → only_once → 原无标签账 → bind_view → _target_bank。按原场景键、自车、锚时和顺序汇合，先记 prelog，再用原 NativeProvider.scan 一次过源。游标读到末端，核源序和有效位。每项由场景键、窗标识、毫米制只读双精度 30 × 2 目标组成，三颗各用自己的校准。首读 qualification 只复用名单和 source_order 绑定依据 [C15][C10][C14][C19][C16]。

prepare_h.py 以 36 列 F0、原场景五折及每个换出槽位对应的候选顺序核对。校准训练行同时排除该行所在折与规定留出折。全轴按首读 Cursor 验颗号、门、容差、顺序、每窗合法替换行数。18 列布局只投影 S、CG、N6、C 四列有符号增量，零基列号依次为 2、1、12、0。每颗每折逐窗含未出手窗核对首读，原容差逐颗沿用 [C18][C16][C10][C20][C21]。

首读约简表没有逐窗 S、CG、N6 门位可供直接对照。仅已有同口径独立重建时才逐窗对，只有原 S 次数时仅对次数，否则标 unavailable。不得从增益非零倒推门位，不打开历史停点。重算所得门位用于记账 [C2][C10][C18]。

**写出。** 新保护根 WF-P12-31F/ 内一次写 WF_P12_MECHANISM.bin，三颗合一，原容差读回并绑定。随后 receive_summary 单次送入原写端，落 WF_P12_SUMMARY.bin 并核件绑定。前一件存在不能代替后一件成功或进程正常退出 [C15][C22][C11][C14]。

## 二　计算和读法
- 只用首读原账、F0、原折和原抽号。按原生最高分轨迹取三十帧平均距离，位移为合法替换首选减原生首选。以校准轨迹为起点，误差取真值减校准。回归预测的是相反号的残差。代码 C 臂为无门整段修正。菜单不含删除，校准事后上界含不动 [C1][C16]。
- 第一问 S 减 CG(F0) 按实际出手拆成两者都出手的差、只有 S 的增益、只有 CG 的负增益。双关窗贡献为零。五行另两行是双开时在 CG 后叠加 S 原选的增益及 CG 增益减校准菜单上界。N6 起点、按距离分档、最近可达距离和其余已签描述量一并报。分档不单独证明菜单够不着 [C1][C2][C23]。
- 本格可换窗为判读分母，分项在该分母上零延拓，另报全窗。三颗先在场景内等权合并，共用原 2,000 抽。Wayformer 由 paired_pool.schedule 按全轴生成。差值直接配对，比例取均值比。逐格逐量用未取整的 95% 场景带，含零写未分出，未定义单列。原登记终点不重判 [C1][C24][C10][C23]。
- 补充 02 主看底减底加本窗。学生替代、联合、借菜单和速度敏感性按第九版全报。丁与同权重替代损失不能推出先验外信息。沿原学生正控与配置，不在真值上重选门槛 [C3][C25][C4]。
- 补充 03 三张表按第十六版与签页执行。S 自身先验两轴按签定的岭强度、十进制比例和出手条件判等。缺供窗时整截与只换菜单分开。仍落后看可行下界，追平须有可实现的权重，其余写数值未分清。原样本、重抽和求解精度分别读 [C4][C5][C11]。
- 补充 04 只在同次内存内计算。主读 F1 为 Q 减 R，F2 为 Q 减 S，F3 为 R 减 CG，F4 为 Q 减借菜单选择臂，I 为 F2 减 F3。按原 201 与 101 两路判法和两问的出手条件报，不从造数推断真实胜负 [C6][C26][C27][C11]。

## 三　从拟批到核收
程序第 274–394 行已接入，measured_next.py 引用本版入口。最终部署、输入摘要和当次本人批准件由原岗交入，不得挪用首读件。access.tsv 记请求、核回和结束，prelog.json 在共享扫描前记三颗和用途，exit.json 对照进程退出码、场景、例外、窗数及两件写出。五项均在同一新保护根。目标坐标不落盘 [C15][C10][C22][C14]。

程序或输入摘要冲突先停。开标签后任何失败、首读增量不合或写回不符，留当次访问记录，停报，不补扫、不改输入。逐窗及中间量留原域。此单不开放其他格、其他用途或删除 [C1][C7][C15][C22][N01]。

```claims
C1 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C2 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN.md | a2788d8639d868657fe462634602b26fdde71761a394c7bcc1970c39e947a4a6
C3 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519
C4 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md | 7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752
C5 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md | 5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9
C6 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 35c3e7eae713dbf8d2cb92f5da2d8dc1caac2ecfd4c8819458aca6e7806f5f8a
C7 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_PER_CELL_29J_r3.md | 4304ce4fb78103de7761f95b12bdb7ac6ffa235e7bf4ca9e02f3777006562bfd
C8 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_29j.json | b8102c2b05939e8f2653d6db2542d852df6c44804cb83ab60ed0a309c6e142f8
C9 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\ready_31f\cl1328_wf_origin\p12_29h\wire29h.py | b382422f40fe5c7412f467861f8bad19a5566bc87201fc6acc067c0a6fa8853d
C10 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\aim_31f\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\measured_next.py | 880415faaa74f69fc32d97e415bdd6972cacd2e5a400bc764fcda46c1d03e360
C11 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\aim_31f\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\packet_fields_j.py | 2566e525fea340c2e40d15edd4802ee840f90ebc6e9e39a05e1e14377bfb7e0c
C12 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\ready_31f\cl_supp04_paired_futures_20261229\cpu31\paired_cpu.py | 6d919f859935cc5bccb2bac26944d987a3a813875280b9b717946c233f3bab91
C13 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\ready_31f\cl1328_wf_origin\p12_29h\wf29h.py | 9248866451221e91371a317767aad9471fd6f260e9839745b52af7147d6fb85f
C14 | sha | T5\cl1328_keyan10\wf\cpu28\inactive28.sh | 7d25b56ae3a0da6c6955bec523323cea5781c0bbf08525e46ffd360930d82af2
C15 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\ready_31f\cl1328_wf_origin\p12_29h\fit_h\29i\entry_i.py | 85c44fd87320fb05cdabd2cb117454b0910626fcbb5f1f9bf0d5887b1f66afe8
C16 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\ready_31f\cl1328_wf_origin\p12_29h\fit_h\prepare_h.py | bc2b8967fd29d454370f4093b01d3fddb2f1425fd022114a6b39228244d0ea75
C17 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C18 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\ready_31f\cl1328_wf_origin\p12_29h\fit_h\first_increments.py | 2693e554684280f7c0c68653b8ad7588ccdc9c03a7f5a9a977c44f152b99fbbf
C19 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\ready_31f\cl1328_wf_origin\p12_29h\fit_h\29i\custody_i.py | 771c4273f6e1fb41dbd95d15306e0f689e5b458aba846beb98b173926fbaa7d6
C20 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\ready_31f\cl1328_wf_origin\p12_29h\fit_h\retain_fold.py | 18500282ac5aba59eb1d1a38f6f76c8fbb9c499bd076538f66221d1ba73fe492
C21 | sha | T5\cl1328_wf_origin\aux_29l\site_only\wf_site_l.py | 5ba2a6f2fe33ebab2c5c97909bfec1ff220b8709ab43d94fa259f96c66843008
C22 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\ready_31f\cl1328_wf_origin\p12_29h\fit_h\protected_31f.py | 88cf3e340a87756304d950ac84614655d36427adaa1b53d29640cdbf40dac0b5
C23 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\ready_31f\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\ledger_fields_j.py | fc261ba513ac88bfa45d7504f72e362222249f9ca74b176dab77d3c038420d7a
C24 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\ready_31f\cl1329_keyan11\primary_29a\p12_29h\paired_pool.py | bb97fbd8f32572d2bc785a7bc6027c6ce909dba6cc8e911c00e06c3a01523dd1
C25 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_STUDENT_AND_AUX_28C.md | a2d34fd0f0811bbeeb856e3ebdc9d4ab760c3852f95d787fa771aa0dbf172f73
C26 | sha | T5\cl_mainline_coord_resume_20261226\takeover\SIGNED_AND_DISPATCH_SUPP04_29J.md | c9edde327972d67b5f479399d332366f293476e56cd49ce18125847917548658
C27 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\ready_31f\cl_supp04_paired_futures_20261229\paired_b3.py | cb0d23536200fe19f2fa9edd98993e274b43ea0fdfb5447b2d362d21524fdb4f
N01 | nocode | 本地源码走查、接口衔接意见与拟请批文字。非读取授权，不产生研究结果。
```
