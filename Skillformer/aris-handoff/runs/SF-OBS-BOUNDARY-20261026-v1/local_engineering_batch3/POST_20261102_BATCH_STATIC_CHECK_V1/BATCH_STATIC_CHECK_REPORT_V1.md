# 批次静态门禁检查器 v1 报告

日期：2026-11-02（Asia/Shanghai）  
分类：用户 2026-11-02 三级规则中的二级工具  
状态：`IMPLEMENTED_AND_TESTED / PENDING_SINGLE_CLAUDE_CROSS_FAMILY_REVIEW / NOT_DEPLOYED`

## 1. 固定检查

新增 `aris-handoff/tools/validate_scaleout_batch_static_v1.py`。它只读本地 bundle 元数据，不连接服务器、不读数据、不改 policy。任一不满足均返回退出码 2 且不生成结果：

1. validation spec 及其中 plan、batch spec、batch_sources 的路径与 SHA 都必须匹配；
2. batch_sources SHA 必须严格等于 `e0a8c6af1cdb943b5a82766f1b711731524da9f09b56d554dbaf92b344e461fd`；
3. 父日志必须非空、无重复、字典序，并与 plan jobs 完全一致；
4. role D0 时必须排除历史首个 D0 `2021.05.14.00.01.18_veh-30`；
5. 使用 SHA 固定的真实 driver v13 `compute_start_cutoff` 公式计算 cutoff；
6. `policy_expires_at >= cutoff + 3000 s`；
7. 每个父日志的 `control_policy.json` SHA 必须与 plan 绑定，且其中 expiry 必须等于 batch spec。

工具 SHA-256：`07d24146230a2c30b6ae06659c0784e7032e82f629b54e3e3192d03d326a0ce8`。

## 2. 正负例与真实入口

测试 SHA-256：`be3c05bd3db7e854d48583eb9e52a893a4dcc9f7369e589713f50a763c6063a0`。测试通过 Windows Python 3.9 的真实 CLI、`-I -B`、`shell=False` 调用工具，不导入替身工具。

测试结果 SHA-256：`68eb4369621d514c236b35979ba26ca2844da4192fb31769229611200da2164f`，5/5 PASS：

- 真实 a0b02：退出 0，22 个控制 policy 均核对，expiry 比 cutoff 多 3,300 秒；结果 SHA `798eb552ba1240530ec8bb90c05c4137758fa6a2709abff7ec361dc2ed4a4885`；
- 真实 d0b05：退出 0，28 个控制 policy 均核对，历史首个 D0 缺席，expiry 比 cutoff 多 3,300 秒；结果 SHA `36d94afba8cb4c577e46ff58aff9c22becc7bde322b6f54ca057907f8f596513`；
- batch_sources SHA 错误：退出 2，无结果；
- D0 插入历史首个父日志：退出 2，无结果；
- expiry 仅为 cutoff + 2,999 秒：退出 2，无结果。

## 3. 边界

本工具尚未经过 Claude cross-family 复审，不能作为未来服务器动作或通过判定的正式门禁。此次运行没有服务器连接、真实数据、GPU 或真实 policy 写入。non-blocking 只应进入复审清单，不应触发当前自动修复；若 Claude 判 blocking，可按用户规则直接修一轮并重审，重审仍 BLOCK 才停下询问用户。
