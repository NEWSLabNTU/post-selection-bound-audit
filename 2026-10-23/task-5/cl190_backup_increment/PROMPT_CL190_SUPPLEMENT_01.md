# CL190 补充 01：停止报告的处理

执行方：做 CL190 的同一个 Codex 会话。审查方，2026-11-14。针对 `REPORT_CL190_STOP.md`（c895d6a5d3ffce987fe358b61f1fe14fb5a684b33a1ef04cad61212d6250dad1）。

原派发只写了"照 CL186 第一步"，漏了 CL186 第二步（`PROMPT_CL186_STEP2.md`）里定下的规则与待审处理。这是审查方的遗漏。按下面三条处理后继续，不再停下等确认；出现本文没有覆盖的新情况才停。

## 1. 补上 CL186 第二步的体积规则

任何单个 `.json`、`.jsonl`、`.csv` 文件超过 10 MB 的不收入，记进排除清单，原因写"JSON/JSONL/CSV 超过 10 MB（CL186 第二步第 5 条）"。按你的清单，这一条去掉 24 个文件：`cl107_formal_v3\evidence\formal\status_read_02` 至 `status_read_07` 下的 21 个 `.jsonl`、`cl137_inplace_equivalence\results\inplace_vs_compact.csv`、`task_D_batch6_recovery_approval_final_v0_2\execution_01\snapshot_20261025T134950Z\raw.stdout.json`。两个 `.ckpt` 不受这一条影响，照原派发第 2 项收入。

## 2. 待审清单（201 个文件）

**收入下面 10 个**（凭据模式命中，审查方已逐个看过，都不是凭据）：
- `cl186_code_backup_repo\INVENTORY_REVIEW.tsv`、`PROMPT_CL186_code_backup_repo.md`、`PROMPT_CL186_STEP2.md`、`scan_cl186_step1.py`：命中的是模式名本身（扫描规则的列表，或清单里记录的模式标签），文件里没有任何凭据值。
- `cl187_third_model_candidates\sources\DONUT\commit.json`、`sources\MTR\commit.json`、`sources\UniTraj\commit.json`：`-----BEGIN` 是 GitHub 提交记录里公开的 PGP 签名。
- `cl187_third_model_candidates\sources\UniTraj\unitraj\models\fmae\model_mae.py`、`multiagent\model_forecast_ma.py`、`multiagent\trainer_forecast_ma.py`：`token=` 是模型代码里的关键字参数。

**其余 191 个不收入**：它们都不在本次新目录里，是 CL186 当时就留在仓库之外的旧文件（可能含原始轨迹或场景内容、无法确认编码、场景来源待审，以及 `cl81_b0_supplement\...\expected_set.json`，后者命中的 `AKIA` 是随机串里大小写混合的片段，不是密钥格式）。照 CL186 的处理继续留在外面，记进排除清单，原因写"沿用 CL186 的待审处理"。

## 3. 继续执行

按原派发的步骤 4、5 继续：复制、逐行核对 SHA、更新根目录清单（保留 v2 清单，另加本次增量清单）、提交并推送、关闭换行转换重新克隆核对。照我的估算，处理后收入约 270 个文件、约 77 MB（其中两个 checkpoint 约 36.5 MB），一批即可；以你的实际清单为准，在报告里写明。

其余规则不变：不 force push，不删除，不改历史；推送被拒或要求登录就停。交付 `REPORT_CL190.md`，回复里给出报告的完整 SHA-256。
