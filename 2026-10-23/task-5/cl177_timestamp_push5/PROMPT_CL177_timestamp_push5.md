# CL177：登记文件第 5 次推送（登记修订稿补充说明 5 及其裁定，早于 CL176 的结果）

## 任务

把一个已经准备好的文件夹**原样**加进 CL141、CL148、CL161、CL171 用过的那个本地仓库，提交并推送。文件清单已固定，你不需要挑选、修改或整理任何文件。只新增文件，不改、不删仓库里已有的任何文件。

- 源文件夹（只读）：`D:\Codex\2026-10-23\task-5\cl177_timestamp_push5\staging\push5_2026-11-14\`
  （它的上一级 `staging\` 里有一个 `SUMS5.tmp`，是准备清单时留下的临时文件，不属于源文件夹，不要复制、不要动它。）
- 本地仓库（CL141 建的，沿用）：`D:\Codex\2026-10-23\task-5\cl141_timestamp_repo\repo\`
- 远端：`https://github.com/YatmingLuk/agent-selection-audit-registrations`
- 使用本机已配置好的 git 凭据和这个仓库里已有的仓库级配置（作者身份、`core.autocrlf false`）。不改全局配置，不新建 token，不把凭据写进任何文件或输出。

## 步骤（按顺序，任何一步的核对不过就停下报告，不要自行修复）

1. 核对源文件夹：
   - `push5_2026-11-14\SHA256SUMS_push5.txt` 的 SHA-256 必须是 `1b99836ed8fdfe2de4a19c152393e5dde1d19f832dfe888a5cd31ebe10da9320`。
   - 该清单有 17 行；逐行重算，17 行全部一致。
   - 文件夹下文件总数是 18（17 个列出的文件加清单自己），没有多余文件。
   - 清单里 `amendment_stage2/REGISTRATION_AMENDMENT_STAGE2_v1_0_ADDENDUM_05.md` 一行的哈希必须是 `ee328110028539bb990c8b8a0f80e653db92c9a123360d21bc3a77c5d795b18c`。
2. 在本地仓库里核对起点：
   - `git config core.autocrlf` 输出 `false`；`git config user.name` 与 `git config user.email` 有值（不要改它们）。
   - `git status --porcelain` 为空。
   - `git fetch origin`，然后 `git rev-parse HEAD` 与 `git rev-parse origin/main` 都等于 `72c26482382f4e0689b4f31580b9142fefeab2c0`。远端有别的新提交就停下报告。
   - 仓库根目录下不存在 `push5_2026-11-14`。
3. 把源文件夹 `push5_2026-11-14` 整个复制到仓库根目录（结果是 `repo\push5_2026-11-14\...`），保持目录结构和文件名不变。
4. 在 `repo\push5_2026-11-14\` 里按 `SHA256SUMS_push5.txt` 再逐行核对，17 行全部一致。
5. `git add -A`，然后 `git status --porcelain`：必须正好是 18 个新增文件（状态 `A`），路径都以 `push5_2026-11-14/` 开头，没有修改（`M`）或删除（`D`）。
6. 提交，提交信息用下面三行原文：

   ```
   Registration records, push 5 (2026-11-14): amendment addendum 5 (post hoc cross-seed additivity analysis), fixed before its results

   17 files + SHA256SUMS_push5.txt (sha256 1b99836ed8fdfe2de4a19c152393e5dde1d19f832dfe888a5cd31ebe10da9320); addendum 5 sha256 ee328110028539bb990c8b8a0f80e653db92c9a123360d21bc3a77c5d795b18c
   ```

7. `git push origin HEAD`。普通推送，不用 `--force`，不建分支，不打 tag，不开 PR。
8. 推送后核对：
   - `git status -sb` 显示与 `origin/main` 一致；
   - 新克隆一份做字节核对，**克隆时就关掉换行转换**：
     `git clone -c core.autocrlf=false https://github.com/YatmingLuk/agent-selection-audit-registrations.git "D:\Codex\2026-10-23\task-5\cl177_timestamp_push5\verify"`
     在 `verify\push5_2026-11-14\` 里按 `SHA256SUMS_push5.txt` 逐行核对，17 行全部一致；
   - 顺带在 `verify\push4_2026-11-14\` 里按 `SHA256SUMS_push4.txt` 逐行核对（34 行），确认前一次推送的内容没有被改动。

## 禁止

- 不修改、不重命名、不删除源文件夹和仓库里已有的任何文件；不"顺手"修格式、换行符或编码。
- 不向仓库添加清单以外的任何文件。
- 不改仓库的可见性、设置；不用 `--force`、`--amend`、`rebase`、`reset --hard`。
- 推送被拒绝、要求登录或弹出认证窗口时，停下报告，不换别的认证方式重试。
- 不做本文没有列出的任何测试、检查或整理。

- 提交时间很重要：完成推送后不要拖延回报。

## 回报

写 `D:\Codex\2026-10-23\task-5\cl177_timestamp_push5\REPORT_CL177.md`（这个报告文件要写），并在回复里给出：提交的 40 位哈希和 `git log -1 --format=%cI` 的时间；推送输出的最后几行；第 1、4、8 步核对各自的结果（含第 4 次推送那 34 行的结果）；任何与本文不符的情况。
