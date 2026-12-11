# CL386：登记文件第 52 次推送（第 29–31 轮问询材料包定稿与全部核对记录、审查方问询前的初始看法、用户 11-19 19:08 至 11-20 01:02 的裁定、留出集登记 v0.3 与 WOMD 补充说明 04 v0.11 草稿、第 27/28 轮发出稿、CL286 与 CL308 的派发；早于第 29–31 轮的任何回答，早于任何 WOMD 评估真值读取与任何 nuPlan 留出集读取）

执行方：Codex。审查方派发，2026-11-20。不要使用 workflow skill、子代理或多代理编排。

## 任务

把一个已经准备好的文件夹**原样**加进 CL141 建的、此前 51 次推送用过的那个本地仓库，提交并推送。文件清单已固定，你不需要挑选、修改或整理任何文件。只新增文件，不改、不删仓库里已有的任何文件。

- 源文件夹（只读）：`D:\Codex\2026-10-23\task-5\cl386_timestamp_push52\staging\push52_2026-11-20\`
- 本地仓库（沿用）：`D:\Codex\2026-10-23\task-5\cl141_timestamp_repo\repo\`
- 远端：`https://github.com/YatmingLuk/agent-selection-audit-registrations`
- 使用本机已配置好的 git 凭据和这个仓库里已有的仓库级配置（作者身份、`core.autocrlf false`）。不改全局配置，不新建 token，不把凭据写进任何文件或输出。

## 步骤（按顺序，任何一步的核对不过就停下报告，不要自行修复）

1. 核对源文件夹：
   - `push52_2026-11-20\SHA256SUMS_push52.txt` 的 SHA-256 必须是 `a8e24b203ee27efbc852d5d02b153e2d93800a03f147a17043559d811711c47d`。
   - 该清单有 108 行；逐行重算，108 行全部一致。
   - 文件夹下文件总数是 109（108 个列出的文件加清单自己），没有多余文件。全部是 UTF-8 文本文件；最大的一个约 100 KB。
2. 在本地仓库里核对起点：
   - `git config core.autocrlf` 输出 `false`；`git config user.name` 与 `git config user.email` 有值（不要改它们）。
   - `git status --porcelain` 为空。
   - `git fetch origin`，然后 `git rev-parse HEAD` 与 `git rev-parse origin/main` 都等于 `ab778c9291bc2eb58c807431a0b4d87e4ffa40f9`（第 51 次推送）。远端有别的新提交就停下报告。
   - 仓库根目录下不存在 `push52_2026-11-20`。
3. 把源文件夹 `push52_2026-11-20` 整个复制到仓库根目录（结果是 `repo\push52_2026-11-20\...`），保持目录结构和文件名不变。
4. 在 `repo\push52_2026-11-20\` 里按 `SHA256SUMS_push52.txt` 再逐行核对，108 行全部一致。
5. `git add -A`，然后 `git status --porcelain`：必须正好是 109 个新增文件（状态 `A`），路径都以 `push52_2026-11-20/` 开头，没有修改（`M`）或删除（`D`）。
6. 提交，提交信息用下面三行原文：

   ```
   Registration records, push 52 (2026-11-20): consultation rounds 29-31 (nuPlan held-out registration second round, nuPlan training-exposure design, WOMD addendum 04 pending items) as gatekept for sending, with drafting, pre-check and resolution records, before any answer; the reviewer's initial views written before these consultations; the lead's rulings of 19 November 19:08 to 20 November 01:02; held-out registration draft v0.3 and WOMD addendum 04 draft v0.11; rounds 27 and 28 as sent; CL286 and CL308 dispatches; no WOMD evaluation label and no nuPlan confirmation entry has been read

   108 files + SHA256SUMS_push52.txt (sha256 a8e24b203ee27efbc852d5d02b153e2d93800a03f147a17043559d811711c47d); README_push52.md states what is fixed; HASHES_OF_FILES_NOT_INCLUDED.txt lists hashes of files referred to but not included
   ```

7. `git push origin HEAD`。普通推送，不用 `--force`，不建分支，不打 tag，不开 PR。
8. 推送后核对：
   - `git status -sb` 显示与 `origin/main` 一致；
   - 新克隆一份做字节核对，**克隆时就关掉换行转换**：
     `git clone -c core.autocrlf=false https://github.com/YatmingLuk/agent-selection-audit-registrations.git "D:\Codex\2026-10-23\task-5\cl386_timestamp_push52\verify"`
     在 `verify\push52_2026-11-20\` 里按 `SHA256SUMS_push52.txt` 逐行核对，108 行全部一致；
   - 顺带在 `verify\push51_2026-11-19\` 里按 `SHA256SUMS_push51.txt` 逐行核对（118 行），确认前一次推送的内容没有被改动。

## 禁止

- 不修改、不重命名、不删除源文件夹和仓库里已有的任何文件；不"顺手"修格式、换行符或编码。
- 不向仓库添加清单以外的任何文件。
- 不改仓库的可见性、设置；不用 `--force`、`--amend`、`rebase`、`reset --hard`。
- 推送被拒绝、要求登录或弹出认证窗口时，停下报告，不换别的认证方式重试。
- 不做本文没有列出的任何测试、检查或整理。
- 不连接任何服务器。
- 提交时间很重要：完成推送后不要拖延回报。

## 回报

写 `D:\Codex\2026-10-23\task-5\cl386_timestamp_push52\REPORT_CL386.md`，并在回复里给出：提交的 40 位哈希和 `git log -1 --format=%cI` 的时间；推送输出的最后几行；第 1、4、8 步核对各自的结果（含第 51 次推送那 118 行的结果）；任何与本文不符的情况。
