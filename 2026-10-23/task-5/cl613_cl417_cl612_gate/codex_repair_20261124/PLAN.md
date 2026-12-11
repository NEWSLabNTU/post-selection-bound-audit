# CL417 本地修补验收计划

Tier 2 - 错误的清理可能结束无关作业，或让 smoke 继续占用 GPU。保留原包，候选在丢弃目录和私有命名空间验证。
Action: none

前提已核对：CL612 裁定及 S1–S6、CL613 八项答复、WALK W1–W10、EVIDENCE、前轮复审及回执、watcher 的启动与异常路径、四份 start 的卡门与部署顺序、job 和 launcher 的环境继承、安装器生成器及 SHA 消费者。A 是卡门错误输入和真实交接两件事，B 属设备及首次前向现场，C 涉及成功、峰值、超时、回执故障和进程归属。原生产 SHA 不代表候选授权。

| 性质 | 正例及负例 | 验证脚本和原始依据 |
|---|---|---|
| 达到 64 行和 16384 MiB 时按 entry、job 停止，之后可进入模拟正式启动 | pass；单改峰值到 16385 时 held；单改到 63 行推进四小时后 held | test_boundary.py，原 watcher 的 do_arm、stop_smoke 和 CL612 启动标准 |
| 分离后保存回执失败仍清理本次启动 | 正常写入对照；receipt 单改回执写入；disk 单改日志持续不可写。均验证本次两个进程退出、停止顺序与正式动作 | test_boundary.py；前轮 C_r2_receipt.txt 记录原版残留 |
| 同属主同部署目录的其他进程保留 | 所有案例包含未带本次标识的同名进程；conflict 在脚本返回 STOP 时只保留原进程 | test_boundary.py；原脚本目录已存在时的停止条件 |
| 顺序和既有门槛 | 原 13 个正反案例和原始 checker 全部按既定结果 | 上轮 replay_existing.sh，冻结 cases_watch5_cl612_r2.json |
| GPU 输入不合法在写目录前明确拒绝 | 本机 GPU1 缺失，原始结果为算术报错；候选应进入原先的总线拒绝并以 3 退出。合法输入另做 shell 分支检查。安装器及四份启动脚本按实际嵌入字节比对 | 上轮 check_wrong_card.sh、原 A_RESULT.txt、各入口部署前卡门与原安装器清单 |

测试前在 INPUTS.sha256 记录计划、实际运行脚本、候选及比较用例的 SHA。设备匹配的正式交接和 GPU 首次前向保持未验证。运行路径不访问 241、正式训练或真值。
