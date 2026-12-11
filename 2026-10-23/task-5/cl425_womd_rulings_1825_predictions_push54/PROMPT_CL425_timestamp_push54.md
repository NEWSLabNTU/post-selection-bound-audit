# CL425：登记文件第 54 次推送（WOMD 读取器规格 CL306、CL308 的执行修订 01 及其独立复审；WOMD 事先预测 v1.0；WOMD 补充说明 04 草稿 v0.14 及其确认复核；用户 18:25 的裁定；16:57–18:30 的派发与把关记录。早于任何 WOMD 评估真值读取，早于补充说明 04 冻结，早于两颗暴露预测器训完与任何重训模型的评估，早于任何 nuPlan 留出集读取）

执行方：Codex。审查方派发，2026-11-20 18:33（UTC+08:00）。不要使用 workflow skill、子代理或多代理编排。

## 任务

把一个已经准备好的文件夹**原样**加进 CL141 建的、此前 53 次推送用过的那个本地仓库，提交并推送。文件清单已固定，你不需要挑选、修改或整理任何文件。只新增文件，不改、不删仓库里已有的任何文件。

- 源文件夹（只读）：`D:\Codex\2026-10-23\task-5\cl425_womd_rulings_1825_predictions_push54\staging\push54_2026-11-20\`
- 本地仓库（沿用）：`D:\Codex\2026-10-23\task-5\cl141_timestamp_repo\repo\`
- 远端：`https://github.com/YatmingLuk/agent-selection-audit-registrations`
- 使用本机已配置好的 git 凭据和这个仓库里已有的仓库级配置（作者身份、`core.autocrlf false`）。不改全局配置，不新建 token，不把凭据写进任何文件或输出。

## 步骤（按顺序，任何一步的核对不过就停下报告，不要自行修复）

1. 核对源文件夹：
   - `push54_2026-11-20\SHA256SUMS_push54.txt` 的 SHA-256 必须是 `28a5be391e5d9148cf62687b8af75d23ab8800cf5f9abef6ebd5d1ef1c63b9e8`。
   - 该清单有 35 行；逐行重算，35 行全部一致。
   - 文件夹下文件总数是 36（35 个列出的文件加清单自己），没有多余文件。全部是 UTF-8 文本文件；最大的一个约 143 KB。
   - 清单中四份文件的摘要必须是：
     `cl418_execution_amendments_cl306_cl308/out/AMENDMENT_01_SPEC_CL306_v0_2.md` — `ae30fa22241124d7ca45517253cb4a0915619d06fb91c0f78e8d13b0937d7f6e`；
     `cl418_execution_amendments_cl306_cl308/out/AMENDMENT_01_SPEC_CL308_v0_2.md` — `0c21f6edbf78059b64a7e0426b07537a1399cc61d28c9209bbe45805b53e9737`；
     `cl425_womd_rulings_1825_predictions_push54/WOMD_PREDICTIONS_v1_0.md` — `b6eab35c5d4b857a65be6e6bc0708a3e1bd357662a614754d5e78efc13bd95fd`；
     `cl366_draft_womd_addendum04_v0_11/out/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_14.md` — `a17e5c2b403f1c3baa22237fd19a9a0c5e6b4d4602d65c16fe68bebed35648d4`。
2. 在本地仓库里核对起点：
   - `git config core.autocrlf` 输出 `false`；`git config user.name` 与 `git config user.email` 有值（不要改它们）。
   - `git status --porcelain` 为空。
   - `git fetch origin`，然后 `git rev-parse HEAD` 与 `git rev-parse origin/main` 都等于 `50dc6308b45ba53bb7deb6decf549abe5a61e390`（第 53 次推送）。远端有别的新提交就停下报告。
   - 仓库根目录下不存在 `push54_2026-11-20`。
3. 把源文件夹 `push54_2026-11-20` 整个复制到仓库根目录（结果是 `repo\push54_2026-11-20\...`），保持目录结构和文件名不变。
4. 在 `repo\push54_2026-11-20\` 里按 `SHA256SUMS_push54.txt` 再逐行核对，35 行全部一致。
5. `git add -A`，然后 `git status --porcelain`：必须正好是 36 个新增文件（状态 `A`），路径都以 `push54_2026-11-20/` 开头，没有修改（`M`）或删除（`D`）。
6. 提交，提交信息用下面三行原文：

   ```
   Registration records, push 54 (2026-11-20): execution amendments 01 to the WOMD reader specifications CL306 and CL308 with their independent review; WOMD predictions v1.0 (additivity and cross-seed stability); WOMD addendum 04 draft v0.14 with its confirmation check; the lead's ruling of 20 November 18:25; dispatches and gate records of 16:57 to 18:30; before any WOMD evaluation label is read, before WOMD addendum 04 is frozen, before either exposure predictor has finished retraining, and before any nuPlan confirmation entry is read

   35 files + SHA256SUMS_push54.txt (sha256 28a5be391e5d9148cf62687b8af75d23ab8800cf5f9abef6ebd5d1ef1c63b9e8); README_push54.md states what is fixed; HASHES_OF_FILES_NOT_INCLUDED.txt lists hashes of files referred to but not included
   ```

7. `git push origin HEAD`。普通推送，不用 `--force`，不建分支，不打 tag，不开 PR。
8. 推送后核对：
   - `git status -sb` 显示与 `origin/main` 一致；
   - 新克隆一份做字节核对，**克隆时就关掉换行转换**：
     `git clone -c core.autocrlf=false https://github.com/YatmingLuk/agent-selection-audit-registrations.git "D:\Codex\2026-10-23\task-5\cl425_womd_rulings_1825_predictions_push54\verify"`
     在 `verify\push54_2026-11-20\` 里按 `SHA256SUMS_push54.txt` 逐行核对，35 行全部一致；
   - 顺带在 `verify\push53_2026-11-20\` 里按 `SHA256SUMS_push53.txt` 逐行核对（98 行），确认前一次推送的内容没有被改动。

## 禁止

- 不修改、不重命名、不删除源文件夹和仓库里已有的任何文件；不“顺手”修格式、换行符或编码。
- 不向仓库添加清单以外的任何文件。
- 不改仓库的可见性、设置；不用 `--force`、`--amend`、`rebase`、`reset --hard`。
- 推送被拒绝、要求登录或弹出认证窗口时，停下报告，不换别的认证方式重试。
- 不做本文没有列出的任何测试、检查或整理。
- 不连接任何服务器。
- 提交时间很重要：完成推送后不要拖延回报。

## 回报

写 `D:\Codex\2026-10-23\task-5\cl425_womd_rulings_1825_predictions_push54\REPORT_CL425_PUSH54.md`，并在回复里给出：提交的 40 位哈希和 `git log -1 --format=%cI` 的时间；推送输出的最后几行；第 1、4、8 步核对各自的结果（含第 53 次推送那 98 行的结果）；任何与本文不符的情况。
