# Claude 跨模型复审请求：硬门槛等待版全量工具链

请做一次 cross-model/cross-family 只读复审。请记录模型、审查者身份、会话是否 fresh，以及是否运行了本地测试。不得连接服务器、读取真实 DB/地图/mini/数组、修改真实 policy 或生成真实 runtime bundle。

## 用户要求

四项硬门槛和现有启动条件全部不变；把 worker 与 control-upload 的“硬门槛首次不满足就失败”改为有界等待/重采样，最多 1,800 s；持续不满足时在服务器数据读取或首次写入前失败。driver 必须接受并保留等待期失败样本，只要求真正放行样本合格。runner 超时要覆盖等待。新工具不得覆盖 `scaleout_rchar_v4_v1`。真实 gate/runner/run_batch 与 policy 副本须走到 SSH 启动前，测试超限后恢复和持续超限两条路径。真实 bundle 等上传后再生成。

## 必审文件

1. `formal_scaleout_remote_worker_v13.py`；
2. `formal_scaleout_driver_v13.py`；
3. `formal_control_upload_gate_v2.py`；
4. `formal_scaleout_batch_builder_v4.py`；
5. `prepare_scaleout_batch_v3.py`；
6. `scaleout_batch_runner_v3.py`；
7. `test_scaleout_gate_wait_v1.py`；
8. `test_control_upload_gate_v2.py`；
9. 本目录的两个测试、生成器、测试证据 summary、源码 diff、SHA 清单、实现报告、开发测试历史和上传请求；
10. `SCALEOUT_BATCHES_20261031/rcharv4tools03/{plan.json,control_upload.sh,control_upload_manifest.json}` 与 `batch_sources_v3.json`。

## 重点问题

- v13 worker 是否确实不再在第一个 hard-fail 样本处退出，同时 1,800 s/start-cutoff 仍能严格停止；
- hard/conservative 阈值、连续 2 样本、冷却、父任务 timeout、rchar/物理读/I/O 等是否没有被放宽；
- driver 是否会拒绝伪造 flags，并只允许最后连续放行样本通过；
- 持续超限时服务器 worker 是否在 attempt/提取/数据内容读取前停止，control-upload 是否在第一次服务器写入前停止；
- control-upload 1,920/1,980 s 上界是否闭合，脚本在 `set -e`、`SECONDS` 和失败路径下是否可靠；
- runner/builder/preparer 的固定 SHA、`-I -B` 启动、同目录闭包和新目录绑定是否闭合；
- policy 副本测试是否真的用了 gate v9、runner v3 和 driver v13 `run_batch`，且只替换 SSH `Popen`；
- 测试是否足以证明 load 先超限后恢复、一直超限不提取，以及其他三项阈值未变；
- 是否存在 P1/P2/P3 级问题，尤其是任何会读数据、写服务器或绕开授权的路径。

请给明确结论 `PASS` 或 `BLOCK`，列出 blocking/non-blocking。PASS 只代表本地代码和合成测试可进入后续“初始化全锁 policy + 单独申请上传”，不授权服务器动作或真实批次。

