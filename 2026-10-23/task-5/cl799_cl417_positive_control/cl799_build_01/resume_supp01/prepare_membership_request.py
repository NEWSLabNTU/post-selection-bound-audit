"""Verify the exact 243 selection transfer and freeze the 241 P2 request."""

import base64
from datetime import datetime, timedelta, timezone
import gzip
import hashlib
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parent
T5 = ROOT.parents[2]
RECORDS = ROOT / 'records'
NAMES = ('selection.pass.json', 'WINDOWS.jsonl', 'windows.csv')
MEMBERSHIP_SHA = '7040b83921e389402ba4d636023adaca8966c418d3f260070e321d390f213504'
TAIPEI = timezone(timedelta(hours=8))


def sha(data):
    return hashlib.sha256(data).hexdigest()


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def write_new(path, raw):
    with path.open('xb') as file:
        file.write(raw)


def data_from_transfer(number, status_pin):
    base = T5 / 'cl131_post_seed2_tools/phase_b/ssh_log' / f'{number:04d}_10.4.42.243'
    meta = json.loads((base / 'meta.json').read_bytes())
    req = (ROOT / 'read_243_selection_products.sh').read_bytes()
    raw = (base / 'stdout.txt').read_bytes()
    require(meta['n'] == number and meta['rc'] == 0 and meta['host'] == '10.4.42.243' and
            meta['request_sha256'] == sha(req) and sha(raw) == meta['stdout_sha256'], 'selection transfer binding differs')
    lines = raw.decode().splitlines()
    require(lines[-1] == 'CL799_SELECTION_PRODUCTS_COMPLETE', 'incomplete selection transfer')
    digest_line, = [line for line in lines if line.startswith('CL799_SELECTION_PRODUCT_DIGESTS ')]
    digests = json.loads(digest_line.split(' ', 1)[1])
    payload = {}
    messages = iter(lines[lines.index(digest_line) + 1: -1])
    for expected_name in NAMES:
        header = next(messages).split()
        require(header[:2] == ['PRODUCT_START', expected_name] and len(header) == 5, 'transfer header differs')
        parts = []
        for line in messages:
            if line == f'PRODUCT_END {expected_name}':
                break
            require(line.startswith('PRODUCT_DATA '), 'transfer framing differs')
            parts.append(base64.b64decode(line.split(' ', 1)[1], validate=True))
        content = b''.join(parts)
        require(len(content) == int(header[3]) and sha(content) == header[4], f'compressed payload differs: {expected_name}')
        decoded = gzip.decompress(content)
        require(len(decoded) == int(header[2]) and sha(decoded) == digests[expected_name], f'payload differs: {expected_name}')
        payload[expected_name] = decoded
    require(next(messages, None) is None and sha(payload[NAMES[0]]) == status_pin, 'selection digest changed after readback')
    receipt = json.loads(payload[NAMES[0]])
    require(receipt['status'] == 'P1_PASS' and all(sha(payload[name]) == receipt['sha256'][name] for name in NAMES[1:]),
            'selection receipt and files differ')
    return payload


def freeze(number, status_pin):
    require((RECORDS / 'membership_selftest.stdout.txt').read_bytes().count(b'P2_SELFTEST_PASS') == 1,
            'local P2 selftest missing')
    payload = data_from_transfer(number, status_pin)
    check = (ROOT / 'check_membership_241.py').read_bytes()
    require(sha(check) == MEMBERSHIP_SHA, 'P2 executable digest differs')
    fixed_plan = ROOT / 'ACCEPTANCE_CL799_MEMBERSHIP.md'
    plan_sha = sha(fixed_plan.read_bytes())
    deliver = ROOT / 'selection_exports'
    deliver.mkdir()
    for name, data in payload.items():
        write_new(deliver / name, data)
        print(f'SELECTION_EXPORT {name} sha256={sha(data)} bytes={len(data)}', flush=True)
    files = {**payload, 'check_membership_241.py': check}
    script = ["""nvidia-smi --query-gpu=index,pci.bus_id,uuid,memory.free --format=csv,noheader,nounits -i 1 </dev/null || exit "$?"
set -euo pipefail
[[ "$(hostname -s)" == newslab-server-241 && "$(id -u)" == 1000090 ]]
parent=/home/thsxw/cl417_exposure
root=$parent/cl799_train_20261130_01
[[ "$(realpath -e "$parent")" == "$parent" && ! -e "$root" && ! -L "$root" ]]
umask 077
mkdir -- "$root"
[[ "$(realpath -e "$root")" == "$root" && -O "$root" ]]
"""]
    for n, (name, data) in enumerate(files.items()):
        marker = f'CL799_P2_INPUT_{n}'
        # The underlying bytes remain bound to the 243 receipt after decompression.
        encoded = base64.encodebytes(gzip.compress(data, compresslevel=5, mtime=0)).decode('ascii')
        script.append(f'base64 -d <<\'{marker}\' | gzip -dc > "$root/{name}"\n{encoded}{marker}\n')
        script.append(f'printf \'%s  %s\\n\' \'{sha(data)}\' "$root/{name}" | sha256sum --check\n')
    script.append(f'exec /usr/bin/timeout 180s /usr/bin/python3 -I -B -S "$root/check_membership_241.py" {status_pin}\n')
    request = ''.join(script).encode('utf-8')
    name = 'run_241_membership_once.sh'
    write_new(ROOT / name, request)
    record = dict(frozen_taipei=datetime.now(TAIPEI).isoformat(timespec='seconds'), sha256=sha(request),
                  plan_sha256=plan_sha, source_receipt=number, selection_sha256=status_pin, p2_sha256=MEMBERSHIP_SHA)
    write_new(RECORDS / '07_membership_request_pins.json', json.dumps(record, indent=2, sort_keys=True).encode() + b'\n')
    print(f'MEMBERSHIP_REQUEST {name} sha256={record["sha256"]} bytes={len(request)}', flush=True)


if __name__ == '__main__':
    freeze(int(sys.argv[1]), sys.argv[2])
