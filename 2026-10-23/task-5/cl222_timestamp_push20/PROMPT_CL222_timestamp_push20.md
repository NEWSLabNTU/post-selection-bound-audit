# CL222：登记文件第 20 次推送（种子 1 的 CL181–CL183 交付与 Δ；早于策略阶段看到任何策略收益）

执行方：Codex。审查方派发，2026-11-15。

## 任务

把一个已经准备好的文件夹**原样**加进 CL141、CL148、CL161、CL171、CL177、CL180、CL191、CL195、CL198、CL199、CL200、CL201、CL203、CL210、CL212、CL215、CL216、CL218、CL220 用过的那个本地仓库，提交并推送。文件清单已固定，你不需要挑选、修改或整理任何文件。只新增文件，不改、不删仓库里已有的任何文件。

- 源文件夹（只读）：`D:\Codex\2026-10-23\task-5\cl222_timestamp_push20\staging\push20_2026-11-16\`
- 本地仓库（CL141 建的，沿用）：`D:\Codex\2026-10-23\task-5\cl141_timestamp_repo\repo\`
- 远端：`https://github.com/YatmingLuk/agent-selection-audit-registrations`
- 使用本机已配置好的 git 凭据和这个仓库里已有的仓库级配置（作者身份、`core.autocrlf false`）。不改全局配置，不新建 token，不把凭据写进任何文件或输出。

## 步骤（按顺序，任何一步的核对不过就停下报告，不要自行修复）

1. 核对源文件夹：
   - `push20_2026-11-16\SHA256SUMS_push20.txt` 的 SHA-256 必须是 `f056b867231955f9b1410080d0cdec108cb1b2c1ef2f83bfb6a9dd2a4db0d5a1`。
   - 该清单有 16 行；逐行重算，16 行全部一致。
   - 文件夹下文件总数是 17（16 个列出的文件加清单自己），没有多余文件。
   - 清单里 `seed1/REPORT_CL183.md` 一行的哈希必须是 `12a41cc6ce14e4068220ab16ac2a7b6e7970533ff3b9ef05178c2e6b42c0f085`；`chain/REVIEW_CL221_CL181_CL183_BY_REVIEWER.md` 一行必须是 `896c2987b50919f217a231a6237cae17dedc575092dbad6885ff3fecd6f0ec36`。全部是文本文件（含 .json / .jsonl）。
2. 在本地仓库里核对起点：
   - `git config core.autocrlf` 输出 `false`；`git config user.name` 与 `git config user.email` 有值（不要改它们）。
   - `git status --porcelain` 为空。
   - `git fetch origin`，然后 `git rev-parse HEAD` 与 `git rev-parse origin/main` 都等于 `03299fb14b4f82a0d1e8752a1c880114bcbc4166`。远端有别的新提交就停下报告。
   - 仓库根目录下不存在 `push20_2026-11-16`。
3. 把源文件夹 `push20_2026-11-16` 整个复制到仓库根目录（结果是 `repo\push20_2026-11-16\...`），保持目录结构和文件名不变。
4. 在 `repo\push20_2026-11-16\` 里按 `SHA256SUMS_push20.txt` 再逐行核对，16 行全部一致。
5. `git add -A`，然后 `git status --porcelain`：必须正好是 17 个新增文件（状态 `A`），路径都以 `push20_2026-11-16/` 开头，没有修改（`M`）或删除（`D`）。
6. 提交，提交信息用下面三行原文：

   ```
   Registration records, push 20 (2026-11-16): seed-1 deliveries CL181-CL183 (gate passed; scoring, store, B6; cross-seed analyses; Delta = 3.185225005637831 mm and the three-system label table header), committed before any policy gain is viewed; unattended-chain records and reviewer review

   16 files + SHA256SUMS_push20.txt (sha256 f056b867231955f9b1410080d0cdec108cb1b2c1ef2f83bfb6a9dd2a4db0d5a1); REPORT_CL183 sha256 12a41cc6ce14e4068220ab16ac2a7b6e7970533ff3b9ef05178c2e6b42c0f085; label table header sha256 851b774a4dac14dede299e3cfe7ac3c372fc7bb7c2175010e36ee805eb5e0149
   ```

7. `git push origin HEAD`。普通推送，不用 `--force`，不建分支，不打 tag，不开 PR。
8. 推送后核对：
   - `git status -sb` 显示与 `origin/main` 一致；
   - 新克隆一份做字节核对，**克隆时就关掉换行转换**：
     `git clone -c core.autocrlf=false https://github.com/YatmingLuk/agent-selection-audit-registrations.git "D:\Codex\2026-10-23\task-5\cl222_timestamp_push20\verify"`
     在 `verify\push20_2026-11-16\` 里按 `SHA256SUMS_push20.txt` 逐行核对，16 行全部一致；
   - 顺带在 `verify\push19_2026-11-15\` 里按 `SHA256SUMS_push19.txt` 逐行核对（8 行），确认前一次推送的内容没有被改动。

## 禁止

- 不修改、不重命名、不删除源文件夹和仓库里已有的任何文件；不"顺手"修格式、换行符或编码。
- 不向仓库添加清单以外的任何文件。
- 不改仓库的可见性、设置；不用 `--force`、`--amend`、`rebase`、`reset --hard`。
- 推送被拒绝、要求登录或弹出认证窗口时，停下报告，不换别的认证方式重试。
- 不做本文没有列出的任何测试、检查或整理。

- 提交时间很重要：完成推送后不要拖延回报。

## 回报

写 `D:\Codex\2026-10-23\task-5\cl222_timestamp_push20\REPORT_CL222.md`（这个报告文件要写），并在回复里给出：提交的 40 位哈希和 `git log -1 --format=%cI` 的时间；推送输出的最后几行；第 1、4、8 步核对各自的结果（含第 19 次推送那 8 行的结果）；任何与本文不符的情况。
