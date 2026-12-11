# POST_20261102 K 前工具交付报告

合同：`SF-OBS-BOUNDARY-20261026-v1`  
状态：`LOCAL_SYNTHETIC_PASS / FRESH_CODEX_PROVISIONAL_PASS / PENDING_CLAUDE / REAL_K_LOCKED`  
目录：`POST_20261102_K_PREP_TOOLS_V1`。

## 1. 离“真实 K 可运行”还差什么

按当前文件和授权，真实 K **仍不可运行**。缺项按顺序是：

1. **真实输入与权限未齐。** `execution_policy.json` 没有 `input_only_K` 条目，`formal_test_unlock=false`，正式预算仍为空。本轮按要求没有改或初始化 policy。
2. **D0/A 输入尚未成为完整 K 请求。** 用户说明主线仍在准备 a0b02、d0b05；本轮没有读取另一主线文件，不能把当前 D0/A 说成已完成。真实 K 需要完整、冻结角色一致、SHA 固定的 D0 与过滤前 A input manifest。
3. **缺 `ego_pose` 真实计数未执行。** 新工具已经能以只读 SQLite 方式逐项列出悬空 token 和 NULL token；未来动作仍须由用户确定精确 D0/V0/A parent scope、逐项批准并运行。结果非 0 时工具 exit 3，必须回来询问用户。
4. **D0/V0 逐 anchor 比较未执行。** 比较器已实现，但它消费 normalized metadata inventory；本轮禁止读数组/排除文件/另一主线，所以没有生成真实 inventory。未来须先以获批来源生成并核对完整 inventory，再比较 lidar 代理与完整时间规则；差异是否“明显”不由工具判断。
5. **真实 A filter binding 未生成。** 仍需把真实 A input manifest SHA、冻结 45 个 A parent、reviewed filter v4、matching rule 和完整 timeline 文件 SHA 写入 exact binding。
6. **生产包未上传、Claude 跨家族复审未完成。** fresh Codex 只给同家族 provisional PASS；本报告附的是一次 Claude 审查请求，不是 Claude 结论。
7. **生产 `k_gate` 未运行。** 这是有意的：真实 policy 条目不允许初始化。本地只验证真实 filter hook、固定 math/select 源码 loader、资源边界和故障路径。
8. **actual K 仍须用户冻结。** 即使真实选择成功，输出仍是 `SELECTED_PENDING_USER_FREEZE`；不能自动冻结 K，也不能据此启动 A4 或训练。

## 2. 旧件核对与范围出入

### K 既有决定

保持不变：

- 每个父 cell 内用 seeds 0–4 的 10 对 ARI，父 cell 等权平均，阈值 0.8。
- k-means 上限 1000 轮，相邻轮标签完全相同才收敛；不收敛不重试。
- 父 cell 记录数和不同特征行数都必须严格大于 K。
- 固定 seed0 中心用于 A 占用；90% cell 的 A 占用至少 30；最大通过，最小候选 fallback，最小候选无效则停止。
- A 的 K 占用先用已存 lidar 时间线代理；K 后按完整时间规则筛 Y_A，K 不重选。
- K 前必须做 D0/V0 逐 anchor 比较和真实缺行计数。

### 与点名文件的版本差异

用户点名的 `formal_a_lidar_filter_v2.py` SHA 为
`3883a95872d4e5305e77e701c663afecdbed520b8a21b856d2f29e68f75d0344`。
它用不带末尾 LF 的 compact JSON 生成 record_id；正式 extractor/loader 的身份字节末尾有一个 LF。旧包随后以 v3 修正，v4 用精确 SHA 隔离加载 v3：

- filter v3：`60176898a25ed18424e415ba15296df3656aa17237bb0038618b67fb8d5799c1`
- filter v4：`995c3f95510294debf3b82e6eb916fef0c9357b5acbb58ec40fd41f573c62be3`

所以本轮审计读取 v2，但 K 接线绑定 reviewed v4；退回 v2 会重新引入身份不一致。

### 旧准备包的实际状态

`POST_20261101_K_A4_LOCAL_PREP` 的 adapter v2 已获 Claude Opus 5.5 非 fresh 跨家族 PASS，但其报告明确写着：

- 未接 `formal_k_run_v4.py`；
- 未做缺行真实计数；
- 未做逐 anchor 比较；
- 真实 K 继续锁定。

本轮没有改旧文件，只在新目录新建 v5/bridge v3。

### 本轮任务边界解释

- “只读”落实为所有真实/未来数据输入只读；三个统计/核对 CLI 只向 stdout 输出。K 继承旧入口语义，只在未来获批的全新 output 目录写候选与 completion，不改输入。
- A 排除内容明确不支持；是否读取继续由用户决定。
- 2026-11-02 新三级决定没有覆盖本任务原先“不碰 tracker”的明确限制，因此本轮只在报告中记录，不改 tracker、AMENDMENT 或 policy。
- K 规则和过滤属于三级，继续逐项批准与独立复审；batch-source guard 属于二级，随本包一次交 Claude 审。

## 3. 已实现工具

1. `formal_missing_ego_pose_count_v1.py`
   - SQLite `mode=ro&immutable=1`、`query_only`；
   - 核对表结构、父日志身份、文件 size/mtime；
   - 悬空和 NULL `ego_pose_token` 都逐项输出；
   - 非 0 计数 exit 3；格式、身份、资源失败 exit 2；
   - 绑定精确 role/parent/shard scope。

2. `formal_anchor_rule_compare_v1.py`
   - 只支持 D0/V0；
   - 对 union grid identity 逐条比较缺项、anchor timestamp、eligibility、reason；
   - 合法差异报告 exit 0，不自行定义 materiality；
   - 输出 `parents_by_role`，但真实验收仍须独立证明 inventory 行完整。

3. `formal_exclusion_reason_counts_v1.py`
   - 只支持 D0/V0；
   - 输出按 role、reason、parent 的计数；
   - 不输出 anchor、路径、原始排除行；
   - A spec exit 2。

4. `formal_k_boundary_v5.py`、`formal_k_filter_bridge_v3.py`、`formal_k_run_v5.py`
   - reviewed filter v4 真正位于 A stream 和 `select_k` 之间；
   - mixed timeline 先按 recording_id 选冻结 A，再验证 A body；
   - filter v4、K math/select 都从已核验源码字节 `compile/exec`，不依赖 pyc；
   - production boundary 要求缺行 CLEAR、获批 scope、冻结 D0/V0 全 parent 比较、差异继续决定和精确 request/policy；
   - K 科学规则未改，实际 K 不自动冻结。

5. `formal_batch_source_guard_v1.py`
   - production 硬编码 `batch_sources` SHA
     `e0a8c6af1cdb943b5a82766f1b711731524da9f09b56d554dbaf92b344e461fd`；
   - D0 拒绝 `2021.05.14.00.01.18_veh-30`；
   - 要求 timezone-aware `policy_expires_at >= cutoff + 3000s`；
   - 任一失败 exit 2；
   - 本轮没有读取 a0b02/d0b05 或 batch_sources 原件，production 正向留给另一主线获批动作。

每个动作的文件 SHA、输入、退出语义与打包边界见 `SERVER_ACTION_PACKAGING_V1.md`。

## 4. 合成测试

最终证据：`LOCAL_SYNTHETIC_TEST_ATTEMPT4/summary.json`  
SHA-256：`fe41124db451bbb16ca697ab05dd7d50fe1752bb233d47a154980fcafef47c76`。

两条真实 shell 链均 exit 0、stderr 空：

- `run_synthetic_positive_v1.sh`：stdout SHA
  `3eb078041de637dc39241081ef43da06535a93f6125269d4a38bf794ac827905`；
- `run_synthetic_fault_injection_v1.sh`：stdout SHA
  `d82da0835e3aa30555c2c80f0eed3dac6287228988846c0f8bd662e6c1e69843`。

覆盖：

- 缺行 0 正向；
- 悬空 token + NULL token 两项完整列出且 exit 3；
- spec SHA 错误；
- anchor/exclusion 的 A role 越界；
- duplicate parent/grid、timeline SHA 篡改；
- lidar-vs-full 一致与合法差异两种报告；
- exact K math/select 源码 loader；
- batch guard synthetic 正向，以及 production 固定 SHA 失败、D0 禁止 parent、expiry 少 1 秒三个负例。

所有 wrapper 有 wall/CPU/virtual-memory 上限；Python 内有字节、行数、文件数、输出与 deadline 上限。不自动重试、不自动清理、不放宽门槛。

历史失败保留在 `LOCAL_TEST_FAILURE_NOTE_20261102.md`；ATTEMPT1–3 原目录也保留，最终代码以 ATTEMPT4 为准。

## 5. 复审

fresh Codex 只读复审：`SAME_FAMILY_CODE_REVIEW_20261102.md`。

- 结论：PASS，0 blocking。
- 身份：native Codex agent `/root/k_prep_code_review`；宿主未返回精确 served model；OpenAI GPT-6/Codex 家族。
- fresh：是。
- 相对作者：same-family provisional。
- 审查者未执行测试、未改文件、未读数据。

保留的 non-blocking：

1. 真实 anchor inventory 需要来源完整性核对；
2. `k_gate` 因禁止初始化 policy 未做动态测试；
3. batch guard spec 的 parents/time 必须在未来验收时绑定实际 batch/policy。

Claude 请求已生成但未调用外部 API；在 Claude PASS 且 blocking 关闭前，二级生产工具与三级 K/filter 都不解锁。

## 6. 未发生

- 未连接服务器、未读取真实 DB/地图/mini/既有数组/既有排除文件；
- 未读取 a0b02、d0b05 或另一主线原件；
- 未使用 GPU、未运行 K/A4/训练；
- 未改 `execution_policy.json`、tracker、AMENDMENT、合同、预注册或旧复审文件；
- 未触碰 `SCALEOUT_BATCHES_20261031`；
- 未上传、未推送、未调用付费外部 reviewer；
- 未初始化真实 action/policy 条目。

