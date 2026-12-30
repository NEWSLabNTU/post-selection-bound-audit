from pathlib import Path
import hashlib,sys
t=Path("cl_mainline_coord_resume_20261226/takeover")
d=Path(__file__).resolve().parent
base=Path(__file__).stem
o=(d/'records'/(base+'.txt')).open('x',encoding='utf8')
def ck(k,a,b):
    print(k,'observed=',a,'expected=',b,file=o,flush=True)
    if a!=b: raise SystemExit(2)
def src(path,h):
    data=path.read_bytes()
    ck(path.name,hashlib.sha256(data).hexdigest(),h)
    return data.decode('utf-8-sig')
import importlib.util,json
code=Path('cl993_ndpnet_densetnt_seed08_ledger_criticalpath/evidence_link_pc_1228/links.py')
ck('module',hashlib.sha256(code.read_bytes()).hexdigest(),'93aabd7516c7718387de2cfb8624d2ac0e8019a0ec6f366e8ada901709ad0af5')
spec=importlib.util.spec_from_file_location('links',code)
L=importlib.util.module_from_spec(spec)
spec.loader.exec_module(L)
def load(n):
    b=(d/n).read_bytes()
    ck(n+' prebind',L.sha(b),(d/'records'/(n+'.pin')).read_text().strip())
    return json.loads(b)
a=load('anchor.json')
refs=load('code.json')
invent=load('pins_resolved.json')
def text(k):
    p=Path(refs[k]['file'])
    b=p.read_bytes()
    ck(k+' original',L.sha(b),refs[k]['pin'])
    return b
name='main_candidate_CL1318.py'
p=Path(invent['tree']['file'])
tree=p.read_bytes()
ck('T1 manifest',L.sha(tree),a['tree'])
[writer]=[h for k,h in json.loads(tree).items() if Path(k).name==name]
ck('writer PC',refs[name]['pin'],writer)
a.update(writer=writer)
def locate(n,terms):
    b=text(n).decode('utf-8-sig').splitlines()
    for line,s in terms:
        ck(n+' '+str(line),s in b[line-1],True)
locate('main_candidate_CL1318.py',[(95,'b["manifest_sha"]'),(96,'b["payload"]==pin'),(98,'scan(roster,True,pin)'),(211,'S_abstain=j<0'),(212,'other_totals='),(314,'components=l.digest(path)'),(323,'l.digest(rows)==p["rows"]'),(363,'runtime.accept'),(367,'accepted(')])
locate('reader.py',[(69,"expected==self.grant['payload']"),(95,"meta['stream_sha256']==g['payload']"),(143,"db.scan(menu,True,g['payload'])"),(159,"g['payload']")])
locate('r9_input.py',[(107,'whole.update(b)'),(123,'verify_pair(whole.hexdigest(),expected)')])
locate('registrar24.py',[(89,'grant=self.tag'),(162,"self.commit('closed-"),(171,"self.commit('accepted-"),(220,"cfg['code']==main.code()")])
locate('worker24.py',[(107,"verify_tree(BASE,u['code'])"),(171,"facts[host]==fact"),(185,'rpin=ident(rgrant)'),(235,"reader=rpin")])
locate('pc24.py',[(87,"tree['FILES.json']=wire("),(208,"g['facts']=="),(215,"grant=pin")])
ref=L.wire(a)
original=L.Local(ref,L.sha(ref))
res=original.writer(text(name))
for seed,row in res.items():
    ck(seed+' S',row['arm_contract']['S'],'WRITER_PAIR_ONLY')
    for arm in ['N6','S_donor','CG']:
        ck(seed+' '+arm,row['arm_contract'][arm],'NO_DIRECT_GATE_IN_VIEW')
    for key in ['member','actual_gates','image','ledger']:
        ck(seed+' '+key,row[key],'UNVERIFIED')
b=dict(a,writer=L.sha(b'fiction-A'))
no=L.wire(b)
try:L.Local(no,L.sha(no)).writer(b'fiction-B')
except L.Refuse as exc:ck('wrong version first',str(exc),'HOLD')
else:ck('wrong version refused',False,True)
# Detached evidence does not exist in this scope. Preserve only the new administrative reference.
with (d/'reference28.json').open('xb') as f:f.write(ref)
with (d/'records'/'reference28.sha').open('x') as f:f.write(L.sha(ref))
print('Confirmed frozen writer assignments for 3 seeds. No real ACK, G/J/start or member material requested.')
