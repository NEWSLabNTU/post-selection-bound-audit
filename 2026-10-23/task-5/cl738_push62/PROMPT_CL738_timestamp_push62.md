# CL738：登记文件第 62 次推送（策略阶段补充说明 05 冻结版、负责人 19:53 裁定、设计页 r6、第二族可行性的推导形式；早于本对照的任何真实收益读取，也早于阶段 0 计算替身保持率）

级别 3 - 写错的代价是推上去的字节与签字的字节不同，或推送晚于阶段 0 的数，“事先写定”失去外部证据；恢复途径是推送前后两次按清单逐行核对，新克隆复验，失败即停不改。
Action: push [清单 SHA256SUMS_push62.txt]
写于 2026-11-28 20:08，审查方，skills 发布 `T5\cl635_skills_release_active`。执行方：Codex，做过第 59 次推送的会话（最近交付 `cl489_push59\REPORT_CL489_PUSH59.md`）；不在了就开新会话。不要使用 workflow skill、子代理或多代理编排。

**负责人把本派发发出，即构成他对这次推送内容的批准，包括清单所列文件的确切字节。**

## 任务

把已经准备好的文件夹**原样**加进 CL141 建的本地仓库，提交并推送。文件清单已固定，不挑选、不修改、不整理。只新增文件，不改、不删仓库里已有的任何文件。

- 源文件夹（只读）：`D:\Codex\2026-10-23\task-5\cl738_push62\staging\push62_2026-11-28\`
- 本地仓库：`D:\Codex\2026-10-23\task-5\cl141_timestamp_repo\repo\`
- 远端：`https://github.com/YatmingLuk/agent-selection-audit-registrations`
- 凭据与配置：使用本机已配置好的 git 凭据和仓库级配置。不改全局配置，不新建 token，不把凭据写进任何文件或输出。

## 步骤（按顺序；任何一步核对不过就停下报告，不要自行修复）

1. **核对源文件夹。**
   - `SHA256SUMS_push62.txt` 的 SHA-256 是 `db13627cc3c0792637f2176380c437881866ad983d8ff0471cb01ed4d0ec23bf` [C01]。
   - 清单共 5 行，逐行重算，全部一致；文件夹下文件总数是 6（5 个列出的文件加清单自己），没有多余文件 [C01]。
   - 清单里这三份的摘要：冻结版 `policy_addendum05/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md` 为 `dcd7b4bc21eae945ad4af6d9cb3ef4cf82164aff4f6d9751096ae8035e51a40e` [C03]；`planted_signal/DERIVATION_FAMILY2_FEASIBILITY_v1_0.md` 为 `9c1617d5c22d9ec3fb4ea8894d7d4a0c7edad9d4f51dfb0a67697682901f5029` [C04]；`rulings/RULINGS_2026-11-28_1953_three_items.md` 为 `1de7245292fd921b91bfdd917b6e716a6d5222066a7a23600963f03721a9953c` [C05]。
2. **核对本地仓库的起点。**
   - `git config core.autocrlf` 输出 `false`；`user.name` 与 `user.email` 有值，不要改。
   - `git status --porcelain` 为空。
   - 执行 `git fetch origin` 后，`git rev-parse HEAD` 与 `git rev-parse origin/main` 都等于 `5852077bef441e38bed3d9412518e6359b226ecf`（第 61 次推送，审查方在本机仓库读 `git log`）。远端若有别的新提交，停下报告。
   - 仓库根目录下不存在 `push62_2026-11-28`。
3. 把 `push62_2026-11-28` 整个复制到仓库根目录，保持目录结构与文件名。
4. 在 `repo\push62_2026-11-28\` 里按清单逐行再核一次，5 行全部一致。
5. 执行 `git add -A`。之后 `git status --porcelain` 是 6 个新增文件（状态 `A`），路径都以 `push62_2026-11-28/` 开头，没有 `M` 或 `D`。
6. 提交，提交信息用下面三行原文：

   ```
   Registration records, push 62 (2026-11-28): policy-stage addendum 05 frozen (planted-signal sensitivity control on AutoBot nuPlan dev), the owner's ruling of 19:53, the signed design page r6, and the pre-specified feasibility rule for the persistence-preserving permutation family; before any read of the stored dev gain table for this control and before stage-0 donor-retention counts are computed

   5 files + SHA256SUMS_push62.txt; README_push62.md states what is fixed; no data, predictions, labels or truth
   ```

7. 执行 `git push origin HEAD`。普通推送：不用 `--force`，不建分支，不打 tag，不开 PR。
8. **推送后核对。**
   - `git status -sb` 显示与 `origin/main` 一致。
   - 新克隆一份，克隆时关掉换行转换：
     `git clone -c core.autocrlf=false https://github.com/YatmingLuk/agent-selection-audit-registrations.git "D:\Codex\2026-10-23\task-5\cl738_push62\verify"`
   - 在 `verify\push62_2026-11-28\` 里按清单逐行核对，5 行全部一致。
   - 记下提交哈希与提交时间（`git log -1 --format=%H %cI`）。

## 核对纪律（原样适用）

1. 报不一致就停：保存第一次的原始输出，列出不一致项，停下报告。不得修改核对、文件或输入去迁就。
2. 核对脚本先定后跑。
3. 写出核对范围：比较了多少项、哪些项。
4. “已推送”“已核对”必须以命令输出为据。
5. 不确定就停下问，不要猜。
6. 已交付的文件不原地改。

## 交付

`D:\Codex\2026-10-23\task-5\cl738_push62\REPORT_CL738_PUSH62.md`，写明每一步的结果、提交哈希与时间（UTC+08:00），以及克隆核对的结果。

```claims
C01 | sha | T5\cl738_push62\staging\push62_2026-11-28\SHA256SUMS_push62.txt | db13627cc3c0792637f2176380c437881866ad983d8ff0471cb01ed4d0ec23bf
C03 | sha | T5\cl738_push62\staging\push62_2026-11-28\policy_addendum05\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md | dcd7b4bc21eae945ad4af6d9cb3ef4cf82164aff4f6d9751096ae8035e51a40e
C04 | sha | T5\cl738_push62\staging\push62_2026-11-28\planted_signal\DERIVATION_FAMILY2_FEASIBILITY_v1_0.md | 9c1617d5c22d9ec3fb4ea8894d7d4a0c7edad9d4f51dfb0a67697682901f5029
C05 | sha | T5\cl738_push62\staging\push62_2026-11-28\rulings\RULINGS_2026-11-28_1953_three_items.md | 1de7245292fd921b91bfdd917b6e716a6d5222066a7a23600963f03721a9953c
C06 | exec | T5\cl738_push62\staging\push62_2026-11-28\SHA256SUMS_push62.txt | db13627cc3c0792637f2176380c437881866ad983d8ff0471cb01ed4d0ec23bf
```
