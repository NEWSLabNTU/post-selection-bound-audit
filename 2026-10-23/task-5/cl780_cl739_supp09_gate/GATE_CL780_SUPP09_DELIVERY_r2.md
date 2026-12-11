# CL780 把关（r2；不带 r2 的一份被提交检查拒绝，作废）：CL739 补充 09 r3 交付（v1.3 r5，07 阶段时限由独立看门狗进程执行）

Tier 2 - if this is wrong, the real read's section-3 phase can hang the chain after a one-shot access, or the freeze record carries a wrong time-limit basis; recovered because the runs used synthetic labels and the freeze, WALK/EVIDENCE r2 and GPT diff check still come before any real run.
Action: none
Written 2026-11-30 00:43 by the CL779/CL780 reviewer session (this line was handed over by CL778 [C01]; supplement 09 r3 [C02] was written by another session at 23:40, the owner passed this delivery to this session). Skills release `T5\cl635_skills_release_active`. Delivery [C03]. Nothing runs; writes: this file.

## 1 结论

补充 09 r3 的四条性质在 241 上都有原始输出支持，接受。两处要补，都不挡本次接受，但在冻结之前必须了结：(F1) 冻结记录第 6 条与代码注释 [C08] 里的“第 3 节实测时长”把进程累计时间当成了第 3 节时长；(F2) 241 两次运行里 P28R.hang 的墙钟比 sigblock 多约 30 s（约等于看门狗的固定余量），原因未说明。

## 2 核对表（项、来源、结果）

| # | 项 | 来源 | 结果 |
|---|---|---|---|
| 1 | 交付摘要 | 设备上 `sha256sum` | e43fe618…，与收到的相符 |
| 2 | r5 包与树一致、与 r4 的差异 | 我重算：r5 树 49 个文件，包解开逐摘要相等；r4 包与 r4 树相等；r4→r5 只改 `run_planted.py`（90c965f6→439c69eb），新增 `s07_watchdog.py`、两份测试、一份替身；驱动、`supp07.py` 未变 [C04][C05] | 成立 |
| 3 | 代码改动 | 我逐行读了 `run_planted.py` 的 diff 与 `s07_watchdog.py` 全文 | 结构：07 仍在组进程里算；看门狗是组进程的子进程，到时限先以不覆盖的硬链接写超时记录、再 SIGKILL 组进程、等管道关闭最多 30 s；阶段自行结束时写 done。三种竞态（组先写完、看门狗先写、组在看门狗写后覆盖）结果都是真实记录。不改 05、06、07 的字节与判据 |
| 4 | 第 1 条性质与必须失败例 | 241 `tests_supp09b.log`：P33.r5_sigblock 2.14 s、r5_hang 3.05 s，rc −9，阶段 timeout，SIGINT 被忽略；r4_hang 与主进程 SIGALRM 替身 32 s 内都不结束 [C06] | 成立。替身先设 2 s 定时器再屏蔽信号进忙循环，正是补充 09 r3 的注入，能区分实现 |
| 5 | 第 2 条 | 同一日志 P28R 七种注入：05 差异空、驱动 complete、不停链、一次尝试；两例必须失败照预期失败 [C06] | 成立 |
| 6 | 第 3 条 | `cmp05_*` 两项 `RESULT=SAME`（17 个文件相同）；`cmp07_*` 两项 `differing_paths=0`；P34 通过 | 成立 |
| 7 | 第 4 条 | P28R.oom rc −9、读数文件缺失、驱动 complete；看门狗收到 EOF 即不写记录 [C09] | 成立 |
| 8 | 取回文件完整 | 我按 `fetch_r5b/raw.txt` 的服务器端摘要逐个重算 34 个文件 | 34 相符，0 不符，0 缺失 |
| 9 | 验收计划先于首次运行 | 计划摘要记录 r9 [C10] 的时刻早于本机第一次运行输出写完的时刻与 241 第一次运行（#3223） | 成立 |
| 10 | 检查修订只改选取 | 我 diff 了 `test_cl739_supp09_r3.py` 与 `_fix1.py`：只改两处夹具选取为“排序后只取目录”，比较项与预期不变 [C11] | 成立（核对纪律 E 条范围内） |
| 11 | 第 3 节实测时长 | 241 标准错误：`section 3 start` 312.8 s / `complete` 527.3 s；387.9 / 566.1；补充 08 的 324.2 / 537.8 [C06][C07] | 冻结记录第 6 条写“527 s 与 566 s”，补充 08 的“538 s”也同样，都是进程累计时间；第 3 节实际为 214.5 s、178.2 s、213.6 s。代码注释 [C08] 同一错误。方向偏保守（3600 s 实为最长一次的约 16.8 倍），不改变行为，但冻结记录的依据写错了 → F1 |
| 12 | P28R.hang 墙钟 | 241 第一次 36.8 s、第二次 49.0 s；同轮 sigblock 6.8 s、7.1 s；本机两者都约 11 s | 差约 30 s，与 `KILL_WAIT_S` 相当，交付没有解释 → F2 |
| 13 | r3 称 r2“未发出”，执行方说收到两次 | 交付 [C12] | 是写 r3 的那个会话的陈述，不是执行方的错；照实记录 |
| 14 | 一次内联 `python -c` 读版本；三处时间写错 | 交付第 13、47–53 行 | 自报、无影响，接受 |

## 3 两项要补（补充 10，下一份文件）

- **F1**：从每次运行的 `section 3 start` 与 `section 3 complete` 两行重算第 3 节时长（补充 07、08、09 各次），冻结记录定稿时第 6 条照重算值写，并加一行勘误：代码注释 [C08] 的数字是进程累计时间。代码不改：注释不影响行为，为它重打包要重做一轮验证，不值。
- **F2**：在 241 上用合成表做只读诊断，打印原始值，说明 hang 与 sigblock 两种注入下从看门狗写记录、结束组进程、管道关闭到看门狗退出的各时刻。若显示看门狗在某种情形下等满余量或管道迟关，先报告，不自行修。这关系到真实链里超时之后的收尾时间，冻结前要清楚。

```claims
C01 | sha | T5\cl778_cl739_supp09_and_handoff\HANDOFF_CL778_PLANTED_SIGNAL_LINE.md | af8637bae7c44552cd9801be791b95784c8215ff7bd60803369b5a7f4f7f3acb
C02 | sha | T5\cl779_cl739_supp09_r3\PROMPT_CL739_r2_SUPPLEMENT_09_R5_TIMEOUT_r3.md | 0c60691ce6cd89374b00641c95b2a240e3dbcb5652edf269c1f4c173941813c2
C03 | sha | T5\cl739_v1_3_and_stage0_dispatch\DELIVERY_SUPP09_CL739.md | e43fe618971124cf9a621f32ea6e346701a54cd62a2b97a330dc11e52906722f
C04 | sha | T5\cl739_v1_3_and_stage0_dispatch\V1_3_PACKAGE_CL739_candidate_r5.tar | d22ab0ccca23eacb7732578759e9528aeaa0728b9e474838be6db5a4c5e85ef5
C05 | sha | T5\cl739_v1_3_and_stage0_dispatch\V1_3_PACKAGE_CL739_candidate_r4.tar | d31d131d20f489c49a645d5ba495b28ad5dea98e0d6644ad134882734fee70e3
C06 | sha | T5\cl739_v1_3_and_stage0_dispatch\fetch_r5b\raw.txt | 3543275371bd64af5527f095fa39be285de3d0920091f089eb9dced300787d74
C07 | line | T5\cl739_v1_3_and_stage0_dispatch\STOP_SUPP08_241_CL739.md | 15 | contains "07 阶段 132 s / 538 s"
C08 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_r5\code\cl162\run_planted.py | 48 | contains "538 s (supp 08, load 16-25); ~6.7x the larger"
C09 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_r5\code\cl162\s07_watchdog.py | 47 | contains "if first.wait(max(remaining, 0.0)):"
C10 | sha | T5\cl739_v1_3_and_stage0_dispatch\records\acceptance_plan_digest_r9.txt | 0b1e84377f8554aba68237c44bec028fc3d7f550105307a0b23f5e6eefcd9f6f
C11 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_r5\code\tests\test_cl739_supp09_r3_fix1.py | 6ec18f0594a629b2f24671a35c067648640b3460699d56abdf40af13405e545a
C12 | line | T5\cl739_v1_3_and_stage0_dispatch\DELIVERY_SUPP09_CL739.md | 8 | contains "r3 称 r2“未发出”"
```
