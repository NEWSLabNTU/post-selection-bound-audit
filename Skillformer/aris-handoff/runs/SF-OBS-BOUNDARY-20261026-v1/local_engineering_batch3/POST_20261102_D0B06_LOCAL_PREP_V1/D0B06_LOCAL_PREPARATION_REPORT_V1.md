# D0B06 40 个 D0 本地准备报告 v1

日期：2026-11-02（Asia/Shanghai）  
合同：`SF-OBS-BOUNDARY-20261026-v1`  
结论：`CLOCK_PASS_RECORDED / LOCAL_BUNDLE_VALIDATED / NOT_REVIEWED_FOR_THIS_BATCH / NOT_AUTHORIZED`

## 1. VPN 重试后的时钟结果

第一次实例 `scaleout_clock_remeasure_t8c1102a` 的 SSH 超时失败证据和 FAILED 状态原样保留。用户确认 VPN 已连接并重新确认占用/T8/唤醒事实后，新建独立实例 `scaleout_clock_remeasure_t8c1102b`，只运行一次固定的服务器 `date` 命令。

- runner exit 0，随后在读取证据前先 close；
- `clock_measurement.json` SHA-256：`58c013beed06f35d7ff3d8eefdcb84999dfa186e2331fd39b4be782ca509cbf4`；
- local before / measured at：`2026-11-02T11:52:00.036704+00:00` / `2026-11-02T11:52:00.583204+00:00`；
- server timestamp：`1793620079.068985238`；round trip `1.0929999999934807 s`；offset `-242 s`；
- 真实 driver v13 `validate_clock_measurement` exit 0；公式 `offset - ceil(round_trip) - 30 = -274 >= -300`；
- SUMMARY SHA-256：`45f58bde73f9efe92924f991e542691e4eb4ec20868b72e17e20758ebd02cd1f`；
- 方法记录 / 验收报告 / release record SHA-256：`45e1819ca20ed904b89d7ef3eafabff6f83a7a3671428f2afad8a938c43a2e72` / `0c70a20c73b4bb4bc4a06939354e599543590098e3c13e68619224925bc92c97` / `820b0799fbbce584bccf1592088fd964a80b56a798f7755a3dfb6da7718899b4`；
- 时钟条目已用 gate v6 登记 `RESULT_PASS_RECORDED`；result audit SHA-256 `c374c273632042c577e2504786fa77fca25331b6243569b59dc24623af3618f4`；
- `t8-clock-20261102-evening` 按用户预先决定在正常验收后自动释放，实际恢复时刻记录为 `2026-11-02T19:52:46.2526148+08:00`；T8 不受影响；
- 最终真实 policy SHA-256 `47d0fc80ec3ce266f4b3a4d74dde20be45ed8bdc173c987235af40e10365db4f`，时钟条目全部执行开关关闭、`execution_forbidden=true`。

时钟动作完成后没有再连接服务器。

## 2. D0B06 范围与固定输入

`d0b06` 使用 D0 ledger revision 104（SHA-256 `b2f829357c4efc040696f5bc66340317a47fc872fa024a83c99cfb348739a2e7`）中排除历史首个 D0 `2021.05.14.00.01.18_veh-30` 后，按字典序最前的 40 个 `NOT_STARTED`。城市分布为 Boston 17、Pittsburgh 11、Singapore 12。

- request spec SHA-256：`7fd1bfa23d03247bb15470464c2daab44cda3e45e2a4738a9edbbfa3e75b88f0`；
- batch_sources_v3 SHA-256：`e0a8c6af1cdb943b5a82766f1b711731524da9f09b56d554dbaf92b344e461fd`；
- preparer v5 SHA-256：`dff55d049c950f4eec67d07bde41f4c7124afb1c5f7853c74cc35886904f956c`；
- plan / upload list SHA-256：`22ab062e9448c037a8283e9555f24bf92a5eae0b3966944e0e80a62b64352c4e` / `3c091ec7402edcfb09b0eaf74b84d256609367ea84ded2300c160db81ad984c1`；
- control script / manifest SHA-256：`b89e96ce2d295574bef1d83a79382117e388ba557d8ff71fb14cda4af0e570d1` / `926419405c08a49d1d52f82deb17f8b54fdbdb6364fae3f0defe5de2536c3af7`；
- control script `790,437 B < 1 MiB`；
- canonical batch spec SHA-256：`5b1dc8c8f5211be061ea8261f02854ba80e149e536e7b12f743c637435477c03`。

本地构建时两类 canonical 格式错误原样保留：初版 batch spec 非 canonical；前两版 validation spec 分别因自身非 canonical、绑定非 canonical batch spec 被拒绝。它们没有连接服务器或修改真实 policy，最终改用新文件而未覆盖历史失败。

## 3. 规划量

冻结 `grid_points=13,708`、`valid_anchors_provisional=10,767`、258 个 DB 分片、分片字节 `9,460,576,256 B`。这些不是 extractor grid，也不是结果记录数。

| 城市 | 父日志 | grid | provisional | 读盘硬上限 (B) | rchar 硬上限 (B) | output cap (B) |
|---|---:|---:|---:|---:|---:|---:|
| Boston | 17 | 5,471 | 3,727 | 45,256,790,016 | 116,539,736,064 | 1,278,214,144 |
| Pittsburgh | 11 | 4,095 | 3,566 | 28,443,267,072 | 79,346,221,056 | 951,058,432 |
| Singapore | 12 | 4,142 | 3,474 | 31,844,622,336 | 85,540,306,944 | 962,592,768 |
| 合计 | 40 | 13,708 | 10,767 | 105,544,679,424 | 281,426,264,064 | 3,191,865,344 |

逐父日志 `(shard+map)` 合计 `19,645,333,504 B`。按既有六点 D0/V0 中位比例粗估物理读约 `26,630,975,477 B`；它不覆盖缓存和共享负载，不能替代硬门槛。规划活动时间 `3,107 s`；加最小双采样间隔和冷却、没有额外等待时约 `6,707 s`。逐父日志 timeout+冷却上界 `45,600 s`，加满 1,800 秒门禁等待的上界 `117,600 s`；cutoff 会让未启动父日志留在 `NOT_STARTED`，因此不保证完成数量。

## 4. 两个本地校验器

1. `validate_scaleout_bundle_v2.py` exit 0。结果 SHA-256 `30eaf1d45bcc55809eb92d6ca4b50b058211fa59978fce23be3e735b1aabc73c`，状态 `STRICT_BUNDLE_VALIDATED_LOCAL_ONLY_NOT_AUTHORIZED`。它确认 40 个父日志字典序、最新 revision 104、120 个上传文件、所有 ledger state 为 `NOT_STARTED`、每条 worker argv 与真实 driver 一致、`CUDA_VISIBLE_DEVICES=` 恰好一次且为空、最长本机证据路径 `232 < 240`。
2. `validate_scaleout_batch_static_v1.py` exit 0。结果 SHA-256 `9df9335b4a48c71f398e02d0cffd1ba2aff68cb21320108be6e9b94cb88c336a`，状态 `PASS_LOCAL_STATIC_CHECK_NOT_AUTHORIZED`。它确认 batch_sources 固定 SHA、历史首个 D0 缺席、父日志 role/ledger/control policy 一致、cutoff `22:55+08:00`、policy expiry `23:50+08:00`，比最低要求 `23:45+08:00` 多 300 秒。

两次最终校验均没有服务器连接或数组读取。

## 5. 时间、共存和当前锁定状态

plan 固定 start deadline `23:00`、next mainline action `00:30`、clock basis `local`。真实 cutoff 为 `min(23:00, 00:30-2880s)-300s=22:55`。最后一个实际启动的 worker 必严格早于 22:55；3000 秒本机上限使其严格早于 23:45 返回，早于 23:50 policy expiry 和 00:30 主线时刻。

未来若 T8 仍运行，批准必须通过 gate v10 绑定固定 T8 决定文件及三项重复值；若另一主线不运行，则 running=false 且五个共存字段全 null。两种情况都须由用户按批准时事实确认，占用不自动到期。

- execution request SHA-256：`5caf62a48d445137adb4e4ad65f2e567d0f4f4a71ff60a3a77f6ea3a25917616`；
- 全锁 init draft 已生成但未应用；
- 没有真实 `scaleout_batch_d0b06` policy 条目，没有打开任何 batch 开关；
- control-upload、batch-extract、真实数据、GPU、K、A4 和训练均未授权。

本报告是工程准备记录，不是科学结论或执行授权。
