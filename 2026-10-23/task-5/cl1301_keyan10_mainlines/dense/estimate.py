"""Administrative manifests only, no original databases, tables or data arrays."""
from pathlib import Path
import sys
from datetime import datetime
sys.path[:0]=[str(Path(__file__).resolve().parents[1]),str(Path(__file__).resolve().parents[1]/'work')]
from more import *
a=doc('J11');b=doc('J12')
assert len(a)==len(b)
diff=[i for i,(x,y) in enumerate(zip(a,b),1) if x!=y]
assert diff==[53] and b[52].startswith(a[52][:-1]+',20261008:')
out=[['seed','dataset','source_row','rows','source_bytes','receipt_sha','checkpoint_sha','code_sha','batch source','process environment','precision','evidence']]
for i,r in enumerate(csv.DictReader(doc('D20'),delimiter='\t'),8):
    key='J%02d'%i
    rec=json.loads(identify(key).read_bytes())
    assert (str(rec['seed']),rec['model'],rec['rehearsal'],rec['xy_shape'])==(r['seed'],'densetnt',False,[6,60,2])
    for field,other in [('sqlite_bytes','ledger_bytes'),('prediction_sha256','ledger_sha256'),('predictions','rows'),('adapter_sha256','adapter_sha256'),('checkpoint_sha256','checkpoint_sha256')]:
        assert str(rec[field])==r[other]
    assert r['adapter_sha256']==sha(identify('J12' if i==10 else 'J11'))
    out.append([r['seed'],'DenseTNT 133',i-6,r['rows'],r['ledger_bytes'],sha(identify(key)),r['checkpoint_sha256'],r['adapter_sha256'],'one action at index 0','not established','unknown','D20 + '+key+' + J11/J12:96–109'])
size=sum(int(x[4]) for x in out[1:])
for i,r in enumerate(csv.DictReader(doc('N08'),delimiter='\t'),2):
    assert r['path_agrees']=='True' and r['exit']==('EXIT 0' if r['seed']=='20261008' else '0')
    out.append([r['seed'],'NDPNet 243',i,r['rows'],r['size'],r['receipt_sha256'],r['checkpoint_sha256'],r['adapter_sha256'],'one graph','not established','unknown','N08 + N31:'+str(i)])
assert len(out)==7 and all(int(x[3])==int(row('N12',2).split()[4]) for x in out[1:])
write_table('dense/PRODUCERS.tsv',out)
ls=doc('J05')
ingested={s.split()[1]:s.split()[0] for s in doc('J06') if len(s.split())==2 and len(s.split()[0])==64}
sizes=[['line','artifact','bytes','sha256','check_line','source']]
for i,s in enumerate(ls,1):
    if ' LAND ' not in s or '_densetnt_' not in s:continue
    _,_,name,n,h,ok=s.split()
    assert ok=='COPIED' and ingested[name]==h
    j,=[j for j,t in enumerate(ls,1) if t.endswith(f' CHECK {name} {h} OK')]
    sizes.append([i,name,n,h,j,'J05 LAND/CHECK vs J06'])
assert len(sizes)==10
write_table('dense/TRAIN_SIZE.tsv',sizes)
tab=sum(int(x[2]) for x in sizes[1:])
train=sum(int(x[2]) for x in sizes[1:] if x[1].startswith('C_'))
def delta(k,i,l,j):
    return int((datetime.fromisoformat(row(l,j).split()[0])-datetime.fromisoformat(row(k,i).split()[0])).total_seconds())
st=delta('D33',32,'D33',36)
sm=delta('D40',17,'D41',17)
r9=int(re.search(r'共 (\d+) 字节',row('N09',19))[1])*3
n=sum(int(r[3]) for r in out[1:4])
assert n==3*3299254 and r9==n*2933
write_table('dense/ESTIMATE.tsv',[
['scope','new gpu h proxy','ideal wall h proxy','main db bytes proxy','R9 one copy','C-train per set','main+one R9+one train','boundary'],
['A',0,0,0,0,0,0,'reuse only. cross-host W3 pending.'],
['133 + matched train',round(st/3600,6),round(st/3600,6),0,0,tab,tab,'118 training replay proxy on one card. No speed parity assumed.'],
['B main + train',round((st+2*sm)/3600,6),round((st+sm)/3600,6),size,r9,tab,size+r9+tab,'118 job proxy on two cards plus training, 60-frame incremental IO uncertain, R9 transfer etc. excluded'],
['B main minus 133 option',round(2*sm/3600,6),round(sm/3600,6),size,r9,0,size+r9,'additional if 133 identity cannot be established. Not the cost of renewing noise.'],
['B including read noise','171.10','not summed','see D48','see D48',tab,'unknown','prior estimate D48. Includes work already planned.'],
['B including display curves','298.30','not summed','see D48','see D48',tab,'unknown','prior estimate D48, total not additive.']])
write_table('dense/CLAUSES.tsv',[['source','line','sha256','file','verbatim']]+[[k,i,sha(identify(k)),str(identify(k)),row(k,i)] for k,ns in [('N25',[3,4,5,6]),('D02',[27]),('D03',[25,29,30,42,43,44,45,46,56,57,58,59,60,61,62,73,76,101,115,119]),('N05',[11,13]),('J01',[50,108]),('J02',[41,137,189,190,198,329]),('J03',[211,274,281])] for i in ns])
print('adapter changes',diff,'Dense rows',n,'db bytes',size,'one R9',r9,'training table+meta',train,'all files',tab,'main seconds',sm,'train seconds',st)
