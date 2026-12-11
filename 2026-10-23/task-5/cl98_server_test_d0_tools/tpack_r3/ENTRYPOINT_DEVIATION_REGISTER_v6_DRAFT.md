# 入口偏离登记 v6（CL v0.98；DRAFT_NOT_FROZEN）

基础：`tpack_r2\ENTRYPOINT_DEVIATION_REGISTER_v5_DRAFT.md`（8770f4c1…）。未在下面提到的条目保持不变，原件保留。登记不等于批准。依据：`APPROVAL_NOTE_CL_v0_98_Tpack_r3_local.md`（2875e012…）。

| # | 项目 | 上游 | 本次测试 | 备注 |
|---|---|---|---|---|
| #10（已裁定，方案 A） | `MultiStepLR(verbose=True)` | `autobot.py` 第 388–389 行 | `multistep_lr_adapter=drop_verbose_keyword_v1` | `entry_lr_adapter.py`：只在 `autobot` 模块局部名称上删除 `verbose`，其余参数原样交给真实类，返回真实对象。上游文件和 torch 的类不改。接受 `none`（不适配，torch 2.11 上构造时 `TypeError`）。解决的是接口不兼容，**不宣称跨版本训练等价**，不构成正式训练批准 |
| D-44（更新） | 比对工具 | — | `tpack_compare.py` 的 `milestone` 模式改判据 | 区分「这一轮实际使用的学习率」和「保存时调度器状态」；多读第 9、10 epoch 两个 checkpoint。里程碑和 `gamma` 未动 |
| D-45（新增） | T2 构造检查 | 无 | `--stop-after trainer` 时调用一次真实 `configure_optimizers()` | 只构造不步进，在预占之前，对象不复用。只在 T2 |

**上一版里需要更正的：** v5 第 #10 条写「T4 进入 fit 时预期 `TypeError`」仍然成立（未适配时）；申请 v2 把本地 torch 2.8 当作没撞到的原因之一，是错的，见申请 v3 第 1 节。

**测试替身（不算入口偏离，记在这里备查）：** `standins/pytorch_lightning` 原来在 epoch 结束钩子**之后**步进调度器，恢复时再补一步，与绑定源码的顺序不符。现在改为末批 `on_train_batch_end` 之前步进，恢复时不补。替身的顺序来自读源码，不是真实 Lightning 的证据。
