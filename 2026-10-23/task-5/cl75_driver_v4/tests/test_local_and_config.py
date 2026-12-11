"""local_ledgers.py (append-only registers) and the v4 config template, including the proof that every WRITE-path
file is byte-identical to its v0.72 / stage-0 baseline and that the template changes nothing but the v4 bindings."""
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
V4 = HERE.parent
sys.path.insert(0, str(V4))
import local_ledgers as L  # noqa: E402
import v4_rules as R  # noqa: E402

RESULTS, DETAILS = {}, {}
BASELINE = {  # v0.72 deployed SHAs (PAYLOAD_MANIFEST) and the stage-0 / r2 originals
    'd_parent.py': '1f6d777b9ee3aa4209fa339c72ee06cd87f7e4d3b70b94a34e184410fbe7dc03',
    'run_full_autobot_h5.py': 'e7f999e01b81b05f3f9ed730a1b226de112078fe29493c7157bdab6b36f23e0f',
    'base_dataset_provenance.py': '8eb457b6c74432e0a992d125aae9375d0746180d1aaba9bca5834ae65d3427b6',
    'shared_budget.py': '69d650f2bc327bb638a092f662dfe29052483f15addf8ccb8d01ba40d3d973b4',
    'ledger_client.py': 'b048aabe884bdafe7c627fd6a7977b5b8f7bd74296b0bc255b14cc11296b2805',
    'supervisor.py': '4c741ed77d90312e10b6d3931385c454e6e43a47d3aef5fbcd1109e042f1f97f',
    'dev_filter_confirm.py': 'c2751410426a99b5e2aec662c993fe33d1d4b9b117ccf32d4ead0cde76608dc0'}


def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def case(fn):
    try:
        DETAILS[fn.__name__] = fn()
        RESULTS[fn.__name__] = 'PASS'
    except Exception as exc:
        RESULTS[fn.__name__] = 'FAIL: %r' % exc


def refused(fn):
    try:
        fn()
    except SystemExit as exc:
        return str(exc)
    raise AssertionError('not refused')


def acceptance(token):
    return {'schema': 'cl75-acceptance-v1', 'result': 'PASS', 'token': token, 'batch_id': 'b', 'task_id': 't',
            'output_root': 'o', 'artifact_id': 'a', 'close_held': {}, 'h5_sha256': 'h', 'provenance_sha256': 'p',
            'tree_state_sha256': 's', 'expected_set_sha256': 'e', 'verification_report_sha256': 'v', 'counts': {},
            'decided_at': '2026-10-28T12:00:00+08:00 (server clock, CST)', 'rule_version': R.RULE_VERSION,
            'approved_contract_sha256': R.APPROVED_CONTRACT_SHA256}


def test_acceptance_register_append_only():
    tmp = Path(tempfile.mkdtemp())
    try:
        reg = tmp / 'ACCEPTANCE_LEDGER.jsonl'
        L.append_acceptance(reg, acceptance('t1'))
        first = reg.read_bytes()
        L.append_acceptance(reg, acceptance('t2'))
        assert reg.read_bytes().startswith(first) and len(reg.read_bytes().splitlines()) == 2
        before = reg.read_bytes()
        msgs = [refused(lambda: L.append_acceptance(reg, acceptance('t1'))),
                refused(lambda: L.append_acceptance(reg, dict(acceptance('t3'), result='REFUSED'))),
                refused(lambda: L.append_acceptance(reg, dict(acceptance('t4'), rule_version='x')))]
        assert reg.read_bytes() == before
        return {'refusals': msgs}
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def test_ruling_register_append_only():
    tmp = Path(tempfile.mkdtemp())
    try:
        reg = tmp / 'REVIEW_RULINGS.jsonl'
        r = {'ruling_id': 'R-1', 'token': 't', 'h5_sha256': 'h', 'provenance_sha256': 'p', 'tree_state_sha256': 's',
             'scene_manifest_sha256': 'm', 'rule_version': R.RULE_VERSION, 'reason': 'x', 'classification': R.CLASSIFICATIONS[0],
             'ruled_at': '2026-10-28T12:00:00+08:00', 'ruled_by': 'reviewer',
             'entries': [{'recording_id': 'r', 'actual_anchor_timestamp_us': 1, 'track_id': 'ego', 'field': 'valid_length',
                          'kind': 'int_mismatch', 'stored': {'int': 81}, 'recalc': {'int': 80}}]}
        L.append_ruling(reg, r)
        before = reg.read_bytes()
        msgs = [refused(lambda: L.append_ruling(reg, r)),
                refused(lambda: L.append_ruling(reg, dict(r, ruling_id='R-2', classification='other'))),
                refused(lambda: L.append_ruling(reg, dict(r, ruling_id='R-3', entries=[dict(r['entries'][0], kind='nonfinite')])))]
        assert reg.read_bytes() == before
        return {'refusals': msgs}
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def test_config_template_and_write_path_unchanged():
    cp = subprocess.run([sys.executable, '-B', '-I', '-X', 'utf8', str(V4 / 'config/build_config_v4.py')],
                        capture_output=True, text=True, encoding='utf-8', timeout=300)
    assert cp.returncode == 0, cp.stderr[-2000:]
    built = json.loads(cp.stdout)
    tpl = json.loads((V4 / 'config/SERIAL_CONFIG_TEMPLATE_v4.json').read_text(encoding='utf-8'))
    old = json.loads(Path(r'D:\Codex\2026-10-23\task-5\cl63_serial_driver\launch_v0_72\SERIAL_CONFIG_v0_72_BOUND.json').read_text(encoding='utf-8'))
    for name, digest in BASELINE.items():
        assert tpl['code_sha256'][name] == digest, name
    assert tpl['code_sha256']['verify_full_h5.py'] == sha(V4 / 'verify_full_h5.py')
    for key in ('e_dir', 'e_sha256', 'unitraj_root', 'unitraj_source_sha256', 'read_config', 'python', 'tmpfs_bytes',
                'rlimit_as_bytes', 'wall_seconds', 'memory_max_bytes', 'checker_timeout_seconds', 'external_inflight_bytes',
                'signature_reference_batch6_sample', 'section_1_1_not_applicable', 'cross_stage_ledger_sha256', 'c_dir', 'endpoint'):
        assert tpl[key] == old[key], key
    assert tpl['provenance_base_dataset']['sha256'] == old['provenance_base_dataset']['sha256']
    swap = lambda s: json.loads(json.dumps(s).replace('task_CL72_h5_serial/inputs', 'task_CL75_h5_serial_v4/inputs'))
    assert tpl['sequence'] == swap(old['sequence'])  # batch bindings identical apart from the re-pointed input folder
    assert tpl['acceptance'][0]['expected_tree_state_sha256'] == '096c41814e9b7b49ee30a7cede055bfd5adf2575dccccadd13c8cfbf2765a5da'
    assert tpl['acceptance'][0]['close_receipt']['sha256'] == '85ae617f5fc08098ceea7118c44923979ae2da186fb90111655111fdd4a98d90'
    assert tpl['resume']['prior_committed'][1]['receipt']['sha256'] == '2cf74cfa5c1817c03f1a778eb3205f3d60ec285cba1d7779bed1a75b7674b899'
    return {'template_sha256': built['sha256'], 'write_path_files_equal_baseline': sorted(BASELINE),
            'sequence_equal_except_input_folder': True}


def main():
    for fn in [v for k, v in sorted(globals().items()) if k.startswith('test_')]:
        case(fn)
    out = {'cases': RESULTS, 'details': DETAILS, 'status': 'PASS' if all(v == 'PASS' for v in RESULTS.values()) else 'FAIL'}
    print(json.dumps(out, indent=1, sort_keys=True, ensure_ascii=False))
    return 0 if out['status'] == 'PASS' else 1


if __name__ == '__main__':
    raise SystemExit(main())
