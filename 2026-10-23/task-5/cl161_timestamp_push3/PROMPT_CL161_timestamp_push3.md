# CL161：登记文件第 3 次推送（策略阶段登记冻结版、补充说明与种子 2 的记录）

## 任务

把一个已经准备好的文件夹**原样**加进 CL141、CL148 用过的那个本地仓库，提交并推送。文件清单已固定，你不需要挑选、修改或整理任何文件。只新增文件，不改、不删仓库里已有的任何文件。

- 源文件夹（只读）：`D:\Codex\2026-10-23\task-5\cl161_timestamp_push3\staging\push3_2026-11-13\`
- 本地仓库（CL141 建的，沿用）：`D:\Codex\2026-10-23\task-5\cl141_timestamp_repo\repo\`
- 远端：`https://github.com/YatmingLuk/agent-selection-audit-registrations`
- 使用本机已配置好的 git 凭据和这个仓库里已有的仓库级配置（作者身份、`core.autocrlf false`）。不改全局配置，不新建 token，不把凭据写进任何文件或输出。

## 步骤（按顺序，任何一步的核对不过就停下报告，不要自行修复）

1. 核对源文件夹：
   - `push3_2026-11-13\SHA256SUMS_push3.txt` 的 SHA-256 必须是 `76d7361287bc8581c77a63e0a902c9a83fa356d01e5d090e0ec866ab0d71d3c7`。
   - 该清单有 42 行；逐行重算，42 行全部一致。
   - 文件夹下文件总数是 43（42 个列出的文件加清单自己），没有多余文件。
   - 清单里 `policy_stage/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md` 一行的哈希必须是 `3e59ed9967e2060c440ea8218d9bba2c4b76680cae951f9dc4c8bf7f5a8945de`；`policy_stage/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_01.md` 一行必须是 `1deccd58c35c40fbef5b0b2b7773e4364b2e58c0907cc89255fd68250c220712`。
2. 在本地仓库里核对起点：
   - `git config core.autocrlf` 输出 `false`；`git config user.name` 与 `git config user.email` 有值（不要改它们）。
   - `git status --porcelain` 为空。
   - `git fetch origin`，然后 `git rev-parse HEAD` 与 `git rev-parse origin/main` 都等于 `b16c4bd2a1c320a4375d0ba569f339a57fdb217b`。远端有别的新提交就停下报告。
   - 仓库根目录下不存在 `push3_2026-11-13`。
3. 把源文件夹 `push3_2026-11-13` 整个复制到仓库根目录（结果是 `repo\push3_2026-11-13\...`），保持目录结构和文件名不变。
4. 在 `repo\push3_2026-11-13\` 里按 `SHA256SUMS_push3.txt` 再逐行核对，42 行全部一致。
5. `git add -A`，然后 `git status --porcelain`：必须正好是 43 个新增文件（状态 `A`），路径都以 `push3_2026-11-13/` 开头，没有修改（`M`）或删除（`D`）。
6. 提交，提交信息用下面三行原文：

   ```
   Registration records, push 3 (2026-11-13): frozen policy-stage registration v1.0

   42 files + SHA256SUMS_push3.txt (sha256 76d7361287bc8581c77a63e0a902c9a83fa356d01e5d090e0ec866ab0d71d3c7); frozen policy-stage registration sha256 3e59ed9967e2060c440ea8218d9bba2c4b76680cae951f9dc4c8bf7f5a8945de
   ```

7. `git push origin HEAD`。普通推送，不用 `--force`，不建分支，不打 tag，不开 PR。
8. 推送后核对：
   - `git status -sb` 显示与 `origin/main` 一致；
   - 新克隆一份做字节核对，**克隆时就关掉换行转换**：
     `git clone -c core.autocrlf=false https://github.com/YatmingLuk/agent-selection-audit-registrations.git "D:\Codex\2026-10-23\task-5\cl161_timestamp_push3\verify"`
     在 `verify\push3_2026-11-13\` 里按 `SHA256SUMS_push3.txt` 逐行核对，42 行全部一致；
   - 顺带在 `verify\push2_2026-11-13\` 里按 `SHA256SUMS_push2.txt` 逐行核对（26 行），确认前一次推送的内容没有被改动。

## 禁止

- 不修改、不重命名、不删除源文件夹和仓库里已有的任何文件；不"顺手"修格式、换行符或编码。
- 不向仓库添加清单以外的任何文件。
- 不改仓库的可见性、设置；不用 `--force`、`--amend`、`rebase`、`reset --hard`。
- 推送被拒绝、要求登录或弹出认证窗口时，停下报告，不换别的认证方式重试。

## 回报

写 `D:\Codex\2026-10-23\task-5\cl161_timestamp_push3\REPORT_CL161.md`（这个报告文件要写），并在回复里给出：提交的 40 位哈希和 `git log -1 --format=%cI` 的时间；推送输出的最后几行；第 1、4、8 步核对各自的结果（含第 2 次推送那 26 行的结果）；任何与本文不符的情况。
