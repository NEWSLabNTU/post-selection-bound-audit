# CL171：登记文件第 4 次推送（策略流程代码冻结、策略阶段补充说明 2、种子 3 与跨种子记录）

## 任务

把一个已经准备好的文件夹**原样**加进 CL141、CL148、CL161 用过的那个本地仓库，提交并推送。文件清单已固定，你不需要挑选、修改或整理任何文件。只新增文件，不改、不删仓库里已有的任何文件。

- 源文件夹（只读）：`D:\Codex\2026-10-23\task-5\cl171_timestamp_push4\staging\push4_2026-11-14\`
  （它的上一级 `staging\` 里有一个 `SUMS.tmp`，是准备清单时留下的临时文件，不属于源文件夹，不要复制、不要动它。）
- 本地仓库（CL141 建的，沿用）：`D:\Codex\2026-10-23\task-5\cl141_timestamp_repo\repo\`
- 远端：`https://github.com/YatmingLuk/agent-selection-audit-registrations`
- 使用本机已配置好的 git 凭据和这个仓库里已有的仓库级配置（作者身份、`core.autocrlf false`）。不改全局配置，不新建 token，不把凭据写进任何文件或输出。

## 步骤（按顺序，任何一步的核对不过就停下报告，不要自行修复）

1. 核对源文件夹：
   - `push4_2026-11-14\SHA256SUMS_push4.txt` 的 SHA-256 必须是 `84938bf95b26a4a0bdc974291d7e3279189ce76888ab32c74afdeb8eec840677`。
   - 该清单有 34 行；逐行重算，34 行全部一致。
   - 文件夹下文件总数是 35（34 个列出的文件加清单自己），没有多余文件。
   - 清单里下面三行的哈希必须是：
     - `policy_stage/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_02.md`：`6ca9028664c158db26b8ac9b533d0cdada21ba72021222a6c04b1b7d2e6324ef`
     - `policy_pipeline_code/FREEZE_RECORD_v1.md`：`6b5529f0a8b95054be940b1e5b7680b41c106c7092c5a795dd47672c7598cf0c`
     - `policy_pipeline_code/deploy_cl162_stage2.tar`：`55c174272d7d961e5535a01f8c60e514557984cd8dcb3e3595b7d067cd745751`
   - `deploy_cl162_stage2.tar` 是二进制文件，原样复制，不解包、不重新打包。
2. 在本地仓库里核对起点：
   - `git config core.autocrlf` 输出 `false`；`git config user.name` 与 `git config user.email` 有值（不要改它们）。
   - `git status --porcelain` 为空。
   - `git fetch origin`，然后 `git rev-parse HEAD` 与 `git rev-parse origin/main` 都等于 `45e9843d810e05e828d00a1295c6601f573719fe`。远端有别的新提交就停下报告。
   - 仓库根目录下不存在 `push4_2026-11-14`。
3. 把源文件夹 `push4_2026-11-14` 整个复制到仓库根目录（结果是 `repo\push4_2026-11-14\...`），保持目录结构和文件名不变。
4. 在 `repo\push4_2026-11-14\` 里按 `SHA256SUMS_push4.txt` 再逐行核对，34 行全部一致。
5. `git add -A`，然后 `git status --porcelain`：必须正好是 35 个新增文件（状态 `A`），路径都以 `push4_2026-11-14/` 开头，没有修改（`M`）或删除（`D`）。
6. 提交，提交信息用下面三行原文：

   ```
   Registration records, push 4 (2026-11-14): frozen policy pipeline code, policy-stage addendum 2, seed 3 and cross-seed records

   34 files + SHA256SUMS_push4.txt (sha256 84938bf95b26a4a0bdc974291d7e3279189ce76888ab32c74afdeb8eec840677); policy pipeline freeze record sha256 6b5529f0a8b95054be940b1e5b7680b41c106c7092c5a795dd47672c7598cf0c
   ```

7. `git push origin HEAD`。普通推送，不用 `--force`，不建分支，不打 tag，不开 PR。
8. 推送后核对：
   - `git status -sb` 显示与 `origin/main` 一致；
   - 新克隆一份做字节核对，**克隆时就关掉换行转换**：
     `git clone -c core.autocrlf=false https://github.com/YatmingLuk/agent-selection-audit-registrations.git "D:\Codex\2026-10-23\task-5\cl171_timestamp_push4\verify"`
     在 `verify\push4_2026-11-14\` 里按 `SHA256SUMS_push4.txt` 逐行核对，34 行全部一致；
   - 顺带在 `verify\push3_2026-11-13\` 里按 `SHA256SUMS_push3.txt` 逐行核对（42 行），确认前一次推送的内容没有被改动。

## 禁止

- 不修改、不重命名、不删除源文件夹和仓库里已有的任何文件；不"顺手"修格式、换行符或编码。
- 不向仓库添加清单以外的任何文件。
- 不改仓库的可见性、设置；不用 `--force`、`--amend`、`rebase`、`reset --hard`。
- 推送被拒绝、要求登录或弹出认证窗口时，停下报告，不换别的认证方式重试。
- 不做本文没有列出的任何测试、检查或整理。

## 回报

写 `D:\Codex\2026-10-23\task-5\cl171_timestamp_push4\REPORT_CL171.md`（这个报告文件要写），并在回复里给出：提交的 40 位哈希和 `git log -1 --format=%cI` 的时间；推送输出的最后几行；第 1、4、8 步核对各自的结果（含第 3 次推送那 42 行的结果）；任何与本文不符的情况。
