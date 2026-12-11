"""End of chain W2A: gate V of seed 20261008, CODE_PIN, pin check, launcher decision.  Offline; references from files.

usage: check_w2a_close.py --rehearse SEED   V / pin / pin check on stored wave-1 outputs, inside a stand-in raw output
                                            (decision part: a stand-in built from the expected plan, labelled as such)
       check_w2a_close.py                   on records/review_w2a_close/ (written by fetch_w2a_close.py)

Criteria were written before the V, pin and pin-check receipts were read.  The decision was already seen in the watcher
output; its criteria are supplement 02 item 4 and the launcher's own rules.
The pin's ten gate_receipts names are fixed in cl308_gpu.py: they hold R / V of seeds 06 and 07, not of 08.
Exit 1 on any difference.
"""
import base64
import datetime
import gzip
import hashlib
import json
import pathlib
import re
import sys

W = pathlib.Path(__file__).resolve().parent.parent
R = W / 'records'
REHEARSE = len(sys.argv) == 3 and sys.argv[1] == '--rehearse' and sys.argv[2] in ('20261006', '20261007')
if sys.argv[1:] and not REHEARSE:
    sys.exit('usage')
SEED = sys.argv[2] if REHEARSE else '20261008'
D = R / 'review_w2a_close'
F = W.parent / 'wave1' / 'fetched' / 'final'
GPU0 = 'GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f'


def sha(b):
    return hashlib.sha256(b).hexdigest()


def text(p):
    return p.read_text(encoding='utf-8', errors='replace').replace('\r', '')


def flat(x, at=''):
    if isinstance(x, dict) and x:
        return {k2: v2 for k, v in x.items() for k2, v2 in flat(v, at + '/' + str(k)).items()}
    if isinstance(x, list) and x:
        return {k2: v2 for i, v in enumerate(x) for k2, v2 in flat(v, '%s/%d' % (at, i)).items()}
    return {at: x}


old_v = json.loads((F / 'gates' / 'GATE_V_20261007.json').read_bytes())
old_pin_bytes = (F / 'gates' / 'CODE_PIN.json').read_bytes()
old_pin = json.loads(old_pin_bytes)
manifest = dict((n, d) for d, n in (x.split(None, 1) for x in text(R / 'manifest_w2.sha256').split('\n') if x.strip()))
prompt = text(W.parent.parent / 'cl493_cl308_supp01_gate' / 'PROMPT_CL308_W2_SUPPLEMENT_02.md')
plan_want = re.findall(r'plan_W2B\.txt.*?([0-9a-f]{64})', prompt)
plan_local = (W / 'launcher' / 'built' / 'plan_W2B.expected.txt').read_bytes()
launcher_want = sha((W / 'launcher' / 'built' / 'cl308_w2_launcher.py').read_bytes())

if REHEARSE:
    manifest = old_pin['all_code_sha256']
    cfg_bytes = (W.parent / 'wave1' / 'code' / 'cl308_config.json').read_bytes()
    r_ref = json.loads((F / 'gates' / ('GATE_R_%s.json' % SEED)).read_bytes())
    receipts = {n: sha((F / 'gates' / ('GATE_%s.json' % n)).read_bytes()) for n in old_pin['gate_receipts']}
    v_bytes = (F / 'gates' / ('GATE_V_%s.json' % SEED)).read_bytes()
    v = json.loads(v_bytes)
    names = {'v_%s' % SEED: 'v_%s' % SEED, 'pin_w2': 'pin', 'pincheck_w2': 'pincheck'}
    stages = text(F / 'status' / 'stages.log').split('\n')
    raw = []
    last = ''
    for new, old in names.items():
        raw += ['RC_%s 0' % new]
        st = [x for x in stages if re.search(r' %s (start|end)' % old, x)][-2:]
        raw += ['STAGE_%s %s' % (new, x) for x in st]
        last = st[-1]
        raw += ['LOG_%s %s' % (new, x) for x in text(F / 'logs' / ('%s.log' % old)).split('\n') if x]
    t = last[:19] + '.999+0800'
    adm = {'verdict': 'admit', 'stage': 'precheck_W2B',
           'gpu': {'uuid': GPU0, 'free_mib': 9000, 'reasons': [], 'co_residents': []}}
    dec = {'time': t, 'decision': 'START', 'reason': 'pincheck_w2 passed', 'launcher_sha256': launcher_want,
           'chain_pid': 1, 'admission': json.dumps(adm), 'plan_sha256': sha(plan_local)}
    guard = {'event': 'guard', 'cl417': False, 'h5_nonzero': 0, 'stops': [], 'time': t}
    for key, data in (('V', v_bytes), ('PIN', old_pin_bytes), ('DECISION', json.dumps(dec).encode()), ('PLAN', plan_local)):
        raw += ['FILE %s %s %s' % (key, sha(data), base64.b64encode(data).decode())]
    raw += ['GATE %s %s' % (n, d) for n, d in receipts.items()] + ['GATE V_%s %s' % (SEED, sha(v_bytes))]
    raw += ['GATE R_%s %s' % (SEED, sha((F / 'gates' / ('GATE_R_%s.json' % SEED)).read_bytes()))]
    raw += ['VREC sha ' + v['record_sha256']]
    raw += ['VREC %s %d' % (k, old_v['counts']['shards']) for k in ('lines', 'distinct', 'equal', 'deleted', 'aligned', 'nodiff')]
    raw += ['VTMP 0', 'STOPS 0', 'HOME_AVAIL %d' % (2 * 10 ** 12), 'LAUNCHER_SHA ' + launcher_want]
    raw += ['CODE %s  %s' % (d, n) for n, d in manifest.items()]
    raw += ['H5 ' + x for x in text(F / 'status' / 'H5GUARD.jsonl').split('\n') if x]
    raw += ['CHAIN %s chain start /x/plan_W2B.txt %s' % (t, sha(plan_local))]
    raw += ['CHECKS_GZ ' + base64.b64encode(gzip.compress(json.dumps(guard).encode())).decode()]
    raw = '\n'.join(raw)
    print('REHEARSAL on stored wave-1 outputs; decision, plan, record counts and guard lines are stand-ins')
else:
    cfg_bytes = (W.parent / 'wave2_plan' / 'proposed' / 'cl308_config.json').read_bytes()
    r_ref = json.loads((R / 'review_r_20261008' / 'GATE_R_20261008.json').read_bytes())
    receipts = dict(old_pin['gate_receipts'])
    receipts['K'] = sha((R / 'review_k_w2' / 'GATE_K.json').read_bytes())
    receipts['PSEUDOTRUTH'] = sha((R / 'review_pseudo_w2' / 'GATE_PSEUDOTRUTH.json').read_bytes())
    # the wave-2 ROSTER as read on 241 at 10:39 by the logged call of ssh/s66_w2_roster_check.sh
    calls = [json.loads(x) for x in text(W.parent / 'wave1' / 'records' / 'ssh_calls.jsonl').split('\n') if x]
    n66 = [x['ssh_log_n'] for x in calls if x['script'] == 's66_w2_roster_check.sh'][-1]
    out66 = text(W.parent.parent / 'cl131_post_seed2_tools' / 'phase_b' / 'ssh_log' / ('%d_10.4.42.241' % n66) / 'stdout.txt')
    receipts['ROSTER'] = re.findall(r'^([0-9a-f]{64})  \S+/gates/GATE_ROSTER\.json$', out66, re.M)[0]
    print('ROSTER reference: ssh_log #%d' % n66)
    raw = text(D / 'RAW.txt')


def field(key):
    return re.findall(r'^%s (.*)$' % re.escape(key), raw, re.M)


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


blob = {}
for line in field('FILE'):
    key, digest, b64 = line.split(' ')
    blob[key] = base64.b64decode(b64, validate=True)
    check('%s: transferred bytes = digest read on 241' % key, sha(blob[key]), digest)
v, pin, dec = [json.loads(blob[k]) for k in ('V', 'PIN', 'DECISION')]
on241 = dict(x.split(' ') for x in field('GATE'))
check('config reference = manifest', sha(cfg_bytes), manifest['cl308_config.json'])
check('code files on 241 now', {n: d for d, n in (x.split(None, 1) for x in field('CODE'))}, manifest)

print('== gate V', SEED, sha(blob['V']))
for key, want in (('gate', 'V'), ('seed', SEED), ('passed', True), ('truth_read', False), ('stub', False),
                  ('windows_file', None), ('files_left', 0)):
    check('V ' + key, v.get(key), want)
check('V field names', sorted(v), sorted(old_v))
for key in ('counts', 'compared_fields', 'input_fields_checked_before_each_forward'):
    check('V %s = wave-1 seed 07' % key, v[key], old_v[key])
check('V adapter calls = batches', v['adapter_calls'], v['counts']['batches'])
check('V identity = gate R of the seed', v['adapter_env']['identity'], r_ref['adapter_env']['identity'])
skip = ('identity', 'CUDA_VISIBLE_DEVICES') if REHEARSE else ('identity',)
check('V adapter environment = gate R of the seed',
      {k: x for k, x in v['adapter_env'].items() if k not in skip},
      {k: x for k, x in r_ref['adapter_env'].items() if k not in skip and k in old_v['adapter_env']})
b = v['bindings']
check('V bindings code', b['code_sha256'], manifest)
check('V runtime code', b['runtime']['code_sha256'], manifest)
for key in ('numpy', 'python', 'tools_sha256', 'torch', 'cuda', 'cudnn'):
    check('V runtime ' + key, b['runtime'][key], old_v['bindings']['runtime'][key])
check('V runtime sandbox', b['runtime']['threads']['sandbox'], 'bwrap')
check('V record path', v['record_file'].endswith('/work/gates/V_%s.jsonl' % SEED), True)
rec = dict(x.split(' ') for x in field('VREC'))
check('V record digest', rec.pop('sha'), v['record_sha256'])
check('V record line counts', rec, {k: str(old_v['counts']['shards'])
                                    for k in ('lines', 'distinct', 'equal', 'deleted', 'aligned', 'nodiff')})
check('V temporary files now', field('VTMP'), ['0'])
check('V receipt on 241', on241['V_' + SEED], sha(blob['V']))
check('R receipt on 241 = reviewed copy', on241['R_' + SEED],
      sha(((F / 'gates') if REHEARSE else (R / 'review_r_20261008')).joinpath('GATE_R_%s.json' % SEED).read_bytes()))

print('== CODE_PIN', sha(blob['PIN']))
VOLATILE = ('pinned', 'gate_receipts', 'config', 'producer_files', 'all_code_sha256')
check('pin field names', sorted(pin), sorted(old_pin))
check('pin: other fields = wave 1', {k: x for k, x in pin.items() if k not in VOLATILE},
      {k: x for k, x in old_pin.items() if k not in VOLATILE})
check('pin producer_files = manifest, wave-1 names', pin['producer_files'], {n: manifest[n] for n in old_pin['producer_files']})
check('pin all_code_sha256 = manifest', pin['all_code_sha256'], manifest)
check('pin config = deployed config', pin['config'], json.loads(cfg_bytes))
check('pin gate_receipts = reviewed or wave-1 pinned digests', pin['gate_receipts'], receipts)
check('gate receipts on 241 now = pin', {n: on241.get(n) for n in pin['gate_receipts']}, pin['gate_receipts'])

v_name = 'v_' + SEED
stage_t = {}
h5 = [json.loads(x) for x in field('H5')]
for name, argv in ((v_name, ['v', '--seed', SEED]), ('pin_w2', ['pin']), ('pincheck_w2', ['pincheck'])):
    print('== stage', name)
    check(name + ' rc', field('RC_' + name), ['0'])
    st = field('STAGE_' + name)
    check(name + ' one start, one end rc=0', [len(st), ' start ' in st[0], st[-1].endswith('end rc=0')], [2, True, True])
    stage_t[name] = (st[0][:19], st[-1][:19])
    log = field('LOG_' + name)
    check(name + ' log without STOP or traceback', sum(bool(re.search(r'STOP:|Traceback', x)) for x in log), 0)
    check(name + ' one guard line in its interval',
          sum(x['argv'] == argv and stage_t[name][0] <= x['time'][:19] <= stage_t[name][1] for x in h5), 1)
if not REHEARSE:
    check('V ran on GPU 0', field('STAGE_' + v_name)[0].endswith('mode=gpu:' + GPU0), True)
times = [stage_t[v_name][0], v['started'][:19], v['written'][:19], stage_t[v_name][1]]
check('V start <= started <= written <= end', times, sorted(times))
times = list(stage_t['pin_w2']) + list(stage_t['pincheck_w2']) + [dec['time'][:19]]
check('pin, pin check, decision in order', times, sorted(times))
times = [stage_t['pin_w2'][0], pin['pinned'][:19], stage_t['pin_w2'][1]]
check('pin time inside its stage', times, sorted(times))
log = field('LOG_' + v_name)
check('V log result', [json.loads(m.group(1)) for m in (re.search(r'\] (\{"V": .*\})$', x) for x in log) if m],
      [{'V': SEED, 'passed': True, 'shards': old_v['counts']['shards']}])
marks = [int(m.group(1)) for m in (re.search(r' (\d+) shards, ', x) for x in log) if m]
check('V log marks', marks, list(range(500, old_v['counts']['shards'] + 1, 500)))
check('pin log digest', re.findall(r'pin written ([0-9a-f]{64})', '\n'.join(field('LOG_pin_w2'))), [sha(blob['PIN'])])
check('pin check log digest', re.findall(r'pin check passed: ([0-9a-f]{64})', '\n'.join(field('LOG_pincheck_w2'))),
      [sha(blob['PIN'])])
check('H5GUARD: %d lines, calls and refusals zero' % len(h5),
      sum(x['h5py_file_calls'] != 0 or x['h5_open_refused'] != 0 for x in h5), 0)

print('== decision', sha(blob['DECISION']))
check('one plan digest in supplement 02', len(plan_want), 1)
check('decision', [dec['decision'], dec['reason']], ['START', 'pincheck_w2 passed'])
check('decision plan digest = supplement 02', dec['plan_sha256'], plan_want[0])
check('plan on 241 = supplement 02', sha(blob['PLAN']), plan_want[0])
check('plan bytes = local expected plan', blob['PLAN'] == plan_local, True)
check('launcher digest in decision and on 241', [dec['launcher_sha256']] + field('LAUNCHER_SHA'), [launcher_want] * 2)
adm = json.loads(dec['admission'])
g = adm['gpu']
check('admission', [adm['verdict'], adm['stage'], g['uuid'], g['reasons'], g['free_mib'] >= 8192],
      ['admit', 'precheck_W2B', GPU0, [], True])
check('co-residents: none CL286, CL308, WOMD training or CL417 (%d listed)' % len(g['co_residents']),
      [x.get('pid') for x in g['co_residents']
       if x['cl286'] or x['cl308'] or x['training'] or 'cl417' in x['cmd']], [])
starts = [x for x in field('CHAIN') if 'chain start' in x and 'plan_W2B.txt' in x]
check('chain W2B started once, with that plan', [len(starts), starts[0].endswith(plan_want[0])], [1, True])
events = [json.loads(x) for x in gzip.decompress(base64.b64decode(field('CHECKS_GZ')[0])).decode().split('\n') if x]
guards = [x for x in events if x['event'] == 'guard']
check('launcher: no skipped check', sum(x['event'] == 'guard_not_checked' for x in events), 0)
check('launcher: %d guard checks clean' % len(guards),
      sum(bool(x['cl417'] or x['h5_nonzero'] or x['stops']) for x in guards), 0)
check('STOP / YIELD files', field('STOPS'), ['0'])
check('/home available at or above 10**12 B', int(field('HOME_AVAIL')[0]) >= 10 ** 12, True)

print('checks %d, different %d' % (len(results), results.count(False)))
ts = [datetime.datetime.strptime(x['time'], '%Y-%m-%dT%H:%M:%S.%f%z') for x in guards]
print('values: V seconds %r, gpu_mem %s; guard checks %d, largest gap s %r'
      % (v['seconds'], json.dumps(v['gpu_mem']), len(guards), max([(q - p).total_seconds() for p, q in zip(ts, ts[1:])] or [0])))
print('V counts', json.dumps(v['counts'], sort_keys=True))
print('pin label, unchanged text of the code:', pin['pin'])
print('pin gate_receipts names:', ' '.join(sorted(pin['gate_receipts'])))
for x in field('GPUPROC'):
    print('GPU process at fetch, shown and not compared:', x)
for x in field('ADMISSION'):
    print('last admission line, shown and not compared:', x[:700])
print('not compared: shard arrays (compared on 241 by gate V itself; only its record digest and line counts are held here);'
      ' per-line action and batch numbers of that record; GPU memory; wall times; platform, nice and thread settings')
sys.exit(0 if all(results) else 1)
