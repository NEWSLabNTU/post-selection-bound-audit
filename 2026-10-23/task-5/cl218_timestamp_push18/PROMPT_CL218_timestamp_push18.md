# CL218：登记文件第 18 次推送（按 CL217 复查改写的种子 1 派发 CL181 v3、CL182 v4、CL183 v4；早于种子 1 打分）

执行方：Codex。审查方派发，2026-11-15。

## 任务

把一个已经准备好的文件夹**原样**加进 CL141、CL148、CL161、CL171、CL177、CL180、CL191、CL195、CL198、CL199、CL200、CL201、CL203、CL210、CL212、CL215、CL216 用过的那个本地仓库，提交并推送。文件清单已固定，你不需要挑选、修改或整理任何文件。只新增文件，不改、不删仓库里已有的任何文件。

- 源文件夹（只读）：`D:\Codex\2026-10-23\task-5\cl218_timestamp_push18\staging\push18_2026-11-15\`
- 本地仓库（CL141 建的，沿用）：`D:\Codex\2026-10-23\task-5\cl141_timestamp_repo\repo\`
- 远端：`https://github.com/YatmingLuk/agent-selection-audit-registrations`
- 使用本机已配置好的 git 凭据和这个仓库里已有的仓库级配置（作者身份、`core.autocrlf false`）。不改全局配置，不新建 token，不把凭据写进任何文件或输出。

## 步骤（按顺序，任何一步的核对不过就停下报告，不要自行修复）

1. 核对源文件夹：
   - `push18_2026-11-15\SHA256SUMS_push18.txt` 的 SHA-256 必须是 `97184fca6d03a7eed8f9c51690dc5341e2c89e44fbb4429c870c71997c05b60f`。
   - 该清单有 9 行；逐行重算，9 行全部一致。
   - 文件夹下文件总数是 10（9 个列出的文件加清单自己），没有多余文件。
   - 清单里 `seed1/PROMPT_CL181_seed1_labelfree_and_gate_v3.md` 一行的哈希必须是 `5f333d437af3ae42a325941419815db0580e2d51253a14ec0c66444936858075`；`seed1/PROMPT_CL182_seed1_scoring_store_b6_v4.md` 一行必须是 `a97bc4d51403500472a317d5a7ffa22f668fbd6080d0594da6ec240210e0e3be`；`seed1/PROMPT_CL183_seed1_cross_seed_and_slices_v4.md` 一行必须是 `15a8aae93f2fcfe28c7f88db50ce1bfeaa8890f43a4ca7125559b40ad8c60f96`。全部是文本文件。
2. 在本地仓库里核对起点：
   - `git config core.autocrlf` 输出 `false`；`git config user.name` 与 `git config user.email` 有值（不要改它们）。
   - `git status --porcelain` 为空。
   - `git fetch origin`，然后 `git rev-parse HEAD` 与 `git rev-parse origin/main` 都等于 `bdacd57e386c7b549a463f1afb818aed449f5b83`。远端有别的新提交就停下报告。
   - 仓库根目录下不存在 `push18_2026-11-15`。
3. 把源文件夹 `push18_2026-11-15` 整个复制到仓库根目录（结果是 `repo\push18_2026-11-15\...`），保持目录结构和文件名不变。
4. 在 `repo\push18_2026-11-15\` 里按 `SHA256SUMS_push18.txt` 再逐行核对，9 行全部一致。
5. `git add -A`，然后 `git status --porcelain`：必须正好是 10 个新增文件（状态 `A`），路径都以 `push18_2026-11-15/` 开头，没有修改（`M`）或删除（`D`）。
6. 提交，提交信息用下面三行原文：

   ```
   Registration records, push 18 (2026-11-15): seed-1 dispatches rewritten after the CL217 recheck (CL181 v3, CL182 v4, CL183 v4), fixed before seed 1 is scored; CL217 report and review; push-17 records

   9 files + SHA256SUMS_push18.txt (sha256 97184fca6d03a7eed8f9c51690dc5341e2c89e44fbb4429c870c71997c05b60f); CL181 v3 sha256 5f333d437af3ae42a325941419815db0580e2d51253a14ec0c66444936858075; CL182 v4 sha256 a97bc4d51403500472a317d5a7ffa22f668fbd6080d0594da6ec240210e0e3be; CL183 v4 sha256 15a8aae93f2fcfe28c7f88db50ce1bfeaa8890f43a4ca7125559b40ad8c60f96
   ```

7. `git push origin HEAD`。普通推送，不用 `--force`，不建分支，不打 tag，不开 PR。
8. 推送后核对：
   - `git status -sb` 显示与 `origin/main` 一致；
   - 新克隆一份做字节核对，**克隆时就关掉换行转换**：
     `git clone -c core.autocrlf=false https://github.com/YatmingLuk/agent-selection-audit-registrations.git "D:\Codex\2026-10-23\task-5\cl218_timestamp_push18\verify"`
     在 `verify\push18_2026-11-15\` 里按 `SHA256SUMS_push18.txt` 逐行核对，9 行全部一致；
   - 顺带在 `verify\push17_2026-11-15\` 里按 `SHA256SUMS_push17.txt` 逐行核对（10 行），确认前一次推送的内容没有被改动。

## 禁止

- 不修改、不重命名、不删除源文件夹和仓库里已有的任何文件；不"顺手"修格式、换行符或编码。
- 不向仓库添加清单以外的任何文件。
- 不改仓库的可见性、设置；不用 `--force`、`--amend`、`rebase`、`reset --hard`。
- 推送被拒绝、要求登录或弹出认证窗口时，停下报告，不换别的认证方式重试。
- 不做本文没有列出的任何测试、检查或整理。

- 提交时间很重要：完成推送后不要拖延回报。

## 回报

写 `D:\Codex\2026-10-23\task-5\cl218_timestamp_push18\REPORT_CL218.md`（这个报告文件要写），并在回复里给出：提交的 40 位哈希和 `git log -1 --format=%cI` 的时间；推送输出的最后几行；第 1、4、8 步核对各自的结果（含第 17 次推送那 10 行的结果）；任何与本文不符的情况。
