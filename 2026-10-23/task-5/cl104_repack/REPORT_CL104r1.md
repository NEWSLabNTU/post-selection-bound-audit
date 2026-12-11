# CL104r1 报告：按跨家族复审修订重写与核对工具（本地开发）

PROMPT：`cl104_repack/PROMPT_CL104r1_fix_local.md`，SHA-256 `a2bf6d01…5117e`（本机复算一致）。依据：`cross_review_01/response.md`（`bc36dd64…`）。底稿：`FINAL_SHA_CL104.txt`（`50b165b8…`）。
本版在第一次 r1 交付（`REPORT_CL104r1.md` `be6d40b5…`）之后，又按用户两次裁定修改了物理顺序检查：一是保留 HDF5 小数据合并、不用 ctypes；二是大小数据分开处理，小数据只统计不判失败。
未连接服务器，未读真实数据。只改了 `repack_h5.py`、`verify_repack.py`、`tests/test_repack.py`；新建了 `compare_manifest_identity.py`、本报告、`FINAL_SHA_CL104r1.txt`。

## 0. 两点说明（按裁定写明）
- **物理顺序检查只是对大数据的局部性代理。** 它只看 dataset 原始数据在 HDF5 文件内的地址，不证明机械盘上的顺序读。提速以 CL106r1 试点在真实路径上的吞吐为准。
- **小数据会出现漂移，这是 HDF5 的正常行为。** HDF5 默认把小于 2 KiB 的原始数据合并进共享的 small-data 块（默认 2,048 B），一块装多个样本的小数据。因此，后面样本的小 dataset 可能落在前面样本的大数据之前或之间，离本样本的大数据有几十 MiB。
  - 上游原写法 `create_dataset(data=…)` 也是这样，问题与 `Group.copy` 无关（WSL 替身环境中实测）。
  - 本版不关闭这一合并，不用 ctypes；小数据只统计距离，不判失败。
- **复现：** 先前在 WSL 用合成数据试过真实尺寸（40 个样本），按旧的「全部 dataset 区间」判据，用交付的工具重写再核对，39 处衔接 39 处违例。按本版判据，第 17 条测试（400 个样本）通过。

## 1. 逐条落实（行号为交付版本）
**repack_h5.py（211 行，本次未改）**
1. `h5py.File(new_h5, 'w-')`（L143）；`OUT_BASE` 不是绝对路径即拒绝（L185）；`os.mkdir` 之后对父目录 fsync（L140）。
2. `copy_root_attrs`（L115–123）：按原 attr 的 HDF5 类型和 dataspace 用 `h5a.create` 建立，原始值读出后原样写入；在建 group 之前执行。
3. `--max-allocated-bytes N`。每复制 1,000 个 group 量一次（L149–150），在 0.h5 复制完、file_list 写完后各再量一次。量法见 `allocated_bytes`（L100–105）：目录本身加各目录项的 `st_blocks×512`。超过 N 抛 `OverrunStop`（L108–112，是 `RepackError` 的子类），已写的内容不删。
4. 每根输出增加 `src_h5_sha256`、`new_h5_sha256`（写完后重新计算）、`hdf5_version`，另加 `allocated_bytes`。

**verify_repack.py（301 行，仍不导入 `repack_h5`）**
5. `check_file_lists`（L141–169）：缺失的键单独报告；值为 `None` 和值不是 dict 分开报告；字段名列表须完全相同（含顺序）。
6. `field_problem`（L124–138）：只接受 str、bytes、int、float、bool、numpy 标量，以及数值型（`biuf`）非结构化 ndarray。类型必须完全相同。float 按 `struct.pack('<d')` 按位比较；numpy 值比较 dtype、shape 和 `tobytes`。其他类型一律报「unsupported type」。
7. `supported_dtype`（L79–85）：接受定长数值或 bool（`biuf`，不含枚举、子数组、复合）、定长 `S`、变长 bytes/str，其余报「unsupported type」。
8. `compare_attrs`（L99–121）用于文件根组：名称集合、`H5Tequal` 类型、原样读出的值逐项比较。group 和 dataset 的 attrs 也走同一函数。
9. L203–208：原 `0.h5` 和新 `0.h5` 的顶层对象名集合都必须恰好等于清单中该根的 `record_key` 集合。
10. L142–146、L163：原 file_list 每项 `h5_path` 的 realpath 必须等于 `h5_dir/0.h5` 的 realpath；新 file_list 每项必须等于新 `0.h5` 的 realpath。
11. **物理顺序（本次按裁定改，L221–244）：**
    - 存储占用 ≥ 2,048 B（`LARGE_BYTES`，L40）的 dataset 为大数据。样本 i 全部大数据区间的最大末端须 ≤ 样本 i+1 大数据的最小 offset，否则失败。样本没有任何大数据也判失败。
    - 存储占用 < 2,048 B 的 dataset 为小数据，不判失败，只统计它到本样本大数据区间 `[lo, hi]` 的距离 `max(0, lo−start, end−hi)`。
    - 每根输出 `small_data_drift`：`count`、`max_mib`、`median_mib`、`p99_mib`。`drift_stats`（L44–50）中，中位数用 `statistics.median`，P99 用最近秩法（排序后第 ⌈0.99n⌉ 个）。
    - `storage_size>0` 却拿不到 offset 判失败；`storage_size==0` 的 dataset 不计入，计数输出为 `zero_storage_datasets`。
12. 两种模式互斥且必选其一（L275）。`--order-only` 只读根表、清单和 20 个原 file_list（核 SHA），不打开任何 H5（L257–268）。`--root ID` 只核这一个根，只对这一个根的文件算 SHA。
13. `Problems`（L53–61）：只保留前 20 条，其余只计数。

**compare_manifest_identity.py（44 行，本次未改）**
14. 两份清单各自核对 SHA，每行须恰为 4 个字段；`(root_id, h5_name, record_key)` 序列须逐行相同；`artifact_sha256` 不比较，而是输出每根的「旧→新」对应表，每根内对应必须唯一，否则失败。

## 2. 测试（`tests/test_repack.py`，17 条，夹具全部合成）
- 环境：WSL Ubuntu 22.04.5，Python 3.10.12；apt 包 **numpy 1.21.5，h5py 3.6.0，`h5py.version.hdf5_version` 1.10.7**。
- 命令：`cd /mnt/d/Codex/2026-10-23/task-5/cl104_repack && python3 -B -m unittest -v tests/test_repack.py`。
- 结果：`Ran 17 tests in 2.860s`，`OK`。
- **共用夹具的改动（按裁定，只为满足规则 1）：** 每个样本加一个 `large_block`，即 `np.arange(600, dtype=float32)+i`，2,400 B。用 arange 是为了不消耗夹具的随机数，其余内容不变。夹具原有的内容：
  - 文件根组的三个 attr（定长 S、float64、变长 str）；
  - bool 数组、定长和变长字符串；
  - `verify_all` 先跑 `--order-only`，再对每根跑 `--root`。
- **测试 2、6、14 的调整：**
  - 2 和 6 的代码不变，检验内容也不变：2 要求全部相等且 verify 通过；6 要求按反序清单重写后只出现 `physical order` 问题。
  - 14 只改构造：样本 0、1 的 dataset 仍交替写入，并让样本 1 的大数据先于样本 0 的大数据写入，因为每个样本只有一个大数据，单靠交替写不出交错。检验内容不变：只报 key 1 的物理顺序问题。
- 1–16 条所检验的内容与上一版相同：
  1. 写入顺序等于清单顺序。
  2. 全部字节、类型和 attrs 相等，verify 通过。
  3. file_list 键序相同，只有 `h5_path` 变化。
  4. 改一个字节 → 失败。
  5. 少一个 group → 失败。
  6. 按反序清单重写 → 只有物理顺序问题。
  7. 输出目录已存在 → 拒绝。
  8. SHA 与根表不符 → 拒绝。
  9. 新 file_list 某值为 `None` → 失败。
  10. 变长 int32 → 失败。
  11. 根层 attr 改值 → 失败。
  12. 原文件有清单外的顶层对象 → 失败。
  13. 原 `h5_path` 指向别处 → 失败。
  14. 交错写入 → 失败。
  15. `OverrunStop`，已写内容保留。
  16. 清单身份比对。
- **第 17 条（新增）：** 1 个根，400 个样本。每个样本含：`obj_trajs` 64×21×39 float32（209,664 B，大数据）、`obj_mask` 64×21 bool（1,344 B）、两个 int64 标量、两个定长字符串、一个变长字符串，即 6 个小 dataset。经 `repack_h5.py` 重写后，`--order-only` 与 `--root` 均通过（exit 0）。
  - 小数据漂移统计（WSL 合成数据）：`count` 2,400，`max` 40.50 MiB，`median` 15.67 MiB，`P99` 39.69 MiB，`zero_storage_datasets` 0。
  - 漂移随样本数和每样本的小数据量变化。真实的根约有 3.5 万个样本，小 dataset 的组成也不同，所以这组数字不能外推到真实数据。
- **以上「已验证」都基于 WSL 替身环境和合成夹具。** 服务器训练环境：h5py 3.16.0（`cl92_server_env_read/CL92_ENV_REPORT.md` 第 101 行，HDF5 库版本未读）；numpy 未取得版本值（同上第 100 行；线索 2.2.6 已按 `RULINGS_2026-10-31_1320_p3_four_items.md` 第 7 行不采纳）。版本与 WSL 不同，所以测试**只验证了逻辑，没有覆盖服务器上的库版本**；服务器上 HDF5 的分配行为也没有覆盖。

## 3. 其他事实
- 第 3 条的量法只在 Linux 有意义（`st_blocks`）。超额检查的粒度是每 1,000 个 group；两次检查之间写入的量不受限制。
- `verify --root` 仍需读取完整清单（约 143 MB 的估值），只用其中该根的行。
- 物理顺序检查只覆盖 dataset 的原始数据区间。它不覆盖对象头、group 索引、变长字符串的全局堆，也不覆盖文件系统层的分配（`cross_review_01/response.md` 第 196–219 行）。
- 2,048 B 是 HDF5 small-data 块的默认大小；若服务器 HDF5 的默认值不同，大小数据的划分就不对应合并行为。服务器上的这个值没有读过。

## 4. 状态
交付完成，已停。没有在服务器上运行任何东西。
- 追加（2026-11-06）：`repack_h5.py` 超额检查由每 1,000 个 group 改为每 50 个 group 一次（`OVERRUN_EVERY = 50`，L29；文件头说明同步改，L12），0.h5 复制完与 file_list 写完后仍各检查一次；上文第 1 节第 3 条、第 3 节中的「1,000」以本行为准。WSL（numpy 1.21.5，h5py 3.6.0，HDF5 1.10.7）重跑 17 条：`Ran 17 tests in 2.848s`，`OK`。
