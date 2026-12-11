# 转换与缓存 pilot 名单登记

## 机械规则

- `train_pool_v2`：每个登记城市/状态层按 `(SHA256("cache-pilot-v1|" + recording_id), recording_id UTF-8)` 升序取 2 个。
- `development_v2_full`：每层按 `(SHA256("cache-pilot-dev-v1|" + recording_id), recording_id UTF-8)` 升序取 1 个。
- “未认证”按 split 登记中的独立层处理；它不是从 DB 猜出的城市。
- 名单在打开 DB 前生成。本轮没有打开 DB。

## 数量

- 训练：5 层 × 2 = 10 个 recording。
- development full：5 层 × 1 = 5 个 recording。
- 总计：15 个 recording。

正式名单及每行选择哈希见 `cache_conversion_pilot_manifest.csv`；输入哈希和输出 CSV 哈希见 `cache_conversion_pilot_manifest.json`。

## 使用限制

该名单只固定“选哪 15 个 recording”，不授权打开 DB。它也不预先保证 test 归档的监督或地图兼容性。获批 pilot 后，对缺字段、系统性 schema 不兼容或地图缺失必须停下报告；不得临时换同层另一个 recording。
