# CL786（r2；无 r2 的一份落成旧稿被拒，作废）：登记文件推送（Wayformer 修订 03 r10、修订 02 r8、MTR 设计页 r10 及签字记录；早于第一个正式 Wayformer 或 MTR 账本与标签）

级别 3 - 写错的代价是推上去的字节与签字的字节不同，或推送晚于第一个账本或标签，“事先登记”失去外部证据；恢复途径是推送前后两次按清单逐行核对，新克隆复验，失败即停不改。
Action: push [清单 SHA256SUMS_push_cl786.txt]
写于 2026-11-30 02:45，CL779 审查会话，skills 发布 `T5\cl635_skills_release_active`。执行方：Codex，做过第 63 次推送的会话（最近交付 `cl741_rulings_2111_freeze_addendum06_push63\REPORT_CL742_PUSH63.md` [C06]）；那个会话不在了就开新会话。不要使用 workflow skill、子代理或多代理编排。

**负责人把本派发发出，即构成他对这次推送内容的批准，包括清单所列文件的确切字节。** 三份文本的签字记录在包内 [C02][C03][C04]。

## 任务

把已经准备好的文件夹**原样**加进 CL141 建的本地仓库，提交并推送。文件清单已固定，不挑选、不修改、不整理。只新增文件，不改、不删仓库里已有的任何文件。

- 源文件夹（只读）：`D:\Codex\2026-10-23\task-5\cl786_push_amendments_02_03_mtr\staging\push_cl786_2026-11-30\`
- 本地仓库：`D:\Codex\2026-10-23\task-5\cl141_timestamp_repo\repo\`
- 远端：`https://github.com/YatmingLuk/agent-selection-audit-registrations`
- 凭据与配置：使用本机已配置好的 git 凭据和仓库级配置。不改全局配置，不新建 token，不把凭据写进任何文件或输出。

## 步骤（按顺序；任何一步核对不过就停下报告，不要自行修复）

1. **核对源文件夹。**
   - `SHA256SUMS_push_cl786.txt` 的 SHA-256 与 [C01] 相同。
   - 清单共 12 行，逐行重算全部一致；文件夹下文件总数 13（12 个列出的文件加清单自己），没有多余文件 [C01]。
   - 清单里这三份的摘要与签字的字节相同：`wayformer_amendment03/AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md` [C02]；`wayformer_amendment02/AMENDMENT_02_WAYFORMER_NUPLAN_v1_0_DRAFT_r8.md` [C03]；`mtr_design_r10/DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md` [C04]。
2. **核对本地仓库的起点。**
   - `git config core.autocrlf` 输出 `false`；`user.name` 与 `user.email` 有值，不要改。
   - `git status --porcelain` 为空。
   - `git rev-parse HEAD` 等于 `1c8f7c6022350b6e0dba21ce3cf91b3f66968742`（第 63 次推送 [C06]）。
   - 执行 `git fetch origin`。若 `origin/main` 等于 HEAD，继续。若 `origin/main` 更新：只有当新提交全部是新增文件（`git diff --name-status HEAD origin/main` 每行都是 `A`）且不含 `push_cl786_2026-11-30/` 时，先 `git merge --ff-only origin/main`，记下新的 HEAD，再继续；否则停下报告。另一个审查会话可能刚推过植入信号对照的文件，这是允许快进的原因。
   - 仓库根目录下不存在 `push_cl786_2026-11-30`。
3. 把 `push_cl786_2026-11-30` 整个复制到仓库根目录，保持目录结构与文件名。
4. 在 `repo\push_cl786_2026-11-30\` 里按清单逐行再核一次，12 行全部一致。
5. 执行 `git add -A`。之后 `git status --porcelain` 是 13 个新增文件（状态 `A`），路径都以 `push_cl786_2026-11-30/` 开头，没有 `M` 或 `D`。
6. 提交，提交信息用下面三行原文：

   ```
   Registration records, push of 2026-11-30 (CL786): Wayformer nuPlan Amendment 03 r10 (evaluation packing, exact dual scoring), Amendment 02 r8 (theta reading and four-component cross-model statement), MTR design page r10 with its packing clauses, owner signatures and rulings; before the first formal Wayformer or MTR ledger and label

   12 files + SHA256SUMS_push_cl786.txt; README_push_cl786.md states what is fixed; no data, predictions, labels or truth
   ```

7. 执行 `git push origin HEAD`。普通推送：不用 `--force`，不建分支，不打 tag，不开 PR。
8. **推送后核对。**
   - `git status -sb` 显示与 `origin/main` 一致。
   - 新克隆一份，克隆时关掉换行转换：
     `git clone -c core.autocrlf=false https://github.com/YatmingLuk/agent-selection-audit-registrations.git "D:\Codex\2026-10-23\task-5\cl786_push_amendments_02_03_mtr\verify"`
   - 在 `verify\push_cl786_2026-11-30\` 里按清单逐行核对，12 行全部一致。
   - 记下提交哈希与提交时间（`git log -1 --format="%H %cI"`）。

## 核对纪律（原样适用）

1. 报不一致就停：保存第一次的原始输出，列出不一致项，停下报告。不得修改核对、文件或输入去迁就。
2. 核对脚本先定后跑。
3. 写出核对范围：比较了多少项、哪些项。
4. “已推送”“已核对”必须以命令输出为据。
5. 不确定就停下问，不要猜。
6. 已交付的文件不原地改。

## 交付

`D:\Codex\2026-10-23\task-5\cl786_push_amendments_02_03_mtr\REPORT_CL786_PUSH.md`，写明每一步的结果、提交哈希与时间（UTC+08:00），以及克隆核对的结果。

```claims
C01 | sha | T5\cl786_push_amendments_02_03_mtr\staging\push_cl786_2026-11-30\SHA256SUMS_push_cl786.txt | d282b703335cf27b4c9d8bdbbc96f7fa32199018645a976b68906c63e7a596b5
C02 | sha | T5\cl786_push_amendments_02_03_mtr\staging\push_cl786_2026-11-30\wayformer_amendment03\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301
C03 | sha | T5\cl786_push_amendments_02_03_mtr\staging\push_cl786_2026-11-30\wayformer_amendment02\AMENDMENT_02_WAYFORMER_NUPLAN_v1_0_DRAFT_r8.md | 691d068a77959d0f8af11b3aa20df9128c1965eb468341e6821b940abe64fb0c
C04 | sha | T5\cl786_push_amendments_02_03_mtr\staging\push_cl786_2026-11-30\mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | e14decb1144a8547196afdfe2f729b92a7e9120b3f6436adfd2a820e1c2de24a
C05 | exec | T5\cl786_push_amendments_02_03_mtr\staging\push_cl786_2026-11-30\SHA256SUMS_push_cl786.txt | d282b703335cf27b4c9d8bdbbc96f7fa32199018645a976b68906c63e7a596b5
C06 | line | T5\cl741_rulings_2111_freeze_addendum06_push63\REPORT_CL742_PUSH63.md | 29 | contains "481a354..1c8f7c6  HEAD -> main"
```
