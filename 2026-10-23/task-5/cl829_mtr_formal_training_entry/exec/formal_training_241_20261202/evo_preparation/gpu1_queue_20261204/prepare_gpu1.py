"""Rebind the approved, still-uninstalled a0003 package to the owner's GPU1 slot."""
import ast
import base64
import copy
import difflib
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / 'memory_recovery_candidate_20261203'
CTL = '/home/thsxw/mtr_formal_241/gpu1_queue_20261204'
GPU0 = 'GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f'
GPU1 = 'GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581'


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def encode(value):
    return (json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + '\n').encode()


def changes(before, after, path=''):
    if isinstance(before, dict) and isinstance(after, dict):
        return [row for key in sorted(before.keys() | after.keys())
                for row in changes(before.get(key), after.get(key), path + '/' + key)]
    if isinstance(before, list) and isinstance(after, list) and len(before) == len(after):
        return [row for i, (a, b) in enumerate(zip(before, after)) for row in changes(a, b, path + '/' + str(i))]
    return [] if before == after else [{'path': path, 'before': before, 'after': after}]


def main():
    candidate = HERE / 'candidates'
    candidate.mkdir()
    accepted = json.loads((BASE / 'MEMORY_INSTALL_PACKET_20261203.json').read_bytes())
    rows, config_rows = [], []
    for row in accepted['files']:
        data = base64.b64decode(row['base64'], validate=True)
        assert sha(data) == row['sha256'] and len(data) == row['bytes']
        if Path(row['local']).name.startswith('MTR_WOMD_S'):
            original = json.loads(data)
            document = copy.deepcopy(original)
            document['fields']['gpu_bus_id']['value'] = '00000000:04:00.0'
            document['fields']['required_process_env']['value']['CUDA_VISIBLE_DEVICES'] = GPU1
            difference = changes(original, document)
            assert {item['path'] for item in difference} == {
                '/fields/gpu_bus_id/value', '/fields/required_process_env/value/CUDA_VISIBLE_DEVICES'}
            assert document['fields']['devices']['value'] == [0]
            data = encode(document)
            config_rows.append({'name': row['local'], 'before_sha256': row['sha256'],
                                'after_sha256': sha(data), 'changes': difference})
        path = candidate / row['local']
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
        rows.append({**row, 'bytes': len(data), 'sha256': sha(data), 'base64': base64.b64encode(data).decode()})
    assert len(rows) == 22 and len(config_rows) == 3
    (HERE / 'GPU1_INSTALL_PACKET.json').write_bytes(encode({'files': rows}))
    (HERE / 'GPU_BINDING_DIFF.json').write_bytes(encode(config_rows))

    old = (BASE / 'start_20261006_memory_candidate.sh').read_text(encoding='utf-8')
    new = old.replace(GPU0, GPU1)
    for row in config_rows:
        new = new.replace(row['before_sha256'], row['after_sha256'])
    marker = "    if cwd==str(root) or cwd.startswith(str(root)+'/') or any(arg.startswith((str(root)+'/').encode()) for arg in args):"
    exemption = "    if proc.name==os.environ.get('CL829_GPU_WAIT_PID') and [arg for arg in args if arg]==[b'/usr/bin/python3',b'-I',b'-S',b'-B',b'" + CTL + "/wait_gpu1_and_start.py']:\n        continue\n"
    assert new.count(marker) == 1
    new = new.replace(marker, exemption + marker)
    (HERE / 'start_a0003_gpu1.sh').write_bytes(new.encode())
    (HERE / 'START_GPU1.diff').write_text(''.join(difflib.unified_diff(old.splitlines(True), new.splitlines(True),
        fromfile='approved/start_a0003_gpu0.sh', tofile='owner_gpu1/start_a0003_gpu1.sh')), encoding='utf-8')

    spec = {'gpu_uuid': GPU1, 'gpu_bus_id': '00000000:04:00.0',
            'minimum_free_mib': 22528, 'poll_seconds': 60,
            'start_script_sha256': sha(new.encode()),
            'pairs': [
                {'arm': 'M_X', 'pid': 4065366, 'start_ticks': 656731709, 'target_epochs': 100,
                 'run_id': '3e908c693ae948b6b310fc196bff63c7',
                 'end_record_path': '/home/thsxw/cl417_exposure/mx_s20261008/runtime/cl417-mx-s20261008-v3/runs/3e908c693ae948b6b310fc196bff63c7/run_end_record.json'},
                {'arm': 'M_Y', 'pid': 68645, 'start_ticks': 656767074, 'target_epochs': 100,
                 'run_id': '00312e3fde604977ae0dbd7329139721',
                 'end_record_path': '/home/thsxw/cl417_exposure/my_s20261008/runtime/cl417-my-s20261008-v3/runs/00312e3fde604977ae0dbd7329139721/run_end_record.json'}]}
    (HERE / 'QUEUE_SPEC.json').write_bytes(encode(spec))
    for name in ('install_memory_recovery_20261203.py', 'read_memory_throughput_20261203.py'):
        (HERE / name).write_bytes((BASE / name).read_bytes())
    ast.parse((HERE / 'wait_gpu1_and_start.py').read_bytes())

    names = ('install_memory_recovery_20261203.py', 'GPU1_INSTALL_PACKET.json',
             'start_a0003_gpu1.sh', 'wait_gpu1_and_start.py', 'QUEUE_SPEC.json',
             'read_memory_throughput_20261203.py')
    payload = [{'name': name, 'bytes': (HERE / name).stat().st_size,
                'sha256': sha((HERE / name).read_bytes()),
                'base64': base64.b64encode((HERE / name).read_bytes()).decode()} for name in names]
    encoded = base64.b64encode(encode(payload)).decode()
    install = """set -euo pipefail
date -Iseconds
/usr/bin/python3 -I -S -B - <<'CL829_GPU1_INSTALL'
import base64,hashlib,json
from pathlib import Path
root=Path(%r)
root.mkdir(exist_ok=False)
assert root.resolve(strict=True)==root
rows=json.loads(base64.b64decode(%r,validate=True))
for row in rows:
    assert Path(row['name']).name==row['name']
    raw=base64.b64decode(row['base64'],validate=True)
    assert len(raw)==row['bytes'] and hashlib.sha256(raw).hexdigest()==row['sha256']
    with (root/row['name']).open('xb') as stream:stream.write(raw)
print('CL829_GPU1_STAGED',json.dumps([{k:v for k,v in row.items() if k!='base64'} for row in rows],sort_keys=True))
CL829_GPU1_INSTALL
ctl=%s
/usr/bin/python3 -I -S -B "$ctl/install_memory_recovery_20261203.py" "$ctl/GPU1_INSTALL_PACKET.json"
nohup /usr/bin/python3 -I -S -B "$ctl/wait_gpu1_and_start.py" > "$ctl/queue_stdout.txt" 2> "$ctl/queue_stderr.txt" < /dev/null &
queue_pid=$!
printf 'CL829_GPU1_QUEUE_SUBMITTED %%s\\n' "$queue_pid"
""" % (CTL, encoded, CTL)
    (HERE / 'install_and_queue_gpu1.sh').write_bytes(install.encode())
    provenance = {'authority': 'Direct owner approval to install/start a0003 and wait for GPU1 after M_X/M_Y; owner explicitly said no further review.',
                  'unchanged_entry_modules': 17, 'unchanged_application_and_registration': True,
                  'gpu_binding_leaves_per_config': [len(row['changes']) for row in config_rows],
                  'logical_device': 0, 'physical_gpu': 1, 'physical_gpu_uuid': GPU1,
                  'remote_control': CTL, 'existing_target_package_root': '/home/thsxw/mtr_formal_241/evo_memory_recovery_20261203',
                  'queue_scope': 'One-shot server-side resource wait, then one startup call and exit; no changes to M_X/M_Y or other users processes.',
                  'startup_process_check': 'Exempts the exact bound queue parent PID/argv, while retaining the existing exclusion of active MTR task processes.',
                  'target_execution': 'not yet executed'}
    (HERE / 'GPU1_PROVENANCE.json').write_bytes(encode(provenance))
    files = {name: {'bytes': (HERE / name).stat().st_size, 'sha256': sha((HERE / name).read_bytes())}
             for name in (*names, 'install_and_queue_gpu1.sh', 'GPU_BINDING_DIFF.json', 'GPU1_PROVENANCE.json')}
    (HERE / 'GPU1_BYTE_MANIFEST.json').write_bytes(encode(files))
    print(json.dumps({'configs': config_rows, 'files': files, 'provenance': provenance}, indent=2))


if __name__ == '__main__':
    main()
