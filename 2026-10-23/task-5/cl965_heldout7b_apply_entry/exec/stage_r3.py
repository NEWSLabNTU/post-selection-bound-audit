"""Check and project successful R1 stand-in handoffs into an R2 input directory."""

import json
import sys
from pathlib import Path

from audit_r3 import ROOT, SYSTEMS, synthetic_bytes
from handoff import HandoffError, digest, load, validate_binding_values


def stage(directory):
    receipts = {}
    for system in SYSTEMS:
        source = ROOT / f's{system}'
        data, receipt = synthetic_bytes(source, system)
        arrays, identity, layout = load(data, receipt['handoff_sha256'])
        if (identity['system'], identity['mode'], identity['binding_sha256'], identity['code_manifest_sha256']) != (
            system, 'standin', receipt['binding_sha256'], receipt['code_manifest_sha256'],
        ):
            raise HandoffError('R3 stand-in identity mismatch')
        validate_binding_values(arrays)
        missing = data.replace(b'"key":"n6.mu"', b'"key":"n6.xx"', 1)
        try:
            load(missing, digest(missing))
        except HandoffError as exc:
            if str(exc) != "missing fields ['n6.mu']":
                raise
        else:
            raise HandoffError('R3 missing-field mutation unexpectedly passed')
        with (directory / f'handoff_{system}.bin').open('xb') as output:
            output.write(data)
        with (directory / f'binding_{system}.json').open('xb') as output:
            output.write((source / 'binding.json').read_bytes())
        receipts[system] = receipt
        print(json.dumps({'system': system, 'expected_handoff_sha256': receipt['handoff_sha256'],
                          'observed_handoff_sha256': digest(data), 'array_layout': layout,
                          'identity_column_counts': [len(identity['f0_columns']), len(identity['pdiff_columns'])],
                          'missing_field_mutation': 'REFUSED'}, sort_keys=True))
    with (directory / 'receipts.json').open('x', encoding='utf-8') as output:
        json.dump(receipts, output, sort_keys=True)


if __name__ == '__main__':
    stage(Path(sys.argv[1]))
