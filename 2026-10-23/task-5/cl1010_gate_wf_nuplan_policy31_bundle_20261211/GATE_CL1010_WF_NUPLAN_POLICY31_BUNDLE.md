# 把关记录 CL1010：Wayformer nuPlan 31 槽第一轮策略拟合的正式候选包 [C01]

Tier 1 - 判错的代价是把只走过合成接口的候选包当成可放行的正式运行，第一次打开开发集打分表时才暴露代码问题；恢复途径：候选包未放行、未登记访问，补演练后重交 [N01]。
Action: none
写于 2026-12-11 14:45，会话「科研（6）」，技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
结论：候选包与合成接口演练接受；不构成放行依据，放行前补第 3 节四项 [N01]。

## 1 核对表

| 项 | 原件 | 结果 |
|---|---|---|
| 索引与七个审阅文件的摘要 | 索引 [C01]，我在本机逐个重算 | 七个都相符 [N01] |
| 演练原始回执 | 记录 6787 的 stdout [C02]，57 行读完；meta 返回码 0，用时 15 秒 | 三片转换、组装、三个模式、12 次共用文件比较、三个单点违反、完成标记都在 [C03] |
| 验收计划摘要先于首次运行 | stdout 第 35 行打印计划摘要 c5cc036d… [C15]，与 r2 相符 | 相符 [N01] |
| 程序包 30 个文件 | REHEARSAL_RUNTIME_SHA256.txt，与本机副本比对 | 22 个相符，0 个不符；8 个（计划副本与 wfledger 七个文件）我没在本机按该相对路径找到，未比 [N01] |
| 正式配置对登记计划 | 配置 [C04]；计划第 313、27、274 行 | 每步 8192 行、T 取 1000/3000/10000、每步 64 窗每窗 512 对、重抽 10000 次都与计划相符 [N01] |
| 三颗的账本摘要 | 三份打分回执 RECEIPT.json 的 ledger_sha256 字段，本机读出 | 与配置里三个 ledger_sha256 相符；回执摘要与绑定件相符 [N01] |
| 入口代码 | bound_launch.py 232 行读完 [C05] | 见第 2、3 节 [N01] |
| 合成输入生成器 | make_bound_fixture.py 135 行读完 | 见第 2 节 [N01] |

## 2 交付说法与原件不符的两处

- 索引写“改为舍入值 2.488，检查拒绝”。实际跑的单点违反是把同一个数改成字符串类型 [C06]，不是改成 2.488。按代码，2.488 也会被拒，但这一例没有跑 [N01]。
- 验收计划 A1 的违反例写的是改 20261007 的动作表，实际改的是 20261006 的 [C07]。不影响结论 [N01]。

## 3 放行前要补的四项（都不读真值、不占卡）

- G1 合成输入不像真实输入。十个窗都是同一个合成窗，每窗 L=2，全部可替换 [C08][C09]；真实评估窗 2915 个里可替换的只有 1915 个 [C04]。转换里处理不可替换窗的分支 [C10]、组装和拟合对不可替换评估窗的处理，这次演练都没有走到 [N01]。
- G2 真实档才走的分支一行都没跑：放行文件核对、访问记录预留核对、解锁文件核对 [C11][C12] [N01]。
- G3 转换阶段是逐颗先核预留再打开 [C12]，输出根目录不允许已存在 [C13]。第一颗打开之后第二颗的预留或转换出错时，记什么、怎样重跑，草稿里没有写 [N01]。
- G4 打分表里若有不可评分的窗，投影和转换都会中止 [C14]。真实三颗打分表里有没有这种窗，交付没有说 [N01]。

## 4 我这边还欠的

- 放行前的 WALK 与 EVIDENCE 两件要绑定最终字节，等补完重交后写 [N01]。
- 未读：convert.py、assemble.py、两个 run_pipeline、core、score_store、wfledger 七个文件、stage_and_run 脚本（127 KB）、make_rehearsal_package.py、验收计划 r1 到 r2 的差异。本件结论（接受合成接口演练、不放行）不依赖它们；写 WALK 前全部读完 [N01]。

```claims
C01 | sha | T5\wayformer_posttraining_ports\policy31\bindings_20261211\REVIEW_POLICY31_FORMAL_BUNDLE_20261211.md | a1905d646836d3149628afb287a80735ec98b958db23a43a45970718a93ea97b
C02 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6787_10.4.42.241\stdout.txt | e5fd633d5f60d588fdb40041815e879e18b610a4483705d0ae77d6ddd0e24bcd
C03 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6787_10.4.42.241\stdout.txt | 57 | contains "WF31_SYNTHETIC_241_COMPLETE"
C04 | sha | T5\wayformer_posttraining_ports\policy31\bindings_20261211\FORMAL_PROFILE_CANDIDATE.json | d576452a7cad5de61ebfc5860a0052b1716a1d1ff23ca68f2887d0f72aba1cd0
C05 | sha | T5\wayformer_posttraining_ports\policy31\bindings_20261211\bound_launch.py | bbf006e84f15660d0350b5db791dabbac737026bde9d4aadfa3754e84367e91c
C06 | line | T5\wayformer_posttraining_ports\policy31\bindings_20261211\make_bound_fixture.py | 111 | contains "profile['delta_mm']=str(profile['delta_mm'])"
C07 | line | T5\wayformer_posttraining_ports\policy31\bindings_20261211\make_bound_fixture.py | 107 | contains "G_direct_s20261006.csv"
C08 | line | T5\wayformer_posttraining_ports\policy31\bindings_20261211\make_bound_fixture.py | 65 | contains "w=synthetic_window()"
C09 | line | T5\wayformer_posttraining_ports\policy31\bindings_20261211\make_bound_fixture.py | 86 | contains "evaluation_windows=10,replaceable_windows=10"
C10 | line | T5\wayformer_posttraining_ports\policy31\convert.py | 180 | contains "replacements in a non-replaceable window"
C11 | line | T5\wayformer_posttraining_ports\policy31\bindings_20261211\bound_launch.py | 98 | contains "formal stage requires separate owner-bound authority bytes"
C12 | line | T5\wayformer_posttraining_ports\policy31\bindings_20261211\bound_launch.py | 127 | contains "require_reservation(u, str(seed))"
C13 | line | T5\wayformer_posttraining_ports\policy31\bindings_20261211\bound_launch.py | 121 | contains "root.mkdir(exist_ok=False)"
C14 | line | T5\wayformer_posttraining_ports\policy31\native_scores.py | 24 | contains "unscorable window requires registered disposition"
C15 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6787_10.4.42.241\stdout.txt | 35 | contains "c5cc036dc1356800d06d73eacc8d458257b6b5d47072f3b88e807fbfc18be41b"
N01 | nocode | gate record of a candidate bundle; states what was checked and what must be added before any release
```
