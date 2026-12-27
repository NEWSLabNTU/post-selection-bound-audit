"""Why report_facts_01 found extension.passing != restricted_summary.passing (research 11, 2026-12-25).
Prints only the element types and lengths of the three 'passing' fields of NDPX4_OUT and whether they agree after
writing every element as a decimal string; no element is printed.
usage: python -I -B report_facts_02.py"""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
F4 = HERE / 'NDPX4_OUT_NDPNet-CL1330-T1-a01-rejoin.txt'
assert hashlib.sha256(F4.read_bytes()).hexdigest() == '0958dcc60357c174939f210b9316641ef41a437cb1029f5c6b449dc386cbc924'
X = json.loads(F4.read_bytes().decode('utf-8').rstrip('\n')[len('NDPX '):])['groups']
vals = dict(endpoint=X['endpoint']['joint']['passing'], restricted=X['restricted_summary']['passing'],
            extension=X['extension']['passing'])
for k, v in vals.items():
    items = list(v.values()) if isinstance(v, dict) else list(v)
    print('FIELD', k, 'container', type(v).__name__, 'n', len(items), 'element_types', sorted({type(x).__name__ for x in items}))
    vals[k] = sorted(str(x) for x in items)
print('AGREE_AS_STRINGS endpoint_eq_restricted', vals['endpoint'] == vals['restricted'],
      'extension_eq_restricted', vals['extension'] == vals['restricted'])
