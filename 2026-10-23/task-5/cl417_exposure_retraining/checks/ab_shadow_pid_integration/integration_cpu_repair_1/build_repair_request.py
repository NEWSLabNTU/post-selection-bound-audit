"""Derive the first CPU repair request from the exact archived #2870 envelope."""

import ast
import base64
import difflib
import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
OLD = HERE.parent / 'integration_cpu_stage_r3'
AUTHORITY = '3a8fedbce44f39d8bb302de8dd686bd5c306e218fcc93c92c54602d31f8c6eab'
CPU_ROOT = '/home/thsxw/cl417_exposure/ab_shadow/cl417-ab-rehearsal-cpu-fix1'
REQUEST = 'CL417_AB_CPU_REPAIR_1_241.sh'
RUNNER_PIN = '6603345e779da38f4e92a3f77a9f5a08b106c35c40f46f9b37ff2a6002f817bc'
CLIENT_PIN = '71563f1952827cc8fdff6bb758d7170a64e1a66e6e26e834571c36b449c7085e'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def checked(path, digest):
    raw = path.read_bytes()
    if sha(raw) != digest:
        raise ValueError('source pin changed: ' + str(path))
    return raw


def pack(data):
    return (json.dumps(data, sort_keys=True, indent=2) + '\n').encode()


def write(name, data):
    with (HERE / name).open('xb') as file:
        file.write(data)
    return sha(data)


def replace_exact(text, old, new):
    if text.count(old) != 1:
        raise ValueError('unexpected anchor count: ' + old[:100])
    return text.replace(old, new, 1)


def patch_runner(old_runner, old_root, fragment):
    text = replace_exact(old_runner, old_root, CPU_ROOT)
    start, end = text.index('def probe(ready, bindings):'), text.index('def atomic_ops(sup):')
    fragment = fragment[fragment.index('def parse_client_transcript'):].rstrip()
    text = text[:start] + fragment + '\n\n\n' + text[end:]
    return text


def diff(name, old, new):
    raw = ''.join(difflib.unified_diff(old.splitlines(True), new.splitlines(True),
                                      fromfile='cpu_stage_r3/' + name, tofile='cpu_repair_1/' + name)).encode()
    write(name + '.diff', raw)


def main():
    checked(ROOT / 'DISPATCH_CL417_CPU_REPAIR_1_OF_2.md', AUTHORITY)
    archive = json.loads(checked(OLD / 'FROZEN_CPU_STAGE.json', '4cbdf55b423b1039b08c28e61561917ace7b07ef6027145c03382e016f41809b'))
    request = checked(OLD / archive['request'], archive['request_sha256'])
    heading, source = request.split(b"<<'CL417_CPU_STAGE_PY'\n", 1)
    body, tail = source.rsplit(b'CL417_CPU_STAGE_PY\n', 1)
    if tail or b'exec /usr/bin/timeout 150s python3 -I -B - ' not in heading:
        raise ValueError('original bounded request differs')
    old_root, coded, table_sha, prep_sha, runner_sha, interp = ast.literal_eval(ast.parse(body).body[0].value)
    complete = {key: base64.b64decode(data, validate=True) for key, data in coded.items()}
    table = json.loads(complete.pop('control/cpu_stage_roles.json'))
    preparation = json.loads(complete.pop('control/prepare_scope.json'))
    original_rows = {row['role']: row for row in table['roles']}
    if any((original_rows[k]['bytes'], original_rows[k]['sha256']) != (len(v), sha(v)) for k, v in complete.items()):
        raise ValueError('archived payload roles do not match the recorded manifest')
    old_runner = checked(OLD / 'site_runner.py', RUNNER_PIN).decode().replace('\r\n', '\n')
    old_client = checked(OLD / 'cpu_client.py', CLIENT_PIN).decode().replace('\r\n', '\n')
    if sha(complete['control/site_runner.py']) != RUNNER_PIN or sha(complete['control/cpu_client.py']) != CLIENT_PIN:
        raise ValueError('archive and dispatched original probe identities differ')
    runner = patch_runner(old_runner, old_root, (HERE / 'runner_probe_replacement.py').read_text(encoding='utf-8'))
    compile(runner, 'site_runner.py', 'exec')
    client = (HERE / 'cpu_client.py').read_bytes()
    compile(client, 'cpu_client.py', 'exec')
    write('site_runner.py', runner.encode())
    diff('site_runner.py', old_runner, runner)
    diff('cpu_client.py', old_client, client.decode())
    complete.update({'control/site_runner.py': runner.encode(), 'control/cpu_client.py': client})
    preparation.update(root=CPU_ROOT, attempt_id=CPU_ROOT.rsplit('/', 1)[-1], cpu_only_authority_sha256=AUTHORITY,
                       role_sha256={key: sha(raw) for key, raw in complete.items()})
    prepared = pack(preparation)
    complete['control/prepare_scope.json'] = prepared
    table.update(roles=[{'role': key, 'bytes': len(raw), 'sha256': sha(raw)} for key, raw in sorted(complete.items())],
                 staged_regular_bytes=sum(map(len, complete.values())))
    total = table['staged_regular_bytes']
    while True:
        table['maximum_regular_file_bytes'] = table['staged_regular_bytes'] + (
            table['per_runtime_file_cap'] * (table['runtime_file_count_cap'] + table['transient_file_count_cap']))
        table_raw = pack(table)
        next_bytes = total + len(table_raw)
        if next_bytes == table['staged_regular_bytes']:
            break
        table['staged_regular_bytes'] = next_bytes
    complete['control/cpu_stage_roles.json'] = table_raw
    b64 = {key: base64.b64encode(raw).decode() for key, raw in complete.items()}
    new_binding = (CPU_ROOT, b64, sha(table_raw), sha(prepared), sha(runner.encode()), interp)
    bootstrap = body.split(b'\n', 1)[1].decode()
    pre = bootstrap.index('    if path == target.parent:\n        try:')
    post = bootstrap.index('    meta = path.lstat()', pre)
    bootstrap = bootstrap[:pre] + bootstrap[post:]
    bootstrap_source = f'BOUND = {new_binding!r}\n' + bootstrap
    compile(bootstrap_source, REQUEST, 'exec')
    new_request = heading + b"<<'CL417_CPU_STAGE_PY'\n" + bootstrap_source.encode() + b'CL417_CPU_STAGE_PY\n'
    manifest = dict(archive, dispatch_sha256=AUTHORITY, repair_user_budget_index='1/2', remote_root=CPU_ROOT,
                    request=REQUEST, request_bytes=len(new_request), request_sha256=write(REQUEST, new_request),
                    roles_sha256=write('cpu_stage_roles.json', table_raw), preparation_sha256=write('prepare_scope.json', prepared),
                    staged_regular_bytes=table['staged_regular_bytes'], maximum_regular_file_bytes=table['maximum_regular_file_bytes'],
                    retained_original_roles={k: sha(v) for k, v in complete.items() if k not in {
                        'control/cpu_client.py', 'control/site_runner.py', 'control/cpu_stage_roles.json', 'control/prepare_scope.json'}},
                    argv=[*archive['argv'][:4], (HERE / REQUEST).relative_to(ROOT).as_posix(), '--timeout', '175'])
    frozen = write('FROZEN_CPU_REPAIR_1.json', pack(manifest))
    print(json.dumps({**manifest, 'manifest_sha256': frozen}, sort_keys=True))


if __name__ == '__main__':
    main()
