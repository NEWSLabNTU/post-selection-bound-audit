# CL489：登记文件第 59 次推送（投影—正负号确认性附录 v0.10 及其实现的冻结；push 58 勘误。早于本附录的任何开发集真值读取和任何站点真值读取）

执行方：Codex，做过第 58 次推送的会话（最近交付 `cl479_push58\REPORT_CL479_PUSH58.md`）；不在了就开新会话。审查方派发，2026-11-22 15:22（UTC+08:00）。不要使用 workflow skill、子代理或多代理编排。

**用户把本派发发出，即构成他对这次推送内容的批准，包括冻结记录所列文件的确切字节。**

## 任务

把已经准备好的文件夹**原样**加进 CL141 建的本地仓库，提交并推送。文件清单已固定，不挑选、不修改、不整理。只新增文件，不改、不删仓库里已有的任何文件。

- 源文件夹（只读）：`D:\Codex\2026-10-23\task-5\cl489_push59\staging\push59_2026-11-22\`
- 本地仓库：`D:\Codex\2026-10-23\task-5\cl141_timestamp_repo\repo\`
- 远端：`https://github.com/YatmingLuk/agent-selection-audit-registrations`
- 凭据与配置：使用本机已配置好的 git 凭据和仓库级配置。不改全局配置，不新建 token，不把凭据写进任何文件或输出。

## 步骤（按顺序；任何一步核对不过就停下报告，不要自行修复）

1. **核对源文件夹。**
   - `push59_2026-11-22\SHA256SUMS_push59.txt` 的 SHA-256 必须是 `516de139e03b6c317213282161e874acf22c4f6859c47fbad8ad358d32e50ade`。
   - 清单共 12 行，逐行重算，全部一致。
   - 文件夹下文件总数是 13（12 个列出的文件加清单自己），没有多余文件。
   - 清单里这三份的摘要必须是：
     - `FREEZE_RECORD_PROJECTION_SIGN_v0_10.md`：`3fb122e495c6e212b006673f8f90e2275ccc200184d2c27892f4bac2fb454bbf`；
     - `cl486_projection_sign_v0_4/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md`：`3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b`；
     - `cl488_projection_sign_core/cl485_core.py`：`67a947f1ea1b63dbfa9531065381027d3f587f0ff3749eae3334b277743cc685`。
2. **核对本地仓库的起点。**
   - `git config core.autocrlf` 输出 `false`；`user.name` 与 `user.email` 有值，不要改。
   - `git status --porcelain` 为空。
   - 执行 `git fetch origin` 后，`git rev-parse HEAD` 与 `git rev-parse origin/main` 都等于 `54160bbaa6a551a3cea50c8221f2235990d45854`（第 58 次推送）。远端若有别的新提交，停下报告。
   - 仓库根目录下不存在 `push59_2026-11-22`。
3. 把 `push59_2026-11-22` 整个复制到仓库根目录，保持目录结构与文件名。
4. 在 `repo\push59_2026-11-22\` 里按清单逐行再核一次，12 行全部一致。
5. 执行 `git add -A`。之后 `git status --porcelain` 必须正好是 13 个新增文件（状态 `A`），路径都以 `push59_2026-11-22/` 开头，没有 `M` 或 `D`。
6. 提交，提交信息用下面三行原文：

   ```
   Registration records, push 59 (2026-11-22): freeze of the projection-sign confirmatory addendum v0.10 with implementation specification v1 and module cl485_core.py (anchor step 1 passed without truth), before any development-truth access for this addendum and before any truth read at its confirmatory sites; rulings of 12:31 and 13:08; push-58 errata

   12 files + SHA256SUMS_push59.txt (sha256 516de139e03b6c317213282161e874acf22c4f6859c47fbad8ad358d32e50ade); README_push59.md states what is fixed; no data, predictions, labels or truth
   ```

7. 执行 `git push origin HEAD`。普通推送：不用 `--force`，不建分支，不打 tag，不开 PR。
8. **推送后核对。**
   - `git status -sb` 显示与 `origin/main` 一致。
   - 新克隆一份，克隆时关掉换行转换：
     `git clone -c core.autocrlf=false https://github.com/YatmingLuk/agent-selection-audit-registrations.git "D:\Codex\2026-10-23\task-5\cl489_push59\verify"`
   - 在 `verify\push59_2026-11-22\` 里按清单逐行核对，12 行全部一致。
   - 记下提交哈希与提交时间。

## 核对纪律 v1（原样适用）

1. 报不一致就停：保存第一次的原始输出，列出不一致项，停下报告。不得修改核对、文件或输入去迁就。
2. 核对脚本先定后跑。
3. 写出核对范围：比较了多少项、哪些项。
4. "已推送""已核对"必须以命令输出为据。
5. 不确定就停下问，不要猜。
6. 已交付的文件不原地改。

## 交付

`D:\Codex\2026-10-23\task-5\cl489_push59\REPORT_CL489_PUSH59.md`，写明每一步的结果、提交哈希与时间（UTC+08:00），以及克隆核对的结果。
