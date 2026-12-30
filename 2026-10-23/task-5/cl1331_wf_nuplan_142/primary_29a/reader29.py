"""PC-only: predefined toy directories and purposes. Never deserialize a body."""
from dataclasses import asdict
from hashlib import sha256
import json
import os
from pathlib import Path
import sys
from types import ModuleType

D = Path(__file__).resolve().parent


def load(name, path, pin):
    raw = path.read_bytes()
    if sha256(raw).hexdigest() != pin:
        raise AssertionError(name)
    mod = sys.modules[name] = ModuleType(name)
    mod.__file__ = str(path)
    exec(compile(raw, str(path), 'exec'), mod.__dict__)
    return mod


def main(case, slot):
    if case not in ('ok', 'lost', 'partial', 'foreign', 'flip') or slot not in (
            'primary', 'prior', 'forced', 'bilateral', 'restart'):
        raise ValueError('fixture')
    f = load('file29', D/'file29.py',
             'a3512fe5db650d5e349564707357264447c094aefef0753177024a0bfcb66205')
    svc = load('svc29', D.parent/'evidence_link_pc_1228/service_link.py',
               '054f5e2ba3c6be05e7b665c7a19164ac4962dbcaf46da98ab6f2918f6069fc5b')
    here = D/'records'/'files'/case
    data = json.loads((here/'reader.catalog').read_bytes())
    for k in ('software', 'systems', 'external'):
        data[k] = tuple(map(tuple, data[k]))
    auth = svc.Binding(**data)
    result, raw = {'pid': os.getpid()}, b''
    try:
        if slot == 'restart':
            f.Writer(here, 'toy-issuer').begin(auth)
            result['reason'] = 'reentered'
        else:
            check, purpose, ref, digest, raw = f.observe(here, auth, slot, 'toy-observer')
            result.update(binding=asdict(check), kind=purpose, ref=ref, digest=digest, length=len(raw))
    except f.Stop as exc:
        result.update(reason=str(exc))
    sys.stdout.buffer.write(json.dumps(result, sort_keys=True).encode('ascii') + b'\n' + raw)


if __name__ == '__main__':
    main(*sys.argv[1:])
