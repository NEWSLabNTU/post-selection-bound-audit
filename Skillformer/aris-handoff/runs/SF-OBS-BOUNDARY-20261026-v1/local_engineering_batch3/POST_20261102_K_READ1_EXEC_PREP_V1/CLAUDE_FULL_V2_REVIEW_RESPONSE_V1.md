VERDICT: BLOCK（1 项）

full_v2 的预算、新版本、新条目、门禁保持和测试路由都没有问题。但我用**真实的试跑报告**跑新增的 D2–certificate 验收器，发现它在真实数据上必然判为不符，所以全量读取永远到不了 PASS。

## Blocking

### B1. 验收器要求网格时间戳逐个相同，但真实的提取器网格与 certificate 的理想网格之间有一个固定的亚帧偏移

**复现：**
1. 用真实的 certificate v1，在 4 个真实固定 timeline 上，为试跑的 4 个 D0/V0 父日志生成 certificate，exit 0。
2. 运行 `verify_read1_d2_certificate_v1.py`，输入为真实报告 `KR1/k_read1_sur/ATTEMPT1/report.json`、`BUNDLES_V3/sanity_spec.json` 和上一步的 certificate。结果 **exit 4**，`D2_GRID_MISMATCH_REQUIRES_USER`。
3. 4 个父日志的数量全部一致（34/336/45/242），但 `grid_identity_match=false`。每个父日志的 D2 网格比 certificate 网格整体晚一个常数：
   - `2021.08.25.18.10.09_veh-28`：+182 µs
   - `2021.09.30.19.11.40_veh-44`：+49,926 µs
   - `2021.06.14.13.29.49_veh-16`：+49,743 µs
   - `2021.07.06.18.22.12_veh-35`：+49,944 µs

**原因：** fixed timeline 和 certificate 把原点定为“段起点 + 2 s”，这是理想时刻。生产 `anchors()` 把原点取为“满足历史窗口的第一帧”，这是一个实际帧时刻。两者相差不到一帧，所以数量一致，时间戳整体偏移。这不是数据错误。合成测试里帧落在整齐的 100 ms 网格上，所以测不出来。

**已有规则可直接沿用：** A 过滤器（v1–v4 的 `_nearest_grid`）已经审过并获批准的匹配规则是：“实际 anchor 映射到最近的理想网格，相等时取较早，|offset| < 150,000 µs”。K 占用用的就是这条规则。我在真实试跑报告上验证过：
- 用这条规则把 D2 网格映射到 certificate 网格，4 个父日志都是一一对应；
- 用实际 anchor 映射，结果也唯一；
- 最大 |anchor − 理想网格| 约 51.5 ms，小于 150 ms。

**最小修复（只改验收器，这一轮只做这件事）：**
1. 新建验收器 v2。逐个父日志检查：
   - 网格数等于 `extractor_grid_count`；
   - 用固定 SHA 的 filter 里已批准的 `_nearest_grid`，把每个 D2 网格映射到 certificate 理想网格，结果必须是一一对应；
   - 该父日志的偏移是唯一常数，且 |偏移| < 150,000 µs；
   - 有 anchor 的行，|anchor − 映射后的理想网格| < 150,000 µs。

   每个父日志都记录偏移值。任何一项不成立，仍然 exit 4，交给用户。网格、anchor 和原报告一律不改，只额外输出映射记录。
2. runner 和 gate 换成调用 v2；FULL_V2 的 plan 和请求另存新版本，重新固定 SHA。
3. 用真实的试跑报告做正例，必须判为 MATCH；再用改动过的副本做反例：把某一个网格挪 5 s、让偏移不唯一，以及把偏移改成 ≥150 ms，三种都必须 exit 4。

## 不在本轮修复范围的发现（已通过的 K 读取工具，需要后续单独交付）

同样的偏移也会卡住 K 读取工具：
- `formal_lidar_proxy_build_v1.py:81` 要求 `sorted(D2网格) == certificate网格`；
- assembler v1 要求 normalized 行正好覆盖 certificate 网格；
- 而 D1 adapter 输出的 `FULL_TIME_RULE` 行是按提取器网格做键的。

所以真实数据一进来，builder 和组装两步都会失败。我在 B1/B2 复审时用来测 builder 的合成 D2 是按 certificate 网格造的，所以没发现。这是我的疏漏。

修法同 B1：两侧都按“理想网格”做行键，用同一条已批准的映射规则对齐，每行同时保留理想网格和提取器网格。这一修改要在读取二和组装之前单独交付并复审，不进入本轮修复。按用户的授权，行键怎么对齐由我决定：沿用已批准的 A 匹配规则。这样不改变任何规则和比较语义，还多了一项偏移核对。请把这一条作为实现解释登记到 tracker。

## 其余逐项核对（都成立）

1. **预算：** 三种外推（1,114 s、1,505 s、952 s）都如实列出。也写明了精确 3 倍是 4,514 s，4,500 是用户指定的取值，不是完成保证。
2. **新版本：** root 为 `k_read1_20261102_full_v2`，条目为 `k_read1_fv2up`/`k_read1_fv2rd`，和旧条目不冲突。BUNDLES_V3 与已审源码不变；remote v1 的 SHA `9b715059…` 没变。
3. **certificate：** `full_v2_certificate.json` 的 307 个父日志的网格数，和我此前独立生成的 certificate 完全一致（总计 167,476），并且被 plan 固定。runner 和 gate 都强制调用验收器。网格本身的问题见 B1。
4. **exit 语义：** 缺行时 exit 3 优先；只有网格不符时 exit 4。两者同时出现时，runner 返回 3，但 `D2_CERTIFICATE_ACCEPTANCE.json` 仍会写出不符记录，gate 在 record-result 时重新核对，所以不会被忽略。
5. **测试路由：** 测试条目写到 `test-evidence/KR1`。真实的 `KR1` 里原有的合成目录没动（62 个）。
6. **测试：** `python -I -B test_k_read1_execution_v2.py`，10/10 OK，exit 0。
7. **旧门禁：** diff 显示只改了 FILES、certificate pin、测试路由、验收器调用和 exit 4。其余门禁都和 v1 相同。
8. **窗口：** 远端 6,360 s，SSH 6,390 s，有效期和共存窗口至少 6,660 s，建议留 120 分钟。只对 runner 申请提权。
9. **边界：** 真实 policy 为 `046f3c25…`，没有 full_v2 条目。reader、8 个模块、合同、预注册、K 规则和统计方法都没变。

## 审查者

Claude Opus 5.5（`claude-opus-5-5`），Anthropic，cross-family，会话不是 fresh。

**实际运行：** v2 测试 10/10；我自己的走查 `r194.py`（真实 certificate、真实试跑报告、验收器 CLI exit 4），以及用 filter v3 `_nearest_grid` 做的映射验证。全程只读了本地已存元数据和已回传的试跑报告。

**没有做：** 没有连接服务器，没有读 DB、数组或排除文件，没有改真实 policy，也没有初始化条目。按三级规则，Codex 可以直接修一轮；修完再判 BLOCK，就停下询问用户。
