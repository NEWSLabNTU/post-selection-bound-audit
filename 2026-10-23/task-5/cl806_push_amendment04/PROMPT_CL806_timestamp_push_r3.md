# CL806（r3；r1、r2 未过提交检查，作废）：登记文件推送（Wayformer 修订 04 r5、设计页 r6、签字记录、17:50 裁定、补充 07 AutoBot 越界报告；早于第一个 Wayformer 噪声对照前向与标签）

Tier 3 - 写错的代价是推上去的字节与签字的字节不同，或推送晚于第一个噪声对照前向或标签，“事先登记”失去外部证据；恢复途径是推送前后两次按清单逐行核对，新克隆复验，失败即停不改。
Action: push [清单 SHA256SUMS_push_cl806.txt]
写于 2026-11-30 18:46，审查会话“Wayformer装批修订审查”，skills 发布 `T5\cl635_skills_release_active`。执行方：Codex，做过 CL786 推送的会话（最近交付 `cl786_push_amendments_02_03_mtr\REPORT_CL786_PUSH.md` [C06]）；那个会话不在了就开新会话。不要使用 workflow skill、子代理或多代理编排。

**负责人把本派发发出，即构成他对这次推送内容的批准，包括清单所列文件的确切字节。** 签字记录在包内 [C02]。

## 任务

把已经准备好的文件夹**原样**加进 CL141 建的本地仓库，提交并推送。文件清单已固定，不挑选、不修改、不整理。只新增文件，不改、不删仓库里已有的任何文件。

- 源文件夹（只读）：`D:\Codex\2026-10-23\task-5\cl806_push_amendment04\staging\push_cl806_2026-11-30\`
- 本地仓库：`D:\Codex\2026-10-23\task-5\cl141_timestamp_repo\repo\`
- 远端：`https://github.com/YatmingLuk/agent-selection-audit-registrations`
- 凭据与配置：使用本机已配置好的 git 凭据和仓库级配置。不改全局配置，不新建 token，不把凭据写进任何文件或输出。

## 步骤（按顺序；任何一步核对不过就停下报告，不要自行修复）

1. **核对源文件夹。**
   - `SHA256SUMS_push_cl806.txt` 的 SHA-256 与 [C01] 相同。
   - 清单共 6 行，逐行重算全部一致；文件夹下文件总数 7（6 个列出的文件加清单自己），没有多余文件 [C01]。
   - 清单里这四份的摘要与签字或绑定的字节相同：修订 04 r5 [C03]、设计页 r6 [C04]、签字记录 [C02]、补充 07 报告 [C05]。
2. **核对本地仓库的起点。**
   - `git config core.autocrlf` 输出 `false`；`user.name` 与 `user.email` 有值，不要改。
   - `git status --porcelain` 为空。
   - 记下 `git rev-parse HEAD` [N01]。执行 `git fetch origin` [N01]。若 `origin/main` 等于 HEAD，继续 [N01]。若 `origin/main` 更新：只有当新提交全部是新增文件（`git diff --name-status HEAD origin/main` 每行都是 `A`）且不含 `push_cl806_2026-11-30/` 时，先 `git merge --ff-only origin/main`，记下新的 HEAD，再继续；否则停下报告 [N01]。若本地 HEAD 领先 `origin/main`（有未推送的提交），停下报告 [N01]。
   - 仓库根目录下不存在 `push_cl806_2026-11-30` [N01]。
3. 把 `push_cl806_2026-11-30` 整个复制到仓库根目录，保持目录结构与文件名。
4. 在 `repo\push_cl806_2026-11-30\` 里按清单逐行再核一次，6 行全部一致 [N01]。
5. 执行 `git add -A` [N01]。之后 `git status --porcelain` 是 7 个新增文件（状态 `A`），路径都以 `push_cl806_2026-11-30/` 开头，没有 `M` 或 `D` [N01]。
6. 提交，提交信息用下面三行原文：

   ```
   Registration records, push of 2026-11-30 (CL806): Wayformer nuPlan Amendment 04 r5 (slot order: synchronised permutation gate; noise controls read on re-sorted inputs, registered inputs paired as secondary), design page r6, owner signature and ruling, AutoBot boundary-share report; before the first Wayformer noise-control forward and label

   6 files + SHA256SUMS_push_cl806.txt; README_push_cl806.md states what is fixed; no data, predictions, labels or truth
   ```

7. 执行 `git push origin HEAD`。普通推送：不用 `--force`，不建分支，不打 tag，不开 PR。
8. **推送后核对。**
   - `git status -sb` 显示与 `origin/main` 一致。
   - 新克隆一份，克隆时关掉换行转换：
     `git clone -c core.autocrlf=false https://github.com/YatmingLuk/agent-selection-audit-registrations.git "D:\Codex\2026-10-23\task-5\cl806_push_amendment04\verify"`
   - 在 `verify\push_cl806_2026-11-30\` 里按清单逐行核对，6 行全部一致 [N01]。
   - 记下提交哈希与提交时间（`git log -1 --format="%H %cI"`）。

## 核对纪律（原样适用）

1. 报不一致就停：保存第一次的原始输出，列出不一致项，停下报告。不得修改核对、文件或输入去迁就。
2. 核对脚本先定后跑。
3. 写出核对范围：比较了多少项、哪些项。
4. “已推送”“已核对”必须以命令输出为据。
5. 不确定就停下问，不要猜。
6. 已交付的文件不原地改。

## 交付

`D:\Codex\2026-10-23\task-5\cl806_push_amendment04\REPORT_CL806_PUSH.md`，写明每一步的结果、提交哈希与时间（UTC+08:00），以及克隆核对的结果 [N01]。

```claims
N01 | nocode | push procedure checks the executor runs with git and sha256, not statements about existing code
C01 | sha | T5\cl806_push_amendment04\staging\push_cl806_2026-11-30\SHA256SUMS_push_cl806.txt | 6680b12160e739c026529b4338cd8633d2f1a8b134b203b3e49e415d5fdc9fa4
C02 | sha | T5\cl806_push_amendment04\staging\push_cl806_2026-11-30\wayformer_amendment04\SIGNATURE_2026-11-30_1842_WAYFORMER_AMENDMENT04_r5_b.md | 80a36269cfa92b217252cf3f2c7d2358e7b15846cd32c65d10bd2b8dc97d920b
C03 | sha | T5\cl806_push_amendment04\staging\push_cl806_2026-11-30\wayformer_amendment04\AMENDMENT_04_WAYFORMER_NUPLAN_v1_0_DRAFT_r5.md | b3c1b3b3abc43912f37a3bf4b87448433035652edc1f6d70a8f6e063f4e73ffa
C04 | sha | T5\cl806_push_amendment04\staging\push_cl806_2026-11-30\wayformer_amendment04\DESIGN_WAYFORMER_AMENDMENT04_SLOT_ORDER_20261130_r6.md | 5fceac298dcbe94fcdfac04cd8527c8acb5568ef262a6579bd7643b74a3161fe
C05 | sha | T5\cl806_push_amendment04\staging\push_cl806_2026-11-30\autobot_boundary\REPORT_CL788_SUPP07_AUTOBOT_BOUNDARY_20261130.md | 3c9453a2b0c11964a3350eee18799b6a470f93789151ba4209dd1b10805fa05f
C06 | sha | T5\cl786_push_amendments_02_03_mtr\REPORT_CL786_PUSH.md | 3fac10e4c7adee5ece7cfedcf72a128d4d99512703499bc61818c30dc2bb67a9
C07 | exec | T5\cl806_push_amendment04\staging\push_cl806_2026-11-30\SHA256SUMS_push_cl806.txt | 6680b12160e739c026529b4338cd8633d2f1a8b134b203b3e49e415d5fdc9fa4
```
