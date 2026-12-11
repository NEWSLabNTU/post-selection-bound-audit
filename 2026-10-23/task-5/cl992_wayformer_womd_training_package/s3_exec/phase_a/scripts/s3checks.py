#!/usr/bin/env python3
"""CL992-S3 acceptance checks: one subcommand per row of ACCEPTANCE_PLAN_S3.md (P1-P13, X1-X3).

Every comparison prints `<row> <label> observed=... expected=... OK|MISMATCH`; the last line is `RESULT <row> PASS|FAIL`.
Exit code 0 = PASS, 3 = FAIL, 2 = usage/locator error.  The same file runs on the PC (stand-ins), on 241
(env_stage0_py39_plan2, python 3.9) and on 142 (venv310, python 3.10).  h5py is imported only by the two H5 adapters
(extract-keys, p9 with --format h5); the PC has no h5py, so those adapters are not rehearsed there.
"""
import argparse
import collections
import hashlib
import json
import math
import os
import pickle
import re
import sys
from pathlib import Path

PASS, FAIL = 0, 3
CHUNK = 8 * 1024 * 1024


def sha_file(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(CHUNK), b''):
            h.update(b)
    return h.hexdigest()


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def short(v, n=300):
    s = json.dumps(v, ensure_ascii=True, sort_keys=True, default=str) if not isinstance(v, str) else v
    return s if len(s) <= n else s[:n] + '...(%d chars)' % len(s)


class Report:
    def __init__(self, row):
        self.row, self.ok = row, True

    def cmp(self, label, observed, expected, ok=None):
        ok = (observed == expected) if ok is None else bool(ok)
        print('%s %s observed=%s expected=%s %s' % (self.row, label, short(observed), short(expected), 'OK' if ok else 'MISMATCH'))
        self.ok = self.ok and ok
        return ok

    def info(self, text):
        print('%s INFO %s' % (self.row, text))

    def done(self):
        print('RESULT %s %s' % (self.row, 'PASS' if self.ok else 'FAIL'))
        return PASS if self.ok else FAIL


def read_sha256sum(path):
    """sha256sum-format file -> {relative name: hex}; refuses malformed lines and duplicate names."""
    out = {}
    for i, line in enumerate(Path(path).read_text(encoding='utf-8').splitlines(), 1):
        if not line.strip():
            continue
        m = re.fullmatch(r'([0-9a-f]{64}) [ *](.+)', line)
        if m is None or m.group(2) in out:
            raise SystemExit('LOCATOR %s line %d malformed or duplicate: %r' % (path, i, line[:120]))
        out[m.group(2)] = m.group(1)
    return out


def shard_serials(path):
    return [l.strip() for l in Path(path).read_text(encoding='utf-8').splitlines() if l.strip() and not l.startswith('#')]


def jsonl(path):
    with open(path, encoding='utf-8') as f:
        return [json.loads(l) for l in f if l.strip()]


def tree_files(root, exclude=()):
    root = Path(root)
    return sorted(p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file() and p.relative_to(root).as_posix() not in exclude)


def get_path(d, dotted):
    cur = d
    for part in dotted.split('.'):
        if not isinstance(cur, dict) or part not in cur:
            return '<absent>'
        cur = cur[part]
    return cur


def config_values(doc):
    """formal config document ({'fields': {k: {'value': v}}}) or a plain dict -> {k: v}."""
    f = doc.get('fields', doc)
    return {k: (v['value'] if isinstance(v, dict) and set(v) >= {'value'} and 'fields' in doc else v) for k, v in f.items()}


# ---------------------------------------------------------------------------------------------------------------- P1
def cmd_p1(a):
    r = Report('P1')
    r.cmp('shard list sha256', sha_file(a.shard_list), a.shard_list_sha)
    serials = shard_serials(a.shard_list)
    r.cmp('shard list count', len(serials), a.expect_n)
    r.cmp('shard list five-digit and unique', all(re.fullmatch(r'[0-9]{5}', s) for s in serials) and len(set(serials)) == len(serials), True)
    r.cmp('raw hash list sha256', sha_file(a.raw_list), a.raw_list_sha)
    raw = read_sha256sum(a.raw_list)
    names = ['training.tfrecord-%s-of-01000' % s for s in serials]
    r.cmp('raw hash list names == shard list (one to one)', sorted(raw), sorted(names))
    bad = []
    for n in names:
        p = Path(a.raw_dir) / n
        got = sha_file(p) if p.is_file() else 'MISSING'
        if got != raw.get(n):
            bad.append([n, got, raw.get(n)])
    r.cmp('per-file recompute mismatches', bad, [])
    return r.done()


# ------------------------------------------------------------------------------------------- P2 (substitute, ruling)
STD_FILES = {'raw_identity.jsonl', 'conversion_failures.jsonl', 'conversion_stats.json', 'dataset_summary.pkl', 'dataset_mapping.pkl'}


def cmd_p2agg(a):
    """Substitute for the missing per-file manifest (finding S2), offered for the reviewer's ruling.  Blind spot: a
    same-size change inside one sd_*.pkl passes; P3 covers 00008 byte for byte only."""
    r = Report('P2agg')
    agg = json.loads(Path(a.aggregate).read_text(encoding='utf-8'))
    by = {s['shard']: s for s in agg['shards']}
    shards = shard_serials(a.shard_list)
    r.cmp('aggregate shards == shard list', sorted(by), sorted(shards))
    fails = collections.defaultdict(list)
    for s in shards:
        d, c = Path(a.converted_root) / s, by.get(s, {}).get('conversion', {})
        if not d.is_dir():
            fails['missing dir'].append(s)
            continue
        ri = d / 'raw_identity.jsonl'
        if sha_file(ri) != c.get('raw_identity_sha256'):
            fails['raw_identity sha'].append(s)
        rows = jsonl(ri)
        prefix = a.recorded_prefix.rstrip('/') + '/' + s + '/'
        if any(not x['converted_file'].startswith(prefix) for x in rows):
            fails['converted_file prefix'].append(s)
        sd = sorted(p.name for p in d.glob('sd_*.pkl'))
        if sd != sorted(x['converted_file'][len(prefix):] for x in rows):
            fails['sd names vs raw_identity'].append(s)
        if len(sd) != c.get('converted'):
            fails['converted count'].append(s)
        if json.loads((d / 'conversion_stats.json').read_text(encoding='utf-8')) != c:
            fails['conversion_stats vs aggregate'].append(s)
        names = {p.name for p in d.iterdir() if p.is_file()}
        if names != set(sd) | STD_FILES:
            fails['file set'].append(s)
        if sum((d / n).stat().st_size for n in names if n != 'conversion_stats.json') != c.get('output_bytes'):
            fails['bytes excl. conversion_stats.json'].append(s)
        if sum((d / n).stat().st_size for n in sd) != c.get('scenario_pickle_bytes'):
            fails['scenario pickle bytes'].append(s)
    for k in ['missing dir', 'raw_identity sha', 'converted_file prefix', 'sd names vs raw_identity', 'converted count',
              'conversion_stats vs aggregate', 'file set', 'bytes excl. conversion_stats.json', 'scenario pickle bytes']:
        r.cmp('shards failing: %s' % k, fails.get(k, []), [])
    return r.done()


# ------------------------------------------------------------------------------------------ manifests (P2, P4, P11)
def cmd_mkmanifest(a):
    root = Path(a.root)
    lines = ['%s  %s' % (sha_file(root / n), n) for n in tree_files(root, a.exclude)]
    with open(a.out, 'x', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(lines) + '\n')
    print('MANIFEST %s files=%d sha256=%s' % (a.out, len(lines), sha_file(a.out)))
    return PASS


def cmd_manifest(a):
    r = Report(a.row)
    if a.manifest_sha:
        r.cmp('manifest sha256', sha_file(a.manifest), a.manifest_sha)
    m = read_sha256sum(a.manifest)
    files = tree_files(a.root, a.exclude)
    r.cmp('files missing on this side', sorted(set(m) - set(files)), [])
    r.cmp('files not in manifest', sorted(set(files) - set(m)), [])
    bad = [[n, sha_file(Path(a.root) / n), m[n]] for n in sorted(set(m) & set(files)) if sha_file(Path(a.root) / n) != m[n]]
    r.cmp('digest mismatches', bad, [])
    r.info('files compared=%d' % len(set(m) & set(files)))
    return r.done()


def cmd_mkmeta(a):
    root = Path(a.root)
    rows = []
    for p in sorted(root.rglob('*'), key=lambda q: q.relative_to(root).as_posix()):
        rel = p.relative_to(root).as_posix()
        st = p.lstat()
        rows.append('D %s' % rel if p.is_dir() else 'F %d %d %s' % (st.st_size, st.st_mtime_ns, rel))
    with open(a.out, 'x', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(rows) + '\n')
    print('META %s entries=%d sha256=%s' % (a.out, len(rows), sha_file(a.out)))
    return PASS


def cmd_metadiff(a):
    r = Report(a.row)
    A = Path(a.before).read_text(encoding='utf-8').splitlines()
    B = Path(a.after).read_text(encoding='utf-8').splitlines()
    r.cmp('entries only before', sorted(set(A) - set(B))[:20], [])
    r.cmp('entries only after', sorted(set(B) - set(A))[:20], [])
    r.info('entries before=%d after=%d' % (len(A), len(B)))
    return r.done()


# ---------------------------------------------------------------------------------------------------------------- P3
BYTE_FILES = ('dataset_summary.pkl', 'dataset_mapping.pkl', 'conversion_failures.jsonl')


def unify_identity(path, prefix):
    out = []
    for line in Path(path).read_text(encoding='utf-8').splitlines():
        row = json.loads(line)
        cf = row['converted_file']
        if not cf.startswith(prefix.rstrip('/') + '/'):
            return None
        row['converted_file'] = '<CONVERTED>' + cf[len(prefix.rstrip('/')):]
        out.append(json.dumps(row))
    return ('\n'.join(out) + '\n').encode('utf-8')


def cmd_p3(a):
    """Reconverted 00008 (candidate) against converted_v2/00008 (reference).  Prints the strict byte comparison of every
    file and judges by the rule proposed in finding S5 (pending the reviewer's ruling)."""
    r = Report('P3')
    A, B = Path(a.reference), Path(a.candidate)
    na, nb = sorted(p.name for p in A.iterdir() if p.is_file()), sorted(p.name for p in B.iterdir() if p.is_file())
    r.cmp('file names', nb, na)
    common = sorted(set(na) & set(nb))
    strict = [n for n in common if sha_file(A / n) != sha_file(B / n)]
    r.info('strict byte comparison: %d of %d files differ: %s' % (len(strict), len(common), strict))
    sd = [n for n in common if n.startswith('sd_') and n.endswith('.pkl')]
    r.cmp('scene pickles', len(sd), a.expect_scenes)
    r.cmp('byte mismatches among sd_*.pkl, dataset_summary.pkl, dataset_mapping.pkl, conversion_failures.jsonl',
          [n for n in sd + [x for x in BYTE_FILES if x in common] if sha_file(A / n) != sha_file(B / n)], [])
    ua, ub = unify_identity(A / 'raw_identity.jsonl', a.reference_prefix), unify_identity(B / 'raw_identity.jsonl', a.candidate_prefix)
    r.cmp('raw_identity.jsonl prefixes as recorded', [ua is not None, ub is not None], [True, True])
    r.cmp('raw_identity.jsonl sha256 after converted_file prefix unification', ub and sha_bytes(ub), ua and sha_bytes(ua))
    sa = json.loads((A / 'conversion_stats.json').read_text(encoding='utf-8'))
    sb = json.loads((B / 'conversion_stats.json').read_text(encoding='utf-8'))
    skip = {'elapsed_seconds', 'raw_identity_sha256', 'output_bytes'}
    r.cmp('conversion_stats.json except elapsed_seconds, raw_identity_sha256, output_bytes',
          {k: v for k, v in sb.items() if k not in skip}, {k: v for k, v in sa.items() if k not in skip})
    delta = (len(a.candidate_prefix.rstrip('/')) - len(a.reference_prefix.rstrip('/'))) * sa.get('converted', -1)
    r.cmp('output_bytes difference == prefix length difference x converted rows',
          sb.get('output_bytes', 0) - sa.get('output_bytes', 0), delta)
    r.cmp('candidate conversion_stats raw_identity_sha256 == sha256 of its raw_identity.jsonl',
          sb.get('raw_identity_sha256'), sha_file(B / 'raw_identity.jsonl'))
    rc = json.loads(Path(a.receipt).read_text(encoding='utf-8'))
    r.cmp('receipt PYTHONHASHSEED', rc.get('PYTHONHASHSEED'), '0')
    r.cmp('receipt CUDA_VISIBLE_DEVICES', rc.get('CUDA_VISIBLE_DEVICES'), '')
    r.cmp('receipt PYTHONPATH', rc.get('PYTHONPATH'), '')
    r.cmp('receipt interpreter', rc.get('interpreter'), a.expect_interpreter)
    r.cmp('receipt conversion tool sha256', rc.get('tool_sha256'), a.expect_tool_sha)
    r.cmp('receipt exit code', rc.get('exit_code'), 0)
    return r.done()


# ---------------------------------------------------------------------------------------------------------------- P5
RAW_ALLOWED = {'cache_path', 'exp_name', 'h5_path_map', 'output_dir', 'run_identity', 'train_roots', 'write_domain'}
RES_ALLOWED = {'cache_path', 'train_data_path', 'max_data_num', 'starting_frame', 'exp_name'}
WF_FOUR = {'max_num_agents': (15, 32), 'max_num_roads': (256, 384), 'max_points_per_lane': (20, 30),
           'model_name': ('autobot', 'wayformer'), 'method.model_name': ('autobot', 'wayformer')}
PATH_RUN = {'cache_path', 'train_data_path', 'exp_name'}


def cmd_p5(a):
    r = Report('P5')
    br = config_values(json.loads(Path(a.base_raw).read_text(encoding='utf-8')))
    nr = config_values(json.loads(Path(a.new_raw).read_text(encoding='utf-8')))
    r.cmp('raw config key set', sorted(nr), sorted(br))
    changed = sorted(k for k in set(br) | set(nr) if br.get(k, '<absent>') != nr.get(k, '<absent>'))
    r.info('raw keys changed: %s' % changed)
    r.cmp('raw keys changed outside the allowed seven', [k for k in changed if k not in RAW_ALLOWED], [])
    bres = json.loads(Path(a.base_resolved).read_text(encoding='utf-8'))
    nres = json.loads(Path(a.new_resolved).read_text(encoding='utf-8'))
    r.cmp('resolved key set', sorted(nres), sorted(bres))
    ch2 = sorted(k for k in set(bres) | set(nres) if bres.get(k, '<absent>') != nres.get(k, '<absent>'))
    r.info('resolved keys changed against the nuPlan baseline: %s' % ch2)
    r.cmp('resolved keys changed outside the allowed five', [k for k in ch2 if k not in RES_ALLOWED], [])
    r.cmp('past_len', nres.get('past_len'), 21)
    r.cmp('future_len', nres.get('future_len'), 60)
    r.cmp('trajectory_sample_interval', nres.get('trajectory_sample_interval'), 1)
    r.cmp('only_train_on_ego', nres.get('only_train_on_ego'), False)
    tdp, sf = nres.get('train_data_path') or [], nres.get('starting_frame') or []
    r.cmp('starting_frame one 0 per train_data_path', sf, [0] * len(tdp), ok=(len(tdp) > 0 and sf == [0] * len(tdp)))
    cl = json.loads(Path(a.cl211_resolved).read_text(encoding='utf-8'))
    literal = sorted(k for k in set(cl) | set(nres) if cl.get(k, '<absent>') != nres.get(k, '<absent>'))
    r.info('literal comparison with the CL211 resolved config over all keys: %d keys differ: %s' % (len(literal), literal))
    prep = [l.strip() for l in Path(a.prep_keys).read_text(encoding='utf-8').splitlines() if l.strip() and not l.startswith('#')]
    diff = [k for k in prep if get_path(cl, k) != get_path(nres, k)]
    r.info('preprocessing keys compared with CL211 (rule proposed in finding S6): %d; differing: %s' % (len(prep), diff))
    r.cmp('preprocessing keys differing outside the four Wayformer fields and paths/run names',
          [k for k in diff if k not in WF_FOUR and k not in PATH_RUN], [])
    for k, (x, y) in WF_FOUR.items():
        if k in prep:
            r.cmp('%s CL211 -> new' % k, [get_path(cl, k), get_path(nres, k)], [x, y])
    return r.done()


# ---------------------------------------------------------------------------------------------------------------- P6
def known_exception_category(item, unitraj_root):
    """Verbatim logic of CL211 known_exceptions.py (3ae622f6...)."""
    common = str(unitraj_root) + '/unitraj/datasets/common_utils.py'
    locations = item['location']
    if not locations:
        return None
    end = locations[-1]
    if item['type'] == 'TypeError' and item['message'] == "'NoneType' object is not iterable" and end == dict(file=common, line=349, function='get_kalman_difficulty'):
        return 'kalman_NoneType_349'
    if item['type'] == 'IndexError' and item['message'] == 'index 0 is out of bounds for axis 0 with size 0' and end == dict(file=common, line=197, function='<listcomp>') and dict(file=common, line=197, function='find_true_segments') in locations:
        return 'empty_mask_197'
    return None


def enclosing_def(lines, lineno):
    for i in range(lineno - 1, -1, -1):
        m = re.match(r'\s*def ([A-Za-z_][A-Za-z_0-9]*)\(', lines[i])
        if m:
            return m.group(1)
    return None


def cmd_locations(a):
    """Bound-tree locations against the registration: file digests, enclosing functions of common_utils.py:349 and :197,
    and the base_dataset.py lines the counting relies on (124 try, 132 warning print in the except, 135 output None)."""
    r = Report('P6loc')
    cu, bd = Path(a.common_utils), Path(a.base_dataset)
    r.cmp('common_utils.py sha256', sha_file(cu), a.common_utils_sha)
    r.cmp('base_dataset.py sha256', sha_file(bd), a.base_dataset_sha)
    L = cu.read_text(encoding='utf-8').splitlines()
    r.cmp('common_utils.py:349 enclosing def', enclosing_def(L, 349), 'get_kalman_difficulty')
    r.cmp('common_utils.py:197 enclosing def', enclosing_def(L, 197), 'find_true_segments')
    r.cmp('common_utils.py:197 is the list comprehension over segments', 'for i in range(len(indices) - 1) if mask[indices[i]]' in L[196], True)
    B = bd.read_text(encoding='utf-8').splitlines()
    r.cmp('base_dataset.py:124..135 enclosing def', enclosing_def(B, 124), 'process_data_chunk')
    r.cmp('base_dataset.py:124 is try', B[123].strip(), 'try:')
    r.cmp('base_dataset.py:132 prints the warning inside the except', B[131].strip().startswith('print(') and 'Warning' in B[131], True)
    r.cmp('base_dataset.py:135 skips a None output', B[134].strip().replace(' ', ''), 'ifoutputisNone:continue')
    return r.done()


def cmd_p6(a):
    """Writer receipt: trajectory_filter once per scene; only the two registered exceptions skipped."""
    r = Report('P6')
    rc = json.loads(Path(a.receipt).read_text(encoding='utf-8'))
    n = rc['scenes']
    r.cmp('trajectory_filter calls == scenes', rc['trajectory_filter_calls'], n)
    r.cmp('scene reads == scenes', rc['scene_reads'], n)
    cats = [known_exception_category(x, a.unitraj_root) for x in rc['exceptions']]
    r.cmp('exceptions outside the two registered categories', [x for x, c in zip(rc['exceptions'], cats) if c is None], [])
    r.cmp('skipped == exceptions recorded', rc['skipped'], len(rc['exceptions']))
    r.cmp('successful + skipped == scenes', rc['successful_scenes'] + rc['skipped'], n)
    r.cmp('records == sum over successful scenes', rc['records'], rc['records_from_scenes'])
    r.info('categories: %s' % dict(collections.Counter(cats)))
    return r.done()


# ---------------------------------------------------------------------------------------------------------------- P7
def norm_file_list(root, prefix, token):
    v = pickle.loads((Path(root) / 'file_list.pkl').read_bytes())
    bad = 0
    for item in v.values():
        if not item['h5_path'].startswith(prefix):
            bad += 1
            continue
        item['h5_path'] = token + item['h5_path'][len(prefix):]
    return v, bad


def cmd_p7(a):
    r = Report('P7')
    A, B = Path(a.root_a), Path(a.root_b)
    r.cmp('0.h5 sha256', sha_file(B / '0.h5'), sha_file(A / '0.h5'))
    va, ba = norm_file_list(A, a.prefix_a or str(A), '<H5_ROOT>')
    vb, bb = norm_file_list(B, a.prefix_b or str(B), '<H5_ROOT>')
    r.cmp('file_list entries whose h5_path lacks the root prefix', [ba, bb], [0, 0])
    pa, pb = pickle.dumps(va, protocol=pickle.HIGHEST_PROTOCOL), pickle.dumps(vb, protocol=pickle.HIGHEST_PROTOCOL)
    r.cmp('file_list.pkl sha256 after prefix unification, not sorted', sha_bytes(pb), sha_bytes(pa))
    r.cmp('record keys in stored order', list(vb) == list(va), True)
    r.info('records a=%d b=%d' % (len(va), len(vb)))
    return r.done()


# ---------------------------------------------------------------------------------------------------------------- P8
def h5_identity_rows(h5path, root_id):
    import h5py
    with h5py.File(h5path, 'r') as h:
        for k in h.keys():
            g = h[k]
            sid = g['scenario_id'][()] if 'scenario_id' in g else None
            oid = g['center_objects_id'][()] if 'center_objects_id' in g else None
            yield dict(root_id=root_id, record_key=k,
                       scenario_id=sid.decode() if isinstance(sid, bytes) else sid,
                       center_objects_id=oid.decode() if isinstance(oid, bytes) else oid)


def cmd_extract_keys(a):
    """Key list (no tensors) of one root: record key, scenario id, target object id.  Needs h5py."""
    n = 0
    with open(a.out, 'x', encoding='utf-8', newline='\n') as f:
        for row in h5_identity_rows(Path(a.root) / '0.h5', a.root_id):
            f.write(json.dumps(row, sort_keys=True) + '\n')
            n += 1
    print('KEYS %s root=%s records=%d sha256=%s' % (a.out, a.root_id, n, sha_file(a.out)))
    return PASS


def cmd_p8(a):
    r = Report('P8')
    r.cmp('reference identity list sha256', sha_file(a.ref), a.ref_sha)
    ref = collections.Counter((x['root_id'], x['record_key']) for x in jsonl(a.ref))
    ab, wf = jsonl(a.ab_keys), jsonl(a.wf_keys)
    abk = collections.Counter((x['root_id'], x['record_key']) for x in ab)
    r.cmp('AutoBot (root, record key) multiset == reference: differing entries', sorted(map(list, (abk - ref) + (ref - abk))), [])
    unm = [x for x in ab + wf if not x.get('scenario_id') or x.get('center_objects_id') in (None, '')]
    r.cmp('records without a mappable identity (stop)', len(unm), 0)

    def ident(x):
        return (x.get('root_id'), x.get('scenario_id'), 0, x.get('center_objects_id'))
    ca, cw = collections.Counter(map(ident, ab)), collections.Counter(map(ident, wf))
    roots = sorted({k[0] for k in ca} | {k[0] for k in cw})
    bad = [rt for rt in roots if {k: v for k, v in ca.items() if k[0] == rt} != {k: v for k, v in cw.items() if k[0] == rt}]
    r.cmp('roots whose identity multisets differ', bad, [])
    r.cmp('Wayformer identities with multiplicity above the reference', sorted(map(list, (cw - ca)))[:20], [])
    r.cmp('reference identities missing or fewer in Wayformer', sorted(map(list, (ca - cw)))[:20], [])
    r.info('roots=%d AutoBot records=%d Wayformer records=%d' % (len(roots), len(ab), len(wf)))
    return r.done()


# ---------------------------------------------------------------------------------------------------------------- P9
def compare_records(ra, rb):
    """ra, rb: {record key: {field: numpy array}} -> list of problems (empty = lossless)."""
    import numpy as np
    probs = []
    if set(ra) != set(rb):
        probs.append(['record key sets differ', sorted(set(ra) ^ set(rb))[:5]])
    for k in sorted(set(ra) & set(rb)):
        fa, fb = ra[k], rb[k]
        if set(fa) != set(fb):
            probs.append([k, 'field sets differ', sorted(set(fa) ^ set(fb))])
            continue
        for name in sorted(fa):
            x, y = np.asarray(fa[name]), np.asarray(fb[name])
            if x.dtype != y.dtype or x.shape != y.shape:
                probs.append([k, name, 'dtype/shape', str(x.dtype), str(y.dtype), list(x.shape), list(y.shape)])
            elif not np.array_equal(x, y, equal_nan=(x.dtype.kind in 'fc')):
                probs.append([k, name, 'values differ'])
    return probs


def h5_records(path):
    import h5py
    with h5py.File(path, 'r') as h:
        return {k: {n: h[k][n][()] for n in h[k].keys()} for k in h.keys()}


def cmd_p9(a):
    r = Report('P9')
    load = h5_records if a.format == 'h5' else (lambda p: pickle.loads(Path(p).read_bytes()))
    ra, rb = load(Path(a.raw_root) / ('0.h5' if a.format == 'h5' else '0.pkl')), load(Path(a.lzf_root) / ('0.h5' if a.format == 'h5' else '0.pkl'))
    probs = compare_records(ra, rb)
    r.cmp('element/shape/dtype problems aligned by record key', probs[:20], [])
    va, ba = norm_file_list(a.raw_root, a.raw_prefix or str(a.raw_root), '<ROOT>')
    vb, bb = norm_file_list(a.lzf_root, a.lzf_prefix or str(a.lzf_root), '<ROOT>')
    r.cmp('file_list entries whose h5_path lacks the root prefix', [ba, bb], [0, 0])
    r.cmp('file_list.pkl sha256 after root-prefix unification, not sorted',
          sha_bytes(pickle.dumps(vb, protocol=pickle.HIGHEST_PROTOCOL)), sha_bytes(pickle.dumps(va, protocol=pickle.HIGHEST_PROTOCOL)))
    r.info('records=%d' % len(ra))
    return r.done()


# --------------------------------------------------------------------------------------------------------------- P10
def cmd_p10(a):
    r = Report('P10')
    roots = [l.strip() for l in Path(a.roots).read_text(encoding='utf-8').splitlines() if l.strip()]
    r.cmp('lzf roots listed', len(roots), a.expect_n)
    sh = [re.search(r'training-([0-9]{5})', x).group(1) if re.search(r'training-([0-9]{5})', x) else None for x in roots]
    r.cmp('roots in ascending shard order', sh, sorted(sh, key=str))
    r.cmp('root shards == shard list', sorted(map(str, sh)), sorted(shard_serials(a.shard_list)))
    rc = json.loads(Path(a.receipt).read_text(encoding='utf-8'))
    written = json.loads(Path(a.written_counts).read_text(encoding='utf-8'))
    r.cmp('roots read, in order', rc['roots_in_order'], roots)
    r.cmp('per-root read == per-root written: differing roots', [x for x in roots if rc['per_root'].get(x) != written.get(x)], [])
    r.cmp('total read == sum of per-root written', rc['total_read'], sum(written.get(x, 0) for x in roots))
    r.cmp('file_list paths pointing under the raw cache', [p for p in rc['h5_paths_seen'] if p.startswith(a.raw_prefix)], [])
    r.cmp('file_list paths outside the listed lzf roots', [p for p in rc['h5_paths_seen'] if not any(p.startswith(x.rstrip('/') + '/') for x in roots)], [])
    return r.done()


# --------------------------------------------------------------------------------------------------------------- P11
def cmd_guardtest(a):
    """Install the write guard (s3_guard.py) with the given allowed roots and try one write inside and one outside;
    the outside write must be refused.  Also checks CUDA_VISIBLE_DEVICES is the empty string in this process."""
    r = Report('P11guard')
    sys.path.insert(0, str(Path(a.guard).parent))
    import importlib
    g = importlib.import_module(Path(a.guard).stem)
    events = g.install(a.allowed, True, deny_read=a.deny_read)
    inside = Path(a.allowed[0]) / 'guard_inside.txt'
    try:
        with open(inside, 'w') as f:
            f.write('x')
        inside_ok = True
    except PermissionError:
        inside_ok = False
    r.cmp('write inside allowed root succeeds', inside_ok, True)
    try:
        with open(a.outside, 'w') as f:
            f.write('x')
        refused = False
    except PermissionError:
        refused = True
    r.cmp('write outside allowed roots refused', refused, True)
    if a.deny_read:
        try:
            with open(a.deny_probe, 'r') as f:
                f.read(1)
            read_refused = False
        except PermissionError:
            read_refused = True
        except FileNotFoundError:
            read_refused = False
        r.cmp('read under a forbidden root refused', read_refused, True)
    r.cmp('CUDA_VISIBLE_DEVICES', os.environ.get('CUDA_VISIBLE_DEVICES'), '')
    r.info('guard events: %s' % [e[:3] for e in events])
    return r.done()


# --------------------------------------------------------------------------------------------------------------- P12
def decide(row, lines):
    """Action the rules require for one resource reading."""
    if not row.get('mtr_baseline') or not row.get('cert_baseline'):
        return 'STOP_NO_BASELINE'
    if row['tmp3_avail'] < lines['tmp3_line'] or row['mem_avail'] < lines['mem_reserve']:
        return 'PAUSE'
    if row['mtr_median'] > 1.10 * row['mtr_baseline'] or row['cert_tp'] < 0.90 * row['cert_baseline']:
        return 'REDUCE'
    return 'CONTINUE'


def cmd_p12(a):
    """Audit of the resource log: every row's action equals the action the rules require."""
    r = Report('P12')
    lines = json.loads(Path(a.lines).read_text(encoding='utf-8'))
    rows = jsonl(a.log)
    bad = [[i, row['action'], decide(row, lines)] for i, row in enumerate(rows) if row['action'] != decide(row, lines)]
    r.cmp('log rows whose action differs from the rule', bad, [])
    r.info('rows=%d actions=%s' % (len(rows), dict(collections.Counter(x['action'] for x in rows))))
    return r.done()


# --------------------------------------------------------------------------------------------------------------- P13
NUPLAN_SAMPLES, NUPLAN_STEPS, BATCH, EPOCHS = 705832, 5515, 128, 150


def cmd_p13(a):
    r = Report('P13')
    per = json.loads(Path(a.per_root).read_text(encoding='utf-8'))
    total = sum(v['records'] for v in per.values())
    reported = json.loads(Path(a.reported).read_text(encoding='utf-8'))
    r.cmp('reported total records == per-root sum', reported['total_records'], total)
    r.cmp('reported raw scenes == per-root sum', reported['raw_scenes'], sum(v['raw_scenes'] for v in per.values()))
    r.cmp('reported kept scenes == per-root sum', reported['kept_scenes'], sum(v['kept_scenes'] for v in per.values()))
    steps = math.ceil(total / BATCH)
    r.cmp('reported steps per epoch == ceil(total / 128)', reported['steps_per_epoch'], steps)
    r.cmp('reported updates in 150 epochs', reported['updates_150'], steps * EPOCHS)
    r.info('records/nuPlan=%.6f steps/nuPlan=%.6f updates/nuPlan=%.6f' % (total / NUPLAN_SAMPLES, steps / NUPLAN_STEPS, steps / NUPLAN_STEPS))
    return r.done()


# ------------------------------------------------------------------------------------------------------------ X2, X3
def cmd_pinned(a):
    r = Report('X2')
    root = Path(a.root)
    writable = [p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file() and (p.stat().st_mode & 0o222)]
    r.cmp('writable files in the pinned input copy', writable[:20], [])
    return r.done()


def cmd_resume(a):
    """Every output root is either absent/empty, or complete with DONE.json whose digests match its files."""
    r = Report('X3')
    bad = []
    for d in sorted(Path(a.parent).iterdir()):
        if not d.is_dir():
            continue
        names = sorted(p.name for p in d.iterdir())
        if not names:
            continue
        done = d / 'DONE.json'
        if not done.is_file():
            bad.append([d.name, 'files without DONE.json', names])
            continue
        dj = json.loads(done.read_text(encoding='utf-8'))
        for n, k in (('0.h5', 'h5_sha256'), ('file_list.pkl', 'file_list_sha256')):
            if not (d / n).is_file() or sha_file(d / n) != dj.get(k):
                bad.append([d.name, n, 'digest differs from DONE.json'])
    r.cmp('roots neither empty nor complete', bad, [])
    return r.done()


def main():
    p = argparse.ArgumentParser()
    s = p.add_subparsers(dest='cmd', required=True)
    q = s.add_parser('p1'); q.add_argument('--shard-list'); q.add_argument('--shard-list-sha'); q.add_argument('--raw-list'); q.add_argument('--raw-list-sha'); q.add_argument('--raw-dir'); q.add_argument('--expect-n', type=int, default=100)
    q = s.add_parser('p2agg'); q.add_argument('--converted-root'); q.add_argument('--aggregate'); q.add_argument('--shard-list'); q.add_argument('--recorded-prefix')
    q = s.add_parser('mkmanifest'); q.add_argument('--root'); q.add_argument('--out'); q.add_argument('--exclude', nargs='*', default=[])
    q = s.add_parser('manifest'); q.add_argument('--row', default='P4'); q.add_argument('--manifest'); q.add_argument('--root'); q.add_argument('--manifest-sha'); q.add_argument('--exclude', nargs='*', default=[])
    q = s.add_parser('mkmeta'); q.add_argument('--root'); q.add_argument('--out')
    q = s.add_parser('metadiff'); q.add_argument('--row', default='P11'); q.add_argument('--before'); q.add_argument('--after')
    q = s.add_parser('p3'); q.add_argument('--reference'); q.add_argument('--candidate'); q.add_argument('--reference-prefix'); q.add_argument('--candidate-prefix'); q.add_argument('--receipt'); q.add_argument('--expect-scenes', type=int); q.add_argument('--expect-interpreter'); q.add_argument('--expect-tool-sha')
    q = s.add_parser('p5'); q.add_argument('--base-raw'); q.add_argument('--new-raw'); q.add_argument('--base-resolved'); q.add_argument('--new-resolved'); q.add_argument('--cl211-resolved'); q.add_argument('--prep-keys')
    q = s.add_parser('locations'); q.add_argument('--common-utils'); q.add_argument('--base-dataset'); q.add_argument('--common-utils-sha'); q.add_argument('--base-dataset-sha')
    q = s.add_parser('p6'); q.add_argument('--receipt'); q.add_argument('--unitraj-root')
    q = s.add_parser('p7'); q.add_argument('--root-a'); q.add_argument('--root-b'); q.add_argument('--prefix-a'); q.add_argument('--prefix-b')
    q = s.add_parser('extract-keys'); q.add_argument('--root'); q.add_argument('--root-id'); q.add_argument('--out')
    q = s.add_parser('p8'); q.add_argument('--ref'); q.add_argument('--ref-sha'); q.add_argument('--ab-keys'); q.add_argument('--wf-keys')
    q = s.add_parser('p9'); q.add_argument('--raw-root'); q.add_argument('--lzf-root'); q.add_argument('--raw-prefix'); q.add_argument('--lzf-prefix'); q.add_argument('--format', choices=['h5', 'pickle'], default='h5')
    q = s.add_parser('p10'); q.add_argument('--roots'); q.add_argument('--shard-list'); q.add_argument('--receipt'); q.add_argument('--written-counts'); q.add_argument('--raw-prefix'); q.add_argument('--expect-n', type=int, default=100)
    q = s.add_parser('guardtest'); q.add_argument('--guard'); q.add_argument('--allowed', nargs='+'); q.add_argument('--outside'); q.add_argument('--deny-read', nargs='*', default=[]); q.add_argument('--deny-probe')
    q = s.add_parser('p12'); q.add_argument('--lines'); q.add_argument('--log')
    q = s.add_parser('p13'); q.add_argument('--per-root'); q.add_argument('--reported')
    q = s.add_parser('pinned'); q.add_argument('--root')
    q = s.add_parser('resume'); q.add_argument('--parent')
    a = p.parse_args()
    return globals()['cmd_' + a.cmd.replace('-', '_')](a)


if __name__ == '__main__':
    sys.exit(main())
