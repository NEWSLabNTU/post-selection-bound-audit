# 派发：共卡启动规则（仅本地；不含服务器动作）

依据：`SHARED_GPU_START_RULE_DESIGN_V1.md`（SHA `e0f35923241b4c02d4e90391829eeb0d2e1ec2d2e293a75a46b9b835225c3f4c`）。用户原文已写在设计文件中。

1. 用一个 fresh Codex 会话审查设计文本，只读。结论写入 `FRESH_CODEX_SHARED_GPU_DESIGN_REVIEW_V1.md`。如果结论是 BLOCK，就停下，交回 Claude。
2. 结论为 PASS 后：
   - 把这次规则变更登记到 AMENDMENT 和 tracker；
   - 修改真实 policy 的 `lab_resources.startup_idle_gate` 之前，先备份快照，并附上用户原文。只改这一项，改完后做机械核对，确认其他内容没有变化。
3. 按设计中“版本化”一节实现第 1–5 步。旧文件全部保留，每个新文件附上与上一版的 diff。
4. 测试：
   - 用合成的 nvidia-smi 输出测试 R2：空闲显存不足、恰好等于阈值、多张 GPU、输出格式异常、查询超时；
   - 用假 torch 测试 R3：上限在第一次分配显存之前就已设置；
   - 测试 R4 的复查；
   - 测试 gate 在 R1 字段为 true 或缺失时拒绝；
   - 原有测试套件全部回归通过；
   - 在 policy 副本上，用真实 gate 和 runner 依次走 upload v4 和 task，各自走到注入的 SSH Popen；
   - 用真实 v5 入口对最终 spec 做 preflight，结果应为 PASS；
   - 真实 policy 在测试前后保持不变（第 2 步那一项除外）。
5. 交付：`SHARED_GPU_DELIVERY_REQUEST_V1.md`，交 Claude 复审。

禁止：连接服务器、查询 GPU、启动任务、修改预注册或合同、释放 read2-final-20261105-hold。不得改动除 GPU 启动规则以外的任何参数。
