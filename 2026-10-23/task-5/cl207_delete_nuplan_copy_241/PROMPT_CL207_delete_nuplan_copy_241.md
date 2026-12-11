# CL207：删除 241 上的 nuPlan AutoBot 训练 H5 副本（用户已批准）

执行方：Claude Code。审查方派发，2026-11-15。依据：用户 12:20 裁定 `T5\cl205_womd_training_registration\RULINGS_2026-11-15_1220_delete_copy_and_skip_rule.md`（e7ff36fedb14d5db0764d892a67cd3afcd350008105e4fb5157887a94a7fea90），删除不可恢复，主副本在 139（CL204：`REPORT_CL204.md` 9c991448fc3ec3d96eeabda99822702a2b736689cddcae1f8feaef6939dd943e，40/40 OK）。

## 删除范围（只此 40 个文件与 20 个空目录）

- 基目录：241 `/mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/`。
- 文件清单：`T5\cl118_transfer_243_to_139\tool\expected_h5.sha256`（5c3b7347f79ea67460312e352522546d30c3f7d58bfe99a4ad9999e7236857db，40 行）里的 40 个相对路径，即 20 个根目录各自的 `0.h5` 与 `file_list.pkl`。
- 目录：这 20 个根目录本身，只在删完上述两个文件后为空时用 `rmdir` 删除。基目录 `h5_trainorder/` 及其上级一律不动。

## 删除前核对（任一不符即停，不删任何东西）

1. 本派发、裁定、清单、CL204 报告的 SHA 一致；CL204 报告第 2 节确为 40/40 OK。
2. `nvidia-smi`。
3. 在 241 上 `ls -la` 基目录与每个根目录：20 个根目录名与清单一致；每个根目录里**只有** `0.h5` 与 `file_list.pkl` 两个文件（有任何其他文件、子目录或符号链接即停并报告）。
4. 40 个文件的字节数之和等于 CL204 报告的 481,355,460,738 B。
5. 没有进程正打开这些文件：对 40 个文件做只读的 `fuser` 或 `lsof` 检查；有则停（不终止任何进程）。
6. `df -B1 /mnt/evo` 记录删除前空间。

## 删除

- 逐个文件 `rm --`（不用 `-r`、不用通配符、不用 `-f`），路径从清单逐行拼出并先打印核对；每删一个记一行（时间、路径、删除前字节数）。
- 然后对 20 个根目录逐个 `rmdir`（非空则失败，照实报告，不改用其他命令）。
- 删除后 `df -B1 /mnt/evo`、`ls -la` 基目录。

## 约束

不用 sudo；不动基目录以外的任何东西，不动 241 上的其他数据（dev H5、WOMD 目录、checkpoint、环境）；不连 139、243；不终止任何进程。

## 交付

`T5\cl207_delete_nuplan_copy_241\REPORT_CL207.md`：核对 1–6 的结果、删除日志（40 + 20 行）、删除前后 `df`。回复里给报告完整 SHA-256 和删除前后的剩余字节数。
