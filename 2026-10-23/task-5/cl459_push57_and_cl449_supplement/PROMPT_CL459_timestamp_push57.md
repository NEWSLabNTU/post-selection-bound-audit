# CL459：登记文件第 57 次推送（Wayformer nuPlan 次要复现计划 v1.0 的冻结；盲终拟合执行规格 v0.2 及其各项裁定；留出集 N6 收益集中度的细节；第 34 轮问询。早于任何 Wayformer 训练与标签，早于盲终拟合的任何一次真实启动，早于 AutoBot 留出集的读取）

执行方：Codex（做过第 56 次推送的那个会话最好；不在了就开新会话）。审查方派发，2026-11-21 14:26（UTC+08:00，写前读过时钟：14:25:47）。不要使用 workflow skill、子代理或多代理编排。

**用户把本派发发出，即构成他对下面这份文件确切字节的批准：**
`cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md`，SHA-256 `405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e`。推送完成后该计划即为冻结。

## 任务

把一个已经准备好的文件夹**原样**加进 CL141 建的、此前 56 次推送用过的那个本地仓库，提交并推送。文件清单已固定，你不需要挑选、修改或整理任何文件。只新增文件，不改、不删仓库里已有的任何文件。

- 源文件夹（只读）：`D:\Codex\2026-10-23\task-5\cl459_push57_and_cl449_supplement\staging\push57_2026-11-21\`
- 本地仓库（沿用）：`D:\Codex\2026-10-23\task-5\cl141_timestamp_repo\repo\`
- 远端：`https://github.com/YatmingLuk/agent-selection-audit-registrations`
- 使用本机已配置好的 git 凭据和这个仓库里已有的仓库级配置（作者身份、`core.autocrlf false`）。不改全局配置，不新建 token，不把凭据写进任何文件或输出。

## 步骤（按顺序，任何一步的核对不过就停下报告，不要自行修复）

1. 核对源文件夹：
   - `push57_2026-11-21\SHA256SUMS_push57.txt` 的 SHA-256 必须是 `9ab88e377354550642351b25bf5641ebe9045a0f519032c6cf2da7e6336de2e5`。
   - 该清单有 25 行；逐行重算，25 行全部一致。
   - 文件夹下文件总数是 26（25 个列出的文件加清单自己），没有多余文件。全部是 UTF-8 文本文件。
   - 清单中三份文件的摘要必须是：
     `cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md` — `405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e`；
     `cl439_heldout_blind_final_fit/out/SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md` — `032201e7e82d70e27cc6e5dc94ecb1335199d2fc0821520760307448984eb252`；
     `cl459_push57_and_cl449_supplement/RULINGS_2026-11-21_1424_six_approval_items.md` — `f932ea0aaf9c41bf397c8ce6c6238b0e46d4b56af7cb6b0c11f8158f0a213fb1`。
2. 在本地仓库里核对起点：
   - `git config core.autocrlf` 输出 `false`；`git config user.name` 与 `git config user.email` 有值（不要改它们）。
   - `git status --porcelain` 为空。
   - `git fetch origin`，然后 `git rev-parse HEAD` 与 `git rev-parse origin/main` 都等于 `8470e2797737185f098cb4fa3a6d8a9eb7e3deec`（第 56 次推送）。远端有别的新提交就停下报告。
   - 仓库根目录下不存在 `push57_2026-11-21`。
3. 把源文件夹 `push57_2026-11-21` 整个复制到仓库根目录（结果是 `repo\push57_2026-11-21\...`），保持目录结构和文件名不变。
4. 在 `repo\push57_2026-11-21\` 里按 `SHA256SUMS_push57.txt` 再逐行核对，25 行全部一致。
5. `git add -A`，然后 `git status --porcelain`：必须正好是 26 个新增文件（状态 `A`），路径都以 `push57_2026-11-21/` 开头，没有修改（`M`）或删除（`D`）。
6. 提交，提交信息用下面三行原文：

   ```
   Registration records, push 57 (2026-11-21): the Wayformer secondary replication plan for nuPlan, v1.0, frozen as the exact bytes of its second candidate (sha256 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e), with its reviews and the lead's rulings, before any Wayformer training or label; the execution specification v0.2 of the blind full-development final fit with the rulings on its seal, relaunch and repair rules, before any real launch; the held-out N6 gain-concentration details for both models, before any held-out read; consultation round 34

   25 files + SHA256SUMS_push57.txt (sha256 9ab88e377354550642351b25bf5641ebe9045a0f519032c6cf2da7e6336de2e5); README_push57.md states what is fixed; the WOMD module draft is included as a draft and is not frozen
   ```

7. `git push origin HEAD`。普通推送，不用 `--force`，不建分支，不打 tag，不开 PR。
8. 推送后核对：
   - `git status -sb` 显示与 `origin/main` 一致；
   - 新克隆一份做字节核对，**克隆时就关掉换行转换**：
     `git clone -c core.autocrlf=false https://github.com/YatmingLuk/agent-selection-audit-registrations.git "D:\Codex\2026-10-23\task-5\cl459_push57_and_cl449_supplement\verify"`
     在 `verify\push57_2026-11-21\` 里按 `SHA256SUMS_push57.txt` 逐行核对，25 行全部一致；
   - 顺带在 `verify\push56_2026-11-20\` 里按 `SHA256SUMS_push56.txt` 逐行核对（27 行），确认前一次推送的内容没有被改动。

## 回报

写 `D:\Codex\2026-10-23\task-5\cl459_push57_and_cl449_supplement\REPORT_CL459_PUSH57.md`：新提交的完整哈希与提交时间（`git log -1 --format="%H %cI"`）；第 1、2、4、5、8 步各项核对的结果；任何与上面不符之处。回复里给出提交哈希与提交时间。
