# CL195：登记文件第 8 次推送（WOMD 探路判读规则 v1.0 与分片名单，早于任何 WOMD 数据的下载；第十一轮问询；Wayformer 计划草稿）

执行方：Codex。审查方派发，2026-11-14。

## 任务

把一个已经准备好的文件夹**原样**加进 CL141、CL148、CL161、CL171、CL177、CL180、CL191 用过的那个本地仓库，提交并推送。文件清单已固定，你不需要挑选、修改或整理任何文件。只新增文件，不改、不删仓库里已有的任何文件。

- 源文件夹（只读）：`D:\Codex\2026-10-23\task-5\cl195_timestamp_push8\staging\push8_2026-11-14\`
- 本地仓库（CL141 建的，沿用）：`D:\Codex\2026-10-23\task-5\cl141_timestamp_repo\repo\`
- 远端：`https://github.com/YatmingLuk/agent-selection-audit-registrations`
- 使用本机已配置好的 git 凭据和这个仓库里已有的仓库级配置（作者身份、`core.autocrlf false`）。不改全局配置，不新建 token，不把凭据写进任何文件或输出。

## 步骤（按顺序，任何一步的核对不过就停下报告，不要自行修复）

1. 核对源文件夹：
   - `push8_2026-11-14\SHA256SUMS_push8.txt` 的 SHA-256 必须是 `3f954b93af752311254da54211ad39294fedb846db50950a48043aa05e1b47ba`。
   - 该清单有 16 行；逐行重算，16 行全部一致。
   - 文件夹下文件总数是 17（16 个列出的文件加清单自己），没有多余文件。
   - 清单里 `womd_probe/WOMD_PROBE_RULES_v1_0.md` 一行的哈希必须是 `dd82985c4d6b8d0b0dd2333028eec9b09fd196e51b2c6f3ace4c0988ce005fb8`；`womd_probe/PROBE_SHARDS_v1.txt` 一行必须是 `3654dad48f63246c222a0f5397c0147191d1162998c7f574954484a6df1d839d`。全部是文本文件。
2. 在本地仓库里核对起点：
   - `git config core.autocrlf` 输出 `false`；`git config user.name` 与 `git config user.email` 有值（不要改它们）。
   - `git status --porcelain` 为空。
   - `git fetch origin`，然后 `git rev-parse HEAD` 与 `git rev-parse origin/main` 都等于 `66d98d393134e92be9a7f4e08421464d0223f271`。远端有别的新提交就停下报告。
   - 仓库根目录下不存在 `push8_2026-11-14`。
3. 把源文件夹 `push8_2026-11-14` 整个复制到仓库根目录（结果是 `repo\push8_2026-11-14\...`），保持目录结构和文件名不变。
4. 在 `repo\push8_2026-11-14\` 里按 `SHA256SUMS_push8.txt` 再逐行核对，16 行全部一致。
5. `git add -A`，然后 `git status --porcelain`：必须正好是 17 个新增文件（状态 `A`），路径都以 `push8_2026-11-14/` 开头，没有修改（`M`）或删除（`D`）。
6. 提交，提交信息用下面三行原文：

   ```
   Registration records, push 8 (2026-11-14): WOMD probe decision rules v1.0 and shard list (fixed before any WOMD data is downloaded), round-11 consultation, Wayformer replication plan drafts

   16 files + SHA256SUMS_push8.txt (sha256 3f954b93af752311254da54211ad39294fedb846db50950a48043aa05e1b47ba); probe rules sha256 dd82985c4d6b8d0b0dd2333028eec9b09fd196e51b2c6f3ace4c0988ce005fb8
   ```

7. `git push origin HEAD`。普通推送，不用 `--force`，不建分支，不打 tag，不开 PR。
8. 推送后核对：
   - `git status -sb` 显示与 `origin/main` 一致；
   - 新克隆一份做字节核对，**克隆时就关掉换行转换**：
     `git clone -c core.autocrlf=false https://github.com/YatmingLuk/agent-selection-audit-registrations.git "D:\Codex\2026-10-23\task-5\cl195_timestamp_push8\verify"`
     在 `verify\push8_2026-11-14\` 里按 `SHA256SUMS_push8.txt` 逐行核对，16 行全部一致；
   - 顺带在 `verify\push7_2026-11-14\` 里按 `SHA256SUMS_push7.txt` 逐行核对（25 行），确认前一次推送的内容没有被改动。

## 禁止

- 不修改、不重命名、不删除源文件夹和仓库里已有的任何文件；不"顺手"修格式、换行符或编码。
- 不向仓库添加清单以外的任何文件。
- 不改仓库的可见性、设置；不用 `--force`、`--amend`、`rebase`、`reset --hard`。
- 推送被拒绝、要求登录或弹出认证窗口时，停下报告，不换别的认证方式重试。
- 不做本文没有列出的任何测试、检查或整理。

- 提交时间很重要：完成推送后不要拖延回报。

## 回报

写 `D:\Codex\2026-10-23\task-5\cl195_timestamp_push8\REPORT_CL195.md`（这个报告文件要写），并在回复里给出：提交的 40 位哈希和 `git log -1 --format=%cI` 的时间；推送输出的最后几行；第 1、4、8 步核对各自的结果（含第 7 次推送那 25 行的结果）；任何与本文不符的情况。
