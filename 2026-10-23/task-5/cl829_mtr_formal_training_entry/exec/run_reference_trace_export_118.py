"""Retrieve complete smoke trace bytes without printing their encoded contents."""

import hashlib

from run_smoke_118 import HERE, INTERPRETER, load


def main():
    name = 'export_reference_smoke_traces_r2.py'
    expected = '43ffab9b046666c9b8512c7d44d1fa8515fbaf7aae52de2daa7f53a21eacf133'
    raw = (HERE / name).read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise ValueError('Saved trace export code differs')
    records = HERE / 'records/reference_smoke_access_r2'
    records.mkdir()
    client = load()
    client.RECORDS = records
    client.logged('118', ['nvidia-smi'], 'first_nvidia_smi.txt')
    client.logged('118', [INTERPRETER, '-I', '-B', '-'], 'remote.txt', raw, (name, expected),
                  capture_name='wire.jsonl', timeout=180)
    wire = records / 'wire.jsonl'
    print('RETAINED_TRACE_WIRE', wire, wire.stat().st_size, hashlib.sha256(wire.read_bytes()).hexdigest())


if __name__ == '__main__':
    main()
