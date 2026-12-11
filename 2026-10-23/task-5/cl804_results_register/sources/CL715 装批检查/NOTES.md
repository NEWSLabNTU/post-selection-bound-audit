# CL804 第 1 步：CL715 装批检查会话的结果来源

Tier 1 - 写错的代价是登记表把装批检查的数指错位置或标错状态，论文与组会表格会引错；恢复途径是源文件都在本机，按新的 RESULT_SOURCES.csv 重读。
Action: none
写于 2026-11-30 15:18，会话名“CL715 装批检查”（负责人 2026-11-30 15:11 命名）。依据：CL804 第 1 步 r2 [C01]。

## 1 交付

- `RESULT_SOURCES.csv` [C02]：195 行，其中 current 154 行、superseded 41 行、corrected 0 行 [C03][C04][C05]。
- 每行的数由 `verify_rows.py` 按 locator 从源文件读出并打印，同时核对源文件摘要、正则匹配次数与 current 唯一性；本机运行输出 VERIFY_RUN1.txt [C03][C06]。
- CSV 由 `build_rows.py` 生成 [C07]；本机重跑一次与交付件逐字节相同（rebuild 子目录）。

## 2 列了哪些线

- **CL715（AutoBot 开发集单行前向账本与正式批 128 账本的比较）**，把关记录 CL771 [C08]：
  - 已登记两级线的三个量，逐种子（9 行，登记 A4 判读条款）。
  - 两次得分最高模态翻转的分数差与分数最大变化（4 行，读法 CL716 第 3 节第 1 条）。
  - 最佳替换证书：窗口数、可替换窗口数、日等权占比，逐种子（9 行）。
  - 九个开发集读数在两种装批之间可能相差的上限，逐种子 27 行、三种子平均 9 行。
  - 最佳动作迁移的上限 6 行（种子列写迁移方向），窗内成对动作落在界内的占比 3 行。
- **CL772（补充 02）**，把关记录 CL773 [C09]：
  - 各读数统计区间在严格范围下判读是否不变 42 行（41 个区间加三种子平均收益上限的点值）。
  - 严格范围离 0 或登记实用阈值的最小距离 41 行；论文方法段的最小余量取自其中种子 20261006 的 θ2 一行。
  - 种子 20261008 共卡期分片在独占卡上的重建：名单窗口数、逐位相同数、不同数、结果类别（4 行，登记列写 none）。
- **取代关系**：CL715 对统计区间的检查是把两端各向外放宽上限 [C10]，没有查向内一侧，也没有计入区间宽度与分位数随装批的变动；负责人 19:36 之后改由 CL772 的严格范围两向检查 [C11]。这 41 行旧判读标 superseded，指向对应的新行。两边的判读值都是“不变”，所以标取代而不是修正。

## 3 没列的及原因

- 每个动作的距离分布（读法第 5 条）：描述用，报告里没有被引用为结论的单个数。
- 跨种子窗内秩相关：登记值由跨种子那条线算出，本线只是复现比对，不是本线的结果。
- 名单与核对计数（A1 到 A3）、卡上进程与表头核对、扰动验收次数：工程验收，不是结果。
- 点值在上限内是否换侧（CL715 自加的一项）：不在登记读法里，严格范围那一步已另查点值。
- 原始的逐种子汇总与比较文件只在 241 上；本次不连服务器，用本机保存的打印输出代替，见第 4 节第 2 条。

## 4 拿不准的地方（都已写进 CSV，请负责人看是否要改）

1. 迁移那 12 行的种子列写的是源文件原话，例如 `20261006 -> 20261007`，不在说明给的种子号或 pooled 或 3seed_mean 之内 [N01]。
2. 上限与证书的数在 241 上由 `cl715_k_run.py` 与 `cl715_cert.py` 算出，本机保存的是 `cl715_x_run.py` 在 241 上打印的汇总行（s23 输出第 38 行）[C12]。这是脚本输出，不是报告，所以写 text_line_regex 而不写 report_line。
3. 种子 20261006 与 20261008 没有通过已登记的两级线，负责人 19:36 裁定进入科学判读并照偏离披露 [C13]；这两颗种子的行照常标 current，披露由论文的方法段负责。
4. 性质一列全部写 check：这些是数值约定的检查，不是效应结果 [N02]。

本会话没有打开受保护路径，没有连服务器，没有读新标签。

```claims
C01 | sha | T5\cl804_results_register\INSTRUCTION_STEP1_RESULT_SOURCES_r2.md | a25576ba8d24dda8609d989df0f2b44b2d0ca1e1dc3c84be0458bbaceda3a6ea
C02 | sha | T5\cl804_results_register\sources\CL715 装批检查\RESULT_SOURCES.csv | 20a72d76d49d33b7d1b0f467e3339c59fbd7920d4da8bddf8e3ab11ca0ddbff8
C03 | output | T5\cl804_results_register\sources\CL715 装批检查\VERIFY_RUN1.txt | regex ^ROWS 195 BAD 0 DUP_CURRENT 0 | exactly 1
C04 | output | T5\cl804_results_register\sources\CL715 装批检查\VERIFY_RUN1.txt | regex ^CL715ZP-\d+ current \d | exactly 154
C05 | output | T5\cl804_results_register\sources\CL715 装批检查\VERIFY_RUN1.txt | regex ^CL715ZP-\d+ superseded \d | exactly 41
C06 | sha | T5\cl804_results_register\sources\CL715 装批检查\verify_rows.py | 31bd47fb13ff7e3016d964c6ca475235f0de91ac842b1604558902261887f169
C07 | sha | T5\cl804_results_register\sources\CL715 装批检查\build_rows.py | 15addb0bffd3e4da2ad5b4688d9a111073f7a8b25ad68205b367891e74fc99c2
C08 | sha | T5\cl771_gate_cl715_final\GATE_CL771_CL715_FINAL.md | d528217f233672b291aa95f0e12b1698c1cc1b09b68ae5a53b6c7cb3698fa321
C09 | sha | T5\cl773_gate_cl772\GATE_CL773_CL772_DELIVERY.md | 3212698f71308d31f52cd45e2645208e4f8f2eecfb2cf12df6528605e7f29593
C10 | line | T5\cl715_autobot_single_sample_ledger\code\cl715_cert.py | 76 | contains "wl, wh = low - b, high + b"
C11 | line | T5\cl772_cl715_rulings_1936_supp02\DISPATCH_CL772_CL715_SUPP02_REBUILD_AND_BAND_BOUNDS_r2.md | 55 | contains "相对 0 与相对 Δ 各看一次"
C12 | line | T5\cl715_autobot_single_sample_ledger\records\s23_x_run_out.txt | 38 | contains "K3_per_system"
C13 | ruling | T5\cl772_cl715_rulings_1936_supp02\RULINGS_2026-11-29_1936_cl715_r2.md | 9 | contains "两颗种子进入科学判读，照偏离披露"
N01 | nocode | 种子列的写法是登记表的口径问题，不是关于代码行为的断言
N02 | nocode | 性质列的取值是本会话对结果类别的判断，不是关于代码行为的断言
```
