# CL806 r3 登记文件推送报告

派发文件 `PROMPT_CL806_timestamp_push_r3.md` 的 SHA-256 为 `fc4c124491346656251e4818cbc43230f6e0f27bd0bf1680503bdf06cc168e44`，与给定值一致。

1. 源清单 `SHA256SUMS_push_cl806.txt` 的 SHA-256 为 `6680b12160e739c026529b4338cd8633d2f1a8b134b203b3e49e415d5fdc9fa4`，与 C01 一致。逐行重算 6/6 项匹配，含清单共 7 个文件，无多余文件。核对范围如下。
   - `README_push_cl806.md`
   - `autobot_boundary/REPORT_CL788_SUPP07_AUTOBOT_BOUNDARY_20261130.md`
   - `rulings/RULINGS_2026-11-30_1750_amendment04_noise.md`
   - `wayformer_amendment04/AMENDMENT_04_WAYFORMER_NUPLAN_v1_0_DRAFT_r5.md`
   - `wayformer_amendment04/DESIGN_WAYFORMER_AMENDMENT04_SLOT_ORDER_20261130_r6.md`
   - `wayformer_amendment04/SIGNATURE_2026-11-30_1842_WAYFORMER_AMENDMENT04_r5_b.md`

   另与派发 C02–C05 指定的摘要逐项比对，四项均匹配。
   - `wayformer_amendment04/SIGNATURE_2026-11-30_1842_WAYFORMER_AMENDMENT04_r5_b.md` — `80a36269cfa92b217252cf3f2c7d2358e7b15846cd32c65d10bd2b8dc97d920b`
   - `wayformer_amendment04/AMENDMENT_04_WAYFORMER_NUPLAN_v1_0_DRAFT_r5.md` — `b3c1b3b3abc43912f37a3bf4b87448433035652edc1f6d70a8f6e063f4e73ffa`
   - `wayformer_amendment04/DESIGN_WAYFORMER_AMENDMENT04_SLOT_ORDER_20261130_r6.md` — `5fceac298dcbe94fcdfac04cd8527c8acb5568ef262a6579bd7643b74a3161fe`
   - `autobot_boundary/REPORT_CL788_SUPP07_AUTOBOT_BOUNDARY_20261130.md` — `3c9453a2b0c11964a3350eee18799b6a470f93789151ba4209dd1b10805fa05f`

2. `core.autocrlf` 为 `false`，Git 作者姓名和邮箱均有值，`git status --porcelain` 为空。CL786 报告 SHA-256 与 C06 一致。初始 `HEAD` 为 `66077c9525e50321e56360f8f3ed1b820bbe6d12`。`git fetch origin` 后完成起点核对，`HEAD` 与 `origin/main` 均为 `66077c9525e50321e56360f8f3ed1b820bbe6d12`，无需快进。目标目录当时不存在。
3. 已将 `push_cl806_2026-11-30` 整体复制到仓库根目录，保留目录结构与文件名。
4. 仓库副本的清单 SHA-256 匹配，第 1 步所列的 6/6 项逐行重算匹配。
5. `git add -A` 后，暂存区恰有 7 个状态为 `A` 的文件，全部位于 `push_cl806_2026-11-30/`。
6. 按派发指定的三行提交信息提交。完整提交哈希为 `ad45acda62b988ab77210723ad2cad0a804505ee`，Git 记录的提交时间为 `2026-11-30T18:49:10+08:00`（UTC+08:00）。
7. `git push origin HEAD` 成功更新远端 `main`。

   ```text
   To https://github.com/YatmingLuk/agent-selection-audit-registrations.git
      66077c9..ad45acd  HEAD -> main
   ```

8. `git status -sb` 输出 `## main...origin/main`。以 `core.autocrlf=false` 新克隆到 `verify` 后，清单 SHA-256 匹配，第 1 步所列的 6/6 项逐行重算匹配。

各步骤均通过核对。
