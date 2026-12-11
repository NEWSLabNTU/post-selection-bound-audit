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

## 2026-10-31T16:49:07+08:00 driver v6 / worker v5（ARIS Phase 2.5，经 API）

BLOCK。复审者 gpt-6-astra xhigh，cross-family，作者 Claude Opus 5.5。回复 `.aris/traces/experiment-bridge/2026-10-27_run02/113-driver-v6-worker-v5-aris-config-cross-family.response.md`，SHA `0e4d1d585f2e47196fd47432d89419e9706e218da1a7b21fcbf085573925dc65`。修复尚未开始。前两次 API 复审（111、112）用 gpt-6.1-sol 默认 effort 和作者自拟提示，不算按 ARIS 配置完成。

## 2026-10-31T17:38:04+08:00 driver v7 / worker v6（ARIS Phase 2.5，经 API）

BLOCK，4 项 BLOCKING。复审者 gpt-6-astra xhigh，cross-family，作者 Claude Opus 5.5。回复 `.aris/traces/experiment-bridge/2026-10-27_run02/114-driver-v7-worker-v6-aris-config-cross-family.response.md`，SHA `6cae6e76dd2c2d991ec3fd54151e4bd0e5f2d369762dcf4634b1586523f1f6aa`。修复尚未开始。

## 2026-10-31T18:02:34+08:00 driver v8 / worker v7 / supervisor v6（ARIS Phase 2.5，经 API）

BLOCK，3 项 BLOCKING。复审者 gpt-6-astra xhigh，cross-family，作者 Claude Opus 5.5。回复 `.aris/traces/experiment-bridge/2026-10-27_run02/115-driver-v8-worker-v7-aris-config-cross-family.response.md`，SHA `b68a52bc922545ad63bb0c5f8ed51d67e63c7f5e8aa559f966987454298873fa`。修复尚未开始。

## 2026-10-31T18:19:01+08:00 driver v9 / worker v8（ARIS Phase 2.5，经 API）

BLOCK，1 项 BLOCKING。复审者 gpt-6-astra xhigh，cross-family，作者 Claude Opus 5.5。回复 `.aris/traces/experiment-bridge/2026-10-27_run02/116-driver-v9-worker-v8-aris-config-cross-family.response.md`，SHA `55cba216ad7d1bb15bdfe64ef514abbc338c4ed8e8abf9986f2e53cdb6697006`。

## 2026-10-31T18:34:07+08:00 driver v9 / worker v9（ARIS Phase 2.5，经 API）

BLOCK，2 项 BLOCKING。复审者 gpt-6-astra xhigh，cross-family，作者 Claude Opus 5.5。回复 `.aris/traces/experiment-bridge/2026-10-27_run02/117-driver-v9-worker-v9-aris-config-cross-family.response.md`，SHA `06e462901604d2ef4400190bbe4f533133d51bdfbbdfb18060e77f01db395b6a`。修复尚未开始。

## 2026-10-31T18:53:52+08:00 driver v10 / worker v9 / supervisor v7（ARIS Phase 2.5，经 API）

PASS，0 项 BLOCKING，4 项 NON-BLOCKING。复审者 gpt-6-astra xhigh，cross-family，作者 Claude Opus 5.5。回复 `.aris/traces/experiment-bridge/2026-10-27_run02/118-driver-v10-worker-v9-supervisor-v7-aris-config-cross-family.response.md`，SHA `a51f951f255292fc463f359dbdbc173c76cce8da7018b67992fbcbfa4ce8c368`。静态阅读，不授权执行。

## 2026-10-31T19:48:58+08:00 复审 118 后的本地准备（ARIS Phase 2.5，经 API）

BLOCK，4 项 BLOCKING，3 项 NON-BLOCKING。复审者 gpt-6-astra xhigh，cross-family，作者 Claude Opus 5.5。回复 `.aris/traces/experiment-bridge/2026-10-27_run02/119-local-preparation-after-118-aris-config-cross-family.response.md`，SHA `bbd1cd3bf2adce0b0ef7002b30781893e5e3555ef2d541de79f95409504d380c`。静态阅读，不授权执行。B1 gate 与 runner 记录目录不一致；B2 上传总耗时可超 20 分钟窗口；B3 新批次缺 attempt 父目录；B4 gate 先开闸后写 audit。此前同模型验收的 stat 上传和四城记录：记录之间一致，但缺一手材料，未得到完整跨模型确认。

## 2026-10-31T20:42:50+08:00 复审 119 的修复（ARIS Phase 2.5，经 API）

BLOCK，2 项 BLOCKING，3 项 NON-BLOCKING。复审者 gpt-6-astra xhigh，cross-family，作者 Claude Opus 5.5。回复 `.aris/traces/experiment-bridge/2026-10-27_run02/120-fixes-after-119-aris-config-cross-family.response.md`，SHA `f52f171b29bdcbabcd41344a109ed90356f851cb643c5d52ef2ce740cf0ff1e7`。静态阅读，不授权执行。上轮 B1、B3、B4 确认已修复，B2 部分修复。B1 上传的时间推导遗漏 SSH 会话建立阶段和确认到启动的 240 秒，且 SCP 不在终止上界内；B2 共享账号的 SSH 启动链和另一主线 launch 判定未核实。此前九个工程 PASS：未发现数值或身份矛盾，但原生 supervisor 回执和 policy 全文不在本机，不能写成已完整独立确认。

## 2026-10-31T21:47:00+08:00 复审 120 的修复和隔离依据（ARIS Phase 2.5，经 API）

BLOCK，2 项 BLOCKING，2 项 NON-BLOCKING。复审者 gpt-6-astra xhigh，cross-family，作者 Claude Opus 5.5。回复 `.aris/traces/experiment-bridge/2026-10-27_run02/121-fixes-after-120-aris-config-cross-family.response.md`，SHA `6a6cdc7113df12d3527fa4f51c9e8f95d8b1e6c84266ec099a0471887ff2bce4`。静态阅读，不授权执行。B1 supervisor v8 把已释放内存但未成僵尸的收养子进程从 live 删除，可能漏计 I/O 却判成功，这是作者上一轮修复引入的；B2 PAM 和用户管理器的退出边界没有依据。上传的时间上界已确认修复。

## 2026-10-31T22:44:02+08:00 复审 121 的修复和隔离依据（ARIS Phase 2.5，经 API）

BLOCK，1 项 BLOCKING，2 项 NON-BLOCKING。复审者 gpt-6-astra xhigh，cross-family，作者 Claude Opus 5.5。回复 `.aris/traces/experiment-bridge/2026-10-27_run02/122-fixes-after-121-aris-config-cross-family.response.md`，SHA `68eef0dd6ec1db9bbe3122b01dfe72b95c7570c4a231a76a9ceafe06dd1dfff5`。静态阅读，不授权执行。supervisor v9 确认修复上一轮的错误成功路径；材料 C 支持两个长期用户管理器进程不是本线连接新建的。剩余阻塞：连接异常断开时，事后通知不能保证不影响另一主线，需要事前约定或服务器端退出上界。

## 2026-10-31T22:52:45+08:00 事前约定和隔离依据（ARIS Phase 2.5，经 API）

BLOCK，1 项 BLOCKING，2 项 NON-BLOCKING。复审者 gpt-6-astra xhigh，cross-family，作者 Claude Opus 5.5。回复 `.aris/traces/experiment-bridge/2026-10-27_run02/123-hold-agreement-aris-config-cross-family.response.md`，SHA `0cc55196170ac81ecd6aff32522b5ef244344b0a458bc94dc0496c424fec9165`。静态阅读，不授权执行。接受用户选择的事前约定；supervisor v9 仍成立。阻塞：轻量动作的释放条件不能延伸到批量提取，SSH 正常结束不能证明独立的提取进程已退出。这是协议文字的修改。

## 2026-10-31T22:57:27+08:00 轻量动作的工具和占用约定（ARIS Phase 2.5，经 API）

PASS，0 项 BLOCKING，2 项 NON-BLOCKING。复审者 gpt-6-astra xhigh，cross-family，作者 Claude Opus 5.5。回复 `.aris/traces/experiment-bridge/2026-10-27_run02/124-light-actions-and-hold-agreement-aris-config-cross-family.response.md`，SHA `2ca71019d7004506e5b1c77cc32be9752f0cbeccccb1ef2a7440c6c8b5448035`。静态阅读，不授权执行。范围：worker v11、supervisor v9、runner v4、gate v7、批次工具 v2、设计 v12、执行请求 v5、隔离依据 v5（修订 1）。批次请求和 gate 尚未提交，不在 PASS 范围内。非阻塞项：`run_step` 部分 I/O 异常记录不全；压力运行的逐次证据和退出状态不充分。

## 2026-10-31T23:35:36+08:00 校准批次工具和三个轻量动作的记录（ARIS Phase 2.5，经 API）

BLOCK，1 项 BLOCKING，3 项 NON-BLOCKING。复审者 gpt-6-astra xhigh，cross-family，作者 Claude Opus 5.5。回复 `.aris/traces/experiment-bridge/2026-10-27_run02/128-batch-tools-aris-config-cross-family.response.md`，SHA `69c32346e02fa34b9628ac98c91f638c072cd8c20eed2414a522e3862f0dc743`。静态阅读，不授权执行。阻塞：异常后的释放查询按本线路径过滤，会隐藏残留的 sshd。三个轻量动作的跨模型核对：技术结果的工程 PASS 有相应证据支持；批准的时间和后两次的条件不能仅凭记录独立证实；探针不能算独立的访问审计。

## 2026-10-31T23:47:35+08:00 校准批次工具的修复（ARIS Phase 2.5，经 API）

BLOCK，1 项 BLOCKING，3 项 NON-BLOCKING。复审者 gpt-6-astra xhigh，cross-family，作者 Claude Opus 5.5。回复 `.aris/traces/experiment-bridge/2026-10-27_run02/129-batch-tools-fixes-aris-config-cross-family.response.md`，SHA `aa890372702e82c584233a919dd95c1aa8e60808a3cb9c35815eb5bba0a51fff`。静态阅读，不授权执行。旧 sshd 漏检已修。阻塞：释放查询把检查失败或不可读当成没有残留，`ls` 和 `ps` 失败时仍能得到 `RELEASE`。这只涉及批次异常后的释放。主路径的批准、参数、身份传递都确认正确。

## 2026-11-01T00:01:00+08:00 校准批次的释放规则（ARIS Phase 2.5，经 API）

BLOCK，1 项 BLOCKING，1 项 NON-BLOCKING。复审者 gpt-6-astra xhigh，cross-family，作者 Claude Opus 5.5。回复 `.aris/traces/experiment-bridge/2026-10-27_run02/130-batch-release-rule-aris-config-cross-family.response.md`，SHA `1a8fd74e9ea7e4e0771d4b12f58c4f3c826551b2c174977ad9674ee147438673`。静态阅读，不授权执行。工具不再输出释放结论，这部分确认修复。阻塞：异常后的解除条件没有要求核查连接自身正常结束；没有父日志进入 RUNNING 时，上传连接异常也不能按空集合释放。复审说明只需补流程文字。

## 2026-11-01T09:09:36+08:00 校准批次工具和执行请求 v4（ARIS Phase 2.5，经 API）

PASS，0 项 BLOCKING，2 项 NON-BLOCKING。复审者 gpt-6-astra xhigh，cross-family，作者 Claude Opus 5.5。回复 `.aris/traces/experiment-bridge/2026-10-27_run02/131-batch-tools-and-request-v4-aris-config-cross-family.response.md`，SHA `3474a7030d6a40af4c0f84085091cddadc09f9b23bca6b23ec8b7008c832b9d3`。静态阅读，不授权执行。范围：gate v8、batch runner v1、prepare 工具 v1、残留查询工具 v2、执行请求 v4，以及它们依赖的 driver v11、worker v11、supervisor v9、回执 v3。提取器源码未在本包展示。非阻塞项：控制上传回读失败的原因没有写进 SUMMARY；`run_step` 部分异常路径没有 outcome。

## 2026-11-01T09:26:49+08:00 calib01 真实运行记录的核对（ARIS Phase 2.5，经 API）

BLOCK，2 项 BLOCKING，1 项 NON-BLOCKING。复审者 gpt-6-astra xhigh，cross-family，执行者和同模型验收者 Claude Opus 5.5。回复 `.aris/traces/experiment-bridge/2026-10-27_run02/134-calib01-evidence-aris-config-cross-family.response.md`，SHA `47c86aa8900106154b438e9c4dfdfa6c359665aacf261072a65b0c1f59cdb652`。只读记录，不授权执行。上传的 PASS 有直接依据。阻塞针对证据未闭合：包里缺 `worker.stdout.bin` 和提取连接的结束记录；账本 revision 0、1 没有展示，账本的 `plan_sha256` 与批次 plan 不同，没有解释。复审明确说这不是发现了残留、断线或干扰。

## 2026-11-01T09:32:54+08:00 calib01 真实运行记录的复核（ARIS Phase 2.5，经 API）

PASS，0 项 BLOCKING，3 项 NON-BLOCKING。复审者 gpt-6-astra xhigh，cross-family，执行者和同模型验收者 Claude Opus 5.5。回复 `.aris/traces/experiment-bridge/2026-10-27_run02/135-calib01-evidence-recheck-aris-config-cross-family.response.md`，SHA `5ab76957a0c82a3059f45b96d33a0d4ccc5855ea9062f05746bd73763b2711cb`。只读记录，不授权执行。结论：现有材料足以支持 calib01 的工程 PASS 和按请求 v4 正常路径作出的释放判断；提取连接的证据来自本机 SSH 退出码、原始输出和 driver 的生成分支。这也补上了 control-upload 和 batch-extract 同模型验收欠下的跨模型核对。未独立确认：worker、supervisor、提取器和回执的全部实现，服务器 supervisor 原件，提取器 stderr 原文，DB atime 和 sidecar。工程 PASS 不支持 `processor_config` 所有配置均已实现，也不支持科学有效性或全量性能外推。

## 2026-11-01T10:00:20+08:00 calib02 真实运行记录的 fresh Codex 只读核对（ARIS Phase 2.5，本机原生 reviewer）

PASS，0 项 BLOCKING，5 项 NON-BLOCKING。作者、执行者及原验收者为 Claude Opus 5.5；本轮用 `collaboration.spawn_agent`、`fork_turns=none` 启动 fresh native Codex reviewer，请求模型 `gpt-6-astra`、effort `xhigh`。宿主未单独返回 served model 字符串；按项目交接规则第 7 节，Codex 审 Claude 记为 cross-family，并在 trace meta 中保留身份来源限制。完整回复 `.aris/traces/experiment-bridge/2026-10-27_run02/138-calib02-evidence-readonly-cross-family.response.md`，SHA `b6407b08a8e5b6f1613b40d3b315af6a6644333e738c900ea3b00b7a8000de9b`。

结论只支持 calib02 的工程 PASS 和“现有证据满足执行请求 v4 的正常释放条件”，不证明实际占用已经释放，也不证明已恢复另一主线的批准流程。用户本人担保占用而非另一主线确认的偏离已如实记录；一次回复同时批准上传与提取的范围和顺序清楚；较高服务器负载的来源仍未知；提取连接虽无单独 outcome，但本机 SSH returncode、原始输出、握手、回执、账本和 driver 的成功分支足以支持本次判断。

非阻塞项：尾点排除身份仍是推断，不能写成已证明；`verify_calib02.py` 和 `tail_check2.py` 没有把全部计数问题变成非零退出门禁；批准收到时刻不是消息发送时刻；提取连接缺少独立 timeout/transport outcome；实际释放协调状态未明确。reviewer 没有运行这两个脚本，也没有联网、连接服务器、读取数值数组、运行 loader、手动打开历史结果表、修改 policy 或发送 API 包。本判定不授权任何后续动作。

## 2026-11-01 复审 139：A input-only 决定文本

PASS，0 项 BLOCKING，4 项 NON-BLOCKING。被审决定文本由 Claude 提出，
审查者为 fresh Codex，按项目口径记录为跨模型决定文本审查；宿主没有
单独返回精确 served model。response SHA：
4d32d4369f49fc2878da04d7baeb74c9782441af3bec6cb557fae4db2786aeab。

审查确认决定文本一致地区分 A 候选库存、K 的 lidar 代理占用和 K
冻结后的完整 Y_A 筛选。限制：代理 occupancy 不能表述为最终 A 也
满足 90% cell/n_min；数量相同不能证明 anchor 集合相同；正式逐条
比较仍须在 K 冻结前完成，服务器读取另行批准；“差异明显”没有自动
容忍阈值。本 PASS 不授权执行。

## 2026-11-01 复审 140：A lidar filter v1

BLOCK，3 项 BLOCKING，same-model provisional。代码作者与审查者都
是 Codex，不能记为跨模型。response SHA：
a3a6c55fae8f0b5021d759bbecac35decece7e78bd5de53169cb27037a6fd437。

阻断项：

1. 保存的 origin_us 未从 segment bounds 按 probe 规则重算；
2. 同一 parent/grid 可由两个不同实际 anchor 重复计入；
3. 没有要求并重算 probe metadata_check，metadata_verified=false 的
   保存记录可能被接受。

v1 与两轮既有测试证据保留。该判定不自动禁止 A 批次。

## 2026-11-01 复审 141：A lidar filter v2

PASS，0 项 BLOCKING，5 项 NON-BLOCKING，same-model provisional。
代码作者与审查者都为 Codex；宿主未单独返回精确 served model，不能
替代 Claude 跨模型代码复审。response SHA：
a62195af8d60e2640dea43f0f4487f60fed483a185d8f7064a76d70da788d946。

review 140 的三项阻断均关闭，未发现新增 P1/P2：v2 重算原点，拒绝
重复 parent/grid，并从保存 shard log 重算且要求 metadata_verified。
ATTEMPT3 保存证据显示 Windows 3.9.13 与 WSL 3.9.25 各 13/13 PASS、
exit 0；reviewer 只核对日志，没有复跑。

非阻塞限制：Windows 创建 symlink 失败时测试函数直接返回，不能由
Windows 总 PASS 推出该分支执行；WSL 日志有预期拒绝。写入失败/短写
未故障注入；正式 K 入口尚未接入；真实 per-anchor 比较未做。报告仍
明确写 NOT_PERFORMED_REQUIRES_SEPARATE_PRE_K_EVIDENCE。本判定不授权
服务器、A 批次、K 冻结或 Y_A。

### 2026-11-01 范围字段与验收措辞补记

Claude 后续核对指出：138 正文第 5 行明确称“限定范围的 cross-family 审查”，第 84 行还列出未查看的材料，因此 meta 的 `review_scope_complete=true` 与正文不一致。该字段已更正为 `false`，并加入范围说明；更正后 meta SHA 为 `d81b8badf3355b6d9972a38f0fcdc48f07ede180ad3e60a1997c08d58f9b118d`。回复正文、PASS、0/5 计数和 response SHA 均未改。

calib02 原验收报告保持原样，另加 `BATCH_EXTRACT_ACCEPTANCE_REPORT_ADDENDUM_20261101.md`：真实入口为 v5；两种网格口径足以解释 44 与 45 的计数差异，但没有读取排除原因，故尾点仅为合理解释，不能称“已查清”或“必然”。旧 `verify_calib02.py`、`tail_check2.py` 不作追溯修改；未来如复用，必须版本化并把任何失败变成非零退出码。

## 2026-11-01 复审 142：A lidar filter v2（Claude cross-family）

BLOCK，1 项 BLOCKING，6 项 NON-BLOCKING。代码作者为 Codex；reviewer
自报 Anthropic `claude-opus-5-5`，因此记 cross-family。**会话不是
fresh**：reviewer 明确说明该 Claude 会话此前写过交接文档、calib02
报告并提出本过滤方案，存在方案偏向的可能。宿主没有向 Codex 返回
独立会话身份，故身份来源记为用户提供回复中的 reviewer 自报。

response SHA：
`b85a78a176abfe59a8b3f2614cb6ef4e5435aabfdae70effe8bc541ff6db16b6`；
trace 142 的 response 与原文件逐字相同。

唯一阻断 B1：v2 的 `identity_record_id()` 对无尾换行 JSON 取哈希，
而真实提取器和 loader 使用 `formal_data_boundary_v3.canonical()`，会把
尾换行一起取哈希；因此真实候选会全部失败关闭。测试此前用被测函数
生成期望 ID，未能发现该差异。非阻塞包括：真实 anchors 与 probe
origin 的 N1 边界未测试；calib02 尾点解释不受代码支持；A 角色/manifest
绑定和正式 K 集成尚未完成；symlink 测试与写失败故障注入限制；效率
估算。该 BLOCK 不授权也不禁止 A 批次。

## 2026-11-01 复审 142 后的 v3 修复（待 Claude 一次性重审）

v2 保留。v3 SHA
`60176898a25ed18424e415ba15296df3656aa17237bb0038618b67fb8d5799c1`，
测试 SHA
`2f2f92f42896d6c0eb5d877074068d07358ec4cd55e3f1d667e37731d2ac7e51`。
v3 直接复用真实 canonical 做身份哈希；测试固定独立字节向量，并让
真实 loader 校验通过的身份进入过滤器。新增 N1 三类真实函数合成测试。
ATTEMPT5 在 Windows 与 WSL 各 18/18 PASS、exit0；ATTEMPT4 封套错误
作为负面证据保留。calib02 第二份 addendum 将结论进一步收窄为排除
原因未知、尾点解释没有代码支持。Claude 重审请求已准备；尚不能把
v3 写成跨模型 PASS。若重审仍 BLOCK，停止并交用户决定。

## 2026-11-01 复审 143：A lidar filter v3（Claude cross-family 重审）

PASS，0 项 BLOCKING，5 项 NON-BLOCKING。代码作者为 Codex；reviewer
自报 Anthropic `claude-opus-5-5`，因此记 cross-family。**会话不是
fresh**：同一 Claude 会话写过交接文档和 calib02 报告、提出过过滤
方案，也完成了复审 142；宿主未向 Codex 返回独立会话身份。

canonical 源回复 SHA：
`1deddb6a064384ce057ad66b10cd0f011425e472d703943b2f6de53c069d6cce`。
trace 143 已固定源路径和源 SHA；通过 `apply_patch` 建立的 trace response
副本只多一个末尾 LF，该归档字节差异已在 meta 中披露。

本 PASS **仅限独立模块和合成数据**，不能写成过滤器已经可用于真实
父日志或正式 K。R1：`formal_a_lidar_filter_v3.py` 的同目录导入在项目
标准 `python -I -B` 下无法启动，须在第一次真实 CLI/K 集成前修复。
R2：N1 测试只覆盖部分链路，K 集成时补同一组合成帧生成 timeline 和
候选的完整链路测试。R3：另存版本化规则文档，明确 record_id 的
canonical JSON 包含结尾换行。K 集成须有自己的跨模型复审。

真实运行若因匹配偏差失败关闭，必须停止并交用户决定，不得放宽
150 ms 容差。其他未验证项包括正式 per-anchor 比较、角色/manifest
绑定、代理与完整规则的双向差异、写失败故障注入和效率。本判定不授权
服务器动作、A 批次、K 冻结或 Y_A。

## 2026-11-01 复审 144：calib03 工程证据与释放判断（Claude cross-family）

PASS，0 项 BLOCKING，4 项 NON-BLOCKING。执行者为 Codex；reviewer
自报 Anthropic `claude-opus-5-5`，因此记 cross-family。**会话不是
fresh**：reviewer 说明该 Claude 会话此前写过交接材料、拟过用户批准
文本并参与本线材料。宿主未向 Codex 返回独立会话身份，身份来源为
用户提供的本地 Claude 回复。

源文件与 trace 144 response 逐字节一致，SHA：
`4493f40fc74a25dcb6d67b3682d7e20d2e6ed3394ed36ea78832bafdb2cf3d60`；
request/meta SHA 分别为
`433bb468f474deb2d513b388f6bf68a9611e9ca3f5f1f1fc15806b836daa0dc2` /
`217a349c6ee042882379a2a24559c7c3191cbddd40f8b8b72f3f69d89a8c21fd`。

核对范围只包括 calib03 control-upload、batch-extract 和 Codex 的释放
判断所依据的工程证据。它不是对 runner、driver、worker、supervisor、
提取器或 gate 的完整代码复审，不是对数值数组或模型结果的科学审查，
也不构成任何新执行授权。非阻塞项按回复原文保留；PASS 只支持限定的
证据闭合结论。

## 2026-11-01 rchar_project / rchar_all 本地自查（非正式复审）

状态：`LOCAL_SELF_CHECK_ONLY`；当前 Codex 会话审查 Claude 写的一次性
脚本，但不是 fresh reviewer，也没有走 cross-model/family 复审流程，
因此不登记代码 PASS。

保存的两个输出在 Windows Python 3.9.13 下可逐行复现；四个回执输入、
driver v11 的 rchar 公式、三个 OLS 系数和 352 项阈值计数经独立 NumPy
2.0.2 复算一致，没有发现机械算术错误。自查记录 SHA：
`96d14a3b5542de5a89c33057d7cd887890aab3ed067012f21292778dd26888ca`。

限制足以阻止把结果当结论：只有 4 点，三参数模型只有 1 个残差自由
度；留一相对误差约可达 `−86%～+86%`；calib04 和 calib05 都在记录数
与分片字节上外推；实际 rchar 还受启动、地图、分片布局、缓存和排除
路径影响。`rchar_all.py` 对 A 使用 `valid_anchors_provisional`，不符合
A input-only 可能保留更多候选的当前实现口径。故 calib04 `0.94–1.18`
和 calib05 `0.61–0.67` 只作工程风险提示，不授权执行，也不支持修改或
放宽公式。

## 2026-11-01 复审 145：calib05 工程证据与释放判断（Claude cross-family）

PASS，0 项 BLOCKING。执行者为 Codex；reviewer 自报 Anthropic
`claude-opus-5-5`，因此记 cross-family。**会话不是 fresh**。源文件与
trace 145 response 逐字节一致，SHA：
`a8abd02bb7752b1498d8fbdebc98f75f9d65ac1249bf4a2d8f8b63453806b622`；
request/meta SHA 分别为
`99a4e2ecb18fb4e24d9ae6f0b41d4a4e38102ebd176e0f1b0f9563c6a633e967` /
`ed0f34099614ff4de19760074039d89ca5b2f7b1197f02548688e4b0cc7b2540`。

核对覆盖 calib05 动作一、动作二和通用请求 v4 第 5 节释放判断的工程
证据。它不是对工具链的完整代码复审，不打开数组，不是科学结论，也不
授权后续服务器动作。calib05 工程释放条件已满足；用户关于是否实际
恢复另一主线批准行的消息同时列出两个互斥选项，因此执行记录保持待
明确，不能从本 PASS 推断已经恢复。

## 2026-11-01 复审 146：rchar 方向 2 决定文本（fresh Codex cross-model）

PASS，0 项 BLOCKING，3 项 NON-BLOCKING。决定文本由 Claude 提出；
reviewer 为通过 ARIS Phase 2.5 路由启动的 fresh native Codex，请求
`gpt-6-astra` / `xhigh`。宿主没有返回确切 served model，故精确模型记
为未知；按作者与 reviewer 的模型来源，项目记 cross-model。request /
response / meta SHA 分别为：

- `fcf9146719026c4a6db3c5c313a43f78672ce5653b7607408d89f7ce1b41429f`
- `e02524bd3fb4bec6916600271d8387c656f4a58376141c4b84b0fef071d5066f`
- `7e927faa0bde1d7ee3aa13476a848bc9fbadb0b3730050228db5b82b3d96b8f5`

审查认为方向 2 与合同、预注册和当前 fail-closed 实现兼容：公式当前不
改，calib04 继续锁定，先 D0 后重 V0，再基于更多数据版本化实现并复审。
非阻塞边界为：D0 约 0.72 只来自两个 Pittsburgh 点，不能覆盖 Singapore
地图或作为安全保证；重 V0 未来请求必须单独列预计读盘量和耗时；本次
审查没有独立验证数值模型或授权公式实现。reviewer 未连接服务器、未读
真实/mini/数组、未改 policy 或运行代码。

## 2026-11-01 复审 147：calib06 工程证据与释放判断（Claude cross-family，非 fresh）

PASS，0 项 BLOCKING，2 组 NON-BLOCKING。reviewer 自报模型 Claude Opus
5.5（`claude-opus-5-5`）、Anthropic 家族；执行和原同模型验收由 Codex
完成，因此记 cross-family。reviewer 明确说明会话不是 fresh；该会话此前
写过交接、提出过滤和 rchar 方向并起草过批准文字。

源回复与 trace response 逐字节一致，SHA
`83ca55de2c7bc073c2d9bc187995524ee1fccee85fa4b00eb76f2241100b48f0`；
request / meta SHA 为：

- `f27dd42d1d45cac68919c4eb008ae5c6a354bf999cbb827ecf875f2ba852f612`
- `ddd5fea9a831a66f23f5499c5565ba7454c72f1e29ff2b9c504dc8a08fcb1285`

范围只覆盖 calib06 control-upload、batch-extract 和释放判断的本机工程
证据。核对同意两动作 PASS 和 v4 第 5 节释放判断；不是完整工具代码复审、
科学结论或新授权。N1 指出 veh-53 记录 436、lidar 代理 431，相差 5；
带内点也为 5 只能支持假设、不能证明原因，正式逐条比较仍未做。N2 保留
服务器负载来源、独立 outcome、RSS 首次超过 1 GiB、当时缺释放记录以及
六点算术未逐项复核等边界。reviewer 未连接服务器、未打开数组、未读排除
内容或运行 loader。

## 2026-11-01 复审 154：A input-only 合成测试 v3（Claude cross-family，非 fresh）

PASS，0 项 BLOCKING，4 项 NON-BLOCKING。reviewer 自报 Anthropic
`claude-opus-5-5`，执行者为 Codex，记 cross-family；会话不是 fresh，且同一会话写过后来
被收窄的原文、建议过收窄与“允许并披露”，并做过上一轮复审，存在直接利益关系。

canonical response SHA：
`9235d424b005d9947b710f93dbdf69e3be7e6b90151756d5512f22945bcbaf86`；
request SHA：`f418f247b61ef2d157a5580eb972c4e2db5335657fafadb1c73f0872bc4fd15d`。
Claude 没有重跑被审完整测试套件，但运行了自己的检查脚本，读取已保存的合成 SQL 探针
和测试输出，核对真实 nuPlan SQL、查询次数和 future-only token 集合。PASS 只覆盖本地
A 合成测试修复；driver 的 A 循环、worker→真实 extractor、首次 A 账本转换仍未有真实
链覆盖，不授权真实 A 或服务器动作。

## 2026-11-01 复审 155：D0/V0 rchar、账本与验收包（Claude cross-family，非 fresh）

PASS，0 项 BLOCKING，5 项 NON-BLOCKING。reviewer 自报 Anthropic
`claude-opus-5-5`，执行者为 Codex，记 cross-family；会话不是 fresh，且此前建议过验收
脚本化、D0/V0 不等待 A、做过 rchar 估算和上一轮复审。

canonical response SHA：
`20f8f4c322ef9406dfa407269a520cc4cb4e7c344ee7b3280376dc8880d58a73`；
request SHA：`a6c6fd209e3cfe89c8855e1242d5ee3b15cbd2828b55347ad66de4634bf05f13`。
Claude 没有重跑 12/12 套件，但实际运行了验收器 v2 子检查和 K-adapter 函数，并读取
calib06/calib07 与时间线已存工程记录；时间线中 B 记录仅被解析进内存，未查看、输出或
校验，没有打开数组、DB 或运行 loader。该 PASS 不代表用户后来采用的 12 MiB 公式已经
生产接入；新版工具仍须另审、另批上传。

## 2026-11-01 复审 156：K adapter v2 / A4 本地包（Claude cross-family，非 fresh）

PASS，0 项 BLOCKING，4 项 NON-BLOCKING。reviewer 自报 Anthropic
`claude-opus-5-5`，执行者为 Codex，记 cross-family；会话不是 fresh，且此前提出过滤方案、
审过过滤器和上一轮 K/A4 包。

canonical response SHA：
`324167fb7f52a55474d260d0903ebbd419dcfc60015b532ab3ff832a859cb0a5`；
request SHA：`02d2e30241253e68ec39eb4b06a44e09a40a79acf4d8f2d7111396914de27888`。
Claude 没有重跑完整测试套件，但运行 adapter 函数并读取四份已存 full-timeline 工程记录；
45 个冻结 A 通过，444 个非 A 仅跳过，不打开数组或 DB。原请求把
`test_formal_k_a_filter_integration_v2.py` 的 SHA 写成 62 位；旧请求保留，归档实际值更正为
`f1bf6074a45e2098053d298b622f691e46078628ebebebd40fa0e98089133253`。
本 PASS 不表示 K 已接入、actual K 已冻结或 A4 获批。

## 2026-11-01 复审 157：全量工具 rchar v4（Claude cross-family，非 fresh）

BLOCK，2 项 BLOCKING，另有 5 项 NON-BLOCKING。reviewer 自报 Anthropic
`claude-opus-5-5`，实现作者为 Codex，记 cross-family；会话不是 fresh，且此前提出过
rchar 方向并参与过本线复审。

canonical response SHA：
`c15eafce3ec3cb3e335409d3a2641bb08a29e9d8668ba7eb30633d20f4748489`；
request / meta SHA：

- `4d8ce21bbc37082ae731ff2a3551653ef5045e60ae52be01025c102e88479e33`
- `3469011077ac4ef7c880ce0adbead3461703855d9224f6bef7350c0952dd7b77`

B1：`scaleout_batch_runner_v1.py` 仍写死 driver v11，导致新公式生产入口不可达。B2：
driver v12、worker v12、supervisor v10、receipt v4 只按文件名加载前代和公式，未校验
实际字节，包装层 SHA 不足以拒绝错配依赖。N1 指出作者测试中的 receipt 是替身，旧报告
“worker→receipt”表述过度；N2 要求服务器上传列全同目录依赖。

Claude 实际运行了 Windows/WSL 本地测试，另写并运行临时合成链 harness，读取首批 plan、
`parents.csv`、D0 ledger revision 8 和 `batch_sources_v1.json` 等已存工程记录。临时脚本
`review_real_v4_chain.py` SHA
`b33da2c5ad01ceb3b214f68a68fa0cce40f454f94f1932c66dbe7f3cb066b34d`；它只作复审临时
证据，不是生产代码。reviewer 未连接服务器、未读 DB/地图/真实或 mini 数据/数组、未查
GPU、未改 policy。该 BLOCK 不授权任何动作。

## 2026-11-01 复审 158：calib08 只读 GPU 汇总请求（Claude cross-family，非 fresh）

限定范围 PASS，0 项 BLOCKING，4 项 NON-BLOCKING。reviewer 自报 Anthropic
`claude-opus-5-5`，实现作者为 Codex，记 cross-family；会话不是 fresh，且该查询由同一
Claude 会话建议。

canonical response SHA：
`ca1d86c8c0b5cef147c43dfea357e3b234e21c46fc61137f890ce2ef9e3405e8`；
request / meta SHA：

- `1e1e618033e549d92ac8a6dc2d8fd9c20453d53db41f8dfba6188d0a94d03eb5`
- `112f4bf49f5b904b055351552f5cbd9c519e31e0ae15064690850c0c46a9e570`

PASS 只覆盖固定 GPU 汇总字段、不查进程细节、不写服务器、四项预检、独立 policy 门禁
和单次执行结构。Claude 没有运行 GPU runner 或真实查询，只共享了全量工具复审中的本地
测试。N1 指占用窗口依赖批准事实；N2 指 SUMMARY 不能替代逐项验收；N3 建议命令统一
`-I -B`；N4 明确单点汇总不证明“没有其他计算进程”。后两项已在请求 v2 的命令与披露中
处理。trace 中 subject request SHA 已按 v1 实际文件更正为
`74dd11be4dc16b8a738e5cb634316d25e88f5eb9fdbcfd4ff23260e52958fc2d`；canonical 回复未改。
本 PASS 不批准查询、calib08 上传/提取、GPU 任务或训练。

## 2026-11-01 复审 157 后唯一修复轮：待 Claude 重审

用户批准只修一轮。runner v2、固定依赖字节门禁、正式 worker/supervisor/receipt 合成链、
`batch_sources_v2` 和七文件 upload-only 闭包已完成本地测试。最终 review manifest SHA
`1a52f0daf77b83a999eb4ee775a7d4b86f336142d8c321fa99db3600d47cda34`，Claude 单次重审
请求 SHA `82a86e7775b6da39a582bc11d7e00863a5ff5edf04afa874a5357dd447910a43`。
当前尚无重审 verdict；若仍 BLOCK，停止并询问用户，不开下一轮。未连接服务器、未上传
工具、未运行真实数据或 GPU，policy 执行开关保持关闭。

## 2026-11-01 calib08 GPU 状态请求 v2 的运行时绑定缺陷

用户在复审 158 的限定范围 PASS 后单独批准请求 v2 一次。获批 runner v1 实际启动一次，
但在本机门禁退出 1：`REQUEST` 常量仍指向请求 v1（SHA `74dd11be…fc2d`），而真实 policy
正确绑定请求 v2（SHA `fc4d360c…4ed7`）；第 81 行比较二者后报
`GPU-status approved bytes differ`。拒绝发生在创建记录目录和启动 SSH 之前，故没有真实
GPU 查询，也没有服务器连接。

这项部署绑定缺陷未被复审 158 发现；158 明确没有运行 runner 或真实查询，其 canonical
回复不改，但不能据此把本动作记成 PASS。旧 runner、请求和失败证据全部保留；当前不改
实现、不重试。若用户仍需查询，应新增正确绑定 v2 的版本化 runner，完成跨模型复审并重新
批准。完整执行方式和拒绝报告 SHA 为 `e14989bb…edcc` / `bb34c5e0…bfd9`；最终 policy
SHA `37e9e7c9…e5d6`，全部执行开关关闭，calib08 占用继续保持。

## 2026-11-01 复审 159：全量工具 repair-v2（Claude cross-family，非 fresh）

BLOCK，2 项 BLOCKING，4 项 NON-BLOCKING。reviewer 自报 Anthropic
`claude-opus-5-5`；相对 Codex 作者记 cross-family。会话不是 fresh；reviewer 提出过
rchar 方向、参与前次审查，并承认此前 B1 建议范围偏窄，存在直接利益关系。

canonical response SHA：
`6e5b9667252b28bace23019ef2f88fe74adbe67f81be492f99e808a760fae054`。
trace request/meta SHA：`e328fdb0222a7981b1fa03f9d73491257a428a20e769c4c29d399bd03421b19f` /
`7b4ffa5724b3739adbaac81c15f58e2e03cb5ff5934ab2a2eba334030296e8bd`。

B1：driver v12 从已 pin 字节加载 v11 后仍保留 v11 `__file__`，runner 要求 v12 SHA 而
继承的真实 `validate_policy` 按 v11 SHA 比较，真实 `run_batch` 必然在输出/SSH 前拒绝。
B2：`validate_full_batch_acceptance_v3.py` 以普通 import 加载公式，未 pin 公式字节。
Claude 实际运行 Windows/WSL 测试及额外探针、读取已存工程记录；未连接服务器或读取数据。
本 BLOCK 不授权任何动作。

## 2026-11-01 证据抽查 160：calib08（Claude cross-family，非 fresh）

`PASS_NO_ANOMALY_FOUND`，0 blocking，3 non-blocking；canonical SHA
`d1e85aad0620f0e73d052bcb3e56c889fcb56b722d99ab94c93b21fe93c2664e`。只覆盖 calib08
上传、A 提取、账本与释放条件的本机工程证据；不是完整工具代码复审、科学结论或新授权。
Claude 未连接服务器、未读数组或排除内容、未运行 GPU。用户另行登记：Claude 确认
复审 158 漏掉 runner 与请求 v2 的绑定错配。calib08 GPU v2 随后被用户放弃且不重试，
另一主线批准行在 `2026-11-01T17:09:30.5278287+08:00` 实际恢复。

## 2026-11-01 repair-v3 与通用 GPU v2：待 Claude 唯一一次重审

159 的 B1/B2 已按用户限定范围修复；通用 GPU v2 与真实 policy 副本的 gate→runner→SSH
启动边界测试已完成。Windows/WSL 最终 summary SHA `e916ee31…c1fa` / `f9a838d2…038f`，
均 PASS；平台 skip 已准确分开。review manifest SHA `cfcb567c…ae37`，给 Claude 的重审
请求 SHA `b62a4071…effb`。当前没有重审 verdict；若仍 BLOCK，停止并询问用户，不自动开
下一轮。真实 policy 未改，新 GPU 条目未初始化，服务器/GPU/全量执行均未授权。

## 2026-11-01 时钟有限核对 163 BLOCK 与 runner v2 重审包

Claude Opus 5.5（Anthropic cross-family、会话不是 fresh）对固定时钟本地包作有限核对，
判 1 blocking、4 non-blocking；回复 SHA `112211d7…48ecd`。唯一阻塞是 runner v1 把
`driver_formula` 写进真实 driver 只允许七字段的 `clock_measurement.json`。Claude 重跑了
6 项本地测试并另跑真实 gate/runner/driver 探针，只替换 SSH `Popen`；读取了已存工程
记录，未连接服务器或修改 policy。trace 163 已归档。

按用户授权保留 v1 并新增 runner v2（SHA `7f6c1fbe…a932`）：测量记录保持七字段，公式
只在 SUMMARY。正式 v2 测试 `f5e0adbb…c3b5` 以真实 driver 验收 runner 原样记录，并补
占用已释放、未担保、空窗口编号负例；9/9 PASS、exit0。请求 v3/init v2/修复报告/首批
缺项 v2 SHA 为 `e043dd4a…2ec1` / `b877800b…8833` / `3652b3b3…74d4` /
`d638f061…7304`。Claude 唯一一次重审请求 SHA `38f3e394…e290`；重审仍 BLOCK 即停止询问
用户。真实 policy 未改、条目未初始化、服务器动作未执行。

## 2026-11-01 时钟重审 164 PASS 与全锁初始化

Claude Opus 5.5（Anthropic cross-family、会话不是 fresh）重审判 PASS、0 blocking、3
non-blocking，回复 SHA `e4575475…c705`。它重跑正式测试 13 次，11 次全 PASS；2 次仅在
合成 −240 秒正例因假进程瞬时返回和 Windows 粗粒度时钟导致年龄略小于 0。Claude 判定
不影响真实 RTT 路径；用户决定本轮不改测试。Claude 还运行真实 gate/runner/driver 探针
并读取已存工程记录，未连接服务器或修改 policy。trace 164 已归档。

经用户明确决定，init v2 只新增全锁条目；policy `c2b58187…8f4a`→`13ca123c…4bfd`，
audit `1d57e0f5…f89d`，非目标 60 条相等，三个开关全 false。初始化后真实 policy 的字节
副本以真实 gate/runner v2 只替换 `Popen` 到达一次 SSH 启动边界，结果 `a81f7000…0312`，
未创建 SSH 进程并重新锁定副本。请求 v3/测试文件未改；批准信息报告 `2aeda929…8329`。
此状态只允许下一步由用户另批时钟动作，不授权服务器连接或实验。

## 2026-11-01 硬门槛等待版工具链：待 Claude 跨模型复审

Codex 本地作者保留旧版本，新增 worker/driver v13、control gate v2、builder v4、preparer
v3、runner v3。四项硬门槛、保守放行条件、物理读／rchar／I/O 公式和父日志 timeout
均未变；hard-fail 样本改为保留并在原有 1,800 秒上限内重采样。driver 只要求最后
连续两个真正放行样本合格，并逐样本重算 flags。

本机 Windows 固定 Python 3.9 的 7/7 case、WSL `sf_server_cu128` 的 5/5 case 均
符合预期。真实 worker 合成压力覆盖超限后恢复、持续超限到 1,800 秒且未创建 attempt
或启动提取；control shell 覆盖首次写入前等待。真实 gate v9、runner v3、driver v13
`run_batch` 和 policy 副本走到 control/worker 两个 SSH `Popen` 边界，只替换 `Popen`，
没有连接服务器。summary SHA 为 `467dd792…6afb` / `32b999ce…fca8`。

新上传包 `rcharv4tools03` 使用新目录 `scaleout_rchar_v4_v2`，不覆盖已上传 v1；
上传请求 `a9002129…ebf2` 和 init 草案 `28d3564e…d6a5` 均未获批。Claude 复审请求
`1e1be1b0…8e0e`；当前状态是 `PENDING_CROSS_MODEL_REVIEW`，不可初始化真实条目、上传、
生成真实 bundle 或执行批次。真实 policy 保持 `ef54af56…a1a2`。

## 2026-11-01 — review168：gate-wait 工具链 Claude cross-family PASS

- 审查者：Claude Opus 5.5（`claude-opus-5-5`），Anthropic/Claude 家族；作者为 Codex，因此为 cross-family。
- 会话：不是 fresh。
- 结论：PASS，0 blocking；回复 SHA-256 `5348a6fa571a4e8f77b71aabe1be999f77594193083ea748f92f1f16b8232fe9`。
- 范围：worker v13、driver v13、上传前门槛等待、runner/preparer/builder 固定绑定、本地合成测试和 `rcharv4tools03` 上传闭包。该结论只允许初始化全锁条目并另行申请上传，不授权服务器动作或真实批次。
- 归档：`.aris/traces/experiment-bridge/2026-10-27_run02/168-gate-wait-toolchain-claude-cross-model-review.{request.json,response.md,meta.json}`。
- 后续本地门禁：真实条目副本以真实 gate v9 和 runner v3 到达 SSH Popen 前，未创建 SSH 进程并重新全锁；结果 SHA-256 `ede7f24ef0b5d9f4997a49be4c519179cd79e7e1c7345f4417adf828d3961800`。

## 2026-11-01 — review169：tools04 与首批 runtime-v3 Claude 有限核对 PASS

- 审查者：Claude Opus 5.5（`claude-opus-5-5`），Anthropic/Claude 家族；作者为 Codex，因此为 cross-family。
- 会话：不是 fresh；同一会话提出了今晚时间安排，也复审过上一版工具链。
- 结论：PASS，0 blocking；canonical/trace 回复 SHA-256 `80e9abb21d6a30246fca5ddd6356a77840858caddf04acd5e0844614357a00d5`。
- 范围：tools04 有限差异、首批 runtime-v3 固定绑定、23:37 cutoff/00:27 最晚返回证明、两份全锁 init 草案及本地真实 SSH 创建边界。Claude 重跑了正式边界主体和附加本地核对；未连接服务器、读取真实数据/mini/数组/T7、查询 GPU 或改 policy/账本。
- 归档：`.aris/traces/experiment-bridge/2026-10-27_run02/169-tools04-first8-runtime-v3-claude-limited-review.{request.json,response.md,meta.json}`。
- 用户随后决定顺序初始化两个真实全锁条目；最终 policy SHA `e5f4b3e74b77121e6d1e2a39462e527b51441ffd9e6bb4d1310b12fe4813f145`。真实条目副本的 v2 边界测试 exit0，tools04 control、runtime control 和首个 worker 三个 SSH `Popen` 均到达但未创建进程；结果 SHA `ffef0892…bedaf`。这不授权服务器动作。

## 2026-11-02 — d0b04 验收 v4 与下一轮本地工具：等待 Claude 跨模型复审

- 作者：Codex；尚无 reviewer identity 或 verdict。
- 范围：验收器 v4、未来 bundle 字典序、runner 1 MiB 传输上限、bundle verifier、可重复时钟、A 验收器、历史首个 D0 metadata receipt gate/runner。
- 本地测试：Windows Python 3.9 `-I -B`，22/22 PASS；真实 gate/runner/driver 边界测试只替换最终 SSH `Popen`，没有连接服务器。
- review manifest SHA-256：`6aec51230649ada1b01cb70f46dd78657c20a7ba1e0bf15042f017ecef57d013`。
- review request SHA-256：`451483797d6775a2555183487a915f1d223aa723fa273cabd42fa208d29cb74d`。
- 门禁：Claude PASS 前不登记 d0b04 `record-result`，不初始化新条目，不执行服务器动作；真实 policy 未改，SHA `9d2dcd1fbe26678778799d766cbf1b6ee2e703f72b1f964de697fedb2b355f2a`。

## 2026-11-02 — review173：d0b04 验收 Claude cross-family PASS

- 审查者：Claude Opus 5.5（`claude-opus-5-5`），Anthropic/Claude 家族；作者为 Codex，因此为 cross-family。
- 会话：不是 fresh；该会话参与过本批构成和工具清单。
- 结论：PASS，0 blocking；回复 SHA-256 `2f30467f905c143da8f0a969e2e88a659659ddf554917d320eeb26e3da31b609`。
- 范围：仅 d0b04 验收器 v4 与已存证据。Claude 重跑真实验收器及只读证据检查；未连接服务器、打开数组、运行 loader 或修改 policy/账本。
- 归档：`.aris/traces/experiment-bridge/2026-10-27_run02/173-d0b04-acceptance-claude-cross-family-review.{request.json,response.md,meta.json}`。
- 用户随后仅批准一次本地 `record-result PASS`：policy `9d2dcd1f…55f2a` → `3344ab2e…7adb`，audit SHA `c9288404…445d`，目标条目全部动作开关关闭。该结论是工程验收，不是科学结论或后续执行授权。

## 2026-11-02 — review174：下一轮本地工具 Claude cross-family BLOCK

- 审查者：Claude Opus 5.5（`claude-opus-5-5`），Anthropic/Claude 家族；作者为 Codex，因此为 cross-family。
- 会话：不是 fresh。
- 结论：BLOCK；回复 SHA-256 `d6fb8b2f805777d63c6dde4695b599bc6d5d7249eab2ca8e49e05351358140f6`。
- Blocking：B1 preparer 仍受旧256KiB上限；B2 bundle verifier 放过真实运行会拒绝的错误 bundle 且不要求最新账本；B3 A verifier 未固定实际回执工具/timeline 且缺完整工程证据链。
- 归档：`.aris/traces/experiment-bridge/2026-10-27_run02/174-next-local-tools-claude-cross-family-review.{request.json,response.md,meta.json}`。
- 用户批准唯一一轮最小修复；若重审仍 BLOCK，必须停止并回问。

## 2026-11-02 — review174 后最小修复：等待 Claude 一轮 cross-family 重审

- 作者：Codex；尚无新 reviewer identity 或 verdict。
- B1/B2/B3 与同轮 metadata-wait/clock-name 修复均只在本地完成；最终合成与边界测试为 17/17、5/5、6/6，共28/28 PASS。
- revision48 的14父日志测试实际经过 preparer v5、gate v9、runner v4，到 SSH `Popen` 才被替换；脚本361,734B，>1MiB负例拒绝。未建立网络连接。
- calib08 只读完整 A 工程链通过，结果 SHA `9980eb26…fc44`；未打开数组，不授权 loader、真实A或科学结论。
- 报告 SHA-256：`14869d33cce534ff1f15f396b3a51ada68346a6c29ee8c54e27f8ee3c8ced98a`。
- manifest SHA-256：`0d387214e77761bbcbfdfa95852ead083c6c58dd2e3fed866dfcab8a53f704f3`。
- 重审请求 SHA-256：`0b5a18f52ec820cc5b379b1615e4792a239a64e5e3d515d0f6114be935485100`。
- 门禁：Claude PASS 前不把这些新工具视为生产可用，不初始化新条目，不执行服务器动作。

## 2026-11-02 — review175：下一轮工具总重审 Claude cross-family BLOCK

- 审查者：Claude Opus 5.5（`claude-opus-5-5`），Anthropic/Claude 家族；作者为 Codex，因此为 cross-family。
- 会话：不是 fresh；同一会话参与过上一轮审查和元数据等待门禁建议。
- 结论：BLOCK；回复 SHA-256 `555ffccf1c2d9d058a6d56ada02f1fd383e093fdad7d37f937c37948ca9d1048`。
- Blocking 只在历史首个 D0 元数据入口：M1 gate/runner 记录目录不一致；M2 `read_pressure || fail` 使 bash 在函数内弱化 `set -e`，字段或 `/proc` 缺失时可能误放行。
- 归档：`.aris/traces/experiment-bridge/2026-10-27_run02/175-next-local-tools-v2-claude-cross-family-rereview.{request.json,response.md,meta.json}`。
- 本回复的批量工具结论由独立 scoped response 记录；旧 metadata runner v2/request v3/init v2 不得使用。

## 2026-11-02 — review176：批量工具 Claude cross-family scoped PASS

- 审查者：Claude Opus 5.5（`claude-opus-5-5`），Anthropic/Claude 家族；作者为 Codex，因此为 cross-family。
- 会话：不是 fresh。
- 结论：PASS，0 blocking；回复 SHA-256 `56a0838d63b53130b64f4901d35c6956c2373b16441757368dad1968fe136827`。
- 生效范围由用户明确决定：`prepare_scaleout_batch_v5.py`、`validate_scaleout_bundle_v2.py`、`validate_a_batch_acceptance_v2.py`、时钟 gate v4/runner v5/preparer v2。每批仍须固定 `batch_sources_v3`、做自己的有限复审并逐项获用户批准。
- 归档：`.aris/traces/experiment-bridge/2026-10-27_run02/176-batch-tools-v2-claude-cross-family-scoped-review.{request.json,response.md,meta.json}`。
- 该 PASS 不是服务器授权、科学结论或 A/K/A4/训练解锁。

## 2026-11-02 — metadata M1/M2 唯一修复轮：等待 Claude 重审

- runner v3 / gate v2 SHA-256：`16e781e354a5c9bc041a8f569038caff43d178ff0d60c2a580cb7c20cb2e6079` / `4d2342faa3ccfcf6e1d51c34d506b7e477bc8da0ebb7c861cba31531d511b1b2`。
- 真实 gate+runner（不替换 RECORD，只替换最终 SSH `Popen`）的 init/open/close/record-result 链通过；真实生成脚本的字段缺失和 `/proc` 缺失负例均在写入前非零停止。3/3 PASS。
- 报告 / manifest / 重审请求 SHA-256：`8ae23b35bfddd2f030803df322cfb393f88e2e1bdd46d48bf4e13a70fd4ed08e` / `1a9cd8055d5beea67fbc8f772574ebfac255f92e45a968ce25610bc116d5fa59` / `18f5fbbd08d207c83837b7bb47a626f70fc57f24e2d13b52ccdb058dde7e2ffb`。
- 15 个 `sf_bv2_*` 历史残留已披露且未删除。若重审仍 BLOCK，停止并回问用户。

## 2026-11-02 — A0B01 每批有限复审待办

- 22 个 A 父日志 bundle 已由固定 preparer v5 生成，并由 bundle validator v2 本地严格核对；结果 SHA-256 `a219a77449983e515c0f82a3af097e69e7ac292d5ceb76787c7f5d1e2ec0f0ca`，状态明确为 local-only/not-authorized。
- 本批固定 `batch_sources_v3` SHA `e0a8c6af…61fd`、A ledger revision2 `35d2aaa7…e6c`、clock `88db68b6…7a03`；22/22 CUDA token 单一空值，最长证据路径232字符。
- 报告 / manifest / 未批准执行请求 / 有限复审请求 SHA-256：`2da11bc3293925e86c084bc0acae275e465d39b4c1eb9d6801c73c0a5ca0ff04` / `66549e7cbc31dfcf3f88de6bc442e9edcc41800242118122246f041958fcab74` / `deebf1fda830c5dd9c002e5960edfe9f3b9c5d30a5702bdb0f3357df0cf66737` / `8568774a0ba88bb4303434bec148bca851e8cffdbd4b06ed9b356af6d47e8df3`。
- 必审边界：A 仅 input-only；无 targets 的证据不能只引用布尔字段；未来时间戳元数据披露保留；部分完成没有自动验收路径。本批尚无 verdict 或执行授权。

## 2026-11-02 — review177：首个 D0 元数据修复 Claude cross-family PASS

- 审查者：Claude Opus 5.5，Anthropic/Claude 家族；相对 Codex 作者为 cross-family。
- 会话：不是 fresh。
- 结论：PASS，0 blocking；回复 SHA-256 `497ebc9eac25d0d2dfb9666362d7578e143414d281b6f8f8c6772c96a8c4fbc4`。
- 范围：只覆盖 metadata v3 的 M1/M2 唯一修复轮、3/3 本地测试和已披露的15个 `sf_bv2_*` 残留；不授权初始化元数据条目、服务器连接或读取真实数据。
- 归档：`.aris/traces/experiment-bridge/2026-10-27_run02/177-first-d0-metadata-v3-claude-cross-family-rereview.{request.json,response.md,meta.json}`；response 与用户给定源文件逐字节同 SHA。

## 2026-11-02 — review178：a0b01 每批有限 Claude cross-family PASS

- 审查者：Claude Opus 5.5，Anthropic/Claude 家族；相对 Codex 作者为 cross-family。
- 会话：不是 fresh。
- 结论：PASS，0 blocking；回复 SHA-256 `9ba15685eb5566bf3c150811fb1b5e7c6515bbb6162e161bc8ea406ae49e4035`。
- 范围：22父日志 A input-only bundle、固定工具/账本/时钟/请求绑定与本地 validator 结果；不是执行授权或科学结论。non-blocking 时间风险由用户收紧为本批15:30最晚启动，下一批 `policy_expires_at >= cutoff + 3000s`。
- 归档：`.aris/traces/experiment-bridge/2026-10-27_run02/178-a0b01-claude-cross-family-limited-review.{request.json,response.md,meta.json}`；response 与用户给定源文件逐字节同 SHA。

## 2026-11-02 — a0b01 真实条目全锁初始化与本地 SSH 创建边界

- 用户仅授权一次本地 gate v9 `init`。policy `3344ab2e…7adb` → `8eae7bd1…d6ee7`；init/audit SHA `331e2dc9…0aee` / `6183b7d2…90c2`，其他68项相等，18个授权开关全false，两动作均 attempts0/NOT_STARTED。
- 测试 `test_a0b01_real_initialized_entry_boundaries_v1.py` SHA `c1687d08…4a2d`；Windows Python3.9 `-I -B` exit0，stderr空。真实 gate v9/runner v4/driver v13 在 policy 和 A ledger 副本上分别到达 control-upload 与首个 worker 的最终 SSH `Popen`；只替换 `Popen`，未创建网络进程。
- 真实与两个测试 batch 目录均123字符；首个真实/测试 `worker_argv.json` 均227字符；22/22 CUDA空值链通过。结果 SHA `6e613ee0…3f7d`；真实 policy、plan、A ledger 未被测试修改。
- 当前条目完全上锁；元数据条目未初始化，control-upload、batch-extract、服务器和后续研究动作均未授权。

## 2026-11-02 — review179：a0b01 工程证据核对

- 审查者：Claude Opus 5.5，Anthropic/Claude 家族；相对 Codex 执行者为 cross-family。
- 会话：不是 fresh。
- 结论：PASS；回复 SHA-256 `f0583699024756a300f24fa5862446551fddb34d1ca2651876230b6ad4a7a256`。
- 范围：a0b01 control-upload、22父日志 A input-only batch-extract、本地 A 验收和释放判断的证据核对；不是科学结论，也不扩展 A/B 接触边界。
- 归档：`.aris/traces/experiment-bridge/2026-10-27_run02/179-a0b01-evidence-check-claude-cross-family-review.{request.json,response.md,meta.json}`；response 与用户提供源文件逐字节同 SHA。
- 用户据此授权 gate v9 本地 `record-result PASS`；audit `b741a6dc…1b20`，最终 policy `2d335dc6…eaf4` 且全部开关关闭。

## 2026-11-02 — review184：d0b07 bundle 与一次性定时方案有限核对

- 审查者：Claude Opus 5.5，Anthropic/Claude 家族；相对 Codex 作者为 cross-family。
- 会话：不是 fresh。
- 结论：PASS，0 blocking；回复 SHA-256 `bc1a320819a31b7b66986a6b4c926f61b30365c0633e97ea65acba93164f206f`。
- 范围：d0b07 本地 bundle、执行请求和一次性定时状态机；C1 禁止为定时另写脚本或建立 Windows 计划任务，C2 固定每个动作 open 前对 `NEWSLAB442` 与 `10.4.42.0/24` 路由的本机检查。不是服务器动作结果、数据验收或科学结论。
- 归档：`.aris/traces/experiment-bridge/2026-10-27_run02/184-d0b07-claude-cross-family-limited-review.{request.json,response.md,meta.json}`；response 与用户提供源文件逐字节同 SHA。
- 用户随后明确批准产品内一次性定时唤醒并确认电脑不休眠；这不改变请求、门槛、重试规则或服务器动作边界。

## 2026-11-04 — review197：v0b07 fresh Astra 同家族临时有限复审

- 审查任务：`/root/v0b07_fresh_astra_review`；主代理显式请求路由 GPT-6-Astra / ultra、`fork_turns=none`。
- 身份：OpenAI/Codex GPT-6 family；fresh、无父历史；same-family provisional。审查者自检界面未独立暴露精确 backend，故不记为 cross-family，也不替代 Claude。
- 结论：PASS，0 blocking；回复 SHA-256 `9a27576af3199722fcaf5cbd369735c5c1c0a0d30afb44ed051c5f9dd962f739`。
- 范围：v0b07 本地13-parent bundle、固定SHA/时间/角色/停止规则、verifier v3/static v3、首次本地生成失败与续作；不是服务器执行授权或科学结论。
- 审查者在禁止真实写入、网络、子进程与数据读取的内存捕获下，以Windows Python3.9 `-I -B`重跑verifier/static；两份结果逐字节等于已保存证据。
- 时间边界：17:00为本地准备值，次日00:00是用户确认今日无另一主线动作后的保守边界；未来服务器批准必须显式绑定或替换。
- 归档：`.aris/traces/experiment-bridge/2026-10-27_run02/197-v0b07-fresh-astra-same-family-provisional.{request.md,response.md,meta.json}`；source/archive response同SHA。

## 2026-11-04 — review198：K B1/B2 fresh Astra 同家族临时重审

- 审查者任务：`/root/k_select_rereview`；显式请求 GPT-6-Astra / ultra，OpenAI/Codex GPT-6 family；fresh、`fork_turns=none`，精确 served backend 未由界面独立暴露。
- 结论：same-family provisional PASS，0 blocking；回复 SHA-256 `b3bd2261d59e5325507fb48a5ab8c507f65d9a9f8efeb9a003a9e98e945a1324`。
- 范围：K selection B1/B2 本地修复；不替代 Claude cross-family，不冻结 K，不授权读取二、服务器、真实数据、policy、A4 或训练。
- 范围偏差：审查者运行测试并新增 `test-evidence/KS2_6606cb07` 与 `test-evidence/KS1/k_select_test_bb21198e/ATTEMPT1`；原样保留并披露，未改被审源码、旧证据或真实 policy。
- 归档：`.aris/traces/experiment-bridge/2026-10-27_run02/198-k-select-b1-b2-fresh-astra-same-family-provisional.{request.md,response.md,meta.json}`。

## 2026-11-04 — review199：首个历史 D0 导入 V3 同家族临时重审

- 审查者任务：`/root/first_d0_import_review`；与 review198 同一会话继续，故不是 fresh；OpenAI/Codex GPT-6 family，same-family provisional。
- 结论：PASS，0 blocking；回复 SHA-256 `99adf276831a94667a92f1d11d221a0762d18de4496e23fde5503dfb7a48be50`。
- 当前分支仅按用户已确认 WK 结束选择 `running=false`、五项共存字段全 `null`；旧 WK=true 分支的服务器时钟缺口继续保留为条件性限制。
- 不替代 Claude cross-family，不表示首个 D0 已导入，不关闭读取二 catalog 缺口，也不授权任何执行。
- 归档：`.aris/traces/experiment-bridge/2026-10-27_run02/199-first-d0-import-v3-same-family-provisional.{request.md,response.md,meta.json}`。

## 2026-11-04 — review200：A4 timeout-origin V2 同家族临时重审

- 审查者任务：`/root/a4_exec_review`；与 review198 同一会话继续，故不是 fresh；OpenAI/Codex GPT-6 family，same-family provisional。
- 结论：PASS，0 blocking；回复 SHA-256 `a07575213d770d8794b93567659a4a8c9d02dd448b25bd860b80b9bc895ceaa0`。
- whole-task deadline 已从 `run()` 入口开始覆盖；但 K 冻结仍未满足，五项 codec-1 复用证据仍须逐项实际核验。
- 不替代 Claude cross-family，不解锁 A4，不授权服务器、GPU、训练或 policy 动作。
- 归档：`.aris/traces/experiment-bridge/2026-10-27_run02/200-a4-timeout-origin-v2-same-family-provisional.{request.md,response.md,meta.json}`。

## 2026-11-04 — review201：V0 preserved-failure retry V2 fresh Astra 同家族临时重审

- 审查者任务：`/root/v0_retry_fix_review`；显式请求 GPT-6-Astra / ultra，OpenAI/Codex GPT-6 family；fresh、`fork_turns=none`，精确 served backend 未由界面独立暴露。
- 结论：same-family provisional PASS，0 blocking；回复 SHA-256 `6b7e946cde739b7cb0b65c10f127a5433a0a90e2ff4ec003c0750661d17d9b13`。
- 两项 non-blocking：新增 retry SHA 格式在 open 才拒绝而非 init；测试报告“only substitution”表述过宽，实际另固定时间/monotonic/loader并注入合成 control PASS，因此证明的是 batch-extract 到 worker SSH 边界，不是真实 upload/SSH/远端提取。
- 不替代 Claude cross-family；两条 FAILED_PRESERVED 父日志仍未排程或授权。
- 归档：`.aris/traces/experiment-bridge/2026-10-27_run02/201-v0-retry-tools-v2-fresh-astra-same-family-provisional.{request.md,response.md,meta.json}`。

## 2026-11-04 — review202：K B1/B2 Claude Opus 5.5 API fresh cross-family BLOCK

- 用户明确批准五个独立API复审，每次 `max_tokens=16000`、不重试，并要求任一失败、截断或BLOCK即停止。第1次仅发送K白名单文本。
- Anthropic Messages API实际返回模型字段 `claude-opus-5-5`，fresh单轮、`stop_reason=end_turn`；input/output/thinking=`142876/9730/4849` tokens。
- 结论：`BLOCK`、`SCOPE_COMPLETE=no`、1项blocking；response SHA `e173d5ed89286d1a84da40ccde67869d8ed3eee442dbccd0cefba377e9eb028c`，raw API JSON SHA `5fa3a862493d92a90310ccbabeda8a0c14d538c765c92b549fb48f47e65d05f6`。
- Blocking：worker使用`formal_data_boundary_v5.canonical`计算B2逐行判定SHA，runner/gate使用`k_select_common_v2.canon`复算；白名单未提供生产canonical源码，现有测试也未把worker真实envelope送入`runner.validate_result`，故无法证明一次性返回路径不会因canonical字节差异失败。
- Scope incomplete：未提供生产依赖源码、负例stderr正文、audit/METHOD和若干旧文件。该结论不是PASS，不冻结K。
- API返回后，本地Python3.9证据写入因`Path.write_text(newline=...)`兼容错误退出2；raw response已先落盘。没有重试；后4次API调用均未启动。
- 归档：`.aris/traces/research-review/2026-11-04_run01/001-k-b1-b2-claude-api.{request.json,response.md,meta.json}`。

## 2026-11-04 — review203：K B2返回闭环与Claude API caller v2 fresh cross-family重审

- 审查者：Claude Opus 5.5（API实际模型字段`claude-opus-5-5`），Anthropic / Claude family；fresh single-turn、read-only、cross-family；request id `req_011CghDzy3h8EDDBGKR1D9D7`。
- 结论：PASS，`SCOPE_COMPLETE=yes`，0 blocking；response SHA `c193c51d058edfbb7fd95392ae7f73c58e2379ea43eae3649abd8c59f0cdae54`，raw SHA `035659a77638e65ef135d373b8f9393997df9465d3fb529fa26d1ddb6f497c00`。
- K：确认生产v5 canonical与local canon字节规则相同；真实合成worker report通过runner `validate_result`和gate `record-result`；单条decision篡改由provenance SHA拒绝；K规则未变且`actual_K_frozen=false`。
- caller：v2以UTF-8 bytes写回复，Windows Python3.9离线测试覆盖回复字节、raw JSON、request id、文本SHA和positive判定；v1保留。
- 用量：input/output/thinking=`325524/11715/6939`，standard，无cache；按官方US$4/M input、US$20/M output估算US$`1.536396`。调用前已告知约US$1.28、上界估计US$1.41；实际tokenization更高。无重试。
- 六项non-blocking仅登记：合成envelope时间、runner写回段未端到端执行、若干结果旗标为常量、caller v2未pin v1 SHA、offline caller只测PASS、既有K非阻塞项。本轮不修。
- 归档：`.aris/traces/research-review/2026-11-04_run01/002-k-b2-return-caller-v2-rereview.{request.json,response.md,meta.json}`。
- 边界：不冻结K，不授权服务器、真实数据、真实policy、A4、GPU或训练。

## 2026-11-04 — review204：V0 preserved-failure retry V2 fresh Claude API BLOCK

- 审查者：Claude Opus 5.5（API实际字段 `claude-opus-5-5`），Anthropic / Claude family；fresh single-turn、read-only、cross-family；request id `req_011CghEjkngkLnBRWk2BUrhb`。
- 结论：BLOCK，`SCOPE_COMPLETE=no`，1 blocking；回复 SHA `2196bbf4a5bfc9a22a49eb3ac91c58f4af267411ba7fd8c965a98944bb9a5afc`。
- Blocking：失败尝试1–6和外置`rtv2_v7`没有目录级SHA/大小清单，且V2把六次失败压缩成五个原因，无法核验“失败证据已保留”。候选代码本身无需修改。
- 归档：`.aris/traces/research-review/2026-11-04_run01/003-v0-retry-tools-v2-review.*`。

## 2026-11-04 — review205：V0 retry evidence-only V3 fresh Claude API重审

- 审查者：Claude Opus 5.5（API实际字段 `claude-opus-5-5`），Anthropic / Claude family；fresh single-turn、read-only、cross-family；request id `req_011CghFVagCcnwNsULEGrv9z`。
- 结论：PASS，`SCOPE_COMPLETE=yes`，0 blocking；回复 SHA `518e8e4c3ba0e3d8b8ad73f420ec9fbee75071721ec7f0c19a819efaf2546277`，raw SHA `01fa7741261249245e776e8eef164f2e5c6cf74dea7ca1fc93bc166109c0d23a`。
- 证据：`FAILED_ATTEMPTS_AND_WORKTREES_MANIFEST_V3.json` SHA `3b7a0e42b55ea45c27200d940ae373525bea77a7e515307678e8a7ec66c3fd7d`；六次失败逐项列出，第6次明确为异常正文未持久化、原因未知。
- 用量与费用：input/output/thinking=`19897/6424/3143`；按US$4/M input、US$20/M output估算US$`0.208068`。
- Non-blocking：tree清单未持久化逐文件行；中间draft字节未单列；尝试2–4原因部分依赖历史记录；Python3.9 junction边界；前次六项non-blocking仍开放。本轮不修。
- 归档：`.aris/traces/research-review/2026-11-04_run01/004-v0-retry-evidence-v3-rereview.*`。
- 边界：不授权真实retry、服务器、真实数据、真实policy、GPU、K冻结或A4。
- **2026-11-04 First D0 import Claude API review call — FAILED/INDETERMINATE, no verdict**：fresh Anthropic `claude-opus-5-5` 单次调用已开始但没有留下响应或错误元数据；只有去密请求副本和输入清单。不得登记为完成审查、PASS 或 BLOCK；未重试，后续 B 包未调用。参见 `POST_20261104_CLAUDE_API_B_REVIEWS_V1/CALL07_FIRST_D0/CALL_FAILURE_RECORD.md`。
- **2026-11-04 Correction / review206 — First D0 import V3 BLOCK, one evidence-only blocker**：上一条是等待/落盘竞态造成的临时误判，已由随后出现的完整HTTP 200响应推翻。fresh Anthropic `claude-opus-5-5` / cross-family / `end_turn`；`BLOCK/SCOPE_COMPLETE=no/1 blocking`，唯一 blocker 是未提供四个历史V1文件和两个V2证据文件，因而无法核验“其他历史文件字节未改”。无第二次调用，后续包停止。回复 SHA `7c4ad29ac9cc4fd886a0d5fdaa5a7e52d4ce36fe70a82721056665333956fb38`。
- **2026-11-04 review207 — First D0 import evidence V4 PASS**：fresh Anthropic `claude-opus-5-5` / cross-family，`PASS/SCOPE_COMPLETE=yes/0 blocking`。review206 B-1 已由六个缺失历史文件的实际字节与SHA证据关闭；没有生产实现变更。回复 SHA `3e7b4c0a23487dde16e147232ff0b5770acc5252e7dd6831a958168c0590169d`。仅为本地复审PASS，不授权执行。
- **2026-11-04 review208 — A4 execution chain V2 PASS**：fresh Anthropic `claude-opus-5-5` / cross-family，`PASS/SCOPE_COMPLETE=yes/0 blocking`。timeout起点回归已修，草案仍因K未冻结等门禁不可执行。回复 SHA `d8eb9a310b15e517db9f6745be6bbcf97a234eb4a2b9ef1e8ae97a7de380654b`；不授权A4或GPU。
- **2026-11-04 review209 — Read2 catalog refresh V2 PASS / still non-executable**：fresh Anthropic `claude-opus-5-5` / cross-family，`PASS/SCOPE_COMPLETE=yes/0 blocking`。三项缺口精确且fail-closed，catalog仍不可执行；回复 SHA `9d6e1e0cc9d5f252a924fa84ac2febe7f50701fab0ad5e45d9da2c6da5864a8b`。不授权读取二、K、A4、服务器或GPU。
- **2026-11-04 review210 — First historical D0 metadata execution evidence BLOCK / local evidence-only closure prepared**：fresh Anthropic `claude-opus-5-5` / Claude family / cross-family，HTTP200、`end_turn`、`BLOCK/SCOPE_COMPLETE=yes/1 blocking`；request id `req_011CghKobFQKBthcAVprUiM1`，response/raw SHA `ff2545458ab3c254065f92c09f580480fb771fbaa4f6eab66460e11dbbc7d386` / `a2f9b4b37251fb858a1ec9915fb9c27a24067836c6e626c450f2aa1ab3d1a20a`。唯一blocking不是代码或远端结果，而是交审包漏了编号提问、item3 hold解释、最终确认的前后时间和字段映射。原始thread证据已只读恢复为`APPROVAL_CONTEXT_RECOVERY_V1.json` SHA `0dac2186…f670`：最终确认在hold解释后、policy init前约74秒。review210本身仍是BLOCK；未追加付费调用、未record-result、hold继续保留。Non-blocking四项：约4分钟服务器时钟偏差、pre-review/request状态文字边界、未单独交post-close policy、base64 stdout只以派生文本与hash交审。本轮仅记录/披露，不扩修。
- **2026-11-04 review211 — First historical D0 metadata evidence B-1 closure PASS**：fresh Anthropic `claude-opus-5-5` / Claude family / cross-family，HTTP200、`end_turn`、`PASS/SCOPE_COMPLETE=yes/0 blocking`；request id `req_011CghLmnW8o3qwNd5p2idiF`，response/raw SHA `1f650375c3a6a06eb1c39acd2a076b3f32ebb6d868170f4cfb323cdc0e76ff24` / `99a6a31e5232b55d75c295911f4729c97643368e1205003f268bef52153ed04d`。reviewer逐项确认原始四项prompt、partial confirmation、item3 hold解释、随后的`确认`、74.055386秒init前关系及APPROVAL字段映射，明确`Review210 B-1 is closed`且无新blocking。N1–N5及既有NB1–NB4保留。review211不授权服务器、policy mutation、record-result或hold release；需用户/政策所有者另行closeout。
- **2026-11-04 review212 — V0R01 exact preserved-failure retry bundle PASS**：fresh Anthropic `claude-opus-5-5` / Claude family / cross-family，HTTP200、`end_turn`、`PASS/SCOPE_COMPLETE=yes/0 blocking`；request id `req_011CghQ6ThREqfkf9cEb6k9c`，response/raw SHA `d54f35a9de05875667fddb170f563087b6f167c280f9820a229ddd7dc1403e63` / `f57bc6c2635020261a6fc2556caa7731d5aeeb5ca7082f032863141082684150`。reviewer确认parent/ledger266/sidecar/request/policy/tool/time和one-parent语义闭环，并确认v0r02须在v0r01成功后重建。用量input/output/thinking=`131627/11011/5566`，估算费用US$`0.746728`，无重试。六项non-blocking保留；最终用户批准须显式绑定sidecar `9e1a437e…ba86`、attempt ID和request `69a85b92…95be`。该PASS不授权policy、服务器、retry、真实数据或GPU。
- **review213 — v0r02b exact preserved-failure retry bundle** (`2026-11-04`): Anthropic Claude Opus 5.5, fresh, cross-family, HTTP200/end_turn；`PASS`, scope complete, 0 blocking。Response SHA `6815501d0b67500b68901156a3e2fe7986b2440038f7a4eea2d1230f887b3b8a`; raw SHA `923404674332bce3a609009b9d71984391004e5c0788a5a0b32a3931fae30add`; request id `req_011CghTttfy4F6zWEWKKr1ZT`; estimated cost US$0.803572; no retry。六项non-blocking见`POST_20261104_V0R02_REBUILD_REV268_V1/CLAUDE_OPUS55_EXACT_BUNDLE_PASS_REPORT_V1.md`。PASS仅覆盖精确本地bundle/request，不授权执行。

## 2026-11-05 — review214：读取二最终catalog紧凑包 fresh Claude API BLOCK

- 审查者：Anthropic Claude Opus 5.5（API字段`claude-opus-5-5`），Claude family；fresh single-turn、read-only、cross-family。
- 结论：`BLOCK/SCOPE_COMPLETE=no/3 blocking`；request id `req_011CgjrJWUiYxc8W6DeVJeXe`；response/raw SHA `10c6d5f…4d71` / `ba0da1ec…f069`。
- B1/B2/B3分别是：缺tool-capable逐文件SHA证据、七位时间戳ATTEMPT1未固定、真实policy无read2条目证据缺失。
- 用量input/output/thinking=`491003/9995/4898`，估算US$`2.163912`；无重试。

## 2026-11-05 — review215：读取二B1/B2/B3证据修复 fresh Claude API重审PASS

- 审查者：Anthropic Claude Opus 5.5（API字段`claude-opus-5-5`），Claude family；fresh single-turn、read-only、cross-family。
- 结论：`PASS/SCOPE_COMPLETE=yes/0 blocking`；request id `req_011CgjrxjUd2dyfaZ2eWpB3c`；response/raw SHA `b2583363…07be` / `382c475c…edf`。
- B1由固定旧33文件spec的tool-capable逐文件SHA证书关闭；B2由原七位catalog、原partial pins及原preparer本地exit2逐字stderr复现关闭；B3由固定真实policy SHA和无read2条目/候选标识证书关闭。
- 用量input/output/thinking=`616660/6709/3354`，估算US$`2.600820`；无重试。
- 六项non-blocking仅登记，不进本轮修复；PASS仅关闭本地工程复审，不授权读取二、服务器、policy、K冻结、A4、GPU或训练。
- 归档：`.aris/traces/research-review/2026-11-05_run01/001-*`与`002-*`。
