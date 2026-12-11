# AutoBot-Ego 本地代码复审

本地 `experiment-bridge` 的 reviewer route 为 Codex host default，native fresh agent，请求 GPT‑6 Astra / xhigh。会话为 `/root/autobot_code_review`。服务未披露实际模型身份。复审属同家族 provisional。

## 初审

结论为本地工程实现通过，0 个阻断项。复审覆盖 R03 锚点和坐标、目标配对、q 擦除、时间与社会注意力、空图条件、单轨迹三 head、冻结 codec 与联合损失。复审为静态阅读，CPU 测试证据由实施方提供。

复审指出两项非阻断问题。第一项是 R03 的 `ego_global_pose` 可能与参考记录共享 NumPy 内存，导致对齐的后续原位变更未被察觉。第二项是原梯度测试只检查时间查询，不能证明梯度继续传入输入编码器。已分别增加 pose 副本及原位变更测试、动态场景编码器和非空地图编码器梯度检查。修复后 CPU 9 项通过。

复审确认输入投影只采用所述 XY 字段。该边界同时登记在修订草案中。

## 同会话复查

原两项均关闭。新增合成短跑函数的静态复查为通过，0 个阻断项。每格上限为 16 条合成记录与 25 步更新。计时包含诊断和优化器状态搬运，排除设置和热身。函数使用合成 codec 与 AdamW 默认 epsilon 和 weight decay。现场准入、硬时限和失败产物仍依赖单独复审的启动器。
