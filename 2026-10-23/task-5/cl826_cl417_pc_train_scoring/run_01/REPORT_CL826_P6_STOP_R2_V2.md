# CL826 r2 读训练标签前停止报告

**结论 STOP。** P6 两块都正的合成正例预期 PASS，原 D5 实际返回无带，按签字判据得到 FAIL。正式训练正对照的 e(J)、带、块点值及共同有效日尚待评分。训练标签和 dev 资产打开次数均为 0。[C01][C06][C07][C11][C12]

级别 2。P6 的通过是本次训练标签评分的进入条件。
Action: run
Written 2026-12-01 10:22

## 1 P6 原始观察

台北时间 2026-12-01 10:17:34–10:17:36 在本机执行。使用 CL799 冻结表的 12,940 个唯一窗口号及其原车日、录制、块。逐窗 J 全为合成，所有注入发生在原边际差计算之前。把 r2 的 a 取为同一正数 2 mm，原始 J 基线取 32 mm。无带例保留按 UTF-8 字节序排列的首四个 X 块车日，Y 块仍用完整支撑。[C01][C05][C06][C09][C10][C13][C14][C15]

| P6 合成情形 | 共同有效车日 X / Y | e_X(J) mm | e_Y(J) mm | e(J) mm | e(J) 带 | r2 预期 / 实际 [C01] |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| 两块都正 | 19 / 20 | +2 | +2 | +2 | 不可用，observed_se_zero | PASS / FAIL [C07] |
| 交换左右臂 | 19 / 20 | −2 | −2 | −2 | 不可用，observed_se_zero | FAIL / FAIL [C08] |
| (+3, −1) | 19 / 20 | +3 | −1 | +1 | 不可用，observed_se_zero | FAIL / FAIL [C09] |
| X 块仅四日 | 4 / 20 | +2 | +2 | +2 | 不可用，insufficient_days | FAIL / FAIL [C10] |

正例的日表在 X 块只取 +2，在 Y 块也只取 +2。录制等权及车日等权保留这两个常数。原 d5.band 按各块的日间样本方差计算标准误，标准误为零时返回无带。因此任何同样逐窗注入同一个可精确表示的正差值的正例，都会触及签字 r5 的无带分支。[C03][C04][C05][C07]

第三个例子的日表在两块内也分别恒定。若 Y 的符号误写，Y 日值会从恒定 −1 变为恒定 +1，块内方差仍为零。由此可推知，r2 的固定差输入无法用 PASS/FAIL 区分这处符号错误。上述反事实是对日间方差的推导，实际四个情形都只运行了原 D5 实现。[C04][C05][C09][N01]

## 2 验收计划与恢复所需裁定

首次运行前已登记 [验收计划](ACCEPTANCE_CL826_PRELABEL_R2.md) 的摘要、脚本摘要、台北时间及参数。P1 在两份本地原台账头上通过检查点及共同 cache 身份核对，且互换臂的反例被拒绝。P2 已提取原 cache 头的期望路由摘要，实际路由句柄及历史 T1 逐位核对等待 P6。正式打分、同臂抽取、日表、带和正式判定依次等待 P6。[C13][C14][C15][C16][C17][C18]

恢复所需裁定限于 P6 的合成输入。可把两块的设计点值视为块均值，在逐窗 J 上按车日加入预先固定、块内等权均值为零的扰动。这样可以保留同一臂序、同一组窗口号、原 (+3, −1) 点值及已签的区间和判据，并在区间可用时检验 Y 块符号。这个构造是待裁定的变更提议，本回执对应 r2 固定差的原始演练。[C01][C03][C04][C07][C09][N01]

## 3 前提文件与范围记录

| 分类 | 本轮用到的原件 | 支撑陈述 |
| --- | --- | --- |
| 前提 | CL826 r2 与其相邻 claims 回执，设计 r5、签字记录及核对纪律。[C01][C02][C03][C19][C20] | 结论、P6 预期、评分进入条件。 |
| 前提 | CL799 冻结窗口、训练 cache 头、两臂台账头和运行前绑定。[C13][C14][C16][C17][C18][C21][C22] | 第 1 节真实窗口身份，第 2 节本地 P1 与 P2 的范围。 |
| 前提 | 原 D5、P6 合成输入及原始输出。[C04][C05][C06][C23][C24][C25][C26] | 表内四组点值、带的状态、停止原因。 |
| 背景 | CL799 上游验收把关。[C27] | 解释窗口和两份训练台账的来源。 |
| 工具 | 读标签前核验脚本、原始进程时间和退出码、Codex 扫描脚本及底单。[C12][C15][C28][C29][C30] | 第 1 节的运行记录和本节写入范围。 |

Codex 原始底单覆盖本回合到 P6 决定为止的 16 条命令和 3 项文件新增。删除及 SSH 命令均为 0。PC 新写入范围为本派发的 run_01。核验程序的间接写入包括三份合成逐窗 J 输入、原始日表与判定、执行记录。审计快照之后的本地工作限扫描文件、停止报告、门禁回执与交付清单。[C11][C12][C23][C24][C25][C26][C28][C29][C31]

恢复之前等待生成的正式件为两臂 actions.csv、windows.csv、SUMMARY.json、逐窗 J/H/Hdel、三张正式日表、正式判定与逐个去掉的点值。此处的 P6 日表和带状态是合成验收证据。[C01][C11][C23][N02]

首版提交检查指出表头缺少 r2 预期的引证。原报告和回执保留，本版为该表头补上派发引证。[C32]

[原始 stdout](records/p6.stdout.txt) · [进程回执](records/p6.meta.json) · [P6 输入及结果索引](records/p6/p6_results.json) · [范围扫描](records/scope_scan.stdout.txt) · [SHA-256 清单](SHA256SUMS.txt)

```claims
C01 | sha | cl826_cl417_pc_train_scoring/DISPATCH_CL826_PC_TRAIN_SCORING_r2.md | ba10e59f72015ecb765a5c70b81ee67c94578e091c6daecba211971bd4f07469
C02 | sha | cl799_cl417_positive_control/SIGNATURE_CL417_POSITIVE_CONTROL_r5.md | 345622efe670ce2500029c45a2bc97e0d287c9ea23ad71d45f9d08edcdd41e6d
C03 | sha | cl799_cl417_positive_control/DESIGN_CL417_POSITIVE_CONTROL_20261130_r5.md | a542788e6e994b122f444d73733a0eb6dec548920655c75b3e3fb086ef3413d7
C04 | line | cl770_cl417_eval_implementation/cl770_resume_01/b_eval/d5.py | 39 | contains "variance += coefficient**2 * np.var(array, axis=-1, dtype=np.float64, ddof=1) / len(array)"
C05 | line | cl770_cl417_eval_implementation/cl770_resume_01/b_eval/d5.py | 44 | contains "observed_se_zero"
C06 | sha | cl826_cl417_pc_train_scoring/run_01/records/p6.stdout.txt | ab5a870886959f37d694d5221b2eee57bf98c263c84fcbfec97cfa71a003130d
C07 | output | cl826_cl417_pc_train_scoring/run_01/records/p6.stdout.txt | regex ^P6_CASE .*"case": "both_positive".*"expected": "PASS".*"reason": "observed_se_zero".*"matched": false.*"observed": "FAIL" | exactly 1
C08 | output | cl826_cl417_pc_train_scoring/run_01/records/p6.stdout.txt | regex ^P6_CASE .*"case": "arms_swapped".*"expected": "FAIL".*"matched": true.*"observed": "FAIL" | exactly 1
C09 | output | cl826_cl417_pc_train_scoring/run_01/records/p6.stdout.txt | regex ^P6_CASE .*"case": "plus3_minus1".*"reason": "observed_se_zero".*"matched": true.*"observed": "FAIL".*"X": \[3.0\].*"Y": \[-1.0\] | exactly 1
C10 | output | cl826_cl417_pc_train_scoring/run_01/records/p6.stdout.txt | regex ^P6_CASE .*"case": "four_X_days".*"valid_days": 4.*"reason": "insufficient_days".*"matched": true.*"observed": "FAIL" | exactly 1
C11 | output | cl826_cl417_pc_train_scoring/run_01/records/p6.stdout.txt | regex ^P6_STOP .*"dev_assets_opened": 0.*"mismatches": \["both_positive"\].*"observed": "FAIL".*"training_labels_opened": 0 | exactly 1
C12 | sha | cl826_cl417_pc_train_scoring/run_01/records/p6.meta.json | dfea322e16f7a31dcced29ada3f6d0adeee265b74ced7d084e907ab01e686e06
C13 | sha | cl826_cl417_pc_train_scoring/run_01/ACCEPTANCE_CL826_PRELABEL_R2.md | 4dc12336f216be310087ebf174437d0804c41dcc9a9a4aecf892e895166b63c9
C14 | sha | cl826_cl417_pc_train_scoring/run_01/records/pre_run_pins.json | 3ac554f429048c455bd075f4e57ed00b3015a99c7a6cf484f3d4690502f19e30
C15 | exec | cl826_cl417_pc_train_scoring/run_01/verify_cl826_p6.py | dd4254b2dbdf231866248324a4e3622f85830a3bcdcb6c136456519913fe48f4
C16 | output | cl826_cl417_pc_train_scoring/run_01/records/p6.stdout.txt | regex ^P1_LOCAL_HEADER .*"expected": false.*"observed": false | exactly 1
C17 | output | cl826_cl417_pc_train_scoring/run_01/records/p6.stdout.txt | regex ^P2_ROUTE_REFERENCE .*"expected": "2a6ff91a0c8b30670d2d8089704bca66e2e7c4443bc264243f48d943cb46c395" | exactly 1
C18 | sha | cl799_cl417_positive_control/cl799_build_01/resume_supp01/selection_exports/windows.csv | 6de96732d762231529439c25d2c31cde2eb6efc346da99f69db1d867190f8479
C19 | sha | cl826_cl417_pc_train_scoring/CLAIMS_DISPATCH_CL826_PC_TRAIN_SCORING_r2.txt | 8e6741ce1eb566df897592eda83bf5bf5256897380e75a4a3c250da601e046dd
C20 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C21 | sha | cl799_cl417_positive_control/cl799_build_01/resume_supp01/terminal_products/ledger/M_X/ledger/HEADER.json | de2eb9143ae3ec4d893e00fbdce6f88374fa25bc416c574be881c7c5082043b1
C22 | sha | cl799_cl417_positive_control/cl799_build_01/resume_supp01/terminal_products/ledger/M_Y/ledger/HEADER.json | 18becf5375a630aecf131354ef256589844b127e8a95bc0c672e7d4ffdc65b11
C23 | sha | cl826_cl417_pc_train_scoring/run_01/records/p6/p6_results.json | 0cb17002eadead5cd9e058e9863ad9df056c1915b68d37739a3e6f775b4cf1e9
C24 | sha | cl826_cl417_pc_train_scoring/run_01/records/p6/both_positive_raw_J.csv | 5dffeafdfaf5f8991753aba33c09b220e00f77fc9e319c5f9bc472386ea92657
C25 | sha | cl826_cl417_pc_train_scoring/run_01/records/p6/plus3_minus1_raw_J.csv | e6e99ff93b87f24b1acd357ec4f625b6fdff884bf50037ff7785dd1d9274f1f9
C26 | sha | cl826_cl417_pc_train_scoring/run_01/records/p6/four_X_days_raw_J.csv | 569bb1b36ddfc0675182fd8d7eab3bf1a038538fe39960814a5c5d57d5c1a054
C27 | sha | cl799_cl417_positive_control/GATE_CL799_TRAIN_WINDOW_LEDGERS.md | f727bf256bb7ea35dd2188e7fefb82af056c8da672ad6fbe96dec7fbacf99d45
C28 | sha | cl826_cl417_pc_train_scoring/run_01/records/scope_operations.json | 90c1ce79f100645096e8c5ac842e05f9c336b51b5d1a953219d2add6808c3ff1
C29 | sha | cl826_cl417_pc_train_scoring/run_01/records/scope_scan.stdout.txt | b5ba3079f9cfb26c65e933898d8c4fe0ffde51bfba4f9448c26595fe3916c613
C30 | exec | cl826_cl417_pc_train_scoring/run_01/scan_cl826_local_scope.py | 23972ed854d6340eb07f56f09fd2762ec335c0255fa2a8c8ff8db000a5175f97
C31 | output | cl826_cl417_pc_train_scoring/run_01/records/scope_scan.stdout.txt | regex ^SCOPE_COUNTS .*"commands": 16, "destructive": \[\], "file_changes": 3, "remote": \[\] | exactly 1
C32 | output | cl826_cl417_pc_train_scoring/run_01/CLAIMS_REPORT_CL826_P6_STOP_R2.txt | regex ^line 13: expectation without claim tag: | exactly 1
N01 | nocode | algebraic consequence of constant vehicle-day effects and proposal for a future synthetic input, not a claim of executing changed code
N02 | nocode | pending dispatch deliverables and scope of generated evidence, not a claim about code behavior
```
