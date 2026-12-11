# Claude 重审请求：K 读取工具 B1/B2 唯一修复轮

请重审原交付 BLOCK 的 B1、B2 是否关闭。用户授权本轮只修这两项，non-blocking 不进入修复。请核对原回复 SHA：
`9c9d57ff0989a2c3375ea7738fe0be85fadf8ca2c15c57db7548d52c275863d8`，文件为本目录 `CLAUDE_DELIVERY_REVIEW_RESPONSE_V1.md`。

这是修复后唯一一次重审；若仍 BLOCK，执行者将停止交给用户，不自动继续修。请记录实际审查者身份、模型家族、是否 fresh、是否 cross-family，不预填或继承上一次身份为本次身份。

## 本轮新增原件

| 文件 | 字节 | SHA-256 |
|---|---:|---|
| `formal_k_db_metadata_read_v2.py` | 14794 | `4b322da992e6f45cc8558a5c227660decdf030f9ff841258d837773f8096c7dd` |
| `formal_lidar_proxy_build_v1.py` | 7069 | `d42d0e9528ea4bcb8a732469325fb7349c4ce2cfcd10758682745d3dfa1b5028` |
| `formal_anchor_inventory_assemble_v3.py` | 6861 | `e6933c4620ba4d4efc1dd89d794e0a77e764359ac51c557fc5fffb41677eb04a` |
| `test_k_read_tools_v2.py` | 25475 | `f11eb6b0ff41d510feebb53d08dc799d248e113d68633755fae4787f40d38f61` |
| `run_synthetic_tests_v2.ps1` | 407 | `b32ae98ed84bdce5e0de99d8df69c503fdc5fe3034b7547cea9a6a9dce9be799` |
| `SYNTHETIC_TEST_OUTPUT_V2.txt` | 2017 | `6399d033b1791cb5ed5d67d679d56bd8405feaef378b68eed53548296cfe8b98` |
| `K_READ_TOOLS_B1_B2_FIX_REPORT_V2.md` | 5850 | `9445e4be8c2f8baccac3ddd1d067f573bcc33ad8a275c4d567c127105f03140d` |

旧 D1 adapter v1 未改，SHA 为 `c566dd9d391f0561217715a0ff3f4c196da69d1b4b2d713e562e2b828c263d08`。
旧 assembler v1 未改，SHA 为 `7b56455ced63e270ef516117db3b2638b389263bace9c027c0304a412beb548b`。
旧 certificate v1 未改，SHA 为 `889319dbbcd081a378a3d3b1001b3c114b00fa03c8a6f3f53742c033a27285cb`。
原 V1、bridge v2、旧测试和旧报告均按历史保留。

## B1 关闭证据

读取一 v2 编译上限为 4096 DB 文件、20,000,000 timeline 行、21600 秒，动作 schema 版本为 v2，报告保持 v1 兼容已复审的适配器。请检查只有上限与动作 schema 变更，原读取规则和门禁没有减少。

真实 CLI 容量测试按实际数量尺寸生成 352 父日志、3295 分片（A 45/422、D0 174/1427、V0 133/1446）合成 spec；不读真实 CSV/stat report。验证失败点为第一个不存在 DB 的 lstat，排除上限或 scope 拒绝。报告要求真实读取先另批少量父日志 SANITY_FIRST 测速，再根据实测申请全量时限；没有以编译上限代替测速。

## B2 关闭证据

新增 proxy builder 用 SHA 绑定的 D2 和 certificate 生成 normalized source。因 certificate 只含判定哈希，builder 另需原 certificate action 及其绑定的固定 timeline/filter v4，重放固定 SHA certificate v1，要求 certificate 字节完全相同，再输出实际判定。D2 的身份/schema/status/scope 复用固定 SHA adapter v1 的鉴别函数；每父网格必须与 certificate 完全一致，anchor 从 D2 原样复制。判定 SHA 仍核对。

bridge v3 为 `D2_AUTHENTICATED_METADATA_LIDAR_PROXY_V1` 单独开来源模式，仅限 LIDAR_PROXY，并要求 server_file_read=true、array_read=false、exclusion_file_read=false。D1 来源仍只限 FULL_TIME_RULE。所有行、coverage 和 lidar_decision_sha256 检查仍交固定 SHA assembler v1。

正例两侧都由真实工具生成：D2 → builder / adapter → bridge v3 两次组装 → comparator v2；certificate 也由真实工具产生。新增 D2 与 certificate grid 不一致时真实 builder exit 2，以及 proxy 来源冒用 FULL_TIME_RULE 时真实 bridge exit 2。

## 复跑与判定

在本地复跑 `powershell -NoProfile -ExecutionPolicy Bypass -File run_synthetic_tests_v2.ps1`（本轮记录 9/9 PASS，exit 0）。允许临时合成 SQLite/NPY/JSON；不要连接服务器或读取任何真实数据、DB、数组、排除文件，不改 policy，不运行 K/A4/训练或 GPU。

请输出唯一 PASS/BLOCK，逐条写 B1、B2 CLOSED/OPEN 的证据及实际测试命令/退出码。blocking 与 non-blocking 分列，non-blocking 只登记。审查结论不授权真实读取。
