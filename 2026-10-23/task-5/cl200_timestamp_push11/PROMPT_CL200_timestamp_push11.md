# CL200：登记文件第 11 次推送（WOMD 探路里 H 的动作域澄清；早于任何 WOMD 预测误差的计算）

执行方：Codex。审查方派发，2026-11-14。

## 任务

把一个已经准备好的文件夹**原样**加进 CL141、CL148、CL161、CL171、CL177、CL180、CL191、CL195、CL198、CL199 用过的那个本地仓库，提交并推送。文件清单已固定，你不需要挑选、修改或整理任何文件。只新增文件，不改、不删仓库里已有的任何文件。

- 源文件夹（只读）：`D:\Codex\2026-10-23\task-5\cl200_timestamp_push11\staging\push11_2026-11-14\`
- 本地仓库（CL141 建的，沿用）：`D:\Codex\2026-10-23\task-5\cl141_timestamp_repo\repo\`
- 远端：`https://github.com/YatmingLuk/agent-selection-audit-registrations`
- 使用本机已配置好的 git 凭据和这个仓库里已有的仓库级配置（作者身份、`core.autocrlf false`）。不改全局配置，不新建 token，不把凭据写进任何文件或输出。

## 步骤（按顺序，任何一步的核对不过就停下报告，不要自行修复）

1. 核对源文件夹：
   - `push11_2026-11-14\SHA256SUMS_push11.txt` 的 SHA-256 必须是 `dba31d90aca3a6ebfcf8ade00955244e4231c1c0b7f2044570f22bbcf03d324c`。
   - 该清单有 3 行；逐行重算，3 行全部一致。
   - 文件夹下文件总数是 4（3 个列出的文件加清单自己），没有多余文件。
   - 清单里 `womd_probe_stage1/PROMPT_CL197_SUPPLEMENT_02.md` 一行的哈希必须是 `b2e699708952f8a3f935922589876229a2e0e26d09934dac22d4e5b1e723fa4b`；`womd_probe_stage1/RULINGS_2026-11-14_2355_H_action_domain.md` 一行必须是 `801ee9c9dd40fb5c19d342227087b30517e7af647adf62853c4bc5b90545b3a3`。全部是文本文件。
2. 在本地仓库里核对起点：
   - `git config core.autocrlf` 输出 `false`；`git config user.name` 与 `git config user.email` 有值（不要改它们）。
   - `git status --porcelain` 为空。
   - `git fetch origin`，然后 `git rev-parse HEAD` 与 `git rev-parse origin/main` 都等于 `4245b1792741ffe4c8b4d1c9317140ab9503f493`。远端有别的新提交就停下报告。
   - 仓库根目录下不存在 `push11_2026-11-14`。
3. 把源文件夹 `push11_2026-11-14` 整个复制到仓库根目录（结果是 `repo\push11_2026-11-14\...`），保持目录结构和文件名不变。
4. 在 `repo\push11_2026-11-14\` 里按 `SHA256SUMS_push11.txt` 再逐行核对，3 行全部一致。
5. `git add -A`，然后 `git status --porcelain`：必须正好是 4 个新增文件（状态 `A`），路径都以 `push11_2026-11-14/` 开头，没有修改（`M`）或删除（`D`）。
6. 提交，提交信息用下面三行原文：

   ```
   Registration records, push 11 (2026-11-14): clarification that H in the WOMD probe is the swap-only H (stop report, supplement 02, ruling), fixed before any WOMD prediction error is computed

   3 files + SHA256SUMS_push11.txt (sha256 dba31d90aca3a6ebfcf8ade00955244e4231c1c0b7f2044570f22bbcf03d324c); supplement 02 sha256 b2e699708952f8a3f935922589876229a2e0e26d09934dac22d4e5b1e723fa4b
   ```

7. `git push origin HEAD`。普通推送，不用 `--force`，不建分支，不打 tag，不开 PR。
8. 推送后核对：
   - `git status -sb` 显示与 `origin/main` 一致；
   - 新克隆一份做字节核对，**克隆时就关掉换行转换**：
     `git clone -c core.autocrlf=false https://github.com/YatmingLuk/agent-selection-audit-registrations.git "D:\Codex\2026-10-23\task-5\cl200_timestamp_push11\verify"`
     在 `verify\push11_2026-11-14\` 里按 `SHA256SUMS_push11.txt` 逐行核对，3 行全部一致；
   - 顺带在 `verify\push10_2026-11-14\` 里按 `SHA256SUMS_push10.txt` 逐行核对（2 行），确认前一次推送的内容没有被改动。

## 禁止

- 不修改、不重命名、不删除源文件夹和仓库里已有的任何文件；不"顺手"修格式、换行符或编码。
- 不向仓库添加清单以外的任何文件。
- 不改仓库的可见性、设置；不用 `--force`、`--amend`、`rebase`、`reset --hard`。
- 推送被拒绝、要求登录或弹出认证窗口时，停下报告，不换别的认证方式重试。
- 不做本文没有列出的任何测试、检查或整理。

- 提交时间很重要：完成推送后不要拖延回报。

## 回报

写 `D:\Codex\2026-10-23\task-5\cl200_timestamp_push11\REPORT_CL200.md`（这个报告文件要写），并在回复里给出：提交的 40 位哈希和 `git log -1 --format=%cI` 的时间；推送输出的最后几行；第 1、4、8 步核对各自的结果（含第 10 次推送那 2 行的结果）；任何与本文不符的情况。
