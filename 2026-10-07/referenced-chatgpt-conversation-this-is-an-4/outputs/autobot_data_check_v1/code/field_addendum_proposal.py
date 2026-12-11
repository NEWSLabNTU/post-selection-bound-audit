import json,csv
from pathlib import Path
N=Path('/root/autodl-tmp/autobot_data_check_v1');I=N/'item10';d=json.loads((I/'uncovered_diagnosis.json').read_text());rows=[]
for x in d['patterns']:
 assert x['python_or_dtype'] in ['dict','NoneType'] and x['exact_equal_supplementary']==x['occurrences']
 rows.append(dict(pattern=x['pattern'],python_or_dtype=x['python_or_dtype'],example_shape='',occurrences=x['occurrences'],category='c',basis='PROPOSED: strict type and exact value equality, existing discrete category; requires explicit approval',nan_inf_forbidden=False))
with (I/'field_addendum_PROPOSED_NOT_ACTIVE.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
print('PROPOSAL_ONLY_NOT_APPLIED',len(rows))
