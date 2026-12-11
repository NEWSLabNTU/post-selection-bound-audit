# CL841 登记文件推送报告

派发文件 `PROMPT_CL841_timestamp_push.md` 的 SHA-256 为 `3cc6e60ea11b1fe25179fed3a447ec6917219f912b01e2f1a5ff654d57c1d528`，与给定值一致。

1. 源清单 `SHA256SUMS_push_cl841.txt` 的 SHA-256 为 `87e025097dcd9a83b1539c40a97f25fc1d85c0a0ee37d428c9bb118ca60ac180`，与 C01 一致。逐行重算 3/3 项匹配，含清单共 4 个文件，无多余文件。核对范围如下。
   - `README_push_cl841.md`
   - `addendum04/NOISE_CONTROLS_REGISTRATION_ADDENDUM_04_FREEZE_CANDIDATE.md`
   - `addendum04/SIGNATURE_2026-12-01_1319_CL286_ADDENDUM04.md`

   补充说明和签字记录的 SHA-256 分别与 C02、C03 一致，也与派发中 C04、C06 声明的对应摘要相同。
   - `addendum04/NOISE_CONTROLS_REGISTRATION_ADDENDUM_04_FREEZE_CANDIDATE.md` — `7d73b11d1b1d8052f4e80a6a4f6839973d83e2be9b9aa3c4620ab6137679f1e7`
   - `addendum04/SIGNATURE_2026-12-01_1319_CL286_ADDENDUM04.md` — `a5164d957d978b8a96ef1dad9f7eeb0bbe03b7cf2ed7b823405745eb866c95c9`

2. `core.autocrlf` 为 `false`，Git 作者姓名和邮箱均有值，`git status --porcelain` 为空。CL806 报告 SHA-256 与 C05 一致。初始 `HEAD` 为 `ad45acda62b988ab77210723ad2cad0a804505ee`。`git fetch origin` 后，`HEAD` 与 `origin/main` 均为 `ad45acda62b988ab77210723ad2cad0a804505ee`，无需快进。目标目录当时不存在。
3. 已将 `push_cl841_2026-12-01` 整体复制到仓库根目录，保留目录结构与文件名。
4. 仓库副本的清单 SHA-256 匹配，第 1 步所列的 3/3 项逐行重算匹配。
5. `git add -A` 后，暂存区恰有 4 个状态为 `A` 的文件，全部位于 `push_cl841_2026-12-01/`。
6. 按派发指定的三行提交信息提交。完整提交哈希为 `f3979a1841edea7a868548cdf656dc7cc3fbf3c5`，Git 记录的提交时间为 `2026-12-01T13:23:36+08:00`（UTC+08:00）。
7. `git push origin HEAD` 成功更新远端 `main`。

   ```text
   To https://github.com/YatmingLuk/agent-selection-audit-registrations.git
      ad45acd..f3979a1  HEAD -> main
   ```

8. `git status -sb` 输出 `## main...origin/main`。以 `core.autocrlf=false` 新克隆到 `verify` 后，清单 SHA-256 匹配，第 1 步所列的 3/3 项逐行重算匹配。

各步骤均通过核对。
