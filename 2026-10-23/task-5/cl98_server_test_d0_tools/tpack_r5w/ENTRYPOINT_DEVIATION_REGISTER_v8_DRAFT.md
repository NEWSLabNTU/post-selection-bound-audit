# 入口偏离登记 v8（CL v0.98；DRAFT_NOT_FROZEN）

基础：`tpack_r4w\ENTRYPOINT_DEVIATION_REGISTER_v7_DRAFT.md`（48f5e93a…）。未在下面提到的条目保持不变，原件保留。登记不等于批准。

| # | 项目 | 上游 | 本次测试 | 备注 |
|---|---|---|---|---|
| D-48（新增） | `exp_name` | `config.yaml` 第 2 行 `'test'`，上游 `train.py` 用于 wandb 和 checkpoint 路径 | 所有运行 `cl98-t4t6`，写在工具配置里 | 入口字节不变。入口不运行 `train.py`，所以不影响路径。见 `EXP_NAME_READ_SITES.md` |

**入口偏离 D-46、D-47：** 不变。入口字节与 `tpack_r4w\rev8\src` 相同。
