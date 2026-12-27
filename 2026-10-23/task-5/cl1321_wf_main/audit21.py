"""PC-only static comparison. No project imports, execution or external access."""
import datetime as dt, json, hashlib, re, io, zipfile
from pathlib import Path
d=Path('cl1321_wf_main')
n=Path('cl_mainline_next_after1320_20261217')
k=Path('cl1320_keyan10')
o=Path('cl1314_wfo')
pins={}
def h(v):return hashlib.sha256(v).hexdigest()
def eq(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y:raise ValueError(k)
def read(p,pin=None):
    p=Path(p)
    raw=p.read_bytes()
    v=h(raw)
    if pin:eq(p,v,pin)
    pins[p.as_posix()]=v
    return raw
def wire(v):return (json.dumps(v,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
read(d/'audit21.py')
read(d/'SCOPE21.txt','473d268fc024afc86ff9e7658f7c53de626bb6202cdb2b1c4b955fc8622bd9d2')
def gate(root,name,pin,claims):
    read(root/(name+'.md'),pin)
    lines=read(root/('CLAIMS_'+name+'.txt'),claims).decode('utf-8-sig').splitlines()
    eq(name,(lines[1].split()[-1],lines[-1]),(pin,'RESULT: PASS'))
gate(n,'NEXT_KEYAN10_AFTER_CL1320','28662f469929ba47fc1938f5de26fb1745323492c7fb5f93879f24895b894d67','dbb1bf93f1779019380db66dd0e0e777f8f1fa282263c2dfbb4ec4089396690d')
gate(k,'NEXT_USE_CL1320_r2','d89023db9503eacb1ddb91d6071e9c684028504ccf57fcf967292e0830f468d2','15737f82474500741b62d44a7f1145db78ca2a862fdb4366f98b56622f1596b5')
v=json.loads(read(k/'WF20_CANDIDATE.json','cb5682e289a907dfe9d969aeec47430848a2f7a924a81428b503651277a7942d'))
eq('unissued',[v[x] for x in ('authority','release','A','B','O_receipts')],[False,False,None,None,None])
b=json.loads(read('cl1318_keyan10/WF_CL1318_BINDING.json',v['base_pin']))
p=json.loads(read('cl1318_wf_main/PREPARED.json',b['preparation']))
read('cl1316_wf_main/bootstrap.py',b['bootstrap_separate'])
read('cl1318_keyan10/work/reviewWF.txt',b['independent_review'])
read(k/'work/rv20.txt','9a9ce2caef090fb34493f8f8c47fd65950e96c37698f955e9832edf814b804f1')
read(k/'RECORD_CL1320.md',v['record'])
read(b['base_request'],v['base_request'])
read('cl1315_keyan10/wf2/READS.tsv',b['prior_method_reads'])
read('cl1320_wf_main/RECEIPT20.json','f9fd99a18f1f2021dd8bcf9cc3d3d2fb9081c97e09ade2c449968f5393ba9a1c')
read('cl1319_wf_main/RECEIPT_CL1319.json','d7e88a22f4b90a221cbc488e88d598b86ebb9813bea29caf82b99a4a9a8641d8')
eq('base map',h(wire(p['code'])),v['original_code'])
old=[r.split('\t') for r in read(b['layout'],p['layout']).decode().splitlines()]
rows=[r.split('\t') for r in read(k/'supplement/WF_LAYOUT.tsv',v['layout']).decode().splitlines()]
eq('rows',[len(old),len(rows),len(set(r[1] for r in rows))],[83,84,84])
eq('retained sequence',[t for a,t,f in rows[:-1]],[t for a,t,f in old])
eq('science',rows[34][0],v['frozen_science'])
delta={y[1]:y[0] for x,y in zip(old+[None],rows) if x!=y}
eq('delta',delta,v['delta'])
eq('changes',sorted(delta),['wf16/gain20.py','wf16/output.py','wf16/parent.py'])
code={}
src={}
for pin,t,f in rows:
    raw=read(f,pin)
    if t.startswith('review_only/'):continue
    code[t]=pin
    if t.endswith('.py'):src[t]=raw.decode('utf-8-sig')
eq('runtime',len(code),77)
for name,(f,pin) in p['inherited_admin'].items():
    code['admin/'+name]=h(read(f,pin))
eq('exact map',(len(code),code==v['code'],code==dict(p['code'],**delta)),(80,True,True))
eq('plan code',h(wire(code)),v['plan_code'])
oc=json.loads(read(o/'CHAIN.json','13089d1f2109d919abc092f76eb0c8ba290df008fa6fb71f9a855e8162cade64'))
read('cl1314_keyan10/work/rvO.txt','c132a95adc69ab7de50c1e4d0a5a1dee9c5667222e3a3eb68da1bbe7d4b7b0aa')
files={f:read(o/f,a) for f,a in oc['files'].items()}
for f,pin in oc['reused'].items():read(f,pin)
man=json.loads(files['entry/FILES.json'])
man['FILES.json']=oc['manifest']
with zipfile.ZipFile(io.BytesIO(files['WF_O_ENTRY.zip'])) as z:
    eq('O entries',(len(z.namelist()),set(z.namelist())==set(man)),(19,True))
    for f,pin in man.items():eq(f,h(z.read(f)),h(read(o/'entry'/f,pin)))
for f in ['OWNER_NEXT_CL1307.txt','REQUEST_NEXT_CL1307_r2.md','CLAIMS_REQUEST_NEXT_CL1307_r2.txt']:
    pin=h(read(Path('cl1307_keyan10')/f)).encode()
    eq(f+' binder/run.py',(pin in files['bind_pc.py'],pin in (o/'entry/run.py').read_bytes()),(True,True))
eq('manifest and F bound',[man[x] in src['wf16/receipts.py'] for x in ('FILES.json','F.json')],[True,True])
pc=[s for s in ('ACTIVE.json','GRANT.json','SEND_ONCE.sh') if (Path('cl1307_wfo_a01')/s).exists()]
eq('local issue markers only',pc,[])
sites=[]
for t,s in src.items():
    for i,line in enumerate(s.splitlines(),1):
        if any(x in line for x in ('gain20','CORE_PRIVATE.json','SUPPLEMENT_PRIVATE.json','recipient(model,passed','def wf_mtr(','retain_core_once(','downstream_release','def report(')):
            sites.append([t,i,line.strip()])
            print(t,i,line.strip())
print('literal tool strings from CL1321 through invocation, except helper expansion')
log=next((Path.home()/'.codex/sessions/2026/12/14').glob('*01a27483-73bf-7a93-9cc9-e91ebdeb2a23.jsonl'))
on=False
for i,line in enumerate(log.open(encoding='utf8'),1):
    if not on and 'Complete remaining pre-O and first read conditions' in line:
        on=True
        print('from',i)
    if not on:continue
    q=json.loads(line).get('payload',{})
    if q.get('type') not in ('custom_tool_call','function_call'):continue
    s=str(q.get('input',q.get('arguments','')))
    print(i,q.get('name'),re.findall(r'(?i)\b(?:Remove-Item|Move-Item|rmdir|unlink|rm|kill-session|ssh|scp|sudo)\b',s),'expected [] except literal patterns')
receipt=dict(at=dt.datetime.now().astimezone().isoformat(),scope='PC only CL1321 WF static selection and prior O path, no new approval',
    evidence=pins,plan_code=h(wire(code)),delta=delta,runtime=77,review_only=7,admin=3,external_bootstrap=b['bootstrap_separate'],
    o_manifest=oc['manifest'],local_o_issue_markers=pc,source_lines=sites,site_refresh=False,release=False,run=False)
with (d/'PC21.json').open('xb') as f:f.write((json.dumps(receipt,indent=2)+'\n').encode())
