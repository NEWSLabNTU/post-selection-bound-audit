# v0b06 本地完整工程验收报告

状态：`LOCAL_VALIDATOR_V5_PASS_PENDING_CLAUDE_CROSS_MODEL_REVIEW`

## 结论

本地完整验收已完成：52/52 个计划 V0 父日志均通过 validator v5，结果状态为 `BATCH_ENGINEERING_ACCEPTANCE_VALIDATED_LOCAL_ONLY`。本结果尚未经过 Claude cross-model 复审，因此**尚未**对真实 policy 执行 batch-extract `record-result PASS`，`v0b06v-hold` 继续保留。

本验收只检查工程证据；没有打开 `.npy` 等数值数组，没有运行 loader，没有连接服务器，也不构成科学结论。

## 固定输入与结果

- batch id：`v0b06`
- role：`V0`
- runtime plan SHA-256：`958d195df93dd2299b06ae00f2ca80288f15d55e729a8711de0679094cec81bd`
- batch summary SHA-256：`613d4ca6751a5c7b0bb79d859cd1221a5ac0c28cf317e80ad2ddd417640f8e43`
- pre-ledger revision 136 SHA-256：`bfc7fb8929b2693a181f16e17ce71d067579b83a87e0adb74606278fc94f41d0`
- post-ledger revision 240 SHA-256：`91ff19d236346e9bd68af34df22c74fa9010f93acdf9df568467296b2df2dc3e`
- acceptance spec SHA-256：`ab8545c0e2f8b386d55ed6b79a566afe1cb50da76d9da465b70f75a89c1f7ef1`
- validator v5 SHA-256：`78076c4ec391a27338eb5e53821c723f2bc5031a02f8161d93946438328eda07`
- acceptance result SHA-256：`948f79eb1d67d2b7f3af209f338450a17032509b5992622be14ef8a1352aaefd`
- clock SHA-256：`31cc7acfb57da235e036c584b07f240d21ef85a130f9807a6d231782aeee9056`

## 验收汇总

- 父日志：52 accepted / 52 planned
- records：19,191
- formal exclusions：4,193
- extractor grid：23,384
- 恒等式：`19,191 + 4,193 = 23,384`
- post-ledger：52 个计划父日志均推进为 `ENGINEERING_ACCEPTED`，无 unclosed parent
- control-upload：PASS，156 个上传文件，stream complete

## 资源与门禁汇总

- 物理读盘合计：13,282,889,728 B
- rchar 合计：161,728,630,946 B
- 输出合计：3,286,689,342 B
- 单父日志最大 read / rchar / output 比例：0.316899 / 0.733013 / 0.749859
- 最大 RSS：1,432,320 KiB
- GNU wall 合计：1,436.74 s
- 门禁样本：186
- 等待期 hard-fail 样本：21；conservative-fail 样本：76，均如实保留
- 门禁等待合计：4,030.713048 s；单父最长：601.704283 s
- load1 范围：2.93–18.76
- I/O PSI some/full 最大值：35.71 / 34.21
- MemAvailable 最小值：31,686,600 KiB

## 时间边界

- 本机第一条 worker SSH 开始：`2026-11-04T00:57:41.5919670+08:00`
- 本机最后一条 worker SSH 返回：`2026-11-04T03:22:11.9567440+08:00`
- 回执记录的服务器侧首/末时刻：`2026-11-04T00:56:46.5150450+08:00` / `2026-11-04T03:18:08.4236560+08:00`

## 版本化差异及披露

validator v5 精确固定 validator v4 SHA `7e077fd39738b254d1d5f929537e62d5fdd57d1b560c32c2566ce2a2d7e8d067` 和公式 v5 SHA `8c18be8afb344862688731f3e31c6bae534c5168e0d960c8d32b97200e53a7cd`。它只将 rchar 限额检查改为角色感知：D0/A 保持旧公式，V0 使用 `ceil(old_complete_formula * 11 / 10)`；其余 v4 检查不变。

receipt v6 的 payload 延续 receipt v4 格式，但 v6 包装器增加 `run()` 接口且保留旧 provenance 字段。spec 因此用已复审的 receipt v4 作只读 payload parser；validator v5 再用固定公式 v5 校验实际角色感知 supervisor 限额结果。该兼容处理是本轮 cross-model 复审重点，未把它写成已独立证明。

## 当前门禁

- Claude cross-model review：待完成
- 真实 policy：全部开关关闭；batch result 仍待证据解释
- `record-result PASS`：未执行
- `v0b06v-hold`：未释放
- loader / 下一批 / 科学分析：未授权
