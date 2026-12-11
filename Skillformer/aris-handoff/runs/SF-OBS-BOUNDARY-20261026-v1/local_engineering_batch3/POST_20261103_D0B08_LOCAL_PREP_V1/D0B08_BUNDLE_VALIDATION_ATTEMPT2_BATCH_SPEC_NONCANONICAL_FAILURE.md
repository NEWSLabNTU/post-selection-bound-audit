# d0b08 bundle validator attempt 2 — batch spec noncanonical refusal

- Validation spec SHA-256：`fcf76b2b7a00015f3eb7be52b66e3b21cabb0eb94148b0b6dd14e98496e5248e`
- Batch spec：`D0B08_CANONICAL_BATCH_SPEC_V1.json`
- Attempt-2 batch spec SHA-256：`3766fcc38ce6b319d12c115cfdf67eebf9e0c6deb2029d6a8452317c942ac7da`
- Validator：`validate_scaleout_bundle_v2.py`
- Exit code：`2`
- 完整 stderr：`REFUSED: Refused: batch specification is not canonical JSON`
- 没有生成 validation result，没有连接服务器或读取真实数据。
- 语义内容未改；后续只把同一 batch spec canonical serialize，并相应刷新 validation spec 中的 SHA 后再运行。
