# CL479：登记文件第 58 次推送（CL308 第三颗种子的方案 A 偏离与第二波裁定；盲终拟合 v5 代码冻结记录；Wayformer 训练设置；CL286 第 7 版范围；CL474 事先写定的读法。早于 20261008 的任何正幅预测，早于盲终拟合的任何真实启动，早于 CL474 的任何统计量）

执行方：Codex，做过第 57 次推送的那个会话最好（最近交付 `cl459_push57_and_cl449_supplement\REPORT_CL459_PUSH57.md`）；不在了就开新会话。审查方派发，2026-11-22 11:30（UTC+08:00）。不要使用 workflow skill、子代理或多代理编排。

**用户把本派发发出，即构成他对这次推送内容的批准。**

## 任务

把已经准备好的文件夹**原样**加进 CL141 建的本地仓库，提交并推送。文件清单已固定，不挑选、不修改、不整理。只新增文件，不改、不删仓库里已有的任何文件。

- 源文件夹（只读）：`D:\Codex\2026-10-23\task-5\cl479_push58\staging\push58_2026-11-22\`
- 本地仓库：`D:\Codex\2026-10-23\task-5\cl141_timestamp_repo\repo\`
- 远端：`https://github.com/YatmingLuk/agent-selection-audit-registrations`
- 凭据与配置：使用本机已配置好的 git 凭据和仓库级配置（作者身份、`core.autocrlf false`）。不改全局配置，不新建 token，不把凭据写进任何文件或输出。

## 步骤（按顺序；任何一步核对不过就停下报告，不要自行修复）

1. **核对源文件夹：**
   - `push58_2026-11-22\SHA256SUMS_push58.txt` 的 SHA-256 必须是 `65b58deeab8d6f964bb9ad7bc917dee0588f00f9dbd2fd7180f625e0e40ffc55`。
   - 清单共 27 行，逐行重算，全部一致。
   - 文件夹下文件总数是 28（27 个列出的文件加清单自己），没有多余文件。
   - 清单里这三份的摘要必须是：
     - `README_push58.md`：`88c332b078c0a9aba60091102186edb5a6973752dd01d673e7bc8bca2e8e31a6`；
     - `cl477_cl308_wave2/RULINGS_2026-11-22_0100_cl308_wave2.md`：`903fb437b70fc68b2dcd2e73aa8e3349a8000076f7a36b2562707b9fdaab3756`；
     - `cl308_womd_noise_controls_presealing/wave2/records/DEVIATION_WAVE2.md`：`06e8668acb72c168615a90ad1b43330755309871b3c6d62290d5cda2991b6349`。
2. **核对本地仓库的起点：**
   - `git config core.autocrlf` 输出 `false`；`user.name` 与 `user.email` 有值，不要改。
   - `git status --porcelain` 为空。
   - 执行 `git fetch origin` 后，`git rev-parse HEAD` 与 `git rev-parse origin/main` 都等于 `277c9aaa9762d675dc0961a467c34eb978656388`（第 57 次推送）。远端若有别的新提交，停下报告。
   - 仓库根目录下不存在 `push58_2026-11-22`。
3. 把 `push58_2026-11-22` 整个复制到仓库根目录，保持目录结构与文件名。
4. 在 `repo\push58_2026-11-22\` 里按清单逐行再核一次，27 行全部一致。
5. 执行 `git add -A`。之后 `git status --porcelain` 必须正好是 28 个新增文件（状态 `A`），路径都以 `push58_2026-11-22/` 开头，没有 `M` 或 `D`。
6. 提交，提交信息用下面三行原文：

   ```
   Registration records, push 58 (2026-11-22): CL308 plan A for the third WOMD seed (seed 20261008 appended to three files only; first two seeds' predictions kept; disclosed deviation), the wave-2 run plan, the 2026-11-22 01:00 rulings and the wave-2 deviation record, before any positive prediction of seed 20261008; the code-freeze record of the blind full-development final fit v5, before any real launch; Wayformer training settings; CL286 revision 07 scope; the CL474 dispatch with readings written before any of its statistics

   27 files + SHA256SUMS_push58.txt (sha256 65b58deeab8d6f964bb9ad7bc917dee0588f00f9dbd2fd7180f625e0e40ffc55); README_push58.md states what is fixed; no data, predictions, labels or truth
   ```

7. 执行 `git push origin HEAD`。普通推送：不用 `--force`，不建分支，不打 tag，不开 PR。
8. **推送后核对：**
   - `git status -sb` 显示与 `origin/main` 一致。
   - 新克隆一份，克隆时关掉换行转换：
     `git clone -c core.autocrlf=false https://github.com/YatmingLuk/agent-selection-audit-registrations.git "D:\Codex\2026-10-23\task-5\cl479_push58\verify"`
     在 `verify\push58_2026-11-22\` 里按清单逐行核对，27 行全部一致。
   - 记下提交哈希与提交时间。

## 交付

`D:\Codex\2026-10-23\task-5\cl479_push58\REPORT_CL479_PUSH58.md`，写明：
- 每一步的结果；
- 提交哈希与时间（UTC+08:00）；
- 克隆核对的结果。

**不要**写 `cl477_cl308_wave2\PUSH58_DONE.md`。那个文件由审查方核过你的回报后写。
