"""r3 (noise release 83d99431): every ledger with an amplitude needs both zero gates, N2 too.  r2 (release 5f4bbc7c): the formal and the certificate ledger are run by the released chain_prod.sh on GPU1; this queue waits for their exit codes.  Jobs and queue of seed 06 for both cards of 118.  usage: python -B make_queue_s06.py        (refuses to overwrite)
Job files: the six noise ledgers for either card are made from the accepted check job of that card, changing only the fields listed in CHANGED.  The variants of one ledger share its output folder; one lane claims it, so one variant runs."""
import hashlib
import json
import shutil
import sys
from pathlib import Path

H = Path(__file__).resolve().parent
PD, NO = H.parent, H.parent.parent / 'mtr_noise_20261212'  # noqa
sys.path.insert(0, str(H / 'noise'))
import ledger_4090_r3 as L  # noqa: E402
import noise_rows  # noqa: E402

P = '/home/thsxw/mtr_eval_118_20261212/prod_r1'
E = '/home/thsxw/mtr_eval_118_20261212'
Q = P + '/chain_r3'
LAB = '/home/thsxw/labdrive_home/mtr_formal/nuplan'
PY = '/home/thsxw/cl820/cl823/venv/bin/python'
DENSE = '/home/thsxw/ndpnet_densetnt_dense_linux_20261202/formal_20261008_gpu0/formal_20261008.complete.json'
LIST = H.parent.parent / 'mtr_dev_input_20261212/runs/from_241_all_01/all_01/WINDOWS.jsonl'
CHANGED = {'name', 'purpose', 'selection', 'out', 'ctl', 'spool', 'release', 'status_s'}
sha = lambda b: hashlib.sha256(b).hexdigest()

jobs = H / 'jobs'
jobs.mkdir()
checks = {c: {k: json.loads((PD / ('jobs/checks_%s/%s_%s_off_s06.json' % (c, c, k))).read_bytes()) for k in ('formal', 'cert')} for c in ('gpu0', 'gpu1')}
for k in ('formal', 'cert'):
    a, b = checks['gpu0'][k], checks['gpu1'][k]
    if {x for x in a if a[x] != b[x]} != {'name', 'ctl', 'out', 'spool', 'gpu_uuid', 'formal_config', 'formal_config_sha256'}:
        sys.exit('the check jobs of the two cards differ in another field')
raw = LIST.read_bytes()
base = checks['gpu1']['formal']
if sha(raw) != base['windows_jsonl_sha256']:
    sys.exit('window list')
windows = [json.loads(x) for x in raw.decode('utf-8').splitlines()]


def expected(method=None):
    n = [noise_rows.n_rows(method, r['n_slots'] - 1, r['n_candidates']) if method else 1 + (r['n_slots'] - 1) * (1 + r['n_candidates']) for r in windows]
    return sum(1 for x in n if x), sum(n)


def write(file, j):
    b = (json.dumps(j, indent=1, sort_keys=True) + '\n').encode()
    (jobs / file).write_bytes(b)
    return b


def variant(file, j, data, program, needs):
    return {'job': '%s/jobs/%s' % (Q, file), 'job_sha256': sha(data), 'job_core_sha256': L.core_sha(j), 'program': program, 'release': j.get('release') or '%s/release/%s' % (P, file), 'needs': needs}


R2, R3 = P + '/tools/ledger_4090_r2.py', Q + '/noise/ledger_4090_r3.py'
tasks, outs = [], {}

# ---- the two released ledgers (external) and K4


def ledger(task, out, variants):
    tasks.append({'name': task, 'kind': 'ledger', 'on': variants})
    outs[task] = (out, [v['job_sha256'] for v in variants.values()])


for task, file in (('formal_s06', 'prod_formal_s06'), ('certificate_s06', 'prod_certificate_s06')):
    data = (PD / 'jobs/prod_s06_gpu1' / (file + '.json')).read_bytes()
    tasks.append({'name': task, 'kind': 'external', 'on': {}, 'exit_code_file': '%s/log/prod_s06_gpu1/%s.rc' % (P, file)})
    outs[task] = (json.loads(data)['out'], [sha(data)])
tasks.append({'name': 'k4_two_cards', 'kind': 'checks', 'on': {'gpu0': {'needs': [], 'after_receipt': {'path': DENSE, 'fields': {'exit_code': 0, 'epoch': 30, 'adam_max_step': 727320}},
              'cmd': ['bash', P + '/tools/chain_checks.sh', 'checks_gpu0'], 'comparisons': ['%s/log/checks_gpu0/cmp/%s.json' % (P, k) for k in ('K4f', 'K4c')], 'actions': 18832}}})

# ---- noise: registered zero-amplitude gates first, then 0.1 m (N2, N1, N1b) and N2 at 0.01 m
for task, method, a, zero, needs in (('noise_n2_zero', 'N2', 0, True, ['readback_formal_s06']), ('noise_n1_zero', 'N1', 0, True, ['readback_formal_s06']), ('noise_n2_01m', 'N2', 1, False, ['gate_v', 'gate_r']),
                                     ('noise_n1_01m', 'N1', 0, False, ['gate_v', 'gate_r']), ('noise_n1b_01m', 'N1b', 0, False, ['gate_v', 'gate_r']), ('noise_n2_001m', 'N2', 0, False, ['gate_v', 'gate_r'])):
    amp = noise_rows.kernels(())['AMPS'][method][a]
    if not zero and amp != {'01m': 0.1, '001m': 0.01}[task.split('_')[-1]]:
        sys.exit('amplitude')
    on = {}
    for card in ('gpu1', 'gpu0'):
        name, file = 'prod_%s_s06' % task, 'prod_%s_s06_%s.json' % (task, card)
        j = dict(checks[card]['formal'], kind='noise', method=method, amplitude_index=a, zero=zero, name=name, purpose='check' if zero else 'production', selection='all', status_s=300,
                 out='%s/noise_4090_20261212/%s' % (LAB, name), ctl='%s/ctl/%s' % (P, name), spool='%s/spool/%s' % (P, name), release='%s/release/%s' % (P, file))
        if {k for k in j if checks[card]['formal'].get(k) != j[k]} - CHANGED != {'kind', 'method', 'amplitude_index', 'zero'}:
            sys.exit('a noise job differs in another field')
        on[card] = variant(file, j, write(file, j), R3, needs + (['k4_two_cards'] if card == 'gpu0' else ['certificate_s06']))
    ledger(task, j['out'], on)

# ---- CPU: full read-back of every ledger, and the two gates
cpu = [PY, '-B']
lab_list = LAB + '/dev_input_20261212/WINDOWS.jsonl'
method = {'noise_n2_zero': 'N2', 'noise_n1_zero': 'N1', 'noise_n2_01m': 'N2', 'noise_n1_01m': 'N1', 'noise_n1b_01m': 'N1b', 'noise_n2_001m': 'N2'}


def command(name, needs, cmd):
    tasks.append({'name': name, 'kind': 'command', 'on': {'cpu': {'needs': needs, 'cmd': cpu + cmd}}})


def readback(t):
    w, n = expected(method.get(t))
    command('readback_' + t, [t], [Q + '/tools/readback_ledger.py', outs[t][0], ','.join(outs[t][1]), lab_list, sha(raw), str(w), str(n), '%s/state/READBACK_%s.json' % (Q, t)])


def gate(letter, t):
    w, n = expected(method[t])
    command('gate_' + letter.lower(), [t, 'readback_formal_s06'], [Q + '/tools/judge_noise_prod.py', letter, outs['formal_s06'][0], outs[t][0], str(w), str(n), '%s/state/GATE_%s.json' % (Q, letter)])


readback('formal_s06')
gate('V', 'noise_n2_zero')
gate('R', 'noise_n1_zero')
for t in list(outs)[1:]:
    readback(t)

files = {P + '/tools/' + n: sha((PD / 'tools' / n).read_bytes()) for n in ('ledger_4090_r2.py', 'compare_ledgers.py', 'chain_checks.sh')}
files.update({'%s/jobs/checks_gpu0/%s' % (P, p.name): sha(p.read_bytes()) for p in sorted((PD / 'jobs/checks_gpu0').iterdir())})
files.update({checks[c]['formal']['formal_config']: checks[c]['formal']['formal_config_sha256'] for c in ('gpu0', 'gpu1')})
for d in ('tools', 'noise', 'jobs'):
    files.update({'%s/%s/%s' % (Q, d, p.name): sha(p.read_bytes()) for p in sorted((H / d).iterdir()) if p.is_file() and not p.name.startswith('test_')})
env = dict(CUBLAS_WORKSPACE_CONFIG=':4096:8', CUDA_DEVICE_ORDER='PCI_BUS_ID', PYTHONHASHSEED='20261006', PYTORCH_CUDA_ALLOC_CONF='expandable_segments:True', HOME=E + '/home', TMPDIR=E + '/tmp',
           XDG_CACHE_HOME=E + '/cache', MPLCONFIGDIR=E + '/cache', TORCH_HOME=E + '/cache', OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1', WANDB_MODE='disabled', PYTHONDONTWRITEBYTECODE='1')
queue = {'schema': 'cl829-mtr-118-queue-v1', 'seed': 20261006, 'cwd': P, 'state': Q + '/state', 'python': [PY], 'nvidia_smi': ['nvidia-smi'], 'cards': {c: checks[c]['formal']['gpu_uuid'] for c in ('gpu0', 'gpu1')},
         'poll_s': 60, 'card_gap_s': 60, 'heartbeat_s': 1800, 'waits_max': 720, 'env': env, 'files': files, 'tasks': tasks}
b = (json.dumps(queue, indent=1, sort_keys=True) + '\n').encode()
(H / 'QUEUE_S06.json').write_bytes(b)
print('QUEUE', sha(b))
for t in tasks:
    print('TASK', t['name'], t['kind'], {c: x['needs'] for c, x in t['on'].items()})
for f in sorted(jobs.iterdir()):
    print('JOB', sha(f.read_bytes()), f.name)
print('COUNTS', {m or 'ledger': expected(m) for m in (None, 'N1', 'N1b', 'N2')})
shutil.rmtree(H / '__pycache__', ignore_errors=True)
