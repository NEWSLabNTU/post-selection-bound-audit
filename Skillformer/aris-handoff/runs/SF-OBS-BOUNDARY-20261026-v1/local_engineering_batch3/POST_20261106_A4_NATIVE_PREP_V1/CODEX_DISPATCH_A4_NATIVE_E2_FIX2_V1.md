# 派发：E2 白名单第二轮修复（只限本地）

**授权依据：**
- 用户原文：“这件事情我建议你来决定”。
- Claude 的决定：允许再做一轮修复，范围只限于 `CLAUDE_A4_NATIVE_E1_E2_REVIEW_RESPONSE_V1.md`（`a71b86b6…`）中的 B1。理由：问题出在 Claude 写的规格，修复只涉及一个正则；若不修，native 训练几乎必然被误判为失败。审查标准不放宽；这一轮如果仍有 BLOCK，就停下来交给用户。

## 要做的事

1. 新建 `a4_action_remote_v6.py`。与 v5 相比只改一处：`NESTED_WARNING` 在 `future\.` 之后加一个可选尾缀 `( \(Triggered internally at [^()\x00-\x1f\x7f]*/aten/src/ATen/NestedTensorImpl\.cpp:[0-9]+\.\))?`。runner 只更新导入和 remote 文件名，新建 `a4_action_runner_v6.py`；如果 common 或 gate 的 CHAIN 需要同步，也只改版本名。旧版本全部保留，每个新文件附 diff。
2. 测试：
   - 实际观测到的带尾缀告警，配合 exit 0：PASS，stderr 原样保留；
   - 尾缀里的文件名换成别的 `.cpp`：拒绝；
   - 尾缀后面还有其他文字：拒绝；
   - 原有 E2 的 4 个用例，以及两对和三对告警行的情况：结果与之前一致；
   - 在 policy 副本上，用真实 gate 和 runner 依次走 upload → raw → output_only；其中 raw 回传带尾缀告警的合成封套，必须通过验收；
   - 旧的测试套件全部回归通过；真实 policy 前后保持不变。
3. 动作链的 SHA 变化后重新绑定草案。资源限额和静态包内容都不改。
4. 交付 `A4_NATIVE_E2_FIX2_DELIVERY_REQUEST_V1.md`。

**禁止：** 连接服务器、查询服务器 GPU、启动任务、改动训练代码或科学参数、释放 `read2-final-20261105-hold`、冻结 U。
