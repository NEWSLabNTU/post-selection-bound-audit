# CL186 第二步：确定最终清单并推送（审查方已核对第一步）

执行方：做第一步的同一个 Codex 会话。审查方，2026-11-14。

依据：`REPORT_CL186_STEP1.md`（6d5bc90b86a680fdd734745615dad3a097b3254d93e9a671b5af175cb157d702）及三份清单（SHA 以 `SHA256SUMS_CL186_STEP1.txt` 为准，开工先核对；不符就停）。

## 审查方对待审清单的判定

1. **凭据模式命中（868 个文件）：全部收入。** 审查方逐条看过高风险模式（`ghp_`、`github_pat_`、`AKIA`、`-----BEGIN`、`PRIVATE KEY`、`Authorization:`、`password`、`passwd`、`id_rsa`）的命中行，以及 `token=`、`.ssh/`、`id_ed25519` 命中的分布：都是变量名、私钥**路径**、`known_hosts` 路径、测试夹具里的假值（`sekret-N`）、公开提交的 PGP 签名、网页文本、OpenAI 回复里的加密内容块。没有发现任何真实凭据。
2. **"可能含原始轨迹或场景内容"（116 条）：全部不收入。**
3. **"无法确认文本编码"（58 条）：全部不收入。**
4. **"来源不确定的场景元数据"（按文件名或实体标识与时间戳判出的那些）**：逐个文件做一次内容检查，满足任一条件就**不收入**，否则收入：
   - 含键名 `x`、`y`、`z`、`heading`、`velocity`、`position`、`obj_trajs`、`center_gt_trajs`、`trajs`、`polyline`、`waypoint` 中任意一个（JSON 键或 CSV 表头）；
   - 含连续的数值坐标对或数值数组（例如 `[12.345, -67.890]` 这种形式出现 20 次以上）。
   只含场景标识（token、log 名、时间戳、计数、SHA）的文件收入。
5. **体积控制**：任何单个 `.jsonl`、`.json`、`.csv` 文件超过 10 MB 的，不收入（多是状态读取回传的日志尾部与逐行明细，体积大、价值低），列进排除清单写明原因。

## 步骤

1. 按上面 1–5 生成 `FINAL_INCLUDE.tsv`（相对路径、字节数、SHA-256）与 `FINAL_EXCLUDE_ADDED.tsv`（新增排除及原因）。报告最终的文件数、总字节数、按顶层目录的字节分布。**总字节数超过 1.2 GB 就停下报告，不推送。**
2. 生成 `SHA256SUMS_FINAL.txt`（`FINAL_INCLUDE.tsv` 里全部文件，路径用 `/`，按字典序）。
3. 在 `T5\cl186_code_backup_repo\repo\` 里：`git init -b main`；仓库级 `core.autocrlf false`；`user.name`、`user.email` 从 `T5\cl141_timestamp_repo\repo\` 的仓库级配置读取后照抄（不改全局配置）；`git remote add origin https://github.com/YatmingLuk/agent-selection-audit-code.git`。
4. 先 `git ls-remote origin`：远端若已有任何提交（不是空仓库），停下报告。
5. 把 `FINAL_INCLUDE.tsv` 里的文件按原相对路径复制进 `repo\task-5\`；再写一个 `repo\README.md`，内容只有三段：这是什么（研究代码与记录的私有备份，来源目录与日期）；不包含什么（数据、二进制、checkpoint、含轨迹的文件、超过 10 MB 的日志明细，详见清单）；`SHA256SUMS_FINAL.txt` 的用途。把 `SHA256SUMS_FINAL.txt` 也放到仓库根目录。
6. 按 `SHA256SUMS_FINAL.txt` 在 `repo\task-5\` 下逐行核对，全部一致。
7. 分批提交与推送，每批不超过约 400 MB：按顶层目录分组，依次 `git add`、`git commit`（提交信息：`Backup batch <n>/<N> (2026-11-14): <这一批的顶层目录范围>`）、`git push origin main`。普通推送，不用 `--force`。
8. 推送后：用 `git clone -c core.autocrlf=false` 新克隆一份到 `T5\cl186_code_backup_repo\verify\`，按 `SHA256SUMS_FINAL.txt` 逐行核对，全部一致。

## 规则

- 不改、不删、不移动 `T5` 里任何已有文件。
- 不做本文没有列出的整理、格式化或测试。
- 推送被拒、要求登录或弹出认证窗口：停下报告，不换认证方式重试。
- 某一批推送失败：停下报告，不重试、不拆批重来，等审查方。

## 交付

`REPORT_CL186_STEP2.md`：最终文件数与总字节数；各批次的提交哈希、时间与推送输出最后几行；第 6、8 步核对结果；新增排除的条数与原因分布。回复里给出报告 SHA 与上述数字。
