"""Static PC assembly only. Never import a holder module, load a ticket or issue P."""
from pathlib import Path
import ast,hashlib,io,json,re,zipfile
root=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y:raise ValueError(k)
def fixed(p,h):
    b=Path(p).read_bytes()
    check(p,sha(b),h)
    return b
def item(p,h):return dict(path=p,sha256=h)
def literal(t,k):
    return ast.literal_eval(next(n.value for n in t.body if isinstance(n,ast.Assign) and n.targets[0].id==k))
def fn(t,k):return next(n for n in t.body if isinstance(n,ast.FunctionDef) and n.name==k)
def names(f):return [x.arg for x in f.args.args]
def edge(f,k,dest):
    call,=[n for n in ast.walk(f) if isinstance(n,ast.Call) and ast.unparse(n.func)==k]
    check(k,[ast.unparse(a) for a in call.args],['time.time_ns()' if x=='now_ns' else x for x in names(dest)])
review='cl1319_keyan10/work/rf19.txt'
rh='7b6c6b389037b3e3db715c0305272089861a48b8911ad51ad2da5a04dc08f801'
r=fixed(review,rh).decode('utf-8-sig')
check('review','PASS' in r,True)
pins='cl1312_keyan10/hp/pins.tsv'
ph='9eeb971c100f422f6cbb212e87e94eb395203db1ec9581a426610599c36347b8'
data=fixed(pins,ph)
files={}
for row in data.decode('utf-8-sig').splitlines():
    h,p=row.split('\t')
    p=p.replace('\\','/')
    files[p]=item(p,h)
check('base pins',len(files),11)
for v in files.values():fixed(v['path'],v['sha256'])
ext={
 'holder_call':('cl1318_hp_origin/review18/holder_call.py','a071a3736ae22aea94a78bfb9f8ca27746f2cb651910a7d37aa8a86a3e9cf32a'),
 'limits18':('cl1319_hp_origin/fd_candidate/limits18.py','4470e6ca838727a30c94d4fd657c73060a3097c539d78491ab8156947b145d4e'),
 'phase':('cl1315_hp_origin/phase_handoff.py','14fcb7efbe1b24baa66a1056cefb7715080e2d62a9a6a88ed864271e56e95bba'),
 'inputs':('cl1313_hp_origin/operator_inputs.py','f6c2dcc1f3bb6fdcac564b5caaeafefbd7b0a4d6e362445282d53f9f3dba05e7')}
roles={k:item(p,h) for k,(p,h) in ext.items()}
for p,h in ext.values():fixed(p,h)
for key,leaf in [('o','origin_outer.py'),('resources','resources.py'),('activation','activation.py'),('adapter','adapter.py'),('pc','pc_link_r2.py'),('observer','observer.py')]:
    roles[key],=[v for p,v in files.items() if Path(p).name==leaf]
def source(k):
    v=roles[k]
    return ast.parse(fixed(v['path'],v['sha256']))
holder,limits,phase,inputs,o,adapter,pc,obs=map(source,['holder_call','limits18','phase','inputs','o','adapter','pc','observer'])
check('reviewed selection',roles['limits18']['sha256'] in r,True)
start=fn(holder,'before_p')
order=names(start)
check('ordered inputs',order,['limits18','phase','inputs','o','resources','activation','adapter','pc','observer','plan','record','assessment'])
pre=fn(limits,'pre_p')
edge(start,'limits18.pre_p',pre)
edge(pre,'phase.prepare',fn(phase,'prepare'))
loop,=[n for n in pre.body if isinstance(n,ast.For) and isinstance(n.target,ast.Tuple)]
floors=dict(ast.literal_eval(loop.iter))
check('component floors',floors,dict(outer=10,parent=17,**{'6':8,'7':10,'8':12}))
check('prior pins',literal(inputs,'PINS'),ph)
check('plan',literal(inputs,'PLAN'),literal(pc,'PLAN'))
check('adapter plan',literal(adapter,'PLAN'),literal(pc,'PLAN'))
for key in ('RUN','GRANT','MANIFEST'):check(key,literal(pc,key),literal(o,key))
check('observer',literal(obs,'MANIFEST'),literal(o,'MANIFEST'))
guest={k:literal(o,k) for k in ('MANIFEST','BUNDLE','TREE','LINK','OBJECTS')}
archive=fixed('cl1312_hp_origin/code_only.zip',guest['BUNDLE'])
with zipfile.ZipFile(io.BytesIO(archive)) as z:
    b=z.read('files.json')
    check('embedded manifest',sha(b),guest['MANIFEST'])
    m=json.loads(b)
    check('tree',sha((json.dumps(sorted(m.items()),separators=(',',':'))+'\n').encode()),guest['TREE'])
    check('FD bridge',m['hp07_fd.py'],guest['LINK'])
    parent='cl1307_hp_heldout/parent_r2.py'
    combo='cl1307_hp_combo/combo.py'
    for k in (parent,combo,'hp07_fd.py'):
        check('guest '+k,sha(z.read(k)),m[k])
    check('pinned original combo',m[combo],'02987c6fbfd0793ff9790dcb74962af85e7d5c4adbb2afd651b53b2ec519b734')
    check('internal parent binding',m[combo] in z.read(parent).decode(),True)
    guest['combo']=m[combo]
    guest['parent']=m[parent]
out=dict(scope='PC static only, HOLD before P',run=literal(o,'RUN'),root='T5',entry='holder_call.before_p',
         modules=roles,ordered_module_arguments=order[:9],external_arguments=order[9:],
         original_pins=item(pins,ph),original_bindings=list(files.values()),guest=guest,
         plan_reference=literal(pc,'PLAN'),grant_reference=literal(o,'GRANT'),request_reference=literal(o,'REQUEST'),
         original_review_references=literal(o,'REVIEWS')+[literal(adapter,'FINAL')],
         local_fd_review=item(review,rh),fd_floors=floors)
dest=root/'HOLDER_BINDING.json'
with dest.open('xb') as f:f.write((json.dumps(out,indent=2)+'\n').encode())
check('readback',json.loads(dest.read_bytes())==out,True)
print('manifest',sha(dest.read_bytes()))
print('Visible inputs since 4339 through assembly. Later readback excluded.')
src=Path.home()/'.codex/sessions/2026/12/13/rollout-2026-12-13T22-01-02-01a26fb4-fe0d-71a1-9379-297cee1e1da9.jsonl'
with src.open('rb') as stream:
    for line in stream:
        if b'"ordinal":' not in line or b'custom_tool_call' not in line:continue
        z=json.loads(line)
        if z.get('ordinal',0)<4339 or z.get('type')!='response_item' or z['payload'].get('type')!='custom_tool_call':continue
        q=z['payload'].get('input','')
        print('tool',z['ordinal'],sha(q.encode()),re.findall(r'(?i)(?<![\w./-])(rm|rmdir|del|move|mv|remove-item|move-item|kill|stop-process|ssh|scp|sudo|git reset|start-process|set-content)\b',q))
