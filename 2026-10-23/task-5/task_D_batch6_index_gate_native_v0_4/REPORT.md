# 本机隔离外壳接合 v0.4

本轮只做本机实现、合成夹具与静态核验。没有 SSH、部署、调度器启动、服务器测试、生产账本写入或 HELD 操作。没有修改 C/E 转换、预处理、账本或授权代码。没有生成生产批准。

## 实际完成

- 角色分类在 SQLite 打开前完成。AUTHORITY / WORKING_COPY 仍用 `mode=ro`、`query_only`、`BEGIN`，包含 WAL 中的已提交记录；退出的服务不导致承诺消失。
- SNAPSHOT / MUTATION_FIXTURE / NON_CAPACITY_CONTROL 不再在预算采集时建立 SQLite 连接，改核已登记主文件 SHA。原业务记录摘要与主文件 SHA 明确区分；没有登记主文件 SHA 的项拒绝，未按零计入后继续。
- 原 CL51b backup / integrity / no-sidecar 记录、成功回执及原 request 已形成现有证据链。候选的外层 snapshot 和 registry 2–6 五条 request 全部绑定同一新 attempt-local 路径与原完整 SHA。request → record → registry → C plan → admission/request 的哈希已重新计算。registry 明确为当前 ISOLATION 整理夹具，不是历史新 PASS 或生产批准。
- 实际主文件没有本机副本，因而本轮没有复制真实 CL51b SQLite，也没有观察其当前 sidecar。准备的复制函数只读精确主文件、复制前后核 SHA，原 sidecar 原样保留；本机合成夹具已验证这一行为。新复制不声称修复历史。
- 四硬闸集中在 `shared_budget.evaluate()`。部署 stdin 外壳在 `write_deployment()` 回调前调用完整采集与四闸；控制器预占前调用同一计算。没有在本轮调用部署外壳。
- 元数据/包/日志/runtime/SQLite 包络仍为 268,435,456 B；已落盘的本次非产物包络占用从剩余 future 中扣除，因为它已计入 df。新 index 最大预占 134,217,728 B，E 逻辑上限 967,901,184 B、预占 967,966,720 B。静态总承诺 1,370,619,904 B，整体上限 4,294,967,296 B；这不是当前服务器空间或预算通过证明。
- 补入旧 v0.3 已实际产生的测试账本和 source 副本两项。有效 inventory 为 69 项；其来源是已有本机 config、launch、test_ledger_final 和 FINAL 记录，不是新服务器查询。

## 本机验证

`tests_run/RESULT.json`：32/32 用例符合预期，测试进程 exit 0。外部 RPC / SDK / H5 未执行。

1. 冻结预算读取前后主文件及目录文件列表不变，实际 SQLite 读取调用列表不含冻结项。
2. 使用未修改的 C `published_revalidation.original_commit()` 连续调用两次成功；不是替身返回 PASS。
3. 活账本持有未 checkpoint 的 WAL 提交时，主文件 SHA 不变而新读取看见提交后的 actual 值；未使用 immutable。
4. 五条 registry 的旧路径或错误 SHA 各自拒绝；外层旧绑定、plan SHA 错误拒绝。
5. 四预算负例在部署边界回调前拒绝，调用数 0；正例实际调用边界桩一次，参数记录在原始结果中。等于 4 TB 的边界按原规则通过。
6. 未知路径、缺表权威账本、缺冻结字节绑定、重复 authority、继承行变化均拒绝；退出服务承诺仍计入。
7. C/E 源码和冻结输入的实际完整 SHA 核验通过。

`tests_final/RESULT.json`：最终有效 inventory/包清单接线再次核验；合成源的 WAL/SHM 原样保留，精确复制主文件后由实际 C original_commit 连续读取两次，目标不出现 sidecar。最终 62 个包文件 SHA 一致。该测试进程 exit 0。

部署回调是桩；这些结果不等于原生服务器 C index → E H5 验收，更不等于生产恢复验收。

## 当前明确缺项

`delivery/MISSING_BINDINGS_EFFECTIVE.json` 列出 37 个精确路径。现有 inventory 为它们登记的是 canonical 业务内容摘要，没有可直接核验的 SQLite 主文件完整 SHA。只从既有 audit/provenance/receipt 能机械取得的字节绑定已填入；没有以业务摘要冒充文件摘要，也没有新开 SQLite 来补算。有效 inventory 在任何 SQLite reader 调用前拒绝这 37 项，原始错误已保存。

这份候选仍不可执行：`execution_authorized=false` / `production_authorized=false`。此外，本轮没有取得新鲜服务器 df、全局实际未写承诺、真实 source 主文件/sidecar状态，也没有运行 C 对迁移 registry 的新鲜场景树重验证、index 写入、E 预处理/H5/checker及真实收尾。

## 整体静态绑定边界

`delivery/STATIC_BINDING_GRAPH.json` 按 10 个接点列出生产者、消费者、路径、完整 SHA 和运行期生成项。C plan SHA 与 C admission/manifest 同源。E runtime 是由同次 VALIDATED_INDEX 产品绑定派生的独立运行计划，其回执按 E runtime SHA 核验；没有冒称它与 C plan 是同一内容哈希。

冻结样本文件内实际期望为 859 个训练三元组、21 个 ego 训练目标、24 个场景 sdc 映射。它们只是期望，不是本轮实际门控结果。新索引产品路径/hash 必须来自 VALIDATED_INDEX；原场景只从固定 source_manifest/source_root 读取，不扫描旧半成品替代。

原 CL51b 213 场景的历史来源限制、原 FAIL/PASS 范围和两笔生产 HELD 均未改变。没有接受任何生产风险或作放行裁定。

## 文件与复核

原包未变核验：`delivery/ORIGINAL_UNCHANGED.json`；完整最终复核与最终 diff 见 `delivery/FINAL_STATIC_VERIFICATION.json`、`delivery/FINAL_WRAPPER.diff`。原始本机 stdout/stderr/OS exit 均保留。`build_local.py` 是初始机械生成步骤；`finish_local.py` 是已有 v0.3 后续对象证据补入步骤；最终消费者采用 `BUDGET_INVENTORY_EFFECTIVE.json`，不是初始 inventory。

本轮没有拒绝待审批或执行结果不确定的服务器动作，因为没有发起服务器动作。唯一补丁格式错误未执行，随后修正同一本机补丁，未改变范围。
