# EXPERIMENT_CODE_REVIEW

日期：2026-10-26。范围仅为 P0 只读采集工具 `../tools/capture_p0_preflight.py`；没有审查或授权 S1–S9 实验实现。

## Reviewer route

- backend: `codex`
- transport: native fresh agent
- route source: host default
- requested model: `gpt-6-astra`
- requested effort: `ultra`
- reviewer task: `/root/p0_capture_review`
- actual served model identity: unavailable to reviewer
- family/acceptance: same-family provisional

## Raw findings and resolution record

第一轮阻断项：输出路径没有禁止落在被检查的源码/数据目录内；Git 只读命令没有显式关闭 optional locks。已增加输出隔离门禁、`GIT_OPTIONAL_LOCKS=0` 和 `sys.dont_write_bytecode`。

第二轮阻断项：nuPlan split DB 的两个范围后缀解析不正确；历史账本遗漏“整个 265 行 cache 已反序列化、不可再作未观察 B”；Git diff 没有禁用 textconv；执行需真实 300 秒外层限时。已修正双后缀解析并标为 filename-only/unverified，保留 cache path/hash/exposure policy，加入 `--no-textconv`，实际执行使用 `timeout --signal=TERM --kill-after=10s 300s`。

第三轮阻断项：未跟踪文件可在其单独哈希后继续改变，而 Git 仍显示相同 `??` 路径。已为每个条目保存 device/inode/mode/size/mtime/ctime，并在全部哈希与 Git 前后检查结束时逐项复核；变化即整次失败。

非阻断加固：mode 纳入 tree digest；JSON 用 ASCII escaping 兼容非 UTF-8 文件名的 surrogate；unmerged index 与 gitlink/submodule 明确拒绝；19 项本次资产在运行后以 `lstat` 验证均为普通非 symlink 文件。

## Final reviewer response

> Addendum: re-read current file, SHA-256 `e764ad14dbd699e800a3caf6b02268d95d7c1aa407aa2a13adbc096ad9642c30`.
>
> The three incremental changes introduce no blocking issue: ASCII-safe JSON serialization, permission bits in the digest, and explicit rejection of unmerged entries/gitlinks are correctly implemented.
>
> **GO remains valid for bounded local P0 capture under the external 300-second timeout.** Prior remaining non-blocking findings and formal-experiment restrictions are unchanged. Static review only; no edits or external capture performed.

该 GO 只允许生成本地 P0 账本，不表示 provenance 已合格，不解锁正式训练或 B。

## 实验室探针安全复审

日期：2026-10-26。reviewer route：Codex native fresh agent；任务 `/root/lab_probe_safety_review`；requested model `gpt-6-astra`、effort `xhigh`；实际 served model identity 未返回；same-family provisional。

最终 verdict：`NO-GO for reuse of current remote probes / GO-WITH-NITS for local-only planning`。reviewer 只读本地文件，没有联网、执行探针或修改文件。

阻断项：旧 server probe 的重复 `find/sort` 没有严格 I/O 界限且 `sort` 可能产生临时文件；Python 启动未显式 `-I -S -B`；manifest probe 在检查大小前已 `read_bytes()`；shell 与 integrity probe 未在所有失败条件下可靠非零退出。它们不允许再次远端执行。

处理：六份已执行源码已经字节级归档到 `../audit/executed-probes/20261026/` 并记录 SHA256，工具路径中的入口全部立即失败。执行政策改为硬门禁：任何 DB/schema、cache、安装、部署、复制/解压、后台进程、重扫描或 GPU 动作均须事前明确获批。报告已把“签名 CSV”改为“hash-matched CSV”，并限定 DB 核验只覆盖路径/大小，不能证明 DB 字节或语义身份；“干净池”改为“排除已知暴露后的候选池”。

完整 prompt/response：`reviews/lab_probe_safety_review_prompt.txt` 与 `reviews/lab_probe_safety_review_response.md`。

## Schema-only 替代探针复审

日期：2026-10-26。reviewer route：Codex native fresh agent；任务 `/root/schema_probe_v2_review`；requested model `gpt-6-astra`、effort `ultra`；实际 served model identity 未返回；same-family provisional。审查仅使用本地文件和内存 SQLite 反例/正例，没有 SSH、网络、真实 nuPlan DB 或 reviewer 文件修改。

第一轮 verdict 为 `NO-GO`：table-valued `pragma_table_xinfo(?)` 对 FTS5 可触发影子表行读取，且对象/输出无界、ancestor symlink、immutable 并发前提和精确登记成员证据均未充分处理。实现随后改为先拒绝全部 view/virtual/非普通表，再在严格 authorizer 下调用 direct `PRAGMA main.table_xinfo(...)`；同时加入显式大小/数量/时间上限、全路径 symlink 拒绝、sidecar 与 DB 前后身份检查，并在开 DB 前用固定 SHA-256 的 registration CSV 绑定精确路径、大小和角色排除。

最终 verdict：`GO-WITH-NITS for presenting the exact command to user approval; remote execution remains unauthorized`。11 项本地测试通过。最终绑定 SHA-256：probe `d7ec0fd6d1025057b49c70e9d1c0e860ab17c4553a1cf006695a1b750f1754fe`；tests `d38f38e37e416ab0e06a97329c3101a03f1aca6322e6aa4b67a9241b63b9cbfc`；contract `6efc4700da398d0daad489de8cccc1276450028e5a79c59c63baa9bf3b2ad7cc`。

完整 prompt/response：`reviews/schema_probe_v2_review_prompt.txt` 与 `reviews/schema_probe_v2_review_response.md`。该 verdict 不授权远端执行；仍须用户确认目标提取 DB 没有并发写入者并明确批准合同中的唯一命令。

## S6 本地工程训练入口复审

日期：2026-10-27。reviewer route：Codex native fresh agent；任务 `/root/s6_patch_gate`；requested model `gpt-6-astra`、effort `ultra`；实际 served model identity 未返回；same-family provisional。范围仅为 `implementation/s6_training/`，没有读取 nuPlan/cache、运行 GPU 或访问服务器。

第一轮 verdict 为 `BLOCK`：native 入口没有真正落实 300 秒进程上限；异常会遗留 `RUNNING` 状态；所有 arm 同时注册两种 head，导致未用参数进入优化器，且 raw arm 仍会构造并加载 codec。修复后，全进程增加内部 POSIX alarm 与外部 timeout，单臂异常写 `FAILED` 后重新抛出；模型只注册当前 head，raw 不再实例化 Decoder/VAE；同时统一配对 seed、分离合成 D0/V0，并写入 runtime metadata。

最终 verdict：`PASS`，仅清除本地工程 patch gate。Windows 与 WSL 均为 11/11 测试通过；真实 Wayformer 组件 CPU 合成 sanity 完成 9/9 arm。raw checkpoints 不含 latent/codec，六个 latent arm 的 VAE 与原始 checkpoint 逐 tensor 一致。完整 trace：`../../.aris/traces/experiment-bridge/2026-10-26_run01/014-s6-patch-gate.response.md` 与 `015-s6-rereview.response.md`。正式 D0/V0、预算、provenance 和 B 仍未解锁。

## S5/S7/S8 工程实现与 S6 formal 门禁复审

日期：2026-10-27。reviewer route：Claude Code fresh general-purpose subagent。Codex native reviewer 在本宿主不可用，因此按 ARIS Phase 2.5 清单手工执行，prompt 原文见 trace 016。reviewer 自报身份为 `claude-opus-5-5`，executor 也是 `claude-opus-5-5`，属于 **same-family provisional**。审查范围为 `implementation/s5_cell_scoring/`、`s7_native_projection/`、`s8_report/`、S6 formal 门禁、三个 overlay 以及 `chain_sanity/`。reviewer 没有访问网络、服务器、nuPlan、cache 或 B。

第一轮 verdict 为 `BLOCK`。阻断项 B1：S8 会把零记录单元、零共同记录的配对、空 native 单元以及 `PRECONDITION_BLOCKED` 的 S5 标为 `ENGINEERING_COMPLETE`，空配对也会静默退出跨 seed 汇总。修复后，这些情况都列入 `completeness`，并使报告不完整。

同时修复的非阻断项：
- 共同总体规则标为 unregistered；
- native 投影按 projection codec 分键并封存 codec；
- native 必须来自同一个已评分的 raw run；
- solver 与 Gaussian 控制在循环前统一校验，且不设默认值；
- A 记录重叠检查纳入被排除 cell；
- 对 p−b、p−s、v−u 三个对比都做高低 G 分层；
- p 与 v 必须共用同一个起点池；
- bootstrap 跳过重抽样时显式标出；
- 评分角色限定为 SYNTHETIC/V0；
- S6 formal 模式要求 preregistration 中相关项已登记。

第二轮完整重读 verdict 为 `PASS`。之后的两次 addendum 也都是 `PASS`：一次针对 native 同源 raw run 核对可被绕过的问题、未登记的 native 单元以及 harness 细节；另一次针对 sanity 控制参数改为必填命令行参数。

仍待 G1 处理（非阻断）：G 分位规则登记、冻结共同记录清单、S6 预注册检查收紧为“冻结且相等”。完整 trace：`../../.aris/traces/experiment-bridge/2026-10-27_run02/016`–`019`。该 PASS 只清除本地工程 patch gate，不解锁 G1、正式训练或 B。
