"""Research 11, CL1329. Prepare the fixed SSH request bytes on the PC. This program has no SSH path.
Same construction as cl1323_arm241/build_requests.py; adds toff29_r2.py from this folder.
"""

import base64
import hashlib
import json
from pathlib import Path
import re


HERE = Path(__file__).resolve().parent
T5 = HERE.parent.parent
PIN = '4db96ac07e6ddbfda6ec2578ce757c0287efd763953f6c11e113afbf45f840e0'
SOURCE = T5 / 'cl1321_keyan10/candidate'
NAMES = ('common/gain20.py', 'arm/arm20.py', 'arm/tables21.py')
WORKER = 'arm241_toff_r2.py'
EXTRA = 'toff29_r2.py'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def main():
    manifest = (SOURCE / 'MANIFEST.sha256').read_bytes()
    if sha(manifest) != PIN:
        raise ValueError('CL1321 manifest differs')
    pins = {name: digest for digest, name in (line.split('  ') for line in manifest.decode().splitlines() if line)}
    worker = (HERE / WORKER).read_bytes()
    worker_sha = sha(worker)
    scope = {'__name__': 'arm241_toff_build'}
    exec(compile(worker, WORKER, 'exec'), scope)
    bundle = {WORKER: base64.b16encode(worker).decode('ascii')}
    for name in NAMES:
        path = SOURCE / name
        raw = path.read_bytes()
        if sha(raw) != pins[name] or pins[name] != scope['FROZEN'][path.name]:
            raise ValueError(name)
        compile(raw, name, 'exec')
        bundle[path.name] = base64.b16encode(raw).decode('ascii')
    raw = (HERE / EXTRA).read_bytes()
    if sha(raw) != scope['FROZEN'][EXTRA]:
        raise ValueError(EXTRA)
    compile(raw, EXTRA, 'exec')
    bundle[EXTRA] = base64.b16encode(raw).decode('ascii')
    if set(bundle) != set(scope['FROZEN']) | {WORKER}:
        raise ValueError('bundle keys')

    output = {}
    for mode in ('launch', 'status'):
        header = "set -eu\numask 077\n" + scope['PYTHON'] + " -I -S -B - <<'PY'\n"
        state = bundle if mode == 'launch' else None
        payload = (
            "import hashlib\n"
            f"source = bytes.fromhex({worker.hex()!r})\n"
            f"if hashlib.sha256(source).hexdigest() != {worker_sha!r}: raise SystemExit(4)\n"
            "scope = {'__name__': 'arm241_toff_request'}\n"
            f"exec(compile(source, {WORKER!r}, 'exec'), scope)\n"
            f"raise SystemExit(scope['request']({mode!r}, {worker_sha!r}, {state!r}))\n")
        compile(payload, f'{mode}.sh', 'exec')
        request = (header + payload + 'PY\n').encode('ascii')
        deny = rb'\b(sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|nvidia-cuda-mps)\b|\brm\s+'
        if re.search(deny, request):
            raise ValueError('original SSH wrapper lexical check')
        path = HERE / f'{mode}_toff_241.sh'
        if path.exists():
            if path.read_bytes() != request:
                raise ValueError(f'{path.name} already has different bytes')
        else:
            with path.open('xb') as f:
                f.write(request)
        output[mode] = {'path': str(path.relative_to(T5)).replace('\\', '/'), 'sha256': sha(request),
                        'bytes': len(request)}
    delivery = {'worker_sha256': worker_sha, 'candidate_manifest_sha256': PIN, 'requests': output,
                'frozen': scope['FROZEN'], 'task': scope['TASK'].as_posix(), 'job': scope['JOB'],
                'input_paths_and_pins': scope['premark'](worker_sha)['inputs']}
    for row in delivery['input_paths_and_pins']:
        row['path'] = row['path'].replace(chr(92), '/')
    target = HERE / 'REQUEST_PINS_TOFF.json'
    data = scope['dump'](delivery)
    if target.exists():
        if target.read_bytes() != data:
            raise ValueError('REQUEST_PINS_TOFF.json already has different bytes')
    else:
        with target.open('xb') as f:
            f.write(data)
    print(json.dumps(delivery, sort_keys=True))


if __name__ == '__main__':
    main()
