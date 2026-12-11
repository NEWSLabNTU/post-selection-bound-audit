# CL749 把关：CL739 交付（v1.3 代码、阶段 0、演练、补充 01–04）——接受为冻结前的候选；三项裁定

级别 1 - 写错的代价是带着一个没发现的问题进入 v1.3 冻结，或把一项检查的失败误判为无害；恢复途径是 v1.3 冻结前还有 GPT 一侧最终差异审阅、pre-launch-gate 的两份文件与负责人签字。本记录不批准任何真实读取。
Action: none
写于 2026-11-28 23:12，审查方（读交接 CL744 [C01] 后的审查会话），skills 发布 `T5\cl635_skills_release_active`。交付：报告 [C02]、冻结记录候选 [C03]、演练摘要 [C04]、覆盖 [C05]、数据结构表 [C06]、候选包 [C07]。先读了判定字段（报告“停下或待审查方定的事”与阶段 0 的结论），再读细节。

## 1 核对表

| 项 | 来源 | 结果 |
|---|---|---|
| 交付清单 | `SHA256SUMS_CL739.txt` 在设备上 `sha256sum -c` | 459 行 OK，无失败 |
| 没读真实收益 | 报告第 0、8 节；会话扫描 `records/scan_session_01.md` | 执行方自报 + 扫描文件；未核（服务器侧只能凭 ssh 记录，审查方没有逐条读 #3104–#3118） |
| 阶段 0 的判定 | `stage0.json` [C08] | 审查方已独立重算（cl748 签字页），相符 |
| 覆盖界的上界 | [C05] 第 1–2 节 | 与审查方 `check_stage0_coverage_run1.txt` 相同（0.03521、0.009413、0.002700） |
| 覆盖的内部一致 | [C05] 身份分布表 | 槽位：身份 33,284 + 400 + 56 + 15 + 5 + 2 + 3 = 33,765，条目 33,284 + 2·400 + 3·56 + 4·15 + 5·5 + 6·2 + 7·3 = 34,370，与条目总数相同；相邻版被覆盖 1,086 ≤ 2 × 605 |
| 等效样本的公式 | `tools/coverage_stage0.py`（d7acc25c…）第 49–60、135–151 行 [C09] | n_corr = (Σw)²/Σ_k W_k²、n_ind = (Σw)²/Σw²，权重 share/14、share/L_w、share/(14·L_w)，与补充 04 r2 第 3、4 项一致 |
| 等效样本的数（槽位加权 0.79–0.80 等） | [C05] 第 3 节 | 未核：要对象编号表与窗口份额，表在 241，本机没有副本；公式已核 |
| 对象编号的持续性 | [C05] 第 6 节 | 代码出处与“跨录制 0 个、≥ 2 窗的身份 489 / 519”为执行方报；与阶段 0 有 246 个共同槽位对象的相邻对一致 |
| P05.gate 的失败 | 测试第 500 行 [C10]、第 506 行 [C11]、运行输出 [C12] | 见第 2 节第 1 条 |
| v1.3 与 v1.2 | `records/compare_v12_v13.out`；冻结记录候选 | 27 个文件相同、`core.py` 一处、新增 11 个（执行方报 + 比较输出） |
| 演练次序与注入 | 演练摘要 [C04] | 执行方报；取回 377 个文件 SHA 一致（执行方报） |

## 2 裁定（审查方决定；第 3 条要负责人确认一句）

1. **P05.gate：接受，不改检查、不重跑。** 门的性质是“第 7 型分位数、严格大于、并列不开”。“严格大于而非大于等于”在并列上的区别已由 P05.gate_must_fail 的构造数（11 个值里 3 个 9 恰在分位数 9.0 上：严格大于开 0 窗、大于等于开 3 窗）检验并通过 [C11][C12]；P05.gate 本身核了分位数与开窗掩码都等于 numpy 第 7 型。失败的只是“夹具里分位数处要有并列”这一附加条件，真实输入上分位数处并列为 0 [C13]，这一分支在真实运行里不会走到。记为已知缺陷。否掉的做法：再造一个有并列的夹具重跑——它检验的东西 must-fail 已经检验过，只多一轮。
2. **网格完整性检查：执行方在 v1.3 定稿时加上**（补充 05）。派生用 `row_off + π·L + ρ` 取源行，网格不完整时会静默取错行；v1.2 已有的检查函数在派生前调用一次即可，必须失败的情形是缺一行的网格被拒绝。它保护的是“置换只在窗内换对象”这一科学约束。
3. **可行性的机器可读行**：签过的字节不改；另写 `FEASIBILITY_RECORD_MACHINE.md` [C14]，逐字转录签字页第 1 节的两项结论为两行，并绑定签字页与签字记录的摘要；解锁点名它。**需负责人确认这份转录**（一句即可）。
4. **其余**：起始时间口径已确认；演练用合成对象编号、真实对象编号只在阶段 0 走过——两项策略的第二族都不跑，对象编号只再用于补充 07 的协方差排位，那段代码要在 v1.3 冻结前用真实编号表加合成收益演练一次；执行方自选的六处口径都接受并照其报告披露，其中条件性后续的触发要求“该策略的第二族可行”，两项都不可行，这一分支在真实运行里不会走到。

## 3 对假设与论文

- 按训练权重、身份内完全相关的最坏情形，P_del 用的槽位级等效样本降到条目独立时的 0.79–0.80，G_direct 的动作对级 0.97 [C05]。这比“3.5% 的条目”更直接地给出对立解释的上限，07 的主句用它；对 P_del 不能写成“可以忽略”。

## 4 读了什么

- 全文：报告、冻结记录候选、演练摘要、覆盖、数据结构表、`coverage_stage0.py` 第 40–151 行 [C09]、测试第 495–516 行 [C10]、`run_planted.py` 第 55–71 行。
- 没读：v1.3 新增模块的全文（`planted.py`、`run_planted.py`、`readout.py`、`driver_planted.py`、`stage0.py` 只读过前几轮引到的段落）、会话扫描全文、ssh 记录、演练取回的 377 个文件。这些留给 v1.3 冻结前的完整阅读（级别 3 读全部）与 GPT 一侧最终差异审阅。

```claims
C01 | sha | T5\cl744_handoff_planted_signal_after_push63_review\HANDOFF_CL744_PLANTED_SIGNAL_AFTER_PUSH63_REVIEW_r2.md | 40a359911bb50ddec2b591739c473230914b5ca10b90aa28b1003285d656b856
C02 | sha | T5\cl739_v1_3_and_stage0_dispatch\REPORT_CL739.md | 5fd725ff41d765a387f91ffc3b614e0670d1bf2e012d02d92fca0e795a80d1aa
C03 | sha | T5\cl739_v1_3_and_stage0_dispatch\FREEZE_RECORD_v1_3_CANDIDATE.md | b5353b35db423677c672c306a580516620dd861e28e15eddb43173ba23963393
C04 | sha | T5\cl739_v1_3_and_stage0_dispatch\REHEARSAL_SUMMARY_CL739.md | 904f57b749d6cff2ad7c2e552ad58c252aa5dbeac1156ee885ed4ce95dfc0eab
C05 | sha | T5\cl739_v1_3_and_stage0_dispatch\records\COVERAGE_STAGE0_REAL.md | edd738932c7332428eaade5a7586a18b3d2e1ae6364937e6142ad44733cec38b
C06 | sha | T5\cl739_v1_3_and_stage0_dispatch\records\DATA_STRUCTURE_DEV_EVAL.md | 5ef281bd29febc71e25d6857d204b0e0603c3081fccd0d42f98d9c9ff318787b
C07 | sha | T5\cl739_v1_3_and_stage0_dispatch\V1_3_PACKAGE_CL739_candidate.tar | dcddc9057d8774b2228d85cd6b0108579991939bfcbb1bfdc5808c932eb47d73
C08 | sha | T5\cl739_v1_3_and_stage0_dispatch\stage0_real_output\stage0.json | cd3f2dae84e973ef4fe1f0deae4f6b541f0256d2c216f0e92381665304c3c60d
C09 | line | T5\cl739_v1_3_and_stage0_dispatch\tools\coverage_stage0.py | 135 | contains "s_comp = math.fsum(v * v for v in comp_w.values())"
C10 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3\code\tests\test_cl739_r2.py | 500 | contains "and self.surf.gate_ties > 0"
C11 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3\code\tests\test_cl739_r2.py | 506 | contains "va = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 9, 9], dtype=float)"
C12 | line | T5\cl739_v1_3_and_stage0_dispatch\records\local_tests_run2.out | 83 | contains "CHECK P05.gate_must_fail"
C13 | line | T5\cl739_v1_3_and_stage0_dispatch\stage0_real_output\STAGE0_REAL_NOTE.md | 18 | contains "分位数 10.737"
C14 | sha | T5\cl749_gate_cl739_delivery\FEASIBILITY_RECORD_MACHINE.md | 5edaea1e2f6d9986d04e4fdba5b53221ffa41a23168bcd09a9e5c38a577fb5c9
```
