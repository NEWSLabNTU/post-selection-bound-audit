"""CL v0.98 route A, the next T0 + T1 runner: copy of run_t0t1.py (57a0fca0...) for the rev4 entry (note dc8fa0db...).  One SSH, stop points inside.  Not to be called with --confirmed before this server step has its own approval.
argv: run_t1_r2.py "<approval line>" [--confirmed "<the words of the approval>"]
Exit: 0 T1 returned 0 and its report fits this observation; 9 T1 returned 9 (an environment observation with no exact entry: the full report is brought back for one decision, nothing is retried); 6 a stop point
before T1 (identity, deploy, config rule): T1 did not run; 7 T1 ran and returned something else, or passed its wait limit, or its report does not fit; 1 the SSH result is not clear (remote_completion_unknown); 2 argv;
3 local check; 4 attempt exists; 5 stopped at the local listing.  Exit 0 is not a compatibility, repeatability or training statement."""
import ast
import base64
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import runner_common_cl98 as C  # noqa: E402

APPROVAL_LINE = '批准 CL v0.98：路线 A T0＋T1 服务器执行'
EXPECTED_STDIN_SHA = 'f0c319743878487700a0fdbd855791af84f3aebc605b462c3c0fd2ca7c635738'
SSH_TIMEOUT_S = 3600  # a limit on the wait, not a forecast; proposed in T0T1_EXECUTION_REQUEST_DRAFT.md
REV4_SRC_REL = 'cl98_server_test_d0_tools/route_a/rev4/src'
TEMPLATE_REL = 'cl98_server_test_d0_tools/route_a/rev4/RUN_CONFIG_TEMPLATE_v2.json'
TEMPLATE_SHA = 'a6bcef9c519e7712fd897f6bfecd816ebdd68467df1ee603ae675a77c2c3bbaf'
CL92_STDOUT_REL = 'cl92_server_env_read/evidence/server_env_read/metadata/attempt_01/stdout.jsonl'
CL92_STDOUT_SHA = '6614a79efc7fca22d0ae4ca8e1149f001aae7ab3e6a6827457d0d6279a98ba99'
CLOSURE_REL = 'cl94_ledger_a_entrypoint_rev/SOURCE_CLOSURE_LIST_DRAFT.md'
FREEZE_REL = 'cl93_registration_fill/TRAINING_SET_FREEZE_v5_DRAFT.md'
BINDINGS = (
    ('cl98_server_test_d0_tools/APPROVAL_NOTE_CL_v0_98.md', '366c7006a36c2bf2b4271a9b62e0c7c54a74811e69ecfaae3e5cf09049df4073'),
    ('cl98_server_test_d0_tools/RULINGS_2026-10-31_1811_cl98_scope.md', '3479f038e4f3b2f734f839830e75afe9da782d54c22771daad6ede8a8eea6868'),
    ('cl98_server_test_d0_tools/PROMPT_CL_v0_98_server_test_d0_tools_local.md', 'e08c56bac50cd02c570fc64a817350e2b3a0257d4a22975cce6a0448dca658fd'),
    ('cl94_ledger_a_entrypoint_rev/rev2/DELIVERY_MANIFEST_rev2.sha256', 'a1c7d508e5a6f89abf0a2f71f48ceb2eaa8d42d81d4438b5de72f37b209a4b54'),
    ('cl94_ledger_a_entrypoint_rev/rev2/SERVER_TEST_PLAN_CL94_v2.md', 'ab1b875d4d36a372d14b764db0481ca767e08afbb31cfbdfe31ecc67a6d75b03'),
    ('plan_2026-10-31_first_training/RULINGS_2026-10-31_1552_baseline.md', '0f50db412e0c5f96e7f272f126196e010810e98eb9f24f43b91bfadf2f94f0ca'),
    ('cl98_server_test_d0_tools/APPROVAL_NOTE_CL_v0_98_routeA_D0pre.md', 'dc8fa0dbfc7b46360cf2cd2dfbe7ad332972650365f5ff27797060f3f8f0f15b'),
    ('cl98_server_test_d0_tools/T0T1_REPORT_CL_v0_98.md', 'd8ce5e058428f9539197ea0f98de7507b709b74b2bb4228ecb069b1a8cda728a'),
    (CL92_STDOUT_REL, CL92_STDOUT_SHA),
    (CLOSURE_REL, '0bdc857182869899346e7f4740e10363d767f5c2b61663a0926b5c78beeb20c9'),
    (FREEZE_REL, '2ce0f9167c816934389482618fb0ff1cd6edce2ba1c009e53288f8fc7795a0fc'),
    (TEMPLATE_REL, TEMPLATE_SHA),
    ('cl97_0001_accept_g1_g3/runner_common_cl97.py', 'f57be496935d271b536ecf389de470912cb40b9ff58fe51724b27f298fa9661b'),
    ('cl97_0001_accept_g1_g3/remote_lib_cl97.py', 'e924262a6017ac327cf00fd30a3086066b28da4ac2bed04ca73b019d233060cc'),
)
PROJECT_ROOT = '/mnt/disk1/thsxw/unitraj_av2_v1'
PATHS = {'project_root': PROJECT_ROOT, 'interpreter': PROJECT_ROOT + '/env/miniforge3/envs/unitraj_cu128/bin/python',
         'purelib': PROJECT_ROOT + '/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages',
         'unitraj_root': PROJECT_ROOT + '/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch',
         'deploy_dir': PROJECT_ROOT + '/code/task_CL98_entry_rev4_t1', 'receipt_root': PROJECT_ROOT + '/runtime/task_CL75_h5_serial'}
ACCEPTED_PTH = ('__editable__.metadrive_simulator-0.4.3.pth', '__editable__.scenarionet-0.0.1.pth', '_cuda_bindings_redirector.pth', 'distutils-precedence.pth')
T1_ENV = {'PYTHONHASHSEED': '20261006', 'CUDA_VISIBLE_DEVICES': ''}  # approval note point 2: for this import check only, not a training configuration
T1_WAIT_SECONDS, T1_POLL_SECONDS = 1800, 1  # proposed
CAPS = {'other': 2 << 20, 'receipt': 2 << 20, 't1_output': 8 << 20}  # proposed
PURELIB_ENTRY_CAP = 200000
CLOSURE_12 = ('pytorch_lightning/callbacks/model_checkpoint.py', 'pytorch_lightning/trainer/connectors/callback_connector.py', 'pytorch_lightning/trainer/connectors/checkpoint_connector.py',
              'pytorch_lightning/utilities/data.py', 'lightning_fabric/utilities/seed.py', 'lightning_fabric/utilities/data.py', 'lightning_fabric/plugins/io/torch_io.py', 'torch/utils/data/sampler.py',
              'torch/utils/data/distributed.py', 'torch/optim/lr_scheduler.py', 'torch/optim/adam.py', 'torch/serialization.py')
PRECISION_CHAIN = ('pytorch_lightning/trainer/connectors/accelerator_connector.py', 'pytorch_lightning/plugins/precision/precision.py', 'pytorch_lightning/strategies/strategy.py',
                   'pytorch_lightning/strategies/single_device.py', 'lightning_fabric/connector.py', 'lightning_fabric/plugins/precision/precision.py')  # plan v2 T0 table; all but the first are inferred locations
RECEIPTS = (('0009', 'd06936419f02b036425f5b593be646bfa22d967c2bced8b40c43b8475de7eaba'), ('0010', 'acf035d72d1a056bd99e461b0a2d144232fff7a22801e215bd5c80f926e8bcc4'),
            ('0011', 'c76028dd05e65aa7e3a9a63853ffe590c95d78855b99f7e9728b3b5c8923ef7b'), ('0012', '2635996c6e18e96a0287d3141521807818591c744d144cce119e3d706fcdd6c7'),
            ('0013', 'f64ef8eac9d9936da0912a29561ee4a99989bca94d2df2ccbfb8834bd0c623d5'), ('0014', '970a11900cb93182fb4c1b4df33f2c1fd4231d63f86b526112d265540c83a3db'),
            ('0015', 'c5ee5ee1e7efbc65d1acdb3a0b5517f5f3a55b161cb32394a54a2108a111b280'), ('0016', 'c3490a6ac071fb8ae534e62c6023f539b8c5e20d1905824176d6d35fd064637f'),
            ('0017', '122842c4bbe3882ced1d4d667e1a889f53f2c0e7024ca0d7d500f7e76e7ad064'), ('0018', '06f9b62a5d4cc1a84f13f77a04e7d172164c37ef47a528a3d061aa62ffe57ee6'),
            ('0019', '15e76a2a026e3c8859feb0f60b59f9885d26ca5cf4c1adad3978d84aee229d78'), ('0020', 'f0a440361bd6189f555a31d575d22b4b43d5090c4ba38e9543aa0edc9c480ee7'))
RECEIPT_TEMPLATE = 'train-s02-batch-%s/run-1793170699599229445/BATCH_RECEIPT.json'
BASE_DATASET_REL = 'unitraj/datasets/base_dataset.py'
ROUTE_CHAIN = ('unitraj/datasets/types.py', 'unitraj/utils/visualization.py')  # the route runs them and CL92 never read them: first reads, T1 stops without them
ROUTE_CHAIN_OPTIONAL = ('unitraj/models/autobot/__init__.py', 'unitraj/models/base_model/__init__.py', 'unitraj/utils/__init__.py')  # the local copy has them, empty; the server was not read for them.  Absent is a recorded fact; present is bound
ALLOWED = (('os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)', 1), ('os.open(out_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)', 1), ('os.open(err_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)', 1),
           ('os.mkdir(DDIR, 0o755)', 1), ('os.mkdir(T1DIR, 0o755)', 1), ('os.write(fd, data[done:])', 1), ('os.fsync(fd)', 1), ('os.fchmod(fd, mode)', 1), ('os.close(fd)', 1), ('os.close(out_fd)', 1), ('os.close(err_fd)', 1))
COUNTS = {'subprocess.Popen(': 2, 'start_new_session=True': 1, 'stdin=subprocess.DEVNULL': 2, 'socket.socket(': 0, 'sqlite3': 0}
ENTRY_ROOTS = ('train_entry', 'entry_launcher')
GATE_NAME = 't0t1_r2'


def import_closure(src_dir):
    """The files the entry and the launcher really import from the source directory: what is deployed, and nothing else of rev3."""
    seen, todo = set(), list(ENTRY_ROOTS)
    while todo:
        name = todo.pop()
        path = Path(src_dir) / (name + '.py')
        if name in seen or not path.is_file():
            continue
        seen.add(name)
        for node in ast.walk(ast.parse(path.read_text(encoding='utf-8'))):
            if isinstance(node, ast.Import):
                todo += [a.name for a in node.names]
            elif isinstance(node, ast.ImportFrom) and node.module:
                todo.append(node.module)
    return sorted(n + '.py' for n in seen)


def cl92_map(raw):
    """{absolute path: SHA} of every file row CL92 read completely."""
    out = {}
    for line in raw.decode('utf-8').splitlines():
        row = json.loads(line)
        if row.get('kind') in ('startup_file', 'site_file', 'site_text_file', 'source_file') and row.get('complete') is True and row.get('sha256'):
            out[row['path']] = row['sha256']
    return out


def source_rels(cl92, unitraj_root):
    prefix = unitraj_root + '/'
    return sorted(p[len(prefix):] for p in cl92 if p.startswith(prefix))


def t0_files(paths, cl92):
    """Every T0 read, named: its group says who needs it.  pth and source: T1 itself; purelib_source and precision_chain: T2 onward, or the bound import list."""
    rows = []
    for name in ACCEPTED_PTH:
        path = paths['purelib'] + '/' + name
        rows.append({'path': path, 'rel': name, 'group': 'pth', 'cl92_sha256': cl92.get(path)})
    for rel in source_rels(cl92, paths['unitraj_root']):
        path = paths['unitraj_root'] + '/' + rel
        rows.append({'path': path, 'rel': rel, 'group': 'source', 'cl92_sha256': cl92[path]})
    for group, rels in (('route_chain', ROUTE_CHAIN), ('route_chain_optional', ROUTE_CHAIN_OPTIONAL)):
        for rel in rels:
            rows.append({'path': paths['unitraj_root'] + '/' + rel, 'rel': rel, 'group': group, 'cl92_sha256': None})
    for rel in CLOSURE_12:
        path = paths['purelib'] + '/' + rel
        rows.append({'path': path, 'rel': rel, 'group': 'purelib_source', 'cl92_sha256': cl92.get(path)})
    for rel in PRECISION_CHAIN:
        path = paths['purelib'] + '/' + rel
        rows.append({'path': path, 'rel': rel, 'group': 'precision_chain', 'cl92_sha256': cl92.get(path)})
    return rows


def deploy_files(src_dir):
    out = {}
    for name in import_closure(src_dir):
        data = (Path(src_dir) / name).read_bytes()
        out[name] = {'b64': base64.b64encode(data).decode('ascii'), 'sha256': C.sha(data)}
    return out


def make_payload(paths, cl92, template, src_dir, script_sha, account=C.ACCOUNT, hostname=C.HOSTNAME, wait_seconds=T1_WAIT_SECONDS, poll_seconds=T1_POLL_SECONDS, caps=None, receipts=None):
    return {'tool_version': C.TOOL_VERSION, 'gate': GATE_NAME, 'account': account, 'hostname': hostname, 'python': paths['interpreter'], 'project_root': paths['project_root'], 'remote_script_sha256': script_sha,
            'deploy': {'dir': paths['deploy_dir'], 't1_subdir': 't1', 'config_name': 't1_config.json', 'files': deploy_files(src_dir)},
            't0': {'files': t0_files(paths, cl92), 'purelib': paths['purelib'], 'purelib_entry_cap': PURELIB_ENTRY_CAP,
                   'receipts': receipts if receipts is not None else [{'batch': b, 'sha256': s, 'path': paths['receipt_root'] + '/' + RECEIPT_TEMPLATE % b} for b, s in RECEIPTS]},
            't1': {'interpreter': paths['interpreter'], 'required_process_env': dict(T1_ENV), 'wait_seconds': wait_seconds, 'poll_seconds': poll_seconds, 'template': template,
                   'approved': {'run_phase': 'server_test', 'accelerator': 'cpu', 'approved_environment_exceptions': [], 'interpreter_path': paths['interpreter'], 'purelib': paths['purelib'],
                                'unitraj_root': paths['unitraj_root'], 'required_process_env': dict(T1_ENV), 'accepted_pth': list(ACCEPTED_PTH), 'base_dataset_rel': BASE_DATASET_REL}},
            'caps': dict(caps or CAPS)}


def binding_checks(root):
    """The lists above against their sources, so a typed value cannot pass unnoticed: closure list rows, CL92 rows, the registered receipt table, the deployed file set."""
    problems = []
    cl92 = cl92_map((root / CL92_STDOUT_REL).read_bytes())
    closure = (root / CLOSURE_REL).read_text(encoding='utf-8')
    for rel in CLOSURE_12:
        row = next((l for l in closure.splitlines() if '`%s`' % rel in l), '')
        path = PATHS['purelib'] + '/' + rel
        if cl92.get(path) is None or cl92[path] not in row:
            problems.append('%s: closure list and CL92 differ' % rel)
    for name in ACCEPTED_PTH:
        if PATHS['purelib'] + '/' + name not in cl92:
            problems.append('%s: no CL92 row' % name)
    if BASE_DATASET_REL not in source_rels(cl92, PATHS['unitraj_root']):
        problems.append('base_dataset has no CL92 row under the unitraj root')
    freeze = (root / FREEZE_REL).read_text(encoding='utf-8')
    for batch, want in RECEIPTS:
        rows = [l for l in freeze.splitlines() if want in l]
        if len(rows) != 1 or (RECEIPT_TEMPLATE % batch) not in rows[0] or ('| %s |' % batch) not in rows[0]:
            problems.append('receipt %s: path and SHA are not on one row of the freeze draft' % batch)
    if any(rel in cl92 for rel in PRECISION_CHAIN):
        problems.append('a resolution-chain file has a CL92 row; it would not be a first read')
    constants = entry_constants(root / REV4_SRC_REL / 'train_entry.py')
    for rel, want in constants['BYPASSED_INIT_SHA256'].items():
        if cl92.get(PATHS['unitraj_root'] + '/' + rel) != want:
            problems.append('%s: the entry and CL92 differ' % rel)
    for rel in constants['AUTOBOT_CHAIN_FILES']:
        if PATHS['unitraj_root'] + '/' + rel not in cl92 and rel not in ROUTE_CHAIN:
            problems.append('%s: the route needs it and neither CL92 nor this T0 reads it' % rel)
    closure_files = import_closure(root / REV4_SRC_REL)
    if 'train_entry.py' not in closure_files or 'entry_launcher.py' not in closure_files:
        problems.append('the entry files are not in the deploy set')
    return problems, {'cl92_rows': len(cl92), 'deploy_files': closure_files, 'source_rels': source_rels(cl92, PATHS['unitraj_root'])}


def entry_constants(path):
    """The route's two fixed lists, read from the entry's own text, so these checks and the entry cannot drift apart."""
    tree = ast.parse(path.read_text(encoding='utf-8'))
    wanted = ('BYPASSED_INIT_SHA256', 'AUTOBOT_CHAIN_FILES')
    return {n.targets[0].id: ast.literal_eval(n.value) for n in tree.body if isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', None) in wanted}


def build_payload(root, script_sha):
    problems, extra = binding_checks(root)
    template = json.loads((root / TEMPLATE_REL).read_bytes().decode('utf-8'))
    cl92 = cl92_map((root / CL92_STDOUT_REL).read_bytes())
    return make_payload(PATHS, cl92, template, root / REV4_SRC_REL, script_sha), problems, extra


# ---------------------------------------------------------------- what came back

SHA_RE = re.compile(r'^[0-9a-f]{64}$')
RECEIPT_TARGETS = {'0.h5': 'h5', 'provenance.jsonl': 'provenance'}


def extract_receipt_values(doc):
    """Every place this receipt states a SHA or a size of 0.h5 or provenance.jsonl, with its JSON path.  It names what is there: none found stays not_found, more than one value stays conflict, nothing is filled in."""
    found = {'h5': {'sha256': [], 'size': []}, 'provenance': {'sha256': [], 'size': []}}

    def note(which, kind, path, value):
        found[which][kind].append({'json_path': path, 'value': value})

    def walk(node, path):
        if isinstance(node, dict):
            label = next((node[k] for k in ('path', 'name', 'rel', 'relative_path') if isinstance(node.get(k), str)), None)
            base = label.rsplit('/', 1)[-1] if label else None
            if base in RECEIPT_TARGETS and isinstance(node.get('sha256'), str) and SHA_RE.match(node['sha256']):
                note(RECEIPT_TARGETS[base], 'sha256', path + '.sha256', node['sha256'])
            if base in RECEIPT_TARGETS and type(node.get('size')) is int:
                note(RECEIPT_TARGETS[base], 'size', path + '.size', node['size'])
            for key, value in node.items():
                here = '%s.%s' % (path, key)
                if key in ('h5_sha256', 'provenance_sha256') and isinstance(value, str) and SHA_RE.match(value):
                    note('h5' if key.startswith('h5') else 'provenance', 'sha256', here, value)
                elif key in RECEIPT_TARGETS and isinstance(value, str) and SHA_RE.match(value):
                    note(RECEIPT_TARGETS[key], 'sha256', here, value)
                elif key in RECEIPT_TARGETS and type(value) is int:
                    note(RECEIPT_TARGETS[key], 'size', here, value)
                walk(value, here)
        elif isinstance(node, list):
            for i, value in enumerate(node):
                walk(value, '%s[%d]' % (path, i))
    walk(doc, '$')
    out = {}
    for which, kinds in found.items():
        out[which] = {}
        for kind, rows in kinds.items():
            values = sorted({r['value'] for r in rows})
            out[which][kind] = {'state': 'not_found' if not values else 'found' if len(values) == 1 else 'conflict', 'value': values[0] if len(values) == 1 else None, 'places': rows}
    return out


def join_parts(rows, section):
    """{label: bytes}; a label with a missing part stays out."""
    parts = {}
    total = {}
    for r in rows:
        if r.get('section') == section:
            parts.setdefault(r['item'], {})[r['part']] = r['b64']
            total[r['item']] = r['parts']
    return {k: b''.join(base64.b64decode(v[i]) for i in range(total[k])) for k, v in parts.items() if set(v) == set(range(total[k]))}


def read_receipts(rows):
    """Registered SHA first, then the values; a different SHA is only registered."""
    contents = join_parts(rows, 'receipt_content')
    table = {}
    for row in [r for r in rows if r.get('section') == 'receipt']:
        batch = row['item']
        entry = {k: row.get(k) for k in ('path', 'state', 'size', 'complete', 'cap_hit', 'sha256', 'registered_sha256', 'equal_to_registered', 'incomplete_reason', 'error')}
        data = contents.get(batch)
        if row.get('equal_to_registered') is True and data is not None and C.sha(data) == row.get('registered_sha256'):
            try:
                doc = json.loads(data.decode('utf-8'))
                entry.update(values=extract_receipt_values(doc), receipt_status=doc.get('status'), receipt_token=doc.get('token'))
            except ValueError as exc:
                entry['parse_error'] = repr(exc)
        else:
            entry['values'] = None
        table[batch] = entry
    return table, contents


def t1_report(stdout_bytes):
    """The entry prints one JSON object last; anything else is said as that."""
    if stdout_bytes is None:
        return None, 'no complete T1 stdout'
    lines = [l for l in stdout_bytes.decode('utf-8', 'replace').splitlines() if l.startswith('{')]
    if not lines:
        return None, 'T1 stdout has no JSON line'
    try:
        return json.loads(lines[-1]), None
    except ValueError as exc:
        return None, repr(exc)


def t1_fit(report, config_sha, env, interpreter):
    """Whether a rc 0 report is about this config, this launcher and these variables, with no CUDA runtime call recorded.  True / False per item."""
    launch = report.get('launch_record') or {}
    startup_env = (report.get('startup') or {}).get('env') or {}
    runtime = (report.get('import_report') or {}).get('runtime_api') or {}
    environment = report.get('environment') or {}
    checks = {'status_stopped_after_imports': report.get('status') == 'stopped_after_imports', 'not_continuable_false': report.get('not_continuable') is False,
              'launch_record_config': launch.get('config_sha256') == config_sha, 'launch_record_interpreter': launch.get('interpreter_path') == interpreter, 'launch_args_only_B': launch.get('interpreter_args') == ['-B'],
              'env_as_required_at_first_line': all((startup_env.get(k) or {}).get('value') == v for k, v in env.items()),
              'env_as_recorded_by_launcher': all(((launch.get('required_process_env') or {}).get(k) or {}).get('value') == v for k, v in env.items()),
              'static_build_string_read': 'torch.version.cuda' in runtime, 'no_runtime_api_call_recorded': 'cudnn.version' not in runtime and 'cuda.is_available' not in runtime,
              'no_environment_issue': environment.get('raw_issues') == [] and environment.get('unmatched') == [], 'no_sha_problem': (report.get('import_report') or {}).get('sha_problems') == []}
    checks.update(route_fit(report))
    return checks


def route_fit(report):
    """Whether the report really came through the fixed route.  It says which files ran; it does not say the numbers are right."""
    imports = report.get('import_report') or {}
    route = imports.get('autobot_route') or {}
    package = (imports.get('modules') or {}).get('unitraj') or {}
    bypassed = route.get('bypassed_init') or {}
    loaded = route.get('loaded') or {}
    return {'route_is_autobot': route.get('model_name') == 'autobot', 'route_two_inits_not_executed': len(bypassed) == 2 and all(r.get('executed') is False for r in bypassed.values()),
            'route_chain_loaded': 'unitraj.datasets.autobot_dataset' in loaded and 'unitraj.models.autobot.autobot' in loaded,
            'unitraj_is_a_namespace_with_one_path': package.get('file') is None and len(package.get('search_path') or []) == 1}


def judge(rows, payload, result, ev, adir):
    done = result.get('done') or {}
    files = adir / 'files'
    files.mkdir(exist_ok=True)
    contents = join_parts(rows, 't0_content')
    t0_rows = [r for r in rows if r.get('section') == 't0_file']
    t0_table = []
    (files / 't0').mkdir(exist_ok=True)
    for row in t0_rows:
        data = contents.get(row['path'])
        saved = data is not None and C.sha(data) == row.get('sha256')
        if saved:
            (files / 't0' / row['path'].lstrip('/').replace('/', '__')).write_bytes(data)
        t0_table.append(dict({k: row.get(k) for k in ('path', 'group', 'rel', 'state', 'size', 'complete', 'sha256', 'cl92_sha256', 'first_read', 'equal_to_cl92', 'incomplete_reason', 'error')}, content_saved=saved))
    receipts, receipt_data = read_receipts(rows)
    (files / 'receipts').mkdir(exist_ok=True)
    for batch, data in receipt_data.items():
        (files / 'receipts' / ('BATCH_RECEIPT_%s.json' % batch)).write_bytes(data)
    config = join_parts(rows, 't1_config_content').get('config')
    cfg_row = C.one(rows, 't1_config')
    config_sha = cfg_row.get('sha256')
    config_ok = config is not None and C.sha(config) == config_sha
    if config_ok:
        (files / 't1_config.json').write_bytes(config)
    output = join_parts(rows, 't1_output_content')
    for label, data in output.items():
        (files / ('t1.%s' % label)).write_bytes(data)
    report, report_problem = t1_report(output.get('stdout'))
    end = C.one(rows, 't1_end')
    rule = C.one(rows, 't1_config_rule')
    verdict = {'gate': GATE_NAME, 'reached': done.get('reached'), 't1_run': done.get('t1_run'), 'reason': done.get('reason'), 'stops': done.get('stops'), 't1_config_rule': {k: rule.get(k) for k in ('stops', 'gaps', 'first_read', 'filled_counts', 'evidence_level')},
               't1_config_sha256': config_sha, 't1_config_saved': config_ok, 't1_end': end, 'gpu_before': C.one(rows, 'nvidia_smi', 'query-compute-apps').get('stdout'), 'gpu_after': C.one(rows, 'nvidia_smi_after', 'query-compute-apps').get('stdout'),
               'named_process_env': C.one(rows, 'identity_time', 'named_process_env').get('values'), 't0_files': t0_table, 'receipts': receipts, 'deploy_rows': [r for r in rows if r.get('section') == 'deploy'],
               't1_report_problem': report_problem, 't1_report_status': (report or {}).get('status'), 't1_environment': (report or {}).get('environment'), 't1_refused': (report or {}).get('refused'),
               'remote_completion_unknown': result['remote_completion_unknown'], 'scope': 'an import check on this one observation; not compatibility, repeatability or training correctness; first-read values only test T1 against this same observation'}
    rc = done.get('t1_returncode')
    if result['exit_code'] != 0 or result['remote_completion_unknown']:
        code = 1
    elif done.get('t1_run') is not True:
        code = 6
    elif rc == 9:
        code = 9
    elif rc == 0 and report is not None:
        checks = t1_fit(report, config_sha, payload['t1']['required_process_env'], payload['t1']['interpreter'])
        verdict['t1_fit'] = checks
        code = 0 if all(checks.values()) else 7
    else:
        code = 7
    verdict['summary'] = {'exit': code, 'reached': done.get('reached'), 't1_returncode': rc, 'wait_limit_passed': end.get('wait_limit_passed'), 'stops': done.get('stops'), 't1_report_status': (report or {}).get('status')}
    return verdict, code


GATE = C.Gate(GATE_NAME, APPROVAL_LINE, HERE / 'remote_t1_r2.py', SSH_TIMEOUT_S, EXPECTED_STDIN_SHA, ALLOWED, COUNTS, build_payload, judge, BINDINGS)

if __name__ == '__main__':
    raise SystemExit(C.run_gate(GATE, sys.argv, ev_root=str(HERE / 'evidence')))
