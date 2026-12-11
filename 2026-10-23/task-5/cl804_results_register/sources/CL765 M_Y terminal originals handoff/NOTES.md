# CL804 第 1 步：CL765 M_Y terminal originals handoff 会话的结果源文件说明

级别 1 - 写错的代价是登记表指向错的数；恢复途径是第 2 步由脚本按位置重读，任一行可改后重跑。
Action: read-only
写于 2026-11-30 15:14，CL765 M_Y terminal originals handoff 会话（负责 CL417 暴露对的审查），skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4，提交检查 v5。依据：CL804 第 1 步 r2 [C01]。

## 1 列入的行（4 行，CL417 一条线）

本表 [C02] 列的是两臂（M_X v3、M_Y v3）开发集预测台账的规模：每臂的评估窗口数与候选动作总数，性质为描述性。数由 241 上终态核对脚本打印在回执里 [C03]，我打开了该脚本：窗口数取台账 LEDGER.jsonl 的行数 [C04]，动作数是各行 n_actions 之和 [C05]。四个数都已在回执第 17、28 行上用定位正则亲自核对 [C06][C07]。接受它们的把关记录见 [C08]。

## 2 没有列入的，以及原因

- **暴露对的开发集评估（F3、全量打分、D5 的 e、δ、c、T6、T3）：** 还没有运行，按 r2 第 1 节不列 [N01]。
- **A3 自检的数值（同输入重复、置换、批次翻转的最大差）与两臂的 T3 补充逐输入表：** 数值文件存放在 241 上，PC 上的回执只给出它们的摘要和通过与否 [C09]，我没有可定位的本机源文件，所以不列。服务器上的原件取回后，可在后续版本补列 [N01]。
- **回执里的 T3_changed_count 与 T3_bitwise_count：** 原 T3 窗口报告的适用数为 0 [C10]，这两个计数为 0 不带信息，列出来容易被误读为"扰动无影响"的结果 [N01]。
- **训练窗口覆盖计数（CL770 C：X 19 日、57 录制、6,270 窗；Y 20 日、69 录制、6,670 窗）：** 属于训练划分，不在本版 dev 范围 [N01]。
- **两臂训练过程本身的核对（初始权重实测、M_Y 数据顺序、终态与训练量比例）：** 是训练侧核对，不是开发集结果 [N01]。
- **CL770 补充 02b 的合成比对：** 用的是合成数据，不是 nuPlan 开发集 [N01]。
- **正式三种子的开发集打分、策略、安慰剂、种子 3 复算、标签转换等：** 不是本会话负责的线，由各自的会话列 [N01]。

## 3 拿不准的条目

无。

```claims
C01 | sha | T5\cl804_results_register\INSTRUCTION_STEP1_RESULT_SOURCES_r2.md | a25576ba8d24dda8609d989df0f2b44b2d0ca1e1dc3c84be0458bbaceda3a6ea
C02 | sha | T5\cl804_results_register\sources\CL765 M_Y terminal originals handoff\RESULT_SOURCES.csv | b7480c71bef45f89d67d9027608ee8eae4d2b61119b90893742f003204a99336
C03 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\3187_10.4.42.241\stdout.txt | dc06e2ed4803c756652f6246cac356f23c5053c871110db2b5d1e18a26aabdba
C04 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\read_241_a2_a3_terminal.sh | 80 | contains "len(rows),"
C05 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\read_241_a2_a3_terminal.sh | 74 | contains "actions = sum(row["
C06 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\3187_10.4.42.241\stdout.txt | regex "T5_pass": true, "actions": 1688922, "arm": "mx" | exactly 1
C07 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\3187_10.4.42.241\stdout.txt | regex "T5_pass": true, "actions": 1688922, "arm": "my" | exactly 1
C08 | sha | T5\cl770_cl417_eval_implementation\GATE_CL770_A_B_C_DELIVERY.md | 5af3c6c60de38a70ca31152e4c00e944f9dbfc8779b73a4cd235053b60f6fcc0
C09 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\3187_10.4.42.241\stdout.txt | regex invariants\.json", "sha256" | exactly 2
C10 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\REPORT_CL770_A_RESUME.md | c401665db14486cf5640468a901e9affc9d8282b21d10f2a904855393edee489
N01 | nocode | scope and exclusion reasons for the register; they describe which results exist and where, not what any code does
```
