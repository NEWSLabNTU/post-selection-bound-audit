# WOMD 训练与评估登记稿 v1.0 补充说明 03：数据顺序种子（2026-11-15）

针对冻结版（9dc2f184948b389ab2b994271b0fa02ce5507844fa44ea9599583bf47f4ad313）第 3 节。依据：用户 18:26 裁定（`cl213_womd_training\RULINGS_2026-11-15_1826_data_order_seed.md`）。

- 第 3 节"允许的差异"中的"种子"，指 `seed`、`PYTHONHASHSEED` 与 `data_order_seed` 三者，**三者都等于该颗登记种子**（20261006、20261007、20261008），与 nuPlan 三颗正式训练相同（训练入口走 `data_order_seed == seed` 的原有分支）。
- 2026-11-15 17:40、17:45 启动的两次运行误用 `data_order_seed = 20261008`；18:29 发出受控停止请求，两颗都在第 2 个 epoch 结束后退出（`completed_controlled_stopped`，见 `cl213_womd_training\REPORT_CL213_RESTART.md` a3300598bc34c6acad5ca82d560ac61b868029163019cdc69b64e8a518605503）。其目录改名为 `*_VOID_data_order_seed` 保留，只作证据，不进入任何分析，也不作续训来源。18:59、19:04 重开的运行（`womd-s20261006-v2`、`womd-s20261007-v2`）才是登记的正式运行。
