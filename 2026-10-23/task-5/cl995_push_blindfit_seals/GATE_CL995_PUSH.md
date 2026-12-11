# 把关记录 CL995：盲终拟合封存摘要推送

Tier 3 - 写错的代价是 7b 第 3、4 项引用的外部时间戳与封存物不符；恢复途径：远端历史与新克隆随时可再取，本表各行可重核。
Action: none
写于 2026-12-06 21:24，会话「留出线7b」。对象：执行方报告 [C01]，派发 [C02]，推送脚本 [C03]。本件只核交付，不放行任何东西。[N01]

## 1 核对表

| 项 | 来源 | 结果 |
|---|---|---|
| 脚本未改 | 本机重算 [C03] | 等于派发绑定的摘要 |
| 起点 | 报告第 4 行 [C04] | 从 ef4f62c8 开始，其后无新增，没有走快进分支 |
| 提交 | 报告第 6 行 [C05]；新克隆里的提交记录 [C06] | e552bae0…，21:20:48（UTC+08:00），父提交 ef4f62c8，15 个文件全部是新增 |
| 推送 | 报告第 8 行 [C07] | 远端 main 由 ef4f62c 前进到 e552bae，退出码 0 |
| 新克隆 | 新克隆的 HEAD 引用 [C08] | 等于 e552bae0…，即克隆时远端 main 已是新提交 |
| 推上去的字节 | 新克隆里的清单 [C09]；我在本机对新克隆逐行重算 | 清单摘要等于 dcb5ddcf…；14 行全部一致；文件 15 个，没有多余 |
| 绑定字节 | 清单所列回执、绑定与签署 | 与 CL984 把关记录接受的字节相同 [C10] |
| 先后 | 提交时刻与留出集状态 | 推送在 7b 批准与任何留出集读取之前；提交时刻是本机时钟，GitHub 收到时刻未由脚本记录，7b 包里我从远端读一次 [C11] |

## 2 结论

接受。O2 裁定要求的封存摘要外部时间戳已落地，提交 e552bae0… [C05]。三份交接物的 SHA-256 写在推上去的回执里 [C09]。7b 第 3、4 项从此引用这个提交。[N01]

```claims
C01 | sha | T5\cl995_push_blindfit_seals\REPORT_CL995_PUSH.md | 9505dcd425fa683ee2ec2ce1d44a5913647fce92e83ed61d9cf47c41dc249257
C02 | sha | T5\cl995_push_blindfit_seals\DISPATCH_CL995_PUSH_BLINDFIT_SEALS.md | 177a45f1398da2570ae6a005fd79d9d6f1b7fc03a8482c7c14838dfa7453f082
C03 | sha | T5\cl995_push_blindfit_seals\push_cl995.py | 92b3f0dfba277fcd3a6845326db07d1f296136dd61811db2b823bf1b97acbdf3
C04 | line | T5\cl995_push_blindfit_seals\REPORT_CL995_PUSH.md | 4 | contains "start commit ef4f62c882336940ce882d6e88769179bebed58b (0 files added since ef4f62c8)"
C05 | line | T5\cl995_push_blindfit_seals\REPORT_CL995_PUSH.md | 6 | contains "commit e552bae008d7974fd07dac318ab85fe31464300f at 2026-12-06T21:20:48+08:00"
C06 | line | T5\cl995_push_blindfit_seals\verify\.git\refs\heads\main | 1 | contains "e552bae008d7974fd07dac318ab85fe31464300f"
C07 | line | T5\cl995_push_blindfit_seals\REPORT_CL995_PUSH.md | 8 | contains "ef4f62c..e552bae  HEAD -> main"
C08 | line | T5\cl995_push_blindfit_seals\verify\.git\HEAD | 1 | contains "ref: refs/heads/main"
C09 | sha | T5\cl995_push_blindfit_seals\verify\push_cl995_2026-12-06\SHA256SUMS_push_cl995.txt | dcb5ddcff30bc4a7cc41bc73caf374fbe3d96be40918315e12a3824750c70553
C10 | sha | T5\cl984_heldout7b_blindfit_real_run\GATE_CL984_DELIVERY.md | 3470a88a641488e3374bb0cdb92f93f9b5d8f5ec2ac8bd63ed8c007c99c32edc
C11 | sha | T5\cl995_push_blindfit_seals\EVIDENCE_CL995_PUSH_20261206.md | aa13c1537a1968feaf78d33f56c7141a8f5aaf8572dc984ef00e05025c72952d
N01 | nocode | gate scope and conclusion of a push delivery; checks run with sha256sum and git log on the fresh clone
```
