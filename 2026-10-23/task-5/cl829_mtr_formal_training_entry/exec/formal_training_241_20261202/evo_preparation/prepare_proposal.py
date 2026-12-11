"""Create review candidates locally; this program performs no remote operation."""
import base64
import copy
import difflib
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXEC = HERE.parents[1]
T5 = EXEC.parents[1]
OLD = EXEC / 'formal_preparation_241_20261202/observed'
ENTRY = EXEC / 'entry_womd_241_archive_r2'
REMOTE = '/home/thsxw/mtr_formal_241/evo_preparation_20261202'
OLD_DATA = '/home/thsxw/cl722_supp06_20261129/products'
NEW_DATA = '/mnt/evo/thsxw/mtr_formal_241_evo_20261202/products'


def encode(value):
    return (json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + '\n').encode()


def sha(data):
    return hashlib.sha256(data).hexdigest()


def differences(before, after, prefix=''):
    if isinstance(before, dict) and isinstance(after, dict):
        result = []
        for key in sorted(before.keys() | after.keys()):
            p = prefix + '/' + key
            if key not in before or key not in after:
                result.append({'path': p, 'before': before.get(key), 'after': after.get(key)})
            else:
                result.extend(differences(before[key], after[key], p))
        return result
    if isinstance(before, list) and isinstance(after, list) and len(before) == len(after):
        return [row for i, (a, b) in enumerate(zip(before, after))
                for row in differences(a, b, prefix + '/' + str(i))]
    return [] if before == after else [{'path': prefix, 'before': before, 'after': after}]


def main():
    candidate = HERE / 'candidates'
    candidate.mkdir()
    configs = {}
    for seed in (20261006, 20261007, 20261008):
        configs[seed] = json.loads((OLD / f'final/MTR_WOMD_S{seed}_FINAL.json').read_bytes())
    bound = configs[20261006]['fields']['entry_code_sha256']['value']
    packet = []

    def add(name, destination, raw):
        local = candidate / name
        local.parent.mkdir(parents=True, exist_ok=True)
        local.write_bytes(raw)
        packet.append({'local': name, 'path': destination, 'sha256': sha(raw),
                       'bytes': len(raw), 'base64': base64.b64encode(raw).decode()})
        return {'path': destination, 'sha256': sha(raw)}

    for name, digest in sorted(bound.items()):
        raw = (ENTRY / name).read_bytes()
        assert sha(raw) == digest
        if name == 'mtr_ordered_data.py':
            text = raw.decode()
            old = "allowed = Path('/home/thsxw/cl722_supp06_20261129/products')"
            assert text.count(old) == 1
            changed = text.replace(old, f"allowed = Path('{NEW_DATA}')")
            raw = changed.encode()
            (HERE / 'ENTRY_STORAGE_PATH.diff').write_bytes(''.join(difflib.unified_diff(
                text.splitlines(True), changed.splitlines(True), fromfile='accepted/mtr_ordered_data.py',
                tofile='candidate/mtr_ordered_data.py')).encode())
            new_reader_digest = sha(raw)
        add('entry_evo/' + name, REMOTE + '/entry_evo/' + name, raw)

    application = json.loads((OLD / 'application/womd_formal_application_r2.json').read_bytes())
    app_before = copy.deepcopy(application)
    row = next(row for row in application['runs'] if row['seed'] == 20261006)
    old_attempt = row['run_identity']
    new_attempt = old_attempt.replace('-a0001', '-a0002')
    row['run_identity'] = new_attempt
    row['output_dir'] = row['output_dir'].replace(old_attempt, new_attempt)
    row['controlled_stop']['control_path'] = row['controlled_stop']['control_path'].replace(
        'controlled_stop.json', 'controlled_stop_evo_a0002.json')
    app_binding = add('application_evo_candidate.json', REMOTE + '/application_evo_candidate.json', encode(application))

    registration_raw = (OLD / 'control/s20261006/registration.json').read_bytes()
    registration = json.loads(registration_raw)
    assert registration['attempt_ids'] == [old_attempt]
    registration['attempt_ids'].append(new_attempt)
    registration_binding = add('registration_s20261006_evo_candidate.json',
                               REMOTE + '/registration_s20261006_evo_candidate.json', encode(registration))
    config_rows = []
    for seed, original in configs.items():
        doc = copy.deepcopy(original)
        v, mtr = doc['fields'], doc['mtr']
        v['cache_path']['value'] = NEW_DATA
        for root in v['train_roots']['value']:
            for key in ('h5_dir', 'train_data_path'):
                assert root[key].startswith(OLD_DATA + '/')
                root[key] = NEW_DATA + root[key][len(OLD_DATA):]
        v['entry_code_sha256']['value']['mtr_ordered_data.py'] = new_reader_digest
        v['formal_run_application']['value'] = app_binding
        if seed == 20261006:
            v['run_identity']['value'] = new_attempt
            v['output_dir']['value'] = v['output_dir']['value'].replace(old_attempt, new_attempt)
            if old_attempt in v['exp_name']['value']:
                v['exp_name']['value'] = v['exp_name']['value'].replace(old_attempt, new_attempt)
            v['controlled_stop']['value'] = copy.deepcopy(row['controlled_stop'])
            mtr['registration'] = registration_binding
            mtr['mount_status_path'] = mtr['mount_status_path'].replace('a0001', 'a0002')
        doc['status'] = 'CL829_EVO_STORAGE_CANDIDATE_REQUIRES_SWITCH_RULING'
        doc['notice'] = 'Storage-path candidate and explicit first-seed attempt disposition; not a launch authorization.'
        # No scientific or reader fields beyond these explicit storage/identity paths change.
        changed = differences(original, doc)
        allowed = ('/fields/cache_path/value', '/fields/train_roots/value/',
                   '/fields/entry_code_sha256/value/mtr_ordered_data.py',
                   '/fields/formal_run_application/value/', '/status', '/notice')
        if seed == 20261006:
            allowed += ('/fields/run_identity/value', '/fields/output_dir/value', '/fields/exp_name/value',
                        '/fields/controlled_stop/value/control_path', '/mtr/registration/', '/mtr/mount_status_path')
        for change in changed:
            p = change['path']
            assert any(p == item or (item.endswith('/') and p.startswith(item)) for item in allowed), change
            if p.startswith('/fields/train_roots/value/'):
                assert p.endswith('/h5_dir') or p.endswith('/train_data_path'), change
        binding = add(f'MTR_WOMD_S{seed}_EVO_CANDIDATE.json',
                      REMOTE + f'/MTR_WOMD_S{seed}_EVO_CANDIDATE.json', encode(doc))
        config_rows.append({'seed': seed, 'before_file_sha256': sha((OLD / f'final/MTR_WOMD_S{seed}_FINAL.json').read_bytes()),
                            'candidate': binding, 'changes': changed})
    (HERE / 'CONFIG_STORAGE_DIFF.json').write_bytes(encode(config_rows))
    (HERE / 'APPLICATION_AND_REGISTRATION_DIFF.json').write_bytes(encode({
        'application': differences(app_before, application),
        'registration': differences(json.loads(registration_raw), registration)}))
    inventory = json.loads((HERE / 'EVO_INVENTORY.json').read_bytes())
    (HERE / 'MTR_INPUT_COPY_MANIFEST.json').write_bytes(encode({
        'source_config_sha256': config_rows[0]['before_file_sha256'],
        'files': inventory['files'], 'file_count': inventory['file_count'], 'total_bytes': inventory['total_bytes']}))

    # Derive the existing verified three-hash relocation procedure, with two exact admitted sources.
    existing = (T5 / 'cl417_exposure_retraining/remote/reloc_copy_241.py').read_text(encoding='utf-8')
    body = existing[existing.index('import hashlib'):existing.index('\ndef phase_b():')]
    body = body.replace("CTL, SRC, ROOTS = sys.argv[1], sys.argv[2], json.loads(open(sys.argv[3]).read())",
                        "CTL, SRC = sys.argv[1], sys.argv[2]")
    body = body.replace("'/home/thsxw/cl417_evo_relocated/'", "'/home/thsxw/cl829_evo_relocated_20261202/'")
    body = body.replace("'.cl417_removing'", "'.cl829_moving_20261202'")
    body = '\n'.join(line for line in body.splitlines()
                     if not line.startswith(('HOME_ROOTS =', 'EVO_ROOTS =', 'MARGIN ='))) + '\n'
    body = body.replace("for n in sorted(files):", "for n in sorted(files + [n for n in dirs if os.path.islink(os.path.join(d, n))]):")
    body = body.replace("if not SRC.startswith(EVO_PREFIX + 'womd_train/') or os.path.islink(SRC) or not os.path.isdir(SRC):",
                        "if SRC not in ('/mnt/evo/thsxw/unitraj_av2_v1/data', '/mnt/evo/thsxw/womd_train') or os.path.realpath(SRC) != SRC or not os.path.isdir(SRC):")
    body = body.replace("fail('SRC must be a plain directory under /mnt/evo/thsxw/womd_train/')", "fail('source is not one of the two exact reviewed directories')")
    body = body.replace('os.makedirs(os.path.dirname(DST))', 'os.makedirs(os.path.dirname(DST), exist_ok=True)')
    relocation = ('"""Review candidate: copy, verify, preserve the old path, release SSD allocation. Not executed."""\n' + body +
                  "\nif __name__ == '__main__':\n    log(event='start', src=SRC, dst=DST, pid=os.getpid())\n    phase_a()\n")
    (HERE / 'relocate_old_candidate.py').write_bytes(relocation.encode())
    (HERE / 'RELOCATION_PROCEDURE.diff').write_bytes(''.join(difflib.unified_diff(
        existing.splitlines(True), relocation.splitlines(True), fromfile='existing/reloc_copy_241.py',
        tofile='candidate/relocate_old_candidate.py')).encode())

    # Retain the existing fresh-environment/background launch; change storage/config paths and the admitted first attempt.
    launch = (HERE.parent / 'start_20261006.sh').read_text(encoding='utf-8')
    launch = launch.replace('formal_training_20261202', 'formal_training_evo_20261202')
    launch = launch.replace('formal_preparation_20261202/final', 'evo_preparation_20261202')
    launch = launch.replace('womd_accept_20261202_01/archive_entry_r2/entry_launcher.py', 'evo_preparation_20261202/entry_evo/entry_launcher.py')
    launch = launch.replace(old_attempt, new_attempt)
    for record in config_rows:
        seed = record['seed']
        launch = launch.replace(record['before_file_sha256'], record['candidate']['sha256'])
        launch = launch.replace(f'MTR_WOMD_S{seed}_FINAL.json', f'MTR_WOMD_S{seed}_EVO_CANDIDATE.json')
    launch = launch.replace("f'MTR_WOMD_S{seed}_FINAL.json'", "f'MTR_WOMD_S{seed}_EVO_CANDIDATE.json'")
    (HERE / 'start_20261006_evo_candidate.sh').write_bytes(launch.encode())
    # This file is the exact small installation payload; its target parser is supplied separately.
    (HERE / 'CANDIDATE_INSTALL_PACKET.json').write_bytes(encode({'files': packet}))
    bundle = {p.name: {'sha256': sha(p.read_bytes()), 'bytes': p.stat().st_size}
              for p in HERE.iterdir() if p.is_file() and p.suffix in ('.json', '.py', '.sh', '.diff')}
    (HERE / 'PROPOSAL_BYTE_MANIFEST.json').write_bytes(encode(bundle))
    print(json.dumps({'configs': [{k: row[k] for k in ('seed', 'candidate')} for row in config_rows],
                      'changed_fields_per_seed': [len(row['changes']) for row in config_rows],
                      'reader_sha256': new_reader_digest, 'payload_files': len(packet)}, indent=2))


if __name__ == '__main__':
    main()
