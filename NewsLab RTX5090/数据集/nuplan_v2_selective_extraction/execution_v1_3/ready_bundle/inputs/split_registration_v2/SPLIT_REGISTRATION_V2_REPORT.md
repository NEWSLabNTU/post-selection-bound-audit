# nuPlan split_registration_v2 登记报告

生成时间：2026-10-20T15:13:10.358919+08:00

## 结论

- v2登记成功；全部输入哈希、机械选择、互斥分类和映射断言通过。
- v2无条件采用，不产生v1模型。
- 训练池为139个vehicle-day下全部564个recording；新开发集从原确认侧按城市分层和SHA256(vehicle_day)机械选择40个完整vehicle-day；确认集保留243天。
- 未连接服务器、未解压、未打开DB、未转换、未训练。

## 最大余数名额

| 城市层 | 总体天数 | 原始配额 | 下整 | 余数 | 最终名额 |
|---|---:|---:|---:|---:|---:|
| boston | 25 | 3.533568905 | 3 | 0.533568905 | 4 |
| las_vegas | 164 | 23.180212014 | 23 | 0.180212014 | 23 |
| pittsburgh | 22 | 3.109540636 | 3 | 0.109540636 | 3 |
| singapore | 46 | 6.501766784 | 6 | 0.501766784 | 6 |
| 未认证 | 26 | 3.674911661 | 3 | 0.674911661 | 4 |

最终名额：las_vegas 23、singapore 6、未认证4、boston 4、pittsburgh 3。

## 集合规模

| 集合 | recording | vehicle-day | DB分片 | 成员压缩字节 | DB未压缩字节 |
|---|---:|---:|---:|---:|---:|
| train_pool_v2 | 564 | 139 | 5,315 | 323,500,295,185 | 544,535,990,272 |
| development_v2_full | 146 | 40 | 1,572 | 143,168,125,845 | 240,021,991,424 |
| development_v2_matched | 40 | 40 | 469 | 44,981,366,705 | 75,369,410,560 |
| sealed20 | 20 | 20 | 158 | 6,805,841,224 | 11,494,260,736 |
| confirmation_candidate_boundary | 874 | 243 | 8,436 | 718,501,491,066 | 1,205,379,190,784 |
| confirmation | 243 | 243 | 2,430 | 247,347,132,789 | 414,119,731,200 |

## 1,649个recording互斥分类

| 互斥类别 | recording |
|---|---:|
| confirmation_hash_not_selected | 631 |
| confirmation_selected | 243 |
| development_v2_matched | 40 |
| development_v2_same_day_unmatched | 106 |
| sealed20_same_day_blocked | 45 |
| sealed20_selected | 20 |
| train_pool_v2 | 564 |

## v1到v2确认映射门禁

- 原v1确认侧283个vehicle-day均重新计算了 `SHA256(recording_id)` 选择，和v1逐项一致。
- 移出40个开发日后，剩余243个确认vehicle-day的选中recording与v1逐项一致；差异数为0。
- 逐项证据见 `audit/v1_v2_confirmation_mapping_check.csv`。

## 开发full/matched与交叉拟合边界

- `development_v2_full` 包含入选40个vehicle-day下的全部recording，用于调参、流程和开发侧选择器交叉拟合。
- `development_v2_matched` 每天只含预先哈希选中的1个recording，是full的子集；方差和检验力只从这些recording对应的full口径out-of-fold结果计算。
- 选择器统一按vehicle-day分组：同一天的全部recording和窗口必须位于同一折。
- 策略类结局的开发侧检验力是近似且可能偏保守，不能单独触发降级或改切分；oracle类结局不依赖选择器。

## 后续解压白名单规模

- 白名单严格等于 `train_pool_v2 ∪ development_v2_full`，不能复用或追加v1白名单。
- 共710个recording、179个vehicle-day、6,887个DB成员。
- 未压缩字节为784,557,981,696，压缩成员字节为466,668,421,030。
- matched只是full子集，不重复列入；sealed、confirmation及确认同日未选recording均不在白名单。
- 该规模显著高于此前按v1估计的约417 GB；真正解压前必须重新核查共享盘空间。

## 正式文件SHA256

| 正式文件 | SHA256 |
|---|---|
| SELECTOR_GROUPING_PROTOCOL.md | c02c1d4ba9e2ab1568b0510f0b1adaed82769dfe75a3d8528dea300b1a057cfa |
| confirmation_recordings.csv | e0a2073f17297a5d72a81e958339a193eb91c24f172d611149514c51c9572494 |
| development_v2_full_recordings.csv | 8998cbaa6b69655307d024c820ae6d3e4d5964a86f582b41f96b290863bac2df |
| development_v2_matched_recordings.csv | fcbe0c2d94d85558d448c0eee92b1fbfba409a09bef02d74159d5a2fbc313c3d |
| sealed20_recordings.csv | 39073622e59573db4c66c2eb2d596f9a5611c7f96e5ed4d354f97bb4ebd0d838 |
| split_registration_v2.json | 3ae01ecfb11cc4bff439a86367d124633ac92f5b93203f2fc6ca9c51b9ee503b |
| train_development_full_db_extraction_allowlist.csv | 88f62b030f7063cd8e61f05fe3235ac1eb98198f6a82f3596d1968d602945db6 |
| train_pool_v2_recordings.csv | ce7d2a1fb5bc6c0a4f7a74d00ef5b7517b9f21d29268b4a678edc533c30f387b |

## 停止点

v2登记到此停止。尚未解压、读取DB、转换、执行7a或训练。下一步只有在用户另行授权后，才可按 `train_development_full_db_extraction_allowlist.csv` 选择性解压训练集与full开发集。
