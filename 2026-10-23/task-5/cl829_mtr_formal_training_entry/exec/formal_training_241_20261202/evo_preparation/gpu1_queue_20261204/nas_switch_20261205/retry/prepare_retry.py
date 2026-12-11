"""Prepare the owner's archival retry repair at the current completed epoch boundary."""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path('/home/thsxw/mtr_formal_241')
OLD = ROOT / 'evo_nas_20261205'
DEST = ROOT / 'evo_nas_retry_20261205'
CONTROL = ROOT / 'nas_retry_20261205'
PARENT = ROOT / 'runs/cl829-mtr-womd-s20261006-a0005'
IDENTITY = 'cl829-mtr-womd-s20261006-a0006'
RUN = '5ffab417b9c74a80a24f63df5fa0e44d'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write(name, value):
    path = DEST / name
    with path.open('xb') as handle:
        handle.write((json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False) + '\n').encode())
    return {'path': str(path), 'sha256': sha(path)}


def main():
    source = OLD / 'MTR_WOMD_S20261006_NAS.json'
    assert sha(source) == '04565069b986517356979181e0cbb1fec5b5a937f408fa0e606aa727937df1d8'
    previous = json.loads(source.read_bytes())
    assert json.loads((ROOT / 'formal_training_nas_20261205/s20261006/exit.json').read_bytes())['exit_code'] == 12
    end_path = PARENT / 'runs' / RUN / 'run_end_record.json'
    end = json.loads(end_path.read_bytes())
    assert end['terminal_state'] == 'controlled_stopped' and 2 < end['completed_epochs'] < 40
    lineage = PARENT / 'RUN_LINEAGE.jsonl'
    rows = [json.loads(line) for line in lineage.read_bytes().splitlines()]
    start, checkpoint = rows[0], rows[-1]
    assert start['run_id'] == RUN and checkpoint['kind'] == 'checkpoint_complete'
    assert checkpoint['epoch'] == end['completed_epochs']
    assert checkpoint['checkpoint_sha256'] == end['last_complete_checkpoint']['checkpoint_sha256']
    nas_receipt = Path(checkpoint['checkpoint_path'] + '.tensor_digests.json')
    receipt = json.loads(nas_receipt.read_bytes())
    assert receipt['checkpoint'] == checkpoint['checkpoint_path'] and Path(receipt['replica']).is_file()
    assert not DEST.exists() and not (ROOT / 'runs' / IDENTITY).exists()
    DEST.mkdir(mode=0o700)
    (DEST / 'entry_evo').mkdir(mode=0o700)
    code = {}
    for name, want in previous['fields']['entry_code_sha256']['value'].items():
        path = OLD / 'entry_evo' / name
        assert sha(path) == want
        raw = path.read_bytes()
        if name == 'mtr_runtime.py':
            raw = (CONTROL / 'mtr_runtime.py').read_bytes()
            assert hashlib.sha256(raw).hexdigest() == '272b2b2ba1197093ecde28139e8d28e42f7f011024e0af8cc3dfa759eb995b5f'
        with (DEST / 'entry_evo' / name).open('xb') as handle:
            handle.write(raw)
        code[name] = hashlib.sha256(raw).hexdigest()
    app_binding = previous['fields']['formal_run_application']['value']
    app_path = Path(app_binding['path'])
    assert sha(app_path) == app_binding['sha256']
    app = json.loads(app_path.read_bytes())
    mine, = [row for row in app['runs'] if row['run_identity'] == checkpoint['root_id']]
    mine['run_identity'] = IDENTITY
    mine['output_dir'] = str(ROOT / 'runs' / IDENTITY)
    mine['controlled_stop'] = {'control_path': str(ROOT / 'control/cl829-mtr-womd-s20261006/controlled_stop_a0006.json')}
    application = write('application_nas.json', app)
    restart_binding = previous['mtr']['restart']
    assert sha(Path(restart_binding['path'])) == restart_binding['sha256']
    prior = json.loads(Path(restart_binding['path']).read_bytes())
    registration_binding = prior['evidence']['attempt_registration']
    assert sha(Path(registration_binding['path'])) == registration_binding['sha256']
    registration = json.loads(Path(registration_binding['path']).read_bytes())
    assert registration['attempt_ids'][-1] == checkpoint['root_id'] and IDENTITY not in registration['attempt_ids']
    registration['attempt_ids'].append(IDENTITY)
    attempt_registration = write('registration_s20261006_nas.json', registration)
    restart = write('restart_s20261006_nas.json', {
        'identity': registration['identity'], 'attempt_id': IDENTITY,
        'basis': registration['approved_restart_bases'][0], 'training_curve_used': False,
        'replica_migration': prior['replica_migration'],
        'evidence': {'attempt_registration': attempt_registration,
            'completed_epoch': checkpoint['epoch'], 'checkpoint_sha256': checkpoint['checkpoint_sha256'],
            'parent_config': {'path': str(source), 'sha256': sha(source)},
            'parent_end_record': {'path': str(end_path), 'sha256': sha(end_path)},
            'nas_receipt': {'path': str(nas_receipt), 'sha256': sha(nas_receipt)},
            'owner_authority': 'Handle NAS archival waits, reopening and retained-partial retransmission; retain checkpoints on 241 and never recompute completed epochs because NAS timed out.',
            'disposition': 'Archival-only repair at a complete epoch boundary; sample order, FP32 recipe, optimizer, scheduler and scientific seed retained.'}})
    documents = {}
    for seed in (20261006, 20261007, 20261008):
        document = json.loads((OLD / f'MTR_WOMD_S{seed}_NAS.json').read_bytes())
        fields = document['fields']
        fields['entry_code_sha256']['value'] = code
        fields['formal_run_application']['value'] = application
        if seed == 20261006:
            for key in ('run_identity', 'output_dir', 'controlled_stop'):
                fields[key]['value'] = mine[key]
            fields['parent_roots']['value'] += [{'root_id': checkpoint['root_id'], 'path': str(PARENT), 'lineage_sha256': sha(lineage)}]
            records = PARENT / 'verification_records.jsonl'
            fields['verification_roots']['value'] += [{'path': str(records), 'sha256': sha(records)}]
            document['mtr']['restart'] = restart
            document['mtr']['mount_status_path'] = str(ROOT / 'control/cl829-mtr-womd-s20261006/mount_lost_a0006.json')
        documents[seed] = (document, write(f'MTR_WOMD_S{seed}_NAS.json', document))
    sys.path.insert(0, str(DEST / 'entry_evo'))
    import entry_checkpoint, entry_config, entry_ledger, entry_verification, lineage_check, mtr_runtime
    results = []
    for seed, (document, config) in documents.items():
        mode = 'resume' if seed == 20261006 else 'train'
        values = entry_config.resolve({k: v for k, v in document.items() if k != 'mtr'}, mode)
        entry_config.check_flow(values, mode, mode)
        values['mtr'] = document['mtr']
        mtr_runtime.check_options(values, document['mtr'], mode, {})
        entry_ledger.load_formal_application(values)
        result = {'seed': seed, 'mode': mode, 'config': config, 'resolve': 'PASS', 'check_flow': 'PASS',
                  'mtr_check_options': 'PASS', 'application_loader': 'PASS', 'replica': document['mtr']['replica']}
        if seed == 20261006:
            assert entry_checkpoint.binding_config_sha256(values) == start['binding_config_sha256']
            view = lineage_check.load_bound_roots(values['parent_roots'])
            origin = entry_checkpoint.resolve_resume(view, checkpoint['root_id'], checkpoint['checkpoint_path'], checkpoint['checkpoint_sha256'], RUN)
            problems = entry_checkpoint.qualify_row(view, origin, {k: start[k] for k in ('binding_config_sha256', 'manifest_sha256')})
            assert not problems, problems
            entry_verification.load_records(values['verification_roots'])
            result.update(binding_config_sha256=start['binding_config_sha256'], scientific_binding_equal_to_parent=True,
                          resume={'root_id': checkpoint['root_id'], 'run_id': RUN, 'checkpoint': checkpoint['checkpoint_path'],
                                  'sha256': checkpoint['checkpoint_sha256'], 'epoch': checkpoint['epoch'], 'global_step': checkpoint['global_step']})
        results.append(result)
    write('TARGET_NAS_PARSE_RECEIPT.json', results)
    print('CL829_NAS_RETRY_PREPARED', json.dumps(results, sort_keys=True))


if __name__ == '__main__':
    main()
