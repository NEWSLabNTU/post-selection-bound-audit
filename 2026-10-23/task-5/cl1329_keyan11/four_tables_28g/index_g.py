from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y:raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
import hashlib
import json
import re
MODELS=('AutoBot','NDPNet','Wayformer')
Q=('E','B','H','nR','extra','sact')
M=('rm1','rm3','rm7','rm15','r1m','r1f')
H=('H','W4','W2','W1')
def required():
    for model in MODELS:
        for sup in ('all','own'):
            for name,quant in [('I4_Q',Q),('I4_RAND',M)]:
                for k in quant:yield name,model,sup,k
        for group in ('0','1','2'):
            for k in H:yield 'I4_TERCILE',model,group,k
    for sup in ('common','other'):
        for k in H:yield 'I4_ABSPLIT','AutoBot',sup,k

def key(s):
    if not s.startswith(('I4_Q ','I4_RAND ','I4_ABSPLIT ','I4_TERCILE ')):return None
    row=s.split()
    if len(row)<5 or row[1] not in MODELS:return None
    k=row[{'I4_Q':4,'I4_ABSPLIT':4,'I4_RAND':3,'I4_TERCILE':7}[row[0]]].split('=')[0]
    return tuple(row[:3])+(k,)

def commitment(rows):
    if set(rows)!=set(required()):raise ValueError('key-coverage')
    for k,s in rows.items():
        if key(s)!=k:raise ValueError('column')
    return hashlib.sha256((''.join(rows[k]+'\n' for k in sorted(rows))).encode('ascii')).hexdigest()

wanted=set(required())
rows={}
numbers={}
file=T/'cl1329_keyan11/b2_1226/look_item4b_02_done.txt'
with file.open('rb') as src:
    for i,line in enumerate(src,1):
        if not re.match(rb'^I4_(?:Q|RAND|ABSPLIT|TERCILE) (?:AutoBot|NDPNet|Wayformer) ',line):continue
        s=line.rstrip(b'\r\n').decode('ascii')
        k=key(s)
        if k not in wanted:continue
        ck('unique '+str(k),k not in rows,True)
        rows[k]=s
        numbers[k]=i
ck('missing keys',sorted(wanted-set(rows)),[])
for k in sorted(wanted):
    ck('L%d'%numbers[k],key(rows[k]),k)
def n_for(kind,m,sup,k):
    return int(re.search(r' n=(\d+) ',rows[kind,m,sup,k])[1])
report=read(T/'cl1329_keyan11/b2_1226/deliv/B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md','c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9')
note=next(s for s in report if s.startswith('C307 | line |'))
ndwf=int(re.search(r'COMMON windows=(\d+)',note)[1])
split=n_for('I4_ABSPLIT','AutoBot','common','H')
print('historic four subset of historical NDPNet plus Wayformer by C730, C853; equal cardinality to their intersection observed',ndwf==split,'expected informational only')
print('historic single model inclusion witnesses observed',[m for m in MODELS if n_for('I4_Q',m,'own','H')==split],'expected informational only')
print('row spans',[(g, min(i for k,i in numbers.items() if k[0]==g),max(i for k,i in numbers.items() if k[0]==g)) for g in ('I4_Q','I4_RAND','I4_ABSPLIT','I4_TERCILE')])
seal=commitment(rows)
with (D/'old_columns.sha').open('xb') as f:f.write((seal+'\n').encode('ascii'))
ck('single aggregate commitment',(D/'old_columns.sha').read_text('ascii').strip()==seal,True)
print('RESULT: PASS')
