"""Prepare and pin the CL807 20261006 rehearsal bundle and exact B10 orders."""

import base64
from hashlib import sha256
import io
import json
from pathlib import Path, PurePosixPath
import tarfile

import numpy as np


ROOT = Path(__file__).resolve().parents[2]
TASK = 'cl807_wayformer_noise_production'
CL788 = 'cl788_wayformer_ledger_stage_b'
CL286 = 'cl286_noise_controls_execution/stageB/code'
REMOTE = '/tmp3/thsxw_wf/cl807/r4_20261130_a01'
OLD_FORMAL = '/tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261006/formal'
OLD_CACHE = '/tmp3/thsxw_wf/cl788/full01_20261130_s05/full/receive'
CODE = (
    'cl807_artifacts.py', 'cl807_fixtures.py', 'cl807_forward.py', 'cl807_frozen.py', 'cl807_gates.py',
    'cl807_gpu.py', 'cl807_gpu_admission.py', 'cl807_reference.py', 'cl807_selector.py', 'run_cl807.py',
)
PINNED = {
    f'{TASK}/DISPATCH_CL807_WAYFORMER_NOISE_BUILD_AND_REHEARSAL_r4.md':
        '143778a5fafe028377aaa36e15b9494dffb70c3f5a6f35d28684c12e6513c2c0',
    f'{TASK}/SUPPLEMENT_01_CL807_r4_DATA_VOLUME.md':
        '3deaf073ccec6ff6985a6e5f265815269c1157849b69982dfe7f7706ecbae3a3',
    f'{TASK}/ACCEPTANCE_PLAN_CL807_R4_20261130.md':
        'dfa75e94702b5fd2dd1f7e218807bb13488633b0d07e30aa6bd4fcb9abe4f09d',
    f'{CL788}/PRODUCTION_BINDINGS_CL788.json': 'd23bf8779ba17abb78f5b03f2d280d9eeec6dbdd9c1568ad01e7324566fd09ac',
    f'{CL788}/records/s06_rank_rates_01/RANK_RATES_BY_WINDOW.csv':
        'b77fc966d6743769a1fab0e74604579860252710c017bf4a54920724ba8e7a5c',
    f'{CL286}/cl286_forward.py': '713616707dde5e0e2eef5073ec3d16e1deda4e59b8fa0a1491fbc8d9934737d2',
    f'{CL286}/cl286_analysis.py': '8a00ab88a597e56070fd8f02c295dab4fa679c8e4ad84421893f072b7856eb8b',
}
RATE_PATH = f'{CL788}/records/s06_rank_rates_01/RANK_RATES_BY_WINDOW.csv'


def bytes_sha(value):
    return sha256(value).hexdigest()


def canonical(value):
    return json.dumps(value, ensure_ascii=False, allow_nan=False, sort_keys=True, separators=(',', ':')).encode()


def read(path, expected):
    raw = (ROOT / path).read_bytes()
    if bytes_sha(raw) != expected:
        raise ValueError(f'local exact source differs: {path}')
    return raw


def new(path, raw):
    with path.open('xb') as handle:
        handle.write(raw)


def orders(count):
    indices = list(range(1, count+1))
    rng = np.random.Generator(np.random.PCG64(20261111))
    return [indices[::-1], *[list(map(int, rng.permutation(indices))) for _ in range(3)]]


def access_spec(windows, counts):
    actions, bound = {}, {}
    for wid in windows:
        k = counts[wid]['n_occ']
        use = ([0] if k >= 2 else []) + (list(range(1, k+1)) if k >= 3 else [])
        actions[wid] = use
        for q in use:
            bound[f'{wid}:{q}'] = orders(k if q == 0 else k-1)
    return dict(actions=actions, orders=bound)


def main():
    old = read(f'{CL788}/SHA256SUMS_CL788_CODE_r6.txt',
               '34551f9eec3174c182845e417817951e713e6173e904177e01411bc87ce1af4a')
    listed = dict(reversed(row.split('  ', 1)) for row in old.decode().splitlines())
    files = {p: read(p, h) for p, h in PINNED.items()}
    for p, h in listed.items():
        if p.startswith('cl471_wayformer_training/cl787_stage_a/wfledger/') or p in (
                f'{CL788}/code/model.py', f'{CL788}/code/gpu_rehearsal_r4.py',
                f'{CL788}/code/production_ledger_r3.py'):
            files[p] = read(p, h)
    claim = ROOT / TASK / 'CLAIMS_ACCEPTANCE_PLAN_CL807_R4_20261130.txt'
    text = claim.read_text(encoding='utf-8').splitlines()
    if text[-1] != 'RESULT: PASS' or text[1] != 'draft sha256 after fill: ' + PINNED[f'{TASK}/ACCEPTANCE_PLAN_CL807_R4_20261130.md']:
        raise ValueError('acceptance plan receipt does not bind exact bytes')
    for name in CODE:
        path = f'{TASK}/code/{name}'
        raw = (ROOT / path).read_bytes()
        if name not in ('cl807_frozen.py',) and not any(name in row and bytes_sha(raw) in row for row in text):
            raise ValueError(f'package code absent from acceptance receipt: {name}')
        files[path] = raw
    formal_count = json.loads(read(f'{CL788}/records/s05_full_01/WINDOW_COUNTS.json',
                                   'e9fc17a52382ae170ced4d4b0923c1ee83a06ba627e130b4ea6fa4f4d14a856f'))
    count = {x['window_id']: x for x in formal_count}
    group = json.loads(read(f'{CL788}/records/rehearsal_r4_exec_01/readback_174/WINDOW_COUNTS.json',
                            'ecf98a45cc1835f3000748692dc2054d13296e6387a6223444b68cebb0f222d7'))
    source = [x['window_id'] for x in group]
    speed = json.loads(read(f'{CL788}/records/s05_full_01/SPEED_WINDOWS.json',
                            '3a290e5b9b2dbb20413ebce8f95c442515db4c54fdc43f1be7e614c8e2f0b30e'))
    by_native = {row['id']: row['window_id'] for row in formal_count}
    speed_list = [by_native[x['id']] for x in speed]
    if len(set(source)) != 4 or len(set(speed_list)) != 100 or len(count) != 2915:
        raise ValueError('pre-bound four-window, full or speed-list counts differ')
    extra = next(wid for wid in sorted(count) if count[wid]['L'] == 0 and count[wid]['n_occ'] == 2)
    selected = source + [extra]
    if [1, 2] not in orders(2):
        raise ValueError('additional window does not exercise the uninformative order')
    b10 = canonical(dict(rehearsal=access_spec(selected, count), production=access_spec(speed_list, count))) + b'\n'
    content = b''.join(f'{bytes_sha(data)}  {name}\n'.encode() for name, data in sorted(files.items()))
    check_file = json.loads(read(f'{CL788}/records/s20261006_formal_first_readback/final_checkpoint.json',
                                 '1e5c598bd2827c0b1d2df6df92536ae9cbbbfdf8ccfa906ac300f537bfa76f54'))
    wave = canonical(dict(seed=20261006, scope='rehearsal', dispatch_sha256=PINNED[f'{TASK}/DISPATCH_CL807_WAYFORMER_NOISE_BUILD_AND_REHEARSAL_r4.md'],
                         volume_sha256=PINNED[f'{TASK}/SUPPLEMENT_01_CL807_r4_DATA_VOLUME.md'],
                         cache=dict(path=OLD_CACHE,sha256='7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d'),
                         formal=dict(path=OLD_FORMAL,sha256='0010142df508811959bb2d0f31118ce3bbcdfcd62e6c643bd2a23e0ef51aff95'),
                         checkpoint={k: check_file[k] for k in ('path','sha256')}, rates_path=RATE_PATH,
                         code_manifest_sha256=bytes_sha(content), b10_orders_sha256=bytes_sha(b10),
                         original_windows=source, windows=selected)) + b'\n'
    bundle = {f'bundle/{name}': payload for name, payload in files.items()}
    bundle.update({'BUNDLE_SHA256.txt': content, 'WAVE.json': wave, 'B10_ORDERS.json': b10})
    for name in bundle:
        parts = PurePosixPath(name)
        if parts.is_absolute() or '..' in parts.parts:
            raise ValueError('unsafe deployment member')
    holder = io.BytesIO()
    with tarfile.open(fileobj=holder, mode='w:gz', compresslevel=3) as archive:
        for name, raw in sorted(bundle.items()):
            member = tarfile.TarInfo(name)
            member.size = len(raw)
            archive.addfile(member, io.BytesIO(raw))
    data = holder.getvalue()
    destination = ROOT / TASK / 'records' / 'package_r4_a01'
    destination.mkdir()
    for name, bytes_ in (('WAVE.json',wave), ('B10_ORDERS.json',b10), ('BUNDLE_SHA256.txt',content), ('cl807.tar.gz',data)):
        new(destination/name, bytes_)
    deploy = f"""exec /usr/bin/python3 -I -S -B - <<'CL807_PY'
from base64 import b64decode
from hashlib import sha256
from io import BytesIO
from pathlib import Path, PurePosixPath
from shutil import disk_usage
import json
import tarfile
data = b64decode({base64.b64encode(data).decode()!r}, validate=True)
if sha256(data).hexdigest() != {bytes_sha(data)!r}:
    raise ValueError('deployment payload SHA')
root = Path({REMOTE!r})
pool = Path('/tmp3')
if root.parent.resolve() != Path('/tmp3/thsxw_wf/cl807') or disk_usage(pool).free < 10**12 + {sum(map(len,bundle.values()))}:
    raise ValueError('CL807 mount or storage precondition')
with tarfile.open(fileobj=BytesIO(data), mode='r:gz') as archive:
    items = archive.getmembers()
    if len(items) != {len(bundle)} or set(x.name for x in items) != {set(bundle)!r}:
        raise ValueError('deployment manifest paths differ')
    root.parent.mkdir(exist_ok=True)
    root.mkdir()
    if root.stat().st_dev != pool.stat().st_dev:
        raise ValueError('CL807 run root is not on /tmp3')
    for item in items:
        name = PurePosixPath(item.name)
        if name.is_absolute() or '..' in name.parts or not item.isfile():
            raise ValueError('unsafe deployment member')
        out = root.joinpath(*name.parts)
        out.parent.mkdir(parents=True, exist_ok=True)
        with out.open('xb') as stream:
            stream.write(archive.extractfile(item).read())
    for path in ('records', 'tmp', 'cache'):
        (root / path).mkdir()
wave_sha = sha256((root / 'WAVE.json').read_bytes()).hexdigest()
if wave_sha != {bytes_sha(wave)!r}:
    raise ValueError('written wave bytes differ')
print('CL807_INSTALL', json.dumps(dict(root=str(root), wave_sha256=wave_sha, files={len(bundle)},
                                        manifest_sha256={bytes_sha(content)!r}, available=disk_usage(root).free)))
CL807_PY
"""
    new(destination/'deploy_142.sh', deploy.encode())
    print('CL807_PACKAGE', json.dumps(dict(root=REMOTE, code_files=len(files), total_artifacts=len(bundle),
          work_manifest_sha256=bytes_sha(wave), code_manifest_sha256=bytes_sha(content),
          payload_sha256=bytes_sha(data), deployment_sha256=bytes_sha(deploy.encode()),
          four_source=source, added=extra, speed_windows=len(speed_list), b10_sha256=bytes_sha(b10)),sort_keys=True), flush=True)


if __name__ == '__main__':
    main()
