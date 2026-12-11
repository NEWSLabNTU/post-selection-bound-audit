# 读取二最终 catalog V3：本地完成，未授权执行

日期：2026-11-05。合同：`SF-OBS-BOUNDARY-20261026-v1`。

状态：`LOCAL_METADATA_COMPLETE / CROSS_FAMILY_REVIEW_REQUIRED / NOT_AUTHORIZED`。

本轮只读取本地冻结范围、权威 D0/V0/A 账本和账本固定的工程回执 JSON。没有连接服务器，没有打开 DB、地图、排除内容、manifest 或数值数组，没有使用 GPU，也没有修改真实 `execution_policy.json`。

## 结果

| 角色 | 权威账本 | SHA-256 | ENGINEERING_ACCEPTED | 未完成 |
|---|---:|---|---:|---:|
| D0 | revision 348 | `0ee4375a2c558d342661c51d4eed5304ae8c4798f16e90a374cfd184eecddfe2` | 174 | 0 |
| V0 | revision 270 | `2d33fd551af6c1306ad17cbb42a5e4461807dd3a9e2445783889ced244adb95e` | 133 | 0 |
| A | revision 90 | `3794ba2f2f69a63cfabe7d5270467c9fea6b7ebdea74694fdc721fd889e46d58` | 45 | 0 |

最终 catalog 恰有 352 个父日志和 352 个经 SHA 固定的 `skillformer_parent_engineering_receipt_v2` 回执；范围只含 D0/V0/A，不含 B。每个回执均为 `ENGINEERING_ACCEPTED`，父日志、角色、合同一致，并声明 `numeric_arrays_read_by_receipt=false`。

最终 catalog SHA-256：`4a3c9b2dc80f0509cb0e3ea9352681529502cd4644e6393d101b083e22029154`。状态文件仍明确写 `execution_authorized=false`，所以“catalog 完整”不等于读取二已解锁。

为控制外部复审输入大小，没有把总计 4,524,733 B 的352份回执全文复制进 API prompt；另用 `build_receipt_verification_certificate_v1.py` 对每份原文件实算 SHA 并记录关键身份字段，产生派生证书 SHA `a98582d3871d8055fef87697285c389908ab130d7546817916512eed447f5715`。复审请求会明确：该证书是本地派生证据，外部模型没有直接读取352份原回执，不能把它表述成独立逐字节复核。

## 版本化实现和测试

新增 `prepare_complete_read2_catalog_v3.py`，不修改此前已复审且专门产生不可执行部分 catalog 的 V2。V3 强制：冻结角色计数 174/133/45、每个账本父范围等于冻结表、所有父日志均工程接受、没有 active attempt、末次 terminal record 为固定回执、回执身份和 SHA 全部一致。

Windows Python 3.9 `-I -B` 编译通过。测试包括：

- 最终真实本地账本正例，352/352 通过；
- 任一父日志回退为 `FAILED_PRESERVED` 时拒绝；
- 回执 SHA 错误时拒绝；
- 账本 SHA 错误时拒绝。

测试结果 SHA-256：`85209d8d58726e0133b89943a420e6dc8bf5a92ce5ccbec6397946b793bb9e23`。

第一次候选把 `snapshot_at_utc` 写成七位小数，下游固定解析器按规则拒绝；该失败输出保留。V3 sources 改为六位小数后，新目录 `ATTEMPT2` 通过，没有覆盖第一次产物。

## 读取二候选 bundle

使用已获 Claude 交付复审 PASS 的 `prepare_read2_bundle_v1.py`（SHA `5473de674fd23a1eb77d54e7cb737198d272008679e7610f5f333193cd29d5e6`）及其固定读取二链，生成未授权候选：

- 条目前缀：`k_read2_fv2`；
- 新远端目录候选：`/mnt/disk1/thsxw/skillformer_obs_boundary_v1/k_read2_20261105_full_v2`；
- reader 预算候选：1,800 秒；这是规划建议，尚未得到用户执行批准；
- 上传文件数：356；
- 未压缩 JSON：6,390,509 B；gzip：1,178,269 B；
- SSH payload 上界：1,623,434 B / 2,097,152 B（约 77.4%）；
- `NOT_AUTHORIZED.json` 保留，未初始化 policy 条目。

原读取二工具 Claude 回复 SHA 为 `26b64bebc1ce230d83879e36e25487e38834faaeb3c18b48fab7920cbd983419`；它只覆盖工具交付，不替代本次 352 回执精确 catalog/bundle 的新 cross-family 复审。

## 仍需完成的门禁

1. 对本次完整 catalog、生成器测试、精确 352 回执 bundle 做一次 fresh cross-family 只读复审。
2. 用户决定/确认 1,800 秒 reader 预算、服务器窗口、下一主线窗口、hold、VPN/唤醒与当时共存事实。
3. 时钟须在整个动作上界内未满 24 小时；当前没有为未来动作绑定新时钟。
4. upload 和 read 各自单独获批、单次运行、先 close 再验收/登记；失败不重试、不清理、不自动重连。
5. read 即使比较为 MATCH，终态仍是 `COMPARISON_REQUIRES_USER`；不得自动冻结 K、启动 A4 或训练。

真实 policy 在本地准备前后保持 SHA-256 `a80cdc00fc8bde2d087c764640d7a2aef8c87830b1fdc3b75bb1ae9c2721cebf`，全部执行开关关闭。
