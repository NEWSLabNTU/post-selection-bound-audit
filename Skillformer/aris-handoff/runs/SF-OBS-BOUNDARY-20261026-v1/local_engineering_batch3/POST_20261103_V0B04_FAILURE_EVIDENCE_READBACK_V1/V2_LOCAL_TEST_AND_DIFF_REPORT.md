# v0b04 failure-evidence readback v2 本地测试与差异报告

## 结论

本地测试 PASS。没有连接服务器，没有初始化真实 policy 条目，没有修改真实 `execution_policy.json`，没有读取真实数据或使用 GPU。

## V1 → V2 唯一功能差异

- gate v2 以固定 SHA 加载 gate v1 和 `generic_coexistence_evidence_v1.py`。
- runner v2 以固定 SHA 加载 runner v1 和同一 evidence v1。
- approval schema 新增 evidence v1 的五项字段。
- `running=true`：gate 和 runner 均调用固定 SHA 的 `validate_approval_fields`，并额外核对决定 JSON 同目录 `OTHER_MAINLINE_REPLY_V1.md` 的实际 SHA。
- `running=false`：五项必须全部为 null。
- v2 使用新 request、gate、runner、record 目录；V1 原样保留。

以下全部不变：5个文件白名单、逐文件上限、非符号链接/普通文件/完整SHA校验、四项资源预检、nice19、120/150秒上限、单次SSH、不重试、不清理、不自动重连、服务器零写入、不读DB/地图/数组。

## 真实入口合成测试

测试使用真实 `execution_policy.json` 的副本、真实 gate v2、真实 runner v2 和真实脚本；仅把最终 SSH `Popen` 替换为合成输出。

正例：

1. `running=true`，绑定 wk1103b 实例内的 WK V2 决定和同目录回复原件：init→open→runner→close PASS。
2. `running=false`，五项全 null：init→open→runner→close PASS。

四个负例均被拒绝：

1. 错误 job name；
2. 错误用户决定原文；
3. 错误回复 SHA；
4. `running=false` 但一项非 null。

两条正例 close 后均全部授权开关 false、`execution_forbidden=true`。测试退出码0，最终输出：

`PASS: true/false real gate+runner to Popen; 4 coexistence negatives refused`

## 固定 SHA-256

- gate v2：`cccc21cc99536d9da634b75389bb19108d8d4c82a8d7b5cf9ef3bfe772a341a8`
- runner v2：`3b2298b92d22dd2b0941d0e8693bf4dd3355d14072ae5e2a7e72489351ac8093`
- test v2：`2e980a46b62d6189df114b2913e69f01ebc8d209494c26d1b969a6fc7f60c3f4`
- request v2：`cf8c9a82b85dd8907a1ce402ae21405a151bd2710727cdc721d9d31412ce4af5`
- init draft v2：`22892a3f1d61f0b2a7e90f75512c2e5d08dc926bc542a48ffd333cf9eec352e8`
- evidence v1：`c51cd450bf5b1386b23bb060ef62d7f42a248addcd10a1c43615d5a25fee1d75`
- unchanged shell script：`8cd52e121322f346a23f643d8fb6f75f0b78fc173fb91e6c5ef638e5205795e4`

真实 policy SHA 保持 `12264f0aad5054a202730db148c00b6537e52b8f5110160d5a3a8c3ca299cf41`。

