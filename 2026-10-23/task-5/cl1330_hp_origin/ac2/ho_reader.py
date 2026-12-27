"""CL999G supplement 01 section 3: the reader for the one held-out label join, with a dev mode for the dev control.

What it reads: the datasets center_gt_trajs and center_gt_trajs_mask of the H5 group of each requested window, first
SCORE_FRAMES (30) frames only (h5py slice [:30], nothing else is read from the group), each window at most once, in one
lifetime (open once; after close it cannot be opened again).  The window -> H5 group map comes from the cache metadata
(field h5_group), read with the bound cl131.cache_build.load_window, as cl131.scoring.H5Truth does.

Held-out mode (LabelReader.heldout), in this order, nothing skipped:
  1. every path given must be absolute; a stand-in binding is refused unless every path lies inside its rehearsal root;
  2. the signed 7b approval record: the digest given must equal the bound signed record, and the file bytes on disk
     must hash to it;
  3. the owner-signed label-join release: the file bytes on disk must hash to the digest given; it must hold exactly
     one line 'seal_manifest_sha256: <64 hex>' equal to the bound a1 seal manifest, and exactly one line
     'heldout_h5_sha256: <64 hex>' equal to the bound held-out H5 digest;
  4. the cache WINDOWS.jsonl must hash to the digest given; the requested keys are mapped through it;
  5. the access log first half is appended (log path given by the caller);
  6. the H5 file bytes must hash to the bound held-out H5 digest; only then h5py opens it.
  Any failure raises Refused before step 6 opens the H5 with h5py.  There is no switch that turns a check off.
Dev mode (LabelReader.dev), in this order:
  1. the H5 path string must equal the bound dev H5 path exactly (no normalisation), else Refused before any file
     access to it;
  2. cl131.common.check_split('dev', purpose, unlock) (the bound split gate);
  3. the cache WINDOWS.jsonl must hash to the bound dev cache digest;
  4. the H5 file bytes must hash to the bound dev H5 digest (time taken kept in .timing['h5_digest_seconds']);
  5. h5py opens it (after cl131.common.guard_path).
Bound modules are checked by digest when the reader is constructed (cl131/common.py, cl131/cache_build.py); they
are imported from sys.path, which the caller sets (the bound driver's fix_import_path does this).
Nothing is printed.  Exceptions carry short reasons, never values from the H5.
"""

import hashlib
import os
import re
import time
from pathlib import Path

SCORE_FRAMES = 30
FIELDS = ('center_gt_trajs', 'center_gt_trajs_mask')
PURPOSE_HELDOUT = '第二次接标签，用于多对象分析及事后单次换入场景分组分析及单次替换相对C-med和N6的正负部与逐窗事后二选一总体描述，逐窗逐臂平均误差另签留存'
PURPOSE_FIRST = '唯一一次接标签'                         # entry 1 of the log, 2026-12-11; read, never written
HEX64 = re.compile(r'[0-9a-f]{64}')
CL131_CODE = {'cl131/common.py': '26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa',
              'cl131/cache_build.py': 'b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3'}


class Refused(Exception):
    """A binding, digest, order or lifetime refusal."""


class Binding:
    """The constants a reader is held to.  REAL below is the only binding with standin_root None."""

    def __init__(self, approval_sha256, a1_manifest_sha256, heldout_h5_sha256, dev_h5_path, dev_h5_sha256,
                 dev_cache_windows_sha256, standin_root=None):
        for value in (approval_sha256, a1_manifest_sha256, heldout_h5_sha256, dev_h5_sha256, dev_cache_windows_sha256):
            if not isinstance(value, str) or not HEX64.fullmatch(value):
                raise Refused('binding digest is not 64 lower-case hex')
        self.approval_sha256 = approval_sha256
        self.a1_manifest_sha256 = a1_manifest_sha256
        self.heldout_h5_sha256 = heldout_h5_sha256
        self.dev_h5_path = str(dev_h5_path)
        self.dev_h5_sha256 = dev_h5_sha256
        self.dev_cache_windows_sha256 = dev_cache_windows_sha256
        self.standin_root = None if standin_root is None else Path(standin_root)

    def check_paths(self, *paths):
        for path in paths:
            if not os.path.isabs(str(path)):
                raise Refused('a reader path is not absolute')
        if self.standin_root is None:
            return
        root = os.path.realpath(str(self.standin_root))
        for path in paths:
            real = os.path.realpath(str(path))
            if real != root and not real.startswith(root + os.sep):
                raise Refused('a stand-in binding was given a path outside its rehearsal root')


# Signed 7b approval record (APPROVAL_RECORD_7B_SIGNED.md); a1 seal manifest (CL999F report 81ff46cc); held-out
# 0.h5 (CL999C report, record 6366 line 111); registered dev H5, its path and the dev cache_v2 WINDOWS.jsonl
# (SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md line 20).
REAL = Binding(
    approval_sha256='14ecc30ad46600b984a77e89b26554b3bd3d8b1878e371c6709e08e9adb04e8a',
    a1_manifest_sha256='ee35dc8b9f447e756df1fc309418223a33f2ac15c722ce7d887c9f82ca31c2c5',
    heldout_h5_sha256='41f9583d19493dbbbab084498001226ce43f0ee478759ecd2e585dc792653c3c',
    dev_h5_path='/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5',
    dev_h5_sha256='ab698b23ecddc4420488e6f5a345eb6dde27cabe2aa3814a0feb6765df0134fa',
    dev_cache_windows_sha256='0cf183635e72775fd0af649e20944f0ecfd4889335539ca3cc54add5ae5abc57',
)


def sha_file(path, chunk=1 << 22):
    h = hashlib.sha256()
    with open(path, 'rb') as handle:
        while True:
            block = handle.read(chunk)
            if not block:
                return h.hexdigest()
            h.update(block)


def own_sha256():
    return sha_file(__file__)


def _bound_modules():
    from cl131 import cache_build, common
    for module, rel in ((common, 'cl131/common.py'), (cache_build, 'cl131/cache_build.py')):
        if sha_file(module.__file__) != CL131_CODE[rel]:
            raise Refused('bound module digest differs: %s' % rel)
    return common, cache_build


def release_values(raw):
    """The two bound lines of a release file; each must appear exactly once."""
    text = raw.decode('utf-8')
    found = {}
    for name in ('seal_manifest_sha256', 'heldout_h5_sha256'):
        values = re.findall(r'(?m)^%s: ([0-9a-f]{64})[ \t]*$' % name, text)
        mentions = len(re.findall(r'(?m)^%s:' % name, text))
        if len(values) != 1 or mentions != 1:
            raise Refused('release must state %s exactly once' % name)
        found[name] = values[0]
    return found


class AccessLog:
    """Append-only held-out access log (supplement 01 section 5).  Two lines per access, no result, path or error text.

    first half : '- 第 N 条前半 | PC 时刻 <t> | 241 时刻 <t> | 放行单 <sha> | 读取器 <sha> | 封存清单 <sha> | 目的 唯一一次接标签'
    second half: '- 第 N 条后半 | 读取窗数 <n> | 退出码 <e> | 241 时刻 <t>'
    """
    HEAD = '# HO7B 接标签访问记录（只追加）'
    TIME = r'\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2} [+-]\d{4}'
    FIRST = re.compile(r'^- 第 (\d+) 条前半 \| PC 时刻 (%s) \| 241 时刻 (%s) \| 放行单 ([0-9a-f]{64}) \| 读取器 ([0-9a-f]{64}) '
                       r'\| 封存清单 ([0-9a-f]{64}) \| 目的 (?:%s|%s)$' % (TIME, TIME, PURPOSE_FIRST, PURPOSE_HELDOUT))
    SECOND = re.compile(r'^- 第 (\d+) 条后半 \| 读取窗数 (\d+) \| 退出码 (-?\d+) \| 241 时刻 (%s)$' % TIME)

    def __init__(self, path):
        self.path = Path(path)
        self.entry = None

    def _entries(self):
        if not self.path.exists():
            return [], []
        lines = self.path.read_text(encoding='utf-8').splitlines()
        if not lines or lines[0] != self.HEAD:
            raise Refused('access log header')
        firsts, seconds = [], []
        for line in lines[1:]:
            m1, m2 = self.FIRST.match(line), self.SECOND.match(line)
            if m1:
                firsts.append(int(m1.group(1)))
            elif m2:
                seconds.append(int(m2.group(1)))
            else:
                raise Refused('access log holds a line of another form')
        if firsts != list(range(1, len(firsts) + 1)) or seconds != sorted(seconds) or not set(seconds) <= set(firsts):
            raise Refused('access log numbering')
        return firsts, seconds

    @staticmethod
    def now_241():
        return time.strftime('%Y-%m-%d %H:%M:%S %z')

    def begin(self, pc_time, release_sha256, reader_sha256, manifest_sha256):
        if self.entry is not None:
            raise Refused('access log entry already begun')
        if not re.fullmatch(self.TIME, str(pc_time)):
            raise Refused('PC time format')
        firsts, _ = self._entries()
        number = len(firsts) + 1
        line = '- 第 %d 条前半 | PC 时刻 %s | 241 时刻 %s | 放行单 %s | 读取器 %s | 封存清单 %s | 目的 %s' % (
            number, pc_time, self.now_241(), release_sha256, reader_sha256, manifest_sha256, PURPOSE_HELDOUT)
        if not self.FIRST.match(line):
            raise Refused('access log line form')
        new = not self.path.exists()
        with self.path.open('a', encoding='utf-8') as handle:
            if new:
                handle.write(self.HEAD + '\n')
            handle.write(line + '\n')
            handle.flush()
            os.fsync(handle.fileno())
        self.entry = number
        return number

    def finish(self, windows_read, exit_code):
        if self.entry is None:
            raise Refused('access log second half without a first half')
        firsts, seconds = self._entries()
        if self.entry not in firsts or self.entry in seconds:
            raise Refused('access log entry state')
        line = '- 第 %d 条后半 | 读取窗数 %d | 退出码 %d | 241 时刻 %s' % (self.entry, int(windows_read), int(exit_code),
                                                                self.now_241())
        with self.path.open('a', encoding='utf-8') as handle:
            handle.write(line + '\n')
            handle.flush()
            os.fsync(handle.fileno())
        number, self.entry = self.entry, None
        return number


class LabelReader:
    """One lifetime: construct (all checks) -> open() -> read(keys) any number of times, each key once -> close()."""

    def __init__(self, mode, binding, h5_path, cache_dir, groups, common):
        self.mode = mode
        self.binding = binding
        self.h5_path = str(h5_path)
        self.cache_dir = str(cache_dir)
        self._groups = groups
        self._common = common
        self._file = None
        self._state = 'checked'
        self._seen = set()
        self.windows_read = 0
        self.timing = {}

    # ---- constructors ------------------------------------------------------------------------------------------
    @classmethod
    def heldout(cls, h5_path, cache_dir, cache_windows_sha256, keys, approval_path, approval_sha256, release_path,
                release_sha256, access_log, pc_time, binding=REAL):
        binding.check_paths(h5_path, cache_dir, approval_path, release_path, access_log.path)
        if approval_sha256 != binding.approval_sha256:
            raise Refused('approval digest is not the signed 7b record')
        if sha_file(approval_path) != approval_sha256:
            raise Refused('approval record on disk differs from its digest')
        raw = Path(release_path).read_bytes()
        if hashlib.sha256(raw).hexdigest() != release_sha256:
            raise Refused('release on disk differs from its digest')
        stated = release_values(raw)
        if stated['seal_manifest_sha256'] != binding.a1_manifest_sha256:
            raise Refused('release seal manifest is not the a1 seal manifest')
        if stated['heldout_h5_sha256'] != binding.heldout_h5_sha256:
            raise Refused('release H5 digest is not the bound held-out H5')
        common, cache_build = _bound_modules()
        groups = _group_map(cache_build, cache_dir, cache_windows_sha256, keys)
        reader = cls('heldout', binding, h5_path, cache_dir, groups, common)
        reader.log = access_log
        reader.log.begin(pc_time, release_sha256, own_sha256(), binding.a1_manifest_sha256)
        started = time.monotonic()
        if sha_file(h5_path) != binding.heldout_h5_sha256:
            raise Refused('H5 file differs from the bound held-out digest')
        reader.timing['h5_digest_seconds'] = time.monotonic() - started
        return reader

    @classmethod
    def dev(cls, h5_path, cache_dir, keys, purpose, unlock, binding=REAL):
        if not isinstance(h5_path, str) or h5_path != binding.dev_h5_path:
            raise Refused('dev mode path is not the bound dev H5 path')
        binding.check_paths(h5_path, cache_dir)
        common, cache_build = _bound_modules()
        common.check_split('dev', purpose, unlock)
        groups = _group_map(cache_build, cache_dir, binding.dev_cache_windows_sha256, keys)
        started = time.monotonic()
        if common.sha256_file(h5_path) != binding.dev_h5_sha256:
            raise Refused('H5 file differs from the bound dev digest')
        reader = cls('dev', binding, h5_path, cache_dir, groups, common)
        reader.timing['h5_digest_seconds'] = time.monotonic() - started
        return reader

    # ---- lifetime ------------------------------------------------------------------------------------------------
    def open(self):
        if self._state != 'checked':
            raise Refused('reader lifetime: open is allowed once')
        import h5py
        path = self._common.guard_path(self.h5_path) if self.mode == 'dev' else self.h5_path
        self._file = h5py.File(path, 'r')
        self._state = 'open'
        return self

    def read(self, keys):
        """Arrays (traj[n, 30, C], mask[n, 30]) in the order of keys; each key once per lifetime."""
        import numpy as np
        if self._state != 'open':
            raise Refused('reader lifetime: read needs an open reader')
        keys = list(keys)
        if len(set(keys)) != len(keys) or any(k in self._seen for k in keys):
            raise Refused('a window is read more than once')
        if any(k not in self._groups for k in keys):
            raise Refused('a requested window has no H5 group in the bound cache')
        trajs, masks = [], []
        for key in keys:
            group = self._file[self._groups[key]]
            traj_ds, mask_ds = group[FIELDS[0]], group[FIELDS[1]]
            if traj_ds.ndim != 2 or mask_ds.ndim != 1 or traj_ds.shape[0] < SCORE_FRAMES or mask_ds.shape[0] < SCORE_FRAMES:
                raise Refused('future field shape')
            trajs.append(np.asarray(traj_ds[:SCORE_FRAMES]))
            masks.append(np.asarray(mask_ds[:SCORE_FRAMES]))
            self._seen.add(key)
            self.windows_read += 1
        if not keys:
            return np.zeros((0, SCORE_FRAMES, 0)), np.zeros((0, SCORE_FRAMES))
        return np.stack(trajs), np.stack(masks)

    def close(self):
        if self._state == 'open':
            self._file.close()
        self._file = None
        self._state = 'closed'
        return self.windows_read

    def __enter__(self):
        return self.open()

    def __exit__(self, *exc):
        self.close()
        return False


def _group_map(cache_build, cache_dir, windows_sha256, keys):
    """window -> H5 group for the requested keys only, through the verified cache metadata."""
    windows_file = os.path.join(str(cache_dir), 'WINDOWS.jsonl')
    if sha_file(windows_file) != windows_sha256:
        raise Refused('cache WINDOWS.jsonl differs from its bound digest')
    _, rows = cache_build.cache_index(str(cache_dir))
    keys = list(keys)
    if len(set(keys)) != len(keys):
        raise Refused('duplicate requested window')
    groups = {}
    for key in keys:
        if key not in rows:
            raise Refused('a requested window is not in the cache')
        meta, _ = cache_build.load_window(str(cache_dir), dict(rows[key], npz_file=None))
        if meta.get('window_id') != key or not meta.get('h5_group'):
            raise Refused('a requested window has no H5 group')
        groups[key] = meta['h5_group']
    return groups
