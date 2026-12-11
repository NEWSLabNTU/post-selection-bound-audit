# CL999E 派发：留出暴露普查（紧、宽两档命中窗与四个车日标志），产出套用要读的暴露文件

Tier 1 - 判错的代价是暴露分层表剔错窗口或车日归错侧；恢复途径：普查只读锚点时刻的自车位置与登记元数据，不读未来，可在新目录重做。
Action: run run_db_anchor_census.py [C01]
写于 2026-12-08 08:51，会话「留出线7b」。收件方：执行会话「留出H5前提」，最近交付 `exec_build\cl999d\REPORT_CL999D.md` [C02]。负责人同意先写本派发 [C03]。[N01]

## 0 依据与要守的约束

- 登记 8.2：7b 批准后、接标签前，按已绑定的训练池、dev 录制元数据和获批留出录制元数据，比对车辆编号、日期与认证城市，冻结四个车日标志 [C04]。[N01]
- 同一条要求：用可核实的历史自车锚点，在同一认证城市、同一米制平面、同一绝对时基下比对原正式训练名单。紧档距离不超过 100 m 且时间差不超过 10 s，宽档 300 m、60 s，两档都含等号；命中窗的安全键与不可判定的覆盖分别封存 [C05]。[N01]
- 三个系统用同一剔除集合 [C06]；未知状态单列计数，不归入任一侧 [C07]；同城同日按存在性判定，有一条核实命中即见过，有未决候选记不可判定，候选全部可排除才是未见 [C08]。[N01]
- 不碰未来：只读每个锚点那一刻的自车位置与地图名，不读锚点之后的任何帧。坐标留在 243，只发布安全键、状态与计数。[N01]
- 不打印录制名、时间戳或坐标；报告只写计数、摘要与判定。[N01]

## 1 怎么做

1. **走查（只读）**：通读 dev 普查脚本 [C01] 及其 243 启动脚本 [C09]，列出它读的每个输入与摘要、门槛、城市认证集合、状态名 [C10][C11]。核 243 上训练侧输入仍等于当时的摘要；核留出侧输入都在：正式根的解开数据库（构建没删）、Task B 与 Task D 产物、解密的清单。[N01]
2. **复制件**：照 Task B、D 的办法，由 dev 脚本复制出留出版，只改三处：窗口一侧换成 4817 个留出窗口（以 241 上的逐窗属性文件为窗口全集 [C12]）；dev 的解盲许可换成核已签 7b 批准记录的摘要 [C14]；数据库根对窗口一侧指向正式根的解开数据库。训练一侧、两档门槛、城市认证集合、状态名一律不改。行差另交。[N01]
   命中只按原正式训练名单判定，即脚本的第一个名单 m0（原生正式成员，每个训练锚点都带这一位）[C13][C19]；mX、mY 两位照算，不进剔除。[N01]
3. **正对照**：复制件以 dev 方式跑 dev 输入，安全命中键文件与逐窗逐日状态文件与 dev 当时的产出逐字节相同 [C15][C16]。必败情形由你的验收计划定，计划在第一次运行前记摘要。[N01]
4. **留出普查**：两档各给每个窗口一个状态（核实命中、核实未命中、不可判定）。[N01]
5. **四个车日标志**：对属性文件里每个（城市，车日），按登记 8.2 的四项给 true、false 或未知：车辆编号见于 dev、见于预测器训练、日期见于 dev、同城日期见于预测器训练。车辆编号与日期从车日字段取；城市只认认证状态，未认证即该项未知。[N01]
6. **组装暴露文件**：字段照套用的读法 [C17][C18]：`daily_flags`（每项含 `day` 为 [城市, 车日]、`vehicle_seen_dev`、`vehicle_seen_training`、`date_seen_dev`、`same_city_date_seen_training`，未知写 null）、`tight_hit_keys`、`wide_hit_keys`、`pipeline_sha256`（复制件摘要）。另加两档的不可判定键与覆盖计数。自查三件：紧档命中键是宽档的子集，宽档是 4817 个窗口的子集；`daily_flags` 的车日集合等于属性文件的（城市，车日）集合；文件按摘要复制到 241 写入目录的 inputs 下。[N01]
7. **结束读数**：清单编号在本轮所有调用的请求与输出里出现 0 次。[N01]

## 2 报告只写这些

- 两档各自的核实命中、核实未命中、不可判定窗口数，及涉及的车日数。[N01]
- 四个标志各自的 true、false、未知车日数。[N01]
- 暴露文件在 243 与 241 的摘要，复制件与行差的摘要，正对照判定。[N01]

## 3 停下的情形

- 正对照不相同、训练侧任一输入摘要变了、窗口全集不等于 4817、子集关系不成立：停下报告，不改已绑脚本，不把检查改到通过。[N01]
- 不懂的地方停下问，不猜。交报告过提交检查；下一步归我：把暴露文件写进套用正式运行的 WALK、EVIDENCE 与派发。[N01]

```access
READ   | pc  | T5\cl999_heldout_protected_build_prep
READ   | pc  | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation
READ   | pc  | T5\cl413_rulings_1635_freeze_heldout
READ   | pc  | T5\cl410_rulings_1539_freeze_exposure
READ   | pc  | T5\cl965_heldout7b_apply_entry\exec
READ   | pc  | T5\cl997_heldout7b_approval_package
WRITE  | pc  | T5\cl999_heldout_protected_build_prep\exec_build
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 243 | /mnt/disk1/thsxw/unitraj_av2_v1
READ   | 243 | /mnt/disk1/thsxw/cl417_exposure
WRITE  | 243 | /mnt/disk1/thsxw/unitraj_av2_v1/cl999_ho7b_exposure
READ   | 241 | /home/thsxw/cl999_ho7b_decision
WRITE  | 241 | /home/thsxw/cl999_ho7b_decision/inputs
```

```claims
C01 | exec | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\executor_delivery\run_db_anchor_census.py | 4f3f150eb5caf728c59d6995c069fb11de11d1b1b5a133ad274cd6b1bd440ba0
C02 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\REPORT_CL999D.md | 11dadc3233be66fc26ff305467cc4d56f5a089e03ba2d0cf88adcdee822e4815
C03 | ruling | T5\cl999_heldout_protected_build_prep\OWNER_MESSAGE_2026-12-08_0847.txt | 2 | contains "可以，先写暴露普查的派发。"
C04 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 163 | contains "按已绑定的训练池、dev 录制元数据及获准留出录制元数据"
C05 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 163 | contains "分别封存命中窗的安全键及不可判定覆盖"
C06 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 165 | contains "三个正式系统使用同一剔除集合"
C07 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 322 | contains "未知状态单列计数"
C08 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 230 | contains "同城同日标志按存在性判定"
C09 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\executor_delivery\run_db_anchor_census_243.sh | a6775fa222e78670a8ce69988b6521c59551447a6cb5c46a1cab1434a69efa06
C10 | line | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\executor_delivery\run_db_anchor_census.py | 31 | contains "(100, 10_000_000)"
C11 | line | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\executor_delivery\run_db_anchor_census.py | 407 | contains "verified_hit"
C12 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\s2_241_decrypt_prep_console.txt | 22 | contains "window_attributes.csv bytes 495319 sha256 c4add5b3d1ecf29cd94853b77865d154e1a2b8b1d451ab9d444fd6089e6aa430"
C13 | line | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\executor_delivery\run_db_anchor_census.py | 29 | contains "LISTS = ("
C19 | line | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\executor_delivery\run_db_anchor_census.py | 171 | contains "bits = 1 "
C14 | sha | T5\cl997_heldout7b_approval_package\APPROVAL_RECORD_7B_SIGNED.md | 14ecc30ad46600b984a77e89b26554b3bd3d8b1878e371c6709e08e9adb04e8a
C15 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\executor_delivery\SAFE_HIT_KEYS.json | 2ddc69f5963d7e6cf9aecf7245b39e1218326d06f32bd0e29c48ad3d6371f652
C16 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\executor_delivery\SAFE_WINDOW_AND_DAY_STATES.json.gz | fbac1787a3d0266a92e20fa5a348668a1d2d275ed12ee6ea98efcf0681414578
C17 | line | T5\cl965_heldout7b_apply_entry\exec\prejoin.py | 58 | contains "('daily_flags', 'tight_hit_keys', 'wide_hit_keys', 'pipeline_sha256')"
C18 | line | T5\cl965_heldout7b_apply_entry\exec\apply_dev_retry.py | 96 | contains "'same_city_date_seen_training': None"
N01 | nocode | basis, constraints, steps, report contents and stop conditions of the held-out exposure census
```
