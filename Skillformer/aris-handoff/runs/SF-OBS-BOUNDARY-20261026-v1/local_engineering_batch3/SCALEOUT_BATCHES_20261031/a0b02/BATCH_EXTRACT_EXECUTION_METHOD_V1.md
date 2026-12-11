# a0b02 batch-extract 执行方式记录 v1

- 动作：`scaleout_batch_a0b02 / batch-extract / attempt 1`。
- 固定命令：`& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v4.py' 'a0b02' 'batch-extract'`。
- 仅上述 runner 命令使用 `sandbox_permissions=require_escalated`；本地 policy open/close 未提权。提权请求获准，runner 只启动一次；是否向用户显示独立宿主确认界面：无法确定。
- 22 条 worker SSH 严格串行；首条 SSH 启动为 `2026-11-02T15:08:02.767517+08:00`，末条返回为 `2026-11-02T15:49:05.160349+08:00`。
- runner 返回 exit code `0` 后，先于 `2026-11-02T15:49` 执行 gate close；close 后 policy SHA 为 `33e09c11bc9f3ad11830b40c2b6630741563a2d8337a3fc4c3abde703112c736`，随后才读取本地证据。
- 没有重试、清理或自动重连；本记录不写入私钥路径。
- approval/open/close audit SHA：`2b9198bab5588847614b27caf37da00804dcb7366b4155bd72d68541ebd08d36` / `c896404fff14a174da8027d0e0ace49d2c0d797adfccc17e6c697c257839ca01` / `e246973c518afde96ffec857204c89797d712437e1c55f45cc6f0d2aa2038b86`。

