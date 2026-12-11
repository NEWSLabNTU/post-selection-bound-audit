"""One positive partition against criteria fixed before any seed-08 partition was read.  Offline.

usage: check_partition.py SEED METHOD A      on records/review_pos_.../RAW.txt; seed 20261006 = rehearsal on stored wave 1

Reference: the stored seed 07 partition of the same method and amplitude, itself held to wave 1's sealed manifest.
Seed-independent content must be equal (header apart from seed, checkpoint, ledger, producer; every INDEX field but the
shard digest; run statistics; batch count).  Seed-specific content must equal the reviewed pin, R/V identity and tables.
In the rehearsal only: stage.sh's digest and the device (both known to differ in wave 1) and the launcher guard (not
running then) are left out; the target is also held to its own sealed manifest.
Exit 1 on any difference.
"""
import ast
import base64
import datetime
import gzip
import hashlib
import json
import pathlib
import re
import sys

if len(sys.argv) != 4 or sys.argv[1] not in ('20261006', '20261008'):
    sys.exit('usage')
SEED, METHOD, A = sys.argv[1:]
REHEARSE = SEED == '20261006'
W = pathlib.Path(__file__).resolve().parent.parent
R, C = W / 'records', W.parent
F = C / 'wave1' / 'fetched' / 'final' / 'gates'
GPU0 = 'GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f'
STAGE = 'pos_%s_%s_%s' % (SEED, METHOD, A)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def flat(x, at=''):
    if isinstance(x, dict) and x:
        return {k2: v2 for k, v in x.items() for k2, v2 in flat(v, at + '/' + str(k)).items()}
    if isinstance(x, list) and x:
        return {k2: v2 for i, v in enumerate(x) for k2, v2 in flat(v, '%s/%d' % (at, i)).items()}
    return {at: x}


results = []


def check(name, got, want):
    ok = got == want
    results.append(ok)
    g, w = flat(got), flat(want)
    print('%s %s: %d items compared' % ('PASS' if ok else 'DIFFERENT', name, len(set(g) | set(w))))
    if not ok:
        for k in sorted(set(g) | set(w)):
            if g.get(k, '<absent>') != w.get(k, '<absent>'):
                print('    item', k or '.', 'got', repr(g.get(k, '<absent>')), 'want', repr(w.get(k, '<absent>')))


manifest = dict((n, d) for d, n in (x.split(None, 1) for x in
                (R / 'manifest_w2.sha256').read_text(encoding='utf-8').splitlines() if x.strip()))
common = C / 'wave2_plan' / 'proposed' / 'cl308_common.py'
check('common copy = manifest', sha(common.read_bytes()), manifest['cl308_common.py'])
K = {}
for node in ast.parse(common.read_text(encoding='utf-8')).body:
    if isinstance(node, ast.Assign) and getattr(node.targets[0], 'id', None) in ('AMPS', 'EXPECT', 'LEDGER_SHA', 'CHECKPOINT'):
        K[node.targets[0].id] = ast.literal_eval(node.value)
if REHEARSE:
    pin_b, v_path = (F / 'CODE_PIN.json').read_bytes(), F / 'GATE_V_20261006.json'
else:
    pin_b, v_path = (R / 'review_w2a_close' / 'CODE_PIN.json').read_bytes(), R / 'review_w2a_close' / 'GATE_V_20261008.json'
pin, v = json.loads(pin_b), json.loads(v_path.read_bytes())
arch = {x['file']: x['archived_sha256'] for x in json.loads((R / 'ARCHIVE_WAVE1.json').read_bytes())['gates_wave1']}
seal = json.loads((F / 'SEED_SEAL_20261007.json').read_bytes())['partitions']['20261007|%s|%s' % (METHOD, A)]

raw = (R / ('review_pos_%s_%s_%s' % (SEED, METHOD, A)) / 'RAW.txt').read_text(encoding='utf-8', errors='replace').replace('\r', '')


def field(key):
    return re.findall(r'^%s (.*)$' % re.escape(key), raw, re.M)


P = {'target': {}, 'ref': {}}
for who, key, val in re.findall(r'^P (target|ref) (\S+) (.*)$', raw, re.M):
    P[who][key] = val
t, r = P['target'], P['ref']
man = {}
for line in field('MAN'):
    s, j = line.split(' ', 1)
    x = json.loads(j)
    man.setdefault(s, {})[x['kind']] = '%s %d' % (x['sha256'], x['bytes'])
for line in field('MAN_SHA'):
    s, d = line.split(' ')
    check('sealed manifest %s = archive record' % s, d, arch['SEED_MANIFEST_%s.jsonl' % s])
META = ('HEADER.json', 'INDEX.jsonl', 'LAUNCHES.jsonl', 'RUNS.jsonl')
check('reference metadata = sealed wave-1 manifest', {m: r['META_' + m] for m in META}, man['20261007'])
if REHEARSE:
    check('target metadata = sealed wave-1 manifest', {m: t['META_' + m] for m in META}, man['20261006'])
doc = {}
for who in ('target', 'ref'):
    for m in ('HEADER.json', 'LAUNCHES.jsonl', 'RUNS.jsonl'):
        b = base64.b64decode(P[who]['B64_' + m], validate=True)
        check('%s %s transferred = digest on 241' % (who, m), '%s %d' % (sha(b), len(b)), P[who]['META_' + m])
        doc[who, m] = json.loads(b) if m == 'HEADER.json' else [json.loads(x) for x in b.decode('utf-8').splitlines()]

producer = {'pin_sha256': sha(pin_b), 'producer_files': pin['producer_files'], 'tools_sha256': pin['tools_sha256']}
check('pin on 241 = reviewed pin', field('PIN'), [sha(pin_b)])
want = dict(doc['ref', 'HEADER.json'], seed=SEED, checkpoint=K['CHECKPOINT'][SEED], formal_ledger=K['LEDGER_SHA'][SEED],
            producer=producer)
check('HEADER', doc['target', 'HEADER.json'], want)
amp = K['AMPS'][METHOD][int(A)]
check('HEADER identity', [want['method'], want['a'], want['amplitude']], [METHOD, int(A), amp])

code = dict(manifest if not REHEARSE else pin['all_code_sha256'])
now = {n: d for d, n in (x.split(None, 1) for x in field('CODE'))}
check('code files on 241 now', now, manifest)
launches = doc['target', 'LAUNCHES.jsonl']
check('one launch', len(launches), 1)
L = launches[-1]
check('launch pin', L['pin'], producer)
drop = ('stage.sh',) if REHEARSE else ()
cut = lambda d: {k: x for k, x in d.items() if k not in drop}
check('launch code digests', cut(L['code_sha256_at_launch']), cut(code))
check('launch runtime code digests', cut(L['runtime_at_launch']['code_sha256']), cut(code))
for key in ('numpy', 'python', 'tools_sha256', 'torch', 'cuda', 'cudnn'):
    check('launch runtime ' + key, L['runtime_at_launch'][key], v['bindings']['runtime'][key])
check('launch sandbox', L['threads']['sandbox'], 'bwrap')
skip = ('CUDA_VISIBLE_DEVICES',) if REHEARSE else ()
check('launch adapter environment = gate V of the seed', {k: x for k, x in L['adapter_env'].items() if k not in skip},
      {k: x for k, x in v['adapter_env'].items() if k not in skip})

runs, ref_run = doc['target', 'RUNS.jsonl'], doc['ref', 'RUNS.jsonl'][-1]
check('one run', len(runs), 1)
run = runs[-1]
check('run identity', [run['seed'], run['method'], run['a'], run['amplitude'], run['windows_file']],
      [SEED, METHOD, int(A), amp, None])
check('run field names', sorted(run), sorted(ref_run))
check('run binds the launch record', run['launch_record_sha256'], t['META_LAUNCHES.jsonl'].split(' ')[0])
n2 = METHOD == 'N2'
cnt = seal['counts']
stats = {'written': cnt['files'], 'resumed': 0, 'zero_count': cnt.get('zero_count', 0), 'rows': cnt['rows'],
         'bytes': cnt['bytes'], 'torn_index_bytes': 0, 'orphans_adopted': 0}
check('run statistics = sealed seed 07 counts, fresh and complete', run['stats'], stats)
check('rows = EXPECT', cnt['rows'], K['EXPECT']['n2_actions' if n2 else 'sum_kL'])
check('adapter calls = reference', run['adapter_calls'], ref_run['adapter_calls'])

check('INDEX lines and distinct windows', [int(t['LINES']), int(t['WINDOWS'])], [K['EXPECT']['windows']] * 2)
check('INDEX ends with a newline', t['LAST_BYTE'], '\\n')
check('INDEX without shard digests = reference (windows, order, w, k, L, rows, q, batches, names, bytes, cache)',
      t['PROJECTION'], r['PROJECTION'])
check('INDEX rows and zero-count windows', [int(t['ROWS']), int(t['ZERO'])], [cnt['rows'], cnt.get('zero_count', 0)])
check('INDEX shard digests all distinct', int(t['SHARD_DIGESTS']), cnt['files'])
check('INDEX differs from seed 07 (shard digests)', t['META_INDEX.jsonl'] != r['META_INDEX.jsonl'], True)
check('w/ names = INDEX names', t['DISK_NAMES'], t['INDEX_NAMES'])
check('w/ files and bytes', [int(t['DISK_FILES']), int(t['DISK_BYTES'])], [cnt['files'], cnt['bytes']])

check('stage rc', field('RC'), ['0'])
st = field('STAGE')
check('stage start and end lines', [len(st), ' %s start mode=gpu:%s' % (STAGE, GPU0) in st[0],
                                    st[-1].endswith(' %s end rc=0' % STAGE)], [2, True, True])
t0, t1 = st[0][:19], st[-1][:19]
times = [t0, L['time'][:19], run['finished'][:19], t1]
check('start <= launch <= finished <= end', times, sorted(times))
check('log without STOP or traceback', field('LOG_BAD'), ['0'])
res = [json.loads(x[x.index('{'):]) for x in field('LOG_RESULT')]
check('log result = RUNS', res, [{'pos': [SEED, METHOD, int(A)], 'stats': run['stats'], 'seconds': run['seconds']}])
h5 = [x for x in (json.loads(x) for x in field('H5')) if t0 <= x['time'][:19] <= t1]
check('one H5GUARD line in the stage interval', len(h5), 1)
check('its counts are zero', [[x['h5py_file_calls'], x['h5_open_refused']] for x in h5], [[0, 0]])
check('log guard line = H5GUARD line', [json.loads(x) for x in field('LOG_H5')], h5)
check('all H5GUARD lines zero', field('H5_ALL')[0].split(' ')[1], '0')
adm = field('ADMIT')[0]
check('admitted on GPU 0', ['"verdict": "admit"' in adm, GPU0 in adm], [True, True])
check('no training, CL286 or CL308 co-resident at admission', re.findall(r'"(training|cl286|cl308)": true', adm), [])
n, clean = [int(x) for x in field('MONITOR')[0].split(' ')]
check('monitor lines present, all without reasons', [n > 0, clean], [True, n])
check('chain_W2B.out empty', field('CHAIN_OUT'), ['0'])
check('STOP / YIELD files', field('STOPS'), ['0'])
check('/home available at or above 10**12 B', int(field('HOME_AVAIL')[0]) >= 10 ** 12, True)

gap = None
if not REHEARSE:
    ev = [json.loads(x) for x in gzip.decompress(base64.b64decode(field('GUARD_GZ')[0])).decode().splitlines()]
    inside = [x for x in ev if t0 <= x['time'][:19] <= t1]
    check('guard: no unchecked tick since arming', sum(x['event'] == 'guard_not_checked' for x in ev), 0)
    check('guard: %d ticks in the interval, all clean' % len(inside),
          [len(inside) > 0, sum(bool(x.get('cl417') or x.get('h5_nonzero') or x.get('stops')) for x in inside)], [True, 0])
    ts = [datetime.datetime.strptime(x, '%Y-%m-%dT%H:%M:%S') for x in [t0] + [x['time'][:19] for x in inside] + [t1]]
    gap = max((q - p).total_seconds() for p, q in zip(ts, ts[1:]))
    check('guard: largest gap over the interval at most 120 s', gap <= 120, True)

print('checks %d, different %d' % (len(results), results.count(False)))
d = lambda s: datetime.datetime.strptime(s, '%Y-%m-%dT%H:%M:%S')
print('values: stage %s to %s, %.1f min; worker seconds %r; gpu_mem %s; monitor lines %d; largest guard gap s %r'
      % (t0, t1, (d(t1) - d(t0)).total_seconds() / 60, run['seconds'], json.dumps(run['gpu_mem']), n, gap))
for m in META:
    print('metadata to hold against the seal manifest: %s %s' % (m, t['META_' + m]))
print('admission extract, shown:', adm)
print('not compared: shard bytes against their INDEX digests and shard content (the seal recomputes both); PIDs (namespace'
      ' and host differ); GPU memory; wall times; thread and nice settings; H5 counters cover finished workers and two kinds'
      ' of call only, and do not show that no HDF5 was opened')
sys.exit(0 if all(results) else 1)
