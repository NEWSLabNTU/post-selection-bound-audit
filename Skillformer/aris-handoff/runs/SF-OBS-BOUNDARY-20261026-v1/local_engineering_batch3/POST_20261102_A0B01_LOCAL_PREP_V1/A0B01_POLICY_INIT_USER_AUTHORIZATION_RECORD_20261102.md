# A0B01 本地 policy 初始化用户授权记录

日期：2026-11-02（Asia/Shanghai）  
范围：只允许 gate v9 对真实 `execution_policy.json` 新增一次完全上锁的 `scaleout_batch_a0b01` 条目。

## 用户原话

> 我批准这一次本地 policy 写入：用 gate v9 初始化完全上锁的 scaleout_batch_a0b01，绑定 plan f81d7c62748f111f46997b8e478ed0ad0eb0d4de7acb0412837bacc996b392d3、runner v4、driver v13、请求 deebf1fda830c5dd9c002e5960edfe9f3b9c5d30a5702bdb0f3357df0cf66737、上传 manifest c31d7688e8b3949f7a1d4ccfde2c8ab25bf7fb12b0f24fbc69cd098b54822a41。写入前确认 policy SHA 仍是 3344ab2eb10b7a72ffbc3c97688ae04d42848bf84496e0ba49bfbf7c9be07adb，写入后确认全部开关关闭，非目标条目逐项相等。

## 边界

本授权不包括首个 D0 元数据条目，不包括服务器连接、control-upload、batch-extract、时钟重测、真实数据、GPU、K、A4 或训练。初始化后的测试只能在真实 policy 的副本上运行，并且只替换最终 SSH `Popen`。
