from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.relative_to(T)),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c,suffix=''):
    r=read(p.with_name('CLAIMS_'+p.stem+suffix+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)

import sys
sys.path.insert(0,str(D))
sw={"fallback.py":"f91673ba66f56722d6925bfe4befa9363fce33f4af6d5a5495039ac718c77a2b","columns.py":"044f6e2c8e8cc1d7e6107e4b8fc545f11ac63c8f970072b57fa84ca537f3659c","run_fb.py":"e127c288f2db1c9c29be3c7f638d1b7121042d04d409def19df600625e412579"}
def software():
    for k,h in sw.items():read(D/k,h)
software()
import fallback as F,columns as C,run_fb as R

import re
rows=read(D.parent/'deliv3/B3_ITEM4B_SPEED_LAYERS_R2_20261226.md','bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470')
refs={}
for model,ln,tag in [('NDPNet',163,'C150'),('AutoBot',165,'C152'),('Wayformer',169,'C156')]:
    row=[s.strip() for s in rows[ln-1].strip('|').split('|')]
    ck(model+' identity',[*row[:3],row[-1]],[model,'全部窗','N6','['+tag+']'])
    rr=[v for v in rows if v.startswith(tag+' | line | ')]
    ck(tag+' unique',len(rr),1)
    m=re.search('I4B_FALLBACK_PAIR '+model+r' all corr=N6 comb_minus_S=\S+ A95=\S+ comb_minus_corr=(\S+) A95=([^,]+),([^"]+)"$',rr[0].strip())
    ck(tag+' column',bool(m),True)
    raw=list(m.groups())
    ck(tag+' old display',F.display(raw),row[4])
    ck(tag+' decimal roundtrip',[repr(float(x)) for x in raw],raw)
    refs[model]=dict(model=model,key='all/N6/comb_minus_corr',raw=raw,shown=row[4])
p=D/'records/g_ref.json'
R.write_once(p,refs)
ck('frozen public references',C.parse(p.read_bytes()),refs)
print('g_ref SHA256',R.sha(p.read_bytes()))
print('Paper check only. No record-derived point or band compared.')
software()
