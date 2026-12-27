"""CL1248A: compare the aggregate receipts with the two text tables, without reading predictions."""
import csv
from decimal import Decimal as D
import hashlib
import json
from pathlib import Path
import re
from sys import argv
root=Path(__file__).resolve().parents[1]
work=root/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath'
q=work/'cl1201_ready'
r=q/'stage139'/'records'
assert len(argv)==2 and Path(argv[1]).name==argv[1]
log=(r/argv[1]).read_text(encoding='utf-8-sig').splitlines()
def digest(data):
    return hashlib.sha256(data).hexdigest()
assert [l.split()[1] for l in log if l.startswith('JOB_END ')]==['rc=0']
data={}
for tag in ['two','p1','p2']:
    raw=(r/(tag+'.json')).read_bytes()
    name=digest(raw)+'  '+tag+'.json'
    assert name in log and log[log.index(name)+1].encode()==raw
    j=json.loads(raw,parse_float=D)
    assert j['tag']==tag and j['exit']==0
    data[tag]=j
    print(tag,digest(raw))
assert data['two']['N1']==589 and data['two']['N2']==653
def tsv(f):
    with f.open(encoding='utf-8-sig',newline='') as s:
        a=list(csv.DictReader(s,delimiter='\t'))
        assert len(a)==6
        return {i['comparison']:i for i in a}
existing=tsv(q/'MEASUREMENTS_133.tsv')
now=tsv(r/'MEASUREMENTS_139.tsv')
paths=[
    ('two vs formal S0','two','formal',2),
    ('two N1 vs own S0','two','N1_native',589),
    ('two N2 S0 vs own S0','two','N2_native',2),
    ('p1 vs formal S0','p1','formal',5858),
    ('p2 vs formal S0','p2','formal',5858),
    ('p2 vs p1','p2','repeat',5858)]
for n,t,key,size in paths:
    a=data[t][key]
    assert a['rows']==size
    vals=(size,a['bitwise_equal'],len(a['choice']),a['max60'],a['max30'],a['score'],a['over1e3'],a['over1e5'],a['xy_equal'],a['scores_equal'])
    assert list(map(D,list(now[n].values())[1:]))==list(vals)
print('139 aggregate rows agree with the original terminal record')
print('host\tcomparison\trows\txy_equal\tscore_equal\tjoint_equal\ttop_changed\tmax30_mm\tmax60_mm\tmax_score\tover_1mm60')
for host,table in [(133,existing),(139,now)]:
    for n,_,_,size in paths:
        x=table[n]
        assert int(x['rows'])==size
        print(host,n,size,x['xy_equal'],x['scores_equal'],x['combined_equal_rows'],x['changed_top'],format(D(x['max30_m'])*1000,'.6f'),format(D(x['max60_m'])*1000,'.6f'),x['max_score'],x['over_1e-3_60'],sep='\t')
print('Historical same-host S0 maxima: first 30 frames only, mm as reported precision allows')
for host,src,pattern in [(118,'cl1179_checks/outputs/SPLIT_118_01.txt',r'^118p1_118p2_08 all windows 5858 .* max_m (\S+)'),(243,'cl1167_ndp_repeat243/outputs/TABLES_243_01.txt',r'^ROW 243p1_243p2 08 .* max (\S+) shown')]:
    value,=re.findall(pattern,(work/src).read_text(encoding='utf-8-sig'),re.M)
    print(host,D(value)*1000)
