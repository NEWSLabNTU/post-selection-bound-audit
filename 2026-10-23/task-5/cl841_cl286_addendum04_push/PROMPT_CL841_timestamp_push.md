# CL841：登记文件推送（CL286 噪声对照登记补充说明 04 及负责人签字；早于第一次正式开发集访问）

Tier 3 - 写错的代价是推上去的字节与签字的字节不同，或推送晚于第一次正式访问，“事先登记”失去外部证据；恢复途径是推送前后两次按清单逐行核对，新克隆复验，失败即停不改。
Action: push [清单 SHA256SUMS_push_cl841.txt] [C07]
写于 2026-12-01 13:21，审查会话“CL286读真值审查”，skills 发布 `T5\cl635_skills_release_active` [C08]。执行方：Codex，做过 CL806 推送的会话（最近交付 `D:\Codex\2026-10-23\task-5\cl806_push_amendment04\REPORT_CL806_PUSH.md` [C05]）；那个会话不在了就开新会话，会话名“CL286补充04推送”。不要使用 workflow skill、子代理或多代理编排。

**负责人把本派发发出，即构成他对这次推送内容的批准，包括清单所列文件的确切字节。** 签字记录在包内 [C03]。

## 任务

把已经准备好的文件夹**原样**加进 CL141 建的本地仓库，提交并推送。文件清单已固定，不挑选、不修改、不整理。只新增文件，不改、不删仓库里已有的任何文件。

- 源文件夹（只读）：`D:\Codex\2026-10-23\task-5\cl841_cl286_addendum04_push\staging\push_cl841_2026-12-01\`
- 本地仓库：`D:\Codex\2026-10-23\task-5\cl141_timestamp_repo\repo\`
- 远端：`https://github.com/YatmingLuk/agent-selection-audit-registrations`
- 凭据与配置：使用本机已配置好的 git 凭据和仓库级配置。不改全局配置，不新建 token，不把凭据写进任何文件或输出。

## 步骤（按顺序；任何一步核对不过就停下报告，不要自行修复）

1. **核对源文件夹。**
   - `SHA256SUMS_push_cl841.txt` 的 SHA-256 与 [C01] 相同。
   - 清单共 3 行，逐行重算全部一致；文件夹下文件总数 4（3 个列出的文件加清单自己），没有多余文件 [C01]。
   - 清单里这两份的摘要与签字或绑定的字节相同：补充说明 04 [C02]、签字记录 [C03]。
2. **核对本地仓库的起点。**
   - `git config core.autocrlf` 输出 `false`；`user.name` 与 `user.email` 有值，不要改。
   - `git status --porcelain` 为空。
   - 记下 `git rev-parse HEAD` [N01]。执行 `git fetch origin` [N01]。若 `origin/main` 等于 HEAD，继续 [N01]。若 `origin/main` 更新：只有当新提交全部是新增文件（`git diff --name-status HEAD origin/main` 每行都是 `A`）且不含 `push_cl841_2026-12-01/` 时，先 `git merge --ff-only origin/main`，记下新的 HEAD，再继续；否则停下报告 [N01]。若本地 HEAD 领先 `origin/main`（有未推送的提交），停下报告 [N01]。
   - 仓库根目录下不存在 `push_cl841_2026-12-01` [N01]。
3. 把 `push_cl841_2026-12-01` 整个复制到仓库根目录，保持目录结构与文件名。
4. 在 `repo\push_cl841_2026-12-01\` 里按清单逐行再核一次，3 行全部一致 [N01]。
5. 执行 `git add -A` [N01]。之后 `git status --porcelain` 是 4 个新增文件（状态 `A`），路径都以 `push_cl841_2026-12-01/` 开头，没有 `M` 或 `D` [N01]。
6. 提交，提交信息用下面三行原文：

   ```
   Registration records, push of 2026-12-01 (CL841): CL286 noise-controls registration Addendum 04 (five descriptive analyses D1-D5 of per-draw raw gains), with the owner's signature of its exact bytes; before the first formal development-set access

   3 files + SHA256SUMS_push_cl841.txt; README_push_cl841.md states what is fixed; no data, predictions, labels or truth
   ```

7. 执行 `git push origin HEAD`。普通推送：不用 `--force`，不建分支，不打 tag，不开 PR。
8. **推送后核对。**
   - `git status -sb` 显示与 `origin/main` 一致。
   - 新克隆一份，克隆时关掉换行转换：
     `git clone -c core.autocrlf=false https://github.com/YatmingLuk/agent-selection-audit-registrations.git "D:\Codex\2026-10-23\task-5\cl841_cl286_addendum04_push\verify"`
   - 在 `verify\push_cl841_2026-12-01\` 里按清单逐行核对，3 行全部一致 [N01]。
   - 记下提交哈希与提交时间（`git log -1 --format="%H %cI"`）。

## 核对纪律（原样适用）

1. 报不一致就停：保存第一次的原始输出，列出不一致项，停下报告。不得修改核对、文件或输入去迁就。
2. 核对脚本先定后跑。
3. 写出核对范围：比较了多少项、哪些项。
4. “已推送”“已核对”必须以命令输出为据。
5. 不确定就停下问，不要猜。
6. 已交付的文件不原地改。

## 交付

`D:\Codex\2026-10-23\task-5\cl841_cl286_addendum04_push\REPORT_CL841_PUSH.md`，写明每一步的结果、提交哈希与时间（UTC+08:00），以及克隆核对的结果 [N01]。

## 读写范围

```access
READ   | pc | T5\cl841_cl286_addendum04_push\staging
READ   | pc | T5\cl806_push_amendment04\REPORT_CL806_PUSH.md
WRITE  | pc | T5\cl141_timestamp_repo\repo
WRITE  | pc | T5\cl841_cl286_addendum04_push\verify
WRITE  | pc | T5\cl841_cl286_addendum04_push\REPORT_CL841_PUSH.md
FORBID | pc | T5\cl149_seed2_usability_gate
```

```claims
N01 | nocode | push procedure checks the executor runs with git and sha256, not statements about existing code
C01 | sha | T5\cl841_cl286_addendum04_push\staging\push_cl841_2026-12-01\SHA256SUMS_push_cl841.txt | 87e025097dcd9a83b1539c40a97f25fc1d85c0a0ee37d428c9bb118ca60ac180
C02 | sha | T5\cl841_cl286_addendum04_push\staging\push_cl841_2026-12-01\addendum04\NOISE_CONTROLS_REGISTRATION_ADDENDUM_04_FREEZE_CANDIDATE.md | 7d73b11d1b1d8052f4e80a6a4f6839973d83e2be9b9aa3c4620ab6137679f1e7
C03 | sha | T5\cl841_cl286_addendum04_push\staging\push_cl841_2026-12-01\addendum04\SIGNATURE_2026-12-01_1319_CL286_ADDENDUM04.md | a5164d957d978b8a96ef1dad9f7eeb0bbe03b7cf2ed7b823405745eb866c95c9
C04 | sha | T5\cl818_cl286_addendum04_freeze\NOISE_CONTROLS_REGISTRATION_ADDENDUM_04_FREEZE_CANDIDATE.md | 7d73b11d1b1d8052f4e80a6a4f6839973d83e2be9b9aa3c4620ab6137679f1e7
C05 | sha | T5\cl806_push_amendment04\REPORT_CL806_PUSH.md | 87838428bbb2fd3f91524e628b38bbe992a435e246c9c2901443b08b0af309e8
C06 | sha | T5\cl841_cl286_addendum04_push\SIGNATURE_2026-12-01_1319_CL286_ADDENDUM04.md | a5164d957d978b8a96ef1dad9f7eeb0bbe03b7cf2ed7b823405745eb866c95c9
C07 | exec | T5\cl841_cl286_addendum04_push\staging\push_cl841_2026-12-01\SHA256SUMS_push_cl841.txt | 87e025097dcd9a83b1539c40a97f25fc1d85c0a0ee37d428c9bb118ca60ac180
C08 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | c2475cffab733c9ba83196a95a5bcdb08b846622c8d1f1cc7ceec05ff36d4d7c
```
