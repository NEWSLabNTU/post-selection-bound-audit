# CL186 第二步补充：源文件在清点后被改动的处理

执行方：做 CL186 第二步的同一个 Codex 会话。审查方，2026-11-14。

原因：第 6 步停在 `cl185_seed1_consistency_review/READ_FILES.json`。这不是复制错误：清点时 CL185 的执行方还在写这个目录，文件在清点之后被改写了。同样的情况可能出现在当时正在运行的任务目录里。

## 改动

1. 本次备份**不收入**下列正在进行或刚结束的任务目录，它们留到下一次备份：`cl185_seed1_consistency_review\`、`cl186_code_backup_repo\`、`cl187_third_model_candidates\`、`cl188a_lit_round3_codex\`、`cl188b_lit_round3_claudecode\`。从 `FINAL_INCLUDE.tsv` 中去掉这些路径，生成 `FINAL_INCLUDE_v2.tsv` 与 `SHA256SUMS_FINAL_v2.txt`，并删除 `repo	ask-5\` 下这几个目录的复制件（只删你自己复制进去的文件）。
2. 其余文件：对 `FINAL_INCLUDE_v2.tsv` 的每一项，比较源文件当前的 SHA 与清单记录的 SHA。不同的，从源重新复制，并把清单该项更新为当前值，另在 `CHANGED_SINCE_INVENTORY.tsv` 记下路径、旧 SHA、新 SHA。更新后的文件若命中第一步的任一排除或待审规则（体积、扩展名、凭据模式、坐标内容），停下报告。
3. 重新执行第 6 步（按 `SHA256SUMS_FINAL_v2.txt` 逐行核对 `repo	ask-5\`），全部一致后，照原第二步的第 7、8 步继续（分批推送，每批不超过约 400 MB；推送后关掉换行转换重新克隆，逐行核对）。`README.md` 与仓库根目录的清单改用 v2。

其余规则不变：不改、不删、不移动 `T5` 里任何已有文件；推送被拒或要求登录就停；某一批失败就停，不重试。

## 交付

`REPORT_CL186_STEP2B.md`：去掉的目录与文件数；`CHANGED_SINCE_INVENTORY.tsv` 的条数；第 6 步结果；各批次提交哈希、时间与推送输出最后几行；第 8 步结果。回复里给出报告的完整 SHA-256。
