"""Compare deployed MTR model/math source metadata against the original repository bytes."""

import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
REPOSITORY = HERE.parents[1] / 'cl649_three_model_tech_survey/repos/UniTraj'


def main():
    for host, folder in [('118', 'formal_basis_118_r2'), ('142', 'formal_basis_142')]:
        basis = json.loads((HERE / 'records' / folder / 'basis.json').read_bytes())
        compared, mismatch = [], []
        for name, observed in sorted(basis['bound_source_sha256'].items()):
            if ((name.startswith('unitraj/models/mtr/') and Path(name).suffix in ('.py', '.cu', '.cpp', '.h'))
                    or name == 'unitraj/models/base_model/base_model.py'):
                reference = (REPOSITORY / name).read_bytes().replace(b'\r\n', b'\n')
                expected = hashlib.sha256(reference).hexdigest()
                compared.append(name)
                if observed != expected:
                    mismatch.append({'name': name, 'observed': observed, 'expected': expected})
        print('MTR_SOURCE_BASE', json.dumps({'host': host, 'compared': compared, 'mismatch': mismatch,
              'expected_mismatch_count': 0}, sort_keys=True))
        if mismatch or not compared:
            raise ValueError('Deployed MTR model or native attention source differs from the original repository')


if __name__ == '__main__':
    main()
