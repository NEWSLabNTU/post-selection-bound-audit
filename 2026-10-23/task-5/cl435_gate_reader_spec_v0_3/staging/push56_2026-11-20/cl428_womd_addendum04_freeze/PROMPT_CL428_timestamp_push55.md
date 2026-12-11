# CL428：登记文件第 55 次推送（WOMD 训练与评估登记稿 v1.0 补充说明 04 冻结件；其最后一版草稿 v0.15、改动清单与回报；用户 19:28 的批准；审查方的把关记录与 CL308 用时线的运行裁定。早于任何 WOMD 评估真值读取，早于 WOMD 噪声对照的代码钉死、正幅预测与封存，早于读取器代码冻结与放行）

执行方：Codex。审查方派发，2026-11-20 19:30（UTC+08:00，写前读过时钟：19:29:36）。不要使用 workflow skill、子代理或多代理编排。

## 任务

把一个已经准备好的文件夹**原样**加进 CL141 建的、此前 54 次推送用过的那个本地仓库，提交并推送。文件清单已固定，你不需要挑选、修改或整理任何文件。只新增文件，不改、不删仓库里已有的任何文件。

- 源文件夹（只读）：`D:\Codex\2026-10-23\task-5\cl428_womd_addendum04_freeze\staging\push55_2026-11-20\`
- 本地仓库（沿用）：`D:\Codex\2026-10-23\task-5\cl141_timestamp_repo\repo\`
- 远端：`https://github.com/YatmingLuk/agent-selection-audit-registrations`
- 使用本机已配置好的 git 凭据和这个仓库里已有的仓库级配置（作者身份、`core.autocrlf false`）。不改全局配置，不新建 token，不把凭据写进任何文件或输出。

## 步骤（按顺序，任何一步的核对不过就停下报告，不要自行修复）

1. 核对源文件夹：
   - `push55_2026-11-20\SHA256SUMS_push55.txt` 的 SHA-256 必须是 `f429fa787b797fd8a7293d95a75f292ceaf03d7434f887e57587c33f3dad321d`。
   - 该清单有 11 行；逐行重算，11 行全部一致。
   - 文件夹下文件总数是 12（11 个列出的文件加清单自己），没有多余文件。全部是 UTF-8 文本文件；最大的一个约 159 KB。
   - 清单中两份文件的摘要必须是：
     `cl428_womd_addendum04_freeze/WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md` — `73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff`；
     `cl366_draft_womd_addendum04_v0_11/out/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_15.md` — `f63d1bad8b4057a17767f266945f85a80f2653e3375d3fe682a8318c083f49b5`。
2. 在本地仓库里核对起点：
   - `git config core.autocrlf` 输出 `false`；`git config user.name` 与 `git config user.email` 有值（不要改它们）。
   - `git status --porcelain` 为空。
   - `git fetch origin`，然后 `git rev-parse HEAD` 与 `git rev-parse origin/main` 都等于 `87bb7b9f056985c6153ccc548f495ea70beeb8ec`（第 54 次推送）。远端有别的新提交就停下报告。
   - 仓库根目录下不存在 `push55_2026-11-20`。
3. 把源文件夹 `push55_2026-11-20` 整个复制到仓库根目录（结果是 `repo\push55_2026-11-20\...`），保持目录结构和文件名不变。
4. 在 `repo\push55_2026-11-20\` 里按 `SHA256SUMS_push55.txt` 再逐行核对，11 行全部一致。
5. `git add -A`，然后 `git status --porcelain`：必须正好是 12 个新增文件（状态 `A`），路径都以 `push55_2026-11-20/` 开头，没有修改（`M`）或删除（`D`）。
6. 提交，提交信息用下面三行原文：

   ```
   Registration records, push 55 (2026-11-20): WOMD training-and-evaluation registration v1.0, addendum 04, frozen on the lead's approval of 20 November 19:28, with its last draft v0.15, change log, drafter's report and the reviewer's gate record; the reviewer's operational ruling on the CL308 time limits; before any WOMD evaluation label is read, before the WOMD noise-control producer is pinned or any positive prediction is produced or sealed, and before the reader code is frozen or released

   11 files + SHA256SUMS_push55.txt (sha256 f429fa787b797fd8a7293d95a75f292ceaf03d7434f887e57587c33f3dad321d); README_push55.md states what is fixed; HASHES_OF_FILES_NOT_INCLUDED.txt lists hashes of files referred to but not included
   ```

7. `git push origin HEAD`。普通推送，不用 `--force`，不建分支，不打 tag，不开 PR。
8. 推送后核对：
   - `git status -sb` 显示与 `origin/main` 一致；
   - 新克隆一份做字节核对，**克隆时就关掉换行转换**：
     `git clone -c core.autocrlf=false https://github.com/YatmingLuk/agent-selection-audit-registrations.git "D:\Codex\2026-10-23\task-5\cl428_womd_addendum04_freeze\verify"`
     在 `verify\push55_2026-11-20\` 里按 `SHA256SUMS_push55.txt` 逐行核对，11 行全部一致；
   - 顺带在 `verify\push54_2026-11-20\` 里按 `SHA256SUMS_push54.txt` 逐行核对（35 行），确认前一次推送的内容没有被改动。

## 禁止

- 不修改、不重命名、不删除源文件夹和仓库里已有的任何文件；不“顺手”修格式、换行符或编码。
- 不向仓库添加清单以外的任何文件。
- 不改仓库的可见性、设置；不用 `--force`、`--amend`、`rebase`、`reset --hard`。
- 推送被拒绝、要求登录或弹出认证窗口时，停下报告，不换别的认证方式重试。
- 不做本文没有列出的任何测试、检查或整理。
- 不连接任何服务器。
- 提交时间很重要：完成推送后不要拖延回报。

## 回报

写 `D:\Codex\2026-10-23\task-5\cl428_womd_addendum04_freeze\REPORT_CL428_PUSH55.md`，并在回复里给出：提交的 40 位哈希和 `git log -1 --format=%cI` 的时间；推送输出的最后几行；第 1、4、8 步核对各自的结果（含第 54 次推送那 35 行的结果）；任何与本文不符的情况。
