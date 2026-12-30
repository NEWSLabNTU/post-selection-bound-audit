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
c6=checked('C06')
c7=checked('C07')
h=re.search(r'expected ([0-9a-f]{64})',c6[29])[1]
for n,a,z in [('site_custody.py',1,65),('bridge.py',36,84),('entry5.py',116,123)]:
    path=base/n
    b=path.read_bytes()
    print('source',n,hashlib.sha256(b).hexdigest())
    for i,line in enumerate(b.decode('utf8').splitlines(),1):
        if a<=i<=z and re.search('SOURCE|s5_source_pins|pins|manifest|ledgers|support|scientific files|ndpnet_|derived_241|source_bytes',line):
            print(n,i,line)
    if n=='site_custody.py':ck('PC administrative SOURCE vs original code',("SOURCE='"+h+"'") in b.decode().splitlines(),True)
# Only the previously signed local non-data *software inventory* inside the PC package.
# No source of scientific input and no deployment or retrieved copy.
p=base/'s5_source_pins.json'
ck('old receipt named local administrative pin',str(p) in c6[29],True)
ck('ordinary PC source inventory',p.is_file() and not p.is_symlink(),True)
b=p.read_bytes()
ck('local inventory pin',hashlib.sha256(b).hexdigest(),h)
print('PC package source pin bytes',len(b),'historical station index only',c7[1])
m=json.loads(b)
print('software package identity fields only',sorted(m))
for k in ('scope','model'):
    print(k,'observed',m.get(k),'expected for PC E9 copy',{'scope':'E9','model':'NDPNet'}[k])
def keys(d):
    return sorted(d) if isinstance(d,dict) else []
def full(v):
    return type(v) is str and bool(re.fullmatch(r'[0-9a-f]{64}',v))
print('support identity labels',keys(m.get('support')))
for k in ('features','features_sha','folds','order_sha'):
    val=m.get('support',{}).get(k)
    print('support.'+k,'path equals C06 L28',isinstance(val,str) and val in c6[27],'full digest',full(val),'matches original feature digest',full(val) and val in c6[28])
for s in ('20261006','20261007','20261008'):
    refs=m.get('ledgers',{}).get(s,{})
    print('ledger reference',s,keys(refs),'fields with full hash form',[k for k in keys(refs) if full(refs[k])])
print('No scientific files touched; names and compatibility of PC administrative references only.')
