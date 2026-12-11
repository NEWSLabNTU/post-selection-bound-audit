# EVIDENCE_PLANTED_SIGNAL_20261128：补充说明 05 各条“核对 / 相同 / 记录”所需的证据（冻结之前）

级别 3 - 写错的代价是冻结后某条要核的事拿不到证据，运行时才发现，已读的真实收益白用；恢复途径是运行派发与 v1.3 冻结记录之前补齐本表标“待 v1.3”的各行，本表不批准任何运行。
Action: none
写于 2026-11-28 19:38，审查方，skills 发布 `T5\cl635_skills_release_active`。逐条走了补充说明 05 草稿 v0.4 [C01] 里的“核对、相同、记录、报、判”。“写出者”一栏指真实运行的流程里写它的步骤；v1.3 还没有写，凡由 v1.3 写的标“待 v1.3”，要在 v1.3 冻结记录里给出 `file:line`。

| 需要它的条文 | 证据 | 写出者 | 只在何时存在 | 由谁、何时比对 | 状态 |
|---|---|---|---|---|---|
| §3 恒等规则 | 恒等组的嵌套折外动作文件与各外折 (T*, τ*)；首轮已存的同名文件 | 继承：`run_pipeline.py:160` [C07] 起写动作与选择；首轮的在本机 [C03] | 一直在 | v1.3 的比较脚本，阶段 1 结束时；只比选择文件的嵌套部分 | 运行保留；比较脚本待 v1.3 |
| §4 第 2 项 P_del 的窗内秩相关 | P_del 每个外折对 14 个槽位的分数 | v1.2 只存 G_direct 的分数 [C04] | 拟合进程活着时 | 读数脚本，阶段 3 之后 | 待 v1.3（要新写存盘） |
| §4 第 3 项 R_swap 逐窗不变 | 每张零档表上 R_swap 的逐窗值 | 继承：报告代码在派生表上算 [C05]；逐窗值要另存 | 报告进程活着时 | 读数脚本 | 待 v1.3（逐窗值存盘） |
| §3 阶段 0 各量；A 不是正的有限数即停 | 阶段 0 输出文件 | 待 v1.3 | 一直在 | 审查方，解锁之前 | 待 v1.3 |
| §3 第二族可行性签字 | 签字记录 | 负责人 | 一直在 | 解锁文件点名它 | 解锁之前产生 |
| §1、§7 派生表不带合成标记，真实收益只经解锁进入 | 派生入口的代码与它在合成表上的拒绝测试 | 待 v1.3 | 一直在 | v1.3 冻结记录 | 待 v1.3 |
| §1 派生标签进入训练、内层选择与外折打分 | 三处的代码位置与合成测试 | 待 v1.3 | 一直在 | v1.3 冻结记录 | 待 v1.3 |
| §2 第二族的键按录制与对象共用 | 合成例子：对象集合不变的相邻窗口，映射相同 | 待 v1.3 | 一直在 | v1.3 冻结记录 | 待 v1.3 |
| §3 B 的决定 | 第 1 阶段实际经过的墙钟、各组名义工作量、外推值 | 驱动记录（待 v1.3）；名义工作量读自 [C06] | 第 1 阶段结束时 | 驱动按条文自动算，记录存档 | 待 v1.3 |
| §3 阶段 3 的组由驱动算出、阶段 3 结束前不读 | 驱动的选择记录、标准输出；读数文件首次被读的时间 | 待 v1.3；“首次被读”的证据是执行会话的工具记录（扫描脚本） | 运行期间 | 审查方在交付把关时读执行方的会话扫描 | 待 v1.3 与运行派发 |
| §1 每组记入访问日志 | 日志新行（每组一条） | 执行方，按运行派发 | 一直在 | 审查方把关时 | 运行派发写定 |
| §5 判据、L₁、L*、负对照失效、第二族捕获 | 各组 report_P7 里的 U；V 与 V_ref 的计算输出 | 继承写 U；V、V_ref 待 v1.3 | 一直在 | 读数脚本 | 待 v1.3 |
| §7 `own` 与变体路径与 v1.2 逐字节相同 | 合成表上的两版输出 | 待 v1.3 | 一直在 | v1.3 冻结记录 | 待 v1.3 |
| §7 外部时间戳 | 推送记录 | 审查方 | 一直在 | 解锁之前 | 冻结之后做 |
| §1 首轮机器与设备 | 每组的 CONFIG 与计时文件里的设备、线程 | 继承：`run_pipeline.py:144` [C08] 写 CONFIG；计时 `run_pipeline.py:304` [C09] | 一直在 | 读数脚本 | 运行保留 |

## 要点

- 没有一行是“拿不到”：每条要核的事都能由运行保留，或由 v1.3 写出。所以补充说明的条文本身可核，可以冻结。
- 两件是 v1.2 原来不存、要 v1.3 新存的：P_del 的全槽位分数，R_swap 的逐窗值。不存，第 4 节第 2、3 项就拿不到。
- 一件只在运行期间存在、事后难以证明：“阶段 3 结束前不读读数”。证据只能是执行会话的工具记录；运行派发要求执行方交会话扫描，审查方核它。
- 结论：冻结可以；运行不批准，表中“待 v1.3”的各行在 v1.3 冻结记录与运行派发里补齐后另行把关。

```claims
C01 | sha | T5\cl734_cl733_final_check_gate_and_design_r6\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05_DRAFT_v0_4.md | 3a24dc87dc20191a7aa54c92bc9062544ddb0d8f53b93fcf691044181168daf4
C02 | sha | T5\cl224_policy_label_variants\v1_2\code\cl162\run_pipeline.py | 421fc9a43e2658855bbfb7191db5412120a56a1cbde82f604fc672d8b2f22a8e
C03 | count | T5\cl231_policy_stage_real_run\results\runs\own\selection\P_del_s20261006.json | 1
C04 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\run_pipeline.py | 166 | contains "Esel_scores_s%d.npy"
C05 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\report.py | 195 | contains "out['U'][e] = fsum_mean(D.tolist())"
C06 | output | T5\cl709_planted_signal_answers_gate\cost_levels_cl709_run1.txt | regex G_DIRECT_SET_SECONDS=4097 P_DEL_SET_SECONDS=1608 | exactly 1
C08 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\run_pipeline.py | 144 | contains "'CONFIG.json'"
C07 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\run_pipeline.py | 160 | contains "write_actions(os.path.join(a.out, 'actions'"
C09 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\run_pipeline.py | 304 | contains "with open(a.timing, 'w'"
```
