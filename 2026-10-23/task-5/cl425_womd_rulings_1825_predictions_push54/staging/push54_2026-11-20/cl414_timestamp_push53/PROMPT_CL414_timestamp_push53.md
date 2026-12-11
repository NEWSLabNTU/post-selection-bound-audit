# CL414：登记文件第 53 次推送（nuPlan 训练暴露检验设计 v1.0 冻结件与留出录制第二轮登记 v1.0 冻结件，及其全部草稿、复审派发、把关记录与裁定；第 29–32 轮问询发出稿；WOMD 补充说明 04 草稿 v0.12、v0.13；CL286 修订 04 的复审与修订派发。早于两颗暴露预测器的重训与任何重训模型的评估，早于任何 nuPlan 留出集读取，早于任何 WOMD 评估真值读取）

执行方：Codex。审查方派发，2026-11-20 16:42（UTC+08:00）。不要使用 workflow skill、子代理或多代理编排。

## 任务

把一个已经准备好的文件夹**原样**加进 CL141 建的、此前 52 次推送用过的那个本地仓库，提交并推送。文件清单已固定，你不需要挑选、修改或整理任何文件。只新增文件，不改、不删仓库里已有的任何文件。

- 源文件夹（只读）：`D:\Codex\2026-10-23\task-5\cl414_timestamp_push53\staging\push53_2026-11-20\`
- 本地仓库（沿用）：`D:\Codex\2026-10-23\task-5\cl141_timestamp_repo\repo\`
- 远端：`https://github.com/YatmingLuk/agent-selection-audit-registrations`
- 使用本机已配置好的 git 凭据和这个仓库里已有的仓库级配置（作者身份、`core.autocrlf false`）。不改全局配置，不新建 token，不把凭据写进任何文件或输出。

## 步骤（按顺序，任何一步的核对不过就停下报告，不要自行修复）

1. 核对源文件夹：
   - `push53_2026-11-20\SHA256SUMS_push53.txt` 的 SHA-256 必须是 `54f1aa566207454029dc38dc2c1fa47b199c488d11c0cae3a7d567147b69b3d4`。
   - 该清单有 98 行；逐行重算，98 行全部一致。
   - 文件夹下文件总数是 99（98 个列出的文件加清单自己），没有多余文件。全部是 UTF-8 文本文件；最大的一个约 131 KB。
   - 清单中两份冻结件的摘要必须是：
     `cl410_rulings_1539_freeze_exposure/EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md` — `bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e`；
     `cl413_rulings_1635_freeze_heldout/HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md` — `739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87`。
2. 在本地仓库里核对起点：
   - `git config core.autocrlf` 输出 `false`；`git config user.name` 与 `git config user.email` 有值（不要改它们）。
   - `git status --porcelain` 为空。
   - `git fetch origin`，然后 `git rev-parse HEAD` 与 `git rev-parse origin/main` 都等于 `276cac77ee07fda7d0ace3cb5c5eefe533391f5f`（第 52 次推送）。远端有别的新提交就停下报告。
   - 仓库根目录下不存在 `push53_2026-11-20`。
3. 把源文件夹 `push53_2026-11-20` 整个复制到仓库根目录（结果是 `repo\push53_2026-11-20\...`），保持目录结构和文件名不变。
4. 在 `repo\push53_2026-11-20\` 里按 `SHA256SUMS_push53.txt` 再逐行核对，98 行全部一致。
5. `git add -A`，然后 `git status --porcelain`：必须正好是 99 个新增文件（状态 `A`），路径都以 `push53_2026-11-20/` 开头，没有修改（`M`）或删除（`D`）。
6. 提交，提交信息用下面三行原文：

   ```
   Registration records, push 53 (2026-11-20): nuPlan training-exposure design v1.0 frozen and nuPlan held-out registration (second round) v1.0 frozen, with all drafts, review dispatches, gate records and the lead's rulings of 20 November 10:47 to 16:35; consultation rounds 29-32 as sent; WOMD addendum 04 drafts v0.12 and v0.13; CL286 amendment 04 review and revision dispatches; before either exposure predictor is retrained, before any nuPlan confirmation entry is read, and before any WOMD evaluation label is read

   98 files + SHA256SUMS_push53.txt (sha256 54f1aa566207454029dc38dc2c1fa47b199c488d11c0cae3a7d567147b69b3d4); README_push53.md states what is fixed; HASHES_OF_FILES_NOT_INCLUDED.txt lists hashes of files referred to but not included
   ```

7. `git push origin HEAD`。普通推送，不用 `--force`，不建分支，不打 tag，不开 PR。
8. 推送后核对：
   - `git status -sb` 显示与 `origin/main` 一致；
   - 新克隆一份做字节核对，**克隆时就关掉换行转换**：
     `git clone -c core.autocrlf=false https://github.com/YatmingLuk/agent-selection-audit-registrations.git "D:\Codex\2026-10-23\task-5\cl414_timestamp_push53\verify"`
     在 `verify\push53_2026-11-20\` 里按 `SHA256SUMS_push53.txt` 逐行核对，98 行全部一致；
   - 顺带在 `verify\push52_2026-11-20\` 里按 `SHA256SUMS_push52.txt` 逐行核对（108 行），确认前一次推送的内容没有被改动。

## 禁止

- 不修改、不重命名、不删除源文件夹和仓库里已有的任何文件；不“顺手”修格式、换行符或编码。
- 不向仓库添加清单以外的任何文件。
- 不改仓库的可见性、设置；不用 `--force`、`--amend`、`rebase`、`reset --hard`。
- 推送被拒绝、要求登录或弹出认证窗口时，停下报告，不换别的认证方式重试。
- 不做本文没有列出的任何测试、检查或整理。
- 不连接任何服务器。
- 提交时间很重要：完成推送后不要拖延回报。

## 回报

写 `D:\Codex\2026-10-23\task-5\cl414_timestamp_push53\REPORT_CL414.md`，并在回复里给出：提交的 40 位哈希和 `git log -1 --format=%cI` 的时间；推送输出的最后几行；第 1、4、8 步核对各自的结果（含第 52 次推送那 108 行的结果）；任何与本文不符的情况。
