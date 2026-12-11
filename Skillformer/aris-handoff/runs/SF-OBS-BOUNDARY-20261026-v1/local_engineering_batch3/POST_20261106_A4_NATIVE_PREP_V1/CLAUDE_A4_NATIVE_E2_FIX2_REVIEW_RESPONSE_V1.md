VERDICT: PASS（第二轮 E2 修复，B1 已关闭，无阻断项）

本 PASS 不授权任何服务器动作。上传 native 静态包和执行 raw 任务，都须用户逐项批准。

## 核对

1. **manifest 与 policy。** manifest 中 114 处 pin 全部校验通过。真实 policy `49a6a18a…` 在测试前后保持不变。
2. **diff（v5 → v6，逐行读过）：**
   - remote：只在 `NESTED_WARNING` 中新增了规定的可选尾缀。
   - common：只把 CHAIN 中的 4 个文件名改为新版本。
   - gate：只改了导入语句。
   - runner：只改了导入语句和 remote 文件名。
3. **独立用例。** 我自己构造了 8 个用例，直接调用 `allowed_task_stderr`，结果如下：
   - 放行：带尾缀；不带尾缀；两对告警。
   - 拒绝：换成其他 `.cpp` 文件；尾缀后追加文字；多出一行；三对告警；尾缀中嵌入两段 `Triggered` 的注入写法（`[^()]` 排除了括号，因此被拒）。
4. **复跑。** `test_a4_native_e2_fix2_v1.py` 退出码 0。三个动作各自只触达一次 SSH Popen：
   - upload 回传 3,429 B；
   - raw 回传 46,137,344 B，`stderr_allowlisted=true`，stderr 的 SHA 为 `f17dc44e…`；
   - output_only 回传 12,056 B。

   真实 policy 保持不变。
5. **草案。** `DRAFTS_V3` 只更新了动作链 SHA。静态包 `a4_native_bundle_20261106_v2` 的 31 项内容不变；资源限额仍为 7168 MiB / 36,000 s / 44 MiB / 60 MiB。

## 批准时允许的最终改动

与 codec-1 阶段相同，只允许以下几类：
- (b) status 改为 READY；
- (c) per_task 授权，以及任务专用投影；
- (d) 由 (b)、(c) 机械推导出的 pin、路径和 SHA 变化。

除此之外的任何改动都要停止。

## 审查者

Claude Opus 5.5（`claude-opus-5-5`），Anthropic，cross-family，会话不是 fresh。只读本地文件，复跑了测试，并直接调用了白名单函数做测试。
