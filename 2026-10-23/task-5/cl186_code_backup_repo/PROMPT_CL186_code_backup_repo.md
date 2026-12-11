# CL186：代码与结果备份到新私有仓库（分两步：先清点，再推送）

执行方：Codex（做过 CL141 / CL161 / CL171 / CL177 / CL180 推送的会话或新会话）。审查方派发，2026-11-14；用户同日 16:17 同意并建好仓库。

- 远端：`https://github.com/YatmingLuk/agent-selection-audit-code.git`（私有，用户新建，可能为空仓库）。
- 源：`D:\Codex\2026-10-23\task-5\`（下称 `T5`），只读。
- 工作目录：`T5\cl186_code_backup_repo\`（清单、脚本、报告写在这里）；本地仓库建在 `T5\cl186_code_backup_repo\repo\`。
- 使用本机已配置的 git 凭据。不改全局配置，不新建 token，不把凭据写进任何文件或输出。仓库级设置：`core.autocrlf false`；作者身份沿用登记仓库 `T5\cl141_timestamp_repo\repo\` 的仓库级 `user.name`、`user.email`（只读取，复制到新仓库的仓库级配置）。

## 范围（用户同意的规则）

**收入**：`T5` 下的代码、派发文本、报告、裁定、SHA 清单、补丁与差异文件、汇总表格。按扩展名：`.py .md .txt .json .jsonl .csv .tsv .diff .patch .sh .ps1 .yaml .yml .toml .cfg .ini`，以及无扩展名的小文本文件。

**不收入**：
1. 单个文件 > 20 MB 的任何文件（GitHub 单文件上限 100 MB，留余量）。
2. 数据与二进制：`.h5 .hdf5 .pkl .pickle .npz .npy .pt .pth .ckpt .bin .safetensors .tar .tgz .gz .zip .7z .db .sqlite .parquet .feather .arrow .png .jpg .jpeg .gif .mp4 .pdf`。例外见第 3 节的 checkpoint。
3. 任何 `.git` 目录及其内容（例如 `T5\cl141_timestamp_repo\repo\.git`、各 `verify\` 克隆）；各次推送的 `staging\` 与 `verify\` 目录整体不收（它们是登记仓库内容的副本）。
4. 本机扫描与会话日志里可能含主机、账号、进程命令行的原始文件：`evidence\local_scan\`、`ssh_log` 原始日志、`sandbox_log\`。列出路径，不收入。
5. 任何疑似含 nuPlan 原始轨迹或场景内容的文件（例如逐对象轨迹的 json/csv）。判断不了的列进待审清单，不收入。

**checkpoint（第一步只清点，不收入）**：三颗种子的最终 checkpoint（每个约 18 MB）。种子 2、3 的 checkpoint 只在服务器上，本机若有副本就列出路径与 SHA；种子 1 的会在 11-16 之后由 CL181 中转到本机。checkpoint 在之后一次推送里单独收入，本任务不收。

## 第一步：清点（不推送）

1. 按上面的规则遍历 `T5`，生成 `INVENTORY_INCLUDE.tsv`（相对路径、字节数、SHA-256）、`INVENTORY_EXCLUDE.tsv`（相对路径、字节数、排除原因）、`INVENTORY_REVIEW.tsv`（判断不了的）。
2. 凭据扫描：在收入清单的文件里搜索 `ghp_`、`github_pat_`、`-----BEGIN`、`PRIVATE KEY`、`password`、`passwd`、`token=`、`Authorization:`、`AKIA`、`.ssh/`、`id_rsa`、`id_ed25519`、`rasdial` 后跟凭据的写法（只记录命中的文件、行号与命中模式，**不在报告里写出命中的值**）。有命中的文件先移到待审清单。
3. 报告总文件数、总字节数、按顶层目录的字节数分布、最大的 20 个收入文件。
4. **停下，把 `REPORT_CL186_STEP1.md` 交给审查方。** 审查方核对清单后另给第二步的确认。

## 第二步：推送（只在审查方确认之后）

第二步的具体文本由审查方在核对第一步后补发（会写明最终清单的 SHA）。第一步不做任何 `git init` 以外的写操作；`git init`、仓库级配置也留到第二步。

## 规则

- 只读 `T5`；不改、不删、不移动 `T5` 里任何已有文件（"移到待审清单"指清单归类，不是移动文件）。
- 不连实验服务器。
- 不做本文没有列出的整理、格式化或测试。
- 遍历时跳过无法读取的文件并记录。

## 交付（第一步）

`REPORT_CL186_STEP1.md`、三份清单、扫描脚本、`SHA256SUMS_CL186_STEP1.txt`。回复里给出报告 SHA、收入的文件数与总字节数、待审清单的条数、凭据扫描命中的文件数。
