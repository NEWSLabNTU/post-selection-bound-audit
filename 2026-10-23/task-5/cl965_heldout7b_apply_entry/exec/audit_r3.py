"""Check the layout of the three CL965 R1 stand-in artifacts on 241."""

import json
import pathlib
import stat
import sys

from handoff import HandoffError, digest, load, validate_binding_values


ROOT = pathlib.Path('/home/thsxw/cl131/cl965_apply_entry/r1')
SYSTEMS = (20261006, 20261007, 20261008)


def synthetic_bytes(root, system):
    launch_id = f'CL965_R1_s{system}'
    binding_bytes = (root / 'binding.json').read_bytes()
    binding = json.loads(binding_bytes)
    receipt = json.loads((root / 'public' / launch_id / 'RECEIPT.json').read_bytes())
    if (binding['mode'], binding['labels']['kind'], binding['labels']['family'], binding['labels']['label_seed']) != (
        'standin', 'standin', 'A', 1,
    ) or (receipt['status'], receipt['exit_status'], receipt['system'], receipt['launch_id'],
          receipt['h5_sha256'], receipt['binding_sha256']) != ('SUCCESS', 0, system, launch_id, None, digest(binding_bytes)):
        raise HandoffError('R1 stand-in binding or receipt mismatch')

    sealed = root / 'sealed' / f's{system}'
    if sealed.resolve() != sealed or stat.S_IMODE(sealed.stat().st_mode) != 0:
        raise HandoffError('R1 stand-in seal directory')
    sealed.chmod(0o500)
    try:
        content = []
        for filename in ('SEAL.json', 'HANDOFF.bin'):
            path = sealed / filename
            status = path.lstat()
            if not stat.S_ISREG(status.st_mode) or stat.S_IMODE(status.st_mode) != 0:
                raise HandoffError('R1 stand-in seal member')
            path.chmod(0o400)
            try:
                content.append(path.read_bytes())
            finally:
                path.chmod(0)
    finally:
        sealed.chmod(0)
    raw_seal, data = content
    seal = json.loads(raw_seal)
    if (seal['system'], seal['launch_id'], seal['entry_version'], seal['handoff_sha256']) != (
        system, launch_id, receipt['entry_version'], receipt['handoff_sha256'],
    ) or not seal['sealed_utc']:
        raise HandoffError('R1 stand-in seal declaration')
    return data, receipt


def audit():
    for system in SYSTEMS:
        data, receipt = synthetic_bytes(ROOT / f's{system}', system)
        arrays, identity, layout = load(data, receipt['handoff_sha256'])
        if (identity['mode'], identity['system'], identity['binding_sha256'], identity['code_manifest_sha256'],
            identity['entry_version']) != ('standin', system, receipt['binding_sha256'], receipt['code_manifest_sha256'],
                                            receipt['entry_version']):
            raise HandoffError('R1 stand-in handoff identity')
        validate_binding_values(arrays)
        # Rename one required field without changing the blob or its dimensions.
        omit = data.replace(b'"key":"n6.mu"', b'"key":"n6.xx"', 1)
        try:
            load(omit, digest(omit))
        except HandoffError as failure:
            if str(failure) != "missing fields ['n6.mu']":
                raise
        else:
            raise HandoffError('missing field mutation continued')
        print(json.dumps({'system': system, 'handoff_sha256': receipt['handoff_sha256'],
                          'fields': layout, 'removed_field': 'n6.mu', 'removed_field_result': 'REFUSED'}, sort_keys=True))


if __name__ == '__main__':
    try:
        audit()
    except (HandoffError, KeyError, OSError, ValueError) as exc:
        print(f'R3_STOP {exc}', file=sys.stderr)
        raise SystemExit(1)
