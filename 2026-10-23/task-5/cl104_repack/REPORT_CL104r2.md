# CL104r2 报告：按第二轮跨家族复审修订（本地开发）

PROMPT：`cl104_repack/PROMPT_CL104r2_fix_local.md`，SHA-256 `95636c29…121eed`（本机复算一致）。依据：`cross_review_02/response.md`（`6c024e56…`）。底稿：CL104r1（`FINAL_SHA_CL104r1.txt` 最后一版，`repack_h5.py` 为 `e77414ae…`）。
未连接服务器，未读真实数据。只改了 `repack_h5.py`、`verify_repack.py`、`compare_manifest_identity.py`、`tests/test_repack.py`，新建了本报告与 `FINAL_SHA_CL104r2.txt`。目录中其他会话写的文件（`job_repack.py`、`run_repack_*.py`、`REPORT_CL106r1.md` 等）没有动。

## 0. 开工前的一处停顿与裁定
- 第 6 条原文要求「`root_id` 只能是 4 位数字」。但冻结根表 `T8_ROOTS_FINAL.json` 的 20 个 `root_id` 都是 `train-s02-batch-0003-autobot-full-r2` 这样的形式，CL106 的 `run_repack_start.py` 第 31 行也用这张表。照字面执行，重写工具会拒绝全部真实根。
- 我停下询问。用户裁定改为三条同时满足：
  - ① 是传入且已核 SHA 的根表中的某一个；
  - ② 是单一安全路径分量：不含 `/` 或 `\`，不是 `.` 或 `..`，不是绝对路径；
  - ③ 输出路径的 realpath 位于 `OUT_BASE` 之下。
- 测试 25 相应改为：`../x` 被拒；不在根表中的 ID 被拒。

## 1. 逐条落实（行号为交付版本）
**A. 事前超额保护（`repack_h5.py`，264 行）**
1. L184：先在内存里生成新 file_list 的完整 pickle 字节（P＝其长度），写入时就用这份字节。
2. `Gate.check`（L113–130）：每个 group 之前先 `dst.flush()`（L199），量 U，即 `used_bytes`（L104–110）：各目录项 `max(st_blocks×512, st_size 向上取整到 4 KiB)` 之和，加目录本身的 `st_blocks×512`。G＝`group_bound`（L133–136），即源 group 内全部 dataset 的 `get_storage_size()` 之和＋64 KiB。C＝64 MiB＋P＋8 KiB（L33、L185）。U＋G＋C 超过上限就抛 `OverrunStop`，该 group 不复制（L200）。
3. 复制根层 attrs 之前同样检查：`attrs_bound`（L139–140）＝各 attr 的 `get_storage_size()` 之和＋64 KiB（L192–193）。
4. 写 file_list 之前检查 U＋P＋8 KiB（L205–206，此时 C 不再计入），然后以 `'xb'` 写入第 1 步的字节，并 fsync。
5. 旧的「每 50 个 group 事后检查」已删除。每根输出 `gate_checks`、`max_used_bytes`（最大 U）、`max_check_bytes`（最大 U＋界＋C）、`final_used_bytes`、`limit_bytes`。不给上限时不做检查，也不额外 flush；这种情况下写法与 r1 相同（见第 3 节）。
6. `safe_out_dir`（L143–156）由 `repack_root()`（L169–171）自己调用，`main()` 也调用一次。它要求 `OUT_BASE` 是绝对路径，并按第 0 节的三条判断；对 ③ 的实现是输出 realpath 的父目录恰好等于 `OUT_BASE` 的 realpath。`repack_root` 的签名改为 `(root, keys, out_base, limit, table_ids)`；`main()` 的命令行不变（`job_repack.py:466` 走的是 `main()`）。

**B. 存储依赖白名单（`verify_repack.py`，380 行）**
7. 新文件每个顶层 key（L259–261）和 group 内每个成员（L284–287）都必须是 `HardLink`，否则失败，并且不再访问该对象。
8. `layout_problem`（L206–213）：原文件和新文件的每个 dataset 都必须是 contiguous 或 compact，且 `get_external_count()==0`。不满足就失败，并跳过该 dataset 的字节比较。
9. `creation_order_problem`（L216–220）：原文件的根组和每个 group 都不得启用 link 或 attribute creation order 跟踪。成员顺序没有纳入核对，理由是消费端按名取值：上游 `base_dataset.py:503`、`:511` 按键名和 dataset 名读取。

**C. file_list 字段**
10. `field_problem`（L134–151）：numpy 标量或数组只接受非结构化、kind 为 `biuf`、且 `dtype.metadata is None` 的；其余（结构化、`np.void`、带 metadata、object）报 unsupported。
11. L177–178：新 `h5_path` 必须是绝对路径；realpath 不符则另行报错。
12. L244–248：新 file_list 只读一次字节，SHA 和 `pickle.loads` 都基于这份字节，报告中的 SHA 也是它。新 `0.h5` 在核对开始前（L244）和结束后（L316）各算一次 SHA，不同即失败。原 file_list 本来就是「一次读、核 SHA、再 loads」。

**D. `--root` 自身校验**
13. `check_manifest_rows`（L223–236）检查本根清单行：
    - 恰为 4 个字段；
    - `artifact_sha256` 等于根表；
    - `h5_name=='0.h5'`；
    - 行数等于 `h_count`；
    - 键集合等于原 file_list 键集合，按集合比较，不只比个数。
    - 另外：**`--root` 通过不等于顺序已核**，必须与同一输入的 `--order-only` 同时通过。这句话也写进了输出的 `note` 字段和文件头说明。

**E. 内存**
14. 重放不一致（`verify_repack.py` L338–343）和身份比较不一致（`compare_manifest_identity.py` L31–36）都只保留前 20 个位置，其余只计数。

## 2. 测试（`tests/test_repack.py`，25 条，夹具全部合成）
- 环境：WSL Ubuntu 22.04.5，Python 3.10.12；apt 包 **numpy 1.21.5，h5py 3.6.0，`h5py.version.hdf5_version` 1.10.7**。
- 命令：`cd /mnt/d/Codex/2026-10-23/task-5/cl104_repack && python3 -B -m unittest -v tests/test_repack.py`。结果：`Ran 25 tests in 5.095s`，`OK`。
- 夹具新增 `two_large` 选项，只有测试 23 用：每个样本多一个 2,400 B 的 `large_block_2`。另新增 `occupancy()`，按同样的公式独立计算占用，不调用 `repack_h5`。
- 1–14、16、17 不变。第 17 条漂移统计与 r1 相同：max 40.50，median 15.67，P99 39.69 MiB。
- **15（按事前语义改写）：** 真实尺寸夹具 20 个样本，上限 65 MiB，略高于 C 本身。结果：在某个 group 之前抛 `OverrunStop`（`before group`）；新 0.h5 中已写入的 group 数在 1 到 19 之间；file_list 没有写；关闭后 `occupancy` 和纯 `st_blocks` 合计都 ≤ 上限。
- **18：** 真实尺寸 400 个样本，「预计占用」＝8 KiB（初始）＋attrs 界＋Σ(各 group 存储＋64 KiB)＋C，上限＝预计占用＋1 MiB。实测：
  - `gate_checks` 402；
  - `max_check_bytes` 152,578,901 ≤ 上限 178,915,388；
  - `final_used_bytes` 85,401,600 ≤ 上限，`max_used_bytes` 85,356,544。
  - 「预计占用」怎样算是我按第 2 条的界来定的。
- **19–25：**
  - 19：顶层 key 改成指向原文件的 `ExternalLink` → 失败。
  - 20：`obj_trajs` 改成 virtual dataset → 失败（`new layout 3 …`）。
  - 21：分别把字段换成结构化 `np.void` 和带 dtype metadata 的数组（用 `.view()` 附上 metadata，并断言确已附上）→ 都报 unsupported。
  - 22：本根一行的 `artifact_sha256` 被改 → 失败；一个 record_key 换成不存在的键（个数不变）→ 键集合不同，失败。
  - 23：每样本两个大 dataset，按 A1、B1、A2、B2 写入 → 只报 key B 的物理顺序问题。
  - 24：`h5_path` 换成能解析到同一文件的相对路径 → 报 not absolute。
  - 25：`../x`（即使把它放进 table_ids）被安全分量规则拒绝；不在根表中的 ID 被拒绝；`OUT_BASE` 下没有建任何东西。
- **以上「已验证」都基于 WSL 替身环境和合成夹具。** 服务器：h5py 3.16.0（`cl92_server_env_read/CL92_ENV_REPORT.md` 第 101 行，HDF5 库版本未读）；numpy 未取得版本值。版本不同，所以测试只验证了逻辑，没有覆盖服务器上的库版本，也没有覆盖服务器 HDF5 的分配行为。

## 3. 其他事实（只列事实）
- 我把 r2 第一版的「开始时无条件 `dst.flush()`」改成只在给了上限时才做。原因是，无条件 flush 时第 17 条漂移变成 41.11、16.90、40.30 MiB；改后回到 r1 的数值。
- 在 scratchpad 里另跑了一次（不是交付的测试）：400 个真实尺寸样本，上限 200 MiB，经事前检查重写后，`--order-only` 和 `--root` 都通过；小数据漂移 max 3.46、median 0.0013、P99 3.05 MiB，明显小于不 flush 时。原因我推测是每次 flush 都结束了当前的 small-data 块，这一点没有查证。这说明有没有上限，会影响新文件的布局。
- C 中 64 MiB 的元数据余量是 PROMPT 给定的值，本地没有测量过关闭文件时的实际增量。测试 18 中 `final_used_bytes` 与 `max_used_bytes` 只差 45,056 B（夹具数据，供参考）。
- 与 CL106 工具的接口（只读核对，未改它们）：`job_repack.py:466` 只调用 `repack_h5.main()`；它在 :401–402 读取的输出字段（`samples`、`src_h5_bytes`、`new_h5_bytes`、`new_h5_sha256`、`sha_check_s`、`sha_check_read_mb_s`、`copy_s`、`copy_write_mb_s`、`hdf5_version`）本版都保留。本版删掉了输出中的 `allocated_bytes`，换成了 gate 字段；该 job 不读这个字段。按第 2 条，传给 `--max-allocated-bytes` 的上限须不小于「实际写入＋各 group 余量（64 KiB×group 数）＋C（≥64 MiB）」，否则会在中途按设计停止。目录中另有一个 `tests/test_job_repack.py`，不是本次交付件，本次没有运行它。
- `used_bytes` 依赖 Linux 的 `st_blocks`。每个 group 之前都 flush，在真实规模（约 3.5 万个 group）下耗时多少没有测过。

## 4. 状态
交付完成，已停。没有在服务器上运行任何东西。

## 5. r3 修订（CL104r3，2026-11-06）
依据：`PROMPT_CL104r3_CL106r2_fix_local.md`（`460586f5…46b0`，本机复算一致）的 A 部分。只改了 `repack_h5.py`、`verify_repack.py`、`tests/test_repack.py`，没有动 CL106 的文件。修订前 r2 的 SHA：`repack_h5.py` `a099173c…`、`verify_repack.py` `84c8883a…`、`tests/test_repack.py` `725cb825…`、本报告 `fc616501…`。
- **A1 源形态预检**：`profile_root`（`repack_h5.py` L153–197）在 `repack_root` 中执行（L244–245）：位置在 SHA 核对之后、建 pickle 和建目录之前，打开原文件只读，把该根的全部 group 走一遍。不满足时抛 `ProfileStop`（L51），不创建任何输出。检查项：
  - 顶层链接都是硬链接；
  - 每个清单键都是 group，且没有 attrs；
  - 成员都是硬链接、都是 dataset，且没有 attrs；
  - 类型在白名单内（`supported_dtype`，L144，与核对工具同一份规则，代码各写一份）；
  - 变长字符串的每个元素 ≤ 4 KiB；
  - 所有 group 和 dataset 的 `hash(obj.id)` 互不重复。h5py 的这个 hash 取自文件号和对象地址；它在服务器 h5py 3.16（HDF5 1.14 用 token）上的行为本地没有验证。
  - 「根组只允许已有的 attrs」我理解为：根组可以带 attrs（照原样复制），不加额外限制。
- **A2 上界**：每个 group 的界＝存储之和＋按实际读取长度算的变长元素字节＋每个 dataset 4 KiB＋64 KiB，由预检算出（L196），复制时直接使用（L266）。
- **A3 起始检查**：建目录前先查 `C＋1 MiB ≤ 上限`（L250），不满足就抛 `OverrunStop`，什么都不创建。
- **A4 结束检查**：结果行带 `final_over_limit`（L284）。如果为 true，先打印该行，再抛 `OverrunStop`（`.result` 即该行），文件保留（L292–295）。
- **核对工具**：原文件那一侧也检查顶层（L254–259）和 group 成员（L288–292）必须是硬链接；不是就报问题，并跳过该对象。
- **夹具调整**（只为适应 A1）：
  - 共用夹具不再给 group 和 dataset 加 attrs（上游也不写这些）。根组 attrs 照旧。新增 `group_attr`、`shared_ds` 两个选项。
  - 测试 10：r3 的预检会拒绝变长整数源，所以改为手工写出新根，再交给核对工具，检验内容（`dataset vl: unsupported type`）不变。
  - 测试 15：上限从 65 MiB 改为 66 MiB，因为 65 MiB 已低于新的起始检查线 C＋1 MiB；检验内容不变。
  - 测试 18：「预计占用」按新的 group 界计算。
- **新增测试**：
  - 26：源 group 带 attr → `ProfileStop`，没有输出。
  - 27：两个 group 共享同一个 dataset 对象 → `ProfileStop`。
  - 28：上限 64 MiB，小于 C＋1 MiB → `OverrunStop`，没有建目录。
  - 29：原文件某个顶层 key 改成外部链接，并按新 SHA 重写根表和清单 → 核对失败，报 `original 0.h5 top-level … is a ExternalLink`。
- **结果**：WSL Ubuntu 22.04.5，Python 3.10.12，numpy 1.21.5，h5py 3.6.0，`hdf5_version` 1.10.7。`Ran 29 tests in 5.279s`，`OK`。均为合成夹具，不覆盖服务器库版本。
  - 测试 18：`gate_checks` 402，`max_check_bytes` 152,529,757，`final_used_bytes` 85,323,776，上限 190,387,278。
  - 测试 17 的小数据漂移变为 max 28.47、median 0.81、P99 27.65 MiB（r2 为 40.50、15.67、39.69 MiB）。无上限时写入路径没有变，预检只读原文件。变化来自夹具去掉了 group 和 dataset 的 attrs：其中 group attr 是变长字符串，存放在 HDF5 全局堆里，会改变小数据的分配。这是我的推断，没有单独查证。
- 状态：交付完成，已停。没有连接服务器。
- **追加（2026-11-06，r3 之后的一处修改）**：`repack_h5.py` 输出行增加两个字段。
  - `u_before_close`：最后一个 group 写完、关闭 `0.h5` 之前测得的 U。给了上限时，先 `dst.flush()` 再量，与 gate 的约定相同；不给上限时不 flush，以保持无上限路径的写法不变，这时测得的值不含尚未写回的元数据。
  - `u_after_close`：关闭并 fsync `0.h5` 之后、写 file_list 之前测得的 U。
  - WSL 重跑 29 条：`Ran 29 tests in 6.021s`，`OK`（numpy 1.21.5，h5py 3.6.0，HDF5 1.10.7），测试 17、18 的数值与上一版相同。
  - scratchpad 合成数据参考（不是交付的测试）：400 个真实尺寸样本、上限 200 MiB 时，`u_before_close`＝`u_after_close`＝85,278,720 B，`final_used_bytes` 85,323,776 B（多出的 45,056 B 是 41,707 B 的 file_list 按 4 KiB 取整）；不给上限时，两者都是 85,282,816 B。夹具上关闭阶段没有增加占用，真实数据的收尾增量仍以 CL106 试点实测为准。

## 6. r4 修订（CL104r4，2026-11-06）
依据：`PROMPT_CL104r4_CL106r3_fix_local.md`（`4add0797…5de0`，本机复算一致）的 A 部分。只改了 `repack_h5.py`、`tests/test_repack.py`，另按通用要求更新了本报告与 SHA 清单；`verify_repack.py` 和 CL106 的文件都没有动。
- **A1 预检新增两条**（`profile_root`，L158–217）：
  - 每个 dataset 的布局必须是 contiguous 或 compact，且外部存储数为 0（L197–202，与 `verify_repack.layout_problem` 同一规则，在写入前执行）；
  - 根组 attrs 不得是变长类型，存储合计不超过 64 KiB（L170–177）。
  - 不满足就抛 `ProfileStop`，不创建任何输出。
- **A2 上界**：每个变长元素另加 64 B 堆开销（`VLEN_HEAP_OVERHEAD`，L42）。group 界＝存储＋变长字节＋64 B×变长元素数＋4 KiB×dataset 数＋64 KiB（L210、L216）。`attrs_bound`（L220 起）同样加上 64 B×变长元素数；不过根组的变长 attr 已被 A1 拒绝，这一项实际为 0。
- **A3 文件头**：原第 14–15 行改写，如实说明这些界只在本预检形态内成立；关闭文件时写入的元数据和文件系统的舍入不在界内，由试点实测（`u_before_close`、`u_after_close`、`final_used_bytes`）。
- **夹具调整**（只为适应 A1）：共用夹具的根组不再带变长字符串 attr `note`（定长 S 和 float64 的两个 attr 保留），改为选项 `root_vlen_attr`，只有测试 31 使用；新增选项 `chunked`，只有测试 30 使用。测试 18 的「预计占用」加上每个变长元素 64 B。
- **新增测试**：
  - 30：源 dataset 为 chunked → `ProfileStop`（`layout 2, not contiguous or compact`），没有输出。
  - 31：根组有变长字符串 attr → `ProfileStop`，没有输出。
- **结果**：WSL Ubuntu 22.04.5，Python 3.10.12，numpy 1.21.5，h5py 3.6.0，`hdf5_version` 1.10.7。`Ran 31 tests in 6.607s`，`OK`。均为合成夹具，不覆盖服务器库版本。
  - 测试 18：`max_check_bytes` 152,529,821，`final_used_bytes` 85,323,776，上限 190,412,862。
  - 测试 17 的漂移变为 max 21.54、median 1.23、P99 20.53 MiB（r3 为 28.47、0.81、27.65 MiB）。无上限时的写入路径没有变；变化来自夹具去掉了存放在全局堆里的变长根 attr。这是推断，没有单独查证。
- 状态：交付完成，已停。没有连接服务器。

## 7. r4 之后的两处修改（2026-11-06）
- ① 预检（`repack_h5.py` L173–179）：根组 attrs 只接受非结构化的数值、bool 或定长字节（kind `biufS`，不含枚举和子数组）。变长（`O`）以及 kind `V`（复合、void）或其他类型都抛 `ProfileStop`。
- ② 关闭 `0.h5` 后、写 `file_list.pkl` 前的检查如果抛 `OverrunStop`，其 `result` 是一整行输出，含已量得的 `u_before_close`、`u_after_close`，`stopped_before` 为 `'file_list.pkl'`，`new_file_list_bytes` 为 null；这一行照常打印，文件保留。正常行和超过上限的行里 `stopped_before` 为 null（输出行由同一个 `make_row` 生成）。
- 测试：
  - 32：根组有含变长字符串字段的复合 attr → `ProfileStop`，没有输出。
  - 33：在本预检形态内，这一检查不会自然失败（C 已包含 P），所以用 `mock` 让它失败，验证 `result` 带关闭前后占用、打印的最后一行等于 `result`、`0.h5` 保留且没有 file_list。
- WSL（numpy 1.21.5，h5py 3.6.0，HDF5 1.10.7）：`Ran 33 tests in 6.460s`，`OK`；测试 17、18 的数值与 r4 相同。合成夹具，不覆盖服务器库版本。没有动 CL106 文件，没有连接服务器。
