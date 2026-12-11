# 请 Claude 对 repair-v3 与通用 GPU 工具做一次跨模型重审

请只读审查；不要修改文件，不要连接服务器，不要读取真实/mini 数据、DB、地图或已有
数值数组，不要查询 GPU，不要修改真实 `execution_policy.json`，也不要发送外部 API 包。
可以运行本地合成测试，但须准确记录运行内容、解释器和平台跳过项。

这是用户在复审 159 BLOCK 后明确批准的**再修一轮及一次重审**。请给出唯一总判定
`PASS` 或 `BLOCK`。若仍有任何 blocking，执行者会停止并询问用户，不会自动继续修复。

## 1. 固定入口

先核对：

- `POST_20261101_FULL_SCALE_TOOLS_RCHAR_V4_REPAIR_V3/REVIEW_INPUT_MANIFEST_V3.json`
- SHA-256：`cfcb567ce561c46cd6e356f1fdc938b933e28db62c470b6a97370d1ab55fae37`

任一清单 SHA 不符即 `BLOCK`，不要改文件。前次 canonical BLOCK 回复：

- trace 159 response SHA：
  `6e5b9667252b28bace23019ef2f88fe74adbe67f81be492f99e808a760fae054`。

本轮范围只包括：159 的 B1/B2、由 calib08 绑定缺陷派生的通用 GPU v2，以及用户要求的
两条真实 gate/runner 到 SSH 启动边界测试。既定 rchar 系数、物理读公式和门槛不重新开放。

## 2. B1：driver v12 的真实 policy 身份

请核对：

1. driver v12 是否在校验并加载 v11 字节后，把继承模块的 `__file__` 绑定为 v12 自身；
2. runner v2 是否固定当前 driver v12 的准确 SHA；
3. `test_scaleout_rchar_v4_repair_v3.py` 是否用真实 driver v12 的 `run_batch` 和真实
   `validate_policy`，以 v12 SHA 走过 policy 身份门，而非只调用替身 driver；
4. worker 注入边界是否如实披露，测试是否在创建真实 SSH 前结束；
5. 上传请求 v2 第 3 节的 runner/driver SHA 与当前文件是否一致，报告是否不再把旧替身
   测试写成真实 `run_batch` 证明。

## 3. B2：验收器固定公式字节

请核对 `validate_full_batch_acceptance_v3.py`：

1. 是否先读取并核对固定公式 SHA，再只从同一份已核对字节加载；
2. 是否不存在先验 SHA 后又按模块名/路径重新 import 的旁路；
3. 正例是否实际使用固定公式，改动公式字节的负例是否在验收逻辑前拒绝；
4. 该修复是否没有改验收项、rchar 公式、物理读或 I/O 门槛。

## 4. 通用只读 GPU v2

请把新 runner、gate、脚本和请求作为本轮完整范围审查，并确认：

1. 不绑定 calib08，旧 calib08 GPU v2 批准或 policy 条目不能复用；
2. 只能选择一个非空、由用户担保、已经获批且尚未释放的占用窗口；GPU 动作仍需用户
   另行逐字批准；released/未担保/窗口事实缺失均在 SSH 前拒绝；
3. request、runner、script、review SHA 与 policy/approval 的绑定完全一致，不再有复审
   158 漏掉的 runner→request 版本错配；
4. 查询只含 GPU 汇总字段，不查询进程明细，不写服务器，不读数据路径；
5. 当前真实 policy 未初始化该条目，动作仍是 `NOT_APPROVED / DO_NOT_EXECUTE`；
6. 请求明确说明单次汇总不能证明“没有其他计算进程”，也不授权 GPU 作业或训练。

## 5. 真实 gate/runner 到 SSH 边界测试

重点检查 `test_policy_to_ssh_launch_boundary_v1.py`：

1. rcharv4tools control-upload 是否从真实 policy 副本开始，用真实 gate v8 的 init/open、
   真实 runner v2、真实 control script/manifest/plan；
2. 通用 GPU 是否用真实 gate v2 init/open 与真实 runner v2；
3. 两条链是否只把 `subprocess.Popen` 的 SSH 启动替换成哨兵，未用替身 runner/driver；
4. 是否确实走到固定 SSH argv 和脚本 stdin 形成处，并用真实 gate close；
5. 测试是否没有连接服务器、没有碰真实 policy。请检查测试本身是否可能意外漏过 Popen
   替换而联网，或因过度 monkeypatch 没有覆盖真正门禁。

## 6. 回归、保护项和证据

请逐项重算 manifest 中的保护文件 SHA，确认：

- `control_upload.sh`、upload manifest、upload-only plan 未改；
- 七个服务器文件未改；driver v12、runner v2 仍是本机文件，不在七文件上传闭包；
- Windows final summary 是 29 项、4 skip，WSL 是 29 项、7 skip，且平台跳过边界诚实；
- Windows 真正覆盖 driver/gate/runner，WSL 真正覆盖完整包装链和真实
  worker/supervisor/receipt 合成链；
- 早期失败证据保留，未冒充最终 PASS；
- 真实 policy SHA 仍为
  `37e9e7c99edff9321555ea5ee2282829d68b52ccb7da7e1eb20fde7a1f4ae5d6`，本轮没有初始化
  通用 GPU 条目或开放开关。

## 7. 输出要求

请按以下结构回答：

1. `总判定：PASS` 或 `总判定：BLOCK`；
2. blocking（没有则写 0）；
3. non-blocking；
4. 分别给 B1、B2、通用 GPU、gate/runner 边界、保护项与测试证据结论；
5. 记录实际模型、提供方、会话是否 fresh、是否运行检查函数/测试、读取了哪些已存工程
   记录；若会话不是 fresh 或 reviewer 参与过此前设计/复审，须如实写明；
6. 明确说明结论不授权上传、服务器动作、GPU 查询、真实批次或实验。

不要修改任何文件。若判 BLOCK，请给最小、可验证的阻塞理由；执行者将按用户止损要求
停止并询问，不自行开启下一轮。
