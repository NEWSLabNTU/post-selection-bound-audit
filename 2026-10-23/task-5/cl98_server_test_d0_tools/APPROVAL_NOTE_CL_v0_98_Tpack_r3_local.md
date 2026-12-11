# APPROVAL NOTE — CL v0.98 T-pack 第三轮本地合并修订（MultiStepLR 方案 A、T2 优化器构造检查、T6 判据）

- 记录：用户 2026-11-01 09:01（UTC+08:00）消息原文，逐字保存。本附言优先于申请与提示。本次不批准 T2–T6 服务器执行。
- 基础交付：tpack_r2\DELIVERY_MANIFEST_TPACK_R2.sha256 356a45769232eeb3addc88893685dac13d1f949401cbb1f69b9728a78fea7d9a（110 项，审查方设备复核全部相符）；D0 执行报告 d0_rev3\D0_EXECUTION_REPORT_CL_v0_98.md 1a002546…（审查方核到 SSH 退出 0、末行 completed=true、新守护进程 PID 2553001）。

## 用户原文（逐字）

我的决定是：选 A；T2 只增加优化器／调度器构造检查，不再增加 CPU 单样本前反向。 修掉已经确定的阻断点，然后尽快进入 T4 的真实 GPU 前反向与 T5/T6 恢复验证，不另造一套测试训练流程。
我已读完这次上传的六份文本附件。D0 的完成情况来自你提供的核验报告转述，本轮没有独立取得其全部原始证据；据此按“迁移已完成、当前存活待下一次既定预检确认”推进，不为确认存活另开 SSH。
以下是本地合并修订批准原文：

1. 批准 MultiStepLR 兼容方案 A。只在 AutoBot 的模块局部名称上适配，删除 verbose 关键字，其余参数原样交给真实 torch.optim.lr_scheduler.MultiStepLR，返回真实调度器对象。不修改上游文件、不全局替换 torch 类、不吞掉其他参数错误，不改 milestones、gamma、last_epoch 或调度器状态保存／恢复逻辑。新增明确的适配配置取值并绑定实现 SHA，测试与正式入口共用同一条实现路径；这不构成正式训练批准。
2. 本地验证应比较“适配器接收 verbose=True”与“同一版本原生调度器不传 verbose”的结果：参数转发、学习率序列和状态保存／恢复一致。使用已有真实 torch，不为此安装或下载环境；本地结果不冒充服务器验证。
3. T2 增加一次真实 model.configure_optimizers() 构造检查，核实实际优化器、调度器类型及关联关系，记录关键参数。不调用 optimizer.step 或 scheduler.step，不改模型权重。该 CPU 测试进程结束后，其对象不复用于 T4；T4 仍由 Lightning 自己初始化。
4. 不增加 CPU 单样本前向／反向。 它会把 T3 的真实样本读取和 T4 的训练路径提前搬进 T2，却不能替代 GPU 验证。现有 T3 负责真实读取，T4 负责真实 GPU fit，保留这个分工。T2 自身仍有预占，失败也可能留下 HELD，所以加构造检查的理由是更早定位兼容性问题，不是保证零残留。
5. 同一轮把 T6 的记录时点说准确。申请现在写“第 e epoch 的 last_epoch=e−1”，不能不区分训练中日志与 epoch 末 checkpoint 就统一套用。按已绑定的初始化、scheduler.step 和保存顺序明确预期，区分“这一轮实际使用的学习率”与“保存时调度器状态”。只修正必要的判据及对应测试，不改变里程碑来迁就结果，不另开验证项目。
6. 保留其余已定测试值、10 次运行及预算约束；旧交付不动。更新配置、偏离登记、申请和受影响的 SHA，集中交付后停。本次不批准 T2–T6 服务器执行。

依据上，PyTorch 2.11 的官方签名确实没有 verbose；旧版本源码把它用于提示／打印相关处理。方案 A 能解决这项接口不兼容，但不能据此宣称跨版本训练完全等价。[当前接口](https://docs.pytorch.org/docs/2.11/generated/torch.optim.lr_scheduler.MultiStepLR.html)、[旧版源码](https://github.com/pytorch/pytorch/blob/v2.2.0/torch/optim/lr_scheduler.py)
另同意把正式训练的 medium／highest 选择留在正式训练裁定单里。本轮最高精度测试基线不自动顺延；base_dataset 静态比对按附件所限定的代码层结论收下，保留 T3 原有检查，不再扩展。
我的看法不一定对，你要敢于挑战
