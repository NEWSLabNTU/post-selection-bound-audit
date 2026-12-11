# d0b04 正式本地验收器尝试记录 v1

## 范围

本记录只描述已复审的 `validate_full_batch_acceptance_v3.py` 的两次 fail-closed 本地调用。没有连接服务器、打开数值数组、运行 loader、修改运行证据或修改验收器。

- validator SHA-256：`b7201c1b93a5fd1e8d95bdce96a6735f3b9b49b616b840f54015e745acbff49b`。
- 机械装配器：`prepare_d0b04_acceptance_evidence_v1.py`，SHA-256 `beea77d75fcbd84896bb43efec4d592a86b2556f4357de07e5cd1d7f7d118909`。
- acceptance spec：`D0B04_FULL_BATCH_ACCEPTANCE_SPEC_V1.json`，SHA-256 `1b79a3f9e2b4683bf3a613017c20632fbffe1e49368b326c60b19bab5056bc34`。
- derived plan spec：`D0B04_ACCEPTANCE_LEDGER_PLAN_SPEC_V1.json`，SHA-256 `053f4b128dcdec1b98af4922ed6012e2d809ef1c4169a7d3fa09cb6e837be0e7`。
- worker-chain check：`D0B04_WORKER_CHAIN_CHECK_V1.json`，SHA-256 `136dafd86c1ffee217401e68fa0130982c5387caf5206c7efffce4da113dd37d`，12/12 CUDA 单一空值链通过。

## 尝试 1

- 使用相对路径传入 acceptance spec，固定 SHA 不变。
- exit code：`2`。
- stderr：`REFUSED: acceptance spec pin differs`。
- 验收输出：未生成。
- 判断：调用层路径身份不一致；fail-closed 生效。未把本次当作验收结果，也未修改证据。

## 尝试 2

- 改用 acceptance spec 的绝对路径，其他输入不变。
- exit code：`2`。
- stderr：`REFUSED: batch parent list differs`。
- 验收输出：未生成。
- 判断：这是结构性兼容问题，不是 d0b04 工程数据失败：
  - 固定的 `formal_full_batch_ledger_plan_v1.py` 在第 161–164 行要求每个 batch 的 `parents == sorted(parents)`；
  - 固定的 `validate_full_batch_acceptance_v2.py`（由 v3 复用）在第 503–509、529–530、548–549 行又要求 plan 顺序、accepted 顺序、batch summary 顺序和 runtime jobs 顺序完全一致；
  - d0b04 的不可变 runtime 顺序按四城成组，不是父日志字符串的字典序。

因此，保持真实 runtime 证据不变时，现有固定 plan tool 与固定 acceptance validator 的顺序约束不能同时满足。强行重排派生 plan 会在 runtime-plan/summary/accepted-order 核对处失败；重排真实运行证据或修改固定工具都超出当前授权。

## 止损

- 没有第 3 次尝试。
- 没有改验收器、plan tool、runtime plan、batch summary、账本或父日志顺序。
- 没有执行 `record-result PASS`。
- 正式验收状态：`BLOCKED_BY_REVIEWED_VALIDATOR_ORDERING_INCOMPATIBILITY`；等待用户决定是否授权仅本地修订及跨模型复审。

