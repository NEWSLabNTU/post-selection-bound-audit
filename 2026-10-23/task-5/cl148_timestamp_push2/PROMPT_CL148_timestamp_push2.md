# CL148：登记文件第 2 次推送（冻结版修订稿及其依据）

## 任务

把一个已经准备好的文件夹**原样**加进 CL141 用过的那个本地仓库，提交并推送。文件清单已固定，你不需要挑选、修改或整理任何文件。只新增文件，不改、不删仓库里已有的任何文件。

- 源文件夹（只读）：`D:\Codex\2026-10-23\task-5\cl148_timestamp_push2\staging\push2_2026-11-13\`
- 本地仓库（CL141 建的，沿用）：`D:\Codex\2026-10-23\task-5\cl141_timestamp_repo\repo\`
- 远端：`https://github.com/YatmingLuk/agent-selection-audit-registrations`
- 使用本机已配置好的 git 凭据和这个仓库里已有的仓库级配置（作者身份、`core.autocrlf false`）。不改全局配置，不新建 token，不把凭据写进任何文件或输出。

## 步骤（按顺序，任何一步的核对不过就停下报告，不要自行修复）

1. 核对源文件夹：
   - `push2_2026-11-13\SHA256SUMS_push2.txt` 的 SHA-256 必须是 `290059e0cf4f8f7ff34a41d3eb92840d40a8a531ff469fcebf9f9d95095fdf17`。
   - 该清单有 26 行；逐行重算，26 行全部一致。
   - 文件夹下文件总数是 27（26 个列出的文件加清单自己），没有多余文件。
   - 清单里 `amendment_stage2/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md` 一行的哈希必须是 `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd`。
2. 在本地仓库里核对起点：
   - `git config core.autocrlf` 输出 `false`；`git config user.name` 与 `git config user.email` 有值（不要改它们）。
   - `git status --porcelain` 为空。
   - `git fetch origin`，然后 `git rev-parse HEAD` 与 `git rev-parse origin/main` 都等于 `a5b4c5155af24c015ef56466e823332054ac925d`。远端有别的新提交就停下报告。
   - 仓库根目录下不存在 `push2_2026-11-13`。
3. 把源文件夹 `push2_2026-11-13` 整个复制到仓库根目录（结果是 `repo\push2_2026-11-13\...`），保持目录结构和文件名不变。
4. 在 `repo\push2_2026-11-13\` 里按 `SHA256SUMS_push2.txt` 再逐行核对，26 行全部一致。
5. `git add -A`，然后 `git status --porcelain`：必须正好是 27 个新增文件（状态 `A`），路径都以 `push2_2026-11-13/` 开头，没有修改（`M`）或删除（`D`）。
6. 提交，提交信息用下面三行原文：

   ```
   Registration records, push 2 (2026-11-13): frozen Stage 2 amendment v1.0

   26 files + SHA256SUMS_push2.txt (sha256 290059e0cf4f8f7ff34a41d3eb92840d40a8a531ff469fcebf9f9d95095fdf17); frozen amendment sha256 9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd
   ```

7. `git push origin HEAD`。普通推送，不用 `--force`，不建分支，不打 tag，不开 PR。
8. 推送后核对：
   - `git status -sb` 显示与 `origin/main` 一致；
   - 新克隆一份做字节核对，**克隆时就关掉换行转换**：
     `git clone -c core.autocrlf=false https://github.com/YatmingLuk/agent-selection-audit-registrations.git "D:\Codex\2026-10-23\task-5\cl148_timestamp_push2\verify"`
     在 `verify\push2_2026-11-13\` 里按 `SHA256SUMS_push2.txt` 逐行核对，26 行全部一致；
   - 顺带在 `verify\` 根目录按第 1 次推送的 `SHA256SUMS.txt` 逐行核对（67 行），把结果一并报告。上次的核对因为克隆时做了换行转换没有做成，这次补上。

## 禁止

- 不修改、不重命名、不删除源文件夹和仓库里已有的任何文件；不"顺手"修格式、换行符或编码。
- 不向仓库添加清单以外的任何文件。
- 不改仓库的可见性、设置；不用 `--force`、`--amend`、`rebase`、`reset --hard`。
- 推送被拒绝、要求登录或弹出认证窗口时，停下报告，不换别的认证方式重试。

## 回报

写 `D:\Codex\2026-10-23\task-5\cl148_timestamp_push2\REPORT_CL148.md`（这个报告文件要写），并在回复里给出：提交的 40 位哈希和 `git log -1 --format=%cI` 的时间；推送输出的最后几行；第 1、4、8 步核对各自的结果（含第 1 次推送那 67 行的结果）；任何与本文不符的情况。
