# CL230：登记文件第 21 次推送（策略阶段补充说明 04 冻结版、策略流程代码 v1.2 冻结记录、非自车 oracle 层补充实验登记冻结版；早于真实标签解锁）

执行方：Codex。审查方派发，2026-11-15。

## 任务

把一个已经准备好的文件夹**原样**加进 CL141、CL148、CL161、CL171、CL177、CL180、CL191、CL195、CL198、CL199、CL200、CL201、CL203、CL210、CL212、CL215、CL216、CL218、CL220、CL222 用过的那个本地仓库，提交并推送。文件清单已固定，你不需要挑选、修改或整理任何文件。只新增文件，不改、不删仓库里已有的任何文件。

- 源文件夹（只读）：`D:\Codex\2026-10-23\task-5\cl230_timestamp_push21\staging\push21_2026-11-16\`
- 本地仓库（CL141 建的，沿用）：`D:\Codex\2026-10-23\task-5\cl141_timestamp_repo\repo\`
- 远端：`https://github.com/YatmingLuk/agent-selection-audit-registrations`
- 使用本机已配置好的 git 凭据和这个仓库里已有的仓库级配置（作者身份、`core.autocrlf false`）。不改全局配置，不新建 token，不把凭据写进任何文件或输出。

## 步骤（按顺序，任何一步的核对不过就停下报告，不要自行修复）

1. 核对源文件夹：
   - `push21_2026-11-16\SHA256SUMS_push21.txt` 的 SHA-256 必须是 `ef35d3af6ba2f08a1430860aea4005902dd603421084961daf3130b5ae8645e3`。
   - 该清单有 34 行；逐行重算，34 行全部一致。
   - 文件夹下文件总数是 35（34 个列出的文件加清单自己），没有多余文件。
   - 清单里 `policy_addendum04/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_04.md` 一行的哈希必须是 `68e134b9880cf4da4bcd5ef12dd8fd5c95231022673e5e39feb64009de5493bc`；`pipeline_v1_2/FREEZE_RECORD_v1_2.md` 一行必须是 `3d809ffc4090c783d286313cb9997bf626821af1ddd820c1936dc73ce95c0577`；`nonego/NONEGO_ORACLE_REGISTRATION_v1_0_FROZEN.md` 一行必须是 `6343be4b68d2ec1cb2f15b830696eecf3bd70bf83b98e1ec17f9ca331159027b`。全部是文本文件（含 .patch / .sh / .txt）。
2. 在本地仓库里核对起点：
   - `git config core.autocrlf` 输出 `false`；`git config user.name` 与 `git config user.email` 有值（不要改它们）。
   - `git status --porcelain` 为空。
   - `git fetch origin`，然后 `git rev-parse HEAD` 与 `git rev-parse origin/main` 都等于 `b66477e4d0fd2c0e54920576b904e914bfd57d79`。远端有别的新提交就停下报告。
   - 仓库根目录下不存在 `push21_2026-11-16`。
3. 把源文件夹 `push21_2026-11-16` 整个复制到仓库根目录（结果是 `repo\push21_2026-11-16\...`），保持目录结构和文件名不变。
4. 在 `repo\push21_2026-11-16\` 里按 `SHA256SUMS_push21.txt` 再逐行核对，34 行全部一致。
5. `git add -A`，然后 `git status --porcelain`：必须正好是 35 个新增文件（状态 `A`），路径都以 `push21_2026-11-16/` 开头，没有修改（`M`）或删除（`D`）。
6. 提交，提交信息用下面三行原文：

   ```
   Registration records, push 21 (2026-11-16): policy-stage addendum 04 frozen (two label-variant diagnostics for G_direct, dev only), policy pipeline code v1.2 freeze record, and the frozen non-ego oracle-layer supplementary registration; all committed before the real label table is unlocked and before any policy gain or non-ego action gain is viewed

   34 files + SHA256SUMS_push21.txt (sha256 ef35d3af6ba2f08a1430860aea4005902dd603421084961daf3130b5ae8645e3); addendum 04 sha256 68e134b9880cf4da4bcd5ef12dd8fd5c95231022673e5e39feb64009de5493bc; freeze record v1.2 sha256 3d809ffc4090c783d286313cb9997bf626821af1ddd820c1936dc73ce95c0577; non-ego registration v1.0 sha256 6343be4b68d2ec1cb2f15b830696eecf3bd70bf83b98e1ec17f9ca331159027b
   ```

7. `git push origin HEAD`。普通推送，不用 `--force`，不建分支，不打 tag，不开 PR。
8. 推送后核对：
   - `git status -sb` 显示与 `origin/main` 一致；
   - 新克隆一份做字节核对，**克隆时就关掉换行转换**：
     `git clone -c core.autocrlf=false https://github.com/YatmingLuk/agent-selection-audit-registrations.git "D:\Codex\2026-10-23\task-5\cl230_timestamp_push21\verify"`
     在 `verify\push21_2026-11-16\` 里按 `SHA256SUMS_push21.txt` 逐行核对，34 行全部一致；
   - 顺带在 `verify\push20_2026-11-16\` 里按 `SHA256SUMS_push20.txt` 逐行核对（16 行），确认前一次推送的内容没有被改动。

## 禁止

- 不修改、不重命名、不删除源文件夹和仓库里已有的任何文件；不"顺手"修格式、换行符或编码。
- 不向仓库添加清单以外的任何文件。
- 不改仓库的可见性、设置；不用 `--force`、`--amend`、`rebase`、`reset --hard`。
- 推送被拒绝、要求登录或弹出认证窗口时，停下报告，不换别的认证方式重试。
- 不做本文没有列出的任何测试、检查或整理。

- 提交时间很重要：完成推送后不要拖延回报。

## 回报

写 `D:\Codex\2026-10-23\task-5\cl230_timestamp_push21\REPORT_CL230.md`（这个报告文件要写），并在回复里给出：提交的 40 位哈希和 `git log -1 --format=%cI` 的时间；推送输出的最后几行；第 1、4、8 步核对各自的结果（含第 20 次推送那 16 行的结果）；任何与本文不符的情况。
