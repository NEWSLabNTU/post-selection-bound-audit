# Cross-family review packet v2 — CL104r1 (rewrite + verify tools, revised after your first review)

You reviewed v1 of these tools earlier; your full previous review is included below. The tools were revised. Review adversarially again. Do NOT assume the authors are right, and do not assume a previous finding was fixed just because the report says so — check the code.

## Context changes since v1 (facts)
- Order source and replay are unchanged in concept. Manifest identity for training restart will be compared on (root_id, h5_name, record_key) only; artifact_sha256 old->new is reported as a mapping (new `compare_manifest_identity.py`).
- Physical-order rule was changed twice. A strict interval rule over ALL datasets failed on realistic data because HDF5 (default small-data block size 2048 B) pools small datasets of many samples into shared blocks; measured drift of small data from its sample's large data grew with sample count (3.7–40 MiB in synthetic tests). Current rule: datasets with storage >= 2048 B ("large") must satisfy a strict per-sample interval order; small datasets are only measured and reported. Real speed-up will be judged by a pilot throughput measurement on one real root through the real training data path, after cache eviction.
- The rewrite tool will be called in-process by a job that reserves ledger space per root; the ledger server rejects any commit/hold whose actual allocated bytes exceed the reservation, so `repack_h5.py` must stop writing before exceeding `--max-allocated-bytes` (job will pass reservation minus 256 MiB; check every 50 groups).
- Real data per sample: 22 datasets, ~684 KB total; ~96% in two float32 arrays (map_polylines [256,20,29], obj_trajs [15,21,39]); the rest are small arrays/scalars/strings. ~35k samples per root, 20 roots.

## What to review (cite file + line; classify [BLOCKER]/[MAJOR]/[MINOR])
1. For each finding in your previous review: is it actually fixed in the code? If only partly, say what remains.
2. New defects introduced by the revision (including the large/small physical-order rule, `--order-only`/`--root` split, overrun guard, exclusive creation, type whitelist, file_list field comparison, h5_path realpath binding, root attrs, top-level object set, compare_manifest_identity.py).
3. Can the overrun guard still let allocated bytes exceed the limit passed in (between checks, at file close, file_list.pkl write, directory entries)? Is a 256 MiB margin with checks every 50 groups (~34 MB per interval) sufficient?
4. Any remaining path to a false PASS of verification, or to modifying/deleting original files.
Be specific; no generic advice.


---

## File: `REPORT_CL104r1.md` (SHA-256 b37dec98d0f27fe3b9b710951bc4549fe9d8a8392037abd1abfa0dd702799e07)

```markdown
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

```


---

## File: `repack_h5.py` (SHA-256 e77414ae38a0f5b9458eb00e9c516d8c8d742103547dde54f212a9574c8831ad)

```python
#!/usr/bin/env python3
"""CL104 repack: rewrite each frozen root's 0.h5 with its groups in training order.

The order is read, never computed: the sample_manifest.jsonl the formal run formal-s20261006-main wrote (one canonical row
per dataset index: root_id, artifact_sha256, h5_name, record_key).  For every root the groups are copied in the order its
rows appear there.  Group names, dataset names, dtypes, shapes, bytes, layout and attrs come over unchanged (h5py
Group.copy, which is H5Ocopy); the file root group attrs are copied with their exact HDF5 type.  file_list.pkl keeps
its keys and key order; only h5_path changes.

Reads only the original files; writes only <out_base>/<root_id>/ (must not exist; out_base absolute); the new 0.h5 is
created exclusively ('w-'); fsyncs what it writes and the parent of each new root directory; deletes nothing.
--max-allocated-bytes N: every 50 groups and at the end the new root directory's st_blocks x 512 (entries and the
directory itself) is measured; above N, OverrunStop is raised and what was written stays as it is.
Usage: repack_h5.py ROOTS_TABLE ROOTS_TABLE_SHA256 MANIFEST MANIFEST_SHA256 OUT_BASE [--root ROOT_ID ...] [--max-allocated-bytes N]
Prints one JSON line per root and a final summary line.  Any problem raises."""
import argparse
import hashlib
import json
import os
import pickle
import sys
import time

import h5py
import numpy as np

H5_NAME = '0.h5'
ROW_KEYS = ('root_id', 'artifact_sha256', 'h5_name', 'record_key')
OVERRUN_EVERY = 50


class RepackError(RuntimeError):
    pass


class OverrunStop(RepackError):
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


def allocated_bytes(out_dir):
    """st_blocks x 512 of the root directory itself and every entry in it."""
    total = os.lstat(out_dir).st_blocks * 512
    for name in os.listdir(out_dir):
        total += os.lstat(os.path.join(out_dir, name)).st_blocks * 512
    return total


def check_overrun(rid, out_dir, limit, where):
    if limit is not None:
        used = allocated_bytes(out_dir)
        if used > limit:
            raise OverrunStop('root %s: %s allocates %d B after %s, limit %d B; written content kept' % (rid, out_dir, used, where, limit))


def copy_root_attrs(src, dst):
    """File root group attrs with their exact HDF5 type and dataspace, raw values read and written as stored."""
    for name in src.attrs:
        aid = h5py.h5a.open(src.id, name.encode('utf-8'))
        new = h5py.h5a.create(dst.id, name.encode('utf-8'), aid.get_type(), aid.get_space())
        if aid.get_space().get_simple_extent_type() != h5py.h5s.NULL:
            buf = np.empty(aid.shape, dtype=aid.dtype)
            aid.read(buf)
            new.write(buf)


def repack_root(root, keys, out_dir, limit):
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
    fsync_path(os.path.dirname(out_dir))
    new_h5 = os.path.join(out_dir, H5_NAME)
    t1 = time.time()
    with h5py.File(src_h5, 'r') as src, h5py.File(new_h5, 'w-') as dst:
        copy_root_attrs(src, dst)
        for n, key in enumerate(keys, 1):
            if key not in src:
                raise RepackError('root %s: key %s is not a group in %s' % (rid, key, src_h5))
            src.copy(src[key], dst, name=key)
            if n % OVERRUN_EVERY == 0:
                check_overrun(rid, out_dir, limit, '%d groups' % n)
    fsync_path(new_h5)
    t_copy = time.time() - t1
    check_overrun(rid, out_dir, limit, 'the 0.h5 copy')

    new_list = {k: dict(v, h5_path=new_h5) for k, v in file_list.items()}
    new_fl = os.path.join(out_dir, 'file_list.pkl')
    with open(new_fl, 'xb') as fh:
        pickle.dump(new_list, fh)
        fh.flush()
        os.fsync(fh.fileno())
    fsync_path(out_dir)
    check_overrun(rid, out_dir, limit, 'file_list.pkl')

    h5_bytes, src_bytes = os.path.getsize(new_h5), os.path.getsize(src_h5)
    mb = 1e6
    return {'root_id': rid, 'samples': len(keys), 'src_h5_bytes': src_bytes, 'new_h5_bytes': h5_bytes,
            'src_h5_sha256': root['artifact_sha256'], 'new_h5_sha256': sha256_file(new_h5),
            'hdf5_version': h5py.version.hdf5_version, 'allocated_bytes': allocated_bytes(out_dir),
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
    p.add_argument('--max-allocated-bytes', type=int, default=None, help='per new root directory, st_blocks x 512')
    a = p.parse_args(argv)
    if not os.path.isabs(a.out_base):
        raise RepackError('out_base %s is not an absolute path' % a.out_base)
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
        row = repack_root(r, order[r['root_id']], outs[r['root_id']], a.max_allocated_bytes)
        total += row['new_h5_bytes']
        print(json.dumps(row, sort_keys=True), flush=True)
    wall = time.time() - start
    print(json.dumps({'kind': 'summary', 'roots': len(roots), 'new_h5_bytes': total, 'wall_s': round(wall, 3)}), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main())

```


---

## File: `verify_repack.py` (SHA-256 48fab7aefc4aac808036c19a59d15a7ed4cd60e48575372ab58e27aa323ac05b)

```python
#!/usr/bin/env python3
"""CL104r1 verify: check repacked roots against the originals.  Independent of repack_h5.py (shares no code with it).

Two modes, exactly one per run:
--order-only  reads the roots table, the manifest and the 20 ORIGINAL file_list.pkl (SHA-checked), no H5 at all:
              np.random.seed(20261006), then per root in table order np.random.shuffle(list(file_list.items())) as upstream
              base_dataset.py line 528 does; the keys so produced, root after root, must equal the manifest row by row.
--root ID     one root only, and only that root's files are hashed:
              * original file_list: every value a dict; every h5_path resolves (realpath) to h5_dir/0.h5;
              * new file_list: same keys in the same order; values dicts with the same field names in the same order;
                h5_path resolves to the new 0.h5; every other field equal (supported types only, floats bitwise);
              * top level: the original and the new 0.h5 each hold exactly the manifest keys of this root;
              * root group attrs, group attrs, dataset attrs: names, HDF5 type and values equal;
              * per dataset: supported type only (fixed numeric or bool, fixed bytes, variable-length bytes/str); HDF5 type,
                dtype, shape, layout, chunks, compression and SHA-256 of the bytes equal; new datasets unchunked, uncompressed;
              * physical order (a locality proxy for large data only): extents [offset, offset + storage_size).  Datasets
                with storage_size >= 2,048 B are large: the largest large end of sample i must be <= the smallest large
                offset of sample i+1; a sample with no large dataset fails.  Datasets with 0 < storage_size < 2,048 B are
                small (HDF5 pools them in a shared block by default): never a failure, only their distance to their own
                sample's large range is reported per root (max, median, P99 in MiB).  storage_size > 0 without an offset
                fails; datasets with storage_size 0 are skipped and counted.
Usage: verify_repack.py ROOTS_TABLE ROOTS_TABLE_SHA256 MANIFEST MANIFEST_SHA256 NEW_BASE (--order-only | --root ROOT_ID)
JSON lines out, the last one the verdict.  Exit 0 only if everything passed.  Only MAX_LISTED problems are listed."""
import argparse
import hashlib
import json
import os
import pickle
import statistics
import struct
import sys

import h5py
import numpy as np

SEED = 20261006
H5_NAME = '0.h5'
ROW_KEYS = ('root_id', 'artifact_sha256', 'h5_name', 'record_key')
MAX_LISTED = 20
LARGE_BYTES = 2048  # HDF5's default small-data block size
MIB = float(1 << 20)


def drift_stats(distances):
    """Max, median and P99 (nearest rank) in MiB of small-data distances to their own sample's large range."""
    if not distances:
        return {'count': 0, 'max_mib': None, 'median_mib': None, 'p99_mib': None}
    d = sorted(distances)
    rank = max(1, -(-99 * len(d) // 100))
    return {'count': len(d), 'max_mib': d[-1] / MIB, 'median_mib': statistics.median(d) / MIB, 'p99_mib': d[rank - 1] / MIB}


class Problems:
    def __init__(self):
        self.count, self.listed = 0, []

    def add(self, msg):
        self.count += 1
        if len(self.listed) < MAX_LISTED:
            self.listed.append(msg)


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


def supported_dtype(dt):
    """Fixed numeric or bool, fixed-length bytes, variable-length bytes/str.  Anything else is not supported."""
    if dt.fields is not None or dt.subdtype is not None or h5py.check_enum_dtype(dt) is not None:
        return False
    if dt.kind in 'biufS':
        return True
    return dt.kind == 'O' and h5py.check_string_dtype(dt) is not None and h5py.check_string_dtype(dt).length is None


def value_bytes(value, dt):
    """Bytes of a value of a supported dtype; variable-length elements are length-prefixed."""
    if dt.kind != 'O':
        return np.ascontiguousarray(np.asarray(value, dtype=dt)).tobytes()
    out = []
    for item in np.asarray(value, dtype=object).ravel():
        b = item if isinstance(item, bytes) else item.encode('utf-8')
        out.append(len(b).to_bytes(8, 'little') + b)
    return b''.join(out)


def compare_attrs(old_obj, new_obj, where, P):
    if sorted(old_obj.attrs) != sorted(new_obj.attrs):
        P.add('%s: attr names differ: %s vs %s' % (where, sorted(old_obj.attrs), sorted(new_obj.attrs)))
        return
    for name in sorted(old_obj.attrs):
        oa, na = (h5py.h5a.open(o.id, name.encode('utf-8')) for o in (old_obj, new_obj))
        if not oa.get_type().equal(na.get_type()):
            P.add('%s attr %s: HDF5 type differs' % (where, name))
            continue
        if not supported_dtype(oa.dtype):
            P.add('%s attr %s: unsupported type %s' % (where, name, oa.dtype))
            continue
        if oa.get_space().get_simple_extent_type() == h5py.h5s.NULL or na.get_space().get_simple_extent_type() == h5py.h5s.NULL:
            if oa.get_space().get_simple_extent_type() != na.get_space().get_simple_extent_type():
                P.add('%s attr %s: dataspace differs' % (where, name))
            continue
        vals = []
        for a in (oa, na):
            buf = np.empty(a.shape, dtype=a.dtype)
            a.read(buf)
            vals.append((a.shape, value_bytes(buf, a.dtype)))
        if vals[0] != vals[1]:
            P.add('%s attr %s: value differs' % (where, name))


def field_problem(a, b):
    """None if equal; floats and numpy values compared bitwise (so an identical NaN is equal)."""
    def supported(x):
        return (type(x) in (str, bytes, int, float, bool) or isinstance(x, np.generic)
                or (type(x) is np.ndarray and x.dtype.fields is None and x.dtype.kind in 'biuf'))
    if not supported(a) or not supported(b):
        return 'unsupported type %s / %s' % (type(a).__name__, type(b).__name__)
    if type(a) is not type(b):
        return 'type %s vs %s' % (type(a).__name__, type(b).__name__)
    if type(a) is float:
        return None if struct.pack('<d', a) == struct.pack('<d', b) else 'value differs'
    if isinstance(a, (np.generic, np.ndarray)):
        same = a.dtype == b.dtype and np.shape(a) == np.shape(b) and np.ascontiguousarray(a).tobytes() == np.ascontiguousarray(b).tobytes()
        return None if same else 'value differs'
    return None if a == b else 'value differs'


def check_file_lists(old_list, new_list, old_h5, new_h5, P):
    old_real, new_real = os.path.realpath(old_h5), os.path.realpath(new_h5)
    for k, old in old_list.items():
        if old is None or not isinstance(old, dict):
            P.add('original file_list key %s: value is %s' % (k, 'None' if old is None else 'not a dict'))
        elif not isinstance(old.get('h5_path'), str) or os.path.realpath(old['h5_path']) != old_real:
            P.add('original file_list key %s: h5_path %r is not %s' % (k, old.get('h5_path'), old_h5))
    if list(new_list) != list(old_list):
        P.add('new file_list: key order or key set differs from the original (%d vs %d keys)' % (len(new_list), len(old_list)))
    for k, old in old_list.items():
        if k not in new_list:
            P.add('new file_list key %s: missing' % k)
            continue
        new = new_list[k]
        if new is None or not isinstance(new, dict):
            P.add('new file_list key %s: value is %s' % (k, 'None' if new is None else 'not a dict'))
            continue
        if not isinstance(old, dict):
            continue
        if list(new) != list(old):
            P.add('new file_list key %s: fields %s, original %s' % (k, list(new), list(old)))
            continue
        if not isinstance(new.get('h5_path'), str) or os.path.realpath(new['h5_path']) != new_real:
            P.add('new file_list key %s: h5_path %r is not %s' % (k, new.get('h5_path'), new_h5))
        for f in old:
            if f != 'h5_path':
                why = field_problem(old[f], new[f])
                if why:
                    P.add('new file_list key %s field %s: %s' % (k, f, why))


def compare_dataset(key, name, od, nd, P):
    if not od.id.get_type().equal(nd.id.get_type()):
        P.add('key %s dataset %s: HDF5 type differs' % (key, name))
        return
    if not supported_dtype(od.dtype):
        P.add('key %s dataset %s: unsupported type %s' % (key, name, od.dtype))
        return
    views = []
    for ds in (od, nd):
        digest = 'empty' if ds.shape is None else hashlib.sha256(value_bytes(ds[()], ds.dtype)).hexdigest()
        views.append({'dtype': str(ds.dtype), 'shape': ds.shape, 'layout': ds.id.get_create_plist().get_layout(),
                      'chunks': ds.chunks, 'compression': ds.compression, 'sha256': digest})
    for field in views[0]:
        if views[0][field] != views[1][field]:
            P.add('key %s dataset %s: %s differs (%r vs %r)' % (key, name, field, views[0][field], views[1][field]))
    if nd.chunks is not None or nd.compression is not None:
        P.add('key %s dataset %s: new dataset is chunked or compressed' % (key, name))
    compare_attrs(od, nd, 'key %s dataset %s' % (key, name), P)


def check_root(root, keys, new_dir, old_list):
    rid, P, zero, drift = root['root_id'], Problems(), 0, []
    old_h5 = os.path.join(root['h5_dir'], H5_NAME)
    new_h5, new_fl = os.path.join(new_dir, H5_NAME), os.path.join(new_dir, 'file_list.pkl')
    with open(new_fl, 'rb') as fh:
        new_list = pickle.load(fh)
    check_file_lists(old_list, new_list, old_h5, new_h5, P)
    if len(keys) != len(old_list):
        P.add('manifest has %d keys for this root, original file_list %d' % (len(keys), len(old_list)))

    last_end = None
    with h5py.File(old_h5, 'r') as old_f, h5py.File(new_h5, 'r') as new_f:
        for label, f in (('original', old_f), ('new', new_f)):
            names = set(f.keys())
            if names != set(keys):
                P.add('%s 0.h5 top level: %d objects not in the manifest (e.g. %s), %d manifest keys absent (e.g. %s)' % (
                    label, len(names - set(keys)), sorted(names - set(keys))[:1], len(set(keys) - names), sorted(set(keys) - names)[:1]))
        compare_attrs(old_f, new_f, 'file root group', P)
        for key in keys:
            if key not in old_f or key not in new_f:
                P.add('key %s: group missing in %s 0.h5' % (key, 'original' if key not in old_f else 'new'))
                continue
            og, ng = old_f[key], new_f[key]
            if not isinstance(og, h5py.Group) or not isinstance(ng, h5py.Group):
                P.add('key %s: not a group' % key)
                continue
            compare_attrs(og, ng, 'key %s' % key, P)
            if set(og.keys()) != set(ng.keys()):
                P.add('key %s: dataset names differ: original %s, new %s' % (key, sorted(og.keys()), sorted(ng.keys())))
            large, small = [], []
            for name in sorted(set(og.keys()) & set(ng.keys())):
                od, nd = og[name], ng[name]
                if not isinstance(od, h5py.Dataset) or not isinstance(nd, h5py.Dataset):
                    P.add('key %s dataset %s: not a dataset' % (key, name))
                    continue
                compare_dataset(key, name, od, nd, P)
                size = nd.id.get_storage_size()
                if size == 0:
                    zero += 1
                    continue
                off = nd.id.get_offset()
                if off is None:
                    P.add('key %s dataset %s: storage_size %d but no offset' % (key, name, size))
                    continue
                (large if size >= LARGE_BYTES else small).append((off, off + size))
            if not large:
                P.add('key %s: no large dataset (>= %d B) with an offset; physical order cannot be checked' % (key, LARGE_BYTES))
                continue
            lo, hi = min(e[0] for e in large), max(e[1] for e in large)
            if last_end is not None and last_end > lo:
                P.add('physical order: key %s large data starts at %d, before the previous sample ends (%d)' % (key, lo, last_end))
            last_end = hi
            drift.extend(max(0, lo - start, end - hi) for start, end in small)

    return {'root_id': rid, 'samples': len(keys), 'old_h5_sha256': root['artifact_sha256'],
            'old_file_list_sha256': root['file_list_sha256'], 'new_file_list_sha256': file_sha(new_fl),
            'new_h5_sha256': file_sha(new_h5), 'zero_storage_datasets': zero, 'small_data_drift': drift_stats(drift),'hdf5_version': h5py.version.hdf5_version,
            'passed': P.count == 0, 'problem_count': P.count, 'problems': P.listed}


def load_old_list(r):
    return pickle.loads(checked_bytes(os.path.join(r['h5_dir'], 'file_list.pkl'), r['file_list_sha256'],
                                      'root %s original file_list.pkl' % r['root_id']))


def order_only(table, roots, manifest):
    np.random.seed(SEED)
    replay = []
    for r in roots:
        data_list = list(load_old_list(r).items())
        np.random.shuffle(data_list)
        replay.extend((r['root_id'], r['artifact_sha256'], H5_NAME, k) for k, _v in data_list)
    mismatched = [i for i in range(min(len(replay), len(manifest))) if replay[i] != manifest[i]]
    expected_n = table.get('n', sum(r['h_count'] for r in roots))
    return {'kind': 'order_replay', 'seed': SEED, 'replay_rows': len(replay), 'manifest_rows': len(manifest),
            'expected_rows': expected_n, 'mismatched_rows': len(mismatched), 'first_mismatches': mismatched[:MAX_LISTED],
            'passed': len(replay) == len(manifest) == expected_n and not mismatched}


def main(argv=None):
    p = argparse.ArgumentParser()
    for name in ('roots_table', 'roots_table_sha256', 'manifest', 'manifest_sha256', 'new_base'):
        p.add_argument(name)
    mode = p.add_mutually_exclusive_group(required=True)
    mode.add_argument('--order-only', action='store_true')
    mode.add_argument('--root')
    a = p.parse_args(argv)
    table = json.loads(checked_bytes(a.roots_table, a.roots_table_sha256, 'roots table').decode('utf-8'))
    roots = table['roots']
    rows = [json.loads(line) for line in checked_bytes(a.manifest, a.manifest_sha256, 'manifest').decode('utf-8').splitlines()]
    manifest = [tuple(r.get(k) for k in ROW_KEYS) for r in rows]
    if a.order_only:
        row = order_only(table, roots, manifest)
    else:
        found = [r for r in roots if r['root_id'] == a.root]
        if not found:
            raise SystemExit('unknown root %s' % a.root)
        r = found[0]
        old_h5 = os.path.join(r['h5_dir'], H5_NAME)
        if file_sha(old_h5) != r['artifact_sha256']:
            raise SystemExit('root %s: original %s SHA-256 differs from the roots table' % (r['root_id'], old_h5))
        keys = [m[3] for m in manifest if m[0] == r['root_id']]
        row = check_root(r, keys, os.path.join(a.new_base, r['root_id']), load_old_list(r))
    print(json.dumps(row, sort_keys=True), flush=True)
    print(json.dumps({'kind': 'verdict', 'mode': 'order-only' if a.order_only else 'root', 'root': a.root, 'passed': row['passed']}), flush=True)
    return 0 if row['passed'] else 1


if __name__ == '__main__':
    sys.exit(main())

```


---

## File: `compare_manifest_identity.py` (SHA-256 df41d67215efa1e22b8e8a00b1ec5817346f8ba49acd6fb81b3e3b4baa36972f)

```python
#!/usr/bin/env python3
"""CL104r1: identity check of two sample_manifest.jsonl (for formal training v3, before it starts).

(root_id, h5_name, record_key) must be the same sequence, row by row.  artifact_sha256 is not compared; instead the
old -> new correspondence is printed, and within each root it must be unique (one old SHA, one new SHA).
Usage: compare_manifest_identity.py OLD_MANIFEST OLD_SHA256 NEW_MANIFEST NEW_SHA256.  Exit 0 only if it passed."""
import hashlib
import json
import sys

ROW_KEYS = ('root_id', 'artifact_sha256', 'h5_name', 'record_key')
MAX_LISTED = 20


def load(path, want):
    with open(path, 'rb') as fh:
        data = fh.read()
    if hashlib.sha256(data).hexdigest() != want:
        raise SystemExit('%s: SHA-256 differs from %s' % (path, want))
    rows = [json.loads(line) for line in data.decode('utf-8').splitlines()]
    for n, row in enumerate(rows, 1):
        if set(row) != set(ROW_KEYS):
            raise SystemExit('%s line %d: fields %s' % (path, n, sorted(row)))
    return rows


def main(argv=None):
    old_path, old_sha, new_path, new_sha = argv if argv is not None else sys.argv[1:]
    old, new = load(old_path, old_sha), load(new_path, new_sha)
    ident = lambda r: (r['root_id'], r['h5_name'], r['record_key'])  # noqa: E731
    mismatched = [i for i in range(min(len(old), len(new))) if ident(old[i]) != ident(new[i])]
    pairs = {}
    for o, n in zip(old, new):
        pairs.setdefault(o['root_id'], set()).add((o['artifact_sha256'], n['artifact_sha256']))
    not_unique = sorted(root for root, s in pairs.items() if len(s) != 1)
    passed = len(old) == len(new) and not mismatched and not not_unique
    print(json.dumps({'kind': 'identity', 'old_rows': len(old), 'new_rows': len(new), 'mismatched_rows': len(mismatched),
                      'first_mismatches': mismatched[:MAX_LISTED], 'roots_not_unique': not_unique,
                      'mapping': {root: sorted(s) for root, s in pairs.items()}, 'passed': passed}, sort_keys=True))
    return 0 if passed else 1


if __name__ == '__main__':
    sys.exit(main())

```


---

## File: `tests/test_repack.py` (SHA-256 b633185039b9d77b70b2b68e6aec8c3a88f1e48bd407348cc8d65bd01c9dbd2a)

```python
#!/usr/bin/env python3
"""CL104r1: the 16 tests.  Fixtures are synthetic: two small roots written the upstream way (create_group, then
create_dataset(key, data=value), strings as np.bytes_), plus a variable-length string dataset, root/group/dataset attrs."""
import contextlib
import hashlib
import io
import json
import os
import pickle
import sys
import tempfile
import unittest

import h5py
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import compare_manifest_identity  # noqa: E402
import repack_h5  # noqa: E402
import verify_repack  # noqa: E402

ROOTS = (('train-s02-batch-9001-autobot-full', 7), ('train-s02-batch-9002-autobot-full', 5))


def sha(path):
    with open(path, 'rb') as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def write_json(path, obj):
    with open(path, 'wb') as fh:
        fh.write(json.dumps(obj, sort_keys=True).encode('utf-8'))
    return sha(path)


def write_manifest(path, rows):
    with open(path, 'wb') as fh:
        for r in rows:
            fh.write((json.dumps(r, sort_keys=True, separators=(',', ':'), ensure_ascii=False) + '\n').encode('utf-8'))
    return sha(path)


def run_quiet(fn, args):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        code = fn(args)
    return code, [json.loads(line) for line in buf.getvalue().splitlines()]


class Fixture:
    def __init__(self, base, extra_top=False, vlen_int=False, bad_h5_path=False, spec=ROOTS, real_size=False):
        rng = np.random.RandomState(7)
        self.base, self.roots, self.created = base, [], {}
        for rid, n in spec:
            h5_dir = os.path.join(base, 'orig', rid)
            os.makedirs(h5_dir)
            h5 = os.path.join(h5_dir, '0.h5')
            file_list, keys = {}, []
            with h5py.File(h5, 'w') as f:
                f.attrs.create('producer', np.bytes_('fixture'))
                f.attrs['scale'] = np.float64(1.5)
                f.attrs.create('note', 'root-vlen', dtype=h5py.string_dtype())
                for i in range(n):
                    key = '%s_sample-0-%d-0' % (rid.split('-autobot')[0], i)
                    grp = f.create_group(key)
                    if real_size:  # probe sizes: obj_trajs 209,664 B (large), obj_mask 1,344 B and the rest small
                        record = {'obj_trajs': rng.rand(64, 21, 39).astype(np.float32), 'obj_mask': rng.rand(64, 21) > 0.5,
                                  'track_index_to_predict': np.int64(i), 'center_objects_type': np.int64(i % 3),
                                  'scenario_id': 'scn-%d' % i, 'dataset_name': 'av2'}
                    else:
                        record = {'obj_trajs': rng.rand(3, 4).astype(np.float32), 'track_index_to_predict': np.int64(i),
                                  'center_objects_type': np.int64(i % 3), 'obj_mask': rng.rand(3) > 0.5,
                                  'scenario_id': 'scn-%d' % i, 'dataset_name': 'av2'}
                    for k, v in record.items():
                        grp.create_dataset(k, data=np.bytes_(v) if isinstance(v, str) else v)
                    if not real_size:  # one large dataset (2,400 B >= 2,048 B) per sample, for the physical order rule only
                        grp.create_dataset('large_block', data=np.arange(600, dtype=np.float32) + i)
                    grp.create_dataset('note', data='vlen-%d' % i, dtype=h5py.string_dtype())
                    if vlen_int and i == 1:
                        ds = grp.create_dataset('vl', (2,), dtype=h5py.vlen_dtype(np.int32))
                        ds[0], ds[1] = [1, 2], [3]
                    grp.attrs['made_by'] = 'fixture'
                    grp['obj_trajs'].attrs['unit'] = np.float64(i)
                    path = '/elsewhere/0.h5' if bad_h5_path and i == 0 else h5
                    file_list[key] = {'kalman_difficulty': rng.rand(1, 3), 'h5_path': path}
                    keys.append(key)
                if extra_top:
                    f.create_dataset('stray', data=np.int64(1))
            fl = os.path.join(h5_dir, 'file_list.pkl')
            with open(fl, 'wb') as fh:
                pickle.dump(file_list, fh)
            self.created[rid] = keys
            self.roots.append({'root_id': rid, 'h5_dir': h5_dir, 'artifact_sha256': sha(h5), 'file_list_sha256': sha(fl), 'h_count': n})
        self.table = os.path.join(base, 'roots.json')
        self.spec = spec
        self.table_sha = write_json(self.table, {'n': sum(n for _r, n in spec), 'roots': self.roots})
        # Stand-in for the formal run's manifest: base_dataset line 528 order under the seed, root after root.
        np.random.seed(20261006)
        self.rows = []
        for r in self.roots:
            with open(os.path.join(r['h5_dir'], 'file_list.pkl'), 'rb') as fh:
                data_list = list(pickle.load(fh).items())
            np.random.shuffle(data_list)
            self.rows += [{'root_id': r['root_id'], 'artifact_sha256': r['artifact_sha256'], 'h5_name': '0.h5', 'record_key': k}
                          for k, _v in data_list]
        self.manifest = os.path.join(base, 'sample_manifest.jsonl')
        self.manifest_sha = write_manifest(self.manifest, self.rows)
        self.out = os.path.join(base, 'h5_trainorder')
        os.makedirs(self.out)

    def keys(self, rid):
        return [r['record_key'] for r in self.rows if r['root_id'] == rid]

    def repack(self, manifest=None, manifest_sha=None, table=None, table_sha=None, extra=()):
        with contextlib.redirect_stdout(io.StringIO()):
            return repack_h5.main([table or self.table, table_sha or self.table_sha, manifest or self.manifest,
                                   manifest_sha or self.manifest_sha, self.out] + list(extra))

    def verify(self, mode):
        return run_quiet(verify_repack.main, [self.table, self.table_sha, self.manifest, self.manifest_sha, self.out] + mode)

    def verify_all(self):
        code, lines = self.verify(['--order-only'])
        for rid, _n in self.spec:
            c, more = self.verify(['--root', rid])
            code, lines = max(code, c), lines + more
        return code, lines


def problems(lines):
    return [p for line in lines for p in line.get('problems', [])]


def offset_order(h5):
    with h5py.File(h5, 'r') as f:
        starts = {k: min(f[k][d].id.get_offset() for d in f[k]) for k in f}
    return sorted(starts, key=starts.get)


class RepackTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.fx = Fixture(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def new(self, rid, name):
        return os.path.join(self.fx.out, rid, name)

    def remake(self, **kw):
        self.tmp.cleanup()
        self.tmp = tempfile.TemporaryDirectory()
        self.fx = Fixture(self.tmp.name, **kw)

    def assert_fails_with(self, lines, text):
        self.assertTrue(any(text in p for p in problems(lines)), problems(lines))

    def test_01_write_order_is_manifest_order(self):
        self.fx.repack()
        for rid, _n in ROOTS:
            self.assertNotEqual(self.fx.keys(rid), self.fx.created[rid], 'fixture order must differ from creation order')
            self.assertEqual(offset_order(self.new(rid, '0.h5')), self.fx.keys(rid))

    def test_02_all_dataset_bytes_equal_including_strings(self):
        self.fx.repack()
        code, lines = self.fx.verify_all()
        self.assertEqual(code, 0, problems(lines))
        for r in self.fx.roots:
            with h5py.File(os.path.join(r['h5_dir'], '0.h5'), 'r') as old, h5py.File(self.new(r['root_id'], '0.h5'), 'r') as new:
                self.assertEqual(sorted(old.keys()), sorted(new.keys()))
                for name in old.attrs:
                    self.assertTrue(old.attrs.get_id(name).get_type().equal(new.attrs.get_id(name).get_type()), name)
                    self.assertEqual(old.attrs[name], new.attrs[name])
                for key in old:
                    self.assertEqual(dict(old[key].attrs), dict(new[key].attrs))
                    for name in old[key]:
                        od, nd = old[key][name], new[key][name]
                        self.assertTrue(od.id.get_type().equal(nd.id.get_type()), (key, name))
                        self.assertEqual((od.dtype, od.shape, nd.chunks, nd.compression), (nd.dtype, nd.shape, None, None))
                        ov, nv = od[()], nd[()]
                        if od.dtype.kind == 'O':
                            self.assertEqual(ov, nv)
                        else:
                            self.assertEqual(np.asarray(ov).tobytes(), np.asarray(nv).tobytes(), (key, name))
                        self.assertEqual(dict(od.attrs), dict(nd.attrs))
                self.assertEqual(old[key]['scenario_id'].dtype.kind, 'S')

    def test_03_file_list_same_key_order_only_h5_path_changes(self):
        self.fx.repack()
        for r in self.fx.roots:
            with open(os.path.join(r['h5_dir'], 'file_list.pkl'), 'rb') as fh:
                old = pickle.load(fh)
            with open(self.new(r['root_id'], 'file_list.pkl'), 'rb') as fh:
                new = pickle.load(fh)
            self.assertEqual(list(new), list(old))
            for k in old:
                self.assertEqual(list(new[k]), list(old[k]))
                self.assertEqual(new[k]['h5_path'], self.new(r['root_id'], '0.h5'))
                self.assertNotEqual(old[k]['h5_path'], new[k]['h5_path'])
                np.testing.assert_array_equal(new[k]['kalman_difficulty'], old[k]['kalman_difficulty'])
                self.assertEqual(new[k]['kalman_difficulty'].dtype, old[k]['kalman_difficulty'].dtype)

    def test_04_verify_catches_one_changed_byte(self):
        self.fx.repack()
        rid = ROOTS[0][0]
        with h5py.File(self.new(rid, '0.h5'), 'r+') as f:
            ds = f[self.fx.keys(rid)[2]]['obj_trajs']
            arr = ds[()]
            arr.view(np.uint8).flat[0] ^= 1
            ds[...] = arr
        code, lines = self.fx.verify(['--root', rid])
        self.assertEqual(code, 1)
        self.assert_fails_with(lines, 'obj_trajs: sha256 differs')

    def test_05_verify_catches_missing_group(self):
        self.fx.repack()
        rid = ROOTS[1][0]
        gone = self.fx.keys(rid)[1]
        with h5py.File(self.new(rid, '0.h5'), 'r+') as f:
            del f[gone]
        code, lines = self.fx.verify(['--root', rid])
        self.assertEqual(code, 1)
        self.assertIn('key %s: group missing in new 0.h5' % gone, problems(lines))

    def test_06_verify_catches_wrong_physical_order(self):
        reversed_path = os.path.join(self.tmp.name, 'reversed_manifest.jsonl')
        reversed_sha = write_manifest(reversed_path, self.fx.rows[::-1])
        self.fx.repack(manifest=reversed_path, manifest_sha=reversed_sha)
        code, lines = self.fx.verify_all()
        self.assertEqual(code, 1)
        self.assertTrue(lines[0]['passed'], 'the order replay itself still matches the true manifest')
        found = problems(lines)
        self.assertTrue(found and all(p.startswith('physical order:') for p in found), found)

    def test_07_existing_output_dir_refused(self):
        os.makedirs(os.path.join(self.fx.out, ROOTS[1][0]))
        with self.assertRaisesRegex(repack_h5.RepackError, 'already exists'):
            self.fx.repack()
        self.assertEqual(os.listdir(self.fx.out), [ROOTS[1][0]])
        self.assertEqual(os.listdir(os.path.join(self.fx.out, ROOTS[1][0])), [])

    def test_08_input_sha_mismatch_refused(self):
        roots = [dict(r) for r in self.fx.roots]
        roots[0]['artifact_sha256'] = '0' * 64
        table = os.path.join(self.tmp.name, 'roots_bad.json')
        table_sha = write_json(table, {'n': sum(n for _r, n in ROOTS), 'roots': roots})
        manifest = os.path.join(self.tmp.name, 'manifest_bad.jsonl')
        manifest_sha = write_manifest(manifest, [dict(r, artifact_sha256='0' * 64) if r['root_id'] == ROOTS[0][0] else r
                                                 for r in self.fx.rows])
        with self.assertRaisesRegex(repack_h5.RepackError, 'SHA-256 differs from the roots table'):
            self.fx.repack(manifest=manifest, manifest_sha=manifest_sha, table=table, table_sha=table_sha)
        self.assertEqual(os.listdir(self.fx.out), [])

    def test_09_new_file_list_value_none_fails(self):
        self.fx.repack()
        rid = ROOTS[0][0]
        path = self.new(rid, 'file_list.pkl')
        with open(path, 'rb') as fh:
            data = pickle.load(fh)
        key = self.fx.keys(rid)[3]
        data[key] = None
        with open(path, 'wb') as fh:
            pickle.dump(data, fh)
        code, lines = self.fx.verify(['--root', rid])
        self.assertEqual(code, 1)
        self.assertIn('new file_list key %s: value is None' % key, problems(lines))

    def test_10_vlen_int_dataset_unsupported(self):
        self.remake(vlen_int=True)
        self.fx.repack()
        code, lines = self.fx.verify(['--root', ROOTS[0][0]])
        self.assertEqual(code, 1)
        self.assert_fails_with(lines, 'dataset vl: unsupported type')

    def test_11_root_attr_difference_fails(self):
        self.fx.repack()
        rid = ROOTS[1][0]
        with h5py.File(self.new(rid, '0.h5'), 'r+') as f:
            f.attrs.modify('scale', np.float64(2.5))
        code, lines = self.fx.verify(['--root', rid])
        self.assertEqual(code, 1)
        self.assertIn('file root group attr scale: value differs', problems(lines))

    def test_12_original_top_level_object_outside_manifest_fails(self):
        self.remake(extra_top=True)
        self.fx.repack()
        code, lines = self.fx.verify(['--root', ROOTS[0][0]])
        self.assertEqual(code, 1)
        self.assert_fails_with(lines, 'original 0.h5 top level: 1 objects not in the manifest')

    def test_13_original_h5_path_elsewhere_fails(self):
        self.remake(bad_h5_path=True)
        self.fx.repack()
        rid = ROOTS[0][0]
        code, lines = self.fx.verify(['--root', rid])
        self.assertEqual(code, 1)
        self.assert_fails_with(lines, "h5_path '/elsewhere/0.h5' is not")

    def test_14_interleaved_extents_fail(self):
        self.fx.repack()
        rid = ROOTS[0][0]
        keys = self.fx.keys(rid)
        new_h5 = self.new(rid, '0.h5')
        os.remove(new_h5)
        with h5py.File(os.path.join(self.fx.roots[0]['h5_dir'], '0.h5'), 'r') as src, h5py.File(new_h5, 'w-') as dst:
            repack_h5.copy_root_attrs(src, dst)
            for key in keys:
                repack_h5.copy_root_attrs(src[key], dst.create_group(key))
            names = sorted(n for n in src[keys[0]].keys() if n != 'large_block')
            # Samples 0 and 1 written dataset by dataset, alternating, sample 1's large dataset before sample 0's;
            # the rest one after another.
            plan = ([(k, n) for n in names for k in keys[:2]] + [(keys[1], 'large_block'), (keys[0], 'large_block')]
                    + [(k, n) for k in keys[2:] for n in names + ['large_block']])
            for key, name in plan:
                od = src[key][name]
                nd = dst[key].create_dataset(name, data=od[()], dtype=od.dtype)
                repack_h5.copy_root_attrs(od, nd)
        code, lines = self.fx.verify(['--root', rid])
        self.assertEqual(code, 1)
        found = problems(lines)
        self.assertTrue(found and all(p.startswith('physical order: key %s ' % keys[1]) for p in found), found)

    def test_15_overrun_stop_keeps_written_content(self):
        with self.assertRaises(repack_h5.OverrunStop):
            self.fx.repack(extra=['--max-allocated-bytes', '1'])
        rid = ROOTS[0][0]
        self.assertGreater(os.path.getsize(self.new(rid, '0.h5')), 0)
        self.assertFalse(os.path.exists(self.new(rid, 'file_list.pkl')))
        self.assertEqual(os.listdir(self.fx.out), [rid])

    def test_16_compare_manifest_identity(self):
        rid = ROOTS[0][0]
        swapped = [dict(r, artifact_sha256='a' * 64) if r['root_id'] == rid else r for r in self.fx.rows]
        new_path = os.path.join(self.tmp.name, 'new_manifest.jsonl')
        new_sha = write_manifest(new_path, swapped)
        code, lines = run_quiet(compare_manifest_identity.main, [self.fx.manifest, self.fx.manifest_sha, new_path, new_sha])
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines[0]['mapping'][rid], [[self.fx.roots[0]['artifact_sha256'], 'a' * 64]])
        moved = list(swapped)
        moved[0], moved[1] = moved[1], moved[0]
        bad_path = os.path.join(self.tmp.name, 'moved_manifest.jsonl')
        bad_sha = write_manifest(bad_path, moved)
        code, lines = run_quiet(compare_manifest_identity.main, [self.fx.manifest, self.fx.manifest_sha, bad_path, bad_sha])
        self.assertEqual(code, 1)
        self.assertEqual(lines[0]['first_mismatches'], [0, 1])

    def test_17_real_size_400_samples_pass_and_report_drift(self):
        spec = (('train-s02-batch-9101-autobot-full', 400),)
        self.remake(spec=spec, real_size=True)
        self.fx.repack()
        code, lines = self.fx.verify_all()
        self.assertEqual(code, 0, problems(lines))
        drift = lines[2]['small_data_drift']
        self.assertEqual(drift['count'], 400 * 6)  # obj_mask, two int64, two fixed strings, one vlen string per sample
        sys.stderr.write('\nREAL_SIZE_DRIFT %s\n' % json.dumps(dict(drift, zero_storage_datasets=lines[2]['zero_storage_datasets']),
                                                               sort_keys=True))


if __name__ == '__main__':
    unittest.main()

```


---

## Your previous review (v1), verbatim (SHA-256 bc36dd644a36ac6d8e7fdebd2d396421a1d695272b08a95ec4fbbf9429279f9d)

## Verdict

**The locality idea is reasonable, but I would not approve the full rewrite with the current acceptance checks.** There is a definite false-pass bug in `file_list.pkl` verification, incomplete equivalence checks, and an unresolved conflict between changing the HDF5 artifact hash and requiring the new manifest to equal the old one.

For the stated simple datasets, `Group.copy` is a sensible copying mechanism. It does **not**, however, establish sequential HDD reads merely because group minimum offsets increase.

Line numbers below count from the first line of each supplied file block. I reviewed the supplied text; I did not execute the tools or inspect the referenced training/ledger implementations.

---

## 1. Correctness and equivalence

### What is sound for the ordinary case

For flat groups containing ordinary numeric arrays and fixed-length or variable-length byte strings:

- Source files are opened read-only.
- `Group.copy` avoids a Python-level read/convert/recreate cycle.
- The verifier compares dataset HDF5 types using `H5Tequal`, shapes, layouts, and hashes of values returned by h5py.
- For ordinary dictionaries, `dict(v, h5_path=...)` preserves existing field order when replacing an existing `h5_path`; the outer comprehension preserves sample-key order.

Sources: `repack_h5.py:106–119`; `verify_repack.py:66–80, 91–105, 127–134`.

These are good foundations, but the following holes remain.

### [BLOCKER] A present key with value `None` bypasses all file-list field checks

At `verify_repack.py:95–98`:

```python
new = new_list.get(k)
if new is None:
    continue
```

A replacement file list with **every original key in the original order, but every value equal to `None`**, passes the key-order and length checks. Every value then skips field names, `h5_path`, and other-field comparisons. With an otherwise valid HDF5 file, the root can report `passed: true`, although training cannot use that file list.

Missing keys are caught by the earlier checks; **present keys containing `None` are not**.

**Required fix:** distinguish missing keys from invalid values, require the expected mapping type/schema, and fail on `None`. Add this exact negative test.

### [BLOCKER for unsupported types] `value_bytes()` is not an injective representation of arbitrary object-valued data

`verify_repack.py:46–55` converts non-byte object elements using:

```python
str(item).encode('utf-8')
```

Concrete failures:

- **Variable-length numeric arrays:** h5py returns object arrays whose elements are NumPy arrays. Large arrays have truncated string representations. Two arrays differing only in an omitted middle element can produce identical strings and hashes.
- **Object/reference values:** different HDF5 reference targets need not have distinct string representations.
- **Object arrays in file-list fields:** `b"a"` and `"a"` serialize identically here, despite being different Python values.
- **Compound arrays with object-valued fields:** their outer dtype kind is generally not `'O'`; `.tobytes()` can serialize object pointers rather than recursively serialize their contents.

Dataset `H5Tequal` does not rescue the first example: both datasets can have the same variable-length integer type and different values.

This is **not** a demonstrated problem for ordinary variable-length byte strings, which the implementation handles reasonably.

**Required resolution:** explicitly restrict and validate the supported type profile, or implement recursive, type-tagged serialization. Do not claim general string/object/compound equivalence from the current function.

### [BLOCKER for the advertised equivalence contract] File-level attributes and several other properties can change without detection

There are separate omissions:

1. **Root-group/file attributes are never copied.** The destination file is newly created, and only sample objects are copied. No `src.attrs → dst.attrs` operation exists. The verifier compares sample-group and dataset attributes, but not file/root-group attributes.  
   Sources: `repack_h5.py:106–110`; `verify_repack.py:108–129`.

2. **Attribute HDF5 types are not compared.** `attrs_view()` hashes the NumPy-converted value and records its displayed dtype and shape. Distinct HDF5 attribute types can collapse to the same representation—for example, string character-set distinctions or enum metadata.  
   Source: `verify_repack.py:58–63`.

3. **Group member iteration order is not checked.** Dataset names are compared as sets and visited in sorted order. A change in group iteration order can pass. Attribute order is also ignored.  
   Sources: `verify_repack.py:58–63, 119–122`.

4. **Unlisted objects in the original file can be dropped silently.** The writer copies only manifest keys; the verifier checks for extras only in the new file, not whether the original top-level object set equals the manifest.  
   Sources: `repack_h5.py:107–110`; `verify_repack.py:109–112`.

For the stated upstream format, some or all of these may be irrelevant to training. But the supplied code does not establish their absence or irrelevance. In particular, the report’s broad claim that attrs come over unchanged is not true for root attributes (`REPORT_CL104.md:45`).

**Required resolution:** copy/check the properties included in the equivalence contract, or establish a narrower, explicit consumer contract and validate that the actual source files satisfy it.

### [Conditional BLOCKER] The original `h5_path` is never bound to the file being compared

Both tools assume the original data for every entry resides at:

```text
root["h5_dir"]/0.h5
```

They do not check that each original entry’s `h5_path` actually resolves to that file. The verifier intentionally excludes old `h5_path` from field equality.

Sources: `repack_h5.py:92–98, 114`; `verify_repack.py:86, 101–105, 167–171`.

Consequently, the tools can compare and copy the frozen root file successfully while the original training path referred to something else.

If the frozen consumer-binding code already proves this relationship, that evidence can discharge the issue. It is **not established by these tools**. Require a resolved-file identity check, allowing legitimate symlink aliases rather than merely comparing strings.

### [MINOR] Field equality can reject unchanged data of otherwise valid Python types

`fields_equal()` handles top-level NumPy arrays, but otherwise delegates to ordinary `==` (`verify_repack.py:76–80`).

Examples:

- Identical scalar NaNs compare unequal.
- Lists/dictionaries containing NumPy arrays can raise ambiguous-truth-value exceptions.
- Container subclasses and their semantics are not systematically checked.

This is more likely to cause an expensive verification failure than silent corruption. Inventory the real file-list field types before launching the full job.

---

## 2. Training order and manifest identity

### The order method is sound under the stated runtime conditions

Using the actual manifest as the copying order avoids guessing the original RNG history. Replaying the legacy NumPy shuffle independently is a useful cross-check.

Preserving the **original, pre-shuffle** file-list key order is correct. Writing the file list itself in training order would cause the unchanged dataset builder to shuffle it again.

Sources: `repack_h5.py:56–79, 114`; `verify_repack.py:173–184`; `REPORT_CL104.md:20–25`.

Given:

- the same root list and order,
- the same dataset-building code and RNG state,
- the verified new file-list key order,
- and the same sequential sampler,

physical rearrangement of HDF5 objects does not change sample-index order.

### [BLOCKER] Literal equality of the old and new manifests conflicts with `artifact_sha256`

The manifest includes the **physical HDF5 artifact hash**. The replay inserts the old root-table hash into every row:

```python
replay.extend((r['root_id'], r['artifact_sha256'], H5_NAME, k) ...)
```

Source: `verify_repack.py:173–178`.

Repacking changes HDF5 file bytes and therefore, practically, its SHA-256. The verifier separately reports that new hash (`verify_repack.py:145–147`). The report also says the training entry validates frozen artifact hashes and requires a new frozen equivalence registration (`REPORT_CL104.md:89`).

Thus:

- Using the new physical hash makes the manifest differ from the old manifest.
- Continuing to claim the old physical hash conflicts with hash validation, unless an explicit equivalence mechanism separates logical identity from physical artifact identity.

**Required resolution before execution:** define one of:

1. Equality of `(root_id, h5_name, record_key)` in order, plus an independently validated old-hash → new-hash mapping; or
2. A stable logical identity in the manifest, with the new physical hash recorded and checked separately.

“New equivalent registration” alone does not specify which behavior the unchanged training entry implements.

### [MAJOR] Replay validates the historical construction, not the restarted training construction

The replay operates on **original** file lists, in its own process, immediately after setting the seed. It does not construct the training dataset from the new configuration.

Sources: `verify_repack.py:165–184`; `REPORT_CL104.md:89`.

It can therefore pass while the restarted training:

- selects a different root order,
- resolves a different cache directory,
- regenerates rather than loads the intended cache,
- or reaches dataset construction with a different RNG state.

The preserved key-order check rules out one important source of divergence, but not these others.

**Required gate:** construct the actual restarted dataset and validate its ordered identity sequence **before any optimizer update**, using the resolved manifest-identity policy above. Waiting until the end of an epoch wastes hours and permits unintended training before detection.

---

## 3. Physical layout and expected speed

### [BLOCKER as a sequential-layout acceptance test] Increasing minimum offsets is insufficient

The verifier checks only:

```text
min(offsets(group i)) < min(offsets(group i+1))
```

Sources: `verify_repack.py:121–143`.

For example:

```text
group A datasets: offsets 100, 50,000
group B datasets: offsets 200, 60,000
```

passes, despite reads bouncing between widely separated regions.

It also:

- ignores individual datasets without offsets if some other dataset supplies one;
- does not compare complete raw-data extents;
- does not locate variable-length payload heaps;
- does not examine object headers, group indexes, heaps, or filesystem extents.

A stronger raw-data check would require every supported, allocated dataset extent in one sample to precede every such extent in the next sample. Even that would establish only a limited **file-address locality property**, not HDD sequential behavior.

### [MAJOR] `Group.copy` is a plausible locality improvement, not a contiguous-allocation guarantee

The writer calls `H5Ocopy` once per sample in manifest order (`repack_h5.py:106–110`). For these simple datasets, this should usually improve destination locality substantially.

Nevertheless:

- Each dataset is contiguous; an entire sample is not one allocation.
- HDF5 allocates metadata and raw data separately.
- Top-level name indexes are updated across the file’s lifetime.
- Variable-length strings can involve separate heaps.
- Logical file offsets do not prove contiguous filesystem allocation.

Metadata scattering is a genuine possibility, but it does **not automatically imply failure**: cached metadata can make it inexpensive. Conversely, metadata-cache churn or repeated file opening can preserve considerable seek/lookup overhead.

The present offset test cannot decide which case applies.

### [MAJOR] Two workers mean ordered samples do not imply one sequential disk stream

The report explicitly says whole batches are assigned alternately to the two workers (`REPORT_CL104.md:23–24`).

With batch 128, each active batch represents roughly:

```text
128 × 684 KB ≈ 88 MB
```

Two workers can read two separated regions concurrently. Ordered delivery to the trainer does not order the underlying read requests. Readahead and caching may handle this well, but “SequentialSampler” is not evidence of sequential device I/O.

**Required performance gate:** benchmark a completed pilot root using the actual training access path, batch size, worker count, and file-handle behavior. Do not accept a tiny or recently verified, cache-hot fixture as proof of HDD throughput.

### Speed-up: plausible, but the best case is already bounded

At 240.9 MB/s, reading 483 GB takes approximately **33.4 minutes**, before metadata and per-dataset overhead.

The old epoch’s non-waiting portion is approximately:

```text
5 h × 9.1% ≈ 27 minutes
```

On optimistic assumptions, this suggests roughly:

- **~61 minutes** if those costs add;
- **~34 minutes** if they overlap almost perfectly.

That is an optimistic **~5–9× envelope**, not a prediction. CPU-side loading overhead, metadata reads, worker interleaving, and actual sustained mixed access can lower it substantially.

---

## 4. Failure handling, originals, and ledger safety

### Normal execution does not delete or overwrite originals

For trusted paths and no concurrent directory changes, the supplied writer opens originals read-only, creates a new root directory with `mkdir`, and contains no deletion operation.

Sources: `repack_h5.py:103–120, 147–155`.

The normal-path safety design is substantially better than an in-place repack.

### [MINOR] Output creation is not exclusively protected at the HDF5-file level

The output directory is exclusive, but the HDF5 file is opened with `'w'`, not `'x'` (`repack_h5.py:103–106`).

A concurrent process able to insert `0.h5` or a symlink into that directory before the open can cause truncation of an existing file. This is a race-dependent issue, not an unconditional original-write path.

Also:

- No canonical-path containment check prohibits output under an original-data directory.
- Relative `OUT_BASE` produces relative stored `h5_path` values, which can resolve differently during training.
- The code fsyncs the new root directory, but not its parent after creating the root directory.

Sources: `repack_h5.py:103–120, 147–149`.

Use exclusive HDF5 creation, absolute validated output paths, private output directories, and parent-directory fsync if crash durability is part of acceptance.

### [MINOR] `E + M` is not the whole-job worst-case allocation bound

CL106 reserves `old_size + M` for each root, but admits the job using only `E + M`.

Sources: `PROMPT_CL106_repack_job_local.md:24–25, 28–32`.

Serial reservations avoid simultaneous unused margins. They do **not** eliminate accumulated output growth.

If completed root \(j\) grew by \(\delta_j\), the next reservation must coexist with all those committed deltas. A conservative bound when every root can grow by \(M\) is `E + 20M`, not `E + M`.

With the nominal numbers, the approximately 38 GB surplus over expected output may well cover all twenty margins. Therefore this is **not evidence the actual job will exhaust its stage**. It is an incorrect completion guarantee; calculate the actual bound or recheck remaining headroom after every commit.

### [BLOCKER until protocol behavior is established] HELD alone does not explain accounting for an overrun

The prompt says that actual allocation exceeding the reservation causes HELD and a stop (`PROMPT_CL106_repack_job_local.md:31`).

Suppose:

```text
reserved = 25 GB
actual retained output = 27 GB
```

If HELD merely preserves the original 25 GB reservation, the ledger undercounts retained data by 2 GB. Stopping the job does not repair that discrepancy.

The protocol investigation must explicitly establish how **actual overrun bytes** become accounted for, including when the stage has insufficient remaining quota. The supplied packet contains no ledger implementation with which to confirm this.

Also, checking only after completion means the reservation is not a write limit: allocation can exceed it substantially before detection.

### [MAJOR] “Any exception → HELD” is insufficient for uncertain RPC outcomes

CL106’s generic exception rule does not specify these cases:

- Reserve succeeds server-side, but the reply is lost.
- Commit succeeds server-side, but the reply is lost.
- Progress-file writing fails after commit.
- The process dies after output fsync but before settlement.

Sources: `PROMPT_CL106_repack_job_local.md:29–33, 49–53`.

Blindly converting to HELD after an uncertain commit can conflict with an already-COMMITTED transaction. Reserve uncertainty can leave an untracked reservation.

Require stable task identities, status reconciliation, idempotent settlement behavior, and explicit post-COMMITTED error handling. The five prescribed substitute-ledger tests do not exercise these cases.

### [MAJOR] Deadline and restart behavior are incomplete

The 86,400-second rule stops starting new “steps” but does not terminate an active step (`PROMPT_CL106_repack_job_local.md:42–43`).

It must not prevent measuring and settling a root whose copy just finished. Nor is a terminal state specified for “all outputs committed, verification not started because the deadline expired.”

Further, any partial run leaves directories that make the next ordinary precheck fail (`PROMPT_CL106_repack_job_local.md:26`; `repack_h5.py:149–152`). That is safely fail-closed, but there is no specified recovery procedure to adopt completed outputs and reconcile a partial/HELD root without deleting anything.

These are execution-design gaps; the actual job and ledger client are not supplied, so their correctness cannot yet be certified.

---

## 5. Missing operational evidence and likely time losses

### [MAJOR] The 12–15-hour estimate is not conservative

CL106 estimates roughly one epoch-equivalent random traversal for copying and another for comparison (`PROMPT_CL106_repack_job_local.md:45–46`).

But the supplied single-worker measurement gives:

```text
705,832 / 22.6 ≈ 31,232 seconds ≈ 8.7 hours
```

per traversal. Two such traversals already exceed 17 hours, before additional hashing and writes.

This is not a prediction that `H5Ocopy` must take that long—it may be faster, and source hashing may warm cache. It does show that 12–15 hours is not a supported upper estimate.

Verification also alternates old and new dataset reads (`verify_repack.py:123–129`) on the same HDD, unlike a single-file sequential scan. Precheck hashing, repacker hashing, verifier hashing, and any commit-required hashing must all be included.

### [MAJOR] One-root disk processing does not imply one-root RAM usage

The verifier retains:

- parsed dictionaries for the entire manifest;
- a second tuple representation;
- every original file list;
- the complete replay sequence.

Sources: `verify_repack.py:162–178`.

That can consume substantial memory across 705,832 samples. In addition, `MAX_LISTED` limits only reported problems; the complete problem list is accumulated (`verify_repack.py:84–85, 147`). Widespread corruption can therefore cause very large error-memory growth.

Measure or budget peak memory before the full job. An OOM is particularly problematic because normal HELD/terminal-file exception handling may never execute.

A related operational trap: `--root` still hashes **all original HDF5 files** before selecting roots (`verify_repack.py:165–171, 191–196`). CL106’s single full verification avoids multiplying that cost; per-root verification would not.

### [MINOR, but required execution gate] The server compatibility test remains outstanding

The report correctly acknowledges the version gap (`REPORT_CL104.md:61–69`).

The NumPy replay on the server is a good fail-closed test of the required permutation; a matching RNG-state hash alone is not sufficient evidence.

For h5py, record the **linked HDF5 version**, not just h5py 3.16.0, and run the synthetic tests plus the new negative cases on that exact stack. A real-root pilot is still necessary for allocation behavior and throughput; tiny synthetic tests cannot establish either.

---

## Minimum approval conditions

1. Fix the `None` false pass and bound the verifier’s supported data/schema contract.
2. Resolve physical-artifact hashes versus stable manifest identity.
3. Validate the actual restarted dataset’s order before training updates.
4. Replace the minimum-offset inference with stronger extent checks **and a real-path performance pilot**.
5. Establish ledger overrun accounting, uncertain-RPC reconciliation, deadline settlement, and no-deletion recovery behavior.
6. Run the revised checks on the server’s actual NumPy/h5py/HDF5 stack.

CL106 currently prohibits changing either tool (`PROMPT_CL106_repack_job_local.md:6`). That restriction must be revised if the acceptance checker is to be repaired; a wrapper should not silently compensate while continuing to present the current verifier as sufficient.
