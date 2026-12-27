"""Read only the published aggregate cross-site comparison files and their local inventories."""
from pathlib import Path
import json, hashlib, csv
d=Path(__file__).resolve().parents[1]/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath'/'dense_after06'
p=d/'outputs'
h=hashlib.sha256((d/'code/compare_main_133.py').read_bytes()).hexdigest()
print('DenseTNT 118 vs 133, all actions, six modes, first 30 steps')
print('seed rows over_1mm pct_over windows_over top_changes max_component_m R_max_m R_top_mean_over_1m')
for ss in ('06','07','08'):
    a=json.loads((p/f'result_{ss}.json').read_bytes())
    assert a['exit']==0 and a['bad']==[] and a['seed']==20261000+int(ss)
    assert a['script_sha256']==h
    assert a['shards']==[f's{i:02d}' for i in range(12)]
    with (p/f'INVENTORY_{ss}.csv').open(encoding='utf-8-sig',newline='') as f:
        sources=list(csv.DictReader(f))
    assert len(sources)==12 and len(set(l['path'] for l in sources))==12
    assert all(len(l['file_sha256'])==64 and int(l['file_bytes'])>0 for l in sources)
    assert len(a['negatives'])==7 and set(a['negatives'].values())=={'fails as required'}
    types=a['types']
    b=types['all']
    for k in ('rows','over_1e3_rows','other_first_choice_rows','bitwise_equal'):
        assert b[k]==sum(types[t][k] for t in ('S0','D','R','O'))
    assert a['over_rows']==b['over_1e3_rows'] and b['rows']==a['rows']==3299254 and b['windows']==5858
    assert b['max_m']==max(types[t]['max_m'] for t in ('S0','D','R','O'))
    seen=set()
    for line in (p/f'TABLES_{ss}.txt').read_text(encoding='utf-8-sig').splitlines():
        if not line.startswith('TYPE '): continue
        fields=line.split()
        t=fields[1]
        assert t not in seen
        seen.add(t)
        for name,key in [('rows','rows'),('windows','windows'),('over3_rows','over_1e3_rows'),('over3_windows','over_1e3_windows'),('choice','other_first_choice_rows'),('max','max_m'),('score','max_score'),('bitwise','bitwise_equal')]:
            assert float(fields[fields.index(name)+1])==types[t][key]
        assert list(map(int,fields[-4:]))==[types[t]['first_choice_mean30_over'][v] for v in ['1e-3','1e-2','1e-1','1']]
    assert seen==set(types)
    print(ss,b['rows'],b['over_1e3_rows'],format(100*b['over_1e3_rows']/b['rows'],'.5f'),b['over_1e3_windows'],b['other_first_choice_rows'],b['max_m'],types['R']['max_m'],types['R']['first_choice_mean30_over']['1'])
print('PASS published aggregates only. No row reconstruction, fitting or outcome evaluation.')
