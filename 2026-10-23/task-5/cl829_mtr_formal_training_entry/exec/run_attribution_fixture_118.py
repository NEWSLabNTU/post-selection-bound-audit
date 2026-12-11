"""Run the saved float64 CPU attribution fixtures through the bound 118 transport."""

import base64
import hashlib
import json

from run_smoke_118 import HERE, INTERPRETER, load


def main():
    expected = {'attribute_native_backward.py': '94bdb6383833539597f6c8e651d845b7c09b2d5fe7af860e4439d5f4a7464faa',
                'check_attribution_fixture.py': '9eae05cbec81d12a94f2c55fff20c8755d2a507035b1d2a1d60ad75cbaaf9789',
                'ATTRIBUTION_TOOL_FIXTURE_PLAN_CL829.md': '8a0ea90a0e657c5d57525f609479bd9b86a46cfc619d0eae512a615b2cfa2f9b'}
    encoded = {}
    for name, digest in expected.items():
        raw = (HERE / name).read_bytes()
        if hashlib.sha256(raw).hexdigest() != digest:
            raise ValueError('Fixture code or prior plan changed')
        encoded[name] = base64.b64encode(raw).decode()
    body = f'''import base64, hashlib, json, sys, types
encoded = {encoded!r}
expected = {expected!r}
sources = {{}}
for name, value in encoded.items():
    raw = base64.b64decode(value, validate=True)
    if hashlib.sha256(raw).hexdigest() != expected[name]:
        raise ValueError('Fixture transfer digest differs')
    sources[name] = raw
print('ATTRIBUTION_FIXTURE_BINDINGS', json.dumps(expected, sort_keys=True), flush=True)
module = types.ModuleType('attribute_native_backward')
module.__file__ = 'attribute_native_backward.py'
sys.modules[module.__name__] = module
exec(compile(sources['attribute_native_backward.py'], module.__file__, 'exec'), module.__dict__)
exec(compile(sources['check_attribution_fixture.py'], 'check_attribution_fixture.py', 'exec'), {{'__name__': '__main__'}})
'''.encode()
    records = HERE / 'records/attribution_cpu_fixtures_118'
    records.mkdir()
    with (records / 'request.py').open('xb') as handle:
        handle.write(body)
    client = load()
    client.RECORDS = records
    client.logged('118', ['nvidia-smi'], 'first_nvidia_smi.txt')
    client.logged('118', [INTERPRETER, '-I', '-B', '-'], 'remote.txt', body,
                  ('request.py', hashlib.sha256(body).hexdigest()), timeout=90)


if __name__ == '__main__':
    main()
