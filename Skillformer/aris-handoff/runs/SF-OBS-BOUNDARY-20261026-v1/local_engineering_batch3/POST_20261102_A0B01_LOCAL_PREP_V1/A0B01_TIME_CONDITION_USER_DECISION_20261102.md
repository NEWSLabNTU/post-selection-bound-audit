# a0b01 时间条件决定记录

记录日期：2026-11-02（Asia/Shanghai）

用户决定：

> batch-extract 最晚 15:30（北京时间）启动，晚于这个时间这批就不跑，留到下一个窗口重新准备。原因是 policy_expires_at 18:00 会被 extractor 在运行中检查，见复审回复 non-blocking 1。从下一批起，policy_expires_at 不得早于 cutoff 加 3,000 秒。

适用边界：

- 本记录不修改已经复审并绑定 SHA 的 `A0B01_FULL_BATCH_EXECUTION_REQUEST_V1.md`、plan、控制脚本或 manifest；
- 本记录是后续若申请 a0b01 执行时必须额外满足的用户时间门禁；
- `2026-11-02 15:30:00+08:00` 之后不得打开 a0b01 的 `batch-extract` gate；
- 若错过该时刻，a0b01 当前 bundle 不运行，须在下一窗口重新准备；
- 从下一批开始，生成器/请求必须满足 `policy_expires_at >= cutoff + 3000 seconds`；
- 本记录本身不授权 control-upload、batch-extract、服务器连接、真实数据读取、GPU、K、A4 或训练。

