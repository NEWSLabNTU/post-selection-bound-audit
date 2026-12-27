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
doc=pair(A/'RULING_FALLBACK_PLAN_HEADER_20261226.md','6b92a5ef29465b4fa6a7b6c9ba1d58eef29e863642478c35d98e00680f5fe10f','8be296197f07baf563539f565eb05ecf23bdf9bfea6da88f2a8f03f4ebb7d1c0')

pins={}
for line in doc:
    if ' | sha | ' in line:
        key,_,p,h=line.split(' | ')
        pins[key]=(T/p[3:],h)
for k in ('C01','C02','C07','C13','C23','C24','C60','C61','C62'):
    read(*pins[k])
p=pins['C60'][0]
old=p.read_bytes()
why='line 16: expectation without claim tag: | 性质 | 脚本及来源 | 必过及原预期 | 单改必拒 |'
for k in ('C61','C62'):
    lines=pins[k][0].read_text(encoding='utf-8-sig').splitlines()
    ck(k+' diagnostic',[s for s in lines if s.startswith(('flags:','line ','RESULT:'))],['flags: 1',why,'RESULT: REFUSE'])
oldline='| 性质 | 脚本及来源 | 必过及原预期 | 单改必拒 |'
new=oldline.replace('必过及原预期','必过及原预期 [C23][C39][N01]')
ck('prior header',old.decode('utf-8-sig').splitlines()[15],oldline)
ck('unique',old.count(oldline.encode()),1)
p2=D/'PLAN_FALLBACK_PC_20261226_r2.md'
ck('free',p2.exists(),False)
with p2.open('xb') as out:out.write(old.replace(oldline.encode(),new.encode(),1))
b=p2.read_bytes()
ck('only permitted insertion',b.replace(new.encode(),oldline.encode(),1)==old,True)
ck('new header',b.decode('utf-8-sig').splitlines()[15],new)
print('r2 SHA256',hashlib.sha256(b).hexdigest())
ck('original',hashlib.sha256(p.read_bytes()).hexdigest(),pins['C60'][1])
for s in old.decode('utf8').splitlines():
    if s[:3] in ('C35','C36','C37','C38','C39','C40','C42') and ' | sha | ' in s:
        _,_,path,h=s.split(' | ')
        read(T/path[3:],h)
