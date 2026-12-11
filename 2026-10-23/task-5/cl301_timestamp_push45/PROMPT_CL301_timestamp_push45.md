# CL301：登记文件第 45 次推送（WOMD 补充说明 04 草稿 v0.5、对两份 Codex 复审的处理与 22:50 的裁定；早于任何 WOMD 评估真值读取）

执行方：Codex。审查方派发，2026-11-18。

## 任务

把一个已经准备好的文件夹**原样**加进 CL141 建的、此前 44 次推送用过的那个本地仓库，提交并推送。文件清单已固定，你不需要挑选、修改或整理任何文件。只新增文件，不改、不删仓库里已有的任何文件。

- 源文件夹（只读）：`D:\Codex\2026-10-23\task-5\cl301_timestamp_push45\staging\push45_2026-11-18\`
- 本地仓库（沿用）：`D:\Codex\2026-10-23\task-5\cl141_timestamp_repo\repo\`
- 远端：`https://github.com/YatmingLuk/agent-selection-audit-registrations`
- 使用本机已配置好的 git 凭据和这个仓库里已有的仓库级配置（作者身份、`core.autocrlf false`）。不改全局配置，不新建 token，不把凭据写进任何文件或输出。

## 步骤（按顺序，任何一步的核对不过就停下报告，不要自行修复）

1. 核对源文件夹：
   - `push45_2026-11-18\SHA256SUMS_push45.txt` 的 SHA-256 必须是 `717cf5ab8e6f1a0488e5ef291d892b131239547268e5668b443aada6d6eda8e6`。
   - 该清单有 9 行；逐行重算，9 行全部一致。
   - 文件夹下文件总数是 10（9 个列出的文件加清单自己），没有多余文件。全部是文本文件。
2. 在本地仓库里核对起点：
   - `git config core.autocrlf` 输出 `false`；`git config user.name` 与 `git config user.email` 有值（不要改它们）。
   - `git status --porcelain` 为空。
   - `git fetch origin`，然后 `git rev-parse HEAD` 与 `git rev-parse origin/main` 都等于 `a5dd3831a5da26d93c843869267a2e337b1c0834`。远端有别的新提交就停下报告。
   - 仓库根目录下不存在 `push45_2026-11-18`。
3. 把源文件夹 `push45_2026-11-18` 整个复制到仓库根目录（结果是 `repo\push45_2026-11-18\...`），保持目录结构和文件名不变。
4. 在 `repo\push45_2026-11-18\` 里按 `SHA256SUMS_push45.txt` 再逐行核对，9 行全部一致。
5. `git add -A`，然后 `git status --porcelain`：必须正好是 10 个新增文件（状态 `A`），路径都以 `push45_2026-11-18/` 开头，没有修改（`M`）或删除（`D`）。
6. 提交，提交信息用下面三行原文：

   ```
   Registration records, push 45 (2026-11-18): draft v0.5 of addendum 04 to the WOMD registration (revised after an independent review of v0.4: window numbering of the noise-control streams on the label-free superset, single label read per seed, rules for seeds failing the usability gate, readings limited to what each state supports, forecasts listed with the event and level originally asked; before any WOMD evaluation label is read), the user's ruling of 22:50, the reviewer's handling of two independent reviews, and the dispatches for the port specification v0.2 and for the review of v0.5

   9 files + SHA256SUMS_push45.txt (sha256 717cf5ab8e6f1a0488e5ef291d892b131239547268e5668b443aada6d6eda8e6); README_push45.md states what is fixed; HASHES_OF_FILES_NOT_INCLUDED.txt lists hashes of files referred to but not included
   ```

7. `git push origin HEAD`。普通推送，不用 `--force`，不建分支，不打 tag，不开 PR。
8. 推送后核对：
   - `git status -sb` 显示与 `origin/main` 一致；
   - 新克隆一份做字节核对，**克隆时就关掉换行转换**：
     `git clone -c core.autocrlf=false https://github.com/YatmingLuk/agent-selection-audit-registrations.git "D:\Codex\2026-10-23\task-5\cl301_timestamp_push45\verify"`
     在 `verify\push45_2026-11-18\` 里按 `SHA256SUMS_push45.txt` 逐行核对，9 行全部一致；
   - 顺带在 `verify\push44_2026-11-18\` 里按 `SHA256SUMS_push44.txt` 逐行核对（5 行），确认前一次推送的内容没有被改动。

## 禁止

- 不修改、不重命名、不删除源文件夹和仓库里已有的任何文件；不"顺手"修格式、换行符或编码。
- 不向仓库添加清单以外的任何文件。
- 不改仓库的可见性、设置；不用 `--force`、`--amend`、`rebase`、`reset --hard`。
- 推送被拒绝、要求登录或弹出认证窗口时，停下报告，不换别的认证方式重试。
- 不做本文没有列出的任何测试、检查或整理。
- 不连接任何服务器。
- 提交时间很重要：完成推送后不要拖延回报。

## 回报

写 `D:\Codex\2026-10-23\task-5\cl301_timestamp_push45\REPORT_CL301.md`，并在回复里给出：提交的 40 位哈希和 `git log -1 --format=%cI` 的时间；推送输出的最后几行；第 1、4、8 步核对各自的结果（含第 44 次推送那 5 行的结果）；任何与本文不符的情况。
