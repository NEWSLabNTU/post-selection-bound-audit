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
for n in ['source5.py','bridge.py','entry5.py']:
    p=base/n
    data=p.read_bytes()
    print(n,'software only',hashlib.sha256(data).hexdigest())
    for i,t in enumerate(data.decode('utf-8-sig').splitlines(),1):
        if re.search(r'private|restricted|dense|heldout|trace.cuts|MTR',t,re.I): continue
        if re.search(r'^def |pins|ledger|features|sha256|payload|labels|truth|set\(|json.load|config|s5_source|history',t,re.I):
            print(n,i,t[:290])
receipt=checked('C06')
for i,t in enumerate(receipt,1):
    if re.search(r'trace.cuts|private|dense|heldout|restricted|MTR|look_item4b.*done|truth|annotation',t,re.I): continue
    if re.search(r'ledger.*sha|sha.*ledger|s5_source|label.free|no.label|non.label|无标签|不含标签|纯历史|history.only|SOURCE_PINS|fold.sha|manifest.sha|config.sha|checkpoint.sha|payload.sha',t,re.I):
        print('C06 identity categories',i,re.findall(r'ledger|sha256|sha|s5_source|label.free|no.label|non.label|无标签|不含标签|纯历史|history.only|SOURCE_PINS|fold.sha|manifest.sha|config.sha|checkpoint.sha|payload.sha',t,re.I)[:10])
print('Only source references above. No import or traversal.')
