# d0b08 bundle validator attempt 1 — noncanonical input refusal

- Input：`D0B08_BUNDLE_VALIDATION_SPEC_V2.json`
- Attempt-1 input SHA-256：`dc4d2a450e60405ee806ceda54b2e185d66d6c15806d779d3cb15f19e1930f96`
- Validator：`validate_scaleout_bundle_v2.py`
- Exit code：`2`
- 完整 stderr：`REFUSED: Refused: bundle validation spec is not canonical JSON`
- 没有生成 validation result，没有连接服务器或读取真实数据。
- 语义内容未改；后续只把同一 JSON 按 validator 要求改为 canonical serialization 后再运行一次。
