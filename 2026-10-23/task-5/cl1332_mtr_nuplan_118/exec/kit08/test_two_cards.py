"""Two-card ledger program on the PC: whole supervise runs with the synthetic stand-in, card reading and identity rule with made-up values.
usage: python -B test_two_cards.py OUT_DIR(new)        CPU only; no server, no card"""
import copy
import hashlib
import importlib.util
import json
import os
import subprocess
import sys
import types
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

H = Path(__file__).resolve().parent
E829 = H.parents[2] / 'cl829_mtr_formal_training_entry/exec'
OUT = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(H))
from two_card_ledger import two_cards  # noqa: E402

SOURCE = E829 / 'cl1330_nuplan_pc_20261222/resource07/ledger_4090_s07_pc.py'
raw = SOURCE.read_bytes()
assert hashlib.sha256(raw).hexdigest() == '9a565d5a47d2df677bbb09a79443405e42882cbbb2b89d489573889ca4decd79'
sys.argv = ['x', str(OUT)]
sys.path.insert(0, str(E829 / 'eval_4090_production_20261212/tools'))
spec = importlib.util.spec_from_file_location('T', E829 / 'eval_4090_production_20261212/tools/test_ledger_4090_r2.py')
T = importlib.util.module_from_spec(spec)
spec.loader.exec_module(T)
G0, G1 = 'GPU-24d17003-cd42-7adc-fa80-2da689e6f151', 'GPU-911e7491-9515-5b40-860a-2a3e24c60be8'
OUT.mkdir(parents=True)
for d in ('spool', 'ledgers'):
    (OUT / d).mkdir()
P2, P1 = OUT / 'ledger_two.py', OUT / 'ledger_one.py'
P2.write_bytes(two_cards(raw.decode('utf-8')).encode('utf-8'))
P1.write_bytes(raw)
rows = []


def check(name, ok, seen=''):
    rows.append(bool(ok))
    print('PASS' if ok else 'FAIL', name, '' if ok else '| %s' % str(seen)[-1500:], flush=True)


def sup(prog, p, h, *more):
    q = subprocess.run([sys.executable, '-B', str(prog), 'supervise', '--job', str(p), '--job-sha256', h, '--gpu-increment-mib', '1'] + list(more), stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                       env=dict(os.environ, CUDA_VISIBLE_DEVICES=G1))
    r = [json.loads(x[7:]) for x in q.stdout.splitlines() if x.startswith('RESULT ')]
    return q.returncode, r[0] if r else {}, q.stdout


T.windows()
SECOND = dict(gpu_uuid=G0, formal_config='c0', formal_config_sha256='0' * 64, workers=2)
CERT = dict(packing='certificate', batch=1, workers=2, seed=20261007, gpu_uuid=G1)
led = lambda n: (OUT / 'ledgers' / n / 'LEDGER.jsonl').read_bytes()
jobs = {n: T.job(n, **dict(CERT, **kw))[:2] for n, kw in (('old', {}), ('one', {}), ('two', dict(second_card=SECOND)), ('two_off', dict(second_card=SECOND)), ('broken', dict(second_card=SECOND)), ('bad_field', dict(second_card=dict(SECOND, workers=0))),
                                                          ('same_card', dict(second_card=dict(SECOND, gpu_uuid=G1))))}
# a second-card worker that dies after its model is there: the program copy stops in that worker
crash = P2.read_text(encoding='utf-8').replace("    writer = Writer(job, job['out'],", "    if a.index >= 2:\n        raise RuntimeError('toy: second card full')\n    writer = Writer(job, job['out'],")
P3 = OUT / 'ledger_crash.py'
P3.write_bytes(crash.encode('utf-8'))
with ThreadPoolExecutor(4) as ex:
    f = {'old': ex.submit(sup, P1, *jobs['old']), 'one': ex.submit(sup, P2, *jobs['one']), 'two': ex.submit(sup, P2, *jobs['two'], '--second-increment-mib', '8192'), 'two_off': ex.submit(sup, P2, *jobs['two_off'], '--second-increment-mib', '0'),
         'broken': ex.submit(sup, P3, *jobs['broken'], '--second-increment-mib', '8192')}
    R = {k: v.result() for k, v in f.items()}
check('one card: same list bytes from the old and the new program', R['old'][0] == R['one'][0] == 0 and led('old') == led('one'), R['one'][2])
check('two cards: complete, same list bytes as one card, workers on both cards', R['two'][0] == 0 and led('two') == led('old') and R['two'][1]['worker_cards'] == {'00': G1, '01': G1, '02': G0, '03': G0} and sum(w['windows'] for w in R['two'][1]['workers']) == 4, R['two'][2])
check('second card switched off: runs on the first alone', R['two_off'][0] == 0 and set(R['two_off'][1]['worker_cards'].values()) == {G1} and led('two_off') == led('old'), R['two_off'][2])
check('a worker of the second card fails: exit 3, no list', R['broken'][0] == 3 and not (OUT / 'ledgers/broken/LEDGER.jsonl').exists(), R['broken'][2])
rc, r, o = sup(P2, *jobs['broken'], '--second-increment-mib', '0')
check('continued on one card: complete, same list bytes, finished windows kept', rc == 0 and led('broken') == led('old'), o)
for n in ('bad_field', 'same_card'):
    rc, r, o = sup(P2, *jobs[n], '--second-increment-mib', '8192')
    check('must fail: %s' % n, rc != 0 and 'REFUSED: second card' in o, o)

spec = importlib.util.spec_from_file_location('L2', P2)
L = importlib.util.module_from_spec(spec)
spec.loader.exec_module(L)
base = dict(seed=20261007, gpu_name='NVIDIA GeForce RTX 4090', gpu_uuid=G1, workers=8, mode='real', formal_config='c1', formal_config_sha256='1' * 64, second_card=dict(SECOND, workers=8))
free = {'0': 9000, '1': 9000}
L.subprocess = types.SimpleNamespace(run=lambda q, **k: types.SimpleNamespace(returncode=0, stdout='%s, %s, NVIDIA GeForce RTX 4090, %d\n' % (('0' if q[2] == G0 else '1'), q[2], free['0' if q[2] == G0 else '1'])))
one, two = L.job_on(base, 7), L.job_on(base, 8)
check('worker 7 is on GPU1, worker 8 on GPU0 with its own config', one['gpu_uuid'] == G1 and two['gpu_uuid'] == G0 and two['formal_config'] == 'c0' and one['formal_config'] == 'c1')
check('enough memory on both cards', L.card_free(one, 8192)[0] and L.card_free(two, 8192)[0])
free['0'] = 8191
check('must fail: one MiB too few on GPU0, GPU1 not touched by it', not L.card_free(two, 8192)[0] and L.card_free(one, 8192)[0])
check('must fail: a card outside 118, another seed', not L.card_free(dict(one, gpu_uuid='GPU-x'), 1)[0] and not L.card_free(dict(one, seed=20261006), 1)[0])


def ready(i, **kw):
    j = L.job_on(base, i)
    r = {'index': i, 'flags': {'cudnn': True}, 'identity': dict(checkpoint_sha256='c', config_sha256='m', formal_config=j['formal_config'], formal_config_sha256=j['formal_config_sha256'], required_process_env={'CUDA_VISIBLE_DEVICES': j['gpu_uuid'], 'PYTHONHASHSEED': '20261007'})}
    r = copy.deepcopy(r)
    for k, v in kw.items():
        (r if k == 'flags' else r['identity'])[k] = v
    return r


all_ = [ready(i) for i in (0, 7, 8, 15)]
check('workers of both cards hold one model', L.same_model(all_, base))
for name, r in (('another checkpoint', ready(8, checkpoint_sha256='d')), ('another model config', ready(8, config_sha256='n')), ('other flags', ready(8, flags={'cudnn': False})), ('the config of the other card', ready(8, formal_config_sha256='1' * 64)),
                ('the environment of the other card', ready(8, required_process_env={'CUDA_VISIBLE_DEVICES': G1, 'PYTHONHASHSEED': '20261007'})), ('another hash seed', ready(8, required_process_env={'CUDA_VISIBLE_DEVICES': G0, 'PYTHONHASHSEED': '1'}))):
    check('must fail: %s' % name, not L.same_model(all_[:2] + [r], base))
print('ALL_HOLD' if all(rows) else 'NOT_ALL', '%d of %d' % (sum(rows), len(rows)), 'program', hashlib.sha256(P2.read_bytes()).hexdigest())
