# Fable 5.2 单次审阅调用记录与发送计划

级别 1 — 用户已授权一次咨询；错误材料会浪费一次 API 费用，可在发送前校验，发送后不自动重试。
Action: run
写于 2026-12-01 17:08。使用本会话已同步的 research-core，CL635 纪律 v4 与提交检查 v5。输入为通过检查的审阅包 [C01]；写入本目录的 rehearsal 和 live 新根；下游为独立审阅与逐条处置；花费为一次 Claude API 请求。[N01]

目标模型 claude-fable-5-2；输出上限 64000 tokens；输入为审阅包开头至末尾 claims 块前的完整 UTF-8 字节，不截断，精确请求另存。没有系统提示、模型回退或自动重试。thinking/effort 参数沿既存脚本省略，不据此声称服务当前默认值。接口目标已核为 api.anthropic.com；凭据通过已有注册表项读取，禁止打印或写入报告。[C02][N01]

执行脚本在 C02 绑定。先用假客户端验证四种终态：ok 返回 0、refusal/max_tokens 返回 4、异常返回 3；每例调用次数为 1，原始请求与输出保留；检查请求包含五份来源且与输入提取完全相等。此处是假客户端验证，不调用远端 API。只有这些核对通过后，以 --send 调用一次；若真实请求失败或被截断，保留记录并报告，不再次发送。[C02][N01]

已发布的三项建议就是被审对象，按用户要求发送；独立的审阅结果预测另存本会话 records，不进入请求。审阅包全文附当前建议、修订和裁定，附冻结条款与正对照登记；不包含受保护标签或候选结果。[C01][N01]

```access
READ | pc | T5\cl857_cl417_handoff_session_2\gate_cl844\fable_three_recommendations\PACKET_FABLE_THREE_RECOMMENDATIONS.md
RUN | pc | T5\cl857_cl417_handoff_session_2\gate_cl844\fable_three_recommendations\send_once.py
WRITE | pc | T5\cl857_cl417_handoff_session_2\gate_cl844\fable_three_recommendations
FORBID | 118 | /
FORBID | 142 | /
FORBID | 241 | /
FORBID | 243 | /
```

```claims
C01 | sha | T5\cl857_cl417_handoff_session_2\gate_cl844\fable_three_recommendations\PACKET_FABLE_THREE_RECOMMENDATIONS.md | 7ec90e0904149344a99f00fc322ec1ec8a5b5c747a82eec4653c825e6e2b05cb
C02 | exec | T5\cl857_cl417_handoff_session_2\gate_cl844\fable_three_recommendations\send_once.py | 31c02e3272b180b1a5d64ee921bb9dbd91fc43d2456876013e6303e0129441e6
N01 | nocode | Owner-authorised consultation scope and execution plan; no scientific result or remote execution is asserted in advance.
```
