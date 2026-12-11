# 把关记录 CL966 第 1 步停止报告，并就开发集标签表的一次读取提出我的决定

Tier 1 - 本件只是把关与建议，不执行任何东西；写错的代价是负责人按错误的输入现状决定是否放行一次开发集真值读取；恢复途径是按本件所列原件重核。所建议的读取本身是 Tier 3，放行前须先交 pre-launch-gate 的两份文件与设计页。
Action: none
写于 2026-12-05 15:57，会话「留出线7b」。对象：执行会话「D2诊断」交付的 `REPORT_CL966_STEP1_STOP.md` [C01]，回执末行 PASS [C02]；派发为 CL966 [C03]。

## 1 核对表

| 项 | 来源 | 结果 |
|---|---|---|
| 报告摘要与回执 | 本机重算 [C01]；回执 [C02] | 相符，PASS |
| 两处点名位置都没有逐车日 θ | 执行方汇总脚本输出 [C04][C05]；241 列名原始输出 #5820 [C06] | 属实：本机 `results\` 与 241 `runs` 下都没有逐日或逐窗收益文件 |
| 逐日序列在写出时被丢掉 | 本机 `report.py` 第 414 行 [C07]；241 部署版与本机副本字节相同 [C08] | 属实：以下划线开头的键不写入 JSON |
| 复算要读 D 与 Gdel | 冻结 `core.py` 第 272、283、291 行 [C09][C10][C11] | 属实 |
| 标签表位置与解锁文件 | `REPORT_CL231.md` 第 46、23 行 [C12][C13] | 属实；表头摘要出自同一报告第 24 行 [C14]，不是在 241 上读的 |
| 没有进入 FORBID 路径 | 两次 SSH 请求全文 [C15][C16]：只列 `policy_real_cl231/runs` 与代码目录，另读代码三份的摘要与 grep；输出里没有 `unlock` 或 `cl183_seed1` [C17] | 相符；两次 rc 都是 0 [C18][C19] |
| 别处是否存过逐日 θ | 我对台账全文做的检索：没有这类记录（检索输出在本会话，未存文件） | 只查了台账；其他任务目录我没有遍历，见第 4 节 |
| 241 写入 | 原始输出记 `cl966_d2 absent` [C20] | 没有写入 |
| 执行方自述（没有打印收益值、`/tmp` 两个文件只含文件名、空 heredoc 未执行） | 报告第 4 节 | 未核：只有执行方的会话记录能证实 [N01] |

停在第 1 步是对的：派发第 1 步写明只有读真实标签表才能得到时停下报告 [C21]。[N01]

## 2 执行方提出的两件事

1. 开发集真值访问日志：不为这次键名扫描追加。理由：派发把追加与进入第 2 步、读取由真值得出的值联在一起 [C21]，这次没有进入第 2 步，没有输出任何值；`report_P7.json` 的汇总值本已写在 CL231 报告里。被否的做法：追加一条“只读键名”的记录，它会让日志看起来发生过一次真值读取。若负责人放行第 3 节的读取，那一次照常先记日志。[N01]
2. 两个偏差：`/tmp` 下两个文件名清单不在 T5，不含数值，留着不动；空 heredoc 没有产生任何东西。两件记入本记录，不要求执行方再做什么。[N01]

## 3 请负责人决定：D2 的输入只能经开发集标签表复算

负责人 10-31 的裁定：“D2 诊断在取得训练后的 dev 模型结果后完成，必须在 7b 放行及 confirmation 开放前完成并绑定证据、签字。” [C22]

我的决定与方法：放行一次开发集标签表读取，只为 D2。一个进程按 CL231 的同一动作文件与同一解锁文件 [C13] 打开 D 与 Gdel，只复算 θ1–θ4 所需的逐窗分量，按冻结代码的聚合（窗口先在 recording 内平均，再在车日内平均）[C23] 落盘三个系统各 40 个车日的四列日级表；同一进程先复现 `report_P7.json` 的四个 θ 点值作正对照，不一致即停，不写日级表。之后 F1 第 2 步只用这张日级表，不再碰标签。读的是开发集，不碰留出集与确认集。[N02]

理由：裁定要求 D2 在 7b 之前完成；所需的日级序列在任何已存输出里都没有（第 1 节），冻结代码写出时把它丢了；没有不读标签的替代。这份标签表 CL231 已经按同一解锁文件读过 [C13]，这次读取不增加留出集的暴露。[N02]

主要风险与什么会让我改主意：复算代码与 CL231 的冻结路径不一致，得出的日级表不是 θ 的分解；正对照复现四个点值可以挡住它。若 F1 规格允许用更粗的输入做 D2，我会改为不读标签；我读到的 F1 定义的是车日与日期簇的重抽 [C24]，需要日级序列。[N02]

另一个做法：不复算，请负责人改裁 D2 的完成条件。不建议，那等于放弃 10-31 裁定要的证据。[N02]

放行前要做的：我按 pre-launch-gate 写设计页、WALK 与 EVIDENCE 两份文件，并给「D2诊断」写第 2 步派发（访问块把 `table_real` 与 `policy_real_cl231/unlock` 从 FORBID 改为一次性 READ，先记日志）。负责人先定方向；两份文件交齐之前不请求批准。[N02]

## 4 我自己的错

本轮为找 10-31 裁定文件，我用了一条带通配符的 `ls -d cl93*/`，列出了一个形如 clNNNs_* 的受保护目录名。没有打开它。这条规则已有（交接文件 A 条），TALLY +1；以后找文件只用完整文件名的通配展开（例如 `cl93*/RULINGS_*.md`），不对目录做通配列名。另有一条遍历几个任务目录找逐日文件的命令被自动审批拒绝，我没有重试，第 1 节相应一行写的是“只查了台账”。[N01]

```claims
C01 | sha | T5\cl966_heldout7b_d2_dev_dependence\exec\REPORT_CL966_STEP1_STOP.md | 45db23741a59718d7c0b02dc86d2194d8f55cb45feea57d14b7b00a9563bfa2f
C02 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\CLAIMS_REPORT_CL966_STEP1_STOP_2.txt | regex ^RESULT: PASS$ | exactly 1
C03 | sha | T5\cl966_heldout7b_d2_dev_dependence\DISPATCH_CL966_D2_DEV_DEPENDENCE.md | 5058c8f3048dd75e3a2c8f106f54a37fa9109e9ca39bcb34181d4d8895451202
C04 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\step1_summary.txt | regex ^OK   L3 per-day series keys belonging to theta1-4 | exactly 1
C05 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\step1_summary.txt | regex ^FAIL | exactly 0
C06 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\step1_summary.txt | regex ^OK   R3 241 file names suggesting per-day | exactly 1
C07 | line | T5\cl162_policy_pipeline_code\code\cl162\report.py | 414 | contains "if not str(k).startswith('_')"
C08 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\step1_summary.txt | regex ^OK   K1 report\.py SHA 241 v1\.2 deployed == local | exactly 1
C09 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\core.py | 272 | contains "u[on] = lab['D'][s, mi, acts.row[on]]"
C10 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\core.py | 283 | contains "G = lab['Gdel'][s, 0]"
C11 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\core.py | 291 | contains "D = lab['D'][s, 0]"
C12 | line | T5\cl231_policy_stage_real_run\REPORT_CL231.md | 46 | contains "--labels /home/thsxw/cl131/cl183_seed1/table_real"
C13 | line | T5\cl231_policy_stage_real_run\REPORT_CL231.md | 23 | contains "ca2992db…9342"
C14 | line | T5\cl231_policy_stage_real_run\REPORT_CL231.md | 24 | contains "851b774a…0149"
C15 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5820_10.4.42.241\request.txt | 58213e96615e56df1eb69a483f4a25d5330c4bf1f671ad2f9d998a24148b7df1
C16 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5821_10.4.42.241\request.txt | a7f870273da9d379aa7eb5c3dc663705a23f493a455276c858da5292e50ec7b5
C17 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\s01_find_241.out | regex policy_real_cl231/unlock\|cl183_seed1 | exactly 0
C18 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\5820_10.4.42.241\meta.json | regex "rc": 0, | exactly 1
C19 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\5821_10.4.42.241\meta.json | regex "rc": 0, | exactly 1
C20 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\s01_find_241.out | regex cl966_d2 absent | exactly 1
C21 | line | T5\cl966_heldout7b_d2_dev_dependence\DISPATCH_CL966_D2_DEV_DEPENDENCE.md | 18 | contains "若只有读真实标签表（经解锁）才能得到它，停下报告"
C22 | ruling | T5\cl93_registration_fill\RULINGS_2026-10-31_1020_C11_C12_C14.md | 11 | contains "D2 诊断在取得训练后的 dev 模型结果后完成，必须在 7b 放行及 confirmation 开放前完成并绑定证据、签字。"
C23 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\core.py | 184 | contains "window -> recording -> vehicle-day"
C24 | line | T5\plan_2026-10-31_first_training\F1_SPEC_v1.md | 31 | contains "字面车辆 ID 簇"
N01 | nocode | 把关结论、处置与我自己的错；不是对代码行为的断言
N02 | nocode | 我向负责人提出的决定、理由与风险，未经负责人裁定
```
