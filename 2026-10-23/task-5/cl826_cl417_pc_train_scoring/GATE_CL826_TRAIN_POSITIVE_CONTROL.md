# 把关记录：CL826 训练正对照评分——执行干净，FAIL 成立；r5 规定的三项审计无缺陷，dev 解锁暂停待裁定

级别 1 - 写错的代价是按错误的正对照结论开或挡两臂各一次的 dev 解锁；恢复途径是训练标签不受保护，读数可重算，dev 尚未打开。
Action: none
写于 2026-12-01 11:55，CL765 M_Y terminal originals handoff 会话（负责 CL417 审查），skills 发布 `T5\cl635_skills_release_active`，提交检查 v5。输入：交付报告 [C01]、摘要清单 [C02]、正式读数 [C03]、产物摘要 [C04]、正式 stdout [C05]、243 采集 stdout [C06]、签字设计 r5 [C07]、我的独立重算 [C08][C09]。

## 1 核对表

| 项 | 来源 | 结果 |
|---|---|---|
| 交付摘要清单 164 项 | [C02] | 全部 OK（已核） |
| 本机已交付产物与 241 产物摘要 | [C04] | 日表、逐窗、windows.csv、SUMMARY、READOUT 全部相等；两份 actions.csv 只在 241（各约 3.4 GB），未核内容 |
| P6 补充 01 | [C10][C11] | 四例判定与原因、两个故障翻转全部对上；数值与我事前的日表试算相同（已核） |
| 运行前登记顺序 | [C12][C13][C14] | P6 计划 10:34:17 冻结后才运行；评分计划 r1 10:50:04、r2 10:51:58，均早于对应首次远端执行（已核） |
| 首轮失败与修正 | [C15][C16] | 241 预检在身份核对处 KeyError，键名应为 `anchor_us`；修正后仍比较同一锚点，未放宽；发生在任何标签读取之前（已核） |
| P1 臂序与身份 | [C05][C17] | 左 M_X 检查点 f152b9e2…，右 M_Y 检查点 c1a4580d…；互换反例被拒（已核） |
| P2 文件绑定与同句柄 T1 | [C06][C18][C19] | 打开句柄摘要等于 2a6ff91a…；12,940 窗 × 10 字段逐位通过后才写读标签记录；标签经原 `H5Truth.get` 从同一句柄读取（已核代码与输出） |
| 目标交接 | [C05][C20] | 241 逐项核对 zip 摘要、逐窗组号与逐窗摘要后才评分（已核代码与输出） |
| 只启动一次正式评分 | [C21] | 本线 33 份 SSH 回执里只有 #4945 带 nohup/setsid 启动评分；标签 11:03:56 才到 241，晚于两次预检（已核） |
| 评分覆盖 | [C05] | 两臂各 102 个分片、共 12,940 窗，可评分 12,940；退出码 0（已核，我重数） |
| 范围与删除 | [C22] | 65 条命令、删除匹配 0、写入限本任务目录（执行方扫描读数；底单已读） |
| 读数重算 | [C08][C09] | 我用自写日表代码加绑定的 `band` 重算 J、H、Hdel 的 e_X、e_Y、e、δ：日表差 0，点值与带逐位相同（已核，我重算） |
| 逐窗值来源 | [C09] | 逐窗 J、H 与两臂评分 windows.csv 的对应列完全相等（已核）；Hdel 未单独追到 actions.csv |
| 块映射 | [C09][C23][C24] | 39 个车日各属一块；X 只含车 12、16、17、26、38，Y 只含 35、47；CL799 已按样本键逐窗对两份冻结训练清单核过归属（代码已读；运行在 241，执行方读数） |

## 2 结论

**执行干净。** 判定 FAIL，原因只有一条：e_Y(J) = −7.478 mm ≤ 0。e(J) = 3.447 mm，带 [0.238, 6.451]，下端 > 0；e_X(J) = 14.372 mm [C03][C09]。

**读数结构（推断，依据设计第 135 行的分解 [C25]）。** δ = 10.925 mm，带 [7.71, 13.95]。按窗口平均，M_X 在两块上都比 M_Y 差：X 块 427.3 对 412.0，Y 块 428.2 对 420.8；19 个 X 日中 16 日、20 个 Y 日中 18 日 M_X 更差 [C09]。若两块效应相等，则 m ≈ 10.9 mm、τ ≈ 3.4 mm，即 r5 第 3 节写明的代价情形 |m| ≥ τ [C26]。可识别、不受 m 影响的只有 e；拆开的 τ_X、τ_Y 依赖"效应相等"这一假设，没有被测量。

**逐个去掉（只描述）。** 去掉任一车号或任一日期，e(J) 都在 1.56 到 4.47 mm 之间，e_Y(J) 都在 −8.07 到 −6.69 mm 之间 [C27][N01]。符号不依赖单个车号或日期。

**r5 第 5 节失败行要求的三项审计 [C26]。**
- 块映射：无缺陷（上表末行）。
- 配对：无缺陷（P2、交接、我核对的窗口身份）。
- 台账：无缺陷（P1、P3，动作数等于 CL799）。

按 r5，审计无缺陷时结果照记，dev 解锁暂停，等负责人裁定 [N01]。

**我的建议（待负责人裁定，非已裁定内容）。** 先在两臂都训练过的车日上直接测量 m，再决定是否放行。理由与备选见给负责人的回复 [N01]。

## 3 读取范围

- 全读：交付报告、READOUT、两份 P6 计划与输出、首轮失败回执、两份修正 diff、采集脚本 r2 的 P2 部分、评分脚本 r2 的分片与交接部分、r5 第 1–7 节、CL799 归属核对脚本主体。
- 未读：评分脚本 r2 的 `report_arms` 之外的参数解析段；`cl826_bound.py`；`seal_cl826_delivery.py` 等收尾工具。它们不进入读数，读数已由我独立重算覆盖。
- 未核：两份 actions.csv（只在 241）；我的封存概率文件在受保护目录，本轮不打开，校准行待负责人允许后补 [N01]。

```claims
C01 | sha | T5\cl826_cl417_pc_train_scoring\run_02\REPORT_CL826_TRAIN_POSITIVE_CONTROL.md | 7e839cb8731afd77842bbb27ba48d30175f266bf23bd5c6664b5e19688bdec24
C02 | sha | T5\cl826_cl417_pc_train_scoring\run_02\SHA256SUMS.txt | b50decaf9d13607b622923af8547ca362294d0f758eed401f582dc969a801f49
C03 | sha | T5\cl826_cl417_pc_train_scoring\run_02\terminal_products\241\score\READOUT.json | c6de4fbc8c73c6690286fbbc13a36b0b92374ad57399e62cf8c52239b1b3b545
C04 | sha | T5\cl826_cl417_pc_train_scoring\run_02\terminal_products\241\score\OUTPUTS.json | 9420f0dab6493ad1d4a63766ee7f7022ce2c0c878689805c00d6e723a016dda8
C05 | sha | T5\cl826_cl417_pc_train_scoring\run_02\terminal_products\241\score_control\stdout.txt | 40ef6f8305afc837f9b9f74320ff3d195a6c45f706e10abf07927eb9908c4ccf
C06 | sha | T5\cl826_cl417_pc_train_scoring\run_02\terminal_products\243\capture_control\stdout.txt | 986ae7c363d923cb714e3651e630a5b65c71ced09ee9ad7d6621caeae88ab279
C07 | sha | T5\cl799_cl417_positive_control\DESIGN_CL417_POSITIVE_CONTROL_20261130_r5.md | a542788e6e994b122f444d73733a0eb6dec548920655c75b3e3fb086ef3413d7
C08 | exec | T5\cl826_cl417_pc_train_scoring\gate_recompute\recompute_cl826_d5.py | 031be83525aea24738d8fe7854a85ea7750041790d7ceba6a826c0426992e55c
C09 | sha | T5\cl826_cl417_pc_train_scoring\gate_recompute\recompute.stdout.txt | d6e806908485c4296534c40181fb8d7c92c603cc43118dd7072c89932f23cdb7
C10 | sha | T5\cl826_cl417_pc_train_scoring\run_02\records\p6.stdout.txt | 5aa56a080776f0a5476419fba1b8a531708de75f8b057c998f529744ca3ba0f1
C11 | output | T5\cl826_cl417_pc_train_scoring\run_02\records\p6.stdout.txt | regex ^P6_PASS | exactly 1
C12 | sha | T5\cl826_cl417_pc_train_scoring\run_02\records\p6_pre_run_pins.json | 67eca72ca06649a59c802d844fea3278b9d50fdd82a464d9de1f40e0c2a4e2b9
C13 | sha | T5\cl826_cl417_pc_train_scoring\run_02\records\score_pre_run_pins_r2.json | ffb56f368d23b26422add33bb47821cdc1daf0fd16145cde44dea693dba14cbd
C14 | output | T5\cl826_cl417_pc_train_scoring\run_02\records\score_pre_run_pins_r2.json | regex "frozen_taipei": "2026-12-01T10:51:58\+08:00" | exactly 1
C15 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\4934_10.4.42.241\stdout.txt | 77cba5093904a95176dce93003538cfc232b78dceed4990117fad0490fc29476
C16 | sha | T5\cl826_cl417_pc_train_scoring\run_02\records\cl826_score_train_anchor_fix.diff | e31311e9517233cbdfe69de48e3420ba4d73131f66128a9cd96e482e81d13b49
C17 | output | T5\cl826_cl417_pc_train_scoring\run_02\terminal_products\241\records\p1.stdout.txt | regex ^P1_SWAPPED_REFUSED | exactly 1
C18 | sha | T5\cl826_cl417_pc_train_scoring\run_02\terminal_products\243\capture\history.pass.json | 9dd3ff5ab164b290b894b9f15e26fd5fc118f155dd8d8a6f588598759cf5939f
C19 | line | T5\cl826_cl417_pc_train_scoring\run_02\cl826_capture_targets_r2.py | 144 | contains "values = source.get(wid)"
C20 | sha | T5\cl826_cl417_pc_train_scoring\run_02\records\transfer_cl826_targets.meta.json | ff12fbfd79f924f3ca7bdde51651f5df6d4d029835031d7892193f0c091be636
C21 | sha | T5\cl826_cl417_pc_train_scoring\run_02\records\score_launch_identity.json | bdd829d21de24d46b3e12b77f3a94c6485c644448f73e106acf773eb70535a1c
C22 | sha | T5\cl826_cl417_pc_train_scoring\run_02\records\scope_scan.stdout.txt | a0970a4857be14de2c3bf382f5a4c31c43b3dcf82dfa9320c2fe673c851a9d13
C23 | line | T5\cl799_cl417_positive_control\cl799_build_01\resume_supp01\check_membership_241.py | 49 | contains "expected = {block: False, other: True}"
C24 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\count_train_ego_coverage.py | 20 | contains "ENROLL = (12, 16, 17, 26, 38), (35, 47)"
C25 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 135 | contains "δ = m + (τ_X − τ_Y)/2"
C26 | line | T5\cl799_cl417_positive_control\DESIGN_CL417_POSITIVE_CONTROL_20261130_r5.md | 28 | contains "时即使效应真实也有一块 ≤ 0"
C27 | sha | T5\cl826_cl417_pc_train_scoring\run_02\CL826_OMIT_ONE_POINTS.csv | 8fa142d0d77f6401564d951e45701cab8c0d3f10633814ed8e6cec4ff013af23
N01 | nocode | reviewer's reading of delivered numbers, registered branch wording and recommendation to the owner; not a statement about code behaviour
```
