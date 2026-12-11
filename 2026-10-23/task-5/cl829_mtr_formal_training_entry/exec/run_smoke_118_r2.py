"""Use the CL823 bound transport for an attended, scoped CL829 smoke step."""

import base64
import hashlib
import importlib.util
import json
import sys

from run_step1_readonly import HERE, T5, WRAPPERS


CL823 = T5 / 'cl823_118_mtr_short_test/exec'
INTERPRETER = '/home/thsxw/cl820/cl823/venv/bin/python'


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def load():
    rel, expected = WRAPPERS['118']
    path = T5 / rel
    if sha(path.read_bytes()) != expected:
        raise ValueError('CL823 118 wrapper binding differs')
    spec = importlib.util.spec_from_file_location('cl829_cl823_transport', path)
    wrapper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(wrapper)
    return wrapper.transport()


def deployment_body():
    prepared = (HERE / 'prepare_smoke_118.py').read_bytes()
    inv = json.loads((HERE / 'entry_r2/entry_derivation.json').read_bytes())
    bundle = {}
    for item in inv:
        name, expected = item['file'], item['entry_sha256']
        raw = (HERE / 'entry_r2' / name).read_bytes()
        if sha(raw) != expected:
            raise ValueError('Generated entry bundle digest differs')
        bundle[name] = {'sha256': expected, 'base64': base64.b64encode(raw).decode('ascii')}
    certified = json.loads((CL823 / 'records/bound_inputs.json').read_bytes())['dataset']
    packet = {'files': {name: row['sha256'] for name, row in certified.items()}, 'bundle': bundle,
              'plan_sha256': sha((HERE / 'SMOKE_PLAN_CL829_118.md').read_bytes())}
    return prepared + ('\ninstall(json.loads(' + repr(json.dumps(packet)) + '))\n').encode()


def main():
    operation, = sys.argv[1:]
    scripts = {'repair-config': lambda: (HERE / 'repair_smoke_config_118.py').read_bytes(), 'segment-a-r2': lambda: (HERE / 'supervise_smoke_118_r2.py').read_bytes()}
    records = HERE / 'records' / ('smoke_118_' + operation)
    records.mkdir()
    client = load()
    client.RECORDS = records
    client.logged('118', ['nvidia-smi'], 'first_nvidia_smi.txt')
    body = scripts[operation]().replace(b'\r\n', b'\n')
    with (records / 'request.py').open('xb') as handle:
        handle.write(body)
    timeout = 160 if operation == 'repair-config' else 460
    client.logged('118', [INTERPRETER, '-I', '-B', '-', operation], 'remote.txt', body,
                  ('request.py', sha(body)), timeout=timeout, stream=False)


if __name__ == '__main__':
    main()

