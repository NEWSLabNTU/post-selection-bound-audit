# CL999E 补充 01：用冻结暴露设计里的资格前计数，核对四个标志的定义（只计数）

Tier 1 - 判错的代价是四个车日标志用了与冻结设计不同的“dev”或“训练”定义，接标签后暴露边际表全部归错侧；恢复途径：只读计数，不改任何文件，接标签前可重做。
Action: read-only
写于 2026-12-08 10:01，会话「留出线7b」。收件方：执行会话「留出H5前提」，最近交付 `exec_build\cl999e\REPORT_CL999E.md` [C01]。[N01]

## 0 为什么要这一步

- CL999E 已过闸（正对照逐字节相同，自检通过）[C02]。四个标志的数值由 assemble_exposure.py 按车日计 [C03]，报告给的是车日数 [C04]。[N01]
- 冻结暴露设计第 7 节第 6 条记了资格前的三组计数，单位是不同车辆编号和不同日期：编号在 dev 见 14、未见 13，编号在训练 26 与 1，日期在 dev 29 与 57 [C05]。[N01]
- 合格集合是全部 4817 窗、243 个车日 [C06][C07]，所以资格前和现在是同一总体。按不同编号、不同日期重数，三组应当与设计相同。相同，说明“dev”“训练”两个来源与设计当时用的一致；不同，说明定义有偏，标志不能交给套用。[N01]

## 1 做什么

1. 在 241 的 `W/inputs/exposure_ho7b.json`（或 243 上的同一文件）上只读，先核摘要等于 CL999E 的 9d2ff9bd [C08]。[N01]
2. 从 `daily_flags` 的车日字段取车辆编号和日期，按不同编号、不同日期分别计：[N01]
   - 不同车辆编号总数；其中 `vehicle_seen_dev` 为真、为假各多少；`vehicle_seen_training` 为真、为假各多少；
   - 不同日期总数；其中 `date_seen_dev` 为真、为假各多少；
   - 一致性：同一编号的所有车日，两个编号标志取值是否都相同；同一日期的所有车日，`date_seen_dev` 是否都相同（各报不一致的个数，应当是 0）。[N01]
3. 与设计的三组数对比，逐组写相同或不同 [C05]。`same_city_date_seen_training` 设计里没有资格前计数，这一项不比。[N01]

## 2 报告与停下

- 报告只写计数和对比结论，不打印编号、日期、录制名或时间戳。[N01]
- 任一组不同，或一致性不为 0：停下报告，不改暴露文件，不改 assemble_exposure.py，也不改普查副本；由我判断定义差在哪里。[N01]
- 三组都相同：报告即可。下一步归我，写套用正式运行的 WALK、EVIDENCE 和派发。[N01]

```access
READ   | pc  | T5\cl999_heldout_protected_build_prep
READ   | pc  | T5\cl410_rulings_1539_freeze_exposure
WRITE  | pc  | T5\cl999_heldout_protected_build_prep\exec_build
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 241 | /home/thsxw/cl999_ho7b_decision/inputs
READ   | 243 | /mnt/disk1/thsxw/unitraj_av2_v1/cl999_ho7b_exposure
```

```claims
C01 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\REPORT_CL999E.md | dc177f9d7a66749b40a4099a32f3d4fb904a3a4f78696693e7bdaf757c0c1e33
C02 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\records\st_e_02.txt | 30 | contains "POSITIVE CONTROL VERDICT: PASS"
C03 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\code\assemble_exposure.py | 93 | contains "for city, day in sorted(attr_days):"
C04 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\records\st_e_02.txt | 44 | contains "flag vehicle_seen_dev: true 186, false 57, unknown 0"
C05 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 232 | contains "资格前，编号在 dev 为见 14／未见 13，编号在训练为 26／1，日期在 dev 为 29／57"
C06 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | regex .qualified.: 4817, | exactly 2
C07 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\records\st_e_02.txt | 49 | contains "vehicle days in daily_flags 243"
C08 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\records\e5_241_receive_console.txt | 8 | contains "sha256 9d2ff9bd7b8f09fb79576e3ed1960c003c0a9d2987a2c5c9ab927908cb1f3ec6"
N01 | nocode | reason, steps, report contents and stop conditions of the definition check against the frozen pre-eligibility counts
```
