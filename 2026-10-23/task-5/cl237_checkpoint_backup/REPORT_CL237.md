# REPORT_CL237：三颗 nuPlan 正式种子 checkpoint 备份（本机 + 243 + GitHub 私有仓库）

执行方：Claude Code，2026-11-17 00:40–01:00（+08:00）。依据 `PROMPT_CL237_checkpoint_backup.md` v3（SHA `c2ab0064174168244e57fd37614d0dd3077bac5de11062a37e629f31ae2d9c3f`，执行前核对一致）。未使用多代理编排。

**结论**：三颗种子的 epoch 100 checkpoint 与 `RUN_LINEAGE.jsonl` 在本机、243 主机、GitHub 私有仓库三处的副本均逐文件 SHA-256 与字节数一致；三颗各 100 个中间 checkpoint 在 243 上 100 / 100 与 lineage 一致；243 备份目录已设为只读。没有出现任何 SHA 或字节不符。与本文不符或需知悉的情况见末节。

## 1. 最终 checkpoint 与 lineage（8 个文件）

`staging/SHA256SUMS.txt`（SHA `9321b734a1670f9a879ae1ced8cd4cfaeefa8367e45d4b148f53a0b4050b886f`，685 B，LF，正斜杠，不含自身）：

| 文件 | 字节 | SHA-256 | 本机 staging | 243 | GitHub 克隆 |
|---|---:|---|:-:|:-:|:-:|
| `README.md`（未改） | 1,091 | `9d4ee8c79b410deffa392a5090931b2bd5d9a4198c0b35c032816adb37bfe1df` | OK | OK | OK |
| `s20261006/RUN_LINEAGE.jsonl` | 66,734 | `5f1e40e252d63e857f8cb73803fea12257a60764ca1466a1a67da7a9968720e8` | OK | OK | OK |
| `s20261006/epoch=100-b067089d59cd14d7d.ckpt` | 18,228,455 | `84e51bcd26bffdcfdac323cc730616cc30ebc6f924a8735a054c123b4d03ff70` | OK | OK | OK |
| `s20261007/RUN_LINEAGE.jsonl` | 66,934 | `cc2e129ec9ad6c64a9bdf68257daf576dcb1df8ae13bb9895830c4e1de8ebc0d` | OK | OK | OK |
| `s20261007/epoch=100-b32f9d9371c094e85.ckpt` | 18,228,455 | `e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645` | OK | OK | OK |
| `s20261008/RUN_LINEAGE.jsonl` | 66,934 | `d63b374ceb764e56be5a14b15376e039fd85a33a460c10870fda35d4dbe47a0c` | OK | OK | OK |
| `s20261008/epoch=100-b64f61b32ff894cdf.ckpt` | 18,228,519 | `2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381` | OK | OK | OK |

- 来源：种子 20261006 的 checkpoint 与 lineage 从本机 `cl181_seed1_labelfree_and_gate\ckpt\`、`results\s1_lineage.jsonl` 复制（`cp -p`）；另两颗从 241 `scp -p` 取回（241 上原件先在 #282 核对：SHA 与上表一致；lineage SHA 与 REPORT_CL135 / CL165 一致）。
- 三份 lineage 均 101 行，最后一行 `epoch` = 100，`checkpoint_sha256` 分别等于上表 checkpoint 的 SHA。
- 243 核对：#284，`sha256sum -c SHA256SUMS.txt` 7 / 7 OK，rc=0；设只读后 #293 复核 7 / 7 OK。
- GitHub 核对：推送后另克隆到 `verify\`（`-c core.autocrlf=false`），`checkpoint_backup_2026-11-17\` 内 `sha256sum -c` 7 / 7 OK，`SHA256SUMS.txt` 本身 SHA 同上，字节数同上。

## 2. 243 备份目录

`/mnt/disk1/thsxw/unitraj_av2_v1/backup/nuplan_formal_ckpt_2026-11-17/`（#283 创建前不存在；创建后即刻 `ls` 为空子目录）。设只读（`chmod -R a-w`）后 `find -perm /222` 剩 0 项。`ls -l`（#293，中间 checkpoint 列表略去，完整输出见 `results_243_final.txt` 与 ssh_log #293）：

```
dr-xr-xr-x 5 thsxw users 4096 Nov 17 00:41 nuplan_formal_ckpt_2026-11-17
-r--r--r-- 1 thsxw users 1091 Nov 17 00:28 README.md
dr-xr-xr-x 3 thsxw users 4096 Nov 17 00:42 s20261006
dr-xr-xr-x 3 thsxw users 4096 Nov 17 00:52 s20261007
dr-xr-xr-x 3 thsxw users 4096 Nov 17 00:52 s20261008
-r--r--r-- 1 thsxw users  685 Nov 17 00:44 SHA256SUMS.txt
s2026100X/: checkpoints_all/（dr-xr-xr-x）、epoch=100-….ckpt、RUN_LINEAGE.jsonl（均 -r--r--r--）
s20261006/checkpoints_all: 100 files, 1,822,849,596 B
s20261007/checkpoints_all: 100 files, 1,822,849,596 B
s20261008/checkpoints_all: 100 files, 1,822,855,292 B
目录合计 5,523,458,675 B
/dev/sda1  15T  8.3T used  6.1T avail  58%  /mnt/disk1
```

（243 时钟比本机约慢 2–4 分钟，`ls` 时间为 243 本地时间。）

## 3. 中间 checkpoint（每颗 100 个）

核对方法：本机由各颗 `RUN_LINEAGE.jsonl` 的 100 行 `checkpoint_complete` 生成 `sha  文件名` 清单与 `publication.logical_bytes` 清单（`scripts/make_lineage_check.py`），以 here-doc 送到 243 执行 `sha256sum -c -` 与 `stat` 比对（243 上不落地任何额外文件）。

| 种子 | 传输方式 | 243 核对 | ssh_log |
|---|---|---|---|
| 20261006 | 243 本机 `nice -n 19 cp -p`（源 `runtime/task_CL107_formal_v3/formal-s20261006-v3/checkpoints/`，100 个） | 文件数 100；SHA 100 / 100 OK；字节 100 / 100 一致 | 复制 #285，核对 #288 |
| 20261007 | 经本机中转（见下） | 文件数 100；SHA 100 / 100 OK；字节 100 / 100 一致 | 核对 #291 |
| 20261008 | 经本机中转 | 文件数 100；SHA 100 / 100 OK；字节 100 / 100 一致 | 核对 #292 |

- 241 → 243 直连试探（#286，在 241 上 `ssh -o BatchMode=yes -o ConnectTimeout=10 thsxw@10.4.42.243 true`）：`Permission denied (publickey,password)`，rc 255。未配置任何新密钥或信任关系。
- 中转：本机 `nice -n 19 scp -p -l 200000` 依次取回两颗的 `checkpoints/*` 到 `cl237_checkpoint_backup\relay\s2026100X\`（00:46:14–00:55:20，约 9 分钟，rc 0），本机先按 lineage 核对 100 / 100 + 100 / 100，再 `scp -p` 到 243 `checkpoints_all/`（00:55–00:59）。
- 241 监控：传输前（#287）基线为 thsxw 拥有的 GPU 进程 835080、3722927、1108797、1192475；看门狗每 600 s 检查一次，但传输在 10 分钟内结束，未触发中途检查；传输结束后立即复查（#289），四个基线进程全部仍在，GPU 0 / 1 利用率 100% / 90%。241 负载 load average 全程约 110–130（传输前 #282 即为 110–115，非本任务引起）。

## 4. GitHub 私有仓库

- 起点核对：`git ls-remote` 无任何引用（rc 0）。可见性查询（GitHub REST API；本机无 `gh`，用 git 凭据管理器中已有凭据经 stdin 传入请求头，未写入任何文件或输出）：
  - 推送前：未认证 `GET /repos/YatmingLuk/agent-selection-audit-checkpoints` → HTTP 404；认证后 `{"full_name": "YatmingLuk/agent-selection-audit-checkpoints", "private": true, "visibility": "private", "size": 0, "default_branch": "main", "pushed_at": "2026-11-16T16:36:14Z", "created_at": "2026-11-16T16:36:12Z"}`
  - 推送后：未认证 HTTP 404；认证后 `{"private": true, "visibility": "private", "default_branch": "main", "pushed_at": "2026-11-16T16:47:39Z"}`
- 本地仓库 `repo\`：远端为空，`git init -b main`；仓库级 `core.autocrlf false`，`user.name` / `user.email` 取自 `cl141_timestamp_repo\repo` 的仓库级配置；未改全局配置。
- `git add -A` 后正好 9 个新增（`A`）：`.gitattributes`（内容仅 `* -text\n`）+ `checkpoint_backup_2026-11-17/` 下 8 个文件；无修改、无删除。中间 checkpoint 未进仓库。
- 提交：`f2b679ed3f02756910564e49206bff9c7afa3c44`，2026-11-17T00:47:26+08:00，信息为本文指定原文（未加其他尾注）。`git push origin main`（普通推送，未用 `--force`，未弹认证）→ `* [new branch] main -> main`；推送后 `ls-remote`：`HEAD` 与 `refs/heads/main` 均为 `f2b679ed…`。
- 克隆核对：`verify\` HEAD `f2b679ed…`，`git ls-files` 9 个，`sha256sum -c` 7 / 7 OK。

## 5. ssh_log 编号

`cl131_post_seed2_tools\phase_b\ssh_log\`：#281（241，VPN 断开，连接超时，rc 255）→ `rasdial NEWSLAB442` 一次成功；#282（241 只读核对）、#283（243 建目录）、#284（243 核对 8 文件）、#285（243 复制种子 1 中间 checkpoint）、#286（241→243 直连试探）、#287（241 监控基线）、#288（243 种子 1 100 / 100）、#289（241 传输后复查）、#290（243 建 `checkpoints_all`）、#291（243 种子 2 100 / 100）、#292（243 种子 3 100 / 100）、#293（243 设只读、`ls -l`、`df`、复核）。scp 调用另登记在 `manual_fetch.log`（4 行，CL237）。每次服务器操作脚本首行均为 `nvidia-smi`。

## 6. 与本文不符或需知悉

1. **243 上多建了上级目录**：`/mnt/disk1/thsxw/unitraj_av2_v1/backup/` 原本不存在，`mkdir -p` 同时创建了它（`drwxr-xr-x`，未设只读，里面只有本备份目录）。
2. **241 上的额外只读命令**：为监控除 `nvidia-smi` 外用了 `uptime` 和 `stat -c %U /proc/<pid>`（判断 GPU 进程属主，以识别 CL231 / WOMD 进程是否消失；未读取进程命令行，未接触 `policy_real_cl231/`）；#282 用了 `ls | wc -l`、`grep -c` 统计 `checkpoints/` 文件数与 `.part` 数（rc=1 来自 `grep -c` 为 0 时的退出码）。
3. **中转方式的限速与 nice 在本机侧**：中转时 scp 由本机发起，`nice -n 19`、`-l 200000` 作用于本机进程；241 侧只是 sshd 为该连接提供读取，未在 241 上启动任何命令。本文为 241 直连写的 `ionice -c3` 因此未用上。
4. **本机中转副本保留**：`cl237_checkpoint_backup\relay\s20261007\`、`s20261008\` 各 100 个文件（约 3.6 GB）仍在本机，未删除；是否保留请审查方决定。
5. **ssh_log 拒绝一次**：第一版 243 建目录脚本的注释含 “sudo” 字样，被包装器拒绝（未发出，未编号），删去注释后重提。
6. 本任务未触碰登记仓库 `cl141_timestamp_repo\repo`（只读取其仓库级 `user.name` / `user.email`）。

## 附件

- `SHA256SUMS_CL237.txt`：本任务目录下全部文件（不含 `repo\.git`、`verify\.git`、`relay\` 与自身）的 SHA-256。
- `scripts\`：全部远端脚本与核对生成器；`relay_fetch.log`；`results_243_final.txt`。
