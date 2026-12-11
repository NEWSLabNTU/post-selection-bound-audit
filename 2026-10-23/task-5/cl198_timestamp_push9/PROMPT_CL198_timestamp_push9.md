# CL198：登记文件第 9 次推送（WOMD 探路第一阶段报告与第二阶段派发；早于任何 WOMD 预测误差的计算）

执行方：Codex。审查方派发，2026-11-14。

## 任务

把一个已经准备好的文件夹**原样**加进 CL141、CL148、CL161、CL171、CL177、CL180、CL191、CL195 用过的那个本地仓库，提交并推送。文件清单已固定，你不需要挑选、修改或整理任何文件。只新增文件，不改、不删仓库里已有的任何文件。

- 源文件夹（只读）：`D:\Codex\2026-10-23\task-5\cl198_timestamp_push9\staging\push9_2026-11-14\`
- 本地仓库（CL141 建的，沿用）：`D:\Codex\2026-10-23\task-5\cl141_timestamp_repo\repo\`
- 远端：`https://github.com/YatmingLuk/agent-selection-audit-registrations`
- 使用本机已配置好的 git 凭据和这个仓库里已有的仓库级配置（作者身份、`core.autocrlf false`）。不改全局配置，不新建 token，不把凭据写进任何文件或输出。

## 步骤（按顺序，任何一步的核对不过就停下报告，不要自行修复）

1. 核对源文件夹：
   - `push9_2026-11-14\SHA256SUMS_push9.txt` 的 SHA-256 必须是 `c53e38fddacb7eda7eb2b9c864c416a25e9c03d2e94e7f2f1ee76b5bb21eb0ed`。
   - 该清单有 7 行；逐行重算，7 行全部一致。
   - 文件夹下文件总数是 8（7 个列出的文件加清单自己），没有多余文件。
   - 清单里 `womd_probe_stage1/PROMPT_CL197_womd_probe_stage1.md` 一行的哈希必须是 `2204aa60e8f676e3a74763dfd5b749e9515bd893511527354ead43b1111aab7f`；`womd_probe_stage0/REPORT_CL196_FINAL.md` 一行必须是 `ac6088c98c446e424002223828bf2a4bfd4da117b69b9c5c3ec44707d89cd27e`。全部是文本文件。
2. 在本地仓库里核对起点：
   - `git config core.autocrlf` 输出 `false`；`git config user.name` 与 `git config user.email` 有值（不要改它们）。
   - `git status --porcelain` 为空。
   - `git fetch origin`，然后 `git rev-parse HEAD` 与 `git rev-parse origin/main` 都等于 `8e6902fc521bbdabda45020750a8c0a0aa8d67f7`。远端有别的新提交就停下报告。
   - 仓库根目录下不存在 `push9_2026-11-14`。
3. 把源文件夹 `push9_2026-11-14` 整个复制到仓库根目录（结果是 `repo\push9_2026-11-14\...`），保持目录结构和文件名不变。
4. 在 `repo\push9_2026-11-14\` 里按 `SHA256SUMS_push9.txt` 再逐行核对，7 行全部一致。
5. `git add -A`，然后 `git status --porcelain`：必须正好是 8 个新增文件（状态 `A`），路径都以 `push9_2026-11-14/` 开头，没有修改（`M`）或删除（`D`）。
6. 提交，提交信息用下面三行原文：

   ```
   Registration records, push 9 (2026-11-14): WOMD probe stage-0 report (no model called) and the stage-1 dispatch with its execution details, fixed before any WOMD prediction error is computed

   7 files + SHA256SUMS_push9.txt (sha256 c53e38fddacb7eda7eb2b9c864c416a25e9c03d2e94e7f2f1ee76b5bb21eb0ed); stage-1 dispatch sha256 2204aa60e8f676e3a74763dfd5b749e9515bd893511527354ead43b1111aab7f
   ```

7. `git push origin HEAD`。普通推送，不用 `--force`，不建分支，不打 tag，不开 PR。
8. 推送后核对：
   - `git status -sb` 显示与 `origin/main` 一致；
   - 新克隆一份做字节核对，**克隆时就关掉换行转换**：
     `git clone -c core.autocrlf=false https://github.com/YatmingLuk/agent-selection-audit-registrations.git "D:\Codex\2026-10-23\task-5\cl198_timestamp_push9\verify"`
     在 `verify\push9_2026-11-14\` 里按 `SHA256SUMS_push9.txt` 逐行核对，7 行全部一致；
   - 顺带在 `verify\push8_2026-11-14\` 里按 `SHA256SUMS_push8.txt` 逐行核对（16 行），确认前一次推送的内容没有被改动。

## 禁止

- 不修改、不重命名、不删除源文件夹和仓库里已有的任何文件；不"顺手"修格式、换行符或编码。
- 不向仓库添加清单以外的任何文件。
- 不改仓库的可见性、设置；不用 `--force`、`--amend`、`rebase`、`reset --hard`。
- 推送被拒绝、要求登录或弹出认证窗口时，停下报告，不换别的认证方式重试。
- 不做本文没有列出的任何测试、检查或整理。

- 提交时间很重要：完成推送后不要拖延回报。

## 回报

写 `D:\Codex\2026-10-23\task-5\cl198_timestamp_push9\REPORT_CL198.md`（这个报告文件要写），并在回复里给出：提交的 40 位哈希和 `git log -1 --format=%cI` 的时间；推送输出的最后几行；第 1、4、8 步核对各自的结果（含第 8 次推送那 16 行的结果）；任何与本文不符的情况。
