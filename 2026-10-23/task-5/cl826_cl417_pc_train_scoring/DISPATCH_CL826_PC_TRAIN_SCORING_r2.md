# CL826 派发 r2（替代未发出的 r1，r1 作废）：正对照读数——两臂训练窗口台账用训练标签打分，按签字的 r5 读 e(J)

级别 2 - 写错的代价是正对照按错误的配对、错的臂序或错的符号给出放行前提，进而开或挡两臂各一次的 dev 解锁；恢复途径是只读训练标签（不受保护），出数之前的任何停止都可修正后重跑；出数之后不重跑，由审查方按 r5 第 5 节处理。
Action: run
写于 2026-12-01 10:10，CL765 M_Y terminal originals handoff 会话（负责 CL417 审查），skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]，从其 `---` 行到文末的规则全部适用；提交检查 v5。依据：负责人 2026-11-30 23:56 签字的正对照设计 r5 [C02][C03]；CL799 交付把关 [C04]。本文件替代同目录未发出的 `DISPATCH_CL826_PC_TRAIN_SCORING.md`（r1）[C21]，按负责人 2026-12-01 10:08 的意见补两条：P2 绑定打分所开的 H5 文件并在读标签前逐位核对历史字段；P6 写明在两臂逐窗 J 原始值上植入、用真实窗口号与车日表。判据与设计不动 [N01]。

**接收方：** 交付 `D:\Codex\2026-10-23\task-5\cl799_cl417_positive_control\cl799_build_01\resume_supp01\REPORT_CL799_TRAIN_WINDOW_LEDGERS.md` [C05] 的执行会话。

**输入：** 训练窗口清单 [C06]；共用训练 cache 与两臂台账（241 上本任务根，台账头 [C07][C08]）；CL131 打分 [C09]；`metrics.py` [C10]；`d5.py` [C11]；`d5_reports.py` [C12]；设计 P4 绑定的 CL100 ego_scorer [C13]。**写入：** 241、243 上本任务的新根；PC 上 `T5\cl826_cl417_pc_train_scoring\run_01\`。**下游：** 结论决定是否满足开任何 dev 解锁的前提（r5 第 5 节）。**可能的花费：** 每臂 12,190,177 个动作 [C22]；r5 第 7 节写的"打分 CPU 分钟级"是工程估算，已经失效 [C23]，由你安排可续跑、分段回执。不碰任何 dev 资产。

## 0 这项工作支持论文的哪句话

r5 第 1 节：对这一对拟合，在每块的共同训练窗口上，保留该块的一臂平均原生 Top-1 ADE 低于删去该块的一臂；两块等权对比的名义 D5 带高于 0 [C02][N01]。

## 1 科学约束（触到任何一条就停下报告）

1. 只读训练标签：每个窗口只取 `center_gt_trajs` 与 `center_gt_trajs_mask`，经 `H5Truth` 按 cache 里该窗的 `h5_group` 读取 [C14]，所以预测与目标在同一训练 H5 组上配对。不读任何 dev、确认、封存或留出资产。
2. 臂序：左边是 M_X、右边是 M_Y，原向差 d = Q(M_X) − Q(M_Y)（设计第 126 行 [C15]）。两份台账头的检查点摘要必须分别等于 CL799 绑定的两臂检查点 [C07][C08]。
3. 车日表：每个 `vehicle_day` 的块取自窗口清单的 `block` 列 [C06]，即 CL799 归属核对（P2）的结果；不从车号另行推断。
4. 打分与抽取用绑定代码，不改一行：CL131 打分 [C09]，逐窗 J、H、Hdel 用 `metrics.same_arm_extract` [C10]，日表用 `d5.daily_tables` [C16]，带用 `d5.band` [C17]，逐个去掉用 `d5_reports.omit_one` [C18]。需要改才能跑通就停下报告。
5. 判据不改（r5 第 3 节、负责人签字）：通过要同时满足——e(J) 的带可用且下端严格大于 0；e_X(J)、e_Y(J) 两个点值都严格大于 0 [C02][N01]。
6. 出数之后不重跑、不自行审计；不通过就停下，把全部数字交回 [N01]。

工程问题（在哪台机器打分、文件搬运、环境）由你在上述约束内自行解决，事后记录。长任务脱离会话、可续跑、每步有回执。

## 2 要核的性质（我写性质；验收计划由你写，首次运行前记录其摘要）

- **P1 打分覆盖与身份。** 两臂各 12,940 窗都打分，台账头与检查点对应正确。反例：左右台账互换，身份核对必须失败 [N01]。
- **P2 配对与文件绑定。** 每窗的目标来自该窗 cache 记录的 `h5_group` [C14]，并且 `H5Truth` 打开的那个文件必须是 cache 头记录的路由文件：脚本从 cache 头读出 `h5_sha256` [C24]，对打分时实际打开的文件算 SHA-256 比对，必须相等。路由文件只含外部链接，它的摘要不覆盖链接指向的数据，所以读 `center_gt_trajs` 之前，还要用同一个打开的句柄，把每窗的历史输入字段与 cache 存的副本按 T1 的方法逐位比对，不读未来 [N01]。反例：换一个 SHA 不同的文件，必须在读任何标签之前被拒；把一窗的目标换成另一窗的，配对核对必须失败 [N01]。
- **P3 抽取。** 两臂逐窗 J、H、Hdel 由 `metrics.same_arm_extract` 产出，窗口与动作覆盖检查通过 [C19]。
- **P4 读数。** 对 J、H、Hdel 各算 e_X、e_Y、e、δ 的点值与带（`d5.CONTRASTS` 的对应项 [C20]）；c 与 c − δ 记 NA；报各块的实际共同有效日、录制、窗口数；e(J) 带的半宽 w_train 与 Δ 并列。另报逐个去掉车号、逐个去掉日期的点值，只描述 [N01]。
- **P5 判定。** 按第 1 节第 5 条给出 PASS 或 FAIL；FAIL 时写明是哪一条不满足（无带及原因、带下端 ≤ 0、哪一块点值 ≤ 0）[N01]。
- **P6 读标签前的连线演练（必须先做）。** 用真实的 12,940 个窗口号和真实车日表（窗口清单 [C06]），在两臂的逐窗 J 原始值上植入，再走 `daily_tables`、`band` 与判定；不许在取负之后的日值上植入 [N01]。四个情形与按 r5 推出的判定 [C02][N01]：
  - 两块都正：X 块的窗 M_X 高 a，Y 块的窗 M_Y 高 a → PASS；
  - 左右臂互换：同上数据，把 M_Y 放在左边 → FAIL；
  - (+3, −1)：X 块的窗 M_X 高 3 mm，Y 块的窗 M_X 高 1 mm → FAIL（漏掉 Y 块取负会变成 (+3, +1) 而通过，演练正是要抓这一种）；
  - 无带：删到某一块只剩 4 个有效日 → FAIL。
  四个都对上才可读训练标签。

## 3 交付

- 报告：开头写结论字段——PASS 或 FAIL、e(J) 的点值与带、e_X(J)、e_Y(J) 点值、两块共同有效日；随后 H、Hdel 的同样数字（只描述）、w_train 与 Δ、逐个去掉的点值。
- 每臂的打分原件（actions.csv、windows.csv、SUMMARY.json）、逐窗 J/H/Hdel 表、三张日表、读数与判定的原始输出。
- 验收计划及首次运行前的摘要；P6 演练的输入与输出。
- 前提清单（共享扫描脚本生成）；范围记录；交付文件摘要清单。

## 4 停下的情形，以及要防的失误

- 停下报告：任一身份、配对、覆盖核对失败；需要改绑定代码；P6 任一情形判定不符；判定为 FAIL。
- 不许改判据、容差或臂序直到通过；不许在出数后重跑或丢窗；不许用 H、Hdel 替代 J 判定。
- 看不懂就问，不要猜。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl799_cl417_positive_control\DESIGN_CL417_POSITIVE_CONTROL_20261130_r5.md | a542788e6e994b122f444d73733a0eb6dec548920655c75b3e3fb086ef3413d7
C03 | sha | T5\cl799_cl417_positive_control\SIGNATURE_CL417_POSITIVE_CONTROL_r5.md | 345622efe670ce2500029c45a2bc97e0d287c9ea23ad71d45f9d08edcdd41e6d
C04 | sha | T5\cl799_cl417_positive_control\GATE_CL799_TRAIN_WINDOW_LEDGERS.md | f727bf256bb7ea35dd2188e7fefb82af056c8da672ad6fbe96dec7fbacf99d45
C05 | sha | T5\cl799_cl417_positive_control\cl799_build_01\resume_supp01\REPORT_CL799_TRAIN_WINDOW_LEDGERS.md | 0e6f6b1f5fb765e1470b4eecdd451b30b4db7c9f9422d9faaabff896458b447f
C06 | sha | T5\cl799_cl417_positive_control\cl799_build_01\resume_supp01\selection_exports\windows.csv | 6de96732d762231529439c25d2c31cde2eb6efc346da99f69db1d867190f8479
C07 | sha | T5\cl799_cl417_positive_control\cl799_build_01\resume_supp01\terminal_products\ledger\M_X\ledger\HEADER.json | de2eb9143ae3ec4d893e00fbdce6f88374fa25bc416c574be881c7c5082043b1
C08 | sha | T5\cl799_cl417_positive_control\cl799_build_01\resume_supp01\terminal_products\ledger\M_Y\ledger\HEADER.json | 18becf5375a630aecf131354ef256589844b127e8a95bc0c672e7d4ffdc65b11
C09 | exec | T5\cl131_post_seed2_tools\tools\cl131\scoring.py | 3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231
C10 | exec | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\metrics.py | 98ee4f8f029aa2a451be0ddc4fece1442c09d9c23b49883dd0bc4f4c655562e4
C11 | exec | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5.py | acaa60645b0fdd740daf49e351d5a66aacf7c1a4cc370f110eecc2d569e78268
C12 | exec | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5_reports.py | d37092dd8ee84b79ccd0d09c055fe702952acf068d08dbeee32dd1f7862f1907
C13 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 252 | contains "CL100 的 ego_scorer（2c422b83…）"
C14 | line | T5\cl131_post_seed2_tools\tools\cl131\scoring.py | 70 | contains "g = self.f[self.group[wid]]"
C15 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 126 | contains "得原向日差 d = Q(M_X) − Q(M_Y)"
C16 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5.py | 73 | contains "def daily_tables(left, right, roster, metric):"
C17 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5.py | 17 | contains "def band(tables, coefficients):"
C18 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5_reports.py | 19 | contains "def omit_one(tables, roster, identity_fields):"
C19 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\metrics.py | 95 | contains "unmatched window/action coverage"
C20 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5.py | 11 | contains "CONTRASTS = {"
C21 | sha | T5\cl826_cl417_pc_train_scoring\DISPATCH_CL826_PC_TRAIN_SCORING.md | 4e9c66f718e0d4e02b5ff12bd99b2ec14227f1f126176db6f5a20f3a4c30c834
C22 | output | T5\cl799_cl417_positive_control\cl799_build_01\resume_supp01\terminal_products\cache_build\cache.pass.json | regex "actions_per_arm": \{"X": 5901922, "Y": 6288255\} | exactly 1
C23 | line | T5\cl799_cl417_positive_control\DESIGN_CL417_POSITIVE_CONTROL_20261130_r5.md | 60 | contains "打分：训练标签，CPU 分钟级（推断）"
C24 | output | T5\cl799_cl417_positive_control\cl799_build_01\resume_supp01\terminal_products\ledger\cache\HEADER.json | regex "h5_sha256":"2a6ff91a0c8b30670d2d8089704bca66e2e7c4443bc264243f48d943cb46c395" | exactly 1
N01 | nocode | scientific constraints, properties and expected verdicts derived from the signed design r5; not statements about what code does
```
