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
import json,re,stat
root=Path.cwd().resolve()
sources=json.loads((d/'pins_resolved.json').read_text(encoding='utf8'))
def validate_local(p):
    rel=p.relative_to(root)
    parent=root
    for part in rel.parts:
        if part in ['.','..']:raise ValueError('parent')
        parent/=part
        if getattr(parent.lstat(),'st_file_attributes',0)&1024: raise ValueError('reparse')
    if not stat.S_ISREG(p.lstat().st_mode): raise ValueError('ordinary')
def obtain(key):
    x=sources[key]
    p=Path(x['file'])
    validate_local(p)
    b=p.read_bytes()
    ck(key+' handoff',hashlib.sha256(b).hexdigest(),x['pin'])
    return b
import ast
def wire(z):return json.dumps(z,sort_keys=True,ensure_ascii=False,allow_nan=False).encode()
def ident(z):return hashlib.sha256(wire(z)).hexdigest()
def unique(items):
    if len(dict(items))!=len(items):raise ValueError("duplicate key")
    return dict(items)
def read(b):return json.loads(b,object_pairs_hook=unique)
def pin(q):return type(q) is str and bool(re.fullmatch('[0-9a-f]{64}',q)) and int(q,16)>0
def node(x): return read(x[x.index(b'{'):].splitlines()[0])
def const(source):
    out={}
    for n in ast.parse(source).body:
        if not isinstance(n,ast.Assign) or len(n.targets)!=1 or not isinstance(n.targets[0],ast.Name): continue
        if isinstance(n.value,(ast.Constant,ast.Tuple,ast.Dict)):
            try: out[n.targets[0].id]=ast.literal_eval(n.value)
            except (TypeError,ValueError):pass
    return out
sources.update(read((d/'code.json').read_bytes()))
actual={k:obtain(k) for k in sources}
docs={k:node(actual[k]) for k in ('9689','9719','10398','10457')}
ap=const(actual['source_E8'])
pc=const(actual['pc24.py'])
worker=const(actual['worker24.py'])
registrar=const(actual['registrar24.py'])
tree=read(actual['tree']); outer=read(actual['outer'])
seeds=('20261006','20261007','20261008')
ep=read((d/'prior_admin.json').read_bytes())
T='DenseTNT-CL1330-T1-a01'
def eq(k,x,y):ck(k,x==y,True)
def req(k,t):ck(k,t is True,True)
def yespin(k,v):req(k,pin(v))
ck('tree count',len(tree),96)
ck('outer count',len(outer),6)
eq('PC release constants',pc['MANIFEST'],sources['tree']['pin'])
eq('activation program same',tree['activation24.py'],sources['source_E8']['pin'])
eq('registrar seed order',registrar['SEEDS'],tuple(map(int,seeds)))
U={k:outer[k] for k in pc['CORE']+('summary30.py',)}
req('disjoint code',set(U).isdisjoint(tree))
deployed={**tree,**U}
ck('station image expected only',len(deployed),101)
s=docs['9689']; rec=s['receipt']; end=rec['end']; er=end['result']; exit0=rec['exit']
eq('intake role',(s['role'],er['role']),('B3-intake','B3-intake'))
eq('custody receipt binding',ident(rec),s['pin'])
eq('intake receipt to activation',s['pin'],ap['DST'])
req('zero and released',exit0['rc']==end['child_exit']==0 and end['eof'] is True and exit0['hold'] is end['hold'] is False)
for f in ['acks','transport']:eq('three '+f,set(er[f]),set(seeds))
yespin('intake plan',er['plan'])
def tokens(k):return actual[k].decode('utf-8-sig').splitlines()[1].split()
x=tokens('9693')
eq('acceptance',x[:3],['ACCEPTED',ap['P3'],'resolution']);req('resolution retained',len(x)==4 and pin(x[3]))
eq('B4 closure',tokens('9696'),['B4_CLOSED',ap['P4'],ap['CLOSE'],'0','0'])
x=tokens('9697')
eq('B5-only',x[:6],['B5_EVIDENCE_ONLY']+[ap[k] for k in ['RESULT','PROPOSAL','PROOF','DECISION','SPENT']])
eq('no B5 activation',x[-1],'activated=false')
v=docs['9719']; event=v['event']; bind=event['binding']
eq('activation log',tokens('9700'),['ACTIVATED_ONLY',ident(event),ident(bind),event['intent'],ap['RESULT'],'private=false','scoring=false'])
eq('activation scope',(event['model'],event['dataset'],event['source'],event['private'],event['scoring']),('DenseTNT','WOMD','unified-B',False,False))
eq('fact activation',v['activation'],ident(event))
eq('worker activation',worker['ACTIVE'],ident(event))
for k,q in {'owner':'OWNER24','request':'REQUEST24','log97':'LOG97','B5':'RESULT','spent':'SPENT','proposal':'PROPOSAL','proof':'PROOF','decision':'DECISION','B3':'P3','B4':'P4','close':'CLOSE','dossier':'DOSSIER'}.items():
    eq('activation field '+k,bind[k],ap[q])
req('holds preserved',bind['prior_preserved'] is True)
eq('activated seeds',set(bind['seeds']),set(seeds))
for k in seeds:
    z=bind['seeds'][k]
    eq(k+' fields',set(z),{'ack','anchor','intake','B1','B2_admin','build','readback'})
    req(k+' pins',all(pin(h) for h in z.values()))
    eq(k+' signed ACK link',er['acks'][k],z['ack'])
    eq(k+' channel ACK link',er['transport'][k]['ack'],z['ack'])
for q in ('ack','intake','build','readback'):ck('distinct '+q,len({x[q] for x in bind['seeds'].values()}),3)
for n in ['10398','10457']:
    meta=read(actual[n+'_meta'])
    req(n+' number, exit',meta['n']==int(n) and type(meta['rc']) is int and meta['rc']==0)
    eq(n+' body',meta['stdout_sha256'],sources[n]['pin'])
    eq(n+' clean',meta['stderr_sha256'],hashlib.sha256(b'').hexdigest())
    yespin(n+' command',meta['request_sha256'])
eq('one station',read(actual['10398_meta'])['host'],read(actual['10457_meta'])['host'])
a=docs['10398']; y=docs['10457']; rc=y['outer_exit']
eq('reader prebound',a['reader'],ep['reader'])
eq('J previous accepted',ep['go'],ep['go_expected'])
eq('T1 attempt',y['attempt'],T)
eq('prior accepted attempt',ep['source_attempt'],T)
eq('detach to genuine exit',ident(a),y['detach_sha'])
eq('true exit',ident(rc),y['exit_sha'])
eq('terminal role',y['state'],'outer_zero')
req('PID, parent, event and return',a['pid']==y['pid']==rc['pid'] and y['outer_pid']==rc['outer'] and rc['rc']==0 and y['session']==rc['event'] and y['returned']==rc['returned'])
for q in ('pid','session','detach_sha','exit_sha','returned'):eq('prior confirmation '+q,y[q],ep[q])
req('prior administrative disposition',ep['complete'] is True and ep['release'] is False and ep['outer']==rc['outer'])
eq('terminal set',set(y['done']),{z+'-'+k for k in seeds for z in ('reserve','closed')})
for k in seeds:req(k+' complete',all(y['done'][z+'-'+k] is True for z in ('reserve','closed')))
yespin('complete identity',y['complete_sha'])
anchor=dict(attempt=T,activation=ident(event),plan=er['plan'],stage=s['role'],seeds=bind['seeds'],session=y['session'],reader=a['reader'],go=ep['go'],worker=U['worker24.py'],tree=pc['MANIFEST'],code=ident(deployed),registrar=tree['registrar24.py'],provider=tree['provider24.py'],layout=tree['LAYOUT.tsv'],complete=y['complete_sha'],pid=a['pid'])
with (d/'anchor.json').open('x',encoding='utf8') as fd:json.dump(anchor,fd,sort_keys=True)
print('AMEND NONE; local only. Administrative edges verified. No stream or member digest derived.')
