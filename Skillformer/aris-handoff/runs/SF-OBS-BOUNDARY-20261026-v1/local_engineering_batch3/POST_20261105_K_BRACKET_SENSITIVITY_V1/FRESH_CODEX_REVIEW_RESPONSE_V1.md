# Fresh Codex review response V1

**VERDICT: BLOCK**  
**scope_complete: yes**（限请求白名单的本地实现及证据审查）  
**blocking_count: 2**

审查者：fresh native Codex 子代理 `/root/k_bracket_sensitivity_review`，OpenAI GPT-6 模型家族；实际 served model/effort 无独立回执，记 unknown。未参与本实现。结论仅为 **same-family provisional**，不是跨家族验收。

## Blocking

1. **P1：无效候选会使整个诊断抛错，破坏原 fallback 和结构化 STOP 路径。**  
   `formal_k_bracket_v1.py` 在 D0 candidate 无效时跳过该父 cell 的 occupancy，但随后无条件调用 `_occupancy_audit` 并要求占用条目数等于全部 planned cells。因此任何候选、任何父 cell 无效都会抛出 `occupancy cell count differs`，包括不被选择的较大候选。原 `select_level` 可以记录无效候选并继续选择有效候选或最小候选退路；新包装不能保留这些行为，最小候选无效时也到不了宣称的 `STOP_REQUIRES_USER`。此外，blocked primary 分支没有 `actual_K_frozen`，而 runner 强制该键存在且为 False，须一起核验。需要保留无效原因，对无法定义的占用明确标 unavailable；补“有效最小候选＋无效较大候选”和“最小候选无效”的算法及真实 worker→返回验收测试。不要把未拟合 cell 伪造为已计算的零占用。

2. **P2：17,620 与旧约 17,501 的来源问题尚未关闭。**  
   当前 `reason_counts.json` 的 45 个唯一 A parent 记录数确实合计 17,620；SHA `bbc775e6…c645` 与 aggregate source pin 一致。可是交付报告和 AMENDMENT 只是断言旧值来自“未复审分段规划近似”，没有提供旧脚本、输出、输入边界的路径/SHA或可核验差额解释。把旧值降为非权威量解决了新实现的人口定义，没有证明旧数来源，也没有完成 review216 要求的 reconciliation。所需额外证据可全部只读：旧脚本及输出的固定路径/SHA、17,245 与约 256 的计算口径及父日志/边界输入身份，以及与当前 45-parent 统计的口径对照。若旧集合无法重建，应明确记录无法逐行核对及原因，不能宣称约 119 条差额已查清。无需为此读取真实数组。

## 已确认的实现性质

- 注册 primary 的正常路径与原 `select_k v3` 等价：特征按 record ID 排序，D0 normalizer、候选、seeds、ARI、30/90% 和选择顺序保持原逻辑。诊断不回写 primary。
- 诊断两个人口在每个 candidate/parent 下共用同一次 `parent_candidate` 的 seed0 centers；完整 A 与 proxy 来自同一 `iter_parents('A')` 流。首次所选 K 分歧后不继续诊断下层。
- 正常返回路径的 GO 条件和 `actual_K_frozen=false` 清晰；runner 检查 worker、completion、selection、primary、diagnostic 的冻结标志。未发现本次代码直接冻结 K 或开启 A4 的路径。
- worker 可见新增路径仍只消费 D0/A inputs 与固定 A lidar timeline；原依赖 SHA 保留，没有新增 DB、B、targets、exclusions 或 GPU 读取入口。
- common/gate/runner 的计划、上传闭包、模块 SHA、一次性目录、先 close 后 `record-result`、回传哈希和冻结标志拒绝链可见且相互绑定。原固定 boundary/run/input-stream 的内部语义属于既有依赖，本次未越过白名单重审。

## Non-blocking / 测试边界

- reviewer 以 Python 3.9 `-I -B` 只读调用了现有三个算法测试函数，均通过：primary 字节等价与 GO、29/30 分歧 STOP、missing-pose STOP。未调用写文件的 `main()`，未覆盖已有证据。
- 交付报告所列六个实现文件、测试入口和三份测试结果及 worker report 的 SHA 均匹配。
- worker/chain 测试证据仅为合成结果。chain 测试在 SSH `Popen` 抛出替身异常，之后人工构造 remote envelope 和 SUMMARY 再测试验收；它证明真实 gate/runner 可到 SSH 调用边界及返回校验，但没有执行 remote controller、真实 transport completion、压力等待或远端资源限制。
- missing-pose 算法测试向 `_diagnostic` 直接传入 1；真实 worker 实际传入常量 0，依赖固定 `k_gate` 的前置验证。本包未证明“真实非零报告经 worker 链产生 STOP”，也未提供真实 missing-pose 报告供此次核验。
- runner 当前信任已固定 worker 输出的 GO/STOP 字段，没有独立重算三层 K 相同等语义条件；可补自洽性检查和 STOP 返回链测试，但当前没有发现冻结逃逸。

本轮未修改文件、未连接服务器、未读取真实数组、未冻结 K。BLOCK 不授权自动修复、真实执行或新增复审轮次。
