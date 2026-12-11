"""Package only the bound r5 cache code, its historical inputs, and signed work order."""
from hashlib import sha256
import io
import json
from pathlib import Path
import tarfile

from run_full_s05 import (AUTOBOT, BINDING, BUILD, CODE, REGISTRATION, RELEASE, REHEARSAL_CACHE,
                          REHEARSAL_INPUT, REHEARSAL_TRANSPORT, SIGNATURE, SUPPLEMENT)


task = Path(__file__).resolve().parents[1]
t5 = task.parent
records = task / 'records'
previous = records / 'rehearsal_r4_exec_01'
out = records / 's05_full_01'


def checked(payload, expected, label):
    actual = sha256(payload).hexdigest()
    print(f'{label}: observed={actual} expected={expected}')
    if actual != expected:
        raise ValueError(label)
    return payload


def step(logroot, folder, op, expected_receipt):
    log = t5 / logroot / folder
    meta = json.loads((log / 'meta.json').read_bytes())
    raw = checked((log / 'stdout.txt').read_bytes(), meta['stdout_sha256'], str(log / 'stdout.txt'))
    row, = [json.loads(line.split(' ', 1)[1]) for line in raw.decode().splitlines() if line.startswith('CL788_STEP_END ')]
    if (meta['rc'], row['rc'], row['step'], row['scope'], row['receipt']['sha256'], row['receipt_body']['cache_sha256']) != (
         0, 0, op, 'rehearsal', expected_receipt, REHEARSAL_CACHE):
        raise ValueError(f'rehearsal predecessor {op} differs')
    return row['receipt_body']


def add(bundle, name, data):
    item = tarfile.TarInfo(name)
    item.size, item.mode, item.mtime = len(data), 0o600, 0
    bundle.addfile(item, io.BytesIO(data))


def main():
    logs_142 = 'cl471_wayformer_training/remote/ssh142_log'
    transport = step('cl131_post_seed2_tools/phase_b/ssh_log', '3304_10.4.42.241', 'transfer', REHEARSAL_TRANSPORT)
    if transport != step(logs_142, '0172_10.2.15.142', 'receive', REHEARSAL_TRANSPORT):
        raise ValueError('rehearsal receptions disagree')
    preflight = step(logs_142, '0173_10.2.15.142', 'input_check', REHEARSAL_INPUT)
    if preflight['checks'] != 'pass' or preflight['autobot_sha256'] != AUTOBOT:
        raise ValueError('rehearsal input predecessor does not pass')
    clearance = dict(cache_sha256=REHEARSAL_CACHE, scope='rehearsal', transfer_sha256=REHEARSAL_TRANSPORT,
                     receive_sha256=REHEARSAL_TRANSPORT, input_sha256=REHEARSAL_INPUT, input_check='pass')
    if (previous / 'full_access_log_start.json').exists() or (previous / 'full_access_log_end.json').exists():
        raise ValueError('existing registered full attempt receipt')

    manifest = task / 'SHA256SUMS_CL788_CODE_r5.txt'
    body = checked(manifest.read_bytes(), CODE, manifest.name)
    contents = {manifest.relative_to(t5).as_posix(): body}
    for row in body.decode().splitlines():
        want, name = row.split('  ', 1)
        contents[name] = checked((t5 / name).read_bytes(), want, name)
    binding_path = 'cl788_wayformer_ledger_stage_b/PRODUCTION_BINDINGS_CL788.json'
    dev = json.loads(checked(contents[binding_path], BINDING, binding_path))['dev']
    old = previous / 'CL788_REHEARSAL_CODE_r4.tar'
    checked(old.read_bytes(), '7b19932cf2bb95f8a5ab77a4ecf0a7b781766f7f8b2e42644c8e0e4c7414c9fb', old.name)
    with tarfile.open(old, 'r:') as original:
        for name, want in (('ego_coverage.csv', dev['coverage_sha256']),
                           ('autobot_positive_L.json', AUTOBOT), ('build_log_full.json', BUILD)):
            fname = f'runmeta/{name}'
            with original.extractfile(fname) as source:
                contents[fname] = checked(source.read(), want, fname)
    if contents['runmeta/build_log_full.json'] != checked((previous / 'build_log_full.json').read_bytes(), BUILD, 'local full build log'):
        raise ValueError('local and staged full registration payloads differ')
    for name, want in (
        ('GATE_AND_SUPPLEMENT_05_CL788_AFTER_R5_r2.md', SUPPLEMENT),
        ('GATE_AND_RELEASE_01_CL788_REHEARSAL_r2.md', RELEASE),
        ('BUILD_REGISTRATION_CL788_WAYFORMER_DEV_CACHE_r2.md', REGISTRATION),
        ('SIGNATURE_2026-11-30_1040_CL788_BUILD_REGISTRATION_r2.md', SIGNATURE),
    ):
        contents[f'runmeta/{name}'] = checked((task / name).read_bytes(), want, name)
    contents['runmeta/rehearsal_clearance.json'] = (json.dumps(clearance, sort_keys=True) + '\n').encode()
    operator = records / 'run_full_s05.py'
    contents[operator.name] = operator.read_bytes()
    out.mkdir()
    path = out / 'CL788_FULL_CODE_S05.tar'
    with path.open('xb') as f, tarfile.open(fileobj=f, mode='w') as bundle:
        for name, item in sorted(contents.items()):
            add(bundle, name, item)
    print(f'CL788_FULL_BUNDLE {sha256(path.read_bytes()).hexdigest()} members={len(contents)} bytes={path.stat().st_size}')
    print('CL788_FULL_OPERATOR', sha256(contents[operator.name]).hexdigest())
    print('SIGNED_SCOPE', json.dumps(clearance, sort_keys=True))


if __name__ == '__main__':
    main()
