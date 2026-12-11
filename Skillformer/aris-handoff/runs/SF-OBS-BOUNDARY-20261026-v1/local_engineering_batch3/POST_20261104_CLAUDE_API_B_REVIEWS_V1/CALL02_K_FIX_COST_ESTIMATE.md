# Call 02 费用预估（调用前）

- 模型：`claude-opus-5-5`，standard mode。
- 官方单价：input US$4 / 1M tokens；output US$20 / 1M tokens。
- 新 prompt：517,407 UTF-8 bytes。
- 估算方法：沿用同一 caller 的前次实测比例 `142,876 input tokens / 272,462 prompt bytes = 0.524389 token/byte`。
- 预计 input：约 271,322 tokens，约 US$1.0853。
- 预计 output：若接近前次 9,730 tokens，约 US$0.1946。
- **预计合计：约 US$1.28。**
- `max_tokens=16,000` 时，按上述 input 估算的输出预算上界：**约 US$1.41。**

tokenizer 的实际计数可能不同；调用后以 Anthropic API `usage` 字段重新计算实付估算。不使用 fast mode，不重试。
