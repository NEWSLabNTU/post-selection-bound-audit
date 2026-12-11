# CL235：登记文件第 22 次推送（四份草稿：WOMD 事先预测、训练暴露检验设计、策略阶段补充说明 05、主模型噪声对照的核对记录；早于任何策略收益被查看、早于任何 WOMD 评估结果）

执行方：Codex。审查方派发，2026-11-17。

## 任务

把一个已经准备好的文件夹**原样**加进 CL141 建的、此前 21 次推送用过的那个本地仓库，提交并推送。文件清单已固定，你不需要挑选、修改或整理任何文件。只新增文件，不改、不删仓库里已有的任何文件。

- 源文件夹（只读）：`D:\Codex\2026-10-23\task-5\cl235_timestamp_push22\staging\push22_2026-11-17\`
- 本地仓库（沿用）：`D:\Codex\2026-10-23\task-5\cl141_timestamp_repo\repo\`
- 远端：`https://github.com/YatmingLuk/agent-selection-audit-registrations`
- 使用本机已配置好的 git 凭据和这个仓库里已有的仓库级配置（作者身份、`core.autocrlf false`）。不改全局配置，不新建 token，不把凭据写进任何文件或输出。

## 步骤（按顺序，任何一步的核对不过就停下报告，不要自行修复）

1. 核对源文件夹：
   - `push22_2026-11-17\SHA256SUMS_push22.txt` 的 SHA-256 必须是 `3bc3f5359ff7e5047b9781fce1ab249a5e8e4c8e1ae06c9ba4993754bc2c287d`。
   - 该清单有 5 行；逐行重算，5 行全部一致。
   - 文件夹下文件总数是 6（5 个列出的文件加清单自己），没有多余文件。全部是文本文件。
2. 在本地仓库里核对起点：
   - `git config core.autocrlf` 输出 `false`；`git config user.name` 与 `git config user.email` 有值（不要改它们）。
   - `git status --porcelain` 为空。
   - `git fetch origin`，然后 `git rev-parse HEAD` 与 `git rev-parse origin/main` 都等于 `76b537d891835dddb4607640016ec0214e2046df`。远端有别的新提交就停下报告。
   - 仓库根目录下不存在 `push22_2026-11-17`。
3. 把源文件夹 `push22_2026-11-17` 整个复制到仓库根目录（结果是 `repo\push22_2026-11-17\...`），保持目录结构和文件名不变。
4. 在 `repo\push22_2026-11-17\` 里按 `SHA256SUMS_push22.txt` 再逐行核对，5 行全部一致。
5. `git add -A`，然后 `git status --porcelain`：必须正好是 6 个新增文件（状态 `A`），路径都以 `push22_2026-11-17/` 开头，没有修改（`M`）或删除（`D`）。
6. 提交，提交信息用下面三行原文：

   ```
   Registration records, push 22 (2026-11-17): four unfrozen drafts written before any policy gain has been viewed and before any evaluation output of the WOMD-trained predictors exists: prior predictions for the WOMD replication (additivity, cross-seed stability), a training-exposure test design (crossover retraining, isolated selector folds, stratified confirmation report), policy-stage addendum 05 draft (difficulty-only references, conditional analyses), and a check record on the missing matched-search null for the main models

   5 files + SHA256SUMS_push22.txt (sha256 3bc3f5359ff7e5047b9781fce1ab249a5e8e4c8e1ae06c9ba4993754bc2c287d); all files are drafts, none is frozen
   ```

7. `git push origin HEAD`。普通推送，不用 `--force`，不建分支，不打 tag，不开 PR。
8. 推送后核对：
   - `git status -sb` 显示与 `origin/main` 一致；
   - 新克隆一份做字节核对，**克隆时就关掉换行转换**：
     `git clone -c core.autocrlf=false https://github.com/YatmingLuk/agent-selection-audit-registrations.git "D:\Codex\2026-10-23\task-5\cl235_timestamp_push22\verify"`
     在 `verify\push22_2026-11-17\` 里按 `SHA256SUMS_push22.txt` 逐行核对，5 行全部一致；
   - 顺带在 `verify\push21_2026-11-16\` 里按 `SHA256SUMS_push21.txt` 逐行核对（34 行），确认前一次推送的内容没有被改动。

## 禁止

- 不修改、不重命名、不删除源文件夹和仓库里已有的任何文件；不"顺手"修格式、换行符或编码。
- 不向仓库添加清单以外的任何文件。
- 不改仓库的可见性、设置；不用 `--force`、`--amend`、`rebase`、`reset --hard`。
- 推送被拒绝、要求登录或弹出认证窗口时，停下报告，不换别的认证方式重试。
- 不做本文没有列出的任何测试、检查或整理。
- 不读取、不打开 `cl231_policy_stage_real_run` 下的任何文件，不连接任何服务器。
- 提交时间很重要：完成推送后不要拖延回报。

## 回报

写 `D:\Codex\2026-10-23\task-5\cl235_timestamp_push22\REPORT_CL235.md`，并在回复里给出：提交的 40 位哈希和 `git log -1 --format=%cI` 的时间；推送输出的最后几行；第 1、4、8 步核对各自的结果（含第 21 次推送那 34 行的结果）；任何与本文不符的情况。
