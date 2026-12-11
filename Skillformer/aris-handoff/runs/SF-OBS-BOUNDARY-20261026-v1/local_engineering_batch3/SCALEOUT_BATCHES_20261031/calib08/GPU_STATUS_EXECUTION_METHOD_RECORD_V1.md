# calib08 只读 GPU 状态动作执行方式记录

记录时间：`2026-11-01T17:05:39+08:00`。

状态：`RUNNER_INVOKED_ONCE_LOCAL_POLICY_BINDING_REFUSAL_BEFORE_SSH`。

## 授权与固定绑定

- 用户单独批准 GPU 状态请求 v2，只运行一次；该批准与 calib08 的 control-upload 和
  batch-extract 分开。
- 请求 v2 SHA：`fc4d360c1562fd58ada4a06e6aac85076fb77068ac52386a4dd1ae7dc4864ed7`。
- Claude 限定范围复审 158 回复 SHA：
  `ca1d86c8c0b5cef147c43dfea357e3b234e21c46fc61137f890ce2ef9e3405e8`。
- runner SHA：`d1181d70c4795cb4bb45ed1a7585ac325a404aa0003d193cf1bd70535278ed57`。
- script SHA：`f98701025dc22b2cc0c04c68ea14f776e35ec6f38b7aec9e36aee3610894ab1d`。
- gate SHA：`99d392c1cad867f5537d337b1abf17311661e5bb8f2ba4a2ecebac28e9974a7b`。
- gate 直接消费的严格 approval JSON SHA：
  `c011ad7f62843a9e2bfa82f0e8f6f9887264e548252e7c4f5796db1dbbe02c79`。
- 严格 approval schema 没有 `gate_sha256` 字段；为不改已复审 gate，另建包含批准原文和
  request/review/runner/script/gate 全部 SHA 的 companion binding JSON，SHA：
  `368dd4b6a1e84db758a4ddac92379fff8bada920946da1cb450f72e78c7cf4fa`。

## 实际执行方式

gate `open` 和 `close` 均在本机运行，没有请求宿主网络权限。只对下面这一条固定命令请求
`sandbox_permissions=require_escalated`，理由为“仅用于用户单独批准的 calib08 只读 GPU
状态查询”：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\calib08_gpu_status_runner_v1.py'
```

- 提权请求已发出；宿主允许该命令启动，runner 进程只启动一次。
- 是否向用户显示了独立的宿主确认界面：无法确定。
- 外层观测退出码：`1`。
- runner 唯一输出：`REFUSED: Refused: GPU-status approved bytes differ`。
- 没有第二次启动、重试、清理、自动重连或其他服务器动作。

## 拒绝位置与影响边界

固定 runner 的 `REQUEST` 仍指向
`CALIB08_GPU_STATUS_EXECUTION_REQUEST_V1.md`，该文件 SHA 为
`74dd11be4dc16b8a738e5cb634316d25e88f5eb9fdbcfd4ff23260e52958fc2d`；policy 正确绑定的
是获批 v2 SHA `fc4d360c…4ed7`。runner 在校验
`approved_request_document_sha256 == sha256(REQUEST)` 时拒绝。

该校验发生在 `RECORD.mkdir()` 和 `subprocess.Popen(ssh...)` 之前。因此：

- `GPU_STATUS_ATTEMPT1` 没有创建；
- SSH 没有启动，服务器没有连接；
- 四项服务器预检、`nvidia-smi` 和 GPU 汇总均未执行；
- 没有读取服务器或其他用户的进程细节，没有服务器写入；
- 没有 GPU 状态结果，不能登记工程 PASS，也不能推断 GPU 是否空闲。

## 上锁与占用

- open 前 policy SHA：`72163d2f23743f6790c757c9e9dfb0fa74858d41407d7b2645d6d854331b03aa`。
- open 后 policy SHA：`e69f51b622763e5459faf9f8768ccba62e61af1669977588ff9fc0a4b28e8b5c`；
  open audit SHA：`56a1d064f981a9ea3c000bb1e44fc182e7f0eed114d920573c0830427a694e3d`。
- runner 返回后、解读结果前，以 `execution-started=no` 立即 close；close audit SHA：
  `50188c992ad90c3efcb450a50ab75b3db80ebe1e1815a635baf5d481441cc0e8`。
- close 后 policy SHA：`37e9e7c99edff9321555ea5ee2282829d68b52ccb7da7e1eb20fde7a1f4ae5d6`；
  三个动作开关均为 false，`execution_forbidden=true`，`attempts_started=0`，结果仍为
  `NOT_STARTED`，并在 `not_run_history` 留下 attempt 1 的未启动记录。
- 用户明确确认 calib08 占用仍然有效且尚未释放；本次本机拒绝不构成释放通知，继续保持
  占用，直到用户另行决定。

若将来还要查询，必须先另存并复审一个正确绑定请求 v2 的版本化 runner，再取得新的明确
批准；本次授权已消费为唯一一次 runner 启动，不得据此重试。
