"""Prepare the minimal handle-lifetime recovery for review; no remote execution."""
import ast
import base64
import copy
import difflib
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE.parent
REMOTE = '/home/thsxw/mtr_formal_241/evo_memory_recovery_20261203'
CTL = '/home/thsxw/mtr_formal_241/evo_switch_20261202'
SEEDS = (20261006, 20261007, 20261008)
ACCEPTED = ('1cce2e75ce99d819b855370728ba8a7d12893c9e7132e3320e7e1c0fca7f80ae',
            '8c7b460ea209ac00fd03fcfbd6654bce19364e1a674091fcfcec7a083b72a094',
            'a2782e7f87c70e47bdb708ce90fe97243c5b5cc2ae8643e58bf480eb09b9ae54')


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def encode(value):
    return (json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + '\n').encode()


def diff(before, after, path=''):
    if isinstance(before, dict) and isinstance(after, dict):
        rows = []
        for key in sorted(before.keys() | after.keys()):
            sub = path + '/' + key
            rows.extend(diff(before[key], after[key], sub) if key in before and key in after
                        else [{'path': sub, 'before': before.get(key), 'after': after.get(key)}])
        return rows
    if isinstance(before, list) and isinstance(after, list) and len(before) == len(after):
        return [row for i, (a, b) in enumerate(zip(before, after)) for row in diff(a, b, path + '/' + str(i))]
    return [] if before == after else [{'path': path, 'before': before, 'after': after}]


def main():
    candidate = HERE / 'candidates'
    candidate.mkdir()
    originals = {}
    for seed, expected in zip(SEEDS, ACCEPTED):
        raw = (BASE / f'candidates/MTR_WOMD_S{seed}_EVO_CANDIDATE.json').read_bytes()
        assert sha(raw) == expected
        originals[seed] = json.loads(raw)
    packet = []

    def add(name, raw):
        path = candidate / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(raw)
        packet.append({'local': name, 'path': REMOTE + '/' + name,
                       'bytes': len(raw), 'sha256': sha(raw), 'base64': base64.b64encode(raw).decode()})
        return {'path': REMOTE + '/' + name, 'sha256': sha(raw)}

    reader_digest = None
    unchanged = []
    for name, expected in sorted(originals[SEEDS[0]]['fields']['entry_code_sha256']['value'].items()):
        raw = (BASE / 'candidates/entry_evo' / name).read_bytes()
        assert sha(raw) == expected
        if name == 'mtr_ordered_data.py':
            text = raw.decode('utf-8')
            old = '                if file_path not in self.file_cache:\n                    self.file_cache[file_path] = self._get_file(file_path)'
            new = '                if file_path not in self.file_cache:\n                    for opened in self.file_cache.values():\n                        opened.close()\n                    self.file_cache.clear()\n                    self.file_cache[file_path] = self._get_file(file_path)'
            assert text.count(old) == 1
            changed = text.replace(old, new)
            raw = changed.encode('utf-8')
            (HERE / 'MTR_HANDLE_LIFETIME.diff').write_text(''.join(difflib.unified_diff(
                text.splitlines(True), changed.splitlines(True),
                fromfile='accepted/entry_evo/mtr_ordered_data.py',
                tofile='candidate/entry_evo/mtr_ordered_data.py')), encoding='utf-8')
            reader_digest = sha(raw)
        else:
            unchanged.append(name)
        ast.parse(raw)
        add('entry_evo/' + name, raw)
    assert reader_digest is not None and len(unchanged) == 16

    old_application = json.loads((BASE / 'candidates/application_evo_candidate.json').read_bytes())
    application = copy.deepcopy(old_application)
    row = next(row for row in application['runs'] if row['seed'] == SEEDS[0])
    old_attempt = row['run_identity']
    new_attempt = old_attempt.replace('-a0002', '-a0003')
    row['run_identity'] = new_attempt
    row['output_dir'] = row['output_dir'].replace(old_attempt, new_attempt)
    row['controlled_stop']['control_path'] = row['controlled_stop']['control_path'].replace(
        'controlled_stop_evo_a0002.json', 'controlled_stop_memory_a0003.json')
    app_binding = add('application_evo_candidate.json', encode(application))
    old_registration = json.loads((BASE / 'candidates/registration_s20261006_evo_candidate.json').read_bytes())
    registration = copy.deepcopy(old_registration)
    assert registration['attempt_ids'][-1] == old_attempt
    registration['attempt_ids'].append(new_attempt)
    registration_binding = add('registration_s20261006_evo_candidate.json', encode(registration))

    config_rows = []
    for seed, original in originals.items():
        document = copy.deepcopy(original)
        fields = document['fields']
        fields['entry_code_sha256']['value']['mtr_ordered_data.py'] = reader_digest
        fields['formal_run_application']['value'] = app_binding
        if seed == SEEDS[0]:
            fields['run_identity']['value'] = new_attempt
            fields['output_dir']['value'] = fields['output_dir']['value'].replace(old_attempt, new_attempt)
            fields['controlled_stop']['value'] = copy.deepcopy(row['controlled_stop'])
            document['mtr']['registration'] = registration_binding
            document['mtr']['mount_status_path'] = document['mtr']['mount_status_path'].replace('a0002', 'a0003')
        changes = diff(original, document)
        allowed = ('/fields/entry_code_sha256/value/mtr_ordered_data.py', '/fields/formal_run_application/value/')
        if seed == SEEDS[0]:
            allowed += ('/fields/run_identity/value', '/fields/output_dir/value',
                        '/fields/controlled_stop/value/control_path', '/mtr/registration/', '/mtr/mount_status_path')
        assert all(any(change['path'] == p or (p.endswith('/') and change['path'].startswith(p)) for p in allowed) for change in changes)
        binding = add(f'MTR_WOMD_S{seed}_EVO_CANDIDATE.json', encode(document))
        config_rows.append({'seed': seed, 'before_sha256': ACCEPTED[SEEDS.index(seed)], 'candidate': binding, 'changes': changes})
    (HERE / 'CONFIG_MEMORY_DIFF.json').write_bytes(encode(config_rows))
    (HERE / 'APPLICATION_REGISTRATION_DIFF.json').write_bytes(encode({
        'application': diff(old_application, application), 'registration': diff(old_registration, registration)}))
    (HERE / 'MEMORY_INSTALL_PACKET_20261203.json').write_bytes(encode({'files': packet}))

    installer_before = (BASE / 'install_evo_candidates.py').read_text(encoding='utf-8')
    installer = installer_before.replace('/home/thsxw/mtr_formal_241/evo_preparation_20261202', REMOTE)
    assert installer != installer_before
    (HERE / 'install_memory_recovery_20261203.py').write_bytes(installer.encode())
    launch_before = (BASE / 'start_20261006_evo_candidate.sh').read_text(encoding='utf-8')
    launch = launch_before.replace('formal_training_evo_20261202', 'formal_training_memory_20261203')
    launch = launch.replace('evo_preparation_20261202', 'evo_memory_recovery_20261203').replace(old_attempt, new_attempt)
    for item in config_rows:
        launch = launch.replace(item['before_sha256'], item['candidate']['sha256'])
    (HERE / 'start_20261006_memory_candidate.sh').write_bytes(launch.encode())
    reader_before = (BASE / 'read_evo_throughput.py').read_text(encoding='utf-8')
    reader = reader_before.replace(old_attempt, new_attempt)
    assert reader != reader_before
    (HERE / 'read_memory_throughput_20261203.py').write_bytes(reader.encode())
    for name, before, after in (('INSTALLER.diff', installer_before, installer),
                                ('START_WRAPPER.diff', launch_before, launch),
                                ('THROUGHPUT_READER.diff', reader_before, reader)):
        (HERE / name).write_text(''.join(difflib.unified_diff(before.splitlines(True), after.splitlines(True),
            fromfile='accepted/' + name, tofile='candidate/' + name)), encoding='utf-8')

    names = ('install_memory_recovery_20261203.py', 'MEMORY_INSTALL_PACKET_20261203.json', 'read_memory_throughput_20261203.py')
    payload = [{'name': name, 'bytes': (HERE / name).stat().st_size, 'sha256': sha((HERE / name).read_bytes()),
                'base64': base64.b64encode((HERE / name).read_bytes()).decode()} for name in names]
    encoded = base64.b64encode(encode(payload)).decode()
    stage = """set -euo pipefail
date -Iseconds
ctl=/home/thsxw/mtr_formal_241/evo_switch_20261202
test -f "$ctl/MTR_INPUT_COPY_RECEIPT.json"
/usr/bin/python3 -I -S -B - <<'CL829_MEMORY_INSTALL'
import base64,hashlib,json
from pathlib import Path
root=Path(%r)
assert root.resolve(strict=True)==root
rows=json.loads(base64.b64decode(%r,validate=True))
for row in rows:
    assert Path(row['name']).name==row['name']
    raw=base64.b64decode(row['base64'],validate=True)
    assert len(raw)==row['bytes'] and hashlib.sha256(raw).hexdigest()==row['sha256']
    with (root/row['name']).open('xb') as stream:stream.write(raw)
print('CL829_MEMORY_STAGED',json.dumps([{k:v for k,v in row.items() if k!='base64'} for row in rows],sort_keys=True))
CL829_MEMORY_INSTALL
/usr/bin/python3 -I -S -B "$ctl/install_memory_recovery_20261203.py" "$ctl/MEMORY_INSTALL_PACKET_20261203.json"
""" % (CTL, encoded)
    (HERE / 'install_memory_candidates.sh').write_bytes(stage.encode())
    provenance = {'accepted_source_directory': str(BASE), 'remote_candidate_root': REMOTE,
                  'unchanged_entry_modules': unchanged, 'changed_entry_module': 'mtr_ordered_data.py',
                  'changed_reader_sha256': reader_digest, 'payload_files': len(packet),
                  'config_differences_per_seed': [len(row['changes']) for row in config_rows],
                  'registered_attempt_candidate': new_attempt,
                  'execution_status': 'local candidate; no target installation or training executed'}
    (HERE / 'CANDIDATE_PROVENANCE.json').write_bytes(encode(provenance))
    manifest = {str(path.relative_to(HERE)).replace('\\', '/'): {'bytes': path.stat().st_size, 'sha256': sha(path.read_bytes())}
                for path in sorted(HERE.rglob('*')) if path.is_file() and path.name != 'FINAL_BYTE_MANIFEST.json'}
    (HERE / 'FINAL_BYTE_MANIFEST.json').write_bytes(encode(manifest))
    print(json.dumps({'provenance': provenance, 'configs': config_rows,
                     'files': {name: manifest[name] for name in ('MTR_HANDLE_LIFETIME.diff', 'CONFIG_MEMORY_DIFF.json',
                     'APPLICATION_REGISTRATION_DIFF.json', 'MEMORY_INSTALL_PACKET_20261203.json',
                     'install_memory_recovery_20261203.py', 'install_memory_candidates.sh',
                     'start_20261006_memory_candidate.sh', 'read_memory_throughput_20261203.py', 'CANDIDATE_PROVENANCE.json')}}, indent=2))


if __name__ == '__main__':
    main()
