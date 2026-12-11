# 入口偏离登记 v5（CL v0.98；DRAFT_NOT_FROZEN）

基础：`tpack\ENTRYPOINT_DEVIATION_REGISTER_v4_DRAFT.md`（c90bedc2…）。未在下面提到的条目保持不变，原件保留。登记不等于批准。依据：`APPROVAL_NOTE_CL_v0_98_D0R3_exec_Tpack_rev.md`（e297b6a3…）。

| # | 项目 | 上游 | 本次测试 | 备注 |
|---|---|---|---|---|
| #9（更新） | `float32_matmul_precision` | 绑定的 `train.py` 第 4 行 `medium` | `highest` | 建立全精度测试基线，不是证明最适合正式训练。正式训练另定 |
| #10（待裁定） | `MultiStepLR(verbose=True)` | `autobot.py` 第 388–389 行 | 未适配 | 服务器 `lr_scheduler.py`（`e5618b99…`）的 `MultiStepLR.__init__` 没有 `verbose`，也没有 `**kwargs`。**T4 进入 fit 时预期 `TypeError`。** 见申请 v2 第 1 节 |
| D-44（更新） | 比对工具 | — | `tpack_compare.py` 增加 `milestone` 模式 | 只读步日志 |

**`base_dataset`（更新 v3 第 3 节）：** 训练读 `c190bd89…`，写 H5 用 `8eb457b6…`。本地静态比对：读路径语法树相同，全文差异只有 36 行带标记的写路径行。这证明这些代码相同，不证明实际 H5、provenance 和训练张量等价。T3 既有的真实读取和成员核对保留。
