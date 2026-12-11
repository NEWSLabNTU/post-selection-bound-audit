# 裁定记录：第三颗的配置绑定（CL250 补充 04 的缺漏）

时间：2026-11-20 00:5x（UTC+08:00），本会话内，用户经提问框回答。

## 执行方提出的问题

`forward_cl250_r3.py` 第 220 行从 `CONFIG_DIFF_CL250.json` 的 `binds` 按种子取训练配置绑定，其中只有 20261006 与 20261007。照补充 04 只改四处，第三颗运行会在该行 `KeyError`；主派发 B2（UniTraj 副本与 `autobot.py` 的 SHA 须与该颗种子训练运行所记一致）本身也需要第三颗自己的配置。两个选项：从第三颗的配置绑定（推荐，多一处差别并在报告中披露）；或停下报告。

## 用户原话

> 按第一个选项（从第三颗的配置绑定）做，另加四条：
> 1. 不改 CONFIG_DIFF_CL250.json 与阶段 A 的任何交付物；第三颗的绑定只写进 phase_b_s3/CONFIG_BIND_20261008.json。
> 2. womd-s20261008-v2.json 的 SHA 必须等于 CL268 第一阶段回报第 17 行所记、241 上实测的 2b8fcfe8…3c61（用完整值核对）；不等就停下报告。
> 3. 照主派发 A4：第三颗的预处理键（max_num_agents、past_len、future_len、remove_outliers）与前两颗及评估配置逐键比较，任一不同就停下报告，不重做输入；训练→评估的差异只许落在 A4 列出的键内。
> 4. 照主派发 B2：UniTraj 副本与 autobot.py 的 SHA 须与第三颗训练运行所记一致。这是第五处代码差别，diff 与 SHA 写进报告。
> 这是审查方派发的缺漏，按此执行，不另发派发。

## 完整值的来源

`2b8fcfe822f1744482a4258a88d29b771952f7a00bffbf3221a96f3b6f683c61`：CL268 第一阶段在 241 上实测（`cl131_post_seed2_tools\phase_b\ssh_log\0454_10.4.42.241\stdout.txt` 第 179、190 行，2026-11-18 12:30:16），与 `REPORT_CL268_STAGE1.md`（c8e24e6f…）第 17 行所记前后缀 `2b8fcfe8…3c61` 一致；`cl268_womd_training_ego_bias\build_deploy.py` 第 36 行同值。
