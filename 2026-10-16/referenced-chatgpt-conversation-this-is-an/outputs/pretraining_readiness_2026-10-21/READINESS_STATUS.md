# 训练前准备状态（2026-10-21）

性质：本目录是构建与验证副本。正式归档位置为
`D:\Codex\NewsLab RTX5090\数据集\pretraining_readiness_2026-10-21`；迁入后以正式目录中的 `MANIFEST.json` 与 `SHA256SUMS.txt` 为准。

## 结论先行

当前可以继续完成 ZIP 白名单解压，但**尚不能放行 DB 语义读取/转换 pilot，更不能训练**。不是因为服务器任务，而是有两个研究门尚未闭合：

1. 冻结协议同时写了“训练采用 2 秒规则网格”和“从 `{2,4,6,8,10,12,16,20}` 秒中按预算选择共同步长”。二者如果不说明“2 秒只是母网格”还是“最终步长”，会让锚点身份、500/日上限和缓存预算得到不同结果。必须先发 v1.2 勘误，不应让执行方自行解释。
2. 元数据不支持把 243 个 confirmation vehicle-day 直接当作 243 个近似独立单位。车辆编号与日期高度复用；正式 studentized bootstrap 代码即使通过合成门，也只能在日级独立近似成立时使用。真实依赖门仍保持关闭。

## 已完成且不接触 DB/GPU 的工作

- 用 split_registration_v2 的 CSV 元数据做车辆编号/日期复用审计；未打开 DB。
- 按冻结哈希规则生成 15 个 recording 的转换/cache pilot 名单：训练每层 2 个，development full 每层 1 个。
- 实现 B 线日级聚合、城市分层 studentized bootstrap 候选代码；9 项单元检查通过。
- 实现 7a 的 `N/L/A=K×max(N-K,0)` 计数和分层吞吐样本选择；3 项单元检查通过。
- 正式规模的独立有限方差零效应合成门已完成：2,000 个外层、每次 10,000 次重抽，四结局 family false-positive rate 为 0.0305，低于预注册复核线 0.0646201915。该结果只验证实现未在这一合成条件下暴露明显错误，不证明真实 confirmation 日独立。
- 起草训练配置冻结表；未把 mini 冒烟参数自动升级为正式超参数。

## 仍然关闭的门

| 门 | 当前状态 | 放行所需证据 |
|---|---|---|
| ZIP 白名单解压 | 服务器后台执行中 | 完整性、成员数、字节、空间和报告通过 |
| DB 语义读取/转换 pilot | 关闭 | 步长勘误；实际仓库配置/commit/patch/时间定义冻结；单独授权 |
| STAT-INFERENCE 实现 | 独立情形实现门通过、真实依赖门关闭 | 真实依赖处理方案获批并冻结 |
| 7a 正式计数 | 工具已备、数据未产生 | pilot 后的窗口清单；候选历史信息审计 |
| Wayformer/AutoBot 训练 | 关闭 | 共同步长、缓存预算、7a、配置、统计门全部完成 |
| MTR | 关闭 | matched 开发上 `>=15/40` 日且 `>=100` 合法 swap 窗；另行 CUDA/训练链冻结 |
| confirmation | 严格关闭 | 7b 全部冻结并得到一次性授权 |

## 建议的最短垂直路径

1. 等当前解压任务完成并验收，不追加服务器工作。
2. 冻结一个只解决“2 秒母网格与最终共同步长关系”的勘误；不趁机改其他科学规则。
3. 在服务器只读核对 UniTraj/ScenarioNet 实际 commit、配置和时间字段，形成配置锁；不打开 DB。
4. 单独批准 15-recording pilot：先核 schema/时间覆盖，再测 ScenarioNet/H5 字节和吞吐；不训练、不看收益。
5. 机械选择共同训练步长，完成 7a 计数和候选信息边界审计。
6. 在任何训练前解决日级依赖推断口径；若不能给出可信口径，B 线保留点估计与描述性敏感性，不宣称正式总体区间。

## 绑定来源

- `EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_2.md`：`9e69eb484969e2f9bf224880da41befdcbb4d35f8c71eeacc8a0110b504c9583`
- `STAT_INFERENCE_REGISTRATION_V1.md`：`a7cbd8224031560805994ebc0d566ac164a5eb42b26d05e2a95c79493cfac2ca`
- `split_registration_v2.json`：`3ae01ecfb11cc4bff439a86367d124633ac92f5b93203f2fc6ca9c51b9ee503b`
- `S2B_MINI_PIPELINE_2026-10-17.md`：`06bb09dfb3c952f27b6033faf9108a40b0e6645183b321c40f93db92468d7772`
