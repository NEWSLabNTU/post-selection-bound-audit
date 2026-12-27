"""Acceptance of the NDPNet T1 241 rehearsal chain with the early seal (research 11, 2026-12-24; SUPP03 43ab8a21
section 2 acceptance table; owner ruling ORDER_OWNER_R07_NOW_20261224.md; plan ACCEPTANCE_PLAN_T1_R5_20261224_supp02.md;
r08 version acc_t1s8.py: plan ACCEPTANCE_PLAN_T1_R5_20261224_supp03.md, row E7 added, rows E1-E6 unchanged).
Runs on 241 after the chain ended.  Read-only except the export program's own sink file (a new name in admin/).
Prints only row verdicts, counts, names, sizes, KiB and seconds: no value of the synthetic truth and no digest of a
product file (the export program prints its own status line, as designed for rehearsals).
usage: python -I -B acc_t1s7.py <attempt> <root> <r03 root> <ndpx3.py path> <sink path>
Rows:
 E1 every seed sealed before its policy training and compared equal: result.json seal_log (exactly one 'sealed' and one
    'compare equal' per seed), early_seal/<seed>/ holds exactly the five files, SEAL.json stage and seed, SEAL.json
    digests equal the streamed digests of the three files, compare.json ok with nothing differing, an independent
    comparison (actions.jsonl and components.npz equal in bytes to the final files; seed.json equal to the final one
    without 'controls'), SEAL.json written after the seed's 'seed start' and before its first 'policy start' (log).
    Must fail: a seal_log copy without one 'sealed'; a compare.json copy with ok false; a SEAL time after policy start.
 E2 each seed's actions.jsonl and components.npz byte-identical to r03 (streamed SHA-256 compared; printed EQUAL or
    DIFFERENT).  Must fail: this run's first seed against r03's second seed.
 E3 judge ok, status complete, journal record names equal to r03's.  Must fail: a result copy with judge ok false.
 E4 the real export program (ndpx3.py 0a90b843) on this output, rehearsal mode, through its own entry run(): every
    file it opened is one of its named inputs, none under early_seal, no opened file equal in bytes to an early-seal
    file, no 'open' audit event named early_seal, SEAL.json or compare.json, and its output holds no early-seal marker
    (folder name, stage text, any early-seal file digest) and no key naming a seal.  Must fail: (a) an early-seal
    SEAL.json added to the opened set; (b) one opened file's bytes replaced by a SEAL.json's (a byte copy under another
    path); (c) a SEAL.json embedded in the output; (d) one early-seal digest written into the output's binding text.
 E5 total peak: exit.json rc 0 and maxrss_kib <= 22372084 (SUPP03; the DenseTNT T1 a01 outer maxrss); result
    peak_bytes printed beside it.  Must fail: 22372085.
 E6 (not listed) the real root absent, timing present; durations per seed and for the whole chain for the re-estimate.
 E7 (r08, SUPP02 section 2 row 3 "没有真值坐标，没有逐帧误差 ... 文件里出现坐标，验收不过"): every seal file on 241, scanned
    here independently of seal37: no key named like truth (TRUTH_KEYS), no list of exactly 30 items that are all numbers
    or all lists, except a row's top-level 'slots' or 'outside' whose every entry is an int (object ids), and no array
    of components.npz with a 30-long axis.  Prints counts and the key paths of hits only, never a value.  Must fail, on
    copies of the first seal row of the first seed: 'slots' as 30 floats, 'outside' with one float, a new field of 30
    pairs, a new field shaped (30, 6, 2), a key 'gt'; and an array (4, 30) added to the components.
A must-fail case that is accepted makes its row FAIL (the check could not fail)."""
import copy
import hashlib
import importlib.util
import json
import os
import re
import sys
from pathlib import Path

A, ROOT, R3, NDPX, SINK = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4]), sys.argv[5]
RF = Path('/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01')
SEEDS = ('20261006', '20261007', '20261008')
LIMIT_KIB = 22372084
NDPX_SHA = '0a90b8439bfdb07ea6f4aeaff4413654319e65f8262d4a8b0a758f5b7960b84f'
FIVE = {'actions.jsonl', 'components.npz', 'seed.json', 'SEAL.json', 'compare.json'}
ROWS = {}


def sha(b):
    return hashlib.sha256(b).hexdigest()


def fh(p):
    h, n = hashlib.sha256(), 0
    with open(p, 'rb') as f:
        while True:
            b = f.read(1 << 22)
            if not b:
                break
            h.update(b)
            n += len(b)
    return h.hexdigest(), n


def jl(p):
    return json.loads(Path(p).read_bytes())


def row(name, why, refused):
    """why: reasons the good case failed (empty = passes); refused: {case: True when the must-fail case was refused}."""
    ok = not why and all(refused.values())
    ROWS[name] = ok
    for k, v in refused.items():
        print('MUSTFAIL', name, k, 'REFUSED' if v else 'ACCEPTED', flush=True)
    print('ROW', name, 'PASS' if ok else 'FAIL', '; '.join(why), flush=True)


print('ACC', A, 'root', ROOT, flush=True)
res = jl(ROOT / 'admin' / 'result.json')
ext = jl(ROOT / 'admin' / 'exit.json')
res3 = jl(R3 / 'admin' / 'result.json')
log = [json.loads(x) for x in (ROOT / 'admin' / 'log.jsonl').read_bytes().splitlines() if x.strip()]
print('INPUT log_lines', len(log), 'result_keys', len(res), 'exit_rc', ext.get('rc'), flush=True)

# ---- E1
events = {}
for r in log:
    s = str(r.get('seed'))
    if r.get('t') == 'seed start' and s not in events:
        events[s] = [r['at_ns'], None]
    if r.get('t') == 'policy start' and s in events and events[s][1] is None:
        events[s][1] = r['at_ns']
seals = {}
for s in SEEDS:
    d = ROOT / 'restricted' / 'early_seal' / s
    if not d.is_dir():
        continue
    names = {p.name for p in d.iterdir()}
    dig = {n: fh(d / n) for n in ('actions.jsonl', 'components.npz', 'seed.json')}
    fin = {n: fh(ROOT / 'restricted' / s / n) for n in ('actions.jsonl', 'components.npz')}
    SEAL = jl(d / 'SEAL.json')
    a, b = jl(d / 'seed.json'), jl(ROOT / 'restricted' / s / 'seed.json')
    seals[s] = dict(names=names, SEAL=SEAL, compare=jl(d / 'compare.json'), mtime=(d / 'SEAL.json').stat().st_mtime_ns,
                    digests_ok=SEAL.get('files') == {n: dig[n][0] for n in dig},
                    bytes_ok=all(dig[n] == fin[n] for n in fin),
                    dict_ok='controls' not in a and 'controls' in b and {k: v for k, v in b.items() if k != 'controls'} == a,
                    dig=dig, fin=fin, ids={n: fh(d / n) for n in ('SEAL.json', 'compare.json')})
    del a, b
seal_log = res.get('seal_log') or []


def check_seal(seal_log, seals, events):
    why, kinds = [], {}
    for e in seal_log:
        kinds.setdefault(str(e[0]), []).append(e[1])
    if set(kinds) - set(SEEDS):
        why.append('seal_log names another seed')
    for s in SEEDS:
        if sorted(kinds.get(s, [])) != ['compare equal', 'sealed']:
            why.append(s + ' seal_log')
        x = seals.get(s)
        if x is None:
            why.append(s + ' no early_seal folder')
            continue
        if x['names'] != FIVE:
            why.append(s + ' files')
        if x['SEAL'].get('stage') != 'before policy training' or x['SEAL'].get('seed') != int(s):
            why.append(s + ' SEAL stage or seed')
        if not x['digests_ok']:
            why.append(s + ' SEAL digests')
        if x['compare'] != {'seed': int(s), 'ok': True, 'differs': []}:
            why.append(s + ' compare.json')
        if not (x['bytes_ok'] and x['dict_ok']):
            why.append(s + ' independent comparison')
        t0, t1 = events.get(s, (None, None))
        if t0 is None or t1 is None or not (t0 < x['mtime'] < t1):
            why.append(s + ' order')
    return why


for s in SEEDS:
    x = seals.get(s)
    if x is not None:
        t0, t1 = events.get(s, (None, None))
        print('E1', s, 'files', len(x['names']), 'compare_ok', x['compare'].get('ok'), 'digests_ok', x['digests_ok'],
              'bytes_ok', x['bytes_ok'], 'dict_ok', x['dict_ok'],
              'sealed_s_after_seed_start', None if t0 is None else round((x['mtime'] - t0) / 1e9, 1),
              's_before_first_policy_start', None if t1 is None else round((t1 - x['mtime']) / 1e9, 1), flush=True)
print('E1 seal_log', [list(map(str, e[:2])) for e in seal_log], flush=True)
f1 = [e for e in seal_log if not (str(e[0]) == SEEDS[0] and e[1] == 'sealed')]
f2 = copy.deepcopy(seals)
if SEEDS[1] in f2:
    f2[SEEDS[1]]['compare'] = dict(f2[SEEDS[1]]['compare'], ok=False)
f3 = copy.deepcopy(seals)
if SEEDS[2] in f3 and events.get(SEEDS[2], [None, None])[1] is not None:
    f3[SEEDS[2]]['mtime'] = events[SEEDS[2]][1] + 1
row('E1', check_seal(seal_log, seals, events),
    {'one_sealed_removed': bool(check_seal(f1, seals, events)),
     'compare_ok_false': bool(check_seal(seal_log, f2, events)),
     'seal_after_policy_start': bool(check_seal(seal_log, f3, events))})

# ---- E2
r3 = {s: {n: fh(R3 / 'restricted' / s / n) for n in ('actions.jsonl', 'components.npz')} for s in SEEDS}
mine = {s: (seals[s]['fin'] if s in seals else {n: fh(ROOT / 'restricted' / s / n) for n in ('actions.jsonl', 'components.npz')})
        for s in SEEDS}
why = []
for s in SEEDS:
    for n in ('actions.jsonl', 'components.npz'):
        eq = mine[s][n] == r3[s][n]
        print('E2', s, n, 'EQUAL' if eq else 'DIFFERENT', 'bytes', mine[s][n][1], 'r03_bytes', r3[s][n][1], flush=True)
        if not eq:
            why.append(s + ' ' + n)
row('E2', why, {'seed1_vs_r03_seed2': mine[SEEDS[0]]['actions.jsonl'] != r3[SEEDS[1]]['actions.jsonl']})


# ---- E3
def check_judge(r):
    why = []
    if r.get('status') != 'complete':
        why.append('status')
    if (r.get('judge') or {}).get('ok') is not True:
        why.append('judge')
    if r.get('journal') != res3.get('journal'):
        why.append('journal names differ from r03')
    return why


print('E3 status', res.get('status'), 'judge_ok', (res.get('judge') or {}).get('ok'), 'judge_lines',
      len((res.get('judge') or {}).get('lines') or []), 'journal', res.get('journal'), flush=True)
bad = copy.deepcopy({k: res[k] for k in ('status', 'judge', 'journal') if k in res})
bad['judge'] = dict(bad.get('judge') or {}, ok=False)
row('E3', check_judge(res), {'judge_ok_false': bool(check_judge(bad))})

# ---- E4
raw = NDPX.read_bytes()
assert sha(raw) == NDPX_SHA, 'ndpx3 digest'
spec = importlib.util.spec_from_file_location('ndpx3', str(NDPX))
nd = importlib.util.module_from_spec(spec)
spec.loader.exec_module(nd)


class OsProxy:
    """The export program's own 'os' with open() recorded (full path through dir_fd); everything else unchanged."""
    def __init__(self, real):
        self._r, self.fdpath, self.opened = real, {}, []

    def __getattr__(self, k):
        return getattr(self._r, k)

    def open(self, path, flags, mode=0o777, *, dir_fd=None):
        full = path if dir_fd is None else os.path.join(self.fdpath.get(dir_fd, '?'), path)
        fd = self._r.open(path, flags, mode, dir_fd=dir_fd)
        self.fdpath[fd] = full
        self.opened.append((full, bool(flags & self._r.O_DIRECTORY)))
        return fd


AUD = {'on': False, 'names': []}


def hook(ev, args):
    if AUD['on'] and ev == 'open' and args:
        AUD['names'].append(str(args[0]))


sys.addaudithook(hook)
px = OsProxy(os)
nd.os = px
psha = fh(ROOT / 'journal' / 'primary')[0]
m = re.search(r'"pin": "([0-9a-f]{64})"', (ROOT / 'journal' / 'begin').read_text(encoding='utf-8'))
binding = 'rehearsal %s status only' % A
AUD['on'] = True
rc = nd.run(A, psha, m.group(1) if m else '0' * 64, binding, SINK)
AUD['on'] = False
sys.stdout.flush()
inputs = [p for p, isdir in px.opened if not isdir and p != SINK]
rel = [os.path.relpath(p, str(ROOT)) for p in inputs]
opened_ids = [fh(p) for p in inputs]
out = Path(SINK).read_bytes() if rc == 0 and Path(SINK).is_file() else None
allowed = set(nd.REQUIRED + nd.OPTIONAL)
seal_ids = {v for s in seals for v in list(seals[s]['dig'].values()) + list(seals[s]['ids'].values())}
markers = [b'early_seal', b'before policy training'] + sorted(x[0].encode('ascii') for x in seal_ids)
print('E4 rc', rc, 'opened_files', len(rel), 'names', sorted(rel), 'dirs', sum(1 for _, d in px.opened if d),
      'audit_opens', len(AUD['names']), 'output_bytes', None if out is None else len(out), flush=True)


def keys(x):
    if isinstance(x, dict):
        for k, v in x.items():
            yield str(k)
            yield from keys(v)
    elif isinstance(x, list):
        for v in x:
            yield from keys(v)


def check_export(rel, ids, out, audit):
    why = []
    if not rel or not set(rel) <= allowed:
        why.append('opened outside its named inputs')
    if any('early_seal' in r.split('/') for r in rel):
        why.append('opened under early_seal')
    if set(ids) & seal_ids:
        why.append('opened a byte copy of an early-seal file')
    if set(audit) & {'early_seal', 'SEAL.json', 'compare.json'}:
        why.append('audit open of an early-seal name')
    if out is None:
        why.append('no output')
    else:
        if any(mk in out for mk in markers):
            why.append('early-seal marker in the output')
        if any('seal' in k.lower() for k in keys(json.loads(out))):
            why.append('seal key in the output')
    return why


good = check_export(rel, opened_ids, out, AUD['names'])
refused = {}
s1 = SEEDS[0]
if s1 in seals and out is not None and rel:
    sp = ROOT / 'restricted' / 'early_seal' / s1 / 'SEAL.json'
    refused['a_seal_in_opened_set'] = bool(check_export(rel + [os.path.relpath(str(sp), str(ROOT))],
                                                        opened_ids + [seals[s1]['ids']['SEAL.json']], out, AUD['names']))
    refused['b_byte_copy_other_path'] = bool(check_export(rel, [seals[s1]['ids']['SEAL.json']] + opened_ids[1:], out,
                                                          AUD['names']))
    o = json.loads(out)
    o['groups'] = dict(o.get('groups') or {}, extra=jl(sp))
    refused['c_seal_embedded'] = bool(check_export(rel, opened_ids, nd.canon(o), AUD['names']))
    o = json.loads(out)
    o['binding'] = seals[s1]['dig']['seed.json'][0]
    refused['d_seal_digest_in_binding'] = bool(check_export(rel, opened_ids, nd.canon(o), AUD['names']))
else:
    refused['injections_not_built'] = False
row('E4', good, refused)

# ---- E5
mx = ext.get('maxrss_kib')
pk = res.get('peak_bytes')


def check_peak(rc_, kib):
    return [] if rc_ == 0 and type(kib) is int and kib <= LIMIT_KIB else ['rc or peak']


print('E5 exit_rc', ext.get('rc'), 'maxrss_kib', mx, 'limit_kib', LIMIT_KIB, 'result_peak_bytes', pk,
      'result_peak_kib', None if pk is None else pk // 1024, 'seed_peaks_kib',
      {k: v // 1024 for k, v in (res.get('seed_peaks') or {}).items()}, flush=True)
row('E5', check_peak(ext.get('rc'), mx), {'limit_plus_1': bool(check_peak(0, LIMIT_KIB + 1))})

# ---- E6
why = []
if RF.exists():
    why.append('real root exists')
if not res.get('timing'):
    why.append('timing absent')
ts = [r['at_ns'] for r in log if 'at_ns' in r]
for s in SEEDS:
    a = [r['at_ns'] for r in log if str(r.get('seed')) == s and r.get('t') == 'seed start']
    b = [r['at_ns'] for r in log if str(r.get('seed')) == s and r.get('t') == 'seed written']
    pe = [r.get('seconds') for r in log if str(r.get('seed')) == s and r.get('t') == 'policies end']
    print('E6', s, 'seed_s', round((b[0] - a[0]) / 1e9, 1) if a and b else None, 'policies_s', pe[:1], flush=True)
print('E6 log_span_s', round((max(ts) - min(ts)) / 1e9, 1) if ts else None, 'exit_elapsed_s',
      round(ext.get('elapsed_ns', 0) / 1e9, 1), 'user_s', ext.get('user_s'), 'system_s', ext.get('system_s'),
      'timing_keys', sorted(res.get('timing') or {}), flush=True)
row('E6', why, {})
# ---- E7
TRUTH_KEYS = frozenset({'gt', 'target', 'targets', 'paths', 'Y', 'M6', 'history', 'residual', 'xy', 'truth', 'future',
                        'gt_xy', 'traj', 'trajectory', 'coords', 'per_frame'})
ID_FIELDS = ('slots', 'outside')


def _n(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def scan(x, path, hits, top=False):
    """Adds to hits the key paths (list positions shown as []) of truth-named keys and 30-long numeric or nested lists."""
    if isinstance(x, dict):
        for k, v in x.items():
            p = path + '.' + str(k)
            if str(k) in TRUTH_KEYS:
                hits.append(p + ' key')
            if top and k in ID_FIELDS and isinstance(v, list) and all(type(i) is int for i in v):
                continue
            scan(v, p, hits)
    elif isinstance(x, list):
        if len(x) == 30 and (all(_n(v) for v in x) or all(isinstance(v, list) for v in x)):
            hits.append(path + ' list30')
        for v in x:
            scan(v, path + '[]', hits)


def scan_seal(rows_iter, doc, arrays):
    hits = []
    n = 0
    for r in rows_iter:
        scan(r, 'row', hits, top=True)
        n += 1
    scan(doc, 'seed', hits)
    for k, shape in arrays:
        if 30 in shape:
            hits.append('components.' + k + ' axis30')
    return n, hits


def seal_rows(p):
    with open(p, 'rb') as f:
        for line in f:
            if line.strip():
                yield json.loads(line)


why = []
first = None
import numpy as np
for s in SEEDS:
    d = ROOT / 'restricted' / 'early_seal' / s
    if not (d / 'actions.jsonl').is_file():
        why.append(s + ' no seal files')
        continue
    with np.load(d / 'components.npz', allow_pickle=False) as z:
        arrays = [(k, z[k].shape) for k in z.files]
    n, hits = scan_seal(seal_rows(d / 'actions.jsonl'), jl(d / 'seed.json'), arrays)
    paths = {}
    for h in hits:
        paths[h] = paths.get(h, 0) + 1
    print('E7', s, 'rows', n, 'arrays', len(arrays), 'hits', len(hits), 'paths', sorted(paths.items())[:20], flush=True)
    if n == 0 or hits:
        why.append(s + ' seal holds coordinate-like items' if hits else s + ' no rows')
    if first is None:
        first = (next(seal_rows(d / 'actions.jsonl')), arrays)
refused = {}
if first is not None:
    r0, arrays0 = first
    cases = {'slots_30_floats': dict(r0, slots=[0.5] * 30),
             'outside_one_float': dict(r0, outside=list(range(29)) + [0.5]),
             'field_30_pairs': dict(r0, extra=[[0.1, 0.2]] * 30),
             'field_30x6x2': dict(r0, extra=[[[0.1, 0.2]] * 6] * 30),
             'key_gt': dict(r0, gt=1)}
    print('E7 good copy hits', len(scan_seal(iter([r0]), {}, [])[1]), flush=True)
    for k, r in cases.items():
        refused[k] = bool(scan_seal(iter([r]), {}, [])[1])
    refused['array_4x30'] = bool(scan_seal(iter([]), {}, arrays0 + [('extra', (4, 30))])[1])
else:
    refused['cases_not_built'] = False
row('E7', why, refused)
print('ACC_RESULT', 'PASS' if all(ROWS.values()) and len(ROWS) == 7 else 'FAIL', {k: ('PASS' if v else 'FAIL') for k, v in ROWS.items()},
      flush=True)
