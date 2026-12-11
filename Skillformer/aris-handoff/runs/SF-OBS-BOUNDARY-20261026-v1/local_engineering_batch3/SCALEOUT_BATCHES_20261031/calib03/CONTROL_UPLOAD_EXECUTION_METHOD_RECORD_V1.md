# calib03 control-upload 执行方式记录

状态：`COMPLETE_RUNNER_EXIT_0_GATE_CLOSED`。

- 用户仅批准 `control-upload` attempt 1；未批准 `batch-extract`。
- 请求 v2 SHA：`c070d2186aa6f74cf4c461b82e01d7dd6390649cb428e1ada996fd07a8784523`。
- HOLD_TEXT SHA：`441de51dcfbb81ff70f934629920986d8f85ce563b258b30619bcdcb1f62de4e`。
- 本地 gate open/close 不请求提权或网络权限。
- 只对以下 runner 命令请求 `sandbox_permissions=require_escalated`：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v1.py' 'calib03' 'control-upload'
```

- `21:30` 只作为 plan 占位字段，不记为另一主线真实安排；用户实际确认的是下一次 preflight/launch 至少 60 分钟以后，并以本人担保维持占用。
- 动作一通过后不通知释放；占用继续到动作二结束或停止，除非用户另行决定。
- 提权请求是否发出：是，只针对上述 runner 命令。
- 宿主是否允许执行：是；命令实际运行并返回。
- 是否看到宿主界面确认：无法确定；工具结果没有提供独立的界面显示证据。
- runner 是否启动及退出码：已启动一次，exit 0；没有第二次尝试。
- gate close：runner 返回后先 close，exit 0；close 后 policy SHA `72e1fc1498d3a43edc7117dccad38492dc7da0bf2b14f94f7bbaa54bca7587f0`，全部操作开关关闭。
- 工程验收：PASS；验收报告 SHA `8bf6c17d8265259e7238cb969819b9dedfb8d533f94a8a7819dc6e4f4a70bf3d`。
- record-result audit SHA `503da78972c1aa6b5fb12faa2f924d691024f05799ae0e2e3080588641d873f6`；最终 policy SHA `58259a0c0c51440230ca9f9d435d2d5d291ec1ccddb40ae815e5c29c9070eb74`，control-upload 为 `RESULT_PASS_RECORDED`，batch-extract 仍为 `NOT_STARTED`。
- 释放通知：未发送；按用户决定继续占用。
