# REPORT_CL471_PGREP_JUDGE_STOP_20261123：CL534 的查询已取回；判定脚本自己解析错了，按适用说明 02 C 停下

动笔前查钟 00:20:06（2026-11-23，UTC+08:00）。依据 `cl534_server_first_and_three_rulings\RULING_CL471_SERVER_FIRST.md`（`a949ab1b9e3c81e4ed17231959f33afb648d871c3db2686815a640ab03ea7d2b`，核对一致）。这不是整包的分段交付，只是一份停下报告。

研究问题：切换脚本能不能在 142 上数对守护，决定迁移会不会停错或起成两个守护，三颗种子因此作废或起不来。

## 结论

1. **第 2 节的只读查询只发了一次，远端 rc 0，输出完整存下**（`records\s12_pgrep_query_142.txt`，日志 102 号）。原文见下。
2. **我发送前写定的判定脚本报了 `STOP_AND_REPORT`：比了 3 项、2 处不同。** 按它印出的实际值，原因是它自己的正则：`(.*)` 在 `re.S` 下跨了行，把五段吞成一段，**关于 pgrep 结果的 6 项一项也没有比。**
3. **所以我没有宣布"成立"，也没有开始替身自检 v2 与整包。** 原文读起来是计数 `1`、四种写法一致；这是读原文所得，不是通过了的核对。
4. 拦截在，未冻结、未开训。**转到 15 批、打包完 14 批，0016 正在打包**（00:19:34，`records\s12_hold_look.txt`）。

## 请裁定

- **决定：** 准许 `checks\s12_pgrep_judge_v2b.py`（`24894233283e18cfc76063a9086be6957d81c2535d5d213783981a993fd7031b`）在已存的 102 号输出上只跑一次，不再向 142 发送。9 项 0 不同，就按 CL534 第 2、3 节一路做到整包，中间不再来问；否则停下。并请明示：今后"核对脚本解析已存的服务器只读输出时自己出错"是否算适用说明 02 的 B。
- **理由：** 改动只有一个捕获组，9 项与预期值一项不动。我没有自己按 B 处理：B 第 1 条要求这一项"不判断任何服务器上的状态"，而这个脚本判的正是 142 的读数；C 写明涉及远端状态或拿不准就停下问。
- **风险与改变决定的证据：** v2b 是看过输出之后写的；能防住迁就结果的只有"预期值不变"，请核 diff。若审查方认为这类属于 B，以后同类我自己处理并单列。
- **备选：** 审查方直接按下面的原文裁定成立，不再跑脚本。也可行；我不选它作首选，是因为第 10 条要求核对落成脚本。

v1 到 v2b 的 diff（`records\s12_judge_v1_v2b.diff`）：

```
--- checks/s12_pgrep_judge_v1.py
+++ checks/s12_pgrep_judge_v2b.py
@@ -16 +16 @@
-found = re.findall(r'^FORM (.*)\nSTDOUT_BEGIN\n(.*?)STDOUT_END\nRC (\d+)\nSTDERR \[(.*?)\]$', out, re.M | re.S)
+found = re.findall(r'^FORM ([^\n]*)\nSTDOUT_BEGIN\n(.*?)STDOUT_END\nRC (\d+)\nSTDERR \[(.*?)\]$', out, re.M | re.S)
```

## 1 142 的原始输出（`nvidia-smi` 的表略去，全文在记录里）

```
### 2 version
FORM pgrep --version
STDOUT_BEGIN
pgrep from procps-ng 3.3.17
STDOUT_END
RC 0
STDERR []
### 3 four forms
FORM pgrep -u thsxw -fc [f]ormal_daemon[^ ]*[.]py
STDOUT_BEGIN
1
STDOUT_END
RC 0
STDERR []
FORM pgrep -u thsxw -f -c [f]ormal_daemon[^ ]*[.]py
STDOUT_BEGIN
1
STDOUT_END
RC 0
STDERR []
FORM pgrep -u thsxw -f [f]ormal_daemon[^ ]*[.]py
STDOUT_BEGIN
1176095
STDOUT_END
RC 0
STDERR []
FORM pgrep -f -a [f]ormal_daemon[^ ]*[.]py
STDOUT_BEGIN
1176095 /home/thsxw/cl464/venv310/bin/python -B tools/formal_daemon_v3_1.py
STDOUT_END
RC 0
STDERR []
### 4 our processes whose command line has formal_daemon
1176095       1 /home/thsxw/cl464/venv310/bin/python -B tools/formal_daemon_v3_1.py
PS_END
### 5 /tmp3
TARGET SOURCE   FSTYPE OPTIONS
/tmp3  /dev/sdc ext4   rw,relatime
drwxrwxrwx 11 root root 4096 Nov 21 16:59 /tmp3
END_QUERY
```

判定脚本比了的 3 项：请求摘要（同）、远端 rc（同）、五条命令是否齐（不同），另有"应比 9 项"的计数不同。没比的 6 项：版本、四种写法、进程表。原样输出在 `records\s12_pgrep_judge_1.txt`。

## 2 读数时看到、需要知道的两件事

**A 我的草稿有一个真缺陷。** 00:19:34 打包 0016 时，`pgrep` 给出两个打包守护进程（978136、1888609）：打包作业是子 shell，命令行相同（`remote\repack_daemon.sh:24`；1888609 就是它属于推断）。`remote\watch_probe_v5.py` 按命令行计数，每次打包时都会让监视误报 `repack_daemon_not_one`。它没有启动过。整包里会改成只数父进程不是同一脚本的那一个，另存新文件并演练。解除脚本在打包期间本来就应拒绝，不受影响。

**B GPU 0 的 `infoROM is corrupted` 警告。** 种子 20261007 用的 MIG 就在这张卡上。本任务自己的日志里，自 2026-11-21 20:32:13 起 7 次完整 `nvidia-smi` 全部带着它（`records\s12_inforom_history.txt`）；**我此前没有报告过。** 范围：只查了本任务 102 次调用；查询式输出未必会印这条警告。

- **决定：** 只登记，不改卡的安排。
- **理由：** 它在开训安排之前就有。
- **风险与改变决定的证据：** 它意味着什么我没有查证。若出现 ECC 错误、掉卡，或这张卡上的运行异常中断，就停下报告，请用户联系管理员。
- **备选：** 现在换卡。不选：第二张空卡不存在，且改卡要改已裁定的安排。

## 3 现况

| 项 | 读数 | 来源 |
|---|---|---|
| 拦截 | 普通文件，摘要 `048142d9…` | `records\s12_hold_look.txt` |
| sums、`train`、4 个 f20 | 都不存在 | 同上 |
| 守护、状态、0001 验收文件 | 1176095；`d1e5a613…`；`6afccd1c…` | 同上 |
| `/home`、`/tmp3` 可用 | 0、3,909 GB | 同上 |
| 观察脚本、盲区监视 | 在跑（11576、36276） | `records\s12_local_processes_1.txt` |
| 中转循环 | **推断**在跑（日志 6.5 分钟前刚写），进程未能指认 | 同上 |

此刻不再套用 23:30 的 14 项判定脚本：它写死了"没有打包在跑"。上表只是读数。

## 4 意外、代理与扫描

- 构建候选时第一次用 `sed` 没有替换成功，`checks\s12_pgrep_judge_v2.py` 是 v1 的逐字节副本（`records\s12_judge_v1_v2.diff` 为空）。它留着、作废、没有运行过；候选是用脚本另建的 v2b（`checks\s12_make_judge_v2b.py`），也没有运行。
- `pgrep -f -a` 按裁定原样执行，它会比对全机进程的命令行；印出来的只有我们这一行。
- 没有用代理。用户的许可记在 `records\s12_orchestration_permission.txt`。
- 破坏性命令扫描（23:47:03–00:20:06，18 份记录，`records\s12_scan_all.txt`）：**删除、移动、停进程、改已交付文件 0。** 主会话 20 次调用、25 处命中：文件工具写入 9 次（1 个会话记忆、8 个新文件，含上次交付清单之前的报告与核对脚本），重定向 16 处都带 noclobber。
- 上次 SHA 清单重算未变（`records\s12_delivered_unchanged.txt`）。扫描之后只新增本报告、核对脚本、SHA 清单，并追加会话记忆。

交付后停下，只维持已获批的观察、监视与中转。
