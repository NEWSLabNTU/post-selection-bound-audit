# 取回 I/O 诊断结果：执行报告（fetch_02）

批准：用户 2026-11-06 原文「批准 CL102：取回 I/O 诊断结果，第二次（一次只读 SSH）……」。现场由用户在发送前当面确认。本报告只列读数，不做判断。

## 1. 工具与发送
- `cl102_postrun/fetch_02.py`（13 行），SHA-256 `574a168b138dfcbeedbab4a923a64e73b9b3936dc41d6146b387f9ad2ce619be`。功能：以 `rb` 打开两个文件读到末尾，输出一行 JSON（路径、字节数、SHA-256、全文），全文转为 ASCII 转义，不受远端 locale 影响。不写任何文件。
- 发送前的本机检查：拿一份只改了目录常量的副本，在 scratchpad 的合成文件（含非 ASCII 字符）上跑了一遍，两个 SHA 都能从回传的全文复算一致（替身数据，不是服务器文件）。
- 发送前在本机打印并核对了命令，又用 `echo` 代替 `ssh` 在 cmd 里试跑一遍，确认 cmd 不会拆分命令。核对时我发现自己加了 `-n`：它会让 stdin 变成 /dev/null，脚本就到不了服务器。已在发送前去掉。实际发送的命令（`cmd /d /s /c`）：
```
ssh -i C:\Users\12254\.ssh\id_ed25519 -o BatchMode=yes -o StrictHostKeyChecking=yes -o UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts -o HostKeyAlgorithms=ssh-ed25519 -o ConnectTimeout=15 thsxw@10.4.42.243 /usr/bin/python3 -B -I -S - < D:\Codex\2026-10-23\task-5\cl102_postrun\fetch_02.py 1> D:\Codex\2026-10-23\task-5\cl102_postrun\evidence\io_diag\fetch_02\stdout.json 2> D:\Codex\2026-10-23\task-5\cl102_postrun\evidence\io_diag\fetch_02\stderr.txt
```
  远端部分 `/usr/bin/python3 -B -I -S -`，不含 `&&`、`;`、`|`。发送前本机重算的 stdin SHA 与上面相同。
- 执行：本机 11:52:53.878 → 11:52:55.058（+08:00），SSH 退出码 0，stderr 0 B，stdout 583,825 B。只用了这一次 SSH。

## 2. SHA 核对（通过）
| 文件 | 字节 | 服务器 SHA（脚本输出）＝本机复算＝批准给定值 |
|---|---|---|
| result.json | 299,890 | `1fc676976a4b17c315d46c8a1e46be4902af17216bb4114eac7ba747756df356` |
| log.jsonl | 257,414 | `6dc71de5a0c6e68e9da663195feaebac1850117a3d93d6123eb395400ef0d648` |

还原后的两个文件存为 `fetch_02/result.json`、`fetch_02/log.jsonl`。

## 3. 系统读数（result.json 原文）
io_diag 开始时的 nvidia-smi 时间：`Fri Nov  6 11:41:33 2026`（服务器时间）。log.jsonl 各步写入时刻（服务器 unix 秒）：nvidia_smi 1793936493.379，system 1793936519.427，pass 1793936608.355，pass 1793936675.826，a_sequential 1793936684.760。

**lsblk -o NAME,ROTA,SIZE,MOUNTPOINT**（返回码 0，全文）。数据所在的 `/mnt/disk1` 在 `sda1` 上，sda／sda1 的 ROTA＝1；nvme0n1、nvme1n1 的 ROTA＝0：
```
NAME        ROTA   SIZE MOUNTPOINT
loop0          0 187.2M /snap/chromium/3569
loop1          0     4K /snap/bare/5
loop2          0 188.2M /snap/chromium/3580
loop3          0    74M /snap/core22/2955
loop4          0    74M /snap/core22/2437
loop5          0  66.8M /snap/core24/1643
loop6          0  66.8M /snap/core24/2124
loop7          0  60.1M /snap/core26/462
loop8          0  60.6M /snap/core26/646
loop9          0  50.7M /snap/cups/1272
loop10         0  50.7M /snap/cups/1277
loop11         0   972K /snap/dust/19
loop12         0 424.6M /snap/emacs/4328
loop13         0 424.4M /snap/emacs/4391
loop14         0 262.3M /snap/firefox/9036
loop15         0 531.4M /snap/gnome-42-2204/247
loop16         0 283.8M /snap/firefox/9057
loop17         0 606.1M /snap/gnome-46-2404/153
loop18         0 531.5M /snap/gnome-42-2204/263
loop19         0 614.5M /snap/gnome-46-2404/164
loop20         0  91.7M /snap/gtk-common-themes/1535
loop21         0  10.4M /snap/htop/6487
loop22         0   4.6M /snap/htop/6664
loop23         0   396M /snap/mermaid-cli/22
loop24         0   427M /snap/mermaid-cli/25
loop25         0   395M /snap/mesa-2404/1165
loop26         0   402M /snap/mesa-2404/1839
loop27         0   1.4M /snap/nvtop/339
loop28         0   1.4M /snap/nvtop/344
loop29         0  75.7M /snap/powershell/430
loop30         0  75.7M /snap/powershell/441
loop31         0    12M /snap/snap-store/1447
loop32         0  11.6M /snap/snap-store/1468
loop33         0  50.3M /snap/snapd/27738
loop34         0  44.7M /snap/snapd/28254
loop35         0   580K /snap/snapd-desktop-integration/361
loop36         0   828K /snap/snapd-desktop-integration/391
loop37         0  20.2M /snap/typst/17
loop38         0  20.2M /snap/typst/19
sda            1  14.6T 
└─sda1         1  14.6T /mnt/disk1
nvme1n1        0   3.6T 
└─nvme1n1p1    0   3.6T /home
nvme0n1        0   1.8T 
├─nvme0n1p1    0   512M /boot/efi
└─nvme0n1p2    0   1.8T /
```
**df -h <根 0007 目录> <根 0012 目录>**（返回码 0）：
```
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        15T  7.8T  6.6T  55% /mnt/disk1
/dev/sda1        15T  7.8T  6.6T  55% /mnt/disk1
```
**nproc**：`32`

**free -g**（开始时）：
```
               total        used        free      shared  buff/cache   available
Mem:              60          13           3           0          43          46
Swap:              1           1           0
```
**free -g**（结束时）：
```
               total        used        free      shared  buff/cache   available
Mem:              60          13           0           0          45          45
Swap:              1           1           0
```

## 4. 根 0007 两遍（各 2,000 个样本，互不重叠；数据集 38063 个样本）
中位数和 P90 是**取回后**在本机用 `rows[].h5_each_s` 的 2,000 个逐样本耗时算的：中位数用 `statistics.median`，P90 用最近秩法（排序后第 ⌈0.9n⌉ 个）。最后一列是工具自己算的 p50／p95，取的是排序后第 int(q·n) 个值，写法与本机算法不同，只作对照。

| 遍 | 样本 | 批 | `__getitem__` 中位数 s | P90 s | 合计 s | collate 合计 s | 墙钟 s | 样本/秒 | 工具 p50 / p95 s |
|---|---|---|---|---|---|---|---|---|---|
| workers 0 | 2000 | 16 | 0.042120 | 0.060686 | 87.968 | 0.319 | 88.424 | 22.618 | 0.042128 / 0.066420 |
| workers 2 | 2000 | 16 | 0.060693 | 0.107511 | 131.121 | 0.905 | 67.026 | 29.839 | 0.060698 / 0.125357 |

- 计时位置：workers 0 在主进程内计时（pid 2783001）；workers 2 在两个 worker 里计时（pid 2783938、2783939），两个 worker 并行，所以 `__getitem__` 合计是两个 worker 加起来的耗时，会大于墙钟。
- 吞吐 MB/s：**没有记录**。io_diag 不记每个样本的字节数，根 0007 的 `0.h5` 大小也没有读，因此算不出。

## 5. 根 0012 顺序读
`/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0012-autobot-full/0.h5`：文件 23,951,767,546 B；读了前 2,147,483,648 B（`whole_file` false），用时 8.915 s，**240.89 MB/s**（MB＝10^6 B）。

## 6. Cached（/proc/meminfo，KiB）
| 时点 | Cached | 与上一点之差 |
|---|---|---|
| workers 0 之前 | 40,942,996 | — |
| workers 2 之前（即 workers 0 之后） | 42,414,280 | +1,471,284 |
| 顺序读之前（即 workers 2 之后） | 42,981,012 | +566,732 |
| 顺序读之后 | 未记录（工具不记） | — |

每一段差值除了取样，还包含该段里的数据集构建。结束时只有 `free -g`：buff/cache 由开始时的 43 变为 45（GiB，取整）。

## 7. 证据
目录 `cl102_postrun/evidence/io_diag/fetch_02/`

| 文件 | SHA-256 |
|---|---|
| `stdout.json` | `43d1bc02e8421972030c9a5d4cf4efeafd058a17cceb732c277ebf56892a9b48` |
| `stderr.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `SSH_EXIT.json` | `1a6518a42627326b6d79ff640e2e1685df3ef7f7887735283afbbd50ba06ae57` |
| `result.json` | `1fc676976a4b17c315d46c8a1e46be4902af17216bb4114eac7ba747756df356` |
| `log.jsonl` | `6dc71de5a0c6e68e9da663195feaebac1850117a3d93d6123eb395400ef0d648` |

## 8. 状态
本次批准的一次 SSH 已用完。fetch_02 没有在服务器上写入任何文件。已停。
