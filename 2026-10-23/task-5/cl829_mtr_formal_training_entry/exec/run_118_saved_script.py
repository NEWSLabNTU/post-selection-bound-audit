"""Execute a saved, scoped CL829 script using the bound 118 transport."""

import argparse
import json

from run_smoke_118 import HERE, INTERPRETER, load, sha


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('script')
    parser.add_argument('record_name')
    parser.add_argument('--args', default='[]')
    parser.add_argument('--timeout', type=int, default=90)
    args = parser.parse_args()
    script = HERE / args.script
    if script.parent != HERE or not script.is_file() or not args.record_name.replace('_', '').isalnum():
        raise ValueError('Script or record scope differs')
    raw = script.read_bytes().replace(b'\r\n', b'\n')
    record = HERE / 'records' / args.record_name
    record.mkdir()
    client = load()
    client.RECORDS = record
    client.logged('118', ['nvidia-smi'], 'first_nvidia_smi.txt')
    client.logged('118', [INTERPRETER, '-I', '-B', '-', *json.loads(args.args)], 'remote.txt', raw,
                  (script.name, sha(raw)), timeout=args.timeout)


if __name__ == '__main__':
    main()
