# 把关记录：CL799 训练窗口清单、训练 cache 与两臂台账交付——接受

级别 1 - 写错的代价是正对照用错的窗口、错的归属或不合格的台账去读训练标签；恢复途径是全部产物不读标签、可重建，打分尚未开始。
Action: none
写于 2026-12-01 09:48，CL765 M_Y terminal originals handoff 会话（负责 CL417 审查），skills 发布 `T5\cl635_skills_release_active`，提交检查 v5。输入：交付报告 [C01]、摘要清单 [C02]、终态回执 [C03]、各阶段通过记录 [C04]–[C08]、两臂台账头 [C09][C10]、窗口清单 [C11]、A0 比较输出 [C12]、计数回执 #3242 [C13]。

## 1 核对表

| 项 | 来源 | 结果 |
|---|---|---|
| 交付摘要清单 | [C02]，`sha256sum -c` | 全部 OK（已核） |
| 原进程终态 | [C03] | `EXIT 0 2026-12-01T06:06:40+08:00`，P4/P5 通过行在（已核） |
| P1 清单与 #3242 相等 | 我从 [C11] 重数，对照 [C13] | X 19 车日、57 录制、6,270 窗；Y 20、69、6,670；窗口号 12,940 个互不相同；两块车日无交集（已核，我重算） |
| 块与车号 | 我从 [C11] 按车号统计 | X 只含车 12、16、17、26、38，Y 只含 35、47，与计数脚本登记的两组一致 [C14]；被两臂都删掉的 06.28 两个 X 车日与 06.14 的 veh-35 不在清单里（已核） |
| P2 归属 | [C05] | 两份冻结清单摘要等于 A4 绑定值 [C15]；X 6,270、Y 6,670 全部通过（执行方读数，原件在 241） |
| P3 T1 逐位 | [C06] | 12,940/12,940；cache 头摘要两地一致（执行方读数） |
| P7 盲态 | [C07] | 训练 cache 实际打开的 13 个 H5 字段里没有 `center_gt_trajs`；资格判定只读未来掩码（已核字段清单） |
| P4 两臂同 cache、动作覆盖 | [C04][C09][C10] | 两台账头的 cache 头摘要相同；每臂 X 5,901,922、Y 6,288,255 个动作，合计 12,190,177（已核，与 cache 记录的每臂动作数相等 [C06]） |
| P5 身份与数值约定 | [C09][C10] | M_X 检查点 f152b9e2…、步 413,700；M_Y c1a4580d…、步 411,100；split train、批 128、highest、确定性（已核台账头） |
| P5 自检 | [C08] 与两臂 invariants 原件 | 100 窗（X、Y 各 50）；重复前向 XY 与概率差 0；置换最大 3.77e−5 m 与 1.53e−5 m；批次翻转 2.37e−4 m；Top-1 全一致，都在设计第 252 行容差内 [C16]（已核，我从 invariants 原件重取最大值） |
| P6 基线 | [C12] | 13 条记录一致，本机 A0 报告摘要 433b1018… 与 CL770 的基线相同 [C17]（已核） |

## 2 一处要记下的偏差（不影响接受）

- **规模估算偏低。** CL770 C 按 dev 的每窗动作数线性外推，估每臂 X 3,632,776、Y 3,864,532 个动作 [C18]；实际是 5,901,922 与 6,288,255，多约 63%，训练窗口里的车辆比 dev 窗口多（推断）。两臂台账 11-30 16:18 启动、12-01 06:06 结束，比估算的卡时长得多 [C03][N01]。
- 正对照设计 r5 第 7 节引了那两个估算数，标为估算；数值本身不进判据，不改设计 [N01]。

## 3 结论

接受。下一步按签字的 r5 用训练标签打分并读 e(J)，派发见 `T5\cl826_cl417_pc_train_scoring\DISPATCH_CL826_PC_TRAIN_SCORING.md` [N01]。

```claims
C01 | sha | T5\cl799_cl417_positive_control\cl799_build_01\resume_supp01\REPORT_CL799_TRAIN_WINDOW_LEDGERS.md | 0e6f6b1f5fb765e1470b4eecdd451b30b4db7c9f9422d9faaabff896458b447f
C02 | sha | T5\cl799_cl417_positive_control\cl799_build_01\resume_supp01\SHA256SUMS.txt | 0e8b1f4eb4eb582790f8b31adbc08f92023b034e48bad8d786207123e938f3ab
C03 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\4731_10.4.42.241\stdout.txt | regex ^EXIT 0 2026-12-01T06:06:40\+08:00$ | exactly 1
C04 | sha | T5\cl799_cl417_positive_control\cl799_build_01\resume_supp01\terminal_products\ledger\ledgers.pass.json | dd42044667ae3b9d86a7b5c8e99844aff201dc5e4b619726f9c01edc87542668
C05 | sha | T5\cl799_cl417_positive_control\cl799_build_01\resume_supp01\terminal_products\ledger\membership.pass.json | 39fb1d68d1687bbdf0463946d1811862cec6be48ec9771a3f4260cce20e3d07f
C06 | sha | T5\cl799_cl417_positive_control\cl799_build_01\resume_supp01\terminal_products\cache_build\cache.pass.json | 90d61f1067334fbab3f7c03825ad3b463619b31af05716da8c3e12f549a3d605
C07 | output | T5\cl799_cl417_positive_control\cl799_build_01\resume_supp01\terminal_products\cache_build\cl131_cache.stdout.txt | regex ^h5_fields_opened \['center_objects_id', 'center_objects_type', 'center_objects_world', 'map_center', 'map_polylines', 'map_polylines_center', 'map_polylines_mask', 'obj_trajs', 'obj_trajs_last_pos', 'obj_trajs_mask', 'obj_trajs_pos', 'scenario_id', 'track_index_to_predict'\] | exactly 1
C08 | output | T5\cl799_cl417_positive_control\cl799_build_01\resume_supp01\terminal_products\ledger\ledgers.pass.json | regex "status": "P4_P5_PASS" | exactly 1
C09 | sha | T5\cl799_cl417_positive_control\cl799_build_01\resume_supp01\terminal_products\ledger\M_X\ledger\HEADER.json | de2eb9143ae3ec4d893e00fbdce6f88374fa25bc416c574be881c7c5082043b1
C10 | sha | T5\cl799_cl417_positive_control\cl799_build_01\resume_supp01\terminal_products\ledger\M_Y\ledger\HEADER.json | 18becf5375a630aecf131354ef256589844b127e8a95bc0c672e7d4ffdc65b11
C11 | sha | T5\cl799_cl417_positive_control\cl799_build_01\resume_supp01\selection_exports\windows.csv | 6de96732d762231529439c25d2c31cde2eb6efc346da99f69db1d867190f8479
C12 | output | T5\cl799_cl417_positive_control\cl799_build_01\resume_supp01\records\a0_comparison.stdout.txt | regex ^P6_PASS .*"local_report_sha256": "433b1018291beaf862e60cc26438c049b78ddb786ced40f917f929e221b59040", "records": 13\}$ | exactly 1
C13 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\3242_10.4.42.243\stdout.txt | 3a93b5c0d7a9ab26a292fced09df77de0b9d08f417d02f673ef74a21b3d6f466
C14 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\count_train_ego_coverage.py | 20 | contains "ENROLL = (12, 16, 17, 26, 38), (35, 47)"
C15 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\read_241_a4_sequence.sh | 23 | contains "db89a81c"
C16 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 252 | contains ":4096:8"
C17 | sha | T5\cl770_cl417_eval_implementation\GATE_CL770_A_B_C_DELIVERY.md | 5af3c6c60de38a70ca31152e4c00e944f9dbfc8779b73a4cd235053b60f6fcc0
C18 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\REPORT_CL770_B_AND_C.md | 29 | contains "3,632,776"
N01 | nocode | reviewer's account of scale and next step; no statement about what code does
```
