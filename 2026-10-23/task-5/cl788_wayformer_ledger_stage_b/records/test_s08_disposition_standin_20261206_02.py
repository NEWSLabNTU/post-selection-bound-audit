"""Local stand-in rehearsal of the 08 Part B controller continue_s08_disposition_20261206_02.py (dispatch aa4a2da6
section 2), on synthetic records in a temporary tree. Nothing on 142 is read or written.

Real code exercised: the controller (a copy with two constant lines changed, below), packing_gate.access_gate and
wfledger (local copies, digests printed), coordinate_full02.delivery (local copy 237d5921), the r6 helpers
now/event/bind/read/write/MIG (local copy af9c4aa2), and the records builder's build() with the three real templates.
Stand-ins, all printed in the output:
  - controller copy: ROOT -> the temporary tree, PYTHON -> this interpreter (exactly these two lines differ);
  - r6 module: ensure_source returns stand-in manifest/bindings paths; install_imports inserts the local code paths;
    BUNDLE -> tree/bundle (the real ones bind 142 paths);
  - run_stage_b_r6.verify_bundle: records its call and returns;
  - coordinate_full02.R7_SHA: set to the digest of the stand-in SHA256SUMS file;
  - templates: 142 root and the real 08 digests replaced by the tree and the synthetic digests (build(replace=...)).
Each case runs the controller in a child process (this file with --child) on a fresh tree.
usage: python -I -B test_s08_disposition_standin_20261206_02.py
"""
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import runpy
import shutil
import subprocess
import sys
import tempfile
import traceback

HERE = Path(__file__).resolve().parent
TASK = HERE.parent
T5 = TASK.parent
STAGE_A = T5 / 'cl471_wayformer_training/cl787_stage_a'
CODE = TASK / 'code'
CONTROLLER = HERE / 'continue_s08_disposition_20261206_02.py'
REAL_ROOT = '/tmp3/thsxw_wf/cl788/full02_20261130_r6'
REAL_PYTHON = '/home/thsxw/cl464/venv310/bin/python'
REAL = dict(packing='000eee38f3ac801ed740c7be57392086d0bb653a77da2dc4740c1a59a99b1e35',
            formal='23f2999d931aea3be7bf47bd66779e51d908a7cc11ec2df4e437e9023b04a798',
            certificate='ebf1b7eff4b334ca3bdd3f13393e95713f7bc2eea38bc2e8d5fe4e1e2434c4da',
            differences='9aba683352e8f3e53fbba547e396f0078d8bdb3c139a71c8a54441eb8c6eba56',
            investigation='dfdcc55274978afede858b1a4bbf8d627c05246726ad825db6bf726f141d36cb',
            serial_audit='db8a39f015b9fda190455efb2e7d2e9467cd8e512fc67ca08b3f6cc5ae4cb88a',
            scope_terminal='6663eba51bc16bc9d9b61f8b023662c314a3e9ee1ef53296f60eb9ed133ba6fa',
            certificate_terminal='17394690d2d6d9eeae144b47e534c7ac56ee9b8d7592fc59d96bc48536e3d4a1',
            continuation_terminal='c2875db1983ec2d3ecf524673d02600826f86b97f35a1d460b7a2665adc9b588',
            r6='af9c4aa2d19e32ee067dc50833e553f60f18f8bcfed8510a089c15e898da9b6a',
            r7='6815a2d805df3abd6d968bf29cfe462153d1fda2974ee7d213cdd011f6f7501d',
            sequence='237d592108b0317edeec2b768e895b8c46062726567ba118974888782650f518',
            packing_gate='9119af799c85100e1df7f6c95dbbefdf98fdfa5f6047986f6a6c51cceda10b45')
SEED = 20261008


def sha(data):
    return sha256(data).hexdigest()


def put(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(data, (dict, list)):
        data = (json.dumps(data, sort_keys=True) + '\n').encode()
    path.write_bytes(data)
    return sha(data)


def load_builder():
    spec = importlib.util.spec_from_file_location('s08_builder', HERE / 'build_s08_disposition_records_20261206_02.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def make_tree(tree, case):
    """Synthetic 08 state as Part A left it (stopped before access_check), plus the Part B continuation folder."""
    sys.path[:0] = [str(STAGE_A)]
    from wfledger.packing import coordinate_status
    root = Path(tree)
    eight = root / 'seed_20261008'
    attempt = eight / 'certificate_r7_a01'
    d = {}
    for role, folder in (('formal', eight / 'formal'), ('certificate', attempt / 'ledger')):
        for name in ('HEADER', 'INDEX', 'COMPLETE'):
            d[f'{role}_{name}'] = put(folder / f'{name}.json', dict(role=role, file=name, seed=SEED))
    d['differences'] = put(attempt / 'compare/DIFFERENCES.jsonl', b'{"line": 1}\n{"line": 2}\n')
    max_xy = 0.14423200863072036
    receipt = dict(schema='cl787-packing-v1', formal_sha256=d['formal_INDEX'], certificate_sha256=d['certificate_INDEX'],
                   actions=2563170, max_xy_mm=max_xy, status=coordinate_status(max_xy), differences_sha256=d['differences'])
    d['packing'] = put(attempt / 'compare/RECEIPT.json', receipt)
    audit = dict(all_identical=case != 'F2_serial_audit_not_identical', seed=SEED, windows=[1, 2, 3, 4])
    d['serial_audit'] = put(attempt / 'SERIAL_AUDIT.json', audit)
    for name in ('parallel.gpu.json', 'audit.gpu.json', 'CERTIFICATE_RESULT.json'):
        put(attempt / name, dict(name=name))
    for name in ('model_check.json', 'final_checkpoint.json', 'formal.gpu.json'):
        put(eight / name, dict(name=name))
    d['scope_terminal'] = put(eight / 'S08_SCOPE.terminal.json', dict(status='stopped', which='scope'))
    d['certificate_terminal'] = put(attempt / 'terminal.json', dict(status='stopped', which='certificate'))
    d['continuation_terminal'] = put(root / 'continuation_20261206_01/S08_CERTIFICATE_CONTINUATION.terminal.json',
                                     dict(status='stopped', which='continuation'))
    d['r6'] = put(root / 'bundle/run_full_ledger02.py', (HERE / 'run_full_ledger02.py').read_bytes())
    d['r7'] = put(root / 'bundle_r7/run_full_ledger02_r7.py', b'# stand-in r7\n')
    d['sequence'] = put(root / 'coordinate_full02.py', (HERE / 'coordinate_full02.py').read_bytes())
    d['packing_gate'] = put(root / 'bundle/cl788_wayformer_ledger_stage_b/code/packing_gate.py', (CODE / 'packing_gate.py').read_bytes())
    d['sums_r7'] = put(root / 'bundle_r7/SHA256SUMS_CL788_CODE_r7.txt', b'stand-in sums\n')
    put(root / 'standin_manifest.txt', b'stand-in manifest\n')
    put(root / 'standin_bindings.json', dict(launch={str(SEED): dict(required_process_env=dict(PYTHONPATH=str(STAGE_A)))}))
    investigation = dict(schema='cl788-packing-investigation-v1', status='complete', seed=SEED, packing_sha256=d['packing'],
                         cause_resolved=False, note='stand-in')
    investigation_bytes = (json.dumps(investigation, sort_keys=True) + '\n').encode()
    d['investigation'] = sha(investigation_bytes)
    # controller copy: exactly two constant lines changed
    source = CONTROLLER.read_text(encoding='utf-8')
    lines = {f"ROOT=Path('{REAL_ROOT}')": f"ROOT=Path({str(root)!r})", f"PYTHON='{REAL_PYTHON}'": f"PYTHON={sys.executable!r}"}
    for old, new in lines.items():
        if source.count(old) != 1:
            raise ValueError('controller constant line not found once: ' + old)
        source = source.replace(old, new)
    controller_bytes = source.encode('utf-8')
    replace = {REAL_ROOT: root.as_posix()}
    replace.update({REAL[k]: d[k] for k in ('packing', 'investigation', 'serial_audit', 'scope_terminal',
                                             'certificate_terminal', 'continuation_terminal', 'r6', 'r7', 'sequence',
                                             'packing_gate', 'differences')})
    replace[REAL['formal']] = d['formal_INDEX']
    replace[REAL['certificate']] = d['certificate_INDEX']
    builder = load_builder()
    templates = {k: v.read_bytes() for k, v in builder.TEMPLATES.items()}
    owner_cmp = 'exclude' if case == 'P2_exclude_settles' else 'include'
    out = builder.build(owner_cmp, 'stand-in owner', '负责人裁定 stand-in（逐字）', 'stand-in reviewer',
                        'stand-in rationale', b'# stand-in reviewer record\n', controller_bytes, investigation_bytes,
                        templates, replace=replace)
    here = root / 'continuation_20261206_02'
    edits = {}
    if case == 'F1_config_comparison_differs':
        edits['continuation.json'] = lambda c: c.update(comparison='exclude')
    if case == 'F3_serial_audit_path_differs':
        put(root / 'elsewhere/SERIAL_AUDIT.json', (attempt / 'SERIAL_AUDIT.json').read_bytes())
        edits['continuation.json'] = lambda c: c['serial_audit08'].update(path=(root / 'elsewhere/SERIAL_AUDIT.json').as_posix())
    if case == 'F10_controller_differs':
        edits['continuation.json'] = lambda c: c.update(controller_sha256='0' * 64)
    owner_edit = {'F7_cause_resolved_differs': lambda o: o.update(cause_resolved=True),
                  'F8_owner_investigation_sha_differs': lambda o: o.update(investigation_sha256='1' * 64),
                  'F11_owner_seed_differs': lambda o: o.update(seed=20261007)}.get(case)
    if owner_edit:
        # rebuild owner -> decision -> configuration digests so that only the named field differs
        owner = json.loads(out['owner.json'])
        owner_edit(owner)
        out['owner.json'] = builder.dump(owner)
        decision = json.loads(out['decision.json'])
        decision['owner_disposition']['sha256'] = sha(out['owner.json'])
        out['decision.json'] = builder.dump(decision)
        cfg = json.loads(out['continuation.json'])
        cfg['payloads']['owner']['sha256'] = sha(out['owner.json'])
        cfg['payloads']['decision']['sha256'] = sha(out['decision.json'])
        out['continuation.json'] = builder.dump(cfg)
    for name, edit in edits.items():
        doc = json.loads(out[name])
        edit(doc)
        out[name] = builder.dump(doc)
    for name, data in out.items():
        put(here / name, data)
    if case == 'F4_access_check_exists':
        put(attempt / 'access_check.json', dict(status='stand-in'))
    if case == 'F5_delivery_exists':
        put(eight / 'DELIVERY.json', dict(status='stand-in'))
    return dict(root=str(root), configuration_sha256=sha(out['continuation.json']), digests=d,
                controller_lines_changed=list(lines))


def child(case, tree, mode, configuration_sha):
    """Run the controller copy in this process with the stand-in modules installed."""
    root = Path(tree)
    sys.path[:0] = [str(CODE), str(STAGE_A)]
    spec = importlib.util.spec_from_file_location('run_full_ledger02', HERE / 'run_full_ledger02.py')
    base = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(base)
    sys.modules['run_full_ledger02'] = base
    base.BUNDLE = root / 'bundle'
    base.ensure_source = lambda: (dict(path=str(root / 'standin_manifest.txt')), None,
                                  dict(path=str(root / 'standin_bindings.json')), None)

    def install_imports():
        sys.path[:0] = [str(CODE), str(STAGE_A)]
    base.install_imports = install_imports
    calls = []
    stage_b = type(sys)('run_stage_b_r6')
    stage_b.verify_bundle = lambda *a: calls.append([str(x) for x in a])
    sys.modules['run_stage_b_r6'] = stage_b
    spec = importlib.util.spec_from_file_location('coordinate_full02', HERE / 'coordinate_full02.py')
    sequence = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(sequence)
    sequence.R7_SHA = sha((root / 'bundle_r7/SHA256SUMS_CL788_CODE_r7.txt').read_bytes())
    sys.modules['coordinate_full02'] = sequence
    script = root / 'continuation_20261206_02/continue_s08_disposition_20261206_02.py'
    sys.argv = [str(script), mode, '--configuration-sha', configuration_sha]
    try:
        runpy.run_path(str(script), run_name='__main__')
        result = dict(ok=True, error=None)
    except SystemExit as stop:
        result = dict(ok=stop.code in (0, None), error=None if stop.code in (0, None) else f'SystemExit {stop.code}')
    except Exception as error:
        result = dict(ok=False, error=f'{type(error).__name__}: {error}', where=traceback.format_exc().splitlines()[-3:])
    result['verify_bundle_calls'] = len(calls)
    print('CHILD_RESULT', json.dumps(result, sort_keys=True, ensure_ascii=True), flush=True)


def run_child(case, tree, mode, configuration_sha):
    out = subprocess.run([sys.executable, '-I', '-B', str(Path(__file__)), '--child', case, tree, mode, configuration_sha],
                         capture_output=True, text=True, encoding='utf-8', errors='backslashreplace')
    lines = [line for line in out.stdout.splitlines() if line.startswith('CHILD_RESULT ')]
    events = [line[:300] for line in out.stdout.splitlines() if line.startswith('S08_') or line.startswith('FULL02_')]
    if len(lines) != 1:
        return dict(ok=False, error='no child result', stderr=out.stderr[-800:]), events
    return json.loads(lines[0][len('CHILD_RESULT '):]), events


CASES = [
    # name, expected error substring (None = must settle), mode
    ('P1_include_settles', None),
    ('P2_exclude_settles', None),
    ('F1_config_comparison_differs', 'configuration does not carry the owner recorded comparison'),
    ('F2_serial_audit_not_identical', '08 serial audit does not pass'),
    ('F3_serial_audit_path_differs', '08 serial audit path differs'),
    ('F4_access_check_exists', '08 access_check or DELIVERY already exists'),
    ('F5_delivery_exists', '08 access_check or DELIVERY already exists'),
    ('F6_preserved_stop_changed', 'bound artifact differs'),
    ('F7_cause_resolved_differs', 'owner record and investigation differ on seed or cause_resolved'),
    ('F8_owner_investigation_sha_differs', 'reviewer investigation and owner disposition do not bind this rule'),
    ('F9_formal_index_changed', 'observed='),
    ('F10_controller_differs', 'continuation source differs'),
    ('F11_owner_seed_differs', 'configuration does not carry the owner recorded comparison'),
    ('F12_verify_after_delivery_changed', '08 final delivery differs'),
]


def main():
    print('PYTHON', sys.executable, sys.version.split()[0])
    for path in (CONTROLLER, HERE / 'build_s08_disposition_records_20261206_02.py', HERE / 'run_full_ledger02.py',
                 HERE / 'coordinate_full02.py', CODE / 'packing_gate.py', STAGE_A / 'wfledger/storage.py',
                 STAGE_A / 'wfledger/packing.py', Path(__file__)):
        print('FILE', path.relative_to(T5).as_posix(), sha(path.read_bytes()))
    passed = 0
    for case, expected in CASES:
        work = Path(tempfile.mkdtemp(prefix='s08pb_'))
        tree = work / 'full02_standin'
        info = make_tree(tree, case)
        root = Path(info['root'])
        eight, attempt = root / 'seed_20261008', root / 'seed_20261008/certificate_r7_a01'
        stops = [eight / 'S08_SCOPE.terminal.json', attempt / 'terminal.json',
                 root / 'continuation_20261206_01/S08_CERTIFICATE_CONTINUATION.terminal.json']
        before = {str(p): sha(p.read_bytes()) for p in stops}
        if case == 'F6_preserved_stop_changed':
            stops[0].write_bytes(b'{"status": "changed"}\n')
        if case == 'F9_formal_index_changed':
            (eight / 'formal/INDEX.json').write_bytes(b'{"changed": true}\n')
        result, events = run_child(case, info['root'], 'adjudicate', info['configuration_sha256'])
        written = {name: p.exists() for name, p in (('access_check', attempt / 'access_check.json'),
                                                    ('adjudication', root / 'continuation_20261206_02/S08_ADJUDICATION.json'),
                                                    ('delivery', eight / 'DELIVERY.json'))}
        detail = dict(adjudicate=result, written=written)
        if expected is None:
            verify, _ = run_child(case, info['root'], 'verify', info['configuration_sha256'])
            access = json.loads((attempt / 'access_check.json').read_bytes()) if written['access_check'] else None
            delivery = json.loads((eight / 'DELIVERY.json').read_bytes()) if written['delivery'] else None
            after = {str(p): sha(p.read_bytes()) for p in stops}
            want = 'exclude' if case == 'P2_exclude_settles' else 'include'
            ok = (result['ok'] and verify['ok'] and all(written.values()) and access['status'] == 'settled'
                  and access['comparison'] == want and delivery['method'] == 'r7_parallel' and delivery['seed'] == SEED
                  and before == after and result['verify_bundle_calls'] == 1)
            detail.update(verify=verify, access_check=access, delivery_method=delivery and delivery['method'],
                          stops_unchanged=before == after)
        elif case == 'F12_verify_after_delivery_changed':
            ok_first = result['ok'] and all(written.values())
            delivery = json.loads((eight / 'DELIVERY.json').read_bytes())
            delivery['method'] = 'serial'
            (eight / 'DELIVERY.json').write_bytes((json.dumps(delivery, sort_keys=True) + '\n').encode())
            verify, _ = run_child(case, info['root'], 'verify', info['configuration_sha256'])
            ok = ok_first and not verify['ok'] and expected in (verify['error'] or '')
            detail.update(verify=verify)
        else:
            pre = case in ('F4_access_check_exists', 'F5_delivery_exists')
            nothing_new = (not written['adjudication'] and (written['access_check'] == (case == 'F4_access_check_exists'))
                           and (written['delivery'] == (case == 'F5_delivery_exists')))
            ok = (not result['ok']) and expected in (result['error'] or '') and nothing_new
            detail.update(nothing_new_written=nothing_new, preexisting=pre)
        passed += ok
        print('CASE', case, 'PASS' if ok else 'FAIL', json.dumps(detail, sort_keys=True, ensure_ascii=True)[:1500], flush=True)
        for line in events[:3]:
            print('   event', line)
        shutil.rmtree(work)
    print('STANDIN_TOTAL', len(CASES), 'PASS', passed)
    print('STANDIN_RESULT', 'PASS' if passed == len(CASES) else 'FAIL')
    print('STAND_INS', json.dumps(['controller ROOT and PYTHON lines', 'r6 ensure_source/install_imports/BUNDLE',
                                   'run_stage_b_r6.verify_bundle', 'coordinate_full02.R7_SHA',
                                   'template root path and 08 digests', 'synthetic ledgers/receipts/stops'], ensure_ascii=True))
    return 0 if passed == len(CASES) else 1


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == '--child':
        child(*sys.argv[2:6])
    else:
        sys.exit(main())
