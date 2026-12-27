"""SHAPES40.txt: record, place, kind of entry; everything the programs under test write into the header of a record.
Taken from complete made-up seeds (gate passed and failed, small cells, few neighbours), plus the places below, which the
code writes only in cases those seeds do not reach. Usage: make_shapes40.py <seed folder> ..."""
import json
import sys
from pathlib import Path

import check_records40 as K

ALL = ('F_product', 'F_statistics', 'F_acted', 'F_projection', 'F_profile', 'F_endpoint', 'C_product', 'C_profile')
out = {'F_product\texecuted/absent\tword'}
out |= {'F_product\texecuted/absent\ttext ' + x for x in ('independent W1', 'independent W2', 'independent W4', 'executed N6 share')}     # executed29.py
out |= {'F_projection\tdocument/raw_id/%s/suppressed_small_cell\tflag' % k for k in K.RAW}
out.add('F_statistics\ttable/*/support\ttext 至少150窗口')          # items18_k31.py, once a cell holds 150 windows
out |= {'F_projection\tdocument/intervals/%s/suppressed_small_cell\tflag' % k for k in K.METRICS}
for folder in sys.argv[1:]:
    for arm in ALL:
        p = Path(folder) / arm
        if p.exists():
            out |= {'\t'.join((arm, at, what)) for at, what in K.shape(arm, json.loads(p.read_bytes().partition(b'\n')[0]))
                    if not (at == 'arrays[][]' and what.startswith('list'))}
(K.HERE / 'SHAPES40.txt').write_text('\n'.join(sorted(out)) + '\n', 'utf-8', newline='\n')
print({arm: sum(x.startswith(arm + '\t') for x in out) for arm in ALL})
