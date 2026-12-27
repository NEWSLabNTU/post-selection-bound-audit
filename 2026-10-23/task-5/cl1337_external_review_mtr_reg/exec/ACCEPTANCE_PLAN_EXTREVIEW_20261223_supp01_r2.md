# 验收计划补充 01（承 ACCEPTANCE_PLAN_EXTREVIEW_20261223.md b6832822…）

写于 2026-12-23 01:31，科研（11）。取代 ACCEPTANCE_PLAN_EXTREVIEW_20261223_supp01.md（c82529e8…），只改写作时间：原写 01:35，钟点读数为 01:31。在 r2 工具第一次跑反例之前记下本件摘要。

自己工具的缺陷：第一版组包和核查脚本把“DenseTNT”这个词本身当成文件夹名去掉，只有写成 S6 的行会被标出；第一次无允许表的核查（check_stage01_noallow_run01.txt）因此漏标 D4 第 92 行。修法：只去掉带下划线的文件夹名（`_densetnt`、`densetnt_`、`dense_`）。行和期望值不变。

- 组包 `exec\tools\build_package_r2.py` 243e686201a8d6cfd94aa9ef990257446a3e4b6942fd2c3723249949b917ff90；重组到 stage02，字节与 stage01 相同（09136c4b…）。
- 核查 `exec\tools\check_package_r2.py` ceb833f8d54e38c25490880c37fb3eca4458e046d79c59d8f7a6b8ec1f8aeec3；无允许表一跑标出 D4 第 11、74、75、92 行（check_stage02_noallow_run01.txt）。
- 四行逐行读过，都是冻结合同的设计文字，写入 `exec\tools\ALLOW_DENSE_r1.txt`。
- 反例与总跑 `exec\tools\run_checks_r2.py` 1b2b7b597eebb81e412389238c4bb4ff5d130ebdee2377530878808fafe8980d，反例放 `exec\neg_r2\`。
