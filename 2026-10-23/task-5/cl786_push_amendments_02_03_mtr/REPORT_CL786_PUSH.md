# CL786 r2 登记文件推送报告

派发文件 `PROMPT_CL786_timestamp_push_r2.md` 的 SHA-256 为 `5b5ae2da9954351c66bc4ebeaaca3247e248b02260b764ef593e8f1a74cbfeef`，与给定值一致。

1. 源清单 `SHA256SUMS_push_cl786.txt` 的 SHA-256 为 `d282b703335cf27b4c9d8bdbbc96f7fa32199018645a976b68906c63e7a596b5`，与 C01 一致。逐行重算 12/12 项匹配，含清单共 13 个文件，无多余文件。核对范围如下。
   - `README_push_cl786.md`
   - `mtr_design_r10/DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md`
   - `mtr_design_r10/SIGNATURE_2026-11-30_0228_MTR_DESIGN_R10_r7.md`
   - `rulings/RULINGS_2026-11-30_0028_amendment03_5A.md`
   - `rulings/RULINGS_2026-11-30_0121_amendment03_sign_prep_r2.md`
   - `rulings/RULINGS_2026-11-30_0145_mtr_r10_walk_amendment02.md`
   - `rulings/RULINGS_2026-11-30_0206_amendment02_r5_r2.md`
   - `wayformer_amendment02/AMENDMENT_02_WAYFORMER_NUPLAN_v1_0_DRAFT_r8.md`
   - `wayformer_amendment02/SIGNATURE_2026-11-30_0242_WAYFORMER_AMENDMENT02_r8.md`
   - `wayformer_amendment03/AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md`
   - `wayformer_amendment03/DESIGN_WAYFORMER_AMENDMENT03_PACKING_20261130_r10.md`
   - `wayformer_amendment03/SIGNATURE_2026-11-30_0129_WAYFORMER_AMENDMENT03_r10.md`

   三份签字文本的 SHA-256 分别与 C02、C03、C04 匹配。
   - `wayformer_amendment03/AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md` — `6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301`
   - `wayformer_amendment02/AMENDMENT_02_WAYFORMER_NUPLAN_v1_0_DRAFT_r8.md` — `691d068a77959d0f8af11b3aa20df9128c1965eb468341e6821b940abe64fb0c`
   - `mtr_design_r10/DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md` — `e14decb1144a8547196afdfe2f729b92a7e9120b3f6436adfd2a820e1c2de24a`

2. `core.autocrlf` 为 `false`，Git 作者姓名和邮箱均有值，`git status --porcelain` 为空。第 63 次回报第 29 行与 C06 一致。`git fetch origin` 后，`HEAD` 与 `origin/main` 均为 `1c8f7c6022350b6e0dba21ce3cf91b3f66968742`，无需快进。目标目录当时不存在。
3. 已将 `push_cl786_2026-11-30` 整体复制到仓库根目录，保留目录结构与文件名。
4. 仓库副本的清单 SHA-256 匹配，第 1 步所列的 12/12 项逐行重算匹配。
5. `git add -A` 后，暂存区恰有 13 个状态为 `A` 的文件，全部位于 `push_cl786_2026-11-30/`。
6. 按派发指定的三行提交信息提交。完整提交哈希为 `ff728a31b4eb5a93b7e6868827708f7447ee69b7`，Git 记录的提交时间为 `2026-11-30T02:48:07+08:00`（UTC+08:00）。
7. `git push origin HEAD` 成功更新远端 `main`。

   ```text
   To https://github.com/YatmingLuk/agent-selection-audit-registrations.git
      1c8f7c6..ff728a3  HEAD -> main
   ```

8. `git status -sb` 输出 `## main...origin/main`。以 `core.autocrlf=false` 新克隆到 `verify` 后，清单 SHA-256 匹配，第 1 步所列的 12/12 项逐行重算匹配。

各步骤均通过核对。
