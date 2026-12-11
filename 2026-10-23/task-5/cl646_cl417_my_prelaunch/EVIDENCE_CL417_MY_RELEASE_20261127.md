# CL646 易逝证据清单：CL417 M_Y 放行（接替 11-24 清单中与 M_Y 有关的各行）

级别 2 - 写错的代价是 M_Y 训完后发现某项登记要求的证据没有留下，只能以新身份重训；恢复途径是放行前把下表“状态”一栏里待确认的项用一次只读预查确认。
Action: none
写于 2026-11-27 10:38，审查方，skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C09]。收件：交付了 `originals_3030` 五份原件 [C01] 的会话。输入：负责人 11-23 的裁定 [C02]、现行看守程序 [C03]、v3 首批读数 [C04]、11-24 的清单 [C05]、同目录的走查 [C10]。写入目标：本文件与它的回执。下游：M_Y 放行的决定。可能的花费：无。

| 谁需要 | 证据 | 由什么写入、何时 | 过了何时就取不到 | 由什么比较 | 状态 |
|---|---|---|---|---|---|
| 裁定“两臂各自在正式运行里记录初始参数，直接相比” [C02] | M_Y 的初始参数文件、位置记录、首个前向记录 | 正式入口在首个训练批次写入；v3 用同一入口时实际写出了两个事件 [C04][C06] | 第一步参数更新之后 | 初始化判定器 r3，两臂首批都在之后 | 由运行保存 |
| 同上，跨臂一项 | v3 的三份初始记录仍在 241 上 | v3 正式运行已写（参数摘要 b8b01e0d…）[C04] | 文件被清理之后 | 同上 | 已写出；放行前只读确认仍在（走查第 5 节 A） |
| 裁定“任何 M_X dev 分数之前先指定分析对” [C02] | 到放行时没有对 v2、v3 做过 dev 打分 | 无文件可证其无 | 一旦打分即不可逆 | 无 | 需执行会话明确陈述（走查第 5 节 C）；我在本机没有见到任何打分输出，这一句是未见，不是已证 |
| M_Y 正式首 64 行对成功的 smoke | smoke 的步日志与暴露日志 | smoke 入口逐批写入 | smoke 目录被清理之后 | smoke 判定器 r2，M_Y 到 64 行之后 | 由运行保存 |
| 真实入口停止的首次现场记录（负责人 11-27 同意的做法） | 看守程序日志里的 `smoke_term`、`smoke_stopped` 两类事件与剩余进程列表 | `stop_smoke` 内写日志 [C07] | 不会消失，日志只追加 | 人读 | 由看守程序保存 |
| smoke 峰值与步时 | 状态文件的 `smoke_peak_used_mib` 等字段与 `smoke_passed` 事件 | 看守程序在停止 smoke 之后写 | 状态文件会被替换，事件在日志里保留 | 人读 | 由看守程序保存 |
| 放行的字节与时刻 | `released` 事件、放行文件 | 看守程序接受放行行时 [C08] | 不会消失 | 与签字的那一行逐字符相等 | 由看守程序保存 |
| M_Y 训完 | 作业自己的终态文件、100 个检查点 | 作业结束时 | 不会消失 | 人读；`watch_end` 不能代替 | 由运行保存 |
| 披露 | 终态文件的 `disturbed` 与他人进程记录 | 作业采样时逐条写入作业输出 | 不会消失 | 写进方法部分 | 由运行保存 |

没有“取不到”的行。两行在放行前需要确认：v3 的初始记录仍在，以及没有做过 dev 打分的陈述。

```claims
C01 | sha | T5\cl645_cl417_mx_v3_terminal\originals_3030\SHA256_MANIFEST.json | 9b57e42d2d293c2ec4b833cdc86014a73b723e3fcfb21ee1a4e4ce29a69f1a02
C02 | sha | T5\cl612_cl417_measured_init_refit\RULING_CL417_INIT_MEASURED_REFIT.md | c94b227dda02c61209aba12fe7b33a6bfa0a1e6ac95a8cd33c3d7b5cc45bfdc0
C03 | sha | T5\cl613_cl417_cl612_gate\codex_repair_20261124\watch_241_v5r3.py | 9b5b5a5a4c3751f9eefc0d03d6dfea362080398f7418a249c090bc683064c3e5
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\2937_10.4.42.241\stdout.txt | 54d4887ddb04669faf7f633afb58bd2ecb40f09776a44ed2283fe2cd290a9aca
C05 | sha | T5\cl613_cl417_cl612_gate\EVIDENCE_CL417_v3_MY_20261124.md | 87be06be576d583f5cae72c79727973839b3db9ee93ec23110b51ce49a73bcbf
C06 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\2937_10.4.42.241\stdout.txt | 2 | contains "initial_state_recorded"
C07 | line | T5\cl613_cl417_cl612_gate\codex_repair_20261124\watch_241_v5r3.py | 281 | contains "signal.pidfd_send_signal(fd, signal.SIGTERM)"
C08 | line | T5\cl613_cl417_cl612_gate\codex_repair_20261124\watch_241_v5r3.py | 350 | contains "content is not the expected line"
C09 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C10 | count | T5\cl646_cl417_my_prelaunch\WALK_CL417_MY_RELEASE_20261127.md | 1
```
