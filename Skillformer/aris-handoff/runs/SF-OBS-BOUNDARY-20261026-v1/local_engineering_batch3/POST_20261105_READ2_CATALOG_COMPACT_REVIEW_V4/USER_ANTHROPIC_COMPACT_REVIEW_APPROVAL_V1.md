# Anthropic compact review approval

- User approval verbatim: `批准，请进入下一步`
- Context: the previous single call was rejected before inference because the prompt exceeded Anthropic's one-million-token limit.
- Approved action: prepare a materially smaller package and make one new fresh, read-only `claude-opus-5-5` review call after disclosing its estimated cost.
- Maximum output: 16,000 tokens.
- Retry policy: no retry.
- Boundaries: no experiment-server connection, no real-data read, no GPU use, and no modification of `execution_policy.json`.
