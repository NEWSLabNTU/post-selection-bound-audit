"""Prepare the fixed SSH request bytes on the PC. This program has no SSH path."""

import base64
import hashlib
import json
from pathlib import Path
import re


HERE = Path(__file__).resolve().parent
T5 = HERE.parent
PIN = '4db96ac07e6ddbfda6ec2578ce757c0287efd763953f6c11e113afbf45f840e0'
SOURCE = T5 / 'cl1321_keyan10/candidate'
NAMES = ('common/gain20.py', 'arm/arm20.py', 'arm/tables21.py')


def sha(data):
    return hashlib.sha256(data).hexdigest()


def main():
    manifest = (SOURCE / 'MANIFEST.sha256').read_bytes()
    if sha(manifest) != PIN:
        raise ValueError('CL1321 manifest differs')
    pins = {name: digest for digest, name in (line.split('  ') for line in manifest.decode().splitlines() if line)}
    worker = (HERE / 'arm241.py').read_bytes()
    worker_sha = sha(worker)
    block = compile(worker, 'arm241.py', 'exec')
    scope = {'__name__': 'arm241_build'}
    exec(block, scope)
    bundle = {'arm241.py': base64.b16encode(worker).decode('ascii')}
    for name in NAMES:
        path = SOURCE / name
        raw = path.read_bytes()
        if sha(raw) != pins[name] or pins[name] != scope['FROZEN'][path.name]:
            raise ValueError(name)
        compile(raw, name, 'exec')
        bundle[path.name] = base64.b16encode(raw).decode('ascii')

    output = {}
    for mode in ('launch', 'status'):
        header = "set -eu\numask 077\n" + scope['PYTHON'] + " -I -S -B - <<'PY'\n"
        state = bundle if mode == 'launch' else None
        payload = (
            "import hashlib\n"
            f"source = bytes.fromhex({worker.hex()!r})\n"
            f"if hashlib.sha256(source).hexdigest() != {worker_sha!r}: raise SystemExit(4)\n"
            "scope = {'__name__': 'arm241_request'}\n"
            "exec(compile(source, 'arm241.py', 'exec'), scope)\n"
            f"raise SystemExit(scope['request']({mode!r}, {worker_sha!r}, {state!r}))\n")
        compile(payload, f'{mode}.sh', 'exec')
        request = (header + payload + 'PY\n').encode('ascii')
        # Detect accidental conflicts with the original wrapper before any dispatch.
        deny = rb'\b(sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|nvidia-cuda-mps)\b|\brm\s+'
        if re.search(deny, request):
            raise ValueError('original SSH wrapper lexical check')
        path = HERE / f'{mode}_241.sh'
        if path.exists():
            if path.read_bytes() != request:
                raise ValueError(f'{path.name} already has different bytes')
        else:
            with path.open('xb') as f:
                f.write(request)
        output[mode] = {'path': str(path.relative_to(T5)).replace('\\', '/'), 'sha256': sha(request)}
    delivery = {'worker_sha256': worker_sha, 'candidate_manifest_sha256': PIN, 'requests': output,
                'frozen': scope['FROZEN'], 'input_paths_and_pins': scope['premark'](worker_sha)['inputs']}
    for row in delivery['input_paths_and_pins']:
        row['path'] = row['path'].replace(chr(92), '/')
    (HERE / 'REQUEST_PINS.json').write_bytes(scope['dump'](delivery))
    print(json.dumps(delivery, sort_keys=True))


if __name__ == '__main__':
    main()
