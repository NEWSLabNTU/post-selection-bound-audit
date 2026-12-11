# CL347：登记文件第 51 次推送（噪声对照登记补充说明 03 冻结版、CL286 修订规格 v1.0、第 25/26 轮重问的全部材料、用户 13:04–16:58 的裁定、CL286 无标签阶段冻结记录与封存清单；早于任何噪声对照真值读取与任何 WOMD 评估真值读取）

执行方：Codex。审查方派发，2026-11-19。不要使用 workflow skill、子代理或多代理编排。

## 任务

把一个已经准备好的文件夹**原样**加进 CL141 建的、此前 50 次推送用过的那个本地仓库，提交并推送。文件清单已固定，你不需要挑选、修改或整理任何文件。只新增文件，不改、不删仓库里已有的任何文件。

- 源文件夹（只读）：`D:\Codex\2026-10-23\task-5\cl347_timestamp_push51\staging\push51_2026-11-19\`
- 本地仓库（沿用）：`D:\Codex\2026-10-23\task-5\cl141_timestamp_repo\repo\`
- 远端：`https://github.com/YatmingLuk/agent-selection-audit-registrations`
- 使用本机已配置好的 git 凭据和这个仓库里已有的仓库级配置（作者身份、`core.autocrlf false`）。不改全局配置，不新建 token，不把凭据写进任何文件或输出。

## 步骤（按顺序，任何一步的核对不过就停下报告，不要自行修复）

1. 核对源文件夹：
   - `push51_2026-11-19\SHA256SUMS_push51.txt` 的 SHA-256 必须是 `d59f40f9eeb9a1aedece8928d039c84c4e83375ba1150ec8c9cd798b51a08448`。
   - 该清单有 118 行；逐行重算，118 行全部一致。
   - 文件夹下文件总数是 119（118 个列出的文件加清单自己），没有多余文件。全部是 UTF-8 文本文件；最大的一个（`cl286_noise_controls_execution/PREDICTION_SHA256_CL286.txt`）约 11 MB。
2. 在本地仓库里核对起点：
   - `git config core.autocrlf` 输出 `false`；`git config user.name` 与 `git config user.email` 有值（不要改它们）。
   - `git status --porcelain` 为空。
   - `git fetch origin`，然后 `git rev-parse HEAD` 与 `git rev-parse origin/main` 都等于 `d9b5642bb4bb5497b895bc65c9ecf51d1a75e42f`。远端有别的新提交就停下报告。
   - 仓库根目录下不存在 `push51_2026-11-19`。
3. 把源文件夹 `push51_2026-11-19` 整个复制到仓库根目录（结果是 `repo\push51_2026-11-19\...`），保持目录结构和文件名不变。
4. 在 `repo\push51_2026-11-19\` 里按 `SHA256SUMS_push51.txt` 再逐行核对，118 行全部一致。
5. `git add -A`，然后 `git status --porcelain`：必须正好是 119 个新增文件（状态 `A`），路径都以 `push51_2026-11-19/` 开头，没有修改（`M`）或删除（`D`）。
6. 提交，提交信息用下面三行原文：

   ```
   Registration records, push 51 (2026-11-19): frozen addendum 03 to the nuPlan noise-controls registration (literal paper sentences with unchanged cutoffs; perturbed-target transfer T' and S' required together with S; branch-2 diagnostic wording; five disclosures) and the CL286 amendment specification v1.0, written after the label-free predictions were sealed and before any noise-control truth read; the re-asked consultation rounds 25 and 26 with drafting, pre-check and resolution records; the lead's rulings of 13:04-16:58; the CL286 label-free freeze record and prediction seal list; no WOMD evaluation label has been read

   118 files + SHA256SUMS_push51.txt (sha256 d59f40f9eeb9a1aedece8928d039c84c4e83375ba1150ec8c9cd798b51a08448); README_push51.md states what is fixed; HASHES_OF_FILES_NOT_INCLUDED.txt lists hashes of files referred to but not included
   ```

7. `git push origin HEAD`。普通推送，不用 `--force`，不建分支，不打 tag，不开 PR。
8. 推送后核对：
   - `git status -sb` 显示与 `origin/main` 一致；
   - 新克隆一份做字节核对，**克隆时就关掉换行转换**：
     `git clone -c core.autocrlf=false https://github.com/YatmingLuk/agent-selection-audit-registrations.git "D:\Codex\2026-10-23\task-5\cl347_timestamp_push51\verify"`
     在 `verify\push51_2026-11-19\` 里按 `SHA256SUMS_push51.txt` 逐行核对，118 行全部一致；
   - 顺带在 `verify\push50_2026-11-19\` 里按 `SHA256SUMS_push50.txt` 逐行核对（24 行），确认前一次推送的内容没有被改动。

## 禁止

- 不修改、不重命名、不删除源文件夹和仓库里已有的任何文件；不"顺手"修格式、换行符或编码。
- 不向仓库添加清单以外的任何文件。
- 不改仓库的可见性、设置；不用 `--force`、`--amend`、`rebase`、`reset --hard`。
- 推送被拒绝、要求登录或弹出认证窗口时，停下报告，不换别的认证方式重试。
- 不做本文没有列出的任何测试、检查或整理。
- 不连接任何服务器。
- 提交时间很重要：完成推送后不要拖延回报。

## 回报

写 `D:\Codex\2026-10-23\task-5\cl347_timestamp_push51\REPORT_CL347.md`，并在回复里给出：提交的 40 位哈希和 `git log -1 --format=%cI` 的时间；推送输出的最后几行；第 1、4、8 步核对各自的结果（含第 50 次推送那 24 行的结果）；任何与本文不符的情况。
