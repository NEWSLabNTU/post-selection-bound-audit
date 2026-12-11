# CL999E 补充 01 报告：按不同编号、不同日期重数，三组都与冻结设计的资格前计数相同，一致性不一致数都是 0 [C01][C05][C06][C08][C09]

Tier 1 - 判错的代价是四个车日标志的 dev 或训练定义与冻结设计不同，接标签后暴露边际归错侧；恢复途径：本次只读计数，没改任何文件，接标签前可重做。[N01]
Action: none
写于 2026-12-08 10:03，执行会话「留出H5前提」。补充 01 [C01]，回执 [C02][C03]。交给「留出线7b」。[N01]

## 0 结论

- 三组都相同，一致性都是 0，没有触发停止条件。按补充第 2 节，下一步归 7b。[N01]

| 组 | 本次（241 上的暴露文件） | 冻结设计资格前 [C10] | 结论 |
|---|---|---|---|
| 编号在 dev（不同车辆编号） | 见 14 ／ 未见 13 | 14 ／ 13 | 相同 |
| 编号在训练（不同车辆编号） | 见 26 ／ 未见 1 | 26 ／ 1 | 相同 |
| 日期在 dev（不同日期） | 见 29 ／ 未见 57 | 29 ／ 57 | 相同 |

- 表中本次读数出处：编号在 dev [C05]，编号在训练 [C06]，日期在 dev [C08]。不同车辆编号 27 个 [C04]，不同日期 86 个 [C07]，三个标志都没有 null。[N01]
- same_city_date_seen_training 在设计里没有资格前计数，按补充不比。[N01]

## 1 第 0 步

- 补充回执 _2 为 PASS，记的摘要等于收到的字节 [C02][C03]。另有一份 REFUSE 的旧回执，记的是另一个摘要，不是这份文件。[N01]
- 补充里的理由，没有被文件反驳的：冻结设计第 7 节第 6 条确有这三组资格前计数 [C10]；daily_flags 共 243 个车日 [C11]。[N01]

## 2 做法与读数

- 在 241 上只读，没有写任何文件 [C12]。暴露文件摘要先核为 9d2ff9bd [C13]。[N01]
- 从 daily_flags 的 vehicle_day 字段取日期与车辆编号：243 个车日，格式不符的 0 个 [C14]。[N01]
- 一致性：同一编号的所有车日，vehicle_seen_dev 不一致的编号 0 个，vehicle_seen_training 不一致的编号 0 个；同一日期的所有车日，date_seen_dev 不一致的日期 0 个 [C09]。所以按编号、按日期取一个值不会有歧义。[N01]
- **附带观察（不进判定）**：有 15 个车辆编号出现在不止一种城市写法下 [C15]。我没有核对原因；可能是因为一部分车日的城市写作“未认证”。两个编号标志按编号判定，与城市无关，所以不影响上面三组。[N01]
- 输出只有计数，不含编号、日期、录制名或时间戳。调用是 #6460 [C16]，脚本摘要已记在 sent_scripts_sha.txt [C17]。[N01]

```claims
C01 | sha | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_01_CL999E.md | c28463446440e3df6d93ba03725a7647b973b7bed4181dd48d6f3d54b05b4251
C02 | output | T5\cl999_heldout_protected_build_prep\CLAIMS_SUPPLEMENT_01_CL999E_2.txt | regex ^RESULT: PASS$ | exactly 1
C03 | line | T5\cl999_heldout_protected_build_prep\CLAIMS_SUPPLEMENT_01_CL999E_2.txt | 2 | contains "c28463446440e3df6d93ba03725a7647b973b7bed4181dd48d6f3d54b05b4251"
C04 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\records\s1_241_flag_units_console.txt | 4 | contains "distinct vehicle numbers 27"
C05 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\records\s1_241_flag_units_console.txt | 5 | contains "vehicle_seen_dev by vehicle: true 14, false 13, null 0"
C06 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\records\s1_241_flag_units_console.txt | 6 | contains "vehicle_seen_training by vehicle: true 26, false 1, null 0"
C07 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\records\s1_241_flag_units_console.txt | 7 | contains "distinct dates 86"
C08 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\records\s1_241_flag_units_console.txt | 8 | contains "date_seen_dev by date: true 29, false 57, null 0"
C09 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\records\s1_241_flag_units_console.txt | 9 | contains "consistency: vehicles with differing vehicle_seen_dev 0; with differing vehicle_seen_training 0; dates with differing date_seen_dev 0"
C10 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 232 | contains "资格前，编号在 dev 为见 14／未见 13，编号在训练为 26／1，日期在 dev 为 29／57"
C11 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\records\st_e_02.txt | 49 | contains "vehicle days in daily_flags 243"
C12 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\scripts\s1_241_flag_units.sh | 1d2deb587db150706a6f78defd844ecf7ef911ae9daf9852b509c4cea0f8ad15
C13 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\records\s1_241_flag_units_console.txt | 2 | contains "exposure file digest equals 9d2ff9bd: yes"
C14 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\records\s1_241_flag_units_console.txt | 3 | contains "vehicle days 243; vehicle_day fields not of the form date_veh-N 0"
C15 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\records\s1_241_flag_units_console.txt | 10 | contains "vehicles appearing under more than one city label 15"
C16 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\records\s1_241_flag_units_console.txt | 13 | contains "[ssh_log] #6460 host=10.4.42.241 rc=0"
C17 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\records\sent_scripts_sha.txt | 11 | contains "1d2deb587db150706a6f78defd844ecf7ef911ae9daf9852b509c4cea0f8ad15"
N01 | nocode | executor report of CL999E supplement 01: step 0, recount of three flags by distinct vehicle and date, comparison with frozen pre-eligibility counts
```
