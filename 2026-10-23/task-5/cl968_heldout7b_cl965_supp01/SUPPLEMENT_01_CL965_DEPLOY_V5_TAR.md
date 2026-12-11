# 补充 01（CL965）：在本任务目录展开冻结的拟合入口 v5，48 项全对上后继续 R1 至 R3

Tier 1 - 部署与替身演练可重做；写错的代价是 R1 用了与冻结字节不同的入口代码，替身交接物不能代表冻结入口的产出。本件不放行真实拟合、任何真值读取或留出集访问。
Action: run
写于 2026-12-05 15:44，会话「留出线7b」。收件方：交付了 `T5\cl965_heldout7b_apply_entry\exec\STOP_CL965_DEPLOYED_V5_MANIFEST.md` 的执行会话 [C01]，即 CL965 的执行方。本件补充派发 CL965 [C02]，派发其余各节不变。同目录的 SUPPLEMENT_01_CL965_DEPLOY_FROZEN_V5.md 是本件改名前的稿子，文件名触发冻结件专用检查而未过检，未发出，作废。负责人转发本件即同意。[N01]

## 1 对停止记录的把关（已核）

| 项 | 来源 | 结果 |
|---|---|---|
| 停止记录与回执 | [C01]，旁置回执末行 PASS | 摘要相符 |
| 241 上比对用的清单是不是冻结清单 | SSH 请求里的 48 行与冻结清单 [C03] 逐行比较（本会话的脚本） | 相同 |
| `v5` 目录 5 项不符 | SSH 原始输出 [C04] | 属实；其中 3 个入口文件不符与 CL449 报告记的 v5 首次部署缺陷及其修复一致 [C05] |
| `v5r2` 目录 2 项不符 | SSH 原始输出 [C04] | 属实；与 CL449 报告记的最终包和 `v5r2` 只差两个测试工具一致 [C06] |
| 未启动拟合、未读真值或留出集 | 停止记录与 SSH 请求 | 请求里只有只读命令（本会话已读），其余是执行方自述，未核 |

停在清单不符上是对的：派发 CL965 第 5 节要核这一项 [C02]，纪律的清单校验失败条款要求停下 [C07]。[N01]

## 2 决定

1. 照你的提议做：把冻结 tar [C08] 展开到 241 上本任务写入目录之下的新子目录（例如 `/home/thsxw/cl131/cl965_apply_entry/cl449_v5_frozen/`），经 SSH 包装器 [C09] 用冻结清单 [C03] 对全部 48 项执行校验；48 项全对上，这个子目录就是 R1 的部署绑定。不全对上即停报。[N02]
2. 对上之后按派发 CL965 继续 R1、R2、R3 与 A1 至 A3，不再为部署另停；停止条件照派发第 6 节与纪律。[N02]
3. `/home/thsxw/cl131/cl449_blindfit/` 下的 `v5` 与 `v5r2` 不动、不用、不删。[N02]

理由：R1 要的是冻结入口的产出，派发绑定的是 48 项全清单 [C02][C03]；新展开一份能让 48 项全对上，代价是几分钟。被否的做法：直接用 `v5r2`。它的可执行文件与冻结包相同 [C06]，但两个测试工具不同，而 R1 的绑定生成要用包里的测试工具；全清单对不上，R1 的部署绑定就说不清。[N02]

## 3 盘位（记录，不改派发）

第 1 步读到 /mnt/evo 余 51G，/home 余 2.3T [C04]。本任务不在 /mnt/evo 写任何东西，派发 CL965 已如此规定 [C02]。7b 之后留出 H5 放哪块盘，由「留出线7b」与统筹另行对齐，不在本任务范围。[N01]

SUPERSEDED-OK ssh_log.py 同目录较新的 ssh_log_cl447_s15.py 是 CL447 专用的变体，不是取代关系，理由同 CL900、CL949 与 CL965 派发
```access
READ   | pc  | T5\cl965_heldout7b_apply_entry\DISPATCH_CL965_HELDOUT_APPLY_ENTRY_STAGE1.md
READ   | pc  | T5\cl965_heldout7b_apply_entry\exec\*
READ   | pc  | T5\cl449_heldout_blind_fit_entry\deploy\*
READ   | pc  | T5\cl449_heldout_blind_fit_entry\REPORT_CL449.md
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | pc  | T5\cl965_heldout7b_apply_entry\exec\*
WRITE  | 241 | /home/thsxw/cl131/cl965_apply_entry
READ   | 241 | /home/thsxw/cl131/cl449_blindfit
FORBID | 241 | /mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5
FORBID | 241 | /home/thsxw/cl131/cl183_seed1/table_real
FORBID | 241 | /home/thsxw/cl131/policy_real_cl231/unlock
FORBID | 142 | *
FORBID | 243 | *
FORBID | 118 | *
```
```claims
C01 | sha | T5\cl965_heldout7b_apply_entry\exec\STOP_CL965_DEPLOYED_V5_MANIFEST.md | 037f1a4e27cc98cc983cf3e8d1841eba794fef01a816844e7f89437cc7145232
C02 | sha | T5\cl965_heldout7b_apply_entry\DISPATCH_CL965_HELDOUT_APPLY_ENTRY_STAGE1.md | aec31af47f2812f91c8d6f2cfe824dcc905ebbd056a5b7e0a84b81af24c93257
C03 | sha | T5\cl449_heldout_blind_fit_entry\deploy\SHA256SUMS_deploy_v5.txt | 31888eb570594bf376841b730183bf4846e6bf98f2c1b1770fcd5a822e9e6565
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5819_10.4.42.241\stdout.txt | de4a296dedd732557fadbe6e472123c40fede68860eecc68bd096427903fc9de
C05 | line | T5\cl449_heldout_blind_fit_entry\REPORT_CL449.md | 62 | contains "（v5 首次部署）"
C06 | line | T5\cl449_heldout_blind_fit_entry\REPORT_CL449.md | 14 | contains "最终包与 `v5r2` 只差两个测试工具文件"
C07 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C08 | exec | T5\cl449_heldout_blind_fit_entry\deploy\deploy_cl449_v5.tar | 52553eaa91a64e4eb1689e73c222f79c93073ec626e86b4ae7c00e9927d1630b
C09 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
N01 | nocode | 把关结论、范围与收件方；不是对代码行为的断言
N02 | nocode | 本会话的决定与理由，派发 CL965 其余各节不变
```
