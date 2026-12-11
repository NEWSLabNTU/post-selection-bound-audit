# CL417 CPU 退出见证复审
Tier 1 - 错把仍在的同一进程判成退出会使后续共享 GPU 演练失去退出凭证。
Action: none

接收设备判定器离线五案与授权来源区分 [C01][C02][C03]。GPU 同进程关联留待实际演练；草稿保持未签；已阅条款不支持把外部第三方签名人列为硬门槛。工程侧无需重做以上两项。
CPU 探针方案的现场目标成立 [C04]，当前字节暂不执行。核 absent_status、exact_identity 与 verify：当前把任一指纹字段不同返回 pid_reused，包含 argv 等可变化字段；读取任一子文件的 FileNotFoundError 也返回 gone [C05]。修订版须区分认领与退出判定：同 boot/PID/start ticks 仍可见时，argv 等变化应返回仍在或 UNKNOWN，不得结案；只有确定原 PID 不存在或稳定采样证实同 PID 的出生时钟不同，才支持原身份已消失。采样竞争、子字段缺失或拒读均须避免误判。用离线单字段反例及子文件读取失败验证，保留首版。
另将外层包装请求和独立监督方式实际生成并固定摘要。记录何时本次专用 SSH 观察连接真的断开、同一树仍存活以及第二连接独立确认退出的证据，使成功条件要求真实连接断开见证 [C04][C05]。不要断开 VPN、poll4 或其他运行连接。约束仍为独占新目录、无 GPU、一次 CPU 树、23 秒运行与 7 秒读回及 1 MiB 预算；明确实际超时处置及证据不明时不重发。发起前先交修订探针、包装器、离线输出和摘要，供统筹直接裁定一次 CPU 行为测试。本轮只在本地处理已点名原件与其精确依赖，缺项单列。GPU A/B、生产继续 HOLD。
```claims
C01 | sha | cl417_exposure_retraining/checks/ab_engineering_closeout/REPORT_CL417_SHADOW_ENGINEERING_CLOSEOUT.md | b0d8b86036fb834837e72c4e3bb20a1fce1365ca9c03261a4e4d6621d4cc66f1
C02 | sha | cl417_exposure_retraining/checks/ab_engineering_closeout/records/device_tests.jsonl | 127a2475f2d11a2dd6bd6102bd9ca6dc5c9aa50cdece1da3f0472a42d24416a9
C03 | sha | cl417_exposure_retraining/checks/ab_engineering_closeout/AUTHORIZATION_MATRIX_AND_UNSIGNED_DRAFT_R2.md | e9451dbc6aba64fde1212195f27c2cf2f09101d1b00887979c6df5d7053976e0
C04 | sha | cl417_exposure_retraining/checks/ab_engineering_closeout/CPU_EXIT_PROBE_REVIEW_PLAN_R2.md | de0f64e27adc2994be113b36787e73b8e962f697f7b68aed2e17a66c97d11e0c
C05 | sha | cl417_exposure_retraining/checks/ab_engineering_closeout/cpu_exit_probe_pending.py | 7d3824dc2c009bc8bd517d7d16516b280fe52faee91d627c9b89b673f8ad616f
```