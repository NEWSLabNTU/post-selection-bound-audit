# CL104r2：按第二轮跨家族复审修订（本地开发）

依据：第二轮复审 `cl104_repack\cross_review_02\response.md`（6c024e56…）及审查方逐条判断。底稿：CL104r1（`FINAL_SHA_CL104r1.txt`）。信任模型：输入与输出都由本项目自己的工具在私有目录中产生，不防恶意篡改；但凡能低成本堵住的依赖与路径漏洞一并堵住。

## 0. 工作要求（必须遵守）
1. 只改 `repack_h5.py`、`verify_repack.py`、`compare_manifest_identity.py`、`tests\test_repack.py`，新建 `REPORT_CL104r2.md`（≤100 行）、`FINAL_SHA_CL104r2.txt`。不改其他文件。
2. 代码短而直接；出错就抛出并写清位置。不加依赖。不确定就停，写出证据。
3. 测试在 WSL 跑并记录库版本。不连接服务器，不读真实数据。交付后停止。

## 1. 修改（逐条，不增不减）
**A. 超额保护改为「事前」（repack_h5.py）**
1. 开始写之前，先在内存中生成新 `file_list` 的完整 pickle 字节，长度记为 P。
2. 每复制一个 group 之前：先 `dst.flush()`，量当前占用 U＝该根目录下各文件 `max(st_blocks×512, 向上取整到 4 KiB 的 st_size)` 之和加目录本身；再算本 group 上界 G＝源 group 内全部 dataset 的 `get_storage_size()` 之和＋64 KiB；要求 U＋G＋C ≤ 上限，其中 C＝64 MiB（关闭文件时的元数据余量）＋P＋8 KiB。不满足 → 不复制该 group，抛 `OverrunStop`（此时尚未越过上限）。
3. 复制根层 attrs 之前同样按 U＋(attrs 字节上界＋64 KiB)＋C 检查。
4. 写 pickle：用第 1 步的字节，写前检查 U＋P＋8 KiB ≤ 上限。
5. 删除旧的「每 50 个 group 事后检查」。每次检查都记录 U，结束时报告最大 U 与最终占用。
6. `repack_root()` 内部校验：`root_id` 只能是 4 位数字；输出路径 `realpath` 必须位于 `OUT_BASE` 之下；`OUT_BASE` 必须是绝对路径（不只在 `main()` 校验）。

**B. 存储依赖白名单（verify_repack.py）**
7. 新文件每个顶层 key 与 group 内每个成员都必须是硬链接（`get(name, getlink=True)` 为 `HardLink`），否则失败。
8. 每个 dataset 的布局必须是 contiguous 或 compact，且没有外部存储（`get_external_count()==0`）；virtual 或其他布局 → 失败。原文件同样检查。
9. 原文件每个 group 与根组的创建计划不得启用 link／attribute creation order 跟踪；若启用 → 失败（成员顺序未纳入核对，依据：消费端按名取值，报告写明）。

**C. file_list 字段（verify_repack.py）**
10. numpy 标量与数组只接受非结构化的数值或 bool dtype，且 `dtype.metadata is None`；其他（结构化、`np.void`、带 metadata、object）→ 失败。
11. 新 `file_list` 中每个 `h5_path` 必须是绝对路径。
12. pickle 只读一次字节：先对这份字节算 SHA，再从同一份字节 `pickle.loads`；报告的 SHA 即这份字节的 SHA。新 `0.h5` 的 SHA 在核对开始前算一次、结束后再算一次，两次不同 → 失败。

**D. `--root` 模式自身的校验（verify_repack.py）**
13. 校验所选清单行：恰为 4 个字段、`artifact_sha256` 等于根表、`h5_name=='0.h5'`、行数等于 `h_count`；清单键集合等于原 `file_list` 键集合（不只比长度）。报告写明：`--root` 通过不等于顺序已核，须与同一输入的 `--order-only` 同时通过。

**E. 内存**
14. 重放不一致与身份比较不一致只保留前 20 条，其余计数。

## 2. 测试（原 17 条保留；测试 15 按「事前」语义改写：上限设在略高于当前占用处 → 在越过上限前停止，关闭后最终占用 ≤ 上限。另加以下 8 条，共 25 条）
18. 正常重写时，每次检查的 U＋G＋C 都 ≤ 上限，且最终占用 ≤ 上限（真实尺寸夹具，上限＝预计占用＋1 MiB）。
19. 新文件某顶层 key 是指向另一文件的外部链接 → 失败。
20. 新文件某 dataset 为 virtual dataset → 失败。
21. file_list 字段为结构化 numpy 标量，或数组带 dtype metadata → 失败。
22. `--root`：清单行 `artifact_sha256` 与根表不符 → 失败；原 `file_list` 键集合与清单不同但个数相同 → 失败。（一条测试两个断言）
23. 每样本两个大 dataset，写入顺序 A1、B1、A2、B2（最小 offset 递增但区间交错）→ 失败。
24. 新 `file_list` 的 `h5_path` 为相对路径 → 失败。
25. `root_id` 为 `../x` 或非 4 位数字 → `repack_root()` 拒绝。
