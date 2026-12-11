"""CL v0.98 T-pack fixture tests: the real remote script and the real local judge, on a synthetic tree, with a small scripted stand-in for the entry and the comparison step, and a stand-in ledger socket.  What this shows is the group's order and stop rules, its config rule and its writes.
It says nothing about the entry on real Lightning or a GPU; rev7/tests walk the entry itself on stand-ins, and only the server can say the rest.  No network, no server path.  Run on Linux (WSL) inside the private tmpfs:  tests/wsl_private_tmpfs.sh python3 -B -I tests/test_remote_tpack.py <out-json> [group ...]"""
import json
import os
import pickle
import shutil
import socket
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path

HERE = Path(os.environ.get('CL98_TPACK_UNDER_TEST') or Path(__file__).resolve().parent.parent)
REAL = Path(__file__).resolve().parent.parent
T5 = REAL.parent.parent
BASE = T5 / 'cl98_server_test_d0_tools' / 'tpack_r3'  # unchanged files: the template and the five entries
sys.path.insert(0, str(HERE))
sys.path.insert(1, str(T5 / 'cl98_server_test_d0_tools'))
sys.dont_write_bytecode = True
import runner_common_cl98 as C  # noqa: E402
import run_tpack as R  # noqa: E402

C.T5 = T5
CHECKS = []
TEMPLATE = json.loads((BASE / 'rev7' / 'RUN_CONFIG_TEMPLATE_v2.json').read_bytes().decode('utf-8'))
T1_CONFIG = json.loads((T5 / R.T1R2 / 'files' / 't1_config.json').read_bytes().decode('utf-8'))
ENTRIES = json.loads((BASE / 'APPROVED_ENVIRONMENT_EXCEPTIONS.json').read_bytes().decode('utf-8'))
LAUNCHER = r'''
import json, os, sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent.parent
def arg(name):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else None
doc = json.loads(Path(arg('--config')).read_text())
f = {k: v['value'] for k, v in doc['fields'].items()}
run = f['run_identity']
scenario = json.loads((PROJECT / 'scenario.json').read_text())
with open(PROJECT / 'calls.jsonl', 'a') as fh:
    fh.write(json.dumps({'run': run, 'argv': sys.argv[1:], 'env': {k: os.environ.get(k) for k in f['required_process_env']}, 'stdin': os.readlink('/proc/self/fd/0'), 'own_session': os.getsid(0) == os.getpid()}) + '\n')
out = Path(f['output_dir'])
if arg('--resume-sha256'):
    parent = f['parent_roots'][0]
    rows = [json.loads(l) for l in (Path(parent['path']) / 'RUN_LINEAGE.jsonl').read_text().splitlines()]
    match = [r for r in rows if r.get('checkpoint_sha256') == arg('--resume-sha256') and r.get('run_id') == arg('--resume-run-id') and r.get('checkpoint_path') == arg('--resume-checkpoint')]
    key = 'refusal_' + ('sha' if arg('--resume-sha256') == '0' * 64 else 'other')
    if not match and not scenario.get('accept_bad_resume'):
        code = scenario.get('refusal_rc', 4)
        print(json.dumps({'refused': 'not registered', 'exit_code': code}))
        sys.exit(code)
    if scenario.get('touch_parent') == run:
        with open(Path(parent['path']) / 'RUN_LINEAGE.jsonl', 'a') as fh:
            fh.write('{"kind": "x"}\n')
action = scenario.get(run) or {}
if action.get('sleep'):
    time.sleep(action['sleep'])
if action.get('rc'):
    print(json.dumps({'status': 'not_continuable', 'not_continuable': True, 'exit_code': action['rc'], 'environment': {'raw_issues': [{'kind': 'new'}], 'unmatched': [{'kind': 'new'}]}}))
    sys.exit(action['rc'])
if action.get('no_report'):
    sys.exit(0)
out.mkdir()
rid = 'r' + run
rd = out / 'runs' / rid
rd.mkdir(parents=True)
(out / 'reservation.json').write_text('{}')
entries = f['approved_environment_exceptions']
env_row = {'matched': entries, 'unmatched': action.get('unmatched') or [], 'unused_approved_entries': action.get('unused') or [], 'raw_issues': entries}
if action.get('fewer_matched'):
    env_row['matched'] = entries[1:]
if not action.get('no_record_env'):
    (rd / 'run_record.json').write_text(json.dumps({'run': run, 'import_report': {'environment': env_row}}))
else:
    (rd / 'run_record.json').write_text(json.dumps({'run': run}))
(rd / 'step_log_rank0.jsonl').write_text('{"epoch": 1}\n')
if run == 't2-trainer' and action.get('other_events_only'):
    (rd / 'run_events.jsonl').write_text('{"kind": "seeded"}\n')
elif run == 't2-trainer' and not action.get('no_optimizer_check'):
    good = {'kind': 'optimizer_construction_check', 'problems': [], 'scheduler_type': 'torch.optim.lr_scheduler.MultiStepLR', 'scheduler_bound_to_optimizer': True, 'optimizer_state_entries': 0}
    (rd / 'run_events.jsonl').write_text(json.dumps(dict(good, **action.get('optimizer', {}))) + '\n')
count = action.get('manifest_rows', len((HERE / 'frozen/frozen_h_manifest.jsonl').read_text().splitlines()))
(rd / 'sample_manifest.jsonl').write_text(''.join(json.dumps({'record_key': 'key-%d' % i}) + '\n' for i in range(count)))
lines = []
for e in range(1, f['segment']['max_epochs'] + 1):
    p = out / ('ckpt-%d.ckpt' % e)
    p.write_bytes(b'ckpt-%d' % e)
    import hashlib
    lines.append(json.dumps({'kind': 'checkpoint_complete', 'epoch': e, 'checkpoint_path': str(p), 'checkpoint_sha256': hashlib.sha256(p.read_bytes()).hexdigest(), 'run_id': rid, 'root_id': run}))
(out / 'RUN_LINEAGE.jsonl').write_text('\n'.join(lines) + '\n')
print(json.dumps({'status': 'finished', 'run_id': rid, 'root_id': run, 'run_dir': str(rd), 'lineage': str(out / 'RUN_LINEAGE.jsonl')}))
'''
COMPARE = r'''
import json, sys
from pathlib import Path
PROJECT = Path(__file__).resolve().parent.parent.parent
scenario = json.loads((PROJECT / 'scenario.json').read_text())
spec = json.loads(sys.argv[sys.argv.index('--spec') + 1])
with open(PROJECT / 'compares.jsonl', 'a') as fh:
    fh.write(json.dumps(spec) + '\n')
d = [{'path': 'x'}] if scenario.get('compare_differs') else []
print(json.dumps({'differences': d, 'conclusion': 'c'}))
sys.exit(1 if d and not scenario.get('compare_rc_zero') else 0)
'''


# The nvidia-smi form below is written from memory and from the D0 reading: --query-gpu and these fields have never run on the server.
FAKE_SMI = r'''#!/usr/bin/python3
import json, os, sys
from pathlib import Path
PROJECT = Path(os.path.realpath(__file__)).parent.parent / 'proj'
gpu = json.loads((PROJECT / 'scenario.json').read_text()).get('gpu') or {}
count = PROJECT / 'gpu_card_queries'
query = sys.argv[1] if len(sys.argv) > 1 else ''
if not query.startswith('--query-gpu=index') and not query.startswith('--query-compute-apps=gpu_uuid'):
    print('table or old form')
    sys.exit(0)
if query.startswith('--query-gpu'):
    count.write_text(str(int(count.read_text()) + 1 if count.exists() else 1))
if int(count.read_text()) < gpu.get('from', 1):
    gpu = {}
if query.startswith('--query-gpu'):
    if gpu.get('cards_rc'):
        sys.stderr.write('card query failed\n')
        sys.exit(gpu['cards_rc'])
    for line in gpu.get('cards', ['0, GPU-aaa, 00000000:01:00.0, NVIDIA GeForce RTX 5090, 200, 32607']):
        print(line)
else:
    if gpu.get('apps_rc'):
        sys.stderr.write('process query failed\n')
        sys.exit(gpu['apps_rc'])
    for line in gpu.get('apps', []):
        print(line)
'''

# The form these two files are expected to have, written from memory for the fixture: the real bytes are read on the server for the first time.
PL_CPU = '''from lightning_fabric.accelerators.cpu import _parse_cpu_cores
class CPUAccelerator:
    @staticmethod
    def parse_devices(devices):
        """Accelerator device parsing logic."""
        return _parse_cpu_cores(devices)
'''
FABRIC_CPU = '''def _parse_cpu_cores(cpu_cores):
    """Parses the cpu_cores given."""
    if isinstance(cpu_cores, str) and cpu_cores.strip().isdigit():
        cpu_cores = int(cpu_cores)
    if not isinstance(cpu_cores, int) or cpu_cores <= 0:
        raise TypeError("`devices` selected with `CPUAccelerator` should be an int > 0.")
    return cpu_cores
'''


def check(name, ok, detail=None):
    CHECKS.append({'check': name, 'ok': bool(ok), 'detail': None if ok else repr(detail)[:1500]})


class Thing:
    pass


class Fx:
    def __init__(self, base):
        self.base = Path(base)
        P = str(self.base / 'proj')
        venv = self.base / 'proj/env/venv'
        (venv / 'bin').mkdir(parents=True)
        (venv / 'pyvenv.cfg').write_text('home = /usr/bin\ninclude-system-site-packages = false\n')
        (venv / 'bin' / 'python').symlink_to('/usr/bin/python3')
        self.purelib = self.base / 'proj/env/purelib'
        (self.purelib / 'pytorch_lightning/accelerators').mkdir(parents=True)
        (self.purelib / 'lightning_fabric/accelerators').mkdir(parents=True)
        (self.purelib / 'pytorch_lightning/accelerators/cpu.py').write_text(PL_CPU)
        (self.purelib / 'lightning_fabric/accelerators/cpu.py').write_text(FABRIC_CPU)
        for d in ('code', 'runtime', 'data/h5/root7', 'ur/unitraj/configs/method'):
            (self.base / 'proj' / d).mkdir(parents=True)
        self.paths = {'project_root': P, 'interpreter': str(venv / 'bin/python'), 'purelib': str(self.purelib), 'unitraj_root': P + '/ur', 'deploy_dir': P + '/code/tpack', 'write_domain': P + '/runtime/tp', 'socket': P + '/runtime/s.sock', 'cache_path': P + '/data'}
        self.root = dict(R.ROOT, h5_dir=P + '/data/h5/root7', h_count=12, basis={'path': P + '/data/h5/root7/gate_report.json', 'sha256': 'b' * 64})
        self.write_file_list(12)
        self.src = self.base / 'src'
        self.src.mkdir()
        (self.src / 'entry_launcher.py').write_text(LAUNCHER)
        (self.src / 'train_entry.py').write_text('# stand-in\n')
        (self.src / 'tpack_compare.py').write_text(COMPARE)
        self.account, self.host = __import__('pwd').getpwuid(os.getuid()).pw_name, socket.gethostname()
        (self.base / 'bin').mkdir()
        (self.base / 'bin/nvidia-smi').write_text(FAKE_SMI)
        (self.base / 'bin/nvidia-smi').chmod(0o755)
        (self.base / 'bin/date').symlink_to(shutil.which('date'))
        self.proc = self.base / 'fakeproc'
        self.proc.mkdir()
        self.scenario({})
        self.status = {'stages': {R.STAGE: {'cap_bytes': R.STAGE_CAP, 'fixed_overhead_bytes': 0, 'committed_bytes': 0, 'reserved_bytes': 0}}, 'reservations': [{'task_id': R.ROOT['acceptance_task_id'], 'state': 'COMMITTED'}, {'task_id': 'old', 'state': 'HELD'}]}
        self.server = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        self.server.bind(self.paths['socket'])
        self.server.listen(8)
        self.requests = []
        threading.Thread(target=self.serve, daemon=True).start()

    def serve(self):
        while True:
            try:
                conn, _ = self.server.accept()
            except OSError:
                return
            line = conn.makefile('rb').readline()
            self.requests.append(line)
            conn.sendall((json.dumps({'ok': True, 'result': self.status}) + '\n').encode())
            conn.close()

    def write_file_list(self, count, key='train-s02-batch-0007_sample-0-%d-0'):
        table = {key % i: {'kalman_difficulty': Thing(), 'h5_path': 'x'} for i in range(count)}
        (self.base / 'proj/data/h5/root7/file_list.pkl').write_bytes(pickle.dumps(table))

    def scenario(self, value):
        (self.base / 'proj/scenario.json').write_text(json.dumps(value))

    def owner(self, pid, *uids):
        (self.proc / str(pid)).mkdir()
        (self.proc / str(pid) / 'status').write_text('Name:\tp\nPid:\t%d\n' % pid + ('Uid:\t%d\t%d\t%d\t%d\n' % uids if uids else ''))

    def payload(self, **over):
        kw = dict(account=self.account, hostname=self.host, root=self.root, wait=(30, 30, 0.02), gpu_target=dict(R.GPU_TARGET, proc_root=str(self.proc)))
        kw.update(over)
        return R.make_payload(self.paths, TEMPLATE, T1_CONFIG, ENTRIES, self.src, 'f' * 64, **kw)

    def calls(self):
        p = self.base / 'proj/calls.jsonl'
        return [json.loads(l) for l in p.read_text().splitlines()] if p.exists() else []

    def compares(self):
        p = self.base / 'proj/compares.jsonl'
        return [json.loads(l) for l in p.read_text().splitlines()] if p.exists() else []


def go(fx, payload=None, fault=''):
    payload = payload or fx.payload()
    script = R.GATE.remote_script.read_text(encoding='utf-8')
    if fault:
        script = script.replace("\n\ndef main():\n", "\n\n" + fault + "\n\ndef main():\n", 1)
    data = C.stdin_bytes(payload, script.encode('utf-8'))
    clean = {k: v for k, v in os.environ.items() if k not in ('PYTHONHASHSEED', 'CUDA_VISIBLE_DEVICES', 'CUDA_DEVICE_ORDER', 'CUBLAS_WORKSPACE_CONFIG')}
    clean['PATH'] = str(fx.base / 'bin')  # this machine's own nvidia-smi stays out of it
    cp = subprocess.run(['/bin/sh', '-c', payload['python'] + ' -B -I -S -'], input=data, capture_output=True, timeout=180, env=clean)
    rows, bad = C.jsonl_rows(cp.stdout)
    rc = cp.returncode
    adir = Path(tempfile.mkdtemp(dir='/tmp'))
    result = {'exit_code': rc, 'done': next((r for r in rows if r.get('section') == 'done'), None), 'remote_completion_unknown': rc != 0 or not rows or rows[-1].get('section') != 'done'}
    verdict, code = R.judge(rows, payload, result, adir, adir)
    return rows, verdict, code, cp.stderr.decode('utf-8', 'replace'), adir


def case(fn):
    def run():
        base = tempfile.mkdtemp(dir='/tmp')
        try:
            fn(Fx(base))
        except Exception:
            import traceback
            check(fn.__name__ + ' raised', False, traceback.format_exc()[-1400:])
        finally:
            shutil.rmtree(base, ignore_errors=True)
    run.__name__ = fn.__name__
    return run


ORDER = [s['id'] for s in R.STEPS]
RUN_ORDER = [s['id'] for s in R.STEPS if s['kind'] == 'run']


@case
def t_full(fx):
    rows, v, code, err, adir = go(fx)
    check('full: exit 0, every step ok, in the planned order', code == 0 and [s['id'] for s in v['steps']] == ORDER and all(s['ok'] for s in v['steps']), (code, v['summary'], err[-400:]))
    calls = fx.calls()
    runs = [c['run'] for c in calls]
    check('full: each run started once, with the refusals on t5-rest before it', runs.count('t5-rest') == 4 and [r for r in runs if r != 't5-rest'] == [r for r in RUN_ORDER if r != 't5-rest'], runs)
    envs = {c['run']: c['env'] for c in calls}
    check('full: the cpu steps see no GPU; the gpu steps see the bound one', envs['t2-trainer'].get('CUDA_VISIBLE_DEVICES') is None and envs['t4-a'].get('CUDA_VISIBLE_DEVICES') is None, envs['t2-trainer'])
    check('full: every run has stdin /dev/null and its own session', all(c['stdin'] == '/dev/null' and c['own_session'] for c in calls), calls[0])
    ddir = Path(fx.paths['deploy_dir'])
    cfg = {p.stem: json.loads(p.read_bytes()) for p in (ddir / 'configs').glob('*.json')}
    t2, t4 = cfg['t2-trainer']['fields'], cfg['t4-a']['fields']
    check('full: the table is in every config, exact', all(d['fields']['approved_environment_exceptions']['value'] == ENTRIES for d in cfg.values()), None)
    check('full: cpu devices the count 1, gpu a one-element list, per the application row', t2['devices']['value'] == 1 and t2['accelerator']['value'] == 'cpu' and t4['devices']['value'] == [0] and t4['accelerator']['value'] == 'gpu', (t2['devices'], t4['devices']))
    check('full: test values as decided', all(t4[k]['value'] == w for k, w in (('strategy', 'auto'), ('train_shuffle', False), ('drop_last', False), ('load_num_workers', 0), ('precision', '32-true'), ('profiler', 'none'), ('logger', 'none'), ('train_batch_size', 1), ('accumulate_grad_batches', 1), ('lr_scale_with_batch', False))))
    check('full: F fields stay pending', all(t4[k]['value'] == '__PENDING_DECISION__' for k in ('preregistered_recovery_reasons', 'first_seed_lineage_sha256', 'formal_stage_cap_bytes')))
    rest = cfg['t5-rest']['fields']
    check('full: a resume names its parent, with the lineage SHA read after the parent ended', rest['parent_roots']['value'][0]['root_id'] == 't5-part' and len(rest['parent_roots']['value'][0]['lineage_sha256']) == 64 and rest['verification_roots']['value'] == [] and rest['approved_verification_rule_version']['value'] == 'cl94-crossroot-v1', rest['parent_roots'])
    check('full: the config files are outside every run root', all(not str(ddir / 'configs').startswith(fx.paths['write_domain'] + '/' + r) for r in RUN_ORDER))
    app = json.loads((ddir / 'frozen/test_application.json').read_bytes())
    check('full: the application lists each run once, within the cap', sorted(r['run_identity'] for r in app['runs']) == sorted(RUN_ORDER) and sum(r['budget_reservation_bytes'] for r in app['runs']) <= R.STAGE_CAP)
    frozen = C.one(rows, 'frozen')
    manifest = (ddir / 'frozen/frozen_h_manifest.jsonl').read_bytes()
    check('full: the manifest comes from the keys, count as registered, SHA reported', frozen['keys'] == 12 and manifest.count(b'\n') == 12 and C.sha(manifest) == frozen['manifest_sha256'], frozen)
    roots = json.loads((ddir / 'frozen/frozen_roots.json').read_bytes())['roots'][0]
    check('full: the root record carries the file_list SHA, the state and the basis', roots['file_list_sha256'] == frozen['file_list_sha256'] and roots['acceptance']['state'] == 'COMMITTED' and roots['acceptance']['basis'] == fx.root['basis'], roots)
    check('full: deployed files 0444', all((p.stat().st_mode & 0o777) == 0o444 for p in ddir.glob('*.py')), None)
    check('full: the socket got only the one status request', fx.requests == [b'{"op": "status"}\n'], fx.requests)
    compares = fx.compares()
    milestone = [c for c in compares if c['mode'] == 'milestone']
    check('full: the milestone is checked on the uninterrupted run before any resume from it', len(milestone) == 1 and Path(milestone[0]['run_a']).parent.parent.name == 't6-whole' and milestone[0]['milestone'] == 10 and compares.index(milestone[0]) == 3, compares)
    compares = [c for c in compares if c['mode'] != 'milestone']
    check('full: the compares ran on the right runs', [(Path(c['run_a']).parent.parent.name, Path(c['run_b']).parent.parent.name) for c in compares] == [('t4-a', 't4-b'), ('t4-a', 't5-rest'), ('t4-b', 't5-branch'), ('t6-whole', 't6-from-9'), ('t6-whole', 't6-from-10')], compares)
    check('full: the resume compares bind both roots', [r['root_id'] for r in compares[1]['bound_roots']] == ['t5-part', 't5-rest'] and compares[1]['from_epoch'] == 3 and compares[3]['from_epoch'] == 10 and compares[4]['from_epoch'] == 11, compares[1])
    table = json.loads((adir / 'files' / 'FILE_NAME_MAP.json').read_bytes())
    check('full: retrieved under short names, every one mapped and read back', table and all(r['saved'] for r in table.values()) and not v['save_problems'] and all(len(r['saved_name']) <= 16 + 1 + R.SAFE_BASE_CHARS for r in table.values()), v['save_problems'][:3])
    check('full: checkpoints are listed, their bytes not sent', not any(p.endswith('.ckpt') for p in table) and any(r.get('section') == 'run_tree' for r in rows))
    t3 = next(s for s in v['steps'] if s['id'] == 't3-data')
    check('full: T3 registers the actual order and the eight selected keys', t3['manifest_rows'] == 12 and [x['record_key'] for x in t3['selected_samples']] == ['key-%d' % i for i in range(8)], t3)
    check('full: the T2 optimizer check reaches the verdict; the milestone compare gets the lineage and the two saved epochs', next(s for s in v['steps'] if s['id'] == 't2-trainer')['optimizer_check']['problems'] == [] and milestone[0]['lineage_a'].endswith('t6-whole/RUN_LINEAGE.jsonl') and milestone[0]['saved_state_epochs'] == [9, 10], (milestone,))
    gates = [r for r in rows if r.get('section') == 'gpu_gate']
    check('full: each of the eight gpu runs has its own check, free, and neither cpu run has one', [r['run'] for r in gates] == GPU_RUNS and all(r['state'] == 'free' for r in gates) and len(v['gpu_checks']) == 8, [r['run'] for r in gates])
    section = [(r.get('section'), r.get('run') or r.get('id')) for r in rows if r.get('section') in ('gpu_gate', 'step_result')]
    check('full: a check comes right before its own run, every time', all(section[section.index(('gpu_gate', g)) + 1] == ('step_result', g) for g in GPU_RUNS), section[:8])
    check('full: the gpu environment asks the launcher for the bus order, the cpu one does not', t4['required_process_env']['value']['CUDA_DEVICE_ORDER'] == 'PCI_BUS_ID' and 'CUDA_DEVICE_ORDER' not in t2['required_process_env']['value'], None)
    check('full: no step is left planned to end in a HELD', 't5-config-change' not in ORDER and 't5-config-change' not in [r[0] for r in R.RUNS])
    check('full: highest in every config', all(d['fields']['float32_matmul_precision']['value'] == 'highest' for d in cfg.values()))
    check('full: the gpu environment asks the launcher for the cuBLAS value, the cpu one does not', t4['required_process_env']['value']['CUBLAS_WORKSPACE_CONFIG'] == ':4096:8' and 'CUBLAS_WORKSPACE_CONFIG' not in t2['required_process_env']['value'])


GPU_RUNS = ['t4-a', 't4-b', 't5-part', 't5-rest', 't5-branch', 't6-whole', 't6-from-9', 't6-from-10']
OTHER = os.getuid() + 1
OWN = os.getuid()
ONE = '0, GPU-aaa, 00000000:01:00.0, NVIDIA GeForce RTX 5090, %d, 32607'


def gpu_stop(label, stop_at, state, gpu, setup=None, change_payload=None):
    @case
    def body(fx):
        fx.scenario({'gpu': dict(gpu, **{'from': GPU_RUNS.index(stop_at) + 1})})
        if setup:
            setup(fx)
        payload = fx.payload()
        if change_payload:
            change_payload(payload)
        rows, v, code, err, adir = go(fx, payload)
        last = v['steps'][-1] if v['steps'] else {}
        check('gpu %s: exit 7, stopped at %s as %s, not started' % (label, stop_at, state), code == 7 and last.get('id') == stop_at and last.get('not_started') is True and last.get('gpu_state') == state and last.get('returncode') is None and last.get('why'), (code, last, err[-300:]))
        calls = [c['run'] for c in fx.calls()]
        check('gpu %s: the entry never started for it, no reservation, no root, no config' % label, calls.count(stop_at) == (3 if stop_at == 't5-rest' else 0) and not (Path(fx.paths['write_domain']) / stop_at).exists() and not (Path(fx.paths['deploy_dir']) / 'configs' / (stop_at + '.json')).exists() and fx.requests == [b'{"op": "status"}\n'], calls[-3:])
        check('gpu %s: nothing later ran, and T2 and T3 ran before it' % label, not (set(calls) & set(GPU_RUNS[GPU_RUNS.index(stop_at) + 1:])) and calls[:2] == ['t2-trainer', 't3-data'] and all(s['ok'] for s in v['steps'][:-1]), calls)
        gates = [r for r in rows if r.get('section') == 'gpu_gate']
        check('gpu %s: one query each, no polling and no retry; the result and the reason are kept' % label, [r['run'] for r in gates] == GPU_RUNS[:GPU_RUNS.index(stop_at) + 1] and gates[-1]['state'] == state and gates[-1]['why'] and 'cards' in gates[-1]['raw'] and (not (fx.base / 'proj/gpu_card_queries').exists() or int((fx.base / 'proj/gpu_card_queries').read_text()) == len(gates)), gates[-1:])
        done = next(r for r in rows if r.get('section') == 'done')
        check('gpu %s: the done row names the stop; the after-reading and the earlier runs evidence are there' % label, done['all_expected'] is False and done['gpu_stop']['run'] == stop_at and done['gpu_stop']['state'] == state and any(r.get('section') == 'nvidia_smi_after' for r in rows) and any(r.get('section') == 'retrieved_meta' and 't2-trainer' in str(r.get('path')) for r in rows), done)
    return body


@case
def t_gpu_other_card(fx):
    fx.scenario({'gpu': {'cards': [ONE % 200, '1, GPU-bbb, 00000000:02:00.0, Other, 9000, 32607'], 'apps': ['GPU-bbb, 777, 9000, /x/other']}})
    rows, v, code, err, adir = go(fx)
    gates = [r for r in rows if r.get('section') == 'gpu_gate']
    check('gpu: another card busy, even with a process of unknown owner: every run goes on', code == 0 and len(gates) == 8 and all(r['state'] == 'free' and r['processes'] == [] for r in gates), (code, v['summary'], gates[:1]))


@case
def t_gpu_real_proc(fx):
    fx.scenario({'gpu': {'apps': ['GPU-aaa, %d, 100, /x/mine' % os.getpid()]}})
    rows, v, code, err, adir = go(fx, fx.payload(gpu_target=R.GPU_TARGET))
    gate = next(r for r in rows if r.get('section') == 'gpu_gate')
    check('gpu: the real /proc form reads this account', gate['state'] == 'occupied_own' and gate['processes'][0]['uids'] == [OWN], gate)


def t_gpu():
    held = lambda *uids: (lambda f: f.owner(555, *uids))
    busy = {'apps': ['GPU-aaa, 555, 6046, /x/python']}
    for run in GPU_RUNS:
        gpu_stop('another account on the card', run, 'occupied_other', busy, held(OTHER, OTHER, OTHER, OTHER))()
    t4 = 't4-a'
    for label, state, gpu, setup, change in (
            ('one uid of the process differs', 'occupied_other', busy, held(OWN, OTHER, OWN, OWN), None),
            ('another account and an unknown one', 'occupied_other', {'apps': busy['apps'] + ['GPU-aaa, 556, 10, /x/y']}, held(OTHER, OTHER, OTHER, OTHER), None),
            ('this account on the card', 'occupied_own', busy, held(OWN, OWN, OWN, OWN), None),
            ('card query fails', 'unknown', {'cards_rc': 1}, None, None),
            ('process query fails', 'unknown', {'apps_rc': 1}, None, None),
            ('the command is missing', 'unknown', {}, lambda f: (f.base / 'bin/nvidia-smi').unlink(), None),
            ('no card listed', 'unknown', {'cards': []}, None, None),
            ('the target index is missing', 'unknown', {'cards': ['1, GPU-aaa, 00000000:01:00.0, NVIDIA GeForce RTX 5090, 200, 32607']}, None, None),
            ('the index is on another bus', 'unknown', {'cards': ['0, GPU-aaa, 00000000:02:00.0, NVIDIA GeForce RTX 5090, 200, 32607']}, None, None),
            ('the index is another card', 'unknown', {'cards': ['0, GPU-aaa, 00000000:01:00.0, Other, 200, 32607']}, None, None),
            ('in bus order the target is not visible 0', 'unknown', {'cards': [ONE % 200, '1, GPU-bbb, 00000000:00:10.0, Other, 200, 32607']}, None, None),
            ('a card row has another form', 'unknown', {'cards': ['garbage']}, None, None),
            ('the target memory is not a number', 'unknown', {'cards': ['0, GPU-aaa, 00000000:01:00.0, NVIDIA GeForce RTX 5090, [N/A], 32607']}, None, None),
            ('a process row has another form', 'unknown', {'apps': ['garbage']}, None, None),
            ('a pid that is not a number', 'unknown', {'apps': ['GPU-aaa, [N/A], 10, /x/y']}, None, None),
            ('a process on a card not listed', 'unknown', {'apps': ['GPU-zzz, 555, 10, /x/y']}, None, None),
            ('the process has gone', 'unknown', busy, None, None),
            ('the status has no Uid line', 'unknown', busy, held(), None),
            ('memory used with nobody listed', 'unknown', {'cards': [ONE % 2000]}, None, None),
            ('the run names another visible device', 'unknown', {}, None, lambda p: [r['env'].update(CUDA_VISIBLE_DEVICES='1') for r in p['runs'] if r['accelerator'] == 'gpu']),
            ('the run has no bus order', 'unknown', {}, None, lambda p: [r['env'].pop('CUDA_DEVICE_ORDER') for r in p['runs'] if r['accelerator'] == 'gpu']),
            ('the run names another logical device', 'unknown', {}, None, lambda p: [r.update(devices=[1]) for r in p['runs'] if r['accelerator'] == 'gpu'])):
        gpu_stop(label, t4, state, gpu, setup, change)()
    t_gpu_real_proc()


def stop_case(label, setup, want_stop, want_code=7, payload_over=None, not_reached=None):
    @case
    def body(fx):
        setup(fx)
        rows, v, code, err, adir = go(fx)
        ids = [s['id'] for s in v['steps']]
        ok = code == want_code and (ids[-1] if ids else None) == want_stop and not v['steps'][-1]['ok'] if want_stop else code == want_code and not ids
        check('stops: ' + label, ok, (code, ids[-3:], v['summary'], err[-300:]))
        if want_stop:
            at = ORDER.index(want_stop)
            later = {s for s in ORDER[at + 1:]}
            check('stops, nothing later ran: ' + label, not ({c['run'] for c in fx.calls()} & {s for s in later if s in RUN_ORDER and s != 't5-rest'}), [c['run'] for c in fx.calls()][-3:])
        else:
            check('stops, nothing written: ' + label, not Path(fx.paths['deploy_dir']).exists() and not Path(fx.paths['write_domain']).exists() or label.startswith('the deploy') or label.startswith('the write'), None)
    body.__name__ = 't_stop_' + label.replace(' ', '_')
    return body


def t_stops():
    for label, setup, stop, code in (
            ('T2 returns 9', lambda f: f.scenario({'t2-trainer': {'rc': 9}}), 't2-trainer', 9),
            ('T2 rc 0 with an unmatched issue', lambda f: f.scenario({'t2-trainer': {'unmatched': [{'kind': 'new'}]}}), 't2-trainer', 7),
            ('T2 rc 0 with an unused entry', lambda f: f.scenario({'t2-trainer': {'unused': [{'kind': 'old'}]}}), 't2-trainer', 7),
            ('T2 rc 0 with fewer matches than entries', lambda f: f.scenario({'t2-trainer': {'fewer_matched': True}}), 't2-trainer', 7),
            ('T2 rc 0 with no table result in its record', lambda f: f.scenario({'t2-trainer': {'no_record_env': True}}), 't2-trainer', 7),
            ('T2 rc 0 with no optimizer check', lambda f: f.scenario({'t2-trainer': {'no_optimizer_check': True}}), 't2-trainer', 7),
            ('T2 events hold no optimizer check', lambda f: f.scenario({'t2-trainer': {'other_events_only': True}}), 't2-trainer', 7),
            ('T2 rc 0 with a problem in the optimizer check', lambda f: f.scenario({'t2-trainer': {'optimizer': {'problems': ['x']}}}), 't2-trainer', 7),
            ('T2 rc 0 with another scheduler', lambda f: f.scenario({'t2-trainer': {'optimizer': {'scheduler_type': 'unitraj.Adapter'}}}), 't2-trainer', 7),
            ('T2 rc 0 with the scheduler on another optimizer', lambda f: f.scenario({'t2-trainer': {'optimizer': {'scheduler_bound_to_optimizer': False}}}), 't2-trainer', 7),
            ('T2 rc 0 with a used optimizer', lambda f: f.scenario({'t2-trainer': {'optimizer': {'optimizer_state_entries': 3}}}), 't2-trainer', 7),
            ('T3 returns 7', lambda f: f.scenario({'t3-data': {'rc': 7}}), 't3-data', 7),
            ('T4 returns 1', lambda f: f.scenario({'t4-b': {'rc': 1}}), 't4-b', 7),
            ('rc 0 with no report', lambda f: f.scenario({'t4-a': {'no_report': True}}), 't4-a', 7),
            ('a compare finds a difference', lambda f: f.scenario({'compare_differs': True}), 'cmp-t4', 7),
            ('a compare lists a difference and returns 0', lambda f: f.scenario({'compare_differs': True, 'compare_rc_zero': True}), 'cmp-t4', 7),
            ('a bad resume is accepted', lambda f: f.scenario({'accept_bad_resume': True}), 'r-wrong-sha', 7),
            ('a bad resume ends with another code and no root', lambda f: f.scenario({'refusal_rc': 5}), 'r-wrong-sha', 7),
            ('a resumed run changes its parent', lambda f: f.scenario({'touch_parent': 't5-branch'}), 't5-branch', 7),
            ('T3 order with another row count', lambda f: f.scenario({'t3-data': {'manifest_rows': 11}}), 't3-data', 7),
            ('T6 fails', lambda f: f.scenario({'t6-from-9': {'rc': 5}}), 't6-from-9', 7)):
        stop_case(label, setup, stop, code)()

    def status(**change):
        def setup(f):
            f.status.update(change)
        return setup

    def no_active(f):
        f.status['reservations'].append({'task_id': 'x', 'state': 'ACTIVE'})

    def not_committed(f):
        f.status['reservations'][0]['state'] = 'CLOSED_RESIDUAL'

    def has_run(f):
        f.status['reservations'].append({'task_id': R.STAGE + ':t4-a', 'state': 'COMMITTED'})

    def wrong_cap(f):
        f.status['stages'][R.STAGE]['cap_bytes'] += 1

    def billed(f):
        f.status['stages'][R.STAGE]['committed_bytes'] = R.STAGE_CAP

    def cpu_says_other(f):
        (f.purelib / 'lightning_fabric/accelerators/cpu.py').write_text('def other():\n    pass\n')

    def cpu_words_only(f):
        (f.purelib / 'lightning_fabric/accelerators/cpu.py').write_text('# def _parse_cpu_cores isinstance(cpu_cores, int)\ndef other():\n    pass\n')

    def cpu_takes_a_list(f):
        (f.purelib / 'lightning_fabric/accelerators/cpu.py').write_text('def _parse_cpu_cores(cpu_cores):\n    if not isinstance(cpu_cores, (int, list)) or cpu_cores <= 0:\n        raise TypeError("x")\n    return cpu_cores\n')

    def cpu_no_guard(f):
        (f.purelib / 'lightning_fabric/accelerators/cpu.py').write_text('def _parse_cpu_cores(cpu_cores):\n    return cpu_cores\n')

    def cpu_more_work(f):
        (f.purelib / 'lightning_fabric/accelerators/cpu.py').write_text('def _parse_cpu_cores(cpu_cores):\n    cpu_cores = 2\n    if not isinstance(cpu_cores, int) or cpu_cores <= 0:\n        raise TypeError("x")\n    return cpu_cores\n')

    def pl_other_parser(f):
        (f.purelib / 'pytorch_lightning/accelerators/cpu.py').write_text(PL_CPU.replace('return _parse_cpu_cores(devices)', 'return [devices]'))

    def pl_other_import(f):
        (f.purelib / 'pytorch_lightning/accelerators/cpu.py').write_text(PL_CPU.replace('from lightning_fabric.accelerators.cpu import _parse_cpu_cores', 'def _parse_cpu_cores(x):\n    return x'))

    def cpu_not_python(f):
        (f.purelib / 'lightning_fabric/accelerators/cpu.py').write_text('def (\n')

    def cpu_gone(f):
        (f.purelib / 'pytorch_lightning/accelerators/cpu.py').unlink()

    def deploy_exists(f):
        Path(f.paths['deploy_dir']).mkdir()

    def wd_exists(f):
        Path(f.paths['write_domain']).mkdir()

    for label, setup in (('D0 not done: no stage', status(stages={})), ('an ACTIVE reservation', no_active), ('the input batch not accepted', not_committed), ('a run identity already used', has_run), ('another stage cap', wrong_cap), ('the stage has no room', billed), ('the cpu source says something else', cpu_says_other), ('a cpu source is missing', cpu_gone), ('the words are there only in a comment', cpu_words_only), ('the guard takes a list too', cpu_takes_a_list), ('no integer guard', cpu_no_guard), ('the argument is rebound without a branch', cpu_more_work), ('the accelerator does not use the parser', pl_other_parser), ('the parser is not the fabric one', pl_other_import), ('a cpu source does not parse', cpu_not_python),
                         ('file_list has another count', lambda f: f.write_file_list(11)), ('file_list keys of another batch', lambda f: f.write_file_list(12, 'train-s02-batch-0009_sample-0-%d-0')), ('the deploy directory exists', deploy_exists), ('the write domain exists', wd_exists)):
        stop_case(label, setup, None, 6)()

    @case
    def t_wait_limit(fx):
        fx.scenario({'t3-data': {'sleep': 4}})
        payload = fx.payload(wait=(1, 30, 0.02))
        rows, v, code, err, adir = go(fx, payload)
        last = v['steps'][-1]
        check('stops: a wait limit passes: exit 7, nothing sent, the process is left', code == 7 and last['id'] == 't3-data' and last['wait_limit_passed'] is True and last['returncode'] is None, (code, last))
        pid = next(r for r in rows if r.get('section') == 'step_result' and r.get('id') == 't3-data')['pid']
        check('stops: a wait limit passes: the process was still there after the script ended', Path('/proc/%d' % pid).exists(), pid)
        time.sleep(4)
    t_wait_limit()

    @case
    def t_identity(fx):
        rows, v, code, err, adir = go(fx, fx.payload(account='someone'))
        check('stops: another account: nothing read, nothing written', v['reached'] == 'identity' and code == 6 and not Path(fx.paths['deploy_dir']).exists() and not fx.requests, (code, v['reached']))
    t_identity()

    @case
    def t_deploy_bytes(fx):
        payload = fx.payload()
        payload['deploy']['files']['train_entry.py']['b64'] = 'b3RoZXI='
        rows, v, code, err, adir = go(fx, payload)
        check('stops: payload bytes differ from the bound SHA: not written, no run', v['reached'] == 'deploy' and code == 6 and not Path(fx.paths['deploy_dir'], 'train_entry.py').exists() and not fx.calls(), (code, v['reached']))
    t_deploy_bytes()

    @case
    def t_refused_left_root(fx):
        fault = "_orig_refusal = do_refusal\ndef do_refusal(step, ctx):\n    os.mkdir(WD + '/' + step['of'], 0o755)\n    return _orig_refusal(step, ctx)\n"
        rows, v, code, err, adir = go(fx, fault=fault)
        check('stops: a refusal that leaves a root is a failure', code == 7 and v['steps'][-1]['id'] == 'r-wrong-sha', (code, v['steps'][-1]))
    t_refused_left_root()


GROUPS = {'full': [t_full, t_gpu_other_card], 'stops': [t_stops, t_gpu]}


def main():
    out = sys.argv[1]
    groups = sys.argv[2:] or list(GROUPS)
    for g in groups:
        for fn in GROUPS[g]:
            fn()
    failed = [c for c in CHECKS if not c['ok']]
    Path(out).write_text(json.dumps({'groups': groups, 'total': len(CHECKS), 'failed': len(failed), 'failures': failed, 'checks': CHECKS}, indent=1, ensure_ascii=False), encoding='utf-8')
    print('%d checks, %d failed' % (len(CHECKS), len(failed)))
    for c in failed:
        print('FAIL', ascii(c['check']), ascii(c['detail'])[:900])
    return 1 if failed else 0


if __name__ == '__main__':
    raise SystemExit(main())
