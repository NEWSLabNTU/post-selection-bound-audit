# 派发：共卡 V3 增量（仅本地；不含服务器动作）

依据：`SHARED_GPU_DESIGN_V3_DELTA.md`（SHA `f2e7a794f0c4280a0254ec104a7201b2999cea4aa1a84935a414490801c3295e`），用户原文 "Lower cap, cheap retry"。

1. 开一个 fresh Codex 会话审查这份增量设计，只读，结论写成 `FRESH_CODEX_SHARED_GPU_V3_DELTA_REVIEW_V1.md`。若为 BLOCK，停下交给 Claude。
2. 若为 PASS，按增量里“版本”一节实现，重新生成草案，跑完全部测试；登记 AMENDMENT 和 tracker（cap 从 4096 改为 2048，并记录用户原文）。
3. 交付 `SHARED_GPU_V3_DELTA_DELIVERY_REQUEST_V1.md`，由 Claude 复审。

禁止：连接服务器、查询 GPU、启动任务、修改预注册或合同、释放 read2-final-20261105-hold。除 cap 和文件布局外，不得改动任何参数。
