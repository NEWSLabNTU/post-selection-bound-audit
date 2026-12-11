# 派发 CL1012：Wayformer nuPlan 第一轮放行前要补的五项（L 三档、拟合三条预留前移、按模式补跑、正式包装与退出记录、修补后重演）；本件不授权任何真实转换或拟合 [C01][C02]

Tier 1 - 判错的代价是正式拟合按 AutoBot 的 L 分档写出报告，或中途失败后只能整套重来，占掉 241 GPU1 一到两天；恢复途径：本件只改未放行的候选，在 241 CPU 的任务自有目录演练，不读开发打分、不占卡，可重做 [N01]。
Action: run [C01][C03]

写于 2026-12-11 16:01，会话「科研（7）」（统筹，接替「科研（6）」），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl704_wayformer_line_roadmap\WAYFORMER_NUPLAN_SERVER_CHECKLIST_TO_20261229.md` 的会话（Wayformer nuPlan policy31 线）[C04]。

- 输入：第 2 节。写入位置：访问块。下游：统筹核交付，重写 WALK 与 EVIDENCE，再请负责人放行转换。可能的花费：241 的 CPU 与任务自有目录的少量磁盘；本件不占 GPU [N01]。
- 子代理与工作流可用；代理的结论要由保存的脚本重算后才进交付，交付附代理工具调用的范围记录，代理同受核对纪律第 13 条与服务器安全约束 [N01]。

## 0 第 0 步

核本件旁的 CLAIMS 文件以 `RESULT: PASS` 结尾，且记的是你收到的字节的摘要；否则停。对本件依据的每一条事实，若有文件或现场状态与它矛盾，指出并停下 [N01]。

## 1 为什么做

第一轮是 Wayformer 在 nuPlan 开发集上的策略阶段，主线句后半在第二个模型上的检验要从它开始 [N01]。统筹按 pre-launch-gate 走查了 r3 候选的真实路径，结论是不放行，阻断行见 WALK [C05] 与 EVIDENCE [C06]。要点如下 [N01]：

1. 报告模块的 L 分档写死了 AutoBot 的切点 [C07]，P8 也用它 [C08]。计划要求 P7.10 用本模型的开发切点 [C09][C10]，切点在打分前已由 CL788 S05 记下 [C11]。report.py 与 AutoBot v1.1 原件逐字节相同 [C12]，31 槽移植时漏了这一个常数。我扫过真实路径上其余模块，没有找到别的 AutoBot 专用常数 [N01]。
2. 拟合阶段的 additive、loso_mean 两条预留在 own 跑完之后才核 [C13]，而 fits 目录在 own 之前就建好且不许已存在 [C14]。
3. 任一模式非零退出，入口就停 [C15]，与 CL231 驱动的做法一致 [C16]；但 own 之后的模式失败时，现入口没有只补跑该模式的路径，只能新根重转换、整套重拟合 [N01]。
4. 正式的部署与脱离运行包装还没有写；入口只打印，不写带时间戳的输出和退出记录，访问草稿要的首次打开时刻与退出码因此取不到 [C17][C18]。

转换不用 GPU，补完后可以在 241 GPU1 空出之前先在 CPU 上做完 [N01]。

## 2 依据（用脚本核摘要，不符即停）

- 入口 `T5\wayformer_posttraining_ports\policy31\bindings_20261211\bound_launch_r3.py` [C01]；合成件生成器 `...\bindings_20261211\make_bound_fixture_r3.py` [C03]；正式配置 `...\bindings_20261211\FORMAL_PROFILE_CANDIDATE.json` [C02]；运行清单 `...\bindings_20261211\CL1010_RUNTIME_SHA256.txt` [C19]。
- 报告模块 `T5\wayformer_posttraining_ports\policy31\report.py` [C20]；拟合子进程 `...\policy31\variants_v12\run_pipeline.py` [C21]。
- 切点来源 `T5\cl788_wayformer_ledger_stage_b\records\S05_FULL_VERIFY_RAW.txt` [C22] 第 27 行的 `wayformer_cuts` 与 `wayformer_positive_L_counts` 两个字段 [C11][C23]。
- 计划 `T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md` [C24] 第 98、136、310 行 [C09][C10][C25]。
- 访问草稿 `...\bindings_20261211\DEV_ACCESS_ENTRIES_POLICY31_DRAFT_CL1010_r2.md` [C26]。
- CL231 驱动 `T5\cl231_policy_stage_real_run\results\driver.sh` [C16]，其卡规则在第 13–33 行 [C27]。
- 核对纪律 v4：`T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md`，自 `---` 一行到文末适用 [C28]。

## 3 要满足的性质

每条性质由你方在验收计划里写一行：核对脚本与摘要、一个符合性质的情形、一个单点违反的情形，核对要能把后者判出来 [C29]。计划摘要在第一次运行前记下 [N01]。

| 编号 | 性质 | 它保护什么 | 单点违反的例子 |
|---|---|---|---|
| F1 | 报告模块的 L 分档：L=0 单列，正档为 (0,c₁]、(c₁,c₂]、(c₂,+∞)，c₁、c₂ 由脚本从 S05 第 27 行的 `wayformer_cuts` 读出，不手抄；P7.10 与 P8 用同一常数；其余报告逻辑不变 | 计划第 98、136、310 行 [C29] | 仍用 26、52；或只改 P7.10、P8 仍用旧常数 [C29] |
| F2 | 在真实特征表 `eval_windows.csv` 上做无标签计数，三个正档的窗数等于 S05 第 27 行 `wayformer_positive_L_counts` | 分档常数与登记切点、真实总体一致 | 把 c₁ 换成相邻整数时计数不等并被判出 [C29] |
| F3 | 拟合阶段在建 fits 目录之前一次核完 own、additive、loso_mean 三条预留 | 不在 own 花费之后才因预留问题停 | 只让 additive 的预留偏一个字节，须在建 fits 之前被拒 [C29] |
| F4 | 按模式补跑：入口可只跑指定的模式，写入新的 fits 目录（不许已存在），own 结果不重算、不替换；补跑的六文件比较对原 own_base，原 own_base 的摘要由补跑授权绑定 | own 之后的失败不必整套重来 | 补跑时 own_base 摘要不符仍继续；或新目录已存在仍写入 [C29] |
| F5 | 正式包装两份：转换（241 CPU，`CUDA_VISIBLE_DEVICES` 为空）与拟合（241 GPU1）。两份都脱离会话运行、单实例；部署时按清单核运行字节；把 PC 上的开发集访问记录原件复制到 241 并核两边摘要相等，入口按字节段核预留时读这份副本；标准输出逐行加时间戳写入自己目录；结束写退出记录（返回码、起止时刻、首条报错行）。拟合包装每个模式开始前沿用 CL231 驱动的卡规则与快照 [C27]，卡固定为配置里的 GPU1 | 访问记录要的首次打开时刻与退出码；会话断开不影响；不与别人的进程抢卡 | 返回码非零却写成功的退出记录；或副本摘要与 PC 原件不等仍启动 [C29] |
| F6 | 修补后用 F5 的两份包装在任务自有根里重演一遍假实档全链（结构同 make_bound_fixture_r3：20 窗、五折五层、L 含 0），包含 F1、F3、F4 的单点违反，以及一个补跑情形：让 additive 故意失败一次，再按 F4 补跑，六文件对原 own_base 相同 | 修补后的真实路径在放行前走过一遍 | 演练跳过包装、直接调入口 [C29] |

## 4 今天做什么

1. 第 1 步只读前提，一起报：241 上 `/home/thsxw` 的余量与主机空闲内存；PC 访问记录原件的大小与摘要。
2. 按第 3 节改代码、写包装、写验收计划。新文件用新名字，r3 与原 report.py 不改不删。
3. 在 241 CPU 的任务自有目录重演（F6），并在真实特征上跑 F2 的无标签计数。
4. 交回：改动文件与对原件的差异、新的运行清单与摘要、包装两份与摘要、验收计划与其事前摘要记录、演练与 F2 的原始输出、更新后的访问草稿（把首次打开时刻与退出记录的来源改为包装的输出）。交回后停下。

不做：不写真实访问记录、不建 a01 正式根、不打开三颗打分、不占 GPU、不挂起包装 [N01]。

## 5 要防的做法与授权

- 为了让某个核对通过而改核对或改判据：不可以，停下报告 [N01]。
- 环境与路径一类的工程问题：在上面的性质之内自己修，事后记一笔，不必回来问 [N01]。
- 本件交付稿被 commit_gate 拒绝、而拒绝只涉及标注（缺 C 或 N 标签、未标的期望词或代码断言、手写时间）时，属工程，不属核对纪律 A 类第 6 条：补标签或改写措辞而不改实质与判据，重新过门，保留被拒的回执，列出改动的行；MISMATCH 仍须停 [N01]。
- 先 `nvidia-smi`，不碰别人的进程，不用 sudo；看不懂的地方停下问，不猜 [N01]。

```access
READ   | pc  | T5\wayformer_posttraining_ports
READ   | pc  | T5\cl1012_wf31_round1_prelaunch
READ   | pc  | T5\cl788_wayformer_ledger_stage_b\records
READ   | pc  | T5\cl231_policy_stage_real_run\results
READ   | pc  | T5\cl443_wayformer_plan_v0_3\out
READ   | pc  | T5\cl635_skills_release_active
READ   | pc  | T5\cl149_seed2_usability_gate
WRITE  | pc  | T5\wayformer_posttraining_ports\policy31\*
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211
WRITE  | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_rehearsal_20261211_cl1012_*
FORBID | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_formal_20261211_a01
FORBID | 241 | /home/thsxw/cl812_s06_production_01/real_score_06_01
FORBID | 241 | /home/thsxw/cl812_s07_rehearsal_01/real_score_07_01
FORBID | 241 | /home/thsxw/cl812_s08_rehearsal_01/real_score_08_01
```

```claims
C01 | exec | T5\wayformer_posttraining_ports\policy31\bindings_20261211\bound_launch_r3.py | ed731f361d13f37b346603f7ccb099e4ee546810b49f117851aba5d226181797
C02 | sha | T5\wayformer_posttraining_ports\policy31\bindings_20261211\FORMAL_PROFILE_CANDIDATE.json | d576452a7cad5de61ebfc5860a0052b1716a1d1ff23ca68f2887d0f72aba1cd0
C03 | exec | T5\wayformer_posttraining_ports\policy31\bindings_20261211\make_bound_fixture_r3.py | 29c811fddaa0616376eb8c2a05aaa7996a6c32f9888c14db3e4e8580af8fa802
C04 | sha | T5\cl704_wayformer_line_roadmap\WAYFORMER_NUPLAN_SERVER_CHECKLIST_TO_20261229.md | 49f7a086e4b3bc82d6ea1c3d26994ca02192c22382e57e05c8aad35b4381ced1
C05 | sha | T5\cl1012_wf31_round1_prelaunch\WALK_CL1012_WF31_ROUND1_20261211.md | 2c7019d20435e5e8eedfb43fa47c09291a6ede70db8bd7157e06903609aaf51f
C06 | sha | T5\cl1012_wf31_round1_prelaunch\EVIDENCE_CL1012_WF31_ROUND1_20261211.md | e142f92a8df76acc136179adcea673b956b48217cc84629236f3704c3b63bc01
C07 | line | T5\wayformer_posttraining_ports\policy31\report.py | 17 | contains "('L=1-26', 1, 26), ('L=27-52', 27, 52), ('L>=53', 53, 10 ** 9)"
C08 | line | T5\wayformer_posttraining_ports\policy31\report.py | 333 | contains "L_STRATA[1:]"
C09 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 98 | contains "L 分档套用 §3 的开发集切点"
C10 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 136 | contains "the Wayformer development L cuts from §3"
C11 | line | T5\cl788_wayformer_ledger_stage_b\records\S05_FULL_VERIFY_RAW.txt | 27 | contains ""wayformer_cuts": [19.0, 44.0]"
C12 | sha | T5\cl175_v1_1_two_fixes\v1_1\code\cl162\report.py | 96f859966533474638c144a3a2a90a2e8dcce50582d58d50c41f5d889c70c2fa
C13 | line | T5\wayformer_posttraining_ports\policy31\bindings_20261211\bound_launch_r3.py | 189 | contains "require_reservation(u, mode)"
C14 | line | T5\wayformer_posttraining_ports\policy31\bindings_20261211\bound_launch_r3.py | 185 | contains "fits.mkdir(exist_ok=False)"
C15 | line | T5\wayformer_posttraining_ports\policy31\bindings_20261211\bound_launch_r3.py | 206 | contains "raise RuntimeError(f'{mode} failed, rc={proc.returncode}; see {log}')"
C16 | sha | T5\cl231_policy_stage_real_run\results\driver.sh | 22b42ac93e749a71a5fe52ba15b066aae0f4ed1aa5584a41c77504641dee16aa
C17 | line | T5\wayformer_posttraining_ports\policy31\bindings_20261211\DEV_ACCESS_ENTRIES_POLICY31_DRAFT_CL1010_r2.md | 11 | contains "失败的记实际首次打开时间"
C18 | line | T5\wayformer_posttraining_ports\policy31\bindings_20261211\bound_launch_r3.py | 144 | contains "print('WF31_PROJECT_BEGIN',seed,flush=True)"
C19 | sha | T5\wayformer_posttraining_ports\policy31\bindings_20261211\CL1010_RUNTIME_SHA256.txt | e310185e9b9afca795281b50ada814bea6c2b208095182a2a0c669a1e3b5b7bc
C20 | sha | T5\wayformer_posttraining_ports\policy31\report.py | 96f859966533474638c144a3a2a90a2e8dcce50582d58d50c41f5d889c70c2fa
C21 | sha | T5\wayformer_posttraining_ports\policy31\variants_v12\run_pipeline.py | 0a22d61979538dc3713236ea0f8855263175b27c1f5263e1ebfc824712c66186
C22 | sha | T5\cl788_wayformer_ledger_stage_b\records\S05_FULL_VERIFY_RAW.txt | 19ea1e283fa37e35fbc2012ec9e2ac3cb5451cd7c9eadf6ae85105c1da404f6b
C23 | line | T5\cl788_wayformer_ledger_stage_b\records\S05_FULL_VERIFY_RAW.txt | 27 | contains ""wayformer_positive_L_counts""
C24 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C25 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 310 | contains "Hyndman–Fan 第 7 型 p=1/3、2/3 分位数"
C26 | sha | T5\wayformer_posttraining_ports\policy31\bindings_20261211\DEV_ACCESS_ENTRIES_POLICY31_DRAFT_CL1010_r2.md | 10a0b4926cf751c88dfd96c1e88c41c72b8557be5464610ec2bf32eca109daaf
C27 | line | T5\cl231_policy_stage_real_run\results\driver.sh | 33 | contains "[ "$fg" -ge 8192 ]"
C28 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C29 | plan | CL1012.F1-F6
N01 | nocode | dispatch for pre-release fixes and a CPU rehearsal of a candidate that is not released; nothing real is converted or fitted
```
