"""Wave-2 K receipt against criteria fixed before the receipt was read.  Offline; references are read from files.

usage: check_k_receipt.py --rehearse    the same code on the stored wave-1 receipt, inside a stand-in raw output
       check_k_receipt.py               on records/review_k_w2/ (written by fetch_k_receipt.py)

References: wave-1 GATE_K (digest held against ARCHIVE_WAVE1.json), records/manifest_w2.sha256, and SEEDS / LEDGER_SHA
of the deployed common file (digest held against the manifest).  Seeds 06 and 07 must equal wave 1; seed 08 must equal
seed 07 of wave 1: same roster, the stub has no model, NPZ is stored uncompressed, no restart test.
Prints every comparison; exit 1 on any difference.
"""
import ast
import base64
import hashlib
import json
import pathlib
import re
import sys

W = pathlib.Path(__file__).resolve().parent.parent
R = W / 'records'
REHEARSE = sys.argv[1:] == ['--rehearse']
if sys.argv[1:] and not REHEARSE:
    sys.exit('usage')


def sha(b):
    return hashlib.sha256(b).hexdigest()


old_file = W.parent / 'wave1' / 'fetched' / 'final'
old_bytes = (old_file / 'gates' / 'GATE_K.json').read_bytes()
old = json.loads(old_bytes)
arch = [x['archived_sha256'] for x in json.loads((R / 'ARCHIVE_WAVE1.json').read_text(encoding='utf-8'))['gates_wave1']
        if x['file'] == 'GATE_K.json']
manifest = dict((n, d) for d, n in (x.split(None, 1) for x in
                (R / 'manifest_w2.sha256').read_text(encoding='utf-8').splitlines() if x.strip()))
common_bytes = (W.parent / 'wave2_plan' / 'proposed' / 'cl308_common.py').read_bytes()
const = {}
for node in ast.parse(common_bytes.decode('utf-8')).body:
    if isinstance(node, ast.Assign) and getattr(node.targets[0], 'id', None) in ('SEEDS', 'LEDGER_SHA', 'WINDOWS_SHA', 'TOOLS_SHA'):
        const[node.targets[0].id] = ast.literal_eval(node.value)
seeds = list(const['SEEDS'])
ledgers = const['LEDGER_SHA']
parts = [(m, i) for m, n in (('N1', 4), ('N1b', 4), ('N2', 2)) for i in range(n)]

if REHEARSE:
    seeds = seeds[:2]
    ledgers = {s: ledgers[s] for s in seeds}
    manifest = old['bindings']['code_sha256']
    stage = [x for x in (old_file / 'status' / 'stages.log').read_text(encoding='utf-8').splitlines()
             if re.search(r' k (start|end)', x)][-2:]
    raw = ['RC 0', 'RECEIPT_SHA ' + sha(old_bytes), 'RECEIPT_B64 ' + base64.b64encode(old_bytes).decode(),
           'ARCH_SHA ' + sha(old_bytes), 'STOPS 0', 'HOME_AVAIL %d' % (2 * 10 ** 12),
           'H5 ' + json.dumps({'argv': ['k'], 'h5_open_refused': 0, 'h5py_file_calls': 0})]
    raw += ['CODE %s  %s' % (d, n) for n, d in manifest.items()]
    raw += ['STAGE ' + x.replace(' k ', ' k_w2 ') for x in stage]
    raw += ['KLOG x K %s %s %d done, fails {}' % (s, m, i) for s in seeds for m, i in parts]
    raw = '\n'.join(raw)
else:
    raw = (R / 'review_k_w2' / 'S80_RAW.txt').read_text(encoding='utf-8', errors='replace').replace('\r', '')


def field(key):
    return re.findall(r'^%s (.*)$' % key, raw, re.M)


data = base64.b64decode(field('RECEIPT_B64')[0], validate=True)
rec = json.loads(data)
totals = []


def check(name, got, want):
    ok = got == want
    totals.append(ok)
    if isinstance(want, dict):
        diff = sorted(k for k in set(want) | set(got or {}) if (got or {}).get(k) != want.get(k))
        print('%s %s: %d items compared' % ('PASS' if ok else 'DIFFERENT', name, len(set(want) | set(got or {}))))
        for k in diff:
            print('    item', k, 'got', repr((got or {}).get(k)), 'want', repr(want.get(k)))
    else:
        print('%s %s' % ('PASS' if ok else 'DIFFERENT', name) + ('' if ok else ' got %r want %r' % (got, want)))


def source(seed):
    return seed if any(('|%s|' % seed) in k for k in old['counts']) else '20261007'


want_counts = {k.replace(source(s), s): v for s in seeds for k, v in old['counts'].items() if '|%s|' % source(s) in k}
want_stats = {}
for s in seeds:
    for m, i in parts:
        st = dict(old['partition_stats']['%s|%s|%d' % (source(s), m, i)])
        st.pop('seconds')
        for k, v in st.items():
            want_stats['%s|%s|%d %s' % (s, m, i, k)] = v
got_stats = {'%s %s' % (p, k): v for p, st in rec['partition_stats'].items() for k, v in st.items() if k != 'seconds'}

print('receipt sha256', sha(data))
check('references: wave-1 receipt copy equals the archive record', [sha(old_bytes)], arch)
check('references: wave-1 receipt on 241 equals the local copy', field('ARCH_SHA'), [sha(old_bytes)])
if not REHEARSE:
    check('references: common file equals the manifest', sha(common_bytes), manifest['cl308_common.py'])
    check('saved receipt equals the transferred bytes', sha((R / 'review_k_w2' / 'GATE_K.json').read_bytes()), sha(data))
check('receipt digest as read on 241', field('RECEIPT_SHA'), [sha(data)])
check('stage rc', field('RC'), ['0'])
for key, want in (('gate', 'K'), ('passed', True), ('failures', 0), ('fail_samples', []), ('rows_ok', True),
                  ('aligned_ok', True), ('zero_count_ok', True), ('n2_kinds_ok', True), ('truth_read', False),
                  ('model_called', False), ('ktest_dir', old['ktest_dir'])):
    check('receipt ' + key, rec.get(key), want)
check('roster_totals', rec['roster_totals'], old['roster_totals'])
check('counts', rec['counts'], want_counts)
check('partition_stats without seconds', got_stats, want_stats)
b = rec['bindings']
check('bindings code_sha256', b['code_sha256'], manifest)
check('bindings runtime code_sha256', b['runtime']['code_sha256'], manifest)
check('code files on 241 now', {n: d for d, n in (x.split(None, 1) for x in field('CODE'))}, manifest)
check('bindings ledger digests', {'%s/%s' % (s, n): d for s, v in b['formal_ledger_sha256'].items() for n, d in v.items()},
      {'%s/%s' % (s, n): d for s, v in ledgers.items() for n, d in v.items()})
check('bindings cache', b['cache_windows_sha256'], const['WINDOWS_SHA'])
check('bindings tools', b['tools_sha256'], const['TOOLS_SHA'])
for key in ('numpy', 'python', 'tools_sha256'):
    check('runtime ' + key, b['runtime'][key], old['bindings']['runtime'][key])
check('runtime sandbox', b['runtime']['threads']['sandbox'], 'bwrap')
stage = field('STAGE')
check('one start line and one end line rc=0', [len(stage), bool(re.search('start', stage[0])), stage[-1].endswith('end rc=0')],
      [2, True, True])
times = [stage[0][:19], rec['started'][:19], rec['written'][:19], stage[-1][:19]]
check('start <= started <= written <= end', times, sorted(times))
done = [re.search(r'K (2026\d{4}) (\S+) (\d) done, fails (.*)$', x).groups() for x in field('KLOG')]
check('log done lines: %d, in order, empty fails' % len(done), done, [(s, m, str(i), '{}') for s in seeds for m, i in parts])
h5 = [json.loads(x) for x in field('H5')]
check('H5GUARD: one line of stage k', sum(x['argv'] == ['k'] for x in h5), 1)
check('H5GUARD: %d lines, calls and refusals zero' % len(h5),
      sum(x['h5py_file_calls'] != 0 or x['h5_open_refused'] != 0 for x in h5), 0)
check('STOP / YIELD files', field('STOPS'), ['0'])
check('/home available at or above 10**12 B', int(field('HOME_AVAIL')[0]) >= 10 ** 12, True)

print('checks %d, different %d' % (len(totals), totals.count(False)))
print('partitions %d, seconds %s, home available %s' % (len(rec['partition_stats']), rec['seconds'], field('HOME_AVAIL')[0]))
print('not compared: the test shards themselves (K verifies and removes them); HEADER / INDEX of the ktest directories;'
      ' runtime platform, nice and thread settings; wall times; P, T, U and ROSTER receipts; any other gates_wave1 file')
sys.exit(0 if all(totals) else 1)
