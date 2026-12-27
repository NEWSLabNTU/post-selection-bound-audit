# -*- coding: utf-8 -*-
"""Research 11, SUPP_KEYAN11_243_NDPNET_TABLES2_20261220 (6f176f41) section 3: the ten other trigger windows of N2 06 on 243, one process at a time, no labels.
Four passes, each a new process under strict243.py and each holding the ten windows: the formal program twice (F1, F2), the zero-amplitude path twice (Z1, Z2); then the comparison. The driver is run4.py of the four-window check with its shard 17 settings; what differs is the window list, the original run folders and the folder names.
Writes only under its own folder; deletes nothing; signals only a pass it started itself (time limit). Starts once: the folder s3 must not exist.
Usage: python -B run10.py <own folder>
End lines: JOB_END rc=0 | 25 an input differs | 26 no go file | 41 a pass ended otherwise | 43 time limit | 40 a check | 45 the comparison | 46 an original file changed | 91 STOP file"""
import hashlib, json, os, subprocess, sys, time
from pathlib import Path
import compare10

D = Path(sys.argv[1]).resolve(); assert D.name == 'k11_ndp_tables2_20261220'
W, CODE, M = D / 's3', D / 'code3', Path('/mnt/disk1/thsxw'); J, E, S8, R, F4 = M / 'cl1180_ndpnet_n1zero243', M / 'ndpnet_densetnt_evalprep_20261203', M / 'ndpnet_densetnt_evalprep_20261203_s08_20261211', M / 'cl1167_ndpnet_repeat243/weights/20261006', M / 'k11_ndp_fourwin_20261219'
PYTHON, GPU, ZERO = str(E / 'venv/bin/python'), 'GPU-504f0769-b94e-4232-054b-4e32ae1ebbbb', J / 'code/n0_ledger_r5.py'
ENTRY, WEIGHT, INPUTS, FORMAL, CONFIG = E / 'entry/predict_ledger_243_ndpnet.py', R / 'epoch32.ckpt', E / 'native_v1', E / 'ledger_ndpnet_20261006', J / 'switch_n2_06/config_N2_06.json'
EXPECT = {ZERO: 'f45a3def497181f2259ee707661d1ae6ce7912550c324bc628a3e19101a9636a', INPUTS / 'windows.jsonl': '7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90', E / 'entry/shared_actions.py': '36419fc0410243d129e1d4e4256e21ac088d70d78f62f9b28cf83f298ec7ab1a', E / 'entry/registered_pool.py': '220140f68e0d6c9dc9618ba8f63e5de3ba405df27945fce26118634e37b6a04a',
          E / 'entry/scenario_descriptor_set.pb': '3b305b7c8d28dfa5ee60618d7cd48c5c91aeb5c242f633ef50392776c5bf309a', ENTRY: '0c6702b56b373afb6a42fcba80d0589b51cd4a829e26aabb23ca614fcd6966d9', WEIGHT: 'acf535295ab8535c826174e8bffb4393de57e02eaf60b7c045c273d4f0ef534b', R / 'training_config.json': '032e2341a893c93b01fc4a9d9ae27f2b614c8b9cd068fb02db32d40ba95ce69b',
          CONFIG: '90931def7626e7acc7b8e16e4da51a538d27f113c6f231b22058b61ee76edc74', FORMAL / 'receipt.json': 'c40360c86bda6c5d31efcc179f14af00b241176af9c2725c90bd0362ec265dd9', CODE / 'strict243.py': '99db59599ee98926e460426ee010985870e96d5ae628cfd5b5af2346cc68d0d8', CODE / 'compare4.py': '01ca091407048e5e9c91232bfef41623e178617affbfc767dfb1536ea5c9bf46'}


def log(*a): print(time.strftime('%Y-%m-%dT%H:%M:%S%z'), *a, flush=True)


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(8 << 20), b''): h.update(b)
    return h.hexdigest()


def tree():  # size and time of every original file under the folders read
    r = {}
    for root in (J, E, S8, R, F4):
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


if not (D / 'GO_S3.txt').is_file(): end(26, 'GO_S3.txt is not there: section 3 waits for the close of HP07-a05 and the start of K6 a03', False)
for d in (W, W / 'runs', W / 'checks', W / 'tmp'): d.mkdir()
log('JOB_START s3 pid', os.getpid(), *(f'{n} {sha(CODE / n)}' for n in ('run10.py', 'strict243.py', 'compare4.py', 'compare10.py')))
bad = [f'{p} {sha(p)}' for p, h in EXPECT.items() if sha(p) != h]
if bad: end(25, f'inputs differ {bad}', False)
spec = compare10.ten(); fault = compare10.list_fault([x['window'] for x in spec['windows']]); bad = [x['shard'] for x in spec['windows'] if sha(Path(x['orig']) / 'N2_0.sqlite') != x['orig_file_sha256']]
if fault or bad or spec['weight_sha256'] != EXPECT[WEIGHT] or spec['entry_sha256'] != dict(F=EXPECT[ENTRY], Z=EXPECT[ZERO]) or spec['formal'] != str(FORMAL): end(25, f'{fault} {bad} or the weight and entries are not those of shard 17', False)
C = json.loads(CONFIG.read_text()); c = C['seeds']['20261006']
if (C['python'], C['gpu'], C['inputs'], C['product'], c['weight'], c['formal'], C['device']) != (PYTHON, GPU, str(INPUTS), 'N2', str(WEIGHT), str(FORMAL), 'cuda:0'): end(25, 'the config of the original zero-amplitude job says otherwise', False)
table = [json.loads(x)['window_id'] for x in (INPUTS / 'windows.jsonl').read_text().splitlines()]; ten = {x['window'] for x in spec['windows']}; wins = [w for w in table if w in ten]; assert len(wins) == len(ten) == 10
(W / 'windows.txt').write_text('\n'.join(wins) + '\n'); spec.update(passes={t: str(W / 'runs' / t) for t in compare10.TAGS}, receipts={t: str(W / f'checks/{t}.strict.json') for t in compare10.TAGS}); here = W / 'spec.json'; here.write_text(json.dumps(spec, indent=1))
log('INPUTS_OK', len(EXPECT), 'files', len({x['orig'] for x in spec['windows']}), 'original run folders; windows from the stored field', ' '.join(wins)); before = tree()
base = dict(os.environ, **C['env'], CUBLAS_WORKSPACE_CONFIG=':4096:8', CUDA_VISIBLE_DEVICES=GPU, K11_READ_EXTRA=str(R) + '/'); base.update({k: str(W / 'tmp') for k in ('TMPDIR', 'XDG_CACHE_HOME', 'XDG_CONFIG_HOME', 'MPLCONFIGDIR', 'TORCH_HOME', 'CUDA_CACHE_PATH')}); cpu = dict(base, CUDA_VISIBLE_DEVICES='')

for tag in compare10.TAGS:
    tries = 0
    while True:
        told = 0
        while True:
            if (D / 'STOP').exists(): end(91, 'STOP file')
            free, apps = card()
            if free >= C['need_mib']: break
            if time.time() - told >= 1800: log('WAIT card free', free, 'MiB, others', apps); told = time.time()
            time.sleep(C['poll_s'])
        name = tag + (f'_o{tries}' if tries else ''); out, receipt = W / 'runs' / name, W / f'checks/{name}.strict.json'; common = ['--model', 'ndpnet', '--seed', '20261006', '--checkpoint', str(WEIGHT)]
        if tag[0] == 'F': cmd = [str(W / 'windows.txt'), str(ENTRY), *common, '--inputs', str(INPUTS), '--output', str(out), '--device', 'cuda:0']
        else: cmd = ['-', str(ZERO), *common, '--inputs', C['inputs'], '--output', str(out), '--arms', 'N2:0', '--keep-tail', '--windows', str(W / 'windows.txt'), '--device', C['device']]
        cmd = [PYTHON, '-B', str(CODE / 'strict243.py'), str(D), str(receipt), *cmd]; t0 = time.time(); f = (W / f'runs/{name}.log').open('x')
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
    if name != tag: spec['passes'][tag], spec['receipts'][tag] = str(out), str(receipt); here = W / f'spec_{name}.json'; here.write_text(json.dumps(spec, indent=1))
    k = subprocess.run([PYTHON, '-B', str(CODE / 'compare10.py'), 'check', str(here), tag, str(W / f'checks/{tag}.json')], capture_output=True, text=True, stdin=subprocess.DEVNULL, env=cpu); log((k.stdout + k.stderr).strip()[-2500:])
    if k.returncode: end(40, tag)
k = subprocess.run([PYTHON, '-B', str(CODE / 'compare10.py'), 'compare', str(here), str(W / 'compare.json')], capture_output=True, text=True, stdin=subprocess.DEVNULL, env=cpu); (W / 'compare.txt').write_text(k.stdout + k.stderr); log('COMPARE', f'rc={k.returncode}', (k.stdout + k.stderr).strip().splitlines()[-1][:300])
if k.returncode: end(45)
bad = [str(p) for p, h in EXPECT.items() if sha(p) != h]
end(46 if bad else 0, f'digests differ at the end {bad}' if bad else 'ALL_END passes 4')
