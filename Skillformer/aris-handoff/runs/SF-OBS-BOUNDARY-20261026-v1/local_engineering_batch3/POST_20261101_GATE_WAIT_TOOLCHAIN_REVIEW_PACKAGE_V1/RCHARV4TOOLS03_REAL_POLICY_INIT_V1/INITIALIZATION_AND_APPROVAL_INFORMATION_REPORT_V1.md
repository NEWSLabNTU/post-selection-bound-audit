# rcharv4tools03 全锁初始化与批准信息

时间：2026-11-01 21:22（北京时间）。本轮仅做本地初始化和 policy 副本测试；没有连接服务器，也没有生成真实 runtime bundle。

## 初始化结果

- Claude cross-family 复审：PASS，0 blocking；回复 SHA-256 `5348a6fa571a4e8f77b71aabe1be999f77594193083ea748f92f1f16b8232fe9`。审查者为 Claude Opus 5.5，Anthropic/Claude 家族，会话不是 fresh。
- 目标条目：`scaleout_batch_rcharv4tools03`。
- policy：`ef54af565cb3321940778bdeb8beeb4208722fe5791e6813b28f3f121830a1a2` → `c7b9025088a1681cbbe1bfbb43e139bd6c9d214c33b0aa8e6e734e854b77a692`。
- init audit SHA-256：`9e7522654b89ae7c9c5a58ef08d22884919bc4e0cf7bae6aee897161e3560f61`。
- 审计确认其他 63 个 policy 条目相等；新条目全部 18 个授权开关为 false，`execution_forbidden=true`，`active_action=null`，两个动作 attempts 均为 0。

固定请求、plan、`control_upload.sh` 和 manifest 均未修改，也未另存新版。

## 真实条目副本到 SSH 边界

使用初始化后真实 policy 的字节副本、真实 gate v9 和真实 runner v3，打开合成的本地 control-upload approval，只在最终 SSH `subprocess.Popen` 处替换调用。测试到达固定 `ssh.exe` 启动边界，验证 `shell=False`、远端 timeout 1,920 秒、本机 timeout 1,980 秒；随后副本重新全锁。没有创建 SSH 进程，真实 policy 测试前后保持 `c7b90250…a692`。

测试最终 PASS。此前两次夹具运行在到达 Popen 前因深层 Windows 临时路径超过旧路径限制而失败；失败的 summary 证明没有到达命令文件或 Popen。测试改用项目内短临时根后通过，临时根已移除。这是夹具路径问题，不是被测 gate/runner 缺陷。

## 下一次批准必须绑定

- 当前 policy SHA-256：`c7b9025088a1681cbbe1bfbb43e139bd6c9d214c33b0aa8e6e734e854b77a692`；
- 请求 SHA-256：`a9002129beaf78b91d6976342307a7b195d74d38c504f10fb5067c78163cebf2`；
- runner v3 SHA-256：`b8d0f995d1d8bddf6b35889271a5e5cc1d53471887aa8bdfacbbcf581aa8f68c`；
- gate v9 SHA-256：`79ec1f7b9cba5387e760796b029852617069b9e138bf0ebc4940c29e7dbc71ae`；
- plan SHA-256：`1055ea709292da136a8aa3db36ac7b8d1928866b276f4ce3bc65c91a46fab1fd`；
- control script SHA-256：`875854d3e54d4ed1d6c0f46f143747e4d418269d57d86e80698e60e2445ad101`；
- manifest SHA-256：`919cbba1cbf1d979e0c806dd2284b470651a37aeaa4e214441ac260597ba3923`；
- Claude 回复 SHA-256：`5348a6fa571a4e8f77b71aabe1be999f77594193083ea748f92f1f16b8232fe9`。

固定命令：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v3.py' 'rcharv4tools03' 'control-upload'
```

未来批准还必须逐字记录当时的占用窗口、VPN 与本机唤醒状态、另一主线事实，并提供至少 40 分钟担保窗口。只对上面这一条 runner 命令申请 `sandbox_permissions=require_escalated`，另写执行方式记录；失败、断线或状态不明不重试、不清理、不自动重连，是否释放由用户决定。

时间约束：若今晚执行，必须在 21:50 前启动；错过后不得在 22:25–22:35 之间运行，应等 22:35 后由用户重新明确批准。当前没有上传授权，gate 保持全锁。
