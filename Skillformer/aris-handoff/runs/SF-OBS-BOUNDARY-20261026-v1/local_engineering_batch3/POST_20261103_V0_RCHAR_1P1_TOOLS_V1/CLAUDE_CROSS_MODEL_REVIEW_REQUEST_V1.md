# Claude 跨模型复审请求：V0 rchar ×1.1 工具链

请以 Claude cross-family 审查本包，记录模型、组织、会话是否 fresh。判定 `PASS` 或 `BLOCK`，列 blocking 与 non-blocking。

重点检查：

1. 仅 V0 使用 `ceil(v4完整结果*11/10)`，D0/A 和其他资源门槛是否保持；
2. driver→builder/preparer→worker→supervisor→receipt 的公式、role 和 SHA 绑定是否闭合；
3. verifier v3、static v2 是否能拒绝旧 V0 上限及被改坏的 worker request；
4. runner v5 是否固定 driver v14，真实 policy 副本测试是否仅替换最终 SSH Popen；
5. `batch_sources_v4.json` 是否只改变新远端工具身份；
6. 真实失败回执 `27,468,113,416 B` 与新上限 `30,182,113,280 B` 的使用是否诚实；
7. 是否存在上传前必须修复的依赖、`python -I -B` 或 receipt schema 问题。

边界：不连接服务器、不 init、不修改真实 policy。若 BLOCK，请一次列全 blocking；按二级规则可直接修一轮，修后仍 BLOCK 才停下问用户。

