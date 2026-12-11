# CL207 删除前核对报告：STOP，零删除

2026-11-15 12:25:19 +08:00，241 只读预检触发 brief 第 4 项停止条件：**40 个文件的字节数之和不等于指定值**。未发出任何 `rm` 或 `rmdir`；删除文件 0 个，删除目录 0 个。没有重新解释或放宽用户“任一不符就什么都不删”的条件。

| 量 | 字节数 |
|---|---:|
| brief 规定的 40 文件总量 | 481,355,460,738 |
| 实测 40 个普通文件 `st_size` 总和 | 481,355,378,818 |
| 差额 | 81,920 |
| 实测 20 个目录自身 `st_size` 总和 | 81,920 |
| 文件 + 目录自身合计 | 481,355,460,738 |

CL204 明确说明其 481,355,460,738 B 是 20 个根目录 `du -sb` 的 apparent size 汇总。现场每个目录自身为 4,096 B，20 × 4,096 = 81,920 B；加回后与 CL204 的数完全一致。这支持**统计口径差异**的解释，不表示缺了 81,920 B 的文件数据。仍按 CL207 对“文件字节之和”的原文严格停下，未自行采用扣除目录大小后的数作为获准绑定。

## 删除前核对 1–6

| 项 | 结果 |
|---|---|
| 1. brief、裁定、清单、CL204 报告 SHA；主副本核查 | 4 个 SHA 全部一致；CL204“139 完整性核查”表共 40 行 OK，0 FAILED。此次不连接 139 或 243 |
| 2. `nvidia-smi` | 已执行，是本次远端请求的第一条命令；原文保存在 SSH stdout |
| 3. `ls -la` 基目录及每个根目录 | 通过：基目录成员恰为清单中的 20 个根；每根只有 `0.h5` 与 `file_list.pkl` 两个普通文件，无额外文件、子目录或符号链接；目标均为规范绝对路径 |
| 4. 40 文件字节数 | **不符，STOP**：481,355,378,818 B ≠ 481,355,460,738 B |
| 5. `fuser` / `lsof` 占用检查 | **未执行**：在第 4 项触发停止条件。未据此声称没有进程使用文件；后续若重新获准执行，必须重新完成全部删前检查 |
| 6. `df -B1 /mnt/evo` | 只读采集停止现场空间：50,913,779,712 B 可用 |

| 绑定文件 | 实测 SHA-256 | 核对 |
|---|---|---|
| PROMPT_CL207_delete_nuplan_copy_241.md | `07ce20053582760efbab45c16aef737263384dd89fb600106204e66f544be2a3` | 一致 |
| RULINGS_2026-11-15_1220_delete_copy_and_skip_rule.md | `e7ff36fedb14d5db0764d892a67cd3afcd350008105e4fb5157887a94a7fea90` | 一致 |
| expected_h5.sha256 | `5c3b7347f79ea67460312e352522546d30c3f7d58bfe99a4ad9999e7236857db` | 一致 |
| REPORT_CL204.md | `9c991448fc3ec3d96eeabda99822702a2b736689cddcae1f8feaef6939dd943e` | 一致 |

## 空间快照

预检时（尚未删除任何东西）：

```text
Filesystem         1B-blocks          Used   Available Use% Mounted on
/dev/nvme1n1p1 1967846068224 1896911536128 50913779712  98% /mnt/evo
```

剩余 **50,913,779,712 B（50.913779712 GB）**。没有执行删除，因此没有“删除后”测量值，未达到约 640 GB 的预期；本次没有释放任何空间。共享文件系统剩余量随其他工作变化，本报告只陈述本次实测快照。

## 删除日志与目标明细

实际删除日志 `deletion_log.jsonl` 为 **0 行**。以下 40 + 20 行是只读预检清单，均标记“未删除”，不是伪造的删除成功日志。完整绝对路径、文件 device / inode / mtime_ns 见 `preflight_result.json`。所有相对路径均基于 `/mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/`。

| 序号 | 文件相对路径 | 删除前实测 B | 状态 |
|---:|---|---:|---|
| 1 | `train-s02-batch-0001-autobot-full/0.h5` | 10,747,758,300 | 未删除 |
| 2 | `train-s02-batch-0001-autobot-full/file_list.pkl` | 8,755,567 | 未删除 |
| 3 | `train-s02-batch-0002-autobot-full/0.h5` | 25,413,617,154 | 未删除 |
| 4 | `train-s02-batch-0002-autobot-full/file_list.pkl` | 18,988,485 | 未删除 |
| 5 | `train-s02-batch-0003-autobot-full-r2/0.h5` | 25,346,840,595 | 未删除 |
| 6 | `train-s02-batch-0003-autobot-full-r2/file_list.pkl` | 18,301,360 | 未删除 |
| 7 | `train-s02-batch-0004-autobot-full/0.h5` | 23,100,894,060 | 未删除 |
| 8 | `train-s02-batch-0004-autobot-full/file_list.pkl` | 16,548,930 | 未删除 |
| 9 | `train-s02-batch-0005-autobot-full/0.h5` | 23,364,606,944 | 未删除 |
| 10 | `train-s02-batch-0005-autobot-full/file_list.pkl` | 18,168,214 | 未删除 |
| 11 | `train-s02-batch-0006-autobot-full-r2/0.h5` | 28,349,098,794 | 未删除 |
| 12 | `train-s02-batch-0006-autobot-full-r2/file_list.pkl` | 22,668,805 | 未删除 |
| 13 | `train-s02-batch-0007-autobot-full/0.h5` | 25,938,982,576 | 未删除 |
| 14 | `train-s02-batch-0007-autobot-full/file_list.pkl` | 19,174,985 | 未删除 |
| 15 | `train-s02-batch-0008-autobot-full/0.h5` | 22,889,648,729 | 未删除 |
| 16 | `train-s02-batch-0008-autobot-full/file_list.pkl` | 15,633,257 | 未删除 |
| 17 | `train-s02-batch-0009-autobot-full/0.h5` | 24,180,906,233 | 未删除 |
| 18 | `train-s02-batch-0009-autobot-full/file_list.pkl` | 17,685,274 | 未删除 |
| 19 | `train-s02-batch-0010-autobot-full/0.h5` | 23,972,397,626 | 未删除 |
| 20 | `train-s02-batch-0010-autobot-full/file_list.pkl` | 18,434,240 | 未删除 |
| 21 | `train-s02-batch-0011-autobot-full/0.h5` | 23,783,647,788 | 未删除 |
| 22 | `train-s02-batch-0011-autobot-full/file_list.pkl` | 16,593,658 | 未删除 |
| 23 | `train-s02-batch-0012-autobot-full/0.h5` | 23,853,818,289 | 未删除 |
| 24 | `train-s02-batch-0012-autobot-full/file_list.pkl` | 17,368,900 | 未删除 |
| 25 | `train-s02-batch-0013-autobot-full/0.h5` | 23,132,929,116 | 未删除 |
| 26 | `train-s02-batch-0013-autobot-full/file_list.pkl` | 16,412,567 | 未删除 |
| 27 | `train-s02-batch-0014-autobot-full/0.h5` | 24,140,683,565 | 未删除 |
| 28 | `train-s02-batch-0014-autobot-full/file_list.pkl` | 17,444,917 | 未删除 |
| 29 | `train-s02-batch-0015-autobot-full/0.h5` | 29,823,630,983 | 未删除 |
| 30 | `train-s02-batch-0015-autobot-full/file_list.pkl` | 23,436,671 | 未删除 |
| 31 | `train-s02-batch-0016-autobot-full/0.h5` | 21,440,997,817 | 未删除 |
| 32 | `train-s02-batch-0016-autobot-full/file_list.pkl` | 14,092,506 | 未删除 |
| 33 | `train-s02-batch-0017-autobot-full/0.h5` | 29,008,005,853 | 未删除 |
| 34 | `train-s02-batch-0017-autobot-full/file_list.pkl` | 23,778,624 | 未删除 |
| 35 | `train-s02-batch-0018-autobot-full/0.h5` | 25,728,438,760 | 未删除 |
| 36 | `train-s02-batch-0018-autobot-full/file_list.pkl` | 20,134,492 | 未删除 |
| 37 | `train-s02-batch-0019-autobot-full/0.h5` | 25,340,712,874 | 未删除 |
| 38 | `train-s02-batch-0019-autobot-full/file_list.pkl` | 19,304,909 | 未删除 |
| 39 | `train-s02-batch-0020-autobot-full/0.h5` | 21,435,556,341 | 未删除 |
| 40 | `train-s02-batch-0020-autobot-full/file_list.pkl` | 19,280,060 | 未删除 |

| 序号 | 根目录 | 目录自身 B | 状态 |
|---:|---|---:|---|
| 1 | `train-s02-batch-0001-autobot-full` | 4,096 | 未删除 |
| 2 | `train-s02-batch-0002-autobot-full` | 4,096 | 未删除 |
| 3 | `train-s02-batch-0003-autobot-full-r2` | 4,096 | 未删除 |
| 4 | `train-s02-batch-0004-autobot-full` | 4,096 | 未删除 |
| 5 | `train-s02-batch-0005-autobot-full` | 4,096 | 未删除 |
| 6 | `train-s02-batch-0006-autobot-full-r2` | 4,096 | 未删除 |
| 7 | `train-s02-batch-0007-autobot-full` | 4,096 | 未删除 |
| 8 | `train-s02-batch-0008-autobot-full` | 4,096 | 未删除 |
| 9 | `train-s02-batch-0009-autobot-full` | 4,096 | 未删除 |
| 10 | `train-s02-batch-0010-autobot-full` | 4,096 | 未删除 |
| 11 | `train-s02-batch-0011-autobot-full` | 4,096 | 未删除 |
| 12 | `train-s02-batch-0012-autobot-full` | 4,096 | 未删除 |
| 13 | `train-s02-batch-0013-autobot-full` | 4,096 | 未删除 |
| 14 | `train-s02-batch-0014-autobot-full` | 4,096 | 未删除 |
| 15 | `train-s02-batch-0015-autobot-full` | 4,096 | 未删除 |
| 16 | `train-s02-batch-0016-autobot-full` | 4,096 | 未删除 |
| 17 | `train-s02-batch-0017-autobot-full` | 4,096 | 未删除 |
| 18 | `train-s02-batch-0018-autobot-full` | 4,096 | 未删除 |
| 19 | `train-s02-batch-0019-autobot-full` | 4,096 | 未删除 |
| 20 | `train-s02-batch-0020-autobot-full` | 4,096 | 未删除 |

## 执行边界与恢复所需条件

本次只连接 241，一次 SSH，使用密钥、BatchMode、StrictHostKeyChecking。远端只执行 `nvidia-smi`、目录列举、文件元数据读取和 `df`；没有写入远端文件、删除、移动、修改文件，没有 sudo、终止进程或连接 139/243。基目录、其上级、dev H5、WOMD、checkpoint 与环境均未改动。

继续前需要更正或裁定 brief 第 4 项的绑定口径：若要约束 **40 个文件之和**，现场对应 **481,355,378,818 B**；若仍绑定 **481,355,460,738 B**，则应明确是 **40 文件 + 20 目录自身大小**。这项确认源于用户及 brief 的强制停止条件，并非删除授权缺失。裁定后仍须重新检查目录成员、文件总量及全部 40 个文件的打开进程状态，通过后才可逐个 `rm --`，再逐个 `rmdir`。

证据：`local_bindings.json`、`preflight_readonly.py`、`preflight_readonly_241.sh`、`preflight_result.json`、`phase_b/ssh_log/0001_10.4.42.241/`。本报告与交付文件见 `SHA256SUMS_CL207.txt`。
