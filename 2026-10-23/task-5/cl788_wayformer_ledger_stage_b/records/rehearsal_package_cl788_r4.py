"""Pack the current released code and the label-free input identities."""
import csv
from hashlib import sha256
import io
import json
from pathlib import Path
import tarfile

T5 = Path(__file__).resolve().parents[2]
TASK = T5 / 'cl788_wayformer_ledger_stage_b'
OUT = TASK / 'records' / 'rehearsal_r4_exec_01'
MANIFEST = TASK / 'SHA256SUMS_CL788_CODE_r4.txt'
CODE = '31bb652b4acc956ba15e541a3a46e3c9cb0d2c816e7341db23d63b3124896914'
RELEASE = '5b0c3be9836e4b99105ddf62ed141bc6b393b99b728eef0d9f9d7ef27d9e9c3b'
SUPPLEMENT = '4db695d1395a58ff67e70be3124497ba0b1f055b9c16fc214837b4a43ec6cd6b'
REGISTRATION = 'bf5d440d84df6598ffc631d8bb7caccf670683ce4683a4363fff1bdc76402e63'
SIGNATURE = '31fb0c55588c63702eb5cdfe763ec8ead818b841ffece1505fb47929a998ecf4'

def oid(data):
    return sha256(data).hexdigest()

def checked(path, expected):
    payload = path.read_bytes()
    got = oid(payload)
    if got != expected:
        raise ValueError(f'{path.name}: observed {got}, expected {expected}')
    return payload

def wire(obj):
    return (json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(',', ':'))+'\n').encode()

def write(path, data):
    with path.open('xb') as f:
        f.write(data)

def add(archive, name, data):
    row = tarfile.TarInfo(name)
    row.size, row.mode, row.mtime = len(data), 0o600, 0
    archive.addfile(row, io.BytesIO(data))

def main():
    docs = {'GATE_AND_RELEASE_01_CL788_REHEARSAL_r2.md': RELEASE,
            'SUPPLEMENT_02_CL788_REHEARSAL_FACT_CORRECTION.md': SUPPLEMENT,
            'BUILD_REGISTRATION_CL788_WAYFORMER_DEV_CACHE_r2.md': REGISTRATION,
            'SIGNATURE_2026-11-30_1040_CL788_BUILD_REGISTRATION_r2.md': SIGNATURE}
    contents = {f'runmeta/{name}': checked(TASK / name, wanted) for name, wanted in docs.items()}
    contents[MANIFEST.relative_to(T5).as_posix()] = checked(MANIFEST, CODE)
    for line in contents[MANIFEST.relative_to(T5).as_posix()].decode().splitlines():
        wanted, name = line.split('  ', 1)
        contents[name] = checked(T5 / name, wanted)
    inputs = json.loads(contents["cl788_wayformer_ledger_stage_b/PRODUCTION_BINDINGS_CL788.json"])
    coverage = T5 / 'cl447_wayformer_train_h5_build/evidence/s14/real/real/run/acceptance/ego_coverage.csv'
    contents['runmeta/ego_coverage.csv'] = checked(coverage, inputs['dev']['coverage_sha256'])
    history = T5 / 'cl131_post_seed2_tools/phase_b/results/b8_241/out/LW_WINDOWS.csv'
    history_sha = 'b2b21a6411dafff6c20c140368ce191f820f5d3a2df925def290212d39e92754'
    lw = list(csv.DictReader(checked(history, history_sha).decode('utf-8-sig').splitlines()))
    positive = sorted(int(r['L_w']) for r in lw if int(r['L_w']) > 0)
    counts = [sum(x <= 26 for x in positive), sum(26 < x <= 52 for x in positive), sum(x > 52 for x in positive)]
    if len(lw) != 2915 or counts != [837,818,800]:
        raise ValueError(f'AutoBot usable L strata: observed {counts}, expected [837,818,800]')
    # For type 7, this independently verifies the two interpolation intervals.
    def type7(values, p):
        z = (len(values)-1)*p
        return values[int(z)] + (z-int(z)) * (values[int(z)+1]-values[int(z)])
    if [type7(positive, p) for p in (1/3, 2/3)] != [26, 52]:
        raise ValueError('AutoBot type-7 cuts differ from the registration')
    contents['runmeta/autobot_positive_L.json'] = wire(dict(source_sha256=history_sha, positive_L=positive))
    ssh169 = T5 / 'cl471_wayformer_training/remote/ssh142_log/0169_10.2.15.142'
    raw = (ssh169 / 'stdout.txt').read_bytes()
    receipt = json.loads((ssh169 / 'meta.json').read_bytes())
    if receipt['rc'] != 0 or receipt['stdout_sha256'] != oid(raw):
        raise ValueError('Step 1 timing readback does not bind')
    row = next(json.loads(s.split(' ', 1)[1]) for s in raw.decode().splitlines() if s.startswith('CL788_142_TRAINING '))
    contents['runmeta/training_watch_142.json'] = wire(dict(
        snapshot_sha256=receipt['stdout_sha256'], timing=row['timing'], training_pid=row['pid'],
        timing_device=row['timing_device'], timing_inode=row['timing_inode']))
    for scope in ('rehearsal', 'full'):
        contents[f'runmeta/build_log_{scope}.json'] = wire(dict(
            event='Wayformer development cache build, no label read', host=241, scope=scope,
            h5_sha256=inputs['dev']['h5']['sha256'], registration_sha256=REGISTRATION,
            signature_sha256=SIGNATURE, release_sha256=RELEASE, supplement_sha256=SUPPLEMENT))
    runner = TASK / 'records' / 'run_rehearsal_step_r4.py'
    contents['run_rehearsal_step_r4.py'] = runner.read_bytes()
    OUT.mkdir()
    for tag in ('rehearsal','full'):
        write(OUT / f'build_log_{tag}.json', contents[f'runmeta/build_log_{tag}.json'])
    bundle = OUT / 'CL788_REHEARSAL_CODE_r4.tar'
    with bundle.open('xb') as f, tarfile.open(fileobj=f, mode='w') as archive:
        for name, data in sorted(contents.items()):
            add(archive, name, data)
    print('BUNDLE', bundle.name, oid(bundle.read_bytes()), 'members', len(contents))
    print('OPERATOR', runner.name, oid(runner.read_bytes()))
    print('AUTOBOT_TYPE7', [26,52], counts)
    for tag in ('rehearsal','full'):
        print('BUILD_LOG', tag, oid(contents[f'runmeta/build_log_{tag}.json']))

if __name__ == '__main__':
    main()
