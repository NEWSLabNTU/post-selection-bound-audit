# CL141：把登记文件推送到 GitHub 私有仓库（第 1 次推送）

## 任务

把一个已经准备好的文件夹**原样**提交并推送到一个 GitHub 私有仓库，作为外部时间戳。文件清单已经固定，你不需要挑选、修改或整理任何文件。

- 源文件夹（只读）：`D:\Codex\2026-10-23\task-5\cl141_timestamp_repo\staging\`
- 仓库：`https://github.com/YatmingLuk/agent-selection-audit-registrations`（私有，已有一个初始提交，含 `README.md`）
- 工作目录（新建）：`D:\Codex\2026-10-23\task-5\cl141_timestamp_repo\repo\`
- 使用本机已配置好的 git 凭据（用户已批准用于这一个仓库的这一次推送）。不新建 token，不改全局 git 配置，不把任何凭据写进文件或输出。

## 步骤（按顺序，任何一步的核对不过就停下报告，不要自行修复）

1. 核对源文件夹：
   - `staging\SHA256SUMS.txt` 的 SHA-256 必须是 `862a9f93bf8f806c85204cf1096e675f33ec4e7abbab028d5c2395bb8483852c`。
   - `SHA256SUMS.txt` 有 67 行。逐行重算 `staging\` 下对应文件的 SHA-256，必须全部一致。
   - `staging\` 下的文件总数必须是 68（67 个列出的文件加 `SHA256SUMS.txt` 自己），没有多余文件。
2. `git clone https://github.com/YatmingLuk/agent-selection-audit-registrations.git "D:\Codex\2026-10-23\task-5\cl141_timestamp_repo\repo"`。
   - 确认当前分支是默认分支，工作区干净，仓库里除 `.git` 外只有 `README.md`（可能还有 `LICENSE` 或 `.gitignore`）。如果还有别的文件，停下报告。
3. 在仓库里执行（只对这个仓库生效，不加 `--global`）：
   - `git config core.autocrlf false`
   - `git config core.quotepath false`
4. 把 `staging\` 下的全部内容（5 个子文件夹、`INDEX.md`、`SHA256SUMS.txt`）复制到 `repo\` 根目录，保持目录结构和文件名不变。不要复制 `staging` 这一层目录本身。不动仓库已有的 `README.md`。
5. 在 `repo\` 里按 `SHA256SUMS.txt` 再逐行核对一次，必须 67 行全部一致。
6. `git add -A`，然后看 `git status --porcelain`：必须正好是 68 个新增文件（状态 `A`），没有修改（`M`）或删除（`D`）。
7. 提交，提交信息用下面这三行原文：

   ```
   Registration records, push 1 (2026-11-13)

   67 files, byte-exact copies; SHA256SUMS.txt sha256 862a9f93bf8f806c85204cf1096e675f33ec4e7abbab028d5c2395bb8483852c
   ```

8. `git push origin HEAD`。普通推送，**不用** `--force`，不建新分支，不打 tag，不开 PR。
9. 推送后核对：
   - `git status` 显示与远端一致，没有未推送的提交；
   - `git ls-tree -r HEAD --name-only` 的条目数是 68 加仓库原有文件数；
   - 新克隆一份到临时目录 `D:\Codex\2026-10-23\task-5\cl141_timestamp_repo\verify\`，在里面按 `SHA256SUMS.txt` 逐行核对，67 行全部一致。这一步是为了确认 Git 没有改换行符。

## 禁止

- 不修改、不重命名、不删除 `staging\` 里的任何文件；不"顺手"修格式、换行符或编码。
- 不向仓库添加清单以外的任何文件（不加 `.gitattributes`、`.gitignore`、CI 配置等）。
- 不改仓库的可见性、设置、分支保护；不改 `README.md`。
- 不用 `--force`、`--amend`、`rebase`、`reset --hard`。
- 不写额外的脚本或测试文件到 `T5` 下（临时核对脚本可以放在系统临时目录）。
- 推送被拒绝、要求登录或弹出认证窗口时，停下报告，不要换别的认证方式重试。

## 回报

写 `D:\Codex\2026-10-23\task-5\cl141_timestamp_repo\REPORT_CL141.md`，并在回复里给出：
- 提交的完整哈希（40 位）和 `git log -1 --format=%cI` 的提交时间；
- 推送命令的输出（最后几行）；
- 第 1、5、9 步核对各自的结果（几行一致）；
- 任何与本文不符的情况。
