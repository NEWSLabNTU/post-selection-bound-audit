# CL207 删除完成报告（含补充 01）

**已成功删除 241 清单限定的 40 个 nuPlan AutoBot 训练副本文件，以及删除文件后为空的 20 个根目录。** 共 60 条逐项记录，命令退出码全部为 0。基目录 `/mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/` 保留且为空。没有连接 139、243，没有动其他数据或进程。

执行窗口：2026-11-15T12:30:40.745396+08:00 至 2026-11-15T12:30:41.956635+08:00（+08:00）。

| 项目 | 结果 |
|---|---:|
| 删除文件 | 40 |
| 文件逻辑字节合计 | 481,355,378,818 B |
| 删除空目录 | 20 |
| 删除前可用空间 | 131,177,500,672 B（131.177500672 GB） |
| 删除后可用空间 | 612,533,153,792 B（612.533153792 GB） |
| 可用空间增加 | 481,355,653,120 B（481.355653120 GB） |

GB 为十进制。最终实测为约 **612.53 GB**，不把原先“约 640 GB”的估计当成已达到的事实；可用空间以本次删除前后现场 `df` 为准。文件系统块回收与逻辑文件大小口径不同，空间增量不要求与文件 `st_size` 合计逐字节相等。

## 1. 授权与绑定

| 文件 | SHA-256 | 结果 |
|---|---|---|
| PROMPT_CL207_delete_nuplan_copy_241.md | `07ce20053582760efbab45c16aef737263384dd89fb600106204e66f544be2a3` | 一致 |
| RULINGS_2026-11-15_1220_delete_copy_and_skip_rule.md | `e7ff36fedb14d5db0764d892a67cd3afcd350008105e4fb5157887a94a7fea90` | 一致 |
| expected_h5.sha256 | `5c3b7347f79ea67460312e352522546d30c3f7d58bfe99a4ad9999e7236857db` | 一致 |
| REPORT_CL204.md | `9c991448fc3ec3d96eeabda99822702a2b736689cddcae1f8feaef6939dd943e` | 一致 |
| PROMPT_CL207_SUPPLEMENT_01.md | `938d89be6188520607aa3decd84cf7a877eaabd6da27134443b4b5d3503cef7c` | 一致 |
| 补充引用的原 STOP 报告 | `f776eafbbc32a8d054d567270b02c88125e8b76e6e386d1b1b3ac2762bb191db` | 一致；保存在 REPORT_CL207_STOP_before_supp01.md |

CL204“139 完整性核查”表 40 个文件均 OK（0 FAILED），作为已有主副本完整性证据；本次没有重新连接 139。补充 01 将文件总量明确改为 481,355,378,818 B，并要求 20 个目录项各为 4,096 B，取代旧 brief 第 4 项把目录汇总当作文件总量的口径。

此前停止时未删除任何东西，原报告与原校验清单分别留存为 `REPORT_CL207_STOP_before_supp01.md`、`SHA256SUMS_CL207_before_supp01.txt`。当前报告及最终清单反映本次完成状态；原清单仅是历史快照，不用于验证已更新的报告与日志。

## 2. 删除前核对 1–6

| 核对项 | 结果 |
|---|---|
| 1. 绑定及主副本 | 原 4 个绑定一致，补充 01 及其引用 STOP 报告 SHA 一致；CL204 40/40 OK |
| 2. GPU 记录 | 补充后的每次远端请求第一条命令均为 `nvidia-smi`，原文归档 |
| 3. 目录成员 | 沿用已通过结果：基目录恰含 20 个清单根目录，每根仅两个指定普通文件，无额外子目录或符号链接。正式删除请求在首次删除前再次做了路径与目录成员防变更断言，全部通过 |
| 4. 更正后的大小 | 40 文件实测合计 **481,355,378,818 B**；逐目录执行 `stat -c %s -- <绝对路径>`，**20/20 均为 4096**。正式删除请求再次核对通过，并确认各文件 device / inode / size / mtime_ns 与补充预检快照一致 |
| 5. 进程占用 | 对全部 40 个明确绝对路径执行 `/usr/bin/fuser -v <40 路径>`；返回 1，stdout/stderr 均为空，未发现使用进程。正式删除请求在首次删除前再次检查，结果相同 |
| 6. 删除前空间 | `df -B1 /mnt/evo` 成功，可用 **131,177,500,672 B** |

补充后的第一次只读占用检查使用 `fuser -v -- ...`；现场 fuser 将该形式判为语法错误，输出 usage，此次未执行删除，也未将返回 1 误判为无占用。改用现场支持的 `fuser -v` 后接绝对路径形式重做只读检查，stdout/stderr 为空，检查通过。该工具参数修正没有放宽任何数据或进程核对条件。

删除前 20 个目录大小分别为：

```text
train-s02-batch-0001-autobot-full     4096
train-s02-batch-0002-autobot-full     4096
train-s02-batch-0003-autobot-full-r2  4096
train-s02-batch-0004-autobot-full     4096
train-s02-batch-0005-autobot-full     4096
train-s02-batch-0006-autobot-full-r2  4096
train-s02-batch-0007-autobot-full     4096
train-s02-batch-0008-autobot-full     4096
train-s02-batch-0009-autobot-full     4096
train-s02-batch-0010-autobot-full     4096
train-s02-batch-0011-autobot-full     4096
train-s02-batch-0012-autobot-full     4096
train-s02-batch-0013-autobot-full     4096
train-s02-batch-0014-autobot-full     4096
train-s02-batch-0015-autobot-full     4096
train-s02-batch-0016-autobot-full     4096
train-s02-batch-0017-autobot-full     4096
train-s02-batch-0018-autobot-full     4096
train-s02-batch-0019-autobot-full     4096
train-s02-batch-0020-autobot-full     4096
```

原停止预检剩余 50,913,779,712 B，比 CL204 的 166,334,480,384 B 少 115,420,700,672 B；这不是本任务写入造成。本次删除前快照已回升至 131,177,500,672 B。按补充要求，仅记录快照，没有调查其他人的写入或清理活动。

## 3. 实际删除过程及 60 条记录

所有目标从 SHA 绑定的 `expected_h5.sha256` 逐行确定，40 个文件顺序与清单完全一致。正式脚本先打印全部 40 个文件和 20 个目录的明确绝对路径，通过全部 gate 后才删除。每个文件独立调用 `rm -- <绝对路径>`；没有通配符、`-r` 或 `-f`。文件全部删完后，逐个断言目录为空，再独立调用 `rmdir -- <绝对路径>`；未使用其他删除方式。

以下路径相对基目录 `/mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/`。时间为每次删除前记录的 +08:00 时间；完整绝对路径、命令参数、完成时间和 stdout/stderr 见 `deletion_log.jsonl`。

| 序号 | 时间 | 类型 | 相对路径 | 删除前 B | 返回码 |
|---:|---|---|---|---:|---:|
| 1 | 2026-11-15T12:30:41.495895+08:00 | file | `train-s02-batch-0001-autobot-full/0.h5` | 10,747,758,300 | 0 |
| 2 | 2026-11-15T12:30:41.510948+08:00 | file | `train-s02-batch-0001-autobot-full/file_list.pkl` | 8,755,567 | 0 |
| 3 | 2026-11-15T12:30:41.511991+08:00 | file | `train-s02-batch-0002-autobot-full/0.h5` | 25,413,617,154 | 0 |
| 4 | 2026-11-15T12:30:41.534543+08:00 | file | `train-s02-batch-0002-autobot-full/file_list.pkl` | 18,988,485 | 0 |
| 5 | 2026-11-15T12:30:41.535355+08:00 | file | `train-s02-batch-0003-autobot-full-r2/0.h5` | 25,346,840,595 | 0 |
| 6 | 2026-11-15T12:30:41.557932+08:00 | file | `train-s02-batch-0003-autobot-full-r2/file_list.pkl` | 18,301,360 | 0 |
| 7 | 2026-11-15T12:30:41.558908+08:00 | file | `train-s02-batch-0004-autobot-full/0.h5` | 23,100,894,060 | 0 |
| 8 | 2026-11-15T12:30:41.578077+08:00 | file | `train-s02-batch-0004-autobot-full/file_list.pkl` | 16,548,930 | 0 |
| 9 | 2026-11-15T12:30:41.579251+08:00 | file | `train-s02-batch-0005-autobot-full/0.h5` | 23,364,606,944 | 0 |
| 10 | 2026-11-15T12:30:41.600337+08:00 | file | `train-s02-batch-0005-autobot-full/file_list.pkl` | 18,168,214 | 0 |
| 11 | 2026-11-15T12:30:41.601309+08:00 | file | `train-s02-batch-0006-autobot-full-r2/0.h5` | 28,349,098,794 | 0 |
| 12 | 2026-11-15T12:30:41.621173+08:00 | file | `train-s02-batch-0006-autobot-full-r2/file_list.pkl` | 22,668,805 | 0 |
| 13 | 2026-11-15T12:30:41.622198+08:00 | file | `train-s02-batch-0007-autobot-full/0.h5` | 25,938,982,576 | 0 |
| 14 | 2026-11-15T12:30:41.642731+08:00 | file | `train-s02-batch-0007-autobot-full/file_list.pkl` | 19,174,985 | 0 |
| 15 | 2026-11-15T12:30:41.643762+08:00 | file | `train-s02-batch-0008-autobot-full/0.h5` | 22,889,648,729 | 0 |
| 16 | 2026-11-15T12:30:41.660010+08:00 | file | `train-s02-batch-0008-autobot-full/file_list.pkl` | 15,633,257 | 0 |
| 17 | 2026-11-15T12:30:41.661149+08:00 | file | `train-s02-batch-0009-autobot-full/0.h5` | 24,180,906,233 | 0 |
| 18 | 2026-11-15T12:30:41.680353+08:00 | file | `train-s02-batch-0009-autobot-full/file_list.pkl` | 17,685,274 | 0 |
| 19 | 2026-11-15T12:30:41.681170+08:00 | file | `train-s02-batch-0010-autobot-full/0.h5` | 23,972,397,626 | 0 |
| 20 | 2026-11-15T12:30:41.699887+08:00 | file | `train-s02-batch-0010-autobot-full/file_list.pkl` | 18,434,240 | 0 |
| 21 | 2026-11-15T12:30:41.703251+08:00 | file | `train-s02-batch-0011-autobot-full/0.h5` | 23,783,647,788 | 0 |
| 22 | 2026-11-15T12:30:41.732104+08:00 | file | `train-s02-batch-0011-autobot-full/file_list.pkl` | 16,593,658 | 0 |
| 23 | 2026-11-15T12:30:41.733019+08:00 | file | `train-s02-batch-0012-autobot-full/0.h5` | 23,853,818,289 | 0 |
| 24 | 2026-11-15T12:30:41.752051+08:00 | file | `train-s02-batch-0012-autobot-full/file_list.pkl` | 17,368,900 | 0 |
| 25 | 2026-11-15T12:30:41.753698+08:00 | file | `train-s02-batch-0013-autobot-full/0.h5` | 23,132,929,116 | 0 |
| 26 | 2026-11-15T12:30:41.773592+08:00 | file | `train-s02-batch-0013-autobot-full/file_list.pkl` | 16,412,567 | 0 |
| 27 | 2026-11-15T12:30:41.774692+08:00 | file | `train-s02-batch-0014-autobot-full/0.h5` | 24,140,683,565 | 0 |
| 28 | 2026-11-15T12:30:41.793615+08:00 | file | `train-s02-batch-0014-autobot-full/file_list.pkl` | 17,444,917 | 0 |
| 29 | 2026-11-15T12:30:41.794835+08:00 | file | `train-s02-batch-0015-autobot-full/0.h5` | 29,823,630,983 | 0 |
| 30 | 2026-11-15T12:30:41.818742+08:00 | file | `train-s02-batch-0015-autobot-full/file_list.pkl` | 23,436,671 | 0 |
| 31 | 2026-11-15T12:30:41.820449+08:00 | file | `train-s02-batch-0016-autobot-full/0.h5` | 21,440,997,817 | 0 |
| 32 | 2026-11-15T12:30:41.839665+08:00 | file | `train-s02-batch-0016-autobot-full/file_list.pkl` | 14,092,506 | 0 |
| 33 | 2026-11-15T12:30:41.841081+08:00 | file | `train-s02-batch-0017-autobot-full/0.h5` | 29,008,005,853 | 0 |
| 34 | 2026-11-15T12:30:41.860907+08:00 | file | `train-s02-batch-0017-autobot-full/file_list.pkl` | 23,778,624 | 0 |
| 35 | 2026-11-15T12:30:41.862156+08:00 | file | `train-s02-batch-0018-autobot-full/0.h5` | 25,728,438,760 | 0 |
| 36 | 2026-11-15T12:30:41.882553+08:00 | file | `train-s02-batch-0018-autobot-full/file_list.pkl` | 20,134,492 | 0 |
| 37 | 2026-11-15T12:30:41.883941+08:00 | file | `train-s02-batch-0019-autobot-full/0.h5` | 25,340,712,874 | 0 |
| 38 | 2026-11-15T12:30:41.905732+08:00 | file | `train-s02-batch-0019-autobot-full/file_list.pkl` | 19,304,909 | 0 |
| 39 | 2026-11-15T12:30:41.906808+08:00 | file | `train-s02-batch-0020-autobot-full/0.h5` | 21,435,556,341 | 0 |
| 40 | 2026-11-15T12:30:41.930252+08:00 | file | `train-s02-batch-0020-autobot-full/file_list.pkl` | 19,280,060 | 0 |
| 41 | 2026-11-15T12:30:41.931559+08:00 | directory | `train-s02-batch-0001-autobot-full` | 4,096 | 0 |
| 42 | 2026-11-15T12:30:41.932415+08:00 | directory | `train-s02-batch-0002-autobot-full` | 4,096 | 0 |
| 43 | 2026-11-15T12:30:41.932929+08:00 | directory | `train-s02-batch-0003-autobot-full-r2` | 4,096 | 0 |
| 44 | 2026-11-15T12:30:41.933493+08:00 | directory | `train-s02-batch-0004-autobot-full` | 4,096 | 0 |
| 45 | 2026-11-15T12:30:41.934009+08:00 | directory | `train-s02-batch-0005-autobot-full` | 4,096 | 0 |
| 46 | 2026-11-15T12:30:41.934570+08:00 | directory | `train-s02-batch-0006-autobot-full-r2` | 4,096 | 0 |
| 47 | 2026-11-15T12:30:41.935058+08:00 | directory | `train-s02-batch-0007-autobot-full` | 4,096 | 0 |
| 48 | 2026-11-15T12:30:41.935434+08:00 | directory | `train-s02-batch-0008-autobot-full` | 4,096 | 0 |
| 49 | 2026-11-15T12:30:41.935980+08:00 | directory | `train-s02-batch-0009-autobot-full` | 4,096 | 0 |
| 50 | 2026-11-15T12:30:41.936621+08:00 | directory | `train-s02-batch-0010-autobot-full` | 4,096 | 0 |
| 51 | 2026-11-15T12:30:41.937130+08:00 | directory | `train-s02-batch-0011-autobot-full` | 4,096 | 0 |
| 52 | 2026-11-15T12:30:41.937662+08:00 | directory | `train-s02-batch-0012-autobot-full` | 4,096 | 0 |
| 53 | 2026-11-15T12:30:41.938161+08:00 | directory | `train-s02-batch-0013-autobot-full` | 4,096 | 0 |
| 54 | 2026-11-15T12:30:41.938665+08:00 | directory | `train-s02-batch-0014-autobot-full` | 4,096 | 0 |
| 55 | 2026-11-15T12:30:41.939138+08:00 | directory | `train-s02-batch-0015-autobot-full` | 4,096 | 0 |
| 56 | 2026-11-15T12:30:41.939641+08:00 | directory | `train-s02-batch-0016-autobot-full` | 4,096 | 0 |
| 57 | 2026-11-15T12:30:41.940189+08:00 | directory | `train-s02-batch-0017-autobot-full` | 4,096 | 0 |
| 58 | 2026-11-15T12:30:41.940628+08:00 | directory | `train-s02-batch-0018-autobot-full` | 4,096 | 0 |
| 59 | 2026-11-15T12:30:41.941063+08:00 | directory | `train-s02-batch-0019-autobot-full` | 4,096 | 0 |
| 60 | 2026-11-15T12:30:41.941588+08:00 | directory | `train-s02-batch-0020-autobot-full` | 4,096 | 0 |

日志核对：40 文件路径逐项等于清单；20 目录路径逐项等于清单父目录去重顺序；60 个命令均恰为规定的 `rm --` 或 `rmdir --` 单一路径调用，全部返回 0，stdout/stderr 均为空。

## 4. 删除前后 df 与基目录

删除前（2026-11-15T12:30:41.463064+08:00）：

```text
Filesystem         1B-blocks          Used    Available Use% Mounted on
/dev/nvme1n1p1 1967846068224 1816647815168 131177500672  94% /mnt/evo
```

删除后（2026-11-15T12:30:41.943804+08:00）：

```text
Filesystem         1B-blocks          Used    Available Use% Mounted on
/dev/nvme1n1p1 1967846068224 1335292162048 612533153792  69% /mnt/evo
```

删除后的 `ls -la`：

```text
total 8
drwxr-xr-x 2 thsxw users 4096 Nov 15 12:30 .
drwxr-xr-x 4 thsxw users 4096 Nov 11 15:41 ..
```

路径存在且目录成员为空，40 个文件和 20 个子目录均已不存在；基目录和上级保留。

## 5. 执行边界与交付

仅连接 `thsxw@10.4.42.241`，使用密钥、`BatchMode=yes`、`StrictHostKeyChecking=yes`。新建的专用一次性 SSH 执行器只接受 SHA 固定的删除脚本和固定主机；执行日志目录用 exclusive-create，重复启动会拒绝，未放宽旧的通用 SSH 包装器。远端脚本通过 stdin 执行，日志保存在本机 CL207 目录；远端没有额外写脚本或日志文件。

未用 sudo、未终止任何进程、未连接 139/243。远端修改只涉及获准的 40 个文件和 20 个空目录，没有动基目录及上级、dev H5、WOMD、checkpoint 或环境。没有开始其他数据处理或训练。

交付：本报告、`deletion_log.jsonl`（60 行）、`deletion_result.json`、`delivery_verification.json`、补充预检证据、删除脚本、`delete_execution/` 原始日志与回执，以及 `SHA256SUMS_CL207.txt`。

执行脚本 SHA：`f2313445bd316ee8157b89ad2a7c0b7dcae38dd906c643d563c829a12cc7fa90`；远端 stdout SHA：`723afba9b2d241b8a91eb8bfa3edb1aa00cbc05adf37088bbb9777c50f3659cf`；stderr 为空，SHA：`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`。
