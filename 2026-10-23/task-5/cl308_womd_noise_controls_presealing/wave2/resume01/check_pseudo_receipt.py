"""Wave-2 pseudo-truth receipt against criteria fixed before the receipt was read.  Offline; references come from files.

usage: check_pseudo_receipt.py --rehearse    the same code on the stored wave-1 receipt, inside a stand-in raw output
       check_pseudo_receipt.py               on records/review_pseudo_w2/ (written by fetch_receipt.py)

Seeds 06 and 07 must equal wave 1.  Seed 08 must have the same four values: same roster, and the substitute truth is
the seed's own stored S0 prediction, so the S0 row gives D = 0 and the gate allows nothing above it.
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
D = R / 'review_pseudo_w2'
NAME = 'GATE_PSEUDOTRUTH.json'
REHEARSE = sys.argv[1:] == ['--rehearse']
if sys.argv[1:] and not REHEARSE:
    sys.exit('usage')


def sha(b):
    return hashlib.sha256(b).hexdigest()


def flat(x, at=''):
    if isinstance(x, dict) and x:
        return {k2: v2 for k, v in x.items() for k2, v2 in flat(v, at + '/' + str(k)).items()}
    if isinstance(x, list) and x:
        return {k2: v2 for i, v in enumerate(x) for k2, v2 in flat(v, '%s/%d' % (at, i)).items()}
    return {at: x}


F = W.parent / 'wave1' / 'fetched' / 'final'
old_bytes = (F / 'gates' / NAME).read_bytes()
old = json.loads(old_bytes)
arch = [x['archived_sha256'] for x in json.loads((R / 'ARCHIVE_WAVE1.json').read_text(encoding='utf-8'))['gates_wave1']
        if x['file'] == NAME]
manifest = dict((n, d) for d, n in (x.split(None, 1) for x in
                (R / 'manifest_w2.sha256').read_text(encoding='utf-8').splitlines() if x.strip()))
common_bytes = (W.parent / 'wave2_plan' / 'proposed' / 'cl308_common.py').read_bytes()
const = {}
for node in ast.parse(common_bytes.decode('utf-8')).body:
    if isinstance(node, ast.Assign) and getattr(node.targets[0], 'id', None) in ('SEEDS', 'LEDGER_SHA'):
        const[node.targets[0].id] = ast.literal_eval(node.value)
seeds, ledgers = list(const['SEEDS']), const['LEDGER_SHA']
marks = list(range(500, old['per_seed']['20261006']['windows'] + 1, 500))

if REHEARSE:
    seeds = seeds[:2]
    ledgers = {s: ledgers[s] for s in seeds}
    manifest = old['bindings']['code_sha256']
    stage = [x for x in (F / 'status' / 'stages.log').read_text(encoding='utf-8').splitlines()
             if re.search(r' pseudo (start|end)', x)][-2:]
    raw = ['RC 0', 'RECEIPT_SHA ' + sha(old_bytes), 'RECEIPT_B64 ' + base64.b64encode(old_bytes).decode(),
           'ARCH_SHA ' + sha(old_bytes), 'STOPS 0', 'HOME_AVAIL %d' % (2 * 10 ** 12),
           'H5 ' + json.dumps({'argv': ['pseudo'], 'h5_open_refused': 0, 'h5py_file_calls': 0})]
    raw += ['CODE %s  %s' % (d, n) for n, d in manifest.items()]
    raw += ['STAGE ' + x.replace(' pseudo ', ' pseudo_w2 ') for x in stage]
    raw += ['LOG [t] pseudo %s %d/5858, 1 s' % (s, n) for s in seeds for n in marks] + ['LOG [t] PSEUDOTRUTH passed=True']
    raw = '\n'.join(raw)
else:
    raw = (D / 'RAW.txt').read_text(encoding='utf-8', errors='replace').replace('\r', '')


def field(key):
    return re.findall(r'^%s (.*)$' % key, raw, re.M)


data = base64.b64decode(field('RECEIPT_B64')[0], validate=True)
rec = json.loads(data)
results = []


def check(name, got, want):
    ok = got == want
    results.append(ok)
    if isinstance(want, (dict, list)):
        g, w = flat(got), flat(want)
        print('%s %s: %d items compared' % ('PASS' if ok else 'DIFFERENT', name, len(set(g) | set(w))))
        for k in sorted(set(g) | set(w)):
            if g.get(k, '<absent>') != w.get(k, '<absent>'):
                print('    item', k, 'got', repr(g.get(k, '<absent>')), 'want', repr(w.get(k, '<absent>')))
    else:
        print('%s %s' % ('PASS' if ok else 'DIFFERENT', name) + ('' if ok else ' got %r want %r' % (got, want)))


VOLATILE = ('started', 'seconds', 'written', 'bindings', 'per_seed')
print('receipt sha256', sha(data))
check('wave-1 receipt copy = archive record', [sha(old_bytes)], arch)
check('wave-1 receipt on 241 = local copy', field('ARCH_SHA'), [sha(old_bytes)])
if not REHEARSE:
    check('common file = manifest', sha(common_bytes), manifest['cl308_common.py'])
    check('saved receipt = transferred bytes', sha((D / NAME).read_bytes()), sha(data))
check('receipt digest as read on 241', field('RECEIPT_SHA'), [sha(data)])
check('stage rc', field('RC'), ['0'])
check('receipt passed', rec.get('passed'), True)
check('receipt failures', rec.get('failures'), {})
check('receipt truth_read', rec.get('truth_read'), False)
check('receipt h5_opened', rec.get('h5_opened'), False)
check('all fields but ' + ', '.join(VOLATILE) + ' = wave 1 (with fixtures and kernel)',
      {k: v for k, v in rec.items() if k not in VOLATILE}, {k: v for k, v in old.items() if k not in VOLATILE})
check('per_seed', rec['per_seed'], {s: old['per_seed'][s if s in old['per_seed'] else '20261007'] for s in seeds})
b = rec['bindings']
check('bindings code_sha256', b['code_sha256'], manifest)
check('bindings runtime code_sha256', b['runtime']['code_sha256'], manifest)
check('code files on 241 now', {n: d for d, n in (x.split(None, 1) for x in field('CODE'))}, manifest)
check('bindings ledger digests', b['formal_ledger_sha256'], ledgers)
for key in ('cache_windows_sha256', 'tools_sha256'):
    check('bindings ' + key, b[key], old['bindings'][key])
for key in ('numpy', 'python', 'tools_sha256'):
    check('runtime ' + key, b['runtime'][key], old['bindings']['runtime'][key])
check('runtime sandbox', b['runtime']['threads']['sandbox'], 'bwrap')
stage = field('STAGE')
check('one start line and one end line rc=0', [len(stage), ' start ' in stage[0], stage[-1].endswith('end rc=0')],
      [2, True, True])
times = [stage[0][:19], rec['started'][:19], rec['written'][:19], stage[-1][:19]]
check('start <= started <= written <= end', times, sorted(times))
log = field('LOG')
prog = [re.search(r'pseudo (2026\d{4}) (\d+)/', x) for x in log]
check('log progress lines, in order', [[m.group(1), int(m.group(2))] for m in prog if m], [[s, n] for s in seeds for n in marks])
check('log gate line', sum(x.endswith('PSEUDOTRUTH passed=True') for x in log), 1)
check('log without STOP or traceback', sum(bool(re.search(r'STOP:|Traceback', x)) for x in log), 0)
h5 = [json.loads(x) for x in field('H5')]
check('H5GUARD: one line of stage pseudo', sum(x['argv'] == ['pseudo'] for x in h5), 1)
check('H5GUARD: %d lines, calls and refusals zero' % len(h5),
      sum(x['h5py_file_calls'] != 0 or x['h5_open_refused'] != 0 for x in h5), 0)
check('STOP / YIELD files', field('STOPS'), ['0'])
check('/home available at or above 10**12 B', int(field('HOME_AVAIL')[0]) >= 10 ** 12, True)

print('checks %d, different %d' % (len(results), results.count(False)))
print('seeds %d, seconds %s' % (len(rec['per_seed']), rec['seconds']))
for x in field('ADMISSION'):
    print('last admission line, shown and not compared:', x)
print('not compared: per-window values (the gate stores none); runtime platform, nice and thread settings; wall times;'
      ' the ROSTER receipt; any other gates_wave1 file')
sys.exit(0 if all(results) else 1)
