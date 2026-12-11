# REPORT CL190 STOP：增量清点完成，按派发停止

- 时间：2026-11-14T19:24:56.125272+08:00（Asia/Taipei，UTC+08:00）。
- 结论：待审清单非空且凭据模式扫描有命中，触发 CL190 步骤 3；没有复制进仓库、暂存、提交或推送。
- 本报告是停止交付，不是推送成功报告；不存在本次提交哈希、推送输出或重新克隆核对结果。

## 前置核对

- 派发 SHA-256：`8a2664d7ccecfc167a02e0cd9d1567e329600f977c9c558bedaa6605f0dafa7d`，与用户指定值一致。
- 用户确认 CL189 经审查方核对通过；新增审查记录 SHA-256：`daf084e30a39f8688f71c03d357462bc9e238b189bb1bee47aa370910fefda3f`，一致。该记录已纳入增量收入清单。
- 已阅读 CL186 第一步派发、扫描脚本及 REPORT_CL186_STEP2B.md。
- 首次 sandbox fetch 在连接前失败（getaddrinfo() thread failed to start）；获执行环境放行后 fetch 成功。没有推送尝试、登录提示或认证方式变更。
- fetch 后本地工作区干净；本地 HEAD、origin/main 与远端 HEAD 都是 `f5eec65bd3e1003bca823eb236cb6a657ede4860`。远端 HEAD 指向 main。
- 仓库级 core.autocrlf 为 false；没有更改仓库级或全局配置。
- v2 基准清单 SHA-256：`36283d871bfe216728aabb034fec065c119caf6ca1ce5ee6cce868864072983e`。

## 清点结果

| 分类 | 文件数 | 字节数 |
|---|---:|---:|
| 可收入：新增 | 290 | 439902038 |
| 可收入：变更 | 3 | 37310 |
| 可收入合计 | 293 | 439939348 |
| 与 v2 SHA 相同，非本次增量 | 32280 | 884977237 |

- 排除清单：3521 条，其中整体跳过的目录 48 条；目录字节数留空，没有把未知值当作 0。
- 待审清单：2884 条，去重 201 个文件。待审文件不在收入清单。
- 对 434 个新增或变更的文本候选进行凭据模式扫描；命中 2693 个文件/行号/模式组合，涉及 11 个文件。
- 命中只记录文件、行号和模式标签，不记录命中的值。命中不等于发现真实凭据；本任务没有自行豁免命中。

## checkpoint（只核对，尚未复制入仓库）

| 源（相对 T5） | 计划仓库路径 | 字节数 | SHA-256 |
|---|---|---:|---|
| `cl189_cross_seed_wrappers/ckpt/seed2_epoch=100-b32f9d9371c094e85.ckpt` | `checkpoints/seed20261007/seed2_epoch=100-b32f9d9371c094e85.ckpt` | 18228455 | `e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645` |
| `cl189_cross_seed_wrappers/ckpt/seed3_epoch=100-b64f61b32ff894cdf.ckpt` | `checkpoints/seed20261008/seed3_epoch=100-b64f61b32ff894cdf.ckpt` | 18228519 | `2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381` |

- 两个 checkpoint SHA 均与 REPORT_CL189.md 一致，且单个均小于 20,000,000 字节。
- 因停止条件已触发，未写仓库 checkpoints/SHA256SUMS.txt。计划目标路径已记入 INCREMENT_INCLUDE.tsv。

## 规则与复现边界

- 按 CL186 第一步扩展名白名单、20,000,000 字节上限和无扩展名文本 64 KiB 上限；复用原始文本解码、会话日志识别、场景筛查与凭据模式函数。
- 全面排除 .git、staging、verify、CL186 repo 与 CL190 自身；不跟随重解析点。排除原始 local_scan、SSH/sandbox 日志、二进制及非白名单扩展名。
- 本次明确要求照 CL186 第一步；未把 CL186 第二步对旧文件的凭据豁免或场景裁定自动套用到新候选。v2 已有且 SHA 未变的文件只计作未变，不重复扫描。
- added 表示路径不在 FINAL_INCLUDE_v2.tsv 中，包括旧清点未收入的文件；changed 表示路径在 v2 中而 SHA 已变。没有删除源文件或仓库文件。
- 没有连接实验服务器，没有运行实验、整理、格式化或测试。仅在 cl190_backup_increment 内新建交付物；git fetch 更新了既有备份仓库的远端跟踪元数据。

## 后续

- 按 CL190 步骤 3 到此停止，交审查方处理 INCREMENT_REVIEW.tsv 与 CREDENTIAL_SCAN_CL190.tsv。未经后续裁定不推送。
- 交付：本报告、三份增量清单、仅含位置和模式的凭据扫描清单、清点汇总 JSON、scan_cl190.py、SHA256SUMS_CL190.txt。
