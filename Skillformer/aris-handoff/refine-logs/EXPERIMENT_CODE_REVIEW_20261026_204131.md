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
