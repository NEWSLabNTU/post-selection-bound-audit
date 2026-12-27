import csv
from extra1 import N


def supplement(root):
    rows = list(csv.DictReader((root / N['supplement']).read_text('utf-8').splitlines(), delimiter='\t'))
    return {r['member']: (sum(v == '' for v in r.values()), r['D_A_status']) for r in rows}
