"""Research 11, SUPP_KEYAN11_243_NDPNET_FOURWIN_20261219 (aab9520c): the passes of one shard on 243, one process at a time, no labels.
Four passes: the formal program twice (F1, F2), the zero-amplitude path twice (Z1, Z2), each a new process under strict243.py; then the comparison.
Interpreter, entry, weight, inputs, card and environment are those of the original jobs (run_exact.sh 1629b1b0, RUN_NDP06 4465f64c, configs N1 17e7cb30 and N2 90931def).
Writes only under its own folder; deletes nothing; signals only a pass it started itself (time limit). Each shard starts once: its folder must not exist.
Usage: python -B run4.py <own folder> s18 | s17        s17 also needs <own folder>/ALLOW_17.txt (the owner's word for the folder of the 06 weight)
End lines: JOB_END rc=0 | 25 an input differs | 26 s17 not allowed | 41 a pass ended otherwise | 43 time limit | 40 a check | 45 the comparison | 46 an original file changed | 91 STOP file"""
import hashlib, json, os, subprocess, sys, time
from pathlib import Path

D, SHARD = Path(sys.argv[1]).resolve(), sys.argv[2]
assert SHARD in ('s17', 's18') and D.name == 'k11_ndp_fourwin_20261219'
W = D / SHARD
M = Path('/mnt/disk1/thsxw')
J, E, S8, R = M / 'cl1180_ndpnet_n1zero243', M / 'ndpnet_densetnt_evalprep_20261203', M / 'ndpnet_densetnt_evalprep_20261203_s08_20261211', M / 'cl1167_ndpnet_repeat243/weights/20261006'
PYTHON, GPU, ZERO = str(E / 'venv/bin/python'), 'GPU-504f0769-b94e-4232-054b-4e32ae1ebbbb', J / 'code/n0_ledger_r5.py'
S = {'s17': dict(product='N2', seed=20261006, entry=E / 'entry/predict_ledger_243_ndpnet.py', weight=R / 'epoch32.ckpt', inputs=E / 'native_v1', formal=E / 'ledger_ndpnet_20261006', orig=J / 'runs/N2_20261006_s17_20261215T131210_a1', bad='f9ddd18263a72c3b', control='6e4a69d991da93d6', config=J / 'switch_n2_06/config_N2_06.json'),
     's18': dict(product='N1', seed=20261008, entry=E / 'entry/predict_ledger_243_ndpnet_s07_progress.py', weight=S8 / 'weights/epoch32.ckpt', inputs=S8 / 'native_v1', formal=S8 / 'ledger_ndpnet_20261008', orig=J / 'runs/N1_20261008_s18_20261214T134544_a1', bad='76f1bc45d2c38b32', control='c48b35425cee5aa6', config=J / 'code/config_N1_02.json')}[SHARD]
WINDOWS = '7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90'
EXPECT = {ZERO: 'f45a3def497181f2259ee707661d1ae6ce7912550c324bc628a3e19101a9636a', E / 'native_v1/windows.jsonl': WINDOWS, S['inputs'] / 'windows.jsonl': WINDOWS, E / 'entry/shared_actions.py': '36419fc0410243d129e1d4e4256e21ac088d70d78f62f9b28cf83f298ec7ab1a',
          E / 'entry/registered_pool.py': '220140f68e0d6c9dc9618ba8f63e5de3ba405df27945fce26118634e37b6a04a', E / 'entry/scenario_descriptor_set.pb': '3b305b7c8d28dfa5ee60618d7cd48c5c91aeb5c242f633ef50392776c5bf309a',
          **({S['entry']: '0c6702b56b373afb6a42fcba80d0589b51cd4a829e26aabb23ca614fcd6966d9', S['weight']: 'acf535295ab8535c826174e8bffb4393de57e02eaf60b7c045c273d4f0ef534b', R / 'training_config.json': '032e2341a893c93b01fc4a9d9ae27f2b614c8b9cd068fb02db32d40ba95ce69b',
              S['config']: '90931def7626e7acc7b8e16e4da51a538d27f113c6f231b22058b61ee76edc74', S['orig'] / 'N2_0.sqlite': '5e9ae8a6033981b8d09bd208f89da630c84b026f6ff323b367524667c038af5d', S['formal'] / 'receipt.json': 'c40360c86bda6c5d31efcc179f14af00b241176af9c2725c90bd0362ec265dd9'} if SHARD == 's17' else
             {S['entry']: 'c223049d6e3d4b65e7d7f80e6c7ef39296cc2f45853df21f36a3022c085cddf2', S['weight']: '91260117e385fa9890dec66427989df4972b29407c3b026cec5db7ed03477d17', S8 / 'weights/training_config.json': '49b45376ec0026359e0bd63fb6360fcb9f71e35be591551d0a577ec75cfb3e65',
              S['config']: '17e7cb3053b2e4925d9e23a62ebf91b623411d780c5392416ff40a55860ec457', S['orig'] / 'N1_0.sqlite': '5f6333356c0796c54e26d23c3e92555d9620f7e2888e6d5e46a962aa7f2fd2e9', S['formal'] / 'receipt.json': '3a19ff0f93e96840f3e074bbba69da40d1b88de57adfc728c8cfe50dca4d1dfb'})}


def log(*a): print(time.strftime('%Y-%m-%dT%H:%M:%S%z'), *a, flush=True)


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(8 << 20), b''): h.update(b)
    return h.hexdigest()


def tree():  # size and time of every original file under the folders read
    r = {}
    for root in (J, E, S8) + ((R,) if SHARD == 's17' else ()):
        for d, _, names in os.walk(root):
            for n in names: p = os.path.join(d, n); s = os.lstat(p); r[p] = (s.st_size, s.st_mtime_ns, s.st_mode)
    return r


def end(rc, text='', check_tree=True):
    if check_tree:
        now = tree(); c = sorted(p for p in set(before) | set(now) if before.get(p) != now.get(p)); log('ORIGINAL_FILES', len(before), 'CHANGED', len(c), c[:20]); rc = 46 if c and rc == 0 else rc
    log(f'JOB_END rc={rc}', text); sys.exit(rc)


def card():
    q = lambda *a: [x.strip() for x in subprocess.run(['nvidia-smi', '-i', GPU, *a, '--format=csv,noheader,nounits'], capture_output=True, text=True, timeout=60).stdout.splitlines() if x.strip()]
    try: return int(q('--query-gpu=memory.free')[0]), {int(x.split(',')[0]): int(x.split(',')[1]) for x in q('--query-compute-apps=pid,used_memory')}
    except (OSError, ValueError, IndexError, subprocess.TimeoutExpired): return -1, {}


if SHARD == 's17' and not (D / 'ALLOW_17.txt').is_file(): end(26, 'ALLOW_17.txt is not there', False)
for d in (W, W / 'runs', W / 'checks', W / 'tmp'): d.mkdir()
log('JOB_START', SHARD, 'pid', os.getpid(), *(f'{n} {sha(D / "code" / n)}' for n in ('run4.py', 'strict243.py', 'compare4.py')))
bad = [f'{p} {sha(p)}' for p, h in EXPECT.items() if sha(p) != h]
if bad: end(25, f'inputs differ {bad}', False)
C = json.loads(S['config'].read_text()); c = C['seeds'][str(S['seed'])]
if (C['python'], C['gpu'], C['inputs'], C['product'], c['weight'], c['formal'], C['device']) != (PYTHON, GPU, str(E / 'native_v1'), S['product'], str(S['weight']), str(S['formal']), 'cuda:0'): end(25, 'the config of the original zero-amplitude job says otherwise', False)
log('INPUTS_OK', len(EXPECT), 'files'); before = tree()
table = [json.loads(x)['window_id'] for x in (E / 'native_v1/windows.jsonl').read_text().splitlines()]; wins = [w for w in table if w in (S['bad'], S['control'])]; assert len(wins) == 2
(W / 'windows.txt').write_text('\n'.join(wins) + '\n')
weight_sha = EXPECT[S['weight']]
spec = dict(name=f"{S['product']}_{S['seed']}_{SHARD}", product=S['product'], seed=S['seed'], weight_sha256=weight_sha, bad=S['bad'], control=S['control'], formal=str(S['formal']), orig=str(S['orig']), entry_sha256=dict(F=EXPECT[S['entry']], Z=EXPECT[ZERO]),
            passes={t: str(W / 'runs' / t) for t in ('F1', 'F2', 'Z1', 'Z2')}, receipts={t: str(W / f'checks/{t}.strict.json') for t in ('F1', 'F2', 'Z1', 'Z2')}); (W / 'shard.json').write_text(json.dumps(spec, indent=1))
base = dict(os.environ, **C['env'], CUBLAS_WORKSPACE_CONFIG=':4096:8', CUDA_VISIBLE_DEVICES=GPU); base.update({k: str(W / 'tmp') for k in ('TMPDIR', 'XDG_CACHE_HOME', 'XDG_CONFIG_HOME', 'MPLCONFIGDIR', 'TORCH_HOME', 'CUDA_CACHE_PATH')})
if SHARD == 's17': base['K11_READ_EXTRA'] = str(R) + '/'
cpu = dict(base, CUDA_VISIBLE_DEVICES='')

for tag in ('F1', 'F2', 'Z1', 'Z2'):
    tries = 0
    while True:
        told = 0
        while True:
            if (D / 'STOP').exists(): end(91, 'STOP file')
            free, apps = card()
            if free >= C['need_mib']: break
            if time.time() - told >= 1800: log('WAIT card free', free, 'MiB, others', apps); told = time.time()
            time.sleep(C['poll_s'])
        name = tag + (f'_o{tries}' if tries else ''); out, receipt = W / 'runs' / name, W / f'checks/{name}.strict.json'; common = ['--model', 'ndpnet', '--seed', str(S['seed']), '--checkpoint', str(S['weight'])]
        if tag[0] == 'F': cmd = [str(W / 'windows.txt'), str(S['entry']), *common, '--inputs', str(S['inputs']), '--output', str(out), '--device', 'cuda:0']
        else: cmd = ['-', str(ZERO), *common, '--inputs', C['inputs'], '--output', str(out), '--arms', f"{S['product']}:0", '--keep-tail', '--windows', str(W / 'windows.txt'), '--device', C['device']]
        cmd = [PYTHON, '-B', str(D / 'code/strict243.py'), str(D), str(receipt), *cmd]; t0 = time.time(); f = (W / f'runs/{name}.log').open('x')
        p = subprocess.Popen(cmd, stdout=f, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, env=base, cwd=W / 'tmp'); log('PASS_START', name, 'pid', p.pid, 'card free', free, 'others', apps, 'load', os.getloadavg()[0], 'command', ' '.join(cmd))
        over, mine, others, looks = False, 0, {}, 0
        while p.poll() is None:
            if looks % 10 == 0:
                for q, m in card()[1].items():
                    if q == p.pid: mine = max(mine, m)
                    else: others[q] = max(m, others.get(q, 0))
            looks += 1
            if time.time() - t0 > C['limit_s'] and not over: over = True; log('TIME_LIMIT', name); p.terminate()
            time.sleep(1)
        text = (W / f'runs/{name}.log').read_text(errors='replace'); log('PASS_RC', name, f'rc={p.returncode}', 'seconds', round(time.time() - t0, 1), 'card MiB of this pass', mine, 'of others', others, '|', ' | '.join(x[:400] for x in text.splitlines() if x.startswith(('STRICT_', 'AUDIT'))))
        if over: end(43, name)
        if p.returncode == 0: break
        tries += 1
        if 'out of memory' not in text.lower() or tries > 3: end(41, name + ' ' + text[-1200:])
        log('CARD_MEMORY_RAN_OUT', name, 'the pass has no result and is run again after', C['oom_pause_s'], 's'); time.sleep(C['oom_pause_s'])
    if name != tag: spec['passes'][tag], spec['receipts'][tag] = str(out), str(receipt); (W / f'shard_{name}.json').write_text(json.dumps(spec, indent=1))
    here = W / (f'shard_{name}.json' if name != tag else 'shard.json')
    if name == tag and any(v != str(W / 'runs' / t) for t, v in spec['passes'].items()): here = W / f'shard_at_{tag}.json'; here.write_text(json.dumps(spec, indent=1))
    k = subprocess.run([PYTHON, '-B', str(D / 'code/compare4.py'), 'check', str(here), tag, str(W / f'checks/{tag}.json')], capture_output=True, text=True, stdin=subprocess.DEVNULL, env=cpu); log((k.stdout + k.stderr).strip()[-1500:])
    if k.returncode: end(40, tag)
k = subprocess.run([PYTHON, '-B', str(D / 'code/compare4.py'), 'compare', str(here), str(W / 'compare.json')], capture_output=True, text=True, stdin=subprocess.DEVNULL, env=cpu); (W / 'compare.txt').write_text(k.stdout + k.stderr); log('COMPARE', f'rc={k.returncode}', (k.stdout + k.stderr).strip().splitlines()[-1][:300])
if k.returncode: end(45)
bad = [str(p) for p, h in EXPECT.items() if sha(p) != h]
end(46 if bad else 0, f'digests differ at the end {bad}' if bad else 'ALL_END passes 4')
