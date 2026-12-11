# 裁定记录：WOMD 训练停下重开，data_order_seed 等于 seed（2026-11-15 18:26）

- 依据：`REPORT_CL213_START.md`（e7915530e1b937d67590bf644c72b30fdbeb4602edb821d4a60bb86e63d701c0）与 `config_actual_20261006.json`、`config_actual_20261007.json`：两颗种子的 `data_order_seed` 均为 20261008（沿用 nuPlan 种子 3 模板的值），而 `seed` 分别为 20261006、20261007，训练入口因此走 `train_entry.py` 第 548–550 行"不相等"分支。nuPlan 三颗正式训练的 `data_order_seed` 均等于各自 `seed`（CL185 报告 35ba171f27bcc0d260d7462eb82436c038d3b98899388aff09224d673ddfe156 第 52 行），从未走该分支。原因在审查方：CL213 只写了"种子"可改，未写明 `data_order_seed` 须等于 `seed`。
- 审查方 18:2x 的建议：停下两颗（只终止本任务的两个训练进程，输出保留作证据、不用于分析）；三颗配置都设 `data_order_seed = seed`；重做 64 步重复性检查后重新并行开训。
- 用户 18:26 原话：「同意停下重开」
- 据此：照上执行；登记稿补充说明 03 记录此事。停下时两颗都在第 1 个 epoch，没有任何 epoch checkpoint、没有任何评估。

- 审查方更正（2026-11-15 19:2x）：上文"停下时两颗都在第 1 个 epoch，没有任何 epoch checkpoint"有误。实际 18:29 发出停止请求时第 1 个 epoch 已有 checkpoint，执行方改用受控停止，两颗在第 2 个 epoch 结束后退出；见 REPORT_CL213_RESTART.md（a3300598bc34c6acad5ca82d560ac61b868029163019cdc69b64e8a518605503）。不影响裁定内容。
