# Cross-family review packet v3 — CL104r2 tools + CL106r1 job (ledger reservation, pilot, rest)

You reviewed v1 and v2 of the tools (your v2 review is included at the end). Since then: CL104r2 revised the tools per your v2 review; CL106r1 is the job that reserves ledger space per root, calls the rewrite in-process, commits, runs per-root verification, and in a "pilot" phase measures real training-path throughput on one root after page-cache eviction. Review adversarially; check code, not reports.

## Facts the job relies on
- Ledger server = `cross_stage_ledger.py` 81af7620 plus one budget-constant line (deployed SHA 0ac22a28; the one-line patch is not in this packet). Client = `ledger_client.py` b048aabe, used unchanged. Server rejects commit/hold/close_held whose actual bytes exceed the reservation; it does not validate task_id/component format; task_id and artifact path must be unique; reservations are not bound to the reserving process.
- Rulings applied in the job: (1) reserve error/timeout -> one status read, look up task_id: ACTIVE with matching output_root/bytes -> adopt token; none -> stopped_reserve_unconfirmed; else stop. commit error/timeout -> status by token: COMMITTED -> success; ACTIVE -> stopped_commit_unconfirmed (no hold); else stop. (2) socket.setdefaulttimeout(120); client unchanged. (3) write limit passed to the rewrite = reservation - 256 MiB; reservation = original root occupancy + 2% (MiB-rounded) + 256 MiB; OverrunStop -> close HDF5, measure; <= reservation -> hold; else stopped_overrun_unbillable. (4) component h5_trainorder_repack; authorize_write(0, R) after reserve as the old driver did.
- One reservation at a time; status re-read before each reservation for stage cap and the 4 TB disk floor. Deadline 36 h for the rest phase; a root in progress is finished (settle + verify) before stopping. Restart skips roots recorded as COMMITTED+verified; unknown existing output dirs stop the job.
- Trust model: inputs/outputs produced by this project in private directories; no malicious tampering assumed.
- Server stack: h5py 3.16.0 (bundled HDF5 version not yet read), Python 3.10, HDD for data; local tests ran on numpy 1.21.5/h5py 3.6.0/HDF5 1.10.7.

## What to review (cite file + line; classify [BLOCKER]/[MAJOR]/[MINOR])
1. Were your v2 findings actually fixed in CL104r2 code? What remains?
2. Ledger safety in job_repack.py: any path leaving an untracked reservation, double reservation, billing mismatch, a hold that the server will reject, or a COMMITTED row whose data was never verified being treated as accepted? Check reconciliation, deadline, restart/skip logic against the server/client code included.
3. Is the preventive limit in repack_h5.py now a real bound on retained allocation, including close, pickle and directory entries? Is the job's limit/reservation arithmetic consistent with it?
4. Pilot measurement validity: cache eviction, mincore residency, old-vs-new comparison on the same samples, workers/batch path. Could the pilot report a speed-up that training will not see, or hide one?
5. Runners: anything that could write/delete outside the new output tree or the job directory, or modify original data, on the server.
Be specific; no generic advice.


---

## File: `REPORT_CL104r2.md` (SHA-256 fc6165019bcaf663203e9d8d54db282983d534331e57836329ba9244d06e8d33)

```markdown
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

```


---

## File: `repack_h5.py` (SHA-256 a099173c1d4eaf6c63acec031230a02a294b4333427faa2af44fddfef683c97e)

```python
#!/usr/bin/env python3
"""CL104 repack: rewrite each frozen root's 0.h5 with its groups in training order.

The order is read, never computed: the sample_manifest.jsonl the formal run formal-s20261006-main wrote (one canonical row
per dataset index: root_id, artifact_sha256, h5_name, record_key).  For every root the groups are copied in the order its
rows appear there.  Group names, dataset names, dtypes, shapes, bytes, layout and attrs come over unchanged (h5py
Group.copy, which is H5Ocopy); the file root group attrs are copied with their exact HDF5 type.  file_list.pkl keeps
its keys and key order; only h5_path changes.

Reads only the original files; writes only <out_base>/<root_id>/ (must not exist; out_base absolute; root_id a member of
the roots table and a single safe path component; the output's realpath directly under out_base); the new 0.h5 is
created exclusively ('w-'); fsyncs what it writes and the parent of each new root directory; deletes nothing.
--max-allocated-bytes N, checked BEFORE each write: U = per entry max(st_blocks x 512, st_size rounded up to 4 KiB) plus
the directory itself, measured after dst.flush().  Root attrs: U + (attr storage + 64 KiB) + C <= N; each group:
U + (its datasets' storage + 64 KiB) + C <= N, with C = 64 MiB + P + 8 KiB and P the length of the new file_list
pickle, built in memory first; file_list: U + P + 8 KiB <= N.  Otherwise OverrunStop before that write.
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
FOUR_KIB, EIGHT_KIB, SIXTY_FOUR_KIB = 4096, 8192, 65536
CLOSE_METADATA_RESERVE = 64 << 20  # metadata written when the new 0.h5 is closed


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


def used_bytes(out_dir):
    """U: per entry max(st_blocks x 512, st_size rounded up to 4 KiB), plus the directory's own st_blocks x 512."""
    total = os.lstat(out_dir).st_blocks * 512
    for name in os.listdir(out_dir):
        st = os.lstat(os.path.join(out_dir, name))
        total += max(st.st_blocks * 512, -(-st.st_size // FOUR_KIB) * FOUR_KIB)
    return total


class Gate:
    """Checks before each write that U + the write's upper bound + reserve stays within the limit (None: no checks)."""

    def __init__(self, rid, out_dir, limit, reserve):
        self.rid, self.out_dir, self.limit, self.reserve = rid, out_dir, limit, reserve
        self.max_used, self.max_total, self.checks = None, None, 0

    def check(self, bound, where):
        if self.limit is None:
            return
        used = used_bytes(self.out_dir)
        total = used + bound + self.reserve
        self.checks += 1
        self.max_used = used if self.max_used is None else max(self.max_used, used)
        self.max_total = total if self.max_total is None else max(self.max_total, total)
        if total > self.limit:
            raise OverrunStop('root %s: before %s, U %d + bound %d + reserve %d = %d B > limit %d B; nothing more written' % (
                self.rid, where, used, bound, self.reserve, total, self.limit))


def group_bound(group):
    sizes = []
    group.visititems(lambda _n, obj: sizes.append(obj.id.get_storage_size()) if isinstance(obj, h5py.Dataset) else None)
    return sum(sizes) + SIXTY_FOUR_KIB


def attrs_bound(obj):
    return sum(h5py.h5a.open(obj.id, n.encode('utf-8')).get_storage_size() for n in obj.attrs) + SIXTY_FOUR_KIB


def safe_out_dir(rid, out_base, table_ids):
    """root_id must be in the SHA-checked roots table and a single safe path component; the output must stay under out_base."""
    if not os.path.isabs(out_base):
        raise RepackError('out_base %s is not an absolute path' % out_base)
    if rid not in table_ids:
        raise RepackError('root %r is not in the roots table' % (rid,))
    if not rid or '/' in rid or '\\' in rid or rid in ('.', '..') or os.path.isabs(rid):
        raise RepackError('root %r is not a single safe path component' % (rid,))
    out_dir = os.path.join(out_base, rid)
    base_real, out_real = os.path.realpath(out_base), os.path.realpath(out_dir)
    if os.path.dirname(out_real) != base_real:
        raise RepackError('root %s: output %s resolves to %s, not directly under %s' % (rid, out_dir, out_real, base_real))
    return out_dir


def copy_root_attrs(src, dst):
    """File root group attrs with their exact HDF5 type and dataspace, raw values read and written as stored."""
    for name in src.attrs:
        aid = h5py.h5a.open(src.id, name.encode('utf-8'))
        new = h5py.h5a.create(dst.id, name.encode('utf-8'), aid.get_type(), aid.get_space())
        if aid.get_space().get_simple_extent_type() != h5py.h5s.NULL:
            buf = np.empty(aid.shape, dtype=aid.dtype)
            aid.read(buf)
            new.write(buf)


def repack_root(root, keys, out_base, limit, table_ids):
    rid = root['root_id']
    out_dir = safe_out_dir(rid, out_base, table_ids)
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

    new_h5 = os.path.join(out_dir, H5_NAME)
    pickled = pickle.dumps({k: dict(v, h5_path=new_h5) for k, v in file_list.items()})  # P, built before any write
    gate = Gate(rid, out_dir, limit, CLOSE_METADATA_RESERVE + len(pickled) + EIGHT_KIB)

    os.mkdir(out_dir)  # raises FileExistsError if it exists
    fsync_path(os.path.dirname(out_dir))
    t1 = time.time()
    with h5py.File(src_h5, 'r') as src, h5py.File(new_h5, 'w-') as dst:
        if limit is not None:
            dst.flush()
        gate.check(attrs_bound(src), 'the root attrs')
        copy_root_attrs(src, dst)
        for key in keys:
            if key not in src:
                raise RepackError('root %s: key %s is not a group in %s' % (rid, key, src_h5))
            if limit is not None:
                dst.flush()
            gate.check(group_bound(src[key]), 'group %s' % key)
            src.copy(src[key], dst, name=key)
    fsync_path(new_h5)
    t_copy = time.time() - t1

    gate.reserve = 0
    gate.check(len(pickled) + EIGHT_KIB, 'file_list.pkl')
    new_fl = os.path.join(out_dir, 'file_list.pkl')
    with open(new_fl, 'xb') as fh:
        fh.write(pickled)
        fh.flush()
        os.fsync(fh.fileno())
    fsync_path(out_dir)
    final_used = used_bytes(out_dir)

    h5_bytes, src_bytes = os.path.getsize(new_h5), os.path.getsize(src_h5)
    mb = 1e6
    return {'root_id': rid, 'samples': len(keys), 'src_h5_bytes': src_bytes, 'new_h5_bytes': h5_bytes,
            'src_h5_sha256': root['artifact_sha256'], 'new_h5_sha256': sha256_file(new_h5),
            'hdf5_version': h5py.version.hdf5_version, 'limit_bytes': limit, 'gate_checks': gate.checks,
            'max_used_bytes': gate.max_used, 'max_check_bytes': gate.max_total, 'final_used_bytes': final_used,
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
    roots = all_roots = load_roots(read_checked(a.roots_table, a.roots_table_sha256, 'roots table'))
    order = manifest_order(read_checked(a.manifest, a.manifest_sha256, 'manifest'), roots)
    if a.root:
        unknown = set(a.root) - {r['root_id'] for r in roots}
        if unknown:
            raise RepackError('unknown roots %s' % sorted(unknown))
        roots = [r for r in roots if r['root_id'] in a.root]
    if not os.path.isdir(a.out_base):
        raise RepackError('out_base %s is not an existing directory' % a.out_base)
    table_ids = {r['root_id'] for r in all_roots}
    for r in roots:
        out = safe_out_dir(r['root_id'], a.out_base, table_ids)
        if os.path.lexists(out):
            raise RepackError('root %s: output %s already exists' % (r['root_id'], out))
    start, total = time.time(), 0
    for r in roots:
        row = repack_root(r, order[r['root_id']], a.out_base, a.max_allocated_bytes, table_ids)
        total += row['new_h5_bytes']
        print(json.dumps(row, sort_keys=True), flush=True)
    wall = time.time() - start
    print(json.dumps({'kind': 'summary', 'roots': len(roots), 'new_h5_bytes': total, 'wall_s': round(wall, 3)}), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main())

```


---

## File: `verify_repack.py` (SHA-256 84c8883a2a88f3d07278c069fa408227493ba8372b203300eb7970dd7f13c85d)

```python
#!/usr/bin/env python3
"""CL104r1 verify: check repacked roots against the originals.  Independent of repack_h5.py (shares no code with it).

Two modes, exactly one per run:
--order-only  reads the roots table, the manifest and the 20 ORIGINAL file_list.pkl (SHA-checked), no H5 at all:
              np.random.seed(20261006), then per root in table order np.random.shuffle(list(file_list.items())) as upstream
              base_dataset.py line 528 does; the keys so produced, root after root, must equal the manifest row by row.
--root ID     one root only, and only that root's files are hashed.  Passing it does NOT check the order: --order-only
              on the same inputs must pass as well.
              * its own manifest rows: exactly 4 fields, the table's artifact_sha256, h5_name 0.h5, h_count rows, and
                the same key set as the original file_list;
              * storage: every top-level key and group member of the new 0.h5 is a hard link; every dataset (original and
                new) is contiguous or compact with no external storage; no original group (root included) tracks link
                or attribute creation order (member order is not compared: the consumer reads by name);
              * the new file_list is read once as bytes, hashed and unpickled from those bytes; the new 0.h5 is hashed
                before and after the check and must not change;
              * original file_list: every value a dict; every h5_path resolves (realpath) to h5_dir/0.h5;
              * new file_list: same keys in the same order; values dicts with the same field names in the same order;
                h5_path absolute and resolving to the new 0.h5; every other field equal (supported types only: str,
                bytes, int, float, bool, unstructured numeric or bool numpy scalars/arrays without dtype metadata;
                floats bitwise);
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
        if type(x) in (str, bytes, int, float, bool):
            return True
        return ((isinstance(x, np.generic) or type(x) is np.ndarray) and x.dtype.fields is None
                and x.dtype.kind in 'biuf' and x.dtype.metadata is None)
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
        elif not os.path.isabs(new['h5_path']):
            P.add('new file_list key %s: h5_path %r is not absolute' % (k, new['h5_path']))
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


def layout_problem(ds):
    """Only contiguous or compact storage inside the file itself: no virtual, chunked-elsewhere or external storage."""
    plist = ds.id.get_create_plist()
    if plist.get_layout() not in (h5py.h5d.CONTIGUOUS, h5py.h5d.COMPACT):
        return 'layout %d is not contiguous or compact' % plist.get_layout()
    if plist.get_external_count() != 0:
        return 'has %d external storage files' % plist.get_external_count()
    return None


def creation_order_problem(group):
    plist = group.id.get_create_plist()
    if plist.get_link_creation_order() or plist.get_attr_creation_order():
        return 'link or attribute creation order tracking is enabled'
    return None


def check_manifest_rows(root, rows, old_list, P):
    """--root checks its own manifest rows: 4 fields, the table's artifact SHA, 0.h5, h_count rows, the original key set."""
    for n, row in enumerate(rows):
        if set(row) != set(ROW_KEYS):
            P.add('manifest row %d of root %s has fields %s' % (n, root['root_id'], sorted(row)))
        elif row['artifact_sha256'] != root['artifact_sha256'] or row['h5_name'] != H5_NAME:
            P.add('manifest row %d of root %s names %s/%s, roots table has %s/%s' % (
                n, root['root_id'], row['h5_name'], row['artifact_sha256'], H5_NAME, root['artifact_sha256']))
    if len(rows) != root['h_count']:
        P.add('manifest has %d rows for root %s, h_count %d' % (len(rows), root['root_id'], root['h_count']))
    keys = {row.get('record_key') for row in rows}
    if keys != set(old_list):
        P.add('manifest key set of root %s differs from the original file_list (%d only in manifest, %d only in file_list)' % (
            root['root_id'], len(keys - set(old_list)), len(set(old_list) - keys)))


def check_root(root, rows, new_dir, old_list):
    rid, P, zero, drift = root['root_id'], Problems(), 0, []
    keys = [row.get('record_key') for row in rows]
    old_h5 = os.path.join(root['h5_dir'], H5_NAME)
    new_h5, new_fl = os.path.join(new_dir, H5_NAME), os.path.join(new_dir, 'file_list.pkl')
    h5_sha_before = file_sha(new_h5)
    with open(new_fl, 'rb') as fh:
        new_fl_bytes = fh.read()
    new_fl_sha = hashlib.sha256(new_fl_bytes).hexdigest()
    new_list = pickle.loads(new_fl_bytes)
    check_manifest_rows(root, rows, old_list, P)
    check_file_lists(old_list, new_list, old_h5, new_h5, P)

    last_end = None
    with h5py.File(old_h5, 'r') as old_f, h5py.File(new_h5, 'r') as new_f:
        for label, f in (('original', old_f), ('new', new_f)):
            names = set(f.keys())
            if names != set(keys):
                P.add('%s 0.h5 top level: %d objects not in the manifest (e.g. %s), %d manifest keys absent (e.g. %s)' % (
                    label, len(names - set(keys)), sorted(names - set(keys))[:1], len(set(keys) - names), sorted(set(keys) - names)[:1]))
        soft = {n for n in new_f.keys() if not isinstance(new_f.get(n, getlink=True), h5py.HardLink)}
        for n in sorted(soft):
            P.add('new 0.h5 top-level %s is a %s, not a hard link' % (n, type(new_f.get(n, getlink=True)).__name__))
        why = creation_order_problem(old_f)
        if why:
            P.add('original file root group: %s' % why)
        compare_attrs(old_f, new_f, 'file root group', P)
        for key in keys:
            if key in soft:
                continue
            if key not in old_f or key not in new_f:
                P.add('key %s: group missing in %s 0.h5' % (key, 'original' if key not in old_f else 'new'))
                continue
            og, ng = old_f[key], new_f[key]
            if not isinstance(og, h5py.Group) or not isinstance(ng, h5py.Group):
                P.add('key %s: not a group' % key)
                continue
            why = creation_order_problem(og)
            if why:
                P.add('original key %s: %s' % (key, why))
            compare_attrs(og, ng, 'key %s' % key, P)
            if set(og.keys()) != set(ng.keys()):
                P.add('key %s: dataset names differ: original %s, new %s' % (key, sorted(og.keys()), sorted(ng.keys())))
            large, small = [], []
            for name in sorted(set(og.keys()) & set(ng.keys())):
                link = ng.get(name, getlink=True)
                if not isinstance(link, h5py.HardLink):
                    P.add('key %s member %s: a %s, not a hard link' % (key, name, type(link).__name__))
                    continue
                od, nd = og[name], ng[name]
                if not isinstance(od, h5py.Dataset) or not isinstance(nd, h5py.Dataset):
                    P.add('key %s dataset %s: not a dataset' % (key, name))
                    continue
                bad = [(label, layout_problem(ds)) for label, ds in (('original', od), ('new', nd)) if layout_problem(ds)]
                for label, why in bad:
                    P.add('key %s dataset %s: %s %s' % (key, name, label, why))
                if bad:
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

    h5_sha_after = file_sha(new_h5)
    if h5_sha_after != h5_sha_before:
        P.add('new 0.h5 changed during the check: SHA-256 %s before, %s after' % (h5_sha_before, h5_sha_after))
    return {'root_id': rid, 'samples': len(keys), 'old_h5_sha256': root['artifact_sha256'],
            'old_file_list_sha256': root['file_list_sha256'], 'new_file_list_sha256': new_fl_sha,
            'new_h5_sha256': h5_sha_before, 'zero_storage_datasets': zero, 'small_data_drift': drift_stats(drift),
            'hdf5_version': h5py.version.hdf5_version, 'note': '--root passing does not check the order; --order-only on the same inputs must pass too',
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
    mismatched, first = 0, []
    for i in range(min(len(replay), len(manifest))):
        if replay[i] != manifest[i]:
            mismatched += 1
            if len(first) < MAX_LISTED:
                first.append(i)
    expected_n = table.get('n', sum(r['h_count'] for r in roots))
    return {'kind': 'order_replay', 'seed': SEED, 'replay_rows': len(replay), 'manifest_rows': len(manifest),
            'expected_rows': expected_n, 'mismatched_rows': mismatched, 'first_mismatches': first,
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
        own_rows = [m for m in rows if m.get('root_id') == r['root_id']]
        row = check_root(r, own_rows, os.path.join(a.new_base, r['root_id']), load_old_list(r))
    print(json.dumps(row, sort_keys=True), flush=True)
    print(json.dumps({'kind': 'verdict', 'mode': 'order-only' if a.order_only else 'root', 'root': a.root, 'passed': row['passed']}), flush=True)
    return 0 if row['passed'] else 1


if __name__ == '__main__':
    sys.exit(main())

```


---

## File: `compare_manifest_identity.py` (SHA-256 93cae7ff97e500d2fda21a0efb0437efd43b39fa621ac2ac30fe8dc53ce2fd27)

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
    mismatched, first = 0, []
    for i in range(min(len(old), len(new))):
        if ident(old[i]) != ident(new[i]):
            mismatched += 1
            if len(first) < MAX_LISTED:
                first.append(i)
    pairs = {}
    for o, n in zip(old, new):
        pairs.setdefault(o['root_id'], set()).add((o['artifact_sha256'], n['artifact_sha256']))
    not_unique = sorted(root for root, s in pairs.items() if len(s) != 1)
    passed = len(old) == len(new) and not mismatched and not not_unique
    print(json.dumps({'kind': 'identity', 'old_rows': len(old), 'new_rows': len(new), 'mismatched_rows': mismatched,
                      'first_mismatches': first, 'roots_not_unique': not_unique,
                      'mapping': {root: sorted(s) for root, s in pairs.items()}, 'passed': passed}, sort_keys=True))
    return 0 if passed else 1


if __name__ == '__main__':
    sys.exit(main())

```


---

## File: `REPORT_CL106r1.md` (SHA-256 cdfdf48f34ac08cc32300e0b785eb017f6db9f06fd45c749cea56c8578b4e821)

```markdown
# CL106r1 报告：重排作业（试点＋其余 19 根），本地开发

PROMPT：`cl104_repack/PROMPT_CL106r1_repack_job_local.md`，SHA-256 `381eb623…e9e1d3`（本机复算一致）。
- 第一版报告（`90365913…`）在第 1 节停下；审查方对它作出 5 条裁定，第二版（`9bf7448f…`）按裁定开发。
- 本版（第三版）按用户 2026-11-06「CL104r2 已交付」的指示，把绑定改到 CL104r2，适配接口变化，并用真实数字核算上限余量。裁定逻辑没有改。
- `FINAL_SHA_CL104r2.txt` 复算＝`e63d150e…96fc`，其中 `repack_h5.py` `a099173c…`、`verify_repack.py` `84c8883a…` 两项本机复算一致。
未连接服务器，未读真实数据。路径相对 `D:\Codex\2026-10-23\`，P＝`/mnt/disk1/thsxw/unitraj_av2_v1`。

## 0. 结论
- 第 6 节的 8 个文件都已交付。在 WSL 中，本作业的 8 条测试与 CL104r2 的 25 条测试都通过（§5）。
- 已改绑到 CL104r2，四个 stdin SHA 重新算过（§4）：两个启动 SHA 变了；两个状态读取 SHA 重算后不变，原因是它们的 payload 不含代码文件。
- 上限核算（§3）：上限（预占 − 256 MiB）≥ 原占用＋单 group 上界（含 64 KiB）＋C，20 根都成立。最小余量在 0001：140,299,532 B（1.299%，该根 0.h5 为估值）；有实测大小的 16 根余量在 1.595%–1.695%。
- 两份申请均**未批准**；没有用过 SSH。

## 1. 账本协议事实（第 1 节，与第二版相同，从略）
- 客户端：`ledger_client.py` `b048aabe`，只用标准库，不改即可导入。它没有 `settimeout`／`setblocking`（`:26-38`），所以 `socket.setdefaulttimeout(120)` 对它生效。作业加载前核 SHA，并再查一次这两个词（`job_repack.py:171-185`）。
- 服务端：账本 `0ac22a28`（＝81af7620＋第 218 行），配置 `123d9714`。
  - `task_id` 是 UNIQUE（:271）；`output_root` 须在 P 之下（:63-68、:399）。
  - commit 的字节由客户端计量（:455-464）；`artifacts.path` 是 UNIQUE（:277）。
  - 超出预占的量在每一步都会被拒（:440-442、:461-462、:481-482、:540-541）。
  - 预占不绑定进程（:270-275）。
- 旧驱动没有按 task_id 对账的约定（`serial_driver.py:1333-1335`、`:797-822`）。各条的逐行证据见第二版 §1。

## 2. 裁定与 CL104r2 接口的落实（`job_repack.py`）
1. **对账**（`:418-449`，未改）：
   - `reserve` 出错：读一次 status，按 task_id 查。ACTIVE 且五个字段都相符 → 接管 token；查不到 → `stopped_reserve_unconfirmed`；不符 → `stopped_reserve_mismatch`。
   - `commit` 出错：按 token 查。COMMITTED → 继续；ACTIVE → `stopped_commit_unconfirmed`，不 hold；其他 → `stopped_commit_state_unexpected`。
   - 我补的两处：status 本身也失败时，记为对应的「unconfirmed」；同一 task_id 或 token 出现多行，就停。
2. **超时**：`main()` 里调用 `socket.setdefaulttimeout(120)`（`:620`）。
3. **超额**：上限＝R − 256 MiB（`:342-347`）。出错后（`:451-468`）：关闭所有 HDF5 文件，量 `tree_state`；≤ R 就 hold，否则 `stopped_overrun_unbillable`。
   - **CL104r2 起，`OverrunStop` 在越过上限之前抛出**：每次写之前检查 U＋界＋C ≤ 上限，不满足就不再写（`repack_h5.py:113-130`、`:190-206`）。作业这边的处理不变；测试 3 另断言错误文字是事前停的那一句。
4. **component 与 `authorize_write(0, R)`**（`:376`，照 `serial_driver.py:856-857`）未改。
5. **CL104r2 的另两处接口变化**：
   - `repack_root()` 现在会核 root_id 属于根表，并且是单一安全路径分量（`repack_h5.py:143-155`）。作业只调用 `main()`，传入的就是根表的 root_id，所以不用改。
   - `--root` 有了自身的清单行校验，并要求与同一输入的 `--order-only` 同时通过（CL104r2 第 13 条）。作业本来就在预检里用同一根表、同一清单跑 `--order-only`，不通过就停；单根核对只在之后进行。本版新增：把 `--order-only` 的结果连同根表 SHA、清单 SHA 记进每根的进度行与 done 记录（`:300`、`:410`），使两项通过有据可查。进度行还收录了 CL104r2 的 gate 字段（`limit_bytes`、`gate_checks`、`max_used_bytes`、`max_check_bytes`、`final_used_bytes`）。

## 3. 上限核算（真实数字；算术在 scratchpad 的 `margin.py`，不属于交付件）
- 公式：R＝原占用＋⌈原占用×2%⌉（取整到 MiB）＋256 MiB；上限＝R − 256 MiB。须满足：上限 ≥ 原占用＋G＋C，余量＝两者之差。
  - G＝单 group 存储上界＋64 KiB（同 `repack_h5.group_bound`）。
  - C＝64 MiB＋P＋8 KiB。
- 原占用＝0.h5 与 file_list.pkl 各按 4 KiB 取整后相加，用来代替 `st_blocks`（`st_blocks` 本地没有读数）。
  - 大小来源：CSHA 读数 `tpack_cshar1/…/1ae8dbcca428bc1b_results.jsonl`（`459ad071`）的 `stat_after.size`。16 个 0.h5 与 20 个 file_list.pkl 是实测。
  - 0001、0006-r2、0007、0008 四根的 0.h5 是估值：取 16 根平均每样本 684,252 B，乘以 `h_count`（同 REPORT_CL104 §5）。
- G 上界：按 CL103 `KEY_USAGE_REPORT.md` §1 的固定形状逐键相乘（dtype 是 CL103 推断的，未实读）。
  - 19 个数值键按 float32／int64／bool 计，共 675,371 B。
  - `center_objects_world`、`map_center`、`center_gt_trajs_src` 按 float64 再加 3,292 B；3 个字符串键各按 256 B 计。
  - 合计 679,431 B，G＝744,967 B。作为旁证，磁盘上平均每样本 684,252 B，含元数据。
- P 估计（偏大）：原 file_list.pkl 字节数＋16 B×样本数。路径 `/data/h5/` 换成 `/data/h5_trainorder/` 多 11 B；即使每项各存一份路径字符串，再给 5 B 的 opcode 或 memo 余量。
- 按根列出（单位 B；带 * 的是 0.h5 估值）：

| 根 | 原占用 | P 估计 | C | 上限 | 需要 | 余量 | 余量/原占用 |
|---|---|---|---|---|---|---|---|
| 0001* | 10,800,668,672 | 8,893,677 | 76,010,733 | 11,017,723,904 | 10,877,424,372 | 140,299,532 | 1.299% |
| 0002 | 25,536,708,608 | 19,318,057 | 86,435,113 | 26,048,413,696 | 25,623,888,688 | 424,525,008 | 1.662% |
| 0003-r2 | 25,468,956,672 | 18,632,509 | 85,749,565 | 25,978,564,608 | 25,555,451,204 | 423,113,404 | 1.661% |
| 0004 | 23,212,064,768 | 16,852,083 | 83,969,139 | 23,676,583,936 | 23,296,778,874 | 379,805,062 | 1.636% |
| 0005 | 23,478,464,512 | 18,475,813 | 85,592,869 | 23,948,226,560 | 23,564,802,348 | 383,424,212 | 1.633% |
| 0006-r2* | 28,487,254,016 | 23,031,581 | 90,148,637 | 29,057,679,360 | 28,578,147,620 | 479,531,740 | 1.683% |
| 0007* | 26,063,589,376 | 19,510,296 | 86,627,352 | 26,585,780,224 | 26,150,961,695 | 434,818,529 | 1.668% |
| 0008* | 22,999,429,120 | 15,937,080 | 83,054,136 | 23,459,753,984 | 23,083,228,223 | 376,525,761 | 1.637% |
| 0009 | 24,297,623,552 | 18,003,219 | 85,120,275 | 24,784,162,816 | 24,383,488,794 | 400,674,022 | 1.649% |
| 0010 | 24,089,038,848 | 18,745,141 | 85,862,197 | 24,571,383,808 | 24,175,646,012 | 395,737,796 | 1.643% |
| 0011 | 23,897,653,248 | 16,908,568 | 84,025,624 | 24,375,803,904 | 23,982,423,839 | 393,380,065 | 1.646% |
| 0012 | 23,968,890,880 | 17,681,112 | 84,798,168 | 24,449,138,688 | 24,054,434,015 | 394,704,673 | 1.647% |
| 0013 | 23,244,083,200 | 16,716,831 | 83,833,887 | 23,709,650,944 | 23,328,662,054 | 380,988,890 | 1.639% |
| 0014 | 24,256,999,424 | 17,760,842 | 84,877,898 | 24,742,490,112 | 24,342,622,289 | 399,867,823 | 1.648% |
| 0015 | 29,969,219,584 | 23,819,012 | 90,936,068 | 30,569,005,056 | 30,060,900,619 | 508,104,437 | 1.695% |
| 0016 | 21,542,940,672 | 14,378,772 | 81,495,828 | 21,973,905,408 | 21,625,181,467 | 348,723,941 | 1.619% |
| 0017 | 29,150,609,408 | 24,151,239 | 91,268,295 | 29,734,666,240 | 29,242,622,670 | 492,043,570 | 1.688% |
| 0018 | 25,853,943,808 | 20,468,072 | 87,585,128 | 26,371,940,352 | 25,942,273,903 | 429,666,449 | 1.662% |
| 0019 | 25,463,812,096 | 19,633,562 | 86,750,618 | 25,973,420,032 | 25,551,307,681 | 422,112,351 | 1.658% |
| 0020 | 21,542,621,184 | 19,553,287 | 86,670,343 | 21,973,585,920 | 21,630,036,494 | 343,549,426 | 1.595% |

- 余量的含义（推断）：新 0.h5 最多可以比原 0.h5 大出余量这么多，gate 才会提前停（停时尚未越过上限，随后转 HELD）。
  - 核算里拿「原占用」代替检查时的 U，偏保守：U 不含 file_list，而原占用含。写 file_list 那一步只核 U＋P＋8 KiB，C 不再计入，更宽松。
  - CL104r2 §3 指出，给了上限时每个 group 之前都会 flush，新文件布局因此改变。若每次 flush 让 small-data 块与元数据块各浪费最多 2 KiB（推断，未实测），新文件最多多出 4 KiB×样本数：0001 约 64.6 MB（余量 140.3 MB），0015 约 179.3 MB（余量 508.1 MB），都在余量之内。
  - 0001 的 0.h5 是估值；如果它的实际每样本字节数比平均高 1.3% 以上，余量就会不够。

## 4. 绑定与 stdin（重做）
- `run_repack_start.py` 的 BINDINGS 改为：`FINAL_SHA_CL104r2.txt` `e63d150e…`、`repack_h5.py` `a099173c…`、`verify_repack.py` `84c8883a…`；PROMPT 与根表不变。payload 带的文件：`job_repack.py`（见 FINAL_SHA）、`repack_h5.py` `a099173c`、`verify_repack.py` `84c8883a`、根表 `8b6c1a8a`。
- 四个 stdin SHA-256（`runner_common_cl98.prepare` 计算；各 gate 的扫描、编译、绑定都没有问题）：

| gate | stdin SHA-256 | 与第二版相比 |
|---|---|---|
| 试点启动 | `414adead2954c853a157b9d6a0f032391e160dfa384c261f077375e930f80752`（173,329 B） | 变（原 47a4e9f6） |
| 其余启动 | `b3facb3fc756dca9fd67c87470a13117ef3517d076fbc73cb8cc151cc690a5ff`（173,317 B） | 变（原 4a0eeecf） |
| 试点状态 | `9149e1c2a900e0cc8097f65fb8d147047eafedcdeb5ad86392b6bb598a535f5f` | 重算后不变：payload 没有代码文件，远端仍是 4d016635 |
| 其余状态 | `a054957eba4714dfae1dac6f4a7a6c21cdc3251dac641ee4d0a79602f21f135c` | 同上 |

## 5. 测试（WSL Ubuntu 22.04.5，Python 3.10.12，numpy 1.21.5，h5py 3.6.0，HDF5 1.10.7）
- `cd /mnt/d/Codex/2026-10-23/task-5/cl104_repack && python3 -B -W error::ResourceWarning -m unittest -v tests/test_job_repack.py`：`Ran 8 tests in 5.133s`，`OK`。
- `python3 -B -m unittest -v tests/test_repack.py`（CL104r2，`725cb825`，没有改）：`Ran 25 tests in 4.818s`，`OK`。
- **本作业测试的改动**（总数仍为 8）：
  - 夹具配置里 `fixed_bytes` 由 256 MiB 改为 384 MiB；R − 上限仍是 256 MiB。原因：在 CL104r2 下，第一次跑有 6 条失败，都是在第一次写之前就 `OverrunStop`。夹具的根只有约 100 KB，2% 取整后只有 1 MiB，装不下 C 里固定的 64 MiB。真实根上 2% 至少约 216 MB（§3），所以这是测试规模的问题，不是作业逻辑的问题。改的是测试配置；裁定逻辑与生产配置都没有动。
  - 测试 2 新增断言：gate 的 `max_check_bytes` 与 `final_used_bytes` 都 ≤ 上限；done 记录中 `--order-only` 为通过，且所用根表 SHA、清单 SHA 与本根相同。
  - 测试 3 新增断言：`OverrunStop` 的错误文字是事前停的那一句（`nothing more written`）。
- 其余设计同第二版：真实的 `LedgerScheduler` 81af7620、可丢回复的替身客户端、真实的 repack 与 verify 子进程；rev10 读取一轮用桩函数代替。
- 变异检查重跑（scratchpad）：7 处变异仍全部被目标测试抓到。真客户端经 socket 连真账本的演练重跑：预检全部通过，因 WSL free 低于 4 TB 停为 `stopped_budget_gate`，没有调用 reserve。

## 6. 没有验证的
- 服务器上 h5py 3.16 与 HDF5 的行为、flush 后的真实布局与大小、约 3.5 万次 flush 的耗时（CL104r2 §3 也没有测过）、mincore 与 rev10 读取一轮的真实结果，都没有覆盖。
- §3 中 4 根的 0.h5 是估值；G 的 dtype 是推断的；P 是偏大的估计；`st_blocks` 本地没有读数。
- 账本守护进程 2830719 是否还在：未读。

## 7. 状态
交付完成，已停。两份申请未批准；没有连接服务器。

```


---

## File: `job_repack.py` (SHA-256 357a84f4dfc426ed6d1796ff0a6f575da02dc0b2de2a0703394586f6ae6e8303)

```python
#!/usr/bin/env python3
"""CL106r1 repack job: the detached job one start runner launches.  Phase pilot repacks the pilot root and compares the
real read path; phase rest repacks the other roots in roots-table order.  One reservation at a time.

argv: job_repack.py JOB_DIR   (JOB_DIR/job.json is the job payload the start runner wrote)
Writes only: JOB_DIR/{rows.jsonl, terminal.json, order_only.jsonl, order_only.stderr}, <write_domain>/{done,verify,pilot}/...,
and through repack_h5 one <out_base>/<root_id>/ per root.  Deletes nothing, signals nothing, never touches a GPU.

Ledger protocol: REPORT_CL106r1.md section 1 and the reviewer's rulings on it:
* task_id <task_prefix><root_id>-<attempt>; component h5_trainorder_repack; stage autobot_h5.
* socket.setdefaulttimeout(120) in main(): ledger_client.py b048aabe sets no timeout of its own and never resets one
  (checked again at load: the client source must not contain settimeout or setblocking).
* reserve raises or times out: no retry; one status, row by task_id: ACTIVE with the same output_root, bytes, stage
  and component -> take its token; no row -> stopped_reserve_unconfirmed; any other row -> stopped_reserve_mismatch.
* after the reservation, authorize_write(0, R) as the old driver did (cl83_driver_v4_1/serial_driver.py:856-857).
* repack in this process with --max-allocated-bytes R - 256 MiB.  repack_h5 (CL104r2 a099173c) checks before every write
  (U + bound + C <= limit) and raises OverrunStop before the limit is crossed.  OverrunStop or any other error: close every
  HDF5 file, measure; <= R -> hold (terminal held); > R -> stopped_overrun_unbillable, no hold.
* verify --root counts only together with --order-only on the same roots table and manifest (CL104r2 item 13): the job
  runs --order-only in its precheck and records it in every root's progress row and done record.
* commit raises or times out: one status, row by token: COMMITTED -> success; ACTIVE -> stopped_commit_unconfirmed
  (no hold); anything else -> stopped_commit_state_unexpected.
Terminal states: stopped_precheck, stopped_budget_gate, stopped_reservation_busy, stopped_reserve_unconfirmed,
stopped_reserve_mismatch, held, stopped_hold_unconfirmed, stopped_overrun_unbillable, stopped_commit_unconfirmed,
stopped_commit_state_unexpected, verify_failed, deadline_after_<root_id>, pilot_completed, completed_verified, error.
COMMITTED only says the space is billed; it does not say the data is accepted."""
import contextlib
import ctypes
import hashlib
import importlib
import io
import json
import os
import socket
import subprocess
import sys
import time

MIB, GIB = 1 << 20, 1 << 30
CLIENT_TIMEOUT_S = 120
CHUNK = 16 << 20


class Stop(Exception):
    """The job ends in this terminal state; detail says why."""

    def __init__(self, state, **detail):
        super().__init__(state)
        self.state, self.detail = state, detail


def sha_bytes(data):
    return hashlib.sha256(data).hexdigest()


def sha_file(path):
    digest = hashlib.sha256()
    with open(path, 'rb') as fh:
        for block in iter(lambda: fh.read(CHUNK), b''):
            digest.update(block)
    return digest.hexdigest()


def write_new(path, data):
    with open(path, 'xb') as fh:
        fh.write(data)
        fh.flush()
        os.fsync(fh.fileno())


def json_bytes(obj):
    return (json.dumps(obj, sort_keys=True, indent=1, default=repr) + '\n').encode('utf-8')


def tree_state(root):
    """The root itself and every entry below it, st_blocks x 512, as the ledger's _tree_state counts (81af7620 :84-110)."""
    rows, total = [], 0
    for base, dirs, names in os.walk(root):
        dirs.sort()
        for name in [''] + sorted(dirs) + sorted(names) if base == root else sorted(dirs) + sorted(names):
            path = os.path.join(base, name) if name else base
            st = os.lstat(path)
            if os.path.islink(path):
                raise RuntimeError('symlink in %s: %s' % (root, path))
            total += st.st_blocks * 512
            rows.append((os.path.relpath(path, root), st.st_size, st.st_blocks * 512, st.st_mtime_ns))
    return {'allocated_bytes': total, 'entries': len(rows), 'state_sha256': sha_bytes(json.dumps(rows).encode('utf-8'))}


def sha256_manifest(root):
    """Same definition as d_parent.sha256_manifest (1f6d777b :32-40), the commit sha256 of the old driver."""
    digest = hashlib.sha256()
    files = []
    for base, _dirs, names in os.walk(root):
        files += [os.path.join(base, n) for n in names]
    for path in sorted(files, key=lambda p: os.path.relpath(p, root).replace(os.sep, '/')):
        digest.update(os.path.relpath(path, root).replace(os.sep, '/').encode('utf-8') + b'\0')
        with open(path, 'rb') as fh:
            for block in iter(lambda: fh.read(1 << 20), b''):
                digest.update(block)
    return digest.hexdigest()


def reservation_for(orig, percent, fixed):
    """orig + (orig x percent%, rounded up to whole MiB) + fixed."""
    part = -(-orig * percent // 100)
    return orig + -(-part // MIB) * MIB + fixed


def budget_gate(status, stage, reservation, floor):
    u = status['stages'][stage]
    projected = u['committed_bytes'] + u['reserved_bytes'] + u['fixed_overhead_bytes'] + reservation
    disk = status['current_free_bytes'] - status['inflight_unwritten_bytes'] - reservation
    return {'stage': stage, 'cap_bytes': u['cap_bytes'], 'committed_bytes': u['committed_bytes'], 'reserved_bytes': u['reserved_bytes'],
            'fixed_overhead_bytes': u['fixed_overhead_bytes'], 'reservation_bytes': reservation, 'projected_bytes': projected,
            'current_free_bytes': status['current_free_bytes'], 'inflight_unwritten_bytes': status['inflight_unwritten_bytes'],
            'free_after_bytes': disk, 'floor_bytes': floor, 'ok': projected <= u['cap_bytes'] and disk >= floor}


def close_h5():
    """Close every HDF5 file still open in this process; returns how many were open."""
    import h5py
    ids = h5py.h5f.get_obj_ids(h5py.h5f.OBJ_ALL, h5py.h5f.OBJ_FILE)
    for fid in ids:
        h5py.File(fid).close()
    left = h5py.h5f.get_obj_count(h5py.h5f.OBJ_ALL, h5py.h5f.OBJ_FILE)
    if left:
        raise RuntimeError('%d HDF5 files still open after closing' % left)
    return len(ids)


def resident_fraction(path):
    """Share of the file's pages in the page cache, by mincore(2) over a read-only shared mapping (ctypes)."""
    libc = ctypes.CDLL(None, use_errno=True)
    libc.mmap.restype = ctypes.c_void_p
    libc.mmap.argtypes = [ctypes.c_void_p, ctypes.c_size_t, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_long]
    libc.munmap.argtypes = [ctypes.c_void_p, ctypes.c_size_t]
    libc.mincore.argtypes = [ctypes.c_void_p, ctypes.c_size_t, ctypes.POINTER(ctypes.c_ubyte)]
    size = os.path.getsize(path)
    page = os.sysconf('SC_PAGE_SIZE')
    pages = (size + page - 1) // page
    if pages == 0:
        return {'path': path, 'bytes': 0, 'pages': 0, 'resident_pages': 0, 'fraction': 0.0}
    fd = os.open(path, os.O_RDONLY)
    try:
        addr = libc.mmap(None, size, 1, 1, fd, 0)  # PROT_READ, MAP_SHARED
        if addr is None or addr == ctypes.c_void_p(-1).value:
            raise OSError(ctypes.get_errno(), 'mmap %s' % path)
        try:
            vec = (ctypes.c_ubyte * pages)()
            if libc.mincore(addr, size, vec) != 0:
                raise OSError(ctypes.get_errno(), 'mincore %s' % path)
            resident = sum(b & 1 for b in bytes(vec))
        finally:
            libc.munmap(addr, size)
    finally:
        os.close(fd)
    return {'path': path, 'bytes': size, 'pages': pages, 'resident_pages': resident, 'fraction': resident / pages}


def cached_kib():
    try:
        with open('/proc/meminfo', 'rb') as fh:
            text = fh.read().decode('ascii', 'replace')
    except OSError:
        return None
    rows = [line.split() for line in text.splitlines() if line.startswith('Cached:')]
    return int(rows[0][1]) if rows else None


def load_client(led):
    """ledger_client.py from its server directory, unchanged, after its SHA and the no-timeout-reset check."""
    path = os.path.join(led['client_dir'], 'ledger_client.py')
    with open(path, 'rb') as fh:
        data = fh.read()
    if sha_bytes(data) != led['client_sha256']:
        raise RuntimeError('%s: SHA-256 %s, expected %s' % (path, sha_bytes(data), led['client_sha256']))
    for word in ('settimeout', 'setblocking'):
        if word in data.decode('utf-8'):
            raise RuntimeError('%s contains %s: the default timeout could be reset' % (path, word))
    sys.path.insert(0, led['client_dir'])
    module = importlib.import_module('ledger_client')
    if os.path.realpath(module.__file__) != os.path.realpath(path):
        raise RuntimeError('ledger_client imported from %s, not %s' % (module.__file__, path))
    return module.LedgerClient(led['endpoint'])


class Job:
    def __init__(self, cfg, client=None, clock=time.monotonic, sleep=time.sleep):
        self.cfg, self.client, self.clock, self.sleep = cfg, client, clock, sleep
        self.led = cfg['ledger']
        self.jd, self.wd = cfg['job_dir'], cfg['write_domain']
        self.where = {'root': None, 'step': 'start'}
        self.orig, self.t0, self.order_only = {}, clock(), None

    # --- records -------------------------------------------------------------------------------------------------
    def log(self, kind, **row):
        row = dict(row, kind=kind, t_unix=time.time(), elapsed_s=round(self.clock() - self.t0, 3))
        with open(os.path.join(self.jd, 'rows.jsonl'), 'ab') as fh:
            fh.write((json.dumps(row, sort_keys=True, default=repr) + '\n').encode('utf-8'))
            fh.flush()
            os.fsync(fh.fileno())
        return row

    def at(self, root, step):
        self.where = {'root': root, 'step': step}

    def done_path(self, rid):
        return os.path.join(self.wd, 'done', rid + '.json')

    def task_id(self, rid):
        return '%s%s-%s' % (self.led['task_prefix'], rid, self.cfg['attempt'])

    def status(self):
        return self.client.status()

    def row_by(self, status, key, value):
        rows = [r for r in status['reservations'] if r.get(key) == value]
        if len(rows) > 1:
            raise Stop('stopped_reserve_mismatch', reason='%d ledger rows with %s %s' % (len(rows), key, value))
        return rows[0] if rows else None

    # --- the run -------------------------------------------------------------------------------------------------
    def run(self):
        try:
            roots, todo = self.precheck()
            for n, root in enumerate(todo):
                self.one_root(root)
                if self.cfg['phase'] == 'rest' and n + 1 < len(todo) and self.clock() - self.t0 >= self.cfg['deadline_s']:
                    raise Stop('deadline_after_' + root['root_id'], remaining=[r['root_id'] for r in todo[n + 1:]],
                               deadline_s=self.cfg['deadline_s'])
            if self.cfg['phase'] == 'pilot':
                self.at(self.cfg['pilot_root'], 'pilot_compare')
                self.pilot_compare(roots)
                state = 'pilot_completed'
            else:
                state = 'completed_verified'
            self.end(state, note='COMMITTED is space only; acceptance needs the user-signed freeze equivalence record')
            return 0
        except Stop as stop:
            self.end(stop.state, **stop.detail)
            return 0
        except Exception as exc:
            self.end('error', where=self.where, error='%s: %s' % (type(exc).__name__, exc))
            raise

    def end(self, state, **detail):
        record = {'state': state, 'phase': self.cfg['phase'], 'where': self.where, 'detail': detail, 't_unix': time.time(),
                  'elapsed_s': round(self.clock() - self.t0, 3)}
        self.log('terminal', state=state)
        write_new(os.path.join(self.jd, 'terminal.json'), json_bytes(record))

    # --- 2.1 -----------------------------------------------------------------------------------------------------
    def precheck(self):
        c = self.cfg
        self.at(None, 'precheck')
        for sub in ('done', 'verify', 'pilot'):
            os.makedirs(os.path.join(self.wd, sub), exist_ok=True)
        try:
            smi = subprocess.run(c['nvidia_smi'], stdin=subprocess.DEVNULL, capture_output=True, timeout=120)
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise Stop('stopped_precheck', reason='nvidia-smi could not run: %r' % exc)
        self.log('nvidia_smi', returncode=smi.returncode, stdout=smi.stdout.decode('utf-8', 'replace')[-4000:],
                 stderr=smi.stderr.decode('utf-8', 'replace')[-2000:])
        if smi.returncode != 0:
            raise Stop('stopped_precheck', reason='nvidia-smi returned %d' % smi.returncode)
        try:
            if self.client is None:
                self.client = load_client(self.led)
            st = self.status()
        except Exception as exc:
            raise Stop('stopped_precheck', reason='ledger client or status', error='%s: %s' % (type(exc).__name__, exc))
        self.log('ledger_status', stage=st['stages'].get(self.led['stage']), current_free_bytes=st['current_free_bytes'],
                 inflight_unwritten_bytes=st['inflight_unwritten_bytes'],
                 non_terminal=[r for r in st['reservations'] if r['state'] in ('ACTIVE', 'HELD')])
        with open(c['roots_table'], 'rb') as fh:
            table_bytes = fh.read()
        if sha_bytes(table_bytes) != c['roots_table_sha256']:
            raise Stop('stopped_precheck', reason='roots table SHA %s' % sha_bytes(table_bytes))
        roots = json.loads(table_bytes.decode('utf-8'))['roots']
        got = sha_file(c['manifest'])
        if got != c['manifest_sha256']:
            raise Stop('stopped_precheck', reason='manifest SHA %s, expected %s' % (got, c['manifest_sha256']))
        for r in roots:
            self.at(r['root_id'], 'precheck_original')
            h5, fl = os.path.join(r['h5_dir'], '0.h5'), os.path.join(r['h5_dir'], 'file_list.pkl')
            row = {'root_id': r['root_id'], 'h5_allocated': os.stat(h5).st_blocks * 512, 'file_list_allocated': os.stat(fl).st_blocks * 512,
                   'h5_bytes': os.path.getsize(h5)}
            row.update(h5_sha_equal=sha_file(h5) == r['artifact_sha256'], file_list_sha_equal=sha_file(fl) == r['file_list_sha256'])
            self.log('original', **row)
            if not (row['h5_sha_equal'] and row['file_list_sha_equal']):
                raise Stop('stopped_precheck', reason='root %s: original SHA differs from the roots table' % r['root_id'])
            self.orig[r['root_id']] = row['h5_allocated'] + row['file_list_allocated']
        self.at(None, 'verify_order_only')
        rc, out = self.verify(['--order-only'], os.path.join(self.jd, 'order_only'))
        self.log('order_only', returncode=rc, **out)
        if rc != 0:
            raise Stop('stopped_precheck', reason='verify_repack --order-only returned %d' % rc)
        # CL104r2: --root passing does not cover the order; it counts only with --order-only passing on the same inputs.
        self.order_only = dict(out, returncode=rc, passed=True, roots_table_sha256=c['roots_table_sha256'], manifest_sha256=c['manifest_sha256'])
        self.at(None, 'precheck_outputs')
        ids = [r['root_id'] for r in roots]
        if c['pilot_root'] not in ids:
            raise Stop('stopped_precheck', reason='pilot root %s is not in the roots table' % c['pilot_root'])
        phase_roots = [r for r in roots if (r['root_id'] == c['pilot_root']) == (c['phase'] == 'pilot')]
        existing = sorted(os.listdir(c['out_base']))
        for name in existing:
            problem = self.recorded_problem(name, st, ids)
            if problem:
                raise Stop('stopped_precheck', reason='existing %s: %s' % (os.path.join(c['out_base'], name), problem))
        todo = []
        for r in phase_roots:
            if r['root_id'] in existing:
                continue
            if os.path.lexists(self.done_path(r['root_id'])):
                raise Stop('stopped_precheck', reason='root %s: a done record without its directory' % r['root_id'])
            if self.row_by(st, 'task_id', self.task_id(r['root_id'])) is not None:
                raise Stop('stopped_precheck', reason='task_id %s is already in the ledger' % self.task_id(r['root_id']))
            todo.append(r)
        self.log('precheck_passed', phase=c['phase'], skipped=[r['root_id'] for r in phase_roots if r['root_id'] in existing],
                 todo=[r['root_id'] for r in todo])
        return roots, todo

    def recorded_problem(self, name, status, ids):
        """An existing output directory is allowed only as a root this job recorded COMMITTED and verified."""
        if name not in ids:
            return 'not a root of the roots table'
        try:
            with open(self.done_path(name), 'rb') as fh:
                rec = json.loads(fh.read().decode('utf-8'))
        except FileNotFoundError:
            return 'not recorded by this job as COMMITTED and verified'
        if rec.get('verify_passed') is not True:
            return 'the record does not say verified'
        row = self.row_by(status, 'token', rec.get('token'))
        out = os.path.realpath(os.path.join(self.cfg['out_base'], name))
        if not row or row['state'] != 'COMMITTED' or row['task_id'] != rec.get('task_id') or row['output_root'] != out:
            return 'ledger row %r does not match the record' % (row,)
        return None

    # --- 2.2 -----------------------------------------------------------------------------------------------------
    def reservation(self, orig):
        m = self.cfg['margin']
        return reservation_for(orig, m['percent'], m['fixed_bytes'])

    def limit(self, reservation):
        return reservation - self.cfg['margin']['limit_headroom_bytes']

    def one_root(self, r):
        c, rid = self.cfg, r['root_id']
        out = os.path.join(c['out_base'], rid)
        task_id, reservation = self.task_id(rid), self.reservation(self.orig[rid])
        limit, steps = self.limit(reservation), {}
        t = self.clock()
        self.at(rid, 'status_gate')
        st = self.status()
        gate = budget_gate(st, self.led['stage'], reservation, self.led['floor_bytes'])
        self.log('budget_gate', root_id=rid, **gate)
        if not gate['ok']:
            raise Stop('stopped_budget_gate', root=rid, gate=gate)
        busy = [x for x in st['reservations'] if x['task_id'].startswith(self.led['task_prefix']) and x['state'] in ('ACTIVE', 'HELD')]
        if busy:
            raise Stop('stopped_reservation_busy', root=rid, rows=busy)
        steps['status_s'], t = self.clock() - t, self.clock()
        self.at(rid, 'reserve')
        try:
            res = self.client.reserve(task_id=task_id, stage=self.led['stage'], component=self.led['component'], output_root=out,
                                      bytes_requested=reservation)
            token, how = res['token'], 'reply'
        except Exception as exc:
            token, how = self.reconcile_reserve(task_id, out, reservation, exc), 'status'
        steps['reserve_s'], t = self.clock() - t, self.clock()
        self.log('reserved', root_id=rid, task_id=task_id, token=token, reservation_bytes=reservation, limit_bytes=limit, confirmed_by=how)
        try:
            self.at(rid, 'authorize_write')
            self.client.authorize_write(token=token, actual_written_bytes=0, next_write_bytes=reservation)  # serial_driver.py:856-857
            self.at(rid, 'repack')
            row = self.repack(rid, limit)
            steps['repack_s'], t = self.clock() - t, self.clock()
            self.at(rid, 'measure')
            first = tree_state(out)
            self.sleep(c['settle_s'])
            second = tree_state(out)
            if first != second:
                raise RuntimeError('root %s: the new tree changed between two snapshots' % rid)
            actual = second['allocated_bytes']
            if actual > reservation:
                raise RuntimeError('root %s: %d B allocated, reservation %d B' % (rid, actual, reservation))
            manifest = sha256_manifest(out)
            steps['measure_s'], t = self.clock() - t, self.clock()
        except Exception as exc:
            self.write_failure(rid, token, out, reservation, exc)
        self.at(rid, 'commit')
        try:
            commit = self.client.commit(token=token, actual_allocated_bytes=actual, artifact_path=out, sha256=manifest)
            how = 'reply'
        except Exception as exc:
            commit, how = self.reconcile_commit(rid, token, exc), 'status'
        steps['commit_s'], t = self.clock() - t, self.clock()
        self.log('committed', root_id=rid, token=token, actual_bytes=actual, manifest_sha256=manifest, confirmed_by=how, result=commit)
        self.at(rid, 'verify_root')
        rc, vout = self.verify(['--root', rid], os.path.join(self.wd, 'verify', rid))
        steps['verify_s'] = self.clock() - t
        progress = {'root_id': rid, 'task_id': task_id, 'token': token, 'reservation_bytes': reservation, 'limit_bytes': limit,
                    'actual_bytes': actual, 'steps_s': {k: round(v, 3) for k, v in steps.items()},
                    'repack': {k: row.get(k) for k in ('samples', 'src_h5_bytes', 'new_h5_bytes', 'new_h5_sha256', 'sha_check_s',
                                                       'sha_check_read_mb_s', 'copy_s', 'copy_write_mb_s', 'hdf5_version', 'limit_bytes',
                                                       'gate_checks', 'max_used_bytes', 'max_check_bytes', 'final_used_bytes',
                                                       'new_file_list_bytes')},
                    'order_only_same_inputs': self.order_only,
                    'repack_mb_s': round(row['new_h5_bytes'] / 1e6 / steps['repack_s'], 2) if steps['repack_s'] else None,
                    'verify': dict(vout, returncode=rc, passed=rc == 0), 'ledger': 'COMMITTED (space only, not data acceptance)'}
        self.log('root_end', **progress)
        if rc != 0:
            raise Stop('verify_failed', root=rid, verify=progress['verify'], kept=out)
        write_new(self.done_path(rid), json_bytes(dict(progress, verify_passed=True)))

    def reconcile_reserve(self, task_id, out, reservation, exc):
        error = '%s: %s' % (type(exc).__name__, exc)
        try:
            st = self.status()
        except Exception as e2:
            raise Stop('stopped_reserve_unconfirmed', task_id=task_id, reserve_error=error, status_error=repr(e2))
        row = self.row_by(st, 'task_id', task_id)
        if row is None:
            raise Stop('stopped_reserve_unconfirmed', task_id=task_id, reserve_error=error, written_bytes=0)
        want = {'state': 'ACTIVE', 'output_root': os.path.realpath(out), 'reserved_bytes': reservation,
                'stage': self.led['stage'], 'component': self.led['component']}
        diff = {k: [row.get(k), v] for k, v in want.items() if row.get(k) != v}
        if diff:
            raise Stop('stopped_reserve_mismatch', task_id=task_id, reserve_error=error, row=row, differs=diff)
        self.log('reserve_reconciled', task_id=task_id, reserve_error=error, row=row)
        return row['token']

    def reconcile_commit(self, rid, token, exc):
        error = '%s: %s' % (type(exc).__name__, exc)
        try:
            row = self.row_by(self.status(), 'token', token)
        except Stop:
            raise
        except Exception as e2:
            raise Stop('stopped_commit_unconfirmed', root=rid, token=token, commit_error=error, status_error=repr(e2))
        state = row and row['state']
        if state == 'COMMITTED':
            self.log('commit_reconciled', root_id=rid, commit_error=error, row=row)
            return {'reconciled_row': row}
        if state == 'ACTIVE':
            raise Stop('stopped_commit_unconfirmed', root=rid, token=token, commit_error=error, row=row)
        raise Stop('stopped_commit_state_unexpected', root=rid, token=token, commit_error=error, row=row)

    def write_failure(self, rid, token, out, reservation, exc):
        """OverrunStop or any error after the reservation: close HDF5, measure, then hold only if it fits."""
        closed = close_h5()
        actual = tree_state(out)['allocated_bytes'] if os.path.isdir(out) else 0
        detail = {'root': rid, 'token': token, 'reservation_bytes': reservation, 'actual_bytes': actual, 'step': self.where['step'],
                  'error': '%s: %s' % (type(exc).__name__, exc), 'overrun_stop': type(exc).__name__ == 'OverrunStop',
                  'h5_files_closed': closed, 'kept': out if os.path.isdir(out) else None}
        if actual > reservation:
            raise Stop('stopped_overrun_unbillable', **detail)
        try:
            held = self.client.hold(token=token, actual_written_bytes=actual, reason=detail['error'][:1000])
        except Exception as e2:
            try:
                row = self.row_by(self.status(), 'token', token)
            except Exception as e3:
                row = 'status unavailable: %r' % e3
            raise Stop('stopped_hold_unconfirmed', hold_error='%s: %s' % (type(e2).__name__, e2), ledger_row=row, **detail)
        raise Stop('held', hold=held, **detail)

    def repack(self, rid, limit):
        import repack_h5
        c, buf = self.cfg, io.StringIO()
        with contextlib.redirect_stdout(buf):
            repack_h5.main([c['roots_table'], c['roots_table_sha256'], c['manifest'], c['manifest_sha256'], c['out_base'],
                            '--root', rid, '--max-allocated-bytes', str(limit)])
        rows = [json.loads(line) for line in buf.getvalue().splitlines()]
        return next(r for r in rows if r.get('root_id') == rid)

    def verify(self, mode, stem):
        c = self.cfg
        argv = [c['python'], '-B', c['verify_script'], c['roots_table'], c['roots_table_sha256'], c['manifest'], c['manifest_sha256'],
                c['out_base']] + mode
        with open(stem + '.jsonl', 'xb') as out, open(stem + '.stderr', 'xb') as err:
            rc = subprocess.run(argv, stdin=subprocess.DEVNULL, stdout=out, stderr=err).returncode
        with open(stem + '.jsonl', 'rb') as fh:
            data = fh.read()
        lines = data.decode('utf-8', 'replace').splitlines()
        return rc, {'argv': argv, 'output': stem + '.jsonl', 'output_sha256': sha_bytes(data), 'last_line': lines[-1] if lines else None}

    # --- 2.3 -----------------------------------------------------------------------------------------------------
    def evict(self, roots):
        """Read other roots' 0.h5 in table order, whole files, until evict_bytes have been read."""
        want, done, files = self.cfg['pilot']['evict_bytes'], 0, []
        t0 = time.perf_counter()
        for r in roots:
            if done >= want:
                break
            path = os.path.join(r['h5_dir'], '0.h5')
            n = 0
            with open(path, 'rb') as fh:
                for block in iter(lambda: fh.read(CHUNK), b''):
                    n += len(block)
            done += n
            files.append({'path': path, 'bytes': n})
        s = time.perf_counter() - t0
        return {'files': files, 'read_bytes': done, 'wanted_bytes': want, 'reached': done >= want, 'seconds': s,
                'mb_s': done / 1e6 / s if s else None}

    def pilot_compare(self, roots):
        p, rid = self.cfg['pilot'], self.cfg['pilot_root']
        root = next(r for r in roots if r['root_id'] == rid)
        new_dir = os.path.join(self.cfg['out_base'], rid)
        new_h5, old_h5 = os.path.join(new_dir, '0.h5'), os.path.join(root['h5_dir'], '0.h5')
        others = [r for r in roots if r['root_id'] != rid]
        keys = self.manifest_keys(rid, p['samples'])
        result = {'root_id': rid, 'samples': len(keys), 'resident_limit': p['resident_limit']}
        for label, h5, override in (('new', new_h5, {'h5_dir': new_dir, 'train_data_path': 'data/%s/%s' % (rid, os.path.basename(self.cfg['out_base']))}),
                                    ('old', old_h5, {})):
            self.at(rid, 'evict_before_' + label)
            result['evict_before_' + label] = self.log('evict', before=label, **self.evict(others))
            resident = {'new': resident_fraction(new_h5), 'old': resident_fraction(old_h5)}
            resident['both_below_limit'] = all(resident[k]['fraction'] < p['resident_limit'] for k in ('new', 'old'))
            result['resident_before_' + label] = self.log('resident', before=label, **resident)
            self.at(rid, 'loader_' + label)
            result['pass_' + label] = self.log('loader_pass', file=label, **self.loader_pass(rid, override, h5, keys))
        write_new(os.path.join(self.wd, 'pilot', 'throughput.json'), json_bytes(result))
        return result

    def manifest_keys(self, rid, n):
        keys = []
        with open(self.cfg['manifest'], 'rb') as fh:
            for line in fh:
                row = json.loads(line)
                if row['root_id'] == rid:
                    keys.append(row['record_key'])
                    if len(keys) == n:
                        break
        return keys

    def loader_pass(self, rid, override, h5_path, keys):
        """The rev10 read path as io_diag (cl102_postrun/io_diag.py:85-144): config, load_runtime, bound sources, read
        layout, model config, IdentityTrackingDataset, build_loader; root rid alone, its manifest order, SequentialSampler."""
        p = self.cfg['pilot']
        if p['entry_src'] not in sys.path:
            sys.path.insert(0, p['entry_src'])
        import entry_config
        import entry_determinism
        import entry_launcher
        import entry_samples
        import train_entry
        if train_entry.sha256_file(p['config']) != p['config_sha256']:
            raise RuntimeError('rev10 config %s SHA differs' % p['config'])
        with open(p['config'], 'rb') as fh:
            values = entry_config.resolve(json.loads(fh.read().decode('utf-8')), 'train')
        entry_launcher.check_code(p['entry_src'], values['entry_code_sha256'])
        found = [r for r in values['train_roots'] if r['root_id'] == rid]
        if len(found) != 1:
            raise RuntimeError('train_roots: %d entries for %s' % (len(found), rid))
        os.environ.update(values['required_process_env'])
        os.environ['CUDA_VISIBLE_DEVICES'] = ''  # no GPU is read
        rt = train_entry.load_runtime(values)
        train_entry.check_bound_sources(values)
        one = dict(values, train_roots=[dict(found[0], **override)], load_num_workers=p['workers'])
        train_entry.check_read_layout(one)
        cfg = train_entry.resolve_model_config(rt, one)
        entry_determinism.seed_all(values['seed'], rt.torch, rt.np, rt.pl)
        dataset = rt.build_dataset(cfg, val=False)
        where = {k: i for i, k in enumerate(dataset.data_loaded_keys)}
        indices = [where[k] for k in keys]
        if os.path.realpath(dataset.data_loaded[keys[0]]['h5_path']) != os.path.realpath(h5_path):
            raise RuntimeError('the dataset reads %s, not %s' % (dataset.data_loaded[keys[0]]['h5_path'], h5_path))
        generator = rt.torch.Generator()
        generator.manual_seed(values['seed'])
        timed = _Timed(entry_samples.IdentityTrackingDataset(dataset))
        loader = train_entry.build_loader(rt, one, timed, indices, generator)
        sampler, batch = type(loader.sampler).__name__, loader.batch_size
        if sampler != 'SequentialSampler' or batch != p['batch'] or loader.num_workers != p['workers']:
            raise RuntimeError('loader %s batch %s workers %s' % (sampler, batch, loader.num_workers))
        cached0, seen, each = cached_kib(), [], []
        start = time.perf_counter()
        for out in loader:
            seen.extend(out['batch']['cl89_sample_indices'])
            each.extend(out['getitem_s'])
        wall = time.perf_counter() - start
        cached1 = cached_kib()
        dataset.close_files()
        getattr(type(dataset)._get_file, 'cache_clear', lambda: None)()
        each.sort()
        pick = lambda q: each[min(len(each) - 1, int(q * len(each)))]
        est = os.path.getsize(h5_path) / len(dataset) * len(seen)
        return {'h5_path': h5_path, 'sampler': sampler, 'batch': batch, 'workers': p['workers'], 'samples': len(seen),
                'in_request_order': seen == indices, 'wall_s': wall, 'samples_per_s': len(seen) / wall if wall else None,
                'mb_s_estimated': est / 1e6 / wall if wall else None, 'mb_s_basis': 'file bytes / samples in file x samples read',
                'getitem_p50_s': pick(0.5), 'getitem_p90_s': pick(0.9), 'cached_kib_before': cached0, 'cached_kib_after': cached1,
                'cached_kib_delta': None if None in (cached0, cached1) else cached1 - cached0}


class _Timed:
    """As io_diag Timed: __getitem__ time measured where it runs (the worker), returned with the item."""

    def __init__(self, tracking):
        self.tracking = tracking

    def __getitem__(self, idx):
        t0 = time.perf_counter()
        item = self.tracking[idx]
        return time.perf_counter() - t0, item

    def collate(self, items):
        return {'batch': self.tracking.collate([item for _s, item in items]), 'getitem_s': [s for s, _item in items]}


def main(argv=None):
    argv = sys.argv if argv is None else argv
    job_dir = argv[1]
    with open(os.path.join(job_dir, 'job.json'), 'rb') as fh:
        cfg = json.loads(fh.read().decode('utf-8'))
    if os.path.realpath(cfg['job_dir']) != os.path.realpath(job_dir):
        raise SystemExit('job.json names job_dir %s, argv %s' % (cfg['job_dir'], job_dir))
    socket.setdefaulttimeout(CLIENT_TIMEOUT_S)  # ruling 2: every ledger socket gets 120 s; the client sets none itself
    sys.path.insert(0, cfg['deploy_dir'])
    return Job(cfg).run()


if __name__ == '__main__':
    sys.exit(main())

```


---

## File: `run_repack_start.py` (SHA-256 5c408921b1770c2f20cf4db2b6c6f14935f286444e8feb21a9c18250bf4c3718)

```python
# -*- coding: utf-8 -*-
"""CL106r1 repack job, the start runner: one SSH that deploys, starts the detached job (job_repack.py) and ends.  Pattern of CL99
run_formal.py over runner_common_cl98 (fixed order: no attempt dir, bindings, token scan, compile, stdin SHA, local listing,
--confirmed, one SSH, judge).  The remote file is REMOTE_SRC below (the PROMPT allows no other file); it is token-scanned,
compiled in memory and bound by the stdin SHA like a remote file on disk.  Two phases, each its own approval and stdin:
  pilot  root 0007 only, then the real-path throughput comparison; terminal pilot_completed;
  rest   the other 19 roots in roots-table order; check limit 129,600 s.
Not approved: local development only.  No precheck runs over SSH here; the job does all of 2.1 itself.
argv: run_repack_start.py "<approval line>" [--confirmed "<the words of the approval>"]
Exit: 0 the job is running on its own (nothing about its result); 6 no job was started; 1 the SSH result is not clear; 2 argv;
3 local check; 4 attempt exists; 5 stopped at the local listing."""
import base64
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parent
sys.path.insert(0, str(T5 / 'cl98_server_test_d0_tools'))
import runner_common_cl98 as C  # noqa: E402

MIB, GIB = 1 << 20, 1 << 30
P = '/mnt/disk1/thsxw/unitraj_av2_v1'
PATHS = {'project_root': P, 'interpreter': P + '/env/miniforge3/envs/unitraj_cu128/bin/python', 'write_domain': P + '/runtime/task_CL106_repack',
         'out_base': P + '/data/h5_trainorder', 'socket': P + '/runtime/cross_stage_scheduler_v1/scheduler.sock',
         'client_dir': P + '/code/task_C_cross_stage_ledger_v1_2', 'entry_src': P + '/code/task_CL99_formal'}
MANIFEST = P + '/runtime/task_CL99_formal/formal-s20261006-main/runs/bdd7bd7001924031be56297455f9bca2/sample_manifest.jsonl'  # REPORT_CL104.md 2.1
MANIFEST_SHA = 'a5a28b884f8a0f97400a5a8ba7b73926266db347093617377c12929bf2772430'
CLIENT_SHA = 'b048aabe884bdafe7c627fd6a7977b5b8f7bd74296b0bc255b14cc11296b2805'  # REPORT_CL106r1.md 1.1
REV10_CONFIG_SHA = '280d7e401fe3bb2573c1089067217d90b4fc601fc0d9b113e3a8431df48b91d0'  # cl102_postrun/io_diag.py:23
ROOTS_REL = 'cl98_server_test_d0_tools/tpack_t8r2/T8_ROOTS_FINAL.json'
ROOTS_SHA = '8b6c1a8ad9ce68eb6e216540193e2c8782286b1a6facf4fe9f67251c971a0f67'
PILOT_ROOT = 'train-s02-batch-0007-autobot-full'  # the root of the I/O diagnostic
ATTEMPT = 'a01'
DEPLOY_FILES = ('job_repack.py', 'repack_h5.py', 'verify_repack.py')
PHASES = {
    'pilot': {'approval': '批准 CL106r1：重排试点作业脱离启动', 'deploy_dir': P + '/code/task_CL106_repack_pilot_s01',
              'expected_stdin_sha': '414adead2954c853a157b9d6a0f032391e160dfa384c261f077375e930f80752'},
    'rest': {'approval': '批准 CL106r1：重排其余 19 根作业脱离启动', 'deploy_dir': P + '/code/task_CL106_repack_rest_s01',
             'expected_stdin_sha': 'b3facb3fc756dca9fd67c87470a13117ef3517d076fbc73cb8cc151cc690a5ff'},
}
DEADLINE_S = 129600  # 36 h, a check limit only
SSH_TIMEOUT_S = 300
SETTLE_S = 5
BINDINGS = (('cl104_repack/PROMPT_CL106r1_repack_job_local.md', '381eb62349483afc5e77ad68c9bd9c6a277b4c4f1cb5282f2fdf6a019ec9e1d3'),
            ('cl104_repack/FINAL_SHA_CL104r2.txt', 'e63d150e7bbc1d931e2f28cb8f9078c8aaa03917a7b72089817a5337f56796fc'),
            ('cl104_repack/repack_h5.py', 'a099173c1d4eaf6c63acec031230a02a294b4333427faa2af44fddfef683c97e'),  # CL104r2
            ('cl104_repack/verify_repack.py', '84c8883a2a88f3d07278c069fa408227493ba8372b203300eb7970dd7f13c85d'),  # CL104r2
            (ROOTS_REL, ROOTS_SHA))

REMOTE_SRC = r'''"""CL106r1 repack start, sent on stdin to the server Python with -B -I -S.  It checks the account and the paths, writes the new
deploy dir (code files, roots table, job payload), makes the write domain and the output base if absent, starts the detached job
and ends.  It talks to no ledger, reads no data file, sends no signal and removes nothing."""
import base64
import hashlib
import json
import os
import pwd
import socket
import stat
import subprocess
import sys
import time

PAYLOAD = json.loads(base64.b64decode(PAYLOAD_B64).decode('utf-8'))  # noqa: F821 (prepended by the runner)
PAYLOAD_SHA = hashlib.sha256(PAYLOAD_B64.encode('ascii')).hexdigest()  # noqa: F821
DDIR = PAYLOAD['deploy_dir']
JOB = DDIR + '/job'


def emit(section, **kw):
    kw.update(section=section, t_ns=time.time_ns())
    sys.stdout.write(json.dumps(kw, sort_keys=True, ensure_ascii=True, default=repr) + '\n')
    sys.stdout.flush()


def sha(data):
    return hashlib.sha256(data).hexdigest()


def lstat_or_none(path):
    try:
        return os.lstat(path)
    except FileNotFoundError:
        return None


def symlink_component(path):
    cur = ''
    for part in path.split('/')[1:]:
        cur += '/' + part
        s = lstat_or_none(cur)
        if s is not None and stat.S_ISLNK(s.st_mode):
            return cur
    return None


def make_dir(path):
    os.mkdir(path, 0o755)


def put(path, data, mode):
    fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    try:
        done = 0
        while done < len(data):
            done += os.write(fd, data[done:])
        os.fsync(fd)
        os.fchmod(fd, mode)
    finally:
        os.close(fd)


def lstart(pid):
    env = dict(os.environ)
    env['LC_ALL'] = 'C'
    proc = subprocess.Popen(['ps', '-o', 'lstart=', '-p', str(int(pid))], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE, close_fds=True, env=env)
    out, err = proc.communicate(timeout=30)
    return ' '.join(out.decode('ascii', 'replace').split()) if proc.returncode == 0 else None


def start_ticks(pid):
    with open('/proc/%d/stat' % pid, 'rb') as fh:
        raw = fh.read().decode('ascii', 'replace')
    return int(raw[raw.rfind(')') + 2:].split()[19])


def main():
    emit('identity_time', uid=os.getuid(), account=pwd.getpwuid(os.getuid()).pw_name, hostname=socket.gethostname(),
         payload_sha256=PAYLOAD_SHA, remote_script_sha256=PAYLOAD.get('remote_script_sha256'), time_ns=time.time_ns())
    problems = []
    if pwd.getpwuid(os.getuid()).pw_name != PAYLOAD['account'] or socket.gethostname() != PAYLOAD['hostname']:
        problems.append('account or hostname differs from the payload')
    if not os.path.isfile(PAYLOAD['interpreter']):
        problems.append('interpreter missing: ' + PAYLOAD['interpreter'])
    for path in (DDIR, PAYLOAD['write_domain'], PAYLOAD['out_base']):
        bad = symlink_component(path)
        if bad:
            problems.append('symlink component %s in %s' % (bad, path))
        parent = path.rsplit('/', 1)[0]
        if lstat_or_none(parent) is None or not stat.S_ISDIR(lstat_or_none(parent).st_mode):
            problems.append('parent dir missing: ' + parent)
    if lstat_or_none(DDIR) is not None:
        problems.append('deploy dir exists: ' + DDIR)
    files = {}
    for name, spec in sorted(PAYLOAD['deploy']['files'].items()):
        data = base64.b64decode(spec['b64'])
        if sha(data) != spec['sha256'] or '/' in name:
            problems.append('file %s does not match its SHA' % name)
        files[name] = data
    job_bytes = base64.b64decode(PAYLOAD['job']['b64'])
    if sha(job_bytes) != PAYLOAD['job']['sha256']:
        problems.append('job payload does not match its SHA')
    emit('precheck', problems=problems)
    if problems:
        emit('done', reached='precheck', started=False, reason='; '.join(problems))
        return
    make_dir(DDIR)
    make_dir(JOB)
    for name, data in sorted(files.items()):
        put(DDIR + '/' + name, data, 0o444)
        emit('deployed', name=name, sha256=sha(data), size=len(data))
    put(JOB + '/job.json', job_bytes, 0o444)
    emit('deployed', name='job/job.json', sha256=sha(job_bytes), size=len(job_bytes))
    for path in (PAYLOAD['write_domain'], PAYLOAD['out_base']):
        if lstat_or_none(path) is None:
            make_dir(path)
            emit('created_dir', path=path)
        else:
            emit('existing_dir', path=path, is_dir=stat.S_ISDIR(lstat_or_none(path).st_mode))
    argv = [PAYLOAD['interpreter'], '-B', '-I', DDIR + '/job_repack.py', JOB]
    out_fd = os.open(JOB + '/stdout.txt', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
    err_fd = os.open(JOB + '/stderr.txt', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
    proc = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=out_fd, stderr=err_fd, cwd=JOB, close_fds=True, start_new_session=True)
    os.close(out_fd)
    os.close(err_fd)
    record = {'pid': proc.pid, 'argv': argv, 'start_ticks': start_ticks(proc.pid), 'lstart': lstart(proc.pid), 't_ns': time.time_ns()}
    put(JOB + '/job_started.json', (json.dumps(record, sort_keys=True) + '\n').encode('ascii'), 0o444)
    time.sleep(PAYLOAD['settle_s'])
    code = proc.poll()
    emit('job_started', record=record, alive_after_settle=code is None, returncode=code)
    emit('done', reached='started', started=code is None, reason=None if code is None else 'the job ended within %s s' % PAYLOAD['settle_s'])


if __name__ == '__main__':
    main()
'''
ALLOWED = (('os.mkdir(path, 0o755)', 1), ('os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)', 1),
           ("os.open(JOB + '/stdout.txt', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)", 1),
           ("os.open(JOB + '/stderr.txt', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)", 1), ('os.write(fd, data[done:])', 1),
           ('os.fsync(fd)', 1), ('os.fchmod(fd, mode)', 1), ('os.close(fd)', 1), ('os.close(out_fd)', 1), ('os.close(err_fd)', 1))
COUNTS = {'subprocess.Popen(': 2, 'start_new_session=True': 1, 'stdin=subprocess.DEVNULL': 2, 'socket.socket(': 0, '.sendall(': 0,
          'sqlite3': 0, 'os.kill': 0, 'os.unlink': 0, 'os.remove': 0, 'time.sleep(': 1}


class Embedded:
    """Stands where runner_common_cl98 expects the remote file: prepare() only calls read_bytes()."""

    def __init__(self, src):
        self.data = src.encode('utf-8')

    def read_bytes(self):
        return self.data


def file_spec(data):
    return {'b64': base64.b64encode(data).decode('ascii'), 'sha256': C.sha(data)}


def json_bytes(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=1) + '\n').encode('utf-8')


def job_config(phase, deploy_dir, paths=PATHS):
    """job.json: everything the job reads; nothing else is decided on the server."""
    return {'schema': 'cl106r1-repack-job-v1', 'phase': phase, 'deploy_dir': deploy_dir, 'job_dir': deploy_dir + '/job',
            'roots_table': deploy_dir + '/roots_table.json', 'roots_table_sha256': ROOTS_SHA, 'manifest': MANIFEST, 'manifest_sha256': MANIFEST_SHA,
            'out_base': paths['out_base'], 'write_domain': paths['write_domain'], 'python': paths['interpreter'],
            'verify_script': deploy_dir + '/verify_repack.py', 'nvidia_smi': ['nvidia-smi'], 'pilot_root': PILOT_ROOT, 'attempt': ATTEMPT,
            'deadline_s': DEADLINE_S, 'settle_s': 2.0,
            'margin': {'percent': 2, 'fixed_bytes': 256 * MIB, 'limit_headroom_bytes': 256 * MIB},
            'ledger': {'endpoint': {'kind': 'unix', 'path': paths['socket']}, 'client_dir': paths['client_dir'], 'client_sha256': CLIENT_SHA,
                       'stage': 'autobot_h5', 'component': 'h5_trainorder_repack', 'task_prefix': 'autobot_h5:trainorder-',
                       'floor_bytes': 4 * 10 ** 12},
            'pilot': {'evict_bytes': 90 * GIB, 'samples': 20000, 'workers': 2, 'batch': 128, 'resident_limit': 0.10,
                      'entry_src': paths['entry_src'], 'config': paths['entry_src'] + '/configs/formal-s20261006-main.json',
                      'config_sha256': REV10_CONFIG_SHA}}


def make_payload(phase, root, script_sha):
    deploy_dir = PHASES[phase]['deploy_dir']
    files = {name: file_spec((HERE / name).read_bytes()) for name in DEPLOY_FILES}
    files['roots_table.json'] = file_spec((root / ROOTS_REL).read_bytes())
    job = json_bytes(job_config(phase, deploy_dir))
    return {'tool_version': C.TOOL_VERSION, 'gate': 'repack_' + phase, 'account': C.ACCOUNT, 'hostname': C.HOSTNAME, 'python': PATHS['interpreter'],
            'interpreter': PATHS['interpreter'], 'remote_script_sha256': script_sha, 'deploy_dir': deploy_dir, 'deploy': {'dir': deploy_dir, 'files': files},
            'job': file_spec(job), 'write_domain': PATHS['write_domain'], 'out_base': PATHS['out_base'], 'settle_s': SETTLE_S}


def judge(rows, payload, result, ev, adir):
    done = result.get('done') or {}
    verdict = {'gate': payload['gate'], 'reached': done.get('reached'), 'started': done.get('started'), 'stop_reason': done.get('reason'),
               'precheck': C.one(rows, 'precheck'), 'deployed': [r for r in rows if r.get('section') == 'deployed'], 'job_started': C.one(rows, 'job_started'),
               'remote_completion_unknown': result.get('remote_completion_unknown'),
               'scope': 'whether a job was started: nothing about the repack, and nothing about whether the job outlives this SSH; that takes a status read'}
    if result['exit_code'] != 0 or result['remote_completion_unknown']:
        code = 1
    elif done.get('started') is True:
        code = 0
    else:
        code = 6
    verdict['summary'] = {'exit': code, 'reached': done.get('reached'), 'started': done.get('started'), 'reason': done.get('reason')}
    return verdict, code


def gate(phase):
    def build(root, script_sha):
        payload = make_payload(phase, root, script_sha)
        return payload, [], {'phase': phase, 'job_sha256': payload['job']['sha256'], 'files': {k: v['sha256'] for k, v in payload['deploy']['files'].items()}}
    return C.Gate('repack_' + phase, PHASES[phase]['approval'], Embedded(REMOTE_SRC), SSH_TIMEOUT_S, PHASES[phase]['expected_stdin_sha'],
                  ALLOWED, COUNTS, build, judge, BINDINGS, socket_send=False)


GATES = {PHASES[p]['approval']: gate(p) for p in PHASES}

if __name__ == '__main__':
    g = GATES.get(sys.argv[1] if len(sys.argv) > 1 else None)
    if g is None:
        print('refused: argv[1] must be one of %s' % json.dumps(sorted(GATES), ensure_ascii=False))
        raise SystemExit(2)
    raise SystemExit(C.run_gate(g, sys.argv, ev_root=str(HERE / 'evidence')))

```


---

## File: `run_repack_status.py` (SHA-256 74ff7578a4d19620cfc2fa400be6e2e6cc340a33c32f82a1fe1a564d4edd4feb)

```python
# -*- coding: utf-8 -*-
"""CL106r1 repack job, the status runner: one read-only SSH per approval, each in its own read_NN group.  The remote file is
cl98_server_test_d0_tools/tpack_t7r1/remote_t7_status.py byte for byte (as CL99 run_formal_status.py): it reads the job files of
the phase's deploy dir and, under the write domain, the done records, the per-root verify output and the pilot throughput file,
each under a size cap, plus ps of the job and of the ledger daemon.  Nothing is written on the server, nothing is signalled.
Its loop over run_ids also asks for <deploy_dir>/configs/<id>.json and logs; those come back 'absent' and mean nothing.
argv: run_repack_status.py "<approval line>" [--confirmed "<the words of the approval>"]
Exit: 0 the read came back whole (nothing about the job's result); 1 the SSH result is not clear; 2 argv; 3 local check;
4 attempt exists; 5 stopped at the local listing."""
import base64
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parent
sys.path.insert(0, str(T5 / 'cl98_server_test_d0_tools'))
sys.path.insert(1, str(HERE))
import runner_common_cl98 as C  # noqa: E402
import run_repack_start as S  # noqa: E402

PHASES = {
    'pilot': {'approval': '批准 CL106r1：重排试点作业状态读取', 'expected_stdin_sha': '9149e1c2a900e0cc8097f65fb8d147047eafedcdeb5ad86392b6bb598a535f5f'},
    'rest': {'approval': '批准 CL106r1：重排其余作业状态读取', 'expected_stdin_sha': 'a054957eba4714dfae1dac6f4a7a6c21cdc3251dac641ee4d0a79602f21f135c'},
}
SSH_TIMEOUT_S = 300
LEDGER_PID = 2830719  # CL105 restart report (cl102_postrun/LEDGER_RESTART_REPORT_attempt_01.md:45); survival after that SSH unread
CAPS = {'file': 16 << 20, 'total': 96 << 20}
JOB_FILES = ('job.json', 'job_started.json', 'rows.jsonl', 'terminal.json', 'stdout.txt', 'stderr.txt', 'order_only.jsonl', 'order_only.stderr')
RECORD_DIRS = ('done', 'verify', 'pilot')
REMOTE_REL = 'cl98_server_test_d0_tools/tpack_t7r1/remote_t7_status.py'
ALLOWED = (('for base, dirs, names in os.walk(root):', 1),)
COUNTS = {'subprocess.Popen(': 1, 'start_new_session=True': 0, 'stdin=subprocess.DEVNULL': 1, 'socket.socket(': 0, '.sendall(': 0, 'sqlite3': 0,
          'os.kill': 0, 'os.unlink': 0, 'os.remove': 0, 'os.mkdir': 0, 'os.open(': 0, 'os.write': 0}
BINDINGS = (('cl104_repack/PROMPT_CL106r1_repack_job_local.md', '381eb62349483afc5e77ad68c9bd9c6a277b4c4f1cb5282f2fdf6a019ec9e1d3'),
            (REMOTE_REL, '4d016635c2b1300cf7a0e6430c371f4b52c247261d4dfe1aff5d1aa6713b69e4'),
            (S.ROOTS_REL, S.ROOTS_SHA))


def record_names(root_ids):
    names = ['throughput.json']
    for rid in root_ids:
        names += [rid + '.json', rid + '.jsonl', rid + '.stderr']
    return names


def make_payload(phase, root_ids, script_sha):
    return {'tool_version': C.TOOL_VERSION, 'gate': 'repack_status_' + phase, 'account': C.ACCOUNT, 'hostname': C.HOSTNAME,
            'python': S.PATHS['interpreter'], 'remote_script_sha256': script_sha, 'deploy_dir': S.PHASES[phase]['deploy_dir'],
            'write_domain': S.PATHS['write_domain'], 'ledger_pid': LEDGER_PID, 'caps': dict(CAPS), 'job_files': list(JOB_FILES),
            'run_ids': list(RECORD_DIRS), 'log_ids': [], 'record_names': record_names(root_ids)}


def join_parts(rows):
    parts, total = {}, {}
    for r in rows:
        if r.get('section') == 'file_part':
            parts.setdefault(r['item'], {})[r['part']] = r['b64']
            total[r['item']] = r['parts']
    return {k: b''.join(base64.b64decode(v[i]) for i in range(total[k])) for k, v in parts.items() if set(v) == set(range(total[k]))}


def safe_name(remote_path):
    base = re.sub(r'[^A-Za-z0-9._-]', '_', remote_path.rsplit('/', 1)[-1])[-48:]
    return '%s_%s' % (C.sha(remote_path.encode('utf-8'))[:16], base)


def job_state(rows, contents, payload):
    """TERMINAL with its state, RUNNING, GONE_NO_TERMINAL or NOT_KNOWN: what the job wrote and what ps shows, nothing more."""
    terminal = contents.get(payload['deploy_dir'] + '/job/terminal.json')
    ps_job = next((r for r in rows if r.get('section') == 'ps' and r.get('who') == 'job'), None)
    if terminal is not None:
        try:
            return 'TERMINAL', json.loads(terminal)
        except ValueError:
            return 'TERMINAL_UNREADABLE', None
    if ps_job and ps_job.get('running'):
        return 'RUNNING', None
    if ps_job:
        return 'GONE_NO_TERMINAL', None
    return 'NOT_KNOWN', None


def judge(rows, payload, result, ev, adir):
    contents = join_parts(rows)
    files_dir = adir / 'files'
    files_dir.mkdir(parents=True, exist_ok=True)
    table = {}
    for remote, data in sorted(contents.items()):
        name = safe_name(remote)
        (files_dir / name).write_bytes(data)
        table[remote] = {'saved_name': name, 'size': len(data), 'sha256': C.sha(data)}
    (files_dir / 'FILE_NAME_MAP.json').write_bytes(S.json_bytes(table))
    state, terminal = job_state(rows, contents, payload)
    metas = [r for r in rows if r.get('section') == 'file_meta']
    verdict = {'gate': payload['gate'], 'job_state': state, 'terminal': terminal, 'ps': [r for r in rows if r.get('section') == 'ps'],
               'files': {r['path']: {k: r.get(k) for k in ('state', 'size', 'sent', 'whole', 'sha256')} for r in metas}, 'file_name_map': table,
               'mismatch': [r['path'] for r in metas if r.get('state') == 'read' and r.get('sent') != 0 and (table.get(r['path']) or {}).get('sha256') != r.get('sha256')],
               'remote_completion_unknown': result.get('remote_completion_unknown'), 'scope': 'a reading at one moment; it decides nothing'}
    code = 1 if result['exit_code'] != 0 or result['remote_completion_unknown'] else 0
    verdict['summary'] = {'exit': code, 'job_state': state, 'terminal_state': (terminal or {}).get('state'),
                          'files_read': sum(1 for r in metas if r.get('state') == 'read'), 'mismatch': len(verdict['mismatch'])}
    return verdict, code


def gate(phase):
    def build(root, script_sha):
        doc = json.loads((root / S.ROOTS_REL).read_bytes().decode('utf-8'))
        return make_payload(phase, [r['root_id'] for r in doc['roots']], script_sha), [], {'phase': phase}
    return C.Gate('repack_status_' + phase, PHASES[phase]['approval'], C.T5 / REMOTE_REL, SSH_TIMEOUT_S, PHASES[phase]['expected_stdin_sha'],
                  ALLOWED, COUNTS, build, judge, BINDINGS, socket_send=False)


GATES = {PHASES[p]['approval']: gate(p) for p in PHASES}


def next_group(ev, name):
    """Each read is its own group: one approval, one read; earlier reads stay as they are."""
    base = Path(ev) / name
    used = sorted(int(p.name[5:]) for p in base.glob('read_[0-9][0-9]')) if base.is_dir() else []
    return 'read_%02d' % ((used[-1] if used else 0) + 1)


if __name__ == '__main__':
    g = GATES.get(sys.argv[1] if len(sys.argv) > 1 else None)
    if g is None:
        print('refused: argv[1] must be one of %s' % json.dumps(sorted(GATES), ensure_ascii=False))
        raise SystemExit(2)
    evidence = HERE / 'evidence'
    raise SystemExit(C.run_gate(g, sys.argv, ev_root=str(evidence), attempt_group=next_group(evidence, g.name)))

```


---

## File: `tests/test_job_repack.py` (SHA-256 866aa957195aff126ef1499e11ab1aad4d64ad89c8b1a991e321226be19f3fe2)

```python
#!/usr/bin/env python3
"""CL106r1: the 8 job tests.  Synthetic roots (test_repack.Fixture), the real repack_h5 and verify_repack (as a subprocess), and a
stand-in ledger: the real LedgerScheduler of cross_stage_ledger.py 81af7620 on a temporary SQLite file, called in process.  The
stand-in client can lose a reply after the scheduler acted ('lost') or before it acted ('dropped'), both as socket.timeout.
The rev10 loader pass of the pilot needs torch and the server roots; it is replaced by a stub here (eviction and mincore run)."""
import hashlib
import importlib.util
import json
import os
import socket
import sys
import tempfile
import unittest
from pathlib import Path

import h5py
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
CL104 = os.path.dirname(HERE)
sys.path[:0] = [CL104, HERE]
import job_repack  # noqa: E402
from test_repack import Fixture  # noqa: E402

LEDGER = os.path.join(CL104, '..', '..', 'task-4', 'task_C_v1_2', 'code', 'cross_stage_ledger.py')
LEDGER_SHA = '81af76204a029a9087e50259e3514367269a92a02352af6714000d22322e0d8f'
SPEC3 = (('train-s02-batch-9001-autobot-full', 7), ('train-s02-batch-9002-autobot-full', 5), ('train-s02-batch-9003-autobot-full', 6))
PILOT = SPEC3[0][0]
MIB = 1 << 20


def load_ledger():
    with open(LEDGER, 'rb') as fh:
        if hashlib.sha256(fh.read()).hexdigest() != LEDGER_SHA:
            raise RuntimeError('stand-in ledger is not 81af7620')
    spec = importlib.util.spec_from_file_location('cross_stage_ledger_81af7620', LEDGER)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module  # dataclasses look the module up while it executes
    spec.loader.exec_module(module)
    return module


CSL = load_ledger()


def job_rows(job):
    with open(os.path.join(job.jd, 'rows.jsonl'), 'rb') as fh:
        return [json.loads(line) for line in fh.read().decode('utf-8').splitlines()]


class StandIn:
    """Client interface of ledger_client.py over the real scheduler; lost/dropped replies raise socket.timeout."""

    def __init__(self, scheduler, lost=(), dropped=()):
        self.s, self.lost, self.dropped, self.calls = scheduler, set(lost), set(dropped), []

    def _call(self, op, **kw):
        self.calls.append(op)
        if op in self.dropped:
            raise socket.timeout('timed out (request never reached the ledger)')
        result = getattr(self.s, op)(**kw)
        if op in self.lost:
            raise socket.timeout('timed out (the ledger acted, the reply was lost)')
        return result

    def reserve(self, **kw):
        return self._call('reserve', **kw)

    def authorize_write(self, **kw):
        return self._call('authorize_write', **kw)

    def commit(self, **kw):
        return self._call('commit', **kw)

    def hold(self, **kw):
        return self._call('hold', **kw)

    def status(self):
        return self._call('status')


class StubPilot(job_repack.Job):
    """Real eviction and mincore; the rev10 loader pass only records what it was asked to read."""

    def loader_pass(self, rid, override, h5_path, keys):
        return {'stub': True, 'h5_path': h5_path, 'override': override, 'samples': len(keys)}


class Env:
    def __init__(self, base, free=7 * 10 ** 12, spec=SPEC3):
        self.base = base
        self.fx = Fixture(base, spec=spec)
        self.wd = os.path.join(base, 'wd')
        config = CSL.LedgerConfig(Path(base), Path(base) / 'ledger.sqlite3', 4 * 10 ** 12,
                                  {'autobot_h5': CSL.Budget('autobot_h5', 1_100_000_000_000, 4 * 1024 ** 3)}, (),
                                  {'kind': 'unix', 'path': os.path.join(base, 'sock')}, 4096, 65536)
        self.scheduler = CSL.LedgerScheduler(config, disk_free=lambda p: free, sleeper=lambda s: None)
        self.jobs = 0

    def cfg(self, phase, **over):
        self.jobs += 1
        jd = os.path.join(self.base, 'job_%02d' % self.jobs)
        os.mkdir(jd)
        cfg = {'phase': phase, 'roots_table': self.fx.table, 'roots_table_sha256': self.fx.table_sha, 'manifest': self.fx.manifest,
               'manifest_sha256': self.fx.manifest_sha, 'out_base': self.fx.out, 'write_domain': self.wd, 'job_dir': jd,
               'deploy_dir': CL104, 'python': sys.executable, 'verify_script': os.path.join(CL104, 'verify_repack.py'),
               'nvidia_smi': [sys.executable, '-c', 'pass'], 'pilot_root': PILOT, 'attempt': 'a01', 'deadline_s': 129600, 'settle_s': 0,
               # The fixture roots are ~100 KB, so 2% cannot hold CL104r2's C (64 MiB + P + 8 KiB) as it does on real roots
               # (2% >= 216 MB there, REPORT_CL106r1.md section 3).  128 MiB more in fixed_bytes puts the test limit in the same
               # regime; R - limit stays 256 MiB as in production.
               'margin': {'percent': 2, 'fixed_bytes': 384 * MIB, 'limit_headroom_bytes': 256 * MIB},
               'ledger': {'stage': 'autobot_h5', 'component': 'h5_trainorder_repack', 'task_prefix': 'autobot_h5:trainorder-',
                          'floor_bytes': 4 * 10 ** 12},
               'pilot': {'evict_bytes': 1, 'samples': 4, 'workers': 2, 'batch': 128, 'resident_limit': 0.10}}
        cfg.update(over)
        return cfg

    def run(self, job_cls, phase, client, over=None, **kw):
        job = job_cls(self.cfg(phase, **(over or {})), client=client, **kw)
        code = job.run()
        with open(os.path.join(job.jd, 'terminal.json'), 'rb') as fh:
            return code, json.loads(fh.read().decode('utf-8')), job

    def rows(self, prefix='autobot_h5:trainorder-'):
        return [r for r in self.scheduler.status()['reservations'] if r['task_id'].startswith(prefix)]

    def out(self, rid):
        return os.path.join(self.fx.out, rid)

    def done(self, rid):
        return os.path.exists(os.path.join(self.wd, 'done', rid + '.json'))


class JobTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.base = os.path.realpath(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_1_budget_short_no_reserve_no_write(self):
        env = Env(self.base, free=4 * 10 ** 12 + 10 * MIB)  # free - inflight - R < 4 TB
        client = StandIn(env.scheduler)
        _code, term, _job = env.run(StubPilot, 'pilot', client)
        self.assertEqual(term['state'], 'stopped_budget_gate')
        self.assertFalse(term['detail']['gate']['ok'])
        self.assertNotIn('reserve', client.calls)
        self.assertEqual(env.rows(), [])
        self.assertEqual(os.listdir(env.fx.out), [])

    def test_2_pilot_normal(self):
        env = Env(self.base)
        client = StandIn(env.scheduler)
        _code, term, job = env.run(StubPilot, 'pilot', client)
        self.assertEqual(term['state'], 'pilot_completed', term)
        self.assertEqual(client.calls.count('reserve'), 1)
        self.assertEqual(client.calls.count('commit'), 1)
        self.assertNotIn('hold', client.calls)
        rows = env.rows()
        self.assertEqual([(r['task_id'], r['state'], r['component']) for r in rows],
                         [('autobot_h5:trainorder-%s-a01' % PILOT, 'COMMITTED', 'h5_trainorder_repack')])
        self.assertEqual(rows[0]['output_root'], env.out(PILOT))
        self.assertTrue(env.done(PILOT))
        with open(os.path.join(env.wd, 'verify', PILOT + '.jsonl'), 'rb') as fh:
            self.assertTrue(json.loads(fh.read().decode('utf-8').splitlines()[-1])['passed'])
        with open(os.path.join(env.wd, 'pilot', 'throughput.json'), 'rb') as fh:
            tp = json.loads(fh.read().decode('utf-8'))
        self.assertEqual(tp['pass_new']['h5_path'], os.path.join(env.out(PILOT), '0.h5'))
        self.assertEqual(tp['pass_new']['override']['train_data_path'], 'data/%s/h5_trainorder' % PILOT)
        self.assertTrue(tp['pass_old']['h5_path'].endswith(os.path.join('orig', PILOT, '0.h5')))
        self.assertIn('fraction', tp['resident_before_new']['new'])
        self.assertEqual(sorted(os.listdir(env.fx.out)), [PILOT])  # only the pilot root
        end = next(r for r in job_rows(job) if r['kind'] == 'root_end')
        self.assertEqual(end['reservation_bytes'] - end['limit_bytes'], 256 * MIB)
        self.assertEqual(end['actual_bytes'], rows[0]['actual_written_bytes'])
        rep = end['repack']  # CL104r2: checked before every write, never above the limit
        self.assertEqual(rep['limit_bytes'], end['limit_bytes'])
        self.assertGreater(rep['gate_checks'], 7)
        self.assertLessEqual(rep['max_check_bytes'], end['limit_bytes'])
        self.assertLessEqual(rep['final_used_bytes'], end['limit_bytes'])
        with open(os.path.join(env.wd, 'done', PILOT + '.json'), 'rb') as fh:
            done = json.loads(fh.read().decode('utf-8'))
        self.assertTrue(done['order_only_same_inputs']['passed'])  # --root counts only with --order-only on the same inputs
        self.assertEqual((done['order_only_same_inputs']['roots_table_sha256'], done['order_only_same_inputs']['manifest_sha256']),
                         (env.fx.table_sha, env.fx.manifest_sha))

    def test_3_overrun_stop_held_or_unbillable(self):
        class Overrun(StubPilot):
            def limit(self, reservation):
                return 1  # OverrunStop at the first check of repack_h5

        env = Env(self.base)
        client = StandIn(env.scheduler)
        _code, term, _job = env.run(Overrun, 'pilot', client)
        self.assertEqual(term['state'], 'held', term)
        d = term['detail']
        self.assertTrue(d['overrun_stop'])
        self.assertIn('nothing more written', d['error'])  # CL104r2: raised before the write that would cross the limit
        self.assertLessEqual(d['actual_bytes'], d['reservation_bytes'])
        self.assertEqual(h5py.h5f.get_obj_count(h5py.h5f.OBJ_ALL, h5py.h5f.OBJ_FILE), 0)
        row = env.rows()[0]
        self.assertEqual((row['state'], row['actual_written_bytes']), ('HELD', d['actual_bytes']))
        self.assertTrue(os.path.isfile(os.path.join(env.out(PILOT), '0.h5')))  # kept
        self.assertNotIn('commit', client.calls)

        class Unbillable(Overrun):
            def reservation(self, orig):
                return 4096  # what was written is larger than this

        base2 = os.path.join(self.base, 'second')
        os.mkdir(base2)
        env2 = Env(base2)
        client2 = StandIn(env2.scheduler)
        _code, term2, _job = env2.run(Unbillable, 'pilot', client2)
        self.assertEqual(term2['state'], 'stopped_overrun_unbillable', term2)
        self.assertGreater(term2['detail']['actual_bytes'], 4096)
        self.assertNotIn('hold', client2.calls)
        self.assertEqual([(r['state'], r['reserved_bytes']) for r in env2.rows()], [('ACTIVE', 4096)])
        self.assertTrue(os.path.isdir(env2.out(PILOT)))

    def test_4_reserve_reply_lost(self):
        env = Env(self.base)
        client = StandIn(env.scheduler, lost={'reserve'})
        _code, term, job = env.run(StubPilot, 'pilot', client)
        self.assertEqual(term['state'], 'pilot_completed', term)
        self.assertEqual(client.calls.count('reserve'), 1)  # not repeated
        self.assertEqual([r['state'] for r in env.rows()], ['COMMITTED'])
        self.assertIn('reserve_reconciled', [r['kind'] for r in job_rows(job)])

        base2 = os.path.join(self.base, 'second')
        os.mkdir(base2)
        env2 = Env(base2)
        client2 = StandIn(env2.scheduler, dropped={'reserve'})
        _code, term2, _job = env2.run(StubPilot, 'pilot', client2)
        self.assertEqual(term2['state'], 'stopped_reserve_unconfirmed', term2)
        self.assertEqual(client2.calls.count('reserve'), 1)
        self.assertEqual(env2.rows(), [])
        self.assertEqual(os.listdir(env2.fx.out), [])

    def test_5_commit_reply_lost(self):
        env = Env(self.base)
        client = StandIn(env.scheduler, lost={'commit'})
        _code, term, _job = env.run(StubPilot, 'pilot', client)
        self.assertEqual(term['state'], 'pilot_completed', term)
        self.assertNotIn('hold', client.calls)
        self.assertEqual([r['state'] for r in env.rows()], ['COMMITTED'])
        self.assertTrue(env.done(PILOT))

        base2 = os.path.join(self.base, 'second')
        os.mkdir(base2)
        env2 = Env(base2)
        client2 = StandIn(env2.scheduler, dropped={'commit'})
        _code, term2, _job = env2.run(StubPilot, 'pilot', client2)
        self.assertEqual(term2['state'], 'stopped_commit_unconfirmed', term2)
        self.assertNotIn('hold', client2.calls)
        self.assertEqual([r['state'] for r in env2.rows()], ['ACTIVE'])
        self.assertTrue(os.path.isfile(os.path.join(env2.out(PILOT), '0.h5')))

    def test_6_verify_fails_new_file_kept(self):
        class Tampered(StubPilot):
            def repack(self, rid, limit):
                row = super().repack(rid, limit)
                with h5py.File(os.path.join(self.cfg['out_base'], rid, '0.h5'), 'r+') as f:
                    key = sorted(f.keys())[0]
                    data = f[key]['obj_trajs'][()]
                    f[key]['obj_trajs'][...] = data + np.float32(1)
                return row

        env = Env(self.base)
        client = StandIn(env.scheduler)
        _code, term, _job = env.run(Tampered, 'pilot', client)
        self.assertEqual(term['state'], 'verify_failed', term)
        self.assertTrue(os.path.isfile(os.path.join(env.out(PILOT), '0.h5')))
        self.assertEqual([r['state'] for r in env.rows()], ['COMMITTED'])
        self.assertFalse(env.done(PILOT))

    def test_7_deadline_during_a_root(self):
        env = Env(self.base)
        clock = {'now': 0.0}

        class Late(job_repack.Job):
            def one_root(self, r):
                clock['now'] += 100.0  # the deadline passes while this root is being processed
                super().one_root(r)

        client = StandIn(env.scheduler)
        _code, term, _job = env.run(Late, 'rest', client, over={'deadline_s': 50}, clock=lambda: clock['now'])
        first, second = SPEC3[1][0], SPEC3[2][0]
        self.assertEqual(term['state'], 'deadline_after_' + first, term)
        self.assertTrue(env.done(first))
        self.assertFalse(os.path.exists(env.out(second)))
        self.assertEqual([(r['task_id'], r['state']) for r in env.rows()], [('autobot_h5:trainorder-%s-a01' % first, 'COMMITTED')])

    def test_8_restart_skips_recorded_and_stops_on_unrecorded(self):
        env = Env(self.base)
        clock = {'now': 0.0}

        class Late(job_repack.Job):
            def one_root(self, r):
                clock['now'] += 100.0
                super().one_root(r)

        _code, term0, _job = env.run(Late, 'rest', StandIn(env.scheduler), over={'deadline_s': 50}, clock=lambda: clock['now'])
        self.assertEqual(term0['state'], 'deadline_after_' + SPEC3[1][0])
        client = StandIn(env.scheduler)
        _code, term, _job = env.run(job_repack.Job, 'rest', client)
        self.assertEqual(term['state'], 'completed_verified', term)
        self.assertEqual(client.calls.count('reserve'), 1)  # only the root not yet done
        self.assertEqual(sorted(r['state'] for r in env.rows()), ['COMMITTED', 'COMMITTED'])
        os.mkdir(env.out(PILOT))  # a root directory this job never recorded
        client3 = StandIn(env.scheduler)
        _code, term3, _job = env.run(job_repack.Job, 'rest', client3)
        self.assertEqual(term3['state'], 'stopped_precheck', term3)
        self.assertIn('not recorded', term3['detail']['reason'])
        self.assertNotIn('reserve', client3.calls)


if __name__ == '__main__':
    unittest.main()

```


---

## File: `REPACK_PILOT_REQUEST.md` (SHA-256 b2b2f93735b67c3aa00a12cd17bb6dc9239b0b04ac2671f1fe3bfc05519e993a)

```markdown
# 执行申请：CL106r1 重排试点（根 0007），一次 SSH 脱离启动

依据：`PROMPT_CL106r1_repack_job_local.md`（`381eb623…`）；审查方对 `REPORT_CL106r1.md`（`90365913…`）的裁定（2026-11-06，用户粘贴，5 条）；协议事实见 `REPORT_CL106r1.md` §1。本申请只申请**试点**；其余 19 根另见 `REPACK_REST_REQUEST.md`。状态读取每次另批。

## 1. 批准行
- 启动：`批准 CL106r1：重排试点作业脱离启动`
- 状态读取（每次一批，各自一个 `read_NN`）：`批准 CL106r1：重排试点作业状态读取`

## 2. 命令与 stdin
- 启动：`python run_repack_start.py "批准 CL106r1：重排试点作业脱离启动" --confirmed "<批准原文>"`，在 PowerShell 中运行（`cl104_repack\`）。
- 远端命令：`P/env/miniforge3/envs/unitraj_cu128/bin/python -B -I -S -`（P＝`/mnt/disk1/thsxw/unitraj_av2_v1`）。
- **启动 stdin SHA-256**：`414adead2954c853a157b9d6a0f032391e160dfa384c261f077375e930f80752`（173,329 B；按 CL104r2 重做，原 47a4e9f6 作废）。它由两部分组成：payload 行，以及 `run_repack_start.py` 内嵌的远端脚本（`REMOTE_SRC`，SHA `0c2780f4…a003db`）。payload 带 `job_repack.py` `357a84f4…`、`repack_h5.py` `a099173c…`（CL104r2）、`verify_repack.py` `84c8883a…`（CL104r2）、根表 `8b6c1a8a…`，以及 job.json `3174f503…d187`。
- **状态读取 stdin SHA-256**：`9149e1c2a900e0cc8097f65fb8d147047eafedcdeb5ad86392b6bb598a535f5f`。远端脚本是 `tpack_t7r1/remote_t7_status.py`（`4d016635…`），逐字节沿用。
- 步骤 1–3 在本机运行：核绑定、token 扫描、内存编译、stdin SHA、本机进程与 VPN 清单。不带 `--confirmed` 时到第 3 步停下，退出码 5，不连接服务器。
- SSH 只用一次，不重试；超时 300 s。

## 3. 远端启动做什么（一次 SSH，几秒）
1. 核账号与主机名、解释器存在。`P/code/task_CL106_repack_pilot_s01` 必须不存在；三处目标路径都不得含符号链接，父目录须存在。payload 内各文件的 SHA 须相符。不满足就不写任何东西，`started=false`。
2. 新建部署目录，写入 4 个文件（0444）以及 `job/job.json`（0444）。`P/runtime/task_CL106_repack`、`P/data/h5_trainorder` 不存在时各建一个空目录。
3. 用 `start_new_session` 脱离启动 `python -B -I <部署目录>/job_repack.py <部署目录>/job`：stdin 为 /dev/null，stdout、stderr 写入 job 目录。写 `job_started.json`（pid、start_ticks、lstart），等 5 s 后看进程是否仍在。
4. 不连接账本，不读 H5，不发信号，不删除任何文件。

## 4. 作业做什么（脱离后）
- **2.1 预检**（只读；不通过即 `stopped_precheck`，不写数据）：
  - 依次核对：`nvidia-smi` 返回 0；用 `ledger_client.py`（`P/code/task_C_cross_stage_ledger_v1_2`）读账本 `status`，加载前核其 SHA＝`b048aabe…`，并核对源码里没有 `settimeout`／`setblocking`；根表 SHA；清单 SHA＝`a5a28b88…`。
  - 读 20 个原 `0.h5`、`file_list.pkl` 的占用与 SHA，与根表比对。
  - `verify_repack.py --order-only`。
  - `h5_trainorder/` 下已有的目录都必须有本作业的 done 记录，且账本中为 COMMITTED。0007 的 task_id 不得已在账本中。
- **2.2 根 0007**：
  - 预占前读 `status`，核两道门：已提交＋已预占＋固定＋R ≤ 上限；free − inflight − R ≥ 4×10¹²。R＝原占用＋⌈原占用×2%⌉（取整到 MiB）＋256 MiB。另外不得有别的 `autobot_h5:trainorder-*` 处于 ACTIVE 或 HELD。
  - `reserve(task_id='autobot_h5:trainorder-train-s02-batch-0007-autobot-full-a01', stage='autobot_h5', component='h5_trainorder_repack', output_root=P/data/h5_trainorder/<根>, R)`，然后 `authorize_write(0, R)`。
  - 在本进程内调用 `repack_h5`（CL104r2），`--max-allocated-bytes R−256 MiB`。每次写之前检查 U＋界＋C ≤ 上限（C＝64 MiB＋P＋8 KiB），不满足就在越过上限之前停。0007 的余量约 434.8 MB（1.668%，0.h5 为估值，见 REPORT_CL106r1.md §3）。
  - 两次快照（间隔 2 s）后 `commit(actual, artifact_path=根目录, sha256=目录清单 SHA)`。
  - 再跑 `verify_repack.py --root`，结果另存到 `P/runtime/task_CL106_repack/verify/<根>.jsonl`。按 CL104r2，`--root` 通过只有在同一根表、同一清单的 `--order-only` 也通过时才算数；预检中的 `--order-only` 结果会记进该根的 done 记录。
  - 回复丢失与超额按裁定处理（120 s 超时；reserve 按 task_id、commit 按 token 各对账一次；`OverrunStop` 后先关闭 HDF5、量占用，≤R 才 hold，否则 `stopped_overrun_unbillable`）。
- **2.3 吞吐对比**（新文件、原文件各一轮）：
  - 每轮之前按根表顺序整文件顺序读其他根的 `0.h5`，累计 ≥ 90 GiB，以驱逐缓存。随后用 mincore 记录新旧两个 `0.h5` 的页缓存驻留比例；不到 10% 时照实记录，照常继续。
  - 然后按 rev10 的读取路径读 0007 训练顺序的前 20,000 个样本：同 io_diag，`CUDA_VISIBLE_DEVICES=''`，workers 2，batch 128，SequentialSampler。新文件以 `h5_dir=P/data/h5_trainorder/<根>`、`train_data_path=data/<根>/h5_trainorder` 读取。
  - 记录每秒样本数、MB/s（按文件平均样本字节数估算）、`__getitem__` 的 P50 与 P90、Cached 变化。结果写入 `pilot/throughput.json`。
- 终态 `pilot_completed` 后作业结束，等用户裁定是否继续。COMMITTED 只表示空间已入账，不表示数据被接受。

## 5. 读写清单
| 类别 | 内容 |
|---|---|
| 读 | 账本 `status`（socket）；`ledger_client.py`；20 个原根的 `0.h5`、`file_list.pkl`（SHA 全读一遍，0007 再读两次：重写一次、核对一次）；清单 `…/runs/bdd7bd70…/sample_manifest.jsonl`；rev10 代码与配置 `P/code/task_CL99_formal/configs/formal-s20261006-main.json`（`280d7e40…`）；驱逐缓存时读其他根约 90 GiB，共两次 |
| 写（账本内计量） | `P/data/h5_trainorder/train-s02-batch-0007-autobot-full/{0.h5,file_list.pkl}` |
| 写（账本外，小文件） | 部署目录 `P/code/task_CL106_repack_pilot_s01/`（约 160 KB）及其 `job/`（行日志、终态、order-only 输出）；`P/runtime/task_CL106_repack/{done,verify,pilot}/`；`P/data/h5_trainorder/` 空目录 |
| 账本写操作 | 0007 一次 `reserve`、一次 `authorize_write`，之后要么一次 `commit`，要么失败时一次 `hold`；不调用 `close_held`，不调用 `extend` |
| 不做 | 不用 GPU，不发信号，不删除、不改名任何文件，不碰原根，不调用 checkpoint |

## 6. 退出码（本机 runner）
0：作业已脱离运行（不说明结果）；6：未启动作业；1：SSH 结果不清楚；2：argv 不对；3：本机核对不通过；4：attempt 已存在；5：停在本机清单那一步。作业终态写在 `job/terminal.json`，由状态读取取回。可能的终态：`pilot_completed`、`stopped_precheck`、`stopped_budget_gate`、`stopped_reservation_busy`、`stopped_reserve_unconfirmed`、`stopped_reserve_mismatch`、`held`、`stopped_hold_unconfirmed`、`stopped_overrun_unbillable`、`stopped_commit_unconfirmed`、`stopped_commit_state_unexpected`、`verify_failed`、`error`。

## 7. 预计时长（推断）
- 预检：SHA 全读约 483 GB，按 186–241 MB/s 约 33–43 min；order-only 几分钟。
- 0007（约 26 GB，按均值估算）：重写时随机读原文件，约 38,063 个样本按每秒 22.6–29.8 个约 21–28 min；verify `--root` 再随机读一遍原文件，加上两个文件的 SHA，约 30–40 min。合计约 1–1.5 h。
- 吞吐对比：驱逐两次共约 190 GB，约 13–17 min；原文件 20,000 个样本约 11–15 min，新文件未知（预计更快）。约 0.5 h。
- **合计约 2.2–3 h（推断）**。没有时间上限；作业不会自行中止，状态读取只做读取。

## 8. 已知风险与本地未覆盖
- CL105 之后账本守护进程 2830719 是否还在，本地没有读数；它不在时，作业在预检阶段停为 `stopped_precheck`。启动 runner 不检查它。
- CL104r2 在给了上限时每个 group 之前都会 flush，约 3.8 万次 flush 的耗时与新文件布局都没有测过。重写用时可能比 §7 的估计长。
- 服务器上 h5py 3.16 与 HDF5 的行为、rev10 读取路径的真实表现，本地都没有覆盖（WSL：h5py 3.6.0，HDF5 1.10.7，没有 torch，吞吐一轮在测试里用桩函数代替）。
- 额度（推断）：按 CL105 的读数，`autobot_h5` 余量 520,994,465,792 B，0007 的 R 约 26.8 GB，足够。实际以作业预占前读到的 `status` 为准。

```


---

## File: `REPACK_REST_REQUEST.md` (SHA-256 8adceccefeb5a9b1c9f1c4d854abda7e18e5c45f4177fa6eec4b5bff1a6c9d7b)

```markdown
# 执行申请：CL106r1 重排其余 19 根，一次 SSH 脱离启动

依据同 `REPACK_PILOT_REQUEST.md`。只应在试点终态为 `pilot_completed`、并且用户裁定继续之后申请。启动 runner 不检查试点结果；作业预检要求 `h5_trainorder/` 下已有的目录（试点的 0007）都有 done 记录、并且账本中为 COMMITTED，否则 `stopped_precheck`。

## 1. 批准行
- 启动：`批准 CL106r1：重排其余 19 根作业脱离启动`
- 状态读取（每次一批）：`批准 CL106r1：重排其余作业状态读取`

## 2. 命令与 stdin
- 启动：`python run_repack_start.py "批准 CL106r1：重排其余 19 根作业脱离启动" --confirmed "<批准原文>"`，在 PowerShell 中运行。
- **启动 stdin SHA-256**：`b3facb3fc756dca9fd67c87470a13117ef3517d076fbc73cb8cc151cc690a5ff`（173,317 B；按 CL104r2 重做，原 4a0eeecf 作废）。远端脚本与试点相同（`0c2780f4…`），代码文件也相同（`repack_h5.py` `a099173c`、`verify_repack.py` `84c8883a`）；job.json 为 `8f783085…792e`，其中 `phase=rest`，部署目录为 `P/code/task_CL106_repack_rest_s01`。
- **状态读取 stdin SHA-256**：`a054957eba4714dfae1dac6f4a7a6c21cdc3251dac641ee4d0a79602f21f135c`。
- 远端命令、本机步骤、一次 SSH、300 s 超时，均同试点。

## 3. 作业做什么
- 预检同试点 2.1，本阶段的根是除 0007 以外的 19 根，按根表顺序。已有目录的根如果记录齐全（done 记录、核对通过、账本 COMMITTED）就跳过，否则停。
- 每根走一遍 2.2：同一时刻只有一个预占；task_id `autobot_h5:trainorder-<根>-a01`；预占前核两道门；`--max-allocated-bytes R−256 MiB`（CL104r2 在越过上限前停；19 根的余量为 1.595%–1.695%，其中 0006-r2、0008 的 0.h5 为估值，见 REPORT_CL106r1.md §3）；`commit` 之后跑 `verify --root`，它与预检中同一输入的 `--order-only` 一起才算核对通过。某一根核对不通过，即 `verify_failed`，新文件保留，作业停止。
- 检查时限 129,600 s（36 h，只是检查时限，从作业启动时算起）：每根结算并核对完之后才看是否到时。到时而后面还有根，就停为 `deadline_after_<根>`，不在一根中途停止。
- 全部完成：`completed_verified`。仍需用户签冻结等价登记，才算接受。
- 不做吞吐对比；不用 GPU。

## 4. 读写清单
| 类别 | 内容 |
|---|---|
| 读 | 同试点，但不读 rev10、不做驱逐；每根的原 `0.h5` 读三次：预检 SHA、重写、核对 |
| 写（账本内计量） | 19 个 `P/data/h5_trainorder/<根>/{0.h5,file_list.pkl}` |
| 写（账本外，小文件） | `P/code/task_CL106_repack_rest_s01/` 及其 `job/`；`P/runtime/task_CL106_repack/{done,verify}/` 下每根各几个文件 |
| 账本写操作 | 每根一次 `reserve`、一次 `authorize_write`，之后要么一次 `commit`，要么失败时一次 `hold` |
| 不做 | 同试点 |

## 5. 退出码
同试点。可能的终态：`completed_verified`、`deadline_after_<根>`，以及试点所列的各个停止终态（没有 `pilot_completed`）。

## 6. 预计时长（推断）
预检约 0.6–0.8 h；每根约 1–1.5 h，19 根约 19–29 h。**合计约 20–30 h**，在 36 h 检查时限内（推断）。CL104r2 在每个 group 之前都 flush，这部分耗时没有测过；用时可能更长，到 36 h 时按 `deadline_after_<根>` 停。

## 7. 额度（推断，只列算术）
- 按 CL105 的 status：`autobot_h5` 余量 520,994,465,792 B。
- 20 根原数据约 483 GB（REPORT_CL104.md §5，其中 4 根为估值）。新根逐根 COMMITTED 后按实际占用入账；每根预占时只多占 2%＋256 MiB 的余量（最大一根约 0.9 GB）。
- 如果新根占用与原根相近，全部完成后余量约 38 GB。新根比原根大 8% 以上，最后几根就可能在预占前停为 `stopped_budget_gate`，此时不写入。
- 磁盘：free 7.22 TB − 4 TB 下限＝3.22 TB，足够。
- 以上都按旧读数推断，以作业每次预占前读到的 `status` 为准。
- 重来需要换尾号（`-a02`）和输出目录，须另行裁定；本作业不会自动换。

```


---

## File: `ledger_client.py` (SHA-256 b048aabe884bdafe7c627fd6a7977b5b8f7bd74296b0bc255b14cc11296b2805)

```python
#!/usr/bin/env python3
"""Socket-only client; deliberately contains no SQLite import or ledger write path."""
from __future__ import annotations

import json
import socket
from pathlib import Path
from typing import Any, Mapping


class LedgerClientError(RuntimeError):
    def __init__(self, code: str, message: str):
        super().__init__(f"{code}: {message}")
        self.code = code


class LedgerClient:
    def __init__(self, endpoint: Mapping[str, Any]):
        self.endpoint = dict(endpoint)

    @classmethod
    def from_config(cls, path: Path) -> "LedgerClient":
        raw = json.loads(Path(path).read_text(encoding="utf-8"))
        return cls(raw["endpoint"])

    def call(self, op: str, **payload: Any) -> dict[str, Any]:
        kind = self.endpoint["kind"]
        sock = socket.socket(socket.AF_UNIX if kind == "unix" else socket.AF_INET, socket.SOCK_STREAM)
        try:
            if kind == "unix":
                sock.connect(str(self.endpoint["path"]))
            else:
                sock.connect((str(self.endpoint.get("host", "127.0.0.1")), int(self.endpoint["port"])))
            sock.sendall((json.dumps({"op": op, **payload}, sort_keys=True) + "\n").encode("utf-8"))
            with sock.makefile("rb") as handle:
                response = json.loads(handle.readline(1024 * 1024).decode("utf-8"))
        finally:
            sock.close()
        if not response.get("ok"):
            error = response.get("error", {})
            raise LedgerClientError(str(error.get("code", "UNKNOWN")), str(error.get("message", "")))
        return dict(response["result"])

    def reserve(self, **kwargs: Any) -> dict[str, Any]:
        return self.call("reserve", **kwargs)

    def extend(self, **kwargs: Any) -> dict[str, Any]:
        return self.call("extend", **kwargs)

    def authorize_write(self, **kwargs: Any) -> dict[str, Any]:
        return self.call("authorize_write", **kwargs)

    def commit(self, **kwargs: Any) -> dict[str, Any]:
        return self.call("commit", **kwargs)

    def hold(self, **kwargs: Any) -> dict[str, Any]:
        return self.call("hold", **kwargs)

    def close_held(self, **kwargs: Any) -> dict[str, Any]:
        return self.call("close_held", **kwargs)

    def status(self) -> dict[str, Any]:
        return self.call("status")

```


---

## File: `cross_stage_ledger.py` (SHA-256 81af76204a029a9087e50259e3514367269a92a02352af6714000d22322e0d8f)

```python
#!/usr/bin/env python3
"""Single-writer cross-stage reservation ledger and local RPC service.

Only :class:`LedgerScheduler` opens SQLite.  Workers use ledger_client.py over a
local socket, so reservation admission and registration occur in one SQLite
transaction owned by the scheduler process.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import socket
import socketserver
import sqlite3
import stat
import struct
import time
import uuid
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Mapping


SCHEMA_VERSION = 1
COUNTED_STATES = ("ACTIVE", "HELD")


class LedgerError(RuntimeError):
    code = "LEDGER_ERROR"


class BudgetRejected(LedgerError):
    code = "PROJECT_BUDGET_REJECTED"


class DiskRejected(LedgerError):
    code = "DISK_GATE_REJECTED"


class ExtensionRequired(LedgerError):
    code = "EXTENSION_REQUIRED"


class StateRejected(LedgerError):
    code = "STATE_REJECTED"


class ConfigRejected(LedgerError):
    code = "CONFIG_REJECTED"


def _now_ns() -> int:
    return time.time_ns()


def _canonical_json(value: object) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def _safe_resolve_under(root: Path, value: str | Path) -> Path:
    root = root.resolve()
    target = Path(value).resolve()
    if target != root and root not in target.parents:
        raise ConfigRejected(f"path escapes project root: {target}")
    return target


def _tree_allocated_bytes(root: Path) -> int:
    if not root.exists() or root.is_symlink():
        raise ConfigRejected(f"legacy committed path is missing or a symlink: {root}")
    total = 0
    for path in [root, *root.rglob("*")]:
        if path.is_symlink():
            raise ConfigRejected(f"symlink in legacy committed tree: {path}")
        stat_result = path.stat()
        blocks = getattr(stat_result, "st_blocks", None)
        total += int(blocks * 512 if blocks is not None else stat_result.st_size)
    return total


def _tree_state(root: Path) -> dict[str, Any]:
    """Return a stable metadata snapshot without changing or opening files for write."""
    if not root.exists() or root.is_symlink():
        raise StateRejected(f"residual root is missing or a symlink: {root}")
    rows: list[tuple[str, str, int, int, int]] = []
    logical = allocated = files = 0
    for path in [root, *root.rglob("*")]:
        if path.is_symlink():
            raise StateRejected(f"symlink in residual tree: {path}")
        st = path.stat()
        blocks = getattr(st, "st_blocks", None)
        alloc = int(blocks * 512 if blocks is not None else (st.st_size if path.is_file() else 0))
        relative = "." if path == root else path.relative_to(root).as_posix()
        kind = "f" if path.is_file() else "d" if path.is_dir() else "o"
        rows.append((relative, kind, int(st.st_size), alloc, int(st.st_mtime_ns)))
        allocated += alloc
        if path.is_file():
            files += 1
            logical += int(st.st_size)
    encoded = _canonical_json(rows).encode("utf-8")
    return {
        "actual_allocated_bytes": allocated,
        "logical_file_bytes": logical,
        "file_count": files,
        "entry_count": len(rows),
        "tree_state_sha256": hashlib.sha256(encoded).hexdigest(),
    }


def _path_is_under(root: Path, candidate: Path) -> bool:
    try:
        root = root.resolve()
        candidate = candidate.resolve()
    except (FileNotFoundError, OSError):
        return False
    return candidate == root or root in candidate.parents


def _proc_start_ticks(pid: int) -> int | None:
    try:
        raw = Path(f"/proc/{pid}/stat").read_text(encoding="utf-8")
        # Fields after the last ')' start at proc field 3; starttime is field 22.
        return int(raw[raw.rfind(")") + 2:].split()[19])
    except (FileNotFoundError, ProcessLookupError, PermissionError, OSError, ValueError, IndexError):
        return None


def _processes_referencing(root: Path, ignore_pids: set[int]) -> list[dict[str, Any]]:
    """Conservative Linux quiescence check; any unreadable live process is harmless.

    The project writer contract passes its output root on the command line.  We also
    inspect cwd and open descriptors for same-user processes.  This is an engineering
    stop control, not an absolute filesystem proof.
    """
    proc = Path("/proc")
    if not proc.is_dir():
        raise StateRejected("/proc is required for held-reservation worker-exit verification")
    root_text = str(root.resolve())
    found: list[dict[str, Any]] = []
    for entry in proc.iterdir():
        if not entry.name.isdigit():
            continue
        pid = int(entry.name)
        if pid in ignore_pids:
            continue
        reasons: list[str] = []
        try:
            cmdline = (entry / "cmdline").read_bytes().replace(b"\0", b" ").decode("utf-8", "replace")
            if root_text in cmdline:
                reasons.append("cmdline")
        except (FileNotFoundError, ProcessLookupError, PermissionError, OSError):
            pass
        try:
            if _path_is_under(root, Path(os.readlink(entry / "cwd"))):
                reasons.append("cwd")
        except (FileNotFoundError, ProcessLookupError, PermissionError, OSError):
            pass
        try:
            for fd in (entry / "fd").iterdir():
                try:
                    target = os.readlink(fd)
                    if target.endswith(" (deleted)"):
                        target = target[:-10]
                    if target.startswith("/") and _path_is_under(root, Path(target)):
                        reasons.append(f"fd:{fd.name}")
                        break
                except (FileNotFoundError, ProcessLookupError, PermissionError, OSError):
                    continue
        except (FileNotFoundError, ProcessLookupError, PermissionError, OSError):
            pass
        if reasons:
            found.append({"pid": pid, "start_ticks": _proc_start_ticks(pid), "reasons": sorted(set(reasons))})
    return found


@dataclass(frozen=True)
class Budget:
    name: str
    cap_bytes: int
    fixed_overhead_bytes: int


@dataclass(frozen=True)
class LedgerConfig:
    project_root: Path
    ledger_path: Path
    reserve_free_bytes: int
    budgets: Mapping[str, Budget]
    legacy_committed: tuple[Mapping[str, Any], ...]
    endpoint: Mapping[str, Any]
    allocation_quantum_bytes: int
    per_artifact_allocation_margin_bytes: int

    @classmethod
    def load(cls, path: Path) -> "LedgerConfig":
        raw = json.loads(Path(path).read_text(encoding="utf-8"))
        if raw.get("schema") != "cross-stage-budget-config-v1":
            raise ConfigRejected("unsupported config schema")
        project_root = Path(raw["project_root"]).resolve()
        ledger_path = _safe_resolve_under(project_root, raw["ledger_path"])
        reserve = int(raw["reserve_free_bytes"])
        if reserve != 4_000_000_000_000:
            raise ConfigRejected("the production reserve must be exactly decimal 4 TB")
        budgets: dict[str, Budget] = {}
        for name, row in raw["budgets"].items():
            cap = int(row["cap_bytes"])
            fixed = int(row["fixed_overhead_bytes"])
            if cap <= 0 or fixed < 0 or fixed >= cap:
                raise ConfigRejected(f"invalid budget {name}")
            budgets[name] = Budget(name, cap, fixed)
        expected_caps = {
            "scenes": 900_000_000_000,
            "wayformer_h5": 2_250_000_000_000,
            "autobot_h5": 1_100_000_000_000,
        }
        if {k: v.cap_bytes for k, v in budgets.items()} != expected_caps:
            raise ConfigRejected("production stage caps differ from registered values")
        legacy: list[Mapping[str, Any]] = []
        for row in raw.get("legacy_committed", []):
            stage = str(row["stage"])
            if stage not in budgets:
                raise ConfigRejected(f"legacy artifact has unknown stage {stage}")
            actual = int(row["actual_allocated_bytes"])
            if actual < 0:
                raise ConfigRejected("negative legacy committed bytes")
            legacy.append({**row, "stage": stage, "actual_allocated_bytes": actual})
        quantum = int(raw.get("allocation_quantum_bytes", 4096))
        margin = int(raw.get("per_artifact_allocation_margin_bytes", 65536))
        if quantum <= 0 or margin < 0:
            raise ConfigRejected("invalid allocation risk-control values")
        endpoint = dict(raw["endpoint"])
        if endpoint.get("kind") not in {"unix", "tcp"}:
            raise ConfigRejected("endpoint kind must be unix or tcp")
        if endpoint["kind"] == "unix":
            _safe_resolve_under(project_root, endpoint["path"])
        return cls(project_root, ledger_path, reserve, budgets, tuple(legacy), endpoint, quantum, margin)


class LedgerScheduler:
    """The only component allowed to open the ledger database."""

    def __init__(self, config: LedgerConfig, disk_free: Callable[[Path], int] | None = None,
                 process_refs: Callable[[Path, set[int]], list[dict[str, Any]]] | None = None,
                 sleeper: Callable[[float], None] | None = None):
        self.config = config
        self._disk_free = disk_free or (lambda p: shutil.disk_usage(p).free)
        self._process_refs = process_refs or _processes_referencing
        self._sleep = sleeper or time.sleep
        config.ledger_path.parent.mkdir(parents=True, exist_ok=True)
        self.db = sqlite3.connect(config.ledger_path, isolation_level=None)
        self.db.row_factory = sqlite3.Row
        self.db.execute("PRAGMA journal_mode=WAL")
        self.db.execute("PRAGMA synchronous=FULL")
        self.db.execute("PRAGMA foreign_keys=ON")
        self._initialize()

    def close(self) -> None:
        self.db.close()

    def _initialize(self) -> None:
        self.db.executescript(
            """
            CREATE TABLE IF NOT EXISTS metadata(key TEXT PRIMARY KEY, value TEXT NOT NULL);
            CREATE TABLE IF NOT EXISTS budgets(
              stage TEXT PRIMARY KEY, cap_bytes INTEGER NOT NULL, fixed_overhead_bytes INTEGER NOT NULL);
            CREATE TABLE IF NOT EXISTS reservations(
              token TEXT PRIMARY KEY, task_id TEXT NOT NULL UNIQUE, stage TEXT NOT NULL,
              component TEXT NOT NULL, output_root TEXT NOT NULL,
              reserved_bytes INTEGER NOT NULL, actual_written_bytes INTEGER NOT NULL DEFAULT 0,
              state TEXT NOT NULL, created_unix_ns INTEGER NOT NULL, updated_unix_ns INTEGER NOT NULL,
              FOREIGN KEY(stage) REFERENCES budgets(stage));
            CREATE TABLE IF NOT EXISTS artifacts(
              artifact_id TEXT PRIMARY KEY, task_id TEXT NOT NULL, stage TEXT NOT NULL,
              component TEXT NOT NULL, path TEXT NOT NULL UNIQUE,
              actual_allocated_bytes INTEGER NOT NULL, sha256 TEXT,
              committed_unix_ns INTEGER NOT NULL, source TEXT NOT NULL,
              FOREIGN KEY(stage) REFERENCES budgets(stage));
            CREATE TABLE IF NOT EXISTS events(
              sequence INTEGER PRIMARY KEY AUTOINCREMENT, unix_ns INTEGER NOT NULL,
              kind TEXT NOT NULL, task_id TEXT, stage TEXT, payload_json TEXT NOT NULL);
            """
        )
        with self._tx():
            existing = self.db.execute("SELECT value FROM metadata WHERE key='schema_version'").fetchone()
            if existing is None:
                self.db.execute("INSERT INTO metadata VALUES('schema_version', ?)", (str(SCHEMA_VERSION),))
                self.db.execute("INSERT INTO metadata VALUES('config_json', ?)", (self._config_identity(),))
                for budget in self.config.budgets.values():
                    self.db.execute(
                        "INSERT INTO budgets VALUES(?,?,?)",
                        (budget.name, budget.cap_bytes, budget.fixed_overhead_bytes),
                    )
                for row in self.config.legacy_committed:
                    if bool(row.get("verify_existing_at_start", False)):
                        observed = _tree_allocated_bytes(Path(str(row["path"])))
                        if observed != int(row["actual_allocated_bytes"]):
                            raise ConfigRejected(
                                f"legacy occupancy changed for {row['path']}: "
                                f"configured={row['actual_allocated_bytes']} observed={observed}"
                            )
                    self.db.execute(
                        "INSERT INTO artifacts VALUES(?,?,?,?,?,?,?,?,?)",
                        (
                            str(row["artifact_id"]), str(row.get("task_id", "legacy-baseline")), row["stage"],
                            str(row.get("component", "legacy_published")), str(row["path"]),
                            int(row["actual_allocated_bytes"]), row.get("sha256"), _now_ns(), "LEGACY_BASELINE",
                        ),
                    )
                self._event("ledger_initialized", payload={"legacy_entries": len(self.config.legacy_committed)})
            else:
                if int(existing["value"]) != SCHEMA_VERSION:
                    raise ConfigRejected("ledger schema version mismatch")
                saved = self.db.execute("SELECT value FROM metadata WHERE key='config_json'").fetchone()["value"]
                if saved != self._config_identity():
                    raise ConfigRejected("existing ledger is bound to a different config")

    def _config_identity(self) -> str:
        return _canonical_json({
            "project_root": str(self.config.project_root),
            "reserve_free_bytes": self.config.reserve_free_bytes,
            "budgets": {k: {"cap_bytes": v.cap_bytes, "fixed_overhead_bytes": v.fixed_overhead_bytes}
                        for k, v in sorted(self.config.budgets.items())},
            "legacy_committed": list(self.config.legacy_committed),
        })

    class _Tx:
        def __init__(self, outer: "LedgerScheduler"):
            self.outer = outer
        def __enter__(self):
            self.outer.db.execute("BEGIN IMMEDIATE")
        def __exit__(self, typ, value, tb):
            self.outer.db.execute("ROLLBACK" if typ else "COMMIT")

    def _tx(self) -> "LedgerScheduler._Tx":
        return self._Tx(self)

    def _event(self, kind: str, task_id: str | None = None, stage: str | None = None,
               payload: Mapping[str, Any] | None = None) -> None:
        self.db.execute(
            "INSERT INTO events(unix_ns,kind,task_id,stage,payload_json) VALUES(?,?,?,?,?)",
            (_now_ns(), kind, task_id, stage, _canonical_json(dict(payload or {}))),
        )

    def _budget_usage(self, stage: str) -> dict[str, int]:
        budget = self.config.budgets.get(stage)
        if budget is None:
            raise StateRejected(f"unknown stage: {stage}")
        committed = int(self.db.execute(
            "SELECT COALESCE(SUM(actual_allocated_bytes),0) n FROM artifacts WHERE stage=?", (stage,)
        ).fetchone()["n"])
        reserved = int(self.db.execute(
            "SELECT COALESCE(SUM(reserved_bytes),0) n FROM reservations WHERE stage=? AND state IN ('ACTIVE','HELD')",
            (stage,),
        ).fetchone()["n"])
        return {"cap_bytes": budget.cap_bytes, "fixed_overhead_bytes": budget.fixed_overhead_bytes,
                "committed_bytes": committed, "reserved_bytes": reserved}

    def _inflight_unwritten(self) -> int:
        return int(self.db.execute(
            "SELECT COALESCE(SUM(MAX(reserved_bytes-actual_written_bytes,0)),0) n "
            "FROM reservations WHERE state IN ('ACTIVE','HELD')"
        ).fetchone()["n"])

    def _read_free(self) -> int:
        return int(self._disk_free(self.config.project_root))

    def _check_project_gate(self, stage: str, additional: int) -> dict[str, int]:
        usage = self._budget_usage(stage)
        projected = usage["committed_bytes"] + usage["reserved_bytes"] + usage["fixed_overhead_bytes"] + additional
        if projected > usage["cap_bytes"]:
            raise BudgetRejected(
                f"{stage}: committed={usage['committed_bytes']} + reserved={usage['reserved_bytes']} + "
                f"fixed={usage['fixed_overhead_bytes']} + next={additional} > cap={usage['cap_bytes']}"
            )
        return {**usage, "next_bytes": additional, "projected_bytes": projected}

    def _check_disk_gate(self, additional: int) -> dict[str, int]:
        free = self._read_free()  # df is read for every dispatch/extension/checkpoint.
        unwritten = self._inflight_unwritten()
        projected = free - unwritten - additional
        if projected < self.config.reserve_free_bytes:
            raise DiskRejected(
                f"free={free} - inflight_unwritten={unwritten} - next={additional} "
                f"< reserve={self.config.reserve_free_bytes}"
            )
        return {"current_free_bytes": free, "inflight_unwritten_bytes": unwritten,
                "next_bytes": additional, "projected_free_bytes": projected,
                "reserve_free_bytes": self.config.reserve_free_bytes}

    def reserve(self, *, task_id: str, stage: str, component: str, output_root: str,
                bytes_requested: int) -> dict[str, Any]:
        amount = int(bytes_requested)
        if amount <= 0:
            raise StateRejected("reservation must be positive")
        output = _safe_resolve_under(self.config.project_root, output_root)
        token = uuid.uuid4().hex
        with self._tx():
            project = self._check_project_gate(stage, amount)
            disk = self._check_disk_gate(amount)
            now = _now_ns()
            self.db.execute(
                "INSERT INTO reservations VALUES(?,?,?,?,?,?,?,?,?,?)",
                (token, task_id, stage, component, str(output), amount, 0, "ACTIVE", now, now),
            )
            self._event("reservation_created", task_id, stage, {"token": token, "bytes": amount, "disk": disk})
        return {"token": token, "task_id": task_id, "stage": stage, "reserved_bytes": amount,
                "project_gate": project, "disk_gate": disk}

    def extend(self, *, token: str, additional_bytes: int) -> dict[str, Any]:
        additional = int(additional_bytes)
        if additional <= 0:
            raise StateRejected("extension must be positive")
        with self._tx():
            row = self._reservation(token, active_only=True)
            project = self._check_project_gate(row["stage"], additional)
            disk = self._check_disk_gate(additional)
            total = int(row["reserved_bytes"]) + additional
            self.db.execute("UPDATE reservations SET reserved_bytes=?, updated_unix_ns=? WHERE token=?",
                            (total, _now_ns(), token))
            self._event("reservation_extended", row["task_id"], row["stage"],
                        {"token": token, "additional_bytes": additional, "reserved_bytes": total, "disk": disk})
        return {"token": token, "reserved_bytes": total, "project_gate": project, "disk_gate": disk}

    def authorize_write(self, *, token: str, actual_written_bytes: int,
                        next_write_bytes: int) -> dict[str, Any]:
        actual = int(actual_written_bytes)
        upcoming = int(next_write_bytes)
        if actual < 0 or upcoming < 0:
            raise StateRejected("write checkpoint bytes must be non-negative")
        with self._tx():
            row = self._reservation(token, active_only=True)
            previous = int(row["actual_written_bytes"])
            if actual < previous:
                raise StateRejected("actual_written_bytes must be monotone")
            reserved = int(row["reserved_bytes"])
            if actual > reserved or actual + upcoming > reserved:
                need = max(0, actual + upcoming - reserved)
                raise ExtensionRequired(f"request at least {need} additional bytes before writing")
            self.db.execute("UPDATE reservations SET actual_written_bytes=?, updated_unix_ns=? WHERE token=?",
                            (actual, _now_ns(), token))
            # Current df already includes actual bytes. Only not-yet-written reservation remains are subtracted.
            disk = self._check_disk_gate(0)
            self._event("write_authorized", row["task_id"], row["stage"],
                        {"token": token, "actual_written_bytes": actual, "next_write_bytes": upcoming,
                         "disk": disk})
        return {"token": token, "authorized": True, "reserved_bytes": reserved,
                "actual_written_bytes": actual, "next_write_bytes": upcoming, "disk_gate": disk}

    def commit(self, *, token: str, actual_allocated_bytes: int, artifact_path: str,
               sha256: str | None = None) -> dict[str, Any]:
        actual = int(actual_allocated_bytes)
        if actual < 0:
            raise StateRejected("negative committed bytes")
        path = _safe_resolve_under(self.config.project_root, artifact_path)
        with self._tx():
            row = self._reservation(token, active_only=True)
            if actual > int(row["reserved_bytes"]):
                raise ExtensionRequired(f"request {actual-int(row['reserved_bytes'])} additional bytes before commit")
            if actual < int(row["actual_written_bytes"]):
                raise StateRejected("commit cannot shrink below last observed bytes")
            artifact_id = uuid.uuid4().hex
            self.db.execute(
                "INSERT INTO artifacts VALUES(?,?,?,?,?,?,?,?,?)",
                (artifact_id, row["task_id"], row["stage"], row["component"], str(path), actual,
                 sha256, _now_ns(), "PRODUCTION_COMMIT"),
            )
            self.db.execute("UPDATE reservations SET actual_written_bytes=?, state='COMMITTED', updated_unix_ns=? WHERE token=?",
                            (actual, _now_ns(), token))
            self._event("reservation_committed", row["task_id"], row["stage"],
                        {"token": token, "artifact_id": artifact_id, "actual_allocated_bytes": actual})
        return {"token": token, "artifact_id": artifact_id, "committed_bytes": actual, "path": str(path)}

    def hold(self, *, token: str, actual_written_bytes: int, reason: str) -> dict[str, Any]:
        actual = int(actual_written_bytes)
        with self._tx():
            row = self._reservation(token, active_only=True)
            if actual < int(row["actual_written_bytes"]) or actual > int(row["reserved_bytes"]):
                raise StateRejected("invalid held-byte checkpoint")
            self.db.execute("UPDATE reservations SET actual_written_bytes=?, state='HELD', updated_unix_ns=? WHERE token=?",
                            (actual, _now_ns(), token))
            self._event("reservation_held", row["task_id"], row["stage"],
                        {"token": token, "actual_written_bytes": actual, "reason": str(reason)})
        return {"token": token, "state": "HELD", "actual_written_bytes": actual,
                "reserved_bytes": int(row["reserved_bytes"])}

    def close_held(self, *, token: str, expected_task_id: str, expected_output_root: str,
                   worker_pid: int | None = None, worker_start_ticks: int | None = None,
                   _requester_pid: int | None = None) -> dict[str, Any]:
        """Account retained residue and release only the unused part of a HELD cap.

        No file is removed, truncated, renamed, or rewritten.  The residual tree is
        observed twice after confirming no process references it.  The actual tree
        allocation becomes a committed artifact; only reserved-actual is released.
        """
        row = self._reservation(token, active_only=False)
        if row["state"] != "HELD":
            raise StateRejected(f"reservation is not HELD: {row['state']}")
        if str(row["task_id"]) != str(expected_task_id):
            raise StateRejected("expected task id does not match the HELD reservation")
        output = _safe_resolve_under(self.config.project_root, expected_output_root)
        if output != Path(str(row["output_root"])).resolve():
            raise StateRejected("expected output root does not match the HELD reservation")
        if (worker_pid is None) != (worker_start_ticks is None):
            raise StateRejected("worker_pid and worker_start_ticks must be supplied together")
        worker_proof: dict[str, Any]
        if worker_pid is not None:
            if int(worker_pid) <= 0 or int(worker_start_ticks) < 0:
                raise StateRejected("invalid worker identity")
            observed_start = _proc_start_ticks(int(worker_pid))
            if observed_start == int(worker_start_ticks):
                raise StateRejected("corresponding worker is still running")
            worker_proof = {
                "mode": "PID_START_IDENTITY_EXITED",
                "worker_pid": int(worker_pid),
                "worker_start_ticks": int(worker_start_ticks),
                "current_pid_start_ticks": observed_start,
            }
        else:
            worker_proof = {"mode": "LEGACY_UNBOUND_PATH_QUIESCENCE"}
        ignore = {os.getpid()}
        if _requester_pid is not None:
            ignore.add(int(_requester_pid))
        refs_before = self._process_refs(output, ignore)
        if refs_before:
            raise StateRejected(f"process still references HELD output root: {refs_before}")
        first = _tree_state(output)
        self._sleep(2.0)
        refs_after = self._process_refs(output, ignore)
        if refs_after:
            raise StateRejected(f"process began referencing HELD output root: {refs_after}")
        second = _tree_state(output)
        if first != second:
            raise StateRejected("HELD residual tree changed during the 2-second quiescence interval")
        actual = int(second["actual_allocated_bytes"])
        reserved = int(row["reserved_bytes"])
        if actual > reserved:
            raise ExtensionRequired(f"residual exceeds reservation by {actual-reserved} bytes")
        with self._tx():
            current = self._reservation(token, active_only=False)
            if current["state"] != "HELD" or int(current["updated_unix_ns"]) != int(row["updated_unix_ns"]):
                raise StateRejected("HELD reservation changed during close verification")
            artifact_id = uuid.uuid4().hex
            self.db.execute(
                "INSERT INTO artifacts VALUES(?,?,?,?,?,?,?,?,?)",
                (artifact_id, current["task_id"], current["stage"], current["component"], str(output),
                 actual, None, _now_ns(), "HELD_RESIDUAL_COMMIT"),
            )
            self.db.execute(
                "UPDATE reservations SET actual_written_bytes=?, state='CLOSED_RESIDUAL', updated_unix_ns=? WHERE token=?",
                (actual, _now_ns(), token),
            )
            payload = {
                "token": token,
                "artifact_id": artifact_id,
                "previous_actual_written_bytes": int(current["actual_written_bytes"]),
                "residual": second,
                "released_unused_bytes": reserved - actual,
                "post_exit_reconciled_delta_bytes": int(current["actual_written_bytes"]) - actual,
                "worker_exit_proof": worker_proof,
                "process_reference_checks": 2,
                "quiescence_seconds": 2.0,
                "files_modified_or_deleted": False,
            }
            self._event("held_reservation_closed", current["task_id"], current["stage"], payload)
        return {
            "token": token,
            "state": "CLOSED_RESIDUAL",
            "artifact_id": artifact_id,
            "committed_residual_bytes": actual,
            "released_unused_bytes": reserved - actual,
            "residual": second,
            "worker_exit_proof": worker_proof,
            "files_modified_or_deleted": False,
        }

    def status(self) -> dict[str, Any]:
        stages = {name: self._budget_usage(name) for name in sorted(self.config.budgets)}
        free = self._read_free()
        reservations = [dict(r) for r in self.db.execute(
            "SELECT token,task_id,stage,component,output_root,reserved_bytes,actual_written_bytes,state "
            "FROM reservations ORDER BY created_unix_ns"
        )]
        return {"schema": "cross-stage-ledger-status-v1", "stages": stages,
                "current_free_bytes": free, "inflight_unwritten_bytes": self._inflight_unwritten(),
                "reserve_free_bytes": self.config.reserve_free_bytes, "reservations": reservations}

    def _reservation(self, token: str, *, active_only: bool) -> sqlite3.Row:
        row = self.db.execute("SELECT * FROM reservations WHERE token=?", (token,)).fetchone()
        if row is None:
            raise StateRejected("unknown reservation token")
        if active_only and row["state"] != "ACTIVE":
            raise StateRejected(f"reservation is not ACTIVE: {row['state']}")
        return row


class _RPCHandler(socketserver.StreamRequestHandler):
    def handle(self) -> None:
        raw = self.rfile.readline(1024 * 1024)
        try:
            request = json.loads(raw.decode("utf-8"))
            op = request.pop("op")
            if op not in {"reserve", "extend", "authorize_write", "commit", "hold", "close_held", "status"}:
                raise StateRejected(f"unsupported operation: {op}")
            if op == "close_held" and hasattr(socket, "SO_PEERCRED"):
                try:
                    raw_cred = self.request.getsockopt(socket.SOL_SOCKET, socket.SO_PEERCRED, struct.calcsize("3i"))
                    request["_requester_pid"] = struct.unpack("3i", raw_cred)[0]
                except OSError:
                    pass
            result = getattr(self.server.scheduler, op)(**request)  # type: ignore[attr-defined]
            response = {"ok": True, "result": result}
        except LedgerError as exc:
            response = {"ok": False, "error": {"code": exc.code, "message": str(exc)}}
        except Exception as exc:
            response = {"ok": False, "error": {"code": "INTERNAL_ERROR", "message": str(exc)}}
        self.wfile.write((_canonical_json(response) + "\n").encode("utf-8"))


if hasattr(socketserver, "UnixStreamServer"):
    class _UnixServer(socketserver.UnixStreamServer):  # type: ignore[attr-defined]
        pass
else:  # Windows test hosts before Python exposed UnixStreamServer.
    _UnixServer = None


class _TCPServer(socketserver.TCPServer):
    allow_reuse_address = False


def serve(config: LedgerConfig) -> None:
    scheduler = LedgerScheduler(config)
    endpoint = config.endpoint
    if endpoint["kind"] == "unix":
        if _UnixServer is None:
            raise ConfigRejected("Unix-domain server is unavailable on this host")
        sock = _safe_resolve_under(config.project_root, endpoint["path"])
        sock.parent.mkdir(parents=True, exist_ok=True)
        if sock.exists() or sock.is_symlink():
            raise StateRejected(f"socket path already exists; inspect the previous scheduler: {sock}")
        server = _UnixServer(str(sock), _RPCHandler)
        os.chmod(sock, stat.S_IRUSR | stat.S_IWUSR)
    else:
        server = _TCPServer((str(endpoint.get("host", "127.0.0.1")), int(endpoint["port"])), _RPCHandler)
    server.scheduler = scheduler  # type: ignore[attr-defined]
    try:
        server.serve_forever(poll_interval=0.25)
    finally:
        server.server_close()
        scheduler.close()
        if endpoint["kind"] == "unix":
            sock.unlink(missing_ok=True)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", type=Path, required=True)
    args = parser.parse_args()
    serve(LedgerConfig.load(args.config))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

```


---

## Your previous review (v2), verbatim (SHA-256 6c024e56eeaf895b988922c7fc89af4ad126c350a81e2be9e05afbfa1566bb42)

## Verdict

**Do not approve this version as a reservation-safe writer.** `--max-allocated-bytes` is an **after-the-fact overrun detector**, not a limit that the writer stays below. The 256 MiB margin is plausible engineering headroom for the nominal data, but the code does not establish that it is sufficient.

Several v1 problems are genuinely fixed. However, there are also remaining verification gaps, including a reproducible way to pass verification using datasets located in another HDF5 file.

I reviewed the supplied text, not an executed checkout. Line numbers count from the first line of each supplied code block.

---

## 1. [BLOCKER] The allocation guard cannot satisfy “stop before exceeding the passed limit”

**Sources:** `repack_h5.py:100–112, 139–162`; `tests/test_repack.py:325–331`.

Every check has this structure:

1. Allocate/write something.
2. Measure allocated bytes.
3. Raise only if the measurement is already **greater than** the limit.

In particular:

- The directory is created before any allocation check: `repack_h5.py:139`.
- All root attributes are copied before any allocation check: `repack_h5.py:144`.
- Each group is copied before checking, and checks occur only every 50 groups: `repack_h5.py:145–150`.
- Closing and fsyncing the HDF5 file happen before the post-copy check: `repack_h5.py:143–153`.
- The entire pickle is written and fsynced before its check: `repack_h5.py:155–162`.

This is not merely an unusually large-input edge case. Suppose a check observes allocation just below the limit. An ordinary subsequent group can cross it, and copying continues until the next checkpoint.

The existing test demonstrates the opposite of the requested guarantee: with `--max-allocated-bytes 1`, it expects an exception **after an allocated, nonempty output has been retained**. The default fixture has only seven groups in the first root, so that test never reaches a periodic 50-group check.

### Additional allocation can occur while handling `OverrunStop`

The periodic check runs inside the HDF5 context manager. If it raises, unwinding still closes `dst`:

```python
with ... h5py.File(new_h5, 'w-') as dst:
    ...
    check_overrun(...)
```

There is no preceding `dst.flush()` or filesystem synchronization at these checkpoints. Consequently:

- The measurement can omit HDF5-buffered writes.
- Filesystem delayed allocation can complicate interpretation of a contemporaneous `st_blocks` measurement.
- Closing the file after `OverrunStop` can flush additional metadata/data.
- The allocation reported in the exception is not necessarily the allocation retained after context-manager unwinding.

The normal post-copy check follows close and fsync, which improves that measurement—but it cannot undo an overshoot.

### Directory accounting: partly correct, not a preallocation guarantee

`allocated_bytes()` **does include the new root directory itself**, so it does not simply forget the directory blocks containing `0.h5` and `file_list.pkl` entries.

However:

- Those directory blocks are counted only at checkpoints.
- Growth of the parent `OUT_BASE` directory is outside this function’s accounting.
- It is a one-level scan, not a recursive allocation measurement.
- Whether parent-directory growth belongs to the reservation depends on the ledger’s accounting definition, which is not supplied.

For the intended two ordinary files, the one-level scan is otherwise appropriate.

### Is 256 MiB sufficient?

Let the reservation be \(R\), and the passed limit be:

\[
L = R - 256\ \text{MiB}.
\]

The nominal raw-data growth over 50 samples is approximately:

\[
50 \times 684\ \text{KB} \approx 34.2\ \text{MB} \approx 32.6\ \text{MiB}.
\]

Thus 256 MiB is roughly eight nominal intervals. **That is encouraging, but not a bound.**

To prove that retained allocation remains within \(R\), the margin must cover all of:

- growth between checkpoints;
- allocation not reflected at the last checkpoint;
- growth during exceptional close;
- filesystem allocation rounding/preallocation;
- root attributes and initialization before the first checkpoint;
- the complete, unchecked `file_list.pkl` write;
- relevant directory allocation.

The code bounds none of those quantities. It does not enforce a maximum group size, attribute size, or pickle size.

**Answer to the two distinct questions:**

- **Can allocation exceed the passed limit \(L\)? Yes, by construction.**
- **Can it exceed the reservation \(R\)? The code does not rule that out.** The nominal dimensions make 256 MiB look plausible, but the supplied tests and code do not certify it.

Adding a flush before the existing check would improve measurement, **not make it preventive**. A preventive implementation needs an enforced allocation ceiling, or defensible upper bounds used **before** each writing unit, including space required to close safely. The initial directory/attribute phase and final pickle phase need the same treatment.

Also, none of the supplied tests exercises the periodic guard with a non-`None` limit: the 400-sample test calls the repacker without a limit (`tests/test_repack.py:349–353`).

---

## 2. [MAJOR] Verification can PASS while “new-file offsets” actually belong to another HDF5 file

**Sources:** `verify_repack.py:203–244`; `repack_h5.py:148`.

The verifier checks object names, then dereferences them:

```python
og, ng = old_f[key], new_f[key]
...
od, nd = og[name], ng[name]
```

It never checks the link type or establishes that the resolved dataset belongs to `new_f`. HDF5 external links can resolve to ordinary `Group` and `Dataset` objects, so the `isinstance` checks do not protect this.

### Concrete false-PASS construction

Starting with a valid rewritten file:

1. Move that valid file to an auxiliary path.
2. Create a new `0.h5`.
3. Copy the original root attributes into it.
4. For every manifest key, create an external link to the corresponding group in the auxiliary rewritten file.
5. Leave `file_list.pkl` pointing to the new `0.h5`.

Then:

- Top-level name sets match.
- Root/group/dataset attributes match.
- Dataset types, shapes, layouts, and read-value hashes match.
- `file_list.pkl` resolves to the expected new `0.h5`.
- Large-dataset offsets retain the valid rewritten order.

But those offsets are offsets **in the auxiliary file**, not in the new artifact being hashed and registered. `new_h5_sha256` binds the link container, not the referenced sample bytes.

This defeats both the single-artifact equivalence claim and the interpretation of the locality check. The auxiliary dependency can also sit outside the accounted output directory.

### Related zero-storage hole: virtual datasets

`compare_dataset()` compares layouts but does not require an allowed layout such as contiguous storage (`verify_repack.py:179–188`). A virtual dataset can be numeric, unchunked and uncompressed, while reporting zero allocated storage. It then reaches the unconditional zero-storage skip at `verify_repack.py:228–231`.

With another ordinary large dataset in the sample, the sample can pass while the virtual dataset continues reading external backing files.

**Required profile checks:** validate link kinds/resolved owning files, reject virtual datasets and external raw storage unless explicitly supported, and validate the allowed dataset layout. Checking only dtype, `chunks`, and `compression` is not a storage-dependency whitelist.

---

## 3. [MAJOR] The file-list whitelist still admits comparisons that are not exact field equivalence

**Source:** `verify_repack.py:124–138`.

The HDF5 dataset/attribute whitelist is much better. The file-list whitelist is weaker:

```python
isinstance(x, np.generic)
```

admits every NumPy scalar subtype, including structured `np.void` scalars containing object fields. Those reach `.tobytes()`, which can contain object pointers rather than a serialization of the referenced values.

Thus the v1 object/compound serialization problem is **fixed for the supported HDF5 profile, but not fully fixed for file-list fields**.

For example, an unchanged structured scalar containing an array-valued object field can fail after independent unpickling because its object pointers differ.

There is also a definite false-equality case for accepted numeric arrays: NumPy dtype equality ignores dtype metadata.

Conceptually:

```python
a = np.array([1], dtype=np.dtype('i4', metadata={'unit': 'm'}))
b = np.array([1], dtype=np.dtype('i4', metadata={'unit': 's'}))
```

Both satisfy this whitelist. Their types, shapes, `dtype ==` comparison, and data bytes match, so `field_problem(a, b)` reports equality despite changed dtype metadata.

This does not establish that the actual `kalman_difficulty` arrays contain metadata. It establishes that the advertised accepted field profile is broader than what the comparison correctly verifies.

**Specific repair:** reject object-containing/structured scalar dtypes unless deliberately serialized; also reject dtype metadata or compare it under an explicit supported schema. Apply these rules to the scalar branch as well as the ndarray branch.

---

## 4. [MINOR] `--root` has additional local validation gaps beyond intentionally omitting replay

**Sources:** `verify_repack.py:199–200, 279–294`.

The split is real and mostly implemented as described:

- `--order-only` does not open HDF5 files.
- `--root ID` hashes only that root’s original HDF5 file and checks that root.

However, root mode obtains keys using only:

```python
keys = [m[3] for m in manifest if m[0] == r['root_id']]
```

It does not validate the selected rows’:

- `artifact_sha256` against the root table;
- `h5_name == '0.h5'`;
- exact row schema;
- per-root count against `h_count`.

It also checks only the **length** of `keys` against the original file list, not their key-set equality.

Two concrete root-only PASS cases are therefore possible:

1. Keep valid keys but change the manifest’s artifact hash or HDF5 filename, supplying the corresponding manifest-file checksum. Root verification ignores those changed fields.
2. Supply an original file list whose keys differ from the manifest/HDF5 keys but have the same count, and a new list preserving those wrong keys. The HDF5 and file-list comparisons can independently pass.

A successful `--order-only` run against the **same pinned inputs** catches these particular inconsistencies. Therefore I am **not** claiming they defeat the intended conjunction of both modes.

Nevertheless, root mode can cheaply validate its own selected rows and key set without replaying all roots. Its exit status must not be treated as a replay or complete manifest-binding certificate.

Additionally, both modes discard extra manifest fields through `r.get(...)` at `verify_repack.py:281–282`; unlike the writer and identity comparator, they do not enforce the four-field schema.

---

## 5. [MAJOR, contract-dependent] Group/member and attribute iteration order remain unchecked

**Sources:** `verify_repack.py:99–103, 219–222`; `repack_h5.py:115–123, 143`.

This v1 finding was not fixed:

- Attribute names are sorted before comparison.
- Group members are compared as sets and visited in sorted order.
- Creation-order tracking properties are not compared.

There is also a writer-side example involving root attributes: a source file with tracked attribute creation order can enumerate attributes in insertion order, while the destination file is created without preserving the source root’s creation-order settings. Copying the attributes’ types, dataspaces and values does not preserve those settings. Verification still passes.

For a consumer that accesses every field strictly by name, this may be irrelevant. But no consumer contract supplied here discharges that part of the previous “unchanged” claim.

The actual fixes to root attribute **values and HDF5 types** should not be mistaken for a fix to ordering or creation properties.

---

## 6. Remaining path and original-file safety boundaries

### [MINOR] Absolute `OUT_BASE` is enforced, but containment is not

**Sources:** `repack_h5.py:185–199`.

`root_id` is inserted directly into:

```python
os.path.join(a.out_base, r['root_id'])
```

There is no validation that it is a single safe path component. An absolute root ID discards `out_base`; a root ID containing `..` can escape it. Nor is a canonical containment check made against original-data directories.

This does **not** demonstrate an overwrite of an existing original `0.h5`: the exclusive creation changes materially improve that protection. It does permit creation of new directories/files outside the intended output tree, including under an original-data tree.

The check of absolute `OUT_BASE` is also only in `main()`, not `repack_root()`. An in-process caller invoking the latter directly does not receive that validation.

### [MINOR] `h5_path` binding permits cwd-dependent replacement paths

**Source:** `verify_repack.py:142–164`.

Realpath binding fixes the old “points somewhere else” omission at verification time. But it does not require the new stored path to be absolute.

For example, from `/stage`, replacing:

```text
/stage/out/root/0.h5
```

with:

```text
out/root/0.h5
```

passes the new-path realpath check. A trainer launched from another working directory can then fail or resolve another file.

The normal CLI writer generates absolute paths, so this is a verifier acceptance gap, not a normal writer-output defect.

### [MAJOR, conditional on untrusted pickle input] Verification is not a read-only security boundary

**Sources:** `verify_repack.py:196–197, 252–254`; `repack_h5.py:134`.

`pickle.load()` executes pickle reduction callables. In particular, the new pickle is loaded before its fields are validated or its reported SHA is calculated.

A crafted replacement `file_list.pkl` can execute a callable that modifies/deletes an original file, then return an otherwise plausible dictionary. It can also alter verifier state. Opening the HDF5 files with `'r'` does not constrain that Python code.

The original pickles are checksum-pinned, which helps if those hashes identify trusted inputs. The new pickle has no equivalent trust check before execution.

This is conditional on the trust model: ordinary pickles produced by this writer do not spontaneously execute arbitrary attacker code. But if adversarial output tampering is in scope, the current verifier cannot promise either read-only behavior or trustworthy verdicts. Verification should run without write permission to originals, or use a genuinely constrained decoding boundary.

### [MAJOR, conditional on concurrent mutation] Reported hashes are not bound to the bytes actually compared

**Sources:** `verify_repack.py:196–198, 203–249, 291–294`; `repack_h5.py:131–143`.

For example:

1. The verifier loads and validates the new pickle.
2. Another process replaces it.
3. `file_sha(new_fl)` hashes the replacement.
4. The result can report `passed: true` with a hash of a pickle that was never validated.

Likewise, the new HDF5 file can change after the comparison closes it and before the final SHA calculation. The source is also hashed before subsequently being reopened.

This requires mutation during verification; it is not a normal-path failure with immutable inputs and private outputs. But those stability conditions need to be established by the job. For the pickle, reading once and hashing the same loaded byte buffer directly closes the simple mismatch.

**Normal-path conclusion:** with trusted pickles, stable directories, and ordinary self-contained HDF5 files, I see no production-code deletion operation or intentional write-open of an original file. The exclusive creation fixes are real.

---

## 7. Audit of every previous finding

The table distinguishes actual fixes from policy decisions and unavailable execution evidence.

| Previous finding | Current disposition |
|---|---|
| Present file-list value `None` silently passes | **Fixed.** Missing keys, `None`, and non-dicts are separately rejected at `verify_repack.py:150–159`. The exact negative case is tested at `tests/test_repack.py:256–268`. |
| Non-injective serialization of unsupported HDF5 object/compound/reference types | **Fixed for the declared HDF5 profile.** `supported_dtype()` rejects structured, subarray, enum and non-string object types before hashing (`verify_repack.py:79–96, 108–110, 173–178`). **Partly unresolved for file-list NumPy scalars**, finding 3 above. |
| Root attributes not copied/verified | **Fixed for supported attribute values.** Exact source HDF5 type and dataspace are used for creation (`repack_h5.py:115–123`); root attrs are compared (`verify_repack.py:209`). |
| Attribute HDF5 types not compared | **Fixed.** Explicit `H5Tequal` comparison at `verify_repack.py:104–110`. Null dataspaces also receive an explicit check. |
| Group member/attribute iteration order unchecked | **Still unresolved**, finding 5. |
| Unlisted original top-level objects can disappear silently | **Fixed at the name-set level.** Both original and new top-level name sets must match manifest keys (`verify_repack.py:203–208`). Link/dependency validation remains missing, finding 2. |
| Original `h5_path` not bound to the compared original | **Fixed at current-cwd realpath level** in root verification (`verify_repack.py:142–147`). Writer itself still does not preflight this, so an invalid source can be copied before verification rejects it. |
| NaNs and container equality cause inappropriate failures | **NaNs fixed:** Python floats and NumPy values use bitwise comparison (`verify_repack.py:133–137`). Unsupported containers now fail explicitly rather than entering ambiguous equality. This is a supported-profile restriction, not support for all unchanged Python values. Scalar dtype holes remain in finding 3. |
| Literal old/new manifest equality conflicts with changed artifact SHA | **Policy conflict resolved.** The new comparator excludes artifact SHA from identity and enforces one old/new pair per root (`compare_manifest_identity.py:30–36`). Artifact-to-file binding remains an integration responsibility; see below. |
| Historical replay does not validate actual restarted dataset construction | **[MAJOR] Still an execution gate.** Replay still reads original lists (`verify_repack.py:257–268`). The comparator can check a manifest from the real restarted builder, but no supplied code shows that construction/check occurring before optimizer updates. |
| Minimum-offset physical-order test permits interleaving | **Fixed for the newly agreed large-dataset rule**, assuming datasets belong to the new file. Full large extents and adjacent sample interval boundaries are used (`verify_repack.py:228–243`). Small-data exclusion is the stated policy, not an implementation omission. |
| `Group.copy` does not guarantee sequential HDD allocation | **Not a code property that has been fixed.** The narrowed locality-proxy interpretation is appropriate. File-address order still does not establish filesystem or device ordering. |
| Two workers do not imply a single sequential disk stream | **Addressed by the proposed acceptance policy, not demonstrated.** The real-path, cache-evicted pilot is the correct test. No such result is supplied. |
| Nonexclusive HDF5 output creation | **Fixed:** `'w-'` at `repack_h5.py:143`; pickle uses `'xb'` at line 157. |
| Relative output base and missing parent fsync | **Fixed in CLI use:** absolute-base check at `repack_h5.py:185–186`, parent fsync immediately after mkdir at lines 139–140. Containment remains unresolved, finding 6. |
| `E + M` is not a whole-job worst-case bound | **Unresolved/not re-reviewable.** No revised admission or ledger-job implementation is supplied. Per-root reporting at `repack_h5.py:166–172` does not establish whole-job headroom. |
| HELD does not account for allocation beyond the reservation | **Protocol behavior is now clarified, but the operational blocker remains.** Rejecting over-reservation settlement makes a preventive bound necessary; the current guard does not supply it. Finding 1. |
| Uncertain reserve/commit RPC outcomes | **[MAJOR] Not re-reviewable.** No ledger client/job reconciliation implementation is supplied. In-process copying does not resolve uncertain RPC outcomes. |
| Deadline settlement and restart/recovery behavior | **[MAJOR] Not re-reviewable.** Existing outputs are still refused (`repack_h5.py:197–199`); no adoption/reconciliation path is shown. That refusal is safe, but is not a recovery procedure. |
| Unsupported 12–15-hour completion estimate | **Still unsupported by new operational evidence.** Full source/output hashes and read comparisons remain (`repack_h5.py:131, 167`; `verify_repack.py:181, 248, 291`). The new split avoids an important redundant all-root hashing cost, but supplies no real-root timing. |
| Excessive verifier RAM and unbounded problems | **Partly fixed.** `Problems` retains only 20 messages (`verify_repack.py:53–60`), and original file lists are no longer all retained together. **[MAJOR] Full-manifest memory remains unbudgeted:** both row dictionaries and tuple lists are retained (`verify_repack.py:281–282`). Replay mismatches also accumulate in full at line 264; the identity comparator repeats that pattern at `compare_manifest_identity.py:31`. |
| `--root` hashes all original HDF5 files | **Fixed.** Selection precedes the original-HDF5 SHA calculation (`verify_repack.py:286–294`). |
| Server compatibility test outstanding | **Still outstanding.** Reporting `hdf5_version` is useful (`repack_h5.py:168`; `verify_repack.py:248`), but the supplied synthetic tests do not establish behavior on the server stack. |

---

## 8. Large/small rule: implementation is correct within its stated scope, but its key regression test is missing

**Sources:** `verify_repack.py:228–244`; `tests/test_repack.py:301–323, 349–358`.

For ordinary datasets in the same file, the implementation correctly enforces:

\[
\max(\text{large ends of sample }i)
\le
\min(\text{large starts of sample }i+1).
\]

It also correctly:

- fails a sample without a usable large dataset;
- fails positive storage without an offset;
- counts zero-storage datasets separately;
- reports rather than rejects small-data drift;
- implements nearest-rank P99 and median as described (`verify_repack.py:44–50`).

I do not find an arithmetic or boundary error in that rule.

**[MINOR] The tests no longer distinguish this interval rule from a large-minimum-only rule.** The ordinary fixture has one large dataset per sample (`tests/test_repack.py:77–78`). Test 14 reverses those large datasets. Test 17 also has only one large dataset per sample.

Add a two-large-dataset case with:

```text
A1 < B1 < A2 < B2
```

where sample minima increase but large intervals interleave. That is the specific regression the revised rule is supposed to prevent.

The disclosed exclusions—small-data pooling, variable-length heaps, metadata, filesystem extents—remain real limitations, but are not defects relative to the changed acceptance policy.

---

## 9. `compare_manifest_identity.py`: the narrow comparison is implemented correctly

**Sources:** `compare_manifest_identity.py:15–24, 30–40`.

For well-formed manifests:

- Both input-file checksums are verified.
- The four-field set is required.
- Identity sequences are compared row by row.
- Length differences fail.
- A root containing more than one old/new hash pair fails.

On a passing identity comparison, `len(pairs[root]) == 1` does establish one old hash and one new hash for that root. I do not find a row-order or per-root-uniqueness bug here.

But **PASS does not mean that the new artifact hash identifies the verified output**. The helper never opens an artifact or reads a verifier report. A constant arbitrary new hash per root can pass, as intended by its narrow comparison logic.

The operational gate therefore still needs to connect:

1. the actual restarted dataset’s emitted manifest;
2. this identity comparison;
3. each root verifier’s `new_h5_sha256`;
4. the artifact the trainer will actually open.

That connection must happen before training updates. The helper’s docstring saying “before it starts” is not evidence that the training entry invokes it there.

---

## Bottom line

The genuine improvements are substantial: `None` handling, supported HDF5 types, root attribute copying/type checking, original top-level name checks, realpath binding, exclusive creation, bounded root diagnostics, and root-scoped hashing are implemented.

The immediate approval blocker remains **the allocation ceiling**. Before claiming reservation safety, test and enforce final retained allocation—including exceptional close and pickle/directory allocation—not merely that `OverrunStop` eventually occurs.

For verification, the highest-priority additional fixes are:

1. Bind every checked dataset/extent to the intended HDF5 artifact and reject unsupported external/VDS dependencies.
2. Close the file-list scalar/dtype-metadata comparison holes.
3. Establish the matching order-only/root/real-training-manifest gates and stable-artifact conditions.
4. Run the cap tests and real-root pilot on the actual server stack.

**A 256 MiB cushion may work in practice. This code and these tests do not prove it, and they certainly do not keep allocation below `--max-allocated-bytes`.**
