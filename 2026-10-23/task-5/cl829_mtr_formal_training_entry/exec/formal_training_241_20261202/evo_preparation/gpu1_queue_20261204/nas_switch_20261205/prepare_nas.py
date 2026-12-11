"""Bind the owner-directed NAS continuation after a0004's complete epoch boundary."""
import difflib
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path('/home/thsxw/mtr_formal_241')
OLD = ROOT / 'evo_receipt_resume_20261205'
DEST = ROOT / 'evo_nas_20261205'
PARENT = ROOT / 'runs/cl829-mtr-womd-s20261006-a0004'
IDENTITY = 'cl829-mtr-womd-s20261006-a0005'
RUN = '582c7f998b35424aac127279f6582e75'
OLD_CONFIG_SHA = '06dac04294b8150a48e2f1c6280fe6f1cee8ce1dfd2db1d62e4155368effa5f8'
NAS = Path('/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205')
MOUNT = {'path': '/home/thsxw/labdrive_home', 'fstype': 'fuse.sshfs',
         'source': 'thsxw@140.112.28.100:/home'}
CHECKPOINT_CODE_SHA = 'c5ce221f379f8e5a28cd6f409c57f4f38a3a00c6783f159fbb939cd489180ead'
RUNTIME_CODE_SHA = '79049d728e6cbf13a0a49c5eb5dff508016b128c1a35cf2863b4416f2d09514a'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write(name, value):
    path = DEST / name
    with path.open('xb') as handle:
        handle.write((json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False) + '\n').encode())
    return {'path': str(path), 'sha256': sha(path)}


def main():
    source = OLD / 'MTR_WOMD_S20261006_RESUME.json'
    assert sha(source) == OLD_CONFIG_SHA
    previous = json.loads(source.read_bytes())
    work = ROOT / 'formal_training_resume_20261205/s20261006'
    assert json.loads((work / 'exit.json').read_bytes())['exit_code'] == 12  # native controlled_stopped
    end_path = PARENT / 'runs' / RUN / 'run_end_record.json'
    end = json.loads(end_path.read_bytes())
    assert end['terminal_state'] == 'controlled_stopped' and end['completed_epochs'] == 2 and end['target_epochs'] == 40
    lineage = PARENT / 'RUN_LINEAGE.jsonl'
    start, checkpoint = [json.loads(line) for line in lineage.read_bytes().splitlines()]
    assert start['run_id'] == RUN and checkpoint['epoch'] == 2 and checkpoint['global_step'] == 3802
    assert checkpoint['kind'] == 'checkpoint_complete'
    nas_receipt = Path(checkpoint['checkpoint_path'] + '.nas_migration.tensor_digests.json')
    assert nas_receipt.is_file()
    assert sha(NAS / '20261006' / (Path(checkpoint['checkpoint_path']).name + '.replica')) == checkpoint['checkpoint_sha256']
    assert not DEST.exists() and not (ROOT / 'runs' / IDENTITY).exists()
    DEST.mkdir()
    (DEST / 'entry_evo').mkdir()
    code = {}
    for name, want in previous['fields']['entry_code_sha256']['value'].items():
        path = OLD / 'entry_evo' / name
        assert sha(path) == want
        raw = path.read_bytes()
        if name == 'mtr_runtime.py':
            before = raw
            old = b"                or continuation['attempt_ids'] != registration['attempt_ids'] + [values['run_identity']]):"
            new = b"""                or continuation['attempt_ids'][:len(registration['attempt_ids'])] != registration['attempt_ids']
                or continuation['attempt_ids'][-1] != values['run_identity']
                or len(continuation['attempt_ids']) != len(set(continuation['attempt_ids']))):"""
            assert raw.count(old) == 1
            raw = raw.replace(old, new)
            assert hashlib.sha256(raw).hexdigest() == RUNTIME_CODE_SHA
            diff = ''.join(difflib.unified_diff(before.decode().splitlines(True), raw.decode().splitlines(True),
                                              fromfile='a0004/mtr_runtime.py', tofile='nas/mtr_runtime.py'))
            with (DEST / 'NAS_REGISTRATION_HISTORY.diff').open('xb') as handle:
                handle.write(diff.encode())
        if name == 'entry_checkpoint.py':
            before = raw
            old = b"        kept['mtr'] = {k: v for k, v in kept['mtr'].items() if k not in ('restart', 'mount_status_path')}\n"
            new = old + b"""        restart = values['mtr'].get('restart')
        if restart is not None:
            record = json.loads(mtr_runtime.bound(restart).read_bytes())
            migration = record.get('replica_migration')
            if migration is not None:
                if kept['mtr']['replica'] != migration['to']:
                    raise ResumeRefused('Replica migration does not describe the configured destination')
                kept['mtr']['replica'] = migration['from']
"""
            assert raw.count(old) == 1
            raw = raw.replace(old, new)
            assert hashlib.sha256(raw).hexdigest() == CHECKPOINT_CODE_SHA
            diff = ''.join(difflib.unified_diff(before.decode().splitlines(True), raw.decode().splitlines(True),
                                              fromfile='a0004/entry_checkpoint.py', tofile='nas/entry_checkpoint.py'))
            with (DEST / 'NAS_BINDING.diff').open('xb') as handle:
                handle.write(diff.encode())
        with (DEST / 'entry_evo' / name).open('xb') as handle:
            handle.write(raw)
        code[name] = hashlib.sha256(raw).hexdigest()
    app_source = Path(previous['fields']['formal_run_application']['value']['path'])
    assert sha(app_source) == previous['fields']['formal_run_application']['value']['sha256']
    app = json.loads(app_source.read_bytes())
    mine, = [row for row in app['runs'] if row['run_identity'] == checkpoint['root_id']]
    mine['run_identity'] = IDENTITY
    mine['output_dir'] = str(ROOT / 'runs' / IDENTITY)
    mine['controlled_stop'] = {'control_path': str(ROOT / 'control/cl829-mtr-womd-s20261006/controlled_stop_a0005.json')}
    application = write('application_nas.json', app)
    registration_path = Path(previous['mtr']['registration']['path'])
    assert sha(registration_path) == previous['mtr']['registration']['sha256']
    base_registration = json.loads(registration_path.read_bytes())
    previous_restart = Path(previous['mtr']['restart']['path'])
    assert sha(previous_restart) == previous['mtr']['restart']['sha256']
    prior_binding = json.loads(previous_restart.read_bytes())['evidence']['attempt_registration']
    prior_registration = Path(prior_binding['path'])
    assert sha(prior_registration) == prior_binding['sha256']
    registration = json.loads(prior_registration.read_bytes())
    assert {key: value for key, value in registration.items() if key != 'attempt_ids'} == {
        key: value for key, value in base_registration.items() if key != 'attempt_ids'}
    assert registration['attempt_ids'] == base_registration['attempt_ids'] + [checkpoint['root_id']]
    assert IDENTITY not in registration['attempt_ids']
    registration['attempt_ids'].append(IDENTITY)
    attempt_registration = write('registration_s20261006_nas.json', registration)
    strategy = {'mode': 'mounted', 'mount': MOUNT, 'path': str(NAS / '20261006')}
    restart = write('restart_s20261006_nas.json', {
        'identity': registration['identity'], 'attempt_id': IDENTITY,
        'basis': registration['approved_restart_bases'][0], 'training_curve_used': False,
        'replica_migration': {'from': previous['mtr']['replica'], 'to': strategy},
        'evidence': {'attempt_registration': attempt_registration, 'completed_epoch': 2,
                     'parent_config': {'path': str(source), 'sha256': OLD_CONFIG_SHA},
                     'parent_end_record': {'path': str(end_path), 'sha256': sha(end_path)},
                     'checkpoint_sha256': checkpoint['checkpoint_sha256'],
                     'nas_receipt': {'path': str(nas_receipt), 'sha256': sha(nas_receipt)},
                     'owner_authority': 'Direct owner instruction: second copies via NAS to Lab Drive, as for MTR on 142.',
                     'owner_personal_quota_confirmed_sufficient': True,
                     'disposition': 'Owner-directed archive relocation at a complete epoch boundary; retain designated seed and resume without recomputing epochs.'}})
    documents = {}
    for seed in (20261006, 20261007, 20261008):
        if seed == 20261006:
            document = json.loads(source.read_bytes())
        else:
            p = ROOT / 'evo_memory_recovery_20261203' / f'MTR_WOMD_S{seed}_EVO_CANDIDATE.json'
            document = json.loads(p.read_bytes())
        fields = document['fields']
        fields['entry_code_sha256']['value'] = code
        fields['formal_run_application']['value'] = application
        document['mtr']['replica'] = {'mode': 'mounted', 'mount': MOUNT, 'path': str(NAS / str(seed))}
        if seed == 20261006:
            fields['run_identity']['value'] = IDENTITY
            fields['output_dir']['value'] = mine['output_dir']
            fields['controlled_stop']['value'] = mine['controlled_stop']
            fields['parent_roots']['value'] = previous['fields']['parent_roots']['value'] + [
                {'root_id': checkpoint['root_id'], 'path': str(PARENT), 'lineage_sha256': sha(lineage)}]
            records = PARENT / 'verification_records.jsonl'
            fields['verification_roots']['value'] = previous['fields']['verification_roots']['value'] + [
                {'path': str(records), 'sha256': sha(records)}]
            document['mtr']['restart'] = restart
            document['mtr']['mount_status_path'] = str(ROOT / 'control/cl829-mtr-womd-s20261006/mount_lost_a0005.json')
        documents[seed] = (document, write(f'MTR_WOMD_S{seed}_NAS.json', document))
    sys.path.insert(0, str(DEST / 'entry_evo'))
    import entry_checkpoint
    import entry_config
    import entry_ledger
    import entry_verification
    import lineage_check
    import mtr_runtime
    mtr_runtime.mount_identity(MOUNT)
    receipt = []
    for seed, (document, config) in documents.items():
        mode = 'resume' if seed == 20261006 else 'train'
        values = entry_config.resolve({key: value for key, value in document.items() if key != 'mtr'}, mode)
        entry_config.check_flow(values, mode, mode)
        values['mtr'] = document['mtr']
        mtr_runtime.check_options(values, document['mtr'], mode, {})
        entry_ledger.load_formal_application(values)
        item = {'seed': seed, 'mode': mode, 'config': config, 'resolve': 'PASS', 'check_flow': 'PASS',
                'mtr_check_options': 'PASS', 'application_loader': 'PASS', 'replica': document['mtr']['replica']}
        if seed == 20261006:
            assert entry_checkpoint.binding_config_sha256(values) == start['binding_config_sha256']
            view = lineage_check.load_bound_roots(values['parent_roots'])
            origin = entry_checkpoint.resolve_resume(view, checkpoint['root_id'], checkpoint['checkpoint_path'],
                                                     checkpoint['checkpoint_sha256'], RUN)
            problems = entry_checkpoint.qualify_row(view, origin, {key: start[key] for key in ('binding_config_sha256', 'manifest_sha256')})
            assert not problems, problems
            entry_verification.load_records(values['verification_roots'])
            item.update(binding_config_sha256=start['binding_config_sha256'], scientific_binding_equal_to_parent=True,
                        resume={'root_id': checkpoint['root_id'], 'run_id': RUN, 'checkpoint': checkpoint['checkpoint_path'],
                                'sha256': checkpoint['checkpoint_sha256'], 'epoch': 2, 'global_step': 3802})
        receipt.append(item)
    write('TARGET_NAS_PARSE_RECEIPT.json', receipt)
    print('CL829_NAS_CONFIGS_PREPARED', json.dumps(receipt, sort_keys=True))


if __name__ == '__main__':
    main()
