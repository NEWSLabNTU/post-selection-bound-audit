"""Resume the bound CL829 smoke via the authorized CL823 transport."""

import base64
import json
import sys

from run_smoke_118 import HERE, INTERPRETER, load, sha


def main():
    operation, = sys.argv[1:]
    if operation == 'config':
        table = (HERE / 'ENV118_CANDIDATE_EXACT_EXCEPTIONS.json').read_bytes()
        script = (HERE / 'apply_env118_supplement05.py').read_bytes()
        body = script + ('\napply(' + repr(base64.b64encode(table).decode()) + ')\n').encode()
    elif operation == 'segment':
        body = (HERE / 'supervise_smoke_118_supp05.py').read_bytes()
    else:
        raise ValueError('Expected config or segment')
    records = HERE / 'records' / ('supplement05_smoke_' + operation)
    records.mkdir()
    client = load()
    client.RECORDS = records
    client.logged('118', ['nvidia-smi'], 'first_nvidia_smi.txt')
    body = body.replace(b'\r\n', b'\n')
    with (records / 'request.py').open('xb') as stream:
        stream.write(body)
    client.logged('118', [INTERPRETER, '-I', '-B', '-'], 'remote.txt', body,
                  ('request.py', sha(body)), timeout=90 if operation == 'config' else 460)


if __name__ == '__main__':
    main()
