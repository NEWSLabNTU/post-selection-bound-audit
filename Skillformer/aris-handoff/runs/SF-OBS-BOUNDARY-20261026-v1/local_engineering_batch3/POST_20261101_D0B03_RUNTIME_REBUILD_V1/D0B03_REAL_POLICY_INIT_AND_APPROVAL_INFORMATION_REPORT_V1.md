# d0b03 真实 policy 初始化与批准信息报告 v1

状态：`REAL_ENTRY_INITIALIZED_ALL_LOCKED / CLAUDE_REVIEW_PASS / SERVER_UNAPPROVED / DO_NOT_EXECUTE`。

## 1. Claude 核对归档

Claude Opus 5.5（Anthropic，cross-family）判定 `PASS`、0 blocking；会话不是 fresh。canonical 回复 SHA-256 为 `27b6a3569d99cfcc3c627b39decd9ef4ce6befe4b05d5fc0e0e5d7525a167845`，已原样归档为 trace 170。该 PASS 只允许用户决定初始化全锁条目，不授权服务器或数据动作。

## 2. 真实 policy 初始化

用户明确决定初始化后，固定 gate v9 只执行一次本地 `init`：

- entry：`scaleout_batch_d0b03`；
- policy：`ac7987bc6079f60154c6e4120a3ef7f005637671772ad55b101ecab015cd683d` → `7f3bafa81c3fc502655524da84b64c3769631738182e9a0e560cf430399e8ef7`；
- init JSON SHA-256：`d5c4f91ea04e72b7dfcebee2fa3cd78b735b9b571ab75bd39373cb7832e90226`；
- init audit SHA-256：`6123ea7cdba0ee710b96adea672497b3f63b8aac58dffdd05ac08878362de833`；
- gate v9 SHA-256：`79ec1f7b9cba5387e760796b029852617069b9e138bf0ebc4940c29e7dbc71ae`；
- audit：其他 `66` 个条目相等，`server_connection_performed=false`，true authorization switches 为 `[]`。

新条目 `execution_forbidden=true`、`active_action=null`，18 个操作开关全部 false；`control-upload` 和 `batch-extract` 都是 attempts `0`、`NOT_STARTED`、无 active approval，并分别绑定最终请求 SHA。没有打开 gate。

## 3. 初始化后真实条目副本测试

最终有效测试为 v3：test SHA-256 `39a670188b807e5fcd6cdc2853214f543c4bc55ed2239630e5aecd27c739b1b6`，result SHA-256 `cfda2f5e33602f41877263f9917ececac58445d4b3956fa407577b7d0d43d4f9`，Windows Python 3.9 `-I -B` exit `0`、PASS。

- policy 副本最初逐项核对真实初始化条目；
- control-upload 与 worker 各使用独立的等长测试根，真实、control 测试、worker 测试 batch 目录均为 `123` 字符；
- 真实 gate v9、runner v3、driver v13、`run_batch` 分别到达 control-upload SSH 和首个 worker SSH 的 `Popen` 前；只替换最终 `Popen`，均为 `ssh.exe`、`shell=False`，没有建立 SSH；
- 真实 plan/时钟通过 `validate_plan`，cutoff 为 `00:17+08:00`；8/8 CUDA 空值链通过；
- worker 分支只在 policy/ledger 副本中把 plan 的 ledger pin 改到副本，避免修改权威账本；动作 registry 顺序保持；
- 测试前后真实 policy、plan 和权威 D0 ledger SHA 不变。

历史失败保留：v1 误把请求 SHA 当成条目顶层字段；v2 又命中旧 21:32 测试包装断言，而真实 driver 已返回正确 `00:17`。两次均在 SSH 创建前停止，只修测试夹具，不改生产代码、policy 或 bundle。

## 4. 固定对象与未来命令

- 请求 SHA-256：`72b0dba3ef10b13064b4b2834ef2f1126f3c2121c8337def91885f77090c091a`；
- plan SHA-256：`206385b43a96aa1771781e6161af0e2e65233e4f10835f6537223ea82e4bc97c`；
- control script SHA-256：`6252bf1a45dfd5eaa7cf7be31d2fee255c416f0e1b4272093add39709763804a`；
- manifest SHA-256：`fbf5f8f31fb48ca5b84b48941c3dd29e1870610d9562f5a4d5d0b6734fe174ca`；
- runner v3 SHA-256：`b8d0f995d1d8bddf6b35889271a5e5cc1d53471887aa8bdfacbbcf581aa8f68c`；
- driver v13 SHA-256：`630d26c4579c48c8ddb9b6179bd125eabb2ec7d4b9bda11de2a6185e1137fad9`；
- 当前 policy SHA-256：`7f3bafa81c3fc502655524da84b64c3769631738182e9a0e560cf430399e8ef7`；
- occupancy window：`first8-v3-t7-coexist-hold`，按用户决定仍未释放。

未来如获用户明确批准，固定顺序仍为 control-upload 工程验收并 record-result PASS 后才允许 batch-extract：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v3.py' 'd0b03' 'control-upload'
```

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v3.py' 'd0b03' 'batch-extract'
```

两条命令目前都未获执行批准。请求、plan、脚本和 manifest 本轮未修改或另存新版。本轮未连接服务器，也未读取真实数据、mini、数组、GPU 或 T7 文件。
