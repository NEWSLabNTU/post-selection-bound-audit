# CL104r1：按跨家族复审修订重写与核对工具（本地开发）

依据：跨家族复审 `cl104_repack\cross_review_01\response.md`（bc36dd64…）；审查方逐条判断（用户 2026-11-06 13:58 同意）。底稿：CL104 交付（`FINAL_SHA_CL104.txt`）。

## 0. 工作要求（必须遵守）
1. 只改 `repack_h5.py`、`verify_repack.py`、`tests\test_repack.py`，新建 `compare_manifest_identity.py`、`REPORT_CL104r1.md`（≤120 行）、`FINAL_SHA_CL104r1.txt`。不改其他任何文件。
2. 代码短而直接；出错就抛出，写清哪个根、哪个 key、哪个 dataset。不加依赖（标准库、numpy、h5py、ctypes）。
3. 不确定就停，写出证据（文件＋行号）。报告里凡写「已验证」，注明真实环境还是夹具。
4. 不连接服务器，不读真实数据。测试在 WSL 跑，报告记录 numpy、h5py 及 `h5py.version.hdf5_version`。交付后停止。

## 1. 要改的地方（逐条对应，不增不减）
**repack_h5.py**
1. 新 `0.h5` 用排他创建（h5py 模式 `'w-'`）；`OUT_BASE` 必须是绝对路径，否则拒绝；创建根目录后对其父目录 fsync。
2. 复制文件根层 attrs（原文件根组的全部 attrs 照抄到新文件根组）。
3. 超额保护：新增可选参数 `--max-allocated-bytes N`；每复制 1,000 个 group 及结束时，量新根目录占用（`st_blocks×512` 之和，含目录项）；超过 N 立即抛出 `OverrunStop`，已写内容原样保留。
4. 每根输出记录加入：原 `0.h5` SHA、新 `0.h5` SHA（旧→新对应）、`h5py.version.hdf5_version`。

**verify_repack.py**
5. `file_list` 值：缺失键与值为 `None`／非 dict 分开处理，都判失败；字段名集合与顺序须相同。
6. `file_list` 字段比较：只允许 str、bytes、int、float、bool、numpy 标量、数值型 numpy 数组；float 与 numpy 浮点按位比较（NaN 相等）；其他类型一律判失败（「不支持的类型」），不下等价结论。
7. dataset 类型白名单：数值或 bool 定长 dtype、定长 bytes（`S`）、变长 bytes／str。其他（变长数值、引用、复合等）判失败。`value_bytes` 只服务白名单内类型。
8. 根层 attrs：新旧文件根组 attrs 的名称、HDF5 类型、值逐项相等。
9. 顶层对象集合：原 `0.h5` 顶层对象名集合必须恰好等于清单中该根的 record_key 集合（不允许有清单外对象被丢掉）；新文件同理。
10. 原 `h5_path` 绑定：原 `file_list` 每项 `h5_path` 的 `realpath` 必须等于该根 `h5_dir/0.h5` 的 `realpath`；新 `file_list` 每项 `h5_path` 的 `realpath` 必须等于新 `0.h5`。
11. 物理顺序改为区间判据：对每个样本，取其全部 dataset 的 `[offset, offset + storage_size)`；要求样本 i 的最大区间末端 ≤ 样本 i+1 的最小 offset。`storage_size>0` 却拿不到 offset → 失败；`storage_size==0` 的 dataset 不计并计数报告。
12. 拆成两种模式：`--order-only`（只读 20 个原 `file_list.pkl` 与清单，做 numpy 重放比对，不读任何 H5）；`--root ID`（只核这一个根的字节、类型、attrs、区间与 file_list，只对这一个根的文件算 SHA）。
13. 问题列表只保留前 `MAX_LISTED` 条，其余只计数。

**compare_manifest_identity.py（新建，≤60 行）**
14. 输入两份 `sample_manifest.jsonl` 及 SHA，比较 `(root_id, h5_name, record_key)` 三列序列逐项相同；`artifact_sha256` 不比较，而是输出「旧→新」对应表，并要求每个 root 内对应唯一。用于正式训练 v3 开训前的身份核对。

## 2. 测试（原 8 条保留并按新接口调整，另加以下 8 条，共 16 条，不多不少）
9. 新 `file_list` 某值为 `None` → 失败。
10. 某 dataset 为变长整数 → 失败（不支持的类型）。
11. 根层 attr 不同 → 失败。
12. 原文件有清单外顶层对象 → 失败。
13. 原 `h5_path` 指向别的文件 → 失败。
14. 两个样本的 dataset 区间交错（手工构造交错写入）→ 区间判据失败。
15. 超额保护：`--max-allocated-bytes` 设得很小 → 抛 `OverrunStop`，已写内容保留。
16. `compare_manifest_identity`：只有 `artifact_sha256` 不同 → 通过并输出对应表；record_key 顺序不同 → 失败。
