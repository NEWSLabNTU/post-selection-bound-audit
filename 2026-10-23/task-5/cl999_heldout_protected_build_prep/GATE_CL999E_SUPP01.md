# 把关记录 CL999E 补充 01：四个标志按编号、日期重数与冻结设计相同，标志放行给套用

Tier 1 - 判错的代价是暴露边际表车日归错侧；恢复途径：只读计数，可重做。
Action: none
写于 2026-12-08 10:17，会话「留出线7b」。被审交付 `exec_build\cl999e\REPORT_SUPP01_CL999E.md` [C01]，回执 PASS [C02]。[N01]

| 项 | 依据 | 结果 |
|---|---|---|
| 被计文件是交出去的暴露文件 | 先核摘要等于 9d2ff9bd [C03] | 成立 [N01] |
| 计数方法 | 计数脚本按车日字段拆出编号与日期，取每个编号或日期的第一条标志计，另算组内不一致数 [C04] | 方法对；一致性为 0，所以取第一条与取任一条相同 [N01] |
| 编号在 dev | 原始输出 14 与 13 [C05]；设计 [C08] | 相同 [N01] |
| 编号在训练 | 原始输出 26 与 1 [C06]；设计 [C08] | 相同 [N01] |
| 日期在 dev | 原始输出 29 与 57 [C07]；设计 [C08] | 相同 [N01] |
| 一致性 | 原始输出三项都是 0 [C09] | 成立 [N01] |
| 15 个编号出现在不止一种城市写法下 | 原始输出 [C10] | 不进本判定：两个编号标志不看城市。同城日期标志只取清单城市，且城市字段与属性文件不一致时记未知 [C11]；未知总数 23 已在 CL999E 里 [C12] [N01] |

决定：四个标志放行给套用正式运行。暴露文件 9d2ff9bd 定为套用的暴露输入。[N01]

```claims
C01 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\REPORT_SUPP01_CL999E.md | 068c44f681f8367d7d8ac84ae762abdf634ef48fcca04385a76a2dbd4694fefe
C02 | output | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\CLAIMS_REPORT_SUPP01_CL999E.txt | regex ^RESULT: PASS$ | exactly 1
C03 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6460_10.4.42.241\stdout.txt | 2 | contains "exposure file digest equals 9d2ff9bd: yes"
C04 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\scripts\s1_241_flag_units.sh | 1d2deb587db150706a6f78defd844ecf7ef911ae9daf9852b509c4cea0f8ad15
C05 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6460_10.4.42.241\stdout.txt | 5 | contains "vehicle_seen_dev by vehicle: true 14, false 13, null 0"
C06 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6460_10.4.42.241\stdout.txt | 6 | contains "vehicle_seen_training by vehicle: true 26, false 1, null 0"
C07 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6460_10.4.42.241\stdout.txt | 8 | contains "date_seen_dev by date: true 29, false 57, null 0"
C08 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 232 | contains "资格前，编号在 dev 为见 14／未见 13，编号在训练为 26／1，日期在 dev 为 29／57"
C09 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6460_10.4.42.241\stdout.txt | 9 | contains "differing vehicle_seen_dev 0; with differing vehicle_seen_training 0; dates with differing date_seen_dev 0"
C10 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6460_10.4.42.241\stdout.txt | 10 | contains "vehicles appearing under more than one city label 15"
C11 | output | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\code\assemble_exposure.py | regex own = certified\(holist\[day\]\) if holist\[day\]\[.city.\] == city else None | exactly 1
C12 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\records\st_e_02.txt | 47 | contains "flag same_city_date_seen_training: true 59, false 161, unknown 23"
N01 | nocode | reviewer gate record of CL999E supplement 01: check table and decision
```
