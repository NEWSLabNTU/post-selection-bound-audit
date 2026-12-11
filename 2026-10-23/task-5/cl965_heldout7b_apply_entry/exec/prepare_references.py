"""Verify CL231's local evidence and stage only label-free runtime bindings."""

import csv
import io
import json
import sys
from pathlib import Path

from first_round_refs import read_binding
from handoff import digest


def main(root, supplement, target):
    bindings, observations, oracles = read_binding(root, supplement)
    for system, (expected, original) in oracles.items():
        csv_rows = csv.DictReader(io.StringIO(original.decode('utf-8')))
        identities = [[row[name] for name in ('window_id', 'act', 'o', 'i')] for row in csv_rows]
        normalized = json.dumps(identities, ensure_ascii=False, separators=(',', ':')).encode('utf-8')
        bindings[system]['H_cv_tau0_digest'] = digest(normalized)
        observations[f'H_cv_tau0_s{system}.csv'] = {'source_sha256': expected, 'readback_rows': len(identities)}
    with target.open('x', encoding='utf-8') as file:
        json.dump(bindings, file, sort_keys=True, separators=(',', ':'))
    print(json.dumps({'comparisons': observations, 'binding_sha256': digest(target.read_bytes())}, sort_keys=True))


if __name__ == '__main__':
    main(*(Path(value).resolve() for value in sys.argv[1:]))
