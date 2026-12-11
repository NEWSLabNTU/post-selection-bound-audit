# CL739 r2 补充 06：取回对象编号表与评估窗口表供审查方独立复算等效样本；加报各录制对降幅的贡献（无标签）

级别 1 - 写错的代价是补充 07 主句的核心数（P_del 等效样本降到 0.79）没有独立复算就冻结，或贡献的口径与等效样本不一致；恢复途径是无标签、可重算。
Action: run [v1.3 候选包 C03]
写于 2026-11-28 23:21，审查方（读交接 CL744 [C01] 后的审查会话），skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C02]。收件：交付了 `REPORT_CL739.md` 的 Claude Code 会话（补充 05 做完后再做本补充）。依据：负责人 23:19 裁定 [C04]；你的覆盖文件与脚本 [C05][C06]。

发送条件：负责人把本补充发给你，即批准你照做。

## 1 取回（只读服务器，写本机）

- 把 241 上的对象编号表 `inputs/object_ids_cache.json`（应为 35bab365…）与特征目录 `policy_pipeline_v1_0/features` 下的 `eval_windows.csv`、`windows_index.csv`、`MANIFEST.json` 取回到 `T5\cl739_v1_3_and_stage0_dispatch\structure_fetch\`，本机与 241 的 SHA 逐个相同，`MANIFEST.json` 里列的两个 csv 摘要相符。
- 取回前先在 241 上只读打印两个 csv 的表头：任何一列若是收益、误差或标签派生的量，停下报告，不取回。
- 交付列出四个文件的 SHA 与表头。

## 2 各录制对等效样本降幅的贡献

- 口径与你的覆盖脚本相同 [C06]：任意两窗版身份、训练权重；三个级别都算，槽位为主。
- 定义：降幅来自 E = Σ_k W_k² − Σ_i w_i²（身份内完全相关时比条目独立时多出的平方和）；每个身份的 W_k² − Σ_{i∈k} w_i² 归到它所在的录制，报每段录制占 E 的份额。
- 报：份额最大的 10 段录制，每段写车日、城市层、评估窗口数、可替换窗口数、该录制每个条目的训练权重、被覆盖的条目数与身份数、该录制可替换窗口 `ego_speed_t0_mps` 的中位数与最大值；另报全部录制份额的累计曲线（前 1、3、5、10 段各占多少）。
- 自查：各录制份额之和为 1；E 与覆盖文件的 n_corr、n_ind 一致。

## 3 约束与交付

- 不读任何收益或标签表；新脚本放在你自己的 `tools/` 下；不改 v1.3 代码。
- 交付：脚本与 SHA、原始输出、`records/NEFF_BY_RECORDING.md`，然后停下。

```claims
C01 | sha | T5\cl744_handoff_planted_signal_after_push63_review\HANDOFF_CL744_PLANTED_SIGNAL_AFTER_PUSH63_REVIEW_r2.md | 40a359911bb50ddec2b591739c473230914b5ca10b90aa28b1003285d656b856
C02 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C03 | exec | T5\cl739_v1_3_and_stage0_dispatch\V1_3_PACKAGE_CL739_candidate.tar | dcddc9057d8774b2228d85cd6b0108579991939bfcbb1bfdc5808c932eb47d73
C04 | sha | T5\cl750_neff_recompute\RULINGS_2026-11-28_2319.md | 72607f2b314aec0aa47c127772f6858e77240476947e955d8aaff7b928833123
C05 | sha | T5\cl739_v1_3_and_stage0_dispatch\records\COVERAGE_STAGE0_REAL.md | edd738932c7332428eaade5a7586a18b3d2e1ae6364937e6142ad44733cec38b
C06 | sha | T5\cl739_v1_3_and_stage0_dispatch\tools\coverage_stage0.py | d7acc25c7e42df2de6fd0eb7f1883b26e9b7f27cc9e112c7ad35686ead95aeae
```
