"""Prepare the existing cross-root resume from a0003's recovered epoch 1."""
import base64
import difflib
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path('/home/thsxw/mtr_formal_241')
OLD = ROOT / 'evo_memory_recovery_20261203'
DEST = ROOT / 'evo_receipt_resume_20261205'
PARENT = ROOT / 'runs/cl829-mtr-womd-s20261006-a0003'
IDENTITY = 'cl829-mtr-womd-s20261006-a0004'
RUN = 'afbf17cf9b164e919071f93b55a9d370'
CHECKPOINT_SHA = 'fc8c0f314a8bc3ad66b6298306493ba2083936c0945d350b6a788498c9f05bbb'
OLD_CONFIG_SHA = '4b66aeacc0bcd25b93c7bd1126d0eec8412d02096176b5287e7d70c60afcb5d4'
NEW_RUNTIME_SHA = '6f550ac08d8dc92aaef7f86763424960ee832a2748fc81752c42fda669184553'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write(name, value):
    path = DEST / name
    with path.open('xb') as handle:
        handle.write((json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False) + '\n').encode())
    return {'path': str(path), 'sha256': sha(path)}


def main():
    source = OLD / 'MTR_WOMD_S20261006_EVO_CANDIDATE.json'
    assert sha(source) == OLD_CONFIG_SHA
    document = json.loads(source.read_bytes())
    fields = document['fields']
    before = json.loads(source.read_bytes())
    lineage = PARENT / 'RUN_LINEAGE.jsonl'
    rows = [json.loads(line) for line in lineage.read_text().splitlines()]
    start, checkpoint = rows
    assert start['kind'] == 'run_start' and start['run_id'] == RUN
    assert checkpoint['kind'] == 'checkpoint_complete' and checkpoint['epoch'] == 1
    assert checkpoint['checkpoint_sha256'] == CHECKPOINT_SHA and checkpoint['global_step'] == 1901
    assert (PARENT / 'runs' / RUN / 'publication_recovered.json').is_file()
    failed = json.loads((ROOT / 'formal_training_memory_20261203/s20261006/exit.json').read_bytes())
    assert failed['exit_code'] == 1
    assert not DEST.exists()
    assert not (ROOT / 'runs' / IDENTITY).exists()
    DEST.mkdir()
    (DEST / 'entry_evo').mkdir()
    unchanged = []
    for name, want in fields['entry_code_sha256']['value'].items():
        original = OLD / 'entry_evo' / name
        assert sha(original) == want
        raw = original.read_bytes()
        if name == 'mtr_runtime.py':
            prior = raw
            old = b"    registration = json.loads(bound(options['registration']).read_bytes())\n"
            new = old + b"""    if flow == 'resume':
        restart_record = json.loads(bound(options['restart']).read_bytes())
        continuation = json.loads(bound(restart_record['evidence']['attempt_registration']).read_bytes())
        if ({key: value for key, value in continuation.items() if key != 'attempt_ids'}
                != {key: value for key, value in registration.items() if key != 'attempt_ids'}
                or continuation['attempt_ids'] != registration['attempt_ids'] + [values['run_identity']]):
            raise ValueError('Resume registration must append this attempt to the unchanged scientific registration')
        registration = continuation
"""
            assert raw.count(old) == 1
            raw = raw.replace(old, new)
            assert hashlib.sha256(raw).hexdigest() == NEW_RUNTIME_SHA
            diff = ''.join(difflib.unified_diff(prior.decode().splitlines(True), raw.decode().splitlines(True),
                                              fromfile='accepted/mtr_runtime.py', tofile='resume/mtr_runtime.py'))
            with (DEST / 'MTR_RESUME_REGISTRATION.diff').open('xb') as handle:
                handle.write(diff.encode())
        else:
            unchanged.append(name)
        with (DEST / 'entry_evo' / name).open('xb') as handle:
            handle.write(raw)
        fields['entry_code_sha256']['value'][name] = hashlib.sha256(raw).hexdigest()
    registration_path = Path(document['mtr']['registration']['path'])
    assert sha(registration_path) == document['mtr']['registration']['sha256']
    registration = json.loads(registration_path.read_bytes())
    assert checkpoint['root_id'] in registration['attempt_ids'] and IDENTITY not in registration['attempt_ids']
    registration['attempt_ids'].append(IDENTITY)
    attempt_registration = write('registration_s20261006_resume.json', registration)
    failure_path = PARENT / 'runs' / RUN / 'run_events.jsonl'
    events = [json.loads(line) for line in failure_path.read_text().splitlines()]
    assert events[-1]['kind'] == 'run_failed'
    assert events[-1]['message'] == 'Checkpoint awaits its second-machine archive; publication remains incomplete'
    restart = write('restart_s20261006.json', {
        'identity': registration['identity'], 'attempt_id': IDENTITY,
        'basis': registration['approved_restart_bases'][2], 'training_curve_used': False,
        'evidence': {'parent_attempt_id': checkpoint['root_id'], 'parent_run_id': RUN,
                     'checkpoint_sha256': CHECKPOINT_SHA, 'completed_epoch': 1,
                     'attempt_registration': attempt_registration,
                     'failure_events': {'path': str(failure_path), 'sha256': sha(failure_path)},
                     'publication_recovery': {'path': str(PARENT / 'runs' / RUN / 'publication_recovered.json'),
                                              'sha256': sha(PARENT / 'runs' / RUN / 'publication_recovered.json')},
                     'owner_authority': 'Existing formal release fault-recovery clause; direct owner instruction to retain registered identity and resume completed work.'}})
    app_path = Path(fields['formal_run_application']['value']['path'])
    assert sha(app_path) == fields['formal_run_application']['value']['sha256']
    app = json.loads(app_path.read_bytes())
    mine, = [row for row in app['runs'] if row['run_identity'] == checkpoint['root_id']]
    mine['run_identity'] = IDENTITY
    mine['output_dir'] = str(ROOT / 'runs' / IDENTITY)
    mine['controlled_stop'] = {'control_path': str(ROOT / 'control/cl829-mtr-womd-s20261006/controlled_stop_a0004.json')}
    fields['formal_run_application']['value'] = write('application_resume.json', app)
    fields['run_identity']['value'] = IDENTITY
    fields['output_dir']['value'] = mine['output_dir']
    fields['controlled_stop']['value'] = mine['controlled_stop']
    fields['parent_roots']['value'] = [{'root_id': checkpoint['root_id'], 'path': str(PARENT), 'lineage_sha256': sha(lineage)}]
    fields['verification_roots']['value'] = []
    fields['approved_verification_rule_version']['value'] = 'cl94-crossroot-v1'
    document['mtr']['restart'] = restart
    document['mtr']['mount_status_path'] = str(ROOT / 'control/cl829-mtr-womd-s20261006/mount_lost_a0004.json')
    config = write('MTR_WOMD_S20261006_RESUME.json', document)
    sys.path.insert(0, str(DEST / 'entry_evo'))
    import entry_checkpoint
    import entry_config
    import entry_ledger
    import lineage_check
    import mtr_runtime
    core = {key: value for key, value in document.items() if key != 'mtr'}
    values = entry_config.resolve(core, 'resume')
    entry_config.check_flow(values, 'resume', 'resume')
    values['mtr'] = document['mtr']
    mtr_runtime.check_options(values, document['mtr'], 'resume', {})
    entry_ledger.load_formal_application(values)
    assert entry_checkpoint.binding_config_sha256(values) == start['binding_config_sha256']
    view = lineage_check.load_bound_roots(values['parent_roots'])
    origin = entry_checkpoint.resolve_resume(view, checkpoint['root_id'], checkpoint['checkpoint_path'], CHECKPOINT_SHA, RUN)
    expected = {key: start[key] for key in ('binding_config_sha256', 'manifest_sha256')}
    problems = entry_checkpoint.qualify_row(view, origin, expected)
    assert not problems, problems
    receipt = {'config': config, 'registered_identity': registration['identity'], 'attempt_id': IDENTITY,
               'resolve': 'PASS', 'check_flow': 'PASS', 'mtr_check_options': 'PASS', 'application_loader': 'PASS',
               'parent_publication': 'PASS', 'binding_config_sha256': start['binding_config_sha256'],
               'scientific_binding_equal_to_parent': True, 'unchanged_entry_modules': unchanged,
               'resume': {'checkpoint': checkpoint['checkpoint_path'], 'sha256': CHECKPOINT_SHA,
                          'run_id': RUN, 'root_id': checkpoint['root_id'], 'epoch': 1, 'global_step': 1901},
               'attempt_registration': attempt_registration, 'restart': restart}
    write('TARGET_RESUME_PARSE_RECEIPT.json', receipt)
    write('CONFIG_DERIVATION.json', {'before': before, 'after': document, 'source_config_sha256': OLD_CONFIG_SHA})
    print('CL829_RESUME_PREPARED', json.dumps(receipt, sort_keys=True))


if __name__ == '__main__':
    main()
