# CL104：按训练顺序重写 H5 的工具（本地开发）

依据：用户 2026-11-06 11:57 裁定（`plan_2026-10-31_first_training\RULINGS_2026-11-06_1157_repack.md`）；I/O 诊断 `cl102_postrun\IO_DIAG_FETCH_REPORT_02.md`；冻结根表 `cl98_server_test_d0_tools\tpack_t8r2\T8_ROOTS_FINAL.json`；入口 rev10 `cl98_server_test_d0_tools\cl99_formal\rev10\src\`；上游 `readonly_consumer_binding_20261026\originals\project\unitraj\datasets\base_dataset.py`。

## 0. 工作要求（必须遵守）
1. 只建第 4 节列出的文件；不改 rev10、上游代码或任何已有文件；不加依赖（标准库、numpy、h5py）。
2. 代码短而直接；出错就抛出，写清哪个根、哪个 key、哪个 dataset。
3. 不确定就停，写出证据（文件＋行号），不自选方案。
4. 报告里凡写「已验证」，注明真实环境还是替身／夹具。
5. 不连接服务器，不读真实数据。交付后停止。

## 1. 第一步：先查清训练顺序的结构（只写报告，查清后再写代码）
在报告第 1 节回答，每条写文件＋行号：
- 正式训练的样本顺序如何产生：20 个根各自的 `file_list.pkl` 键序、构建时 `np.random.shuffle` 的位置与种子、多根如何拼接（依次拼接还是交替）。
- 一个 epoch 内，样本是「根 1 全部 → 根 2 全部 …」还是根间交替。
- `train_shuffle=false` 下 DataLoader 是否按此顺序取样（含 workers=2 时的取样顺序）。
- 结论二选一：A「按根依次」；B「根间交替或其他」。**查不清就停。**
- 若为 B，停下报告，不写代码（布局方案需重新裁定）。

## 2. 要实现的规则（结论为 A 时）
**2.1 重写 `repack_h5.py`**
- 输入：冻结根表中 20 个根的 `0.h5` 与 `file_list.pkl`（路径与 SHA 由参数传入的根表文件给出，读前核对 SHA，不符即停）。
- 训练顺序：用 rev10 自己的数据构建函数（与正式运行同一调用顺序与种子）得到每个根的样本键顺序；**不另写一套乱序逻辑**。
- 输出：每个根一个新目录（由参数给出，已存在即停），内含：
  - `0.h5`：按训练顺序逐个写入 group，group 名不变；每个 dataset 名、dtype、shape、字节完全照原；不压缩、不分块（与上游 `create_dataset(key, data=value)` 相同）；字符串 dataset 保持原存储类型；原 group／dataset 若有 attrs 一并照抄。
  - `file_list.pkl`：键集合与**键顺序**与原文件完全相同；每项只把 `h5_path` 改为新 `0.h5` 的路径，其余字段逐字段不变。
- 只读原文件；只写新目录；写完 fsync；不删除、不改名任何原文件。
- 记录：每个根写入字节数、用时、读写 MB/s。

**2.2 核对 `verify_repack.py`**（独立于重写工具，不复用其写入代码）
- 对每个根、每个样本键：原 group 与新 group 的 dataset 名集合、每个 dataset 的 dtype、shape、字节 SHA-256 全部相等；attrs 相等。
- `file_list.pkl`：键序相同；除 `h5_path` 外各字段相等；样本数相等。
- 顺序：用 rev10 数据构建函数分别在原根与新根上构建，得到的样本键序列逐项相同（20 根合计 705,832）。
- 物理顺序：新 `0.h5` 中各 group 的数据偏移随训练顺序单调递增（用 h5py 的 `id.get_offset()` 或等价方法；拿不到就在报告中说明并停）。
- 输出：每根一行汇总（样本数、新旧 file_list SHA、新 0.h5 SHA、核对通过与否）和总判定；任何不等即判失败，不跳过。

## 3. 测试（只写这 8 条，夹具全部合成、两个小根）
1. 训练顺序：新文件 group 写入顺序等于 rev10 构建函数给出的顺序。
2. 字节等价：所有 dataset 字节 SHA 相等（含字符串 dataset）。
3. file_list：键序相同，只有 h5_path 变化。
4. 核对能抓到改动：新文件某 dataset 改一个字节 → 失败。
5. 核对能抓到缺失：新文件少一个 group → 失败。
6. 核对能抓到顺序错：新文件写入顺序打乱 → 物理顺序检查失败。
7. 输出目录已存在 → 重写拒绝。
8. 输入 SHA 与根表不符 → 重写拒绝。

## 4. 交付文件（只有这些），目录 `cl104_repack\`
`repack_h5.py`、`verify_repack.py`、`tests\test_repack.py`、`REPORT_CL104.md`（含第 1 节顺序结构结论，≤150 行）、`FINAL_SHA_CL104.txt`。

## 5. 报告里另写（只列事实与估算依据）
- 新数据总量估算（20 根 `0.h5` 大小之和）。
- 重写时读原文件是按训练顺序的随机读，预计耗时约等于一个 epoch 的读取时间（依据第一个 epoch 等数据 16,519 s 与 I/O 诊断），写入是顺序写。
- 服务器上运行需要的东西：新目录位置（建议 `/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/<根名>/`）、所需空间、运行时长上限。账本预占与结算不在本工具内，由另一份账本方案处理。
