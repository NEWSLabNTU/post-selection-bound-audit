# K/A4 重审请求 SHA 更正记录（2026-11-01）

历史请求 `CLAUDE_CROSS_MODEL_REREVIEW_REQUEST_V2_20261101.md` 原样保留，不回写。

- 文件：`aris-handoff/tools/test_formal_k_a_filter_integration_v2.py`
- 历史请求表格中的错误值：`f1bf6074a45e2098053d298b622f691e46078628ebebd40fa0e98089133253`（少两个字符，不是 64 位 SHA-256）
- 实际文件 SHA-256：`f1bf6074a45e2098053d298b622f691e46078628ebebebd40fa0e98089133253`
- Claude 重审响应明确说明按实际文件 `f1bf6074…3253` 审查；因此 trace 156 和复审记录绑定实际值，不伪造修改后的历史请求。

本更正只修复归档元数据，不改变代码、测试证据或审查结论。
