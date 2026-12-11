# CL798：登记文件推送（补充说明 07 冻结版、设计页 r12、v1.3 冻结记录 r3 与审查方附页 r6、final2 逐文件摘要、负责人签字记录；早于植入信号对照真实运行的解锁）

级别 3 - 写错的代价是推上去的字节与签字的字节不同，或推送晚于解锁，“事先登记”失去外部证据；恢复途径是推送前后两次按清单逐行核对，新克隆复验，失败即停不改。
Action: push [清单 SHA256SUMS_push_cl798.txt]
写于 2026-11-30 10:52，CL739 审查会话，skills 发布 `T5\cl635_skills_release_active`。执行方：Codex，交付了 `D:\Codex\2026-10-23\task-5\cl786_push_amendments_02_03_mtr\REPORT_CL786_PUSH.md` [C08] 的会话；那个会话不在了就开新会话。不要使用 workflow skill、子代理或多代理编排。

**负责人把本派发发出，即构成他对这次推送内容的批准，包括清单所列文件的确切字节。** 签字记录在包内 [C06]。

## 任务

把已经准备好的文件夹**原样**加进 CL141 建的本地仓库，提交并推送。文件清单已固定，不挑选、不修改、不整理。只新增文件，不改、不删仓库里已有的任何文件。

- 源文件夹（只读）：`D:\Codex\2026-10-23\task-5\cl798_cl739_v13_signature_push\staging\push_cl798_2026-11-30\`
- 本地仓库：`D:\Codex\2026-10-23\task-5\cl141_timestamp_repo\repo\`
- 远端：`https://github.com/YatmingLuk/agent-selection-audit-registrations`
- 凭据与配置：使用本机已配置好的 git 凭据和仓库级配置。不改全局配置，不新建 token，不把凭据写进任何文件或输出。

## 步骤（按顺序；任何一步核对不过就停下报告，不要自行修复）

1. **核对源文件夹。**
   - `SHA256SUMS_push_cl798.txt` 的 SHA-256 与 [C01] 相同。
   - 清单共 7 行，逐行重算全部一致；文件夹下文件总数 8（7 个列出的文件加清单自己），没有多余文件。
   - 清单里这四份的摘要与签字的字节相同：07 冻结版 [C02]、设计页 r12 [C03]、冻结记录 r3 [C04]、审查方附页 r6 [C05]；签字记录 [C06]。
2. **核对本地仓库的起点。**
   - `git config core.autocrlf` 输出 `false`；`user.name` 与 `user.email` 有值，不要改。
   - `git status --porcelain` 为空。
   - `git rev-parse HEAD` 等于 `ff728a31b4eb5a93b7e6868827708f7447ee69b7`（CL786 推送 [C08]）。
   - 执行 `git fetch origin`。若 `origin/main` 等于 HEAD，继续。若 `origin/main` 更新：只有当新提交全部是新增文件（`git diff --name-status HEAD origin/main` 每行都是 `A`）且不含 `push_cl798_2026-11-30/` 时，先 `git merge --ff-only origin/main`，记下新的 HEAD，再继续；否则停下报告。另一条线可能刚推过它自己的文件，这是允许快进的原因。
   - 仓库根目录下不存在 `push_cl798_2026-11-30`。
3. 把 `push_cl798_2026-11-30` 整个复制到仓库根目录，保持目录结构与文件名。
4. 在 `repo\push_cl798_2026-11-30\` 里按清单逐行再核一次，7 行全部一致。
5. 执行 `git add -A`。之后 `git status --porcelain` 是 8 个新增文件（状态 `A`），路径都以 `push_cl798_2026-11-30/` 开头，没有 `M` 或 `D`。
6. 提交，提交信息用下面三行原文：

   ```
   Registration records, push of 2026-11-30 (CL798): policy-stage addendum 07 frozen, design page r12, v1.3 planted-signal freeze record r3 with reviewer annex r6, per-file digests of package final2, owner's signature of 10:50; before the unlock of the real planted-signal run

   7 files + SHA256SUMS_push_cl798.txt; README_push_cl798.md states what is fixed; no code, data, predictions, labels or truth
   ```

7. 执行 `git push origin HEAD`。普通推送：不用 `--force`，不建分支，不打 tag，不开 PR。
8. **推送后核对。**
   - `git status -sb` 显示与 `origin/main` 一致。
   - 新克隆一份，克隆时关掉换行转换：
     `git clone -c core.autocrlf=false https://github.com/YatmingLuk/agent-selection-audit-registrations.git "D:\Codex\2026-10-23\task-5\cl798_cl739_v13_signature_push\verify"`
   - 在 `verify\push_cl798_2026-11-30\` 里按清单逐行核对，7 行全部一致。
   - 记下提交哈希与提交时间（`git log -1 --format="%H %cI"`）。

## 核对纪律（原样适用）

1. 报不一致就停：保存第一次的原始输出，列出不一致项，停下报告。不得修改核对、文件或输入去迁就。
2. 核对脚本先定后跑。
3. 写出核对范围：比较了多少项、哪些项。
4. “已推送”“已核对”必须以命令输出为据。
5. 不确定就停下问，不要猜。
6. 已交付的文件不原地改。

## 交付

`D:\Codex\2026-10-23\task-5\cl798_cl739_v13_signature_push\REPORT_CL798_PUSH.md`，写明每一步的结果、提交哈希与时间（UTC+08:00），以及克隆核对的结果。

```claims
C01 | sha | T5\cl798_cl739_v13_signature_push\staging\push_cl798_2026-11-30\SHA256SUMS_push_cl798.txt | bbacfd63170c223d59a211f0699fe35186b3a1bb1117d6f628607e1bae1c93bf
C02 | sha | T5\cl798_cl739_v13_signature_push\staging\push_cl798_2026-11-30\policy_addendum07\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_v1_0_FREEZE_CANDIDATE.md | cc02811c4017b3248f4c3652f2016e68eb4a0e017924facf903f9c7953e34839
C03 | sha | T5\cl798_cl739_v13_signature_push\staging\push_cl798_2026-11-30\planted_signal\DESIGN_SUPP07_20261128_r12.md | 31975e3d12aa1218f7ae6003f1b3bf8b338fd63e50d3ec0b5095cdb331284ecb
C04 | sha | T5\cl798_cl739_v13_signature_push\staging\push_cl798_2026-11-30\planted_signal\FREEZE_RECORD_v1_3_r3.md | c3e931b0b71f4b2d96143664dbcbe7489ee33ae943fd49831ad03e9e7de58d5c
C05 | sha | T5\cl798_cl739_v13_signature_push\staging\push_cl798_2026-11-30\planted_signal\ANNEX_FREEZE_RECORD_v1_3_REVIEWER_r6.md | c9d1e4a34b3a3b115c33486b8faa2bd3ce53f715d10bbcb44ad282a54853ede3
C06 | sha | T5\cl798_cl739_v13_signature_push\staging\push_cl798_2026-11-30\rulings\SIGNATURE_2026-11-30_1050_CL739_V13_FREEZE.md | d5fbcda653169dc13adc5d3705ff835f1a45e01ece347bf9661cb8501fa9e152
C07 | exec | T5\cl798_cl739_v13_signature_push\staging\push_cl798_2026-11-30\SHA256SUMS_push_cl798.txt | bbacfd63170c223d59a211f0699fe35186b3a1bb1117d6f628607e1bae1c93bf
C08 | line | T5\cl786_push_amendments_02_03_mtr\REPORT_CL786_PUSH.md | 33 | contains "1c8f7c6..ff728a3  HEAD -> main"
```
