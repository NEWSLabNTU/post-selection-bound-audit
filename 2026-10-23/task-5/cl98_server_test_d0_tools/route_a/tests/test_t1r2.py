"""CL v0.98 route A fixture tests of the next T0 + T1 unit (copied from test_t0t1.py): the real remote script, the real rev4 launcher and entry, the real two bypassed __init__.py files, in a venv-style interpreter with tiny fake packages, on a synthetic tree.  Stub SSH: sh -c + stdin.
No network, no server path.  Run on Linux (WSL) inside the private tmpfs:  tests/wsl_private_tmpfs.sh python3 -B -I tests/test_t0t1.py <out-json> [group ...]
The real file base_dataset.py (c190bd89...) is what the entry requires; it is read from its local copy, imported through the fakes, and nothing here says anything about real Lightning, CUDA or the server."""
import base64
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(os.environ.get('CL98_DIR_UNDER_TEST') or Path(__file__).resolve().parent.parent)
REAL = Path(__file__).resolve().parent.parent
T5 = REAL.parent.parent
sys.path.insert(0, str(HERE))
sys.path.insert(1, str(T5 / 'cl98_server_test_d0_tools'))
sys.dont_write_bytecode = True
import runner_common_cl98 as C  # noqa: E402
import run_t1_r2 as R  # noqa: E402

C.T5 = T5
REAL_BASE_DATASET = T5 / 'readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py'
STANDINS = REAL / 'rev4' / 'tests' / 'standins'
REAL_CHAIN = REAL / 'rev4' / 'tests' / 'real_chain'
TEMPLATE = json.loads((REAL / 'rev4' / 'RUN_CONFIG_TEMPLATE_v2.json').read_bytes().decode('utf-8'))
CHECKS = []
FAKE_PACKAGES = {
    'numpy/__init__.py': "__version__ = '1.0'\n",
    'torch/__init__.py': "__version__ = '2.0'\nfrom . import version, utils  # noqa\n",
    'torch/version.py': "cuda = '12.8'\n",
    'torch/utils/__init__.py': "from . import data  # noqa\n",
    'torch/utils/data/__init__.py': "class Dataset:\n    pass\n\n\nclass DataLoader:\n    pass\n\n\nclass Subset:\n    pass\n",
    'pytorch_lightning/__init__.py': "__version__ = '3.0'\nfrom . import callbacks, plugins  # noqa\n",
    'pytorch_lightning/callbacks/__init__.py': "class Callback:\n    pass\n\n\nclass Checkpoint(Callback):\n    pass\n",
    'pytorch_lightning/plugins/__init__.py': "from . import io  # noqa\n",
    'pytorch_lightning/plugins/io.py': "class CheckpointIO:\n    pass\n",
    'omegaconf/__init__.py': "__version__ = '4.0'\n\n\nclass OmegaConf:\n    pass\n",
    'h5py/__init__.py': "__version__ = '5.0'\n",
    'hydra/__init__.py': "__version__ = '6.0'\n\n\ndef main(*a, **k):\n    return lambda f: f\n",
    'metadrive/__init__.py': "__version__ = '7.0'\n",
    'metadrive/scenario/__init__.py': '',
    'metadrive/scenario/scenario_description.py': "class MetaDriveType:\n    pass\n",
    'scenarionet/__init__.py': "__version__ = '8.0'\n",
    'scenarionet/common_utils.py': "def read_scenario(*a):\n    pass\n\n\ndef read_dataset_summary(*a):\n    pass\n",
    'tqdm/__init__.py': "def tqdm(x=None, **k):\n    return x\n",
}
DISTRIBUTIONS = {'numpy': '1.0', 'torch': '2.0', 'pytorch_lightning': '3.0', 'omegaconf': '4.0', 'h5py': '5.0', 'hydra_core': '6.0', 'metadrive_simulator': '7.0', 'scenarionet': '8.0'}
DIST_NAMES = {'pytorch_lightning': 'pytorch-lightning', 'hydra_core': 'hydra-core', 'metadrive_simulator': 'metadrive-simulator'}


def check(name, ok, detail=None):
    CHECKS.append({'check': name, 'ok': bool(ok), 'detail': None if ok else repr(detail)[:1500]})


def sha(b):
    return hashlib.sha256(b).hexdigest()


class Fx:
    def __init__(self, base):
        self.base = Path(base)
        P = str(self.base / 'proj')
        venv = self.base / 'proj/env/venv'
        ver = 'python%d.%d' % sys.version_info[:2]
        self.purelib = venv / 'lib' / ver / 'site-packages'
        self.purelib.mkdir(parents=True)
        (venv / 'bin').mkdir()
        (venv / 'pyvenv.cfg').write_text('home = /usr/bin\ninclude-system-site-packages = false\nversion = %d.%d\n' % sys.version_info[:2])
        (venv / 'bin' / 'python').symlink_to('/usr/bin/python3')
        self.paths = {'project_root': P, 'interpreter': str(venv / 'bin' / 'python'), 'purelib': str(self.purelib), 'unitraj_root': P + '/unitraj_root', 'deploy_dir': P + '/code/cl98_t1', 'receipt_root': P + '/runtime'}
        (self.base / 'proj/code').mkdir()
        (self.base / 'proj/runtime').mkdir()
        for rel, text in FAKE_PACKAGES.items():
            p = self.purelib / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text)
        for dist, version in DISTRIBUTIONS.items():
            d = self.purelib / ('%s-%s.dist-info' % (dist, version))
            d.mkdir()
            (d / 'METADATA').write_text('Metadata-Version: 2.1\nName: %s\nVersion: %s\n' % (DIST_NAMES.get(dist, dist), version))
        for name in R.ACCEPTED_PTH:
            (self.purelib / name).write_text('# synthetic %s\n' % name)
        for rel in R.CLOSURE_12 + R.PRECISION_CHAIN:
            p = self.purelib / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            if not p.exists():
                p.write_text('# synthetic %s\n' % rel)
        root = Path(self.paths['unitraj_root']) / 'unitraj'
        (root / 'datasets').mkdir(parents=True)
        (root / 'models/autobot').mkdir(parents=True)
        (root / 'models/base_model').mkdir(parents=True)
        (root / 'utils').mkdir()
        (root / 'configs/method').mkdir(parents=True)
        shutil.copy(REAL_CHAIN / 'unitraj/datasets/__init__.py', root / 'datasets/__init__.py')
        (root / 'datasets/base_dataset.py').write_bytes(REAL_BASE_DATASET.read_bytes())
        (root / 'datasets/autobot_dataset.py').write_text("from .base_dataset import BaseDataset\n\n\nclass AutoBotDataset(BaseDataset):\n    pass\n")
        shutil.copy(STANDINS / 'unitraj/datasets/common_utils.py', root / 'datasets/common_utils.py')
        shutil.copy(STANDINS / 'unitraj/datasets/types.py', root / 'datasets/types.py')
        (root / 'utils/__init__.py').write_text("import os\nwith open(%r, 'w') as fh:\n    fh.write(os.readlink('/proc/self/fd/0') + ' ' + str(os.getsid(0) == os.getpid()))\n" % str(self.base / 'first_import.txt'))
        shutil.copy(STANDINS / 'unitraj/utils/visualization.py', root / 'utils/visualization.py')
        (root / 'utils/utils.py').write_text('# synthetic\n')
        shutil.copy(REAL_CHAIN / 'unitraj/models/__init__.py', root / 'models/__init__.py')
        (root / 'models/autobot/__init__.py').write_text('')
        (root / 'models/base_model/__init__.py').write_text('')
        (root / 'models/autobot/autobot.py').write_text('from unitraj.models.base_model.base_model import BaseModel\n\n\nclass AutoBotEgo(BaseModel):\n    pass\n')
        (root / 'models/base_model/base_model.py').write_text('import unitraj.datasets.common_utils as common_utils  # noqa\nimport unitraj.utils.visualization as visualization  # noqa\n\n\nclass BaseModel:\n    pass\n')
        (root / 'train.py').write_text('# synthetic\n')
        (root / 'configs/config.yaml').write_text('a: 1\n')
        (root / 'configs/method/autobot.yaml').write_text('b: 2\n')
        self.cl92 = {}
        for name in R.ACCEPTED_PTH:
            self.cl92[self.paths['purelib'] + '/' + name] = sha((self.purelib / name).read_bytes())
        for rel in R.CLOSURE_12:
            self.cl92[self.paths['purelib'] + '/' + rel] = sha((self.purelib / rel).read_bytes())
        for rel in ('unitraj/train.py', 'unitraj/datasets/__init__.py', 'unitraj/datasets/base_dataset.py', 'unitraj/datasets/autobot_dataset.py', 'unitraj/datasets/common_utils.py', 'unitraj/models/__init__.py',
                    'unitraj/models/autobot/autobot.py', 'unitraj/models/base_model/base_model.py', 'unitraj/utils/utils.py', 'unitraj/configs/config.yaml', 'unitraj/configs/method/autobot.yaml'):
            self.cl92[self.paths['unitraj_root'] + '/' + rel] = sha(Path(self.paths['unitraj_root'], rel).read_bytes())
        self.receipts = []
        for batch in ('0009', '0010'):
            d = self.base / 'proj/runtime' / batch
            d.mkdir()
            data = json.dumps({'status': 'COMMITTED', 'token': 't' + batch, 'steps': [{'step': 'product_checks', 'result': {'sizes': {'0.h5': 10, 'provenance.jsonl': 20}}}]}).encode()
            (d / 'BATCH_RECEIPT.json').write_bytes(data)
            self.receipts.append({'batch': batch, 'sha256': sha(data), 'path': str(d / 'BATCH_RECEIPT.json')})
        self.account, self.host = __import__('pwd').getpwuid(os.getuid()).pw_name, __import__('socket').gethostname()
        self.src = HERE / 'rev4' / 'src' if (HERE / 'rev4').is_dir() else REAL / 'rev4' / 'src'

    def payload(self, **over):
        kw = dict(account=self.account, hostname=self.host, wait_seconds=60, poll_seconds=0.05, receipts=self.receipts)
        kw.update(over)
        return R.make_payload(self.paths, self.cl92, TEMPLATE, self.src, 'f' * 64, **kw)


def ssh_run(fx, payload=None, fault='', env=None, timeout=200):
    payload = payload or fx.payload()
    script = R.GATE.remote_script.read_text(encoding='utf-8')
    if fault:
        script = script.replace("\n\ndef main():\n", "\n\n" + fault + "\n\ndef main():\n", 1)
    data = C.stdin_bytes(payload, script.encode('utf-8'))
    clean = {k: v for k, v in os.environ.items() if k not in ('PYTHONHASHSEED', 'CUDA_VISIBLE_DEVICES', 'CL94_LAUNCH_RECORD')}
    clean.update(env or {})
    cp = subprocess.run(['sh', '-c', payload['python'] + ' -B -I -S -'], input=data, capture_output=True, timeout=timeout, env=clean)
    rows, bad = C.jsonl_rows(cp.stdout)
    return cp.returncode, rows, bad, cp.stderr.decode('utf-8', 'replace')


def judged(rows, payload, rc=0, adir=None):
    result = {'exit_code': rc, 'done': next((r for r in rows if r.get('section') == 'done'), None), 'remote_completion_unknown': rc != 0 or not rows or rows[-1].get('section') != 'done'}
    adir = Path(adir or tempfile.mkdtemp(dir='/tmp'))
    return R.judge(rows, payload, result, adir, adir)


def case(fn):
    def run():
        base = tempfile.mkdtemp(dir='/tmp')
        try:
            fn(Fx(base))
        except Exception:
            import traceback
            check(fn.__name__ + ' raised', False, traceback.format_exc()[-1400:])
        finally:
            for root, dirs, files in os.walk(base):
                for d in dirs:
                    try:
                        os.chmod(os.path.join(root, d), 0o755)
                    except OSError:
                        pass
            shutil.rmtree(base, ignore_errors=True)
    run.__name__ = fn.__name__
    return run


@case
def t_full_path(fx):
    payload = fx.payload()
    rc, rows, bad, err = ssh_run(fx, payload)
    d = C.one(rows, 'done')
    check('full: T1 returns 0 on the fake runtime, with the empty table', rc == 0 and not bad and d.get('t1_returncode') == 0 and d.get('reached') == 't1', (rc, d, err[-500:], C.one(rows, 't1_config_rule').get('stops')))
    order = []
    for r in rows:
        if r['section'] not in order:
            order.append(r['section'])
    check('full: order: nvidia-smi, identity, deploy, T0, receipts, config, T1, nvidia-smi after', order.index('nvidia_smi') == 0 and order.index('identity_time') < order.index('deploy') < order.index('t0_file') < order.index('receipt') < order.index('t1_config') < order.index('t1_start') < order.index('nvidia_smi_after') and order[-1] == 'done', order)
    verdict, code = judged(rows, payload)
    check('full: runner exit 0, every fit item true', code == 0 and all(verdict['t1_fit'].values()), verdict.get('t1_fit'))
    check('full: env at the entry first line', verdict['t1_fit']['env_as_required_at_first_line'] and verdict['t1_fit']['env_as_recorded_by_launcher'], verdict['t1_fit'])
    check('full: the static build string is read, no runtime call is recorded', verdict['t1_fit']['static_build_string_read'] and verdict['t1_fit']['no_runtime_api_call_recorded'], verdict['t1_fit'])
    ddir = Path(fx.paths['deploy_dir'])
    for name, spec in payload['deploy']['files'].items():
        p = ddir / name
        ok = p.is_file() and sha(p.read_bytes()) == spec['sha256'] and (p.stat().st_mode & 0o777) == 0o444
        if not ok:
            check('full: deployed %s' % name, False)
    check('full: every deployed file is read back and 0444', all(r.get('equal') for r in rows if r.get('section') == 'deploy' and r.get('item') == 'file'))
    written = sorted(str(p.relative_to(ddir)) for p in ddir.rglob('*') if p.is_file())
    expect = sorted(list(payload['deploy']['files']) + ['t1/t1_config.json', 't1/t1.stdout', 't1/t1.stderr'])
    check('full: the deploy directory holds exactly the named files; the entry left no __pycache__', written == expect, written)
    cfg = json.loads((ddir / 't1/t1_config.json').read_bytes())
    check('full: the config SHA equals what T1 ran', sha((ddir / 't1/t1_config.json').read_bytes()) == C.one(rows, 't1_config').get('sha256'))
    check('full: approval table empty', cfg['fields']['approved_environment_exceptions']['value'] == [])
    filled = {k for k, v in cfg['fields'].items() if v['value'] != TEMPLATE['fields'][k]['value']}
    check('full: only the T1 fields differ from the template', filled <= {'run_phase', 'accelerator', 'interpreter_path', 'site_pth_bindings', 'entry_code_sha256', 'bound_import_sha256', 'required_process_env', 'unitraj_root', 'bound_source_sha256'}, sorted(filled))
    for name in ('budget_reservation_bytes', 'output_dir', 'ledger_endpoint', 'seed', 'train_roots', 'precision', 'run_identity'):
        if cfg['fields'][name]['value'] != '__PENDING_DECISION__':
            check('full: %s stays pending' % name, False)
    check('full: no invented training value', True)
    rule = C.one(rows, 't1_config_rule')
    want_first = len(R.PRECISION_CHAIN) + len(R.ROUTE_CHAIN) + len(R.ROUTE_CHAIN_OPTIONAL)
    check('full: resolution-chain and route-chain files are first reads, listed apart, none compared to CL92', len(rule['first_read']) == want_first and {r['group'] for r in rule['first_read']} == {'precision_chain', 'route_chain', 'route_chain_optional'}, rule['first_read'])
    route_cfg = cfg['fields']['bound_source_sha256']['value']
    check('full: the route-chain reads are bound', all(rel in route_cfg for rel in R.ROUTE_CHAIN + R.ROUTE_CHAIN_OPTIONAL), sorted(route_cfg))
    check('full: the report came through the fixed route', all(verdict['t1_fit'][k] for k in ('route_is_autobot', 'route_two_inits_not_executed', 'route_chain_loaded', 'unitraj_is_a_namespace_with_one_path')), verdict['t1_fit'])
    check('full: CL92 files compared', len(rule['compared_to_cl92']) == len(fx.cl92), len(rule['compared_to_cl92']))
    seen = (fx.base / 'first_import.txt').read_text()
    check('full: T1 has stdin /dev/null and its own session', seen == '/dev/null True', seen)
    check('full: the product and H5 are not on the read list', not any(s['path'].endswith(('.h5', 'file_list.pkl', 'provenance.jsonl')) for s in payload['t0']['files']))


def mutate(label, setup, want_reached='t1_config', want_stop=None):
    @case
    def body(fx):
        setup(fx)
        payload = fx.payload()
        rc, rows, bad, err = ssh_run(fx, payload)
        d = C.one(rows, 'done')
        verdict, code = judged(rows, payload)
        ok = d.get('reached') == want_reached and d.get('t1_run') is False and C.one(rows, 't1_start') == {} and code == 6 and not Path(fx.paths['deploy_dir'], 't1/t1.stdout').exists()
        check('stop before T1: ' + label, ok, (d, code, err[-300:]))
        if want_stop:
            check('stop reason named: ' + label, any(want_stop in s for s in d.get('stops') or []), d.get('stops'))
    body.__name__ = 't_stop_' + label.replace(' ', '_')
    return body


def _change_pth(fx):
    (fx.purelib / R.ACCEPTED_PTH[0]).write_text('# changed\n')


def _change_12(fx):
    (fx.purelib / R.CLOSURE_12[0]).write_text('# changed\n')


def _change_source(fx):
    Path(fx.paths['unitraj_root'], 'unitraj/train.py').write_text('# changed\n')


def _fifth_pth(fx):
    (fx.purelib / 'extra.pth').write_text('# x\n')


def _absent_pth(fx):
    (fx.purelib / R.ACCEPTED_PTH[1]).unlink()


def _absent_source(fx):
    Path(fx.paths['unitraj_root'], 'unitraj/utils/utils.py').unlink()


def _absent_cl92_later_file(fx):
    (fx.purelib / R.CLOSURE_12[3]).unlink()


def _link_source(fx):
    p = Path(fx.paths['unitraj_root'], 'unitraj/train.py')
    data = p.read_bytes()
    t = fx.base / 'elsewhere.py'
    t.write_bytes(data)
    p.unlink()
    p.symlink_to(t)


def _link_inside(fx):
    d = Path(fx.paths['unitraj_root'], 'unitraj/utils')
    moved = fx.base / 'moved_utils'
    shutil.move(str(d), str(moved))
    d.symlink_to(moved)


def t_stops():
    for label, setup, stop in (('a .pth differs from CL92', _change_pth, 'CL92 read'), ('one of the twelve differs from CL92', _change_12, 'CL92 read'), ('a bound source differs from CL92', _change_source, 'CL92 read'),
                               ('a fifth .pth', _fifth_pth, 'accepted four'), ('a .pth is gone', _absent_pth, 'CL92 read it'), ('a bound source is gone', _absent_source, 'CL92 read it'),
                               ('a CL92 later-test file is gone', _absent_cl92_later_file, 'CL92 read it'), ('a bound source is a link', _link_source, 'T1 needs this file'), ('a directory on the path is a link', _link_inside, 'T1 needs this file')):
        mutate(label, setup, want_stop=stop)()

    @case
    def t_preset_env(fx):
        payload = fx.payload()
        rc, rows, bad, err = ssh_run(fx, payload, env={'CUDA_VISIBLE_DEVICES': '0'})
        d = C.one(rows, 'done')
        check('stop before T1: the session already sets another GPU list', d.get('reached') == 't1_config' and any('already set' in s for s in d.get('stops') or []), d)
    t_preset_env()

    @case
    def t_existing_dir(fx):
        Path(fx.paths['deploy_dir']).mkdir()
        (Path(fx.paths['deploy_dir']) / 'keep').write_text('keep')
        rc, rows, bad, err = ssh_run(fx)
        d = C.one(rows, 'done')
        check('deploy stop: the directory exists: nothing overwritten, T0 and T1 not reached', d.get('reached') == 'deploy' and C.one(rows, 't0_file') == {} and sorted(os.listdir(fx.paths['deploy_dir'])) == ['keep'], d)
    t_existing_dir()

    @case
    def t_deploy_readback(fx):
        fault = "_real_write = os.write\ndef _flip(fd, data):\n    b = bytearray(data)\n    b[0] ^= 1\n    return _real_write(fd, bytes(b))\nos.write = _flip\n"
        rc, rows, bad, err = ssh_run(fx, fault=fault)
        d = C.one(rows, 'done')
        row = [r for r in rows if r.get('section') == 'deploy' and r.get('item') == 'file'][-1]
        check('deploy stop: a read-back difference stops; the file stays', d.get('reached') == 'deploy' and row.get('equal') is False and Path(row['path']).exists(), (d, row))
    t_deploy_readback()

    @case
    def t_deploy_payload_bytes(fx):
        payload = fx.payload()
        name = sorted(payload['deploy']['files'])[0]
        payload['deploy']['files'][name]['b64'] = base64.b64encode(b'other').decode()
        rc, rows, bad, err = ssh_run(fx, payload)
        check('deploy stop: payload bytes differ from the bound SHA: nothing written for it', C.one(rows, 'done').get('reached') == 'deploy' and not Path(fx.paths['deploy_dir'], name).exists(), rows[-1])
    t_deploy_payload_bytes()

    @case
    def t_account(fx):
        payload = fx.payload(account='someone')
        rc, rows, bad, err = ssh_run(fx, payload)
        check('identity stop: nothing deployed', C.one(rows, 'done').get('reached') == 'identity' and not Path(fx.paths['deploy_dir']).exists(), rows[-1])
    t_account()

    @case
    def t_outside_project(fx):
        payload = fx.payload()
        payload['deploy']['dir'] = str(fx.base / 'outside')
        rc, rows, bad, err = ssh_run(fx, payload)
        check('deploy stop: a directory outside the project root is refused', C.one(rows, 'done').get('reached') == 'deploy' and not (fx.base / 'outside').exists(), rows[-1])
    t_outside_project()


@case
def t_gaps_do_not_block(fx):
    """18:26 point 3: incomplete material only later tests use stays a gap; first-read files absent are a gap too."""
    (fx.purelib / R.PRECISION_CHAIN[2]).unlink()
    (fx.purelib / R.PRECISION_CHAIN[3]).chmod(0)
    payload = fx.payload()
    payload['t0']['receipts'][0]['sha256'] = '0' * 64
    Path(payload['t0']['receipts'][1]['path']).unlink()
    rc, rows, bad, err = ssh_run(fx, payload)
    d = C.one(rows, 'done')
    rule = C.one(rows, 't1_config_rule')
    check('gaps: T1 still runs', d.get('t1_returncode') == 0, (d, rule.get('stops'), err[-300:]))
    states = {g['path'].rsplit('site-packages/', 1)[-1]: g['state'] for g in rule['gaps']}
    check('gaps: an absent and an unreadable first-read file are listed with their states', states.get(R.PRECISION_CHAIN[2]) == 'confirmed_absent' and states.get(R.PRECISION_CHAIN[3]) == 'read_failed', states)
    cfg = json.loads(Path(fx.paths['deploy_dir'], 't1/t1_config.json').read_bytes())
    check('gaps: a gap is not bound', R.PRECISION_CHAIN[2] not in cfg['fields']['bound_import_sha256']['value'])
    verdict, code = judged(rows, payload)
    check('gaps: a receipt with another SHA is only registered, content not sent, nothing extracted', verdict['receipts']['0009']['equal_to_registered'] is False and verdict['receipts']['0009']['values'] is None and not any(r.get('section') == 'receipt_content' and r.get('item') == '0009' for r in rows), verdict['receipts']['0009'])
    check('gaps: a missing receipt is confirmed absent, T1 is not blocked', verdict['receipts']['0010']['state'] == 'confirmed_absent' and code == 0, verdict['receipts']['0010'])


@case
def t_receipts(fx):
    payload = fx.payload()
    rc, rows, bad, err = ssh_run(fx, payload)
    verdict, code = judged(rows, payload)
    r = verdict['receipts']['0009']
    check('receipts: SHA equal, content retrieved, sizes found, SHA not found is said as that', r['equal_to_registered'] is True and r['values']['h5']['size']['value'] == 10 and r['values']['h5']['sha256']['state'] == 'not_found' and r['values']['provenance']['sha256']['state'] == 'not_found', r)
    ex = R.extract_receipt_values
    v = ex({'a': {'path': '/x/0.h5', 'sha256': 'a' * 64}, 'b': [{'name': 'provenance.jsonl', 'sha256': 'b' * 64, 'size': 3}]})
    check('extract: path-labelled and name-labelled rows', v['h5']['sha256']['value'] == 'a' * 64 and v['provenance']['sha256']['value'] == 'b' * 64 and v['provenance']['size']['value'] == 3, v)
    v = ex({'h5_sha256': 'a' * 64, 'x': {'h5_sha256': 'c' * 64}})
    check('extract: two different values stay a conflict, no value chosen', v['h5']['sha256']['state'] == 'conflict' and v['h5']['sha256']['value'] is None and len(v['h5']['sha256']['places']) == 2, v)
    v = ex({'h5_sha256': 'short', 'other.h5': 'a' * 64, 'sizes': {'0.h5': 'x'}})
    check('extract: not a SHA, another file, a non-integer size: nothing found', v['h5']['sha256']['state'] == 'not_found' and v['h5']['size']['state'] == 'not_found', v)


@case
def t_t1_nine(fx):
    d = next(fx.purelib.glob('h5py-*.dist-info'))
    shutil.rmtree(d)
    payload = fx.payload()
    rc, rows, bad, err = ssh_run(fx, payload)
    verdict, code = judged(rows, payload)
    kinds = [i['kind'] for i in verdict['t1_environment']['unmatched']]
    check('T1 returns 9: the whole report comes back, one exit 9, no second T1', code == 9 and C.one(rows, 'done').get('t1_returncode') == 9 and kinds == ['metadata_missing'] and sum(1 for r in rows if r.get('section') == 't1_start') == 1, (code, kinds))


@case
def t_t1_import_error(fx):
    Path(fx.paths['unitraj_root'], 'unitraj/utils/__init__.py').write_text("raise RuntimeError('fixture import failure')\n")
    payload = fx.payload()
    rc, rows, bad, err = ssh_run(fx, payload)
    verdict, code = judged(rows, payload)
    stderr = Path(fx.paths['deploy_dir'], 't1/t1.stderr').read_text()
    check('T1 import error: recorded, exit 7, stderr brought back, not retried', code == 7 and 'fixture import failure' in stderr and verdict['t1_end']['returncode'] not in (0, 9, None) and sum(1 for r in rows if r.get('section') == 't1_start') == 1, (code, verdict['t1_end']))
    check('T1 import error: not called an environment issue', verdict['t1_environment'] is None, verdict['t1_environment'])


@case
def t_t1_integrity(fx):
    """A file changes between T0 and T1: the integrity refusal stops, exit 7, the approval table never reaches it."""
    fault = "_orig_t1 = s_t1\ndef s_t1(ctx, config_path, config_sha):\n    with open(T0['purelib'] + '/" + R.CLOSURE_12[0] + "', 'a') as fh:\n        fh.write('# drift')\n    return _orig_t1(ctx, config_path, config_sha)\n"
    payload = fx.payload()
    rc, rows, bad, err = ssh_run(fx, payload, fault=fault)
    verdict, code = judged(rows, payload)
    check('T1 integrity refusal: rc 2 recorded, exit 7', code == 7 and C.one(rows, 'done').get('t1_returncode') == 2 and 'imported files differ' in str(verdict['t1_refused']), (code, verdict['t1_refused'], C.one(rows, 'done')))


@case
def t_t1_wait_limit(fx):
    Path(fx.paths['unitraj_root'], 'unitraj/utils/__init__.py').write_text("import time\ntime.sleep(4)\n")
    payload = fx.payload(wait_seconds=0.5)
    rc, rows, bad, err = ssh_run(fx, payload)
    verdict, code = judged(rows, payload)
    end = C.one(rows, 't1_end')
    alive = Path('/proc/%d' % end['pid']).exists()
    check('T1 wait limit: recorded, exit 7, nothing sent: the process is still there', code == 7 and end.get('wait_limit_passed') is True and end.get('returncode') is None and alive, (code, end, alive))
    import time
    deadline = time.monotonic() + 15
    while Path('/proc/%d' % end['pid']).exists() and time.monotonic() < deadline:
        time.sleep(0.1)


def t_real_payload():
    problems, step2, data, stdin_sha, payload = C.prepare(R.GATE, T5)
    check('real: every binding and the lists hold', not problems, problems[:4])
    check('real: deploy set is the import closure only', sorted(payload['deploy']['files']) == sorted(step2['payload_checks']['deploy_files']) and 'ledger_migration_l2.py' not in payload['deploy']['files'] and 'settle_held.py' not in payload['deploy']['files'], sorted(payload['deploy']['files']))
    check('real: the variables are those of the note', payload['t1']['required_process_env'] == {'PYTHONHASHSEED': '20261006', 'CUDA_VISIBLE_DEVICES': ''}, payload['t1']['required_process_env'])
    check('real: T1 is cpu with an empty table', payload['t1']['approved']['accelerator'] == 'cpu' and payload['t1']['approved']['approved_environment_exceptions'] == [])
    check('real: twelve receipts on the runtime root', len(payload['t0']['receipts']) == 12 and all(r['path'].startswith('/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-') for r in payload['t0']['receipts']))
    groups = {}
    for row in payload['t0']['files']:
        groups[row['group']] = groups.get(row['group'], 0) + 1
    check('real: T0 groups', groups == {'pth': 4, 'source': 11, 'route_chain': 2, 'route_chain_optional': 3, 'purelib_source': 12, 'precision_chain': 6}, groups)
    check('real: the deploy directory is new under the project code root', payload['deploy']['dir'] == '/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL98_entry_rev4_t1')
    check('real: the first-read list has no CL92 value, the rest all have one', all(r['cl92_sha256'] is None for r in payload['t0']['files'] if r['group'] in ('precision_chain', 'route_chain', 'route_chain_optional')) and all(r['cl92_sha256'] for r in payload['t0']['files'] if r['group'] not in ('precision_chain', 'route_chain', 'route_chain_optional')))
    check('real: the SSH command names no path but the interpreter', not any('task_CL98' in a or 'unitraj_root' in a for a in C.SSH))


def rule_ns(fx):
    ns = {'__name__': 'rule_under_test', 'PAYLOAD_B64': base64.b64encode(json.dumps(fx.payload()).encode()).decode()}
    exec(compile(R.GATE.remote_script.read_bytes(), 'remote', 'exec'), ns)
    return ns


@case
def t_rule_pure(fx):
    """The generation rule as a function, each condition alone (prompt A4)."""
    ns = rule_ns(fx)
    payload = fx.payload()
    approved = payload['t1']['approved']
    rows = {}
    for spec in payload['t0']['files']:
        got = spec.get('cl92_sha256') or 'c' * 64
        rows[spec['path']] = {'path': spec['path'], 'group': spec['group'], 'rel': spec['rel'], 'cl92_sha256': spec.get('cl92_sha256'), 'sha256': got, 'complete': True, 'state': 'present'}
    scan = {'complete': True, 'pth_names': sorted(R.ACCEPTED_PTH)}
    env = {k: {'state': 'unset'} for k in approved['required_process_env']}
    code = {'train_entry.py': 'd' * 64}

    def call(**over):
        args = dict(approved=approved, rows=rows, scan=scan, env=env, code=code, seen=approved['interpreter_path'])
        args.update(over)
        return ns['t1_config'](TEMPLATE, args['approved'], args['rows'], args['scan'], args['env'], args['code'], args['seen'])
    doc, stops, record = call()
    check('rule: good inputs fill the config', doc is not None and not stops and doc['fields']['run_phase']['value'] == 'server_test' and doc['fields']['approved_environment_exceptions']['value'] == [], stops)
    check('rule: only first reads are listed as first reads', len(record['first_read']) == len(R.PRECISION_CHAIN) + len(R.ROUTE_CHAIN) + len(R.ROUTE_CHAIN_OPTIONAL), record['first_read'])
    check('rule: deterministic', ns['config_bytes'](call()[0]) == ns['config_bytes'](doc))
    check('rule: the template is not changed in place', TEMPLATE['fields']['run_phase']['value'] == '__PENDING_DECISION__')

    def stopped(label, want, **over):
        d, st, _ = call(**over)
        check('rule stops: ' + label, d is None and any(want in x for x in st), st)
    stopped('a nonempty approval table', 'must be empty', approved=dict(approved, approved_environment_exceptions=[{'kind': 'x'}]))
    stopped('accelerator gpu', 'accelerator cpu', approved=dict(approved, accelerator='gpu'))
    stopped('another phase', 'accelerator cpu', approved=dict(approved, run_phase='formal'))
    stopped('another interpreter', 'running interpreter', seen='/other/python')
    stopped('an incomplete .pth listing', 'not complete', scan={'complete': False, 'pth_names': []})
    stopped('no listing at all', 'not complete', scan=None)
    stopped('a preset hash seed', 'already set', env={'PYTHONHASHSEED': {'state': 'set', 'value': '0'}})
    no_import = {k: dict(v, sha256=None, complete=False, state='read_failed') if v['group'] in ('purelib_source', 'precision_chain') else v for k, v in rows.items()}
    stopped('no bound import file complete', 'no bound import file', rows=no_import)
    no_base = {k: v for k, v in rows.items() if v['rel'] != R.BASE_DATASET_REL}
    stopped('no base_dataset row', 'base_dataset', rows=no_base)
    no_pth = {k: v for k, v in rows.items() if v['rel'] != R.ACCEPTED_PTH[0]}
    stopped('a .pth row missing', '.pth files are not all bound', rows=no_pth)
    ok_env = {k: {'state': 'set', 'value': v} for k, v in approved['required_process_env'].items()}
    check('rule: variables already equal do not stop', call(env=ok_env)[0] is not None)
    target = Path(fx.base, 'exists.txt')
    target.write_bytes(b'keep')
    try:
        ns['write_exclusive'](str(target), b'other', 0o444)
        raised = False
    except FileExistsError:
        raised = True
    check('deploy: an existing file is never overwritten', raised and target.read_bytes() == b'keep')
    rows2 = [{'section': 'receipt', 'item': '0009', 'equal_to_registered': False, 'registered_sha256': 'a' * 64, 'sha256': 'b' * 64},
             {'section': 'receipt_content', 'item': '0009', 'part': 0, 'parts': 1, 'b64': base64.b64encode(b'{"h5_sha256": "%s"}' % (b'a' * 64)).decode()}]
    table, _ = R.read_receipts(rows2)
    check('receipts: another SHA extracts nothing, even with content present', table['0009']['values'] is None, table)


@case
def t_route_natten(fx):
    """The real failure of attempt_01 on a file the route does run: still rc 1 with the real message, exit 7, nothing stood in for it."""
    p = Path(fx.paths['unitraj_root'], 'unitraj/models/autobot/autobot.py')
    p.write_text('from natten import NeighborhoodAttention1D\n\n\nclass AutoBotEgo:\n    pass\n')
    fx.cl92[fx.paths['unitraj_root'] + '/unitraj/models/autobot/autobot.py'] = sha(p.read_bytes())
    payload = fx.payload()
    rc, rows, bad, err = ssh_run(fx, payload)
    verdict, code = judged(rows, payload)
    stderr = Path(fx.paths['deploy_dir'], 't1/t1.stderr').read_text()
    check('route: a missing dependency in the chain is rc 1, exit 7, the real message', code == 7 and C.one(rows, 'done').get('t1_returncode') == 1 and "No module named 'natten'" in stderr and verdict['t1_environment'] is None, (code, stderr[-400:]))


@case
def t_route_full_init_not_run(fx):
    """attempt_01 died inside the full init.  SMART and FMAE are not even in this tree; a run of the real init bytes would fail on the first line."""
    payload = fx.payload()
    rc, rows, bad, err = ssh_run(fx, payload)
    verdict, code = judged(rows, payload)
    check('route: the real full init bytes are in place and T1 still returns 0', code == 0 and sha(Path(fx.paths['unitraj_root'], 'unitraj/datasets/__init__.py').read_bytes()) == '0e80f3215659857ea89608bbacfd5a1917e890d8a0bd28997efea3eaac065485', (code, err[-300:]))


@case
def t_route_root_init(fx):
    Path(fx.paths['unitraj_root'], 'unitraj/__init__.py').write_text("raise RuntimeError('root init ran')\n")
    payload = fx.payload()
    rc, rows, bad, err = ssh_run(fx, payload)
    verdict, code = judged(rows, payload)
    stderr = Path(fx.paths['deploy_dir'], 't1/t1.stderr').read_text()
    check('route: a root init file stops T1 at rc 2, exit 7, and does not run', code == 7 and C.one(rows, 'done').get('t1_returncode') == 2 and 'initialization file appeared' in str(verdict['t1_refused']) and 'root init ran' not in stderr, (code, verdict['t1_refused'], stderr[-300:]))


@case
def t_route_optional_absent(fx):
    Path(fx.paths['unitraj_root'], 'unitraj/models/autobot/__init__.py').unlink()
    payload = fx.payload()
    rc, rows, bad, err = ssh_run(fx, payload)
    rule = C.one(rows, 't1_config_rule')
    verdict, code = judged(rows, payload)
    check('route: an optional init that is absent is recorded and T1 goes on', code == 0 and rule['route_chain_optional_absent'] == ['unitraj/models/autobot/__init__.py'], (code, rule.get('stops'), err[-300:]))


@case
def t_route_optional_unreadable(fx):
    Path(fx.paths['unitraj_root'], 'unitraj/utils/__init__.py').chmod(0)
    payload = fx.payload()
    rc, rows, bad, err = ssh_run(fx, payload)
    d = C.one(rows, 'done')
    check('route: an optional init that cannot be read stops before T1', d.get('t1_run') is False and any('T1 needs this file' in s for s in d.get('stops') or []), d)


@case
def t_route_required_absent(fx):
    Path(fx.paths['unitraj_root'], 'unitraj/datasets/types.py').unlink()
    payload = fx.payload()
    rc, rows, bad, err = ssh_run(fx, payload)
    d = C.one(rows, 'done')
    check('route: a required route file absent stops before T1', d.get('t1_run') is False and any('T1 needs this file' in s for s in d.get('stops') or []), d)


@case
def t_route_bypassed_changed(fx):
    p = Path(fx.paths['unitraj_root'], 'unitraj/models/__init__.py')
    p.write_text('# changed\n')
    fx.cl92[fx.paths['unitraj_root'] + '/unitraj/models/__init__.py'] = sha(p.read_bytes())
    payload = fx.payload()
    rc, rows, bad, err = ssh_run(fx, payload)
    verdict, code = judged(rows, payload)
    check('route: a bypassed init that differs from the entry stops T1 at rc 2', code == 7 and C.one(rows, 'done').get('t1_returncode') == 2 and 'bypassed unitraj/models/__init__.py' in str(verdict['t1_refused']), (code, verdict['t1_refused']))


@case
def t_route_package_link_after_t0(fx):
    """A package directory swapped for a link between T0 and T1: T0 could not see it, the entry must."""
    fault = ("import shutil as _sh\n_orig_t1 = s_t1\ndef s_t1(ctx, config_path, config_sha):\n    _sh.move(%r, %r)\n    os.symlink(%r, %r)\n    return _orig_t1(ctx, config_path, config_sha)\n"
             % (fx.paths['unitraj_root'] + '/unitraj/datasets', str(fx.base / 'moved_datasets'), str(fx.base / 'moved_datasets'), fx.paths['unitraj_root'] + '/unitraj/datasets'))
    payload = fx.payload()
    rc, rows, bad, err = ssh_run(fx, payload, fault=fault)
    verdict, code = judged(rows, payload)
    check('route: a package directory that became a link stops T1 at rc 2', code == 7 and C.one(rows, 'done').get('t1_returncode') == 2 and 'leads out of the root' in str(verdict['t1_refused']), (code, verdict['t1_refused'], err[-300:]))


@case
def t_route_link_is_refused(fx):
    """entry_env alone, on real links; Windows cannot make them here."""
    import importlib.util
    sys.path.insert(0, str(fx.src))
    spec = importlib.util.spec_from_file_location('entry_env_under_test', fx.src / 'entry_env.py')
    env = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(env)
    sys.path.remove(str(fx.src))
    root = fx.base / 'link_root'
    other = fx.base / 'link_other'
    other.mkdir()
    root.mkdir()
    (root / 'unitraj').symlink_to(other)
    module = type(sys)('unitraj')
    module.__path__ = [str(root / 'unitraj')]
    check('route: a link inside the root leading out is refused', 'leads out of the root' in str(env.unitraj_package_problem(module, str(root))), env.unitraj_package_problem(module, str(root)))
    plain = fx.base / 'plain_root'
    (plain / 'unitraj').mkdir(parents=True)
    good = type(sys)('unitraj')
    good.__path__ = [str(plain / 'unitraj')]
    check('route: the same check passes a real directory', env.unitraj_package_problem(good, str(plain)) is None, env.unitraj_package_problem(good, str(plain)))


GROUPS = {'route': [t_route_natten, t_route_full_init_not_run, t_route_root_init, t_route_optional_absent, t_route_optional_unreadable, t_route_required_absent, t_route_bypassed_changed, t_route_package_link_after_t0, t_route_link_is_refused], 'full': [t_full_path], 'stops': [t_stops], 'gaps': [t_gaps_do_not_block, t_receipts], 't1': [t_t1_nine, t_t1_import_error, t_t1_integrity, t_t1_wait_limit], 'real': [t_real_payload, t_rule_pure]}


def main():
    out = sys.argv[1]
    groups = sys.argv[2:] or list(GROUPS)
    for g in groups:
        for fn in GROUPS[g]:
            try:
                fn()
            except Exception:
                import traceback
                check(fn.__name__ + ' raised', False, traceback.format_exc()[-1400:])
    failed = [c for c in CHECKS if not c['ok']]
    Path(out).write_text(json.dumps({'groups': groups, 'total': len(CHECKS), 'failed': len(failed), 'failures': failed, 'checks': CHECKS}, indent=1, ensure_ascii=False), encoding='utf-8')
    print('%d checks, %d failed' % (len(CHECKS), len(failed)))
    for c in failed:
        print('FAIL', ascii(c['check']), ascii(c['detail'])[:800])
    return 1 if failed else 0


if __name__ == '__main__':
    raise SystemExit(main())
