# K 前工具 fresh Codex 代码复审

合同：`SF-OBS-BOUNDARY-20261026-v1`  
结论：**PASS / same-family provisional / 不授权真实执行或 K 冻结**。

## 身份与范围

- 审查者：native Codex agent `/root/k_prep_code_review`。
- 审查者模型：宿主未返回精确 served model；已知为 OpenAI GPT-6/Codex 家族。
- 相对本包 Codex 执行者：同家族，故仅为 provisional，不是 Claude 跨家族验收。
- fresh：是，使用 `fork_turns=none` 的新上下文。
- 方式：只读静态复审；审查者未执行测试、未改文件、未读真实/mini 数据、数组或排除产物。

## Blocking

无。复审过程中发现并关闭：

1. 缺 `ego_pose_token` 为 NULL 时原实现不能逐项报告；已显式输出 null token。
2. 新 K boundary 原先把未放在新目录的旧 math/select 当作同目录文件；已改为绝对路径、固定 SHA、授权绑定。
3. filter v4 和 K math/select 原先存在从缓存字节码而非已核验源码执行的可能；已改为对已核验源码字节 `compile/exec`，执行后再核验。
4. bridge 自身时间字段未形成独立硬监督；已删除误导字段，统一由 K bounded child/合成入口 deadline 控制，并在 timeline/A 行遍历中检查。
5. 固定依赖执行正向测试原先未加 shell 资源包装；已补 `timeout`、CPU 和虚拟内存上限。

## Non-blocking 清单

1. 逐 anchor 比较器的 `parents_by_role` 是输入 inventory 声明的范围，不证明上游逐行完整；真实验收须把 inventory 与获批来源记录核对。两个同范围的空 inventory 仍可能得到 `MATCH`。
2. 本地 shell 覆盖真实过滤 hook 和固定 K 依赖 loader，但没有执行生产 `k_gate`；因为真实 `input_only_K` policy 条目按用户要求未初始化，生产 gate 结论仍是静态复审。
3. batch-source guard 核验 `batch_sources` 字节 SHA，并检查 spec 提供的父日志与时间；未来真实请求验收必须把这些 spec 值绑定到实际 batch 与 policy。

## 已确认的正向事实

- 缺行工具以 SQLite `mode=ro&immutable=1` 和 `query_only` 打开库；悬空与 NULL token 都逐项列出，发现时 exit 3。
- anchor 工具只支持 D0/V0，逐 grid 比较缺项、anchor 时间、eligibility 和 reason，不自行定义“差异明显”。
- 排除统计器拒绝 A，只输出按角色、原因和父日志的计数，不输出 anchor 或原始排除行。
- `formal_k_run_v5.py` 在 `select_k` 前把真实 reviewed filter 放到 A stream；K 科学规则与 fixed selector 不改。
- K boundary 要求清零的缺行报告及获批 scope、冻结 D0/V0 全父日志比较、差异继续决定、精确请求授权；不写或初始化 policy。
- shell 动作有 wall/CPU/memory 上限并核对真实非零退出码。
- batch guard 固定用户给出的 SHA、拒绝 D0 `2021.05.14.00.01.18_veh-30`，并要求 timezone-aware `policy_expires_at >= cutoff + 3000s`。
