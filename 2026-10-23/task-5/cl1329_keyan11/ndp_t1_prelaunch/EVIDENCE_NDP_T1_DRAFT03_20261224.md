# NDPNet T1 首读证据清单（草稿 03）

Tier 3 - 若有错，T1 读完才发现登记或论文要的某一项没有留下，而真值读取不能再来；首读批准之前都能改正 [N01]。
Action: none

科研（11），Claude Code。2026-12-24 起稿，台北时间。照补充三第三节第一条：换成新入口、32 GiB 和新工具包，标明哪一步由这一次走过 [C01]。**这是草稿，不是放行。** 本版取代草稿 02（见 [C02]）中下面列出的各行；**没有列出的行照草稿 02**，草稿 02 没有列出的照草稿 01。与走查表草稿 03、放行件草稿 01 配套。“哪次跑过”一栏：r03、r04 是 12-23 晚上 241 上的两份短步数整链（kit03）；r07 是 12-24 的带先封整链（kit04，entry36、seal36），跑完但三颗的先封都被 seal36 拒掉 [C27]；r08 同 r07，换 kit05（entry37、seal37）[C28]，统筹 12-24 已批准 [C39]。

## 一　改过的行

| 号 | 证据 | 由哪一行写出 | 只在何时存在 | 谁来核、何时 | 状态；哪次跑过 |
|---|---|---|---|---|---|
| 4、6、7、18 | 首读一次交回的字段 | 导出程序改为 ndpx3.py [C03]：按主表的通过颗数导出，不过的那一颗只出门槛 | — | 本机自造数据 41 项全过 [C04] | **已写好并验收**；241 上对 r07 的产出跑过一次，只开了它点名的输入，没有一件在 early_seal 下 [C29]；那次没有先封件，塞进先封件必须被拒的检查留给 r08：r08 上只开了点名的 10 件输入，没有一件在 early_seal 下，四种塞入都被拒 [C33][C34] |
| 13 | 策略对照的训练配置 | seed.json 的 controls.training，由策略核心的配置写出 [C05] | 写盘后一直在 | 导出程序 | 本次运行会留下；线程改为 8，与 DenseTNT T1 相同，与 S5 正控的 1 不同，放行件披露 [C06][C07] |
| 15 | 数值环境 | admin/environment.json：解释器及其摘要、numpy、torch、主表单线程、策略训练 8 个线程、8 个核的编号、内存上限 32 GiB [C08][C09] | 写入后一直在 | 统筹核收 | 由原端在启动时记下；r03、r04、r07 都写过 |
| 16 | 用时、CPU、内存峰值 | result.json 的 peak_bytes 和每颗的峰值 [C10][C11]；外层 exit.json 的起止、用时、峰值、CPU [C12] | 同上 | 估时核对 | 同上；r07 外层峰值 16,586,728 KiB，在 22,372,084 KiB 的底之下，但先封没写出 [C30]；r08 外层峰值 16,577,036 KiB，先封写了盘，仍在底之下 [C35] |
| 17 | 标志、终点误差、先封各自出错的原因 | result.json 的 flags_log、fde_log、seal_log [C13][C14][C15] | 同上 | — | 同上；seal_log 由 r07 第一次在 241 上写出，三颗都记了拒封的原因 [C27]；r08 的 seal_log 三颗都是 sealed、compare equal [C38] |

## 二　新加的行

| 号 | 谁要 | 证据 | 由哪一行写出 | 只在何时存在 | 谁来核、何时 | 状态；哪次跑过 |
|---|---|---|---|---|---|---|
| 30 | 补充二第二节：策略训练开始之前先封存一份 [C16] | `restricted/early_seal/<颗>/` 下 actions.jsonl、components.npz、seed.json、SEAL.json、compare.json | seal37.py，在 policies.run 的入口写，正式写完后比对 [C17][C18] | 写盘后一直在，受限目录 | 每颗的 compare.json；r08 验收第 E1 行；坐标另由第 E7 行在 241 上独立查一遍 [C31] | 本次运行会留下；先封出错只记日志，不挡正式结果 [C19]，r07 在 241 上实际走了这一支，正式写出与 r03 逐字节相同 [C32]。本机好、坏各一次都过 [C20][C21]；241 r08 三颗都封上、比对相同 [C36]，E7 查不到坐标和逐帧误差 [C37] |
| 31 | 补充三第二节：先封后的总峰值不超过 22,372,084 KiB，超过就报数 [C22] | exit.json 的 maxrss_kib；result.json 的 peak_bytes | 外层和原端 [C10][C12] | 写入后一直在 | r08 验收第 E5 行 | r08 过：16,577,036 KiB [C35] |
| 32 | 补充三第一节：speed 是第 20 帧的速度，读后按窗号补这一列 [C23] | 无标签输入里每窗的 speed | 读本读入时只核它有限且不为负 [C24] | 无标签输入一直在 | 读后，主线 | 不碰标签，私有行不改 |
| 33 | 增补第 2 条：坐标系由各站的放行件确认 [C25] | 放行件草稿 01 第六节第 6 条 | — | 首读前 | 统筹 | **已写进放行件草稿**（草稿 02 第 24 号由此关上）[C26] |

**读完就拿不到的（更新）：** 同草稿 02。先封件写在受限目录，读完一直在 [C17]；先封出错的原因只在 seal_log 里，result.json 一直在 [C15]。

**这一版还没做的：** 第 23 号（K3a、K3b）的计算程序，同草稿 02。

```claims
C01 | line | T5\cl1338_ndp_t1_prep\SUPP03_NDP_T1_WALK36_AND_C_DRIVE_20261224.md | 37 | contains "走查表和证据清单出第三稿：换成 entry36、32 GiB 和新工具包"
C02 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\EVIDENCE_NDP_T1_DRAFT02_20261223.md | f60bcfd1a9db52c61e2b8595e75efb22ff2d2b9264e57dd73a9c1671b069d5bd
C03 | sha | T5\cl1329_keyan11\ndp_t1\r4\export\ndpx3.py | 0a90b8439bfdb07ea6f4aeaff4413654319e65f8262d4a8b0a758f5b7960b84f
C04 | line | T5\cl1329_keyan11\ndp_t1\r4\export\test_ndpx_03_run01.txt | 43 | contains "RESULT: PASS"
C05 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\policies\policies.py | 299 | contains "training=cfg.as_dict(),"
C06 | line | T5\cl1338_ndp_t1_prep\SUPP01_NDP_T1_RUNTIME_20261223.md | 22 | contains "策略训练改回代码默认的 8 个线程"
C07 | line | T5\cl1338_ndp_t1_prep\DISPATCH_NDP_T1_PREP_20261223.md | 22 | contains "S5 在进程里设成 1"
C08 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 304 | contains "torch_threads=1, interop_threads=1, policy_threads=POLICY_THREADS, blas_threads=1,"
C09 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 359 | contains "with open(root / 'admin/environment.json', 'xb') as f:"
C10 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 430 | contains "result['peak_bytes'] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024"
C11 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 413 | contains "result['seed_peaks'] = progress.peaks"
C12 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_outer.py | 4 | contains "exit code, start/end wall clock, elapsed ns, peak resident KiB, user and system CPU"
C13 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 407 | contains "result['flags_log'] = [list(map(str, x)) for x in flags31.LOG]"
C14 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 408 | contains "result['fde_log'] = [list(map(str, x)) for x in fde33.LOG]"
C15 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 410 | contains "result['seal_log'] = [list(map(str, x)) for x in seal37.LOG]"
C16 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\seal37.py | 3 | contains "策略训练开始之前，把这一颗除策略对照"
C17 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\seal37.py | 16 | contains "<out>/early_seal/<seed>/: actions.jsonl, components.npz, seed.json"
C18 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\seal37.py | 20 | contains "writes <out>/early_seal/<seed>/compare.json"
C19 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\seal37.py | 25 | contains "Every step is in try/except: a failure is logged in LOG"
C20 | line | T5\cl1329_keyan11\ndp_t1\r5\test_seal37_good01.txt | 21 | contains "RESULT: PASS"
C21 | line | T5\cl1329_keyan11\ndp_t1\r5\test_seal37_fault01.txt | 5 | contains "RESULT: PASS"
C22 | line | T5\cl1338_ndp_t1_prep\SUPP03_NDP_T1_WALK36_AND_C_DRIVE_20261224.md | 28 | contains "总峰值不超过 22,372,084 KiB"
C23 | line | T5\cl1338_ndp_t1_prep\SUPP03_NDP_T1_WALK36_AND_C_DRIVE_20261224.md | 16 | contains "读后按窗号补这一列就行，私有行不用改"
C24 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 79 | contains "x["speed"]>=0 and math.isfinite(x["speed"])"
C25 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 66 | contains "Each site's release record confirms this."
C26 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\RELEASE_NDP_T1_DRAFT01_20261224.md | 59c5b9f7dd3e3772f65c7eebf2a824676bde91d59b26816de0520fa35f01635e
C27 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\seal_why_01_call01.txt | 2 | contains "SEAL 20261006 seal ValueError \| truth coordinates or per-frame errors in an item"
C28 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\FILES.json | ad788ba155265eb8c74ba2f0284a59800352fbb469db9f550aaabdaa18576af6
C29 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s7_01_call01.txt | 24 | contains "E4 rc 0 opened_files 10 names ['journal/primary', 'restricted/20261006/seed.json'"
C30 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s7_01_call01.txt | 27 | contains "maxrss_kib 16586728 limit_kib 22372084"
C31 | sha | T5\cl1329_keyan11\ndp_t1\r5\ACCEPTANCE_PLAN_T1_R5_20261224_supp03.md | 5fd547c2516c86cbca71fe6e0cea2a89c695e8413a91806a99b9df777ba6737e
C32 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s7_01_call01.txt | 19 | contains "ROW E2 PASS"
C33 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 27 | contains "E4 rc 0 opened_files 10 names ['journal/primary', 'restricted/20261006/seed.json'"
C34 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 32 | contains "ROW E4 PASS"
C35 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 33 | contains "E5 exit_rc 0 maxrss_kib 16577036 limit_kib 22372084"
C36 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 14 | contains "ROW E1 PASS"
C37 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 51 | contains "ROW E7 PASS"
C38 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s8_admin_01_call01.txt | 27 | contains "["20261006", "sealed"], ["20261006", "compare equal"], ["20261007", "sealed"], ["20261007", "compare equal"], ["20261008", "sealed"], ["20261008", "compare equal"]"
C39 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_R08_RULINGS_20261224.md | 4 | contains "seal36/entry36 换成 seal37/entry37、kit05，批准，写进报告的偏离一节。"
N01 | nocode | 分级说明，不断言代码
```
