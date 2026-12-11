"""Retrieve complete smoke trace bytes without printing their encoded contents."""

import hashlib

from run_smoke_118 import HERE, INTERPRETER, load


def main():
    name = 'export_pre_supp05_traces.py'
    expected = 'c2e97f41adc7572234f963699439cc8e5691c50ff15756107299d818470411af'
    raw = (HERE / name).read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise ValueError('Saved trace export code differs')
    records = HERE / 'records/pre_supp05_access'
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
