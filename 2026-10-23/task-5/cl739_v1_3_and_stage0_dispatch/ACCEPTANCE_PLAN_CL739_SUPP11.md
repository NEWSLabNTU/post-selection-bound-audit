# ACCEPTANCE_PLAN_CL739 补充 11（85ec88de…）

运行前写定，摘要记于 `records/acceptance_plan_digest_r12.txt`。依据：补充 11 第 1、2 节。

## 做法

- `tools/make_final_tree.py`（构建工具，不是检查）由 `v1_3_r5/code` 复制出 `v1_3_final/code`，只改两处：
  - `run_planted.py` 第 48 行：注释由脚本从 `records/s3_durations_run1.out`（9837efdf…）读出 G、P 两组的最大时长并算倍数后写入，行数不变。
  - `inputs/addendum07_bound.md`：换成 07 冻结候选 `cl782…\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_v1_0_FREEZE_CANDIDATE.md`（cc02811c…）的确切字节。
- 打包用 `tools/build_tar.py`，新包名 `V1_3_PACKAGE_CL739_final.tar`。
- 修订的 P34 是 `tools/test_cl739_supp11_p34.py`，放在包外：性质 1 只许包里两个文件不同。241 上它放在 `tools_final/`，运行时以 `code_final` 为工作目录、`tools_final` 加进 PYTHONPATH。
- 241：新子目录 `code_final`、`tools_final`、`tmp_final`，运行目录 `runs/s11_final_P`、`runs/s11_final_G`。部署前另做一次只读核对：`code_r2`、`code_r4`、`code_r5b`、`runs/s09_r5b_*`、`runs/s07_r2_*` 都在，新路径都不在。启动方式照真实链：`nohup setsid … &`。

## 检查与性质

| # | 性质 | 检查（运行前 SHA 见摘要） | 期望与来源 | 必须通过 | 必须失败 |
|---|---|---|---|---|---|
| 1 | 最终包与 r5 只差两个文件：`run_planted.py` 只改第 48 行注释，语法树相等；07 副本等于冻结候选；其余逐字节相同 | `tools/check_final_package.py v1_3_r5/code v1_3_final/code 07冻结候选` | 差异文件恰为这两个；`ast.dump` 相等；只有第 48 行不同、行数相同；07 副本摘要 = cc02811c…（补充 11 第 1 节第 1 条） | 最终树 | 改一个非注释记号（3600→3601）：语法树不同；07 副本改一个字节：摘要不同；第三个文件多一个字节：范围不合 |
| 2a | 最终包在 241 上照真实链方式跑测试，行为与 r5 相同 | 补充 09 r3 第二次运行跑过的各项（`test_cl739_supp09_r3_fix1` 的 P28R、P33；`test_cl739_supp08_r2` 的 P27、P29–P32；`test_cl739_supp07`；`test_cl739_r2.P03FamilyOne`），P34 换成包外的 `test_cl739_supp11_p34.P34FFinalVsR4` | 各项照原期望通过。P34F：r4 的每个文件在最终运行里逐字节相同（读数文件除外），读数只有 `.addendum07_sha256` 不同，其值等于包内副本摘要、不是测试值 ece1c6bb…，r4 一侧是测试值（补充 11 第 1 节第 2 条） | 241 运行 | P34F 内：读数另改一个字段，判不合；摘要仍是测试值，判不合 |
| 2b | 恒等组：05 输出与 r2 逐字节相同；读数与 `s09_r5b_*` 只差 `addendum07_sha256`，其值 = 冻结候选摘要 | 241 上 `compare_r2_r3_outputs.py`（0c8e6432…，s07_r2 对 s11_final），原始差异用 `compare_readings_r3_r4.py`（1b5c54cb…，s09_r5b 对 s11_final）；取回后在本机跑 `tools/check_readings_final_vs_r5b.py` | 两项策略 `RESULT=SAME`；判定：差异路径恰为 `[.addendum07_sha256]`，值 = cc02811c…，r5b 一侧是测试值 | 两项策略 | 读数另改一个字段：判不合；值仍是测试值：判不合 |
| 3 | `FREEZE_RECORD_v1_3.md` 由定稿稿改出，只改标题、在第 2 行后插入新的取代说明、勘误行的最后一句 | `tools/scope_freeze_record_v1_3.py 定稿稿 FREEZE_RECORD_v1_3.md` | 标题以“# 策略流程代码 v1.3 冻结记录”开头、不含“候选 r5”；第 2 行后只插入、不删除；勘误行“16.8 倍）。”之前逐字相同，最后一句含“已在最终部署包里改正”；其余逐行相同（补充 11 第 1 节第 3 条） | 正式记录 | 在“种子表”标题里加一个空格：判不合 |
