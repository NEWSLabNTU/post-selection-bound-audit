# EVIDENCE CL1012：Wayformer nuPlan 31 槽第一轮的易失证据清单 [C01][C02]

Tier 2 - 判错的代价是第一轮跑完后才发现登记、访问记录或论文要的某样东西运行没有留下；恢复途径：本件不放行任何运行，缺的行在放行前补到包装或代码里 [N01]。
Action: none
写于 2026-12-11 16:01，会话「科研（7）」，技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

**结论：E1 与 E5 两行现在取不到，阻断放行；E3、E7 须在修补后的重演与包装里捕获** [N01]。管辖文本是 Wayformer nuPlan 计划第二份冻结候选稿 [C01] 的第一轮相关条目、访问草稿 [C02][C03] 与拟合前绑定清单 [C04]；我按其中每个“核、锁定、记录、相同”逐条列行 [N01]。

| 需要方 | 证据 | 由谁写 | 何时之后取不到 | 比对 | 状态 |
|---|---|---|---|---|---|
| E1 计划 §3 L 三档 [C05]、P7.10 [C06]、模型专用常数清单 [C07] | Wayformer 开发切点 19 与 44，打分前已记 [C08] | 报告模块应读用；现在写死 AutoBot 切点 [C09] | 切点本身已存档；一旦 own 打开组装表，报告就按错的分档写出 | 修补后由执行方脚本从 S05 原行读出并在真实特征上复算三档窗数 | **运行不使用，阻断** [N01] |
| E2 Δ_WF 全精度显式传入，在看任何策略收益前锁定 [C10] | 各模式 CONFIG.json 的 delta_mm 与 delta_source | 拟合子进程写 [C11]；入口核 [C12] | 运行保留 | 入口自检 | 运行保留 [N01] |
| E3 真实标签前以合成输入走完全流程并冻结入口、分析代码与列哈希 [C13] | 修补后的运行清单摘要与一次重演回执 | 执行方 | 6788 只证明修补前的 r3 [C14] | 统筹核清单与回执 | **修补后须重演捕获** [N01] |
| E4 重跑前记录原因、保留旧输出 [C13][C15] | 旧根与旧 fits 目录 | 入口建目录时不许已存在 [C16][C17] | 运行保留 | 目录存在性 | 运行保留 [N01] |
| E5 预留在先、实际首次打开时刻、起止时间、退出码与首条报错 [C18][C19] | 带时间戳的标准输出、退出记录 | 入口只打印、不加时间戳、不写退出记录 [C20] | 进程结束即失 | 统筹据此写闭合条目 | **取不到，阻断：由包装捕获** [N01] |
| E6 V-add、V-loso 的六个主文件与 own 逐字节相同 [C21] | 比较回执的 six_equal | 入口只在三模式都成功后写 [C22] | 中途失败时回执不写，但 own_base 与各变体目录保留，可从文件重算 | 入口比较 | 文件保留 [N01] |
| E7 运行卡与数值设定（评估 highest、确定性） | CONFIG.json 的 platform 与 cublas 设定 [C23]；启动时的 nvidia-smi 快照 | 子进程写前者；后者无人写 | 快照只在启动时刻可得 | 包装启动时记录 | **须包装捕获** [N01] |
| E8 不可评分窗的处置 [C24] | 三颗不可评分窗数为零 | Δ_WF 锁定件已记 [C25] | 已存档 | — | 已关闭 [N01] |
| E9 第一次查看策略收益的时刻与人员 [C26] | 访问记录一条 | 统筹在首次打开 report_P7.json 时写 | 打开那一刻 | — | 流程，放行时写明 [N01] |
| E10 拟合用时，供 12/29 排程 | 各模式的 timing JSON | 子进程写 [C27] | 运行保留 | — | 运行保留 [N01] |

```claims
C01 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C02 | sha | T5\wayformer_posttraining_ports\policy31\bindings_20261211\DEV_ACCESS_ENTRIES_POLICY31_DRAFT_20261211_r2.md | 9fead12ccf58d8f142f5cf9c316a43ebf45d451d98fe7fe13cf926e8cc6c3f0d
C03 | sha | T5\wayformer_posttraining_ports\policy31\bindings_20261211\DEV_ACCESS_ENTRIES_POLICY31_DRAFT_CL1010_r2.md | 10a0b4926cf751c88dfd96c1e88c41c72b8557be5464610ec2bf32eca109daaf
C04 | sha | T5\wayformer_posttraining_ports\policy31\bindings_20261211\WAYFORMER_NUPLAN_POLICY31_PREFIT_BINDINGS_20261211.md | 57463e084999cf00524178e6701c3d34ed729f3b91f4b51392a17546f442631b
C05 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 310 | contains "Hyndman–Fan 第 7 型 p=1/3、2/3 分位数"
C06 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 98 | contains "L 分档套用 §3 的开发集切点"
C07 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 136 | contains "the Wayformer development L cuts from §3"
C08 | line | T5\cl788_wayformer_ledger_stage_b\records\S05_FULL_VERIFY_RAW.txt | 27 | contains ""wayformer_cuts": [19.0, 44.0]"
C09 | line | T5\wayformer_posttraining_ports\policy31\report.py | 17 | contains "('L=1-26', 1, 26), ('L=27-52', 27, 52), ('L>=53', 53, 10 ** 9)"
C10 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 327 | contains "真实 Δ 在任何策略收益前确定，显式传给已登记真实标签入口"
C11 | line | T5\wayformer_posttraining_ports\policy31\variants_v12\run_pipeline.py | 135 | contains "'delta_mm': delta, 'delta_source': a.delta"
C12 | line | T5\wayformer_posttraining_ports\policy31\bindings_20261211\bound_launch_r3.py | 209 | contains "if record['delta_source']!=delta:"
C13 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 328 | contains "并冻结入口、分析代码与列哈希。重跑前记录原因、保留旧输出"
C14 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6788_10.4.42.241\stdout.txt | 79 | contains "WF31_CL1010_REHEARSAL_COMPLETE"
C15 | line | T5\wayformer_posttraining_ports\policy31\bindings_20261211\DEV_ACCESS_ENTRIES_POLICY31_DRAFT_CL1010_r2.md | 12 | contains "保留 a01 与原始记录"
C16 | line | T5\wayformer_posttraining_ports\policy31\bindings_20261211\bound_launch_r3.py | 140 | contains "root.mkdir(exist_ok=False)"
C17 | line | T5\wayformer_posttraining_ports\policy31\bindings_20261211\bound_launch_r3.py | 185 | contains "fits.mkdir(exist_ok=False)"
C18 | line | T5\wayformer_posttraining_ports\policy31\bindings_20261211\DEV_ACCESS_ENTRIES_POLICY31_DRAFT_CL1010_r2.md | 11 | contains "失败的记实际首次打开时间"
C19 | line | T5\wayformer_posttraining_ports\policy31\bindings_20261211\DEV_ACCESS_ENTRIES_POLICY31_DRAFT_20261211_r2.md | 21 | contains "event=reserved_before_open"
C20 | line | T5\wayformer_posttraining_ports\policy31\bindings_20261211\bound_launch_r3.py | 144 | contains "print('WF31_PROJECT_BEGIN',seed,flush=True)"
C21 | line | T5\wayformer_posttraining_ports\policy31\bindings_20261211\WAYFORMER_NUPLAN_POLICY31_PREFIT_BINDINGS_20261211.md | 39 | contains "各自的三份动作和三份选择必须与 own 的六个相应文件逐字节一致"
C22 | line | T5\wayformer_posttraining_ports\policy31\bindings_20261211\bound_launch_r3.py | 222 | contains "FIT_COMPARISON_RECEIPT.json"
C23 | line | T5\wayformer_posttraining_ports\policy31\variants_v12\run_pipeline.py | 143 | contains "'cublas_workspace_config': os.environ.get('CUBLAS_WORKSPACE_CONFIG')"
C24 | line | T5\wayformer_posttraining_ports\policy31\bindings_20261211\DEV_ACCESS_ENTRIES_POLICY31_DRAFT_CL1010_r2.md | 13 | contains "如果报告不可评分的窗"
C25 | sha | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\records\delta_wf_lock_real_01\DELTA_WF.json | de864fdda84cf37d0a26027d393a39b78ed9cd83cd56395117c4e17c273a751e
C26 | line | T5\wayformer_posttraining_ports\policy31\bindings_20261211\DEV_ACCESS_ENTRIES_POLICY31_DRAFT_20261211_r2.md | 19 | contains "第一次查看收益"
C27 | line | T5\wayformer_posttraining_ports\policy31\variants_v12\run_pipeline.py | 305 | contains "json.dump({'timing': timing, 'fits': len(fitlog), 'failures': failures}, f, indent=1)"
N01 | nocode | reviewer's vanishing-evidence inventory for a candidate that is not released
```
