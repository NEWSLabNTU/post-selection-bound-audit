"""Execute the saved exact-state comparator on the reference smoke evidence."""

import base64
import hashlib
import json
import sys

from run_smoke_118 import HERE, INTERPRETER, load


EXPECTED = 'd87fbe62e246fa7848dcc335ebb4762247ec4e1d956cdf56ecaaf8462aecc7f3'


def main():
    mode, = sys.argv[1:]
    if mode not in ('identical', 'resume'):
        raise ValueError('Unknown fixed reference comparison')
    raw = (HERE / 'compare_acceptance.py').read_bytes()
    if hashlib.sha256(raw).hexdigest() != EXPECTED:
        raise ValueError('The planned comparator bytes changed')
    root = '/home/thsxw/mtr_formal_118/smoke_v1'
    right = 'cl829-reference-smoke-b' if mode == 'identical' else 'cl829-reference-smoke-c-repair'
    arguments = ['compare_acceptance.py', mode, root + '/runs/cl829-reference-smoke-a',
                 root + '/runs/' + right, '--epoch', '2']
    body = f'''import base64, hashlib, sys
raw = base64.b64decode({base64.b64encode(raw).decode()!r}, validate=True)
if hashlib.sha256(raw).hexdigest() != {EXPECTED!r}:
    raise ValueError('Comparator transfer digest differs')
print('COMPARISON_SOURCE_SHA256', {EXPECTED!r}, flush=True)
sys.path.insert(0, {root + '/entry'!r})
sys.argv = {arguments!r}
exec(compile(raw, 'compare_acceptance.py', 'exec'), {{'__name__': '__main__'}})
'''.encode()
    records = HERE / 'records' / ('reference_comparison_repair_' + mode)
    records.mkdir()
    with (records / 'request.py').open('xb') as stream:
        stream.write(body)
    client = load()
    client.RECORDS = records
    client.logged('118', ['nvidia-smi'], 'first_nvidia_smi.txt')
    client.logged('118', [INTERPRETER, '-I', '-B', '-'], 'remote.txt', body,
                  ('request.py', hashlib.sha256(body).hexdigest()), timeout=180)


if __name__ == '__main__':
    main()
