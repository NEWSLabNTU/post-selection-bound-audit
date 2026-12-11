"""Independent, row-order-preserving audit against local archived tables."""
import csv
import hashlib
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SOURCES = {
    'CL152': 'cl152_seed2_oracle_descriptives',
    'CL155': 'cl155_seed2_posthoc_analyses',
    'CL158': 'cl158_seed2_posthoc_round2',
    'CL160': 'cl160_seed2_uncertainty_vs_headroom',
}

def read(path):
    with path.open(encoding='utf-8', newline='') as stream:
        reader = csv.DictReader(stream)
        return reader.fieldnames, list(reader)

result = {}
for stage, source in SOURCES.items():
    for actual in sorted((HERE / 'results' / stage).glob('*.csv')):
        reference = ROOT / source / 'results/out' / actual.name
        fields_r, rows_r = read(reference)
        fields_a, rows_a = read(actual)
        differences, numeric_cells, missing_cells = [], 0, 0
        for ordinal, (left, right) in enumerate(zip(rows_r, rows_a), 1):
            for field in fields_r:
                x, y = left[field], right.get(field)
                if x in ('', 'NA', 'nan', 'None'):
                    missing_cells += 1
                try:
                    fx, fy = float(x), float(y)
                    numeric_cells += int(math.isfinite(fx) and math.isfinite(fy))
                except (TypeError, ValueError):
                    fx = fy = None
                if x != y:
                    differences.append(dict(row=ordinal, column=field, reference=x, actual=y,
                                            abs_difference=abs(fx-fy) if fx is not None else None))
        result[f'{stage}/{actual.name}'] = dict(
            reference_sha256=hashlib.sha256(reference.read_bytes()).hexdigest(),
            actual_sha256=hashlib.sha256(actual.read_bytes()).hexdigest(),
            fields_equal=fields_r == fields_a, rows_reference=len(rows_r), rows_actual=len(rows_a),
            finite_numeric_cells=numeric_cells, reference_missing_cells=missing_cells,
            raw_differing_cells=len(differences), differences=differences)
(HERE / 'LOCAL_AUDIT.json').write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
for name, row in result.items():
    print(name, row['rows_reference'], row['raw_differing_cells'])
