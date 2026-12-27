"""Research 11, SUPP_KEYAN11_243_NDPNET_REPLAY_20261219 (fc069b97): twelve zero-amplitude replays on 243, one process at a time, no labels.
Order: A1-A3 (N2 06 shard 17, whole), B1-B3 (N1 08 shard 18, whole), C: two windows of shard 17 three times, two windows of shard 18 three times.
Interpreter, entry, weights, inputs, card, environment, memory need, free-space need and time limit come from the configs the two original jobs loaded.
Writes only under its own folder; deletes nothing; signals only a forward it started itself (time limit).
Usage: python -B replay243.py <own folder> card     the twelve replays, then the comparison
       python -B replay243.py <own folder> marker   rehearsal without the model: stand-in outputs, CPU, short lists, two passes per group, under the write audit
End lines: JOB_END rc=0 | 25 an input differs | 41 a forward ended otherwise | 43 time limit | 44 a write outside | 40 a check | 45 the comparison | 46 an original file changed | 91 STOP file"""
import hashlib, json, os, subprocess, sys, time
from pathlib import Path

D, MODE = Path(sys.argv[1]).resolve(), sys.argv[2]
sys.path.insert(0, str(D / 'code'))
from tree243 import tree, changed  # noqa: E402
assert MODE in ('card', 'marker') and D.name.startswith('k11_ndp_replay_20261219')
DRY = MODE == 'marker'
W = D / ('rehearsal_02' if DRY else 'real')
J = Path('/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243')
E = Path('/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203')
S8 = Path('/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203_s08_20261211')
R = Path('/mnt/disk1/thsxw/cl1167_ndpnet_repeat243')
O17, O18 = J / 'runs/N2_20261006_s17_20261215T131210_a1', J / 'runs/N1_20261008_s18_20261214T134544_a1'
EXPECT = {  # digests: dispatch C06, C12; job logs lines 1, 60, 361; configs' own weight digests; facts243_01 for lists and the S0 file
    J / 'code/n0_ledger_r5.py': 'f45a3def497181f2259ee707661d1ae6ce7912550c324bc628a3e19101a9636a',
    J / 'code/check_zero.py': '8531edf9ce3cc947cb52b136d8898da5a7c341674db722c588ee4f35bc74bca4',
    J / 'code/config_N1_02.json': '17e7cb3053b2e4925d9e23a62ebf91b623411d780c5392416ff40a55860ec457',
    J / 'switch_n2_06/config_N2_06.json': '90931def7626e7acc7b8e16e4da51a538d27f113c6f231b22058b61ee76edc74',
    J / 'shards/s17.txt': '7198b15a25a7f3bd7f8ee463cb5aaaa8d8fc1e31b1501be1782179c58ebf5e2e',
    J / 'shards/s18.txt': '1ade4b56619edc96e7ea819120a4a711de91db9e1bc7e5604387b0d1574b5062',
    J / 's0/formal_s0_20261008.npz': 'bb4d1bf85239659bd888c494e50cd0d344f6537a6bd2a0c7149e3c8c1e81894b',
    E / 'native_v1/windows.jsonl': '7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90',
    E / 'entry/shared_actions.py': '36419fc0410243d129e1d4e4256e21ac088d70d78f62f9b28cf83f298ec7ab1a',
    R / 'weights/20261006/epoch32.ckpt': 'acf535295ab8535c826174e8bffb4393de57e02eaf60b7c045c273d4f0ef534b',
    S8 / 'weights/epoch32.ckpt': '91260117e385fa9890dec66427989df4972b29407c3b026cec5db7ed03477d17',
    O17 / 'N2_0.sqlite': '5e9ae8a6033981b8d09bd208f89da630c84b026f6ff323b367524667c038af5d',
    O18 / 'N1_0.sqlite': '5f6333356c0796c54e26d23c3e92555d9620f7e2888e6d5e46a962aa7f2fd2e9'}
BAD17, CTL17, BAD18, CTL18 = 'f9ddd18263a72c3b', '6e4a69d991da93d6', '76f1bc45d2c38b32', 'c48b35425cee5aa6'


def log(*a): print(time.strftime('%Y-%m-%dT%H:%M:%S%z'), *a, flush=True)


def end(rc, text=''): log(f'JOB_END rc={rc}', text); sys.exit(rc)


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(8 << 20), b''): h.update(b)
    return h.hexdigest()


def smi(*q):
    r = subprocess.run([C['smi'], '-i', C['gpu'], *q, '--format=csv,noheader,nounits'], capture_output=True, text=True, timeout=60)
    return [x.strip() for x in r.stdout.splitlines() if x.strip()]


def card():  # (free MiB, {pid: MiB}); (-1, {}) when the card cannot be read
    try: return int(smi('--query-gpu=memory.free')[0]), {int(x.split(',')[0]): int(x.split(',')[1]) for x in smi('--query-compute-apps=pid,used_memory')}
    except (OSError, ValueError, IndexError, subprocess.TimeoutExpired): return -1, {}


def writes_outside(pid):  # files the running forward holds open for writing, outside the own folder
    r = set()
    try:
        for n in os.listdir(f'/proc/{pid}/fd'):
            try: p = os.readlink(f'/proc/{pid}/fd/{n}'); fl = int(next(x for x in open(f'/proc/{pid}/fdinfo/{n}') if x.startswith('flags:')).split()[1], 8)
            except (OSError, StopIteration): continue
            if fl & 3 and p.startswith('/') and not p.startswith((str(D) + '/', '/dev/', '/proc/', '/sys/', '/memfd:')): r.add(p)
    except OSError: pass
    return r


N2, N1 = json.loads((J / 'switch_n2_06/config_N2_06.json').read_text()), json.loads((J / 'code/config_N1_02.json').read_text())
C = N2
for d in (W, W / 'runs', W / 'checks', W / 'tmp', W / 'lists'): d.mkdir()
log('JOB_START', MODE, 'pid', os.getpid(), 'script', sha(__file__), 'compare', sha(D / 'code/compare243.py'))
bad = [f'{p} {sha(p)}' for p, h in EXPECT.items() if sha(p) != h]
if bad: end(25, f'inputs differ {bad}')
log('INPUTS_OK', len(EXPECT), 'files')
same = [k for k in ('gpu', 'python', 'inputs', 'device', 'entry_sha256', 'env', 'need_mib', 'limit_s', 'space', 'space_path', 'model') if N1[k] != N2[k]]
if same: end(25, f'the two original configs differ in {same}')
(W / 'lists/c17.txt').write_text(f'{BAD17}\n{CTL17}\n'); (W / 'lists/c18.txt').write_text(f'{BAD18}\n{CTL18}\n')
full17, full18 = (J / 'shards/s17.txt', J / 'shards/s18.txt') if not DRY else (W / 'lists/c18.txt', W / 'lists/c18.txt')
pair17, pair18 = (W / 'lists/c17.txt', W / 'lists/c18.txt') if not DRY else (W / 'lists/c18.txt', W / 'lists/c18.txt')
n = 2 if DRY else 3
jobs = [(f'{g}{i}', c, cp, seed, wf) for g, c, cp, seed, wf in (('A', N2, 'switch_n2_06/config_N2_06.json', 20261006, full17), ('B', N1, 'code/config_N1_02.json', 20261008, full18),
                                                              ('C17_', N2, 'switch_n2_06/config_N2_06.json', 20261006, pair17), ('C18_', N1, 'code/config_N1_02.json', 20261008, pair18)) for i in range(1, n + 1)]
ROOTS = (J, E, S8, R); before = tree(ROOTS); (W / 'before.json').write_text(json.dumps(before)); log('ORIGINAL_FILES', len(before))
env = dict(os.environ, **C['env']); env.update({k: str(W / 'tmp') for k in ('TMPDIR', 'XDG_CACHE_HOME', 'XDG_CONFIG_HOME', 'MPLCONFIGDIR', 'TORCH_HOME', 'CUDA_CACHE_PATH')})


def finish(rc, text=''):
    c = changed(before, tree(ROOTS)); log('ORIGINAL_FILES_CHANGED', len(c), c[:20])
    end(46 if c and rc == 0 else rc, text)


for tag, c, cp, seed, wf in jobs:
    P, s, tries = c['product'], c['seeds'][str(seed)], 0
    while True:  # one pass; card memory that ran out is the one cause that is waited out
        told = 0
        while not DRY:
            if (D / 'STOP').exists(): finish(91, 'STOP file')
            free, apps = card(); v = os.statvfs(c['space_path']); room = v.f_bavail * v.f_frsize
            if free >= c['need_mib'] and room >= c['space']: break
            if time.time() - told >= 1800: log('WAIT card free', free, 'MiB, others', apps, 'disk free', room); told = time.time()
            time.sleep(c['poll_s'])
        name = tag + (f'_o{tries}' if tries else ''); out = W / 'runs' / name
        cmd = [c['python'], '-B', f'{J}/code/n0_ledger_r5.py', '--model', c['model'], '--seed', str(seed), '--checkpoint', s['weight'], '--inputs', c['inputs'], '--output', str(out), '--arms', f'{P}:0', '--keep-tail', '--windows', str(wf), '--device', c['device']]
        if DRY: cmd = cmd[:2] + [str(D / 'code/audit243_k11.py'), str(D), str(W / f'checks/{name}.audit.json')] + cmd[2:-1] + ['cpu', '--predictor', 'marker']
        t0 = time.time(); f = (W / f'runs/{name}.log').open('x')
        p = subprocess.Popen(cmd, stdout=f, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, env=dict(env, CUDA_VISIBLE_DEVICES='' if DRY else c['gpu']))
        log('PASS_START', name, 'pid', p.pid, 'card', None if DRY else (free, apps), 'load', os.getloadavg()[0], 'command', ' '.join(cmd))
        outside, others, seen, over = set(), {}, 0, False
        while p.poll() is None:
            outside |= writes_outside(p.pid); seen += 1
            if not DRY and seen % 6 == 1:
                for q, m in card()[1].items(): others[q] = max(m, others.get(q, 0))
            if time.time() - t0 > c['limit_s'] and not over: over = True; log('TIME_LIMIT', name); p.terminate()
            time.sleep(1 if DRY else 10)
        tail = (W / f'runs/{name}.log').read_text(errors='replace')[-3000:]
        log('PASS_RC', name, f'rc={p.returncode}', 'minutes', round((time.time() - t0) / 60, 1), 'card MiB by process', others, 'open-file looks', seen, 'writes outside', sorted(outside), tail.splitlines()[-1][:300] if tail.strip() else '')
        if outside: finish(44, name)
        if over: finish(43, name)
        if p.returncode == 0: break
        tries += 1
        if 'out of memory' not in tail.lower() or tries > 3: finish(41, name + ' ' + tail[-800:])
        log('CARD_MEMORY_RAN_OUT', name, 'again after', c['oom_pause_s'], 's'); time.sleep(c['oom_pause_s'])
    if name != tag: (W / 'runs' / tag).symlink_to(out)
    k = subprocess.run(['nice', '-n', '10', c['python'], '-B', f'{J}/code/check_zero.py', f'{J}/{cp}', str(seed), str(wf), str(out), str(W / f'checks/{tag}.json'), str(W / f'checks/{tag}.npz')], capture_output=True, text=True, stdin=subprocess.DEVNULL, env=dict(env, CUDA_VISIBLE_DEVICES=''))
    (W / f'checks/{tag}.txt').write_text(k.stdout + k.stderr); g = json.loads((W / f'checks/{tag}.json').read_text()) if (W / f'checks/{tag}.json').exists() else {}
    want = (2, ['checkpoint_sha256 None', "predictor 'marker'"]) if DRY else (0, [])  # without the model the entry reads no weight (n0_ledger_r5.py main: checkpoint_hash None)
    log('CHECK', tag, f'rc={k.returncode}', 'identity', g.get('identity_failed'), 'keys', g.get('keys_failed'), 'values', g.get('values_failed'), 'rows', g.get('rows'), 'of', g.get('expected_rows'), 'against the reference', None if DRY else g.get('gate'))
    if (k.returncode, g.get('identity_failed')) != want or g.get('keys_failed') or g.get('values_failed'): finish(40, tag)
    if not DRY and tag == f'B{n}': log('WHOLE_SHARDS_DONE')

runs = lambda g: {f'{g}{i}': str(W / f'runs/{g}{i}') for i in range(1, n + 1)}
spec = [dict(name='N2_06_s17', product='N2', orig=str(O17), formal=N2['seeds']['20261006']['formal'], s0=None, windows_file=str(full17), bad=BAD17, control=CTL17, whole=runs('A'), pair=runs('C17_'), anomalous=3),
        dict(name='N1_08_s18', product='N1', orig=str(O18), formal=None, s0=N1['seeds']['20261008']['s0_file'], windows_file=str(full18), bad=BAD18, control=CTL18, whole=runs('B'), pair=runs('C18_'), anomalous=12)]
if DRY:
    for s, t in zip(spec, ('A1', 'B1')): s.update(orig=str(W / f'runs/{t}'), bad=BAD18, control=CTL18, anomalous=None)
(W / 'spec.json').write_text(json.dumps(spec, indent=1))
k = subprocess.run(['nice', '-n', '10', C['python'], '-B', str(D / 'code/compare243.py'), str(W / 'spec.json'), str(W / 'compare.json')], capture_output=True, text=True, stdin=subprocess.DEVNULL, env=dict(env, CUDA_VISIBLE_DEVICES=''))
(W / 'compare.txt').write_text(k.stdout + k.stderr); log('COMPARE', f'rc={k.returncode}', (k.stdout + k.stderr).strip().splitlines()[-1][:300])
if k.returncode: finish(45)
bad = [str(p) for p, h in EXPECT.items() if sha(p) != h]
if bad: finish(46, f'digests differ at the end {bad}')
finish(0, f'ALL_END passes {len(jobs)}')
