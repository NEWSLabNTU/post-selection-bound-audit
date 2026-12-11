# CL190：代码备份仓库的增量推送（只增不删）

执行方：做过 CL186 的 Codex 会话，或新会话（先读 `T5\cl186_code_backup_repo\PROMPT_CL186_code_backup_repo.md` 与 `REPORT_CL186_STEP2B.md`）。审查方派发，2026-11-14；用户 18:04 同意。**CL189 交付并经审查方核对之后才执行。**

- `T5` = `D:\Codex\2026-10-23\task-5\`，只读。
- 本地仓库：沿用 `T5\cl186_code_backup_repo\repo\`。远端：`https://github.com/YatmingLuk/agent-selection-audit-code.git`。
- 工作目录：`T5\cl190_backup_increment\`（清单、脚本、报告写在这里）。
- 开工先 `git fetch`，确认远端 HEAD 为 `f5eec65bd3e1003bca823eb236cb6a657ede4860`、本地工作区干净；否则停下报告。

## 范围

收入与排除规则全部照 CL186 第一步（扩展名白名单；单文件 > 20 MB 不收；二进制与数据不收；`.git`、`staging\`、`verify\` 不收；本机扫描与会话原始日志不收；疑似原始轨迹或场景内容不收）。本次收入：

1. 整个目录（照上述规则）：`cl185_seed1_consistency_review\`、`cl186_code_backup_repo\`（不含其 `repo\` 子目录）、`cl187_third_model_candidates\`、`cl188a_lit_round3_codex\`、`cl188b_lit_round3_claudecode\`、`cl189_cross_seed_wrappers\`（`ckpt\` 按第 2 项处理）。
2. checkpoint 例外：`T5\cl189_cross_seed_wrappers\ckpt\` 下种子 2、3 的两个 `.ckpt`，SHA 以 `REPORT_CL189.md` 为准。放到仓库的 `checkpoints/seed20261007/` 与 `checkpoints/seed20261008/`，并写 `checkpoints/SHA256SUMS.txt`。单个超过 20 MB 就停下报告。
3. `T5` 中其余位置相对 `T5\cl186_code_backup_repo\FINAL_INCLUDE_v2.tsv` 新增或 SHA 改变、且符合收入规则的文件（例如 `cl134_registration_amendment\` 的补充说明 7、`cl182`、`cl183` 改过的派发文本）。改变的文件作为新版本提交，原版本留在历史里。
4. 不收：`cl190_backup_increment\` 本身（下次再收）。

## 步骤

1. 清点：生成 `INCREMENT_INCLUDE.tsv`（相对路径、字节数、SHA-256、新增或变更）、`INCREMENT_EXCLUDE.tsv`（含排除原因）、`INCREMENT_REVIEW.tsv`（判断不了的）。
2. 凭据扫描：模式同 CL186 第一步，只记录文件、行号与命中模式，不写出命中的值。
3. 若 `INCREMENT_REVIEW.tsv` 非空或凭据扫描有命中：停下，交 `REPORT_CL190_STOP.md`，不推送。
4. 否则：复制进 `repo\task-5\`，按清单逐行核对 SHA；更新仓库根目录的清单文件（保留 v2 清单，另加本次增量清单）；提交并推送。超过约 400 MB 就分批，每批一个提交。
5. 推送后关闭换行转换重新克隆，按 v2 清单与本次增量清单逐行核对。

## 规则

- 不 force push，不删除文件，不改写历史；不改全局 git 配置，不新建 token，不把凭据写进任何文件或输出。仓库级配置沿用 CL186。
- 推送被拒或要求登录就停；某一批失败就停，不重试。
- 不改、不删、不移动 `T5` 里任何已有文件；不连实验服务器；不做本文没有列出的整理、格式化或测试。

## 交付

`REPORT_CL190.md`（新增与变更的文件数与字节数、checkpoint 的路径与 SHA、凭据扫描结果、各批提交哈希与时间、推送输出最后几行、重新克隆的核对结果）、三份清单、`SHA256SUMS_CL190.txt`。回复里给出报告的完整 SHA-256。
