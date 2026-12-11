"""Retrieve only the authorized source/config bases for the six unlaunchable formal drafts."""

import argparse
import base64
import contextlib
import hashlib
import importlib.util
import json
import sys

from run_smoke_118 import HERE, INTERPRETER, load
from run_step1_readonly import HOSTS, T5, WRAPPERS


class DiscardConsole:
    @property
    def buffer(self):
        return self
    def write(self, value):
        return len(value)
    def flush(self):
        pass


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('host', choices=('118', '142'))
    args = parser.parse_args()
    if args.host == '118':
        path = '/home/thsxw/mtr_formal_118/smoke_v1/configs/segment_a_supp05.json'
        expected = 'c3446f602e9bf60c59b6a87d76c544b23380a9ec2c89116c0b3da724c84fc21c'
        source = '/home/thsxw/cl820/cl823/src'
    else:
        previous = HERE / 'records/supplement02_step1_142/ssh_log/0001_10.2.15.142/stdout.txt'
        configurations = [json.loads(row[len('FORMAL_ORDER_CONFIG '):]) for row in previous.read_text(encoding='utf-8').splitlines()
                          if row.startswith('FORMAL_ORDER_CONFIG ')]
        first = [row for row in configurations if row['seed'] == 20261006]
        if len(first) != 1:
            raise ValueError('The earlier reference config is ambiguous')
        path, expected = first[0]['path'], first[0]['config_sha256']
        source = '/tmp3/thsxw_cl722_mtr_trial_20261128/src'
    records = HERE / 'records' / ('formal_basis_' + args.host + '_r2')
    records.mkdir()
    raw = (HERE / 'export_formal_basis_remote_r2.py').read_bytes().replace(b'\r\n', b'\n')
    body = raw + f'\nexport({path!r}, {expected!r}, {source!r})\n'.encode()
    with (records / 'request.py').open('xb') as handle:
        handle.write(body)
    if args.host == '118':
        client = load()
        client.RECORDS = records
        client.logged('118', ['nvidia-smi'], 'first_nvidia_smi.txt')
        client.logged('118', [INTERPRETER, '-I', '-B', '-'], 'remote.txt', body,
                      ('request.py', hashlib.sha256(body).hexdigest()), capture_name='wire.json', timeout=180)
        wire = (records / 'wire.json').read_bytes()
    else:
        from run_step1_142_readonly_r2 import HEADER
        header = HEADER[:HEADER.index(b'python3 -I -S -B - 142')]
        command = header + b"python3 -I -S -B - <<'CL829_BASIS'\n" + body + b'\nCL829_BASIS\n'
        request = records / 'request_source.sh'
        with request.open('xb') as handle:
            handle.write(command)
        relative, digest = WRAPPERS['142']
        wrapper_path = T5 / relative
        if hashlib.sha256(wrapper_path.read_bytes()).hexdigest() != digest:
            raise ValueError('The bound 142 wrapper changed')
        spec = importlib.util.spec_from_file_location('cl829_basis_wrapper', wrapper_path)
        wrapper = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(wrapper)
        wrapper.LOG = records / 'ssh_log'
        sys.argv = [str(wrapper_path), HOSTS['142'], '--script', str(request), '--timeout', '180']
        with contextlib.redirect_stdout(DiscardConsole()), contextlib.redirect_stderr(DiscardConsole()):
            status = wrapper.main()
        receipt = wrapper.LOG / ('0001_' + HOSTS['142'])
        metadata = json.loads((receipt / 'meta.json').read_bytes())
        print('BASIS_WRAPPER', json.dumps(metadata, sort_keys=True))
        if status != 0 or metadata['rc'] != 0:
            raise RuntimeError('The basis readback failed; preserve its first raw receipt')
        rows = [row for row in (receipt / 'stdout.txt').read_bytes().splitlines() if row.startswith(b'{')]
        if len(rows) != 1:
            raise ValueError('The MTR basis payload is ambiguous')
        wire = rows[0]
    payload = json.loads(wire)
    config = base64.b64decode(payload['reference_config']['base64'], validate=True)
    if hashlib.sha256(config).hexdigest() != expected:
        raise ValueError('Received reference config bytes differ')
    with (records / 'base_config.json').open('xb') as handle:
        handle.write(config)
    with (records / 'basis.json').open('x', encoding='utf-8') as handle:
        json.dump(payload, handle, sort_keys=True, indent=2)
        handle.write('\n')
    print('FORMAL_DRAFT_BASIS', json.dumps({'host': args.host, 'reference_config_sha256': expected,
          'source_files': len(payload['bound_source_sha256']),
          'basis_sha256': hashlib.sha256((records / 'basis.json').read_bytes()).hexdigest()}, sort_keys=True))


if __name__ == '__main__':
    main()
