# CL770 补充 02b（替代补充 02）：`metrics.py` 与 CL173 `convert.py` 在同一批合成动作表上逐值比对（无标签）

级别 1 - 写错的代价是一轮执行，或放行时带着两份代码在边界上的未知分歧进入两臂打分；恢复途径是合成比对可整轮重做，不碰任何标签。
Action: run
写于 2026-11-30 12:02，CL417 审查会话，skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]，按路径与摘要附上，从其 `---` 行到文末的规则全部适用。依据：负责人 2026-11-30 11:47 的裁定（记录见本目录 `RULING_CL770_GATE_FOLLOWUP_20261130.md`）与 12:00 的更正（同目录 `RULING_CL770_GATE_FOLLOWUP_20261130_ADDENDUM_01.md`）。

**本文件替代** `SUPPLEMENT_02_CL770_SYNTHETIC_METRICS_VS_CL173.md` [C12]，该旧版作废、未发出；与旧版的唯一实质差别在第 2 节 P1 的边界窗一条。

**接收方：** 交付 `D:\Codex\2026-10-23\task-5\cl770_cl417_eval_implementation\cl770_resume_01\REPORT_CL770_B_AND_C.md` [C02] 的执行会话。

**输入：** `metrics.py` [C03]、CL173 `convert.py` [C04]、`common.py` [C05]，以及 CL173 现有测试 [C06]（可参考其中的合成夹具与合成 store 的构造）。**写入：** 本目录下新根 `cl770_supp02b/`。**下游：** 真实放行时，`metrics.py` 算两臂的 J、H、Hdel 和安慰剂；设计第 253 行要求它与 CL173 一侧按 1e−9 相等 [C07]。**可能的花费：** 几分钟 CPU。

## 0 为什么做这项

现有的合成核对只有一个 N_w = 15 的窗口加一个结构零窗口，参照值是手写的 [C08]，抓不到两份代码在边界情形上的分歧。这一项把 `convert.py` 的输出当作参照，在边界情形上逐值比对。

## 1 科学约束（触到任何一条就停下报告）

1. 只用合成数据。不读、不列、不打开任何 dev、确认、封存或留出的标签；不打开真实 H5、真实打分输出、真实或正式种子的 store 与标签切片。
2. `metrics.py`、`convert.py`、`common.py` 一行不改，按上面的摘要运行。如果不改就跑不通，停下报告。
3. 两份代码从同一份合成动作表各自独立读入。不许用一份代码的输出去生成另一份的输入。
4. 合成 store 的 split 写成 synthetic，切片标记写成 synthetic [C09]。系统编号用 `common.py` 已有的三个编号之一 [C05]。
5. 只写本任务新根，不触碰任何正式件。

工程问题由你在这些约束内自行解决：夹具格式、合成特征索引、合成 cache 元数据、解释器环境。事后记录即可。在本机还是 241 跑由你选，记录解释器与 numpy 版本。

## 2 要核的性质（我写性质；验收计划由你写，首次运行前记录其摘要）

- **P1 逐窗相等。** 对同一批合成窗口，比较 `metrics.py` 的 J、H、Hdel 与由 convert 切片按登记规则推出的三个量，逐窗差都在 1e−9 内。登记规则：J 取切片里 JS0 的 Top-1 那一行；H 取 0 与本窗全部合法替换 D 最大值中的较大者；Hdel 在 N_w > 14 时取 0 与本窗 14 个 Gdel 最大值中的较大者，否则为 0（设计第 45、50 行 [C10][C11]）。合成集至少覆盖下面这些情形：
  - N_w ≤ 14 的结构零窗；
  - N_w = 15、L_w = 1 的边界窗（只有一个候选）。`metrics.py` 强制 L_w = max(N_w − 14, 0) [C13]，所以 N_w > 14 而 L_w = 0 的窗不可能出现，不要为它构造不合规数据；
  - 多个动作并列最大；
  - 全部收益为负，H 与 Hdel 都应为 0；
  - 正负收益混合；
  - 最大值落在第 1 个槽位、落在第 14 个槽位；
  - 至少两个车日、每个车日多个录制；
  - 收益为非整数 mm（有小数位）。
- **P1 的反例：** 只在一侧把某个合成动作的 D_mm 改动 1e−6，比对必须报不等。
- **P2 拒收不算通过。** convert 对某个合成窗报错时，在报告里记下原因：
  - 原因是合成数据本身不合规（例如删除动作的 G_del_mm 不等于 D_mm），就改合成数据，并写明改了什么；
  - 原因是两份代码对同一份合法输入的定义不同，就停下报告。
  - 任何窗都不得静默移出比对。
- **P3 输出形式。** 报告写每个量的相等计数与最大差；合成值本身可以写盘。

## 3 交付

- 报告 `cl770_supp02b/REPORT_CL770_SUPP02B.md`，开头写结论字段：PASS 或 STOP、窗口数、每个量的相等计数与最大差。
- 验收计划及其首次运行前的摘要。
- 比对脚本与合成输入的路径和摘要，以及运行输出原件。
- 范围记录：工具调用中的写入与删除。
- 交付文件的摘要清单。

## 4 停下的情形，以及要防的失误

- 停下报告：要改任何一份绑定代码才能跑；两份代码在合法输入上不等；任何一步需要接触真实数据；有看不懂的地方（问，不要猜）。
- 不许改比对逻辑或容差，改到通过为止。
- 不许把 convert 拒收的窗从比对里拿掉而不报告。
- 不许把 `metrics.py` 的结果当作参照回填到 convert 一侧。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\REPORT_CL770_B_AND_C.md | 977df852221160084cca8e11681a8d333837da04ac6c4116d929388470aa5180
C03 | exec | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\metrics.py | 98ee4f8f029aa2a451be0ddc4fece1442c09d9c23b49883dd0bc4f4c655562e4
C04 | exec | T5\cl173_label_converter\code\cl173\convert.py | 42e191d5d361abc8daef513d86e70f150009be4e76df1305f6ef87c58e643233
C05 | line | T5\cl173_label_converter\code\cl173\common.py | 10 | contains "SYSTEMS = (20261006, 20261007, 20261008)"
C06 | sha | T5\cl173_label_converter\code\tests\test_cl173.py | 8dbd4d99d0d936c0a326cd1ca06e8744f0ad189c60ca4d84811a2498337ea80d
C07 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 253 | contains "H 与合法替换最大值、删除最大值与原表按 1e−9 容差分别核"
C08 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\check_local_b_contracts.py | 25 | contains "actions = [dict(a_type=0, J_top1_mm=12.0, D_mm=0.0)]"
C09 | line | T5\cl173_label_converter\code\cl173\convert.py | 248 | contains "if kind == 'synthetic' and split != 'synthetic':"
C10 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 45 | contains "H 是全部合法替换含弃权的最大改善"
C11 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 50 | contains "Hdel 只在 N_w > K 的窗口对 S0 的 14 个槽位取合法删除最大收益与 0 的较大者"
C12 | sha | T5\cl770_cl417_eval_implementation\SUPPLEMENT_02_CL770_SYNTHETIC_METRICS_VS_CL173.md | c6c8bbd68af9b0510f05ae550d2d1db569c8b8fbbaddcb5a71bde5ab90051dc1
C13 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\metrics.py | 48 | contains "== max(count - K, 0) and len(set(candidates)) == len(candidates)"
```
