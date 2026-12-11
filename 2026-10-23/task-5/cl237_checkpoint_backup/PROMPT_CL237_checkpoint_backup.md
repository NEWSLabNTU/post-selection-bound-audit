# CL237 v3：三颗 nuPlan 正式种子 checkpoint 的备份（243 主机 + GitHub 私有仓库）

执行方：Claude Code。审查方派发，2026-11-17。依据：用户 2026-11-17 00:21（"原先训练好的 checkpoints 不能丢"）与 00:26（"备份可以放 243 主机……GitHub 也备份"）、00:31（中间 checkpoint 也放 243）、00:36（GitHub 用新建的单独仓库）裁定。v3 取代 v1、v2。本任务不动登记仓库，与第 22 次推送（CL235）没有先后依赖。

## 目标

三颗正式种子的最终 checkpoint（epoch 100）与各自的 `RUN_LINEAGE.jsonl`，在下列三处各有一份经 SHA-256 核对的副本：用户本机、243 主机、GitHub 私有仓库 `agent-selection-audit-checkpoints`。另外，三颗种子各 100 个中间 checkpoint 在 243 上各有一份备份。现状：种子 20261006 已有三处副本（243 原件、本机、241）；种子 20261007、20261008 只在 241 上。

| 种子 | 241 上的副本 | 字节 | SHA-256（必须逐位相等） |
|---|---|---:|---|
| 20261006 | `/home/thsxw/cl131/formal_s20261006/ckpt/epoch=100-b067089d59cd14d7d.ckpt` | 18,228,455 | `84e51bcd26bffdcfdac323cc730616cc30ebc6f924a8735a054c123b4d03ff70` |
| 20261007 | `/home/thsxw/cl131/formal_s20261007/ckpt/epoch=100-b32f9d9371c094e85.ckpt` | 18,228,455 | `e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645` |
| 20261008 | `/home/thsxw/cl131/formal_s20261008/ckpt/epoch=100-b64f61b32ff894cdf.ckpt` | 18,228,519 | `2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381` |

各颗的 `RUN_LINEAGE.jsonl` 在各自的正式运行目录里（路径见 REPORT_CL181、REPORT_CL135、REPORT_CL165；种子 20261006 的在 243，本机已有副本 `cl181_seed1_labelfree_and_gate\results\s1_lineage.jsonl`，SHA `5f1e40e252d63e857f8cb73803fea12257a60764ca1466a1a67da7a9968720e8`）。每份 lineage 最后一行的 `checkpoint_sha256` 必须等于上表的值。

## 要做的事

1. **本机暂存**：在 `D:\Codex\2026-10-23\task-5\cl237_checkpoint_backup\staging\` 下建 `s20261006\`、`s20261007\`、`s20261008\`，每个放该颗的最终 checkpoint 和 `RUN_LINEAGE.jsonl`。种子 20261006 的 checkpoint 从本机已有副本 `cl181_seed1_labelfree_and_gate\ckpt\` 复制；另两颗从 241 用 `scp -p` 取回。`staging\README.md` 已由审查方写好，不要改。逐个核对 SHA-256 与字节数后，生成 `staging\SHA256SUMS.txt`（列出 `staging` 下的全部文件，含 `README.md`，路径用正斜杠，不含清单自己）。
2. **243 主机**：把 `staging` 的全部内容用 `scp -p` 放到 `/mnt/disk1/thsxw/unitraj_av2_v1/backup/nuplan_formal_ckpt_2026-11-17/`（目录不存在才新建；已存在即停）。放好后在 243 上按 `SHA256SUMS.txt` 逐行核对。此时先不设只读。
3. **243 上的中间 checkpoint**：三颗种子各自正式运行目录 `checkpoints/` 下的 100 个文件，放到第 2 步目录下的 `s2026100X/checkpoints_all/`。
   - 种子 20261006 的原件就在 243：用 `nice -n 19 cp -p` 在 243 本机复制。
   - 种子 20261007、20261008 的原件在 241：先试 241 → 243 能否用现有密钥直连（`BatchMode=yes` 跑一条无操作命令）；能就在 241 上用 `nice -n 19 ionice -c3 scp -p -l 200000` 直接传，不能就经本机中转。两种都不行则停下报告，不配置新的密钥或信任关系。
   - 核对：对每颗种子，用它的 `RUN_LINEAGE.jsonl` 里 100 行 `checkpoint_sha256` 逐个核对 243 上的 100 个文件，100 / 100 一致才算完成。三颗都核对完之后，把整个备份目录设为只读（`chmod -R a-w`）。
4. **GitHub**：远端 `https://github.com/YatmingLuk/agent-selection-audit-checkpoints.git`（用户已建）。
   - 起点核对：查询仓库可见性，必须是 **private**；仓库必须是空的（`git ls-remote` 没有任何引用），或者只有建仓库时自动生成的一个初始提交（只含 README、LICENSE、.gitignore 之类）。可见性不是 private、或里面有别的内容，就停下报告：不要改可见性，不要推到别的仓库。
   - 在 `D:\Codex\2026-10-23\task-5\cl237_checkpoint_backup\repo\` 建本地仓库：远端为空就 `git init`，远端有初始提交就克隆它（克隆时 `-c core.autocrlf=false`）。仓库级配置 `core.autocrlf false`；作者身份沿用登记仓库 `cl141_timestamp_repo\repo` 的仓库级 `user.name`、`user.email`；不改全局配置。
   - 把 `staging` 的全部内容（3 个最终 checkpoint、3 个 lineage、README.md、SHA256SUMS.txt，共 8 个文件）原样复制到 `repo\checkpoint_backup_2026-11-17\`，另在仓库根目录加一个 `.gitattributes`，内容只有一行 `* -text`。中间 checkpoint 不进仓库。远端已有的初始文件不改、不删。
   - `git add -A` 后必须正好是 9 个新增文件（8 个备份文件加 `.gitattributes`），没有修改或删除。提交信息：`Backup of the three registered nuPlan AutoBot checkpoints (epoch 100) with run lineage; private backup, not a release`。普通推送到默认分支，不用 `--force`，不改仓库设置。
   - 推送后另克隆一份到 `cl237_checkpoint_backup\verify\`（克隆时 `-c core.autocrlf=false`），在 `checkpoint_backup_2026-11-17\` 里按 `SHA256SUMS.txt` 逐行核对。

## 约束

- 执行任何服务器操作前先 `nvidia-smi`；SSH 用基于密钥的方式并加 `-o BatchMode=yes`，每次调用登记 ssh_log。VPN 断了用 `rasdial NEWSLAB442` 试一次，不行就停下报告。
- 241 上只读：只允许 `sha256sum`、`stat`、`ls`、`scp` 取回上述文件。不写、不删、不移动 241 上的任何文件，不碰任何进程（241 上正在跑 CL231 和 WOMD 训练）。不读取、不列出 `/home/thsxw/cl131/policy_real_cl231/` 下的任何内容。
- 243 上只写第 2 步的那一个新目录（含第 3 步的子目录）。不把任何文件放到 `/home`；不删、不改 243 上已有的任何文件，包括种子 20261006 的正式运行目录；不碰任何进程，不用 `sudo`。
- 不向 GitHub 推送本文列出的文件以外的任何东西；不用 `--force`；推送要求登录或弹出认证窗口时停下报告，不换别的认证方式。不把凭据写进任何文件或输出。
- 241 上第 3 步允许启动的只有那一条 `scp`；传输期间每 10 分钟看一次 `nvidia-smi` 和负载，发现 CL231 或 WOMD 训练的进程消失就立即停止传输并报告。
- 任何一处 SHA-256 或字节数不符，立即停下报告，不重试、不自行修复。遇到本文没有写到的情况，停下来问，不要猜。
- 不使用多代理编排。

## 回报

写 `cl237_checkpoint_backup\REPORT_CL237.md`：三处副本各自的核对结果（逐文件）；243 上备份目录的 `ls -l` 与剩余空间；中间 checkpoint 的 100 / 100 核对结果（每颗）与传输方式；GitHub 仓库的提交哈希与时间、可见性的查询输出、克隆核对结果；ssh_log 的编号；任何与本文不符的情况。附 `SHA256SUMS_CL237.txt`。
