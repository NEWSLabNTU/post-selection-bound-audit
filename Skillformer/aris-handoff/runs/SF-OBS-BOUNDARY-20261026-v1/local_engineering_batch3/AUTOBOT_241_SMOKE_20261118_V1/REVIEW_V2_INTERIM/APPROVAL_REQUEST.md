# 待批准 · AutoBot-Ego 241 合成数值与吞吐短跑

动作 SHA-256 为 `896301126a15bf6e3f0affe203cf4a78d8de5acc259588f333fd1e0bacf87188`，绑定 [SMOKE_ACTION.json](SMOKE_ACTION.json)。mini 前置条件为已验收的三锚点逐字节对齐。该短跑为 GPU 工程检查，可比较本次配置的计时，不提供正式训练吞吐或预测效果结论。 [mini 回执](../PUBLIC_BACKBONE_ACTIONS_20261118_V1/MINI_ATTEMPT1/summary.json)

## 执行范围

- 从 Windows 经既有主机公钥固定的连接，向 `thsxw@10.4.42.241:22` 发起一次 SSH。按顺序允许读取固定卡状态、在内存通过 stdin 传送已审代码、合成输入备好后再查显存、在准入通过时执行单卡短跑并从同一连接返回结果。前台单一进程，任务 590 秒结束，另 5 秒强制终止宽限及至多 4 秒临时目录清理，远端执行预算 600 秒。Windows SSH 最长 620 秒。短跑不轮询、不重试。
- 固定 241 的 RTX 5090 `GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f`，使用项目既有 PyTorch 2.7.1+cu128。PyTorch native allocator 上限 3,072 MiB，两次准入均要求至少 5,120 MiB 可用，含 2,048 MiB 安全余量。准入未知或不足时记下原因并结束。其他进程可以共存，需你明确批准这次共卡规则并说明当时已知的其他主线 GPU 作业或等待器情况。进程观测保留他方计数和本进程样本显存。
- 合成输入固定为种子 20261118 生成的 8 条，自车局部坐标，含有图／空图与缺失参与者的样本。3 种观测 × 3 个 head 串行，各自初始化，同样批量 8、FP32（TF32 关闭）、AdamW 学习率 3e-4。每格热身 5 步、计时 20 步，最多 225 次更新。有 codec 的两臂用冻结的合成夹具。逐步检验预测、loss、梯度、模型参数、优化器状态是否有限，并核实梯度进入动态编码器。
- 记录每格带诊断开销的 wall-clock 更新吞吐、p50/p90、PyTorch 分配与保留峰值、卡显存与并跑进程计数。只保存本机新目录 `ATTEMPT1` 的事件、stderr 和摘要。任一步失败停止，保留已返回结果。GPU 上限控制 PyTorch 缓存分配器，驱动上下文内存另通过本进程样本披露。
- 数据范围为纯合成记录与合成 codec。代码仍从 stdin 执行。PyTorch 2.7.1 初始化 AdamW 时会生成依赖临时文件，本动作另明确申请在 `/dev/shm/sf_autobot_241_20261118_*` 创建一个模式为 0700 的本次私有内存目录，单文件最多 2 MiB。该目录是本次唯一服务器写入和清理范围。前台命令退出时清理该目录，清理失败计为动作失败。MTR 构建仍在范围之外。

## 确切命令与批准

```powershell
& 'C:/Users/12254/AppData/Local/Programs/Python/Python39/python.exe' '-I' '-S' '-B' 'D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/AUTOBOT_241_SMOKE_20261118_V1/smoke_launch.py' '896301126a15bf6e3f0affe203cf4a78d8de5acc259588f333fd1e0bacf87188'
```

批准请回复 `批准 241 AutoBot 896301126a15`，并写明同意本次按共享显存门槛执行及已知的其他主线 GPU 作业／等待器状态。若已有并跑，说明已知情况即可。收到后才为这一个动作开 30 分钟有效门禁，绑定上面的完整摘要。结束立即关闭本项。该请求明确覆盖 GPU 状态查询、内存传送、私有临时目录的创建与清理，以及一次有界短跑。

[执行器](smoke_launch.py) · [远端门禁与循环](smoke_remote.py) · [计时](smoke_measure.py)
