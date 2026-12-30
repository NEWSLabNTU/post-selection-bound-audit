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
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
doc=pair(A/'PREP_CARDS_AND_NONLABEL_ID_20261227.md','7e05ea3646a9518fa8a9a0c4fb29733841a26c70e7a9f3dc796464945fc0e3f2','c89042ac9512b7c9407f5df5a87dfe757e8ae288805c039f14f0f69a96810e22')
import re,json
pins={k:(T/path[3:],h) for k,_,path,h in (s.split(' | ') for s in doc if ' | sha | ' in s)}
def checked(k):
    path,h=pins[k]
    ck('present '+k,path.is_file(),True)
    data=path.read_bytes()
    ck(k+' identity',hashlib.sha256(data).hexdigest(),h)
    return data.decode('utf-8-sig').splitlines()
old=["C13098 | sha | T5\\cl1329_keyan11\\ndp_s5_port\\nl04\\code\\tree\\cl436_womd_reader_implementation\\k31_cl1027\\cl1257_main\\main.py | 267040b9982aa3a2ed48eb5225f96023666e97c41abd241f13a9a7b59d922d6e","C07 | sha | T5\\cl1329_keyan11\\b2_1226\\look_i5_02_call01.txt | 1efc978ff56f38cbfde540a729b81e9fadeda876702d0cf2cdd8bc8cbdbfc60e","C06 | sha | T5\\cl1329_keyan11\\b2_1226\\deliv3\\CLAIMS_B3_ITEM4B_SPEED_LAYERS_R2_20261226.txt | ee69e5a650f37a28dbe96cd89880f28521509eadce48f46b5739ac3b07739ea3"]
for row in old:
    k,_,name,h=row.split(' | ')
    pins[k]=(T/name[3:],h)

base=T/'cl1329_keyan11/ndp_s5_port/nl04/code'
p=base/'s5_source_pins.json'
mdata=read(p,'3434af1b7fb0572edf21a7d8cb5d95fbe7ad44f2c9559b52953ee400e2325e36')
m=json.loads('\n'.join(mdata))
for i,s in enumerate(mdata,1):
    if i in (4,35,89) or 57<=i<=88 or 6<=i<=34 or 90<=i<=99:
        print('admin',i,re.sub(r'[a-f0-9]{64}','<full>',s))
for n,sha,rr in [('r9_input.py','421a4f0aa5c289ec986d30042499175318fc477be4772bec3e84834495271fdb',[(53,62),(82,93),(136,170)]),('main.py','267040b9982aa3a2ed48eb5225f96023666e97c41abd241f13a9a7b59d922d6e',[(110,126)])]:
    for i,s in enumerate(read(pins['C13098'][0].parent/n,sha),1):
        if any(a<=i<=b for a,b in rr) and not re.search('trace.cuts|restricted|private|MTR',s,re.I):
            print(n,i,s)
k,_,name,h="C09 | sha | T5\\cl1329_keyan11\\b2_1226\\look_i5_01_call01.txt | 459bf594ff4af2253793379b8bfae3173306772bc50ccce8bc612473640c6f07".split(' | ')
pins[k]=(T/name[3:],h)
r=checked('C09')
x=checked('C06')
for seed,j in zip(('20261006','20261007','20261008'),(83,82,84)):
    a=m['provenance'][seed]
    q=m['ledgers'][seed]
    print(seed,'provenance keys',sorted(a))
    paths=re.findall(r'/(?:mnt|home)/[a-zA-Z0-9_\-./]+/predictions\.sqlite',r[j-1])
    print(seed,'prior locator vs local provenance exact path (True required for same string)',[(k,p in [v]) for k,v in a.items() for p in paths if isinstance(v,str) and '/' in v])
    for k,v in a.items():
        if isinstance(v,str) and v.endswith('/predictions.sqlite'):print(seed,k,'path',v)
    h=a.get('original_sha256')
    print(seed,'original hash complete form observed',bool(re.fullmatch('[0-9a-f]{64}',h or '')),'expected True for candidacy')
    print(seed,'original matches these ledger fields',[k for k,v in q.items() if v==h])
    print(seed,'derived_name',a['derived_name'],'manifest',q['manifest'])
print('No transfer receipt, database, binary or other indexed material opened.')
