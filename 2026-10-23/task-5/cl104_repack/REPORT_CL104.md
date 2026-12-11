# CL104 报告：按训练顺序重写 H5 的工具（本地开发）

PROMPT：`cl104_repack/PROMPT_CL104_repack_local.md`，SHA-256 `51078a8e…cbedd`（本机复算一致）。
第 2 节按审查方对上一版报告（`a2d455e2…`）的裁定修改：顺序只读正式运行清单；核对改为 numpy 重放 + 键序核对；测试 1 改为「写入顺序＝清单顺序」；测试在 WSL 跑。
本次未连接服务器，未读真实数据。交付文件见第 4 节。

## 引用文件（本机 SHA-256）
| 简称 | 路径（相对 `task-5\`） | SHA-256 |
|---|---|---|
| BD | `readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py` | `c190bd89…9701d3` |
| TE | `cl98_server_test_d0_tools/cl99_formal/rev10/src/train_entry.py` | `4cb72ba6…ed3329` |
| ED | `cl98_server_test_d0_tools/cl99_formal/rev10/src/entry_determinism.py` | `62a54dc1…0ca5e` |
| ES | `cl98_server_test_d0_tools/cl99_formal/rev10/src/entry_samples.py` | `24295974…f5452` |
| RT | `cl98_server_test_d0_tools/tpack_t8r2/T8_ROOTS_FINAL.json` | `8b6c1a8a…0f67` |
| EV | `cl98_server_test_d0_tools/cl99_formal/evidence/formal_status/read_05/attempt_01/files/7fb101e39cadbad0_run_events.jsonl` | `441352f5…44ae6fc` |
| EX | 同目录 `af64e13a7e01d0ee_exposure_rank0.jsonl` | `6511630d…e8db9` |
| RL | 同目录 `394a466ee9934059_RUN_LINEAGE.jsonl` | `bf6a46ae…f1d6` |

## 1. 训练顺序结构（结论 A，与上一版相同）
- 种子：TE:665 → ED:81–86（`random`、`np.random.seed`、`torch.manual_seed`、`pl.seed_everything`），seed 20261006（EV 第 1 行）。TE:673 先建模型，TE:674 再建数据。
- 多根：BD:46 按 `train_data_path` 列表顺序循环，列表由 TE:316 按 RT 的 20 行顺序生成。每根走 BD:53 或 BD:57 的 `get_data_list`：BD:527 取 `file_list.pkl` 的 dict 键序，BD:528 `np.random.shuffle`，BD:532 切片（`max_data_num` null，取全部）。
- 拼接：BD:98 `dict.update`，BD:108 `data_loaded_keys = list(keys)`，所以是**依次拼接**。EV 第 3 行有 705,832 个样本＝20 根 `h_count` 之和，说明各根之间没有重复键。取样在 BD:503 按下标取键。
- 采样器：TE:332–337 用 `shuffle=train_shuffle`，未传 sampler 或 in_order。正式运行（EV 第 7 行，真实环境）为 `SequentialSampler`、batch 128、workers 2、未用分布式采样。EX（真实环境）中 epoch 1 的 5,515 步拼起来正好是 0…705,831，epoch 2 也从 0 起按顺序取。
- workers=2（本机 torch 2.8.0 源码，不是服务器的 2.11.0）：整批下标轮流派给两个 worker（`dataloader.py:1255`、`:1527`），按批序返回（`:261` `in_order=True`）。样本顺序不变。
- 乱序轨迹（EV 第 2 行，真实环境）：20 次调用都来自 BD:528，长度与 RT 的 `h_count` 逐项相同；seeding 之后与建数据之前的 numpy 状态 SHA 都是 `6bf926f1…48c9`。本机 numpy 2.0.2 下只调 `np.random.seed(20261006)` 也得到同一 SHA。
- **结论 A「按根依次」。**

## 2. 实现（按裁定）
### 2.1 顺序来源：正式运行清单
- 路径：`/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL99_formal/formal-s20261006-main/runs/bdd7bd7001924031be56297455f9bca2/sample_manifest.jsonl`。依据如下：
  - `output_dir` 见申请 v2（`cl99_formal/FORMAL_RUN_APPLICATION_v2.md` 第 113 行）；
  - run 目录见 read_05 的 `FILE_NAME_MAP.json`；
  - run_id 见 RL 第 1 行；
  - 写入点是 TE:767 `files.write_new(os.path.join(run_dir, 'sample_manifest.jsonl'), manifest)`。
- SHA：`a5a28b884f8a0f97400a5a8ba7b73926266db347093617377c12929bf2772430`。read_05 有两处记录，且两处一致：EV 第 3 行 `dataset_built.manifest_sha256`、RL 第 1 行 `run_start.manifest_sha256`（read_02–04 也一样）。这两处都是入口对它写入的字节所算的 SHA（TE:677–678），**服务器上这个文件本身的 SHA 本地没有读数**。所以两个工具都把该 SHA 作为参数传入，读前核对，不符即停。估算大小 142,838,099 B（`cl99_formal/BUDGET_FORMAL_v1.md` 第 18 行，为预算估值，不是实测）。
- 定位字段：每行恰好是 `root_id, artifact_sha256, h5_name, record_key`（ES:13、ES:24–30）。`root_id` 通过根表对应到 `h5_dir`；`record_key` 就是 group 名（ES 文件头注释：BD:108/503 的键＝BD:138 的 group 名）。字段够用，不需要停。

### 2.2 `repack_h5.py`（164 行）
- 参数：`ROOTS_TABLE ROOTS_TABLE_SHA256 MANIFEST MANIFEST_SHA256 OUT_BASE [--root ID ...]`。根表与清单都先核对 SHA，不符即停。
- 清单逐行核对：字段恰为 4 个；根在根表中；`artifact_sha256`、`h5_name=0.h5` 与根表一致；键不重复；每根行数等于 `h_count`。
- 写入前检查：`OUT_BASE` 必须已存在；所有 `<OUT_BASE>/<root_id>` 都不能存在，任何一个存在就一个文件都不写。
- 每根的处理：
  - 先按根表核对原 `0.h5` 与 `file_list.pkl` 的 SHA；原 file_list 的键集合须与清单中该根的键相同。
  - 用 `os.mkdir` 建目录，若已存在即停。
  - 打开原文件（`'r'`）与新文件（`'w'`），按清单顺序 `src.copy(src[key], dst, name=key)`（H5Ocopy）复制，名称、类型、shape、字节、布局、attrs 原样带过来。写完对文件 fsync。
- 新 `file_list.pkl`：`{k: dict(v, h5_path=<新 0.h5>) for k, v in 原.items()}`，键序与字段顺序都不变；以 `'xb'` 写入、默认协议（与 BD:88–89 相同）、fsync，再 fsync 目录。不删除、不改名任何文件。
- 输出：每根一行 JSON，记原/新 `0.h5` 字节数、新 file_list 字节数、SHA 核对用时与读 MB/s（顺序读）、复制用时与写 MB/s（新文件字节数÷复制用时；复制期间同时随机读原文件）；最后一行汇总。

### 2.3 `verify_repack.py`（204 行，不导入 `repack_h5`）
- 先核对根表、清单的 SHA，以及每根原 `0.h5`、原 `file_list.pkl` 的 SHA。
- (i) 顺序：`np.random.seed(20261006)` 后，按根表顺序对每根原 file_list 执行 `np.random.shuffle(list(d.items()))`（同 BD:527–528）。得到的序列与清单逐行比较 4 个字段，并核行数＝根表 `n`（705,832）。用 `--root` 时，重放仍覆盖全部 20 根。
- (ii) 新 file_list：键列表与原文件相同（含顺序）；每键字段名及顺序相同；`h5_path` 指向新 `0.h5`；其余字段相等（数组须 dtype、shape、字节都相同）；样本数相等。
- 字节：每键核对以下各项：
  - 新文件 group 存在、无多余 group；dataset 名集合相同；group attrs 相同。
  - 每个 dataset：HDF5 类型 `H5Tequal`；dtype、shape、layout、chunks、compression 相同；`ds[()]` 字节的 SHA-256 相同（变长字符串按长度前缀拼接）；attrs 相同。
  - 新 dataset 不得分块或压缩。
- 物理顺序：按清单顺序，取各 group 内 dataset 的最小 `id.get_offset()`，须严格递增；拿不到偏移的 group 直接判失败。
- 输出：顺序重放一行；每根一行（样本数、新旧 file_list SHA、新 0.h5 SHA、passed、问题数及前 20 条）；最后一行总判定。有任何不等就判失败，不跳过；退出码 0 表示通过，1 表示失败。

## 3. 测试（8 条，`tests/test_repack.py`，夹具全部合成）
- 夹具：两个小根（7 个、5 个样本），按上游方式 `create_group` + `create_dataset(key, data=value)`，字符串为 `np.bytes_`；另加一个变长字符串 dataset 和 group/dataset attrs。夹具清单按种子重放生成，以代替正式运行清单。
- 环境：WSL Ubuntu 22.04.5，Python 3.10.12。依赖由用户以 `sudo apt install python3-numpy python3-h5py` 安装（原裁定的 `python3 -m pip install --user numpy h5py` 因 WSL 无 pip 失败，rc 1）。
- 实际版本：**numpy 1.21.5，h5py 3.6.0，HDF5 1.10.7**。
- 命令：`cd /mnt/d/Codex/2026-10-23/task-5/cl104_repack && python3 -B -m unittest -v tests/test_repack.py`。
- 结果：`Ran 8 tests in 0.471s`，`OK`，rc 0。
- 1 写入顺序＝清单顺序（按 offset 排序的 group 名＝清单该根键序，且与创建顺序不同）；2 全部 dataset 字节与类型相等（含 `S` 与变长字符串），verify 通过；3 file_list 键序相同，只有 h5_path 变；4 改一个字节 → verify 失败（sha256）；5 少一个 group → 失败；6 按反序清单重写 → 只有物理顺序检查失败，顺序重放仍通过；7 输出目录已存在 → 拒绝，且不写任何文件；8 原 `0.h5` 的 SHA 与根表不符 → 拒绝，不建目录。
- **以上「已验证」都是在 WSL 替身环境和合成夹具上跑的，不是服务器环境。** 服务器训练环境的版本：h5py 3.16.0（`cl92_server_env_read/CL92_ENV_REPORT.md` 第 101 行，HDF5 库版本未读）；numpy 未取得版本值（同上第 100 行，有线索 2.2.6，但按 `RULINGS_2026-10-31_1320_p3_four_items.md` 第 7 行裁定不采纳）。两者都与 WSL 不同，因此**测试只验证了逻辑，没有覆盖服务器上的库版本**。与版本有关、未覆盖的点：
  - 服务器 numpy 上旧式 `np.random.shuffle` 对 list 的重放结果。不过 1.4 中的状态 SHA 与本机 numpy 2.0.2 一致，可作旁证。
  - h5py 3.16 / 服务器 HDF5 的 `copy`、`get_offset` 行为。

## 4. 交付文件（`cl104_repack\`）
`repack_h5.py`、`verify_repack.py`、`tests/test_repack.py`、`REPORT_CL104.md`、`FINAL_SHA_CL104.txt`（前三个文件的 SHA 见后者；本报告自身的 SHA 在回复中给出）。

## 5. 估算（只列事实与依据）
- **原数据量**：
  - 16 个根有实测大小，合计 394,681,702,351 B；来源是 CSHA 读数 `tpack_cshar1/evidence/csha_status/read_01/attempt_01/files/1ae8dbcca428bc1b_results.jsonl`（`459ad071…`）的 `stat_after.size`，这 16 个根的 SHA 都与 RT 相符。
  - 0001、0006-r2、0007、0008 四个根在该文件中没有，按前 16 根的平均每样本字节数（684,253 B × 129,025 个样本）估为约 88.3 GB。
  - **20 根合计约 483.0 GB（约 450 GiB），新数据大小与此相当（未实测）。**
- **可用空间**：`/mnt/disk1` 可用 6.6T（2026-11-06 11:41 的 `df -h`，`IO_DIAG_FETCH_REPORT_02.md` 第 3 节）。
- **重写用时**：
  - (a) 读前 SHA 核对是顺序读。CSHA 16 根平均 186.1 MB/s，按此约 2,600 s；按 240.89 MB/s（I/O 诊断）约 2,000 s。
  - (b) 复制是按训练顺序的随机读，预计约等于一个 epoch 的读取时间，16,519 s（PROMPT §5 给出的数值，我未独立复核）；I/O 诊断中 workers 0 为 22.6 样本/s，相当于约 31,200 s 读完 705,832 个样本，比这个数更慢。
  - (c) 写入是顺序写，但写速本地无读数；而且与读在同一块机械盘（sda，ROTA 1）上互相争用。
- **核对用时**：再次核对原文件 SHA（约 2,600 s）；对新文件做两次 SHA（约 2,600 s）；逐 dataset 比较时新文件顺序读、原文件随机读（约一个 epoch）。
- **服务器运行所需**：
  - 新目录 `/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/<根名>/`，由工具逐根新建；`OUT_BASE` 须事先存在。
  - 空间约 483 GB 加上 20 个 file_list。
  - 用时上限：建议重写与核对各按 (a)+(b)+(c) 的保守值计，但本地给不出可靠数字，须裁定。
  - 正式训练若要读新根，rev10 的 TE:277–289 要求 `cache_path/<dataset_name>/<phase>` 等于 `h5_dir`。按建议目录应为 `cache_path=/mnt/disk1/thsxw/unitraj_av2_v1/data`、`train_data_path=…/<根名>/h5_trainorder`；另外 ES:70–89 会按冻结根记录核对 SHA，因此新根需要新的冻结等价登记。这两项不在本工具内。
  - 账本预占与结算不在本工具内。

## 6. 状态
交付完成，已停。服务器运行未批准、未执行。
