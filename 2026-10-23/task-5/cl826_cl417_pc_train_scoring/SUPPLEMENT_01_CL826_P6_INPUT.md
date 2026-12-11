# CL826 补充 01：P6 演练输入改为逐车日扰动，并加故障变体；其余按 r2 不变

级别 2 - 写错的代价是演练仍不能失败，或改动波及判据与绑定代码，进而开或挡两臂各一次的 dev 解锁；恢复途径是演练只用合成 J，不读标签，可改后重跑。
Action: run
写于 2026-12-01 10:29，CL765 M_Y terminal originals handoff 会话（负责 CL417 审查），skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]，提交检查 v5。依据：你的停止报告 v2 [C02] 与我的把关记录 [C03]。本补充只替换 r2 [C04] 第 2 节 P6 一条（"P6 读标签前的连线演练"及其四个情形）；r2 其余条款、签字设计 r5 [C05] 的判据、臂序与绑定代码全部不动。

**接收方：** 交付 `D:\Codex\2026-10-23\task-5\cl826_cl417_pc_train_scoring\run_01\REPORT_CL826_P6_STOP_R2_V2.md` [C02] 的执行会话。

**输入：** 同 r2；另加你的 `verify_cl826_p6.py` [C06]（可改，改后新摘要记入新验收计划）。**写入：** PC 上 `T5\cl826_cl417_pc_train_scoring\run_02\`；run_01 原样保留。**下游：** P6 全部对上后，按 r2 从 P1 远端部分与 P2 起继续。**花费：** 演练为本机秒级（执行方读数 [C07]）。

## 0 原因（审查方的错）

你的停止正确。r2 的 P6 规定每块每窗加同一常数，块内日值恒定、样本方差为 0，D5 在标准误为 0 时返回无带 [C08]，所以两块都正不可能 PASS；交换臂与 (+3, −1) 的 FAIL 也只来自无带 [C09][C10]，没有检验到臂序或 Y 块取负。我在 r2 里写"(+3, −1) 正是要抓漏掉取负"时，没有把这些输入放进 `band` 跑过 [N01]。

## 1 新的 P6 性质（我写性质；验收计划由你写，首次运行前记录其摘要）

- **P6a 输入。** 仍用 CL799 窗口表的 12,940 个窗口号与车日表 [C11]，在两臂逐窗原始 J 上、`daily_tables` 之前植入 [C12]。各情形的块设计值同 r2：两块都正 a = 2 mm（X 块 M_X 高、Y 块 M_Y 高）；交换臂用同一输入、左右对调；(+3, −1) 为 X 块 M_X 高 3 mm、Y 块 M_X 高 1 mm；四日例保留 UTF-8 字节序前四个 X 日 [N01]。在此之上，每个车日 d 取一个固定扰动 p_d，加到该日所有窗口的 M_X 原始 J 上。每块内 p_d 按车日等权均值为 0、样本标准差为 1 mm，取值只由该日在块内的 UTF-8 字节序位次决定，具体公式写进验收计划，首次运行后不许改 [N01]。
  - 要核：全支撑的三个情形里，e_X、e_Y 点值与块设计值之差的绝对值不超过 1e-9 mm [N01]。
- **P6b 判定及原因都要对上。** 两块都正：PASS，带可用且下端 > 0。交换臂：FAIL，带可用，两块点值都 < 0。(+3, −1)：FAIL，带可用，只因 e_Y ≤ 0 而失败。四日例：FAIL，X 块原因为 insufficient_days。判定对但原因不对（例如 observed_se_zero）一律算不符 [N01]。
- **P6c 故障变体（新增，证明演练能失败）。** 在 run_02 里复制一份 `daily_tables`，只去掉 Y 块取负那一处 [C13]；复制件与原文件的差异记录为 diff，只能是这一处；复制件不得被正式打分导入，原 `d5.py` 摘要在运行前后各记一次且不变 [C14]。用复制件跑：(+3, −1) 必须翻成 PASS，两块都正必须翻成 FAIL。若不翻转，说明演练抓不到该故障，停下报告 [N01]。

我在日表层面用原 `band` 试算过上述构造：四例判定与原因、两个变体的翻转都对上（推断，未经 `daily_tables` 与真实窗口）[N01]。这只说明构造可行，不给你具体数值；验收以本节性质为准，带与日值的取法见 [C08][C12]。

## 2 停下的情形

- P6a、P6b、P6c 任一项不符；需要改 `d5.py`、`metrics.py` 或判据才能对上。
- 不许在看到结果后改扰动公式、标准差或块设计值再跑；不许把复制件用到正式打分。
- 看不懂就问，不要猜。

P6 全部对上后，不必等我，按 r2 继续读训练标签打分；出数后的规则仍按 r2 第 1 节第 6 条 [N01]。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl826_cl417_pc_train_scoring\run_01\REPORT_CL826_P6_STOP_R2_V2.md | a44fb2e075cdbfcb4eb57ac99fa1247b36e9d508f903df54e5a8d12ed2888b08
C03 | sha | T5\cl826_cl417_pc_train_scoring\GATE_CL826_P6_STOP.md | 885f554547f035863445831861f34aa97a99d43733b8cabae1c07f3eb655ffaa
C04 | sha | T5\cl826_cl417_pc_train_scoring\DISPATCH_CL826_PC_TRAIN_SCORING_r2.md | ba10e59f72015ecb765a5c70b81ee67c94578e091c6daecba211971bd4f07469
C05 | sha | T5\cl799_cl417_positive_control\DESIGN_CL417_POSITIVE_CONTROL_20261130_r5.md | a542788e6e994b122f444d73733a0eb6dec548920655c75b3e3fb086ef3413d7
C06 | exec | T5\cl826_cl417_pc_train_scoring\run_01\verify_cl826_p6.py | dd4254b2dbdf231866248324a4e3622f85830a3bcdcb6c136456519913fe48f4
C07 | output | T5\cl826_cl417_pc_train_scoring\run_01\records\p6.meta.json | regex "end_taipei": "2026-12-01T10:17:36 | exactly 1
C08 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5.py | 44 | contains "observed_se_zero"
C09 | output | T5\cl826_cl417_pc_train_scoring\run_01\records\p6.stdout.txt | regex ^P6_CASE .*"case": "arms_swapped".*"reason": "observed_se_zero" | exactly 1
C10 | output | T5\cl826_cl417_pc_train_scoring\run_01\records\p6.stdout.txt | regex ^P6_CASE .*"case": "plus3_minus1".*"reason": "observed_se_zero" | exactly 1
C11 | sha | T5\cl799_cl417_positive_control\cl799_build_01\resume_supp01\selection_exports\windows.csv | 6de96732d762231529439c25d2c31cde2eb6efc346da99f69db1d867190f8479
C12 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5.py | 73 | contains "def daily_tables(left, right, roster, metric):"
C13 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5.py | 99 | contains "signed[block][day] = float(-mean if block =="
C14 | exec | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5.py | acaa60645b0fdd740daf49e351d5a66aacf7c1a4cc370f110eecc2d569e78268
N01 | nocode | rehearsal properties, block design values and reviewer's own reasoning; expected verdicts derived from signed design r5, not statements about code behaviour
```
