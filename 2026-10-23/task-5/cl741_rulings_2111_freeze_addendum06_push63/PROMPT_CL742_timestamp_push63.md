# CL742：登记文件第 63 次推送（策略阶段补充说明 06 冻结版、第二族可行性推导 v1.2、模拟与枚举、负责人 21:11 裁定；早于阶段 0 在真实无标签输入上计算替身保持率）

级别 3 - 写错的代价是推上去的字节与签字的字节不同，或推送晚于阶段 0 的数，“事先写定”失去外部证据；恢复途径是推送前后两次按清单逐行核对，新克隆复验，失败即停不改。
Action: push [清单 SHA256SUMS_push63.txt]
写于 2026-11-28 21:15，审查方，skills 发布 `T5\cl635_skills_release_active`。执行方：Codex，做过第 62 次推送的会话（最近交付 `cl738_push62\REPORT_CL738_PUSH62.md` [C06]）；不在了就开新会话。不要使用 workflow skill、子代理或多代理编排。

**负责人把本派发发出，即构成他对这次推送内容的批准，包括清单所列文件的确切字节。**

## 任务

把已经准备好的文件夹**原样**加进 CL141 建的本地仓库，提交并推送。文件清单已固定，不挑选、不修改、不整理。只新增文件，不改、不删仓库里已有的任何文件。

- 源文件夹（只读）：`D:\Codex\2026-10-23\task-5\cl741_rulings_2111_freeze_addendum06_push63\staging\push63_2026-11-28\`
- 本地仓库：`D:\Codex\2026-10-23\task-5\cl141_timestamp_repo\repo\`
- 远端：`https://github.com/YatmingLuk/agent-selection-audit-registrations`
- 凭据与配置：使用本机已配置好的 git 凭据和仓库级配置。不改全局配置，不新建 token，不把凭据写进任何文件或输出。

## 步骤（按顺序；任何一步核对不过就停下报告，不要自行修复）

1. **核对源文件夹。**
   - `SHA256SUMS_push63.txt` 的 SHA-256 是 `06c054c1d924d34d5c0b39bf2f31ae2f6bf6dd81f51af4bd1ef7a2ad91a6554e` [C01]。
   - 清单共 8 行，逐行重算，全部一致；文件夹下文件总数是 9（8 个列出的文件加清单自己），没有多余文件 [C01]。
   - 清单里这三份的摘要：`policy_addendum06/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_06.md` 为 `866ddea830b271cbc5ae1003dd87eb105aaba2e1ac1cad61e16dae095144a1dc` [C02]；`planted_signal/DERIVATION_FAMILY2_FEASIBILITY_v1_2.md` 为 `ab928e378aa2b1aa989c7a99409555c1ee790e4c470e14bf8ffcad28213a609c` [C03]；`rulings/RULINGS_2026-11-28_2111_four_items.md` 为 `165a448d8952c8dd628c614dd92864d519f72d744a8531f367934c0ce1c9de01` [C04]。
2. **核对本地仓库的起点。**
   - `git config core.autocrlf` 输出 `false`；`user.name` 与 `user.email` 有值，不要改。
   - `git status --porcelain` 为空。
   - 执行 `git fetch origin` 后，`git rev-parse HEAD` 与 `git rev-parse origin/main` 都等于 `481a354b4defa5aefc9f3e63f765deb2c4dbcd8d`（第 62 次推送，见你的回报 [C06]）。远端若有别的新提交，停下报告。
   - 仓库根目录下不存在 `push63_2026-11-28`。
3. 把 `push63_2026-11-28` 整个复制到仓库根目录，保持目录结构与文件名。
4. 在 `repo\push63_2026-11-28\` 里按清单逐行再核一次，8 行全部一致。
5. 执行 `git add -A`。之后 `git status --porcelain` 是 9 个新增文件（状态 `A`），路径都以 `push63_2026-11-28/` 开头，没有 `M` 或 `D`。
6. 提交，提交信息用下面三行原文：

   ```
   Registration records, push 63 (2026-11-28): policy-stage addendum 06 frozen (revised persistence-preserving permutation family for the planted-signal control: independent per-role recording-level permutations, cycle-induced within windows; feasibility per policy), feasibility rule v1.2, simulations and enumeration, and the owner's ruling of 21:11; before stage-0 donor-retention counts on the real label-free inputs and before any read of the stored dev gain table for this control

   8 files + SHA256SUMS_push63.txt; README_push63.md states what is fixed; no data, predictions, labels or truth
   ```

7. 执行 `git push origin HEAD`。普通推送：不用 `--force`，不建分支，不打 tag，不开 PR。
8. **推送后核对。**
   - `git status -sb` 显示与 `origin/main` 一致。
   - 新克隆一份，克隆时关掉换行转换：
     `git clone -c core.autocrlf=false https://github.com/YatmingLuk/agent-selection-audit-registrations.git "D:\Codex\2026-10-23\task-5\cl741_rulings_2111_freeze_addendum06_push63\verify"`
   - 在 `verify\push63_2026-11-28\` 里按清单逐行核对，8 行全部一致。
   - 记下提交哈希与提交时间（`git log -1 --format="%H %cI"`）。

## 核对纪律（原样适用）

1. 报不一致就停：保存第一次的原始输出，列出不一致项，停下报告。不得修改核对、文件或输入去迁就。
2. 核对脚本先定后跑。
3. 写出核对范围：比较了多少项、哪些项。
4. “已推送”“已核对”必须以命令输出为据。
5. 不确定就停下问，不要猜。
6. 已交付的文件不原地改。

## 交付

`D:\Codex\2026-10-23\task-5\cl741_rulings_2111_freeze_addendum06_push63\REPORT_CL742_PUSH63.md`，写明每一步的结果、提交哈希与时间（UTC+08:00），以及克隆核对的结果。

```claims
C01 | sha | T5\cl741_rulings_2111_freeze_addendum06_push63\staging\push63_2026-11-28\SHA256SUMS_push63.txt | 06c054c1d924d34d5c0b39bf2f31ae2f6bf6dd81f51af4bd1ef7a2ad91a6554e
C02 | sha | T5\cl741_rulings_2111_freeze_addendum06_push63\staging\push63_2026-11-28\policy_addendum06\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_06.md | 866ddea830b271cbc5ae1003dd87eb105aaba2e1ac1cad61e16dae095144a1dc
C03 | sha | T5\cl741_rulings_2111_freeze_addendum06_push63\staging\push63_2026-11-28\planted_signal\DERIVATION_FAMILY2_FEASIBILITY_v1_2.md | ab928e378aa2b1aa989c7a99409555c1ee790e4c470e14bf8ffcad28213a609c
C04 | sha | T5\cl741_rulings_2111_freeze_addendum06_push63\staging\push63_2026-11-28\rulings\RULINGS_2026-11-28_2111_four_items.md | 165a448d8952c8dd628c614dd92864d519f72d744a8531f367934c0ce1c9de01
C05 | exec | T5\cl741_rulings_2111_freeze_addendum06_push63\staging\push63_2026-11-28\SHA256SUMS_push63.txt | 06c054c1d924d34d5c0b39bf2f31ae2f6bf6dd81f51af4bd1ef7a2ad91a6554e
C06 | line | T5\cl738_push62\REPORT_CL738_PUSH62.md | 20 | contains "5852077..481a354  HEAD -> main"
```
