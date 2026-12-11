# 把关记录 CL999E：留出暴露普查交付通过；四个标志交给套用前，先补一次按编号、日期的定义核对

Tier 1 - 判错的代价是暴露分层表剔错窗或车日归错侧；恢复途径：普查与组装都可在新目录重做，不读真值。
Action: none
写于 2026-12-08 10:01，会话「留出线7b」。被审交付 `exec_build\cl999e\REPORT_CL999E.md` [C01]，回执 PASS [C02]。[N01]

## 1 核对表

| 项 | 依据 | 结果 |
|---|---|---|
| 验收计划在第一次运行前记下 | PLAN_SHA256 记于 PC 时钟 09:25:16 [C03]；启动作业的调用 #6448 在 PC 时钟 09:27:14 开始 [C04] | 成立。报告说 243 比 PC 慢约 1 分钟；按 #6448 开始时刻与 243 作业起点 09:24:00 [C05] 算，约慢 3 分钟。这一处报告写错，不影响判定 [N01] |
| 副本只改窗口一侧 | 逐行差异 [C06]：改动限于模式开关、留出窗口读入、许可、数据库根、只属开发的残差计数；两档门槛、名单、城市认证、命中判定未在差异内 [C07][C08] | 成立 [N01] |
| 剔除只按原正式训练名单 | 组装脚本只取 m0 命中键 [C09]，文件记 exclusion_list 为 m0 [C10] | 成立，合登记第 165 行 [C11] [N01] |
| 正对照 | 两个文件逐字节等于开发产物 [C12][C13] | PASS [N01] |
| 必败情形 | 批准副本改字节、属性文件删行，均 rc 1 且无输出 [C14][C15] | 成立 [N01] |
| 同城同日存在性规则 | 组装脚本第 100 至 107 行：自身城市未认证记未知；同日有同城认证记录记真；否则同日有未认证记录记未知；否则记假 [C16] | 与冻结设计第 230 行一致 [C17]。报告里第 23 个未知的来历是推断，但值由这段代码定，不需另核 [N01] |
| 套用时车日覆盖的风险 | prejoin 要求合格键等于批次键 [C18]，标志车日等于批次车日 [C19]；r2 入口要求合格安全键等于批次键 [C20]，合格数为 4817 [C21]；批次城市取同一份属性文件 [C22] | 在绑定配置下批次就是全部 4817 窗，243 个车日，不会失败；裁剪不需要。写进套用 WALK 作一行 [N01] |
| 换掉生产清单核对 | 副本改为核对转换场景文件存在 [C23] | 接受：窗口的令牌与数据库路径仍由 Task B 与 Task D 两处交叉核对 [C24]；场景清单本由 Task D 生成，原样核对只是循环 [N01] |
| 四个标志的定义 | 报告给的是车日数 [C25]；冻结设计有资格前按编号、日期的计数 [C26] | 未比。补充 01 让执行方按不同编号、不同日期重数，与设计比 [N01] |

## 2 决定

- 普查、命中键与覆盖计数通过。四个标志在补充 01 的三组数相同后，才交给套用正式运行。[N01]
- 执行方自修的工具（提取器 r2、接收脚本 r3、计数脚本 r3）都在执行方权限内，改名留版，不涉科学约束。[N01]

```claims
C01 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\REPORT_CL999E.md | dc177f9d7a66749b40a4099a32f3d4fb904a3a4f78696693e7bdaf757c0c1e33
C02 | output | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\CLAIMS_REPORT_CL999E_2.txt | regex ^RESULT: PASS$ | exactly 1
C03 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\records\PLAN_SHA256.txt | 1 | contains "recorded 2026-12-08 09:25:16 before the first run"
C04 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6448_10.4.42.243\meta.json | regex .start.: .2026-12-08T09:27:14 | exactly 1
C05 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\records\st_e_02.txt | 3 | contains "2026-12-08 09:24:00 job start"
C06 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\DIFF_CL999E_CENSUS_COPY.diff | 4e239961e6ef7f8ce9880a96abafb6f1f35322df10e8646265e020ae031142d0
C07 | output | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\DIFF_CL999E_CENSUS_COPY.diff | regex ^[-+]LEVELS | exactly 0
C08 | output | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\DIFF_CL999E_CENSUS_COPY.diff | regex ^[-+]LISTS | exactly 0
C09 | output | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\code\assemble_exposure.py | regex sorted\(hits\[.tight.\]\[.m0.\]\) | exactly 1
C10 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\code\assemble_exposure.py | 164 | contains "exclusion_list"
C11 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 165 | contains "各自只剔除核实命中原训练名单的窗"
C12 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\records\st_e_02.txt | 28 | contains "bytes equal to dev run: yes"
C13 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\records\st_e_02.txt | 29 | contains "bytes equal to dev run: yes"
C14 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\records\st_e_02.txt | 6 | contains "neg_appr end rc 1"
C15 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\records\st_e_02.txt | 8 | contains "neg_attrs end rc 1"
C16 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\code\assemble_exposure.py | 104 | contains "elif None in cands:"
C17 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 230 | contains "同城同日标志按存在性判定"
C18 | line | T5\cl965_heldout7b_apply_entry\exec\prejoin.py | 56 | contains "tuple(eligibility['keys']) != batch.keys"
C19 | line | T5\cl965_heldout7b_apply_entry\exec\prejoin.py | 64 | contains "!= day_keys"
C20 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r2.py | 388 | contains "!= list(batch_keys)"
C21 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | regex .qualified.: 4817, | exactly 2
C22 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r2.py | 460 | contains "cities = tuple(row['city'] for row in rows)"
C23 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\code\ho7b_db_anchor_census.py | 289 | contains "out/scenarios"
C24 | output | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\DIFF_CL999E_CENSUS_COPY.diff | regex Task B anchor identity differs | exactly 1
C25 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\records\st_e_02.txt | 44 | contains "flag vehicle_seen_dev: true 186, false 57, unknown 0"
C26 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 232 | contains "编号在 dev 为见 14／未见 13"
N01 | nocode | reviewer gate record of the CL999E delivery: check table and decision
```
