# Wayformer nuPlan policy31：CL1010 开发集访问草稿补记
Tier 1 - 这是核对稿。草稿可以修正；访问未登记，不能据此打开。
Action: none

沿用 r2 草稿的六个用途和首次查看条目，登记绑定值以换入 `bound_launch_r3.py` 后负责人明确批准的版本为准。登记前核对该入口、冻结的登记材料、正式 profile 与放行文件的摘要；三个种子的预留与只读账本/回执全通过，才开始第一个种子投影。预留不是已开读；`WF31_PROJECT_BEGIN` 是开始调用打开路径，不证明文件已成功打开。 [C01][C02]

**G4 已关闭，替换补核报告中的“查不到”。** GATE_CL1010_R2 与已绑定的 Δ_WF 锁定件确认，20261006、20261007、20261008 三份 primary/formal 表各有 2,915 条窗记录，各自 `n_na_windows = 0` [C06][C07]。锁定程序第 84 行用窗记录总数减去可评分窗数 [C08]。此次仅复核锁定汇总，未重新打开真实打分；原有中止和失败记账规则不变。 [C04][C05][C06][C07][C08]

转换发生故障的登记口径：
- **未打开任何一颗**：关闭三条预留为未访问，附故障点和退出证据。不得继续拿旧预留重试；有更正后的绑定、重新登记和负责人确认才可重提。如果从未创建目标根，是否沿用原名由负责人核准。
- **已有种子打开后失败**：按种子单独结账。已经完成的记实际打开和完成；失败的记实际首次打开时间（无证据则记「打开已尝试，成功与否不能确认」）、开始及退出时间、退出码、首条报错、脚本/profile/放行摘要、预留号及保留的部分输出。后续未调用的明确记未访问。收据未产出不表示未访问。
- **不自动重跑、不沿用旧预留或覆盖 a01** [C01]。只有负责人明确批准新的一次访问、重新登记并重新绑定 profile 和放行文件后，才准新开同一父目录下未使用的 `wayformer_nuplan_policy31_formal_20261211_a02`（若已使用则使用下一个新编号）[C03]。保留 a01 与原始记录，不从中拼接半张表。 [C01][C02][C03]
- 如果报告不可评分的窗，保留原报错和证据、停在转换、不启动拟合。不得跳窗、填值、改检查，或为诊断再读一次；把具体 seed/window 和拟合支持范围的影响交负责人裁定。 [C04][C05]

```claims
C01 | sha | T5\wayformer_posttraining_ports\policy31\bindings_20261211\bound_launch_r3.py | ed731f361d13f37b346603f7ccb099e4ee546810b49f117851aba5d226181797
C02 | sha | T5\wayformer_posttraining_ports\policy31\bindings_20261211\DEV_ACCESS_ENTRIES_POLICY31_DRAFT_20261211_r2.md | 9fead12ccf58d8f142f5cf9c316a43ebf45d451d98fe7fe13cf926e8cc6c3f0d
C03 | sha | T5\wayformer_posttraining_ports\policy31\bindings_20261211\FORMAL_PROFILE_CANDIDATE.json | d576452a7cad5de61ebfc5860a0052b1716a1d1ff23ca68f2887d0f72aba1cd0
C04 | line | T5\wayformer_posttraining_ports\policy31\native_scores.py | 24 | contains "unscorable window requires registered disposition"
C05 | line | T5\wayformer_posttraining_ports\policy31\convert.py | 154 | contains "not scorable"
C06 | sha | T5\cl1010_gate_wf_nuplan_policy31_bundle_20261211\GATE_CL1010_R2_SUPPLEMENT_CHECK.md | 0a57187b87107afbb08f8514e65b05f5a74f3de33ef82dc6f76a4e16b9ee5c3b
C07 | sha | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\records\delta_wf_lock_real_01\DELTA_WF.json | de864fdda84cf37d0a26027d393a39b78ed9cd83cd56395117c4e17c273a751e
C08 | line | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\exec\delta_wf_lock.py | 84 | contains "n_na_windows=len(windows) - len(scorable)"
```
