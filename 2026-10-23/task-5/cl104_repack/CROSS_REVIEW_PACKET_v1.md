# Cross-family review packet v1 — "rewrite training H5 in training order"

You are an independent reviewer from a different model family. You did not write any of this. Please review the design and code below adversarially. Do NOT assume the authors are right.

## Context (facts, not conclusions)
- Project: AutoBot trajectory-prediction training on nuPlan (UniTraj codebase), single GPU, fixed config, 100 epochs, seed 20261006. Data: 20 "roots", each one HDF5 file `0.h5` (~24 GB, ~35k samples) plus `file_list.pkl` (dict: sample key -> info incl. `h5_path`). Each sample is one HDF5 group with 22 small uncompressed, unchunked datasets written by upstream `grp.create_dataset(key, data=value)`; ~684 KB per sample; 705,832 samples (~483 GB).
- Training order: roots read in order 0001..0020; per root the key order of `file_list.pkl` is shuffled once at dataset build (`np.random.seed(20261006)` then `np.random.shuffle` per root, upstream base_dataset.py line 528); roots concatenated; DataLoader `shuffle=False`, SequentialSampler, workers=2. So every epoch reads samples in the same fixed order (verified on the real run: indices 0..705,831 in order).
- Measured on the server: data disk is a spinning HDD (ROTA=1); sequential read 240.9 MB/s; random sample reads via the training path 22.6 samples/s (workers 0) and 29.8 samples/s (workers 2). In the real training epoch, 90.9% of step time was waiting for data; one epoch took ~5 h.
- Goal: rewrite each root's `0.h5` so that groups are physically stored in training order (same group names, same dataset names/dtypes/shapes/bytes), and rewrite `file_list.pkl` with identical key order where only `h5_path` changes. Expectation: epochs become sequential reads.
- The training run's own `sample_manifest.jsonl` (705,832 rows: root_id, artifact_sha256, h5_name, record_key, in training order) is used as the order source; an independent numpy replay of the shuffle is used as a cross-check.
- Space accounting: a ledger service tracks disk reservations per stage; the target stage has ~521 GB headroom for an expected ~483 GB. Reservation per root, one at a time, then commit; failure -> HELD.
- After rewriting and verification, the plan is to restart training from scratch (not resume) on the new files, and the first epoch's sample_manifest must equal the old one.
- Hard rules on the server: no sudo, never delete existing files, read-only on original data, one approved SSH per step.

## What to review (answer each; cite file + line)
1. Correctness of equivalence: can the rewritten data differ from the original in any way that changes what training sees (bytes, dtype, shape, string handling, attrs, key order, h5_path semantics, file_list fields)? Does `verify_repack.py` actually detect each such difference? Any check that can pass vacuously?
2. Order: is using the manifest as order source + numpy replay cross-check sound? Any way the replay could agree with the manifest yet training on the new files reads a different order?
3. Physical layout: will `Group.copy` in h5py actually place data contiguously in manifest order? Does the offset check prove sequential-read behavior, or could metadata (object headers, B-tree, heap) still be scattered so that reads remain random? Is the expected speed-up realistic?
4. Failure/safety: any path that could modify or delete original files, overwrite outputs, or leave the ledger inconsistent? Is the per-root reservation/overrun/HELD logic in the CL106 prompt sound?
5. Anything missing that would make this plan fail or mislead (performance, memory, HDF5 version differences: local tests used numpy 1.21.5/h5py 3.6.0/HDF5 1.10.7; server has h5py 3.16.0).
Classify each finding: [BLOCKER] would change results/corrupt data/give false pass; [MAJOR] likely failure or large time loss; [MINOR] other. Be specific; no generic advice.


---

## File: `REPORT_CL104.md` (SHA-256 7d804c370739416f224007715a410556afba6166711ffc2e2eaf5d7feafb417e)

```markdown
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

```


---

## File: `repack_h5.py` (SHA-256 8c08ba9d1523bb2e7928cb7335bdb7ca97453b71d653e1a2c951cfaac76bb0bb)

```python
#!/usr/bin/env python3
"""CL104 repack: rewrite each frozen root's 0.h5 with its groups in training order.

The order is read, never computed: the sample_manifest.jsonl the formal run formal-s20261006-main wrote (one canonical row
per dataset index: root_id, artifact_sha256, h5_name, record_key).  For every root the groups are copied in the order its
rows appear there.  Group names, dataset names, dtypes, shapes, bytes, layout and attrs come over unchanged (h5py
Group.copy, which is H5Ocopy).  file_list.pkl keeps its keys and key order; only h5_path changes.

Reads only the original files; writes only <out_base>/<root_id>/ (must not exist); fsyncs what it writes; deletes nothing.
Usage: repack_h5.py ROOTS_TABLE ROOTS_TABLE_SHA256 MANIFEST MANIFEST_SHA256 OUT_BASE [--root ROOT_ID ...]
Prints one JSON line per root and a final summary line.  Any problem raises."""
import argparse
import hashlib
import json
import os
import pickle
import sys
import time

import h5py

H5_NAME = '0.h5'
ROW_KEYS = ('root_id', 'artifact_sha256', 'h5_name', 'record_key')


class RepackError(RuntimeError):
    pass


def sha256_file(path):
    digest = hashlib.sha256()
    with open(path, 'rb') as fh:
        for block in iter(lambda: fh.read(1 << 22), b''):
            digest.update(block)
    return digest.hexdigest()


def read_checked(path, want, what):
    with open(path, 'rb') as fh:
        data = fh.read()
    got = hashlib.sha256(data).hexdigest()
    if got != want:
        raise RepackError('%s %s: SHA-256 %s, expected %s' % (what, path, got, want))
    return data


def load_roots(data):
    roots = json.loads(data.decode('utf-8'))['roots']
    for r in roots:
        for k in ('root_id', 'h5_dir', 'artifact_sha256', 'file_list_sha256', 'h_count'):
            if k not in r:
                raise RepackError('roots table row %r has no %s' % (r.get('root_id'), k))
    return roots


def manifest_order(data, roots):
    """root_id -> its record keys in manifest order.  A row that cannot locate a group stops the run."""
    by_id = {r['root_id']: r for r in roots}
    order = {r['root_id']: [] for r in roots}
    seen = set()
    for n, line in enumerate(data.decode('utf-8').splitlines(), 1):
        row = json.loads(line)
        if set(row) != set(ROW_KEYS):
            raise RepackError('manifest line %d has fields %s, need %s' % (n, sorted(row), list(ROW_KEYS)))
        root = by_id.get(row['root_id'])
        if root is None:
            raise RepackError('manifest line %d: root %s is not in the roots table' % (n, row['root_id']))
        if row['artifact_sha256'] != root['artifact_sha256'] or row['h5_name'] != H5_NAME:
            raise RepackError('manifest line %d: root %s names %s/%s, table has %s/%s' % (
                n, row['root_id'], row['h5_name'], row['artifact_sha256'], H5_NAME, root['artifact_sha256']))
        ident = (row['root_id'], row['record_key'])
        if ident in seen:
            raise RepackError('manifest line %d: root %s key %s repeats' % (n, row['root_id'], row['record_key']))
        seen.add(ident)
        order[row['root_id']].append(row['record_key'])
    for r in roots:
        if len(order[r['root_id']]) != r['h_count']:
            raise RepackError('root %s: manifest has %d rows, h_count %d' % (r['root_id'], len(order[r['root_id']]), r['h_count']))
    return order


def fsync_path(path):
    fd = os.open(path, os.O_RDONLY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def repack_root(root, keys, out_dir):
    rid = root['root_id']
    src_h5 = os.path.join(root['h5_dir'], H5_NAME)
    src_fl = os.path.join(root['h5_dir'], 'file_list.pkl')
    t0 = time.time()
    if sha256_file(src_h5) != root['artifact_sha256']:
        raise RepackError('root %s: %s SHA-256 differs from the roots table' % (rid, src_h5))
    t_hash = time.time() - t0
    file_list = pickle.loads(read_checked(src_fl, root['file_list_sha256'], 'root %s file_list.pkl' % rid))
    if set(file_list) != set(keys):
        raise RepackError('root %s: file_list.pkl keys and manifest keys differ (%d only in file_list, %d only in manifest)' % (
            rid, len(set(file_list) - set(keys)), len(set(keys) - set(file_list))))

    os.mkdir(out_dir)  # raises FileExistsError if it exists
    new_h5 = os.path.join(out_dir, H5_NAME)
    t1 = time.time()
    with h5py.File(src_h5, 'r') as src, h5py.File(new_h5, 'w') as dst:
        for key in keys:
            if key not in src:
                raise RepackError('root %s: key %s is not a group in %s' % (rid, key, src_h5))
            src.copy(src[key], dst, name=key)
    fsync_path(new_h5)
    t_copy = time.time() - t1

    new_list = {k: dict(v, h5_path=new_h5) for k, v in file_list.items()}
    new_fl = os.path.join(out_dir, 'file_list.pkl')
    with open(new_fl, 'xb') as fh:
        pickle.dump(new_list, fh)
        fh.flush()
        os.fsync(fh.fileno())
    fsync_path(out_dir)

    h5_bytes, src_bytes = os.path.getsize(new_h5), os.path.getsize(src_h5)
    mb = 1e6
    return {'root_id': rid, 'samples': len(keys), 'src_h5_bytes': src_bytes, 'new_h5_bytes': h5_bytes,
            'new_file_list_bytes': os.path.getsize(new_fl), 'sha_check_s': round(t_hash, 3),
            'sha_check_read_mb_s': round(src_bytes / mb / t_hash, 2) if t_hash else None,
            'copy_s': round(t_copy, 3), 'copy_write_mb_s': round(h5_bytes / mb / t_copy, 2) if t_copy else None,
            'new_h5': new_h5}


def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument('roots_table')
    p.add_argument('roots_table_sha256')
    p.add_argument('manifest')
    p.add_argument('manifest_sha256')
    p.add_argument('out_base')
    p.add_argument('--root', action='append', help='only these roots (default: all, in table order)')
    a = p.parse_args(argv)
    roots = load_roots(read_checked(a.roots_table, a.roots_table_sha256, 'roots table'))
    order = manifest_order(read_checked(a.manifest, a.manifest_sha256, 'manifest'), roots)
    if a.root:
        unknown = set(a.root) - {r['root_id'] for r in roots}
        if unknown:
            raise RepackError('unknown roots %s' % sorted(unknown))
        roots = [r for r in roots if r['root_id'] in a.root]
    if not os.path.isdir(a.out_base):
        raise RepackError('out_base %s is not an existing directory' % a.out_base)
    outs = {r['root_id']: os.path.join(a.out_base, r['root_id']) for r in roots}
    for rid, out in outs.items():
        if os.path.lexists(out):
            raise RepackError('root %s: output %s already exists' % (rid, out))
    start, total = time.time(), 0
    for r in roots:
        row = repack_root(r, order[r['root_id']], outs[r['root_id']])
        total += row['new_h5_bytes']
        print(json.dumps(row, sort_keys=True), flush=True)
    wall = time.time() - start
    print(json.dumps({'kind': 'summary', 'roots': len(roots), 'new_h5_bytes': total, 'wall_s': round(wall, 3)}), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main())

```


---

## File: `verify_repack.py` (SHA-256 2a9b9b87ea9b6baf05a30b3d5fdf6b463487c0cc4fe9f7fd07d0b733b62fca9a)

```python
#!/usr/bin/env python3
"""CL104 verify: check repacked roots against the originals.  Independent of repack_h5.py (shares no code with it).

(i)   order: np.random.seed(20261006), then for every root in roots-table order, as upstream base_dataset.py line 528 does,
      np.random.shuffle(list(file_list.items())) over the ORIGINAL file_list.pkl; the keys so produced, root after root, must
      equal the manifest row by row (20 roots: 705,832).
(ii)  new file_list.pkl: same keys in the same order as the original; every field equal except h5_path, which names the new 0.h5.
(iii) bytes: per root and key, the original and the new group hold the same dataset names; per dataset the HDF5 type, dtype,
      shape, layout, chunks, compression and SHA-256 of the bytes are equal; group and dataset attrs equal; no extra groups.
(iv)  physical order: in the new 0.h5 the data offset of each group (smallest dataset offset, h5py id.get_offset()) rises
      strictly in manifest order.  A group with no offset fails.
Usage: verify_repack.py ROOTS_TABLE ROOTS_TABLE_SHA256 MANIFEST MANIFEST_SHA256 NEW_BASE [--root ROOT_ID ...]
One JSON line per root, then the verdict line.  Exit 0 only if everything passed."""
import argparse
import hashlib
import json
import os
import pickle
import sys

import h5py
import numpy as np

SEED = 20261006
H5_NAME = '0.h5'
ROW_KEYS = ('root_id', 'artifact_sha256', 'h5_name', 'record_key')
MAX_LISTED = 20


def file_sha(path):
    digest = hashlib.sha256()
    with open(path, 'rb') as fh:
        for block in iter(lambda: fh.read(1 << 22), b''):
            digest.update(block)
    return digest.hexdigest()


def checked_bytes(path, want, what):
    with open(path, 'rb') as fh:
        data = fh.read()
    if hashlib.sha256(data).hexdigest() != want:
        raise SystemExit('%s %s: SHA-256 differs from %s' % (what, path, want))
    return data


def value_bytes(value):
    """Bytes of an array-like value; object (variable-length) elements are length-prefixed."""
    arr = np.asarray(value)
    if arr.dtype.kind != 'O':
        return np.ascontiguousarray(arr).tobytes()
    out = []
    for item in arr.ravel():
        b = item if isinstance(item, bytes) else str(item).encode('utf-8')
        out.append(len(b).to_bytes(8, 'little') + b)
    return b''.join(out)


def attrs_view(obj):
    view = {}
    for name in obj.attrs:
        arr = np.asarray(obj.attrs[name])
        view[name] = (str(arr.dtype), arr.shape, hashlib.sha256(value_bytes(arr)).hexdigest())
    return view


def dataset_view(ds):
    plist = ds.id.get_create_plist()
    if ds.shape is None:  # h5py.Empty
        digest = 'empty'
    else:
        digest = hashlib.sha256(value_bytes(ds[()])).hexdigest()
    return {'dtype': str(ds.dtype), 'shape': ds.shape, 'layout': plist.get_layout(), 'chunks': ds.chunks,
            'compression': ds.compression, 'sha256': digest, 'attrs': attrs_view(ds)}


def fields_equal(a, b):
    if isinstance(a, np.ndarray) or isinstance(b, np.ndarray):
        a, b = np.asarray(a), np.asarray(b)
        return a.dtype == b.dtype and a.shape == b.shape and value_bytes(a) == value_bytes(b)
    return type(a) is type(b) and a == b


def check_root(root, keys, new_dir, old_list):
    rid, problems = root['root_id'], []
    add = problems.append
    old_h5 = os.path.join(root['h5_dir'], H5_NAME)
    new_h5, new_fl = os.path.join(new_dir, H5_NAME), os.path.join(new_dir, 'file_list.pkl')

    with open(new_fl, 'rb') as fh:
        new_list = pickle.load(fh)
    if list(new_list) != list(old_list):
        add('file_list: key order or key set differs from the original')
    if len(new_list) != len(old_list) or len(new_list) != len(keys):
        add('file_list: %d samples new, %d original, %d in manifest' % (len(new_list), len(old_list), len(keys)))
    for k, old in old_list.items():
        new = new_list.get(k)
        if new is None:
            continue
        if list(new) != list(old):
            add('file_list key %s: fields %s, original %s' % (k, list(new), list(old)))
        if new.get('h5_path') != new_h5:
            add('file_list key %s: h5_path %r, expected %r' % (k, new.get('h5_path'), new_h5))
        for f in old:
            if f != 'h5_path' and (f not in new or not fields_equal(old[f], new[f])):
                add('file_list key %s: field %s differs' % (k, f))

    last = None
    with h5py.File(old_h5, 'r') as old_f, h5py.File(new_h5, 'r') as new_f:
        extra = set(new_f.keys()) - set(keys)
        if extra:
            add('new 0.h5 holds %d groups not in the manifest, e.g. %s' % (len(extra), sorted(extra)[0]))
        for key in keys:
            if key not in new_f:
                add('key %s: group missing in new 0.h5' % key)
                continue
            og, ng = old_f[key], new_f[key]
            if attrs_view(og) != attrs_view(ng):
                add('key %s: group attrs differ' % key)
            if set(og.keys()) != set(ng.keys()):
                add('key %s: dataset names differ: original %s, new %s' % (key, sorted(og.keys()), sorted(ng.keys())))
            offsets = []
            for name in sorted(set(og.keys()) & set(ng.keys())):
                od, nd = og[name], ng[name]
                if not isinstance(od, h5py.Dataset) or not isinstance(nd, h5py.Dataset):
                    add('key %s dataset %s: not a dataset' % (key, name))
                    continue
                if not od.id.get_type().equal(nd.id.get_type()):
                    add('key %s dataset %s: HDF5 type differs' % (key, name))
                ov, nv = dataset_view(od), dataset_view(nd)
                for field in ov:
                    if ov[field] != nv[field]:
                        add('key %s dataset %s: %s differs (%r vs %r)' % (key, name, field, ov[field], nv[field]))
                if nd.chunks is not None or nd.compression is not None:
                    add('key %s dataset %s: new dataset is chunked or compressed' % (key, name))
                off = nd.id.get_offset()
                if off is not None:
                    offsets.append(off)
            if not offsets:
                add('key %s: no data offset in new 0.h5; physical order cannot be checked' % key)
                continue
            if last is not None and min(offsets) <= last:
                add('physical order: key %s starts at offset %d, not after the previous group (%d)' % (key, min(offsets), last))
            last = min(offsets)

    row = {'root_id': rid, 'samples': len(keys), 'old_file_list_sha256': root['file_list_sha256'],
           'new_file_list_sha256': file_sha(new_fl), 'new_h5_sha256': file_sha(new_h5),
           'passed': not problems, 'problem_count': len(problems), 'problems': problems[:MAX_LISTED]}
    return row


def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument('roots_table')
    p.add_argument('roots_table_sha256')
    p.add_argument('manifest')
    p.add_argument('manifest_sha256')
    p.add_argument('new_base')
    p.add_argument('--root', action='append', help='byte checks only for these roots; the order replay always covers all')
    a = p.parse_args(argv)
    table = json.loads(checked_bytes(a.roots_table, a.roots_table_sha256, 'roots table').decode('utf-8'))
    roots = table['roots']
    rows = [json.loads(line) for line in checked_bytes(a.manifest, a.manifest_sha256, 'manifest').decode('utf-8').splitlines()]
    manifest = [tuple(r.get(k) for k in ROW_KEYS) for r in rows]

    old_lists = {}
    for r in roots:
        old_h5 = os.path.join(r['h5_dir'], H5_NAME)
        if file_sha(old_h5) != r['artifact_sha256']:
            raise SystemExit('root %s: original %s SHA-256 differs from the roots table' % (r['root_id'], old_h5))
        old_lists[r['root_id']] = pickle.loads(checked_bytes(os.path.join(r['h5_dir'], 'file_list.pkl'), r['file_list_sha256'],
                                                             'root %s original file_list.pkl' % r['root_id']))

    np.random.seed(SEED)
    replay = []
    for r in roots:
        data_list = list(old_lists[r['root_id']].items())
        np.random.shuffle(data_list)
        replay.extend((r['root_id'], r['artifact_sha256'], H5_NAME, k) for k, _v in data_list)
    mismatched = [i for i in range(min(len(replay), len(manifest))) if replay[i] != manifest[i]]
    order_ok = len(replay) == len(manifest) and not mismatched
    expected_n = table.get('n', sum(r['h_count'] for r in roots))
    order_row = {'kind': 'order_replay', 'seed': SEED, 'replay_rows': len(replay), 'manifest_rows': len(manifest),
                 'expected_rows': expected_n, 'mismatched_rows': len(mismatched), 'first_mismatches': mismatched[:MAX_LISTED],
                 'passed': order_ok and len(manifest) == expected_n}
    print(json.dumps(order_row, sort_keys=True), flush=True)

    keys = {r['root_id']: [] for r in roots}
    for row in manifest:
        if row[0] in keys:
            keys[row[0]].append(row[3])
    selected = [r for r in roots if not a.root or r['root_id'] in a.root]
    if a.root and len(selected) != len(set(a.root)):
        raise SystemExit('unknown roots in --root')
    passed = order_row['passed']
    for r in selected:
        row = check_root(r, keys[r['root_id']], os.path.join(a.new_base, r['root_id']), old_lists[r['root_id']])
        passed = passed and row['passed']
        print(json.dumps(row, sort_keys=True), flush=True)
    print(json.dumps({'kind': 'verdict', 'roots_checked': len(selected), 'passed': passed}), flush=True)
    return 0 if passed else 1


if __name__ == '__main__':
    sys.exit(main())

```


---

## File: `PROMPT_CL106_repack_job_local.md` (SHA-256 29f9b818bbe3c83b0ef5c8ad26a56328dc57b16755748a33a67a5e0ec0ae3dc6)

```markdown
# CL106：重排作业（账本预占 → 逐根重写 → 结算 → 全量核对），本地开发

依据：用户 2026-11-06 11:57 裁定（`plan_2026-10-31_first_training\RULINGS_2026-11-06_1157_repack.md`）；CL104 交付（`cl104_repack\FINAL_SHA_CL104.txt`，报告 `7d804c37…`）；账本恢复回报 `cl102_postrun\LEDGER_RESTART_REPORT_attempt_01.md`（`autobot_h5` 上限 1,100,000,000,000，已提交 573,636,825,088，已预占 1,073,741,824，固定开销 4,294,967,296；服务 PID 2830719）。

## 0. 工作要求（必须遵守）
1. 只建第 5 节列出的文件。不改 `repack_h5.py`、`verify_repack.py`、rev10、账本服务端代码或任何已有文件。
2. 代码短而直接；出错就抛出，写清哪个根、哪一步。
3. 不确定就停，写出证据（文件＋行号），不自选方案。报告里凡写「已验证」，注明真实环境还是替身。
4. 不连接服务器，不读真实数据。交付后停止。

## 1. 第一步：先查清 `autobot_h5` 的账本协议（只写报告第 1 节，查清后再写代码）
**注意：rev10 的 `entry_ledger.py` 不能用**——它只允许 `autobot_training` 一个阶段（该文件第 8 行「no way to name another stage」）。要找的是当初 H5 生产（串行驱动 v4.x，见 cl63／cl75／cl83／cl88_1 相关目录）在 `autobot_h5` 阶段预占与结算所用的客户端和约定。逐条写文件＋行号：
1. 客户端代码在哪、能否不加修改直接导入使用。
2. `reserve` 的参数：`task_id` 命名规则、`component` 取值、`output_root` 是否有路径前缀限制（含服务端配置 `123d9714…`／账本 `0ac22a28…` 中的检查）。
3. `commit` 的参数：`actual_allocated_bytes` 由谁计量（客户端报还是服务端按 `st_blocks×512` 量）、`artifact_path` 与 `sha256` 填什么。
4. 实际超过预占时服务端怎么处理；失败转 HELD 的调用方式。
5. 预占是否绑定发起进程（worker 身份、引用扫描）；如绑定，重写必须在同一进程内完成（以模块导入方式调用 `repack_h5`，不另起子进程）。
- 任何一项查不清，或客户端必须修改才能用：停下报告，不写代码。

## 2. 作业 `job_repack.py` 的行为（第 1 节全部查清后）
**2.1 预检（只读，不满足任一条就不写任何字节，终态 `stopped_precheck`）**
- 先 `nvidia-smi`；核对账本服务可应答 `status`。
- 读出 20 个原 `0.h5` 与 `file_list.pkl` 的实际占用（`st_blocks×512`），核对其 SHA 与冻结根表一致；核对 `sample_manifest.jsonl` 的 SHA 等于 `a5a28b88…`（完整值见 CL104 报告）。
- 额度：令 E＝Σ(原 `0.h5`＋原 `file_list.pkl` 的占用)，M＝单根余量（取最大根占用的 2%，向上取整到 MiB，再加 256 MiB）。要求 已提交＋已预占＋固定开销＋E＋M ≤ 上限。
- 磁盘：free − inflight − (E＋M) ≥ 4×10¹²。
- 输出目录 `P/data/h5_trainorder/` 下 20 个根目录都不存在。

**2.2 逐根（按冻结根表顺序 0001→0020，同一时刻只有一个预占）**
1. 预占：`autobot_h5`，字节＝该根原占用＋M，`output_root`＝该根新目录。
2. 重写：在本进程内调用 `repack_h5` 处理这一个根。
3. 量实际占用（`st_blocks×512`，含目录项）。超过预占 → 不结算，按第 1 节第 4 条转 HELD，作业停止（`stopped_overrun`）。
4. 结算 COMMITTED（按第 1 节第 3 条填参数）。重写失败或任何异常 → 转 HELD，作业停止（`stopped_root_failed`），不处理后续根。
5. 写进度行：根名、预占、实际、用时、MB/s、累计。
- COMMITTED 只表示空间已入账，**不表示数据已被接受**；报告与终态措辞照此写。

**2.3 全量核对（20 根都结算后）**
- 调用 `verify_repack.py`（照 CL104 的命令行用法，不修改），结果写入新文件。
- 不通过：新文件全部保留、不删除，终态 `verify_failed`；通过：终态 `completed_verified`（仍需用户签冻结等价登记才算接受）。

**2.4 其他**
- 脱离 SSH 的作业，模式同 T8／CL99（启动 runner、状态 runner、作业目录与终态文件）。不占 GPU（`CUDA_VISIBLE_DEVICES` 为空），不需要等卡。
- 检查时限：整体 86,400 s，只是检查时限，到时停止启动新步骤，不终止正在运行的步骤。
- 不发信号、不清理、不删除任何文件。

## 3. 预计时长（写进申请，标「推断」）
重写约等于一个 epoch 的随机读（参考 16,519 s）加同盘顺序写；全量核对需再读新旧两份，其中一侧为随机读。合计约 12–15 小时。

## 4. 测试（只写这 5 条，合成夹具与替身账本）
1. 预检额度不足 → 不预占、不写任何文件。
2. 两个根正常 → 两次预占、两次 COMMITTED，顺序正确，同一时刻只有一个预占。
3. 第 2 个根重写抛错 → 该根转 HELD，作业停止，不处理后续根。
4. 实际占用超过预占 → 不结算、转 HELD、作业停止。
5. 全量核对不通过 → 新文件保留，终态 `verify_failed`。

## 5. 交付文件（目录 `cl104_repack\`）
`job_repack.py`、`run_repack_start.py`、`run_repack_status.py`、`tests\test_job_repack.py`、`REPACK_EXECUTION_REQUEST.md`（批准行、stdin SHA、读写清单、退出码、预计时长）、`REPORT_CL106.md`（第 1 节协议事实，≤120 行）、`FINAL_SHA_CL106.txt`。

```
